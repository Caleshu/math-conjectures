/-
Erdős 614 • Blocks in the complement
Tanmay Patil with Codex. See README.md for the proof and prior work.
-/
import Mathlib.Data.Finset.Sym
import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Tauto
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Zify

open Finset

/-! ### Supported sets and blocks -/

namespace Conjectures.Erdos614.Band

variable {V : Type} [DecidableEq V]

def pairs (S : Finset V) : Finset (Sym2 V) :=
  S.sym2.filter fun e => ¬e.IsDiag

@[simp] theorem mem_pairs {S : Finset V} {v w : V} :
    s(v, w) ∈ pairs S ↔ v ∈ S ∧ w ∈ S ∧ v ≠ w := by
  simp [pairs, Sym2.mk_isDiag_iff, and_assoc]

theorem pairs_mono {S T : Finset V} (h : S ⊆ T) : pairs S ⊆ pairs T :=
  filter_subset_filter _ (sym2_mono h)

variable (X : Finset (Sym2 V))

def holes (S : Finset V) (v : V) : Finset V :=
  (S.erase v).filter fun w => s(v, w) ∉ X

@[simp] theorem mem_holes {v w : V} {S : Finset V} :
    w ∈ holes X S v ↔ w ∈ S ∧ w ≠ v ∧ s(v, w) ∉ X := by
  simp only [holes, mem_filter, mem_erase, and_assoc, and_left_comm]

theorem holes_mono {S T : Finset V} (h : S ⊆ T) (v : V) : holes X S v ⊆ holes X T v :=
  filter_subset_filter _ (erase_subset_erase _ h)

def Good (k : ℕ) : Prop :=
  ∀ S : Finset V, #S = k + 2 → ∃ v ∈ S, #(holes X S v) ≤ 1

def Supported (S : Finset V) : Prop :=
  ∀ v ∈ S, 2 ≤ #(holes X S v)

def Rich (U : Finset V) : Prop :=
  (U = ∅ ∨ 4 ≤ #U) ∧
    ∀ j : ℕ, 4 ≤ j → j ≤ #U → ∃ T ⊆ U, #T = j ∧ Supported X T

variable {X} {U W : Finset V}

theorem Rich.full (h : Rich X U) : Supported X U := by
  rcases h.1 with rfl | h4
  · simp [Supported]
  obtain ⟨T, ht, hc, hs⟩ := h.2 _ h4 le_rfl
  rwa [← eq_of_subset_of_card_le ht hc.ge]

theorem Supported.union (h : Supported X U) (g : Supported X W) : Supported X (U ∪ W) := by
  intro v hv
  rcases mem_union.mp hv with hu | hw
  · exact (h v hu).trans (card_le_card (holes_mono X subset_union_left _))
  · exact (g v hw).trans (card_le_card (holes_mono X subset_union_right _))

theorem Rich.extend (h : Rich X U) {x : V} (hx : 2 ≤ #(holes X U x)) :
    Rich X (insert x U) := by
  have hx' : 2 ≤ #U :=
    hx.trans (card_le_card ((filter_subset _ _).trans (erase_subset _ _)))
  have hu : 4 ≤ #U := h.1.resolve_left (by intro he; simp [he] at hx')
  have hi := subset_insert x U
  refine ⟨Or.inr (hu.trans (card_le_card hi)), ?_⟩
  intro j hj hj'
  by_cases hj0 : j ≤ #U
  · obtain ⟨T, ht, hc, hs⟩ := h.2 j hj hj0
    exact ⟨T, ht.trans hi, hc, hs⟩
  have hle := card_insert_le x U
  refine ⟨insert x U, Subset.rfl, by omega, ?_⟩
  intro v hv
  refine le_trans ?_ (card_le_card (holes_mono X hi v))
  rcases mem_insert.mp hv with rfl | hv
  · exact hx
  · exact h.full v hv

variable (X) in
def common (S : Finset V) (x y : V) : Finset V :=
  S.filter fun v => x ∈ holes X S v ∧ y ∈ holes X S v

theorem book {x y : V} (hne : x ≠ y) (hw : W ⊆ common X U x y)
    (hc : 2 ≤ #W) : #(insert x (insert y W)) = #W + 2 ∧ Supported X (insert x (insert y W)) := by
  have props (v) (hv : v ∈ W) :
      x ≠ v ∧ s(x, v) ∉ X ∧ y ≠ v ∧ s(y, v) ∉ X := by
    obtain ⟨h₁, h₂⟩ := (mem_filter.mp (hw hv)).2
    have hx := (mem_holes X).mp h₁
    have hy := (mem_holes X).mp h₂
    exact ⟨hx.2.1, Sym2.eq_swap ▸ hx.2.2, hy.2.1, Sym2.eq_swap ▸ hy.2.2⟩
  have nx : x ∉ W := fun hv => (props x hv).1 rfl
  have ny : y ∉ W := fun hv => (props y hv).2.2.1 rfl
  constructor
  · rw [card_insert_of_notMem (by simp [hne, nx]), card_insert_of_notMem ny]
  intro v hv
  rcases mem_insert.mp hv with rfl | hv
  · apply hc.trans
    apply card_le_card
    intro v hv
    exact (mem_holes X).mpr ⟨by simp [hv], (props v hv).1.symm, (props v hv).2.1⟩
  rcases mem_insert.mp hv with rfl | hv
  · apply hc.trans
    apply card_le_card
    intro v hv
    exact (mem_holes X).mpr ⟨by simp [hv], (props v hv).2.2.1.symm, (props v hv).2.2.2⟩
  apply one_lt_card.mpr
  exact ⟨x, (mem_holes X).mpr ⟨by simp, (props v hv).1, Sym2.eq_swap ▸ (props v hv).2.1⟩,
    y, (mem_holes X).mpr ⟨by simp, (props v hv).2.2.1, Sym2.eq_swap ▸ (props v hv).2.2.2⟩, hne⟩

end Conjectures.Erdos614.Band

/-! ### The second moment by counting common neighbors -/

namespace Conjectures.Erdos614.Band

variable {V : Type} [DecidableEq V] {X : Finset (Sym2 V)} {S : Finset V}

theorem holes_filter (X : Finset (Sym2 V)) (S : Finset V) (v : V) :
    S.filter (· ∈ holes X S v) = holes X S v := by
  ext w
  simp

theorem moment (X : Finset (Sym2 V)) (S : Finset V) :
    ∑ v ∈ S, #(holes X S v) ^ 2 = ∑ x ∈ S, ∑ y ∈ S, #(common X S x y) := by
  simp only [common, card_filter]
  have hx (v : V) : (∑ w ∈ S, if w ∈ holes X S v then 1 else 0) = #(holes X S v) := by
    rw [← card_filter, holes_filter]
  simp_rw [show ∀ x y v : V, (if x ∈ holes X S v ∧ y ∈ holes X S v then 1 else 0 : ℕ) =
      (if x ∈ holes X S v then 1 else 0) * (if y ∈ holes X S v then 1 else 0) from by
    intro x y v
    by_cases hx : x ∈ holes X S v <;> by_cases hy : y ∈ holes X S v <;> simp [hx, hy]]
  have shift (x : V) :
      (∑ y ∈ S, ∑ v ∈ S, (if x ∈ holes X S v then 1 else 0) *
        (if y ∈ holes X S v then 1 else 0)) =
      ∑ v ∈ S, (if x ∈ holes X S v then 1 else 0) * #(holes X S v) := by
    rw [sum_comm]
    simp_rw [← mul_sum, hx]
  simp_rw [shift]
  rw [sum_comm (f := fun x v => (if x ∈ holes X S v then 1 else 0) * #(holes X S v))]
  simp_rw [← sum_mul, hx, sq]

end Conjectures.Erdos614.Band

/-! ### Edge counts and cuts -/

namespace Conjectures.Erdos614.Band
variable {V : Type} [DecidableEq V] {S T U : Finset V} {v w : V} {X : Finset (Sym2 V)}

def tri (n : ℕ) := n.choose 2

theorem tri_zero : tri 0 = 0 := rfl

theorem tri_step (n : ℕ) : tri (n+1) = n + tri n := by
  unfold tri
  rw [Nat.choose_succ_succ' n 1, Nat.choose_one_right]

theorem tri_twice (n : ℕ) : 2 * tri n + n = n^2 := by
  induction n with
  | zero => rfl
  | succ n ih => rw [tri_step]; nlinarith

theorem tri_up {a b : ℕ} (h : a ≤ b) : tri a ≤ tri b := by
  induction h with
  | refl => exact le_rfl
  | step _ ih => rw [tri_step]; omega

def ec (X : Finset (Sym2 V)) (S : Finset V) := #(pairs S \ X)
def cut (X : Finset (Sym2 V)) (S T : Finset V) := ∑ v ∈ S, #(holes X T v)

theorem holes_sub (X : Finset (Sym2 V)) (S : Finset V) (v : V) : holes X S v ⊆ S :=
  (filter_subset _ _).trans (erase_subset _ _)

theorem flip {v w : V} (hv : v ∈ S) (h : w ∈ holes X T v) : v ∈ holes X S w := by
  obtain ⟨_, hn, he⟩ := (mem_holes X).mp h
  exact (mem_holes X).mpr ⟨hv, hn.symm, Sym2.eq_swap ▸ he⟩

theorem hole_union (X : Finset (Sym2 V)) (v : V) (hd : Disjoint S T) :
    #(holes X (S ∪ T) v) = #(holes X S v) + #(holes X T v) := by
  have e : holes X (S ∪ T) v = holes X S v ∪ holes X T v := by
    ext w
    simp only [mem_holes, mem_union]
    tauto
  rw [e, card_union_of_disjoint (Disjoint.mono (holes_sub _ _ _) (holes_sub _ _ _) hd)]

theorem hole_insert (X : Finset (Sym2 V)) (v : V) (hn : v ∉ S) :
    holes X (insert v S) v = holes X S v := by simp [holes, hn]

@[simp] theorem ec_empty (X : Finset (Sym2 V)) : ec X ∅ = 0 := by
  simp [ec, pairs]

theorem ec_insert (X : Finset (Sym2 V)) (hv : v ∉ S) :
    ec X (insert v S) = ec X S + #(holes X S v) := by
  have he : pairs (insert v S) \ X = (pairs S \ X) ∪ (holes X S v).image (fun w => s(v, w)) := by
    ext e
    induction e using Sym2.inductionOn with
    | _ a b =>
      constructor
      · intro h
        obtain ⟨h₁, h₂⟩ := mem_sdiff.mp h
        obtain ⟨ha, hb, hn⟩ := mem_pairs.mp h₁
        by_cases ea : a = v
        · subst a
          exact mem_union_right _ (mem_image.mpr ⟨b,
            (mem_holes X).mpr ⟨(mem_insert.mp hb).resolve_left hn.symm, hn.symm, h₂⟩, rfl⟩)
        by_cases eb : b = v
        · subst b
          exact mem_union_right _ (mem_image.mpr ⟨a,
            (mem_holes X).mpr ⟨(mem_insert.mp ha).resolve_left hn, hn, Sym2.eq_swap ▸ h₂⟩,
            Sym2.eq_swap⟩)
        exact mem_union_left _ (mem_sdiff.mpr ⟨mem_pairs.mpr
          ⟨(mem_insert.mp ha).resolve_left ea, (mem_insert.mp hb).resolve_left eb, hn⟩, h₂⟩)
      · intro h
        rcases mem_union.mp h with h | h
        · exact mem_sdiff.mpr ⟨pairs_mono (subset_insert _ _) (mem_sdiff.mp h).1, (mem_sdiff.mp h).2⟩
        obtain ⟨w, hw, he⟩ := mem_image.mp h
        rw [← he]
        obtain ⟨hs, hn, ha⟩ := (mem_holes X).mp hw
        exact mem_sdiff.mpr ⟨mem_pairs.mpr ⟨mem_insert_self _ _, mem_insert_of_mem hs, hn.symm⟩, ha⟩
  have hd : Disjoint (pairs S \ X) ((holes X S v).image (fun w => s(v, w))) := by
    apply disjoint_left.mpr
    intro e hs ht
    obtain ⟨w, _, rfl⟩ := mem_image.mp ht
    exact hv (mem_pairs.mp (mem_sdiff.mp hs).1).1
  unfold ec
  rw [he, card_union_of_disjoint hd, card_image_of_injective _
    (show Function.Injective (fun w => s(v, w)) from fun _ _ h => Sym2.congr_right.mp h)]

theorem ec_erase (X : Finset (Sym2 V)) (hv : v ∈ S) :
    ec X (S.erase v) + #(holes X S v) = ec X S := by
  have h := ec_insert X (notMem_erase v S)
  rwa [insert_erase hv, show holes X (S.erase v) v = holes X S v by simp [holes], eq_comm] at h

theorem pair_count (S : Finset V) : #(pairs S) = tri #S := by
  have h : ec ∅ S = tri #S := by
    induction S using Finset.induction_on with
    | empty => simp [tri_zero]
    | @insert v S hv ih =>
      rw [ec_insert _ hv, ih, card_insert_of_notMem hv, tri_step]
      simp [holes, hv, add_comm]
  simpa [ec] using h

theorem ec_cap (X : Finset (Sym2 V)) (S : Finset V) : ec X S ≤ tri #S :=
  (card_le_card sdiff_subset).trans_eq (pair_count S)

theorem ec_mono (X : Finset (Sym2 V)) (h : S ⊆ T) : ec X S ≤ ec X T :=
  card_le_card (sdiff_subset_sdiff (pairs_mono h) Subset.rfl)

theorem ec_union (X : Finset (Sym2 V)) (hd : Disjoint S T) :
    ec X (S ∪ T) = ec X S + ec X T + cut X S T := by
  induction S using Finset.induction_on with
  | empty => simp [cut]
  | @insert v S hv ih =>
    obtain ⟨hn, hd'⟩ := disjoint_insert_left.mp hd
    rw [insert_union, ec_insert X (show v ∉ S ∪ T by simp [hv, hn]), hole_union X v hd',
      ih hd', ec_insert X hv]
    simp only [cut, sum_insert hv]
    omega

theorem cut_comm (X : Finset (Sym2 V)) (hd : Disjoint S T) :
    cut X S T = cut X T S := by
  have h := ec_union X hd
  rw [union_comm, ec_union X hd.symm] at h
  omega

theorem cut_single (X : Finset (Sym2 V)) (hv : v ∉ S) :
    cut X S {v} = #(holes X S v) := by
  rw [cut_comm X (disjoint_singleton_right.mpr hv)]
  simp [cut]

theorem cut_union (X : Finset (Sym2 V)) (U : Finset V) (hd : Disjoint S T) :
    cut X (S ∪ T) U = cut X S U + cut X T U := sum_union hd

theorem cut_right (X : Finset (Sym2 V)) (U : Finset V) (hd : Disjoint S T) :
    cut X U (S ∪ T) = cut X U S + cut X U T := by
  simp only [cut, hole_union X _ hd, sum_add_distrib]

theorem cut_le (X : Finset (Sym2 V)) {A B : Finset V} (ha : S ⊆ A) (hb : T ⊆ B) :
    cut X S T ≤ cut X A B := by
  unfold cut
  exact (sum_le_sum (s := S) fun v _ => card_le_card (holes_mono X hb v)).trans
    (sum_le_sum_of_subset_of_nonneg ha fun _ _ _ => Nat.zero_le _)

theorem twice_ec (X : Finset (Sym2 V)) (S : Finset V) : cut X S S = 2 * ec X S := by
  induction S using Finset.induction_on with
  | empty => simp [cut]
  | @insert v S hv ih =>
    have he : cut X (insert v S) (insert v S) =
        #(holes X (insert v S) v) + cut X S (insert v S) := by rw [cut, sum_insert hv]; rfl
    rw [he, hole_insert X v hv, ec_insert X hv]
    have hs : cut X S (insert v S) = #(holes X S v) + cut X S S := by
      rw [← singleton_union, cut_right X S (disjoint_singleton_left.mpr hv), cut_single X hv]
    rw [hs, ih]
    omega

theorem cut_erase (X : Finset (Sym2 V)) (T : Finset V) (hv : v ∈ S) :
    cut X (S.erase v) T + #(holes X T v) = cut X S T := by
  exact sum_erase_add _ _ hv

theorem cut_zero (hv : ∀ x ∈ S, #(holes X T x) = 0) :
    cut X S T = 0 := sum_eq_zero hv

end Conjectures.Erdos614.Band

/-! ### Largest blocks and four-cycle bounds -/

namespace Conjectures.Erdos614.Band
variable {V : Type} [DecidableEq V] {X : Finset (Sym2 V)} {S U W T : Finset V}

structure Largest (X : Finset (Sym2 V)) (S U : Finset V) : Prop where
  sub : U ⊆ S
  rich : Rich X U
  bound : ∀ A ⊆ S, Rich X A → #A ≤ #U

theorem exists_largest (X : Finset (Sym2 V)) (S : Finset V) :
    ∃ U, Largest X S U := by
  classical
  have he : Rich X ∅ := ⟨Or.inl rfl, fun j hj h => by rw [card_empty] at h; omega⟩
  obtain ⟨U, h, hmax⟩ := exists_max_image (S.powerset.filter (Rich X)) card
    ⟨∅, mem_filter.mpr ⟨mem_powerset.mpr (empty_subset _), he⟩⟩
  obtain ⟨hu, hr⟩ := mem_filter.mp h
  exact ⟨U, mem_powerset.mp hu, hr, fun A ha ha' =>
    hmax A (mem_filter.mpr ⟨mem_powerset.mpr ha, ha'⟩)⟩

theorem Largest.outer (h : Largest X S U) (v) (hv : v ∈ S \ U) :
    #(holes X U v) ≤ 1 := by
  by_contra! hn
  obtain ⟨hs, hu⟩ := mem_sdiff.mp hv
  have e := h.bound _ (insert_subset hs h.sub) (h.rich.extend hn)
  rw [card_insert_of_notMem hu] at e
  omega

theorem Largest.attachments (h : Largest X S U) : cut X (S \ U) U ≤ #(S \ U) := by
  calc
    _ ≤ ∑ _v ∈ S \ U, (1 : ℕ) := sum_le_sum h.outer
    _ = _ := by simp

theorem Largest.no_small (h : Largest X S U) {l : ℕ} (hle : l ≤ 4)
    (dense : ∀ j, l ≤ j → j ≤ #U → ∃ A ⊆ U, #A = j ∧ Supported X A)
    (hw : W ⊆ S \ U) (hp : 0 < #W) (hs : l + #W ≤ #U + 1) : ¬ Supported X W := by
  intro ht
  have hd : Disjoint U W := disjoint_left.mpr fun _ hu hw' => (mem_sdiff.mp (hw hw')).2 hu
  have he := card_union_of_disjoint hd
  have hr : Rich X (U ∪ W) := by
    rcases h.rich.1 with hem | hu
    · have hz : #U = 0 := by rw [hem, card_empty]
      obtain ⟨v,hv⟩ := card_pos.mp hp
      have hh := (ht v hv).trans (card_le_card (holes_sub X W v))
      omega
    refine ⟨Or.inr (by omega), ?_⟩
    intro j hj hj'
    by_cases hle' : j ≤ #U
    · obtain ⟨A, ha, hc, hA⟩ := h.rich.2 j hj hle'
      exact ⟨A, ha.trans subset_union_left, hc, hA⟩
    obtain ⟨A, ha, hc, hA⟩ := dense (j-#W) (by omega) (by omega)
    refine ⟨A ∪ W, union_subset_union ha Subset.rfl, ?_, hA.union ht⟩
    rw [card_union_of_disjoint (Disjoint.mono_left ha hd)]
    omega
  have := h.bound _ (union_subset h.sub (hw.trans sdiff_subset)) hr
  omega

def NoFour (X : Finset (Sym2 V)) (S : Finset V) : Prop :=
  ∀ T ⊆ S, #T = 4 → ¬ Supported X T

theorem Largest.no_four (h : Largest X S U) (h7 : 7 ≤ #U) : NoFour X (S \ U) :=
  fun _ ha hc => h.no_small (l := 4) le_rfl h.rich.2 ha (by omega) (by omega)

theorem Largest.no_four_triangle (h : Largest X S U) (h6 : 6 ≤ #U)
    (ht : ∃ A ⊆ U, #A = 3 ∧ Supported X A) : NoFour X (S \ U) := by
  intro T ha hc
  refine h.no_small (l := 3) (by decide) ?_ ha (by omega) (by omega)
  intro j hj hj'
  rcases eq_or_lt_of_le hj with rfl | h'
  · exact ht
  · exact h.rich.2 _ h' hj'

theorem NoFour.codegree (hf : NoFour X S) (x) (hx : x ∈ S) (y) (hy : y ∈ S) (hn : x ≠ y) :
    #(Conjectures.Erdos614.Band.common X S x y) ≤ 1 := by
  by_contra! he
  obtain ⟨W, hw, hc⟩ := exists_subset_card_eq (n := 2) he
  obtain ⟨ha, hs⟩ := book hn hw hc.ge
  have hsub : W ⊆ S := hw.trans (filter_subset _ _)
  exact hf _ (insert_subset hx (insert_subset hy hsub)) (by omega) hs

theorem NoFour.moment (hf : NoFour X S) :
    ∑ v ∈ S, #(holes X S v)^2 + #S ≤ #S^2 + cut X S S := by
  rw [Conjectures.Erdos614.Band.moment]
  have row (x) (hx : x ∈ S) :
      (∑ y ∈ S, #(common X S x y)) + 1 ≤ #S + #(holes X S x) := by
    have diag : common X S x x ⊆ holes X S x := fun v hv => flip (mem_filter.mp hv).1 (mem_filter.mp hv).2.1
    have off : ∑ y ∈ S.erase x, #(common X S x y) ≤ #(S.erase x) := by
      calc
        _ ≤ ∑ _ ∈ S.erase x, (1 : ℕ) := sum_le_sum fun y hy =>
          hf.codegree _ hx _ (mem_erase.mp hy).2 (mem_erase.mp hy).1.symm
        _ = _ := by simp
    have h₁ := card_le_card diag
    have h₂ := card_pos.mpr ⟨x,hx⟩
    rw [← sum_erase_add _ _ hx]
    rw [card_erase_of_mem hx] at off
    omega
  have h := sum_le_sum row
  simpa [sum_add_distrib, cut, sq] using h

theorem NoFour.edge_bound (hf : NoFour X S) (z : ℕ) :
    4*z*ec X S + #S ≤ #S^2 + 2*ec X S + #S*z^2 := by
  have hz (d : ℕ) : 2*z*d ≤ d^2 + z^2 := by
    zify
    nlinarith [sq_nonneg ((d : ℤ) - z)]
  have hh := sum_le_sum (s := S) (fun v _ => hz #(holes X S v))
  rw [← mul_sum, sum_add_distrib, sum_const, smul_eq_mul] at hh
  have ht := hf.moment
  rw [twice_ec] at ht
  rw [show ∑ v ∈ S, #(holes X S v) = 2 * ec X S from twice_ec X S] at hh
  nlinarith

theorem NoFour.bound3 (hf : NoFour X S) : 10 * ec X S ≤ #S * (#S + 8) := by
  nlinarith [hf.edge_bound 3]

theorem NoFour.bound5 (hf : NoFour X S) : 18 * ec X S ≤ #S * (#S + 24) := by
  nlinarith [hf.edge_bound 5]

theorem no_four_of_small (h : ∀ U ⊆ S, Rich X U → #U ≤ 3) : NoFour X S := by
  intro T ht hc hs
  have hr : Rich X T := ⟨Or.inr hc.ge, fun j hj hj' =>
    ⟨T, Subset.rfl, by omega, hs⟩⟩
  have := h _ ht hr
  omega

end Conjectures.Erdos614.Band
