# MathResearchLab experiment 89dd5b68-c460-48d2-ace7-449a92c5a7ae
# Odd central sections, exhaustive symmetric slice search, and an independent antipodal CP-SAT audit
# sha256(code) = bbe14788c4d7d5d80123fea827e9d2258818523892c60b466e86d8e5f9d55a12
# parameters: {"seconds": 100, "resume": {}}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import time
from collections import Counter
from itertools import product

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
end = start + min(103.0, float(params.get('seconds', 100)))
reserve = min(22.0, max(0.0, (end-start)*0.22))
search_end = end-reserve
primes = (11,13,17,19,23)
prior = params.get('resume', {})  # Pass the previous result object here to continue.
report = {'summary':'Finite searches. Only EXHAUSTED records give complete DFS counts. A PARTIAL count is a lower bound.', 'boards':{}, 'cp_sat':{}, 'author_support':'proved_here', 'justification':'Exact covers branch on a required label with a unique occupant. Plane leaves are counted separately and rejected from the witness set.'}

def bits(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length()-1
        mask ^= b

def fullword(w,p):
    return (0,) + tuple(w) + tuple((-v)%p for v in reversed(w))

def odd_ok(r,p):
    return r[0]==0 and all((r[x]+r[-x])%p==0 for x in range(p)) and all(len({(v+k*x)%p for x,v in enumerate(r)})==p for k in (-1,0,1))

def linear(r,p):
    return all(v==r[1]*x%p for x,v in enumerate(r))

def catalogue(p,old,deadline):
    if old.get('status')=='EXHAUSTED':
        return old
    h=p//2
    def mag(v):
        v%=p
        return min(v,p-v)
    rows=[]
    labels=[]
    columns=[0]*(4*h)
    for x in range(1,h+1):
        for z in range(1,p):
            if z in (x,p-x):
                continue
            ids=[i*h+mag(a)-1 for i,a in enumerate((x,z,z+x,z-x))]
            j=len(rows)
            rows.append((x,z))
            labels.append(sum(1<<i for i in ids))
            for i in ids:
                columns[i]|=1<<j
    conflict=[]
    for m in labels:
        a=0
        for i in bits(m):
            a|=columns[i]
        conflict.append(a)
    stack=old.get('frontier', [((1<<len(rows))-1,(1<<(4*h))-1,[])])
    words=old.get('half_words',[])
    nodes=old.get('nodes',0)
    while stack:
        if nodes%512==0 and time.monotonic()>=deadline:
            return dict(status='PARTIAL',nodes=nodes,frontier=stack,half_words=words)
        avail,left,path=stack.pop()
        nodes+=1
        if not left:
            w=[0]*h
            for j in path:
                x,z=rows[j]
                w[x-1]=z
            words.append(w)
            continue
        opts=min((avail & columns[i] for i in bits(left)),key=int.bit_count)
        for j in bits(opts):
            stack.append((avail & ~conflict[j],left ^ labels[j],path+[j]))
    pool={fullword(w,p) for w in words}
    assert len(pool)==len(words) and all(odd_ok(r,p) for r in pool)
    reps=[]
    while pool:
        r=next(iter(pool))
        orb=orbit(r,p)
        assert orb<=pool
        pool-=orb
        reps.append({'row':list(min(orb)),'size':len(orb),'linear':linear(r,p)})
    reps.sort(key=lambda e:e['row'])
    nl=sum(e['size'] for e in reps if e['linear'])
    assert nl==p-3
    return dict(status='EXHAUSTED',nodes=nodes,count=len(words),linear_count=nl,representatives=reps)

def orbit(r,p):
    out=set()
    for swap in (False,True):
        for sign in (1,-1):
            for k in range(1,p):
                v=[0]*p
                for x,z in enumerate(r):
                    a,b=(z,x) if swap else (x,z)
                    v[k*a%p]=sign*k*b%p
                out.add(tuple(v))
    return out

def local_roots(p):
    out=set()
    for b,t in product(range(p),repeat=2):
        points=((0,0),(1,b),(-1,-b),(2,t),(-2,-t))
        if all(len({(z+k*x)%p for x,z in points})==5 for k in (-1,0,1)):
            out.add((b,t))
    return out

def dirs():
    return [v for v in product((-1,0,1),repeat=3) if next((a for a in v if a),0)==1]

def normals(p):
    return [(a,b) for a,b in product(range(p),repeat=2) if all((a*i+b*j-k)%p for i,j,k in dirs())]

# This routine consumes literal three-dimensional cells. It does not use DFS masks or CP columns.
def verify(cells,p):
    S=set(cells)
    assert len(cells)==len(S)==p*p and (0,0,0) in S
    assert all(tuple(-a%p for a in q) in S for q in S)
    seq=sorted(S)
    pairs=0
    for i,(x,y,z) in enumerate(seq):
        for X,Y,Z in seq[:i]:
            ds=[abs((a+p//2)%p-p//2) for a in (x-X,y-Y,z-Z)]
            m=max(ds)
            assert any(0<d<m for d in ds), 'attacking pair'
            pairs+=1
    lines=0
    for v in dirs():
        i=next(j for j in range(3) if v[j])
        hist=Counter(tuple((q[j]-q[i]*v[j])%p for j in range(3) if j!=i) for q in S)
        assert len(hist)==p*p and set(hist.values())=={1}
        lines+=len(hist)
    heights={(x,y):z for x,y,z in S}
    assert len(heights)==p*p
    F=[[heights[x,y] for x in range(p)] for y in range(p)]
    a,b=F[0][1],F[1][0]
    plane=all((z-a*x-b*y)%p==0 for x,y,z in S)
    # Since 0 is occupied, every translation period is itself an occupied cell.
    periods=[q for q in seq if all(((x+q[0])%p,(y+q[1])%p,(z+q[2])%p) in S for x,y,z in seq)]
    sections={}
    for i in range(3):
        sections['xyz'[i]+'=0']=[q for q in seq if q[i]==0]
        for j in range(i):
            for s in (1,-1):
                name='xyz'[j]+'='+('-' if s<0 else '')+'xyz'[i]
                sections[name]=[q for q in seq if (q[j]-s*q[i])%p==0]
    assert len(sections)==9 and all(len(v)==p for v in sections.values())
    assert pairs==p*p*(p*p-1)//2 and lines==13*p*p
    return dict(size=len(S),odd=True,unordered_pairs_checked=pairs,attacking_pairs=0,exact_one_lines=lines,plane=plane,translation_stabilizer=periods,trivial_translation_stabilizer=len(periods)==1,slices_y_then_x=F,nine_central_sections_xyz=sections)

class Board:
    def __init__(self,p,words):
        self.p=p
        self.h=p//2
        self.allcells=(1<<(p*p))-1
        self.alllines=(1<<(4*p))-1
        self.allwords=(1<<len(words))-1
        self.allowed=[[0]*p for _ in range(self.h+1)]
        for i,r in enumerate(words):
            for t in range(1,self.h+1):
                self.allowed[t][r[t]]|=1<<i
        self.labels=[]
        self.lines=[0]*(4*p)
        self.neg=[]
        for x,z in product(range(p),repeat=2):
            q=x*p+z
            ids=(x,p+z,2*p+(x+z)%p,3*p+(x-z)%p)
            self.labels.append(sum(1<<i for i in ids))
            for i in ids:
                self.lines[i]|=1<<q
            self.neg.append((-x%p)*p+(-z%p))
        self.same=[]
        for label in self.labels:
            mask=0
            for i in bits(label):
                mask|=self.lines[i]
            self.same.append(mask)
        self.near=[None]
        for d in range(1,self.h+1):
            self.near.append([sum(1<<(((x+d*i)%p)*p+(z+d*j)%p) for i,j in product((-1,0,1),repeat=2)) for x,z in product(range(p),repeat=2)])
        self.rc=self.lines[:2*p]
        self.sec=[None]
        for t in range(1,self.h+1):
            self.sec.append([[(i,self.allowed[t][u]) for i,(yes,u) in enumerate(((x==0,z),(z==0,x),(x==z,x),((x+z)%p==0,x),(x==t,z),(x==p-t,z),(z==t,x),(z==p-t,x))) if yes] for x,z in product(range(p),repeat=2)])

    def distance(self,d):
        r=d%self.p
        return min(r,self.p-r)

    def initial(self,row):
        p=self.p
        future=[]
        for t in range(1,self.h+1):
            m=self.allcells
            for x,z in enumerate(row):
                m &= ~self.near[t][p*x+z]
            future.append(m)
        return (future,self.alllines,(self.allwords,)*8)

    def advance(self,state,depth,q):
        A,left,sections=state
        p=self.p
        t=1+depth//p
        assert (A[0]>>q)&1 and left & self.labels[q]==self.labels[q]
        changed=list(sections)
        for i,allowed in self.sec[t][q]:
            changed[i]&=allowed
            if not changed[i]:
                return None
        neg=self.neg[q]
        future=[A[j] & ~(self.near[j][q] | self.near[self.distance(2*t+j)][neg]) for j in range(1,len(A))]
        left ^= self.labels[q]
        if not left:
            if any(not (m & line) for m in future for line in self.rc):
                return None
            return (future,self.alllines,changed)
        current=A[0] & ~(self.same[q] | self.near[self.distance(2*t)][neg])
        return ([current]+future,left,changed)

    def options(self,state):
        A,left,_=state
        return min((A[0] & self.lines[i] for i in bits(left)),key=int.bit_count)


def fresh(h):
    return dict(status='PARTIAL',nodes_per_level=[0]*h,completed_slices_passing_forward_checks=[0]*h,leaves=0,planes=0,nonplanar=[],cursor=None)

def slice_search(B,row,permitted,rec,deadline):
    if rec['status']=='EXHAUSTED' or time.monotonic()>=deadline:
        return
    p,h=B.p,B.h
    state=B.initial(row)
    saved=rec['cursor']
    path=list(saved['path']) if saved else []
    remaining=list(saved['remaining']) if saved else [None]
    states=[state]
    for depth,q in enumerate(path):
        state=B.advance(state,depth,q)
        assert state is not None
        states.append(state)
    assert len(states)==len(remaining)
    while remaining and time.monotonic()<deadline:
        depth=len(path)
        t=depth//p
        if remaining[-1] is None:
            rec['nodes_per_level'][t]+=1
            remaining[-1]=B.options(states[-1])
        opts=remaining[-1]
        if not opts:
            remaining.pop()
            states.pop()
            if path:
                path.pop()
            continue
        bit=opts & -opts
        remaining[-1]^=bit
        q=bit.bit_length()-1
        child=B.advance(states[-1],depth,q)
        if child is None:
            continue
        if (depth+1)%p==0:
            rec['completed_slices_passing_forward_checks'][t]+=1
        if depth+1<p*h:
            path.append(q)
            states.append(child)
            remaining.append(None)
            continue
        cells=[(x,0,z) for x,z in enumerate(row)]
        for j,r in enumerate(path+[q]):
            x,z=divmod(r,p)
            y=1+j//p
            cells.extend(((x,y,z),(-x%p,-y%p,-z%p)))
        rec['leaves']+=1
        a=row[1]
        b=next(z for x,y,z in cells if x==0 and y==1)
        if (a,b) in permitted and all((z-a*x-b*y)%p==0 for x,y,z in cells):
            rec['planes']+=1  # Terminal no-good for this origin plane.
        else:
            audit=verify(cells,p)
            assert not audit['plane']
            rec['nonplanar'].append(audit)
    rec['status']='PARTIAL' if remaining else 'EXHAUSTED'
    rec['cursor']={'path':path,'remaining':remaining} if remaining else None
    assert rec['leaves']==rec['planes']+len(rec['nonplanar'])


def root_table(p,cat,shards,multiplicities):
    roots=sorted(local_roots(p))
    if p==23:
        assert len(roots)==296
    data={r:dict(status='EXHAUSTED' if cat['status']=='EXHAUSTED' else 'PARTIAL',central_rows=0,leaves_seen_weighted=0,planes_seen_weighted=0,nonplanes_seen_weighted=0,representatives=[]) for r in roots}
    for i,mult in enumerate(multiplicities):
        rec=shards[str(i)]
        for r,w in mult.items():
            item=data[r]
            item['representatives'].append([i,w])
            item['central_rows']+=w
            item['leaves_seen_weighted']+=w*rec['leaves']
            item['planes_seen_weighted']+=w*rec['planes']
            item['nonplanes_seen_weighted']+=w*len(rec['nonplanar'])
            if rec['status']!='EXHAUSTED':
                item['status']='PARTIAL'
    return {f'{b},{t}':v for (b,t),v in data.items()}


def run_board(p,deadline):
    old=prior.get('boards',{}).get(str(p),{})
    boardrec={}
    report['boards'][str(p)]=boardrec
    cat=catalogue(p,old.get('catalogue',{}),deadline)
    boardrec['catalogue']=cat
    shards={}
    boardrec['shards_by_representative_index']=shards
    if cat['status']!='EXHAUSTED':
        boardrec['status']='PARTIAL'
        if p==23:
            boardrec['ordered_root_shards']=root_table(p,cat,shards,[])
        return
    entries=cat['representatives']
    words=[]
    mult=[]
    for e in entries:
        orb=orbit(e['row'],p)
        assert len(orb)==e['size'] and tuple(e['row'])==min(orb)
        words.extend(sorted(orb))
        mult.append(Counter((r[1],r[2]) for r in orb))
    assert len(set(words))==len(words)==cat['count']
    B=Board(p,words)
    planes=set(normals(p))
    plane_targets=[]
    for i,e in enumerate(entries):
        shards[str(i)]=old.get('shards_by_representative_index',{}).get(str(i),fresh(p//2))
        target=sum(a==e['row'][1] for a,b in planes) if e['linear'] else 0
        plane_targets.append(target)
    weighted=sum(e['size']*n for e,n in zip(entries,plane_targets))
    assert weighted==len(planes)
    if p in (11,13,23):
        assert weighted=={11:24,13:48,23:288}[p]
    if p==23:
        assert sum(e['linear'] for e in entries)==5 and sum(plane_targets)==72
    boardrec['plane_control']={'direct_origin_planes':weighted,'by_representative':plane_targets,'unweighted_sum':sum(plane_targets)}
    order=[i for i in range(len(entries)) if shards[str(i)]['status']!='EXHAUSTED']
    weights={i:1 for i in order}
    if p==23:
        preferred=[next((i for i,e in enumerate(entries) if e['linear']==flag),None) for flag in (True,False)]
        for i in preferred:
            if i in weights:
                weights[i]=max(1,len(order)//5)
        order.sort(key=lambda i:i not in preferred)
    left=sum(weights.values())
    for i in order:
        now=time.monotonic()
        cut=now+max(0,deadline-now)*weights[i]/left
        left-=weights[i]
        rec=shards[str(i)]
        slice_search(B,entries[i]['row'],planes,rec,cut)
        if rec['status']=='EXHAUSTED':
            assert rec['planes']==plane_targets[i]
    finished=all(s['status']=='EXHAUSTED' for s in shards.values())
    boardrec['status']='EXHAUSTED' if finished else 'PARTIAL'
    total=sum(e['size']*shards[str(i)]['leaves'] for i,e in enumerate(entries))
    seen=sum(e['size']*shards[str(i)]['planes'] for i,e in enumerate(entries))
    boardrec.update(weighted_leaves_seen=total,weighted_planes_seen=seen,weighted_nonplanes_seen=total-seen,weighted_total_exact=total if finished else None)
    if finished:
        assert seen==weighted
    if p in (11,13):
        boardrec['small_case_control']='PENDING' if not finished else ('PASS' if total==weighted else 'DISAGREEMENT')
    if p==23:
        roots=root_table(p,cat,shards,mult)
        boardrec['ordered_root_shards']=roots
        assert sum(v['leaves_seen_weighted'] for v in roots.values())==total
        boardrec['root_status_counts']=dict(Counter(v['status'] for v in roots.values()))
        hits=[(i,j) for i in range(len(entries)) for j in range(len(shards[str(i)]['nonplanar']))]
        boardrec['decision']='YES' if hits else ('NO' if finished else 'OPEN')
        boardrec['verified_nonplane_indices']=hits

# Independent CP model. A variable represents an unordered pair of literal 3D cells.
def cross_check(deadline):
    from ortools.sat.python import cp_model
    p=23
    board=report['boards']['23']
    cat=board['catalogue']
    if cat['status']!='EXHAUSTED':
        report['cp_sat']['availability']='Central-section catalogue unfinished'
        return
    entries=cat['representatives']
    picks=[next((i for i,e in enumerate(entries) if e['linear']==flag),None) for flag in (True,False)]
    if None in picks:
        report['cp_sat']['missing_class']='Catalogue has no representative in one requested class'
    picks=[i for i in picks if i is not None]
    V=dirs()
    def neg(q):
        return tuple(-a%p for a in q)
    def antipode(q):
        return min(q,neg(q))
    forbidden={tuple(k*a%p for a in v) for v in V for k in range(p)}
    points=[q for q in product(range(p),repeat=3) if q not in forbidden and q<neg(q)]
    assert len(points)==5940
    index={q:i for i,q in enumerate(points)}
    columns={}
    for d,v in enumerate(V):
        j=next(i for i in range(3) if v[i])
        for i,q in enumerate(points):
            projection=tuple((q[k]-q[j]*v[k])%p for k in range(3) if k!=j)
            assert any(projection)
            columns.setdefault((d,antipode(projection)),[]).append(i)
    assert len(columns)==3432 and sum(map(len,columns.values()))==5940*13
    model=cp_model.CpModel()
    var=[model.new_bool_var(f'q{i}') for i in range(len(points))]
    for ids in columns.values():
        model.add_exactly_one([var[i] for i in ids])
    # Plant a legal plane before installing the blockers, checking every actual CP column.
    plane_ids=[]
    for a,b in normals(p):
        ids=[i for i,(x,y,z) in enumerate(points) if (a*x+b*y-z)%p==0]
        assert len(ids)==264
        plane_ids.append(ids)
    assert len(plane_ids)==288
    control=set(plane_ids[0])
    assert all(sum(i in control for i in ids)==1 for ids in columns.values())
    qc=[(0,0,0)]+[q for i in control for q in (points[i],neg(points[i]))]
    control_audit=verify(qc,p)
    assert control_audit['plane'] and len(control_audit['translation_stabilizer'])==529
    for ids in plane_ids:
        model.add_bool_or([var[i].Not() for i in ids])
    report['cp_sat']['model']={'pair_variables':len(points),'exact_one_columns':len(columns),'plane_blockers':len(plane_ids),'positive_control_pair_checks':control_audit['unordered_pairs_checked'],'positive_control_line_checks':control_audit['exact_one_lines']}
    for pos,idx in enumerate(picks):
        row=entries[idx]['row']
        inst=model.clone()
        vs=[inst.get_bool_var_from_proto_index(i) for i in range(len(var))]
        for i,(x,y,z) in enumerate(points):
            if y==0:
                inst.add(vs[i]==int(z==row[x]))
        for x in range(1,p):
            assert antipode((x,0,row[x])) in index
        solver=cp_model.CpSolver()
        now=time.monotonic()
        seconds=max(0.0,deadline-now)/(len(picks)-pos)
        dfs=board['shards_by_representative_index'][str(idx)]
        data={'central_section_index':idx,'row':row,'dfs_status':dfs['status'],'dfs_nonplanes_seen':len(dfs['nonplanar']),'dfs_raw_leaves_seen':dfs['leaves'],'cp_nonplanar_witnesses':[]}
        report['cp_sat'][str(idx)]=data
        if seconds<0.08:
            data.update(run_status='NOT_STARTED',comparison='PENDING')
            continue
        solver.parameters.max_time_in_seconds=seconds
        solver.parameters.num_search_workers=1
        solver.parameters.enumerate_all_solutions=True
        solver.parameters.random_seed=1
        class AuditCallback(cp_model.CpSolverSolutionCallback):
            def on_solution_callback(self):
                cells=[(0,0,0)]
                for i,v in enumerate(vs):
                    if self.value(v):
                        cells.extend((points[i],neg(points[i])))
                hit=verify(cells,p)
                assert not hit['plane'] and hit['slices_y_then_x'][0]==row
                data['cp_nonplanar_witnesses'].append(hit)
                board['decision']='YES'
        status=solver.solve(inst,AuditCallback())
        name=solver.status_name(status)
        n=len(data['cp_nonplanar_witnesses'])
        exact=name in ('INFEASIBLE','OPTIMAL')
        raw=n+board['plane_control']['by_representative'][idx]
        data.update(solver_status=name,cp_nonplanes_seen=n,cp_nonplanes_exact=n if exact else None,cp_total_including_planes_exact=raw if exact else None,branches=solver.num_branches)
        if name=='MODEL_INVALID':
            data['comparison']='MODEL_INVALID'
        elif (exact and len(dfs['nonplanar'])>n) or (dfs['status']=='EXHAUSTED' and n>len(dfs['nonplanar'])):
            data['comparison']='DISAGREEMENT'
        elif exact and dfs['status']=='EXHAUSTED':
            data['comparison']='EXACT_AGREEMENT' if raw==dfs['leaves'] else 'DISAGREEMENT'
        else:
            data['comparison']='PENDING'

try:
    # Allocate time in ascending order. Early exhaustion gives time back to later boards.
    weights=(4,5,8,10,48)
    for j,p in enumerate(primes):
        now=time.monotonic()
        cut=now+max(0,search_end-now)*weights[j]/sum(weights[j:])
        run_board(p,cut)
    cross_check(end)
    board=report['boards']['23']
    report['decision_p23']=board.get('decision','OPEN')
    report['summary']='Order-23 centrally symmetric non-plane decision: '+report['decision_p23']+'. DFS records include plane control leaves. CP-SAT searches block every origin plane. A PENDING comparison or PARTIAL shard gives no negative decision.'
except Exception as exc:
    import traceback
    report['error']=traceback.format_exc()
    report['summary']='Validation or execution failure. Inspect the error before interpreting any counts.'
finally:
    report['elapsed_seconds']=time.monotonic()-start
    with open('result.json','w') as out:
        json.dump(report,out,separators=(',',':'))
