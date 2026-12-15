# Lifting the seven real patterns and excluding each

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use the lists of RealFiveFour.md. Suppose the individual terms
have group labels with the symmetry of their sum holding in
both the real and group coordinates at once. Write the labels
in the real order as (0,A,B,C,L) and (0,D,E,M), translating
separately to make both initial terms zero. The common sum of
group labels at reflected levels is L+M. We work at order
1059=3·353, so two is invertible and no division by three is
allowed.

In each case the group labels turn out to be the given integer
lists multiplied by a common group element. The calculations
below are included to check the possible torsion. At a level
of multiplicity greater than one we compare the multiset with
its opposite, or add all identities there without presuming a
particular pairing.

1. At levels 2,3,5,7,8,11 obtain
   L=A+C, M=B+E, D=A+B, M=A+2D, L=2B+D, L=A+E.
   Together these give 2B=3A. Use the common element B−A.

2. At 1,4,5,6,9,11 obtain
   M=A+E, L=B+C, D=A+B, M=A+2D, 2B+D+E=L+M
   and L=A+M. These yield B=4A and all terms as claimed.

3. At 1 and 5 obtain M=A+E and B+E=L+A. Summing at levels
   3,4,6 gives respectively

       B+C+2D=L+M,    B+2C+D=2L,    A+B+C+2D=2L.

   Hence L=A+M, B=3A, C=A+D and 3D+A=2E.
   The two partners of the entries B,D at level 3 must give
   the values M−D and L−C there. These are equal since
   C=A+D and L=A+M, so D=B. Now E=5A.

4. At levels 3,4,5,8,10 obtain M=A+E, L=B+C, M=2D,
   L=2A+D and L=B+E. Thus C=E. At level 7 both entries
   agree, giving B+M=2E at the opposite level. Elimination
   gives 5A=3D. Use the common element 2A−D, whose multiples
   by three and five are A and D respectively.

5. At levels 1,2,4,5 obtain M=A+E=B+D, L=2C and D=C+A.
   At 7 all terms equal M and thus L=A+M=B+E at 8.
   It follows that B=2A and C=4A.

6. At levels 1,3,4,5,6,9 obtain M=A+E, M=2D, L=A+C+D,
   C+2E=L+M, L=B+M, C+B+D=L+M. Thus D=3A and B=7A,
   which determines the rest.

7. At 3,5,7,8,11,12 obtain M=A+E, M=2D, L=C+E,
   L=B+A+D, 2B+E=L+M and 2C+D=L+M. These give B=2A+D,
   C=4A and 5A=3D, so use 2A−D as in case 4.

## The gap test

Suppose now the five-element set generates the group by differences
and packs with an injective image of the 211 arithmetic labels.
Thus the common element above generates. Use the cyclic gaps of
the 211 images in its coordinates. Their sum exceeds 5·211 by
only four. All positive differences in the five-element set
are forbidden as sums of consecutive gaps. In particular minimum
gap five is impossible by the progression argument of Period.md,
since then the images would pack with {0,1,2,3,4}.

* Cases 3 and 5 already forbid distances 1 through 4.
* Case 1 forbids 1,2,3,6,7,8,9,11. A gap four requires both
  neighbors at least ten. If l>0 such gaps occur, they require
  at least l+1 such neighbors, since 211 is odd and the gaps
  four are isolated. The excess is at least 5(l+1)−l>4.
* Cases 2 and 4 both forbid 1,3,4,7,8,11. A gap two requires
  neighbors of size at least ten, since gaps 2,5,6,9 next to it
  are impossible. The same argument gives excess at least
  5(l+1)−3l>4.
* Case 6 forbids 1,2,4,6,7,8,9,12,13. A gap three requires
  neighbors of size at least eleven. The same argument applies.

For case 7 the forbidden distances are 1,3,7,8,9,11,12,16,19.
Separate the large gaps of at least ten from the others 2,4,5,6.
There must be a large gap. In fact in a run of small gaps the
five cannot touch any different small gap. Without twos, the
remaining small gaps would have to alternate four and six and
6,4,6 is impossible. With a two, its small neighbors can only
be two or four. The triples 2,2,4 and its reversal, 2,4,2,
and 2,4,6 and its reversal are all forbidden. Four consecutive
twos are impossible. So the runs containing a two are among

    2     2,2     2,2,2     2,4     4,2     4,2,4.

Partition into small runs, possibly empty, each with the large
gap following it. A run of only fives or an empty run costs at
least five excess. A nonempty run without twos or fives has
shortage at most one, so its unit costs at least four. A run
with a two requires a following gap at least thirteen. Indeed
ten would give 2+10 or 2+4+10 at the end, and eleven and twelve
are forbidden. After three twos even 13,14,15,17 are excluded
by sums 19,16,19,19 respectively, so the gap must be at least
eighteen. Therefore every unit with a two has excess at least
two, using shortage at most six except for the three twos with
shortage nine. At most two units fit in excess four. Since there
are 211 gaps some small run would then have length greater than
three and would consist of fives, already too costly. This
finishes all seven cases.
