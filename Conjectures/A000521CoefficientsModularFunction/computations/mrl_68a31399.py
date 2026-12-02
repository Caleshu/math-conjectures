# MathResearchLab experiment 68a31399-2377-4ff9-90b4-5ba362052ac9
# Inspect the Lean declaration and test the witness at index zero
# sha256(code) = fbde9d6f26c269f8c8bc69416ead750b15405b4c7fb2260d19d00579a8058613
# parameters: {"seconds_per_probe": 7}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import hashlib
import json
import os
import re
import subprocess
import time
from pathlib import Path

params = json.load(open(os.environ['MRL_PARAMS']))
root = Path.cwd().resolve()
suffix = ('OMAStatements', 'S_oeis_a000521.lean')
name = 'OMA.S_oeis_a000521.a'
main = 'OMA.S_oeis_a000521.main'

def local(path):
    return path.resolve().is_relative_to(root)

def is_target(path):
    return path.parts[-2:] == suffix

assert is_target(Path('checkout/OMAStatements/S_oeis_a000521.lean'))
assert not is_target(Path('other/S_oeis_a000521.lean'))
sources = []
compilers = []
libdirs = []
scan_errors = []
for directory, dirs, files in os.walk(root, onerror=lambda e: scan_errors.append(str(e))):
    d = Path(directory)
    dirs[:] = sorted(x for x in dirs if x != '.git' and not (d / x).is_symlink())
    if suffix[-1] in files:
        path = d / suffix[-1]
        if is_target(path) and local(path):
            sources.append(path)
    if d.parts[-2:] == ('lib', 'lean'):
        libdirs.append(d)
    if d.name == 'bin' and 'lean' in files:
        exe = d / 'lean'
        init = d.parent / 'lib' / 'lean' / 'Init.olean'
        if local(exe) and local(init) and init.is_file() and os.access(exe, os.X_OK):
            compilers.append(exe)

records = []
for path in sorted(sources):
    data = path.read_bytes()
    source = data.decode('utf-8')
    records.append({'path': str(path.relative_to(root)), 'sha256': hashlib.sha256(data).hexdigest(), 'source_lines': [{'line': i, 'text': s} for i, s in enumerate(source.splitlines(), 1)]})

result = {'source_records': records, 'scan_errors': scan_errors, 'search_scope': 'Exact module path suffix under cwd, excluding .git and symlinked directories. No network or archive search.', 'kernel_checks': []}
if not records:
    result['summary'] = 'No matching source was found within the search scope. The offset is unresolved.'
elif len(records) != 1:
    result['summary'] = 'Multiple source paths matched. Compare the recorded definitions and identify the intended checkout before attributing a kernel result.'
elif not compilers:
    result['summary'] = 'The complete source is recorded for direct inspection. No self-contained local Lean installation was found for kernel checks.'
else:
    path = sources[0]
    source = path.read_text(encoding='utf-8')
    project = path.parent.parent
    exe = sorted(compilers)[0]
    env = os.environ.copy()
    env['LEAN_SYSROOT'] = str(exe.parent.parent)
    # Prefer the target checkout's compiled dependencies if multiple checkouts exist.
    ordered = sorted(libdirs, key=lambda p: (not p.is_relative_to(project), str(p)))
    env['LEAN_PATH'] = os.pathsep.join(map(str, ordered))
    env.pop('LEAN_SRC_PATH', None)
    result['compiler'] = str(exe.relative_to(root))
    budget_end = time.monotonic() + 72
    per_probe = min(12, max(1, int(params.get('seconds_per_probe', 7))))
    accepted_axioms = {'propext', 'Classical.choice', 'Quot.sound'}

    def check(label, proposition):
        remaining = budget_end - time.monotonic()
        rec = {'label': label, 'proposition': proposition}
        result['kernel_checks'].append(rec)
        if remaining < 1:
            rec['status'] = 'budget_exhausted'
            return False
        # Append to the actual source. Importing a previously compiled copy of the target could check a stale definition.
        decl = 'MrlAudit.' + label
        tail = f'\n\n#check {name}\n#check {main}\nset_option maxHeartbeats 150000 in\ntheorem {decl} : {proposition} := by\n  first | rfl | decide | norm_num [{name}]\n#print axioms {decl}\n'
        try:
            proc = subprocess.run([str(exe), '--stdin'], input=source + tail, cwd=project, env=env, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=min(per_probe, remaining))
        except subprocess.TimeoutExpired:
            rec['status'] = 'timed_out'
            return False
        except OSError as error:
            rec.update(status='compiler_unavailable', diagnostic=str(error))
            return False
        output = proc.stdout
        rec.update(exit_code=proc.returncode, transcript_tail=output[-6000:])
        no_axioms = f"'{decl}' does not depend on any axioms" in output
        match = re.search(re.escape(f"'{decl}' depends on axioms:") + r'\s*\[([^\]]*)\]', output)
        deps = {v.strip() for v in match.group(1).split(',') if v.strip()} if match else set()
        certified = proc.returncode == 0 and (no_axioms or (match is not None and deps <= accepted_axioms))
        rec['status'] = 'kernel_certified' if certified else 'unresolved'
        return certified

    zero_one = check('zero_eq_one', f'{name} 0 = 1')
    values = {'0': 1} if zero_one else {}
    if not zero_one and check('zero_eq_744', f'{name} 0 = 744'):
        values['0'] = 744
    candidates = [(1, [744, 1, 196884]), (2, [196884, 744, 21493760])] if zero_one else [(1, [196884, 744, 1]), (2, [21493760, 196884, 744])]
    for i, choices in candidates:
        for v in choices:
            if check(f'at_{i}_eq_{v}', f'{name} {i} = {v}'):
                values[str(i)] = v
                break
    result['certified_values'] = values
    if zero_one:
        result.update(summary='Lean certified the exact perfect-power witness at index zero.', witness={'n': 0, 'm': 1, 'k': 2}, author_support='proved_here', justification='The first conjunct applied to zero excludes this witness, while 2 ≤ 2 and the certified value equals the integer power 1².')
    else:
        failure = check('ratio_fails_at_zero', f'¬ (({name} 2 : ℚ) / {name} 1 < ({name} 1 : ℚ) / {name} 0)')
        result['summary'] = 'Lean certified failure of the second conjunct at index zero.' if failure else 'The source and individual kernel outcomes are recorded. An unresolved probe supplies no inequality or disequality.'
        if failure:
            result.update(witness={'ratio_index': 0}, author_support='proved_here', justification='The certified proposition is exactly the negation of the displayed second conjunct specialized to zero.')

with open('result.json', 'w') as out:
    json.dump(result, out, ensure_ascii=False)
