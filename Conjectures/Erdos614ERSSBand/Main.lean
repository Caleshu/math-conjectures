/-
Erdős 614 • Proof of ERSSConjecture614
Tanmay Patil with Codex. See README.md for the proof and prior work.
-/
import Conjectures.Erdos614.Main
import Conjectures.Erdos614ERSSBand.Counting

/-!
## Transfer to the original problem

Only the complement edge bound is new here. For the other inequality we
use the extremal graph and the edge count already proved in Erdos614.Main.
-/

open Finset
namespace Conjectures.Erdos614

namespace Band

theorem holes_eq {n : ℕ} (G : SimpleGraph (Fin n)) [DecidableRel G.Adj]
    (S : Finset (Fin n)) (v : Fin n) :
    holes G.edgeFinset S v = S.filter (Gᶜ.Adj v) := by
  ext w
  simp only [mem_holes, mem_filter, SimpleGraph.mem_edgeFinset, SimpleGraph.mem_edgeSet,
    SimpleGraph.compl_adj, ne_comm]

theorem good_edges {n k : ℕ} (G : SimpleGraph (Fin n)) [DecidableRel G.Adj]
    (hG : Erdos614.Good k G) : Good G.edgeFinset k := by
  intro S hS
  by_contra! h
  apply not_twoSet_compl_of_good G hG S hS
  intro v hv
  unfold degIn
  rw [← holes_eq]
  exact h v hv

theorem D_compl_eq {n : ℕ} (G : SimpleGraph (Fin n)) [DecidableRel G.Adj] :
    D Gᶜ univ = 2 * ec G.edgeFinset univ := by
  rw [← twice_ec]
  simp only [D, degIn, cut, holes_eq]

end Band

theorem le_of_good_band {n k : ℕ} (h₁ : k + 2 ≤ n) (h₂ : n ≤ 2 * k)
    (G : SimpleGraph (Fin n)) [DecidableRel G.Adj] (hG : Good k G) :
    (n - k - 1) * (n + k - 2) ≤ 2 * #G.edgeFinset := by
  have hc := Band.upper_complement (S := univ) (Band.good_edges G hG)
    (by simpa using h₁) (by simpa using h₂)
  rw [card_univ, Fintype.card_fin] at hc
  have hsum := two_mul_card_edges_add_D_compl G
  rw [Band.D_compl_eq] at hsum
  obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le h₁
  rw [show k + 2 + j - k - 1 = j + 1 by omega,
      show k + 2 + j + k - 2 = 2 * k + j by omega]
  rw [show k + 2 + j - 1 = k + 1 + j by omega] at hsum
  have hn : Band.tri (k + 1) + (k + 2 + j) - (k + 1) = Band.tri (k + 1) + j + 1 := by omega
  rw [hn] at hc
  nlinarith only [hc, hsum, Band.tri_twice (k+1)]

open scoped Classical in
/-- The exact minimum in the entire Erdős–Reid–Schelp–Staton range for j = 2. -/
theorem f_eq_band (n k : ℕ) (h₁ : k + 2 ≤ n) (h₂ : n ≤ 2 * k) :
    IsLeast (edgeCounts n k) ((n - k - 1) * (n + k - 2) / 2) := by
  constructor
  · refine ⟨G₀ n k, ?_, G₀_good h₁⟩
    rw [card_edgeFinset_inst (G₀ n k) _ (SimpleGraph.fintypeEdgeSet (G₀ n k))]
    have hlow := le_of_good_band h₁ h₂ (G₀ n k) (G₀_good h₁)
    have hup := G₀_edges (n := n) (k := k) h₁
    omega
  · rintro m ⟨G, rfl, hG⟩
    rw [card_edgeFinset_inst G _ (SimpleGraph.fintypeEdgeSet G)]
    have := le_of_good_band h₁ h₂ G hG
    omega

/-- The proposition stated in Conjectures.Erdos614.Main. -/
theorem erss614 : ERSSConjecture614 := f_eq_band

end Conjectures.Erdos614
