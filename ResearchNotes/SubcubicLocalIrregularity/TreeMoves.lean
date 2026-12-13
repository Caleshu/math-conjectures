import Std

/-!
Verify the numerical part of the tree argument with kernel-checked proofs.
There is no graph-size cutoff. The graph arguments that isolate an affected
path, identify a median, and perform the two exchanges are in the manuscript.
-/

namespace TreeMoves
inductive Label where
 | one
 | two
 | three
 deriving DecidableEq, Repr
open Label

def number : Label → Nat
 | one => 1
 | two => 2
 | three => 3

def words : Nat → List (List Bool)
 | 0 => [[]]
 | n+1 => (words n).flatMap fun w => [false :: w, true :: w]

/-- False is blue. The first edge at the vertex is the blue stem. -/
def offers (children : List Label) : List Label :=
 [one,two,three].filter fun i =>
   (words children.length).any fun colors =>
     let w := false :: colors
     w.count false == number i &&
     (children.zip colors).all (fun z => w.count z.2 != number z.1)

theorem nonempty (ch : List Label) (h : ch.length ≤ 2) : offers ch ≠ [] := by
  match ch with
  | [] => decide
  | [x] => cases x <;> decide
  | [x,y] => cases x <;> cases y <;> decide
  | x :: y :: z :: rest => simp at h

/-- At degree at most three, count the remaining label at a path vertex
    by an optional parameter. No extra label means degree two. -/
def fits : Option Label → Label → Label → Bool
  | none, one, two | none, two, one => true
  | some two, two, three | some two, three, two | some three, two, two => true
  | _, _, _ => false

theorem forced1 (x : Label) : offers [] = [x] ↔ x = one := by
  cases x <;> decide

theorem forced2 (x y : Label) :
    (offers [x] = [y] ∧ offers [y] = [x]) ↔ fits none x y = true := by
  cases x <;> cases y <;> decide

theorem forced3 (x y z : Label) :
    (offers [x,y] = [z] ∧ offers [y,z] = [x] ∧ offers [z,x] = [y]) ↔
      fits (some z) x y = true := by
  cases x <;> cases y <;> cases z <;> decide

abbrev Change := Label × Label
def flip (p : Change) : Change := (p.2,p.1)

/-- At the start of the path, the vertex loses the port of label l.
    z is the unaffected extra edge, if present. The first path edge has
    old and new labels p.1 and p.2. At the far end use time reversal. -/
def loses (z : Option Label) (l : Label) (p : Change) : Prop :=
  fits z l p.1 = true ∧
  (match z with
   | none => p.2 = one
   | some t => fits none t p.2 = true)

def internal (p q : Change) (z : Option Label) : Prop :=
  fits z p.1 q.1 = true ∧ fits z p.2 q.2 = true

/-- The full local enumeration at a vertex that loses one external edge. -/
theorem first (z : Option Label) (l : Label) (p : Change) (h : loses z l p) :
    (z = none ∧ l = two ∧ p = (one,one)) ∨
    (z = some two ∧ l = two ∧ p = (three,one)) ∨
    (((z = none ∧ l = one) ∨ (z = some two ∧ l = three)) ∧ p = (two,one)) := by
  rcases p with ⟨a,b⟩
  rcases z with _ | (_|_|_) <;> cases l <;> cases a <;> cases b <;>
    simp_all [loses, fits]

theorem same (p q : Change) (z : Option Label) (h : internal p q z)
    (eq : p.1 = p.2) : q.1 = q.2 := by
  rcases p with ⟨a,b⟩
  rcases q with ⟨c,d⟩
  change a = b at eq
  subst b
  rcases z with _ | (_|_|_) <;> cases a <;> cases c <;> cases d <;>
    simp_all [internal, fits]

theorem switching (p q : Change) (z : Option Label) (h : internal p q z)
    (hp : p = (two,one) ∨ p = (one,two)) :
    z = none ∧ q = flip p := by
  rcases q with ⟨a,b⟩
  rcases hp with rfl | rfl <;>
    rcases z with _ | (_|_|_) <;> cases a <;> cases b <;>
    simp_all [internal, fits, flip]

theorem dead (q : Change) (z : Option Label) (h : internal (three,one) q z) :
    False := by
  rcases z with _ | (_|_|_) <;> simp [internal, fits] at h

/-- The list records the unchanged extra edge, if any, at each INTERNAL
    vertex. Thus the path length in edges is the list length plus one. -/
inductive Run : Change → List (Option Label) → Change → Prop where
  | last (p : Change) : Run p [] p
  | more {p q r z extra} : internal p q z → Run q extra r → Run p (z :: extra) r

theorem unchanged {p r : Change} {extra} (h : Run p extra r)
    (h0 : p.1 = p.2) : r.1 = r.2 := by
  induction h with
  | last => exact h0
  | more step _ ih => exact ih (same _ _ _ step h0)

theorem alternating {p r : Change} {extra} (h : Run p extra r)
    (hp : p = (two,one) ∨ p = (one,two)) :
    (∀ z ∈ extra, z = none) ∧
    ((extra.length % 2 = 0 ∧ r = p) ∨
     (extra.length % 2 = 1 ∧ r = flip p)) := by
  induction h with
  | last => simp
  | @more p q r z extra step _ ih =>
    obtain ⟨hz,hq⟩ := switching p q z step hp
    subst q
    have hnext : flip p = (two,one) ∨ flip p = (one,two) := by
      rcases hp with rfl | rfl <;> simp [flip]
    obtain ⟨hv, ha⟩ := ih hnext
    constructor
    · simp [hz]
      exact hv
    · rw [List.length_cons]
      rcases ha with ⟨hi,hr⟩ | ⟨hi,hr⟩
      · exact Or.inr ⟨by omega,hr⟩
      · exact Or.inl ⟨by omega,hr⟩

theorem dead_run {p r : Change} {extra} (h : Run p extra r)
    (hp : p = (three,one)) : r = (three,one) := by
  cases h with
  | last => exact hp
  | more step _ =>
    rw [hp] at step
    exact (dead _ _ step).elim

def endpoint (z : Option Label) (l : Label) : Prop :=
  (z = none ∧ l = one) ∨ (z = some two ∧ l = three)

/-- Precisely the exchange table in Section 6. The same endpoint formula
    describes the two orientations of a changed path. -/
theorem exchange_table (a b : Option Label) (old new : Label) (p r : Change)
    (extra : List (Option Label)) (start : loses a old p)
    (along : Run p extra r) (finish : loses b new (flip r)) :
    (a = none ∧ old = two ∧ p = (one,one) ∧
      b = none ∧ new = two ∧ r = (one,one)) ∨
    (endpoint a old ∧ p = (two,one) ∧ endpoint b new ∧ r = (one,two) ∧
      (∀ z ∈ extra, z = none) ∧ (extra.length + 1) % 2 = 0) := by
  have he := first b new (flip r) finish
  rcases first a old p start with ⟨ha,hl,hp⟩ | ⟨_,_,hp⟩ | ⟨ha,hp⟩
  · have hr := unchanged along (by simp [hp])
    rcases r with ⟨c,d⟩
    change c = d at hr
    subst d
    left
    refine ⟨ha,hl,hp,?_⟩
    cases c <;> simp_all [flip]
  · have hr := dead_run along hp
    simp [hr,flip] at he
  · obtain ⟨hz,ha'⟩ := alternating along (Or.inl hp)
    right
    refine ⟨ha,hp,?_⟩
    rcases ha' with ⟨_,hr⟩ | ⟨hi,hr⟩
    · simp [hr,hp,flip] at he
    · have hlast : r = (one,two) := by simp [hr,hp,flip]
      have hend : endpoint b new := by
        simp [hlast,flip] at he
        exact he
      exact ⟨hend,hlast,hz,by omega⟩

#print axioms nonempty
#print axioms forced3
#print axioms exchange_table
end TreeMoves
