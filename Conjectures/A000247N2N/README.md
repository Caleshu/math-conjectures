# A000247: Unit-primitive matrix identity

<!-- Curated status correction. Future MathResearchLab exports belong in MathResearchLab.md. -->

**Status:** Verified identity (reference). The matrix entry is exactly 2ⁿ−n−2 for every n≥3, by counting length-n walks.

[Proof notes, sources and verification.](../../ResearchNotes/OEISResolvedClaims.md)

## Statement

Original wording (verbatim from the source):

```latex
(Conjecture) Let a(2)=0. For n > 2, let N = 2*n + 1. For each n, define the n X n tridiagonal unit-primitive matrix (see [Jeffery]) A{N,1}=[0,1,0,...,0; 1,0,1,0,...,0; 0,1,0,1,0,...,0; ...; 0,...,0,1,0,1; 0,...,0,1,1] associated with N. Define the n-dimensional column vectors VN = [v1,v2,...,vn]^T = [A{N,1}]^n*[1,1,...,1]^T, where [.]^T denotes matrix transpose and [1,...,1] is the n-dimensional unit vector. Let (vk)N denote the k-th element of VN, k in {1,...,n}. Then a(n) = (v(n-2))_N.

Lean (formal-conjectures):
theorem main : a 2 = 0 ∧
    ∀ (n : ℕ) (hn : 2 < n),
      ((unitPrimitiveMatrix n ^ n) *ᵥ (fun _ : Fin n => 1))
        ⟨n - 3, by omega⟩ = a n
```

Normalized:

(Conjecture) Let a(2)=0. For n > 2, let N = 2*n + 1. For each n, define the n X n tridiagonal unit-primitive matrix (see [Jeffery]) A{N,1}=[0,1,0,...,0; 1,0,1,0,...,0; 0,1,0,1,0,...,0; ...; 0,...,0,1,0,1; 0,...,0,1,1] associated with N. Define the n-dimensional column vectors VN = [v1,v2,...,vn]^T = [A{N,1}]^n*[1,1,...,1]^T, where [.]^T denotes matrix transpose and [1,...,1] is the n-dimensional unit vector. Let (vk)N denote the k-th element of VN, k in {1,...,n}. Then a(n) = (v(n-2))_N.

## Historical novelty pre-check

Verdict: **trivial_or_ill_posed**. The matrix entry counts valid length-n walks from vertex n−2, with a right step at n acting as a loop. Of the 2^n step strings, four first hit 0 after n−2 left steps, leaving two arbitrary steps. The only other strings that hit 0 do so at step n, with their sole right step in one of the first n−2 positions. This leaves exactly 2^n−4−(n−2) = 2^n−n−2 valid walks. The verdict follows from this count. The empty search alone gives no evidence of openness.

