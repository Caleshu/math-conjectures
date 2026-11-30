# MathResearchLab experiment 820eca8d-cd85-476b-901d-3d4eb1483df0
# Certify the sign of the imported Lean proposition at $m=1$
# sha256(code) = a5e881f90559faa0fc79b635d189282d9a0fd473eae8d57dd1b3ed840c292796
# parameters: {"lean_path": [".", ".lake/build/lib/lean", ".lake/packages/mathlib/.lake/build/lib/lean"]}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import itertools
import json, os
import subprocess
import time
from pathlib import Path

params = json.load(open(os.environ['MRL_PARAMS']))
root = Path.cwd().resolve()
module = 'OMAStatements.S_oeis_a000225'
namespace = 'OMA.S_oeis_a000225'
predicate = namespace + '.AllComposite'
main = namespace + '.main'

# All supplied toolchain and import paths are relative to the working directory.
def local_path(name):
    path = (root / name).resolve()
    if not path.is_relative_to(root):
        raise ValueError('Path outside the working directory')
    return path

# Follow proof terms as well as types. The allowlist also rules out sorryAx,
# native_decide trust axioms, and user axioms introduced by the imported project.
audit = r'''
namespace MRLInstanceProbe
open Lean

def permitted (env : Environment) (start forbidden : Name) : Bool := Id.run do
  let mut todo := [start]
  let mut seen : Std.HashSet Name := {}
  while !todo.isEmpty do
    let n := todo.head!
    todo := todo.tail!
    if n == forbidden then return false
    if seen.contains n then continue
    seen := seen.insert n
    let some c := env.find? n | return false
    let mut exprs := [c.type]
    match c with
    | .axiomInfo _ =>
      if !([``propext, ``Classical.choice, ``Quot.sound].contains n) then return false
    | .defnInfo v => exprs := v.value :: exprs
    | .thmInfo v => exprs := v.value :: exprs
    | .opaqueInfo v => exprs := v.value :: exprs
    | .ctorInfo v => todo := v.induct :: todo
    | .inductInfo v => todo := v.all ++ v.ctors ++ todo
    | .recInfo v =>
      todo := v.all ++ todo
      for rule in v.rules do
        exprs := rule.rhs :: exprs
    | .quotInfo _ => pure ()
    for e in exprs do
      for dep in e.getUsedConstants do
        todo := dep :: todo
  return true

theorem clean : True := True.intro
theorem wrapper : True := clean
axiom untrusted : True
theorem usesUntrusted : True := untrusted
run_cmd
  let env ← getEnv
  unless permitted env ``clean ``wrapper do throwError "clean control rejected"
  if permitted env ``wrapper ``clean then throwError "transitive exclusion failed"
  if permitted env ``usesUntrusted ``wrapper then throwError "axiom exclusion failed"
  logInfo "MRL_AUDIT_CONTROLS_PASSED"
'''

close = r'''macro "close_instance" : tactic => `(tactic|
  first
  | decide
  | norm_num at * <;> omega
  | simp_all <;> omega
  | grind)
'''

def tactics(positive):
    branches = ['decide']
    if positive:
        for binders in ('j k', 'j hj k'):
            branches.append('intro ' + binders + '\nintros\nhave hj0 : j = 0 := by omega\nhave hk1 : k = 1 := by omega\nsubst j\nsubst k\nclose_instance')
    else:
        # Try bound proofs both after the two indices and interleaved with them.
        for arity in range(2, 6):
            for k_pos in range(1, arity):
                args = ['(by decide)'] * arity
                args[0], args[k_pos] = '0', '1'
                branches.append('intro h\nhave h01 := @h ' + ' '.join(args) + '\nfirst\n| close_instance\n| rcases h01 with ⟨a, b, ha, hb, hab⟩ <;> close_instance\n| rcases h01 with ⟨a, ha, hb⟩ <;> close_instance')
        branches.append('push_neg\nrefine ⟨0, 1, ?_⟩\nnorm_num <;> close_instance')
    branches.append('grind')
    return '  first\n' + '\n'.join('  | ' + b.replace('\n', '\n    ') + ' <;> done' for b in branches)

def run():
    result = {'summary': '', 'module': module, 'index': 1, 'revision_match': 'assumed only if the supplied environment is identified as matching', 'attempts': []}
    candidates = [params['lean']] if params.get('lean') else ['bin/lean', 'lean/bin/lean', 'toolchain/bin/lean']
    lean = next((p for p in map(local_path, candidates) if p.is_file() and os.access(p, os.X_OK)), None)
    if lean is None:
        result['summary'] = 'BLOCKED: no runnable bundled Lean executable at the configured paths. No declaration was evaluated.'
        return result
    env = dict(os.environ)
    env.pop('LEAN_SYSROOT', None)
    env.pop('LEAN_SRC_PATH', None)
    env['LEAN_PATH'] = os.pathsep.join(str(local_path(p)) for p in params.get('lean_path', ['.', '.lake/build/lib/lean']))
    prefix = 'import ' + module + '\nimport Lean\nimport Mathlib.Tactic\nset_option autoImplicit false\nset_option maxHeartbeats 800000\n' + audit + close
    # The time budget covers imports, tactic search, and dependency checks.
    deadline = time.monotonic() + 102
    for sign in ('negative', 'positive'):
        positive = sign == 'positive'
        goal = ('' if positive else '¬ ') + predicate + ' 1'
        proof = 'theorem certificate : ' + goal + ' := by\n  unfold ' + predicate + '\n' + tactics(positive) + '\n'
        check = 'run_cmd\n  unless permitted (← getEnv) ``certificate ``' + main + ' do\n    throwError "certificate dependency check failed"\n  logInfo "MRL_INSTANCE_CERTIFIED"\n#print axioms certificate\nend MRLInstanceProbe\n'
        source = prefix + proof + check
        seconds = min(49, deadline - time.monotonic())
        if seconds <= 0:
            break
        try:
            proc = subprocess.run([str(lean), '--stdin'], cwd=root, env=env, input=source, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=seconds)
        except subprocess.TimeoutExpired:
            result['attempts'].append({'sign': sign, 'status': 'TIMEOUT', 'seconds': seconds})
            continue
        log = proc.stdout
        passed = proc.returncode == 0 and 'MRL_AUDIT_CONTROLS_PASSED' in log and 'MRL_INSTANCE_CERTIFIED' in log
        result['attempts'].append({'sign': sign, 'status': 'CERTIFIED' if passed else 'NO_CERTIFICATE', 'exit_code': proc.returncode, 'audit_controls_passed': 'MRL_AUDIT_CONTROLS_PASSED' in log, 'diagnostic_head': log[:1500], 'diagnostic_tail': log[-1800:]})
        if passed:
            result.update(summary='Lean certified the ' + sign + ' instance in the supplied environment.', proposition=goal, replay_source=source)
            return result
        if 'unknown module prefix' in log or 'does not exist' in log and 'object file' in log:
            break
    result['summary'] = 'UNKNOWN: the bounded checks produced no accepted proof. The diagnostics distinguish import failures from unsuccessful proof attempts.'
    return result

try:
    findings = run()
except (OSError, ValueError) as exc:
    findings = {'summary': 'BLOCKED: environment setup or Lean invocation failed.', 'error': str(exc)}
with open('result.json', 'w') as out:
    json.dump(findings, out, indent=2)
