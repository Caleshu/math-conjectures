/-
  A local coloring criterion for iterated Lehmer stabilization.
  Tested with Lean 4.19.0. No dependency on Mathlib.
  Positions are 1,...,n. Only a finite prefix of a word is relevant.
-/
import Std
namespace Lehmer
open scoped Classical
noncomputable section
set_option autoImplicit false

/-! Finite counts on [1,n]. -/

def count (P : Nat → Prop) : Nat → Nat
  | 0 => 0
  | n+1 => count P n + if P (n+1) then 1 else 0

theorem count_le {P : Nat → Prop} (n : Nat) : count P n ≤ n := by
  induction n with
  | zero => simp [count]
  | succ n ih => rw [count]; split <;> omega

theorem count_bound {P : Nat → Prop} {m n : Nat} (l : m ≤ n) :
    count P m ≤ count P n := by
  induction l with
  | refl => exact Nat.le_refl _
  | step l ih => rw [count]; split <;> omega

theorem count_inc {P Q : Nat → Prop} {n : Nat}
    (f : ∀ a, 0 < a → a ≤ n → P a → Q a) :
    count P n ≤ count Q n := by
  induction n with
  | zero => simp [count]
  | succ n ih =>
    have h := ih (fun a ha he => f a ha (by omega))
    have t := f (n+1) (by omega) (by omega)
    rw [count, count]
    by_cases z : P (n+1)
    · rw [if_pos z,if_pos (t z)]; omega
    · rw [if_neg z]; split <;> omega

theorem count_same {P Q : Nat → Prop} {n : Nat}
    (f : ∀ a, 0 < a → a ≤ n → (P a ↔ Q a)) :
    count P n = count Q n := by
  exact Nat.le_antisymm (count_inc (fun a u v => (f a u v).mp))
    (count_inc (fun a u v => (f a u v).mpr))

theorem count_strict {P Q : Nat → Prop} {m n k : Nat}
    (mk : m < k) (kn : k ≤ n) (hit : Q k)
    (f : ∀ a, 0 < a → a ≤ m → P a → Q a) :
    count P m < count Q n := by
  have h : count P m ≤ count Q m := count_inc f
  cases k with
  | zero => omega
  | succ k =>
    have h₁ : count Q m ≤ count Q k := count_bound (by omega)
    have h₂ : count Q (k+1) ≤ count Q n := count_bound kn
    rw [count, if_pos hit] at h₂
    omega

theorem count_all {P : Nat → Prop} {n : Nat}
    (f : ∀ a, 0 < a → a ≤ n → P a) :
    count P n = n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [count, ih (fun a u v => f a u (by omega)), if_pos (f (n+1) (by omega) (by omega))]

theorem count_trim {P : Nat → Prop} {m n : Nat} (le : m ≤ n)
    (f : ∀ a, 0 < a → a ≤ n → P a → a ≤ m) :
    count P n = count P m := by
  induction n with
  | zero => have : m = 0 := by omega
            rw [this]
  | succ n ih =>
    by_cases eq : m = n+1
    · rw [eq]
    have no : ¬ P (n+1) := fun t => by
      have := f (n+1) (by omega) (by omega) t
      omega
    rw [count, if_neg no, Nat.add_zero]
    exact ih (by omega) (fun a h l => f a h (by omega))

theorem count_neg (P : Nat → Prop) (n : Nat) :
    count (fun j => ¬ P j) n + count P n = n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [count, count]
    by_cases z : P (n+1) <;> simp only [z, not_true, not_false_eq_true, ↓reduceIte] <;> omega

theorem least {P : Nat → Prop} (existsP : ∃ n, P n) :
    ∃ n, P n ∧ ∀ k, k < n → ¬ P k := by
  obtain ⟨n,p⟩ := existsP
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases h : ∃ k, k < n ∧ P k
    · obtain ⟨k,l,g⟩ := h
      exact ih k l g
    exact ⟨n,p, fun k l g => h ⟨k,l,g⟩⟩

/-! Last earlier smaller position. -/

def lastHit (P : Nat → Prop) : Nat → Nat
  | 0 => 0
  | n+1 => if P (n+1) then n+1 else lastHit P n

theorem last_bound (P : Nat → Prop) (n : Nat) : lastHit P n ≤ n := by
  induction n with
  | zero => exact Nat.le_refl _
  | succ n ih => rw [lastHit]; split <;> omega

theorem last_ok {P : Nat → Prop} {n : Nat} (pos : 0 < lastHit P n) :
    P (lastHit P n) := by
  induction n with
  | zero => simp [lastHit] at pos
  | succ n ih =>
    by_cases t : P (n+1)
    · rw [lastHit, if_pos t]; exact t
    · rw [lastHit, if_neg t] at pos ⊢
      exact ih pos

theorem last_max {P : Nat → Prop} {a n : Nat}
    (pos : 0 < a) (le : a ≤ n) (hit : P a) : a ≤ lastHit P n := by
  induction n with
  | zero => omega
  | succ n ih =>
    rw [lastHit]
    split
    · exact le
    · rename_i h
      have ne : a ≠ n+1 := fun e => h (e ▸ hit)
      exact ih (by omega)

abbrev Word := Nat → Nat
abbrev Coloring := Nat → Nat → Nat

def parent (x : Word) (i : Nat) := lastHit (fun h => x h < x i) (i-1)
def step (x : Word) (i : Nat) := count (fun h => x h < x i) (i-1)
def orbit (x : Word) : Nat → Word
  | 0 => x
  | t+1 => step (orbit x t)

def inversion (x : Word) := ∀ i, x i ≤ i-1

theorem p_bound (x : Word) (i : Nat) : parent x i ≤ i-1 := last_bound _ _

theorem p_ok {x : Word} {i : Nat} (l : 0 < parent x i) : x (parent x i) < x i :=
  last_ok (P := fun h => x h < x i) l

theorem p_max {x : Word} {i a : Nat} (h : 0 < a) (l : a < i) (v : x a < x i) :
    a ≤ parent x i :=
  last_max (P := fun h => x h < x i) h (by omega) v

theorem parent_count (x : Word) (i : Nat) :
    step x i = count (fun h => x h < x i) (parent x i) :=
  count_trim (p_bound x i) (fun a ha le hit => p_max ha (by omega) hit)

theorem strict_step {x : Word} {i h : Nat} (pos : 0 < h)
    (before : h < i) (v : x h < x i) : step x h < step x i := by
  unfold step
  apply count_strict (k:=h) (by omega) (by omega) v
  intro a _ _ sm
  exact Nat.lt_trans sm v

theorem invariant (x : Word) (i : Nat) : parent (step x) i = parent x i := by
  have b := p_bound x i
  have b' := p_bound (step x) i
  apply Nat.le_antisymm
  · apply Classical.byContradiction
    intro wrong
    let h := parent (step x) i
    have g : parent x i < h := Nat.lt_of_not_ge wrong
    have pos : 0 < parent (step x) i := by omega
    have pair : step x h < step x i := p_ok pos
    have rev : x i ≤ x h := by
      apply Classical.byContradiction
      intro neg
      have hlt : h < i := by unfold h; omega
      exact wrong (p_max (x:=x) pos hlt (Nat.lt_of_not_ge neg))
    have cmp : count (fun a => x a < x i) (parent x i) ≤
               count (fun a => x a < x h) (parent x i) :=
      count_inc (fun _ _ _ sm => Nat.lt_of_lt_of_le sm rev)
    have ge : step x i ≤ step x h := by
      rw [parent_count x i]
      exact Nat.le_trans cmp (count_bound (by omega))
    exact Nat.not_lt_of_ge ge pair
  · by_cases l : 0 < parent x i
    · have e : parent x i < i := by omega
      exact p_max l e (strict_step l e (p_ok l))
    · omega

theorem invariant_iter (x : Word) (t i : Nat) :
    parent (orbit x t) i = parent x i := by
  induction t with
  | zero => rfl
  | succ t ih => rw [orbit, invariant, ih]

theorem entered (x : Word) (t : Nat) (pos : 0 < t) :
    inversion (orbit x t) := by
  intro i
  cases t with
  | zero => omega
  | succ t => exact count_le (P:=fun h => orbit x t h < orbit x t i) (i-1)

theorem bounded (x : Word) (i : Nat) : step x i ≤ parent x i := by
  rw [parent_count]
  exact count_le _

theorem progresses {x : Word} (inv : inversion x) (i : Nat) :
    x i ≤ step x i ∧ (x i < parent x i → x i < step x i) := by
  let P := fun a => x a < x i
  have all : count P (x i) = x i := by
    apply count_all
    intro a p l
    unfold P
    have := inv a
    omega
  constructor
  · have le : count P (x i) ≤ step x i := count_bound (inv i)
    exact all ▸ le
  · intro h
    have t : count P (x i) < step x i :=
      count_strict h (p_bound x i) (p_ok (by omega)) (fun _ _ _ u => u)
    rw [all] at t
    exact t

theorem orbit_bounds (x : Word) (t i : Nat) (hp : 0 < t) :
    orbit x t i ≤ parent x i ∧
    (orbit x t i < parent x i → orbit x t i < orbit x (t+1) i) := by
  obtain ⟨l,h⟩ := progresses (entered x t hp) i
  have b := bounded (orbit x t) i
  rw [invariant_iter] at b h
  exact ⟨Nat.le_trans l b,h⟩

theorem eventually (x : Word) (t i : Nat) :
    t ≤ orbit x (t+1) i ∨ orbit x (t+1) i = parent x i := by
  induction t with
  | zero => exact Or.inl (Nat.zero_le _)
  | succ t ih =>
    obtain ⟨le,lt⟩ := orbit_bounds x (t+1) i (by omega)
    have h := (orbit_bounds x (t+1+1) i (by omega)).1
    have z : orbit x (t+1) i ≤ orbit x (t+1+1) i :=
      (progresses (entered x (t+1) (by omega)) i).1
    omega

theorem persists {x : Word} {h i t u : Nat}
    (p : 0 < h) (b : h < i) (l : t ≤ u)
    (s : orbit x t h < orbit x t i) : orbit x u h < orbit x u i := by
  induction l with
  | refl => exact s
  | step _ ih => exact strict_step p b ih

/-! The input graph and the two endpoint tests. -/

def Edge (x : Word) (h i : Nat) : Prop :=
  0 < h ∧ h < parent x i ∧ x i ≤ x h

def A (x : Word) (C : Coloring) (i t : Nat) : Nat :=
  parent x i - count (fun h => Edge x h i ∧ t ≤ C h i) (parent x i)

def Admissible (x : Word) (n : Nat) (C : Coloring) : Prop :=
  ∀ h i, i ≤ n → Edge x h i →
    0 < C h i ∧
    A x C h (C h i) < A x C i (C h i) ∧
    (1 < C h i → A x C i (C h i - 1) ≤ A x C h (C h i - 1))

def BoundedColors (x : Word) (n k : Nat) (C : Coloring) : Prop :=
  ∀ h i, i ≤ n → Edge x h i → C h i < k

def FixedAt (x : Word) (n k : Nat) : Prop :=
  ∀ i, 0 < i → i ≤ n → orbit x (k+1) i = orbit x k i

theorem A_complement (x : Word) (C : Coloring) (i t : Nat) :
    A x C i t = count (fun h => ¬(Edge x h i ∧ t ≤ C h i)) (parent x i) := by
  unfold A
  have z := count_neg (fun h => Edge x h i ∧ t ≤ C h i) (parent x i)
  omega

theorem edge_before {x : Word} {h i : Nat} (e : Edge x h i) : h < i := by
  have := p_bound x i
  unfold Edge at e
  omega

theorem outside {x : Word} {h i : Nat} (pos : 0 < h)
    (l : h ≤ parent x i) (ne : ¬ Edge x h i) : x h < x i := by
  by_cases eq : h = parent x i
  · rw [eq]; exact p_ok (by omega)
  · unfold Edge at ne
    omega

theorem outside_iter {x : Word} {h i : Nat} (pos : 0 < h)
    (l : h ≤ parent x i) (ne : ¬ Edge x h i) (t : Nat) :
    orbit x t h < orbit x t i := by
  have b := p_bound x i
  exact persists (t:=0) pos (by omega) (Nat.zero_le _) (outside pos l ne)

/-! A cut on an arc records exactly its first strict time. -/

def Cut (x : Word) (h i s : Nat) : Prop :=
  0 < s ∧ ∀ t, s ≤ t ↔ orbit x t h < orbit x t i

theorem has_cut {x : Word} {h i : Nat} (e : Edge x h i) :
    ∃ s, Cut x h i s := by
  have ex : ∃ t, orbit x t h < orbit x t i := by
    refine ⟨i+1, ?_⟩
    have ub := (orbit_bounds x (i+1) h (by omega)).1
    have lb := eventually x i i
    have H := p_bound x h
    have B := p_bound x i
    unfold Edge at e
    omega
  obtain ⟨s,hit,first⟩ := least ex
  have pos : 0 < s := by
    cases s with
    | zero =>
      rw [orbit] at hit
      exact False.elim (Nat.not_lt_of_ge e.2.2 hit)
    | succ => omega
  refine ⟨s,pos,fun t => ⟨fun st => persists e.1 (edge_before e) st hit, ?_⟩⟩
  intro z
  exact Nat.le_of_not_gt (fun ts => first t ts z)

def firstColor (x : Word) (h i : Nat) : Nat :=
  if e : Edge x h i then Classical.choose (has_cut e) else 0

theorem first_correct {x : Word} {h i : Nat} (e : Edge x h i) :
    Cut x h i (firstColor x h i) := by
  unfold firstColor
  rw [dif_pos e]
  exact Classical.choose_spec (has_cut e)

theorem A_from_cut (x : Word) (C : Coloring) (i t : Nat)
    (hc : ∀ h, Edge x h i → Cut x h i (C h i)) :
    A x C i (t+1) = orbit x (t+1) i := by
  rw [A_complement, orbit, parent_count, invariant_iter]
  apply count_same
  intro a ha le
  by_cases e : Edge x a i
  · have cut := (hc a e).2 t
    exact ⟨fun ne => cut.mp (Nat.le_of_not_gt (fun lt => ne ⟨e,lt⟩)), fun hit ⟨_,l⟩ => by
      have := cut.mpr hit
      omega⟩
  · exact ⟨fun _ => outside_iter ha le e t, fun _ h => e h.1⟩

theorem A_first (x : Word) (i t : Nat) (pos : 0 < t) :
    A x (firstColor x) i t = orbit x t i := by
  cases t with
  | zero => omega
  | succ t => exact A_from_cut x _ i t (fun _ e => first_correct e)

theorem first_admissible (x : Word) (n : Nat) : Admissible x n (firstColor x) := by
  intro h i _ e
  obtain ⟨p,cut⟩ := first_correct e
  refine ⟨p,?_,?_⟩
  · rw [A_first _ _ _ p,A_first _ _ _ p]
    exact (cut _).mp (Nat.le_refl _)
  · intro big
    have l : 0 < firstColor x h i - 1 := by omega
    rw [A_first _ _ _ l,A_first _ _ _ l]
    apply Nat.le_of_not_gt
    intro strict
    have := (cut _).mpr strict
    omega

/-! Uniqueness. A late arc with minimal source stays late indefinitely. -/

def Late (x : Word) (C : Coloring) (i t h : Nat) : Prop :=
  Edge x h i ∧ t < C h i ∧ orbit x t h < A x C i t

theorem no_late {x : Word} {n i : Nat} {C : Coloring}
    (ok : Admissible x n C) (ni : i ≤ n)
    (earlier : ∀ h, h < i → ∀ t, 0 < t → A x C h t = orbit x t h) :
    ¬ ∃ h, ∃ t, 0 < t ∧ Late x C i t h := by
  intro someLate
  obtain ⟨h,⟨t,pos,late⟩,smallest⟩ := least someLate
  have nxt : ∀ s, 0 < s → Late x C i s h → Late x C i (s+1) h := by
    intro s hs ls
    obtain ⟨edge,lt,short⟩ := ls
    have forced : orbit x (s+1) h < A x C i (s+1) := by
      rw [orbit, A_complement]
      unfold step
      have bh : h-1 < parent x i := by have := edge.2.1; omega
      apply count_strict bh (Nat.le_refl _)
      · intro falseEdge
        exact Nat.lt_irrefl _ falseEdge.1.2.1
      · intro a ha le hit wrong
        have sm : orbit x s a < A x C i s := Nat.lt_trans hit short
        have before : a < h := by omega
        exact smallest a before ⟨s, hs, wrong.1, wrong.2, sm⟩
    refine ⟨edge, ?_, forced⟩
    by_cases eq : C h i = s+1
    · have cmp := (ok h i ni edge).2.2 (by omega)
      rw [eq, Nat.add_sub_cancel, earlier h (edge_before edge) s hs] at cmp
      exact False.elim (Nat.not_lt_of_ge cmp short)
    · omega
  have all : ∀ u, t ≤ u → Late x C i u h := by
    intro u tu
    induction tu with
    | refl => exact late
    | step le ih => exact nxt _ (Nat.lt_of_lt_of_le pos le) ih
  have impossible := all (C h i) (Nat.le_of_lt late.2.1)
  exact Nat.lt_irrefl _ impossible.2.1

theorem A_one {x : Word} {n i : Nat} {C : Coloring}
    (ok : Admissible x n C) (ni : i ≤ n) :
    A x C i 1 = orbit x 1 i := by
  change A x C i 1 = step x i
  rw [A_complement, parent_count]
  apply count_same
  intro h pos le
  constructor
  · intro u
    exact outside pos le (fun e => u ⟨e, (ok h i ni e).1⟩)
  · intro s hit
    exact Nat.not_lt_of_ge hit.1.2.2 s

theorem column {x : Word} {n i : Nat} {C : Coloring}
    (ok : Admissible x n C) (ni : i ≤ n)
    (earlier : ∀ h, h < i → ∀ t, 0 < t → A x C h t = orbit x t h) :
    ∀ t, 0 < t → A x C i t = orbit x t i ∧
      ∀ h, Edge x h i → (C h i ≤ t ↔ orbit x t h < orbit x t i) := by
  have never := no_late ok ni earlier
  have positive : ∀ t, 0 < t → A x C i t = orbit x t i →
      ∀ h, Edge x h i → C h i = t → orbit x t h < orbit x t i := by
    intro t ht eq h e col
    have cmp := (ok h i ni e).2.1
    rw [col, eq, earlier h (edge_before e) t ht] at cmp
    exact cmp
  have reverse : ∀ t, 0 < t → A x C i t = orbit x t i →
      ∀ h, Edge x h i → orbit x t h < orbit x t i → C h i ≤ t := by
    intro t ht eq h e sm
    rw [← eq] at sm
    exact Nat.le_of_not_gt (fun g => never ⟨h,t,ht,e,g,sm⟩)
  intro t ht
  have start : 1 ≤ t := ht
  clear ht
  induction start with
  | refl =>
    have eq := A_one ok ni
    refine ⟨eq,fun h e => ⟨?_,reverse 1 (by omega) eq h e⟩⟩
    intro l
    have p := (ok h i ni e).1
    exact positive 1 (by omega) eq h e (by omega)
  | @step t le ih =>
    have next : A x C i (t+1) = orbit x (t+1) i := by
      rw [A_complement, orbit, parent_count, invariant_iter]
      apply count_same
      intro h pos bh
      by_cases e : Edge x h i
      · constructor
        · intro z
          exact (ih.2 h e).mp (Nat.le_of_not_gt (fun bad => z ⟨e,bad⟩))
        · intro sm u
          exact Nat.not_lt_of_ge ((ih.2 h e).mpr sm) u.2
      · exact ⟨fun _ => outside_iter pos bh e t, fun _ z => e z.1⟩
    refine ⟨next,fun h e => ⟨?_,reverse _ (by omega) next h e⟩⟩
    intro u
    by_cases last : C h i = t+1
    · exact positive _ (by omega) next h e last
    · exact strict_step e.1 (edge_before e) ((ih.2 h e).mp (by omega))

theorem A_actual {x : Word} {n : Nat} {C : Coloring} (ok : Admissible x n C) :
    ∀ i, i ≤ n → ∀ t, 0 < t → A x C i t = orbit x t i := by
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    intro ni t pt
    exact (column ok ni (fun h lt => ih h lt (by omega)) t pt).1

theorem cut_of_admissible {x : Word} {n h i : Nat} {C : Coloring}
    (ok : Admissible x n C) (ni : i ≤ n) (edge : Edge x h i) :
    Cut x h i (C h i) := by
  have cpos := (ok h i ni edge).1
  refine ⟨cpos,fun t => ?_⟩
  by_cases p : 0 < t
  · exact (column ok ni (fun j b => A_actual ok j (by omega)) t p).2 h edge
  · have eq : t = 0 := by omega
    rw [eq, orbit]
    have := edge.2.2
    omega

theorem unique_on_arcs {x : Word} {n : Nat} {C D : Coloring}
    (okC : Admissible x n C) (okD : Admissible x n D)
    (h i : Nat) (ni : i ≤ n) (e : Edge x h i) : C h i = D h i := by
  have u := (cut_of_admissible okC ni e).2
  have v := (cut_of_admissible okD ni e).2
  exact Nat.le_antisymm ((u _).mpr ((v _).mp (Nat.le_refl _)))
    ((v _).mpr ((u _).mp (Nat.le_refl _)))

/-! Stabilization and the coloring criterion. -/

theorem fixed_iff_parent (x : Word) (n k : Nat) (pk : 0 < k) :
    FixedAt x n k ↔ ∀ i, 0 < i → i ≤ n → orbit x k i = parent x i := by
  constructor
  · intro hf i pos ni
    obtain ⟨ub,inc⟩ := orbit_bounds x k i pk
    have h := hf i pos ni
    omega
  · intro hp i pos ni
    have h := hp i pos ni
    have lo : orbit x k i ≤ orbit x (k+1) i := (progresses (entered x k pk) i).1
    have hi := (orbit_bounds x (k+1) i (by omega)).1
    omega

theorem coloring_theorem (x : Word) (n : Nat) :
    ∃ C, Admissible x n C ∧ ∀ D, Admissible x n D →
      ∀ h i, i ≤ n → Edge x h i → D h i = C h i :=
  ⟨firstColor x, first_admissible x n, fun _ hd => unique_on_arcs hd (first_admissible x n)⟩

theorem criterion {x : Word} {C : Coloring} {n k : Nat}
    (ok : Admissible x n C) (pk : 0 < k) :
    FixedAt x n k ↔ BoundedColors x n k C := by
  rw [fixed_iff_parent x n k pk]
  constructor
  · intro hp h i ni e
    have pi := Nat.lt_trans e.1 (edge_before e)
    have eq := (A_actual ok i ni k pk).trans (hp i pi ni)
    apply Classical.byContradiction
    intro bad
    let Q := fun a => Edge x a i ∧ k ≤ C a i
    have hit : Q h := ⟨e,Nat.le_of_not_gt bad⟩
    have hq : 0 < count Q (parent x i) :=
      count_strict (P:=fun _ => False) e.1 (Nat.le_of_lt e.2.1) hit (fun _ _ _ f => False.elim f)
    have hi := count_le (P:=Q) (parent x i)
    change parent x i - count Q (parent x i) = parent x i at eq
    omega
  · intro bd i _ ni
    rw [← A_actual ok i ni k pk, A_complement]
    exact count_all (fun h _ _ bad => Nat.not_lt_of_ge bad.2 (bd h i ni bad.1))

theorem by_level (x : Word) (n k : Nat) (pk : 0 < k) :
    FixedAt x n k ↔ ∃ C, Admissible x n C ∧ BoundedColors x n k C := by
  exact ⟨fun h => ⟨firstColor x, first_admissible x n,
    (criterion (first_admissible x n) pk).mp h⟩,
    fun ⟨_,ok,b⟩ => (criterion ok pk).mpr b⟩

/-! Signed input words. Shift the n relevant positions together;
    the graph and all applications of the map after the first are unchanged. -/

theorem last_same {P Q : Nat → Prop} {n : Nat}
    (f : ∀ a, 0 < a → a ≤ n → (P a ↔ Q a)) :
    lastHit P n = lastHit Q n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [lastHit, lastHit, propext (f (n+1) (by omega) (by omega)),
      ih (fun a p l => f a p (by omega))]

namespace Signed

abbrev Input := Nat → Int

def parentZ (x : Input) (i : Nat) := lastHit (fun h => x h < x i) (i-1)
def stepZ (x : Input) (i : Nat) : Int := (count (fun h => x h < x i) (i-1) : Int)
def orbitZ (x : Input) : Nat → Input
  | 0 => x
  | t+1 => stepZ (orbitZ x t)

def FixedAtZ (x : Input) (n k : Nat) : Prop :=
  ∀ i, 0 < i → i ≤ n → orbitZ x (k+1) i = orbitZ x k i

def StabilizesBy (x : Input) (n k : Nat) : Prop := ∃ t, t ≤ k ∧ FixedAtZ x n t

def EdgeZ (x : Input) (h i : Nat) : Prop :=
  0 < h ∧ h < parentZ x i ∧ x i ≤ x h

def AZ (x : Input) (C : Coloring) (i t : Nat) : Nat :=
  parentZ x i - count (fun h => EdgeZ x h i ∧ t ≤ C h i) (parentZ x i)

def AdmissibleZ (x : Input) (n : Nat) (C : Coloring) : Prop :=
  ∀ h i, i ≤ n → EdgeZ x h i →
    0 < C h i ∧
    AZ x C h (C h i) < AZ x C i (C h i) ∧
    (1 < C h i → AZ x C i (C h i - 1) ≤ AZ x C h (C h i - 1))

def BoundedZ (x : Input) (n k : Nat) (C : Coloring) : Prop :=
  ∀ h i, i ≤ n → EdgeZ x h i → C h i < k

theorem persistsZ (x : Input) (n k : Nat) :
    StabilizesBy x n k ↔ FixedAtZ x n k := by
  constructor
  · rintro ⟨t,le,hf⟩
    induction le with
    | refl => exact hf
    | @step u _ ih =>
      intro i pi ni
      change stepZ (orbitZ x (u+1)) i = stepZ (orbitZ x u) i
      unfold stepZ
      congr 1
      apply count_same
      intro h ph le
      rw [ih i pi ni, ih h ph (by omega)]
  · exact fun h => ⟨k,Nat.le_refl _,h⟩

def offset (x : Input) : Nat → Nat
  | 0 => 0
  | n+1 => offset x n + (x (n+1)).natAbs

def shift (x : Input) (n : Nat) : Word := fun i => (x i + (offset x n : Int)).toNat

theorem enough {x : Input} {n i : Nat} (p : 0 < i) (l : i ≤ n) :
    0 ≤ x i + (offset x n : Int) := by
  induction n with
  | zero => omega
  | succ n ih =>
    rw [offset]
    by_cases last : i = n+1
    · rw [last]; omega
    · have := ih (by omega)
      omega

theorem compares {x : Input} {n h i : Nat} (pos : 0 < h) (l : h < i) (ni : i ≤ n) :
    x h < x i ↔ shift x n h < shift x n i := by
  have p := enough (x:=x) pos (Nat.le_trans (Nat.le_of_lt l) ni)
  have q := enough (x:=x) (by omega : 0 < i) ni
  unfold shift
  omega

theorem parent_eq {x : Input} {n i : Nat} (ni : i ≤ n) :
    parentZ x i = parent (shift x n) i :=
  last_same (fun h p l => compares p (by omega) ni)

theorem orbit_eq (x : Input) (n t : Nat) (pos : 0 < t) :
    ∀ i, 0 < i → i ≤ n → orbitZ x t i = (orbit (shift x n) t i : Int) := by
  have le : 1 ≤ t := pos
  clear pos
  induction le with
  | refl =>
    intro i _ ni
    change stepZ x i = (step (shift x n) i : Int)
    unfold stepZ step
    congr 1
    exact count_same (fun h p l => compares p (by omega) ni)
  | @step t _ ih =>
    intro i pi ni
    rw [orbitZ,orbit]
    unfold stepZ step
    congr 1
    apply count_same
    intro h hp bi
    rw [ih i pi ni, ih h hp (by omega)]
    omega

theorem fixed_eq (x : Input) (n k : Nat) (pk : 0 < k) :
    FixedAtZ x n k ↔ FixedAt (shift x n) n k := by
  unfold FixedAtZ FixedAt
  apply forall_congr'
  intro i
  apply forall_congr'
  intro pi
  apply forall_congr'
  intro ni
  rw [orbit_eq x n k pk i pi ni,orbit_eq x n (k+1) (by omega) i pi ni]
  omega

theorem edge_eq {x : Input} {n i : Nat} (h : Nat) (ni : i ≤ n) :
    EdgeZ x h i ↔ Edge (shift x n) h i := by
  unfold EdgeZ Edge
  rw [parent_eq ni]
  have b := p_bound (shift x n) i
  by_cases ok : 0 < h ∧ h < parent (shift x n) i
  · have := compares (x:=x) ok.1 (by omega) ni
    omega
  · omega

theorem A_eq {x : Input} {n i : Nat} (C : Coloring) (t : Nat) (ni : i ≤ n) :
    AZ x C i t = A (shift x n) C i t := by
  unfold AZ A
  rw [parent_eq ni]
  congr 1
  exact count_same (fun h _ _ => and_congr_left' (edge_eq h ni))

theorem admissible_eq (x : Input) (n : Nat) (C : Coloring) :
    AdmissibleZ x n C ↔ Admissible (shift x n) n C := by
  unfold AdmissibleZ Admissible
  apply forall_congr'
  intro h
  apply forall_congr'
  intro i
  apply forall_congr'
  intro ni
  rw [edge_eq h ni]
  apply forall_congr'
  intro e
  have nh := Nat.le_trans (Nat.le_of_lt (edge_before e)) ni
  rw [A_eq C _ ni, A_eq C _ nh, A_eq C _ ni, A_eq C _ nh]

theorem bounded_eq (x : Input) (n k : Nat) (C : Coloring) :
    BoundedZ x n k C ↔ BoundedColors (shift x n) n k C := by
  exact ⟨fun b h i ni e => b h i ni ((edge_eq h ni).mpr e),
    fun b h i ni e => b h i ni ((edge_eq h ni).mp e)⟩

/-- The unique coloring exists on the graph of the original integer word.
    Values assigned to non-arcs are immaterial. -/
theorem unique_coloring (x : Input) (n : Nat) :
    ∃ C, AdmissibleZ x n C ∧ ∀ D, AdmissibleZ x n D →
      ∀ h i, i ≤ n → EdgeZ x h i → D h i = C h i := by
  obtain ⟨C,ok,unique⟩ := coloring_theorem (shift x n) n
  refine ⟨C,(admissible_eq x n C).mpr ok,?_⟩
  intro D okD h i ni e
  exact unique D ((admissible_eq x n D).mp okD) h i ni ((edge_eq h ni).mp e)

/-- The level criterion, with the time convention of Problem 7.3. -/
theorem solution (x : Input) (n k : Nat) (pk : 0 < k) :
    StabilizesBy x n k ↔ ∃ C, AdmissibleZ x n C ∧ BoundedZ x n k C := by
  rw [persistsZ, fixed_eq x n k pk, by_level _ n k pk]
  exact exists_congr (fun C =>
    and_congr (admissible_eq x n C).symm (bounded_eq x n k C).symm)

theorem color_is_first {x : Input} {C : Coloring} {n h i : Nat}
    (ok : AdmissibleZ x n C) (ni : i ≤ n) (e : EdgeZ x h i) :
    0 < C h i ∧ ∀ t, C h i ≤ t ↔ orbitZ x t h < orbitZ x t i := by
  have edge := (edge_eq h ni).mp e
  have before := edge_before edge
  obtain ⟨cp,cut⟩ := cut_of_admissible ((admissible_eq x n C).mp ok) ni edge
  refine ⟨cp,fun t => ?_⟩
  by_cases p : 0 < t
  · rw [orbit_eq x n t p i (by have := e.1; omega) ni,
        orbit_eq x n t p h e.1 (by omega),cut t]
    omega
  · have eq : t = 0 := by omega
    rw [eq,orbitZ]
    have := e.2.2
    omega

end Signed
end
end Lehmer

#print axioms Lehmer.Signed.unique_coloring
#print axioms Lehmer.Signed.solution
#print axioms Lehmer.Signed.color_is_first
