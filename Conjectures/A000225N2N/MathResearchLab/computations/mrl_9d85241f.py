# MathResearchLab experiment 9d85241f-ff87-4f62-a5ec-609b033ae40f
# Unfold the imported boundary proposition and audit a closed negative witness
# sha256(code) = 97be4d5ce8dd81e79d02d394f984c68a19458250eeb06470ccd9ea29f2ebce4a
# parameters: {"lean": null, "lean_path": []}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import itertools
import json
import os
import subprocess
import tempfile
import time
from pathlib import Path

params = json.load(open(os.environ['MRL_PARAMS']))
root = Path.cwd().resolve()
deadline = time.monotonic() + 100
module = 'OMAStatements.S_oeis_a000225'
pred = 'OMA.S_oeis_a000225.AllComposite'
main = 'OMA.S_oeis_a000225.main'
result = {'summary': 'No checked witness.', 'module': module, 'target': '¬ ' + pred + ' 1', 'kernel_calls': 0, 'status': 'unavailable'}

def local(path):
    p = (root / path).resolve()
    if not p.is_relative_to(root):
        raise ValueError('Input path outside the working directory')
    return p

def inspect_bundle():
    # Use a real bundled toolchain. An elan shim could try to install one.
    bins, libs = [], []
    suffix = Path(*module.split('.')).with_suffix('.olean')
    for base, dirs, files in os.walk(root, followlinks=False):
        if time.monotonic() > deadline - 70:
            raise TimeoutError('Bundle discovery exceeded its 30-second budget')
        base = Path(base)
        dirs[:] = sorted(d for d in dirs if d != '.git' and not (base / d).is_symlink())
        if base.name == 'bin' and 'lean' in files:
            bins.append(base / 'lean')
        if base.name == 'lean' and base.parent.name == 'lib':
            libs.append(base)
        if suffix.name in files:
            candidate = base / suffix.name
            if candidate.parts[-len(suffix.parts):] == suffix.parts:
                libs.insert(0, candidate.parents[len(suffix.parts) - 1])
    if params.get('lean'):
        bins = [local(params['lean'])]
    libs = [local(x) for x in params.get('lean_path', [])] + libs
    for binary in bins:
        binary = local(binary)
        sysroot = binary.parent.parent
        if os.access(binary, os.X_OK) and (sysroot / 'lib/lean/Init.olean').is_file():
            return binary, sysroot, list(dict.fromkeys(libs))
    return None, None, libs

def invoke(scratch, binary, env, name, source, cap):
    path = scratch / (name + '.lean')
    path.write_text(source, encoding='utf-8')
    seconds = min(cap, deadline - time.monotonic())
    if seconds < 1:
        return {'status': 'budget_exhausted', 'output': ''}
    result['kernel_calls'] += 1
    try:
        proc = subprocess.run([str(binary), str(path)], cwd=root, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=seconds)
        return {'status': 'accepted' if proc.returncode == 0 else 'error', 'exit_code': proc.returncode, 'output': proc.stdout.decode(errors='replace')}
    except subprocess.TimeoutExpired as exc:
        return {'status': 'timeout', 'output': (exc.stdout or b'').decode(errors='replace')}

# Traverse theorem proofs and opaque values as well as types and transparent definitions.
# Include the constructor and recursor links used by inductive reduction.
audit = '''
open Lean Elab Command
namespace MRLBoundaryAudit
partial def closure (env : Environment) (todo : List Name) (seen : NameSet) : Except String NameSet := do
  match todo with
  | [] => return seen
  | n :: rest =>
    if seen.contains n then return ← closure env rest seen
    if n == `OMA.S_oeis_a000225.main then throw "dependency on main"
    let some ci := env.find? n | throw s!"missing constant {n}"
    let mut ds := ci.type.getUsedConstants.toList
    match ci with
    | .axiomInfo _ =>
      unless ([`propext, `Classical.choice, `Quot.sound] : List Name).contains n do
        throw s!"unapproved axiom {n}"
    | .thmInfo v => ds := v.value.getUsedConstants.toList ++ ds
    | .opaqueInfo v => ds := v.value.getUsedConstants.toList ++ ds
    | .defnInfo v => ds := v.value.getUsedConstants.toList ++ ds
    | .inductInfo v => ds := v.all ++ v.ctors ++ ds
    | .ctorInfo v => ds := v.induct :: ds
    | .recInfo v =>
      ds := v.all ++ ds
      for rule in v.rules do
        ds := rule.ctor :: (rule.rhs.getUsedConstants.toList ++ ds)
    | .quotInfo _ => pure ()
    return ← closure env (ds ++ rest) (seen.insert n)

theorem controlBase : True := True.intro
theorem controlCopy : True := controlBase
run_cmd do
  let env ← getEnv
  match closure env [``controlCopy] {} with
  | .error msg => throwError "{msg}"
  | .ok deps =>
    unless deps.contains ``controlBase && deps.contains ``True.intro do
      throwError "dependency traversal missed the control proof"
  match closure env [``MRLBoundaryWitness] {} with
  | .error msg => throwError "{msg}"
  | .ok _ => logInfo "MRL_DEPENDENCIES_ACCEPTED"
end MRLBoundaryAudit
'''

def proof_term():
    lines = ['by', '  first', '  | decide', '  | unfold ' + pred + '; decide', '  | unfold ' + pred + '; simp; done', '  | intro h', '    unfold ' + pred + ' at h', '    first']
    # Try both natural arguments in their written order, with up to three
    # decidable side conditions in any binder positions. @ exposes implicits.
    for count in range(4):
        size = count + 2
        for i, j in itertools.combinations(range(size), 2):
            args = ['(by decide)'] * size
            args[i], args[j] = '0', '1'
            lines += ['    | have w := @h ' + ' '.join(args), '      first', '      | revert w; decide', '      | simpa using w', '      | simp at w; done', '      | rcases w with ⟨d, hd⟩; omega', '      | rcases w with ⟨a, b, ha, hb, he⟩', '        have hp : 0 < a * b := Nat.mul_pos (by omega) (by omega)', '        omega']
    return '\n'.join(lines)

def run():
    binary, sysroot, libs = inspect_bundle()
    if binary is None:
        result['summary'] = 'No runnable local Lean toolchain with Init.olean was found. No boundary proposition was inspected.'
        return
    header = 'import Lean\nimport ' + module + '\nset_option autoImplicit false\nset_option maxHeartbeats 400000\nset_option pp.width 140\n'
    with tempfile.TemporaryDirectory(dir=root) as folder:
        scratch = Path(folder)
        env = {'HOME': str(scratch), 'TMPDIR': str(scratch), 'PATH': str(binary.parent), 'LEAN_SYSROOT': str(sysroot), 'LEAN_PATH': os.pathsep.join(map(str, libs))}
        result['lean'] = str(binary.relative_to(root))
        # The hypothesis in trace_state is the delta-unfolded actual proposition.
        # This command does not require either polarity to be provable.
        boundary_source = header + '#print ' + pred + '\nexample : ' + pred + ' 1 → True := by\n  intro boundary\n  unfold ' + pred + ' at boundary\n  trace_state\n  exact True.intro\n'
        boundary = invoke(scratch, binary, env, 'Boundary', boundary_source, 30)
        result['boundary'] = boundary
        term = proof_term()
        declaration = 'theorem MRLBoundaryWitness : ¬ ' + pred + ' 1 := ' + term
        source = header + 'example : ¬ ((3 : Nat) = 4) := by decide\n' + declaration + '\nset_option pp.proofs true in\n#print MRLBoundaryWitness\n#print axioms MRLBoundaryWitness\n' + audit
        proof = invoke(scratch, binary, env, 'Witness', source, 65)
        result['proof_check'] = proof
        if proof['status'] == 'accepted' and 'MRL_DEPENDENCIES_ACCEPTED' in proof['output']:
            result.update(status='certified_negative', summary='Lean accepted the closed negative witness and its dependency audit. At m = 1 the displayed right-hand side holds with n = 1, so the witness refutes the displayed biconditional.', closed_term='(show ¬ ' + pred + ' 1 from ' + term + ')', replay_source=source)
        elif boundary['status'] == 'accepted':
            result.update(status='unfolded_only', summary='The boundary output gives the imported definition and its unfolded hypothesis at 1. The bounded proof search produced no independently audited negative certificate.')
        else:
            result.update(status='inconclusive', summary='Neither an accepted unfolding nor an audited negative witness was obtained. The transcripts record the exact failure or resource limit.')

try:
    run()
except (OSError, ValueError, TimeoutError) as exc:
    result.update(status='inconclusive', summary='The environment check could not complete.', error=str(exc))
with open('result.json', 'w', encoding='utf-8') as out:
    json.dump(result, out, ensure_ascii=False)
