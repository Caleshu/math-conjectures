# MathResearchLab experiment a996abac-f189-409c-ac03-321f83dd544f
# Conditional kernel check of both polarities against the staged declaration
# sha256(code) = 95d3e779cbbc4ea346446e33f479ab8f0a2930362fbee4489a5304a0cf14f7c8
# parameters: {"lean": "toolchain/bin/lean", "library_roots": [".lake/build/lib/lean", "lib/lean", "."]}
# environment: {}

import json, os
import re
import subprocess
from pathlib import Path

params = json.load(open(os.environ['MRL_PARAMS']))
root = Path.cwd().resolve()


def local(name):
    p = (root / name).resolve()
    if not p.is_relative_to(root):
        raise ValueError('staged paths must be inside the working directory')
    return p


lean = local(params['lean'])
libs = [local(p) for p in params['library_roots']]
module = 'OMAStatements.S_oeis_a000225'
pred = 'OMA.S_oeis_a000225.AllComposite'
olean = Path(*module.split('.')).with_suffix('.olean')
staged = next((local(p / olean) for p in libs if local(p / olean).is_file()), None)
result = {'module': module, 'predicate': pred, 'checks': {}}


def run(source, seconds):
    try:
        proc = subprocess.run([str(lean), '--stdin'], input=source, text=True,
                              capture_output=True, env=env, cwd=root, timeout=seconds)
        return {'exit_code': proc.returncode, 'output': proc.stdout + proc.stderr}
    except subprocess.TimeoutExpired:
        return {'status': 'timeout'}
    except OSError as exc:
        return {'status': 'execution_error', 'detail': str(exc)}


def axioms(log, name):
    if "'" + name + "' does not depend on any axioms" in log:
        return []
    match = re.search(re.escape("'" + name + "' depends on axioms:") + r'\s*\[([^\]]*)\]', log)
    return [a.strip() for a in match.group(1).split(',') if a.strip()] if match else None


if not lean.is_file() or not os.access(lean, os.X_OK) or staged is None:
    result.update(summary='Staging prerequisites absent. Neither polarity was tested.',
                  status='not_staged', expected_lean=params['lean'],
                  expected_module_file=str(olean), library_roots=params['library_roots'])
else:
    env = dict(HOME=str(root), PATH=str(lean.parent), LEAN_PATH=os.pathsep.join(map(str, libs)),
               LEAN_SYSROOT=str(lean.parent.parent), XDG_CACHE_HOME=str(root), TMPDIR=str(root))
    header = 'import ' + module + '\nset_option autoImplicit false\n'
    inspection = run(header + '#print ' + pred + '\nexample : (1 : Nat) + 1 = 2 := by decide\n', 15)
    result.update(inspection=inspection, staged_module=str(staged.relative_to(root)))
    if inspection.get('exit_code') != 0:
        result.update(status='inspection_failed', summary='Import, declaration print, or arithmetic control failed. Neither polarity was certified.')
    else:
        positive = '\n'.join(['  first', '  | decide', '  | unfold ' + pred + ' <;> decide', '  | unfold ' + pred + ' <;> simp <;> done', '  | unfold ' + pred, '    intro j k hj hk', '    interval_cases k <;> interval_cases j <;> norm_num at *'])
        negative = '\n'.join(['  first', '  | decide', '  | unfold ' + pred + ' <;> decide', '  | unfold ' + pred + ' <;> simp <;> done', '  | intro h', '    unfold ' + pred + ' at h', '    have h0 := h 0 1 (by decide) (by decide)', '    norm_num at h0', '    all_goals grind'])
        certified = []
        for label, prop, body in [('negative', '¬ ' + pred + ' 1', negative), ('positive', pred + ' 1', positive)]:
            name = 'round68_' + label
            # Try core tactics first, even if a full Mathlib tactic import is unavailable.
            attempts = []
            variants = [(header, '  first\n  | decide\n  | unfold ' + pred + ' <;> simp <;> decide'),
                        ('import Mathlib\n' + header, body)]
            for imports, tactics in variants:
                source = imports + 'set_option maxHeartbeats 180000\ntheorem ' + name + ' : ' + prop + ' := by\n' + tactics + '\n#print axioms ' + name + '\n'
                attempt = run(source, 19)
                deps = axioms(attempt.get('output', ''), name)
                attempt.update(source=source, axioms=deps)
                attempts.append(attempt)
                if attempt.get('exit_code') == 0 and deps is not None and set(deps) <= {'propext', 'Quot.sound', 'Classical.choice'}:
                    certified.append(label)
                    break
            result['checks'][label] = attempts
        result['certified_polarities'] = certified
        if len(certified) == 1:
            result.update(status='certified', summary='Lean checked the ' + certified[0] + ' polarity for the staged declaration.')
        elif certified:
            result.update(status='inconsistent_evidence', summary='Both polarities passed. The staged environment requires investigation.')
        else:
            result.update(status='unresolved', summary='The declaration was inspected. Neither attempted proof yielded an accepted certificate.')
with open('result.json', 'w') as out:
    json.dump(result, out)
