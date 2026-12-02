# MathResearchLab experiment 932e5a6c-2bc2-42ae-b10d-476892ac90be
# Recover the boundary verdict from an exported declaration value
# sha256(code) = 233eaf63191351c2e2de1d962cd2666bbbfc3346997e03f50404ebaaebab5648
# parameters: {"seconds": 45, "max_rows": 100000, "max_files": 200, "max_file_bytes": 8388608}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import hashlib
import json
import os
import re
import sqlite3
import time
from pathlib import Path

params = json.load(open(os.environ['MRL_PARAMS']))
name = 'OMA.S_oeis_a000225.AllComposite'
deadline = time.monotonic() + min(70, int(params['seconds']))
max_bytes = min(16 * 1024 * 1024, int(params['max_file_bytes']))
max_rows = min(200000, int(params['max_rows']))
max_files = min(500, int(params['max_files']))
max_hits = 30
findings = []
limits = set()
errors = []
counts = dict(files_opened=0, rows_examined=0, exact_name_rows=0, recognized=0)

# Keep identifiers as tokens. In particular, a substring of a name or a
# formula with a different final conjunct cannot satisfy a template.
def tokens(s):
    return tuple(re.findall(r'[\w.]+|:=|=>|!=|[^\s]', s))


def unparen(t):
    while len(t) >= 2 and t[0] == '(' and t[-1] == ')':
        depth = 0
        for i, symbol in enumerate(t):
            depth += (symbol == '(') - (symbol == ')')
            if depth <= 0:
                break
        if i != len(t) - 1 or depth != 0:
            break
        t = t[1:-1]
    return t


templates = {}
for nat in ('Nat', 'ℕ'):
    for binder in ('fun m =>', f'fun (m : {nat}) =>'):
        for quantifier in ('∀ j k,', f'∀ j k : {nat},', f'∀ (j k : {nat}),'):
            for guards in ('j < k → k ≤ m →', 'k ≤ m → j < k →', '0 ≤ j → j < k → k ≤ m →'):
                for candidate in ('2 ^ (m + 1) - 2 ^ j - 2 ^ k - 1', '2 ^ (m + 1) - 1 - 2 ^ j - 2 ^ k'):
                    x = '(' + candidate + ')'
                    rules = [('¬ Nat.Prime ' + x, 'nonprime'), ('¬ (Nat.Prime ' + x + ')', 'nonprime')]
                    for factors in ('∃ a b,', f'∃ a b : {nat},'):
                        for eq in (x + ' = a * b', 'a * b = ' + x):
                            rules.append((factors + ' 1 < a ∧ 1 < b ∧ ' + eq, 'strict_factors'))
                            rules.append((factors + ' a ≠ 1 ∧ b ≠ 1 ∧ ' + eq, 'nonunit_factors'))
                    for test, rule in rules:
                        key = tokens(' '.join((binder, quantifier, guards, test)))
                        assert templates.setdefault(key, rule) == rule


def classify(typ, val):
    if not isinstance(typ, str) or not isinstance(val, str) or len(val) > 8192 or len(typ) > 128:
        return None
    if unparen(tokens(typ)) not in (tokens('Nat → Prop'), tokens('ℕ → Prop')):
        return None
    return templates.get(unparen(tokens(val)))


# Hand-verifiable certificates selected only after a full term match.
certificates = {
    'strict_factors': (False, 'Every natural a,b with 1<a and 1<b satisfies a*b ≥ 4. The candidate 0 therefore fails the existential test.'),
    'nonunit_factors': (True, 'Take a=b=0. Both differ from 1 and their product is 0.'),
    'nonprime': (True, 'Every natural prime is at least 2, so Nat.Prime 0 is false and its negation holds.')
}
base = 'fun m => ∀ j k : Nat, j < k → k ≤ m → '
x = '(2 ^ (m + 1) - 2 ^ j - 2 ^ k - 1)'
assert classify('Nat → Prop', base + '¬ Nat.Prime ' + x) == 'nonprime'
assert classify('Nat → Prop', base + '∃ a b, 1 < a ∧ 1 < b ∧ ' + x + ' = a * b') == 'strict_factors'
assert classify('Nat → Prop', base + '∃ a b, a ≠ 1 ∧ b ≠ 1 ∧ ' + x + ' = a * b') == 'nonunit_factors'
assert classify('Nat → Prop', base + 'Nat.Prime ' + x) is None
assert classify('Nat → Prop', base.replace('k ≤ m', 'k < m') + '¬ Nat.Prime ' + x) is None
assert classify('Int → Prop', base + '¬ Nat.Prime ' + x) is None
pairs = [(j, k) for k in range(2) for j in range(k)]
assert pairs == [(0, 1)]
assert 2**2 - 2**0 - 2**1 - 1 == 0

name_keys = ('full_name', 'fullName', 'declName', 'decl_name', 'name')
type_keys = ('type', 'type_pp', 'pretty_type', 'declaration_type')
value_keys = ('value', 'value_pp', 'pretty_value', 'body')


def stopped():
    if time.monotonic() >= deadline:
        limits.add('time limit')
    if counts['rows_examined'] >= max_rows:
        limits.add('row limit')
    if len(findings) >= max_hits:
        limits.add('finding limit')
    return bool(limits.intersection({'time limit', 'row limit', 'finding limit'}))


def check(row, location):
    counts['rows_examined'] += 1
    if not isinstance(row, dict) or not any(row.get(k) == name for k in name_keys):
        return
    counts['exact_name_rows'] += 1
    recognized = False
    for tk in type_keys:
        for vk in value_keys:
            typ, val = row.get(tk), row.get(vk)
            rule = classify(typ, val)
            if rule is None:
                continue
            verdict, proof = certificates[rule]
            counts['recognized'] += 1
            findings.append(dict(location=location, declaration=name, type_field=tk, value_field=vk, type=typ, value=val, value_sha256=hashlib.sha256(val.encode()).hexdigest(), verdict_at_one_if_faithful=verdict, author_support='proved_here', justification='For naturals j<k≤1 the unique pair is (0,1), giving 4−1−2−1=0 in either matched subtraction order. ' + proof, provenance='Identity of dataset revision with the target must be established separately.'))
            recognized = True
    if not recognized:
        preview = {k: row[k][:2000] for k in type_keys + value_keys if isinstance(row.get(k), str)}
        findings.append(dict(location=location, declaration=name, status='exact name, unrecognized term or missing field', preview=preview))


def json_records(obj):
    if isinstance(obj, list):
        return obj
    if isinstance(obj, dict):
        for key in ('declarations', 'records', 'rows'):
            if isinstance(obj.get(key), list):
                return obj[key]
    return (obj,)


def quoted(identifier):
    return '"' + identifier.replace('"', '""') + '"'


def scan_db(path, data):
    # Deserialize into RAM so SQLite never opens a sidecar or an attached file.
    db = sqlite3.connect(':memory:')
    try:
        db.deserialize(data)
        db.execute('PRAGMA trusted_schema=OFF')
        db.execute('PRAGMA temp_store=MEMORY')
        db.execute('PRAGMA query_only=ON')
        db.set_progress_handler(lambda: int(time.monotonic() >= deadline), 1000)
        for schema, table, kind, *_ in db.execute('PRAGMA table_list'):
            if stopped():
                break
            if schema != 'main' or kind != 'table' or table.startswith('sqlite_'):
                continue
            # Scan only ordinary stored columns. Exclude generated columns.
            cols = {r[1] for r in db.execute('PRAGMA table_xinfo(' + quoted(table) + ')') if r[6] == 0}
            wanted = [k for k in name_keys + type_keys + value_keys if k in cols]
            if not cols.intersection(name_keys) or not cols.intersection(value_keys):
                continue
            query = 'SELECT ' + ','.join(map(quoted, wanted)) + ' FROM ' + quoted(table)
            for i, values in enumerate(db.execute(query)):
                if stopped():
                    break
                check(dict(zip(wanted, values)), [str(path), table, i])
    finally:
        db.close()


suffixes = {'.db', '.sqlite', '.sqlite3', '.json', '.jsonl', '.ndjson'}
param_path = Path(os.environ['MRL_PARAMS']).resolve()
for folder, dirs, files in os.walk('.', followlinks=False):
    dirs[:] = sorted(d for d in dirs if d != '.git' and not (Path(folder) / d).is_symlink())
    if stopped() or counts['files_opened'] >= max_files:
        break
    for filename in sorted(files):
        if stopped() or counts['files_opened'] >= max_files:
            break
        p = Path(folder) / filename
        ext = p.suffix.lower()
        if ext not in suffixes or p.is_symlink() or p.name == 'result.json' or p.resolve() == param_path or not p.is_file():
            continue
        try:
            if p.stat().st_size > max_bytes:
                limits.add('oversized file skipped')
                continue
            counts['files_opened'] += 1
            if ext in ('.jsonl', '.ndjson'):
                with p.open('rb') as f:
                    for line_no, line in enumerate(f, 1):
                        if stopped():
                            break
                        if line.strip():
                            check(json.loads(line), [str(p), line_no])
            elif ext == '.json':
                # Limit object expansion for a monolithic JSON document.
                if p.stat().st_size > 2 * 1024 * 1024:
                    limits.add('monolithic JSON above 2 MiB skipped')
                    continue
                for i, obj in enumerate(json_records(json.loads(p.read_bytes()))):
                    if stopped():
                        break
                    check(obj, [str(p), i])
            else:
                scan_db(p, p.read_bytes())
        except (OSError, ValueError, RecursionError, sqlite3.Error, AttributeError) as e:
            if len(errors) < 20:
                errors.append([str(p), str(e)[:300]])
            limits.add('unreadable or unsupported input')
if counts['files_opened'] >= max_files:
    limits.add('file limit reached')
verdicts = {r['verdict_at_one_if_faithful'] for r in findings if 'verdict_at_one_if_faithful' in r}
if len(verdicts) == 2:
    summary = 'Conflicting exported values give opposite boundary verdicts. Revision provenance is decisive.'
elif verdicts:
    summary = 'A recognized export gives a conditional boundary verdict. Inspect its exact value and establish target-revision provenance.'
else:
    summary = 'No recognized declaration value in the inspected records. The formal verdict remains unresolved.'
with open('result.json', 'w') as f:
    json.dump(dict(summary=summary, counts=counts, findings=findings, errors=errors, limits=sorted(limits), bounds=dict(seconds=params['seconds'], max_rows=max_rows, max_files=max_files, max_file_bytes=max_bytes, max_findings_before_next_row=max_hits), scope='Working-directory declaration records only. Matching is syntactic, restricted to the listed fields, binders, guards, candidate expressions, and arithmetic tests. SQLite inspection uses the main database image only.'), f, ensure_ascii=False)
