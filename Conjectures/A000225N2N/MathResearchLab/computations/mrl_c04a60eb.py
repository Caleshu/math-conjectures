# MathResearchLab experiment c04a60eb-16f2-4101-96ec-4b53893a609e
# Recover the declaration from a superseded Git revision
# sha256(code) = cc71e53a375cf5f54cf273ce219d46673faec1b1c514fdccd8df70dbfd45e579
# parameters: {"module_path": "OMAStatements/S_oeis_a000225.lean", "max_commits": 32}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import hashlib
import json, os
import re
import time
import zlib
from pathlib import Path

params = json.load(open(os.environ["MRL_PARAMS"]))
root = Path.cwd().resolve()
git = root / '.git'
module = params['module_path'].split('/')
limit = min(64, max(1, int(params['max_commits'])))
object_limit = 2 * 1024 * 1024
hex_id = re.compile(rb'[0-9a-f]{40}')
deadline = time.monotonic() + 25


def local_file(path):
    path = path.resolve()
    if not path.is_relative_to(root) or not path.is_file():
        raise ValueError('local regular file unavailable')
    return path


def verify(raw, oid):
    if hashlib.sha1(raw).hexdigest() != oid:
        raise ValueError('object hash mismatch')
    header, body = raw.split(b'\0', 1)
    kind, size = header.split(b' ', 1)
    if size != str(len(body)).encode():
        raise ValueError('object length mismatch')
    return kind, body


def read_object(oid):
    if time.monotonic() >= deadline:
        raise TimeoutError('time budget reached')
    if not hex_id.fullmatch(oid.encode()):
        raise ValueError('invalid SHA-1 object name')
    path = local_file(git / 'objects' / oid[:2] / oid[2:])
    with path.open('rb') as stream:
        packed = stream.read(object_limit + 1)
    if len(packed) > object_limit:
        raise ValueError('compressed object exceeds limit')
    decoder = zlib.decompressobj()
    raw = decoder.decompress(packed, object_limit + 1)
    if len(raw) > object_limit or not decoder.eof or decoder.unused_data:
        raise ValueError('oversized or invalid loose object')
    return verify(raw, oid)


def recover(commit, parts, read):
    kind, body = read(commit)
    first = body.partition(b'\n')[0]
    if kind != b'commit' or not re.fullmatch(rb'tree [0-9a-f]{40}', first):
        raise ValueError('invalid commit tree header')
    oid = first[5:].decode()
    for index, part in enumerate(parts):
        kind, tree = read(oid)
        if kind != b'tree':
            raise ValueError('expected directory tree')
        offset = 0
        while offset < len(tree):
            end = tree.index(b'\0', offset)
            mode, name = tree[offset:end].split(b' ', 1)
            child = tree[end + 1:end + 21]
            if len(child) != 20:
                raise ValueError('truncated tree entry')
            offset = end + 21
            if name == part.encode():
                modes = (b'100644', b'100755') if index == len(parts) - 1 else (b'40000',)
                if mode not in modes:
                    raise ValueError('unexpected tree entry mode')
                oid = child.hex()
                break
        else:
            return None
    kind, source = read(oid)
    if kind != b'blob':
        raise ValueError('expected source blob')
    return oid, source


# Exercise the full commit-to-file walk and a missing-path control in memory.
fixture = {}
def put(kind, data):
    raw = kind + b' ' + str(len(data)).encode() + b'\0' + data
    oid = hashlib.sha1(raw).hexdigest()
    fixture[oid] = raw
    return oid

sample = b'def TestPredicate (_ : Nat) : Prop := False\n'
blob = put(b'blob', sample)
subtree = put(b'tree', b'100644 Test.lean\0' + bytes.fromhex(blob))
tree = put(b'tree', b'40000 Example\0' + bytes.fromhex(subtree))
commit = put(b'commit', b'tree ' + tree.encode() + b'\n\nfixture\n')
def fixture_read(oid):
    return verify(fixture[oid], oid)

assert recover(commit, ['Example', 'Test.lean'], fixture_read) == (blob, sample)
assert recover(commit, ['Example', 'Missing.lean'], fixture_read) is None
try:
    verify(fixture[blob] + b'x', blob)
except ValueError:
    pass
else:
    raise AssertionError('corrupt object accepted')

out = {'sanity_check': 'passed', 'module_path': '/'.join(module), 'commit_limit': limit,
       'reflog_byte_limit': 65536, 'object_byte_limit': object_limit,
       'eligible_revisions_in_tail': 0, 'attempts': [], 'sources': {}}
try:
    log = local_file(git / 'logs' / 'HEAD')
    with log.open('rb') as stream:
        size = stream.seek(0, 2)
        start = max(0, size - 65536)
        stream.seek(start)
        tail = stream.read(65536)
    if start:
        tail = tail.partition(b'\n')[2]
    rows = []
    for line in tail.splitlines():
        fields = line.split(b' ', 2)
        if len(fields) == 3 and all(hex_id.fullmatch(x) for x in fields[:2]):
            rows.append([x.decode() for x in fields[:2]])
    if not rows:
        raise ValueError('no complete SHA-1 reflog entries in bounded tail')
    latest = rows[-1][1]
    seen = {latest, '0' * 40}
    previous = []
    for old, new in reversed(rows):
        for oid in (new, old):
            if oid not in seen:
                previous.append(oid)
                seen.add(oid)
    out['eligible_revisions_in_tail'] = len(previous)
    for oid in previous[:limit]:
        if time.monotonic() >= deadline:
            out['stop_reason'] = 'time budget reached'
            break
        entry = {'commit': oid}
        out['attempts'].append(entry)
        try:
            item = recover(oid, module, read_object)
            if item is None:
                entry['status'] = 'path absent in inspected tree'
                continue
            source_id, data = item
            entry['blob'] = source_id
            if len(data) > 65536:
                entry['status'] = 'blob located, exceeds source reporting limit'
                continue
            out['sources'][source_id] = data.decode('utf-8')
            entry['status'] = 'complete module recovered'
            if len(out['sources']) == 3:
                out['stop_reason'] = 'three distinct module versions recovered'
                break
        except (ValueError, OSError, zlib.error) as exc:
            entry['status'] = 'incomplete object walk'
            entry['reason'] = str(exc)
    out['summary'] = ('Recovered %d distinct historical module texts from %d attempted revisions. '
                      'Only local loose SHA-1 objects were decoded. An incomplete walk leaves path membership unknown.'
                      % (len(out['sources']), len(out['attempts'])))
except (ValueError, OSError) as exc:
    out['summary'] = 'Historical evidence unavailable under the specified bounds.'
    out['reason'] = str(exc)
with open('result.json', 'w') as stream:
    json.dump(out, stream, ensure_ascii=True)
