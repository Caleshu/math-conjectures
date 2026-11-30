# MathResearchLab experiment 185f7793-073f-402f-ac21-c60f55aa85af
# A symbolic certificate distinguishing two proper-divisor conditions
# sha256(code) = a21b44fb04fedceee58485fab40fbd0ff4ff8081df0d378e1fca917560d7d03d
# parameters: {}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from sympy import Poly, symbols

params = json.load(open(os.environ["MRL_PARAMS"]))
x, y = symbols('x y')
d = 2 + x  # x and y range over nonnegative integers.

def sign_certificate(expr):
    polynomial = Poly(expr, x, y)
    if polynomial.is_zero:
        return 0, []
    coefficients = polynomial.coeffs()
    constant = polynomial.eval({x: 0, y: 0})
    if constant > 0 and all(c >= 0 for c in coefficients):
        sign = 1
    elif constant < 0 and all(c <= 0 for c in coefficients):
        sign = -1
    else:
        raise ValueError('Coefficient signs do not certify a strict sign')
    terms = [[list(powers), int(c)] for powers, c in polynomial.terms()]
    return sign, terms

# A polynomial that vanishes at the origin must not pass as strictly positive.
try:
    sign_certificate(x)
except ValueError:
    pass
else:
    raise AssertionError('Strict-sign sanity check failed')

rows = []
for label, q in [('q=0', 0), ('q=1', 1), ('q>=2', 2 + y)]:
    sign, terms = sign_certificate(d*q - d)
    rows.append({'case': label, 'N_minus_d_terms_in_x_y': terms,
                 'sign': sign, 'd_lt_N': sign > 0, 'd_ne_N': sign != 0})
disagreement = [r['case'] for r in rows if r['d_lt_N'] != r['d_ne_N']]
assert disagreement == ['q=0']
witness_d, witness_q = 2, 0
N = witness_d * witness_q
assert witness_d >= 2 and witness_d != N and not (witness_d < N)
result = {'summary': 'The guards disagree exactly in the zero-cofactor case.',
          'cases': rows, 'disagreement': disagreement,
          'unequal_divisor_witness': {'N': N, 'd': witness_d, 'q': witness_q},
          'matching_Lean_definition': 'unknown'}
with open('result.json', 'w') as out:
    json.dump(result, out)
