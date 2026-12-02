# MathResearchLab experiment ac4010d2-c1b2-4756-90aa-d5c637b9a7f5
# Check both boundary verdicts against the actual OMA declaration
# sha256(code) = 6301d6a670fba19148ac273a2826cf98d8d29f112f5a12709f81486167d756f6
# parameters: {"lean": "toolchain/bin/lean", "source_root": ".", "library_roots": [".lake/build/lib/lean", "."]}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import hashlib
import re
import subprocess
import tempfile
import time
from pathlib import Path

params = json.load(open(os.environ['MRL_PARAMS']))
root = Path.cwd().resolve()
deadline = time.monotonic() + 106
module = 'OMAStatements.S_oeis_a000225'
pred = 'OMA.S_oeis_a000225.AllComposite'
rel = Path(*module.split('.'))
report = {'summary': '', 'attempts': [], 'certificates': [], 'checked_indices': []}

def local(name):
    p = (root / name).resolve()
    if not p.is_relative_to(root):
        raise ValueError('Expected a path within the staged working directory')
    return p

def run(args, env, cwd, seconds):
    budget = min(seconds, deadline - time.monotonic())
    if budget < 1:
        return {'status': 'budget_exhausted'}
    try:
        p = subprocess.run([str(x) for x in args], env=env, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=budget)
        return {'status': 'compiled' if p.returncode == 0 else 'compiler_error', 'exit_code': p.returncode, 'output': p.stdout.decode(errors='replace')[-10000:]}
    except subprocess.TimeoutExpired as exc:
        return {'status': 'timeout', 'output': (exc.stdout or b'').decode(errors='replace')[-2500:]}

def experiment(tmp):
    lean = local(params['lean'])
    if not lean.is_file() or not os.access(lean, os.X_OK):
        report['summary'] = 'No compilation attempted. The configured staged Lean executable is unavailable.'
        return
    src_root = local(params['source_root'])
    libs = [local(p) for p in params['library_roots']]
    libs.extend(p.resolve() for p in root.glob('.lake/packages/*/.lake/build/lib/lean') if p.resolve().is_relative_to(root))
    env = dict(os.environ)
    env['LEAN_PATH'] = os.pathsep.join(map(str, [tmp, *libs]))
    env['HOME'] = str(tmp)
    env['XDG_CACHE_HOME'] = str(tmp)
    source = src_root / rel.with_suffix('.lean')
    if source.is_file():
        report['source_sha256'] = hashlib.sha256(source.read_bytes()).hexdigest()
        obj = tmp / rel.with_suffix('.olean')
        obj.parent.mkdir(parents=True, exist_ok=True)
        build = run([lean, '-o', obj, rel.with_suffix('.lean')], env, src_root, 30)
        report['source_build'] = build
        if build['status'] != 'compiled':
            report['summary'] = 'The staged OMA source did not build within its budget. No boundary verdict was checked.'
            return
    else:
        obj = next((p / rel.with_suffix('.olean') for p in libs if (p / rel.with_suffix('.olean')).is_file()), None)
        if obj is None:
            report['summary'] = 'The configured roots contain neither the OMA source nor its compiled module. No boundary verdict was checked.'
            return
    report['module_sha256'] = hashlib.sha256(obj.read_bytes()).hexdigest()
    header = f'import {module}\n'
    control = tmp / 'Inspect.lean'
    control.write_text(header + f'#print {pred}\n#check OMA.S_oeis_a000225.main\nexample : (1 : Nat) = 2 ^ 1 - 1 ∧ (1 : Nat) ≠ 3 := by decide\n')
    report['import_and_sanity'] = run([lean, control], env, tmp, 12)
    if report['import_and_sanity']['status'] != 'compiled':
        report['summary'] = 'Import, declaration inspection, or the independent arithmetic control failed. See compiler output.'
        return
    targets = {'negative': '¬ ' + pred + ' 1', 'positive': pred + ' 1'}
    direct = 'by\n  unfold ' + pred + '\n  decide\n'
    positive = '''by
  unfold PRED
  first
  | solve | simp | norm_num [Nat.Prime]
  | intros
    have hj : ∀ j k : Nat, j < k → k ≤ 1 → j = 0 ∧ k = 1 := by omega
    first
    | solve | simp_all | grind
    | rename_i j k hjk hkm
      obtain ⟨rfl, rfl⟩ := hj j k (by omega) (by omega)
      first | decide | norm_num | simp [Nat.Prime]
'''.replace('PRED', pred)
    negative = '''by
  unfold PRED
  first
  | solve | simp | norm_num [Nat.Prime]
  | intro h
    have z := h 0 1
    repeat specialize z (by decide)
    first
    | solve | simpa using z | norm_num at z | simp_all [Nat.Prime]
    | obtain ⟨a, b, hz⟩ := z
      simp_all [Nat.mul_eq_zero] <;> omega
'''.replace('PRED', pred)
    for method, scripts in [('decide', dict.fromkeys(targets, direct)), ('simp_norm_num', {'negative': negative, 'positive': positive})]:
        for polarity, target in targets.items():
            if any(c['polarity'] == polarity for c in report['certificates']):
                continue
            name = 'boundary_' + polarity
            code = header + ('import Mathlib.Tactic\n' if method != 'decide' else '') + 'set_option maxHeartbeats 400000\n' + f'theorem {name} : {target} := ' + scripts[polarity] + f'#print axioms {name}\n'
            probe = tmp / 'Boundary.lean'
            probe.write_text(code)
            outcome = run([lean, probe], env, tmp, 10 if method == 'decide' else 18)
            report['attempts'].append({'polarity': polarity, 'method': method, **outcome})
            if outcome['status'] != 'compiled':
                continue
            output = outcome['output']
            listed = re.search(re.escape("'" + name + "' depends on axioms:") + r'\s*\[([^\]]*)\]', output)
            empty = "'" + name + "' does not depend on any axioms" in output
            axioms = [x.strip() for x in listed[1].split(',') if x.strip()] if listed else []
            if (empty or listed) and set(axioms) <= {'propext', 'Quot.sound', 'Classical.choice'}:
                report['certificates'].append({'polarity': polarity, 'axioms': axioms, 'lean': code})
    verdicts = [c['polarity'] for c in report['certificates']]
    report['checked_indices'] = [1] if verdicts else []
    report['summary'] = {'negative': 'Lean certified the negative verdict. The reverse implication fails at index 1.', 'positive': 'Lean certified the positive verdict. Index 1 satisfies both sides.'}.get(','.join(verdicts), 'No unique audited verdict. Inspect the separate compiler statuses and axiom output.')

try:
    with tempfile.TemporaryDirectory(dir=root) as folder:
        experiment(Path(folder))
except (OSError, ValueError) as exc:
    report['summary'] = 'Staging or invocation failed: ' + str(exc)
with open('result.json', 'w') as f:
    json.dump(report, f)
