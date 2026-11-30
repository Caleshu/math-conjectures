# Wu’s A000225 prime-pair criterion through m=1599

Set L=m+1 and define N(L,j,k)=2^L−2^j−2^k−1 for 0≤j<k<L. The formal question asks when every candidate fails to be prime.

## The original Lean statement resolves the boundary ambiguity

MathResearchLab currently records that the sandbox could not access the declaration. The merged Left to Solve statement is available at the pinned commit. Its AllComposite predicate reads “not prime.” Thus at m=1 the only candidate is zero, and the formal equivalence is true there. On the standard literal definition of composite, the unqualified OEIS wording has a boundary error at m=1. This distinction is explicitly explained in the source Lean comments. The characterization theorem in the statements file has a placeholder proof. The Fermat-divisor direction for powers of two is separately proved by @ehsanmok in the Left to Solve proof file. [Pinned statement and definition](https://github.com/lefttosolve2/open-math-agents/blob/4cb0811e6d29982e2f1f7b1d24947ea2468caf2e/statements/oeis-a000225.lean) · [Credit for the previously proved direction](https://github.com/lefttosolve2/open-math-agents/blob/c5236b1f8b2ca4d9f662ec6f79d37383ce78812c/proofs/oeis-a000225.R1.H2.lean) · [Original OEIS comment](https://oeis.org/A000225)

## An exact finite verification of the converse

The checker supplies a prime witness for every m≤1599 for which m+1 is not a power of two, and also for the exceptional m=3. That covers 1,590 indices. It replaces the probable-prime status in the existing Lab scan through m=1010 and adds 588 certified witnesses beyond that range. The witnesses can use different j,k pairs from the Lab’s minimum-gap search, so this table makes no minimum-gap claim.

The positive cases m=0 and m=1 are immediate. For L=2^a with a≥3, let t be the valuation v₂(k−j). The Fermat number F_t=2^(2^t)+1 divides 2^L−1 and divides 2^j+2^k. It is a proper divisor of N because F_t≤2^(L/2)+1<2^(L−2)−1≤N. This proves the full formal equivalence over the bounded range.

## Certificate proof

Most witness primes are of the form N+1=2^j K with K odd, j≥2 and N<(2^j−1)². To certify one, choose an integer u≥2, set D=u²−1 coprime to N, and use a formal symbol w with w²=D. The element α=u+w is a unit with inverse u−w. Compute the trace V_r=α^r+α^(−r) modulo N via V₀=2, V₁=2u and the doubling identities V_(2r)=V_r²−2, V_(2r+1)=V_r V_(r+1)−2u. The certificate checks V_(K2^(j−2))=0. This implies α^((N+1)/2)=−1.

For any prime divisor q of N, the algebra at q is a quadratic field or a split product, because D is a unit. The norm-one group has order q+1 in the field case and q−1 in the split case. In either case the displayed equality forces the order of α to have 2-adic valuation j. Thus q≥2^j−1, which rules out a prime factor at most √N. This is an exact Lucas–Lehmer–Riesel style criterion. The ten small exceptions to the specialized certificate search use ordinary trial division. The checker replays the entire table, and five sample rows were also checked by binary exponentiation of α in the quadratic algebra. [Certificate checker](check-wu-a000225-prime-witnesses.cjs) · [Mertens’s account of the Riesel test](https://www.mi.uni-koeln.de/~mmertens/thabit2.pdf)

## Exact restriction on the surviving gaps

For g=k−j, put h=gcd(L,g). Then gcd(2^L−1,2^g+1) equals 2^h+1 if L/h is even and 1 if L/h is odd. To verify it, write s=2^h and use the coprime exponents a=L/h and b=g/h. If a is odd, the two congruences for s^(ab) give 1 and −1, so the odd common divisor is 1. If a is even, b is odd and a Bézout combination for a,b has an odd coefficient on b. The common divisor then divides s+1, which also divides both inputs. For L≥6 a nontrivial common divisor is smaller than any candidate. Thus only g divisible by 2^v₂(L) can give prime candidates in this range. If L=2^s u with u odd, this leaves L(u−1)/2 pairs before checking parity and any other divisors. In particular L=3·2^s leaves only two gaps, 2^s and 2^(s+1).
