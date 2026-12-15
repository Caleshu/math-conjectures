# Period seven and the number of different steps

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

In the setting of StepWords.md, a separable group index modulo 53
must have at least five different values in its step sequence at 2.
In fact no fourteen consecutive steps can lie in a set of size four.
Also the least period is at least eight.

## Period seven

Use ShortCycles.md with n=7. The code pc7.cpp uses the same field and
equations, with two optimizations. Include reflected cyclic starts in
the normalization since reflected words must satisfy the same equations
with the same underlying masks. Also at a nonsingular root of exponent
one require the recovered Q_6 value to be a sum of two of the 53
designated roots, allowing repeats. This is necessary because that
mask has two entries. Forward elimination and back substitution replace
Gauss–Jordan elimination, so no division by zero is used. Singular
systems are kept unless an independent necessary test fails.

Of 30448414 normalized words the output has zero retained singular
cases and three recovered lists. None even passes the mask nesting and
zero-label test of pcAr.cpp. Thus period seven is excluded.

## A four-element alphabet in an arbitrary window

Consider any four-element subset of F53. By choosing a pair to send to
0,1, it is affinely equivalent to one of the 113 sets {0,1,d,e} in
pcfour.log, choosing the least (d,e) lexicographically with 2≤d<e.
A smaller set can be padded. The transformation to such a set writes
the original steps, after a rescaling, as a+v_j for an unknown a.
No period assumption beyond StepWords.md is used.

For j=0,...,7 take Q_j to consist of B_j shifted by c+ja, with c
chosen to make the sum of all entries over all masks zero, as in
ShortCycles.md. The b_j are the eight sizes from StepWords.md.
Each seven-letter word and its reversal give an equation
    Σ_j X^r_j Q_j = −X^(−Σ b_j r_j)
at each nontrivial 53rd root, where r_j is the sum of its first j
normalized letters. The common offset and the masks are the same
for the reversed equations.

The finite test pcfour.cpp begins with all length-ten words on a
chosen alphabet. Each must also obey the following simple symmetries.
If two six-letter states agree, their starting positions differ by at
least eight unless equal. Anywhere both copies are visible, the word
must repeat with that difference by the uniqueness of the adjacent
steps in StepWords.md. If two agree in reverse order then reflection
about their common midpoint must hold throughout the visible overlap.
Here uniqueness applies to both orientations, because their scalar
equations agree. The test includes a state equal to its own reverse.

The program sets up the equations on every consecutive seven-letter
window in both orders. At the first root an inconsistent system fails
and a singular consistent system is retained. In the full rank case
require Q_7 to be a monomial and Q_6 to be a sum of two monomials.
The pair of exponents of the latter, allowing a repeated exponent, is
unique by the checked table of 1431 distinct sums. Check the same
values at every other root having rank eight and reject inconsistency
at any root. A later deficiency in rank can only weaken the test.
If all ranks are eight, invert the Fourier transforms with the given
sizes. Counts must be at most four. Undo some c,a shift such that
all B_j contain zero and they are nested. As in the short-cycle test
the field is large enough that inversion identifies each count exactly.
For elimination, entries before a later pivot are not consulted again.
A skipped pivot gives deficient rank. Only a full set of eight pivots
is used for back substitution.

Extend each surviving word by one letter, requiring the suffix of the
previous length to have survived too. Repeat all tests on the extended
word. Each deletion is therefore necessary even if the rest of the
bi-infinite sequence uses other symbols. The 113 alphabets all have
zero survivors by length fourteen. This checks a total of 136945425
words, counting all extension stages.

## Reproduction

With assertions enabled, use
    clang++ -O3 -std=c++17 pc7.cpp -o pc7
    clang++ -O3 -std=c++17 pcAr.cpp -o pcAr
    clang++ -O3 -std=c++17 pcfour.cpp -o pcfour
    ./pc7 7 49 > pc7.log
    ./pcAr 27 <pc7.log >pcAr7.log
    ./pcfour 16 100 > pcfour.log
The commands use CPU caps in seconds. Require DONE throughout. In
pcfour.log require SETS 113 with each last line for the corresponding
alphabet reporting zero survivors by length fourteen.

This argument excludes sparse alphabets. It does not show that a
separable index must use at most four different steps, or that a
general coloring has any such index.
