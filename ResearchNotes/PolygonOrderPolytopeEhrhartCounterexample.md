# The polygon order polytope need not be Ehrhart-nonnegative

**Result.** For a polygon with 13 vertices, the linear coefficient of the Ehrhart polynomial of the order polytope of its face lattice is **−298495711/35302608**. This answers [Lundström and Saud Maia Leite, *Order polytopes of crown posets*, Question 6.4](https://arxiv.org/html/2504.05123v3#S6) in the negative. See also the [published paper](https://doi.org/10.1016/j.ejc.2025.104304).

This is about the **whole face lattice**, including the minimum and maximum, not just the crown of vertices and edges. It neither addresses the separate face-vector log-concavity conjecture nor claims priority.

## Exact counting

Write the vertices of an n-gon cyclically as v₀,…,v_{n−1}, and let eᵢ join vᵢ and v_{i+1} (indices modulo n). The face lattice has a bottom element, these vertices and edges, and a top element. The only required inequalities among the middle elements are vᵢ ≤ eᵢ and v_{i+1} ≤ eᵢ. The Ehrhart count L(t) is the number of weakly order-preserving integer assignments in {0,…,t} to this lattice.

First omit bottom and top and use labels in {0,…,m}. When the endpoint vertices of eᵢ have labels a,b, that edge has m+1−max(a,b) possible labels. Put these entries in the (m+1)-by-(m+1) matrix A_m. Multiplying around the cycle and summing over the vertex labels gives the crown count C(m)=tr(A_mⁿ). For the full lattice, fix a bottom label b and a top label b+m. There are t−m+1 choices for b, and translating the middle labels down by b gives the crown count C(m). Therefore

```
L(t) = sum_{m=0}^t (t−m+1) tr(A_m^n).
```

For n=13 the Ehrhart polynomial has degree 28, the number of elements in the full lattice. Thus the 29 exact integer counts at t=0,…,28 determine it. Differentiating the Lagrange formula at zero gives weight −sum_{j=1}^{28} 1/j for L(0) and weight (−1)^{j−1} binom(28,j)/j for L(j), j≥1. In particular the calculation uses no floating-point arithmetic.

## Reproduction (Python 3, standard library)

```python
from fractions import Fraction
from math import comb

def multiply(A, B):
    return [[sum(a * b for a, b in zip(row, col))
             for col in zip(*B)] for row in A]

def crown(m, n):
    A = [[m + 1 - max(a, b) for b in range(m + 1)]
         for a in range(m + 1)]
    R = [[int(i == j) for j in range(m + 1)] for i in range(m + 1)]
    while n:
        if n % 2:
            R = multiply(R, A)
        n //= 2
        if n:
            A = multiply(A, A)
    return sum(R[i][i] for i in range(m + 1))

n = 13
D = 2 * n + 2
C = [crown(m, n) for m in range(D + 1)]
L = [sum((t - m + 1) * C[m] for m in range(t + 1))
     for t in range(D + 1)]
coefficient = sum(Fraction((-1)**(j - 1) * comb(D, j) * L[j] - L[0], j)
                  for j in range(1, D + 1))
assert L[:3] == [1, 271445, 1385949918]
assert L[28] == 3587915312358916716605780580224674
assert coefficient == Fraction(-298495711, 35302608)
print(coefficient)
```

*Verification:* exact computation with a counting proof. A second computation conditioned on edge labels instead of vertex labels and obtained the same coefficient using Newton forward differences. AI-assisted; not Lean-formalized or independently refereed.
