"""Independent finite identities for conic-moments-20261215.md. No libraries."""
from collections import Counter
from functools import lru_cache
from math import prod

stats = Counter()

def rank(rows, p):
    pivots = {}
    for vals in rows:
        x = list(vals)
        for j, v in enumerate(x):
            v %= p
            if not v:
                continue
            if j not in pivots:
                iv = pow(v, -1, p)
                pivots[j] = [(z*iv) % p for z in x]
                break
            y = pivots[j]
            for k in range(j, len(x)):
                x[k] = (x[k] - v*y[k]) % p
    return len(pivots)

def sequence(m, p, count):
    """Two computations, one by powers of integers and one by division."""
    assert 2*(count-1)+1 < p
    B = m+1
    f = [1]
    for i in range(1, 2*count):
        f.append(i*f[-1] % p)
    expcoeff = []
    ans = []
    powers = [1]*B
    squares = [(m-2*i)**2 % p for i in range(B)]
    for j in range(count):
        a = sum(powers) * pow(f[2*j], -1, p) % p
        powers = [x*y % p for x, y in zip(powers, squares)]
        b = (pow(B, 2*j+1, p)*pow(f[2*j+1], -1, p) -
             sum(expcoeff[j-i]*pow(f[2*i+1], -1, p) for i in range(1,j+1))) % p
        assert a == b
        expcoeff.append(a)
        ans.append(a*f[j]**2 % p)
        stats['series coefficients'] += 1
    return ans

def harmonic(m, p, b, c, L):
    J, K = -m % p, (-m-1) % p
    D = 6*L+1
    assert D <= m < p-1
    @lru_cache(None)
    def lam(i, j, k):
        """Eliminate X^2 by the surface. For X^0 and X^1 take the finite
        harmonic completion in powers of X by integrating twice in X.
        This does not use exponential moments or invert a triangular matrix.
        """
        assert min(i,j,k) >= 0 and i+j+k <= D
        if i >= 2:
            return ((J+K)*lam(i-1,j,k) - J*K*lam(i-2,j,k)
                   - c*lam(i-2,j+2,k) - b*lam(i-2,j+1,k)) % p
        x = int(i+j+k == 0)
        f = 1
        for r in range(1, min(j,k)+1):
            f = (-2*f*(j-r+1)*(k-r+1)*pow((i+2*r-1)*(i+2*r),-1,p)) % p
            x -= f*lam(i+2*r,j-r,k-r)
        return x % p

    # Harmonic moments from the two planes.
    s = sequence(m,p,3*L+1)
    h = [pow(-2,i,p)*x % p for i,x in enumerate(s)]
    def moment(j,k):
        z = (lam(1,j,k)-K*lam(0,j,k)) % p
        if j > k:
            assert z == 0
        elif j == k:
            assert z == h[j]
        stats['moment entries'] += 1
        return z
    for i in range(D+1):
        for j in range(D-i+1):
            for k in range(D-i-j+1):
                z = lam(i,j,k)
                if j > k:
                    assert z == 0
                # Verify annihilation on powers of null forms X+uU+vV
                # below by grouping each charge instead of testing slopes.
                stats['harmonic monomials'] += 1
    f = [1]
    for i in range(1,D+1):
        f.append(i*f[-1]%p)
    inv = [pow(v,-1,p) for v in f]
    for n in range(1,D+1):
        coeffs = Counter()
        for j in range(n+1):
            for k in range(n-j+1):
                i = n-j-k
                coeffs[j-k] += (lam(i,j,k)*f[n]*inv[i]*inv[j]*inv[k]*
                                pow(-pow(2,-1,p),k,p)) % p
        assert all(v%p==0 for v in coeffs.values())
        stats['null-form identities'] += 1
    pairs = [(i+max(d,0),i+max(-d,0)) for d in range(-L,L+1) for i in range(L+1)]
    actual = rank(([moment(j+t,k+s0) for s0,t in pairs] for j,k in pairs),p)
    rr = [rank([s[d+i:d+i+L+1] for i in range(L+1)],p) for d in range(L+1)]
    assert actual >= rr[0]+2*sum(rr[1:]) >= rr[0]**2
    stats['triangular ranks'] += 1

def recurrence(m,p):
    L = (m-1)//6
    assert 6*L+1 <= m
    s = sequence(m,p,3*L+1)
    for a in range(L+1):
        for e in range(L+1):
            if (6*e+4)*(2*e+2*a+1)>2*L or 4*e+1>=min(m+1,p-m-1):
                break
            # There cannot be a recurrence even if c_e is allowed to be zero.
            assert rank([s[k:k+e+1] for k in range(a,L+1)],p)==e+1
            stats['recurrence windows'] += 1

def propagate(F, T, size, L, p):
    # Independent exact rank experiment. First make an arbitrary sequence
    # with a transient followed by a homogeneous linear recurrence.
    a = len(T)
    s = T[:] + [((i+5)**7+3*i) % p for i in range(len(F))]
    while len(s) <= 3*L:
        s.append(sum(i*j for i,j in zip(F,s[-len(F):])) % p)
    ranks = [rank([s[d+i:d+i+L+1] for i in range(L+1)],p) for d in range(L+1)]
    assert ranks[0]+2*sum(ranks[1:])>=ranks[0]**2
    assert all(ranks[d]>=ranks[0]-d for d in range(L+1))
    # Compare the spaces of recurrences at the two endpoints.
    for d in range(a,L-size+1):
        y = [s[k:k+size+1] for k in range(d,d+L+1)]
        assert rank(y,p)==rank(y+[s[k:k+size+1] for k in range(a,d)],p)
        stats['backward propagations'] += 1

def leading(ind):
    # Direct polynomial calculation of t^(2i) exp(-zt) Theta^i exp(zt)
    # for z=1. The polynomial is factored independently in the proof.
    z = {0:1}
    for i in range(ind):
        y = Counter()
        for k, v in z.items():
            y[k] += v*(k-2*i)**2
            y[k+1] += v*(2*k-4*i+1)
            y[k+2] += v
        z = +y if all(v >=0 for v in y.values()) else {k:v for k,v in y.items() if v}
        assert min(z)==1 and z[1]==prod((2*j-1)**2 for j in range(1,i+1))
        stats['highest frequencies'] += 1

if __name__ == "__main__":
    leading(100)
    for p,m,L in [(17,8,1), (31,14,2), (37,28,3), (47,31,5), (71,49,6),
                  (79,77,7), (89,44,7)]:
        for b,c in [(0,0),(1,0),(0,1),(9,4),(-3,6)]:
            harmonic(m,p,b,c,L)
    for p,m in [(257,187),(257,240),(521,490),(829,609),(1031,941),
                (2039,1797),(2039,2023)]:
        recurrence(m,p)
    for j in range(1,10):
        for a in (0,j,2*j):
            propagate([1+(i*i+7*i) % 23 for i in range(j)],
                      [(u*u+u+1)**5%97 for u in range(a)], j+2,32,101)
    print(dict(stats))
