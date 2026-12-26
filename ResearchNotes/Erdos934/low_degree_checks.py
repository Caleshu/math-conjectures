#!/usr/bin/env python3
"""Independent integer checks for the supplementary low-degree proof."""
import itertools as it
from collections import Counter

def check(condition, *args):
    if not condition:
        raise AssertionError(args)

def weak_parts(n):
    for a in range(n+1):
        for b in range(n-a+1):
            yield a, b, n-a-b

def contact_counts():
    # Twice the local loss where k_z=1, and both degrees 3 and 4 are allowed.
    for b in range(5):
        for d in (3, 4):
            if b > d:
                continue
            twice_loss = 7*b-4*b-(d-b)*[0,1,3,4,4][b]
            check(twice_loss == {3:[0,1,3,9],4:[0,0,0,5,12]}[d][b])
    # b=0 needs at least three neighbors with b>=3. Each costs >=5 > 5/3.
    # Thus b=0 cannot occur. A second degree-three vertex costs >=1,
    # so b>=3 is impossible as well.
    profiles = set()
    for m in (58,59):
        for u1, u2, v1, v2 in it.product(range(28),range(28),range(14),range(14)):
            if u1+u2+2*v1+2*v2 != 27 or (u1+v1)%2 != 1:
                continue
            degreeU = 2*u1+3*u2
            degreeV = v1+2*v2
            if degreeU+degreeV != 2*(m-39) or degreeU>degreeV:
                continue
            c = (degreeV-degreeU)//2
            if 4*m+u1+3*v1+2*c>237:
                continue
            check((u1+u2,v1+v2) == (7,10))
            profiles.add((m,u1,v1,c))
    check(profiles == {(59,1,0,0),(58,2,1,0),(58,3,0,1)})
    return sorted(profiles)

def test_branch(m, u, v, a, b, gamma):
    # Every member of U_i is checked against every admissible neighbor subset.
    # Label deficient vertices first. A V--V edge uses one slot of the first V_i.
    # The three global profiles never have b and gamma simultaneously.
    if min(u-a, v-b, v-gamma) < 0:
        return "invalid"
    cols = [2-int(i<b)-int(i<gamma) for i in range(v)]
    rows = [3-int(i<a) for i in range(u)]
    if sum(cols) != sum(rows):
        return "balance"
    seen = False
    for matrix in it.product(*(it.combinations(range(v), s) for s in rows)):
        if [sum(i in row for row in matrix) for i in range(v)] != cols:
            continue
        seen = True
        obstruction = False
        for i,j in it.combinations(range(u),2):
            shared = set(matrix[i]).intersection(matrix[j])
            if i<a and len(shared)>=2:
                obstruction = True   # 4-cycle through a degree-three root
            if len(shared)>=3 and u == 2:
                check((u,v,a,b,gamma)==(2,3,0,0,0))
                obstruction = True   # full K_2,3, tested at the second root
        if not obstruction:
            return "open"
    return "obstruction" if seen else "no incidence matrix"

def allocations(profiles):
    for m, a, b, c in profiles:
        tally = Counter()
        gammas = [(0,0,0)] if c==0 else [(0,1,1),(1,0,1),(1,1,0)]
        for av, bv, gv in it.product(weak_parts(a),weak_parts(b),gammas):
            results = []
            for x,y,g in zip(av,bv,gv):
                # Derive group sizes by scanning both row/column equations.
                sizes = [(i,j) for i in range(8) for j in range(11)
                         if i+10-j==9 and 3*i-x==2*j-y-g]
                check(len(sizes)==1)
                u,v = sizes[0]
                results.append(test_branch(m,u,v,x,y,g))
            check(set(results)!={"open"},m,av,bv,gv)
            tally["no matrix" if any(r in ("invalid","no incidence matrix") for r in results)
                  else "4-cycle or full K2,3 obstruction"]+=1
        print((m,a,b,c), dict(tally))

def second_root():
    # A proper full K_2,3 has at least three common neighbors of x,x'.
    # Place the parents of the three y's independently in two disjoint triples.
    # If repeated, the extra k(k-1) enters K'. If distinct, both triples lie
    # in B' and both other children of p contribute internal B' edges.
    tally = Counter()
    for par in it.product(range(3), repeat=6):
        for same in (False,True):
            k = 4 if same else 3
            K = k*(k-1)
            for row in (par[:3],par[3:]):
                K += sum(q*(q-1) for q in Counter(row).values())
            if K>8:
                tally["K>8"] += 1
            elif K==8:
                # Equality would give r'=D'=0, so the triple contact has
                # an outer neighbor. Include all possible p_y>b_y with f_y<=4-b_y.
                costs=[3*p-2*b-f*min(2,max(0,p-1)) for b in range(1,5)
                       for p in range(b+2,4*b+1) for f in range(5-b)]
                check(min(costs)>0 and 140-3*K-min(costs)<116)
                tally["K=8, positive loss"] += 1
            else:
                check(K==6 and not same and len(set(par[:3]))==len(set(par[3:]))==3)
                check(140-3*K-4*2<116)
                tally["K=6, two internal edges"] += 1
    print("Second-root parent placements:",dict(tally))

if __name__=="__main__":
    profiles=contact_counts()
    print("Profiles (m, alpha, beta, c):",profiles)
    allocations(profiles)
    second_root()
    print("All low-degree checks passed.")

