"""Exact checks for rank-barrier-20261215.md using standard Python."""
from itertools import combinations
from check_middle import analyse


def check(n):
    m=n//2
    assert n==2*m and n>=222 and m%2
    def k(i):
        return min(i%n,-i%n)
    F=[k(i)*(n+1-k(i)) for i in range(n)]
    def d(i,j):
        return 0 if i%n==j%n else n+F[(i-j)%n]+12*(i%2+j%2)
    def delta(x):
        return [x[(i+1)%n]+x[i-1]-2*x[i] for i in range(n)]
    assert max(delta(F)[1:])<0
    g=[i*(n-i) for i in range(n)]
    a=[k(i) for i in range(n)]
    assert F==[x+y for x,y in zip(g,a)]
    assert [x*x for x in F]==[x*x+(2*n+1)*y*y-2*y**3 for x,y in zip(g,a)]
    assert delta(g)==[-2+2*n*(i==0) for i in range(n)]
    assert delta(a)==[2*(i==0)-2*(i==m) for i in range(n)]
    assert delta([x*x for x in g])==[
        2*n*n+2-12*x-4*n*(i==0) for i,x in enumerate(g)]
    assert delta([x*x for x in a])==[2-4*m*(i==m) for i in range(n)]
    assert delta([x**3 for x in a])==[
        6*x+2*(i==0)-(6*m*m+2)*(i==m) for i,x in enumerate(a)]
    assert 72*(n+2)**2<3*n*(n*n-72*n)
    assert n+m*m+m<n*n
    rows=[]
    wedges=0
    supports=[0,n//3,2*n//3]
    for p in range(n):
        C={}
        for i in range(p+1,p+n):C.setdefault(d(p,i),[]).append(i%n)
        row=[C[key] for key in sorted(C)]
        assert len(row)==m-1
        assert [c for c in row if len(c)>2]==[
            [(p+m+j)%n for j in ((-6,-5,5,6) if p%2==0 else (-3,0,3))]]
        assert row[-1]==[(p+m+j)%n for j in ((0,) if p%2==0 else (-1,1))]
        for c in row:
            for x,y,z in combinations(c,3):
                assert d(x,z)**2>d(x,y)**2+d(y,z)**2
                wedges+=1
        for sign in [1,-1]:
            assert all(d(p,p+sign*j)<d(p,p+sign*(j+1)) for j in range(m-6))
        rows.append(row)
    for p in supports:
        q,r=sorted((i-p)%n for i in supports if i!=p)
        assert max(q,n-r)<m-6
        assert all(d(p,p+j)>min(d(p,p+q),d(p,p+r)) for j in range(q+1,r))
    # Local disjointness and full rank ledger.
    analyse(rows,True)
    return n,wedges


if __name__=='__main__':
    for n in (222,226,258,302):
        print('order and obtuse triples',check(n))
