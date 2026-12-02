# MathResearchLab experiment 4e209175-ffdd-4907-b0e5-08f62c642d28
# Extract a checked proof from the specialization at $m=1$
# sha256(code) = 0b35f387b2a0fe7859e20a88693f545c0e2b3b731c77085835e2655a67c3d7bc
# parameters: {"source": "OMAStatements/S_oeis_a000225.lean", "lean_candidates": ["lean/bin/lean", "bin/lean", "lean"], "lean_paths": []}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import itertools
import json, os
import re
import subprocess
import time
from pathlib import Path

params = json.load(open(os.environ['MRL_PARAMS']))
root = Path.cwd().resolve()
started = time.monotonic()
module = 'OMAStatements.S_oeis_a000225'
pred = 'OMA.S_oeis_a000225.AllComposite'
main = 'OMA.S_oeis_a000225.main'

def local(name):
    p = (root / name).resolve()
    if not p.is_relative_to(root):
        raise ValueError('Input must be inside the working directory')
    return p

# Generate actual applications of the local hypothesis. Using @ also
# covers implicit indices. Bounds can occur between the two indices.
def applications():
    for proof_count in range(4):
        size = 2 + proof_count
        for i, j in itertools.combinations(range(size), 2):
            args = ['(by decide)'] * size
            args[i], args[j] = '0', '1'
            yield '@row ' + ' '.join(args)

finish = '''macro "finishBoundary61" : tactic => `(tactic|
  first
  | contradiction
  | (norm_num at * <;> done)
  | (simp_all <;> done)
  | omega
  | (norm_num at * <;> omega)
  | (norm_num at * <;> nlinarith))
'''

# Each branch must discharge False. In particular, obtaining a specialized
# hypothesis without deriving a contradiction never counts as success.
negative = ['  intro row', '  unfold ' + pred + ' at row', '  first']
for app in applications():
    negative.extend(['  | have cell := ' + app, '    clear row', '    first', '    | finishBoundary61'])
    for projection in ['cell.1', 'cell.2', 'cell.2.1', 'cell.2.2']:
        negative.extend(['    | have clause := ' + projection, '      clear cell', '      finishBoundary61'])
    for pattern in ['⟨a, b, ha, hb, he⟩', '⟨a, ha, b, hb, he⟩', '⟨a, ha, hb⟩', '⟨ha, hb⟩']:
        negative.extend(['    | rcases cell with ' + pattern, '      finishBoundary61'])
negative = '\n'.join(negative)

positive = ['  unfold ' + pred, '  first', '  | decide', '  | finishBoundary61']
for proof_count in range(4):
    size = 2 + proof_count
    for i, j in itertools.combinations(range(size), 2):
        names = ['h' + str(k) for k in range(size)]
        names[i], names[j] = 'j', 'k'
        positive.extend(['  | intro ' + ' '.join(names), '    have hj : j = 0 := by omega', '    have hk : k = 1 := by omega', '    subst j', '    subst k', '    first', '    | decide', '    | finishBoundary61', '    | exact Nat.not_prime_zero', '    | exact ⟨2, by decide⟩'])
positive = '\n'.join(positive)

# Inspect the kernel expressions, including bodies of opaque theorems.
# Standard Lean foundational axioms are allowed and reported explicitly.
audit = '''run_cmd
  let env ← Lean.getEnv
  let mut todo : List Lean.Name := [``Boundary61.certificate]
  let mut seen : Lean.NameSet := {}
  while let n :: rest := todo do
    todo := rest
    if seen.contains n then continue
    seen := seen.insert n
    if n == `OMA.S_oeis_a000225.main then
      throwError "certificate depends on the conjecture"
    let some c := env.find? n | throwError "missing dependency {n}"
    match c with
    | .axiomInfo _ =>
      unless #[`propext, `Classical.choice, `Quot.sound].contains n do
        throwError "unapproved axiom {n}"
    | _ => pure ()
    todo := c.type.getUsedConstants.toList ++ todo
    match c with
    | .defnInfo v => todo := v.value.getUsedConstants.toList ++ todo
    | .thmInfo v => todo := v.value.getUsedConstants.toList ++ todo
    | .opaqueInfo v => todo := v.value.getUsedConstants.toList ++ todo
    | _ => pure ()
  unless seen.contains `OMA.S_oeis_a000225.AllComposite do
    throwError "named predicate missing from certificate dependency graph"
#print axioms Boundary61.certificate
set_option pp.proofs true in
set_option pp.fullNames true in
#print Boundary61.certificate
'''

controls = '''example : ¬ (∀ j k : Nat, j < k → k ≤ 1 → 0 < j) := by
  intro row
  have cell := @row 0 1 (by decide) (by decide)
  clear row
  finishBoundary61
example : ∀ j k : Nat, j < k → k ≤ 1 → ¬ Nat.Prime j := by
  intro j k hj hk
  have h : j = 0 := by omega
  subst j
  exact Nat.not_prime_zero
'''

def query(polarity):
    statement = ('¬ ' if polarity == 'negative' else '') + pred + ' 1'
    body = negative if polarity == 'negative' else positive
    return ('import Mathlib.Tactic\nimport Lean\nimport ' + module + '\nnamespace Boundary61\n' + finish + controls + 'set_option maxHeartbeats 550000 in\ntheorem certificate : ' + statement + ' := by\n' + body + '\nend Boundary61\n' + audit)

def investigate():
    findings = {'index_set': [1], 'checked_polarities': [], 'attempts': {}, 'max_side_condition_arguments': 3, 'certificate': None}
    # Preserve the actual local source excerpt if supplied, even when an
    # executable or compiled module is absent. An excerpt is inspection data.
    src = local(params.get('source', 'OMAStatements/S_oeis_a000225.lean'))
    if src.is_file() and src.stat().st_size <= 2_000_000:
        lines = src.read_text(encoding='utf-8').splitlines()
        for i, line in enumerate(lines):
            if re.search(r'\b(?:def|abbrev|opaque)\s+(?:[\w.]+\.)?AllComposite\b', line):
                findings['source_excerpt'] = {'file': str(src.relative_to(root)), 'line': i + 1, 'text': '\n'.join(lines[max(0, i-3):i+25])}
                break
    # Always retain a replayable query, including if the runner lacks Lean.
    queries = {p: query(p) for p in ['negative', 'positive']}
    findings['lean_queries'] = queries
    candidates = [local(s) for s in params.get('lean_candidates', ['lean/bin/lean', 'bin/lean', 'lean'])]
    lean = next((p for p in candidates if p.is_file() and os.access(p, os.X_OK)), None)
    if lean is None:
        findings['summary'] = 'No staged Lean executable. Neither polarity was checked.'
        return findings
    paths = [root, local('.lake/build/lib/lean')]
    paths.extend(local(s) for s in params.get('lean_paths', []))
    paths.extend(local(p) for p in root.glob('.lake/packages/*/.lake/build/lib/lean'))
    env = {'LEAN_PATH': os.pathsep.join(str(p) for p in paths if p.is_dir()), 'PATH': str(lean.parent), 'TMPDIR': str(root)}
    for polarity, script in queries.items():
        remaining = min(44.0, 100.0 - (time.monotonic() - started))
        if remaining < 1:
            findings['attempts'][polarity] = {'status': 'TIME_BUDGET_EXHAUSTED'}
            break
        try:
            run = subprocess.run([str(lean), '--stdin'], input=script, cwd=root, env=env, capture_output=True, text=True, timeout=remaining)
        except subprocess.TimeoutExpired:
            findings['attempts'][polarity] = {'status': 'TIMEOUT'}
            continue
        except OSError as exc:
            findings['attempts'][polarity] = {'status': 'RUNNER_ERROR', 'message': str(exc)}
            continue
        log = run.stdout + '\n' + run.stderr
        marker = 'theorem Boundary61.certificate'
        pos = log.rfind(marker)
        if run.returncode != 0 or pos < 0:
            findings['attempts'][polarity] = {'status': 'NO_VERIFIED_TERM', 'exit_code': run.returncode, 'diagnostics': log[:4000] + (log[-2000:] if len(log) > 4000 else '')}
            continue
        findings['checked_polarities'].append(polarity)
        findings['attempts'][polarity] = {'status': 'KERNEL_ACCEPTED_AND_AUDITED'}
        findings['certificate'] = {'polarity': polarity, 'elaborated_declaration': log[pos:].strip(), 'axiom_report_and_prior_output': log[:pos].strip(), 'author_support': 'proved_here', 'justification': 'Lean checked the displayed proof term at the named specialization. The dependency audit rejected the conjecture and every axiom outside the three listed foundational axioms.'}
        findings['summary'] = ('The checked negative certificate refutes the reverse implication at m=1, whose right side holds with exponent 1.' if polarity == 'negative' else 'The checked positive certificate settles the named proposition at m=1. The proposed counterexample at this index fails.')
        return findings
    findings['summary'] = 'The bounded proof search returned no checked certificate. The truth value at index 1 remains open in this run.'
    return findings

try:
    result = investigate()
except (ValueError, OSError) as exc:
    result = {'summary': 'Input or environment error before certification.', 'error': str(exc), 'certificate': None}
with open('result.json', 'w') as out:
    json.dump(result, out, ensure_ascii=False)
