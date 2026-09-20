import Mathlib

/- Exact finite rational certificate consumer for B13. This is not a Python,
   Fraction codec, Gram-Schmidt, sampler or oscillator refinement theorem.
   The runtime constructs and checks its own direction; no original-cue
   orthogonality is assumed. Concrete shared nonorthogonal witnesses below
   establish finite nonvacuity, not every unscreened eight-key family's rank. -/
namespace Foundation.Rung0.RR03ProjectedLearner

abbrev Vec (n : ℕ) := Fin n → ℚ

def dot {n : ℕ} (w c : Vec n) : ℚ := ∑ i, w i * c i

def update {n : ℕ} (w c v : Vec n) (y : ℚ) : Vec n :=
  fun i => w i + (y - dot w c) * v i

def decode (x : ℚ) : Option Bool :=
  if (1 / 2 : ℚ) < x then some true else
  if x < (-1 / 2 : ℚ) then some false else none

def live (now source : ℕ) : Prop := source ≤ now ∧ now - source < 4

def slot (tick : ℕ) : ℕ := (tick - 1) % 4

theorem dot_comm {n : ℕ} (w c : Vec n) : dot w c = dot c w := by
  unfold dot
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem dot_update {n : ℕ} (w c v p : Vec n) (y : ℚ) :
    dot (update w c v y) p = dot w p + (y - dot w c) * dot v p := by
  unfold update dot
  simp only [add_mul, mul_assoc, Finset.sum_add_distrib, Finset.mul_sum]

theorem certified_target {n : ℕ} (w c v : Vec n) (y : ℚ)
    (h : dot v c = 1) : dot (update w c v y) c = y := by
  rw [dot_update, h]
  ring

theorem certified_retention {n : ℕ} (w c v p : Vec n) (y : ℚ)
    (h : dot v p = 0) : dot (update w c v y) p = dot w p := by
  rw [dot_update, h]
  ring

theorem strict_progress {n : ℕ} (w c v : Vec n) (y : ℚ)
    (h : dot v c = 1) (herr : y - dot w c ≠ 0) :
    |y - dot (update w c v y) c| < |y - dot w c| := by
  rw [certified_target w c v y h, sub_self, abs_zero]
  exact abs_pos.mpr herr

theorem truth_preserved {n : ℕ} (w c v p : Vec n) (y truth : ℚ)
    (h : dot v p = 0) (htruth : dot w p = truth) :
    dot (update w c v y) p = truth := by
  rw [certified_retention w c v p y h, htruth]

theorem latest_truth_step {n m : ℕ} (w v : Vec n) (cues : Fin m → Vec n)
    (truth : Fin m → ℚ) (known : Fin m → Prop) (key : Fin m) (y : ℚ)
    (hfit : ∀ j, known j → dot w (cues j) = truth j)
    (hself : dot v (cues key) = 1)
    (hprotect : ∀ j, known j → j ≠ key → dot v (cues j) = 0) :
    ∀ j, known j ∨ j = key →
      dot (update w (cues key) v y) (cues j) = if j = key then y else truth j := by
  intro j hj
  by_cases h : j = key
  · subst j
    simpa using certified_target w (cues key) v y hself
  · have hk : known j := hj.resolve_right h
    rw [if_neg h, certified_retention w (cues key) v (cues j) y (hprotect j hk h)]
    exact hfit j hk

theorem coordinate_headroom {n : ℕ} (w c v : Vec n) (y bound : ℚ)
    (h : ∀ i, |w i| + |y - dot w c| * |v i| ≤ bound) :
    ∀ i, |update w c v y i| ≤ bound := by
  intro i
  calc
    |update w c v y i| ≤ |w i| + |(y - dot w c) * v i| := abs_add_le _ _
    _ = |w i| + |y - dot w c| * |v i| := by rw [abs_mul]
    _ ≤ bound := h i

theorem zero_direction {n : ℕ} (w c : Vec n) (y : ℚ) :
    update w c (fun _ => 0) y = w := by
  funext i
  simp [update]

theorem conflicting_labels {n : ℕ} (w c : Vec n) (a b : ℚ)
    (h : a ≠ b) : ¬ (dot w c = a ∧ dot w c = b) := by
  rintro ⟨ha, hb⟩
  exact h (ha.symm.trans hb)

theorem gain_bound (error energy : ℚ) (h : (1 / 64 : ℚ) ≤ energy) :
    |error / energy| ≤ 64 * |error| := by
  have hp : 0 < energy := by linarith
  rw [abs_div, abs_of_pos hp]
  apply (div_le_iff₀ hp).2
  have hm := mul_nonneg (abs_nonneg error) (sub_nonneg.mpr h)
  nlinarith

theorem acquired_true {n : ℕ} (w c v : Vec n) (h : dot v c = 1) :
    decode (dot (update w c v 1) c) = some true := by
  rw [certified_target w c v 1 h]
  norm_num [decode]

theorem acquired_false {n : ℕ} (w c v : Vec n) (h : dot v c = 1) :
    decode (dot (update w c v (-1)) c) = some false := by
  rw [certified_target w c v (-1) h]
  norm_num [decode]

theorem live_not_future (now source : ℕ) (h : live now source) : source ≤ now := h.1

theorem expired_not_live (now source : ℕ) (h : 4 ≤ now - source) :
    ¬ live now source := by
  unfold live
  omega

theorem live_ages_bounded (now source : ℕ) (h : live now source) :
    now - source ∈ Finset.range 4 := by
  exact Finset.mem_range.mpr h.2

theorem slot_bounded (tick : ℕ) : slot tick < 4 := by
  exact Nat.mod_lt _ (by decide)

theorem same_slot_live_unique (now a b : ℕ) (ha : 0 < a) (hb : 0 < b)
    (hla : live now a) (hlb : live now b) (hs : slot a = slot b) : a = b := by
  unfold live at hla hlb
  unfold slot at hs
  omega

theorem expired_stays_expired (before now source : ℕ)
    (htime : before ≤ now) (hexpired : 4 ≤ before - source) : ¬ live now source := by
  apply expired_not_live
  omega

def cueA : Vec 2 := ![1, 1]
def cueB : Vec 2 := ![1, 2]
def dualA : Vec 2 := ![2, -1]
def dualB : Vec 2 := ![-1, 1]
def twoState (a b : ℚ) : Vec 2 := ![2 * a - b, b - a]

theorem shared_nonorthogonal_witness :
    dot cueA cueB = 3 ∧ (∀ i, cueA i ≠ 0 ∧ cueB i ≠ 0) := by
  constructor
  · norm_num [dot, Fin.sum_univ_two, cueA, cueB]
  · intro i
    fin_cases i <;> norm_num [cueA, cueB]

theorem two_dual_certificates :
    dot dualA cueA = 1 ∧ dot dualA cueB = 0 ∧
    dot dualB cueA = 0 ∧ dot dualB cueB = 1 := by
  norm_num [dot, Fin.sum_univ_two, cueA, cueB, dualA, dualB]

theorem two_state_readouts (a b : ℚ) :
    dot (twoState a b) cueA = a ∧ dot (twoState a b) cueB = b := by
  simp only [dot, Fin.sum_univ_two, twoState, cueA, cueB,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons]
  constructor <;> ring

theorem two_state_bound (a b : ℚ) (ha : |a| ≤ 1) (hb : |b| ≤ 1) :
    ∀ i, |twoState a b i| ≤ 3 := by
  rcases abs_le.mp ha with ⟨ha0, ha1⟩
  rcases abs_le.mp hb with ⟨hb0, hb1⟩
  intro i
  fin_cases i
  · change |2 * a - b| ≤ 3
    rw [abs_le]
    constructor <;> linarith
  · change |b - a| ≤ 3
    rw [abs_le]
    constructor <;> linarith

theorem two_state_revision (a b next : ℚ) :
    update (twoState a b) cueA dualA next = twoState next b := by
  funext i
  change twoState a b i + (next - dot (twoState a b) cueA) * dualA i = twoState next b i
  rw [(two_state_readouts a b).1]
  fin_cases i
  · change (2 * a - b) + (next - a) * 2 = 2 * next - b
    ring
  · change (b - a) + (next - a) * (-1) = b - next
    ring

#print axioms dot_comm
#print axioms dot_update
#print axioms certified_target
#print axioms certified_retention
#print axioms strict_progress
#print axioms truth_preserved
#print axioms latest_truth_step
#print axioms coordinate_headroom
#print axioms zero_direction
#print axioms conflicting_labels
#print axioms gain_bound
#print axioms acquired_true
#print axioms acquired_false
#print axioms live_not_future
#print axioms expired_not_live
#print axioms live_ages_bounded
#print axioms slot_bounded
#print axioms same_slot_live_unique
#print axioms expired_stays_expired
#print axioms shared_nonorthogonal_witness
#print axioms two_dual_certificates
#print axioms two_state_readouts
#print axioms two_state_bound
#print axioms two_state_revision

end Foundation.Rung0.RR03ProjectedLearner
