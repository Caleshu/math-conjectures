#!/usr/bin/env python3
"""Uniform certificate for one singleton and n doubled vertices.

Run python3 -B verify_moments.py [--first 10] [--last 49] [--rows].
No dependencies or external data. Python integers throughout.
"""
import argparse
from math import factorial


def insist(test, detail):
    if not test:
        raise ArithmeticError(detail)


def interval(p, w):
    """Product with [w]_q.  Zero-extend the old array on both sides."""
    y = p + [0]*(w-1)
    for i in range(w, len(y)):
        y[i] -= p[i-w]
    for i in range(1, len(y)):
        y[i] += y[i-1]
    return y


def remove_interval(p, w):
    """Exact polynomial quotient by [w]_q with a checked remainder."""
    y = p[:]
    for i in range(1, len(p)):
        y[i] -= p[i-1]
    for i in range(w, len(y)):
        y[i] += y[i-w]
    end = len(p)+1-w
    insist(end > 0 and not any(y[end:]), ("division", w))
    return y[:end]


def delta(p):
    return [a-b for a,b in zip(p+[0], [0]+p)]


def kernels(n):
    """Generate D_k and return the three signed differences for each k."""
    d = [1]
    for j in range(1, n+1):
        d = interval(d, 2*j-1)
    result = []
    mass = 0
    for k in range(n+1):
        m = n-k
        insist(len(d) == n*n-m+1 and min(d) >= 0, ("kernel", n,k))
        mass += sum(d)
        f = delta(d)
        result.append((f, [-a for a in f], [-a for a in delta(f)]))
        if m:
            d = interval(remove_interval(d, 2*m-1), 2*m)
    insist(mass*factorial(n) == factorial(2*n+1)//(2**n), ("mass",n))
    return result


def start(n, kernels_n, lo, hi):
    """Lower bounds before multiplying by the ordinary order polynomial."""
    arrays = [[0]*(n*n+2*n+3) for _ in range(3)]
    for k, row in enumerate(kernels_n):
        low, high = max(0, lo-k), min(hi, n-k)
        insist(low <= high, (n,k,lo,hi))
        shift = k+3*low
        span = 3*(high-low)
        pad = [0]*span
        for p, out in zip(row, arrays):
            pp = pad+p+pad
            insist(shift+len(p)+span <= len(out), "support")
            for i in range(len(p)+span):
                out[shift+i] += min(pp[i:i+span+1:3])
    return arrays


def step(f, j):
    """One paired-deletion lower bound, from j vertices to j+1.

    x = 3*g*g - j*(j+2).  Its mean is nonpositive.  Each candidate
    consists of an atom at x<=0 or a pair balancing x<0 against x>0.
    The row h is the sum of two translates of f before averaging.
    """
    negative, positive = [], []
    for g in range(j % 2, j+1, 2):
        x = 3*g*g - j*(j+2)
        (negative if x <= 0 else positive).append((g,x))
    out = [0]*(len(f)+2*j)
    a = [0]*(2*j) + f + [0]*(2*j)
    for t in range(len(out)):
        i = t+j  # index t-j in f with 2*j zeros at the left
        low = [(a[i-g]+a[i+g], x) for g,x in negative]
        best = min(z[0] for z in low)
        for h, y in positive:
            high = a[i-h]+a[i+h]
            # A convex combination cannot improve on both endpoints.
            if high < best:
                for val, x in low:
                    # Includes x=0 harmlessly. Python // rounds toward -infinity.
                    choice = (y*val-x*high)//(y-x)
                    if choice < best:
                        best = choice
        out[t] = best//2
    return out


def groups(n):
    """A covering partition of b=0,...,n. Both sides are checked directly."""
    width = (1 if n <= 27 else n//10 if n <= 31 else
             n//6 if n <= 37 else n//2+1)
    half = [(b, min(b+width-1, n//2)) for b in range(0, n//2+1, width)]
    second = [(max(n//2+1,n-y), n-x) for x,y in reversed(half)]
    intervals = half + [(x,y) for x,y in second if x<=y]
    insist([v for x,y in intervals for v in range(x,y+1)] == list(range(n+1)),
           ("coverage", n))
    return intervals


def certify(n, table, lo, hi):
    f = start(n, table, lo, hi)
    for j in range(1,n):
        f = [step(p,j) for p in f]
    L, minus_U, minus_V = f
    N = 2*n*n+n+3
    insist(all(len(p)==N for p in f), ("length", n))
    A = next((i for i,z in enumerate(L) if z<0), N)
    Z = next((i for i in range(N-1,-1,-1) if minus_U[i]<0), -1)
    for i in range(A+1,Z+1):
        insist(minus_V[i] >= 0, ("failed curvature",n,lo,hi,A,Z,i,minus_V[i]))
    ties = minus_V[A+1:Z+1].count(0)
    return A,Z,ties


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first", type=int, default=10)
    parser.add_argument("--last", type=int, default=49)
    parser.add_argument("--rows", action="store_true")
    parser.add_argument("--individual", action="store_true",
                        help="optional slower replay testing each b separately")
    args = parser.parse_args()
    if not (1 <= args.first <= args.last <= 49):
        parser.error("require 1 <= first <= last <= 49")
    print("n groups b_values max_width curvature_checks ties")
    if args.rows:
        print("# row n b_lo b_hi A Z ties")
    total = [0,0,0,0]
    for n in range(args.first,args.last+1):
        table = kernels(n)
        bands = [(b,b) for b in range(n+1)] if args.individual else groups(n)
        checks = zeros = widest = 0
        for lo,hi in bands:
            A,Z,ties = certify(n, table, lo, hi)
            if args.rows:
                print("row",n,lo,hi,A,Z,ties)
            checks += max(0,Z-A)
            widest = max(widest, Z-A)
            zeros += ties
        print(n,len(bands),n+1,widest,checks,zeros,flush=True)
        total = [x+y for x,y in zip(total, [len(bands),n+1,checks,zeros])]
    print("PASS: groups=%d b_values=%d curvature_checks=%d ties=%d" % tuple(total))


if __name__ == "__main__":
    main()
