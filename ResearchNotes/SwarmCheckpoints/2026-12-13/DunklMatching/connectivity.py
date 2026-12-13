import sys
from itertools import combinations
from math import comb
def connected(num,ed,k):
    for T in combinations(range(num),k-1):
        remaining=set(range(num))-set(T)
        q=[remaining.pop()]
        while q:
            u=q.pop()
            for v in ed[u]:
                if v in remaining:
                    remaining.remove(v)
                    q.append(v)
        if remaining:return False
    return True
ok=bad=total=0
for line in sys.stdin:
    if '=' in line:continue
    graph,*h=line.split()
    n=ord(graph[0])-63;edges=[[] for i in range(n)]
    for j in range(n):
        for i in range(j):
            l=j*(j-1)//2+i
            if ((ord(graph[1+l//6])-63)>>(5-l%6))&1:
                edges[i].append(j);edges[j].append(i)
    total+=1
    k=int(sys.argv[1])
    if not connected(n,edges,k):continue
    if len(h)>k and int(h[k])==comb(n,k)-comb(n,k-1):ok+=1
    else:
        bad+=1
        if bad<8:print(graph,h,edges)
print("total",total,"ok",ok,"bad",bad)
