# Exactly sixteen positive fourth powers

Benfield and Lippard's [Conjecture 4.5](https://arxiv.org/html/2404.08193v2#S4) predicts finite exception lists for exactly sixteen and seventeen positive fourth powers. **The finiteness part follows from a published preprint theorem; the claim about the complete lists is not settled by this note.** In their notation, the exact eventual threshold is $G(1,4)=16$. This is a corollary of the literature, with no assertion of priority.

## Residue padding

Use Xuanzhe Wang and Lilu Zhao, [On Waring's problem for fourth powers, Theorem 1.1](https://arxiv.org/html/2611.32904v1#S1): all sufficiently large integers in residues 1 through 11 modulo 16 are sums of exactly eleven fourth powers of positive integers. Fix a threshold $N_0$ valid in all eleven residues.

For any $11\le s\le16$ and any residue $1\le r\le s$ (viewed modulo 16), choose $t=\max(0,r-11)$. Given $n\equiv r\pmod{16}$, subtract $t$ copies of $1^4$ and $s-11-t$ copies of $2^4=16$. The shifted integer lies in residues 1 through 11, and its shift is at most 80. For $n>N_0+80$ it has an eleven-term representation, to which we restore the padding. At $s=16$ this covers *every* residue, taking $r=16$ for residue zero. Adding a fixed number of ones proves cofiniteness for each larger $s$.

For $s\le14$, every integer $15\pmod{16}$ is impossible, since each fourth power is 0 or 1 modulo 16. For $s=15$, 31 is impossible: the residue requires all fifteen bases to be odd, and with any odd base at least three the sum exceeds 31. Each $31\cdot16^a$ is also impossible. Whenever the sum of at most fifteen fourth powers is divisible by 16, all bases are even, so one can divide by 16 repeatedly. This proves $G(1,4)\ge16$.

More generally, for each $11\le s\le15$ and any positive integer $n=16^a u$ with $16\nmid u$, an exact $s$-term positive representation exists for $n$ if and only if it exists for $u$. If $u\equiv r\pmod{16}$ with $r>s$, this is impossible. If $1\le r\le s$, all sufficiently large such $u$ are representable by the padding argument, leaving only finitely many primitive exceptions in each such residue. This gives the full structure of the infinite exceptional sets in these lengths, without specifying the finite set of primitive exceptions.

## Exact bounded check for the predicted lists

Write $n=s+m$. The minimum number of nonzero increments needed to express $m$ with coins $a^4-1$ ($a\ge2$) gives representability at length $s$, by filling any unused places with $1^4$. The all-length offset monoid is exactly $\langle15,80,624\rangle$. To see this, $4^4-1=255=17\cdot15$, $6^4-1=1295=80+81\cdot15$, and $7^4-1=2400=160\cdot15$. Also $80b+624c$ for $0\le b\le2$, $0\le c\le4$ represents each residue modulo 15 once, with maximum 2656. These are the least representatives: any coefficient of 80 can be reduced modulo 3 and any coefficient of 624 modulo 5 by absorbing the excess into 15. Hence the largest stable gap is 2641, and all generators with base at least 8 are redundant.

Exact checks by a shortest-length recurrence and independent bitset propagation give:

| Exact length | Additional gaps with offset $1\le m\le10^6$ | Largest in this range |
|---|---:|---:|
| 16 | 1,676 | 40,801 |
| 17 | 760 | 31,441 |

The table excludes the stable gaps and gives offsets, not the original integers. It **does not** establish that there are no further gaps between one million and the eventual threshold. Run [the exact checker](check-fourth-powers.cjs) with Node.js. Older related sources: [Vaughan, *A new iterative method in Waring's problem*, Theorem 1.2](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6426-11511_2006_Article_BF02392834.pdf) states an at-most version for twelve fourth powers; [Zenkin](https://www.sciencedirect.com/science/article/pii/0898122189900837) determines the distinct stabilization threshold $g(1,4)=21$.
