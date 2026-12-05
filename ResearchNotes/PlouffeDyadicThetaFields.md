# Fields and prime splitting of the theta ratios at powers of two

Let r_k = θ₃(2^k i)/θ₃(i) for k≥1, and use j=q^(-1)+744+⋯ with q=e^(2πiτ). The squared multiplier generates the same field as a singular modulus one doubling later:

Q(r_k²) = Q(λ(2^k i)) = Q(j(2^(k+1)i)).

For even k, this is also Q(r_k), with dihedral normal closure of order 2^(k+1). For odd k, Q(r_k) is its compositum with the real cyclotomic quartic E=Q(ζ₁₆+ζ₁₆⁻¹). For odd k≥3 the normal closure then has degree 2^(k+2). As a consequence, there is no prime at which the entire primitive minimal polynomial of r_k has irreducible reduction of the same degree for odd k≥3. The residue-degree formulas below cover every odd prime of the fields. [Companion degree proof](PlouffeDyadicThetaDegrees.md) · [Standard modular identities](https://dlmf.nist.gov/23.19) · [Cox, Theorem 11.1 and Lemma 9.3](https://www.math.utoronto.ca/~ila/Cox-Primes_of_the_form_x2%2Bny2.pdf)

## Squared multiplier and singular modulus generate the same field

Use A_k, B_k and K_j from the degree proof, so A_k=2^k r_k², K_(k−1)=Q(A_k), and [K_(k−1):Q]=2^k. Put x_k=B_k/A_k. The duplication recurrences give λ(2^k i)=1−x_k² and x_k²=4x_(k−1)/(1+x_(k−1))². Thus x_k² and lambda belong to K_(k−1). From the valuations of A_k and B_k, v₂(x_k²)=4−3/2^k. The denominator of this valuation in lowest terms is 2^k. The absolute degree of a field containing x_k² is at least its ramification index at 2, which is divisible by that denominator. Hence x_k², and therefore lambda, generate K_(k−1).

Substitute λ(2^(k+1)i)=((1−x_k)/(1+x_k))² into j=256(1−λ+λ²)³/[λ²(1−λ)²]. The result is

j(2^(k+1)i) = 16(1+14x_k²+x_k⁴)³/[x_k²(1−x_k²)^4].

The bracketed factors are 2-adic units, so v₂(j)=3/2^k. The same denominator argument makes j a generator of K_(k−1).

The First Main Theorem of complex multiplication identifies L_k=Q(i,j(2^(k+1)i)) as the ring class field of Z+2^(k+1)Z[i]. Its group over Q(i) is represented by units of Z[i] modulo 2^(k+1), quotienting by rational units modulo 2^(k+1) and by Gaussian units, since Q(i) has class number one. Each class has a unique representative 1+ti with t even modulo 2^(k+1). This follows by using a Gaussian unit to make the real part odd, and then dividing by that real part. The addition law on t is (t+s)/(1−ts). Doubling a nonzero t replaces it by 2t/(1−t²), increasing its 2-adic valuation by one until it vanishes modulo 2^(k+1). Therefore 1+2i generates a cyclic group of order 2^k. Complex conjugation acts by inversion, making Gal(L_k/Q) dihedral of order 2^(k+1). The fixed field of complex conjugation is Q(j(2^(k+1)i)). For k≥2 this real subfield has normal closure L_k, because a reflection subgroup has trivial core when the rotation order is at least four.

The ring class tower and its connection with the complete splitting of primes represented by sums of two squares are classical; see [Cohn, 1993, §1](https://www.ams.org/journals/mcom/1993-61-203/S0025-5718-1993-1195433-7/S0025-5718-1993-1195433-7.pdf#page=2). The application here identifies the theta multipliers as generators and determines their residue degrees.

## The odd multiplier adds a fixed cyclotomic field

The square-class identity from duplication shows that A_k has the square class of A₁ in K_(k−1) for odd k. Also r₁=√((1+1/√2)/2)=cos(π/8), so Q(r₁)=E. It follows that Q(r_k)=K_(k−1)E. The intersection E∩L_k is exactly Q(√2): it contains √2, and any abelian quotient of the dihedral group has exponent at most two, so the cyclic quartic E cannot be contained in L_k. The odd normal closure for k≥3 is consequently L_kE; its group is the subgroup of Gal(L_k/Q)×Gal(E/Q) consisting of pairs which agree on √2. The normal closure at k=1 is E itself.

## Residue degrees and irreducibility certificates

For k≥2, the embeddings of Q(r_k²) are the 2^k rotation indices in the dihedral action. All odd primes are unramified: the ring class field is unramified outside the conductor over Q(i), and the quadratic base and the cyclotomic factor are also unramified at odd primes.

- If an odd prime ℓ splits in Q(i), write ℓ=a²+b² with a odd and b even. Its Frobenius rotation is represented up to inversion by slope b/a. The rotation order is t=2^max(0,k+1−v₂(b)), by the same doubling law. The field Q(r_k²) has 2^k/t primes above ℓ, all with residue degree t.
- If ℓ is inert in Q(i), its Frobenius is a reflection. On rotation indices it has form x↦u−x. Complex conjugation fixes √2 and the rotations act on √2 by the parity character. The parity character on rotations is nontrivial because the rotation subgroup fixes exactly Q(i), whereas √2 is already in the real field Q(r_k²) and is not in Q(i). Thus u is even precisely when (2/ℓ)=+1, namely ℓ≡7 mod 8. There are then two fixed indices, and other indices come in transpositions. For ℓ≡3 mod 8 there are only transpositions.
- For odd k≥3, each base cycle of length t lifts to 2t/lcm(t,s) cycles of length lcm(t,s), where s is the order of ℓ modulo 16 up to sign. This follows by pairing each base embedding with the two embeddings of E that agree on √2. At k=1, the residue degree is s directly.

These are field residue degrees. They give factor degrees of the primitive polynomial wherever its reduction is squarefree, since all odd primes are units for the leading coefficient and Frobenius permutes the distinct reduced roots. In the odd case k≥3, the largest base cycle length is 2^k and s divides 4, so no odd prime has a cycle of length 2^(k+1). At 2 the primitive polynomial reduces to 1. Indeed, after multiplication by the positive leading coefficient 2^[d_k(2k+1)/4], the coefficient of X^j has valuation at least j(2k+1)/4, so each nonconstant coefficient is even. Hence no single-prime irreducibility certificate exists in this odd range. For even k≥2, irreducible reductions can happen only when ℓ≡5 mod 8, since these are exactly the split primes with v₂(b)=1. The earlier finite-field proof shows that every such prime does give an irreducible reduction.

## Exact replay and an explicit example

At k=3 set V=4r₃ and let u=2B₀, v=2B₁ and w=2B₂. The exact relations are u²=2, v²=8u, w²=4(2+u)v and V²=2+u+v+w. An 8×8 multiplication matrix for 2+u+v+w gives its characteristic polynomial by Newton identities. Substituting X² gives the minimal polynomial of V, since the degree proof already gives degree 16. The result is

X¹⁶ − 16X¹⁴ + 104X¹² − 992X¹⁰ + 1688X⁸ − 13504X⁶ − 42592X⁴ − 84608X² + 16.

The checker compared 368 squarefree reductions against the splitting formula for the ratios at 2i, 4i, 8i and 16i and all odd primes ≤499. Eight reductions were nonsquarefree. Their exclusion matters because field ramification and repeated reductions of a particular generator's polynomial are different. The primary class field inputs are standard and priority for this application to the theta multipliers is unverified. [Checker](check-plouffe-dyadic-theta-splitting.cjs). Run `node ResearchNotes/check-plouffe-dyadic-theta-splitting.cjs`. · [Plouffe’s 16i row](https://plouffe.fr/articles/polynomials%20for%20%20theta_3.pdf#page=9)

See the [discriminant formulas](PlouffeDyadicThetaDiscriminants.md) and [explicit local integral bases](PlouffeDyadicThetaUniformizers.md).
