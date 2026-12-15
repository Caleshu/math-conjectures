# Exact checker for the 18-vertex witness to Graffiti.pc Conjecture 76.
# Run using Python 3 with assertions enabled. Standard library only.
from itertools import combinations
from fractions import Fraction
N=18
E={tuple(e) for i in range(6) for e in combinations(range(3*i,3*i+3),2)}
E.update([(0,3),(1,6),(2,9),(4,12),(5,15)])
A=[set() for _ in range(N)]
for u,v in E: A[u].add(v); A[v].add(u)
def tree(S):
 S=set(S)
 if sum(len(A[v]&S) for v in S)!=2*(len(S)-1):return False
 seen={next(iter(S))}
 todo=list(seen)
 while todo:
  for u in (A[todo.pop()]&S)-seen:
   seen.add(u);todo.append(u)
 return seen==S
tri=[sum(v in A[u] for u,v in combinations(A[w],2)) for w in range(N)]
assert set(tri)=={1}
assert tree((6,7,1,0,3,4,12,13))
assert not any(tree(S) for S in combinations(range(N),9))
assert len(E)==23
print('18 vertices, 23 edges, one triangle at every vertex, largest induced tree exactly 8; floor average degree',int(Fraction(2*len(E),N)))
