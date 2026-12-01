# MathResearchLab experiment 3bfd96d0-b4e9-44df-ab83-2f1fc0fa6c3b
# Kernel replay of a witness for the named declaration
# sha256(code) = 5f8b0f4517f57a5be7dd517c26c8e97d2bc326ae5b228e4c2c65c513e9806d20
# parameters: {"toolchain": "toolchain", "library_dirs": [".lake/build/lib/lean", "."], "expected_module_sha256": null}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import hashlib
import itertools
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time

params = json.load(open(os.environ['MRL_PARAMS']))
root = Path.cwd().resolve()
module = 'OMAStatements.S_oeis_a000225'
pred = 'OMA.S_oeis_a000225.AllComposite'
main = 'OMA.S_oeis_a000225.main'
module_file = Path(*module.split('.')).with_suffix('.olean')
start = time.monotonic()


def local(name):
    p = (root / name).resolve()
    if not p.is_relative_to(root):
        raise ValueError('Expected a workspace-local path: ' + str(name))
    return p


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


# Try the explicit index arguments with zero, one, or two decidable
# guards before each index. Discharge any further guards after both.
def witness_source():
    lines = [f'import {module}', 'import Mathlib.Tactic', '',
             'set_option autoImplicit false', 'set_option maxHeartbeats 300000',
             f'theorem MrlWitnessAtOne : ¬ {pred} 1 := by', '  first',
             '  | decide', f'  | simp [{pred}] <;> done',
             f'  | norm_num [{pred}] <;> done', '  | intro h',
             f'    unfold {pred} at h', '    first']
    guard = '(by first | decide | omega)'
    for before, between in itertools.product(range(3), repeat=2):
        args = [guard] * before + ['0'] + [guard] * between + ['1']
        lines.extend(['    | have v := @h ' + ' '.join(args),
                      '      repeat\' specialize v (by first | decide | omega)',
                      '      clear h', '      first',
                      '      | revert v; decide',
                      '      | norm_num at v <;> done',
                      '      | simp_all <;> done',
                      '      | omega',
                      '      | obtain ⟨d, hd, hrest⟩ := v; omega',
                      '      | obtain ⟨d, q, hd, hq, heq⟩ := v; norm_num at * <;> nlinarith'])
    lines.append('    | aesop')
    return '\n'.join(lines) + '\n'


# Inspect declaration bodies as well as types. An axiom-only report can
# miss a forbidden theorem whose own proof uses only allowed axioms.
audit_source = r'''import MrlWitness
import Lean

open Lean Elab Command

#check (OMA.S_oeis_a000225.main : ∀ m : Nat, OMA.S_oeis_a000225.AllComposite m ↔ (∃ n : Nat, m = 2 ^ n - 1) ∧ m ≠ 3)

elab "mrl_saved_term" : term => do
  let some (.thmInfo t) := (← getEnv).find? `MrlWitnessAtOne
    | throwError "missing saved theorem body"
  return t.value

theorem MrlReplayedAtOne : ¬ OMA.S_oeis_a000225.AllComposite 1 := mrl_saved_term

namespace MrlAudit

def refs (e : Expr) (acc : List Name) : List Name :=
  match e with
  | .const n _ => n :: acc
  | .app f x => refs f (refs x acc)
  | .lam _ t b _ => refs t (refs b acc)
  | .forallE _ t b _ => refs t (refs b acc)
  | .letE _ t v b _ => refs t (refs v (refs b acc))
  | .proj n _ x => n :: refs x acc
  | .mdata _ x => refs x acc
  | _ => acc

partial def walk (env : Environment) (todo : List Name) (seen : Std.HashSet Name)
    (axs : List Name) : Except String (Nat × List Name) := do
  match todo with
  | [] => return (seen.size, axs)
  | n :: tail =>
    if seen.contains n then return ← walk env tail seen axs
    if n == `OMA.S_oeis_a000225.main || n == `sorryAx then
      throw ("forbidden dependency " ++ n.toString)
    let some c := env.find? n | throw ("missing declaration " ++ n.toString)
    let more := refs c.type tail
    let seen := seen.insert n
    match c with
    | .axiomInfo _ =>
      if !([`propext, `Classical.choice, `Quot.sound].contains n) then
        throw ("unapproved axiom " ++ n.toString)
      return ← walk env more seen (n :: axs)
    | .thmInfo v => return ← walk env (refs v.value more) seen axs
    | .defnInfo v => return ← walk env (refs v.value more) seen axs
    | .opaqueInfo v => return ← walk env (refs v.value more) seen axs
    | .inductInfo v => return ← walk env (v.all ++ v.ctors ++ more) seen axs
    | .ctorInfo v => return ← walk env (v.induct :: more) seen axs
    | .recInfo v =>
      let deps := v.rules.foldl (fun a r => refs r.rhs (r.ctor :: a)) (v.all ++ more)
      return ← walk env deps seen axs
    | .quotInfo _ => return ← walk env more seen axs

-- This axiom is deliberately fresh. Only the negative control uses it.
axiom forbiddenControl : True
theorem controlWrapper : True := forbiddenControl

run_cmd do
  let env ← getEnv
  match walk env [`MrlAudit.controlWrapper] {} [] with
  | .error reason =>
    unless reason == "unapproved axiom MrlAudit.forbiddenControl" do
      throwError "unexpected control failure: {reason}"
  | .ok _ => throwError "audit missed the planted transitive dependency"
  match walk env [`OMA.S_oeis_a000225.main] {} [] with
  | .error reason =>
    unless reason == "forbidden dependency OMA.S_oeis_a000225.main" do
      throwError "wrong rejection for main"
  | .ok _ => throwError "audit accepted main"
  match walk env [`MrlReplayedAtOne] {} [] with
  | .error reason => throwError "witness audit failed: {reason}"
  | .ok (count, axs) => logInfo m!"MRL_AUDIT_OK declarations={count} axioms={axs}"

end MrlAudit
#print axioms MrlReplayedAtOne
'''


def experiment():
    toolchain = local(params['toolchain'])
    lean = local(toolchain / 'bin' / 'lean')
    libs = [local(s) for s in params['library_dirs']]
    packages = local('.lake/packages')
    if packages.is_dir():
        libs.extend(local(p) for p in sorted(packages.glob('*/.lake/build/lib/lean')))
    libs = list(dict.fromkeys(p for p in libs if p.is_dir()))
    matches = [local(p / module_file) for p in libs if (p / module_file).is_file()]
    facts = {'toolchain': str(toolchain.relative_to(root)),
             'library_dirs': [str(p.relative_to(root)) for p in libs],
             'module_matches': [str(p.relative_to(root)) for p in matches]}
    if not lean.is_file() or not os.access(lean, os.X_OK) or not matches:
        return dict(facts, status='environment_unavailable', summary='The configured workspace-local Lean executable or compiled problem module is missing. The named proposition has no verdict from this run.')
    actual = digest(matches[0])
    facts['module_sha256'] = actual
    expected = params.get('expected_module_sha256')
    if expected and actual.lower() != expected.lower():
        return dict(facts, status='module_mismatch', summary='The first module on the configured import path failed the supplied digest check.')
    facts['digest_pinned'] = bool(expected)
    facts['stages'] = []
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        work = Path(tmp)
        env = {'HOME': tmp, 'TMPDIR': tmp, 'PATH': str(lean.parent),
               'LEAN_SYSROOT': str(toolchain),
               'LEAN_PATH': os.pathsep.join(map(str, [work] + libs))}
        source = witness_source()
        (work / 'MrlWitness.lean').write_text(source)
        (work / 'MrlReplay.lean').write_text(audit_source)
        def run(stage, args, budget):
            seconds = min(budget, 102 - (time.monotonic() - start))
            record = {'stage': stage}
            facts['stages'].append(record)
            if seconds < 1:
                record['status'] = 'TIME_LIMIT'
                return False
            try:
                proc = subprocess.run([str(lean)] + args, cwd=work, env=env,
                                      stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                      timeout=seconds, check=False)
            except subprocess.TimeoutExpired as exc:
                record.update(status='TIME_LIMIT', output=(exc.stdout or b'')[-6000:].decode(errors='replace'))
                return False
            output = proc.stdout.decode(errors='replace')
            record.update(status='EXITED', exit_code=proc.returncode, output=output[-12000:])
            if proc.returncode != 0:
                return False
            return stage != 'replay' or 'MRL_AUDIT_OK declarations=' in output
        if not run('version', ['--version'], 4):
            return dict(facts, status='environment_unavailable', summary='The configured Lean executable did not start successfully.')
        if not run('search', ['-o', 'MrlWitness.olean', 'MrlWitness.lean'], 50):
            return dict(facts, status='no_certificate', summary='The bounded proof script produced no saved theorem. The stage output records any tactic, import, or time-limit failure.')
        if not run('replay', ['MrlReplay.lean'], 46):
            return dict(facts, status='replay_or_audit_incomplete', summary='Lean saved a candidate theorem, but the independent replay and audit did not complete successfully.')
        return dict(facts, status='replayed_in_supplied_build',
                    summary='Lean checked the extracted proof at the requested type in a second process. The dependency audit passed both controls and accepted the proof in the identified build.',
                    proof_source=source, replay_source=audit_source,
                    witness_olean_sha256=digest(work / 'MrlWitness.olean'))


try:
    result = experiment()
except (OSError, ValueError, KeyError) as exc:
    result = {'status': 'setup_error', 'summary': 'The experiment could not complete setup.', 'detail': str(exc)}
with open('result.json', 'w') as out:
    json.dump(result, out, indent=2)
