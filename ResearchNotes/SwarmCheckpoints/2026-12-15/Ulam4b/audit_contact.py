"""Arithmetic checks for contact-graph.md, independent of the proof checks."""
from collections import defaultdict, deque


def test(b):
    h = b + 1
    M, C, T = h+1, 2*h, 2*b*b+b-2
    W = T-M
    D = (2,M,C,T)
    P, H = W//2+h, h//2
    assert b * P == H * W + M and 2 * P == W + C
    assert W * (b//2) - b * (W//2-h) == M
    lower = W//2-h + b//2
    assert all(abs(j*b-b//2)+abs(W//2-h-j*W)>=lower for j in range(-3,4))
    if b%4==3:
        assert lower%2 == 0 and lower+1 == b*b-(b+5)//2
    if b>64:
        return
    N=7*T
    F=bytearray(N+1)
    F[0]=1
    for u in range(1,N+1):
        F[u]=sum(F[u-d] for d in D if u>=d)==1
    def bit(i):return F[i] if 0<=i<=N else 0
    invers=pow(b,-1,W)
    def lift(i):
        z = i * invers % W
        return ((i-b*z)//W,z)
    def U(k,z):return bit(W*k+b*z)
    for n in [M,2*T,3*T+3,4*T+5,6*T,6*T+1]:
        def V(k,z):return bit(n-M-W*k-b*z)
        edges=defaultdict(list)
        for i in range(n+1):
            k,z=lift(i)
            assert U(k,z)==F[i] and V(k+H,z-P)==F[n-i]
            assert U(k-H,z+P)==(sum(U(k,z+a) for a in [-1,0,1])+U(k-1,z)==1)
            if i<n:
                assert V(k+H,z-P)==(sum(V(k,z+a) for a in [-1,0,1])+V(k+1,z)==1)
            if not F[i]:continue
            for d,(dk,dz) in zip(D,[(0,-1),(0,0),(0,1),(1,0)]):
                j=n-i-d
                assert n-M-j==(k+dk)*W+(z+dz)*b
                if bit(j):
                    edges[i].append(~j)
                    edges[~j].append(i)
        seen=set()
        for v0 in list(edges):
            i=max(v0,~v0)
            assert (len(edges[v0])==1)==(i<n and F[n-i])
            if v0 in seen: continue
            dist={v0:0}
            q=deque([v0])
            while q:
                v=q.popleft()
                for e in edges[v]:
                    if e in dist: continue
                    dist[e]=dist[v]+1
                    q.append(e)
            seen.update(dist)
            assert sum(len(edges[v])%2 for v in dist)%2==0
            for i in dist:
                if i>=0 and ~(n-i) in dist:
                    assert len(dist)>=lower+1+(lower%2==0)


if __name__=='__main__':
    for b in list(range(7,32,2)) + [(1<<m)-1 for m in range(6,21)]:
        test(b)
    print('Contact graph checks passed')
