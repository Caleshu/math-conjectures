# Exact zero-run spectra for automatic sequences

## Claim

Let S be a base-b automatic subset of the nonnegative integers, where b ≥ 2. The positive numbers y − x − 1 for consecutive x < y in S form exactly the union of a finite set and finitely many families {A b^(L t) + B : t ≥ 0}, with rational A > 0 and B and a positive integer L. Each displayed term is realized. The finite set, A, B and a common L are computable from the automaton. A finite initial zero run can be included as an extra value.

In particular, for all positive k and r and every prime p, this describes all positive zero-run lengths of R_(k,r)(n) modulo p. There is no infinite final zero run.

## Proof for an automatic set

Use a most-significant-digit-first DFA that accepts arbitrary leading-zero padding. Such padding is obtained from the canonical language by adjoining arbitrary leading zeros and allowing all-zero inputs precisely when 0 belongs to S. Keep only reachable states. For a state q and a suffix length m let F_m be the set of states that admit any accepting suffix of exactly that length. F_0 is the accepting-state set, and F_(m+1) comprises all states with a transition into F_m. This iteration on the finite power set is eventually periodic. Choose N and P so that F_(m+P) = F_m for every m ≥ N.

For fixed q and m with q in F_m, the lexicographically least accepting suffix is computed by selecting the least digit that leads into F_(m−1), then repeating with one fewer digit. The greatest suffix uses the greatest possible digit. While the remaining length exceeds N, each step depends only on the state and the remaining length modulo P. For each starting state, residue and choice of least or greatest, the trajectory of these pairs enters a cycle, since the augmented state space is finite. Mathematically, the trajectory can be extended cyclically even for more than m−N steps, because F_m for m ≥ N can be read from residues alone and the greedy rule always leads to a feasible pair.

Choose L to be a common multiple of P and all those cycle lengths. For sufficiently large m in each fixed residue class modulo L for which the starting state is feasible, the selected word therefore has a fixed initial word, full copies of a fixed nonempty cycle word, and a fixed final word. Indeed, the number of greedy steps in the periodic portion is m−N, so its stopping position in the cycle is fixed modulo its length. This fixes both the partial cycle at the end and the state for selecting the last N digits. Writing this suffix as u v^t w, its numeric value is
val(u) b^(t|v|+|w|) + val(v) b^|w| (b^(t|v|)−1)/(b^|v|−1) + val(w).
Thus on the chosen residue class each extremal suffix has value A b^m+B for fixed rationals A and B.

Now take a reachable common-prefix state q and two first differing digits i<j. They give a consecutive pair at suffix length m exactly when the following conditions hold. The two successor states admit accepting suffixes of length m, no intervening digit has a successor that admits one, and the selected suffixes are greatest for i and least for j. Sufficiency follows from lexicographic order on equal-length digit strings. Necessity follows by padding any consecutive pair to the same length and using its common prefix before the first differing digit. For sufficiency at every admissible m, fix any actual prefix reaching q. Every number between the two resulting words admits padding to that same length, so no between-element is lost at a digit-length boundary.

For fixed q,i,j and a fixed large residue class of m modulo L, the feasibility conditions are constant. Whenever feasible, the run length is
(j−i)b^m + val(least suffix after j) − val(greatest suffix after i) − 1.
It has the form A b^m+B throughout that residue class. Because these are differences of distinct consecutive accepted values minus one, they are nonnegative. A negative leading coefficient is impossible on an infinite residue class. A zero leading coefficient contributes a singleton or 0, and a positive leading coefficient is eventually positive. Absorb short lengths and constant families into the finite set, discard 0, and start each positive family at its first included exponent. This proves exact equality and gives an extraction algorithm. There are O(log X) distinct positive run lengths at most X.

## Raney numbers at every prime

Let C_k(x) be the formal power series with constant term 1 satisfying C_k = 1 + x C_k^k. Lagrange inversion gives [x^n] C_k(x)^r = r/(kn+r) binomial(kn+r,n) = R_(k,r)(n). Modulo p this is algebraic over F_p(x), so Christol's theorem makes its coefficient sequence p-automatic. The positions of nonzero terms are recognized by the DFA obtained by marking all nonzero output states as accepting. An elementary alternative is the identity R_(k,r)(n) = binomial(kn+r−1,n) − (k−1)binomial(kn+r−1,n−1), with the second term zero for n = 0. For each binomial residue, Lucas's theorem gives a finite automaton reading from the least significant side. Its state retains the carry in forming kn+r−1, a borrow bit for n−1 if needed, and the accumulated residue mod p. With the end-of-word carry evaluated, reverse the recognized languages to read the most significant digit first. The Omega proof uses the same binomial identity.

To rule out an infinite tail of zeros, suppose C_k^r equals a polynomial P in F_p[x]. Then C_k is integral over F_p[x], and C_k^(-1)=1−x C_k^(k−1) is integral as well. Consequently P^(-1) is integral over F_p[x]. A monic equation for 1/P, multiplied by its highest power of P, shows that P divides 1. Thus P must be constant. Write r=p^a u with p not dividing u. The coefficient of x in C_k^u is u mod p, because C_k=1+x+O(x²). Frobenius gives a nonzero coefficient at x^(p^a) in C_k^r, a contradiction.

An elementary example at an excluded prime is k=r=p=2. In characteristic 2, C_2=1+x C_2(x²), so its support is exactly 2^m−1 for m ≥ 0. Squaring doubles those positions. The complete set of zero-run lengths is {2^(m+1)−1 : m ≥ 0}, starting 1, 3, 7, 15.

## Attribution

Eu, Huang and Kao's Conjecture 7.1 asked for finite-family containment of record lengths under p not dividing kr. The Omega Institute has already publicly formalized containment of all maximal lengths and unbounded support under that condition. Its blueprint explicitly leaves realization of the coefficient-family terms unasserted. The proof here gives a constructive exact representation by exponent progressions and applies to all primes. Related maximal-block structure appears in Bugeaud, Krieger and Shallit. Treat this as an independent derivation and a sharpening of the publicly stated Raney theorem. Priority for the general automatic-set characterization has not been established.

- Eu, Huang and Kao, Section 7. https://arxiv.org/html/2609.25742v1#S7
- The Omega Institute, Raney Zero-Run Coefficient Families. https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S1/Recurrence/Raney/ZeroRunFamilies.html
- Bugeaud, Krieger and Shallit, Morphic and Automatic Words. https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/149/2/82151/morphic-and-automatic-words-maximal-blocks-and-diophantine-approximation
- Christol, Kamae, Mendès France and Rauzy, original theorem. https://www.numdam.org/item/?id=BSMF_1980__108__401_0

## Exact tied or strict record lengths

The same type of exact finite union also describes record lengths. For a run between consecutive accepted positions x<y, define its length ℓ by y=x+ℓ+1. To express a tied record, require that every pair of consecutive accepted positions a<c with a<x has c−a−1≤ℓ. Use strict inequality for a strict record. These are first-order formulas using addition, order and the automatic predicate for S. Such formulas are recognized over padded base-b representations, since addition is recognized by a carry automaton and the formulas use Boolean operations and projection. Consequently the set R of all record lengths is itself base-b automatic. Any finite initial run can be included in the formula as a fixed extra position and value.

Intersect R with each exact family already found. Write that family as (a b^m+c)/d, for integers a,d>0 and c, with m in one arithmetic progression bounded below. The set of powers w=b^m for which dℓ=aw+c for some ℓ in R is automatic by the same closure properties. Negative c can be moved to the other side. In canonical base-b notation these powers are 1 followed by m zeroes, so a finite automaton reads their exponents by repeated application of one transition. Its accepted exponents are ultimately periodic. Intersect with the original progression and absorb all finite exceptions. This yields exact computable affine families for the tied and strict records as well.

## Closed formulas in an infinite family of excluded-prime cases

If \(k=Q=p^e\) for \(e\ge1\), Frobenius changes \(C_k=1+x C_k^k\) into \(C_k(x)=1+x C_k(x^Q)\) modulo \(p\). Iteration uniquely gives \(C_k(x)=\sum_{m\ge0}x^{(Q^m-1)/(Q-1)}\). For \(r=p^a\) with \(a\ge0\), Frobenius scales the indices by \(p^a\), so the exact positive zero-run spectrum of \(R_{Q,p^a}\bmod p\) is
\[
 \{p^a Q^m-1:m\ge0\}\setminus\{0\}.
\]
The positive gaps are strictly increasing and therefore are also precisely the strict record lengths. This is an infinite family, not just the \(k=r=p=2\) example. Independently verified 1,692 evaluations using the literal Raney binomial formula and integer arithmetic (four \(p,e\) choices, three \(a\), indices through 140), supplemental to the proof. More broadly \(r=p^a u\) always scales all nonzero support locations for \(R_{k,u}\bmod p\) by \(p^a\), taking a gap of length \(g\ge0\) to \(p^a(g+1)-1\).
