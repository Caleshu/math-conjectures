# MathResearchLab experiment 03cfc11b-82fe-481b-99ac-83ee5aeace22
# Exhaustive centred-row count and independently checkable SAT shards
# sha256(code) = 9cac09d02bae0f7f2dfea6b0b9a7ac5a0d1cc7a0c5d653a54ec9c4bc9cf34ff2
# parameters: {"mode": "all", "primes": [11, 13, 17, 19], "start": 0, "seconds": 103}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
params = json.load(open(os.environ['MRL_PARAMS']))
import ctypes as ct
import hashlib
import itertools
import shutil
import subprocess
import time
from bisect import bisect_right
from collections import deque
from functools import lru_cache
from pathlib import Path
import numpy as np

end = time.monotonic() + min(106, float(params.get('seconds', 103)))
class OutOfTime(Exception): pass
def tick():
    if time.monotonic() >= end: raise OutOfTime
out = {'summary':'PARTIAL', 'runs':{}, 'certificates':{}, 'witnesses':[]}
def save():
    Path('result.tmp').write_text(json.dumps(out, separators=(',', ':')))
    os.replace('result.tmp', 'result.json')
def digest(path):
    with open(path,'rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()

# The optional C kernel accelerates exactly the same bitmask DFS as the fallback.
src = r'''#include <stdint.h>
typedef int (*sink)(unsigned char*,int);
static int p; static unsigned full,allowed[32],nodes; static unsigned char row[32]; static sink emit;
static int dfs(int x,unsigned cols,unsigned plus,unsigned minus){
 if ((++nodes & 1048575u)==0 && emit(row,0)) return 1;
 if(x==p) return emit(row,p);
 unsigned a=allowed[x]&~(cols|plus|minus);
 while(a){unsigned b=a&-a;a-=b;row[x]=__builtin_ctz(b);
 unsigned u=plus|b,v=minus|b;
 if(dfs(x+1,cols|b,((u<<1)&full)|(u>>(p-1)),(v>>1)|((v&1)<<(p-1))))return 1;}
 return 0;}
int enumerate(int n,unsigned *m,sink f){p=n;full=(1u<<n)-1;emit=f;nodes=0;
 for(int i=0;i<n;i++)allowed[i]=m[i];return dfs(0,0,0,0);}
'''
callback = ct.CFUNCTYPE(ct.c_int, ct.POINTER(ct.c_ubyte), ct.c_int)
kernel = None
def setup():
    global kernel
    cc = shutil.which('cc') or shutil.which('gcc') or shutil.which('clang')
    if cc:
        Path('row_kernel.c').write_text(src)
        try:
            subprocess.run([cc,'-O3','-shared','-fPIC','row_kernel.c','-o','row_kernel.so'],check=True,timeout=8,stdout=subprocess.PIPE,stderr=subprocess.PIPE,env=dict(os.environ,TMPDIR=os.getcwd()))
            kernel = ct.CDLL(str(Path('row_kernel.so').resolve())).enumerate
            kernel.argtypes = [ct.c_int,ct.POINTER(ct.c_uint),callback]
            kernel.restype = ct.c_int
        except (OSError,subprocess.SubprocessError): kernel=None
    out['row_engine']='C bitmask DFS' if kernel else 'Python bitmask DFS'

def rows_in(m):
    tick(); p=len(m); full=(1<<p)-1; rows=[]
    if kernel:
        @callback
        def emit(ptr,n):
            if n: rows.append(ct.string_at(ptr,n))
            return int(time.monotonic()>=end)
        if kernel(p,(ct.c_uint*p)(*m),emit): raise OutOfTime
    else:
        row=bytearray(p); nodes=0
        def dfs(x,c,u,v):
            nonlocal nodes
            nodes+=1
            if not nodes%32768: tick()
            if x==p: rows.append(bytes(row)); return
            a=m[x]&~(c|u|v)
            while a:
                b=a&-a; a-=b; row[x]=b.bit_length()-1
                s=u|b; t=v|b
                dfs(x+1,c|b,((s<<1)&full)|(s>>(p-1)),(t>>1)|((t&1)<<(p-1)))
        dfs(0,0,0,0)
    return rows

def affine(r): return all(z==x*r[1]%len(r) for x,z in enumerate(r))
def orbits(rows,p,translate):
    lam=3 if p==17 else 2
    assert len({pow(lam,i,p) for i in range(p-1)})==p-1
    ix=[x*pow(lam,-1,p)%p for x in range(p)]; unseen=set(rows); res=[]
    for r in rows:  # DFS tries residues in ascending order
        if r not in unseen: continue
        unseen.remove(r); q=deque([r]); w=0
        while q:
            g=q.popleft(); w+=1
            if w%256==1: tick()
            inv=bytearray(p)
            for x,z in enumerate(g): inv[z]=x
            images=[bytes(inv),bytes((-z)%p for z in g),bytes(lam*g[t]%p for t in ix)]
            if translate: images.append(bytes((g[(x+1)%p]-g[1])%p for x in range(p)))
            for h in images:
                if h in unseen: unseen.remove(h); q.append(h)
        res.append((r,w))
    assert not unseen and sum(w for r,w in res)==len(rows)
    return res

def allowed(r,k):
    p=len(r); full=(1<<p)-1; a=[full]*p
    for x,z in enumerate(r):
        ban=(1<<z)|(1<<((z+k)%p))|(1<<((z-k)%p))
        for h in (-k,0,k): a[(x+h)%p]&=~ban
    return a

def brute(m,G):
    # For each full-list row g, keep a bit for every translate t passing every x.
    p=len(m); full=(1<<p)-1; live=np.full(len(G),full,dtype=np.uint32)
    for x,a in enumerate(m):
        rot=np.array([((a>>s)|(a<<(p-s)))&full for s in range(p)],dtype=np.uint32)
        live &= rot[G[:,x]]
    result=set()
    for i in np.flatnonzero(live):
        bits=int(live[i]); g=G[i].tolist()
        while bits:
            b=bits&-bits; bits-=b; t=b.bit_length()-1
            result.add(bytes((z+t)%p for z in g))
    return result

def domain_list(r,G,cross):
    p=len(r); D={}
    for k in range(1,p//2+1):
        a=allowed(r,k); dom=rows_in(a)
        assert a==allowed(r,p-k)
        if cross: assert set(dom)==brute(a,G) and len(dom)==len(set(dom))
        D[k]=D[p-k]=dom
    return D

def check_board(B):
    p=len(B); points=[(x,y,B[y][x]) for x in range(p) for y in range(p)]
    dirs=[v for v in itertools.product((-1,0,1),repeat=3) if next((a for a in v if a),0)==1]
    assert len(dirs)==13
    for v in dirs:
        i=next(i for i in range(3) if v[i]); j,k=[j for j in range(3) if j!=i]
        assert len({((a[j]-a[i]*v[j])%p,(a[k]-a[i]*v[k])%p) for a in points})==p*p

def planar(B):
    p=len(B); c=B[0][0]; a=B[0][1]-c; b=B[1][0]-c
    return all(z==(c+a*x+b*y)%p for y,r in enumerate(B) for x,z in enumerate(r))
def has_period(B):
    p=len(B)
    for a,b in itertools.product(range(p),repeat=2):
        if a==b==0: continue
        c=(B[b][a]-B[0][0])%p
        if all((B[(y+b)%p][(x+a)%p]-z)%p==c for y,r in enumerate(B) for x,z in enumerate(r)): return True
    return False

def transversals(r,D,visit):
    p=len(r); order=sorted(D,key=lambda k:(len(D[k]),k)); compat={}
    if any(not D[k] for k in order): return
    for i,k in enumerate(order):
        for l in order[i+1:]:
            masks=[]
            for h in D[k]:
                tick(); a=allowed(h,(l-k)%p)
                masks.append(sum(1<<j for j,g in enumerate(D[l]) if all((a[x]>>z)&1 for x,z in enumerate(g))))
            compat[k,l]=masks
    B=[None]*p; B[0]=r
    def dfs(i,live):
        tick()
        if i==len(order): visit(B); return
        k=order[i]; s=live[0]
        while s:
            b=s&-s; s-=b; j=b.bit_length()-1
            tail=[t&compat[k,l][j] for l,t in zip(order[i+1:],live[1:])]
            if all(tail): B[k]=D[k][j]; dfs(i+1,tail)
    dfs(0,[(1<<len(D[k]))-1 for k in order])

def independent(r,D):
    # No compatibility tables, forbidden masks or bitset search from the first counter.
    p=len(r); chosen={0:r}; n=0
    def dfs(left):
        nonlocal n
        tick()
        if not left:
            check_board([chosen[y] for y in range(p)]); n+=1; return
        y=min(left,key=lambda j:(len(D[j]),-j))
        for g in D[y]:
            for t,h in chosen.items():
                k=(y-t)%p; bad={0,k,(-k)%p}
                if any((g[(x+e)%p]-z)%p in bad for x,z in enumerate(h) for e in bad): break
            else:
                chosen[y]=g; dfs(left-{y}); del chosen[y]
    dfs(set(D)); return n

# Cell-level exactly-one CNF. Clause IDs are deterministic and pairwise AMOs
# are addressed without storing 802503 binary clauses in Python objects.
class Base:
    def __init__(self,lines,nvar,layers):
        self.lines=lines; self.n=nvar; self.layers=layers; self.starts=[]; self.pairs={}; s=1
        self.inc=[[] for _ in range(nvar+1)]; self.bits=[]; self.all=0
        for i,line in enumerate(lines):
            self.starts.append(s); k=len(line)
            if k not in self.pairs: self.pairs[k]=list(itertools.combinations(range(k),2))
            s+=1+len(self.pairs[k]); mask=sum(1<<v for v in line); self.bits.append(mask); self.all|=mask
            for j,v in enumerate(line): self.inc[v].append((i,j))
        self.size=s-1; self.kill=[0]*(nvar+1)
        for v in range(1,nvar+1):
            for i,_ in self.inc[v]: self.kill[v]|=self.bits[i]
    def clause(self,num):
        i=bisect_right(self.starts,num)-1; line=self.lines[i]; j=num-self.starts[i]
        if not j: return line
        a,b=self.pairs[len(line)][j-1]; return (-line[a],-line[b])
    def binary(self,i,a,b):
        a,b=sorted((a,b)); k=len(self.lines[i]); assert a<b
        return self.starts[i]+1+a*(2*k-a-1)//2+b-a-1

def row_base(m):
    p=len(m); lines=[[] for _ in range(4*p)]
    for x in range(p):
        for z in range(p):
            if m[x]>>z&1:
                for i in (x,p+z,2*p+(z-x)%p,3*p+(z+x)%p): lines[i].append(1+x*p+z)
    return Base(lines,p*p,[range(4*p)])

def cell_base(p):
    lines=[[] for _ in range(13*p*p)]; layers=[range(y*4*p,(y+1)*4*p) for y in range(p)]
    for y,x,z in itertools.product(range(p),repeat=3):
        v=1+(y*p+x)*p+z
        for i in (x,p+z,2*p+(z-x)%p,3*p+(z+x)%p): lines[4*p*y+i].append(v)
        for j,(a,c) in enumerate(itertools.product((-1,0,1),repeat=2)):
            lines[(4+j)*p*p+((x-a*y)%p)*p+(z-c*y)%p].append(v)
    assert all(len(line)==p for line in lines)
    return Base(lines,p**3,layers)

def write_cnf(path,B,extra):
    with open(path,'w') as f:
        f.write(f'p cnf {B.n} {B.size+len(extra)}\n')
        for i,line in enumerate(B.lines):
            if i%256==0: tick()
            f.write(' '.join(map(str,line))+' 0\n'); f.writelines(f'{-a} {-b} 0\n' for a,b in itertools.combinations(line,2))
        for c in extra: f.write(' '.join(map(str,c))+' 0\n')

def replay(cnf,lrat,drat):
    # Read the actual DIMACS and LRAT, independently of all search incidence data.
    # Keep binary clauses packed, and store long clauses separately.
    from array import array
    left=array('i',[0]); right=array('i',[0]); long={}
    with open(cnf) as f:
        h=f.readline().split(); nv,nc=map(int,h[2:]); assert h[:2]==['p','cnf']
        for i,line in enumerate(f,1):
            if i%16384==0: tick()
            q=list(map(int,line.split())); assert q.pop()==0
            if len(q)==2: left.append(q[0]); right.append(q[1])
            else: left.append(0); right.append(0); long[i]=q
    assert len(left)==nc+1
    last=nc; empty=False
    with open(lrat) as f, open(drat,'w') as d:
        for line in f:
            tick(); t=line.split(); i=int(t[0]); assert i==last+1
            v=list(map(int,t[1:])); j=v.index(0); clause=v[:j]; hints=v[j+1:-1]; assert v[-1]==0 and hints
            truth={-a for a in clause}; assert len(truth)==len(clause) and not any(a in truth for a in clause)
            for pos,hint in enumerate(hints):
                assert 0<hint<i
                c=(left[hint],right[hint]) if hint<=nc and left[hint] else long[hint]
                assert not any(a in truth for a in c)
                u=[a for a in c if -a not in truth]
                if pos==len(hints)-1: assert not u
                else: assert len(u)==1; truth.add(u[0])
            long[i]=clause; last=i; empty=not clause
            d.write(' '.join(map(str,clause))+' 0\n')
    assert empty

def sat(B,roots,blocks,order,stem):
    # Incremental assumption interface on a persistent Base. Local learned
    # clauses are discarded between queries so every proof replays on its own.
    tick(); extra=[(v,) for v in roots]+list(blocks); first=B.size+len(extra); serial=first
    path=[]; used=[None]*len(B.lines); alive=B.all; solution=None
    def push(v):
        path.append(v)
        for i,j in B.inc[v]: assert used[i] is None; used[i]=(v,j)
    def pop(v):
        path.pop()
        for i,_ in B.inc[v]: used[i]=None
    for v in roots:
        assert alive>>v&1; push(v); alive &= ~B.kill[v]
    offset=len(roots); block_ids={frozenset(-a for a in c):B.size+offset+i+1 for i,c in enumerate(blocks)}
    trace=stem+'.lrat'; cnf=stem+'.cnf'; drat=stem+'.drat'
    with open(trace,'w') as log:
        def learn(hints):
            nonlocal serial
            serial+=1
            log.write(' '.join(map(str,[serial,*(-v for v in path),0,*hints,0]))+'\n'); return serial
        def dfs(free,depth):
            nonlocal solution
            tick(); best=None; low=B.n+1
            while depth<len(order):
                for i in B.layers[order[depth]]:
                    if used[i] is None:
                        n=(B.bits[i]&free).bit_count()
                        if n<low: best=i; low=n
                        if not n: break
                if best is not None: break
                depth+=1
            if best is None:
                assert all(item is not None for item in used)
                key=frozenset(path)
                if key in block_ids: return learn([block_ids[key]])
                solution=list(path); return None
            hints=[]
            for v in B.lines[best]:
                if free>>v&1:
                    push(v); child=dfs(free&~B.kill[v],depth); pop(v)
                    if child is None: return None
                    hints.append(child)
                else:
                    i,j=next((i,j) for i,j in B.inc[v] if used[i] is not None)
                    hints.append(B.binary(i,j,used[i][1]))
            return learn(hints+[B.starts[best]])
        proof=dfs(alive,0)
        if proof is not None and roots:
            path.clear(); learn(list(range(B.size+1,B.size+offset+1))+[proof])
    if solution is not None:
        os.remove(trace); return solution,{'status':'SAT'}
    write_cnf(cnf,B,extra); replay(cnf,trace,drat)
    record={'status':'UNSAT','lrat_replay':'VERIFIED','steps':serial-first,'files':{f:digest(f) for f in (cnf,trace,drat)}}
    tool=shutil.which('drat-trim')
    if tool:
        tick()
        try:
            run=subprocess.run([tool,cnf,drat],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=max(.05,end-time.monotonic()))
            record['drat_trim']={'returncode':run.returncode,'verified':b's VERIFIED' in run.stdout and run.returncode==0}
            assert record['drat_trim']['verified'],run.stdout[-400:]
        except subprocess.TimeoutExpired: record['drat_trim']='TIMEOUT'
    else: record['drat_trim']='UNAVAILABLE'
    return None,record

def audit_model(p,vs):
    B=[bytearray([255])*p for _ in range(p)]
    for v in vs:
        t,z=divmod(v-1,p); y,x=divmod(t,p); B[y][x]=z
    assert all(255 not in r for r in B); check_board(B); return B

def run_stage(stage,p,data):
    rows,G=data; linear=stage=='cells'; orb=orbits(rows,p,not linear)
    label=f'{stage}_p{p}'; alpha={i for i,(r,w) in enumerate(orb) if affine(r)}
    sampled=set(sorted(set(range(len(orb)))-alpha)[:5])|alpha
    rec={'partition':'M,N,I' if linear else 'T,M,N,I','orbit_count':len(orb),'manifest':[[list(r),w] for r,w in orb],'shards':[], 'complete':False}
    out['runs'][label]=rec; save(); print(label,'orbit_count',len(orb),flush=True)
    lo=int(params.get('start',0)); hi=min(len(orb),int(params.get('stop',len(orb)))); assert 0<=lo<=hi
    B=cell_base(p) if linear else None
    for idx in range(lo,hi):
        tick(); r,w=orb[idx]; a=idx in alpha
        D=domain_list(r,G,stage=='count' and idx in sampled); sizes=[len(D[k]) for k in range(1,p)]
        item={'index':idx,'root':list(r),'weight':w,'affine':a,'sizes':sizes}; stem=f'{stage}_{p}_{idx}'
        if stage=='count':
            tally=[0,0,0]
            def visit(board):
                check_board(board); plane=planar(board); tally[0]+=1; tally[1]+=int(plane)
                if not plane:
                    period=has_period(board); tally[2]+=int(not period)
                    if not any(v['p']==p and v['periodic']==period for v in out['witnesses']):
                        out['witnesses'].append({'p':p,'periodic':period,'rows':[list(h) for h in board]}); save()
            transversals(r,D,visit); item.update(c=tally[0],planes=tally[1],aperiodic=tally[2],brute_domains=idx in sampled)
            if a:
                # Independent arithmetic count of the planar extensions only.
                b_ok=[b for b in range(p) if all((r[1]*e+b-c)%p for e,c in itertools.product((-1,0,1),repeat=2))]
                assert tally[1]==len(b_ok); item['plane_slopes']=b_ok
        elif stage=='domains':
            if not a:
                for k in range(1,p//2+1):
                    key=f'{stem}_{k}'; blocks=[tuple(-(1+x*p+z) for x,z in enumerate(h)) for h in D[k]]
                    # Feasibility of each listed row is checked separately from exhaustion.
                    m=allowed(r,k)
                    for h in D[k]:
                        assert all(m[x]>>z&1 for x,z in enumerate(h))
                        assert all(len({(z+s*x)%p for x,z in enumerate(h)})==p for s in (-1,0,1))
                    model,proof=sat(row_base(m),[],blocks,[0],key); assert model is None
                    assert m==allowed(r,p-k) and D[k]==D[p-k]
                    proof['heights']=[k,p-k]; out['certificates'][key]=proof; save()
            item['c']=independent(r,D)
            if item['c'] and not a:
                def keep(board):
                    check_board(board)
                    if not any(z.get('root')==list(r) for z in out['witnesses']): out['witnesses'].append({'p':p,'root':list(r),'rows':[list(t) for t in board],'periodic':has_period(board)})
                transversals(r,D,keep)
        else:
            roots=[1+x*p+z for x,z in enumerate(r)]; blocks=[]
            order=sorted(D,key=lambda k:(len(D[k]),k))+[0]; planes=0
            while True:
                key=f'{stem}_{len(blocks)}'; model,proof=sat(B,roots,blocks,order,key)
                if model is None:
                    out['certificates'][key]=proof; item.update(c=len(blocks),planes=planes,status='UNSAT' if not blocks else 'ENUMERATED'); break
                board=audit_model(p,model); assert bytes(board[0])==r; planes+=int(planar(board))
                if not a:
                    out['witnesses'].append({'p':p,'rows':[list(t) for t in board],'periodic':has_period(board)}); item['status']='SAT'; break
                blocks.append(tuple(-v for v in model))
        rec['shards'].append(item); print(json.dumps(item,separators=(',',':')),flush=True); save()
    rec['complete']=(lo==0 and hi==len(orb)); rec['range']=[lo,hi]
    if rec['complete'] and all('c' in t for t in rec['shards']):
        C=sum(t['weight']*t['c'] for t in rec['shards']); rec.update(C0=C,F3=p*C)
        ac=sum(t['weight']*t['c'] for t in rec['shards'] if t['affine']); rec['affine_root_completions']=ac
        if p==19: rec['affine_control_matches_168']=(ac==168)
        if stage=='count':
            A=sum(t['weight']*t['aperiodic'] for t in rec['shards']); assert A%(p*p)==0
            rec['m']=A//(p*p)
            if p==19: assert sum(t['weight']*t['planes'] for t in rec['shards'])==168
            if p in (11,13,17): assert C=={11:24,13:48,17:120}[p]
        print(label,'C0',C,'F3',p*C,flush=True)
    save()

def main():
    setup(); mode=params.get('mode','all'); assert mode in ('all','count','domains','cells')
    stages=['count','domains','cells'] if mode=='all' else [mode]; data={}
    for stage in stages:
        for p in params.get('primes',[11,13,17,19]):
            assert p in (11,13,17,19)
            if stage!='count' and p!=19: continue
            if p not in data:
                tick(); full=(1<<p)-1; rows=rows_in([1]+[full]*(p-1)); na=sum(map(affine,rows))
                assert len(rows)=={11:8,13:348,17:8276,19:43184}[p] and na==p-3
                assert all(rows[i-1]<rows[i] for i in range(1,len(rows)))
                check_board([bytes((2*x+4*y)%p for x in range(p)) for y in range(p)])
                data[p]=(rows,np.frombuffer(b''.join(rows),dtype=np.uint8).reshape(-1,p)); out.setdefault('centred_rows',{})[p]=[len(rows),na]
                print('p',p,'centred',len(rows),'affine',na,flush=True); save()
            run_stage(stage,p,data[p])
    runs=list(out['runs'].values())
    out['summary']='Requested stages complete' if runs and all(r['complete'] for r in runs) else 'Requested index range finished; inspect manifests for remaining coverage'
    if 'count_p19' in out['runs'] and 'm' in out['runs']['count_p19']:
        r=out['runs']['count_p19']; out['summary']+=f". Exhaustive p=19 count: F3={r['F3']}, m19={r['m']}"

save()
try: main()
except OutOfTime:
    out['summary']='PARTIAL at the internal deadline. Only completed shards and individually replayed certificates are credited. Inspect each manifest and resume at its first missing index.'
except Exception as e:
    out['summary']='ERROR; no conclusion from the interrupted stage'; out['error']=repr(e)
finally: save()
