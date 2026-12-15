"""Local verification and extra arithmetic diagnostics for inverse-degree.md.

Use Python with assertions enabled. The finite transition test uses no solver.
"""
from itertools import product


def R(x):
    a, b, c = x, x << 1, x << 2
    return (a ^ b ^ c) & ~((a & b) | (b & c) | (c & a))


def E(x, y):
    # x is the preceding row in time, y is the next row in k.
    return (R(x) & ~y) | (y & ~(x | (x << 1) | (x << 2)))


def shapes(mask):
    p = [mask]
    for _ in range(6):
        p.append(R(p[-1]))
    return p


def low():
    p = shapes(5)
    initial = [5, 0, 0, (1 << 1) | (1 << 7),
               sum(1 << j for j in [1, 2, 3, 7, 8, 9])]
    def A(k, t):
        if t < 0:
            return 0
        q = ((t == 3 or (t == 4 and k % 2 == 0)))
        return (p[t] if (k & t) == t else 0) ^ (p[t-1] << 1 if q else 0)
    for t in range(5):
        assert A(0, t) == initial[t]
        for k in range(8):
            assert A(k, t) == E(A(k, t-1), A(k+1, t))


def transitions():
    count = 0
    for c in range(1, 5):
        s = 2+c
        # At the tested position 2s only 0 through 2s can contribute.
        for seed in range(1 << (2*s+1)):
            if (seed & 0x5555) and (seed & 0xAAAA):
                continue
            if any(seed & (seed << j) for j in range(1, 6)):
                continue
            p = shapes(seed)
            for a, b, d, u in product((0, 1), repeat=4):
                e = d * (1-a)
                main = ((a, a, a, a, b),
                        (0, a, 0, a, 0),
                        (0, 0, a, a, 0),
                        (0, 0, 0, a, 0),
                        (b, b, b, b, b^a))
                extra = ((d, 0, d, 0, 0),
                         (0, e, e, 0, 0),
                         (0, 0, e, 0, 0),
                         (u, u, u, u^e, u^e),
                         (u, 0, u, 0, u^e))
                def A(i, k):
                    return ((main[i][k]*p[i+2])
                            ^ (extra[i][k]*(p[i+1] << 1)))
                for k in range(4):
                    diff = A(c, k) ^ E(A(c-1, k), A(c, k+1))
                    assert not (diff & (1 << (2*s))), (seed, c, k, a, b, d, u)
                    count += 1
    return count


def degrees(m):
    # Direct expansion of d_r(j) in the binomial basis.
    d = {0}
    for r in range(1, 2**m+1):
        if not r & (r-1):
            assert max(d) == (r.bit_length()-1)*r
        new = set()
        for i in d:
            new ^= {i+1}
            new ^= {(i | r)+1}
        d = new


if __name__ == '__main__':
    low()
    print('Local transitions', transitions())
    degrees(10)
    print('Degree diagnostics through r=1024')
