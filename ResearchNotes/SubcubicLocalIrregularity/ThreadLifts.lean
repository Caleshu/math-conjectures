import Init

/-!
The thread relation and the three replacement rules.
Here n counts INTERNAL vertices, so the thread has n+1 edges.
The two displayed port degrees count edges at the exterior vertices.
-/
namespace ThreadLifts
abbrev C := Fin 3
inductive D where
  | one
  | two
  | three
  deriving DecidableEq, Repr
open D

/-- At a degree-two vertex the entering and leaving colors agree
    (both degrees two) or differ (both degrees one). -/
def Walk : Nat → C → D → C → D → Prop
  | 0, a, i, b, j => a = b ∧ i ≠ j
  | n+1, a, i, b, j =>
      (i ≠ two ∧ Walk n a two b j) ∨
      (i ≠ one ∧ ∃ c, c ≠ a ∧ Walk n c one b j)

def L (i j : D) := i != two && j != two
def H (i j : D) := i != one && j != one
def M (i j : D) := (i != two && j != one) || (j != two && i != one)

abbrev Test := Bool → D → D → Bool

/-- same says whether the prescribed end colors agree. -/
def table : Nat → Test
  | 0, same, i, j => same && i != j
  | 1, same, i, j => (same && L i j) || (!same && H i j)
  | 2, same, i, j => !same && M i j
  | 3, same, i, j => H i j || (!same && L i j)
  | k+4, _, i, j => if k % 2 == 0 then M i j else H i j || L i j

def advance (f : Test) : Test := fun same i j =>
  (i != two && f same two j) ||
  (i != one && (f false one j || (!same && f true one j)))

theorem recurrence (n : Nat) : advance (table n) = table (n+1) := by
  funext same i j
  match n with
  | 0 | 1 | 2 | 3 => cases same <;> cases i <;> cases j <;> decide
  | k+4 =>
    have hs : (k+1) % 2 = 0 ↔ k % 2 ≠ 0 := by omega
    change advance (table (k+4)) same i j = table ((k+1)+4) same i j
    simp only [advance, table, beq_iff_eq, hs]
    by_cases h : k % 2 = 0 <;> simp [h, Ne] <;> cases same <;> cases i <;> cases j <;> decide

theorem spare : ∀ a b : C, ∃ c : C, c ≠ a ∧ c ≠ b := by decide +kernel

theorem change_color (a b : C) (p : Bool → Prop) :
    (∃ c, c ≠ a ∧ p (c == b)) ↔ p false ∨ (a ≠ b ∧ p true) := by
  constructor
  · rintro ⟨c, ha, hp⟩
    by_cases h : c = b
    · exact Or.inr ⟨Ne.symm (h ▸ ha), by simpa [h] using hp⟩
    · exact Or.inl (by simpa [beq_eq_false_iff_ne.mpr h] using hp)
  · rintro (hf | ⟨hne,ht⟩)
    · obtain ⟨c,ha,hb⟩ := spare a b
      exact ⟨c,ha,by simpa [beq_eq_false_iff_ne.mpr hb] using hf⟩
    · exact ⟨b,Ne.symm hne,by simpa using ht⟩

theorem thread_table (n : Nat) (a : C) (i : D) (b : C) (j : D) :
    Walk n a i b j ↔ table n (a == b) i j = true := by
  induction n generalizing a i with
  | zero => simp [Walk, table]
  | succ n ih =>
    rw [← recurrence]
    simp only [Walk, ih]
    rw [change_color a b (fun eq => table n eq one j = true)]
    simp [advance]
#print axioms thread_table

/- Orient the 3-edge replacement path and rename its two different end
   colors as 0 and 1. Its remaining color is 2. -/
theorem oriented (a b : C) (i j : D) (h : Walk 2 a i b j) :
    a ≠ b ∧ ((i ≠ two ∧ j ≠ one) ∨ (j ≠ two ∧ i ≠ one)) := by
  rw [thread_table] at h
  simpa [table, M] using h

def d2 (a b : C) : D := if a = b then two else one

/-- Multiplicity of the first color in a list of three. -/
def d3 (a b c : C) : D :=
  if a = b then (if a = c then three else two)
  else (if a = c then two else one)

def leafOK (i j : D) : Bool :=
  (i != d3 0 1 0) && (j != d3 1 0 0) && (d3 0 0 1 != one)

def twoPortOK (i j : D) : Bool :=
  (i != d3 0 0 2) && (j != d3 1 0 2) &&
  (d3 0 0 2 != d3 0 1 2) &&
  (d3 2 0 0 != d2 2 2) && (d3 2 1 0 != d2 2 2)

/-- Outside colors at u,v,w are 0,1,c. The inner edges uv,vw,wu
    in that order have colors a,b,t. Check all six edges. -/
def threePortOK (i j k : D) (c a b t : C) : Bool :=
  (i != d3 0 a t) && (j != d3 1 a b) && (k != d3 c b t) &&
  (d3 a 0 t != d3 a 1 b) && (d3 b 1 a != d3 b c t) &&
  (d3 t c b != d3 t 0 a)

def liftOK (i j k : D) (c : C) : Bool :=
  if c != 2 || k == two then threePortOK i j k c 0 2 2
  else if j == two then threePortOK i j k c 1 1 0
  else threePortOK i j k c 0 1 2

theorem leaf_and_triangle (i j : D) :
    i ≠ two → j ≠ one → leafOK i j = true ∧ twoPortOK i j = true := by
  cases i <;> cases j <;> decide

theorem triangle_with_three_ports (i j k : D) :
    i ≠ two → j ≠ one → k ≠ one → ∀ c : C, liftOK i j k c = true := by
  cases i <;> cases j <;> cases k <;> decide +kernel

/-- Templates used for the two longer theta paths and for the two tails. -/
theorem theta_path (n : Nat) (h : 1 ≤ n) : Walk n 0 three 1 two := by
  rw [thread_table]
  match n with
  | 0 => contradiction
  | 1 | 2 | 3 => decide
  | k+4 => simp [table, M, H, L]

theorem even_tail (n : Nat) (h : n % 2 = 1) : Walk n 0 two 1 two := by
  rw [thread_table]
  match n with
  | 0 | 2 => simp at h
  | 1 | 3 => decide
  | k+4 =>
    have hk : k % 2 ≠ 0 := by omega
    simp [table, hk, H]

#print axioms oriented
#print axioms leaf_and_triangle
#print axioms triangle_with_three_ports
#print axioms theta_path
#print axioms even_tail
end ThreadLifts
