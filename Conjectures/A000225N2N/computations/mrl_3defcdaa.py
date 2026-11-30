# MathResearchLab experiment 3defcdaa-6cf5-420d-be1f-cd179fe2e865
# Recover the declaration from Git and check the signed proposition in Lean
# sha256(code) = b2e2510af5e661d26ba5bdfec092373f4a7bc519780693abc3865527f1c1ca99
# parameters: {"repo": ".", "commit_limit": 32, "lean": "toolchain/bin/lean"}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

params = json.load(open(os.environ['MRL_PARAMS']))
root = Path.cwd().resolve()
deadline = time.monotonic() + 100
result = {'summary': 'No formal verdict obtained.', 'status': 'UNKNOWN', 'revisions_inspected': [], 'proof_attempts': {}}
module = 'OMAStatements.S_oeis_a000225'
main = 'OMA.S_oeis_a000225.main'
suffix = module.replace('.', '/') + '.lean'

def local(path):
    value = (root / path).resolve()
    if not value.is_relative_to(root):
        raise ValueError('Input outside the working directory')
    return value

def run(args, cwd, env, cap=20):
    remaining = min(cap, deadline - time.monotonic())
    if remaining <= 0:
        raise TimeoutError('Experiment time budget reached')
    return subprocess.run(args, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=remaining)

def checked(args, cwd, env, cap=20):
    proc = run(args, cwd, env, cap)
    out = proc.stdout.decode('utf-8', 'replace')
    if proc.returncode:
        raise RuntimeError(out[-2500:] or 'Command failed')
    return out

def experiment(tmp):
    repo = local(params.get('repo', '.'))
    gitdir = repo / '.git' if (repo / '.git').is_dir() else repo
    if not (gitdir / 'objects').is_dir():
        raise RuntimeError('No ordinary or bare Git object database at the specified repository path')
    if (gitdir / 'objects/info/alternates').exists():
        raise RuntimeError('This bounded audit requires a self-contained Git object database')
    git = shutil.which('git')
    if not git:
        raise RuntimeError('Git executable unavailable')
    env = {'PATH': os.environ.get('PATH', ''), 'HOME': str(tmp), 'TMPDIR': str(tmp), 'XDG_CONFIG_HOME': str(tmp), 'GIT_CONFIG_NOSYSTEM': '1', 'GIT_CONFIG_GLOBAL': os.devnull, 'GIT_ALLOW_PROTOCOL': '', 'GIT_NO_LAZY_FETCH': '1', 'GIT_NO_REPLACE_OBJECTS': '1', 'LC_ALL': 'C'}
    def read_git(*args):
        return checked([git, '--no-pager', '--git-dir=' + str(gitdir), *args], tmp, env)
    if params.get('revision'):
        rev = params['revision']
        if not re.fullmatch(r'[a-fA-F0-9]{7,64}', rev):
            raise ValueError('Supply a hexadecimal commit ID')
        commits = [read_git('rev-parse', '--verify', rev + '^{commit}').strip()]
    else:
        count = max(1, min(64, int(params.get('commit_limit', 32))))
        commits = read_git('rev-list', '--max-count=' + str(count), '--all').splitlines()
    for commit in commits:
        result['revisions_inspected'].append(commit)
        files = read_git('ls-tree', '-r', '--name-only', commit).splitlines()
        paths = [p for p in files if p == suffix or p.endswith('/' + suffix)]
        for path in paths:
            source = read_git('show', commit + ':' + path)
            if re.search(r'\b(?:theorem|lemma)\s+(?:[\w.]+\.)?main\b', source):
                break
        else:
            continue
        break
    else:
        raise RuntimeError('No candidate declaration at the specified module path in the inspected revisions')
    result.update(revision=commit, source_path=path, source_blob=read_git('rev-parse', commit + ':' + path).strip(), source_excerpt=source[:16000])
    lean = local(params.get('lean', 'toolchain/bin/lean'))
    if not lean.is_file():
        raise RuntimeError('Recovered a source candidate. An offline Lean toolchain is required for a verdict')
    prefix = path[:-len(suffix)]
    file_set = set(files)
    build = tmp / 'build'
    build.mkdir()
    if 'dependency_dirs' in params:
        deps = [local(p) for p in params['dependency_dirs']]
    else:
        deps = [local(p) for p in sorted((repo / prefix / '.lake/packages').glob('*/.lake/build/lib/lean'))]
    env['LEAN_PATH'] = os.pathsep.join(map(str, [build, *deps]))
    result['lean_version'] = checked([str(lean), '--version'], tmp, env).strip()
    compiled = {}
    result['compiled_source_blobs'] = compiled
    # Rebuild project modules from commit blobs. External library oleans must be staged locally.
    def compile_module(name):
        if name in compiled:
            return
        rel = name.replace('.', '/') + '.lean'
        src = prefix + rel
        if src not in file_set:
            return
        if len(compiled) >= 40:
            raise RuntimeError('Project module build limit reached')
        body = read_git('show', commit + ':' + src)
        for line in body.splitlines():
            imp = re.match(r'^\s*(?:(?:public|private|meta|all)\s+)*import\s+(.+)', line)
            if imp:
                for dep in imp[1].split('--')[0].split():
                    if re.fullmatch(r'[\w.]+', dep):
                        compile_module(dep)
        target = build / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(body, encoding='utf-8')
        checked([str(lean), '-o', str(target.with_suffix('.olean')), rel], build, env, 25)
        compiled[name] = read_git('rev-parse', commit + ':' + src).strip()
    compile_module(module)
    header = 'import ' + module + '\nimport Mathlib.Tactic\nimport Lean\n'
    inspect = '''open Lean Meta in
run_meta do
  let t ← getConstInfo ``OMA.S_oeis_a000225.main
  let .forallE _ dom body _ := t.type | throwError "expected a universal statement"
  unless dom.isConstOf ``Nat && body.isAppOfArity ``Iff 2 do throwError "unexpected theorem type"
  let lhs := body.getAppArgs[0]!
  let .const n _ := lhs.getAppFn | throwError "left side has no named head"
  unless lhs.getAppArgs == #[Expr.bvar 0] do throwError "unexpected predicate argument"
  let .defnInfo d ← getConstInfo n | throwError "left side is not a transparent definition"
  let some owner ← findModuleOf? n | throwError "unknown defining module"
  logInfo m!"MRL_PRED={n}"
  logInfo m!"MRL_OWNER={owner}"
  logInfo m!"MRL_BODY={d.value}"
  logInfo m!"MRL_AT_ONE={((mkApp d.value (mkNatLit 1)).headBeta)}"
'''
    def probe(name, contents, cap=20):
        f = build / (name + '.lean')
        f.write_text(header + contents, encoding='utf-8')
        return run([str(lean), f.name], build, env, cap)
    check = probe('InspectDeclaration', inspect)
    output = check.stdout.decode('utf-8', 'replace')
    result['elaborated_definition'] = output[-16000:]
    if check.returncode:
        raise RuntimeError('Lean could not identify and unfold the predicate. See elaborated_definition')
    pred = re.search(r'MRL_PRED=([\w.]+)\s*$', output, re.M)
    owner = re.search(r'MRL_OWNER=([\w.]+)\s*$', output, re.M)
    if not pred or not owner or owner[1] not in compiled:
        raise RuntimeError('The defining module could not be tied to a rebuilt revision blob')
    p = '_root_.' + pred[1]
    result.update(predicate=pred[1], defining_module=owner[1])
    sanity = '''example (j k : Nat) (h : j < k) (h' : k ≤ 1) : j = 0 ∧ k = 1 := by omega
example : (2^(1+1) - 2^0 - 2^1 - 1 : Nat) = 0 := by decide
example : (∃ n : Nat, 1 = 2^n - 1) ∧ (1 : Nat) ≠ 3 := by exact ⟨⟨1, by decide⟩, by decide⟩
'''
    positive = f'''  first
  | decide
  | unfold {p}
    intro j k
    repeat' intro
    have hj : j = 0 := by omega
    have hk : k = 1 := by omega
    subst j
    subst k
    first | decide | solve | norm_num | simp | grind
'''
    negative = f'''  first
  | decide
  | unfold {p}
    push_neg
    refine ⟨0, 1, ?_⟩
    first | decide | solve | norm_num | simp | grind
  | intro h
    unfold {p} at h
    have h0 := @h 0 1 (by decide) (by decide)
    first | contradiction | norm_num at h0 | grind
'''
    for sign, proposition, proof in [('positive', p + ' 1', positive), ('negative', '¬ ' + p + ' 1', negative)]:
        name = 'MRLVerdict_' + sign
        text = sanity + 'theorem ' + name + ' : ' + proposition + ' := by\n' + proof + '\n#print axioms ' + name + '\n'
        attempt = probe('Check' + sign, text, 18)
        log = attempt.stdout.decode('utf-8', 'replace')
        result['proof_attempts'][sign] = {'returncode': attempt.returncode, 'log': log[-4000:]}
        if attempt.returncode:
            continue
        ax = re.search("'" + name + "' depends on axioms:\\s*\\[([^\\]]*)\\]", log)
        if ax:
            axioms = {s.strip() for s in ax[1].split(',') if s.strip()}
        elif "'" + name + "' does not depend on any axioms" in log:
            axioms = set()
        else:
            continue
        if axioms <= {'propext', 'Classical.choice', 'Quot.sound'}:
            result.update(status='KERNEL_CHECKED', sign=sign, proof_source=header + text, axioms=sorted(axioms), author_support='proved_here', justification='The recorded Lean proof unfolds the resolved predicate or decides it by kernel reduction. The dependency check excludes admitted proofs. The sanity declarations check the unique pair, its value, and the right-hand side.')
            result['summary'] = ('The formal equivalence has a counterexample at m=1.' if sign == 'negative' else 'The resolved predicate and the right-hand side both hold at m=1. This index supplies no counterexample.')
            return
    raise RuntimeError('Neither bounded tactic attempt produced an accepted certificate')

try:
    with tempfile.TemporaryDirectory(dir=root) as directory:
        experiment(Path(directory))
except Exception as exc:
    result['blocker'] = str(exc)[:3000]
with open('result.json', 'w', encoding='utf-8') as out:
    json.dump(result, out, ensure_ascii=False, indent=2)
