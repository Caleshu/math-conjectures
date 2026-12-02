# MathResearchLab experiment 46e10661-e43e-4098-a07e-250e28335d91
# Certified Rademacher partial sums and curvature comparisons
# sha256(code) = 48e02ef6c716eb69d8a0ee5d332a4b734b372d9b5454145aa44c4708f5876430
# parameters: {"n_max": 50, "cutoffs": [200, 1000]}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from hashlib import sha256
from math import gcd
from time import monotonic
from mpmath import iv

params = json.load(open(os.environ['MRL_PARAMS']))
start = monotonic()
iv.dps = 95
V = iv.mpf
one = V(1)
pi = iv.pi

def floor_endpoint(t):
    sign, man, exp, _ = t
    return ((-man if sign else man) << exp) if exp >= 0 else ((-man if sign else man) >> (-exp))

def endpoints(v):
    a, b = v._mpi_
    return floor_endpoint(a), -floor_endpoint((1-b[0], b[1], b[2], b[3]))

def box(v, digits=32):
    # [a,b] means the closed interval [a*10^-digits,b*10^-digits].
    return list(endpoints(v * 10**digits))

def upper_test(v, b):
    if v.b <= b.a:
        return 'verified'
    if v.a > b.b:
        return 'false'
    return 'unresolved'

def coeffs(last):
    d = last+1
    s1, s3 = [0]*(d+1), [0]*(d+1)
    for k in range(1,d+1):
        for j in range(k,d+1,k):
            s1[j] += k
            s3[j] += k**3
    e = [1]+[240*t for t in s3[1:]]
    def mul(a,b):
        return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(d+1)]
    inv = [1]
    for i in range(1,d+1):
        q,r = divmod(24*sum(s1[j]*inv[i-j] for j in range(1,i+1)),i)
        assert r == 0
        inv.append(q)
    return mul(mul(mul(e,e),e),inv)[1:]

def E(x):
    return (iv.exp(-x/2)/iv.sqrt(2) + 7*iv.sqrt(2*pi)*x*iv.sqrt(x)*iv.exp(-2*x/3)/2)/(1-3/(4*x))

# Reconstruct the coefficient operands for the new log comparisons and bind
# them to the digest in the supplied run. No repeat perfect-power search.
c = coeffs(1001)
digest = sha256(','.join(map(str,c)).encode('ascii')).hexdigest()
assert digest == '59a698072e604e50c6ffa85188af786a20af77e4d3cbdd34a0e9aa3c40b7f6cc'
L = 4096
z = sum((one/(j*iv.sqrt(j)) for j in range(1,L+1)),V(0))
# Lower tail by decreasing integral, upper by convex midpoint integral.
z += V([0,1])*(2/iv.sqrt(V(L)+one/2)-2/iv.sqrt(L+1))+2/iv.sqrt(L+1)
x2 = 4*pi*iv.sqrt(2)
quantities = [z**2-1-one/iv.sqrt(2), 4*pi/(1+iv.sqrt(16*pi**2+1))*(1-iv.exp(-8*pi**3)), E(x2), pi/8*(1-7/(8*pi*iv.sqrt(2))), 8*E(x2)]
checks = [upper_test(quantities[0],V('5.1174')), upper_test(V('0.92'),quantities[1]), upper_test(quantities[2],V('0.01373')), upper_test(V('0.3153'),quantities[3]), 'verified' if quantities[4].b < V('0.622').a else 'unresolved']
out = {'decimal_scale':32, 'coefficient_digest':digest, 'epsilon_used':'E from this response', 'constant_intervals_a_to_e':[box(y) for y in quantities], 'constant_status_a_to_e':checks}
violations, undecided = [], []
least_lower = None
for n in range(2,1000):
    D = iv.log(V(c[n+1]**2)/(c[n]*c[n+2]))
    err = E(4*pi*iv.sqrt(n))
    bound = pi/((n+2)*iv.sqrt(n+2))*(1-7/(8*pi*iv.sqrt(n)))-4*err/(1-err)
    slack = D-bound
    low,high = box(slack)
    if slack.b < 0:
        violations.append([n,low,high])
    elif slack.a <= 0:
        undecided.append([n,low,high])
    if least_lower is None or low < least_lower[0]:
        least_lower = [low,n,high]
out['curvature'] = {'range':[2,999], 'violations':violations, 'undecided':undecided, 'smallest_slack_lower_endpoint_with_index_and_upper':least_lower}

# Use integer fixed point for the real parts of roots of unity. Multiplying
# by the exact unit root preserves norm. Rounding the primitive root and each
# product contributes < 2/Q each in norm while the approximate norm is < 2.
# Induction gives complex error <= 6*j/Q at step j.
Q = 1 << 310

def cos_table(k):
    angle = 2*pi/k
    ab = [endpoints(v*Q) for v in (iv.cos(angle),iv.sin(angle))]
    assert all(b-a <= 2 for a,b in ab)
    # midpoint integer has coordinate error <= 1 at this scale.
    u,v = [(a+b)//2 for a,b in ab]
    r,s = Q,0
    vals = []
    for j in range(k):
        vals.append(r)
        r,s = (r*u-s*v)//Q,(s*u+r*v)//Q
    assert abs(r-Q)+abs(s) <= 10*k
    return vals

def bessel_weight(k,n):
    # (2*pi/sqrt(n))/k * I1(4*pi*sqrt(n)/k).  Positive series with
    # geometric tail once the successive-term ratio is below 1/2.
    a = fourpi2/(k*k)
    y = a*n
    term, total = one,one
    j = 0
    while True:
        j += 1
        term = term*y/(j*(j+1))
        if term.b < cutoff and y.b < (j+1)*(j+2)/2:
            return a*(total+V([0,2])*term)
        total += term

fourpi2, cutoff = 4*pi**2, V('1e-76').a
n_max = params['n_max']
limits = params['cutoffs']
assert 1 <= n_max <= 50 and limits == [200,1000]
sums = [V(0) for _ in range(n_max)]
out['partial_sums'] = {}
last = 0
for k in range(1,limits[-1]+1):
    if monotonic()-start > 102:
        break
    table = cos_table(k)
    hs = [h for h in range(k) if gcd(h,k)==1]
    inverses = [pow(h,-1,k) for h in hs]
    for n in range(1,n_max+1):
        scaled = sum(table[(n*h-b)%k] for h,b in zip(hs,inverses))
        radius = 6*k*len(hs)
        A = V([scaled-radius,scaled+radius])/Q
        if k == 1:
            assert A.a <= 1 <= A.b
        if k == 2:
            assert A.a <= (-1)**(n-1) <= A.b
        sums[n-1] += A*bessel_weight(k,n)
    last = k
    if k in limits:
        out['partial_sums'][str(k)] = [{'n':n,'c':str(c[n]),'sum':box(y),'sum_minus_c':box(y-c[n])} for n,y in enumerate(sums,1)]
out['last_completed_k'] = last
out['summary'] = f'Compared 998 exact-coefficient curvatures with the independently derived bound. Completed Kloosterman–Bessel partial sums through k={last} for n=1 through {n_max}.'
with open('result.json','w') as f:
    json.dump(out,f)
