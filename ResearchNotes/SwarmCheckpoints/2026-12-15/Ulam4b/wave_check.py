"""Finite arithmetic diagnostics for wave.md. The proof itself is uniform."""
from collections import Counter
from math import gcd


def check(h):
    b, C, L = h-1, 2*h, 2*h-1
    T = b*C-h-1
    f = bytearray(T)
    f[0] = 1
    for i in range(1,T):
        f[i] = sum(f[i-d] for d in (2,h+1,C) if i>=d)==1
    def hits(t):
        return [z for z in range(C) if 0<=b*z-2*t<T and f[b*z-2*t]]
    times={0,1,2}
    A=4
    while A<=h//2:
        times.add(2*A//3)
        A*=2
    Q={t:hits(t) for t in times}
    for t in times-{0}:
        assert set(Q[t])=={a+4*j+v for a in (2,h+1)
                         for j in range(h//4) if j&(t//2)==0
                         for v in range(1 if t%2 else 3)}
    for l in range(1,h//2+1):
        if l>h//4 and l%2:continue
        def masks(t):
            return Counter((z-t*L)%l for z in Q[t])
        w=masks(0)
        assert min(w[i] for i in range(l))>=2
        P=gcd(l,h)
        if P<4:
            w=masks(1)+masks(2)
            assert min(w[i] for i in range(l))>=2
            continue
        w=masks(1)
        assert all(w[i]>=2 for i in range(l) if i%4 in (2,3))
        A=4
        while A<=P:
            t=2*A//3
            r=(t-1)//2
            assert t%4 in (1,2) and A+r==2*t and 2*r<A-1
            w=masks(t)
            for a in range(l):
                if A<P:
                    if a%(2*A) not in (A,A+1):continue
                    assert w[(a-r*C+r)%l]>=2
                elif a%P in (0,1):
                    assert w[(a-r*C+r)%l] and w[(a-r*C-r)%l]
                    if r==0:assert w[a]>=2
            if A==P and r:assert 0<2*r<=2*r+1<P
            A*=2
    print('h',h,'passed',flush=True)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('use assertions')
    for m in range(5,11):check(1<<m)
