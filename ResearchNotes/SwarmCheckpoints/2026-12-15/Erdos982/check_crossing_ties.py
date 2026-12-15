"""Exact checks for crossing-ties-20261215.md. Run python3 -B."""
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt
from functools import lru_cache
@lru_cache(None)
def nc(k):
    if k==0:return ((),)
    return tuple(((0,2*i+1),)+tuple((a+1,b+1) for a,b in left)+tuple((a+2*i+2,b+2*i+2) for a,b in right)
                 for i in range(k) for left in nc(i) for right in nc(k-1-i))
def check_matchings():
    # Every cycle component of the union, with its own induced order,
    # has alternating signs on consecutive targets.
    count=0
    for k in range(2,7):
        for P in nc(k):
            for Q0 in nc(k):
                fields=[[] for _ in range(2*k)]
                for x,y in P+Q0:fields[x].append(y);fields[y].append(x)
                unused=set(range(2*k))
                while unused:
                    s=min(unused)
                    z=s
                    labels={}
                    while z not in labels:
                        unused.remove(z);labels[z]=(-1)**len(labels)
                        z=fields[z][1-len(labels)%2]
                    assert z==s
                    assert list(labels[x] for x in sorted(labels))==[1,-1]*(len(labels)//2)
                    count+=1
    print('Alternating components checked',count)

@lru_cache(None)
def splits(row):
    # Minimum classes in a noncrossing refinement.
    if not row:return 0
    # Block containing the first target. Its consecutive gaps split the rest.
    candidates=[i for i in range(1,len(row)) if row[i]==row[0]]
    best=len(row)
    for mask in range(1<<len(candidates)):
        seq=[0]+[t for i,t in enumerate(candidates) if mask>>i&1]+[len(row)]
        cost=1+sum(splits(row[a+1:b]) for a,b in zip(seq,seq[1:]))
        best=min(cost,best)
    return best

# Integer enclosures for y-coordinates. x-coordinates are exact.
N=10**35
def positive_turn(a,b,c):
    # Each point is (x, lower y, upper y). Bound area at all box corners.
    return all((b[0]-a[0])*(w-u)>(c[0]-a[0])*(v-u) for u in a[1:] for v in b[1:] for w in c[1:])
def grids():
    # Pins p=(0,0), q=(e,0). Target (i,j) has radii 1+e*i/12 and 1+e*j/4.
    e=Q(1,10000)
    p=(Q(0),Q(0),Q(0));q=(e,Q(0),Q(0))
    for missing in [(0,0),(1,1),(1,2)]:
        pts=[]
        for i in range(3):
            for j in range(3):
                if (i,j)==missing:continue
                r,s=1+e*i/12,1+e*j/4
                x=(e*e+r*r-s*s)/(2*e)
                Y=r*r-x*x
                assert Y>0 and (x-e)**2+Y==s*s and x*x+Y==r*r
                y=isqrt(Y.numerator*N*N//Y.denominator)
                pts.append(((x,Q(y,N),Q(y+1,N)),i,j))
        pts.sort(reverse=True)
        V=[p,q]+[v for v,_,_ in pts]
        assert all(positive_turn(*triple) for triple in combinations(V,3))
        P=tuple(i for _,i,_ in pts)
        S=tuple(j for _,_,j in pts)
        assert len(set(P))==len(set(S))==3
        assert splits(P)+splits(S)>=9
        print('Strict 10-gon, omitted cell',missing,'rows',P,S,'refinement losses',splits(P)-3,splits(S)-3)
if __name__=='__main__':
    check_matchings()
    grids()
