# MathResearchLab experiment 0632215a-b72d-43d8-8f76-dbca206a95e7
# E4. Independent cell-level dancing links, with per-root count comparison
# sha256(code) = 49d3f5d25e3842ee5b7f11ac0519a8a229030a2373acc4fec1892e2e7a1b41b1
# parameters: {"seconds": 78, "local_cap": 1200, "row_result": "rows.json"}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import time, hashlib
from itertools import product

params = json.load(open(os.environ['MRL_PARAMS']))
end = time.monotonic()+min(94,max(1,float(params.get('seconds',78))))
p = 19
N = 13*p*p
cells = p**3

def read(v):
    return json.load(open(v)) if isinstance(v,str) else v

# Cell ID increases in (height, abscissa, ordinate) order. Pick the member
# of each signed direction pair whose first nonzero coordinate is +1.
V = [v for v in product((-1,0,1),repeat=3) if any(v) and next(k for k in v if k)==1]
assert len(V)==13 and sum(v[1]==0 for v in V)==4
items = [[] for _ in range(cells)]
for k,v in enumerate(V):
    pivot = next(j for j in range(3) if v[j])
    a,b = [j for j in range(3) if j!=pivot]
    for y,x,z in product(range(p),repeat=3):
        w = (x,y,z)
        t = w[pivot]
        c = 1+k*p*p+p*((w[a]-v[a]*t)%p)+(w[b]-v[b]*t)%p
        items[(y*p+x)*p+z].append(c)

def verify(ids):
    used = [c for i in ids for c in items[i]]
    return len(ids)==p*p and len(used)==N and len(set(used))==N

# Positive control chosen without reference to E2. The coefficient normal
# (-1,-2,4) has no zero signed sum over the integers or modulo 19.
assert verify([(y*p+x)*p+((x+2*y)*pow(4,-1,p))%p for y,x in product(range(p),repeat=2)])
assert not verify([(y*p+x)*p for y,x in product(range(p),repeat=2)])

# All matrix nodes have circular left/right and up/down links. Cell i has
# nodes first(i)..first(i)+12. Shared lengths are immutable templates.
def first(i):
    return N+1+13*i

def owner(node):
    return (node-N-1)//13

nn = N+1+13*cells
L0,R0,U0,D0,C = [list(range(nn)) for _ in range(5)]
S0 = [0]*(N+1)
for c in range(N+1):
    L0[c],R0[c] = (c-1)%(N+1),(c+1)%(N+1)
for i,cs in enumerate(items):
    start = first(i)
    for j,c in enumerate(cs):
        n = start+j
        L0[n],R0[n] = start+(j-1)%13,start+(j+1)%13
        C[n] = c
        U0[n],D0[n] = U0[c],c
        D0[U0[c]] = n
        U0[c] = n
        S0[c] += 1
assert S0[1:]==[p]*N

# Local conflict masks are derived from the incidence matrix itself.
local_dirs = [k for k,v in enumerate(V) if v[1]==0]
local_lines = {}
for i in range(p*p):
    for k in local_dirs:
        c = items[i][k]
        local_lines[c] = local_lines.get(c,0)|(1<<i)
conflict = [0]*(p*p)
for i in range(p*p):
    for k in local_dirs:
        conflict[i] |= local_lines[items[i][k]]
columns = [((1<<p)-1)<<(p*x) for x in range(p)]

def supported(mask,cap):
    seen,effort = 0,0
    def visit(available,xs,chosen):
        nonlocal seen,effort
        effort += 1
        if effort>cap:
            raise OverflowError
        if not xs:
            seen |= chosen
            return
        best = min(xs,key=lambda x:(available&columns[x]).bit_count())
        opts = available&columns[best]
        rest = tuple(x for x in xs if x!=best)
        while opts and seen!=mask:
            b = opts & -opts
            visit(available & ~conflict[b.bit_length()-1],rest,chosen|b)
            opts ^= b
    try:
        visit(mask,tuple(range(p)),0)
    except OverflowError:
        return mask
    return seen

def shard(t,old,cap):
    L,R,U,D,S = L0.copy(),R0.copy(),U0.copy(),D0.copy(),S0.copy()
    def cover(c):
        R[L[c]],L[R[c]] = R[c],L[c]
        i = D[c]
        while i!=c:
            j = R[i]
            while j!=i:
                D[U[j]],U[D[j]] = D[j],U[j]
                S[C[j]] -= 1
                j = R[j]
            i = D[i]
    def uncover(c):
        i = U[c]
        while i!=c:
            j = L[i]
            while j!=i:
                S[C[j]] += 1
                D[U[j]],U[D[j]] = j,j
                j = L[j]
            i = U[i]
        R[L[c]],L[R[c]] = c,c
    root = [p*x+z for x,z in enumerate(t['rep'])]
    used = {c for i in root for c in items[i]}
    assert len(used)==13*p
    for i in root:
        for c in items[i]:
            cover(c)
    # Translation in height preserves the four local conflict masks. This
    # presolve consumes no row catalogue, row-shard domains, or E2 hints.
    memo = {}
    for y in range(1,p):
        offset = y*p*p
        mask = sum(1<<j for j in range(p*p) if used.isdisjoint(items[offset+j]))
        if mask not in memo:
            memo[mask] = supported(mask,cap)
        remove = mask ^ memo[mask]
        while remove:
            b = remove & -remove
            n = first(offset+b.bit_length()-1)
            for j in range(n,n+13):
                D[U[j]],U[D[j]] = D[j],U[j]
                S[C[j]] -= 1
            remove ^= b
    def choose():
        c = R[0]
        best = c
        while c:
            if S[c]<S[best]:
                best = c
            if S[best]==0:
                break
            c = R[c]
        return best
    def take(i):
        j = R[i]
        while j!=i:
            cover(C[j])
            j = R[j]
    frames = []
    def advance():
        while frames:
            c,i = frames.pop()
            j = L[i]
            while j!=i:
                uncover(C[j])
                j = L[j]
            n = D[i]
            if n!=c:
                take(n)
                frames.append((c,n))
                return True
            uncover(c)
        return False
    # Cursor is the next node to visit. On restart, all earlier siblings of
    # every cursor edge have already been counted and are skipped.
    for opt in old.get('cursor',[]):
        c = choose()
        i = D[c]
        while i!=c and owner(i)!=opt:
            i = D[i]
        assert i!=c
        cover(c)
        take(i)
        frames.append((c,i))
    nodes,count = old.get('nodes',0),old.get('count',0)
    digest = bytes.fromhex(old.get('leaf_chain','00'*32))
    done = False
    while time.monotonic()<end:
        nodes += 1
        c = choose()
        if not c:
            selected = sorted(root+[owner(i) for _,i in frames])
            assert verify(selected)
            digest = hashlib.sha256(digest+b''.join(i.to_bytes(2,'little') for i in selected)).digest()
            count += 1
        elif S[c]:
            i = D[c]
            cover(c)
            take(i)
            frames.append((c,i))
            continue
        if not advance():
            done = True
            break
    return dict(done=done,count=count,nodes=nodes,cursor=[owner(i) for _,i in frames],leaf_chain=digest.hex(),local_cap=cap)

def main():
    prior = read(params.get('resume',{}))
    row = read(params.get('row_result',{}))
    manifest = row.get('manifest') or prior.get('manifest')
    if not manifest:
        return dict(summary='INPUT_REQUIRED. Supply the complete E1 manifest via row_result before running DLX.')
    keys = {t['id'] for t in manifest}
    assert len(keys)==len(manifest) and sum(t['weight'] for t in manifest)==43184
    assert all(bytes(t['rep']).hex()==t['id'] for t in manifest)
    records = {}
    for part in [prior]+[read(x) for x in params.get('parts',[])]:
        if part.get('manifest'):
            assert part['manifest']==manifest
        for k,s in part.get('dlx_shards',{}).items():
            assert k in keys
            if k in records:
                prev = records[k]
                assert s['local_cap']==prev['local_cap']
                if prev['done'] and s['done']:
                    assert s==prev
                if prev['nodes']>s['nodes']:
                    continue
            records[k] = s
    only = set(params.get('only',keys))
    assert only<=keys
    for t in sorted(manifest,key=lambda t:(not t['affine'],t['id'])):
        if time.monotonic()>=end:
            break
        k = t['id']
        old = records.get(k,{})
        if k in only and not old.get('done'):
            cap = int(old.get('local_cap',params.get('local_cap',1200)))
            records[k] = shard(t,old,cap)
    compared = {}
    for k,s in records.items():
        other = row.get('row_shards',{}).get(k,{})
        if s['done'] and other.get('done'):
            compared[k] = dict(dlx=s['count'],row=other['completions'],agree=s['count']==other['completions'])
    complete = all(records.get(k,{}).get('done') for k in keys)
    mismatch = [k for k,c in compared.items() if not c['agree']]
    out = dict(summary='COUNT MISMATCH' if mismatch else ('COMPLETE independent DLX' if complete else 'PARTIAL independent DLX'),manifest=manifest,primary_items=N,secondary_items=0,options=cells,items_per_option=13,dlx_shards=records,comparisons=compared,mismatches=mismatch,all_shards_cross_checked=(len(compared)==len(keys) and not mismatch))
    if complete:
        total = sum(t['weight']*records[t['id']]['count'] for t in manifest)
        out.update(weighted_centred_total=total,F3=p*total)
    return out

answer = main()
with open('result.json','w') as f:
    json.dump(answer,f,separators=(',',':'))
