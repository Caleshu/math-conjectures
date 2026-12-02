# MathResearchLab experiment 65fb1e57-bff1-4307-8eaa-eb4cab507f28
# Recover and check the definition from a bundled Lean statement
# sha256(code) = 88da416e3b028be565eb914c6731909fade2a99c0a01671933be3d4a355be619
# parameters: {"max_seconds": 50, "max_entries": 20000, "max_file_bytes": 4000000, "max_total_bytes": 32000000, "max_record_chars": 100000}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import hashlib
import json
import os
import re
import time
from pathlib import Path

params = json.load(open(os.environ['MRL_PARAMS']))
root = Path.cwd()
start = time.monotonic()
limit = params['max_seconds']
namespace = 'OMA.S_oeis_a000225'
module = 'S_oeis_a000225.lean'
lex = re.compile(r"[^\W\d][\w']*|\d+|:=|->|=>|[^\s]", re.UNICODE)
comment_mark = re.compile(r'/-|-/|--|"')

def tokens(s):
    return ' '.join(lex.findall(s))

def uncomment(s):
    # Preserve token boundaries. Reject quoted syntax instead of interpreting it.
    out = []
    i = depth = 0
    while i < len(s):
        match = comment_mark.search(s, i)
        end = match.start() if match else len(s)
        if depth == 0:
            out.append(s[i:end])
        if not match:
            break
        mark = match.group()
        i = match.end()
        if mark == '/-':
            depth += 1
            out.append(' ')
        elif depth:
            if mark == '-/':
                depth -= 1
        elif mark == '--':
            newline = s.find('\n', i)
            i = len(s) if newline < 0 else newline + 1
            out.append(' ')
        else:
            return None
    return None if depth else ''.join(out)

def tests(x):
    values = {}
    def add(form, value, reason):
        values[tokens(form)] = (value, reason)
        values[tokens('(' + form + ')')] = (value, reason)
    for prime in ('Nat.Prime ' + x, x + '.Prime'):
        for nonprime in ('¬ ' + prime, '¬ (' + prime + ')'):
            add(nonprime, True, 'Zero is below the least natural prime.')
            for guard in ('1 < ' + x, x + ' > 1', '2 ≤ ' + x, x + ' ≥ 2'):
                for form in (guard + ' ∧ ' + nonprime, nonprime + ' ∧ ' + guard):
                    add(form, False, 'The lower bound on the candidate fails at zero.')
    for bind in ('∃ a b : ℕ, ', '∃ a b : Nat, ', '∃ a b, '):
        for bounds in ('1 < a ∧ 1 < b ∧ ', 'a > 1 ∧ b > 1 ∧ '):
            for equation in (x + ' = a * b', 'a * b = ' + x):
                add(bind + bounds + equation, False, 'Both factors would be at least two, so their product would be at least four.')
    return values

quantifiers = [tokens(q + g) + ' ' for q in ('∀ j k : ℕ, ', '∀ j k : Nat, ', '∀ j k, ') for g in ('j < k → k ≤ m → ', '0 ≤ j → j < k → k ≤ m → ', 'j < k ∧ k ≤ m → ', 'k ≤ m → j < k → ')]
quantifiers += [tokens('∀ k ≤ m, ∀ j < k, ') + ' ']
expressions = ['(2 ^ (m + 1) - 2 ^ j - 2 ^ k - 1)', '(2 ^ (m + 1) - 1 - 2 ^ j - 2 ^ k)']
inline = {}
for expr in expressions:
    inline.update(tests(expr))

def recognize(source):
    clean = uncomment(source)
    if clean is None:
        return None
    flat = tokens(clean)
    prefix, sep, rest = flat.partition(' theorem main : ')
    if not sep or 'AllComposite' not in rest.split(':=', 1)[0].split():
        return None
    ns_options = ['namespace ' + tokens(namespace) + ' ', 'namespace OMA namespace S_oeis_a000225 ']
    for ns in ns_options:
        pre, found, definitions = prefix.partition(ns)
        if found:
            break
    else:
        return None
    if not re.fullmatch(r'(?:import Mathlib(?: \. [A-Za-z_][\w]*)* )*(?:open (?:Nat|Finset) )*', pre):
        return None
    helper, separator, row = definitions.partition('def AllComposite ')
    if not separator:
        return None
    head = re.fullmatch(r'\( m : (?:ℕ|Nat) \) (?:\: Prop )?:= (.+)', row)
    if not head:
        return None
    allowed = dict(inline)
    if helper:
        h = re.fullmatch(r'def (IsComposite|Composite|isComposite|composite) \( (n|x|t) : (?:ℕ|Nat) \) (?:\: Prop )?:= (.+) ', helper)
        if not h:
            return None
        helper_name, var, body = h.groups()
        meaning = tests(var).get(body)
        if meaning is None:
            return None
        for expr in expressions:
            allowed[tokens(helper_name + ' ' + expr)] = meaning
    for q in quantifiers:
        if head[1].startswith(q):
            verdict = allowed.get(head[1][len(q):])
            if verdict is not None:
                return {'all_composite_at_1': verdict[0], 'refutes_reverse_at_1': not verdict[0], 'justification': verdict[1], 'matched_source_tokens': prefix}
    return None

# Controls exercise both verdicts, helper unfolding, and rejection of a changed guard.
control_prefix = 'import Mathlib\nnamespace ' + namespace + '\n'
row = 'def AllComposite (m : ℕ) : Prop := ∀ j k : ℕ, j < k → k ≤ m → '
end = '\ntheorem main : ∀ m : ℕ, AllComposite m ↔ True := sorry\nend ' + namespace
control = control_prefix + row + '¬ Nat.Prime ' + expressions[0] + end
assert recognize(control)['all_composite_at_1'] is True
factored = control_prefix + 'def Composite (n : ℕ) : Prop := ∃ a b : ℕ, 1 < a ∧ 1 < b ∧ n = a * b\n' + row + 'Composite ' + expressions[1] + end
assert recognize(factored)['refutes_reverse_at_1'] is True
assert recognize(factored.replace('k ≤ m →', 'k < m →')) is None
assert recognize('/- ' + factored + ' -/') is None

hits = []
unrecognized = []
counts = {'directory_entries': 0, 'files_read': 0, 'bytes_read': 0, 'candidate_records': 0, 'oversize_or_budget_skips': 0, 'read_or_decode_errors': 0}
stop = None

def inspect(s, origin):
    if 'AllComposite' not in s or 'S_oeis_a000225' not in s:
        return
    counts['candidate_records'] += 1
    digest = hashlib.sha256(s.encode('utf-8', errors='surrogatepass')).hexdigest()
    record = {'origin': origin, 'source_text_sha256': digest}
    if len(s) > params['max_record_chars']:
        record['reason'] = 'record length limit'
        unrecognized.append(record)
        return
    match = recognize(s)
    if match is None:
        record['reason'] = 'no complete match to the supported module prefix and formula grammar'
        unrecognized.append(record)
    else:
        hits.append(dict(record, **match))

def inspect_json(obj, origin):
    stack = [(obj, origin)]
    while stack and time.monotonic() - start < limit:
        value, loc = stack.pop()
        if isinstance(value, str):
            inspect(value, loc)
        elif isinstance(value, dict):
            # Some statement corpora store the imports and the statement separately.
            header = value.get('header')
            stmt = value.get('formal_statement')
            if isinstance(header, str) and isinstance(stmt, str):
                inspect(header + '\n' + stmt, loc + '[header + formal_statement]')
            stack.extend((v, loc + '[' + repr(k) + ']') for k, v in value.items() if isinstance(v, (str, list, dict)))
        elif isinstance(value, list):
            stack.extend((v, loc + '[' + str(i) + ']') for i, v in enumerate(value) if isinstance(v, (str, list, dict)))

pending = [root]
while pending and not stop:
    directory = pending.pop()
    try:
        with os.scandir(directory) as entries:
            for entry in entries:
                counts['directory_entries'] += 1
                if counts['directory_entries'] > params['max_entries'] or time.monotonic() - start >= limit:
                    stop = 'entry or time limit'
                    break
                if entry.is_symlink():
                    continue
                path = Path(entry.path)
                if entry.is_dir(follow_symlinks=False):
                    if entry.name not in ('.git', '__pycache__'):
                        pending.append(path)
                    continue
                if not entry.is_file(follow_symlinks=False) or (path.name != module and path.suffix not in ('.json', '.jsonl')) or path.name == 'result.json' or path.resolve() == Path(os.environ['MRL_PARAMS']).resolve():
                    continue
                size = entry.stat(follow_symlinks=False).st_size
                if size > params['max_file_bytes'] or counts['bytes_read'] + size > params['max_total_bytes']:
                    counts['oversize_or_budget_skips'] += 1
                    continue
                try:
                    raw = path.read_bytes()
                    counts['files_read'] += 1
                    counts['bytes_read'] += len(raw)
                    if b'AllComposite' not in raw and b'S_oeis_a000225' not in raw:
                        continue
                    source = raw.decode('utf-8-sig')
                    origin = str(path.relative_to(root))
                    if path.name == module:
                        inspect(source, origin)
                    elif path.suffix == '.json':
                        inspect_json(json.loads(source), origin)
                    else:
                        for i, line in enumerate(source.splitlines(), 1):
                            if time.monotonic() - start >= limit:
                                stop = 'time limit'
                                break
                            if 'AllComposite' in line:
                                try:
                                    inspect_json(json.loads(line), origin + ':' + str(i))
                                except (ValueError, RecursionError):
                                    counts['read_or_decode_errors'] += 1
                except (OSError, ValueError, RecursionError):
                    counts['read_or_decode_errors'] += 1
                if stop:
                    break
    except OSError:
        counts['read_or_decode_errors'] += 1
if time.monotonic() - start >= limit:
    stop = 'time limit'
verdicts = {hit['all_composite_at_1'] for hit in hits}
if len(verdicts) == 2:
    summary = 'Conflicting source copies give opposite verdicts. Revision identification is required.'
elif verdicts == {False}:
    summary = 'Each matched source rejects m=1. The source-level counterexample applies to the recorded copies; check the source identity against the intended revision.'
elif verdicts == {True}:
    summary = 'Each matched source accepts m=1. This witness fails for the recorded copies; check the source identity against the intended revision.'
else:
    summary = 'No recognized defining source was recovered within the search limits. The formal verdict remains undetermined.'
result = {'summary': summary, 'matches': hits, 'unrecognized_records': unrecognized, 'counts': counts, 'limits': params, 'early_stop': stop, 'sanity_checks_passed': True, 'kernel_checked': False}
with open('result.json', 'w') as output:
    json.dump(result, output, ensure_ascii=True)
