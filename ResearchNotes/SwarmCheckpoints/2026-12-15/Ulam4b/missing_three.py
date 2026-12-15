"""Verify the two finite implications in missing-three.md.
Use Python 3.11+ with assertions enabled and cadical on the path.
Only positive unit-propagation hints are used to reconstruct the proof.
"""
from functools import lru_cache
from itertools import combinations, product
from subprocess import run, PIPE
from axes_robust import check


@lru_cache(None)
def word(h):
    b=h-1
    T=b*2*h-h-1
    f=bytearray(T+36*b)
    f[0]=1
    for i in range(1,len(f)):
        f[i]=sum(f[i-d] for d in (2,h+1,2*h,T) if i>=d)==1
    return f


def gates(ID,steps):
    for (i,j),x in ID.items():
        A=[ID.get((i+a,j+b)) for a,b in steps]
        for u,v in combinations([a for a in A if a is not None],2):
            yield (-x,-u,-v)
        if None not in A:
            yield (-x,*A)
            for u in A:
                yield (x,-u,*(v for v in A if v!=u))


def prove(ID,extra,charge,goal):
    clauses=list(extra)
    n=len(ID)
    # Marks form a list. A cell charged twice contributes two matches.
    last=0
    for x in charge:
        n+=1
        clauses.append((-x,n))
        if last:clauses.extend([(-last,n),(-x,-last)])
        last=n
    clauses.append(tuple(goal))
    data=('p cnf %d %d\n'%(n,len(clauses))+
          ''.join(' '.join(map(str,c))+' 0\n' for c in clauses)).encode()
    p=run(['cadical','-q','--plain','--lrat','--no-binary','-','-'],
          input=data,stdout=PIPE,timeout=12)
    assert p.returncode==20
    return check(clauses,p.stdout)


A={u:i for i,u in enumerate(product(range(32),range(-8,36)),1)}
B={u:i for i,u in enumerate(product(range(-4,9),range(-16,17)),1)}


def mask_even(h,t,c):
    b=h-1
    T=b*2*h-h-1
    f=word(h)
    out=[]
    for (z,r),x in A.items():
        i=b*z+2*(r+t)
        for j in (i,i+T):
            if j>=0 and j%3!=c and f[j]:out.append(x)
    return tuple(out)


def mask_odd(h,r):
    b=h-1
    T=b*2*h-h-1
    f=word(h)
    out=[]
    for (q,s),x in B.items():
        i=(b*(r+s)-(h+1)*q)%(T+2)
        if i<T and f[i]:out.append(x)
    return tuple(out)


def even():
    # Check every distinct charged list on the representative.
    cases={mask_even(1024,t,c) for t in range(0,1025,16) for c in range(3)}
    rules=list(gates(A,((0,1),(1,1),(2,1))))
    goal=[A[z,r] for z in (0,1) for r in range(16)]
    steps=[]
    for k,marks in enumerate(sorted(cases)):
        steps.append(prove(A,rules,marks,goal))
    print('even',len(cases),'distinct lists',sum(steps),'verified steps',max(steps),'largest',flush=True)


def odd():
    cases={mask_odd(512,r) for r in range(0,1024,16)}
    rules=list(gates(B,((-1,-1),(-1,0),(-1,1),(1,1))))
    goal=[B[q,j] for q in (0,1) for j in range(-8,9)]
    steps=[]
    for marks,c in product(sorted(cases),range(3)):
        zeros=[(-x,) for (q,r),x in B.items() if r%3==c]
        steps.append(prove(B,rules+zeros,marks,goal))
    print('odd',len(steps),'cases',sum(steps),'verified steps',max(steps),'largest',flush=True)


def compare():
    # Additional arithmetic diagnostics at a different size.
    for c in range(3):
        for t in range(0,4097,16):
            a=t if t<512 else (t-3072 if t>=4000 else 512+(t-512)%192)
            assert mask_even(4096,t,c)==mask_even(1024,a,c)
    for r in range(0,4096,16):
        if r<32:a=r
        elif r<=2048-32:a=32+r%32
        elif r<2048+32:a=r-1536
        elif r<=4096-32:a=544+r%32
        else:a=r-3072
        assert mask_odd(2048,r)==mask_odd(512,a)
    print('mask comparisons passed')


if __name__=='__main__':
    from sys import argv
    if not __debug__:raise RuntimeError('use assertions')
    for s in (argv[1:] or ['odd','even']):
        {'even':even,'odd':odd,'compare':compare}[s]()
