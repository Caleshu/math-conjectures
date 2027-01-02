/-
Erdős 614 • The complement bound
Tanmay Patil with Codex. See README.md for the proof and prior work.
-/
import Conjectures.Erdos614ERSSBand.Attachments

open Finset

/-! ### A recurrence for blocks of order at most six -/

namespace Conjectures.Erdos614.Band

-- In each row h the entry at v bounds the number of edges of a graph on v
-- vertices whose largest block has order at most h. Only h=3,4,5,6 are used.
def cap (h v : ℕ) : ℕ :=
  if 20 ≤ v then (v*(v+6)-1)/8
  else if h ≤ 3 then min (tri v) (v*(v+8)/10)
  else if h = 4 then [0,0,1,3,6,7,8,10,14,16,18,21,26,29,32,36,42,46,50,55][v]?.getD 0
  else if h = 5 then [0,0,1,3,6,10,11,12,14,17,22,24,26,29,33,39,42,46,50,55][v]?.getD 0
  else [0,0,1,3,6,10,15,16,17,19,22,24,30,32,34,39,42,46,51,55][v]?.getD 0

theorem cap_up {g h n : ℕ} (hg : 3 ≤ g) (hgh : g ≤ h) (hh : h ≤ 6) :
    cap g n ≤ cap h n := by
  by_cases hn : 20 ≤ n
  · simp [cap, hn]
  have ht : ∀ i : Fin 20, cap 3 i ≤ cap 4 i ∧ cap 4 i ≤ cap 5 i ∧ cap 5 i ≤ cap 6 i := by
    decide +kernel
  have hn' := ht ⟨n, by omega⟩
  change cap 3 n ≤ cap 4 n ∧ cap 4 n ≤ cap 5 n ∧ cap 5 n ≤ cap 6 n at hn'
  have : g = 3 ∨ g = 4 ∨ g = 5 ∨ g = 6 := by omega
  have ht' : h = 3 ∨ h = 4 ∨ h = 5 ∨ h = 6 := by omega
  rcases this with rfl|rfl|rfl|rfl <;> rcases ht' with rfl|rfl|rfl|rfl <;> omega

theorem cap_base {n e : ℕ} (h₁ : e ≤ tri n) (h₂ : 10 * e ≤ n * (n+8)) :
    e ≤ cap 3 n := by
  by_cases hn : 20 ≤ n
  · have : 8*e < n*(n+6) := by nlinarith
    simp only [cap, ite_eq_left hn]
    omega
  · simp only [cap, ite_eq_right hn, le_refl, ite_true]
    exact le_min h₁ (by omega)

theorem cap_lt {u n : ℕ} (hl : 3 ≤ u) (hu : u ≤ 6) (hn : 14 ≤ n) :
    8 * cap u n < n * (n+6) := by
  have hh := cap_up (n := n) hl hu le_rfl
  suffices 8 * cap 6 n < n * (n+6) by omega
  by_cases he : 20 ≤ n
  · simp only [cap, ite_eq_left he]
    have : 0 < n*(n+6) := Nat.mul_pos (by omega) (by omega)
    omega
  · have ht : ∀ i : Fin 20, 14 ≤ i.val → 8 * cap 6 i < i.val * (i.val+6) := by decide +kernel
    exact ht ⟨n, by omega⟩ hn

abbrev law (u a : ℕ) : Prop :=
  let D := cap u a
  let E := if u = 6 then cap 3 a else D
  let C := cap u (u+a)
  (u = 6 → 9 + a + D ≤ C) ∧
  (tri u - (u-2) + a + E ≤ C) ∧
  ∀ j ∈ range (a+1), tri u + j + min E (tri a - tri j) ≤ C

set_option maxHeartbeats 3000000 in
theorem laws {u a : ℕ} (h₄ : 4 ≤ u) (h₆ : u ≤ 6) (ha : u+a < 20) : law u a := by
  have t₄ : ∀ i : Fin 16, law 4 i := by decide +kernel
  have t₅ : ∀ i : Fin 15, law 5 i := by decide +kernel
  have t₆ : ∀ i : Fin 14, law 6 i := by decide +kernel
  rcases show u = 4 ∨ u = 5 ∨ u = 6 by omega with rfl|rfl|rfl
  · exact t₄ ⟨a, by omega⟩
  · exact t₅ ⟨a, by omega⟩
  · exact t₆ ⟨a, by omega⟩

theorem cap_step {u a c d e : ℕ} (h₄ : 4 ≤ u) (h₆ : u ≤ 6)
    (hd : d ≤ tri u) (hc : c ≤ a) (he : e ≤ cap u a)
    (htri : u = 6 → 10 ≤ d → e ≤ cap 3 a)
    (hind : tri u + 3 ≤ d + u → e + tri c ≤ tri a) :
    d + e + c ≤ cap u (u+a) := by
  by_cases hbig : 20 ≤ u+a
  · have ht := cap_lt (by omega : 3 ≤ u) h₆ (by omega : 14 ≤ a)
    have he' : 8*e < a*(a+6) := by omega
    simp only [cap, ite_eq_left hbig]
    rcases show u = 4 ∨ u = 5 ∨ u = 6 by omega with rfl|rfl|rfl
    · rw [show tri 4 = 6 from rfl] at hd hind
      by_cases hmax : d = 6 ∧ c = a
      · have hh := hind (by omega)
        rw [hmax.2] at hh
        have hh' : 8*(d+e+c) < (4+a)*(4+a+6) := by nlinarith
        omega
      have hm : d + c ≤ 5+a := by omega
      have hh' : 8*(d+e+c) < (4+a)*(4+a+6) := by nlinarith
      omega
    · rw [show tri 5 = 10 from rfl] at hd
      have hh' : 8*(d+e+c) < (5+a)*(5+a+6) := by nlinarith
      omega
    · rw [show tri 6 = 15 from rfl] at hd
      have hh' : 8*(d+e+c) < (6+a)*(6+a+6) := by nlinarith
      omega
  have hl := laws h₄ h₆ (by omega : u+a < 20)
  by_cases hex : u = 6 ∧ d ≤ 9
  · have := hl.1 hex.1
    omega
  let E := if u = 6 then cap 3 a else cap u a
  have hE : e ≤ E := by
    unfold E
    split
    · next hu => exact htri hu (by omega)
    · exact he
  by_cases hh : tri u + 3 ≤ d + u
  · have hm : tri u + c + min E (tri a - tri c) ≤ cap u (u+a) :=
      hl.2.2 c (mem_range.mpr (by omega))
    have := hind hh
    omega
  have hm : tri u - (u-2) + a + E ≤ cap u (u+a) := hl.2.1
  omega

theorem target {n r : ℕ} (hr : r + 1 ≤ n) (hn : n + 2 ≤ 2*r) :
    n*(n+6) ≤ 8*(tri r + n - r + 1) := by
  have ht := tri_twice r
  have h : tri r + n - r + r = tri r + n := by omega
  have hq : 2*r+n-4+4 = 2*r+n := by omega
  nlinarith only [ht, h, Nat.mul_le_mul_right (2*r+n-4) hn,
    congrArg (fun a => a*(n+2)) hq, congrArg (fun a => a*(2*r)) hq]

set_option maxHeartbeats 3000000 in
theorem cap_goal {n r u : ℕ} (hr : r + 1 ≤ n) (hn : n + 2 ≤ 2*r)
    (h₄ : 4 ≤ u) (h₆ : u ≤ 6) (hs : u+2 ≤ r) :
    cap u n < tri r + n - r + 1 := by
  by_cases hb : 14 ≤ n
  · have := cap_lt (by omega : 3 ≤ u) h₆ hb
    have := target hr hn
    omega
  have hc : ∀ v r : Fin 14, r.val + 1 ≤ v.val → v.val + 2 ≤ 2*r.val → 6 ≤ r.val →
      cap (min 6 (r.val-2)) v.val < tri r.val + v.val - r.val + 1 := by decide +kernel
  have hm := cap_up (n := n) (by omega : 3 ≤ u) (by omega : u ≤ min 6 (r-2)) (by omega)
  exact hm.trans_lt (hc ⟨n,by omega⟩ ⟨r,by omega⟩ hr hn (by change 6 ≤ r; omega))

end Conjectures.Erdos614.Band

/-! ### Small blocks and the two largest orders -/

namespace Conjectures.Erdos614.Band
variable {V : Type} [DecidableEq V] {X : Finset (Sym2 V)} {S U : Finset V}

theorem expand (X : Finset (Sym2 V)) (h : U ⊆ S) :
    ec X S = ec X U + ec X (S \ U) + cut X (S \ U) U := by
  have h' := ec_union X (show Disjoint (S \ U) U from disjoint_sdiff_self_left)
  rw [sdiff_union_of_subset h, add_comm (ec X (S \ U))] at h'
  exact h'

theorem NoFour.cap (hf : NoFour X S) : ec X S ≤ Conjectures.Erdos614.Band.cap 3 #S :=
  cap_base (ec_cap X S) hf.bound3

theorem short_blocks (S : Finset V) (X : Finset (Sym2 V)) :
    ∀ h : ℕ, 3 ≤ h → h ≤ 6 → (∀ T ⊆ S, Rich X T → #T ≤ h) → ec X S ≤ cap h #S := by
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    intro h hl hh hb
    obtain ⟨U, hu⟩ := exists_largest X S
    by_cases hn : #U < 4
    · have hf := no_four_of_small (X := X) (S := S)
        (fun T ht hr => (hu.bound _ ht hr).trans (by omega))
      exact hf.cap.trans (cap_up le_rfl hl hh)
    have ht := hb _ hu.sub hu.rich
    have he := ih (S \ U) (Finset.sdiff_ssubset hu.sub (card_pos.mp (by omega)))
      #U (by omega) (by omega) (fun T ht hr => hu.bound T (ht.trans sdiff_subset) hr)
    have htri (h6 : #U = 6) (h10 : 10 ≤ ec X U) : ec X (S \ U) ≤ cap 3 #(S \ U) :=
      (hu.no_four_triangle h6.ge (triangle_six h6 h10)).cap
    have hstep := cap_step (u := #U) (by omega) (by omega) (ec_cap X U)
      hu.attachments he htri (fun hd => hu.no_links (by omega) (Or.inl hd))
    rw [add_comm #U, card_sdiff_add_card_eq_card hu.sub, ← expand X hu.sub] at hstep
    exact hstep.trans (cap_up (by omega) ht hh)

theorem no_support {k : ℕ} (h : Good X k) (hs : #S = k+2) : ¬ Supported X S := by
  intro ht
  obtain ⟨v, hv, hn⟩ := h S hs
  have := ht v hv
  omega

theorem no_union {k : ℕ} (hg : Good X k) (h : Rich X U)
    (hd : Disjoint U S) (hl : #S + 4 ≤ k+2) (hu : k+2 ≤ #S + #U) : ¬Supported X S := by
  intro hs
  obtain ⟨A, ha, hc, ht⟩ := h.2 (k+2-#S) (by omega) (by omega)
  have he := card_union_of_disjoint (Disjoint.mono_left ha hd)
  exact no_support hg (show #(A ∪ S) = k+2 by omega) (ht.union hs)

theorem Largest.weak_case (h : Largest X S U) {k : ℕ} (hg : Good X k)
    (h₄ : 4 ≤ #U) (he : k+1 = #U+1) (hs : #S+2 ≤ 2*(k+1)) :
    ec X S < tri (k+1) + #S - (k+1) + 1 := by
  have hn : ec X (S \ U) + tri (cut X (S \ U) U) ≤ tri #(S \ U) :=
    h.no_links h₄ (Or.inr (fun Z _ hz => no_support hg (by omega)))
  have ht : Thin X (S \ U) (#U-2) := by
    intro W hw hp hw' hsup
    have h3 := hsup.size hp
    have hd : Disjoint U W := disjoint_left.mpr fun _ ha hb => (mem_sdiff.mp (hw hb)).2 ha
    exact no_union hg h.rich hd (by omega) (by omega) hsup
  have hc := card_sdiff_add_card_eq_card h.sub
  have hlim : #(S \ U) ≤ #U := by omega
  have hb := ec_cap X U
  have hm := tri_up hlim
  have hcut := h.attachments
  have hstep := tri_step #U
  have hc' : tri (k+1) = #U + tri #U := by rw [he, tri_step]
  have hn' : cut X (S \ U) U ≤ tri (cut X (S \ U) U) + 1 := by
    have hh := tri_twice (cut X (S \ U) U)
    by_cases hc'' : cut X (S \ U) U ≤ 1
    · omega
    nlinarith
  rw [expand X h.sub]
  by_cases hu : #U = 4
  · rw [hu, show tri 4 = 6 from rfl] at hm
    by_cases ha : #(S \ U) = 4
    · omega
    have h3 : #(S \ U) ≤ 3 := by omega
    have htri : tri #(S \ U) ≤ #(S \ U) := by nlinarith [tri_twice #(S \ U)]
    omega
  have hu5 : 5 ≤ #U := by omega
  have bound : ec X (S \ U) ≤ #U + 1 := by
    by_cases hh : #U-2 ≤ #(S \ U)
    · have ha := ht.average (by omega) hh
      have he' : #(S \ U)^2 + #U ≤ #U^2 + #(S \ U) := by
        nlinarith
      by_contra! hbad
      have hmul := Nat.mul_le_mul_left (#U-2) (show #U+2 ≤ ec X (S \ U) by omega)
      have hid : #U-2+2 = #U := by omega
      nlinarith [congrArg (fun z => z * (#U+2)) hid]
    · have hh' := ht.weak (by omega) (by omega)
      omega
  by_contra! hbad
  have hc1 : #(S \ U) ≤ cut X (S \ U) U + 1 := by omega
  have hi := tri_up hc1
  rw [tri_step] at hi
  by_cases hh : cut X (S \ U) U = #(S \ U)
  · rw [hh] at hn
    omega
  omega

theorem Largest.full_case (h : Largest X S U) {k : ℕ} (hg : Good X k)
    (h₄ : 4 ≤ #U) (he : k+1 = #U) (hs : #S+2 ≤ 2*(k+1)) :
    ec X S < tri (k+1) + #S - (k+1) + 1 := by
  have hc := card_sdiff_add_card_eq_card h.sub
  have ht : Thin X (S \ U) (#U-3) := by
    intro W hw hp hl
    exact h.no_small (l := 4) le_rfl h.rich.2 hw hp (by omega)
  have hb : ec X (S \ U) ≤ #(S \ U) := by
    by_cases hu : #U = 4
    · have hle : #(S \ U) ≤ 2 := by omega
      have htc := tri_twice #(S \ U)
      have := ec_cap X (S \ U)
      nlinarith
    · exact ht.weak (by omega) (by omega)
  have h₁ := h.attachments
  have h₂ := ec_cap X U
  rw [expand X h.sub, he]
  by_contra! hbad
  obtain ⟨W, hw, hW⟩ := shrink
    (show #(S \ U) < ec X (S \ U) + cut X (S \ U) U by omega)
  have ho := fun v (hv : v ∈ W) => h.outer v (hw hv)
  have h₂' := hW.size ho
  have hd : Disjoint U W := disjoint_left.mpr fun _ ha hb => (mem_sdiff.mp (hw hb)).2 ha
  have hle := card_le_card hw
  obtain ⟨P, hp, hf, hpw⟩ := hW.fill hd ho (by omega) (q := k+2-#W) (by omega) (by omega)
  have heq := card_union_of_disjoint (Disjoint.mono_left hp hd)
  exact no_support hg (show #(P ∪ W) = k+2 by omega) hpw

end Conjectures.Erdos614.Band

/-! ### The remaining block orders -/

namespace Conjectures.Erdos614.Band

variable {V : Type} [DecidableEq V] {X : Finset (Sym2 V)} {S U : Finset V}

theorem Thin.padded {t a : ℕ} (ht : Thin X S t) (hl : 2 ≤ t) (ha : t ≤ a)
    (hs : #S ≤ a) : t * ec X S + a ≤ a^2 := by
  by_cases hh : t ≤ #S
  · have h := ht.average hl hh
    nlinarith
  have hc := ht.weak hl (by omega)
  have hle : ec X S + 1 ≤ a := by omega
  nlinarith [Nat.mul_le_mul ha hle]

theorem exterior_gap {u x a e : ℕ} (hu : 7 ≤ u) (hx : 2 ≤ x)
    (ha : a+2 ≤ u+2*x) (hl : x*(2*u+x)+2 ≤ 2*e+3*x)
    (hc : 18*e ≤ a*(a+24))
    (hd : x+3 ≤ u → ∀ t b, t+3 = u+x → b+2 = u+2*x → t*e + b ≤ b^2) : False := by
  by_cases h : x+3 ≤ u
  · obtain ⟨y, rfl⟩ := Nat.exists_eq_add_of_le hu
    obtain ⟨z, rfl⟩ := Nat.exists_eq_add_of_le hx
    have hm := hd h (6+y+z) (9+y+2*z) (by omega) (by omega)
    have he := Nat.mul_le_mul_left (6+y+z) hl
    have hp := Nat.zero_le (18*y + 50*z + 2*y^2 + 23*y*z + 13*z^2 +
      2*y^2*z + 3*y*z^2 + z^3)
    nlinarith only [hp, he, hm]
  have hle : a ≤ 3*x := by omega
  have hh : a*(a+24) ≤ 3*x*(3*x+24) := Nat.mul_le_mul hle (by omega)
  nlinarith [Nat.mul_le_mul_left x hu]

theorem Largest.large_case (h : Largest X S U) {k x : ℕ} (hg : Good X k)
    (hu : 7 ≤ #U) (hx : 2 ≤ x) (he : k+1 = #U+x) (hs : #S+2 ≤ 2*(k+1)) :
    ec X S < tri (k+1) + #S - (k+1) + 1 := by
  have ha := card_sdiff_add_card_eq_card h.sub
  have hb := h.attachments
  have hc := ec_cap X U
  rw [expand X h.sub]
  by_contra! hbad
  have hl : x*(2*#U+x)+2 ≤ 2*ec X (S \ U)+3*x := by
    have hle : tri (k+1) + #S + 1 ≤ ec X U + ec X (S \ U) + cut X (S \ U) U + (k+1) :=
      by omega
    nlinarith [tri_twice (k+1), tri_twice #U, congrArg (· ^ 2) he]
  apply exterior_gap hu hx (by omega : #(S \ U)+2 ≤ #U+2*x) hl (h.no_four hu).bound5
  intro hxs t b ht hb'
  have thin : Thin X (S \ U) t := by
    intro W hw hp hl'
    by_cases hsmall : #W + 4 ≤ #U + 1
    · exact h.no_small (l := 4) le_rfl h.rich.2 hw hp (by omega)
    have hd : Disjoint U W := disjoint_left.mpr fun _ ha he => (mem_sdiff.mp (hw he)).2 ha
    exact no_union hg h.rich hd (by omega) (by omega)
  exact thin.padded (by omega) (by omega) (by omega)

theorem upper_complement {k : ℕ} (hg : Good X k) (hlo : k+2 ≤ #S) (hhi : #S ≤ 2*k) :
    ec X S ≤ tri (k+1) + #S - (k+1) := by
  obtain ⟨U, h⟩ := exists_largest X S
  have hr : #U ≤ k+1 := by
    by_contra! hn
    obtain ⟨T, _, ht, hs⟩ := h.rich.2 (k+2) (by omega) (by omega)
    exact no_support hg ht hs
  by_cases h₄ : 4 ≤ #U
  · by_cases he : k+1 = #U
    · exact Nat.le_of_lt_succ (h.full_case hg h₄ he (by omega))
    by_cases h₁ : k+1 = #U+1
    · exact Nat.le_of_lt_succ (h.weak_case hg h₄ h₁ (by omega))
    by_cases h₆ : #U ≤ 6
    · have hc := short_blocks S X #U (by omega) h₆ h.bound
      have hd := cap_goal (n := #S) (r := k+1) (by omega) (by omega) h₄ h₆ (by omega)
      omega
    let x := k+1-#U
    exact Nat.le_of_lt_succ (h.large_case (x := x) hg (by omega)
      (by unfold x; omega) (by unfold x; omega) (by omega))
  have hc := (no_four_of_small (X := X) (S := S)
    (fun T ht hr => (h.bound T ht hr).trans (by omega))).bound3
  have hn := target (n := #S) (r := k+1) (by omega) (by omega)
  have hp : 4 ≤ #S := by omega
  nlinarith

end Conjectures.Erdos614.Band
