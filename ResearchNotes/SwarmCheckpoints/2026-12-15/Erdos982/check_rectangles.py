"""Exact checks of the two-frequency example and the six-row determinant.
No external dependencies. Run python3 -B check_rectangles.py.
"""
from itertools import combinations


def prod(z,w):
    a,b=z
    c,d=w
    return (a*c-b*d,a*d+b*c)

def conj(z):
    return (z[0],-z[1])

def add(z,w):
    return z[0]+w[0],z[1]+w[1]

def scale(z,a):
    return a*z[0],a*z[1]

def norm(z):
    return z[0]**2+z[1]**2

def det(a,b,c):
    return ((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))

def convolve(x,y):
    a=[0]*(len(x)+len(y)-1)
    for i,u in enumerate(x):
        for j,v in enumerate(y):
            a[i+j]+=u*v
    return a

def check_det(z,w):
    # P_i = - (conj z / w)^i, every row uses common denominator w^5
    P=[]
    v=(-1,0)
    for i in range(6):
        P.append(scale(v,w**(5-i)))
        v=prod(v,conj(z))
    d=[0]*10
    for a in combinations(range(6),3):
        b=tuple(i for i in range(6) if i not in a)
        d[sum(a)-3]+=(-1)**sum(a)*det(*(P[i] for i in a))*det(*(P[i] for i in b))
    unit=[-1,1]
    e=[1]
    for f in [unit]*3+[[w,-2*z[0],w]]*2+[[w*w,-2*prod(z,z)[0],w*w]]:
        e=convolve(e,f)
    assert d[0] and all(x*e[0]==y*d[0] for x,y in zip(d,e))

def example(M=1600,N=132):
    z=(M*M-1,2*M)
    w=M*M+1
    assert norm(z)==w*w
    check_det(z,w)
    # Exact rational complex points are represented by ((a,b),d).
    Z=[]
    p=(1,0)
    d=1
    for u in range(N+64):
        Z.append((p,d))
        p=prod(p,z)
        d*=w
    def f(p,d):
        t=prod((4,3),p)
        k=5*d
        return add(prod(t,t),scale(t,k)),k*k
    X=[f(p,d) for p,d in Z[:N]]
    Y=[(conj(x),d) for x,d in (f(p,d) for p,d in Z)]
    P=[(scale(conj(p),-1),d) for p,d in Z[:65]]
    def distance2(x,p):
        a,d=x
        b,e=p
        return norm(add(scale(a,e),scale(b,-d))),d*d*e*e
    for i,p in enumerate(P):
        for j in range(N):
            a,b=distance2(X[j],p)
            c,d=distance2(Y[j+i],p)
            assert a*d==b*c
    # Direct rounding outward error < 1 in both coordinates after scaling.
    L=10**16
    vec=[(a*L//d,b*L//d) for (a,b),d in X+P[::-1]+Y[::-1]]
    cnt=0
    margin=None
    n=len(vec)
    for i,a in enumerate(vec):
        b=vec[(i+1)%n]
        for k,c in enumerate(vec):
            if k in (i,(i+1)%n):continue
            # Difference of floor errors in an edge component has size <1.
            err=sum(abs(t-s) for t,s in zip(a+a,b+c))+2
            low=det(a,b,c)-err
            assert low>0,(i,k,low)
            margin=low if margin is None else min(margin,low)
            cnt+=1
    assert cnt==n*(n-2)
    print('six-row determinant OK, exact ties',65*N)
    print('vertices, oriented edge tests, lower margin on scale 10^32',n,cnt,margin)

if __name__=='__main__':
    for m in [2,3,5,8,11,15,100,10000]:
        check_det((m*m-1,2*m),m*m+1)
    example()
