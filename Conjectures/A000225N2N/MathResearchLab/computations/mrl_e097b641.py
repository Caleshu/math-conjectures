# MathResearchLab experiment e097b641-1c57-459e-95ef-35474f853e2d
# Recover the declaration from historical Git trees without a reflog
# sha256(code) = ee531d3b8f030b69dd7ee759b00be4e9f1fad5714de02ef74bbe720a471fff58
# parameters: {"objects_dir": ".git/objects", "paths": ["OMAStatements/S_oeis_a000225.lean", "FormalConjectures/OMAStatements/S_oeis_a000225.lean"], "commit_ids": [], "max_commits": 512, "max_objects": 60000, "seconds": 50}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import hashlib
import json
import os
import re
import struct
import time
import zlib
from collections import Counter
from functools import lru_cache
from pathlib import Path

params = json.load(open(os.environ['MRL_PARAMS']))
root = Path.cwd().resolve()
end = time.monotonic() + min(80, params.get('seconds', 50))
limit = 2 * 1024 * 1024
stats = Counter()
findings = {}
errors = []

class Budget(Exception):
    pass

def tick():
    if time.monotonic() >= end:
        raise Budget('time limit')

def local(path):
    p = Path(path).resolve()
    if not p.is_relative_to(root):
        raise ValueError('path outside workspace')
    return p

def note(e):
    stats['read_or_format_errors'] += 1
    if len(errors) < 8:
        errors.append(str(e)[:240])

def digest(kind, data):
    return hashlib.sha1(kind + b' ' + str(len(data)).encode() + b'\0' + data).digest()

def varint(data, i):
    value = 0
    shift = 0
    while shift <= 63:
        b = data[i]
        i += 1
        value |= (b & 127) << shift
        if b < 128:
            return value, i
        shift += 7
    raise ValueError('oversized delta integer')

def apply_delta(base, delta):
    old, i = varint(delta, 0)
    size, i = varint(delta, i)
    if old != len(base) or size > limit:
        raise ValueError('delta size mismatch or limit')
    out = bytearray()
    while i < len(delta):
        tick()
        op = delta[i]
        i += 1
        if op & 128:
            start = count = 0
            for bit in range(7):
                if op & (1 << bit):
                    if bit < 4:
                        start |= delta[i] << (8 * bit)
                    else:
                        count |= delta[i] << (8 * (bit - 4))
                    i += 1
            count = count or 65536
            if start + count > len(base):
                raise ValueError('delta copy outside base')
            out.extend(base[start:start + count])
        elif op and i + op <= len(delta):
            out.extend(delta[i:i + op])
            i += op
        else:
            raise ValueError('invalid delta insertion')
        if len(out) > size:
            raise ValueError('delta output overrun')
    if len(out) != size:
        raise ValueError('incomplete delta')
    return bytes(out)

def entries(tree):
    i = 0
    while i < len(tree):
        space = tree.index(b' ', i)
        nul = tree.index(b'\0', space + 1)
        if nul + 21 > len(tree):
            raise ValueError('truncated tree entry')
        yield tree[i:space], tree[space + 1:nul], tree[nul + 1:nul + 21]
        i = nul + 21

assert digest(b'blob', b'').hex() == 'e69de29bb2d1d6434b8b29ae775ad8c2e48c5391'
assert apply_delta(b'abc', bytes([3, 4, 144, 3, 1, 100])) == b'abcd'
assert list(entries(b'100644 x\0' + bytes(20))) == [(b'100644', b'x', bytes(20))]

# The inventory is bounded explicitly. No external Git executable or refs are needed.
locations = {}
loose = {}
objdir = local(params.get('objects_dir', '.git/objects'))
max_inventory = min(120000, params.get('max_objects', 60000))
paths = params.get('paths', ['OMAStatements/S_oeis_a000225.lean'])
kinds = {1: b'commit', 2: b'tree', 3: b'blob', 4: b'tag'}

def inventory():
    if not objdir.is_dir():
        raise FileNotFoundError('object directory unavailable: ' + str(objdir.relative_to(root)))
    for d in objdir.iterdir():
        tick()
        if not re.fullmatch('[0-9a-f]{2}', d.name) or not local(d).is_dir():
            continue
        for f in d.iterdir():
            tick()
            if re.fullmatch('[0-9a-f]{38}', f.name):
                if len(loose) >= max_inventory:
                    stats['loose_inventory_truncated'] = 1
                    break
                loose[bytes.fromhex(d.name + f.name)] = local(f)
        if stats['loose_inventory_truncated']:
            break
    packdir = local(objdir / 'pack')
    if not packdir.is_dir():
        return
    for idx in packdir.glob('*.idx'):
        tick()
        idx = local(idx)
        if idx.stat().st_size > 32 * 1024 * 1024:
            stats['oversize_indices_skipped'] += 1
            continue
        raw = idx.read_bytes()
        if raw[:8] != b'\xfftOc\x00\x00\x00\x02':
            stats['unsupported_indices'] += 1
            continue
        n = struct.unpack_from('>I', raw, 1028)[0]
        offsets = 1032 + 24 * n
        if offsets + 4 * n + 40 > len(raw):
            raise ValueError('truncated pack index')
        pack = local(idx.with_suffix('.pack'))
        for i in range(n):
            tick()
            if len(locations) + len(loose) >= max_inventory:
                stats['packed_inventory_truncated'] = 1
                return
            oid = raw[1032 + 20 * i:1052 + 20 * i]
            off = struct.unpack_from('>I', raw, offsets + 4 * i)[0]
            if off >> 31:
                off = struct.unpack_from('>Q', raw, offsets + 4 * n + 8 * (off & 0x7fffffff))[0]
            locations[oid] = (pack, off)

def inflate(f):
    dec = zlib.decompressobj()
    out = bytearray()
    while not dec.eof:
        tick()
        chunk = f.read(32768)
        if not chunk:
            raise ValueError('truncated compressed data')
        out.extend(dec.decompress(chunk, limit + 1 - len(out)))
        if len(out) > limit:
            raise ValueError('object exceeds byte limit')
    return bytes(out)

def packed(pack, off, depth):
    tick()
    if depth > 64:
        raise ValueError('delta depth limit')
    with pack.open('rb') as f:
        f.seek(off)
        b = f.read(1)[0]
        kind = (b >> 4) & 7
        size = b & 15
        shift = 4
        while b & 128:
            b = f.read(1)[0]
            size |= (b & 127) << shift
            shift += 7
            if shift > 67:
                raise ValueError('oversized pack header')
        if size > limit:
            raise ValueError('pack entry exceeds byte limit')
        if kind == 6:
            b = f.read(1)[0]
            dist = b & 127
            while b & 128:
                b = f.read(1)[0]
                dist = ((dist + 1) << 7) | (b & 127)
                if dist > off:
                    raise ValueError('invalid delta distance')
            if not 0 < dist <= off:
                raise ValueError('invalid delta base')
        elif kind == 7:
            base_id = f.read(20)
        data = inflate(f)
    if len(data) != size:
        raise ValueError('pack entry size mismatch')
    if kind in kinds:
        return kinds[kind], data
    if kind == 6:
        base_kind, base = packed(pack, off - dist, depth + 1)
    elif kind == 7:
        base_kind, base = read_object(base_id, depth + 1)
    else:
        raise ValueError('unknown pack type')
    return base_kind, apply_delta(base, data)

def read_object(oid, depth=0):
    tick()
    if depth > 64:
        raise ValueError('delta depth limit')
    if oid in loose:
        with loose[oid].open('rb') as f:
            raw = inflate(f)
        hdr, data = raw.split(b'\0', 1)
        kind, size = hdr.split(b' ')
        if int(size) != len(data):
            raise ValueError('loose object size mismatch')
    else:
        kind, data = packed(*locations[oid], depth)
    if digest(kind, data) != oid:
        raise ValueError('Git object ID mismatch')
    return kind, data

@lru_cache(maxsize=64)
def child(tree_id, name):
    kind, tree = read_object(tree_id)
    if kind != b'tree':
        raise ValueError('expected tree')
    return next(((mode, oid) for mode, key, oid in entries(tree) if key == name), None)

def inspect_commit(commit, data):
    match = re.match(rb'tree ([0-9a-f]{40})\n', data)
    if not match:
        raise ValueError('missing commit tree')
    tree = bytes.fromhex(match[1].decode())
    for path in paths:
        oid = tree
        mode = b'40000'
        chain = [tree.hex()]
        for part in path.split('/'):
            entry = child(oid, part.encode()) if mode == b'40000' else None
            if entry is None:
                break
            mode, oid = entry
            chain.append(oid.hex())
        else:
            if mode not in (b'100644', b'100755') or oid.hex() in findings:
                continue
            kind, source = read_object(oid)
            if kind != b'blob':
                raise ValueError('expected source blob')
            s = source.decode('utf-8')
            pos = s.find('AllComposite')
            findings[oid.hex()] = {'commit': commit.hex(), 'path': path, 'tree_to_blob': chain, 'source_sha256': hashlib.sha256(source).hexdigest(), 'source_bytes': len(source), 'contains_name': pos >= 0, 'source_excerpt': s[max(0, pos - 3500):max(pos, 0) + 9000]}

status = 'inventory exhausted within stated limits'
try:
    inventory()
    supplied = [bytes.fromhex(x) for x in params.get('commit_ids', [])]
    for oid in dict.fromkeys([*supplied, *loose, *locations]):
        tick()
        if stats['commits_inspected'] >= params.get('max_commits', 512) or len(findings) >= 8:
            status = 'commit or output limit'
            break
        try:
            # Direct packed trees, tags and blobs cannot be commits. Delta entries may be commits.
            if oid in locations and oid not in loose:
                pack, off = locations[oid]
                with pack.open('rb') as f:
                    f.seek(off)
                    t = (f.read(1)[0] >> 4) & 7
                if t in (2, 3, 4):
                    continue
            kind, data = read_object(oid)
            if kind == b'commit':
                stats['commits_inspected'] += 1
                inspect_commit(oid, data)
        except (ValueError, OSError, KeyError, IndexError, zlib.error, struct.error) as e:
            note(e)
except (Budget, ValueError, OSError, IndexError, struct.error) as e:
    status = str(e)

result = {'summary': status, 'sanity': 'empty-blob ID, tree entry and copy-plus-insert delta checked', 'objects_dir': str(objdir.relative_to(root)), 'paths': paths, 'loose_objects_indexed': len(loose), 'packed_objects_indexed': len(locations), 'limits': {'object_bytes': limit, 'max_inventory': max_inventory, 'max_delta_depth': 64, 'max_distinct_sources': 8}, 'stats': dict(stats), 'errors': errors, 'sources_by_git_blob_sha1': findings}
with open('result.json', 'w') as f:
    json.dump(result, f)
