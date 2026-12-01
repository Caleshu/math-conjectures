# MathResearchLab experiment 45f1c8ae-166e-46e5-a896-f3c8d49ef4bb
# Order 23 unrestricted transversal shards and exact aperiodic orbit sum
# sha256(code) = 908afbfdfe109f329053bc9463c1f8ecc9a55c8d89dab412054f10f6171a2d83
# parameters: {"seconds": 60}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import base64
import json
import os
import time
from collections import Counter
from fractions import Fraction
from functools import lru_cache

params = json.load(open(os.environ['MRL_PARAMS']))
P = 23
E = (-1,0,1)
END = time.monotonic()+min(65,max(0.1,float(params.get('seconds',60))))

def legal(r):
    return len(r)==P and all(0<=z<P for z in r) and all(len({(v+k*x)%P for x,v in enumerate(r)})==P for k in E)

def linear(r):
    a = (r[1]-r[0])%P
    return all(z==(r[0]+a*x)%P for x,z in enumerate(r))

def canonical(r):
    out = r
    for k in range(1,P):
        t = bytes(k*r[x*pow(k,-1,P)%P]%P for x in range(P))
        inv = bytearray(P)
        for x,z in enumerate(t):
            inv[z]=x
        for s in (t,bytes(inv)):
            for a in range(P):
                rot = s[a:]+s[:a]
                for sign in (-1,1):
                    out = min(out,bytes(sign*(v-rot[0])%P for v in rot))
    return out

def example():
    # Equal character triples give a legal row on the two square classes.
    sq = {x*x%P for x in range(1,P)}
    seen = {}
    for a in range(2,P-1):
        key = tuple((a+k)%P in sq for k in E)
        if key in seen:
            b = seen[key]
            return canonical(bytes((a if x in sq else b)*x%P for x in range(P)))
        seen[key]=a
    raise AssertionError('twenty slopes and only eight triples')

def graph(r):
    return sum(1<<(P*x+z) for x,z in enumerate(r))

def fold(d):
    k = d%P
    return min(k,P-k)

@lru_cache(maxsize=8192)
def blocked(r,d):
    out = 0
    for x,z in enumerate(r):
        bits = (1<<z)|(1<<((z+d)%P))|(1<<((z-d)%P))
        for e in E:
            out |= bits<<(P*((x+e*d)%P))
    return out

def expected_periods(r):
    # Direct one-dimensional permutation tests, independent of graph bitsets.
    slopes = {a for a in range(P) if len({(v-a*x)%P for x,v in enumerate(r)})==P}
    good = set()
    for u in range(P):
        for v in range(P):
            for e in E:
                if (e-u)%P==0:
                    if v in (0,1,P-1):
                        break
                elif any((c-v)*pow((e-u)%P,-1,P)%P not in slopes for c in E):
                    break
            else:
                good.add((u,v))
    return good

ALL = (1<<(P*P))-1
LINES = [0]*(4*P)
LABEL = []
for x in range(P):
    for z in range(P):
        cell=P*x+z
        ids=(x,P+z,2*P+(z-x)%P,3*P+(z+x)%P)
        LABEL.append(ids)
        for i in ids:
            LINES[i] |= 1<<cell
KILL=[LINES[a]|LINES[b]|LINES[c]|LINES[d] for a,b,c,d in LABEL]
USED=[sum(1<<i for i in ids) for ids in LABEL]
FULL_LINES=(1<<(4*P))-1

def bits(mask):
    while mask:
        b=mask & -mask
        yield b.bit_length()-1
        mask ^= b

def branch(cells,alive):
    best=None
    count=P+1
    for i in bits(alive):
        opts=cells & LINES[i]
        n=opts.bit_count()
        if n<count:
            best,count=opts,n
            if n==0:
                break
    return best

def direct_verify(f):
    # The three permutations along each base line test its three lifted attack directions.
    for dx,dy in ((1,0),(0,1),(1,1),(1,-1)):
        for k in range(P):
            x0,y0 = (k,0) if dx==0 else (0,k)
            assert legal(bytes(f[(y0+t*dy)%P][(x0+t*dx)%P] for t in range(P)))

def controls():
    f=[bytes((2*x+4*y)%P for x in range(P)) for y in range(P)]
    direct_verify(f)
    for d in range(1,P):
        assert blocked(f[0],fold(d)) & graph(f[d]) == 0
    assert blocked(f[0],1) & graph(f[0])
    # Exact cover must recover the prescribed legal graph if only its cells are allowed.
    cells,alive=graph(f[0]),FULL_LINES
    for _ in range(P):
        opts=branch(cells,alive)
        assert opts.bit_count()==1
        c=opts.bit_length()-1
        cells &= ~KILL[c]
        alive &= ~USED[c]
    assert alive==cells==0

def actual_periods(f):
    r=f[0]
    ps=[]
    for u in range(P):
        v=(f[1][0]-r[-u%P])%P
        if all(f[y][x]==(r[(x-y*u)%P]+y*v)%P for y in range(1,P) for x in range(P)):
            ps.append((u,v))
    return ps

def enc_rows(rows):
    return base64.b64encode(b''.join(rows)).decode('ascii')

def read_rows(text):
    raw=base64.b64decode(text,validate=True)
    assert len(raw)%P==0
    return [raw[i:i+P] for i in range(0,len(raw),P)]

def totals():
    cat=params['catalogue']
    assert cat['status']=='CATALOGUE_COMPLETE' and cat['orbit_size_sum']==cat['Nc']
    weights={k:s for k,s in cat['representatives'].items() if not linear(bytes.fromhex(k))}
    assert set(weights)==set(cat['U_per_nonaffine_rep'])
    records={}
    for t in params.get('closed_records',[]):
        key=t['root']
        assert key in weights and key not in records and t['status']=='ROOT_CLOSED'
        assert t['periodic_leaves']==cat['U_per_nonaffine_rep'][key]
        records[key]=t
    missing=sorted(weights.keys()-records.keys())
    if missing:
        return {'status':'INCOMPLETE_ROOT_SET','closed':len(records),'missing_roots':missing}
    h=Counter()
    for k,t in records.items():
        for q,v in t['aperiodic_by_q'].items():
            assert 1<=int(q)<=P and isinstance(v,int) and v>=0
            h[int(q)]+=weights[k]*v
    m=sum((Fraction(v,P*q) for q,v in h.items()),Fraction())
    assert m.denominator==1
    per=cat['Per3']
    assert per==P*(288+sum(b['nonaffine'] for b in cat['B_a'].values())+sum(weights[k]*records[k]['periodic_leaves'] for k in weights))
    return {'status':'COMPLETE','Nc':cat['Nc'],'orbit_size_sum':sum(cat['representatives'].values()),'closed_nonaffine_roots':len(records),'weighted_aperiodic_by_q':dict(h),'m23':int(m),'Per3':per,'F3':per+P**3*int(m)}

def run_root():
    old=params.get('resume')
    if old is None:
        arg=params.get('root')
        r=example() if arg is None else (bytes.fromhex(arg) if isinstance(arg,str) else bytes(arg))
        D=[[] for _ in range(P//2+1)]
        d=1
        gen=[()]
        frontier=[]
        hist=Counter()
        seen_periods=set()
    else:
        assert old['status']=='PARTIAL'
        r=bytes.fromhex(old['root'])
        D=[read_rows(s) for s in old['domains']]
        d=old['next_domain']
        gen=[tuple(t) for t in old['domain_frontier']]
        frontier=old['transversal_frontier']
        hist=Counter({int(k):v for k,v in old['partial_aperiodic_by_q'].items()})
        seen_periods={tuple(t) for t in old['partial_periods']}
    assert legal(r) and r[0]==0 and not linear(r) and canonical(r)==r
    want=expected_periods(r)
    def partial():
        return {'status':'PARTIAL','root':r.hex(),'next_domain':d,'domains':[enc_rows(rows) for rows in D], 'domain_frontier':gen,'transversal_frontier':frontier,'partial_aperiodic_by_q':dict(hist),'partial_periods':sorted(seen_periods),'expected_U':len(want)}
    def close():
        assert seen_periods==want
        return {'status':'ROOT_CLOSED','root':r.hex(),'domain_sizes':[len(D[i]) if i<d else None for i in range(1,P//2+1)],'aperiodic_by_q':dict(sorted(hist.items())),'periodic_leaves':len(seen_periods),'periods':sorted(seen_periods),'expected_U':len(want)}
    while d<=P//2:
        start=ALL ^ blocked(r,d)
        while gen:
            if time.monotonic()>=END:
                return partial()
            path=gen.pop()
            cells,alive=start,FULL_LINES
            for c in path:
                assert cells>>c & 1
                cells &= ~KILL[c]
                alive &= ~USED[c]
            if alive:
                gen.extend(path+(c,) for c in bits(branch(cells,alive)))
            else:
                assert len(path)==P
                row=bytes(c%P for c in sorted(path))
                assert legal(row) and not graph(row)&blocked(r,d)
                D[d].append(row)
        D[d].sort()
        assert all(a!=b for a,b in zip(D[d],D[d][1:]))
        d+=1
        if not D[d-1]:
            # The completed empty domain excludes the whole transversal frontier.
            return close()
        if d<=P//2:
            gen=[()]
        else:
            frontier=[[]]
    graphs=[[graph(s) for s in rows] for rows in D]
    # Entries of a transversal prefix are (actual height, index in its sorted folded domain).
    while frontier:
        if time.monotonic()>=END:
            return partial()
        path=frontier[-1]
        fixed={y:D[fold(y)][i] for y,i in path}
        if len(fixed)==P-1:
            f=[r]+[fixed[y] for y in range(1,P)]
            direct_verify(f)
            ps=actual_periods(f)
            if ps:
                assert len(ps)==1 and ps[0] in want and ps[0] not in seen_periods
                seen_periods.add(ps[0])
            else:
                q=sum(not linear(s) for s in f)
                assert q>=1
                hist[q]+=1
            frontier.pop()
            continue
        chosen=None
        best=None
        heights=sorted((y for y in range(1,P) if y not in fixed),key=lambda y:(len(D[fold(y)]),y))
        for y in heights:
            if time.monotonic()>=END:
                return partial()
            forbid=0
            for t,h in fixed.items():
                forbid |= blocked(h,fold(y-t))
            # A row must avoid the union of all forbidden boards. Root compatibility is built into D.
            candidates=[j for j,g in enumerate(graphs[fold(y)]) if not g & forbid]
            if best is None or len(candidates)<len(best):
                chosen,best=y,candidates
                if not best:
                    break
        frontier.pop()
        frontier.extend(path+[[chosen,j]] for j in reversed(best))
    return close()

try:
    controls()
    value=totals() if params.get('mode')=='totals' else run_root()
    result={'summary':value['status']+' at order 23.','findings':value}
except Exception as exc:
    import traceback
    result={'summary':'CHECK_FAILED','findings':{'error':repr(exc),'traceback':traceback.format_exc()}}
with open('result.json','w') as f:
    json.dump(result,f,separators=(',',':'))
