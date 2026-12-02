# MathResearchLab experiment f23636c6-860e-4802-9231-dd24d4b9e852
# Extract the constructor payload at $m=1$
# sha256(code) = ca4c35f1e71fadf900d5bab6f67a3177652d1cb4d9cc80da485a42f91e90e4a1
# parameters: {"sysroot": "toolchain", "library_paths": [".lake/build/lib/lean", "."], "seconds": 85}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import re
import subprocess
import time
from pathlib import Path

params = json.load(open(os.environ['MRL_PARAMS']))
root = Path.cwd().resolve()
module = 'OMAStatements.S_oeis_a000225'
module_file = Path('OMAStatements/S_oeis_a000225.olean')
pred = 'OMA.S_oeis_a000225.AllComposite'
limit = min(100, max(1, int(params.get('seconds', 85))))
deadline = time.monotonic() + limit
report = {'summary': '', 'module': module, 'index': 1, 'seconds_limit': limit, 'attempts': [], 'verdict': None}


def local(path):
    p = (root / path).resolve()
    if not p.is_relative_to(root):
        raise ValueError('Path outside the working directory')
    return p


def investigate():
    # The provided sysroot must contain a real Lean installation. Do not invoke
    # a PATH executable or a toolchain downloader. Library paths are ordered.
    sysroot = local(params.get('sysroot', 'toolchain'))
    lean = local(sysroot / 'bin/lean')
    libraries = [local(p) for p in params.get('library_paths', ['.lake/build/lib/lean', '.'])]
    packages = local('.lake/packages')
    if packages.is_dir():
        libraries.extend(local(p) for p in sorted(packages.glob('*/.lake/build/lib/lean')))
    libraries.append(local(sysroot / 'lib/lean'))
    libraries = list(dict.fromkeys(libraries))
    report['library_paths'] = [str(p.relative_to(root)) for p in libraries]
    artifacts = [local(p / module_file) for p in libraries if (p / module_file).is_file()]
    report['matching_imports'] = [str(p.relative_to(root)) for p in artifacts]
    report['lean_executable'] = str(lean.relative_to(root))
    if not (lean.is_file() and os.access(lean, os.X_OK)) or not artifacts:
        report['summary'] = 'Import probe unavailable at the configured local paths. No formal verdict.'
        return
    if len(set(artifacts)) != 1:
        report['summary'] = 'Multiple compiled copies of the target module occur on the configured search path. No copy was selected.'
        return
    env = {'HOME': str(root), 'PATH': str(lean.parent), 'LEAN_SYSROOT': str(sysroot), 'LEAN_PATH': os.pathsep.join(map(str, libraries)), 'TMPDIR': str(root), 'LC_ALL': 'C'}
    for key in ('LD_LIBRARY_PATH', 'DYLD_LIBRARY_PATH'):
        env[key] = str(local(sysroot / 'lib/lean')) + os.pathsep + str(local(sysroot / 'lib'))

    def check(label, source, budget):
        duration = min(budget, deadline - time.monotonic())
        row = {'label': label, 'source': source}
        report['attempts'].append(row)
        if duration <= 0:
            row['status'] = 'BUDGET_EXHAUSTED'
            return row
        try:
            proc = subprocess.run([str(lean), '--stdin', '-j1'], input=source, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, cwd=root, timeout=duration)
        except subprocess.TimeoutExpired as exc:
            out = exc.stdout or b''
            row.update(status='TIMEOUT', output=out.decode(errors='replace') if isinstance(out, bytes) else out)
            return row
        row.update(status='CHECKED' if proc.returncode == 0 else 'LEAN_ERROR', exit_code=proc.returncode, output=proc.stdout)
        return row

    header = f'''import Lean
import {module}
set_option autoImplicit false
namespace MRLBoundaryProbe
abbrev Target : Prop := {pred} 1

def tag {{p : Prop}} : Decidable p → Bool
  | .isTrue _ => true
  | .isFalse _ => false

def extract {{p : Prop}} (d : Decidable p) :
    (match tag d with | true => p | false => ¬ p) := by
  cases d with
  | isTrue h => exact h
  | isFalse h => exact h
'''
    sanity = header + '''
example : tag (inferInstanceAs (Decidable (1 = 1))) = true := rfl
example : tag (inferInstanceAs (Decidable (1 = 2))) = false := rfl
example : 1 = 1 := extract (inferInstanceAs (Decidable (1 = 1)))
example : ¬ (1 = 2) := extract (inferInstanceAs (Decidable (1 = 2)))
end MRLBoundaryProbe
'''
    if check('import and both constructor controls', sanity, 17)['status'] != 'CHECKED':
        report['summary'] = 'The import or extraction controls did not pass. No formal verdict.'
        return
    definition = f'''noncomputable def decision : Decidable Target := by
  first
  | infer_instance
  | unfold Target {pred}
    infer_instance
'''
    prelude = header + definition
    probe = check('construct decision term', prelude + '#print decision\nend MRLBoundaryProbe\n', 17)
    if probe['status'] != 'CHECKED':
        report['summary'] = 'The two instance-synthesis attempts produced no checked decision term within the limits.'
        return
    # Require an explicit constructor-tag equality. The type of extract alone
    # could be ambiguous if the target proposition itself simplifies.
    audit = '''
open Lean Elab Command
run_cmd do
  let env ← getEnv
  let mut pending := [``payload, ``decision, ``constructorCheck]
  let mut seen : Lean.NameSet := {}
  for _ in [:250000] do
    match pending with
    | [] =>
      logInfo "MRL_DEPENDENCY_CHECK_PASSED"
      return
    | n :: tail =>
      pending := tail
      if !seen.contains n then
        seen := seen.insert n
        if n == `OMA.S_oeis_a000225.main then
          throwError "certificate depends on the conjecture"
        let some ci := env.find? n | throwError "missing dependency {n}"
        let body : Option Expr := match ci with
          | .defnInfo v => some v.value
          | .thmInfo v => some v.value
          | .opaqueInfo v => some v.value
          | _ => none
        pending := ci.type.getUsedConstants.toList ++ pending
        if let some e := body then
          pending := e.getUsedConstants.toList ++ pending
  throwError "dependency traversal bound reached"
'''
    stop = 'end MRLBoundaryProbe\n'
    for tag, proposition in [('false', '¬ Target'), ('true', 'Target')]:
        certificate = prelude + f'''theorem constructorCheck : tag decision = {tag} := rfl
theorem payload : {proposition} := extract decision
set_option pp.proofs true in
#print payload
#print axioms payload
#print axioms decision
#print axioms constructorCheck
'''
        result = check('extract ' + tag, certificate + stop, 16)
        if result['status'] != 'CHECKED':
            continue
        report['checked_constructor'] = 'isTrue' if tag == 'true' else 'isFalse'
        report['checked_payload_type'] = proposition.replace('Target', '(' + pred + ' 1)')
        # Parse all three axiom reports. A missing report cannot pass as empty.
        deps = {}
        for name in ('payload', 'decision', 'constructorCheck'):
            label = re.escape('MRLBoundaryProbe.' + name)
            match = re.search(r"'" + label + r"'\s+(?:does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])", result['output'])
            if match is None:
                report['summary'] = 'Lean checked a constructor and its payload. The axiom report could not be decoded.'
                return
            deps[name] = [s.strip() for s in (match.group(1) or '').split(',') if s.strip()]
        report['axiom_dependencies'] = deps
        unexpected = set().union(*map(set, deps.values())) - {'propext', 'Quot.sound'}
        if unexpected:
            report['summary'] = 'Lean checked the displayed payload with additional axiom dependencies. Constructive certification remains open.'
            return
        audited = check('independence of extracted certificate', certificate + audit + stop, 25)
        if audited['status'] != 'CHECKED' or 'MRL_DEPENDENCY_CHECK_PASSED' not in audited.get('output', ''):
            report['summary'] = 'Lean checked a constructor and its payload. Independence from the conjecture was not certified within the traversal and time bounds.'
            return
        report['verdict'] = tag == 'true'
        report['summary'] = ('The checked constructor carries a proof of AllComposite 1.' if report['verdict'] else 'The checked constructor carries a proof of ¬ AllComposite 1. The right side at 1 holds with exponent 1, so this is a counterexample.')
        return
    report['summary'] = 'Lean synthesized a decision term, but neither constructor check produced a certificate within the limits.'

try:
    investigate()
except (OSError, ValueError, RuntimeError) as exc:
    report['summary'] = 'The local probe could not finish. No independent verdict was recorded.'
    report['error'] = str(exc)
with open('result.json', 'w') as output:
    json.dump(report, output, ensure_ascii=False)
