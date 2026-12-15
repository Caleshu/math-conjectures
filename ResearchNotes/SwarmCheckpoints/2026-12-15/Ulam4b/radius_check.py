"""Prefix test and independent small checks for radius.md. Run with assertions."""
from four_base import word, inputs


def prefix(h):
    b,D=inputs(h)
    T=D[-1]
    F=word(h,T+130*b)
    survivors=[]
    for t in range(b):
        mask=[z for z in range(min(127,2*t)+1) if F[T+2*t+b*z]]
        # At most one position of the mask may have a 1 on the dense row.
        # All other mask positions must have intersite distances >=3.
        def fits(xs):
            return all(v-u>=3 for u,v in zip(xs,xs[1:]))
        if not fits(mask) and not any(fits(mask[:u]+mask[u+1:]) for u in range(len(mask))):
            continue
        survivors.append(t)
        if t==47:
            assert 29 in mask and 30 in mask
        if t in (4,8):
            assert 1 in mask and 2 in mask
        if t==2:
            assert 1 in mask
    assert survivors==[0,1,2,4,8,47],survivors
    print(h,'surviving times before using layer zero',survivors)


def small(h):
    b,D=inputs(h)
    M,C,T=D[1:]
    A={}
    for e in range(2):
        for u in range(b+1):
            for v in range(b-e):
                i=2*u+C*v+M*e
                if i==T:
                    assert (u,v,e)==(b,b-2,1)
                    continue
                assert i%T not in A
                A[i%T]=i,u+v+e
    assert len(A)==T
    N=18*T
    F=word(h,N+1)
    inf=10**8
    dist=[inf]*(N+1)
    rad=[inf]*(N+1)
    dist[0]=0
    for i in range(N+1):
        if i:
            dist[i]=min([inf]+[dist[i-d]+1 for d in D if d<=i])
        a,t=A[i%T]
        if a>i:
            assert dist[i]==inf
            continue
        assert dist[i]==t+(i-a)//T
        dists=[rad[i-d] if d<=i else inf for d in D]
        r=rad[i]=0 if F[i] else 1+min(dists)
        assert r<=2*b-2
        if r:
            assert dists.count(r-1)>=2
        K=max(k for k in range(min(i//T,r)+1) if rad[i-k*T]==r-k)
        ell=r-K
        assert ell<b
        def row(k,t):
            return [F[j] if (j:=i-k*T-2*t-b*z)>=0 else 0 for z in range(2*t+1)]
        W=row(0,r)
        assert any(W)
        x,y=W.index(1),len(W)-1-W[::-1].index(1)
        for k in range(x//2+1):
            assert row(k,r-k)[x-2*k]
        for k in range(r-(y+1)//2+1):
            assert row(k,r-k)[y]
        V=row(K,ell)
        assert any(V) and all(sum(V[j:j+3])>=2 for j in range(2*ell-1))
    print(h,'small distance and density checks passed')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    for h in (512,1024):
        prefix(h)
    for h in (8,16,32,64):
        small(h)
