# MathResearchLab experiment d6061b95-f308-469a-aac3-384bb806b3e4
# Certified Bessel curvature, tail constants, and signed second-term comparison
# sha256(code) = 440d5129e77b1c9ddc526ec36575d9022bee6ab3f077564c885f794a76b6314a
# parameters: {"n_max": 200}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
from math import isqrt
from time import monotonic
params = json.load(open(os.environ['MRL_PARAMS']))
start = monotonic()
N = params['n_max']
assert 14 <= N <= 200
D = 240
Q = 10**D

def ceildiv(a, b):
    return -((-a)//b)

class I:
    def __init__(self, lo, hi):
        assert lo <= hi
        self.lo, self.hi = lo, hi
    def __add__(self, other):
        b = enc(other)
        return I(self.lo+b.lo, self.hi+b.hi)
    __radd__ = __add__
    def __neg__(self):
        return I(-self.hi, -self.lo)
    def __sub__(self, other):
        return self + (-enc(other))
    def __rsub__(self, other):
        return enc(other) + (-self)
    def __mul__(self, other):
        b = enc(other)
        products = [i*j for i in (self.lo,self.hi) for j in (b.lo,b.hi)]
        return I(min(products)//Q, ceildiv(max(products),Q))
    __rmul__ = __mul__
    def __truediv__(self, other):
        b = enc(other)
        assert b.lo > 0 or b.hi < 0
        pairs = [(a*Q,d) for a in (self.lo,self.hi) for d in (b.lo,b.hi)]
        return I(min(a//d for a,d in pairs), max(ceildiv(a,d) for a,d in pairs))
    def __rtruediv__(self, other):
        return enc(other)/self
    def sqrt(self):
        assert self.lo >= 0
        return I(isqrt(self.lo*Q),isqrt(self.hi*Q)+1)
    def ln(self):
        assert self.lo > 0
        # Decimal.ln is correctly rounded to nearest. Its adjacent values enclose the exact log.
        with localcontext() as ctx:
            ctx.prec = 105
            low = Decimal(str(self.lo)+'e-'+str(D)).ln().next_minus()
            high = Decimal(str(self.hi)+'e-'+str(D)).ln().next_plus()
            a,b = low.as_integer_ratio()
            c,d = high.as_integer_ratio()
            return I(a*Q//b,ceildiv(c*Q,d))
    def out(self):
        with localcontext() as ctx:
            ctx.prec = 44
            ctx.rounding = ROUND_FLOOR
            a = str(Decimal(self.lo)/Decimal(Q))
            ctx.rounding = ROUND_CEILING
            b = str(Decimal(self.hi)/Decimal(Q))
        return [a,b]

def enc(x):
    return x if isinstance(x,I) else I(x*Q,x*Q)

def atan_inv(m):
    s = enc(0)
    power = m
    j = 0
    while True:
        den = (2*j+1)*power
        if den > Q:
            return s + I(-1,1)
        s += enc((-1)**j)/den
        power *= m*m
        j += 1

pi = 16*atan_inv(5)-4*atan_inv(239)
assert 31415926535*Q//10**10 < pi.lo <= pi.hi < 31415926536*Q//10**10

def positive_series(first, numerator, denominator):
    # Successive term ratios decrease. Once the ratio is <= 1/2, the tail after the current term is <= that term.
    term = total = first
    for j in range(1,4000):
        d = denominator(j)
        term = (term*numerator)/d
        total += term
        if term.hi <= 4 and 2*numerator.hi <= d*Q:
            return total + I(0,term.hi)
    raise ArithmeticError('series truncation limit')

def exp_pos(z):
    assert z.lo >= 0
    e = positive_series(enc(1),z/512,lambda j:j)
    for _ in range(9):
        e = e*e
    return e

def erf_sqrt(s):
    # Positive expansion of exp(s) * integral_0^1 exp(-s*t*t) dt.
    series = positive_series(enc(1),2*s,lambda j:2*j+1)
    return 2*(s/pi).sqrt()*series/exp_pos(s)

def i1(x):
    return positive_series(x/2,x*x/4,lambda j:j*(j+1))

def zeta_tail_constant():
    K = 2048
    partial = sum((1/(enc(k)*enc(k).sqrt()) for k in range(1,K+1)),enc(0))
    # Decreasing integrand gives the lower tail. Convexity on each unit interval centered at k gives the upper tail.
    lower = 2/enc(K+1).sqrt()
    upper = 2/(enc(2*K+1)/2).sqrt()
    z = partial + I(lower.lo,upper.hi)
    return z*z-1-1/enc(2).sqrt()

def coefficients(nmax):
    size = nmax+1
    s3, s5 = [0]*(size+1), [0]*(size+1)
    for d in range(1,size+1):
        for k in range(d,size+1,d):
            s3[k] += d**3
            s5[k] += d**5
    b = [1]
    for s in range(1,size+1):
        v = sum((504*s5[k]-240*(s-k-1)*s3[k])*b[s-k] for k in range(1,s+1))
        q,r = divmod(v,s)
        assert r == 0
        b.append(q)
    assert b[:5] == [1,744,196884,21493760,864299970]
    return b[1:]

def abs_upper(z):
    return max(abs(z.lo),abs(z.hi))

S = zeta_tail_constant()
c = coefficients(N)
M, envelopes, diagnostics = {}, {}, []
constant_at_10 = None
for n in range(1,N+1):
    if n > 14 and monotonic()-start > 90:
        break
    root = enc(n).sqrt()
    x = 4*pi*root
    bessel = i1(x)
    M[n] = 2*pi*bessel/root
    eta = c[n]/M[n]-1
    term2 = ((-1)**(n+1))*i1(x/2)/(2*bessel)
    erf_value = erf_sqrt(2*x)
    L = (1-3/(4*x))*erf_value + 3/(exp_pos(2*x)*(2*pi*x).sqrt())
    assert L.lo > (enc(92)/100).hi and L.hi <= Q
    H = (2*pi).sqrt()*x*x.sqrt()
    a, b = 1/exp_pos(x/2), 1/exp_pos(2*x/3)
    common = H*(a/(2*enc(2).sqrt()) + enc(25587)/10000*b)
    envelopes[n] = {'displayed':common/(enc(92)/100),'erf_refinement':common/L,'sharp':H*(a/8+S*b/2)/L}
    if n == 10:
        constant_at_10 = x*x*x*x*x.sqrt()*a
    same_sign = (eta.lo > 0 and term2.lo > 0) or (eta.hi < 0 and term2.hi < 0)
    mag_lower = max(eta.lo,-eta.hi,0)
    diagnostics.append({'n':n,'eta':eta.out(),'k2':term2.out(),'eta_minus_k2':(eta-term2).out(),'residual_over_k2':((eta-term2)/term2).out(),'same_sign_certified':same_sign,'eta_relative_width_below_1e-32':(eta.hi-eta.lo)*10**32 < mag_lower,'inside_envelope':{k:abs_upper(eta)<=v.lo for k,v in envelopes[n].items()},'erf_sqrt_2x':erf_value.out() if n<=14 else None})

curvatures = []
for n in range(1,13):
    dm = (M[n+1]*M[n+1]/(M[n]*M[n+2])).ln()
    margins = {}
    for key in envelopes[n]:
        ell = [-(1-envelopes[t][key]).ln() for t in range(n,n+3)]
        gap = dm-ell[0]-2*ell[1]-ell[2]
        margins[key] = {'gap':gap.out(),'positive':gap.lo>0,'epsilon':envelopes[n][key].out()}
    curvatures.append({'n':n,'D_M':dm.out(),'bounds':margins})

result = {'summary':f'Enclosed 12 discrete curvatures and signed relative errors through index {len(diagnostics)}. Boolean fields report the outcome of each check.','author_support':'proved_here','justification':'Integer interval arithmetic rounds outwards. Positive series have decreasing term ratios and an explicit geometric remainder. The log endpoints use correctly rounded Decimal logarithms with one outward neighbor. Exact coefficients come from coefficient comparison in E4 q dj/dq = -E6 j. The zeta tail is bracketed by integrals.','complete':len(diagnostics)==N,'S':S.out(),'S_le_5_1174':S.hi*10000<=51174*Q,'x_to_9_over_2_exp_minus_x_over_2_at_10':constant_at_10.out(),'below_2922':constant_at_10.hi<2922*Q,'curvatures':curvatures,'signed_diagnostics':diagnostics}
with open('result.json','w') as f:
    json.dump(result,f)
