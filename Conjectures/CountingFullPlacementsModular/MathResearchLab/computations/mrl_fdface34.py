# MathResearchLab experiment fdface34-225e-46ac-8947-03a627f4de0c
# Exhaust the million digit lifts at order 25 and independently count beyond them
# sha256(code) = 34ac351f9ce1aa8ccef0cf21a63e1465c725a104626a5c1298c275e2ad035eaa
# parameters: {"batch": 1000, "seconds": 65}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time
from itertools import permutations
from fractions import Fraction
import numpy as np

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()

def toroidal(f):
    n = len(f)
    return all(len({(z + sign*x) % n for x, z in enumerate(f)}) == n for sign in (-1, 0, 1))

base = {tuple((s*x+c) % 5 for x in range(5)) for s in (2, 3) for c in range(5)}
assert {f for f in permutations(range(5)) if toroidal(f)} == base
assert not toroidal(tuple(range(25)))
x = np.arange(25, dtype=np.int32)
a, b = x % 5, x // 5
weights = 10 ** np.arange(5, dtype=np.int32)
batch = int(params.get('batch', 1000))
checked = 0
for g in range(10):
    low = ((2 + g//5)*a + g%5) % 5
    for begin in range(0, 100000, batch):
        ranks = np.arange(begin, min(begin+batch, 100000), dtype=np.int32)
        digits = (ranks[:, None] // weights) % 10
        local = digits[:, a]
        f = low + 5*(((2 + local//5)*b + local%5) % 5)
        for sign in (-1, 0, 1):
            assert np.all(np.sort((f + sign*x) % 25, axis=1) == x)
        # Decode from the board itself. Distinct indices with successful round trips cannot collide.
        low_code = 5*((f[:, 1]-f[:, 0]) % 5 - 2) + f[:, 0] % 5
        intercepts = f[:, :5] // 5
        slopes = (f[:, 5:10] // 5 - intercepts) % 5
        recovered = (5*(slopes-2) + intercepts) @ weights
        assert np.all(low_code == g) and np.array_equal(recovered, ranks)
        checked += len(ranks)
assert checked == 10**6

# Independent scalar search. Fix f(0)=0 using output translations.
# At a valid leaf, descent modulo 5 with slope 2 or 3 means it is already counted:
# each same-residue fiber must itself be full by testing steps divisible by 5,
# and the exhaustive size-5 sanity check identifies every possible fiber.
size = 25
mask = (1 << size)-1
nodes = extra = 0
finished_first_values = []
deadline = start + min(105.0, float(params.get('seconds', 65)))

def left(bits):
    return ((bits << 1) & mask) | (bits >> (size-1))

def right(bits):
    return (bits >> 1) | ((bits & 1) << (size-1))

class Deadline(Exception):
    pass

def count_tail(row, used, up, down, could_be_two, could_be_three):
    global nodes, extra
    nodes += 1
    if nodes % 8192 == 0 and time.monotonic() >= deadline:
        raise Deadline
    if row == size:
        if not (could_be_two or could_be_three):
            extra += 1
        return
    available = mask & ~(used | up | down)
    while available:
        bit = available & -available
        available ^= bit
        z = bit.bit_length()-1
        count_tail(row+1, used|bit, left(up|bit), right(down|bit), could_be_two and (z-2*row)%5 == 0, could_be_three and (z-3*row)%5 == 0)

complete = False
try:
    # Reflection f -> -f exchanges first values z and 25-z, preserving the lift class.
    for z in range(2, 13):
        bit = 1 << z
        count_tail(2, 1|bit, left(left(1)|bit), right(right(1)|bit), z%5 == 2, z%5 == 3)
        finished_first_values.append(z)
    complete = True
except Deadline:
    pass
lower = checked + 50*extra
result = {'summary': 'All stratified indices checked. Unrestricted count ' + ('complete.' if complete else 'partial at the deadline.'), 'base_graphs_by_brute_force': len(base), 'valid_distinct_lifts': checked, 'permutation_tests': 3*checked, 'unrestricted_nodes': nodes, 'finished_normalized_first_values': finished_first_values, 'normalized_exterior_leaves_including_partial_branch': extra, 'T25_lower_bound': lower, 'ratio_lower_bound': str(Fraction(lower, checked)), 'T25_exact': lower if complete else None, 'ratio_exact': str(Fraction(lower, checked)) if complete else None}
with open('result.json', 'w') as out:
    json.dump(result, out)
