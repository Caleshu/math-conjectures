#!/usr/bin/env python3
"""Replay the fixed S12 proof, or also its independent varying-size check.
Only the C++ compiler and Python standard library are needed.
"""
import argparse
import collections
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
RECORD = ROOT / "evidence"
if not __debug__:
    raise RuntimeError("Enable Python assertions")

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def run(*args, output=None, cwd=None):
    print("Running", *(Path(a).name for a in args), flush=True)
    if output is None:
        subprocess.run(args, check=True, cwd=cwd)
    else:
        with output.open("xb") as out:
            subprocess.run(args, check=True, stdout=out, cwd=cwd)

def build(work, name):
    binary = work/name
    run(os.environ.get("CXX", "c++"), "-std=c++20", "-O3", "-Wall", "-Wextra",
        ROOT/(name+".cpp"), "-o", binary, cwd=work)
    return binary

def compare(work, *files):
    for name in files:
        a = digest(work/name)
        assert a == digest(RECORD/name), ("record differs", name, a)
        print("Matched", name, a, flush=True)

def mahonian(n):
    ans = [1]
    for k in range(1,n+1):
        nxt=[0]*(len(ans)+k-1)
        for j,count in enumerate(ans):
            for a in range(k):
                nxt[j+a]+=count
        ans=nxt
    assert ans==ans[::-1]
    return ans

def rows(p):
    for line in p.read_text().splitlines()[1:]:
        yield tuple(map(int,line.split()))

def expected(n):
    return {(d,k) for d in range(3,14,2) if d<=n+3
            for k in range((n*(n-1)//2-d)//2+1)}

def audits():
    tab={n:mahonian(n) for n in range(3,13)}
    checked=set()
    totals=collections.Counter()
    records=collections.Counter()
    for d,k,x,w,cw,m,br,selected,clean,todo in rows(RECORD/"fixed-census.txt"):
        assert (d,k) not in checked
        checked.add((d,k))
        assert (x,w)==(tab[12][k],tab[12][k+d])
        assert 0<=cw<=w and 0<=clean<=selected<=br<=m and 0<=todo<=selected
        totals[d]+=selected
        records[d]+=todo
    assert checked==expected(12)
    assert totals=={3:1586802,5:3484607,7:4512875,9:2933274,11:807695,13:34444}
    assert sum(totals.values())==13359697
    raw=(RECORD/"residual.txt").read_text().splitlines()
    assert len(raw)==len(set(raw))==sum(records.values())==2356
    count=collections.Counter()
    polynomials=(RECORD/"path-values.txt").read_text().splitlines()
    assert len(polynomials)==len(raw)
    for line,expanded in zip(raw,polynomials):
        assert expanded.startswith(line+" ")
        d,c,h,*_=line.split()
        coeffs=list(map(int,expanded.split()[5:]))
        assert len(coeffs)==int(d)//2+1 and coeffs[0]==1 and min(coeffs)>=0 and coeffs[-1]<=4
        count[int(d)]+=1
    assert count==+records
    alt=set()
    byrow=collections.Counter()
    for n,d,k,x,cx,w,ok,m,br,selected in rows(RECORD/"census.txt"):
        assert (n,d,k) not in alt
        alt.add((n,d,k))
        assert (x,w)==(tab[n][k],tab[n][k+d])
        assert 0<=cx<=x and 0<=ok<=w and 0<=selected<=br<=m
        byrow[n,d,k]=selected
    assert alt=={(n,d,k) for n in tab for d,k in expected(n)}
    seen=collections.Counter()
    vals=(RECORD/"values.txt").read_text().splitlines()
    assert len(vals)==len(set(vals))==60451
    hist=collections.Counter()
    for line in vals:
        m,d,k,c,a,b,v=line.split()
        m,d,k,c,v=map(int,(m,d,k,c,v))
        assert 0<=v<=4 and d-m+c<=4 and d+2<=m+c
        seen[m,d,k]+=1
        hist[d,v]+=1
    assert seen==+byrow
    assert hist=={(13,0):29432,(13,1):9018,(13,2):200,(13,3):109,(13,4):180,
                  (11,0):18053,(11,1):2348,(11,4):4,(9,0):1039,(9,1):62,
                  (7,0):3,(7,1):3}
    print("All ranges, row totals and exact coefficient histograms checked.",flush=True)

def four(p):
    rev=bytes(len(p)-1-i for i in p[::-1])
    return [p,rev]+[bytes(a.index(i) for i in range(len(a))) for a in (p,rev)]

def key(x,w):
    a,b=(bytes(int(i,16) for i in word) for word in (x,w))
    return min(zip(four(a),four(b)))

def crosscheck(clean):
    # One run reduces by symmetry on x, the other on w. Stabilizers may
    # leave duplicates. Compare the actual paired orbits, not their counts.
    A={key(x,w) for m,d,k,c,x,w,v in
       (line.split() for line in (RECORD/"values.txt").read_text().splitlines())
       if m=="12"}
    B={key(x,w) for d,c,h,x,w in
       (line.split() for line in clean.read_text().splitlines())}
    assert A==B,(len(A-B),len(B-A))
    print("The two rank-12 orbit sets agree, cardinality",len(A),flush=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--both",action="store_true",help="also replay the independent varying-size enumeration")
    parser.add_argument("--records",action="store_true",help="audit saved evidence only, without recomputing KL polynomials")
    args=parser.parse_args()
    assert not(args.records and args.both)
    audits()
    if args.records:
        print("Record audit only. Use the default run for the complete fixed-size proof.")
        return
    with tempfile.TemporaryDirectory(prefix="kl12-") as folder:
        work=Path(folder)
        check=build(work,"check12")
        paths=build(work,"paths")
        evaluate=build(work,"evaluate")
        run(check,work/"residual.txt",work/"clean.txt",output=work/"fixed-census.txt",cwd=work)
        compare(work,"fixed-census.txt","residual.txt")
        crosscheck(work/"clean.txt")
        run(paths,work/"residual.txt",output=work/"path-values.txt",cwd=work)
        compare(work,"path-values.txt")
        run(evaluate,"--compare",work/"path-values.txt",cwd=work)
        run(sys.executable,"-B",ROOT/"witness.py",output=work/"witness.txt",cwd=work)
        compare(work,"witness.txt")
        if args.both:
            generate=build(work,"generate")
            run(generate,work/"candidates.txt",output=work/"census.txt",cwd=work)
            run(evaluate,work/"candidates.txt",output=work/"values.txt",cwd=work)
            compare(work,"census.txt","values.txt")
    print("PASS. Maximum drop = 4.")

if __name__=="__main__":
    main()
