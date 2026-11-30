# MathResearchLab experiment 43a729ee-3570-4e59-b127-97a14b634f7a
# Certified exact cover for the unrestricted board, symmetry orbits, and restricted supports
# sha256(code) = a5e3f5d3550ba957fdb0277e52a4983dc4c2cb8039ec548b4391527bf4a19c50
# parameters: {"cases": ["inv", "s30", "cy18", "cy19", "cy30", "cy31", "full"], "seconds": 94, "cube_seconds": 2.5, "try_veripb": true}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import itertools, json, os, time, subprocess
from pathlib import Path
params=json.load(open(os.environ['MRL_PARAMS']))
t0=time.monotonic()
end=t0+min(100,float(params.get('seconds',94)))
D=[v for v in itertools.product((-1,0,1),repeat=3) if next((a for a in v if a),0)==1]
W=[pow(i,7,49) for i in range(7)]
planes={'p120':(1,2,0),'p112':(1,1,2),'p113':(1,1,3),'p123':(1,2,3)}
slopes={'l001':(2,3,4,5),'l111':(2,4),'l110':(3,4)}
units=[u for u in range(1,49) if u%7]
assert [u for u in units if pow(u,6,49)==1 and pow(u,2,49)!=1]==[18,19,30,31]
inv={u:pow(u,-1,49) for u in units}
zero=(0,0,0)
class Limit(Exception): pass
def guard(deadline):
    if time.monotonic()>deadline: raise Limit()
def dot(v,x): return sum(a*b for a,b in zip(v,x))
def code(y): return 49*y[0]+7*y[1]+y[2]
def key(x):
    pairs=[]
    for i,t in enumerate(x):
        if t%7:
            rest=[x[j]*inv[t]%49 for j in range(3) if j!=i]
            pairs.append(tuple(sorted(min(z,49-z) for z in rest)))
    return min(pairs) if pairs else None
def projections(x):
    a,b,c=x
    return tuple((v[0]*a+v[1]*b+v[2]*c)%49 for v in D)
def valid(x): return all(projections(x)) and any(t%7 for t in x)
cubes=sorted({(a,b) for a in range(1,49) for b in range(1,49) if valid((1,a,b)) and key((1,a,b))==(a,b)})
def line(name,k,s,m,q):
    if name=='l110': return (s,(k-s)%7,(q+m*s)%7)
    b=(m*s+q)%7
    return (s,b,k if name=='l001' else (k-s-b)%7)
def action(name,x):
    if name=='inv': return tuple(-a%49 for a in x)
    if name=='s30': return tuple(30*a%49 for a in x)
    if name.startswith('cy'):
        u=int(name[2:]); return tuple(u*a%49 for a in (x[1],x[2],x[0]))
    return x
def make(name,deadline):
    # Queen zero is preselected. Its thirteen covered columns and all rows hitting them are removed.
    primary=624+(7 if name in slopes else 0)
    entries=[]; objects=[]; keys=[]; singles={}
    def add(cols,obj,k=None):
        entries.append(tuple(cols)); objects.append(obj); keys.append(k)
    allowed=None; gauge=None
    if name in planes:
        w=planes[name]
        allowed={y for y in itertools.product(range(7),repeat=3) if dot(w,y)%7==0}
        y1=min(allowed-{zero}); gauge=(y1,next(j for j,t in enumerate(y1) if t))
    if name in slopes:
        for k in range(7):
            layer={line(name,k,s,0,q) for s in range(7) for q in range(7)}
            for m in slopes[name]:
                for q in (range(7) if k else (0,)):
                    on={line(name,k,s,m,q) for s in range(7)}
                    # Choosing a line uses the secondary columns for every excluded low point.
                    add([624+k]+[primary+code(y) for y in sorted(layer-on)],('line',k,m,q))
    for a in range(1,49):
        guard(deadline)
        for b in range(1,49):
            for c in range(1,49):
                x=(a,b,c); y=(a%7,b%7,c%7)
                if y==zero or (allowed is not None and y not in allowed): continue
                if gauge and y==gauge[0] and x[gauge[1]]!=W[y[gauge[1]]]: continue
                orbit=[x]; z=action(name,x)
                while z!=x and z>=x: orbit.append(z); z=action(name,z)
                if z!=x: continue
                cols=[]
                for z in orbit:
                    p=projections(z)
                    if 0 in p: break
                    cols.extend(48*i+t-1 for i,t in enumerate(p))
                    cols.append(primary+code(tuple(t%7 for t in z)))
                else:
                    if len(cols)!=len(set(cols)): continue
                    if name=='full' and a==1: singles[(b,c)]=len(entries)
                    add(cols,tuple(orbit),key(x) if name=='full' else None)
    return primary,primary+343,entries,objects,keys,singles

def bits(mask):
    while mask:
        b=mask & -mask; yield b.bit_length()-1; mask^=b

def transpose(ncols,entries):
    width=(len(entries)+7)//8
    raw=[bytearray(width) for i in range(ncols)]
    for i,cols in enumerate(entries):
        for j in cols: raw[j][i>>3]|=1<<(i&7)
    return [int.from_bytes(col,'little') for col in raw]

def witness(name,selection,objects):
    pts=[zero]; choices=[]
    for i in selection:
        obj=objects[i]
        if obj[0]=='line': choices.append(obj[1:])
        else: pts.extend(obj)
    def check(s): return len(s)==49 and all(len({dot(v,x)%49 for x in s})==49 for v in D)
    assert check(pts) and set(pts)=={action(name,x) for x in pts}
    if name in planes: assert all(dot(planes[name],x)%7==0 for x in pts)
    if name in slopes:
        low={tuple(t%7 for t in x) for x in pts}
        assert len(choices)==7 and low=={line(name,k,s,m,q) for k,m,q in choices for s in range(7)}
    if name=='full':
        def images():
            for perm in itertools.permutations(range(3)):
                for sb,sc in itertools.product((-1,1),repeat=2):
                    for u in units:
                        yield sorted((u*x[perm[0]]%49,sb*u*x[perm[1]]%49,sc*u*x[perm[2]]%49) for x in pts)
        pts=min(images()); assert check(pts)
    return sorted(pts)

def checked_search(primary,entries,cols,enabled,deadline,stem):
    # Indices are zero based internally. DRAT variable i+1 denotes row i.
    proof=Path(stem+'.drat'); hints=Path(stem+'.hints'); nodes=0
    all_open=(1<<primary)-1
    touched=[sum(1<<j for j in row if j<primary) for row in entries]
    def take(free,i):
        for j in entries[i]: free &= ~cols[j]
        return free
    with proof.open('w') as log,hints.open('w') as hint:
        def dfs(free,opened,path):
            nonlocal nodes
            nodes+=1; guard(deadline)
            if not opened: return path
            least=len(entries)+1
            for j in bits(opened):
                opts=free & cols[j]; count=opts.bit_count()
                if count<least:
                    pivot,choices,least=j,opts,count
                    if not count: break
            for i in bits(choices):
                ans=dfs(take(free,i),opened & ~touched[i],path+(i,))
                if ans is not None: return ans
            log.write(' '.join([str(-i-1) for i in path]+['0'])+'\n'); hint.write(str(pivot)+'\n')
            return None
        ans=dfs(enabled,all_open,())
    if ans is not None:
        proof.unlink(); hints.unlink(); return {'status':'FEASIBLE','selection':ans,'nodes':nodes}
    # Independent RUP check. Under the negation of a logged clause every path row is true.
    # A candidate in the hinted positive clause is false by a disabled-row unit, a pairwise AMO,
    # or a previously checked clause with just that one extra negative literal.
    known=set(); last=None
    with proof.open() as log,hints.open() as hint:
        for rec,h in itertools.zip_longest(log,hint):
            guard(deadline); nums=list(map(int,rec.split())); j=int(h)
            assert nums[-1]==0 and all(-len(entries)<=v<0 for v in nums[:-1]) and 0<=j<primary
            path=tuple(-v-1 for v in nums[:-1]); occupied=set()
            for i in path:
                assert i in range(len(entries)) and not occupied.intersection(entries[i]); occupied.update(entries[i])
            assert j not in occupied
            possible=enabled & cols[j]
            for k in occupied: possible &= ~cols[k]
            assert all(path+(i,) in known for i in bits(possible))
            known.add(path); last=path
    assert last==()
    return {'status':'INFEASIBLE','checked':True,'proof':str(proof),'hints':str(hints),'nodes':nodes,'format':'DRAT, additions only'}

def external(primary,entries,cols,enabled,deadline,stem):
    if not all(os.access('./'+s,os.X_OK) for s in ('roundingsat','veripb')): return None
    opb=Path(stem+'.opb'); proof=Path(stem+'.pbp')
    # Remove stale proof before asking the solver to produce one for this instance.
    proof.unlink(missing_ok=True)
    with opb.open('w') as f:
        def eq(mask,rel,rhs): f.write(' '.join('+1 x'+str(i+1) for i in bits(mask))+' '+rel+' '+str(rhs)+' ;\n')
        for j,mask in enumerate(cols):
            guard(deadline)
            if mask or j<primary: eq(mask,'=' if j<primary else '<=',1)
        for i in bits(((1<<len(entries))-1)^enabled): f.write('+1 x'+str(i+1)+' = 0 ;\n')
        for d in range(13):
            for sig in range(7):
                guard(deadline); terms=[]
                for t in range(1,49):
                    if t%7==sig: terms.extend('+1 x'+str(i+1) for i in bits(cols[48*d+t-1]))
                # Repeated orbit variables have multiplicity equal to the number of points contributed.
                f.write(' '.join(terms)+' = '+str(7-int(sig==0))+' ;\n')
    def run(cmd,limit):
        return subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=max(.01,limit),check=False)
    try:
        sol=run(['./roundingsat',str(opb),'--proof-log='+str(proof)],.7*(deadline-time.monotonic()))
        if 's UNSATISFIABLE' in sol.stdout and proof.is_file():
            ver=run(['./veripb',str(opb),str(proof)],deadline-time.monotonic())
            if ver.returncode==0 and 'Verification succeeded' in ver.stdout and 'UNSAT' in (ver.stdout+' '+proof_tail(proof)).upper():
                return {'status':'INFEASIBLE','checked':True,'proof':str(proof),'instance':str(opb),'checker_tail':ver.stdout[-500:]}
        if 's SATISFIABLE' in sol.stdout:
            sel=[int(tok[1:])-1 for ln in sol.stdout.splitlines() if ln.startswith('v ') for tok in ln.split()[1:] if tok.startswith('x') and tok[1:].isdigit()]
            used=[j for i in sel for j in entries[i]]
            if len(used)==len(set(used)) and set(range(primary)).issubset(used) and all((enabled>>i)&1 for i in sel): return {'status':'FEASIBLE','selection':sel}
    except (OSError,subprocess.TimeoutExpired): pass
    return None

def proof_tail(path):
    with path.open('rb') as f:
        f.seek(max(0,path.stat().st_size-2048)); return f.read().decode(errors='replace')

def sanity():
    # Odd cycle of size three: no partition into adjacent pairs. Adding a singleton permits one.
    rows=[(0,1),(1,2),(2,0)]
    r=checked_search(3,rows,transpose(3,rows),7,end,'sanity_odd'); assert r['status']=='INFEASIBLE'
    rows.append((2,)); r2=checked_search(3,rows,transpose(3,rows),15,end,'sanity_even'); assert r2['status']=='FEASIBLE'
    assert sorted(j for i in r2['selection'] for j in rows[i])==[0,1,2]
    return [r['status'],r2['status']]

def run_case(name,deadline):
    begin=time.monotonic(); scope=cubes if name=='full' else [None]
    wanted=params.get('cube_indices') if name=='full' else None
    chosen=list(range(len(scope))) if wanted is None else sorted(set(wanted))
    assert all(0<=i<len(scope) for i in chosen)
    records=[{'cube':k,'run':False} for k in scope]
    try:
        primary,ncols,entries,objects,keys,singles=make(name,deadline)
        cols=transpose(ncols,entries); allrows=(1<<len(entries))-1
        for pos,idx in enumerate(chosen):
            guard(deadline); tick=time.monotonic(); k=scope[idx]; enabled=allrows
            if k is not None:
                # Unique first-row queen is enforced by keeping only its variable in that column.
                raw=bytearray((len(entries)+7)//8)
                for i,ki in enumerate(keys):
                    if ki>=k: raw[i>>3]|=1<<(i&7)
                enabled=int.from_bytes(raw,'little'); queen=singles[k]
                first=D.index((1,0,0))*48
                enabled &= ~cols[first] | (1<<queen)
            subend=min(deadline,tick+float(params.get('cube_seconds',4))) if name=='full' else deadline
            stem=name+'_'+str(idx); rec={'run':True,'cube':k,'status':'UNKNOWN'}
            try:
                r=external(primary,entries,cols,enabled,subend,stem) if params.get('try_veripb',True) else None
                if r is None: r=checked_search(primary,entries,cols,enabled,subend,stem)
                if 'selection' in r: r['points']=witness(name,r.pop('selection'),objects)
                rec.update(r)
            except Limit: pass
            rec['seconds']=round(time.monotonic()-tick,3); records[idx]=rec
            if rec['status']=='FEASIBLE': break
    except Limit: pass
    status='FEASIBLE' if any(r.get('status')=='FEASIBLE' for r in records) else 'INFEASIBLE' if records and all(r.get('checked') and r.get('status')=='INFEASIBLE' for r in records) else 'UNKNOWN'
    return {'status':status,'seconds_including_build':round(time.monotonic()-begin,3),'cubes':records}

out={'summary':'Per-case and per-cube bounded exact decisions. run=false means unattempted. Only completed proof checks or directly checked placements decide a case.','sanity':sanity(),'cases':{},'algebraic_exclusions':{'quarter_turn':'all units and all translations','signed_cycle':'effective unit outside {18,19,30,31} and all translations'}}
cases=params.get('cases',['inv','s30','cy18','cy19','cy30','cy31','full'])
assert all(n in set(planes)|set(slopes)|{'inv','s30','cy18','cy19','cy30','cy31','full'} for n in cases)
for i,name in enumerate(cases):
    now=time.monotonic(); case_end=now+max(0,end-now)/(len(cases)-i)
    out['cases'][name]=run_case(name,case_end)
    with open('result.json','w') as f: json.dump(out,f)
