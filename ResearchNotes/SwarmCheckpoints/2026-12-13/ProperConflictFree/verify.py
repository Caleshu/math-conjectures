"""Independent PCF verifier. Usage: python3 -B verify.py input.graph 5
.graph: a vertex count then unordered zero-based edges. No symmetry assumptions in CNF.
An UNSAT conclusion requires a gap-free RUP proof from the generated clauses.
"""
from itertools import combinations, product
from collections import Counter
from pathlib import Path
import subprocess, sys, time

def graph(p):
 words=list(map(int,p.read_text().split()))
 n,*es=words
 assert n>=1 and len(es)%2==0
 N=[set()for _ in range(n)]
 for i,j in zip(es[::2],es[1::2]):
  assert 0<=i<n and 0<=j<n and i!=j and i not in N[j]
  N[i].add(j);N[j].add(i)
 seen={0}
 for _ in N:seen.update(*[N[i]for i in list(seen)])
 assert len(seen)==n
 assert max(map(len,N))<=4
 return [sorted(S) for S in N]

def encode(N,k):
 # One-hot, then one witness port per vertex. Any selected port has a unique color.
 n=len(N)
 Y=lambda v,c: v*k+c+1
 m=n*k; C=[]
 for i,T in enumerate(N):
  C.append([Y(i,c)for c in range(k)])
  for c,d in combinations(range(k),2): C.append([-Y(i,c),-Y(i,d)])
  for j in T:
   if i<j:
    for c in range(k):C.append([-Y(i,c),-Y(j,c)])
  if T:
   ports=[]
   for j in T:
    m+=1;ports.append(m)
    for h in T:
     if h!=j:
      for c in range(k):C.append([-m,-Y(j,c),-Y(h,c)])
   C.append(ports)
 return m,C

def check_rup(proof,C,m):
 D={j:tuple(row) for j,row in enumerate(C,1)}
 seq=len(D);steps=0
 for line in proof.read_text().splitlines():
  t=line.split()
  if not t or t[0]=='c':continue
  if t[1]=='d':continue # retaining earlier clauses only strengthens the checker
  q,*v=map(int,t)
  assert q>seq
  seq=q
  k=v.index(0);row=tuple(v[:k]);hints=v[k+1:]
  assert hints and hints[-1]==0 and all(h>0 for h in hints[:-1])
  assert all(0<abs(l)<=m for l in row)
  assigned={-x for x in row}
  clash=bool(assigned.intersection(row))
  for h in hints[:-1]:
   if clash:break
   lits=D[h]
   assert not assigned.intersection(lits)
   left={v for v in lits if -v not in assigned}
   if not left:clash=True;break
   assert len(left)==1,(h,left)
   assigned.update(left)
  assert clash,q
  D[q]=row;steps+=1
  if not row:return steps
 raise ValueError("no empty clause")

def good(N,k,c):
 return all(0<=x<k for x in c) and all(not T or (all(c[i]!=c[j] for j in T) and 1 in Counter(c[j]for j in T).values())for i,T in enumerate(N))

def plain(N,k,timeout=5):
 # A direct search using multiplicities, with first-occurrence symmetry only.
 c=[-1]*len(N);limit=time.monotonic()+timeout
 def visit(i,a):
  if time.monotonic()>limit:raise TimeoutError
  if i==len(N):return c.copy()
  for x in range(min(a+1,k)):
   if any(c[j]==x for j in N[i]):continue
   c[i]=x
   if all(1 in Counter(c[u]for u in N[j]).values() for j in N[i] if max(N[j])==i):
    z=visit(i+1,max(a,x+1))
    if z:return z
   c[i]=-1
  return None
 return visit(0,0)

def verify(p,k):
 N=graph(p);m,C=encode(N,k)
 F=p.with_suffix('.'+str(k)+'.cnf');P=F.with_suffix('.lrat')
 F.write_text(f'p cnf {m} {len(C)}\n'+''.join(' '.join(map(str,row))+' 0\n' for row in C))
 result=subprocess.run(['cadical','-q','-t','10','--plain','--lrat','--no-binary',str(F),str(P)],text=True,capture_output=True,timeout=12)
 if result.returncode==20:
  assert 's UNSATISFIABLE' in result.stdout
  t=check_rup(P,C,m)
  print('verified UNSAT',p,'k',k,'n',len(N),'maxdegree',max(map(len,N)),'RUP steps',t)
 elif result.returncode==10:
  a={int(v)for line in result.stdout.splitlines() if line.startswith('v ')for v in line.split()[1:]}
  c=[next(x for x in range(k)if i*k+x+1 in a)for i in range(len(N))]
  assert good(N,k,c)
  print('verified SAT',p,'k',k,c)
 else:raise RuntimeError(result.stderr+result.stdout[-300:])
 try:d=plain(N,k)
 except TimeoutError:print('direct search budget');return
 assert (d is None)==(result.returncode==20)
 if d:assert good(N,k,d)
 print('direct search agrees')
if __name__=='__main__':
 if not __debug__:raise RuntimeError('Do not disable assertions')
 verify(Path(sys.argv[1]),int(sys.argv[2]))
