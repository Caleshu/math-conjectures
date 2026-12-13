"""Small exact checks for the companion Erdős 850 draft, using only Python 3.

No interval scan. The inputs are identities, residue classes, and published
pairs from saajidchowdhury/erdos-850, commit 6a8d9b11e92f, hits/gaptwo.csv.
"""
from functools import lru_cache
from math import gcd, isqrt, prod
from itertools import product

@lru_cache(None)
def factor(n):
    assert n >= 1
    r = n
    f = {}
    p = 2
    while p * p <= r:
        while r % p == 0:
            f[p] = f.get(p, 0) + 1
            r //= p
        p = 3 if p == 2 else p + 2
    if r > 1:
        f[r] = 1
    assert prod(p**e for p, e in f.items()) == n
    return f

def rad(n):
    return prod(factor(n))

def exponent(x, y):
    f, g = factor(x), factor(y)
    assert f.keys() == g.keys()
    return gcd(*(abs(f[p] - g[p]) for p in f))

def valuation(x, p):
    if x == 0:
        return float('inf')
    v = 0
    while x % p == 0:
        v += 1
        x //= p
    return v

def normal_form(x, y):
    """Check identities on examples, only testing supports that actually match."""
    assert 1 < x < y and (x-y)%2 == 0
    g = gcd(2, x)
    gg = [gcd(x+i, y+i) for i in range(3)]
    A = [(y+i)//gg[i] for i in range(3)]
    B = [(x+i)//gg[i] for i in range(3)]
    G = prod(gg)//g
    M, rem = divmod(y-x, G)
    assert rem == 0
    N, P = prod(B), prod(A)
    assert gcd(M, N*P) == 1
    for m, z, U, V, L in ((x+1, M, A, B, N), (y+1, -M, B, A, P)):
        H, K = L+2*z//g, g*L-z
        assert U[0]*V[1]*V[2] == L+z*m*(m+1)//g
        assert U[2]*V[0]*V[1] == L+z*m*(m-1)//g
        assert g*U[1]*V[0]*V[2] == K+z*m*m
        assert gg[1]*gg[2]*H == gg[0]*V[0]**2*(m+2) + 2*U[0]
        assert gg[0]*gg[1]*H == gg[2]*V[2]**2*(m-2) + 2*U[2]
        assert gg[0]*gg[2]//g*K == gg[1]**2*V[1]**3 - U[1]
        budgets = (gg[0]//g*(m+2), gg[1]**2, gg[2]//g*(m-2))
        endpoint_product = 1
        for i in range(3):
            if rad(x+i) != rad(y+i):
                continue
            if i == 1:
                assert K % rad(U[i]) == 0
            else:
                assert 2*H % rad(U[i]) == 0
                endpoint_product *= gcd(U[i], budgets[i])
            for p, u in factor(U[i]).items():
                ell = valuation(budgets[i], p)
                h = valuation(K if i == 1 else H, p)
                assert h >= min(ell, u) and (ell == u or h == min(ell, u))
        assert H % endpoint_product == 0

def pair(x, y, h):
    assert 0 < x < y and h in (1, 2)
    a, b = x + h, y + h
    assert rad(x) == rad(y) and rad(a) == rad(b)
    assert gcd(exponent(x, y), exponent(a, b)) == 1
    product = x * a * y * b
    assert isqrt(product)**2 != product
    for lo, hi in ((x, y), (a, b)):
        g = gcd(lo, hi)
        A, B = hi // g, lo // g
        assert g * (A - B) == y - x and g % rad(A * B) == 0

def chi2(z):
    assert z % 2 == 1
    return 1 if z % 8 in (1, 7) else -1

def minus(z):
    return 1 if z % 4 == 1 else -1

def allowed(x, y):
    return (minus(y + 2) * chi2(y + 2) * chi2(x)
            == (-1)**(((x - 1)//2)*((y + 1)//2)))

classes = (1, 3, 5, 7)
table = [tuple(y for y in classes if allowed(x, y)) for x in classes]
assert table == [(1, 7), (1, 3), (3, 5), (5, 7)]
for x in classes:
    for y in classes:
        assert (allowed(x, y) and allowed(y, x)) == (x == y)
print('Odd endpoints, one cross reciprocity test', table)

# In the flipped even case apply both laws to each cross pair.
# beta is the parity of the 2-adic valuation removed.
def cross(m, beta, change, oddpart):
    # m is an odd center. The odd part of n+change has Jacobi
    # symbols (-change / oddpart) and (change * 2^beta / m).
    assert m % 2 and change in (-1, 1)
    left = 1 if change == -1 else minus(oddpart)
    right = (1 if change == 1 else minus(m)) * chi2(m)**beta
    return left * right == (-1)**(((m - 1)//2)*((oddpart - 1)//2))

survivors = set()
for m, n, A, D, a, b in product((1, 5), (3, 7), (1, 3), (1, 3), (0, 1), (0, 1)):
    C = (n - 1)//2
    B = (m + 1)//2
    if (cross(m, 1, -1, C) and cross(n, 1, 1, B)
        and cross(n, a, -1, A) and cross(m, b, 1, D)):
        survivors.add((m, n, A, D))
assert survivors == {(1, 7, 3, 1)}
print('Flipped centers and odd parts modulo 8, 8, 4, 4', survivors)

# Sanity checks for the two Chebyshev recurrences used in the Pell proof.
for z in (2, 3, 5, 9, 32, 101):
    U, T = [0, 1], [1, z]
    for k in range(2, 50):
        U.append(2*z*U[-1] - U[-2])
        T.append(2*z*T[-1] - T[-2])
        assert T[k]**2 - 1 == (z*z - 1) * U[k]**2
        assert (U[k] - k*z**(k - 1)) % (z*z - 1) == 0
        if k % 2:
            i = k // 2
            f, g = U[i+1] - U[i], U[i+1] + U[i]
            assert f > 1 and gcd(f, g) == 1 and f*g == U[k]
print('Pell recurrence checks passed')


# Signed-polynomial identities for the two integral ratios case.
# These sample parameters need not give any matches.
for k, eps in ((6, 1), (7, 1), (8, -1), (9, -1), (15, 1),
               (26, 1), (28, -1), (126, 1), (128, -1)):
    t = k + eps
    assert len(factor(t)) == 1
    z = 1 + eps*k
    for r in range(2, 41, 1 if eps == 1 else 2):
        S = (z**r-1)//(z-1)
        W = eps*(S-1)
        X = W - (eps == -1)
        assert (1+k*(X+1), 1+k*X)[eps == -1] == t**r
        P = (1+k*(X+1), 1+k*X)[eps == 1]
        assert P == z**r-z+1
        assert gcd(P, z-2) == gcd(2**r-1, z-2)
        if r % 6 == 2:
            f = z*z-z+1
            assert P % f == 0 and gcd(f, z-2) in (1, 3) and f % 9 != 0
        for c in (-1, 2):
            delta = r+c-1
            U, V = W+eps*c, t**r*W+eps*c
            assert U in (X-1, X+2) and V-U == k*X*(X+1)
            assert (2*gcd(delta, k)) % gcd(U, V) == 0
            if delta % 4 and U % 2 == 0:
                assert U%4 == V%4 == 2
# Test the two norm identities and real parts modulo an odd prime.
for u, v, w, k in ((5, 3, 7, 6), (7, 12, 4, 12), (-13, 23, 29, 44)):
    assert (w*u-v)*(w*u+v) == w*w*(u*u+k)-(v*v+k*w*w)
for F, s, v, w, h in ((1, 4, 21, 16, 9), (3, 0, 13, 8, 7), (7, 4, 1, -8, 27)):
    def norm_beta(x, y):
        return x*x+x*y+(2**F)*y*y
    assert ((h*s-v*w)*(h*s+v*w+h*v)
            == h*h*norm_beta(s, v)-v*v*norm_beta(w, h))
    assert (h*(s*w+s*h+(2**F)*v*h)-v*norm_beta(w, h) == (h*s-v*w)*(w+h))
for q in (3, 5, 7, 11, 13, 17, 19):
    u, v = 1, 0
    for r in range(1, 100):
        u, v = (u-v)%q, (u+v)%q
        if r%2:
            assert u*v % q
print('Signed polynomial, valuation, and norm identities passed')

additional = [[10,160],
              [12,54],
              [18,48],
              [22,484],
              [40,250],
              [54,96],
              [78,1248],
              [150,720],
              [150,2430],
              [544,9826],
              [720,2430],
              [4350,167040],
              [4788,1915998],
              [8670,146880],
              [241668,12583998]]
doubled = []
for k in range(2, 23):
    u, v = 2**k - 2, 2**k * (2**k - 2)
    pair(u, v, 1)
    normal_form(u, v)
    assert rad(u+2) != rad(v+2)
    z = u + 1
    assert v+1 == z*z
    assert 2*(2*v+1) - (2*z+1)*(2*u+1) == -1
    doubled.append([2*u, 2*v])
pair(75, 1215, 1)
normal_form(75, 1215)
normal_form(74, 1214)
normal_form(23, 35)
assert gcd(77, 1217) == gcd(151, 2431) == 1
catalogue = doubled + additional
assert len({tuple(t) for t in catalogue}) == len(catalogue) == 36
for x, y in catalogue:
    pair(x, y, 2)
    normal_form(x, y)
    assert rad(x+1) != rad(y+1)
    assert ((x-y)%4 == 0) == (rad(x//2) == rad(y//2)
                              and rad(x//2+1) == rad(y//2+1))
print('Checked 36 published gap-two pairs and 22 Benelux examples')


for a in (2,3,4,7,8,15,19,31,63,127,220):
    t = [1, a]
    for i in range(2,100):
        t.append(2*a*t[-1]-t[-2])
    for ell in (3,5,7,11,13,17,19,23,29,31):
        E = 1+2*sum(t[1:(ell+1)//2])
        assert E > ell and t[ell]-1 == (a-1)*E*E
        assert (t[3*ell]-1) % (t[ell]-1) == 0
        if ell >= 5 and a%ell == 1:
            assert E%(ell*ell) == ell
    if (a+1)&a == 0 and a >= 3:
        assert (2*a+1)%8 == 7
print('Chebyshev identities for the three square positions passed')

def binary_sqrt2_floor(n):
    """Compute floor(2**n * sqrt(2)). Check BOTH bounding squares at each step."""
    target = 2 << (2*n)
    if n <= 4096:
        return isqrt(target)
    m = n//2 + 4
    s = binary_sqrt2_floor(m)
    # A scaled Newton step for z -> z*(6-z*z)/4, followed by an exact check.
    a = (s*((6 << (2*m)) - s*s)) >> (3*m+2-n)
    remainder = target - a*a
    if remainder >= 2*a+1:
        remainder -= 2*a+1
        a += 1
    assert 0 <= remainder < 2*a+1
    return a

def two_prime_obstruction():
    """Check the digit and exponent computations in §5, independently of any x,y range."""
    from hashlib import sha256
    from math import comb
    # Check examples of the integral polynomial identity by exact convolution.
    for h in (1, 2, 3, 5, 6, 11, 19, 32):
        Q = 4**h
        coef = [Q] + [(-1)**(i-1)*2*(comb(2*i-2,i-1)//i)*4**(h-i)
                      for i in range(1,h+1)]
        assert sum(c*(-1)**i for i,c in enumerate(coef)) == comb(2*h,h)
        for i in range(h+1):
            assert sum(coef[j]*coef[i-j] for j in range(i+1)) == (Q*Q if i<=1 else 0)
    assert 1+(4*2518+3)+2519*(2*2518+17) < 12738584
    # One 13,000,001-bit integer. The prefix includes the leading 1.
    bits = bin(binary_sqrt2_floor(13000000))[2:]
    assert len(bits) == 13000001
    assert int(bits[:16001],2) == isqrt(2 << 32000)
    for bit in ('0','1'):
        assert bit*16 not in bits[:16001]
    assert '0'*24 not in bits
    digest = sha256(bits.encode('ascii')).hexdigest()
    assert digest == '8cf41f54903fa9ade53e7cf4d5f031158e2c78fd25316a19b1edc8651adb5245'
    print('Verified sqrt(2) binary runs, SHA-256', digest)
    for d0 in range(1,55):
        L = isqrt(8 << (2*d0))
        B, rem = divmod((8 << (2*d0)) - L*L + 1, 8)
        if rem or B <= 1:
            continue
        for sign in (-1,1):
            u, r = divmod(L-3*sign,4)
            assert r or u < 15 or u < 5*B or u % B
    print('Equation (7) eliminated for the remaining 54 exponents and both signs')

two_prime_obstruction()


qs = [q for q in range(1,26) if len(factor(2**q + 1)) >= 3]
assert qs == [14,15,18,21,22,24,25]
assert factor(2**14-2) == {2:1, 8191:1}
for q in qs[1:]:
    for p in factor(2**q+1):
        assert q-max(valuation(p-1,2), valuation(p+1,2)) >= 13
print('Power-of-two multiplier checks passed')


for n0 in range(2,400):
    L=isqrt(1<<n0)
    B,rem=divmod((1<<n0)-L*L+1,8)
    if rem or B<2: continue
    for c in (-3,-1,1,3):
        u,rem=divmod(L-c,4)
        assert rem or u < 5*B or u%B
print('Power-of-two checks from Bauer and Bennett passed')

print('All checks passed. No search interval or full solution is asserted.')
