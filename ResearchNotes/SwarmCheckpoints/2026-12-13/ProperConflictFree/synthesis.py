"""Bounded, single-process synthesis runs. A run without a candidate is a diagnostic."""
import subprocess,time
from itertools import combinations
from pathlib import Path
def pet(k,t):
 return 2*k,[(i,(i+1)%k)for i in range(k)]+[(i,k+i)for i in range(k)]+[(k+i,k+(i+t)%k)for i in range(k)]
def bip(t):
 return 2*t,[(i,t+(i+d)%t)for i in range(t)for d in (0,1,3)]
def chain(X,t):
 n,E=X
 return n*t,[(a+n*i,b+n*i)for i in range(t)for a,b in E[1:]]+[(E[0][0]+n*i,E[0][1]+n*((i+1)%t))for i in range(t)]
def disj(X,Y):
 n,E=X;m,F=Y
 return n+m,E+[(u+n,v+n)for u,v in F]
def driver():
 start=time.monotonic()
 tests={'control4':pet(3,1),'pet-pair':disj(pet(5,2),pet(5,2)),'woven-petersen':chain(pet(5,2),2),'woven-cube':chain(bip(4),3),'heawood-cube':disj(bip(7),bip(4)),'desargues':pet(10,3),'dodeca':pet(10,2),'wide':chain(bip(7),3),'woven-prism':chain(pet(3,1),4)}
 for i,(name,(n,E)) in enumerate(tests.items()):
  k=4 if name=='control4' else 5
  data=str(n)+'\n'+''.join(f'{a} {b}\n' for a,b in E)
  remaining=50-(time.monotonic()-start)
  if remaining<=0:break
  try:r=subprocess.run(['./synth',str(1800),str(k),str(int(i%2==0)),str(217+i)],input=data,text=True,timeout=min(6,remaining),capture_output=True)
  except subprocess.TimeoutExpired:
   print(name,'timeout',flush=True);continue
  print(name,k,'exit',r.returncode,r.stdout.strip(),r.stderr[:150],flush=True)
  assert r.returncode in (0,3,4)
  if r.returncode==4:
   assert r.stdout.startswith('candidate\n')
   Path(f'{name}-k{k}.graph').write_text(r.stdout.split('\n',1)[1])
if __name__=='__main__':driver()
