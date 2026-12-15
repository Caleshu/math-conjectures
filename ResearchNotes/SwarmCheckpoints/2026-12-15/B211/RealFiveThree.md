# Asymmetric real summands of sizes five and three

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let multisets X,W of five and three real numbers have symmetric
sum with multiplicities. Assume both lists are rational and
neither is symmetric. After separate translations, common scaling
and possible simultaneous reflection, the only possibilities are

    X                     W
    0,1,7,9,13            0,4,5
    0,1,3,4,7             0,4,5
    0,2,3,6,9             0,5,7

We also give the consequences for lifts to abelian groups below.

## Extreme comparisons

Scale the lists to integers and write them in order as

    X=(0,a,b,c,L),      W=(0,d,M),     e=L−c,  f=M−d.

We have d,f>0. In case one is zero, the polynomial for W is
1+2x^M or 2+x^M. It is coprime with its reciprocal in Q[x].
Symmetry of the product would make one of these factors divide
the polynomial for X, impossible by Gauss's lemma since it
takes value 3 at one and X takes value 5.

The center of the sum is (L+M)/2. Comparing the means gives

    6(a−e)+6b−3L+5(d−f)=0.                                   (1)

First suppose a<e, after reflecting if needed. Comparing second
extremes gives min(a,d)=min(e,f), so f=a<d. Remove the pairs
0,L+M and a,L+d. The next comparison gives min(b,d)=min(e,M),
hence e=min(b,d) as M>d.

### Subcase e=d≤b

Now c=L−d. Remove d,L+a as another pair, then two copies of M
and two of L, since c+d=L and a+d=M. The five remaining entries
are b,c,b+d,a+M,b+M. Their maximum cannot be c, since its partner
would be d+M>a+M. Therefore b+M has partner
L−b=min(b,a+M). Equation (1) gives 3(2b−L)=d−a>0, so L−b=a+M.
The remaining three b,c,b+d have offsets 0,2a,d from b.
Symmetry and d>a force d=4a. Equation (1) then gives b=7a
and the first displayed list.

### Subcase e=b<d

The four entries 0,b,c,L are symmetric, so remove their sums
with 0,M. Of the seven remaining entries a,L+d pair. The
remaining five are

    a+M, d, d+b, d+c, M.

The minimum d has partner L+a=d+max(c,2a). If the maximum in
this formula is 2a then L=M, impossible by (1) and d>a.
Hence d=a+b. Equation (1) gives L=2a+5b/3. The final three
entries a+M,d+b,M have offsets a,b−a,0. If b=a they are not
symmetric. Otherwise symmetry forces b=3a or b=3a/2, yielding
the other two displayed cases.

### Equal end gaps

If a=e, reflect so b<L/2, possible as X is asymmetric. Now d>f
by (1). Remove the symmetric sums of 0,a,c,L with 0,M. Comparing
the extremes of the remaining seven gives
min(b,d)=min(L−b,f), hence f=b. Remove b,L+d. Then the minimum
d among b+M,d,a+d,c+d,M has partner L+b=d+max(c,2b). As before
L=M is impossible by (1), so d=a+b. The final offsets from d
are 2b,a,b. Since a≤b and b>0, symmetry requires a=0,
contrary to d>b. This proves the list.

## Lifts

Suppose the entries also have coordinates in an abelian group G,
and the symmetry pairs the sums at opposite real levels with
group coordinates adding to a common constant. Translate the
group coordinates separately to be zero at the lowest entries.
Write the lists of group coordinates as (0,A,B,C,L) and (0,D,M)
in the same orders, now using capital L and M for the group
endpoints. The common sum is L+M. In each case the first nonzero
level gives M=A+D.

* For the first list the levels 4,6,7,9 give respectively
  C+D=L, A+B+M=L, 2B+D=L+M and 2C=L+M. Elimination gives D=4A,
  B=7A, C=9A, L=13A.
* For the second list the levels 3,5,6 give B+C=L, B+D=L and
  L=2A+M. Thus C=D and B=3A. Both entries at level 4 are
  identical in group value so their partners at level 8 are
  identical. This gives B+M=C+D, hence D=4A and L=7A.
* For the third list levels 3,5,7,8 give B+C=L, C+2D=L+M,
  A+M=L and 2(B+D)=L+M. Thus D=B+A, C=3A and 2B=3A.
  Taking t=B−A gives A=2t and B=3t, hence all group entries
  are the corresponding integer multiples of t.

No cancellation of a nonunit integer in G is used. In all
three cases the two group lists are the same multiples of
one common group element as the real lists.
