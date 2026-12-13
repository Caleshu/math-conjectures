import Std

/- Private checks of the arithmetic in two restricted results for Erdős #64.
   No graph existence result or unrestricted proof is claimed here.
   Uses only the standard Lean 4 distribution. -/

namespace Erdos64Draft

theorem bracket (n : Nat) (h : 1 ≤ n) :
    ∃ e : Nat, n ≤ 2 ^ e ∧ 2 ^ e < 2 * n := by
  induction n with
  | zero => omega
  | succ n ih =>
    by_cases h0 : n = 0
    · subst n
      exact ⟨0, by decide, by decide⟩
    obtain ⟨e, lo, hi⟩ := ih (by omega)
    by_cases h1 : n + 1 ≤ 2 ^ e
    · exact ⟨e, h1, by omega⟩
    refine ⟨e + 1, ?_⟩
    rw [Nat.pow_succ]
    omega

theorem powers_mod_seven (e : Nat) :
    2 ^ e % 7 = 1 ∨ 2 ^ e % 7 = 2 ∨ 2 ^ e % 7 = 4 := by
  induction e with
  | zero => decide
  | succ e ih => rw [Nat.pow_succ]; omega

def Realized (k b : Nat) : Prop :=
  ∃ e i j : Nat, 2 ≤ e ∧ i ≤ k - b ∧ j ≤ b ∧
    2 * k + b + 3 * i + j = 2 ^ e

theorem interval (k b e : Nat) (hb : 2 ≤ b) (hk : b ≤ k)
    (he : 2 ≤ e) (lo : 2 * k + b ≤ 2 ^ e) (hi : 2 ^ e ≤ 5 * k - b) :
    Realized k b := by
  let n := 2 ^ e - (2 * k + b)
  by_cases h : n ≤ 3 * (k - b)
  · exact ⟨e, n / 3, n % 3, by omega⟩
  · exact ⟨e, k - b, n - 3 * (k - b), by omega⟩

theorem long_closure (k b : Nat) (hk : 7 ≤ k) (hb : b ≤ k)
    (hl : k ≤ 3 * b + 3) (hu : 3 * b ≤ k + 4) : Realized k b := by
  obtain ⟨e, lo, hi⟩ := bracket (2 * k + b) (by omega)
  have he : 2 ≤ e := by
    by_cases h : e = 0
    · subst e; simp at lo; omega
    by_cases h' : e = 1
    · subst e; simp at lo; omega
    omega
  apply interval k b e (by omega) hb he lo
  cases e with
  | zero => omega
  | succ t =>
    rw [Nat.pow_succ] at hi ⊢
    have hr := powers_mod_seven t
    by_cases hh : 2 ^ t * 2 ≤ 5 * k - b
    · exact hh
    have hgap : k + 3 ≤ 3 * b := by omega
    have hcases : 3 * b = k + 3 ∨ 3 * b = k + 4 := by omega
    rcases hcases with h | h
    · have hp : 2 ^ t = 7 * (b - 1) := by omega
      rw [hp] at hr
      omega
    · have hp : 2 ^ t = 7 * (b - 2) + 5 := by omega
      rw [hp] at hr
      omega

theorem double_edge (b : Nat) (h : b ≤ 2) : Realized 2 b := by
  by_cases h0 : b = 0
  · exact ⟨2, 0, 0, by simp [h0]⟩
  by_cases h1 : b = 1
  · exact ⟨3, 1, 0, by simp [h1]⟩
  have h2 : b = 2 := by omega
  exact ⟨3, 0, 2, by simp [h2]⟩

theorem four_cycle (b : Nat) (h : b ≤ 4) : Realized 4 b := by
  by_cases h0 : b = 0
  · exact ⟨3, 0, 0, by simp [h0]⟩
  by_cases h1 : b = 1
  · exact ⟨4, 2, 1, by simp [h1]⟩
  have ht : 2 ^ 4 = (16 : Nat) := by decide
  exact interval 4 b 4 (by omega) h (by decide) (by omega) (by omega)

theorem allowed_closure (k b : Nat) (hk : 2 ≤ k) (hb : b ≤ k)
    (hl : k ≤ 3 * b + 3) (hu : 3 * b ≤ k + 4)
    (h3 : k ≠ 3) (h5 : k ≠ 5) : Realized k b := by
  by_cases h : k = 2
  · subst k; exact double_edge b hb
  by_cases h : k = 4
  · subst k; exact four_cycle b hb
  by_cases h : k = 6
  · subst k
    by_cases h1 : b = 1
    · exact ⟨4, 1, 0, by simp [h1]⟩
    have ht : 2 ^ 4 = (16 : Nat) := by decide
    exact interval 6 b 4 (by omega) hb (by decide) (by omega) (by omega)
  exact long_closure k b (by omega) hb hl hu

theorem forced_four_cycle (i j : Nat) (hne : i ≠ j)
    (hi : i = 3 ∨ i = 5) (hj : j = 3 ∨ j = 5) :
    (i - j) + (j - i) + 2 = 4 := by omega

theorem local_detour (m a : Nat) (h : 2 * a + 2 ≤ m) :
    ((m - a) - a) = ((m - (a + 1)) - (a + 1)) + 2 := by omega

theorem even_pair (a b c : Nat) (h : (a + b + c) % 2 = 0) :
    a % 2 = 0 ∨ b % 2 = 0 ∨ c % 2 = 0 := by omega

theorem finish (U target a b left right : Nat) (ht : target % 2 = 0)
    (ha : target / 2 ≤ a + 3 * U ∧ a + U ≤ target / 2)
    (hb : target / 2 ≤ b + 3 * U ∧ b + U ≤ target / 2)
    (hh : left + right ≤ U) (h : (a + b + left + right) % 2 = 0) :
    ∃ j, j ≤ 4 * U ∧ a + b + left + right + 2 * j = target := by
  exact ⟨(target - (a + b + left + right)) / 2, by omega⟩

#print axioms allowed_closure
#print axioms four_cycle
#print axioms finish

end Erdos64Draft
