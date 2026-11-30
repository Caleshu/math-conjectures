# MathResearchLab experiment 68decdd1-5d66-4e3d-affb-f0a91730522e
# Search for an independent exported lemma at the specialized Lean goal
# sha256(code) = 06898ce99e6035d900b1a971414db90f030e4755540f6c834813b8cedca63782
# parameters: {"lean": "bundle/bin/lean", "library_roots": ["project/.lake/build/lib/lean"], "extra_theorems": [], "expected_module_sha256": null}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import hashlib
import json
import os
import subprocess
import tempfile
import time
from pathlib import Path

params = json.load(open(os.environ['MRL_PARAMS']))
root = Path.cwd().resolve()
module = 'OMAStatements.S_oeis_a000225'
module_file = Path(*module.split('.')).with_suffix('.olean')

def local(path):
    value = (root / path).resolve()
    if not value.is_relative_to(root):
        raise ValueError('Input path leaves working directory')
    return value

LEAN = r'''import Lean
import OMAStatements.S_oeis_a000225
open Lean Meta Elab Term Tactic

namespace R9Search

def mainName : Name := `OMA.S_oeis_a000225.main

def sides : MetaM (Expr × Expr) := do
  let t ← whnf (← inferType (mkApp (mkConst mainName) (mkNatLit 1)))
  unless t.isAppOfArity ``Iff 2 do throwError "specialization did not yield Iff"
  return (t.getAppArgs[0]!, t.getAppArgs[1]!)

elab "rNineQ" : term => do return (← sides).1
elab "rNineR" : term => do return (← sides).2
elab "rNineT" : term => do return (← getConstInfo mainName).type

example : rNineR = ((∃ n : Nat, (1 : Nat) = 2 ^ n - 1) ∧ (1 : Nat) ≠ 3) := rfl

partial def refs (e : Expr) (acc : List Name) : List Name :=
  match e with
  | .const n _ => n :: acc
  | .proj n _ b => refs b (n :: acc)
  | .app f a => refs a (refs f acc)
  | .lam _ a b _ | .forallE _ a b _ => refs b (refs a acc)
  | .letE _ a v b _ => refs b (refs v (refs a acc))
  | .mdata _ b => refs b acc
  | _ => acc

-- Walk proof bodies as well as signatures. A proved theorem can depend on
-- main without main appearing in the kernel's list of axioms.
partial def audit (env : Environment) (todo : List Name) (seen : Std.HashSet Name) : Except String Unit := do
  match todo with
  | [] => return ()
  | n :: tail =>
    if seen.contains n then return ← audit env tail seen
    if n == mainName then throw "dependency on main"
    let some ci := env.find? n | throw ("unavailable dependency " ++ n.toString)
    let deps := refs ci.type tail
    let deps ← match ci with
      | .axiomInfo _ => do
        unless ([`propext, `Classical.choice, `Quot.sound] : List Name).contains n do
          throw ("unapproved axiom " ++ n.toString)
        pure deps
      | .thmInfo v => pure (refs v.value deps)
      | .opaqueInfo v => pure (refs v.value deps)
      | .defnInfo v => pure (refs v.value deps)
      | .inductInfo v => pure (v.all ++ v.ctors ++ deps)
      | .ctorInfo v => pure (v.induct :: deps)
      | .recInfo v => pure (v.rules.foldl (fun ds r => refs r.rhs (r.ctor :: ds)) (v.all ++ deps))
      | .quotInfo _ => pure deps
    return ← audit env deps (seen.insert n)

-- Extra names are passed as strings, never interpolated as Lean commands.
def extraNames : List String := EXTRA_NAMES

elab "rNineFind " anchor:term : tactic => withMainContext do
  let a ← instantiateMVars (← elabTerm anchor (some (mkSort .zero)))
  let .const headName _ := a.getAppFn | throwError "specialized predicate has no constant head"
  let env ← getEnv
  let goal ← getMainGoal
  let mut nearby : Array Name := #[]
  let mut named : Array Name := #[]
  for (n, ci) in env.constants.toList do
    if n == mainName then continue
    if let .thmInfo v := ci then
      if extraNames.contains n.toString && !headName.toString.startsWith "R9Search.Fixture" then
        named := named.push n
      else if n.getPrefix == headName.getPrefix && (refs v.type []).contains headName then
        nearby := nearby.push n
  let ordered := fun (ns : Array Name) => ns.qsort (fun x y => decide (x.toString < y.toString))
  let candidates := ordered named ++ ordered nearby
  let batch := candidates.extract 0 64
  for n in batch do
    let saved ← saveState
    try
      let id := mkIdent n
      evalTactic (← `(tactic| first
        | exact $id
        | exact $id (1 : Nat)
        | apply ($id (1 : Nat)) <;> (first | assumption | rfl | decide)
        | apply $id <;> (first | assumption | exact (1 : Nat) | rfl | decide)))
      let pf ← instantiateMVars (mkMVar goal)
      let used := refs pf []
      if (← getGoals).isEmpty && !pf.hasMVar && used.contains n then
        if let .ok _ := audit (← getEnv) used {} then
          logInfo m!"R9_LEMMA {n}"
          return
    catch _ => pure ()
    saved.restore
  throwError "R9_EXHAUSTED tried {batch.size} of {candidates.size} eligible declarations"

-- Exercise both goal shapes and the rejection of a hidden, nonstandard axiom.
namespace FixturePos
def P (m : Nat) : Prop := m = 1
theorem exported : P 1 := rfl
example : P 1 := by rNineFind (P 1)
end FixturePos
namespace FixtureNeg
def P (m : Nat) : Prop := m = 0
theorem exported (q : P 1) : False := by change 1 = 0 at q; cases q
example : ¬ P 1 := by intro q; rNineFind (P 1)
end FixtureNeg
namespace FixtureAudit
axiom hidden : False
theorem wrapper : False := hidden
run_cmd
  match audit (← getEnv) [``wrapper] {} with
  | .error "unapproved axiom R9Search.FixtureAudit.hidden" => pure ()
  | _ => throwError "dependency-audit sanity check failed"
end FixtureAudit
end R9Search
open R9Search
'''

NEG = '''theorem R9Certificate : ¬ rNineQ := by
  intro q
  rNineFind rNineQ

theorem R9Refutation : ¬ rNineT := by
  intro h
  exact R9Certificate ((h 1).2 ⟨⟨1, by decide⟩, by decide⟩)
'''
POS = '''theorem R9Certificate : rNineQ := by
  rNineFind rNineQ
'''

def audit_and_print(name):
    return f'''\nrun_cmd
  match R9Search.audit (← getEnv) [`{name}] {{}} with
  | .error reason => throwError "final audit failed: {{reason}}"
  | .ok _ => pure ()
set_option pp.all true in
set_option pp.proofs true in
set_option pp.maxDepth 10000 in
#print {name}
#print axioms {name}
'''

def investigate():
    lean = local(params['lean'])
    roots = [local(p) for p in params['library_roots']]
    sysroot = lean.parent.parent
    roots.append(local(sysroot / 'lib' / 'lean'))
    matches = {local(p / module_file) for p in roots if (p / module_file).is_file()}
    if not lean.is_file() or not os.access(lean, os.X_OK) or len(matches) != 1:
        return {'summary': 'Matching environment unavailable or ambiguous. No goal checked.', 'status': 'missing_input', 'executable_available': lean.is_file() and os.access(lean, os.X_OK), 'module_artifacts': sorted(str(p.relative_to(root)) for p in matches)}
    artifact = matches.pop()
    with artifact.open('rb') as f:
        digest = hashlib.file_digest(f, 'sha256').hexdigest()
    expected = params.get('expected_module_sha256')
    report = {'module': module, 'module_sha256': digest, 'matched_supplied_digest': expected == digest, 'attempts': []}
    if expected is not None and expected != digest:
        return dict(report, summary='Target artifact differs from the supplied digest. No goal checked.', status='identity_mismatch')
    extra = params.get('extra_theorems', [])
    if not isinstance(extra, list) or len(extra) > 64 or not all(isinstance(n, str) and n and all(c.isalnum() or c in "_.'" for c in n) for n in extra):
        raise ValueError('extra_theorems must list at most 64 ordinary qualified identifiers')
    header = LEAN.replace('EXTRA_NAMES', json.dumps(extra, ensure_ascii=False))
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        temp = Path(tmp)
        env = {'PATH': str(lean.parent), 'HOME': tmp, 'TMPDIR': tmp, 'XDG_CACHE_HOME': tmp, 'LEAN_SYSROOT': str(sysroot), 'LEAN_PATH': os.pathsep.join(map(str, roots))}
        deadline = time.monotonic() + 90
        for direction, body, names in [('negative', NEG, ['R9Certificate', 'R9Refutation']), ('positive', POS, ['R9Certificate'])]:
            path = temp / 'Probe.lean'
            path.write_text(header + body + ''.join(audit_and_print(n) for n in names), encoding='utf-8')
            try:
                check = subprocess.run([str(lean), str(path)], cwd=root, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors='replace', timeout=max(1, min(43, deadline - time.monotonic())))
            except subprocess.TimeoutExpired:
                report['attempts'].append({'direction': direction, 'status': 'timeout'})
                continue
            output = check.stdout
            if check.returncode != 0:
                report['attempts'].append({'direction': direction, 'status': 'no_certificate', 'exit_code': check.returncode, 'diagnostics': output[-10000:]})
                continue
            # The complete kernel-accepted declarations and official axiom reports
            # are retained verbatim. Require the printer's axiom verdict for each.
            verdicts = [line for line in output.splitlines() if any(("'" + n + "'") in line for n in names) and ('depends on axioms' in line or 'does not depend on any axioms' in line)]
            if not all(any(("'" + n + "'") in line for line in verdicts) for n in names):
                report['attempts'].append({'direction': direction, 'status': 'unrecognized_printer_output', 'output': output})
                continue
            report['attempts'].append({'direction': direction, 'status': 'kernel_accepted', 'proof_terms_and_transcript': output, 'axiom_reports': verdicts})
            finding = 'Refutation of the universal equivalence' if direction == 'negative' else 'Proof of AllComposite at index 1'
            return dict(report, summary=finding + ' in the supplied environment.', status='certificate')
    return dict(report, summary='No independent certificate obtained within the recorded search and time limits.', status='unresolved')

try:
    result = investigate()
except Exception as exc:
    result = {'summary': 'The experiment could not check the target.', 'status': 'input_or_runtime_error', 'error': str(exc)}
Path('result.json').write_text(json.dumps(result, ensure_ascii=False), encoding='utf-8')