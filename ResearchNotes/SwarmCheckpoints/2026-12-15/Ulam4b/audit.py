"""Independent arithmetic diagnostics for three-delay.md and four-delay.md.
No imports from the four proof checkers unless comparing tables or counts.
Use CPython 3.11+ with assertions enabled. No files are written.
"""
from array import array
from functools import lru_cache
from itertools import product


def greedy(b, bound):
    # Literal Ulam definition. Maintain all sums of distinct earlier terms.
    counts = array('I', [0]) * (bound+1)
    out = [4, b]
    counts[4+b] = 1
    for i in range(b+1, bound+1):
        if counts[i] != 1:
            continue
        for j in out:
            if j+i > bound:
                break
            counts[i+j] += 1
        out.append(i)
    return out


def word(b, size, fourth=False):
    # Stream contributions to future indices. No reads at negative indices.
    lags = [2, b+2, 2*b+2]
    if fourth:
        lags.append(2*b*b+b-2)
    x = bytearray(size+lags[-1])
    x[0] = 1
    for i in range(size):
        if x[i] == 1:
            for lag in lags:
                x[i+lag] += 1
        else:
            x[i] = 0
    del x[size:]
    return x


def literals():
    for b in range(5, 40, 2):
        exceptional = b & (b+1) == 0
        t = 2*b*b+b-2
        bound = 2*b+8*t if exceptional else 4500
        got = greedy(b, bound)
        evens = [4, 2*b+4, 4*b+4] + ([2*t] if exceptional else [])
        assert [i for i in got if i % 2 == 0] == evens, b
        f = word(b, (bound-b)//2+1, exceptional)
        assert [i for i in got if i % 2] == [b+2*i for i, v in enumerate(f) if v], b
    print("Literal greedy checks passed through 4T for exceptional b up to 31.", flush=True)


def symbolic_row(z, t, h, q):
    if not t:
        return z % 4 != (0 if q == 1 and z > h else 1)
    if t == 1:
        return z in (0, 1)
    s = t // 2
    for r in range(1+2*(t % 2)):
        a = z-r
        if a < 0 or a % 4 not in (0, 3):
            continue
        j = (a+1)//4
        if j <= s and not (j & (s-j)) and ((a % 4 == 0) == (2*j < s)):
            return True
    return False


def core():
    import core as binary
    from math import log2
    for h in (8, 16, 32, 64, 128, 256):
        b = h-1
        n = 2*b*b-2
        a = word(b, (2*h+2)*b+2)
        # Independent ordered integer convolution in a nonoverlapping radix.
        y = int.from_bytes(b''.join(int(v).to_bytes(3, 'little') for v in a[:n+1]), 'little')
        raw = (y*y).to_bytes(6*(n+1), 'little')
        value = lambda s: int.from_bytes(raw[3*s:3*s+3], 'little')
        assert [s for s in range(2*b+5, n+1) if value(s) in (2,3)] == [n]
        assert [p for p in range((n+1)//2) if a[p] and a[n-p]] == [h*h-3*h]
        for z in range(2*h):
            assert all(a[b*z+2*t] == symbolic_row(z, t, h, 1) for t in range(b))
        for w in range(1, 2*h-2):
            for r in {0, 1, h//2-2, h//2, h-3, h-2}:
                s = b*w+2*r
                if 2*b+5 <= s <= n:
                    assert binary.sample(int(log2(h)), w, r) == min(4, value(s))
    print("Independent ordered counts and unique exceptional pair agree.", flush=True)


def representative(h, q, r):
    R, s = divmod(r, h)
    if q > 33 and R >= 16:
        R = R-q+33 if q-R <= 8 else 16+R%2
    if h > 64 and s >= 32:
        s = s-h+64 if h-s <= 16 else 32+s%16
    return R*min(h,64)+s


def bands():
    import bands as proof
    # Compare the full tables against scalar recurrence, including both pumps.
    for h, q in product((4, 8, 16, 32, 64, 128, 256), (3, 5, 31, 33, 35, 37, 55)):
        b = h*q-1
        a = word(b, (2*h+16)*b)
        tab = proof.table(h, q)
        hh, qq = min(64,h), min(33,q)
        ref = proof.table(hh, qq)
        pos = [representative(h, q, t) for t in range(b+1)]
        for z in range(2*h-4, 2*h+14):
            row = a[b*z:b*z+2*b+2:2]
            assert row == tab[z], (h,q,z)
            rrow = ref[z-2*h+2*hh]
            assert all(row[t] == rrow[p] for t,p in enumerate(pos)), (h,q,z)
        assert all(a[b*z+2*t] == symbolic_row(z, t, h, q)
                   for z in (0, 1, h-1, h, h+1, 2*h-1, 2*h, 2*h+1)
                   for t in range(b+1))
        if h <= 64 or q <= 33:
            continue
        # Verify the candidate mapping with whole columns, not just row samples.
        A = [bytes(v[t] for v in tab.values()) for t in range(b)]
        B = [bytes(v[t] for v in ref.values()) for t in range(hh*qq-1)]
        for c, d in [(i*h, i*hh) for i in range(5)]+[(h*(q-i), hh*(qq-i)) for i in range(4)]:
            for e in range(-7,8):
                u, U = c+e, d+e
                if not 0 <= u < b:
                    continue
                for r,R in enumerate(pos[:-1]):
                    assert (u>r)==(U>R)
                    assert A[(r-u)%b] == B[(R-U)%len(B)], (h,q,u,r)
    print("Scalar rows, both repetitions and the corrected anchor lifts agree.",flush=True)


def erase(b, a, length):
    # Queue implementation independent of bit-parallel propagation.
    D = (0,2,b+2,2*b+2,2*b*b+b-2)
    T = D[-1]
    queue = array('I', (i for i, x in enumerate(a) if x))
    degree = bytearray(length-T)
    for i in queue:
        for x in D:
            v = i-x
            if 0 <= v < len(degree):
                degree[v] += 1
                if degree[v] == 4:
                    for y in D:
                        if not a[v+y]:
                            a[v+y] = 1
                            queue.append(v+y)
                            break
    assert all(a[4*T:5*T])


def phase():
    for b in (7, 15, 31, 63, 127, 255):
        t = 2*b*b+b-2
        L = t*(13 if b == 7 else 12)
        f = word(b, 4*L, True)
        for i in (0,L):
            erase(b, f[i:i+L], L)
        # No bit shifts. Stop when a second distinct smaller summand is found.
        P = [i for i in range(4*b+100) if f[i]]
        for s in range(t-b+1,4*L):
            found = 0
            for p in P:
                if 2*p >= s:
                    break
                if f[s-p]:
                    found += 1
                    if found == 2:
                        break
            assert found == 2, (b,s)
        print("Independent queue and pair counts passed for b", b, flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    literals()
    core()
    bands()
    phase()
