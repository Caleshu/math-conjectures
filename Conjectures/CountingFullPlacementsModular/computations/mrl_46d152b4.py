# MathResearchLab experiment 46d152b4-dd34-4d71-9475-71e3b635c96c
# Signed pair terms, finite-size fits, and the absolute-value obstruction
# sha256(code) = 40146d6f7fbdbc3373db1e0fb776a0ab01daa89113aa50a9f1b18f650dcc901b
# parameters: {"even_max": 200, "counts": {"2": {"11": 37851, "13": 1030367, "17": 1606008513, "19": 87656896891, "23": 452794797220965, "29": 541552703138974221087, "31": 75265368000033801802565}, "3": {"17": 140692, "19": 820496, "23": 128850048, "29": 605917055356, "31": 13404947681712}}}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import math
from collections import Counter
from fractions import Fraction
from itertools import combinations
import numpy as np

params = json.load(open(os.environ['MRL_PARAMS']))
counts = {int(r): {int(p): n for p, n in table.items()} for r, table in params['counts'].items()}
def ratio(p, r, n):
    return Fraction(n*p**((r-1)*p), p**math.comb(r, 2)*math.factorial(p)**r)

# Fit R/c-1 on 1/p and 1/p^2, with equal weight per prime and no intercept.
# Give residuals on the original R scale and sensitivity to deleting one prime.
fits = {}
for r, table in counts.items():
    primes = sorted(table)
    ratios = [ratio(p, r, table[p]) for p in primes]
    c = math.exp(-math.comb(r, 2)/2)
    x = np.array([[1/p, 1/p**2] for p in primes])
    obs = np.array([float(v) for v in ratios])
    y = obs/c-1
    coeff = np.linalg.lstsq(x, y, rcond=None)[0]
    def residual(ab):
        return obs-c*(1+x@ab)
    loo = []
    for i, p in enumerate(primes):
        keep = np.arange(len(primes)) != i
        ab = np.linalg.lstsq(x[keep], y[keep], rcond=None)[0]
        loo.append({'omitted': p, 'a': float(ab[0]), 'b': float(ab[1]), 'held_out_residual': float(residual(ab)[i])})
    fits[r] = {'c_fixed': c, 'a': float(coeff[0]), 'b': float(coeff[1]), 'rows': [{'p': p, 'input_N': table[p], 'R_exact': str(q), 'R': float(q), 'residual_observed_minus_fit': float(e)} for p, q, e in zip(primes, ratios, residual(coeff))], 'leave_one_out': loo}
# Also force a3=3a2, refitting b3 so the residual penalty is comparable.
primes3 = sorted(counts[3])
x1 = np.array([1/p for p in primes3])
x2 = x1*x1
obs3 = np.array([float(ratio(p, 3, counts[3][p])) for p in primes3])
c3 = fits[3]['c_fixed']
a_fixed = 3*fits[2]['a']
b_fixed = float(x2 @ (obs3/c3-1-a_fixed*x1)/(x2@x2))
constrained = obs3-c3*(1+a_fixed*x1+b_fixed*x2)
comparison = {'a3_minus_3a2': fits[3]['a']-a_fixed, 'a3_forced': a_fixed, 'b3_refit': b_fixed, 'forced_residuals_in_prime_order': constrained.tolist(), 'forced_RMSE': float(np.sqrt(np.mean(constrained**2))), 'free_RMSE': math.sqrt(sum(z['residual_observed_minus_fit']**2 for z in fits[3]['rows'])/len(primes3))}

# For F(t)=sum t^j/(j!)^2 and G=F^n, use FG'=nF'G.
# b[k]=(k!)^2 [t^k]G is an integer; this avoids floating coefficient extraction.
def rho(n):
    b = [1]
    for k in range(1, n//2+1):
        num = sum(((n+1)*j-k)*math.comb(k, j)**2*b[k-j] for j in range(1, k+1))
        q, rem = divmod(num, k)
        assert rem == 0 and q > 0
        b.append(q)
    return Fraction(b[-1], math.factorial(n))
assert rho(2) == 1 and rho(4) == Fraction(7, 6)

def tilted(t):
    weights = [1.0]
    for j in range(1, 60):
        weights.append(weights[-1]*t/j**2)
    total = sum(weights)
    mean = sum(j*w for j, w in enumerate(weights))/total
    variance = sum((j-mean)**2*w for j, w in enumerate(weights))/total
    return total, mean, variance
lo, hi = 0.0, 2.0
assert tilted(hi)[1] > 0.5
for _ in range(65):
    t = (lo+hi)/2
    if tilted(t)[1] < 0.5:
        lo = t
    else:
        hi = t
t = (lo+hi)/2
F, mean, var = tilted(t)
s = 2*math.sqrt(t)
kappa = math.log(F/s)
rho_rows = []
for n in range(2, min(200, params['even_max'])+1, 2):
    q = rho(n)
    rate = math.log(float(q))/n
    rho_rows.append({'n': n, 'rho_exact': str(q), 'log_rho_over_n': rate, 'rate_minus_kappa': rate-kappa})
tail = [z for z in rho_rows if z['n'] >= 50]
x = np.array([[1, 1/z['n'], 1/z['n']**2] for z in tail])
y = np.array([z['log_rho_over_n'] for z in tail])
ab = np.linalg.lstsq(x, y, rcond=None)[0]
rho_fit = {'range': [tail[0]['n'], tail[-1]['n']], 'model': 'A+B/n+C/n^2', 'coefficients': ab.tolist(), 'A_minus_kappa': float(ab[0])-kappa, 'max_abs_residual': float(np.max(np.abs(y-x@ab))), 's_minimizer_numeric': s, 'kappa_numeric': kappa}

# Count ordered sequences of k unordered pairs of classes by sorted degree
# sequence. Permuting the class labels preserves all outgoing multiplicities.
def falling(p, j):
    return math.prod(range(p-j+1, p+1))

def pair_rows(r, p, kmax):
    states = {(0,)*r: 1}
    partial = Fraction(0)
    rows = []
    for k in range(kmax+1):
        assert sum(states.values()) == math.comb(r, 2)**k
        prefactors = Fraction(0)
        for degrees, multiplicity in states.items():
            term = Fraction(multiplicity)
            for d in degrees:
                term *= Fraction(p**(2*d), falling(p, 2*d))
            prefactors += term
        coeff = Fraction((-1)**k*falling(p, 2*k), 2**k*math.factorial(k)*p**(2*k))*prefactors
        limit = Fraction((-math.comb(r, 2))**k, 2**k*math.factorial(k))
        if k == 1:
            assert coeff == -Fraction(math.comb(r, 2)*p, 2*(p-1))
        if r == 2:
            assert coeff == Fraction((-1)**k*p**(2*k), 2**k*math.factorial(k)*falling(p, 2*k))
        partial += coeff
        rows.append({'k': k, 'signed_coefficient': str(coeff), 'fixed_k_limit': str(limit), 'partial_sum_numeric': float(partial)})
        if k < kmax:
            nxt = Counter()
            for degrees, multiplicity in states.items():
                for i, j in combinations(range(r), 2):
                    child = list(degrees)
                    child[i] += 1
                    child[j] += 1
                    nxt[tuple(sorted(child))] += multiplicity
            states = nxt
    return rows
pair_data = [{'r': r, 'p': p, 'sum_of_fixed_k_limits': math.exp(-math.comb(r, 2)/2), 'terms': pair_rows(r, p, 8 if r == 2 else 5)} for r in (2, 3, 7) for p in (31, 101, 1009)]

with open('result.json', 'w') as f:
    json.dump({'summary': 'Exact rational ratios, even-order moments, and signed pair coefficients. The least-squares fits and saddle estimates are numerical. The input counts are supplied data.', 'fits': fits, 'first_order_comparison': comparison, 'rho_fit': rho_fit, 'rho': rho_rows, 'disjoint_pair_sector': pair_data, 'sanity': ['rho(2)=1 and rho(4)=7/6', 'pair multiplicities sum to binom(r,2)^k', 'r=2 coefficients agree with the closed form']}, f)
