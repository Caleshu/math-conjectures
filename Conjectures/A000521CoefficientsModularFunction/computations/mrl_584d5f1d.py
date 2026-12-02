# MathResearchLab experiment 584d5f1d-c127-4095-b217-09b1df720390
# Certified maximum relative to C-18b359 and the twelve curvature margins
# sha256(code) = 8f315a265f42a0b484e933ce03377f8377c9a09d8fcbddda965d769ce920a002
# parameters: {"n_max": 200}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from decimal import Decimal as D, getcontext
from fractions import Fraction as Q
params = json.load(open(os.environ['MRL_PARAMS']))
getcontext().prec = 100

class I:
    def __init__(self, lo, hi=None):
        self.l = D(lo)
        self.h = D(lo if hi is None else hi)
        assert self.l <= self.h
    def __add__(a,b):
        b = iv(b)
        return I((a.l+b.l).next_minus(), (a.h+b.h).next_plus())
    __radd__ = __add__
    def __neg__(a): return I(-a.h,-a.l)
    def __sub__(a,b): return a + (-iv(b))
    def __rsub__(a,b): return iv(b) + (-a)
    def __mul__(a,b):
        b = iv(b)
        ends = [u*v for u in (a.l,a.h) for v in (b.l,b.h)]
        return I(min(ends).next_minus(),max(ends).next_plus())
    __rmul__ = __mul__
    def __truediv__(a,b):
        b = iv(b)
        assert b.l*b.h > 0
        return a*I((1/b.h).next_minus(),(1/b.l).next_plus())
    def __rtruediv__(a,b): return iv(b)/a
    def root(a): return I(a.l.sqrt().next_minus(),a.h.sqrt().next_plus())
    def exp(a): return I(a.l.exp().next_minus(),a.h.exp().next_plus())
    def log(a): return I(a.l.ln().next_minus(),a.h.ln().next_plus())
    def absolute(a):
        low = D(0) if a.l <= 0 <= a.h else min(abs(a.l),abs(a.h))
        return I(low,max(abs(a.l),abs(a.h)))
    def pair(a): return [str(a.l),str(a.h)]

def iv(x): return x if isinstance(x,I) else I(x)

def atan_inv(k):
    terms = [Q((-1)**j,(2*j+1)*k**(2*j+1)) for j in range(87)]
    a = sum(terms[:-1],Q(0))
    b = a+terms[-1]
    return I((I(min(a,b).numerator)/min(a,b).denominator).l,(I(max(a,b).numerator)/max(a,b).denominator).h)

pi = 16*atan_inv(5)-4*atan_inv(239)
assert D('3.14159') < pi.l <= pi.h < D('3.14160')

# Euler transform of the alternating zeta series. Each forward difference
# (with sign chosen positive) is in [0,1] by the Laplace integral for j^(-3/2).
K = 120
diffs = [1/(I(j)*I(j).root()) for j in range(1,K+1)]
s = I(0)
for k in range(K):
    s += diffs[0]/(2**(k+1))
    diffs = [a-b for a,b in zip(diffs,diffs[1:])]
zeta = (s+I(0,(I(1)/(2**K)).h))/(1-1/I(2).root())
S = zeta*zeta-1-1/I(2).root()
assert 2 < zeta.l < zeta.h < 3

def i1(y):
    term = y/2
    total = term
    w = y*y/4
    for j in range(1,1000):
        term = term*w/(j*(j+1))
        total += term
        ratio = w/((j+1)*(j+2))
        if ratio.h < D('0.5') and term.h < total.l*D('1e-88'):
            tail = term*ratio/(1-ratio)
            return total+I(0,tail.h)
    raise ArithmeticError('Bessel tail did not converge')

known = [0,196884,21493760,864299970,20245856256,333202640600,4252023300096,44656994071935,401490886656000,3176440229784420,22567393309593600,146211911499519294]
N = int(params['n_max'])
assert 14 <= N <= 200
signed = params.get('eta_intervals')  # optional list of [lo,hi] decimal strings, starting at n=1
assert signed is None or len(signed) == N
bounds, logs, ratios = {}, {}, {}
for n in range(1,N+1):
    x = 4*pi*I(n).root()
    E = (2*pi).root()*x*x.root()*((-x/2).exp()/8+S*(-2*x/3).exp()/2)/(1-3/(4*x))
    assert 0 < E.l <= E.h < 1
    bounds[n] = E
    bessel = i1(x)
    M = 2*pi*bessel/I(n).root()
    if n <= 14: logs[n] = M.log()
    if signed is not None:
        eta = I(*signed[n-1])
        if n < len(known):
            independent = I(known[n])/M-1
            assert max(eta.l,independent.l) <= min(eta.h,independent.h)
        magnitude = eta.absolute()
    elif n < len(known):
        magnitude = (I(known[n])/M-1).absolute()
    else:
        # Separate moduli 2 and 3. For k>=4 use the positive divisor sum S
        # as an overestimate of its tail and exp(x/k)<=exp(x/4).
        upper = (i1(x/2)/2+2*i1(x/3)/3+x*S*(x/4).exp()/2)/bessel
        magnitude = I(0,upper.h)
    ratios[n] = magnitude/E

max_lo = max(a.l for a in ratios.values())
max_hi = max(a.h for a in ratios.values())
candidates = [n for n,a in ratios.items() if a.h >= max_lo]
rows = []
for n in range(1,13):
    curvature = 2*logs[n+1]-logs[n]-logs[n+2]
    # For |eta|<=E<1 the largest absolute log is -log(1-E).
    margin = curvature+(1-bounds[n]).log()+2*(1-bounds[n+1]).log()+(1-bounds[n+2]).log()
    rows.append({'n':n,'E':bounds[n].pair(),'D_M':curvature.pair(),'margin':margin.pair(),'positive':margin.l>0})
report = {'summary':'Directed enclosures for C-18b359, the finite maximum, and the twelve log-curvature margins.','author_support':'proved_here','justification':'Each decimal operation is widened by one representable neighbor. Positive Bessel tails are bounded geometrically. The maximum of the lower and upper endpoints encloses the maximum.','eta_input':'supplied signed intervals' if signed is not None else 'given coefficients through 11, modulus-separated upper bounds thereafter','max_ratio':[str(max_lo),str(max_hi)],'possible_maximizers':candidates,'unique_maximizer_certified':len(candidates)==1,'all_ratios_below_one':max_hi<1,'ratio_intervals':{str(n):v.pair() for n,v in ratios.items()},'curvature_rows':rows,'all_margins_positive':all(r['positive'] for r in rows)}
with open('result.json','w') as out: json.dump(report,out)
