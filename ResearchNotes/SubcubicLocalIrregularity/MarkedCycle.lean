import Init

/-!
Kernel-checked certificate for the unbounded cycle lemma. No native decision.
Only Lean's standard library is used. Degrees are ordinary natural numbers.
State i has color i / 3 (red 0, blue 1, green 2) and degree 1 + i % 3.
Each letter attaches either no edge, a red mark, or an edge with the
specified child degree in either blue or green. A word lists the cycle
vertices after the root in walk order, with the root omitted.
-/
namespace CycleCertificate

abbrev State := Fin 9
def color (s : State) : Nat := s.val / 3
def degree (s : State) : Nat := 1 + s.val % 3

inductive Side where
  | empty
  | mark
  | child (k : Fin 3)  -- degree k+1

def letters : List Side :=
  .empty :: .mark :: (List.finRange 3).map Side.child

theorem mem_letters (x : Side) : x ∈ letters := by
  cases x <;> simp [letters]

/-- Each alternative gives the list of additional incidences (color, exterior degree). -/
def alternatives : Side → List (List (Nat × Nat))
  | .empty => [[]]
  | .mark => [[(0,3)]]
  | .child k => [[(1,k.val+1)], [(2,k.val+1)]]

/-- Input a is reported by the preceding vertex, output b by this vertex. -/
def permits (x : Side) (a b : State) : Bool :=
  (alternatives x).any fun side =>
    let w := color a :: color b :: side.map Prod.fst
    (w.count (color a) != degree a) &&
    (w.count (color b) == degree b) &&
    side.all (fun z => w.count z.1 != z.2)

/-- Both boundary states here are reported OUTSIDE the processed path.
    At the root test agreement with both actual local multiplicities. -/
def closes (a b : State) (d : Nat) : Bool :=
  let w := [color a, color b, 1]
  (w.count (color a) == degree a) &&
  (w.count (color b) == degree b) && (w.count 1 == d)

def joins (a b : State) : Bool :=
  color a == color b && degree a != degree b

def Walk : List Side → State → State → Prop
  | [], a, b => joins a b = true
  | x :: xs, a, b => ∃ u, permits x a u = true ∧ Walk xs u b

def Offers (xs : List Side) (d : Nat) : Prop :=
  ∃ a b, Walk xs a b ∧ closes a b d = true

/- Use one unsigned mask per row of a Boolean matrix. -/
abbrev Mat := List Nat
def row (p : Mat) (a : State) : Nat := (p[a.val]?).getD 0
def entry (p : Mat) (a b : State) : Bool := (row p a).testBit b.val

def tab (f : State → Nat) : Mat := (List.finRange 9).map f

def accum (f : State → Nat) : List State → Nat
 | [] => 0
 | x::xs => f x ||| accum f xs

def empty : Mat := tab fun a =>
  accum (fun b => 2 ^ b.val) ((List.finRange 9).filter (joins a))

def prepend (x : Side) (p : Mat) : Mat := tab fun a =>
  accum (row p) ((List.finRange 9).filter (permits x a))

def evaluate : List Side → Mat
  | [] => empty
  | x :: xs => prepend x (evaluate xs)

def covers (small big : Mat) : Bool :=
  (List.finRange 9).all fun a => (row small a &&& row big a) == row small a

def closers (d : Nat) : List (State × State) :=
  (List.finRange 9).flatMap fun a =>
    ((List.finRange 9).filter fun b => closes a b d).map (fun b => (a,b))

def offer (p : Mat) (d : Nat) : Bool :=
  (closers d).any fun ab => entry p ab.1 ab.2
def one (p : Mat) : Bool := [1,2,3].any (offer p)
def two (p : Mat) : Bool :=
  [1,2,3].any fun i => offer p i && [1,2,3].any fun j => (i != j) && offer p j

def code : Side → Nat
 | .empty => 0
 | .mark => 1
 | .child d => d.val+2


theorem row_tab (f : State → Nat) (a : State) : row (tab f) a = f a := by
  unfold tab row
  have h : a.val < (List.finRange 9).length := by simp
  rw [List.getElem?_map, List.getElem?_eq_getElem h]
  simp

theorem accum_iff (f : State → Nat) (zs : List State) (b : State) :
    (accum f zs).testBit b.val = true ↔ ∃ u ∈ zs, (f u).testBit b.val = true := by
  induction zs with
  | nil => simp [accum]
  | cons z more ih => simp [accum, Nat.testBit_or, ih]

theorem init_iff (a b : State) : entry empty a b = true ↔ joins a b = true := by
  rw [entry, empty, row_tab, accum_iff]
  simp [Nat.testBit_two_pow, Fin.val_inj]

theorem next_iff (p : Mat) (x : Side) (a b : State) :
    entry (prepend x p) a b = true ↔
      ∃ u, permits x a u = true ∧ entry p u b = true := by
  rw [entry, prepend, row_tab, accum_iff]
  simp [entry]

theorem walk_iff (xs : List Side) (a b : State) :
    entry (evaluate xs) a b = true ↔ Walk xs a b := by
  induction xs generalizing a b with
  | nil => simp [Walk, evaluate, init_iff]
  | cons x xs ih => simp [Walk, evaluate, next_iff, ih]

theorem offer_iff (p : Mat) (d : Nat) :
    offer p d = true ↔ ∃ a b, entry p a b = true ∧ closes a b d = true := by
  simp only [offer, closers, List.any_flatMap, List.any_map]
  simp [List.any_eq_true, and_comm]

theorem included {p q : Mat} (h : covers p q = true) (a b : State)
    (ha : entry p a b = true) : entry q a b = true := by
  have he := List.all_eq_true.mp h a (List.mem_finRange a)
  have bits := congrArg (fun z : Nat => z.testBit b.val) (beq_iff_eq.mp he)
  unfold entry at *
  simp [Nat.testBit_and, ha] at bits
  exact bits
/- The table is untrusted data. Each record gives nine row masks and
    five indices of witnesses for prepending each possible letter. -/
abbrev Record := Mat × List Nat

def cert : List Record := [
  ([360,0,360,53,40,61,389,320,453], [6,2,28,7,36]),
  ([360,0,360,389,320,453,53,40,61], [8,3,29,9,35]),
  ([437,0,437,40,389,429,320,53,373], [5,1,52,17,57]),
  ([437,0,437,320,53,373,40,389,429], [4,0,53,16,56]),
  ([0,360,360,53,445,445,389,501,501], [48,2,5,0,1]),
  ([0,360,360,389,501,501,53,445,445], [22,3,4,1,0]),
  ([0,437,437,40,493,493,320,381,381], [26,1,8,2,3]),
  ([0,437,437,61,381,360,453,493,360], [2,2,6,25,2]),
  ([0,437,437,320,381,381,40,493,493], [25,0,6,3,2]),
  ([0,437,437,453,493,360,61,381,360], [3,2,7,26,3]),
  ([222,0,222,440,30,446,496,198,502], [31,18,41,46,82]),
  ([222,0,222,496,198,502,440,30,446], [32,19,41,47,82]),
  ([438,0,438,440,390,446,496,54,502], [21,15,54,33,65]),
  ([438,0,438,496,54,502,440,390,446], [20,14,55,34,64]),
  ([504,0,504,54,440,446,390,496,502], [43,12,20,44,84]),
  ([504,0,504,390,496,502,54,440,446], [30,13,20,45,84]),
  ([0,360,360,373,501,437,429,445,437], [0,0,4,22,0]),
  ([0,360,360,429,445,437,373,501,437], [1,0,5,48,1]),
  ([504,0,504,30,496,510,198,440,510], [42,11,20,51,84]),
  ([504,0,504,198,440,510,30,496,510], [41,10,20,51,84]),
  ([0,504,504,54,446,446,390,502,502], [70,12,21,14,15]),
  ([0,504,504,390,502,502,54,446,446], [71,13,20,15,14]),
  ([360,437,509,496,53,501,440,389,445], [69,0,53,3,2]),
  ([365,0,365,382,45,383,494,325,495], [58,50,28,80,36]),
  ([365,0,365,494,325,495,382,45,383], [61,27,29,81,35]),
  ([437,360,509,381,40,381,493,320,493], [6,2,28,0,1]),
  ([437,360,509,493,320,493,381,40,381], [8,3,29,1,0]),
  ([438,0,438,325,382,383,45,494,495], [77,23,4,90,20]),
  ([0,360,360,509,381,493,509,493,381], [0,0,6,0,0]),
  ([0,360,360,509,493,381,509,381,493], [1,1,7,1,0]),
  ([0,438,438,496,382,510,440,494,510], [86,14,20,105,12]),
  ([0,504,504,30,510,510,198,510,510], [88,10,20,14,14]),
  ([0,504,504,198,510,510,30,510,510], [87,10,20,14,14]),
  ([0,504,504,446,446,438,502,502,438], [15,10,21,64,15]),
  ([0,504,504,502,502,438,446,446,438], [14,11,20,65,14]),
  ([0,509,509,381,360,381,493,360,493], [2,2,28,7,1]),
  ([0,509,509,493,360,493,381,360,381], [3,2,29,9,0]),
  ([366,0,366,510,46,510,510,326,510], [59,72,79,85,83]),
  ([366,0,366,510,326,510,510,46,510], [62,74,79,85,83]),
  ([504,0,504,510,232,510,510,344,510], [60,73,20,44,84]),
  ([504,0,504,510,344,510,510,232,510], [63,75,20,44,84]),
  ([0,222,222,440,510,510,496,510,510], [95,14,20,10,10]),
  ([0,222,222,496,510,510,440,510,510], [94,14,20,10,10]),
  ([0,438,438,440,510,510,496,510,510], [96,15,20,12,12]),
  ([0,438,438,446,510,504,502,510,504], [12,11,20,84,12]),
  ([0,438,438,502,510,504,446,510,504], [12,10,20,84,12]),
  ([0,504,504,446,510,222,502,510,222], [15,10,20,82,14]),
  ([0,504,504,502,510,222,446,510,222], [14,10,20,82,14]),
  ([360,437,509,445,389,445,501,53,501], [5,1,52,2,3]),
  ([360,438,510,325,438,503,45,438,447], [98,68,55,13,12]),
  ([510,0,510,45,494,495,325,382,383], [91,24,4,92,20]),
  ([0,222,222,510,510,504,510,510,504], [10,10,20,84,10]),
  ([0,437,437,509,445,501,509,501,445], [2,0,5,2,2]),
  ([0,437,437,509,501,445,509,445,501], [3,0,4,3,2]),
  ([0,438,438,510,446,502,510,502,446], [12,10,21,12,12]),
  ([0,438,438,510,502,446,510,446,502], [13,11,20,13,12]),
  ([0,509,509,445,437,445,501,437,501], [1,0,52,17,3]),
  ([0,509,509,501,437,501,445,437,445], [0,0,53,16,2]),
  ([0,510,510,45,495,495,325,383,383], [1,1,8,1,1]),
  ([0,510,510,46,510,510,326,510,510], [38,37,20,10,10]),
  ([0,510,510,232,510,510,344,510,510], [40,14,20,10,10]),
  ([0,510,510,325,383,383,45,495,495], [0,0,6,0,0]),
  ([0,510,510,326,510,510,46,510,510], [37,37,20,10,10]),
  ([0,510,510,344,510,510,232,510,510], [39,14,20,10,10]),
  ([0,510,510,446,438,446,502,438,502], [15,14,54,33,13]),
  ([0,510,510,502,438,502,446,438,446], [14,14,55,34,12]),
  ([222,0,222,453,510,511,61,510,511], [103,3,4,7,20]),
  ([360,437,509,501,501,496,445,445,440], [3,0,4,69,2]),
  ([365,0,365,438,447,447,438,503,503], [43,12,4,43,4]),
  ([437,504,509,53,504,509,389,504,509], [22,2,4,0,0]),
  ([504,438,510,446,390,446,502,54,502], [21,15,54,12,12]),
  ([504,438,510,502,54,502,446,390,446], [20,14,55,13,12]),
  ([510,0,510,46,510,510,326,510,510], [79,38,20,79,20]),
  ([510,0,510,232,510,510,344,510,510], [20,40,20,20,20]),
  ([510,0,510,326,510,510,46,510,510], [79,37,20,79,20]),
  ([510,0,510,344,510,510,232,510,510], [20,39,20,20,20]),
  ([0,504,504,510,494,510,510,382,510], [15,15,20,85,30]),
  ([0,365,365,382,447,511,494,503,511], [0,0,4,0,1]),
  ([0,365,365,503,495,447,447,383,503], [17,1,4,112,0]),
  ([0,366,366,510,510,510,510,510,510], [20,10,20,20,20]),
  ([0,510,510,383,383,365,495,495,365], [0,0,6,0,0]),
  ([0,510,510,495,495,365,383,383,365], [1,1,7,1,0]),
  ([0,510,510,510,222,510,510,222,510], [18,18,41,46,10]),
  ([0,510,510,510,366,510,510,366,510], [59,72,79,85,37]),
  ([0,510,510,510,504,510,510,504,510], [10,10,20,44,14]),
  ([0,510,510,510,510,366,510,510,366], [10,10,20,37,10]),
  ([438,504,510,382,440,510,494,496,510], [41,10,20,14,15]),
  ([504,222,510,510,30,510,510,198,510], [31,18,41,10,10]),
  ([504,222,510,510,198,510,510,30,510], [32,19,41,10,10]),
  ([510,504,510,246,488,510,414,376,510], [60,73,20,14,14]),
  ([0,365,365,383,511,510,495,511,510], [0,0,4,0,0]),
  ([0,365,365,494,511,511,382,511,511], [0,0,4,0,0]),
  ([0,365,365,495,511,510,383,511,510], [0,0,4,0,0]),
  ([0,367,367,511,351,503,511,239,447], [8,3,4,110,0]),
  ([222,504,510,510,440,510,510,496,510], [41,10,20,14,14]),
  ([222,504,510,510,496,510,510,440,510], [30,11,20,14,14]),
  ([438,504,510,510,496,510,510,440,510], [30,11,20,15,14]),
  ([510,510,510,478,376,494,254,488,382], [63,75,76,10,10]),
  ([438,365,511,438,365,511,438,365,511], [49,27,4,0,0]),
  ([222,511,511,495,455,238,383,63,350], [1,1,82,111,0]),
  ([360,510,510,431,439,447,375,439,503], [0,0,52,0,0]),
  ([504,510,510,47,502,511,327,446,511], [11,68,4,10,0]),
  ([0,223,223,511,479,511,511,255,511], [5,1,4,46,10]),
  ([0,509,509,510,255,511,510,479,511], [0,0,4,0,1]),
  ([0,510,510,511,479,383,511,255,495], [1,1,4,1,0]),
  ([438,504,510,510,510,382,510,510,494], [14,10,20,14,14]),
  ([504,510,510,510,254,494,510,478,382], [14,14,20,10,10]),
  ([510,510,510,510,510,488,510,510,376], [10,10,20,10,10]),
  ([222,511,511,238,383,511,350,495,511], [113,0,4,0,0]),
  ([438,511,511,511,375,446,511,431,502], [0,0,4,13,0]),
  ([367,511,511,511,503,351,511,447,239], [0,0,4,0,0]),
  ([511,511,511,495,254,479,383,478,255], [2,2,82,0,0]),
  ([365,511,511,511,447,495,511,503,383], [0,0,4,0,0]),
  ([511,510,511,383,478,511,495,254,511], [8,3,4,0,0])]

def seeds : List Nat := [
  49,22,89,1,0,
  30,8,20,42,79,
  98,2,19,108,6,
  1,1,15,101,1,
  0,0,60,19,6,
  27,3,14,66,0,
  13,3,39,11,37,
  2,0,15,2,2,
  1,0,15,50,1,
  0,0,73,19,2,
  78,4,20,4,4,
  20,29,20,20,20,
  16,5,20,104,28,
  5,5,30,93,7,
  53,53,20,102,28,
  1,67,10,1,0,
  45,9,20,51,79,
  109,2,106,99,7,
  100,48,97,0,1,
  16,16,107,1,0,
  0,0,10,0,0,
  84,35,20,84,20,
  12,2,30,10,0,
  1,1,10,1,0,
  12,2,40,0,0]

def lookup (index : Nat) (p : Mat) : Bool :=
  match cert[index]? with
  | none => false
  | some recd => covers recd.1 p

def baseCheck : Bool :=
  letters.all fun x => letters.all fun y =>
    one (evaluate [x,y]) && (letters.all fun z =>
      let n := 25 * code x + 5 * code y + code z
      lookup ((seeds[n]?).getD 0) (evaluate [x,y,z]))

def nodeCheck (r : Record) : Bool :=
  two r.1 && (letters.all fun x =>
    lookup ((r.2[code x]?).getD 0) (prepend x r.1))

set_option maxHeartbeats 1200000 in
theorem check_base : baseCheck = true := by decide +kernel

set_option maxHeartbeats 1200000 in
theorem check_steps : cert.all nodeCheck = true := by decide +kernel

theorem found {n : Nat} {p : Mat} (h : lookup n p = true) :
    ∃ r ∈ cert, covers r.1 p = true := by
  unfold lookup at h
  split at h
  · contradiction
  · rename_i r hr
    exact ⟨r,List.mem_of_getElem? hr,h⟩

def Invariant (xs : List Side) : Prop :=
  ∃ r ∈ cert, ∀ a b, entry r.1 a b = true → Walk xs a b

theorem short (x y : Side) :
    one (evaluate [x,y]) = true ∧ ∀ z, Invariant [x,y,z] := by
  have h := check_base
  simp only [baseCheck, List.all_eq_true, Bool.and_eq_true] at h
  obtain ⟨ha,hb⟩ := h x (mem_letters x) y (mem_letters y)
  refine ⟨ha,?_⟩
  intro z
  obtain ⟨r,hr,hc⟩ := found (hb z (mem_letters z))
  exact ⟨r,hr,fun a b hab => (walk_iff _ a b).mp (included hc a b hab)⟩

theorem transition {xs : List Side} (h : Invariant xs) (x : Side) :
    Invariant (x :: xs) := by
  obtain ⟨r,hr,valid⟩ := h
  have hh := List.all_eq_true.mp check_steps r hr
  simp only [nodeCheck, Bool.and_eq_true, List.all_eq_true] at hh
  obtain ⟨s,hs,hc⟩ := found (hh.2 x (mem_letters x))
  refine ⟨s,hs,?_⟩
  intro a b hab
  obtain ⟨u,hu,hu'⟩ := (next_iff _ _ _ _).mp (included hc a b hab)
  exact ⟨u,hu,valid _ _ hu'⟩

theorem invariant (xs : List Side) (hlen : 3 ≤ xs.length) : Invariant xs := by
  induction xs with
  | nil => simp at hlen
  | cons x xs ih =>
    by_cases h : 3 ≤ xs.length
    · exact transition (ih h) x
    · match xs with
      | [] => simp at hlen
      | [y] => simp at hlen
      | [y,z] => exact (short x y).2 z
      | y :: z :: w :: rest => simp at h

theorem sound (xs : List Side) (p : Mat)
    (h : ∀ a b, entry p a b = true → Walk xs a b)
    (d : Nat) (ho : offer p d = true) : Offers xs d := by
  obtain ⟨a,b,ha,hb⟩ := (offer_iff _ _).mp ho
  exact ⟨a,b,h _ _ ha,hb⟩

theorem long_cycle (xs : List Side) (hlen : 3 ≤ xs.length) :
    ∃ i j, i ≠ j ∧ Offers xs i ∧ Offers xs j := by
  obtain ⟨r,hr,hw⟩ := invariant xs hlen
  have h := List.all_eq_true.mp check_steps r hr
  have h2 := (Bool.and_eq_true _ _).mp h |>.1
  simp only [two, List.any_eq_true, Bool.and_eq_true, bne_iff_ne] at h2
  obtain ⟨i, _, hi, j, _, hd, hj⟩ := h2
  exact ⟨i,j,hd,sound xs _ hw _ hi,sound xs _ hw _ hj⟩

theorem any_cycle (xs : List Side) (hlen : 2 ≤ xs.length) :
    ∃ i, Offers xs i := by
  by_cases h : 3 ≤ xs.length
  · obtain ⟨i, _, _, hi, _⟩ := long_cycle xs h
    exact ⟨i,hi⟩
  · match xs with
    | [] => simp at hlen
    | [x] => simp at hlen
    | [x,y] =>
      have hh := (short x y).1
      simp only [one, List.any_eq_true] at hh
      obtain ⟨i, _, hi⟩ := hh
      exact ⟨i, sound _ _ (fun a b => (walk_iff _ a b).mp) i hi⟩
    | x :: y :: z :: rest => simp at h

#print axioms long_cycle
#print axioms any_cycle

end CycleCertificate
