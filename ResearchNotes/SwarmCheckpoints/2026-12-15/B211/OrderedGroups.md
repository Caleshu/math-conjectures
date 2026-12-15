# Ordered products in all groups of order 212

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

A group G of order 212, arbitrary elements g_p indexed by the primes
through 211, and any fixed ordering of those primes cannot give a
proper coloring by

    C(x) = ∏_p g_p^(x_p)

in the chosen order. This also excludes relabeling these values.
No commutativity of the g_p is assumed. The argument uses the
order-212 additive check of SixAxes.md and the small order-106
check smooth106 in period.py.

## A necessary period test at index four

In the more general setting of a proper coloring with additive index
A:L→J of order four and 53 colors in each group, there is one row of
T of size 52 and the other three rows have size 53. On any full row
S, any residual symbol has indicator f satisfying

    Σ_(s in S) f(x+s)=1

for all x. Here name the 53 colors in each group with the same set
of symbol names. By taking the 53rd power of the translation sum
modulo 53, as in Cylinders.md, all 53 values f(x+53s) are equal.
The index values there are equal too. Thus 53(s−t) is a period of
the coloring for every s,t in the same full row.

Let D be any set of axes on each of which the coloring has a finite
period relatively prime to 53. Among labels supported on D, each
full row contains at most one label. Otherwise a nonzero difference
s−t of such labels in that row has a multiple which is a period
with multiplier relatively prime to 53. Together with 53(s−t) this
makes s−t a period, impossible for a pair of labels in T.

## The group

There is a unique Sylow 53-subgroup P, since its number divides
four and is 1 modulo 53. Write G=P ⋊ J with J a Sylow 2-subgroup
of order four. Both factors are abelian. If the conjugation action
on P is trivial, the direct additive check applies. Otherwise the
action has image of order two or four. In either case an element
whose J-coordinate acts nontrivially has order dividing four.
Indeed its fourth power has trivial J-coordinate and P-coordinate
given in additive notation by multiplication by 1+a+a²+a³=0,
where a≠1 is the scalar of the action on P.

Call a prime active when its element acts nontrivially on P.
Each active prime axis has period four. The primes 2 and 3 are
inactive since 2^4 and 3^4 are labels distinct from 1. If all four primes through 7
are inactive, their elements lie in P times the kernel of the action,
abelian of order 53 or 106. The 68 labels on these four axes give
an additive injection there, excluded by size or smooth106.

We can therefore choose an active p among 5,7. Its J-coordinate
has order four since otherwise g_p²=1, contrary to the presence
of p². Thus J=C4. For each of the four small primes having even
J-coordinate, the element must be inactive by the same square test.
Name the coordinate of p as 1, choosing p=5 if both are active.
The projection of the ordered product to J is an additive index A
as above. Every prime with odd index is active, so all such axes
belong to D in the period test. At least 105 labels must have odd
index, since each of the two even rows contains at most 53 labels.

### If 5 is active

The four labels 1,5,25,125 occupy all four rows. Any other odd-index
prime q≤42 gives q and 5q in two distinct rows. One would be full
with two labels supported on D. Thus every other odd-index prime
is at least 43. At most 35 labels have odd 5-adic valuation,
by 42−8+1=35. At most 56 have a prime factor at least 43. Indeed
43 and 47 have four multiples each, 53,59,61,67 have three each,
eight primes from 71 to 103 have two each and twenty larger primes
have one each. Thus the total number of odd-index labels is at most
91, impossible.

### If 7 is active and 5 inactive

Now 1,7,49 occupy rows 0,1,2. Suppose an odd-index prime q besides
7 is at most 30. If it has index one, q and 7q repeat two of these
rows, impossible. If it has index three, 7q repeats row zero, which
must then be deficient. The two odd rows are full and already contain
7 and q, so there is no further odd-index prime. The only possible
odd-index labels are then among the multiples of 7 or q. There are
at most 30+19 of them since q≥11.

Thus all other odd-index primes are at least 31. Just 26 labels have
odd 7-adic valuation. The primes 31,37,41 account for at most 6+5+5
labels and the primes at least 43 account for at most 56. This gives
at most 98 odd-index labels, again impossible.

This proves the assertion. The same argument works in the last two
cases for any additive index C4 with A(2),A(3) even, at least one of
A(5),A(7) odd, and periods prime to 53 on all odd-index axes. In the
7 case we used that an inactive 5 has even index, which holds since
the action is nontrivial. No conclusion about arbitrary nonperiodic
colorings is implied.
