# Exact verification of both examples. Python 3; no dependencies.
from collections import defaultdict
from fractions import Fraction as F

def verify(A, B, weights, horizons):
    L = len(A)
    assert len(B)==L and sorted(A)==sorted(B)
    D = sum(weights.values())
    prefixes = {word[:j] for word in (A,B) for j in range(L)}
    tr = {}
    for s in prefixes:
        for c in weights:
            t=s+c
            tr[s,c]=(max((v for v in prefixes if t.endswith(v)), key=len),
                      int(t.endswith(B))-int(t.endswith(A)))
    f={("",0):1}
    out={}
    for n in range(1,max(horizons)+1):
        g=defaultdict(int)
        for (s,k),m in f.items():
            for c,w in weights.items():
                v,delta=tr[s,c]
                g[v,k+delta]+=m*w
        f=g
        if n in horizons:
            assert sum(f.values())==D**n
            a=sum(m for (s,k),m in f.items() if k<0)
            b=sum(m for (s,k),m in f.items() if k>0)
            out[n]=F(b-a,D**n)
            print(n, "Alice", float(F(a,D**n)), "Bob", float(F(b,D**n)),
                  "lead", float(out[n]), "exact sign", (b>a)-(a>b))
    return out

d=verify("HTTTTH","TTHHTT",{"H":293,"T":707},[10,100,500])
assert d[10]==F(-920421943913204496626146249,1000**10)
assert d[10]<0<d[100] and d[500]<0
A,B="011022220110","121200001212"
def shifts(a,b): return [s for s in range(1,len(a)) if a[s:]==b[:-s]]
assert shifts(A,A)==[8,11] and shifts(B,B)==[8,10]
assert shifts(A,B)==[] and shifts(B,A)==[]
d=verify(A,B,{"0":80,"1":639,"2":81},[20,21,22,23])
x,y,q=F(80,800),F(639,800),F(81,800)
C=(x*y*q)**8/(y*q)
assert d[20]/C==F(16100,51759)
assert d[21]/C==F(32200,51759)
assert d[22]/C==F(-3459,51759)
assert d[23]/C==F(175442081,3312576000)
print("All exact certificates verified.")
