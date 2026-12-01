# MathResearchLab experiment f6cdfa90-a2cb-453c-b01e-cd6a8fb39220
# Order 23 centred catalogue, orbit weights, and periodic placements
# sha256(code) = b83b9c1bd41565e4f6c57b0f247e438a29bf07197d8622bb3662e04e69dd2341
# parameters: {"prefix": [0], "seconds": 60}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import base64
import json
import os
import time
from collections import Counter
from functools import lru_cache
import numpy as np

params = json.load(open(os.environ['MRL_PARAMS']))
P = 23
ALL = (1 << P) - 1
E = (0, 1, 22)
A = tuple(range(2, 22))
INV = [0] + [pow(i, -1, P) for i in range(1, P)]
BASE = sum(1 << i for i in E)
END = time.monotonic() + min(65, max(0.1, float(params.get('seconds', 60))))

def enc(s):
    return base64.b64encode(s).decode('ascii')

def dec(s):
    return base64.b64decode(s, validate=True)

def legal(r):
    return len(r) == P and all(len({(z+k*x) % P for x,z in enumerate(r)}) == P for k in E)

def shifts(r):
    for k in range(P):
        yield bytes((v-r[k]) % P for v in r[k:]+r[:k])

def neg(r):
    return bytes((-v) % P for v in r)

def small(r):
    return set(shifts(r)) | set(shifts(neg(r)))

def big_weight(r, initial):
    images = initial.copy()
    for a in range(1, P):
        t = bytes(a*r[x*INV[a] % P] % P for x in range(P))
        inv = bytearray(P)
        for x,z in enumerate(t):
            inv[z] = x
        for g in (t, neg(t), bytes(inv), neg(inv)):
            for h in shifts(g):
                if h < r:
                    return 0
                images.add(h)
    return len(images)

def affine(r):
    return all(z == x*r[1] % P for x,z in enumerate(r))

def missing(r):
    return sum(1 << a for a in range(P) if len({(v-a*x) % P for x,v in enumerate(r)}) == P)

def mask(values):
    return sum(1 << x for x in set(values))

HREQ = {a: mask((c-a*e) % P for e in E for c in E) for a in A}
PLANES = [(a,b) for a in A for b in range(P) if not (HREQ[a] >> b & 1)]
assert len(PLANES) == 288 and Counter(P-HREQ[a].bit_count() for a in A) == {14:16, 16:4}
TREQ = {}
for u in range(P):
    for v in range(P):
        if u in E and v in E:
            continue
        TREQ[u,v] = BASE | mask((c-v)*INV[(e-u) % P] % P for e in E if e != u for c in E)

@lru_cache(None)
def tilted(m):
    return tuple(key for key,needed in TREQ.items() if needed & m == needed)

def transported(m):
    # A legal permutation misses both horizontal and vertical directions. Interchange fixes their combined contribution.
    slopes = [a for a in range(1,P) if m >> a & 1]
    return Counter(1 | mask(sign*(INV[a] if swap else a) % P for a in slopes) for sign in (-1,1) for swap in (False,True))

# A packet owns a plain x-ordered seed prefix. These children are also used to check coverage at a merge.
def children(pre):
    if len(pre) == 1:
        return [pre+bytes([b]) for b in range(2,12)]
    x = len(pre)
    if x == P:
        return []
    b = pre[1]
    banned = {(v+k*(x-i)) % P for i,v in enumerate(pre) for k in E}
    return [pre+bytes([v]) for v in range(P) if v not in banned and b <= (v-pre[-1]) % P <= P-b and (x != P-1 or b <= v <= P-b)]

def valid_prefix(pre):
    return 1 <= len(pre) <= P and pre[0] == 0 and all(pre[:k+1] in children(pre[:k]) for k in range(1,len(pre)))

STEPS = np.zeros((12,P), dtype=np.uint32)
for b in range(2,12):
    for z in range(P):
        STEPS[b,z] = mask((z+i) % P for i in range(b,P-b+1))

def expand(rows):
    x = rows.shape[1]
    u = np.uint32
    used = np.zeros(len(rows),dtype=u)
    plus = used.copy()
    minus = used.copy()
    for i in range(x):
        z = rows[:,i].astype(u)
        used |= u(1) << z
        plus |= u(1) << ((z+u(x-i)) % u(P))
        minus |= u(1) << ((z+u(P-x+i)) % u(P))
    avail = u(ALL) & ~(used | plus | minus) & STEPS[rows[:,1], rows[:,-1]]
    if x == P-1:
        avail &= STEPS[rows[:,1],0]
    parts = []
    while np.any(avail):
        ids = np.flatnonzero(avail)
        val = avail[ids]
        bit = val & (~val+u(1))
        z = (np.frexp(bit.astype(np.float64))[1]-1).astype(np.uint8)
        parts.append(np.column_stack((rows[ids],z)))
        avail[ids] ^= bit
    return b''.join(t.tobytes() for t in parts)

def period_report(reps):
    hist = Counter()
    by_mask = Counter()
    affine_weights = []
    u_counts = {}
    weighted_u = 0
    for key,s in reps.items():
        r = bytes.fromhex(key)
        if affine(r):
            affine_weights.append([r[1],s])
            continue
        assert s % P == 0 and 88 % (s//P) == 0
        hist[s] += 1
        m = missing(r)
        assert m & BASE == BASE
        u_counts[key] = len(tilted(m))
        weighted_u += s*u_counts[key]
        # Every distinct orbit image has the same number of preimages in the group.
        for mm,k in transported(m).items():
            assert s*k % 4 == 0
            by_mask[mm] += s*k//4
    extra = Counter()
    for mm,n in by_mask.items():
        for key in tilted(mm):
            extra[key] += n
    assert weighted_u == sum(extra.values())
    B = {}
    lines = {}
    def line(key, planes, other):
        lines[key] = [P*planes, P*(planes+other)]
    for a in range(P):
        if a in E:
            line(f'1,0,{a}',0,0)
            continue
        plane = P-HREQ[a].bit_count()
        other = sum(n for m,n in by_mask.items() if m & HREQ[a] == HREQ[a])
        B[str(a)] = {'all':plane+other,'affine':plane,'nonaffine':other}
        line(f'1,0,{a}',plane,other)
    line('0,0,1',0,0)
    for u in range(P):
        for v in range(P):
            plane = sum((a*u+b) % P == v for a,b in PLANES)
            line(f'{u},1,{v}',plane,extra[u,v])
    assert len(lines) == P*P+P+1
    per = P*(len(PLANES)+weighted_u+sum(d['nonaffine'] for d in B.values()))
    assert per == sum(t for _,t in lines.values())-P*P*len(PLANES)
    return {'affine_orbits':sorted(affine_weights),'nonaffine_weight_histogram':dict(sorted(hist.items())), 'U_per_nonaffine_rep':u_counts,'weighted_U':weighted_u,'B_a':B,'centred_planes':len(PLANES),'Per3':per,'period_lines_planar_and_total':lines,'line_checks_276':{key:(t==276) for key,(a,t) in lines.items() if a==276}}

def packet(pre, nc, reps, stack):
    closed = not stack
    out = {'status':'CLOSED' if closed else 'PARTIAL','prefix':list(pre),'Nc_contribution':nc,'representatives':reps,'frontier':[[k,enc(data)] for k,data in stack]}
    if closed and pre == bytes([0]):
        report = period_report(reps)
        hist = report['nonaffine_weight_histogram']
        assert sorted(s for a,s in report['affine_orbits']) == [4]*5
        assert sum(reps.values()) == nc == 20+P*sum((s//P)*k for s,k in hist.items())
        out.update(status='CATALOGUE_COMPLETE',Nc=nc,secondary_Nc_matches=(nc==5602176),orbit_size_sum=sum(reps.values()),**report)
    return out

def run():
    if 'join' in params:
        pieces = params['join']
        pre = bytes(params.get('prefix',[0]))
        assert valid_prefix(pre)
        keys = {bytes(t['prefix']) for t in pieces}
        assert len(keys) == len(pieces) and all(k.startswith(pre) and valid_prefix(k) for k in keys)
        ancestors = {k[:i] for k in keys for i in range(len(pre),len(k))}
        seen = set()
        def cover(node):
            if node in keys:
                seen.add(node)
                return
            assert node in ancestors, 'missing prefix packet'
            for c in children(node):
                cover(c)
        cover(pre)
        assert seen == keys
        reps = {}
        nc = 0
        for t in pieces:
            assert t['status'] == 'CLOSED' and not t['frontier'] and reps.keys().isdisjoint(t['representatives'])
            nc += t['Nc_contribution']
            reps.update(t['representatives'])
        return packet(pre,nc,reps,[])
    old = params.get('resume')
    pre = bytes(old['prefix'] if old is not None else params.get('prefix',[0]))
    assert valid_prefix(pre)
    if old is None:
        seeds = children(pre) if len(pre)==1 else [pre]
        stack = [(len(s),s) for s in reversed(seeds)]
        nc,reps = 0,{}
    else:
        assert old['status'] == 'PARTIAL'
        stack = [(k,dec(data)) for k,data in old['frontier']]
        nc,reps = old['Nc_contribution'],old['representatives']
    while stack and time.monotonic() < END:
        k,data = stack.pop()
        cap = 8 if k == P else 2048
        end = cap*k
        if len(data) > end:
            stack.append((k,data[end:]))
            data = data[:end]
        rows = np.frombuffer(data,dtype=np.uint8).reshape(-1,k)
        if k != P:
            nxt = expand(rows)
            if nxt:
                stack.append((k+1,nxt))
            continue
        for row in rows:
            r = row.tobytes()
            assert legal(r)
            imgs = small(r)
            if min(imgs) != r:
                continue
            nc += len(imgs)
            s = big_weight(r,imgs)
            if s:
                key = r.hex()
                assert key not in reps
                reps[key] = s
    return packet(pre,nc,reps,stack)

try:
    value = run()
    result = {'summary':value['status']+' at order 23. Only CATALOGUE_COMPLETE contains global totals.','findings':value}
except Exception as exc:
    import traceback
    result = {'summary':'CHECK_FAILED','findings':{'error':repr(exc),'traceback':traceback.format_exc()}}
with open('result.json','w') as f:
    json.dump(result,f,separators=(',',':'))
