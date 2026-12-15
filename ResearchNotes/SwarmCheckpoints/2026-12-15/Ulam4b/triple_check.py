"""Arithmetic diagnostics for triple-inputs.md with ordinary unordered counts."""
def pairs(A, N):
    c = [0]*(N+1)
    for i, p in enumerate(A):
        for j in range(i):
            k = p+A[j]
            if k>N:
                break
            c[k]+=1
    return c

def check(b):
    M, C, T = b+2, 2*b+2, 2*b*b+b-2
    N = 5*T+2*M
    E = [0,2,M,C,T]
    F, H = {0}, set()
    for i in range(1,N+1):
        c = sum(i-d in F for d in E[1:])
        if c == 1:
            F.add(i)
        if c == 3:
            H.add(i)
    U = pairs(sorted(F),N)
    V = pairs(sorted(H),N)
    def diag(t):
        return int(t%2==0 and t//2 in F)
    for n in range(1,5*T+1):
        m=n+2*M
        assert V[m] <= 3*U[n]+diag(n)
        v=sum(diag(m-2*a) for a in E)
        c=sum(diag(m-a-d) for a in E for d in E if a<d)
        c+=v//2
        c+=sum(U[m-2*d] for d in E if 2*d<=m)
        assert (V[m]+int(m in H)-c)%2==0
    print(b,N-2*M)

if __name__ == "__main__":
    assert __debug__
    for b in (7,9,11,13,15,19,23,31):
        check(b)
