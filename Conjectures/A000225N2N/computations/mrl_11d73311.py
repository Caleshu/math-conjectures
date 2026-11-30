# MathResearchLab experiment 11d73311-0238-4bf0-ae20-c8b0a892e06d
# Verify the revision-to-source link and inspect the predicate at zero
# sha256(code) = 1507de5e60df7492d6c59e78b0bc8de251145d6e9b1a5b607d740d8f41343c10
# parameters: {"provider_record": null, "revision_keys": [], "git_objects": {}}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import base64
import hashlib
import json
import os
import re

params = json.load(open(os.environ['MRL_PARAMS']))
MODULE_PATH = 'OMAStatements/S_oeis_a000225.lean'


def git_id(kind, data, algorithm):
    header = f'{kind} {len(data)}\0'.encode('ascii')
    return hashlib.new(algorithm, header + data).hexdigest()


def recover(commit, path, objects):
    if not isinstance(commit, str) or not re.fullmatch(r'[0-9a-f]{40}|[0-9a-f]{64}', commit):
        raise ValueError('The record must identify a full Git commit ID')
    algorithm = 'sha1' if len(commit) == 40 else 'sha256'
    width = len(commit) // 2

    def payload(oid, kind):
        if oid not in objects:
            raise ValueError(f'Missing {kind} payload {oid}')
        data = base64.b64decode(objects[oid], validate=True)
        if git_id(kind, data, algorithm) != oid:
            raise ValueError(f'Invalid {kind} payload for {oid}')
        return data

    first_line = payload(commit, 'commit').split(b'\n', 1)[0]
    tree_line = re.fullmatch(rb'tree ([0-9a-f]+)', first_line)
    if not tree_line or len(tree_line[1]) != len(commit):
        raise ValueError('Malformed commit tree reference')
    oid = tree_line[1].decode('ascii')
    parts = path.split('/')
    for depth, part in enumerate(parts):
        tree = payload(oid, 'tree')
        pos = 0
        matches = []
        while pos < len(tree):
            end = tree.index(b'\0', pos)
            mode, name = tree[pos:end].split(b' ', 1)
            child = tree[end + 1:end + 1 + width]
            if len(child) != width:
                raise ValueError('Truncated tree entry')
            if name == part.encode('utf-8'):
                matches.append((mode, child.hex()))
            pos = end + 1 + width
        if len(matches) != 1:
            raise ValueError(f'Expected one entry for {part!r} in tree {oid}')
        mode, oid = matches[0]
        allowed = (b'100644', b'100755') if depth == len(parts) - 1 else (b'40000',)
        if mode not in allowed:
            raise ValueError(f'Unexpected Git mode for {part!r}')
    return oid, payload(oid, 'blob').decode('utf-8')


def tokens(text):
    return re.findall(r'\w+(?:\.\w+)*|:=|\S', text)


def direct_reading(source):
    # Compare the entire definition, including its guards. A keyword hit alone
    # cannot classify the predicate. Skip nested Lean comments lexically.
    chunks = []
    pos = 0
    nesting = 0
    while pos < len(source):
        if source.startswith('/-', pos):
            nesting += 1
            chunks.append(' ')
            pos += 2
        elif nesting and source.startswith('-/', pos):
            nesting -= 1
            pos += 2
        elif nesting:
            pos += 1
        elif source.startswith('--', pos):
            end = source.find('\n', pos)
            pos = len(source) if end < 0 else end
            chunks.append(' ')
        elif source[pos] in ('"', '`'):
            return None
        else:
            chunks.append(source[pos])
            pos += 1
    if nesting:
        return None
    ts = tokens(''.join(chunks))
    while len(ts) >= 2 and ts[0] == 'import' and re.fullmatch(r'Mathlib(?:\.\w+)*', ts[1]):
        ts = ts[2:]
    if 'theorem' not in ts:
        return None
    end = ts.index('theorem')
    if ts[end:end + 3] != ['theorem', 'main', ':']:
        return None
    expr = '(2 ^ (m + 1) - 2 ^ j - 2 ^ k - 1)'
    predicates = [(f'¬ Nat.Prime {expr}', True), (f'∃ a b : ℕ, 1 < a ∧ 1 < b ∧ {expr} = a * b', False), (f'∃ a b : ℕ, 1 < a ∧ 1 < b ∧ a * b = {expr}', False)]
    for namespace in ('namespace OMA.S_oeis_a000225', 'namespace OMA namespace S_oeis_a000225'):
        for binder in ('∀ j k : ℕ,', '∀ (j k : ℕ),'):
            for guards in ('j < k → k ≤ m →', '0 ≤ j → j < k → k ≤ m →'):
                prefix = f'{namespace} def AllComposite (m : ℕ) : Prop := {binder} {guards}'
                for predicate, accepts in predicates:
                    if ts[:end] == tokens(f'{prefix} {predicate}'):
                        return {'predicate': predicate, 'accepts_zero': accepts, 'counterexample_at_one': not accepts}
    return None


def investigate():
    # Synthetic controls exercise both verdicts and a changed guard that must
    # remain unclassified. These fixtures supply no evidence about the target.
    start = 'import Mathlib\nnamespace OMA.S_oeis_a000225\ndef AllComposite (m : ℕ) : Prop := ∀ j k : ℕ, j < k → k ≤ m → '
    end = '\ntheorem main : True := by trivial\nend OMA.S_oeis_a000225'
    term = '(2 ^ (m + 1) - 2 ^ j - 2 ^ k - 1)'
    positive = start + '¬ Nat.Prime ' + term + end
    negative = start + '∃ a b : ℕ, 1 < a ∧ 1 < b ∧ a * b = ' + term + end
    assert direct_reading(positive)['accepts_zero'] is True
    assert direct_reading(negative)['accepts_zero'] is False
    assert direct_reading(negative.replace('k ≤ m', 'k < m')) is None
    assert git_id('blob', b'', 'sha1') == 'e69de29bb2d1d6434b8b29ae775ad8c2e48c5391'
    record = params.get('provider_record')
    if record is None:
        return {'summary': 'Missing provider revision record. No target source or formal verdict obtained.', 'module_path': MODULE_PATH}
    # revision_keys is the sequence of JSON keys or list indices locating the
    # commit in the actual provider record. Its provenance is an input premise.
    revision = record
    for key in params['revision_keys']:
        revision = revision[key]
    path = params.get('source_path', MODULE_PATH)
    if path != MODULE_PATH and not path.endswith('/' + MODULE_PATH):
        raise ValueError('Path does not name the requested module')
    if any(p in ('', '.', '..') for p in path.split('/')):
        raise ValueError('Expected a repository-relative Git path')
    # git_objects maps full object IDs to base64 of uncompressed Git payloads,
    # excluding the type/size header. Only objects on this path are needed.
    blob, source = recover(revision, path, params.get('git_objects', {}))
    reading = direct_reading(source)
    if reading is None:
        summary = 'Pinned source recovered. Its definition needs direct inspection.'
    elif reading['accepts_zero']:
        summary = 'The pinned definition uses negated primality. Both sides hold at m=1.'
    else:
        summary = 'The pinned definition requires a nontrivial factorization. m=1 refutes the equivalence.'
    return {'summary': summary, 'revision': revision, 'source_path': path, 'blob': blob, 'source': source, 'literal_source_reading': reading, 'lean_compiler_invoked': False}


try:
    result = investigate()
except (KeyError, IndexError, TypeError, ValueError) as exc:
    result = {'summary': 'Revision-to-source verification incomplete.', 'reason': str(exc)}
with open('result.json', 'w') as out:
    json.dump(result, out, ensure_ascii=False)
