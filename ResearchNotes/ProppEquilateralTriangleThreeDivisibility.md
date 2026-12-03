# Powers of three in the equilateral-triangle matching counts

Let M_n count perfect matchings of Propp’s augmented equilateral triangle with n original vertices along the bottom row. Let q=3^r for r≥1 and Q=q/3. The exact equations for the boundary form S_n over F₃ are

    rank S_(q−1) = q−1,
    rank S_(q+1) = Q+1.

Consequently, v₃(M_(q−1))=(q−1)/2 exactly, and v₃(M_(q+1))≥(q+1)/2+Q. The known general lower bound 3^(n/2) is attained on all sizes q−1. The extra divisibility on q+1 grows linearly with q. For example, the all-size theorem makes the counts at sides 728 and 730 have valuation exactly 364 and at least 608, respectively. The computations at the end give separate exact finite data for the latter family. [Propp’s Figure 15](https://library.slmath.org/books/Book38/files/propp.pdf#page=32) · [Hwang, Sheikh and Hartke](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v16i1n10) · [Dunkelberg](https://arxiv.org/html/2609.38493v1#S3)

The 2009 paper established the general 3^(n/2) bound and an extra factor of three for n≡1 mod 3 in this bottom-row convention. Dunkelberg supplied a separate proof of the general bound and recorded finite examples of equality. The statements here give an infinite equality family and an unbounded excess family. The scoped literature check did not establish priority for these strengthenings.

## The form and its valuation

Use the integral boundary Pfaffian from the companion note. It gives M_n=3^(n/2)|Pf(S_n)| for even n. The entries of S_n form the coefficient matrix of

    (XV−YU) h_(n−2)(XU,YV,(X+Y)(U+V)),

where h_m is the complete homogeneous symmetric polynomial of degree m in three variables. The two sets of homogeneous variables have degree n−1. Setting X=s,Y=1,U=t,V=1 gives the same coefficient matrix in the monomial bases s^i and t^j, up to order. An invertible linear substitution in the homogeneous variables induces a congruence and preserves rank. Extending F₃ to a finite field of characteristic three also preserves rank.

If the rank modulo three is a and the dimension is n, at least n−a rows can be made divisible by three by integer row operations lifting modular elimination. Thus 3^(n−a) divides det S_n=Pf(S_n)². If a=n then the Pfaffian is a 3-adic unit. [Integral boundary Pfaffian](ProppEquilateralTriangleExactValuations.md)

## Side q−1 has full rank

Work over F_q. In the coordinates X=s, Y=1, U=t, V=1 the kernel polynomial is (s−t) h_(q−3)(st,1,(s+1)(t+1)). Evaluate it on each side at the q−1 points

    {0,1} ∪ (F_q minus {0,−1,1}).

This is an invertible change from either monomial basis because the polynomials have degree at most q−2. It suffices to show the evaluation matrix is invertible.

For distinct arguments A,B,C, h_(q−3)(A,B,C) is the second divided difference of f(z)=z^(q−1). This follows from the usual partial fractions of the generating series for h_m. If all three arguments are nonzero, then f(A)=f(B)=f(C)=1 and the divided difference vanishes. With two equal nonzero arguments A,A and a third distinct nonzero argument B, the value is f′(A)/(A−B)=−1/[A(A−B)]. This follows by taking the repeated-node limit in the polynomial identity.

For a generic row s in F_q minus {0,−1,1}, write A=st, B=1 and C=(s+1)(t+1). For t also generic all three are nonzero. Repeated arguments occur exactly at

    f_1(s)=1/s,  f_2(s)=−1−s,  f_3(s)=−s/(s+1).

The three are the transpositions in the group permuting {0,−1,∞} by Möbius transformations. This group has order six. It acts freely on the generic set. Indeed each of the three transpositions has only the fixed point 1 outside the excluded projective points, and the order-three elements have fixed point equation s²+s+1=(s−1)²=0. Thus each generic orbit contributes a six-by-six skew block with three even and three odd group elements. The only nonzero entries go between the two halves of an orbit.

The repeated-node formula gives the three weights at row s, in order f_1,f_2,f_3, as

    (s+1)/(s−1),   1/[s(s+1)(s−1)],   −s/(s−1).

For example, at t=1/s the repeated argument is 1 and the difference between it and C is −(s−1)²/s. The other two weights follow by substituting their t values. In an orbit order the even rows as s,f_2f_1(s),f_1f_2(s) and the odd columns as f_1(s),f_2(s),f_3(s). The coupling matrix, with a factor 1/(s−1) removed from each row, is

    [ s+1          1/[s(s+1)]    −s        ]
    [ s³/(s+1)     s+1           −1        ]
    [ −1          −s             (s+1)³/s ].

Its determinant in characteristic three is ((s+1)^6+s^6+1)/[s(s+1)], obtained by ordinary expansion. The numerator is −(s−1)^6 by Frobenius and s²+s+1=(s−1)². This is nonzero at all generic s. Each six-by-six orbit block is therefore invertible.

The row at s=1 is zero against every generic column. Here the three arguments t,1,−t−1 are distinct and nonzero. The entry at (s,t)=(0,1) is nonzero because the distinct arguments are 0,1,−1 and the divided difference of z^(q−1) at them is one in F₃. Expanding along the row and column at 1 removes both exceptional points, leaving the invertible generic blocks. At q=3 the generic set is empty and the exceptional skew pair is itself invertible. Therefore S_(q−1) is invertible modulo three.

## Side q+1 has rank Q+1

In F₃ set X=s+1,Y=s−1,U=t+1,V=t−1 by first making the corresponding invertible homogeneous changes and then setting their second coordinates to one. Write w=s+t and d=s−t. The three arguments become st, st+1+w and st+1−w, and the exterior wedge becomes d.

For abstract p,b and x in characteristic three, the partial fractions for h give

    h_(q−1)(x,x+p,x+b)
       = x (p^(q−1)−b^(q−1))/(p−b) + (p^q−b^q)/(p−b).

This is a polynomial identity after cancellation. It follows by expanding (x+p)^(q+1) and (x+b)^(q+1) in the second divided difference. The terms involving x^(q+1) and x^q cancel. Substituting x=st,p=1+w,b=1−w gives

    h_(q−1) = w^(q−1) + st (w^(q−1)−1)/(1−w²).

Multiplying by d and using w²−d²=st in F₃ yields

    d h_(q−1) = d + (d−d³)(w^(q−1)−1)/(1−w²).

Put g(s)=s³−s. Since w^q−w=Σ_(i=0)^(r−1)(w³−w)^(3^i), cancellation of w³−w gives the explicit polynomial form

    d h_(q−1)
      = (s−t) + (g(s)−g(t)) Σ_(i=0)^(r−1)(g(s)+g(t))^(3^i−1).

The coefficient matrix is supported on the span of 1,s,g(s),…,g(s)^Q, and the same span in t. These Q+2 polynomials are independent by their different degrees. The matrix is skew-symmetric and Q+2 is odd, so its rank is at most Q+1. Restrict the coefficient matrix to the Q+1 basis coordinates 1,g,…,g^Q. Its highest total degree in the two g variables is

    (g(s)−g(t))(g(s)+g(t))^(Q−1).

On that antidiagonal all coefficients are nonzero. Indeed binom(Q−1,j)≡(−1)^j in F₃ because (1+z)^Q=1+z^Q. The two endpoint coefficients are ±1 and each interior coefficient is a difference of consecutive opposite signs. The terms from smaller i have smaller total degree, so this submatrix is invertible after reversing one basis order. The rank is therefore Q+1, and the nullity is 2Q. This proves the extra 3^Q factor.

## Verification and remaining exact question

The independent boundary recurrence and modular row ranks were checked on both families for r=1 through 6, up to side 730. The modular Pfaffian pivot test evaluates through the same range. In all six finite cases at q+1 it gives v₃(M_(q+1))=q. This is exact for those checked boards and is a candidate formula for the entire plus family. The all-r result proved here is the lower bound. The modular test finds only pivot valuations zero, one and two. The first two groups each have (Q+1)/2 pivots and the third has (Q−1)/2. [Runnable checker](check-propp-equilateral-three-divisibility.cjs)

The finite-field checker also evaluates 324 orbit weights by the complete homogeneous recurrence over F₉, F₂₇ and F₈₁. It agrees with all the repeated-node formulas, the zero entries on the row at 1, and the exceptional entry at (0,1).

Run the checker from the repository root:

```sh
node ResearchNotes/check-propp-equilateral-three-divisibility.cjs
```
