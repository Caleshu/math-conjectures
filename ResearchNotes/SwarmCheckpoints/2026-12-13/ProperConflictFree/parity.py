"""Diagnostic test of the characteristic-two leading-polynomial certificate.
No implication of non-colourability follows from a vanishing product.
"""
from itertools import combinations

def examples():
 for n in range(5,12):
  for j in range(2,(n+1)//2):
   yield f'C({n},1,{j})',n,{tuple(sorted((i,(i+d)%n))) for i in range(n) for d in (1,j)}
 yield 'Rook',9,{(i,j)for i,j in combinations(range(9),2) if i%3==j%3 or i//3==j//3}
 yield 'CubeSquarePrism',8,{(i,j)for i,j in combinations(range(8),2) if (i^j).bit_count() in (1,3)}
 yield 'K5-5-M',10,{(i,j)for i in range(5)for j in range(5,10)if i+5!=j}

def certificate(n,e,p=5,zero=None,drop=False):
 S=[set() for _ in range(n)]
 for i,j in e: S[i].add(j);S[j].add(i)
 assert all(len(s)==4 for s in S)
 def forced(s):
  for a,b,c,d in [tuple(s)]:
   return all(x in S[a] or y in S[z] for x,y,z in [(b,c,d),(c,b,d),(d,b,c)])
 rows=[tuple(sorted(t))for t in e]+[tuple(sorted(s))for s in S if not(drop and forced(s))]
 if drop:rows=list(set(rows))
 ids=[i for i in range(n)if i!=zero]
 rows=[tuple(ids.index(i)for i in row if i!=zero)for row in rows]
 h=len(ids)
 if not all(rows):return 0
 # Bits represent exponents as base-p words. Forbid overflow before multiplying.
 x=1;d=0;mask=[]
 for row in sorted(rows,key=max):
  while max(row)>=d:
   mask=[sum(m<<(i*p**d)for i in range(p)) for m in mask]
   mask.append((1<<((p-1)*p**d))-1);d+=1
  y=0
  for i in row:y^=(x&mask[i])<<p**i
  x=y
  if not x:return 0
 return x.bit_count()
if __name__=='__main__':
 for name,n,e in examples():
  if n>10:continue
  print(name,'in 5',certificate(n,e,5),'reduced',certificate(n,e,5,drop=True),'anchored',certificate(n,e,5,0),flush=True)
