"""Generate complete and almost-complete cores with an extra vertex.
Check explicit dimensions against independent whole-matrix rational ranks."""
from sys import stdin,argv
from math import comb

def ballot(n,j):
    if j<0 or 2*j>n:return 0
    return comb(n,j)-(comb(n,j-1) if j else 0)

def graphs():
    for n in range(8,12):
        for remove in (False,True):
            for d in range(1,n):
                payload=[]
                for j in range(1,n):
                    for i in range(j):
                        if j==n-1:
                            present=i<d
                        else:
                            present=not (remove and j%2 and i+1==j)
                        payload.append(int(present))
                while len(payload)%6:payload.append(0)
                code=chr(n+63)+''.join(chr(63+sum(bit<<(5-p) for p,bit in enumerate(payload[j:j+6]))) for j in range(0,len(payload),6))
                h=[ballot(n,k)-ballot(n-1-d,k-1-d) for k in range(n//2+1)]
                yield code,h

if len(argv)>1 and argv[1]=='emit':
    for g,h in graphs():print(g)
else:
    expected=list(graphs());seen=0
    for s in stdin:
        if s.startswith('FINISHED'):continue
        g,*values=s.split()
        assert expected[seen]==(g,list(map(int,values))),(expected[seen],s)
        seen+=1
    assert seen==len(expected)
    print('One-vertex extensions checked',seen)
