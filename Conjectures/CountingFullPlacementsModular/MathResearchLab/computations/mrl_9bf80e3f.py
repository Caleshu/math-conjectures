# MathResearchLab experiment 9bf80e3f-441d-40e9-961b-4665a83c3ac1
# Enclose the finite entropy bound and its gap above each supplied benchmark
# sha256(code) = 217c78afa386079a5bf3f51393508d4344132c89547578ef4ab99290b61a90a3
# parameters: {"dimensions": [2, 3], "n_max": 50, "benchmarks": {"2": {"5": 10, "7": 28, "11": 88, "13": 4524, "17": 140692, "19": 820496, "23": 128850048, "29": 605917055356, "31": 13404947681712}, "3": {"11": 264, "13": 624}}}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from decimal import Decimal, getcontext, ROUND_FLOOR, ROUND_CEILING
from math import gcd

params = json.load(open(os.environ['MRL_PARAMS']))
getcontext().prec = 70
scale = 10**25

def ceil_div(a, b):
    return -((-a) // b)

def log_interval(value):
    # Decimal.ln is correctly rounded. Its adjacent floats enclose the true log.
    x = Decimal(value).ln()
    low = int((x.next_minus() * scale).to_integral_value(rounding=ROUND_FLOOR)) - 1
    high = int((x.next_plus() * scale).to_integral_value(rounding=ROUND_CEILING)) + 1
    return low, high

def bound_interval(n, q, lines):
    log_low, log_high = log_interval(n)
    u_low = u_high = scale
    sum_low = sum_high = 0
    for j in range(1, 20001):
        numerator = (n - 1) * q * j
        denominator = n * (q * j + 1)
        u_low = u_low * numerator // denominator
        u_high = ceil_div(u_high * numerator, denominator)
        sum_low += u_low // j
        sum_high += ceil_div(u_high, j)
        tail = ceil_div(u_high * (n - 1), j + 1)
        if lines * tail <= scale // 10**14:
            low = lines * (log_low - sum_high - tail)
            high = lines * (log_high - sum_low)
            assert 0 <= high - low < scale // 10**12
            return low, high
    raise ArithmeticError('Truncation tolerance not reached')

def endpoints(pair):
    return [format(Decimal(x) / scale, 'f') for x in pair]

# Independent closed form for integral_0^1 log(1+s) ds.
san_low, san_high = bound_interval(2, 1, 1)
log2_low, log2_high = log_interval(2)
assert san_low <= 2 * log2_high - scale and san_high >= 2 * log2_low - scale

rows = []
missing = []
comparisons = 0
for d in params['dimensions']:
    q = (3**d - 3) // 2
    benchmarks = params['benchmarks'].get(str(d), {})
    for n in range(3, params['n_max'] + 1, 2):
        lines = n**(d - 1)
        low, high = bound_interval(n, q, lines)
        row = {'d': d, 'n': n, 'B_interval': endpoints((low, high))}
        if str(n) in benchmarks:
            count = int(benchmarks[str(n)])
            assert 0 < count <= n**lines
            c_low, c_high = log_interval(count)
            gap = (low - c_high, high - c_low)
            row.update(count=count, log_count_interval=endpoints((c_low, c_high)), gap_interval=endpoints(gap))
            row['comparison'] = 'bound above benchmark' if gap[0] >= 0 else ('bound below benchmark' if gap[1] < 0 else 'interval contains zero')
            comparisons += 1
        elif d == 2 and gcd(n, 6) == 1:
            missing.append(n)
            row['comparison'] = 'no benchmark supplied'
        rows.append(row)

result = {'summary': f'Enclosed {len(rows)} bounds and compared {comparisons} supplied counts.', 'rows': rows, 'admissible_d2_orders_without_benchmark': missing, 'closed_form_sanity_check': 'passed'}
with open('result.json', 'w') as out:
    json.dump(result, out)
