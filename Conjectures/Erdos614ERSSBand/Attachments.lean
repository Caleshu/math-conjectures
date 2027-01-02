/-
Erdős 614 • Controlling the vertices outside a largest block
Tanmay Patil with Codex. See README.md for the proof and prior work.
-/
import Conjectures.Erdos614ERSSBand.Blocks

open Finset

/-! ### No small support and minimal sets with excess -/

namespace Conjectures.Erdos614.Band
variable {V : Type} [DecidableEq V] {X : Finset (Sym2 V)} {S U W A : Finset V}

theorem Supported.size (hs : Supported X S) (h : 0 < #S) : 3 ≤ #S := by
  obtain ⟨v,hv⟩ := card_pos.mp h
  have he : #(holes X S v) ≤ #(S.erase v) := card_filter_le _ _
  rw [card_erase_of_mem hv] at he
  have := hs v hv
  omega

def Thin (X : Finset (Sym2 V)) (S : Finset V) (t : ℕ) : Prop :=
  ∀ W ⊆ S, 0 < #W → #W ≤ t → ¬ Supported X W

theorem Thin.sub {t : ℕ} (h : Thin X S t) (ha : A ⊆ S) : Thin X A t :=
  fun W hw => h W (hw.trans ha)

theorem Thin.forest {t : ℕ} (h : Thin X S t) (hp : 0 < #S) (hb : #S ≤ t) :
    ec X S < #S := by
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    have hn : ¬Supported X S := h _ Subset.rfl hp hb
    unfold Supported at hn
    push Not at hn
    obtain ⟨v, hv, hd⟩ := hn
    by_cases hsmall : #S = 1
    · have hc := ec_cap X S
      rw [hsmall, show tri 1 = 0 from rfl] at hc
      omega
    have he := card_erase_of_mem hv
    have hi := ih (S.erase v) (erase_ssubset hv) (h.sub (erase_subset _ _)) (by omega) (by omega)
    have := ec_erase X hv
    omega

theorem light (X : Finset (Sym2 V)) (hp : 0 < #S) :
    ∃ v ∈ S, #S * #(holes X S v) ≤ 2 * ec X S := by
  by_contra! hd
  have h := sum_lt_sum_of_nonempty (card_pos.mp hp) hd
  rw [sum_const, smul_eq_mul, ← mul_sum,
    show (∑ v ∈ S, #(holes X S v)) = 2 * ec X S from twice_ec X S] at h
  exact lt_irrefl _ h

theorem Thin.average {t : ℕ} (h : Thin X S t) (ht : 2 ≤ t) (hts : t ≤ #S) :
    t * ec X S + #S ≤ #S ^ 2 := by
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    rcases eq_or_lt_of_le hts with he | he
    · have hh := h.forest (by omega) he.ge
      nlinarith
    obtain ⟨v, hv, hd⟩ := light X (show 0 < #S by omega)
    have hc := card_erase_of_mem hv
    have hi := ih (S.erase v) (erase_ssubset hv) (h.sub (erase_subset _ _)) (by omega)
    have hcard : #(S.erase v) + 1 = #S := by omega
    have hec := ec_erase X hv
    have hi' : t * ec X (S.erase v) + 3 * #S ≤ #S ^ 2 + 2 := by
      nlinarith [congrArg (· ^ 2) hcard]
    apply Nat.le_of_mul_le_mul_left (c := #S - 2) _ (by omega)
    have hq : #S - 2 + 2 = #S := by omega
    nlinarith only [Nat.mul_le_mul_left #S hi', Nat.mul_le_mul_left t hd,
      congrArg (fun a => #S*t*a) hec, congrArg (fun a => a*(t*ec X S + #S)) hq,
      congrArg (fun a => a*#S^2) hq]

theorem Thin.weak {t : ℕ} (h : Thin X S t) (ht : 2 ≤ t) (ha : #S ≤ t+1) :
    ec X S ≤ #S := by
  by_cases hp : 0 < #S
  · by_cases hb : #S ≤ t
    · exact (h.forest hp hb).le
    have he := h.average ht (by omega)
    have hh : #S = t+1 := by omega
    apply Nat.le_of_mul_le_mul_left (c := t) _ (by omega)
    nlinarith [congrArg (fun a => #S*a) hh]
  · have hs : #S = 0 := by omega
    exact (ec_cap _ _).trans (by rw [hs, tri_zero])

def attached (X : Finset (Sym2 V)) (S U : Finset V) :=
  S.filter fun v => 0 < #(holes X U v)

theorem attached_card (h : ∀ v ∈ S, #(holes X U v) ≤ 1) :
    #(attached X S U) = cut X S U := by
  rw [attached, card_filter, cut]
  refine sum_congr rfl fun v hv => ?_
  have := h v hv
  split <;> omega

theorem cut_card (h : ∀ v ∈ S, #(holes X U v) ≤ 1) : cut X S U ≤ #S := by
  rw [← attached_card h]
  exact card_filter_le _ _

theorem supports_both {A : Finset V} (h : Supported X A)
    (hd : Disjoint A W) (hw : ∀ v ∈ W, 2 ≤ #(holes X W v) + #(holes X A v)) :
    Supported X (A ∪ W) := by
  intro v hv
  rw [hole_union X v hd]
  rcases mem_union.mp hv with ha | hv
  · exact (h v ha).trans (Nat.le_add_right _ _)
  · rw [add_comm]; exact hw v hv

theorem nonempty_link (hp : 0 < #W)
    (h : ∀ T ⊆ W, 0 < #T → #T < #W → 0 < cut X (W \ T) T) :
    #W ≤ ec X W + 1 := by
  classical
  obtain ⟨w, hw⟩ := card_pos.mp hp
  let F := W.powerset.filter fun T => #T ≤ ec X T + 1
  have hf : F.Nonempty := ⟨{w}, mem_filter.mpr ⟨mem_powerset.mpr (singleton_subset_iff.mpr hw),
    by rw [card_singleton]; omega⟩⟩
  obtain ⟨A, ha, hb⟩ := exists_max_image F card hf
  obtain ⟨he, hgood⟩ := mem_filter.mp ha
  have hs := mem_powerset.mp he
  by_cases hn : #A = #W
  · rwa [← eq_of_subset_of_card_le hs hn.ge]
  have hp' : 0 < #A := by
    have hh := hb {w} (mem_filter.mpr ⟨mem_powerset.mpr (singleton_subset_iff.mpr hw),
      by rw [card_singleton]; omega⟩)
    rw [card_singleton] at hh
    omega
  have ht := h A hs hp' (lt_of_le_of_ne (card_le_card hs) hn)
  unfold cut at ht
  obtain ⟨v, hv, hd⟩ := (sum_pos_iff_of_nonneg (fun _ _ => Nat.zero_le _)).mp ht
  obtain ⟨hv, hv'⟩ := mem_sdiff.mp hv
  have hi := card_insert_of_notMem hv'
  have hc := ec_insert X hv'
  have := hb (insert v A) (mem_filter.mpr ⟨mem_powerset.mpr (insert_subset hv hs), by omega⟩)
  omega

def Minimal (X : Finset (Sym2 V)) (U W : Finset V) : Prop :=
  #W < ec X W + cut X W U ∧
    ∀ T ⊆ W, #T < #W → ec X T + cut X T U ≤ #T

theorem shrink (h : #S < ec X S + cut X S U) : ∃ W ⊆ S, Minimal X U W := by
  let F := S.powerset.filter fun T => #T < ec X T + cut X T U
  obtain ⟨W, hw, hm⟩ := exists_min_image F card
    ⟨S, mem_filter.mpr ⟨mem_powerset.mpr Subset.rfl, h⟩⟩
  obtain ⟨hsub, hen⟩ := mem_filter.mp hw
  have hs := mem_powerset.mp hsub
  refine ⟨W, hs, hen, ?_⟩
  intro T ht hn
  by_contra! he
  exact hn.not_ge (hm _ (mem_filter.mpr ⟨mem_powerset.mpr (ht.trans hs), he⟩))

theorem Minimal.internal (h : Minimal X U W) : #W ≤ ec X W + 1 := by
  have hp : 0 < #W := by
    by_contra! ht
    have hz : W = ∅ := card_eq_zero.mp (by omega)
    simpa [hz, cut] using h.1
  apply nonempty_link hp
  intro T ht hT hn
  have hc := card_sdiff_add_card_eq_card ht
  have ha := h.2 T ht hn
  have hb := h.2 _ (show W \ T ⊆ W from sdiff_subset) (by omega)
  have hd : Disjoint (W \ T) T := disjoint_sdiff_self_left
  have he := ec_union X hd
  have hcut := cut_union X U hd
  rw [sdiff_union_of_subset ht] at he hcut
  have hh := h.1
  omega

theorem Minimal.deg (h : Minimal X U W) (ha : A ⊆ U) (he : #W < ec X W + cut X W A)
    (v) (hv : v ∈ W) : 2 ≤ #(holes X W v) + #(holes X A v) := by
  have hc := card_erase_of_mem hv
  have hp := card_pos.mpr ⟨v,hv⟩
  have hm := h.2 _ (erase_subset v W) (by omega)
  have hu := cut_le X (show W.erase v ⊆ W.erase v from Subset.rfl) ha
  have h₁ := cut_erase X A hv
  have h₂ := ec_erase X hv
  omega

end Conjectures.Erdos614.Band

/-! ### Retaining two attachment points -/

namespace Conjectures.Erdos614.Band

variable {V : Type} [DecidableEq V] {X : Finset (Sym2 V)} {S A T U W : Finset V}

theorem degree_full {v : V} (hv : v ∈ S) (h : #S ≤ #(holes X S v) + 1) :
    holes X S v = S.erase v := by
  apply eq_of_subset_of_card_le (filter_subset _ _)
  change #(S.erase v) ≤ #(holes X S v)
  rw [card_erase_of_mem hv]
  omega

theorem dense_marks {q : ℕ} (ha : A ⊆ U) (hc : #A ≤ 2) (hq : 3 ≤ q) (ht : q ≤ #U)
    (hd : tri #U + 3 ≤ ec X U + #U) :
    ∃ P, A ⊆ P ∧ P ⊆ U ∧ #P = q ∧
      ∀ v ∈ P, 2 ≤ #(holes X P v) ∨ (v ∈ A ∧ 1 ≤ #(holes X P v)) := by
  induction U using Finset.strongInductionOn with
  | _ U ih =>
    rcases eq_or_lt_of_le ht with he | he
    · refine ⟨U, ha, Subset.rfl, he.symm, fun v hv => Or.inl ?_⟩
      have hm := ec_cap X (U.erase v)
      have hm' := ec_erase X hv
      have heq : #(U.erase v) + 1 = #U := by rw [card_erase_of_mem hv]; omega
      have hn := tri_step #(U.erase v)
      rw [heq] at hn
      omega
    by_cases hbad : ∃ v ∈ U, v ∉ A ∧ #(holes X U v) + 1 < #U
    · obtain ⟨v, hv, hva, hδ⟩ := hbad
      have hs : A ⊆ U.erase v := subset_erase.mpr ⟨ha, hva⟩
      have heq : #(U.erase v) + 1 = #U := by rw [card_erase_of_mem hv]; omega
      have hm := ec_erase X hv
      have hn := tri_step #(U.erase v)
      rw [heq] at hn
      obtain ⟨P, hp, hu, hP, hP'⟩ := ih (U.erase v) (erase_ssubset hv) hs (by omega) (by omega)
      exact ⟨P, hp, hu.trans (erase_subset _ _), hP, hP'⟩
    push Not at hbad
    obtain ⟨P, hA, hP, hp⟩ := exists_subsuperset_card_eq ha (by omega : #A ≤ q) he.le
    have full (v) (hv : v ∈ P) (hn : v ∉ A) : P.erase v ⊆ holes X P v := by
      intro w hw
      obtain ⟨hne, hw⟩ := mem_erase.mp hw
      have he' : w ∈ holes X U v := by
        rw [degree_full (hP hv) (hbad v (hP hv) hn)]
        exact mem_erase.mpr ⟨hne, hP hw⟩
      exact (mem_holes X).mpr ⟨hw, ((mem_holes X).mp he').2⟩
    refine ⟨P, hA, hP, hp, fun v hv => ?_⟩
    by_cases hm : v ∈ A
    · have hn : ¬P ⊆ A := fun hs => by have := card_le_card hs; omega
      obtain ⟨w, hw, hw'⟩ := not_subset.mp hn
      have hne : v ≠ w := fun h => hw' (h ▸ hm)
      have he' := full w hw hw' (mem_erase.mpr ⟨hne, hv⟩)
      exact Or.inr ⟨hm, card_pos.mpr ⟨w, flip hw he'⟩⟩
    · have hm' := card_le_card (full v hv hm)
      rw [card_erase_of_mem hv] at hm'
      exact Or.inl (by omega)

theorem Minimal.marks (h : Minimal X U W) (h₁ : ∀ v ∈ W, #(holes X U v) ≤ 1) :
    ∃ A ⊆ U, #A ≤ 2 ∧ #W < ec X W + cut X W A ∧ ∀ v ∈ A, 1 ≤ #(holes X W v) := by
  let m := min 2 (cut X W U)
  have hm : m ≤ #(attached X W U) := by
    rw [attached_card h₁]
    exact min_le_right _ _
  obtain ⟨B, hb, hc⟩ := exists_subset_card_eq hm
  let A := B.biUnion (holes X U)
  have has (v) (hv : v ∈ B) : 1 ≤ #(holes X A v) := by
    have hpos := (mem_filter.mp (hb hv)).2
    obtain ⟨w, hw⟩ := card_pos.mp hpos
    exact card_pos.mpr ⟨w, (mem_holes _).mpr
      ⟨mem_biUnion.mpr ⟨v, hv, hw⟩, ((mem_holes _).mp hw).2⟩⟩
  have hw : B ⊆ W := hb.trans (filter_subset _ _)
  have hs : A ⊆ U := by
    intro v hv
    obtain ⟨w, _, he⟩ := mem_biUnion.mp hv
    exact holes_sub X _ _ he
  have hsize : #A ≤ #B := by
    calc
      _ ≤ ∑ v ∈ B, #(holes X U v) := card_biUnion_le
      _ ≤ ∑ _ ∈ B, (1 : ℕ) := sum_le_sum (fun _ h => h₁ _ (hw h))
      _ = _ := by simp
  have hlo : #B ≤ cut X W A := by
    calc
      _ = ∑ _ ∈ B, (1 : ℕ) := by simp
      _ ≤ cut X B A := sum_le_sum has
      _ ≤ cut X W A := cut_le X hw Subset.rfl
  refine ⟨A, hs, hsize.trans (hc.trans_le (min_le_left _ _)), ?_, ?_⟩
  · have := h.internal
    have hh := h.1
    unfold m at hc
    omega
  · intro v hv
    obtain ⟨w, hw', he⟩ := mem_biUnion.mp hv
    exact card_pos.mpr ⟨w, flip (hw hw') he⟩

theorem Minimal.fill (h : Minimal X U W) (hd : Disjoint U W)
    (h₁ : ∀ v ∈ W, #(holes X U v) ≤ 1)
    (hu : tri #U + 3 ≤ ec X U + #U) {q : ℕ} (hq : 3 ≤ q) (ht : q ≤ #U) :
    ∃ P ⊆ U, #P = q ∧ Supported X (P ∪ W) := by
  obtain ⟨A, ha, hc, he, hA⟩ := h.marks h₁
  obtain ⟨P, hap, hp, hq', hm⟩ := dense_marks ha hc hq ht hu
  refine ⟨P, hp, hq', fun v hv => ?_⟩
  rw [hole_union X _ (Disjoint.mono_left hp hd)]
  rcases mem_union.mp hv with hv | hv
  · rcases hm v hv with hh | ⟨hv, hh⟩
    · omega
    · have := hA v hv
      omega
  · have := h.deg ha he v hv
    have := card_le_card (holes_mono X hap v)
    omega

end Conjectures.Erdos614.Band

/-! ### Pairs of adjacent attached vertices -/

namespace Conjectures.Erdos614.Band

variable {V : Type} [DecidableEq V] {X : Finset (Sym2 V)} {S A T U W : Finset V}

theorem gap_pair (h : 0 < ec X A) :
    ∃ W ⊆ A, #W = 2 ∧ 0 < ec X W := by
  obtain ⟨e, he⟩ := card_pos.mp h
  induction e using Sym2.inductionOn with
  | _ v w =>
    obtain ⟨hp, hn⟩ := mem_sdiff.mp he
    obtain ⟨hv, hw, hne⟩ := mem_pairs.mp hp
    refine ⟨{v,w}, insert_subset hv (singleton_subset_iff.mpr hw), by simp [hne], ?_⟩
    exact card_pos.mpr ⟨s(v,w), mem_sdiff.mpr ⟨mem_pairs.mpr ⟨by simp, by simp, hne⟩, hn⟩⟩

theorem gap_cost (ha : A ⊆ S) (hz : ec X A = 0) : ec X S + tri #A ≤ tri #S := by
  have hax : pairs A ⊆ X := sdiff_eq_empty_iff_subset.mp (card_eq_zero.mp hz)
  have hd : Disjoint (pairs S \ X) (pairs A) :=
    disjoint_left.mpr fun _ ht hu => (mem_sdiff.mp ht).2 (hax hu)
  rw [← pair_count, ← pair_count, ec, ← card_union_of_disjoint hd]
  exact card_le_card (union_subset sdiff_subset (pairs_mono ha))

theorem triangle_six (hu : #U = 6) (he : 10 ≤ ec X U) :
    ∃ A ⊆ U, #A = 3 ∧ Supported X A := by
  have hd : ∃ v ∈ U, 4 ≤ #(holes X U v) := by
    by_contra! hs
    have hm : cut X U U ≤ ∑ _ ∈ U, (3 : ℕ) := sum_le_sum fun v hv => Nat.le_of_lt_succ (hs v hv)
    rw [twice_ec, sum_const, smul_eq_mul, hu] at hm
    omega
  obtain ⟨v, hv, hdv⟩ := hd
  have hp : 0 < ec X (holes X U v) := by
    by_contra! hz
    have hh := gap_cost (holes_sub X U v) (Nat.eq_zero_of_le_zero hz)
    rw [hu, show tri 6 = 15 from rfl] at hh
    have hm := tri_up hdv
    rw [show tri 4 = 6 from rfl] at hm
    omega
  obtain ⟨W, hw, hwc, hp'⟩ := gap_pair hp
  have hn : v ∉ W := fun h => ((mem_holes X).mp (hw h)).2.1 rfl
  have hh : W ⊆ holes X W v := by
    intro w hm
    exact (mem_holes X).mpr ⟨hm, ((mem_holes X).mp (hw hm)).2⟩
  refine ⟨insert v W, insert_subset hv (hw.trans (holes_sub _ _ _)),
    by rw [card_insert_of_notMem hn, hwc], ?_⟩
  have he' := ec_insert X hn
  have hc := card_le_card hh
  have hs := card_insert_of_notMem hn
  intro x hx
  have hb := ec_erase X hx
  have hm := ec_cap X ((insert v W).erase x)
  rw [card_erase_of_mem hx, hs, hwc, show tri (2 + 1 - 1) = 1 from rfl] at hm
  omega

theorem Minimal.size (h : Minimal X U W) (h₁ : ∀ v ∈ W, #(holes X U v) ≤ 1) :
    2 ≤ #W := by
  have hp := h.1
  have h₂ := cut_card h₁
  have h₃ := ec_cap X W
  by_contra! he
  have hh := tri_up (show #W ≤ 1 by omega)
  rw [show tri 1 = 0 by rfl] at hh
  omega

theorem Largest.no_links (h : Largest X S U) (h4 : 4 ≤ #U)
    (hcase : tri #U + 3 ≤ ec X U + #U ∨
      ∀ Z ⊆ S, #Z = #U+2 → ¬ Supported X Z) :
    ec X (S \ U) + tri (cut X (S \ U) U) ≤ tri #(S \ U) := by
  let A := attached X (S \ U) U
  have ha : A ⊆ S \ U := filter_subset _ _
  rw [← attached_card h.outer]
  apply gap_cost ha
  by_contra! hn
  obtain ⟨W, hw, hc, he⟩ := gap_pair (Nat.pos_of_ne_zero hn)
  have hs := hw.trans ha
  have ho : ∀ v ∈ W, #(holes X U v) ≤ 1 := fun _ h' => h.outer _ (hs h')
  have eq : cut X W U = #W := by
    rw [← attached_card ho]
    have heq : attached X W U = W := filter_true_of_mem (fun _ h => (mem_filter.mp (hw h)).2)
    rw [heq]
  have hm : Minimal X U W := by
    refine ⟨by omega, ?_⟩
    intro T ht hl
    have hec := ec_cap X T
    have ht' := tri_up (show #T ≤ 1 by omega)
    rw [show tri 1 = 0 by rfl] at ht'
    have hc' := cut_card (fun v hv => ho v (ht hv))
    omega
  have hd : Disjoint U W := disjoint_left.mpr fun _ hu hv => (mem_sdiff.mp (hs hv)).2 hu
  have hu := union_subset h.sub (hs.trans sdiff_subset)
  have hp := supports_both h.rich.full hd (hm.deg Subset.rfl hm.1)
  have heq := card_union_of_disjoint hd
  rcases hcase with he' | hu'
  · obtain ⟨P, hpu, hpc, hpt⟩ := hm.fill hd ho he' (q := #U - 1) (by omega) (by omega)
    have hrc : Rich X (U ∪ W) := by
      refine ⟨Or.inr (by omega), ?_⟩
      intro j hj hj'
      by_cases hle : j ≤ #U
      · obtain ⟨T, ht, hct, hst⟩ := h.rich.2 _ hj hle
        exact ⟨T, ht.trans subset_union_left, hct, hst⟩
      by_cases heq' : j = #U + 1
      · refine ⟨P ∪ W, union_subset_union hpu Subset.rfl, ?_, hpt⟩
        rw [card_union_of_disjoint (Disjoint.mono_left hpu hd)]
        omega
      exact ⟨U ∪ W, Subset.rfl, by omega, hp⟩
    have := h.bound _ hu hrc
    omega
  · exact hu' _ hu (by omega) hp

end Conjectures.Erdos614.Band
