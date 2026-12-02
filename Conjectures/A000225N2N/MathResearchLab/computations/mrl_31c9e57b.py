# MathResearchLab experiment 31c9e57b-2768-4d3d-96ea-d0456d356bbe
# Kernel check of the boundary case against the staged OMA module
# sha256(code) = 38f17da01bbec75e403eb7a5dbb02189d044cf3e0f23aae4ea838763e40e0dfa
# parameters: {"lean": "toolchain/bin/lean", "olean_paths": [".lake/build/lib/lean"]}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, re, subprocess, time
from pathlib import Path

params = json.load(open(os.environ['MRL_PARAMS']))
root = Path.cwd().resolve()
start = time.monotonic()
A = 'OMA.S_oeis_a000225.AllComposite'
module = 'OMAStatements.S_oeis_a000225'
result = {'summary': 'No declaration-linked verdict.', 'checked_indices': [], 'attempts': []}

def local(name):
    path = (root / name).resolve()
    if not path.is_relative_to(root):
        raise ValueError('A staged path must be inside the working directory')
    return path

def invoke(label, source, exe, env, limit):
    try:
        p = subprocess.run([str(exe), '--stdin'], input=source, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=root, env=env, timeout=limit)
        output = p.stdout
        status = 'ACCEPTED' if p.returncode == 0 else 'LEAN_ERROR'
    except subprocess.TimeoutExpired as err:
        output = err.stdout or b''
        if isinstance(output, bytes):
            output = output.decode(errors='replace')
        status = 'TIMEOUT'
    result['attempts'].append({'label': label, 'status': status, 'output': output})
    return status, output

def audited(output, name):
    quoted = re.escape("'" + name + "'")
    if re.search(quoted + r' does not depend on any axioms', output):
        return True
    match = re.search(quoted + r' depends on axioms:\s*\[([^\]]*)\]', output)
    return bool(match) and {s.strip() for s in match.group(1).split(',')} <= {'propext', 'Classical.choice', 'Quot.sound'}

assert audited("'boundaryCheck' does not depend on any axioms", 'boundaryCheck')
assert not audited("'boundaryCheck' depends on axioms: [sorryAx]", 'boundaryCheck')

def run():
    exe = local(params.get('lean', 'toolchain/bin/lean'))
    paths = [local(s) for s in params.get('olean_paths', ['.lake/build/lib/lean'])]
    packages = local('.lake/packages')
    if packages.is_dir():
        paths += [local(p) for p in sorted(packages.glob('*/.lake/build/lib/lean'))]
    target = Path(*module.split('.')).with_suffix('.olean')
    staged = [local(p / target) for p in paths if (p / target).is_file()]
    if not exe.is_file() or not os.access(exe, os.X_OK) or not staged:
        result['summary'] = 'Skipped. This run needs a staged Lean executable and the actual OMA module in the configured local import paths.'
        return
    result['staged_module'] = str(staged[0].relative_to(root))
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, paths)), LEAN_SYSROOT=str(exe.parent.parent))
    header = 'import ' + module + '\nimport Mathlib\nset_option autoImplicit false\nset_option pp.width 240\n'
    preflight = header + '#print ' + A + '\n#check OMA.S_oeis_a000225.main\ntheorem boundarySanity : (2 : Nat)^2 - 1 - 2 - 1 = 0 := by decide\n#print axioms boundarySanity\n'
    status, output = invoke('definition and arithmetic control', preflight, exe, env, 24)
    if status != 'ACCEPTED' or not audited(output, 'boundarySanity'):
        result['summary'] = 'The staged import or arithmetic control did not pass. See the preflight output.'
        return
    for negative in (True, False):
        goal = ('¬ ' if negative else '') + A + ' 1'
        tactics = ['  first', '  | decide', '  | (simp [' + A + '] <;> decide)']
        if negative:
            tactics += ['  | (unfold ' + A + '; push_neg; refine ⟨0, 1, ?_⟩ <;> norm_num)', '  | (intro h; have h0 := @h 0 1 (by decide) (by decide); norm_num at h0)']
        else:
            tactics += ['  | (unfold ' + A + '; intro j k hj hk; have hj0 : j = 0 := by omega; have hk1 : k = 1 := by omega; subst j; subst k; norm_num)']
        source = header + 'theorem boundaryCheck : ' + goal + ' := by\n' + '\n'.join(tactics) + '\n#print axioms boundaryCheck\n'
        if negative:
            source += 'theorem boundaryRefutation : ¬ (∀ m : Nat, ' + A + ' m ↔ (∃ n : Nat, m = 2^n - 1) ∧ m ≠ 3) := by\n  intro h\n  exact boundaryCheck ((h 1).2 ⟨⟨1, by decide⟩, by decide⟩)\n#print axioms boundaryRefutation\n'
        remaining = 98 - (time.monotonic() - start)
        if remaining < 1:
            break
        status, output = invoke('negative' if negative else 'positive', source, exe, env, min(35, remaining))
        if status == 'ACCEPTED' and audited(output, 'boundaryCheck') and (not negative or audited(output, 'boundaryRefutation')):
            result.update(checked_indices=[1], all_composite_at_one=not negative, checked_source=source)
            result['summary'] = 'Lean checked the negative boundary verdict and the resulting refutation.' if negative else 'Lean checked the positive boundary verdict. The proposed counterexample at index 1 fails for this declaration.'
            return
    result['summary'] = 'The definition was printed. Neither polarity produced an accepted, axiom-audited certificate within the tactic and time limits.'

try:
    run()
except (OSError, ValueError) as err:
    result['summary'] = 'Staging or invocation failed: ' + str(err)
Path('result.json').write_text(json.dumps(result))
