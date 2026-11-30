# MathResearchLab experiment eb269470-b3b5-42fb-8236-c6444374bd28
# Check the identities certifying the sharp cofactor minimum
# sha256(code) = 4e0c8f8cb7f44671eff2e5882cf219e8ada279d67aef407a4af590b0ebca410e
# parameters: {}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import sympy as sp

params = json.load(open(os.environ["MRL_PARAMS"]))
a, b, x, y = sp.symbols('a b x y')
# a = 2^(h-1), b = 2^d, x = 2^j, y = 2^k, and 2^L = 4a^2.
candidate = 4*a**2 - 1 - x - y
excess = candidate - (b + 1)*(a - 1)
small_gap_decomposition = (a**2 - x) + (2*a**2 - y) + (a - 1)*(a - b)
# When d = h, b = 2a and y = 2ax.
half_gap_excess = excess.subs({b: 2*a, y: 2*a*x})
half_gap_decomposition = (2*a + 1)*(a - x)
residuals = {
    'd_less_than_h': sp.expand(excess - small_gap_decomposition),
    'd_equals_h': sp.expand(half_gap_excess - half_gap_decomposition),
    'attaining_pair': sp.expand(half_gap_excess.subs(x, a)),
}
# Changing the proposed lower bound from a-1 to a must break it at the attaining pair.
stronger_bound_residual = sp.expand((candidate - (b + 1)*a).subs({b: 2*a, y: 2*a*x}).subs(x, a))
assert stronger_bound_residual == -2*a - 1
passed = all(value == 0 for value in residuals.values())
result = {
    'summary': 'Both identities and equality verified.' if passed else 'A certificate identity failed.',
    'polynomial_residuals': {name: str(value) for name, value in residuals.items()},
    'excess_at_attaining_pair_for_bound_one_larger': str(stronger_bound_residual),
    'all_checks_passed': passed,
}
with open('result.json', 'w') as output:
    json.dump(result, output)
