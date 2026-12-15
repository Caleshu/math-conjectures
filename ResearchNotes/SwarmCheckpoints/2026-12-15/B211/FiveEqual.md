# When the two projected graphs coincide

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use FiveSymmetry.md with U0=V0, and write
δ_i=v_i−u_i in D, S_i=δ_i+δ_(−i). Put s_i=u_i+u_(−i)
as before. Let the F53 components of U in phase order be
0,a,b,−b,−a. At fixed r the comparison in the actual group is

    {u_(i+r)−u_i+δ_(i+r)} = {u_(i+r)−u_i−δ_i}.                 (1)

The projected differences at r=1,2 in order i=0 through 4 are

    a, b−a, −2b, b−a, a
    b, −a−b, −a−b, b, 2a.

A singleton from i to −i gives S_i=0. A bucket consisting of
one pair of reflected edges i to j and −j to −i gives
S_i+S_j=0 by summing. Once all S_i vanish we may translate V
by −δ_0, adjusting A as well, since 2δ_0=0 preserves (1).
Then δ_0=0, δ_(−i)=−δ_i. For any such reflected pair isolated
in its bucket, or remaining after cancellations, we have

    s_i=s_j   or   δ_i=−δ_j.                                   (2)

Indeed matching (1) without exchange gives the second option,
and exchanging the two terms gives
u_j−u_i=u_(−i)−u_(−j), the first option.

## Without a progression

If neither b=2a nor a=−2b, at least one of the displayed rows
has three distinct projected differences. The only other
coincidences require a=3b in the first row and b=−3a in the
second, which cannot both hold since a,b are not both zero.
In a three-difference row the singleton and the two reflected
pairs force S_0=S_1=S_2=0. Indeed the two pairs connect all
three classes 0,±1,±2. Across both rows we can use (2) on
every pair of classes. The connection from 0 to each other
class is always an isolated pair, and the three-difference
row supplies the remaining connection.

## A progression

By multiplying phase indices by a unit we may assume b=2a
with a≠0. The first row has a singleton from 2 to −2 and
the second an isolated pair between ±1 and ±2. Thus S_2=0
and S_1=0. Summing (1) now gives S_0=0. Normalize as above.
The singleton edge from −1 to 1 in the second row cancels
against itself even though its projection belongs to a triple,
so (2) holds between 0 and ±2 as well as between ±1 and ±2.

In the first row's quadruple the pairs are between 0 and ±1
and between ±1 and ±2. When s_1=s_2 the latter pair matches
by exchange, so (2) is then available between 0 and ±1 too.
If s_1≠s_2 and s_0≠s_2 then δ_2=0 and hence δ_1=0 from
the second row. If s_1≠s_2 and s_0=s_2, the second row
only gives δ_1=δ_2, so we check the quadruple separately.

Write e=δ_1=δ_2, m=u_1−u_0 and n=u_2−u_1.
Let d=s_1−s_0≠0. The other two steps are n+d and m−d.
Equation (1) on these four terms becomes

    {m+e,n+e,n+d−e,m−d} = {m,n−e,n+d+e,m−d+e}.               (3)

The sum condition has already been used. Here is a direct
consequence when e≠0. In addition to the actual group D,
all these comparisons may be made under any character η of D,
after subtracting a common H step. Write E=η(e), D0=η(d)
and Z=η(n−m). Subtracting the two character sums in (3)
gives

    (E−1)(1−1/D0) + Z (E−1/E)(1−D0) = 0.

Choose η with E,D0 both different from one. Such a character
exists because the union of two proper subgroups never covers
the dual group. By taking absolute values and canceling nonzero
factors we obtain |1+1/E|=1, impossible for a nontrivial
fourth root of unity. Hence e=0.

## Conclusion

Whenever (2) is available for all three pairs of classes,
if s_i are not constant then δ_1=δ_2=0. Each class with
s_i≠s_0 has δ_i=0 by its pair with zero, and a remaining
class uses its pair with that class. The extra cases of the
progression argument give this same conclusion. Thus either
U is centrally symmetric or V is a translate of U. The latter
case is excluded by Matrix.md and SpectralComplete.md.
