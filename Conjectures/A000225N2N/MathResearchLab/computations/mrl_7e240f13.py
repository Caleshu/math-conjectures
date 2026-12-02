# MathResearchLab experiment 7e240f13-4e25-4c1f-9582-0322dd24ee22
# Check both polarities against the compiled Lean declaration
# sha256(code) = 5e152894db8aeb6327f93cce6afd100b2512f53b6efee70a1517d87e8af945b0
# parameters: {"lean": "lean/bin/lean", "olean_dirs": [".lake/build/lib/lean", ".lake/packages/mathlib/.lake/build/lib/lean", "."], "expected_olean_sha256": null}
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
end = time.monotonic() + 70
module = 'OMAStatements.S_oeis_a000225'
pred = 'OMA.S_oeis_a000225.AllComposite'
result = {'summary': 'no checked verdict', 'attempts': [], 'sanity': 'not run'}

def local(p):
    p = Path(p).resolve()
    if not p.is_relative_to(root):
        raise ValueError('required path is outside workspace')
    return p

def proof(name, proposition, tactic):
    return f'theorem {name} : {proposition} := by\n' + '\n'.join('  ' + line for line in tactic.splitlines()) + f'\n#print axioms {name}\n'

def checked(lean, env, src, name):
    timeout = min(18, end - time.monotonic())
    if timeout <= 0:
        return {'checked': False, 'status': 'wall-clock budget exhausted'}
    try:
        p = subprocess.run([str(lean), '--stdin'], input=src, text=True, capture_output=True, env=env, timeout=timeout, cwd=root)
    except subprocess.TimeoutExpired:
        return {'checked': False, 'status': 'timeout'}
    log = p.stdout + '\n' + p.stderr
    # Fail closed on an unrecognized report, imported conjecture axiom, sorryAx, or native reduction axiom.
    marker = "'" + name + "'"
    empty = marker + ' does not depend on any axioms' in log
    report = re.search(re.escape(marker) + r' depends on axioms:\s*\[([^\]]*)\]', log)
    axioms = [] if empty else ([s.strip() for s in report[1].split(',') if s.strip()] if report else None)
    ok = p.returncode == 0 and axioms is not None and set(axioms) <= {'propext', 'Quot.sound', 'Classical.choice'}
    return {'checked': ok, 'returncode': p.returncode, 'axioms': axioms, 'log_tail': log[-3500:]}

try:
    # An actual workspace-local Lean distribution and its libraries are optional input artifacts.
    lean = local(params['lean'])
    if not lean.is_file():
        raise FileNotFoundError('workspace-local Lean executable unavailable')
    dirs = [local(d) for d in params['olean_dirs']]
    rel = Path(*module.split('.')).with_suffix('.olean')
    artifact = next((local(d / rel) for d in dirs if local(d / rel).is_file()), None)
    if artifact is None:
        raise FileNotFoundError('target .olean unavailable in supplied search roots')
    with artifact.open('rb') as f:
        result['module_sha256'] = hashlib.file_digest(f, 'sha256').hexdigest()
    result['module_path'] = str(artifact.relative_to(root))
    pin = params.get('expected_olean_sha256')
    if pin and pin.lower() != result['module_sha256']:
        raise ValueError('module does not match supplied digest')
    result['matches_supplied_pin'] = True if pin else None
    env = {'HOME': str(root), 'PATH': str(lean.parent), 'LEAN_PATH': os.pathsep.join(map(str, dirs)), 'TMPDIR': str(root), 'LC_ALL': 'C'}
    header = f'import {module}\nset_option autoImplicit false\nset_option maxHeartbeats 180000\n'
    # Exercise both the accepting and the rejecting paths of the same checker.
    good = checked(lean, env, header + proof('MrlSanityGood', '(1 : Nat) ≠ 0', 'decide'), 'MrlSanityGood')
    bad = checked(lean, env, header + proof('MrlSanityBad', '(1 : Nat) = 0', 'decide'), 'MrlSanityBad')
    result['sanity'] = {'true_goal': good, 'false_goal': bad}
    if not good['checked'] or bad.get('returncode') in (None, 0) or bad['checked']:
        raise RuntimeError('checker calibration failed')
    # The negative attempts specialize the actual universal hypothesis. The alternatives cover common binder orders.
    apps = ['0 1 (by decide) (by decide)', '0 1 (by decide) (by decide) (by decide)', '0 (by decide) 1 (by decide) (by decide)', '0 (by decide) 1 (by decide)', '0 1 (by decide)']
    neg = ['first', '| decide']
    for app in apps:
        neg += ['| intro h', f'  unfold {pred} at h', f'  have q := @h {app}', '  first', '  | exact (by decide : ¬ _) q', '  | norm_num at q <;> done', '  | rcases q with ⟨a, b, h₁, h₂, h₃⟩', '    norm_num at * <;> simp_all [Nat.mul_eq_zero] <;> omega']
    pos = ['first', '| decide', f'| unfold {pred}', '  intro j k', '  repeat intro', '  have ej : j = 0 := by omega', '  have ek : k = 1 := by omega', '  subst j', '  subst k', '  first', '  | decide', '  | norm_num at * <;> done', '  | exact ⟨0, 0, by decide⟩', '  | exact ⟨2, by decide⟩']
    for label, proposition, lines in [('negative', '¬ ' + pred + ' 1', neg), ('positive', pred + ' 1', pos)]:
        name = 'MrlBoundary' + label.capitalize()
        src = header + proof(name, proposition, '\n'.join(lines))
        check = checked(lean, env, src, name)
        result['attempts'].append({'polarity': label, **check})
        if check['checked']:
            result['summary'] = 'checked ' + label + ' certificate for recorded module artifact'
            result['replay_source'] = src
            break
except (OSError, ValueError, RuntimeError) as e:
    result['summary'] = 'no checked verdict: ' + str(e)

with open('result.json', 'w') as f:
    json.dump(result, f)
