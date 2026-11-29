# Affine extremizers on side-five modular queens boards

The maximum packing size in dimension 2m is 5^m by the published pentagon bound. Call a maximum packing affine when it is a translate of an m-dimensional subspace C of F₅^(2m). This note gives a family of affine extremizers that cannot have the previously exhibited triangular form under any coordinate pairing, and counts the affine extremizers in dimensions four and six.

## An odd-cycle construction

Take any function f from {1,…,m} to itself and the graph code C_f defined by y_i=2x_i+x_{f(i)} over F₅. Then C_f is nonattacking if and only if every directed cycle of f has odd length.

A linear code is nonattacking exactly when its intersection with {0,±1}^(2m) is zero. Indeed an attacking vector is a nonzero multiple of a vector in that signed cube, and a linear code is closed under multiplication by units. A nonzero candidate signed codeword has x with entries in {0,±1}. When x_i=0 the output y_i is automatically allowed. When x_i≠0, the output is allowed exactly when x_{f(i)}=−x_i, as direct evaluation of 2x_i+x_{f(i)} shows. Thus the support must be forward invariant and its signs must alternate. Following f from any nonzero coordinate meets a directed cycle, which must be even. Conversely, on an even cycle put alternating signs and set every other coordinate to zero. This gives a nonzero signed codeword.

For every m≥3, choose a three-cycle and point every other index into it. There are no fixed points or two-cycles. The x forms have singleton supports and the y forms have distinct two-element supports. The latter are distinct since a repeated two-element support would be a two-cycle. Hence all 2m coordinate forms are pairwise nonproportional, after any reparametrization or signed coordinate permutation. A triangular linear packing of the previously published kind has a proportional first pair. An affine graph of a triangular rule of that kind also has a proportional pair of linear coordinate forms after removing its offsets. These odd-cycle examples therefore give genuinely different affine extremizers in every even dimension at least six. An exact independent check covered all 3,413 functions on sets of size at most five.

## Dimension four

Every extremal plane has a proportional pair. To prove this, suppose all four coordinate forms have distinct projective directions. Choose two as parameters x₁,x₂. The other forms have both coefficients nonzero and are not proportional. Test the four parameter vectors (1,0), (0,1), (1,1), (1,−1). In every test at least one form must take a value of cyclic absolute value 2, or there is a signed codeword.

A form whose coefficient magnitudes are (1,1) covers neither axis test and exactly one diagonal test. Magnitudes (2,2) cover both axes and neither diagonal. A mixed form covers exactly one axis and one diagonal. The two forms must cover both diagonals, so neither is of type (2,2). To cover both axes as well, both must be mixed and cover opposite axes. Normalize the first form to (2,1) by sign changes. The other one must have magnitudes (1,2) and cover the opposite diagonal, so up to an overall sign it is (1,−2), which is three times (2,1) in F₅. This is a contradiction.

A zero coordinate form is impossible by uniformity of signed marginals of maximum packings. The same uniformity forbids proportionality ratio ±1, so any proportional pair has ratio ±2. In the kernel of that pair, nonattack forces the other two coordinate forms to be nonzero with ratio ±2. Parameterize by the lower-indexed coordinate of each pair. Every extremal plane now has the form y₁=±2x₁, y₂=±2x₂+b x₁ after grouping two pairs, where b∈F₅. Conversely these relations are sufficient by the first-differing-pair argument.

There are six choices for the first pair, two signs for each pair and five values of b. With b=0 each plane is counted twice, once in each ordering of its pairs. With b≠0 there is only one proportional pair. This gives 6·2·2·5−12=108 linear extremizers, and 108·25=2,700 affine extremizers on the fixed board.

## Dimension six

The exact calculation enumerates rank-three subspaces by their unique reduced row echelon bases. In each such basis, pivot coordinates of a vector are its coefficients, so the signed-cube check only needs 26 nonzero coefficient vectors in {0,±1}³. Among 2,558,556 subspaces, exactly 79,800 are nonattacking. Exactly 7,680 of them have pairwise nonproportional coordinate forms. There are 9,975,000 affine maximum subsets in total, including 960,000 with pairwise nonproportional forms.

Under coordinate permutations and independent coordinate sign changes, the linear extremizers form eight orbits of sizes 120, 2,880, 5,760, 5,760, 7,680, 11,520, 23,040 and 23,040. The orbit of size 7,680 consists exactly of the pairwise nonproportional cases, so they are all equivalent to the three-cycle example. The orbit computation applies adjacent coordinate swaps and one coordinate sign change, reducing back to canonical form after each move. A separate count through systematic matrices with fixed pivot columns, weighted by inverse number of information sets, agrees on both counts. The runnable checker gives all eight orbit representatives and verifies the main totals.

These counts cover affine maximum subsets. General nonlinear classifications remain open here. Priority for these claims is unverified.

- [Side-five packing and marginal criterion](ModularQueensSideFiveEven.md)
- [Original modular queens packing question](https://arxiv.org/html/2611.14754#S4)
- [Standalone enumeration checker](check-modular-queens-side-five-affine.cjs)

In dimension six, the criterion of having pairwise nonproportional forms is also exactly the criterion for failing all triangular coordinate presentations. If a proportional pair exists, choose it as the first pair. Its parameter-zero kernel projects injectively onto the four other coordinates and is a maximum four-dimensional packing. The preceding classification gives a triangular presentation on that kernel. In the original three-dimensional code, these relations lift with extra multiples of the first parameter, which are permitted preceding-coordinate offsets. Thus the 7,680 linear and 960,000 affine cases counted above are exactly the nontriangular affine cases in dimension six.

Run `node check-modular-queens-side-five-affine.cjs` from this folder to reproduce the counts and orbits.
