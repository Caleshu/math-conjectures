# MathResearchLab experiment 7fede6db-118d-4db2-baea-f66faa1e1b4d
# Independent finite check using Eisenstein series division
# sha256(code) = b83b9755ccdbbe60f44a34dcfbe90bdacf06a348438a200300c57c1f0d9edea2
# parameters: {"n_min": 1001, "n_max": 2400}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from math import isqrt
params = json.load(open(os.environ["MRL_PARAMS"]))
first = params['n_min']
last = params['n_max']
assert 0 <= first <= last <= 4000 and last >= 3
# Recover Delta modulo 4 after the exact division by 1728.
modulus = 4 * 1728
degree = last + 2

def eisenstein(weight, scale):
    values = [0] * (degree + 1)
    values[0] = 1
    for d in range(1, degree + 1):
        contribution = scale * pow(d, weight - 1, modulus) % modulus
        for h in range(d, degree + 1, d):
            values[h] += contribution
    return [v % modulus for v in values]

def multiply(a, b):
    return [sum(a[i] * b[h-i] for i in range(h + 1)) % modulus
            for h in range(degree + 1)]

e4 = eisenstein(4, 240)
e6 = eisenstein(6, -504)
cube = multiply(multiply(e4, e4), e4)
square = multiply(e6, e6)
difference = [(a - b) % modulus for a, b in zip(cube, square)]
assert all(v % 1728 == 0 for v in difference)
delta = [v // 1728 for v in difference]
assert delta[:4] == [0, 1, 0, 0]  # Delta = q - 24q^2 + 252q^3 + ...
# H = q*j satisfies (Delta/q)*H = E4^3. The divisor has unit constant term.
tail = [(j - 1, v) for j, v in enumerate(delta) if j >= 2 and v]
H = []
for h in range(last + 2):
    value = cube[h]
    for shift, coefficient in tail:
        if shift > h:
            break
        value -= coefficient * H[h - shift]
    H.append(value % 4)
assert H[:5] == [v % 4 for v in (1, 744, 196884, 21493760, 864299970)]

counts = [0] * (last + 1)
for y in range(1, isqrt(last // 2) + 1, 2):
    for x in range(1, isqrt(last - 2*y*y) + 1, 2):
        counts[x*x + 2*y*y] += 1
assert counts[3] == 1
rows = [{'n': n, 'coefficient_mod_4': H[n+1], 'positive_odd_pairs': counts[n]}
        for n in range(first, last + 1) if n % 8 == 3]
mismatches = [r for r in rows if r['coefficient_mod_4'] != 2*r['positive_odd_pairs'] % 4]
family = []
n = 3
while n <= last:
    if n >= first:
        family.append({'n': n, 'coefficient_mod_4': H[n+1], 'positive_odd_pairs': counts[n]})
    n *= 25
result = {'summary': f'Checked {len(rows)} indices; {len(mismatches)} mismatches.',
          'range': [first, last], 'family_rows': family, 'mismatches': mismatches,
          'rows': rows, 'sanity_checks_passed': True}
with open('result.json', 'w') as out:
    json.dump(result, out)
