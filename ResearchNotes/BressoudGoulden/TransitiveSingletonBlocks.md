# One singleton and two transitive blocks of doubled letters

**Theorem.** Let $A,B$ be internally transitive tournaments of arbitrary finite sizes $a,b$. Orient the edges between the two blocks and a vertex $x$ as $x\to A\to B\to x$. In words with one $x$ and two copies of every ordinary letter, the tournamented major-index polynomial is unimodal for every $a,b$. This is a full result for this family only. The [unrestricted major-index conjecture](https://github.com/1337isnot1337/solved-conjectures/issues/1263) stays open.

## Exact block recurrence

Write $[n]_q=1+q+\cdots+q^{n-1}$ for $n\ge1$, $r=a+b$, and denote the polynomial by $F_{a,b}$, with $F_{0,0}=1$. Let $P_r$ be the polynomial on the transitive tournament of $r$ doubled letters without the singleton. For the empty tournament $P_0=1$, and $P_r=[2r-1]_q[r]_{q^2}P_{r-1}$.

[Theorem 3.2 of Bressoud–Goulden](https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf#page=15), in its [last-letter recurrence](RecurrenceAndSupport.md), gives
$$
F_{a,b}=[2r]_q\big(q^{2b}[a]_{q^2}F_{a-1,b}+q[b]_{q^2}F_{a,b-1}\big)+q^{2a}P_r.
$$
An absent block has no deletion term. If the last label belongs to $A$, it beats both copies of each letter of $B$, no copy of $x$, and both copies of between $0$ and $a-1$ letters of $A$. The remaining block is still transitive and the $a$ possible shifts sum to $q^{2b}[a]_{q^2}$. A last label of $B$ beats $x$ and from $0$ to $b-1$ letters of $B$, so its shifts sum to $q[b]_{q^2}$. In either case the Gaussian for the last repeated letter is $[2r]_q$. If the last label is $x$, it beats all $2a$ copies from $A$ and the Gaussian is 1; deletion of $x$ leaves a transitive tournament. The same recurrence without $x$ gives the stated formula for $P_r$.

## Closing the finite range

For $r\ge50$ the [one-singleton cutoff theorem](OneSingletonCutoff.md) applies without restrictions on orientation. The [exact checker](check-transitive-singleton-blocks.cjs) evaluates this recurrence with integer coefficients for each $1\le a+b\le49$. All 1,274 pairs, including 1,176 with both blocks nonempty, have no decrease followed by an increase. This proves the remaining range. In this finite test the coefficient at degree $r^2$ is a mode in every case, but the infinite conclusion here is only unimodality. The checker verifies the total mass $(2r+1)!/2^r$ in every case and independently compares each coefficient against the individual-letter subset recurrence for $r\le8$.

Run `node ResearchNotes/BressoudGoulden/check-transitive-singleton-blocks.cjs`. This is an exact computational certificate combined with the existing cutoff, not a Lean formalization or priority claim.
