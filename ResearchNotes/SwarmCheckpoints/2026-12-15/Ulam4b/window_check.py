"""Finite diagnostics for reflected-window.md. Not the Ulam initial block."""

def check(h, J):
    b, C, M = h-1, 2*h, h+1
    T = b*C-M
    L = 3*J//2-1
    n = L*T + 2*(J-1)+3*b
    p, q = J//2*T+2*(J-1), (J-1)*T+3*b
    assert 4*T < n == p+q and q-p > (J//2-1)*T
    x = bytearray(n+1)
    # Use an integer binomial in the initial block.
    from math import comb
    w = {0, 1, 3}
    for t in range(L+1):
        if comb(L, t) % 2:
            for z in w:
                x[2*t+b*z] = 1
        w = {z for z in range(2*t+6)
             if (z in w)+((z-1) in w)+((z-2) in w) == 1}
    assert x[b]
    for i in range(T,n+1):
        x[i] = x[i-2]+x[i-M]+x[i-C]+x[i-T] == 1
    for j in range(0,n+1,T):
        assert x[j] and x[j+b] and x[j+3*b]
    assert [i for i in range(n//2+1) if x[i] and x[n-i]] == [p]
    print(h,J,T,n,p,q)

if __name__ == "__main__":
    assert __debug__
    for h in (16,32,64,128):
        J = 4
        while 4*J <= h:
            check(h,J)
            J *= 2
    check(512,4)
