# MathResearchLab experiment 7bfbf9a1-aa3c-47ab-a3e5-2064c09d0801
# Audit the Lean predicate at one and check the proposed Fermat divisors
# sha256(code) = a83c8f4aac421f2ab3f10adad366bef0b39bb83156859a3b4fc39c586ec23081
# parameters: {}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from pathlib import Path
import re
import subprocess
import time

params = json.load(open(os.environ['MRL_PARAMS']))
root = Path.cwd().resolve()
name = 'OMA.S_oeis_a000225.AllComposite'
module = 'OMAStatements.S_oeis_a000225'

def value(m, j, k):
    return (1 << (m + 1)) - (1 << j) - (1 << k) - 1

pairs = [(j, k, value(1, j, k)) for k in range(2) for j in range(k)]
assert pairs == [(0, 1, 0)] and (1 << 1) - 1 == 1
assert value(3, 2, 3) == 3 and value(7, 6, 7) == 63
small = {'m': 1, 'pairs_j_k_N': pairs, 'rhs_exponent': 1, 'rhs': True,
         'all_standard_composite': False, 'all_nonprime': True,
         'author_support': 'proved_here',
         'justification': 'The sole value is zero. Every product of two natural numbers at least two is at least four, and every prime is at least two.'}

rows = []
for n in range(3, 11):
    m = (1 << n) - 1
    powers = [1 << i for i in range(m + 2)]
    by_r = [0] * n
    failures = 0
    first_failure = None
    for gap in range(1, m + 1):
        r = (gap & -gap).bit_length() - 1
        divisor = (1 << (1 << r)) + 1
        for j in range(m - gap + 1):
            k = j + gap
            candidate = powers[m + 1] - powers[j] - powers[k] - 1
            by_r[r] += 1
            if not (1 < divisor < candidate and candidate % divisor == 0):
                failures += 1
                if first_failure is None:
                    first_failure = {'j': j, 'k': k, 'N': candidate, 'F': divisor}
    assert sum(by_r) == m * (m + 1) // 2
    rows.append({'n': n, 'm': m, 'pairs_by_r_starting_at_zero': by_r,
                 'failure_count': failures, 'first_failure': first_failure})

# Python is guaranteed by the contract. Lean and the project are optional inputs.
# Use a bundled compiler and compiled modules only. No installation or build.
header = 'import ' + module + '\nset_option pp.fullNames true\n'
print_cmd = '#print ' + name + '\n'
decide_cmd = '#eval decide (' + name + ' 1)\n'
audit = {'direct_lean_input': header + print_cmd + decide_cmd, 'decide_value': None,
         'source_files': [], 'compiler_transcripts': []}
compilers = []
lib_roots = set()
module_found = False
scan_deadline = time.monotonic() + 8
for directory, dirs, files in os.walk(root, followlinks=False):
    if time.monotonic() >= scan_deadline:
        audit['discovery_time_limit_reached'] = True
        break
    dirs[:] = [d for d in dirs if d not in {'.git', '__pycache__'}]
    p = Path(directory)
    if p.name == 'OMAStatements' and 'S_oeis_a000225.lean' in files:
        source = p / 'S_oeis_a000225.lean'
        if source.resolve().is_relative_to(root):
            audit['source_files'].append({'path': str(source.relative_to(root)), 'verbatim': source.read_text()})
    if p.name == 'bin' and 'lean' in files:
        exe = (p / 'lean').resolve()
        init = (p.parent / 'lib/lean/Init.olean').resolve()
        if exe.is_relative_to(root) and init.is_relative_to(root) and init.is_file() and os.access(exe, os.X_OK):
            compilers.append(exe)
    if p.name == 'lean' and p.parent.name == 'lib':
        lib_roots.add(str(p))
    if p.name == 'OMAStatements' and 'S_oeis_a000225.olean' in files:
        lib_roots.add(str(p.parent))
        module_found = True

if compilers and module_found:
    env = dict(os.environ)
    env['LEAN_PATH'] = os.pathsep.join(sorted(lib_roots))
    deadline = time.monotonic() + 45
    def run_lean(commands):
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            return None
        try:
            proc = subprocess.run([str(sorted(compilers)[0]), '--stdin'], input=header + commands,
                                  cwd=root, env=env, text=True, capture_output=True, timeout=remaining)
            audit['compiler_transcripts'].append({'commands': commands, 'exit_code': proc.returncode,
                                                 'stdout': proc.stdout, 'stderr': proc.stderr})
            return proc.stdout if proc.returncode == 0 else None
        except (OSError, subprocess.TimeoutExpired) as error:
            audit['compiler_transcripts'].append({'commands': commands, 'error': str(error)})
            return None
    definition = run_lean(print_cmd)
    if definition is not None:
        identifiers = re.findall(r'[A-Za-z_][\w\']*(?:\.[A-Za-z_][\w\']*)*', definition)
        helpers = sorted({s for s in identifiers if 'composite' in s.split('.')[-1].lower() and s.split('.')[-1] != 'AllComposite'})
        for helper in helpers:
            run_lean('#print ' + helper + '\n')
        answer = run_lean(decide_cmd)
        if answer is None:
            # Unbounded Nat quantifiers can prevent typeclass synthesis even at m=1.
            # Try installing a decision for this single closed proposition by proof.
            unfold = ', '.join([name] + helpers)
            local_decision = ('local instance : Decidable (' + name + ' 1) := by\n'
                '  first\n'
                '  | apply isTrue\n'
                '    intro j k hj hk\n'
                '    have ej : j = 0 := by omega\n'
                '    have ek : k = 1 := by omega\n'
                '    subst j\n'
                '    subst k\n'
                '    norm_num [' + unfold + ']\n'
                '  | apply isFalse\n'
                '    intro h\n'
                '    have bad := h 0 1 (by decide) (by decide)\n'
                '    norm_num [' + unfold + '] at bad\n')
            answer = run_lean(local_decision + decide_cmd)
        if answer is not None:
            values = re.findall(r'(?m)^\s*(true|false)\s*$', answer)
            if len(values) == 1:
                audit['decide_value'] = values[0] == 'true'
    audit['status'] = 'evaluated' if audit['decide_value'] is not None else 'Lean decision unavailable; see compiler transcripts'
else:
    audit['status'] = 'local Lean toolchain or compiled target module unavailable'

out = {'summary': 'Exact audit of the only pair at m=1 and proper-divisor checks for n=3 through 10. Lean status: ' + audit['status'],
       'small_case': small, 'lean': audit, 'fermat_checks': rows}
with open('result.json', 'w') as f:
    json.dump(out, f)
