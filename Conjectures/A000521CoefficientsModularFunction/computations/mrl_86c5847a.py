# MathResearchLab experiment 86c5847a-0c73-4185-8da2-7886974154bd
# Continuous curvature certificate and an oriented contour quadrature
# sha256(code) = 13bed506874689f7ce3ef58f2a188e3edd9a63cce0e0d34984c45e43be90fd4c
# parameters: {"odd_depth": 255}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, math
from fractions import Fraction as Q
import numpy as np
from numpy.polynomial.legendre import leggauss
params = json.load(open(os.environ['MRL_PARAMS']))

# Cover x=4*pi*sqrt(t) by [12,1260], using 3<pi<22/7.
# R=I0/I1 decreases, since (I1/I0)' is a positive variance.
# R=2/x+1/(4/x+1/(6/x+...)). At odd depth, deleting the
# positive tail gives a strict lower bound by alternating inversion.
depth = int(params['odd_depth'])
assert 3 <= depth <= 401 and depth%2 == 1
scale = 4
worst, worst_cell, failures = None, None, []
for left in range(12*scale,1260*scale):
    right = left+1
    a,b = 2*depth*scale,right
    for j in range(depth-1,0,-1):
        a,b = 2*j*scale*a+right*b,right*a
    # On the cell R(x)>=R(right/scale)>a/b. The threshold
    # H(x)=1+1/x+1/(2*x*x) is largest at the left endpoint.
    # Lower bound for (left/scale)^2*((a/b)^2-H(left/scale)).
    num = 2*left**2*(a*a-b*b)-(2*left*scale+scale**2)*b*b
    den = 2*scale**2*b*b
    if num <= 0: failures.append(left)
    # Round down to a rational grid to keep the raw certificate compact.
    slack = (num*10**12)//den
    if worst is None or slack < worst:
        worst,worst_cell = slack,[left,right]

# An independent rational lower bound for pi via Machin and alternating sums.
def atan_partial(k,count):
    return sum((Q((-1)**j,(2*j+1)*k**(2*j+1)) for j in range(count)),Q(0))
pi_lo = 16*atan_partial(5,10)-4*atan_partial(239,5)
pi_hi = 16*atan_partial(5,11)-4*atan_partial(239,4)
assert 3 < pi_lo < pi_hi < Q(22,7)
z = 2*pi_lo
term = total = Q(1)
for j in range(1,33):
    term = term*z/j
    total += term
exp_floor = total.numerator*10**8//total.denominator
constant_ok = Q(984)-total < Q(44851,100)

# T1 traverses the top from left to right. V traverses the right side
# downward and the left side upward. The infinite contour is clockwise.
# On the bottom at Im(z)=-H the modulus is <=exp(-2*pi*n*H).
# Thus the finite three-side integral differs from M by at most this
# number by the residue theorem. Gaussian quadrature itself is numerical.
def quadrature(n,order,height):
    nodes,weights = leggauss(order)
    y = 1/math.sqrt(n)
    left,right = complex(-.5,y),complex(.5,y)
    low_left,low_right = complex(-.5,-height),complex(.5,-height)
    def side(a,b):
        z = (a+b)/2+(b-a)*nodes/2
        return (b-a)*np.dot(weights,np.exp(2j*math.pi*(1/z-n*z)))/2
    top = side(left,right)
    sides = side(right,low_right)+side(low_left,left)
    return top,sides

def main_term(n):
    w = 4*math.pi**2*n
    term = total = 1.0
    for j in range(1,160):
        term *= w/(j*(j+1))
        total += term
        if term < 1e-18*total and j*(j+1)>w: break
    return 4*math.pi**2*total

def pair(z): return [float(z.real),float(z.imag)]
rows = []
for n in (1,5):
    height = 8
    m = main_term(n)
    results = []
    for order in (96,192):
        top,sides = quadrature(n,order,height)
        results.append({'order':order,'T1':pair(top),'V':pair(sides),'sum_minus_M':pair(top+sides-m),'relative_discrepancy':float(abs(top+sides-m)/m)})
    rows.append({'n':n,'M':m,'quadratures':results,'analytic_bottom_bound_expression':'exp(-2*pi*n*8)','within_numeric_tolerance':results[-1]['relative_discrepancy']<1e-10})
report = {'summary':'Exact rational curvature and exponential checks, with a separate floating-point diagnostic of the specified clockwise contour.','curvature':{'author_support':'proved_here','justification':'The Bessel recurrence gives the positive continued fraction. Odd truncation bounds R below. Monotonicity extends the right endpoint bound across each cell. The tested inequality R^2>1+1/x+1/(2*x^2) is equivalent to the curvature lemma.','cells':(1260-12)*scale,'all_positive':len(failures)==0,'failed_left_numerators':failures,'uniform_slack_lower_numerator':worst,'slack_denominator':10**12,'least_rounded_slack_cell_numerators':worst_cell,'cell_endpoint_denominator':scale},'constant':{'author_support':'proved_here','justification':'An even alternating partial sum bounds arctan(1/5) below and an odd one bounds arctan(1/239) above. The exponential series has a positive tail.','strict_inequality':constant_ok,'exp_lower_numerator':exp_floor,'exp_lower_denominator':10**8},'quadrature':{'author_support':'heuristic','justification':'Two Gaussian orders and an independent positive Bessel series check the numerical values. Analytically the residue of exp(2*pi*i*(1/z-n*z)) is 2*pi*i times the series for M/(4*pi^2), giving the positive sign after clockwise integration.','rows':rows}}
with open('result.json','w') as out: json.dump(report,out)
