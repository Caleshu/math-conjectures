#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
Six 19-point maximizers for the planar unit-distance problem
===========================================================

Research draft, 13 December 2026. Run with ordinary Python 3.8+.
The proof below is independent of the checker after the cited graph list.
The checker uses only the standard library and requires no network access.

Theorem
-------

Let C(n) be the number of n-point sets in the plane attaining the most
unit distances, up to all Euclidean isometries including reflections.
Then C(19) = 6. Each of the three extremal graphs has two congruence
classes of point sets. This finite computation leaves the asymptotic
question of Erdős [1] open.

Input and graph labeling
------------------------

Alexeev, Mixon and Parshall [2, Theorem 1(a,c), Table 1, Appendix A]
give u(19) = 50 and exactly three abstract graphs. Number the graphs G1,
G2, G3 as in the three 19-vertex graph6 lines in [3]. Any injective
unit-edge realization of any of them is automatically faithful, since
a unit nonedge would give 51 unit distances. The code also checks
faithfulness directly.

Use cells ij = (i,j) with 0 <= i <= 3 and 0 <= j <= 4, omitting 34.
The following are the graph6 labels, starting at 0, in grid order.

         G1                 G2                 G3
   17 12 15  9  2     17 11 15  9  3     17 11 15  9  3
   18 13 16 10  3     18 12 16 10  4     18 12 16 10  4
   14  4 11  5  1     14  6 13  0  2     13  6  5  0  7
    7  8  6  0  -      7  8  1  5  -      8 14  2  1  -

Each fixed column carries row-index edges D = {01,02,03,12,13}.
Each fixed row carries column-index edges F = D union {04,24}.
Edges incident with the hole are omitted. This gives 5*5+4*7-4 = 49
edges. The remaining edge in G1, G2, G3 respectively is

       23 -- 32           22 -- 33           24 -- 31.

These translate to graph6 labels (5,6), (13,5), (7,14). The grid
description is checked against every bit in [3] below.

Exhaustion by circle intersections
----------------------------------

Write p_ij for a point, viewed as a complex number. Anchor p_00 = 0
and p_10 = 1. Every other present cell with i,j > 0 belongs to the
unit four-cycle 00, i0, ij, 0j. The distinct points p_00 and p_ij are
the two intersections of the unit circles around the distinct p_i0 and
p_0j. Their midpoint equals the midpoint of the centers. Consequently

       p_ij = p_i0 + p_0j.

Thus these 11 rhombi fix all cells once the two axes are known. There
is no tangency branch because the two intersections are distinct.

Put w = (1 + i sqrt(3))/2. The diamond in column 0, after reflecting
if necessary, forces A = (p_i0) = (0,1,w,1-w). Let z = p_01, |z| = 1.
The two distinct unit neighbors 02 and 03 of both 00 and 01 are wz
and (1-w)z in either order. The second common neighbor of 00 and 02,
besides 01, is 04. Hence (p_0j) = z B or z conjugate(B), where

       B = (0,1,w,1-w,w-1).

Swapping rows 0 and 1 is a graph automorphism in each case. Composing
this relabeling with x -> 1-conjugate(x) restores A and interchanges
the two orientations of B, replacing z by -conjugate(z). Thus every
unlabeled class has a representative p_ij = A_i + z B_j.

For the added edge from 2j to 3k put U = A_2-A_3 = 2w-1 and
V = B_k-B_j. In the three cases V equals U, -U, -w U respectively.
Since |U|^2 = |V|^2 = 3, the last equation |U-zV| = 1 is equivalent
to |t| = 1, Re(t) = 5/6 for t = z V/U. Its only solutions give

       t = (5 +/- i sqrt(11))/6,
       z = t  for G1,   -t  for G2,   w^2 t  for G3.

This is a complete list of six candidates. No continuous choice remains.

Existence and the quotient
--------------------------

For each candidate, z lies outside K = Q(i sqrt(3)), because t lies
outside K and z/t is nonzero in K. Indeed sqrt(11/3) is irrational.
All A_i and B_j belong to K and each list has distinct entries.
Equality of two sums with different column indices would give
z = (A_i-A_r)/(B_s-B_j) in K, a contradiction. With the same column
index equality implies the same row. All 19 points are distinct and
all 50 required edges are unit, so the six candidates are maximizers.

For completeness the full automorphism group in each case has order 2.
Cells 00 and 10 are the only vertices of degree 7. Fix them individually
after a possible row swap. Their common neighbors 20 and 30 have degrees
6 and 5. The other four neighbors 01,02,03,04 of 00 have degrees
6,6,5,4. Of the first two, only 01 is adjacent to 03. Hence both axes
are fixed pointwise. Each remaining ij is the unique common neighbor of
i0 and 0j other than 00 by the two-circle argument. Thus the identity
and the row swap exhaust the automorphisms. The same argument forces
any isomorphism between two grid descriptions to preserve the cells
up to this swap, which cannot change the extra edge.

An isometry between candidates must induce such a graph isomorphism.
For fixed labels A pins a noncollinear triangle and the isometry is
the identity. A row swap forces x -> 1-conjugate(x), which reverses
the chosen B orientation. Thus two different displayed candidates
cannot be congruent, proving C(19) = 6.

Independent invariant and corollary
------------------------------------

Let S be the sum of all 171 squared pairwise distances. On the full
20-cell array the mean is m = 1/2 + z(1+w)/5, and the sum of squared
deviations from m is 5*2+4*(17/5) = 118/5. Delete h = 1-w+z(w-1).
Using sum_{u<v}|p_u-p_v|^2 = n sum_u|p_u-mean|^2 yields

       S = 19*(118/5) - 20 |h-m|^2
         = 411 + Re((24 + 16 i sqrt(3)) z).

The six values are 431 +/- 8 sqrt(33)/3, 391 +/- 8 sqrt(33)/3 and
381 +/- 2 sqrt(33)/3. They distinguish all six sets without labels.
The missing cell h is also distinct by the field argument. Restoring
it adds four required unit distances, attaining u(20) = 54 by [2].
This extension observation is unnecessary for the classification.

Checks and sources
------------------

The first check decodes [3], compares all graphs, enumerates all their
automorphisms, computes all 171 distances in each of the 12 labeled
branches, and takes orbits of the full distance matrices. Each integer
pair (p,q) represents a squared distance (p + q sqrt(33))/6. The second
check starts from the graph6 edges alone and propagates the 42 rhombi
in each graph without using the grid label tables. It uses direct field
arithmetic in Q(i sqrt(3),i sqrt(11)).

[1] P. Erdős, Some Unsolved Problems (1997), p. 5, following (5).
https://assets.cambridge.org/97805216/07667/excerpt/9780521607667_excerpt.pdf#page=5
https://www.erdosproblems.com/668

[2] B. Alexeev, D. G. Mixon, H. Parshall, The Erdős unit distance
problem for small point sets, arXiv 2412.11914v2. PDF Tables 1-3.
https://arxiv.org/pdf/2412.11914v2
https://arxiv.org/html/2412.11914v2#A1

[3] Graph6 data of [2], lines 48 through 50 with one-based numbering.
https://arxiv.org/src/2412.11914v2/anc/graph6.txt

Related work includes M. Gupta's informal n=20 note on the full
diamond plus five-point strip. It is not an input to this proof.
https://github.com/mnn31/erdos-notes/blob/main/results/0668-2/WRITEUP.md

No priority claim is made.
"""

from itertools import combinations, product

# AMP v2, graph6.txt, lines 48-50. The backticks are literal ASCII 96.
CODES = (
    "RJ?GKEB`CGh?AKAIh_`CKC`S`QoaRW",
    "R@KCAHD`CG_U?jH_SOI_IQ?sPSoQTW",
    "R?CCGx_oE?_Q?b`oKKpgGJ?cOtOPUW",
)
# Vertex labels in grid order, skipping the last cell.
LABELS = (
    (17,12,15,9,2, 18,13,16,10,3, 14,4,11,5,1, 7,8,6,0),
    (17,11,15,9,3, 18,12,16,10,4, 14,6,13,0,2, 7,8,1,5),
    (17,11,15,9,3, 18,12,16,10,4, 13,6,5,0,7, 8,14,2,1),
)
EXTRA = (((2,3),(3,2)), ((2,2),(3,3)), ((2,4),(3,1)))
V = range(19)
PAIRS = list(combinations(V, 2))
CELLS = list(product(range(4), range(5)))[:-1]
ROW = {(0,1),(0,2),(0,3),(1,2),(1,3)}
COL = ROW | {(0,4),(2,4)}
# (a,b) means a+b*w where w=exp(i*pi/3).
A = ((0,0),(1,0),(0,1),(1,-1))
B = A + ((-1,1),)


def graph6(code):
    assert ord(code[0]) - 63 == 19
    bits = ''.join(format(ord(c)-63, '06b') for c in code[1:])
    assert len(bits) == 174 and bits[171:] == '000'
    return {(u,v) for u,v in PAIRS if bits[v*(v-1)//2+u] == '1'}


def grid(labels, extra):
    ix = dict(zip(CELLS, labels))
    assert sorted(ix.values()) == list(V)
    edges = set()
    for (i,j), (k,l) in combinations(CELLS, 2):
        if (j == l and (i,k) in ROW) or (i == k and (j,l) in COL):
            edges.add(tuple(sorted((ix[i,j], ix[k,l]))))
    assert len(edges) == 49
    edges.add(tuple(sorted(ix[t] for t in extra)))
    assert len(edges) == 50
    return edges


def isomorphisms(edges, other):
    # Extend every adjacency- and degree-preserving partial injection.
    def adjacency(E):
        return [{v for e in E if u in e for v in e if v != u} for u in V]
    N, M = adjacency(edges), adjacency(other)
    f = {}

    def visit():
        if len(f) == 19:
            yield tuple(f[i] for i in V)
            return
        unused = set(V) - set(f.values())
        def choices(i):
            return [j for j in unused if len(N[i]) == len(M[j])
                    and all((u in N[i]) == (v in M[j]) for u,v in f.items())]
        _, i, options = min((len(opts), i, opts) for i in V if i not in f
                            for opts in [choices(i)])
        for j in options:
            f[i] = j
            yield from visit()
            del f[i]
    yield from visit()


def sub(x,y):
    return x[0]-y[0], x[1]-y[1]


def mul(x,y):
    a,b = x
    c,d = y
    return a*c-b*d, a*d+b*c+b*d


def conjugate(x):
    a,b = x
    return a+b, -b


def norm(x):
    a,b = x
    return a*a + a*b + b*b


def distance(x,y,sign):
    # Returns (p,q) if |x + ((5+sign*i*sqrt(11))/6)*y|^2 = (p+q*sqrt(33))/6.
    a,b = x
    c,d = y
    return (6*(norm(x)+norm(y)) + 5*(2*a*c+a*d+b*c+2*b*d),
            -sign*(a*d-b*c))


def candidates(labels, extra):
    # Let U=A[2]-A[3], V0=Y[bottom]-Y[top]. Solve |U-z*V0|=1.
    # Both have norm 3. Thus z=(U/V0)*(5 +/- i*sqrt(11))/6.
    U = sub(A[2],A[3])
    (_,jt), (_,jb) = extra
    for Y in (B, tuple(map(conjugate,B))):
        V0 = sub(Y[jb],Y[jt])
        assert norm(U) == norm(V0) == 3
        num = mul(U,conjugate(V0))
        assert all(t % 3 == 0 for t in num)
        gamma = tuple(t//3 for t in num)
        assert norm(gamma) == 1 and mul(gamma,V0) == U
        points = {v:(A[i],mul(gamma,Y[j])) for v,(i,j) in zip(labels,CELLS)}
        for sign in (1,-1):
            D = {}
            for u,v in PAIRS:
                x,y = points[u]
                s,t = points[v]
                D[u,v] = distance(sub(x,s),sub(y,t),sign)
            # Independent corollary. Test the four contacts of the omitted cell.
            h = (A[3],mul(gamma,Y[4]))
            holes = [distance(sub(h[0],x),sub(h[1],y),sign) for x,y in points.values()]
            assert (0,0) not in holes and holes.count((6,0)) == 4
            yield D


def main():
    if not __debug__:
        raise SystemExit("Use ordinary Python without -O so assertions are active.")
    graphs = [graph6(s) for s in CODES]
    assert all(not list(isomorphisms(G,H)) for G,H in combinations(graphs,2))
    all_totals = set()
    for k, (G,labels,extra) in enumerate(zip(graphs,LABELS,EXTRA),1):
        assert G == grid(labels,extra)
        autos = list(isomorphisms(G,G))
        flip = dict(zip(labels,labels[5:10]+labels[:5]+labels[10:]))
        assert set(autos) == {tuple(V), tuple(flip[i] for i in V)}
        labeled, orbits, totals = set(), set(), set()
        for D in candidates(labels,extra):
            assert len(D) == 171 and (0,0) not in D.values()
            assert {e for e,d in D.items() if d == (6,0)} == G
            labeled.add(tuple(D[e] for e in PAIRS))
            orbits.add(min(tuple(D[tuple(sorted((p[u],p[v])))] for u,v in PAIRS)
                           for p in autos))
            totals.add(tuple(map(sum,zip(*D.values()))))
        c, d = ((431,16),(391,16),(381,4))[k-1]
        assert totals == {(6*c,d),(6*c,-d)}
        assert (len(labeled),len(orbits)) == (4,2)
        all_totals.update(totals)
        print(f"G{k}: edges={len(G)}, automorphisms={len(autos)}, "
              f"labeled={len(labeled)}, orbits={len(orbits)}, 6*S={sorted(totals)}")
    assert len(all_totals) == 6
    print("12 labeled cases and 2052 exact pair checks passed.")


def verify_from_rhombi():
    """Recover the branches directly from the edges. No use of LABELS or EXTRA."""
    from fractions import Fraction as F
    from collections import Counter

    # An element is a + b*i*sqrt(3) + c*i*sqrt(11) + d*sqrt(33).
    def plus(p,q):
        return tuple(a+b for a,b in zip(p,q))

    def minus(p,q):
        return tuple(a-b for a,b in zip(p,q))

    def scale(p,z):
        return tuple(a*z for a in p)

    def bar(p):
        a,b,c,d = p
        return a,-b,-c,d

    def times(p,q):
        a,b,c,d = p
        e,f,g,h = q
        return (a*e-3*b*f-11*c*g+33*d*h, a*f+b*e+11*(c*h+d*g),
                a*g+c*e+3*(b*h+d*f), a*h+d*e-b*g-c*f)

    def sq(p):
        return times(p,bar(p))

    zero = (0,0,0,0)
    one = (1,0,0,0)
    w = scale((1,1,0,0),F(1,2))
    vertices = range(19)
    pairs = list(combinations(vertices,2))
    for index,code in enumerate(CODES):
        bits = 0
        for ch in code[1:]:
            bits = 64*bits + ord(ch)-63
        order = sorted(pairs,key=lambda p:p[::-1])
        E = {(i,j) for k,(i,j) in enumerate(order) if (bits >> (173-k)) & 1}
        N = [set() for _ in vertices]
        for i,j in E:
            N[i].add(j)
            N[j].add(i)
        assert max(len(N[i]&N[j]) for i,j in pairs) == 2
        Q = [(i,j,*sorted(N[i]&N[j])) for i,j in pairs
             if len(N[i]&N[j]) == 2 and i < min(N[i]&N[j])]
        assert len(Q) == 42
        assert sum(len(N[i]&N[j]) for i,j in E) == 3*20

        # The seed triangles share vertex 17. The first can be normalized
        # by any isometry, including reflection. Both signs of the second remain.
        a, = [v for v in N[17]&N[18] if len(N[v]) == 6]
        b, = [v for v in N[17]&N[15] if len(N[v]) == 6]
        assert 18 in N[17] and 17 in N[15] and len({17,18,a,b,15}) == 5
        totals = Counter()
        for u in [w,bar(w)]:
            # Each vertex is x_i + r*y_i for an unknown unit complex r.
            # Its tuple concatenates the two field elements x_i and y_i.
            p = {17:zero+zero,18:one+zero,a:w+zero,b:zero+one,15:zero+u}
            while len(p) < 19:
                old = len(p)
                for h,k,m,n in Q:
                    for i,j,l,d in ((h,k,m,n),(k,h,m,n),(m,n,h,k),(n,m,h,k)):
                        if i not in p and {j,l,d} <= p.keys():
                            p[i] = minus(plus(p[l],p[d]),p[j])
                assert len(p) > old
            assert all(plus(p[h],p[k]) == plus(p[m],p[n]) for h,k,m,n in Q)
            residual = []
            for i,j in E:
                v = minus(p[i],p[j])
                X,Y = v[:4],v[4:]
                if X != zero and Y != zero:
                    residual.append((i,j,X,Y))
                else:
                    assert plus(sq(X),sq(Y)) == one
            (i,j,X,Y), = residual
            assert sq(X) == sq(Y) == scale(one,3)
            # |X+rY| = 1 iff -rY/X is one of (5 +/- i sqrt(11))/6.
            for e in [1,-1]:
                r = scale(times(times(X,bar(Y)),(5,0,e,0)), F(-1,18))
                assert sq(r) == one
                P = {v:plus(p[v][:4],times(r,p[v][4:])) for v in vertices}
                D = {(s,t):sq(minus(P[s],P[t])) for s,t in pairs}
                assert len(set(P.values())) == 19
                assert {edge for edge in pairs if D[edge] == one} == E
                assert all(b0 == c0 == 0 for a0,b0,c0,d0 in D.values())
                totals[tuple(map(sum,zip(*D.values())))] += 1
        c,d = ((431,8),(391,8),(381,2))[index]
        assert totals == Counter({(c,0,0,F(d,3)):2, (c,0,0,F(-d,3)):2})
        print(f"G{index+1}: all 42 rhombi checked, residual edge {i}-{j}, sums agree.")


if __name__ == "__main__":
    main()
    verify_from_rhombi()
    print("PASS: C(19) = 6, using the AMP graph classification.")
