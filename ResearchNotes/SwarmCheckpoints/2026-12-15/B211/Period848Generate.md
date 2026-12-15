# Equal pairs at period 848 must generate

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

By Period848Double.md the only remaining possible four-point set
is U={0,d,b,d+b} with d in D of order at least four and b having
nonzero P projection. Again a packing by the injective additive
label image A is considered. Then K=⟨d,b⟩ must equal G.

Suppose otherwise. As in Period848Subgroup.md write K=H × P,
with index two or four in G. For a full K-coset, translate its
part A' of A into K. The set F=A'∪(A'+d) tiles K with {0,b}.
Thus F is a union of P rows. Indeed at any mixed frequency with
nontrivial P character the sum of {0,b} does not vanish, since
the P component has odd prime order and the other component has
two-power order.

In a fixed column of F and on each d-cycle the covering by pairs
from A' is unique unless the entire cycle is full. This follows
by starting after any empty position and pairing off each run.
Consequently either A' itself is a union of P rows, or at least
one whole d-cycle occurs in each column of F. The latter requires
|H|/2≥ord d≥4, hence |H|=8 and ord d=4. In that case each column
of F consists precisely of the same whole d-cycle, and the full
class of A is in one coset of R=⟨d⟩ × P.

If all full classes consist of P rows then Period848Subgroup.md
already excludes the packing. In the remaining case the index
is two and the two parts of U modulo R are translates of the
same pair {0,d}, because b generates H/⟨d⟩ after projection.
The additive moves of Period848Subgroup.md apply verbatim. They
use only that the full class is in one R-coset, that each
R-coset of K contains a translate of the same Q, and that this
R has size 212 and Q size two. This gives a forbidden two-point
packing at order 424, proving the assertion.
