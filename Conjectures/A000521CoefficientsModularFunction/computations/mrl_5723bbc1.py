# MathResearchLab experiment 5723bbc1-a302-4b76-b096-ffa522edbe29
# Kernel-check the zero coefficient and the witness in the originating Lean module
# sha256(code) = d182615c0e519f19d21e385a249a2462644e2579e1e4ae783db8a63cf6a6850e
# parameters: {"directory_limit": 20000, "library_roots": [], "module_root": null, "lean_binary": null}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import re
import subprocess
import time
from pathlib import Path

params = json.load(open(os.environ['MRL_PARAMS']))
root = Path.cwd().resolve()
deadline = time.monotonic() + 100
module = 'OMAStatements.S_oeis_a000521'
decl = 'OMA.S_oeis_a000521.a'
artifact = Path('OMAStatements/S_oeis_a000521.olean')
allowed = {'propext', 'Quot.sound', 'Classical.choice'}
report = {'module': module, 'declaration': decl, 'tested_triple': [0, 1, 2], 'allowed_axioms': sorted(allowed), 'runs': []}


def local(path):
    p = Path(path).resolve()
    return p if p.is_relative_to(root) else None


def dependencies(output, name):
    # Match Lean's named report. An absent or unfamiliar report fails the audit.
    prefix = r"(?m)^'" + re.escape(name) + r"' "
    hits = list(re.finditer(prefix + r'(?:does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])[ \t]*\r?$', output))
    if len(hits) != 1:
        return None
    body = hits[0].group(1) or ''
    return sorted(x.strip() for x in body.split(',') if x.strip())


def experiment():
    libraries = []
    compilers = []

    def add_lib(path):
        p = local(path)
        if p and p.is_dir() and p not in libraries:
            libraries.append(p)

    def add_lean(path):
        p = local(path)
        if p and p.is_file() and os.access(p, os.X_OK) and p not in compilers:
            # Require an unpacked local toolchain, avoiding toolchain-download shims.
            core = local(p.parent.parent / 'lib/lean/Init.olean')
            if core and core.is_file():
                compilers.append(p)

    for path in params.get('library_roots', []):
        add_lib(path)
    for path in os.environ.get('LEAN_PATH', '').split(os.pathsep):
        if path:
            add_lib(path)
    if params.get('lean_binary'):
        add_lean(params['lean_binary'])
    else:
        for path in os.environ.get('PATH', '').split(os.pathsep):
            if path and Path(path).is_relative_to(root):
                add_lean(Path(path) / 'lean')

    limit = int(params.get('directory_limit', 20000))
    visited = 0
    scan_complete = True
    for base, dirs, files in os.walk(root, followlinks=False):
        if visited >= limit or time.monotonic() >= deadline - 80:
            scan_complete = False
            break
        visited += 1
        p = Path(base)
        dirs[:] = sorted(d for d in dirs if d not in {'.git', 'node_modules', '__pycache__'} and not (p / d).is_symlink())
        if p.name == 'bin' and 'lean' in files and not params.get('lean_binary'):
            add_lean(p / 'lean')
        if (p.name == 'lean' and p.parent.name == 'lib') or (p.name == 'lib' and p.parent.name == 'build' and 'lean' not in dirs):
            add_lib(p)
            dirs.clear()
        elif p.name == 'OMAStatements' and artifact.name in files:
            add_lib(p.parent)

    candidates = [p for p in libraries if local(p / artifact) and (p / artifact).is_file()]
    report.update(directories_visited=visited, discovery_completed=scan_complete, module_roots=[str(p.relative_to(root)) for p in candidates], toolchains=[str(p.relative_to(root)) for p in compilers])
    selected = params.get('module_root')
    if selected:
        chosen = local(selected)
        if chosen is None or not local(chosen / artifact) or not (chosen / artifact).is_file():
            return 'Unavailable. The selected local module root lacks the requested compiled module.'
    elif len(candidates) == 1:
        chosen = candidates[0]
    else:
        return 'Undecided. Local discovery did not identify a unique compiled copy of the requested module.'
    if len(compilers) != 1:
        return 'Undecided. The probe requires one compatible workspace-local Lean toolchain. The discovered candidates are recorded.'
    lean = compilers[0]
    core_lib = lean.parent.parent / 'lib/lean'
    # Let the selected compiler supply its own standard library. Give the originating module priority.
    project_libs = [p for p in libraries if p != chosen and not (p / 'Init.olean').is_file()]
    env = {'PATH': str(lean.parent), 'LEAN_SYSROOT': str(core_lib.parent.parent), 'LEAN_PATH': os.pathsep.join(map(str, [chosen] + project_libs))}
    report['selected_module'] = str((chosen / artifact).relative_to(root))
    report['library_path'] = env['LEAN_PATH']

    def run(label, source, seconds):
        budget = min(seconds, deadline - time.monotonic())
        if budget <= 0:
            report['runs'].append({'stage': label, 'status': 'TIME_BUDGET_EXHAUSTED'})
            return None
        try:
            proc = subprocess.run([str(lean), '--stdin'], input=source, text=True, encoding='utf-8', errors='replace', stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=root, env=env, timeout=budget)
        except subprocess.TimeoutExpired as err:
            captured = err.stdout or b''
            if isinstance(captured, bytes):
                captured = captured.decode('utf-8', 'replace')
            report['runs'].append({'stage': label, 'status': 'TIMEOUT', 'output_tail': captured[-8000:]})
            return None
        report['runs'].append({'stage': label, 'exit_code': proc.returncode, 'output_tail': proc.stdout[-12000:]})
        return proc.stdout if proc.returncode == 0 else None

    header = f'import {module}\nnamespace MRLZeroCoefficientProbe\n'
    footer = '\nend MRLZeroCoefficientProbe\n'
    ns = 'MRLZeroCoefficientProbe.'
    control = f'''#check {decl}
#print {decl}
theorem cleanControl : (1 : Int) = 1 := rfl
axiom auditMarker : False
theorem markedControl : False := auditMarker
#print axioms cleanControl
#print axioms markedControl
'''
    out = run('import, definition and audit controls', header + control + footer, 25)
    if out is None:
        return 'Undecided. The import and audit control invocation did not complete successfully.'
    clean = dependencies(out, ns + 'cleanControl')
    marked = dependencies(out, ns + 'markedControl')
    report['audit_controls'] = {'clean': clean, 'marked': marked}
    if clean != [] or marked != [ns + 'auditMarker']:
        return 'Undecided. The audit did not correctly distinguish the known clean proof from the marked proof.'

    # The deliberately introduced control axiom is absent from this fresh Lean process.
    equality = f'''set_option maxRecDepth 8192
set_option maxHeartbeats 500000
theorem zeroValue : {decl} 0 = 1 := by
  first
  | rfl
  | decide
  | simp only [{decl}]
#print axioms zeroValue
'''
    witness = f'''theorem negFirst : ¬ (∀ n : ℕ, ¬ ∃ (m : ℤ) (k : ℕ), 2 ≤ k ∧ {decl} n = m ^ k) := by
  intro h
  apply h 0
  refine ⟨(1 : ℤ), (2 : ℕ), by decide, ?_⟩
  simpa only [one_pow] using zeroValue
#print axioms negFirst
'''
    source = header + equality + witness + footer
    report['certificate_source'] = source
    out = run('coefficient and negated first conjunct', source, 65)
    if out is None:
        return 'Undecided. The bounded Lean proof attempt did not certify the pair of declarations. Its diagnostic is recorded.'
    audits = {name: dependencies(out, ns + name) for name in ('zeroValue', 'negFirst')}
    report['certificate_axioms'] = audits
    if any(ds is None or not set(ds).issubset(allowed) for ds in audits.values()):
        return 'Undecided under the axiom audit. At least one declaration lacks a recognized report or uses an unapproved axiom.'
    return 'Kernel-checked in the selected compiled module. The audited zero-value equality and negation of the formal first conjunct certify the triple (0,1,2).'


try:
    report['summary'] = experiment()
except (OSError, ValueError, RuntimeError) as err:
    report['summary'] = 'Undecided due to a local environment or parameter error.'
    report['error'] = str(err)
with open('result.json', 'w', encoding='utf-8') as stream:
    json.dump(report, stream, ensure_ascii=False, indent=2)
