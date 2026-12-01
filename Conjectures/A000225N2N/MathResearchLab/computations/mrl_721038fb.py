# MathResearchLab experiment 721038fb-30d0-4d66-a1c7-525dcfdac02d
# Check the coincident endpoints at exponent zero
# sha256(code) = 7aaf5f40f86b53a263db11b88b1db93e99f5b1a68873b85dce0f8eab2e1685df
# parameters: {"exponent": 0}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from math import comb

params = json.load(open(os.environ["MRL_PARAMS"]))
assert params['exponent'] == 0

def divides(divisor, value):
    if divisor == 0:
        return value == 0
    return value % divisor == 0

def inspect(t):
    expansion = [comb(t, r) for r in range(t + 1)]
    difference = expansion.copy()
    difference[t] -= 1  # Subtract X^t.
    difference[0] -= 1  # Subtract 1, including when t = 0.
    return {
        'exponent': t,
        'difference_coefficients_low_to_high': difference,
        'polynomial_witnesses': [[r, c] for r, c in enumerate(difference) if not divides(t, c)],
        'interior_witnesses': [[r, expansion[r]] for r in range(1, t) if not divides(t, expansion[r])],
    }

assert divides(0, 0) and not divides(0, -1)
prime_control = inspect(3)
assert prime_control['difference_coefficients_low_to_high'] == [0, 3, 3, 0]
assert prime_control['polynomial_witnesses'] == prime_control['interior_witnesses'] == []
composite_control = inspect(4)
assert composite_control['polynomial_witnesses'] == composite_control['interior_witnesses'] == [[2, 6]]
finding = inspect(params['exponent'])
assert finding['polynomial_witnesses'] == [[0, -1]] and finding['interior_witnesses'] == []
with open('result.json', 'w') as output:
    json.dump({'summary': 'Degree zero witnesses the polynomial test at exponent zero. The interior test has no witness.', 'finding': finding, 'sanity_controls': [prime_control, composite_control]}, output)
