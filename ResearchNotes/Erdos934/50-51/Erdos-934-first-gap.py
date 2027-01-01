#!/usr/bin/env python3
"""Three 50-edge hosts and explicit witnesses at all sizes 1 through 50.

Run with Python 3.10 or later. No files or external packages are needed.
With --edges print all fifty edge lists in JSON. A letter pair denotes an
edge on the vertex alphabet A through Y. Bit i of a mask keeps edge i in
the host in the displayed order, starting at zero from the first edge.
This checks attainability only. The exclusion at 51 has a separate proof.
"""
from collections import defaultdict,deque
from itertools import combinations
import json
import sys

HOSTS={
    38: """AC BC AD BD AE BF EG FH GI HI JK JL KM LM BN GN JN CO HO MO EP FP KP DQ IQ
           LQ CR HR JR DS GS MS AT IT KT EU FU LU NV OV PW QW VW RX SX WX TY UY VY XY""".split(),
    42: """AC BC AD BD AE BF EG FH GI HI JK JL KM LM CN GN JN DO HO MO EP FP KP AQ IQ
           LQ DR HR JR CS GS MS BT IT KT EU FU LU NV OV PW QW VW RX SX WX TY UY VY XY""".split(),
    71: """AC BC AD BD AE AF EG FG HI HJ IK JK BL BM CN GN JN DO IO LO EP HP LP FQ HQ
           MQ CR GR IR DS JS MS FT KT LT EU KU MU NV OV PW QW VW RX SX WX TY UY VY XY""".split(),
}
MASKS=[0]+[int(x,16) for x in """
2000000000000 3000000000000 3800000000000 3c00000000000 3e00000000000
3f00000000000 3f80000000000 3fc0000000000 3fe0000000000 3ff0000000000
3ff8000000000 3ffc000000000 3fcf800000000 3fcfc00000000 3fcfe00000000
3fcff00000000 3fefa03000000 3fefe03000000 3feff03000000 3feff03800000
3fffe03600000 3ffff03600000 3ffff03e00000 3ffff03f00000 3fffe83683000
3ffff83683000 3ffff83e83000 3ffff83f83000 3fffe93693c00 3ffff93693c00
3ffff93e93c00 3ffff93f93c00 3ffe7db4dbf00 3ffe6ff4dbf00 3ffe6ff4fbf00
3ffe6ff4fff00 3bff0bfef7eaa 3fffedb7dbfc0 3ffffdb7dbfc0 3ffffdbfdbfc0
3bdf8fc7ffffb 3ffffb7fb7c3f 3fffdf6fbfc7f 3ffff77f77f3f 3fffff7ff7f37
3fffff7ff7f3f 3ffff7ff7fffe 3fffffff7fffe 3fffffffffffe 3ffffffffffff
""".split()]


def check(value,*data):
    if not value:
        raise ValueError(data)


def host(m):
    if m==42:
        return 42
    return 38 if m<44 else 71


def sample(m):
    check(1<=m<=50 and 0<MASKS[m]<1<<50)
    return [uv for i,uv in enumerate(HOSTS[host(m)]) if MASKS[m]>>i & 1]


def audit(E,m):
    check(len(set(E))==len(E)==m)
    adj=defaultdict(set)
    for x,y in E:
        check('A'<=x<y<='Y')
        adj[x].add(y)
        adj[y].add(x)
    check(max(map(len,adj.values()))<=4)
    line={uv:set() for uv in E}
    count=0
    for a,b in combinations(E,2):
        x,y=a
        z,t=b
        check((adj[x]|adj[y])&(adj[z]|adj[t]),m,a,b)
        if x in b or y in b:
            line[a].add(b)
            line[b].add(a)
        count+=1
    for start in E:
        q=deque([start])
        dist={start:0}
        while q:
            e=q.popleft()
            for f in line[e]:
                if f not in dist:
                    dist[f]=dist[e]+1
                    q.append(f)
        check(len(dist)==m and max(dist.values())<=3,m,start)
    return count


def main():
    check(len(MASKS)==51)
    for E in HOSTS.values():
        audit(E,50)
    results={m:sample(m) for m in range(1,51)}
    checks=sum(audit(E,m) for m,E in results.items())
    check(checks==20825)
    if '--edges' in sys.argv:
        print(json.dumps(results,separators=(',',':')))
    else:
        print('Three verified 50-edge hosts. All sizes 1 through 50 are attained.')
        print('Checked',checks,'unordered edge pairs and all line graph distances.')


if __name__=='__main__':
    main()
