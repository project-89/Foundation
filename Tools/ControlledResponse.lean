/-
What must a summary remember to predict the consequences of a move?
The first result applies to arbitrary deterministic controlled dynamics.
The example reuses the scalar CLR drift and the packing model's site credit.
Halving a contact is a mathematical intervention, not a molecular simulation.
No claim that a protein or a cognitive system implements the probes below.
-/
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.JointCoherenceConvergence

set_option autoImplicit false
noncomputable section
namespace ControlledResponse

section General
variable {X A O : Type*} (step : X → A → X) (see : X → O)

/-- Complete observed path, including the starting point. -/
def path (x : X) : List A → List O
  | [] => [see x]
  | a :: rest => see x :: path (step x a) rest

def Sufficient : Prop :=
  ∀ x y, see x = see y → ∀ a, see (step x a) = see (step y a)

/-- Characterization for all finite inputs, including intermediate hazards. -/
theorem sufficient_iff_paths :
    Sufficient step see ↔
    ∀ x y, see x = see y → ∀ w, path step see x w = path step see y w := by
  constructor
  · intro h x y e w
    induction w generalizing x y with
    | nil => simp [path, e]
    | cons a w ih => simp only [path, e, ih _ _ (h x y e a)]
  · intro h x y e a
    have eq := h x y e [a]
    simpa [path, e] using eq

/-- Any common evaluation of the whole observed path is preserved.
The goal and input word can change between comparisons. -/
theorem same_value {G : Type*} (h : Sufficient step see)
    (score : G → List A → List O → ℝ) (g : G)
    {x y : X} (e : see x = see y) (w : List A) :
    score g w (path step see x w) = score g w (path step see y w) :=
  congrArg (score g w) ((sufficient_iff_paths step see).mp h x y e w)

end General

section Site
open Foundation Foundation.Rung0
open Foundation.Rung0.JointCoherenceConvergence (R0_pos_of_pos)

structure Site where
  left : ℝ
  right : ℝ
  k : ℝ

inductive Move where
  | hold | favorLeft | favorRight

open Move

def cover (a b : ℝ) : ℝ := 1 - (1 - a) * (1 - b)
def credit (B a b : ℝ) : ℝ := min B (cover a b)
def view (B : ℝ) (x : Site) : ℝ × ℝ := (credit B x.left x.right, x.k)
def update (c k : ℝ) : ℝ := k + clrDrift 1 6 c k

theorem update_eq (c k : ℝ) : update c k = k + c * Bessel.R0 k - k / 3 := by
  unfold update clrDrift
  ring

/-- Update the coupling from the new contacts, without resetting it. -/
def tick (B : ℝ) (x : Site) (m : Move) : Site :=
  let p := match m with
    | hold => (x.left, x.right)
    | favorLeft => (x.left, x.right / 2)
    | favorRight => (x.left / 2, x.right)
  ⟨p.1, p.2, update (credit B p.1 p.2) x.k⟩

def flip (x : Site) : Site := ⟨x.right, x.left, x.k⟩

theorem passive_alias (B : ℝ) (x : Site) (n : ℕ) :
    path (tick B) (view B) x (List.replicate n hold) =
    path (tick B) (view B) (flip x) (List.replicate n hold) := by
  have sym (a b : ℝ) : credit B a b = credit B b a := by
    unfold credit cover
    rw [mul_comm]
  have v (y : Site) : view B (flip y) = view B y := by
    simp only [view, flip, sym y.right y.left]
  have t (y : Site) : tick B (flip y) hold = flip (tick B y hold) := by
    simp only [tick, flip, sym y.right y.left]
  induction n generalizing x with
  | zero => simp [path, v]
  | succ n ih => rw [List.replicate_succ, path, path, v, t, ih]

/-- At half burial a stronger and a weaker partner exchange positions. -/
def start (k : ℝ) : Site := ⟨4/5, 1/5, k⟩

theorem immediate_tie (k : ℝ) (a : Move) :
    view (1/2) (tick (1/2) (start k) a) = (1/2, update (1/2) k) ∧
    view (1/2) (tick (1/2) (flip (start k)) a) = (1/2, update (1/2) k) := by
  cases a <;> norm_num [tick, view, start, flip, credit, cover, min_def]

def afterTwo (x : Site) (a : Move) : Site := tick (1/2) (tick (1/2) x a) a

theorem delayed_split (k : ℝ) :
    let u := update (1/2) k
    let high := (1/2, update (1/2) u)
    let low := (9/25, update (9/25) u)
    view (1/2) (afterTwo (start k) favorLeft) = high ∧
    view (1/2) (afterTwo (start k) favorRight) = low ∧
    view (1/2) (afterTwo (flip (start k)) favorLeft) = low ∧
    view (1/2) (afterTwo (flip (start k)) favorRight) = high := by
  norm_num [afterTwo, tick, view, start, flip, credit, cover, min_def]

theorem insufficient : ¬ Sufficient (tick (1/2)) (view (1/2)) := by
  intro h
  have e := h _ _ ((immediate_tie 1 favorLeft).1.trans (immediate_tie 1 favorLeft).2.symm)
    favorLeft
  change view _ (afterTwo _ favorLeft) = view _ (afterTwo _ favorLeft) at e
  rw [(delayed_split 1).1, (delayed_split 1).2.2.1] at e
  norm_num at e

/-- The split propagates into the evolving coupling itself for positive initial k. -/
theorem delayed_coupling_gap {k : ℝ} (hk : 0 < k) :
    let u := update (1/2) k
    0 < (7/50) * Bessel.R0 u ∧
    (afterTwo (start k) favorLeft).k - (afterTwo (start k) favorRight).k =
      (7/50) * Bessel.R0 u := by
  have hu : 0 < update (1/2) k := by
    rw [update_eq]
    linarith [R0_pos_of_pos k hk]
  constructor
  · exact mul_pos (by norm_num) (R0_pos_of_pos _ hu)
  · have l := congrArg Prod.snd (delayed_split k).1
    have r := congrArg Prod.snd (delayed_split k).2.1
    change (afterTwo (start k) favorLeft).k = update (1/2) (update (1/2) k) at l
    change (afterTwo (start k) favorRight).k = update (9/25) (update (1/2) k) at r
    rw [l, r, update_eq (1/2) (update (1/2) k), update_eq (9/25)]
    ring

/-- Compare two committed words LL and RR. Holding still is for observation.
Both worlds use exactly the same utility, terminal aggregate credit. -/
def regret (x : Site) (p : ℝ) : ℝ :=
  let l := (view (1/2) (afterTwo x favorLeft)).1
  let r := (view (1/2) (afterTwo x favorRight)).1
  max l r - (p * l + (1 - p) * r)

def worst (k p : ℝ) : ℝ := max (regret (start k) p) (regret (flip (start k)) p)

/-- A policy that sees only the common passive history must use the same
probability p of LL in both worlds. The lower bound even holds over all reals. -/
theorem sharp_regret (k : ℝ) :
    (∀ p : ℝ, 7/100 ≤ worst k p) ∧ worst k (1/2) = 7/100 := by
  have form (p : ℝ) : worst k p = max ((1-p)*(7/50)) (p*(7/50)) := by
    obtain ⟨hl, hr, hfl, hfr⟩ := delayed_split k
    unfold worst regret
    simp only [hl, hr, hfl, hfr]
    rw [max_eq_left (show (9:ℝ)/25 ≤ 1/2 by norm_num),
        max_eq_right (show (9:ℝ)/25 ≤ 1/2 by norm_num)]
    congr 1 <;> ring
  constructor
  · intro p
    rw [form, le_max_iff]
    rcases le_total p (1/2) with h|h
    · left; linarith
    · right; linarith
  · rw [form]
    norm_num

/-- A separate response measurement before clipping, at the same base point.
Each probe weakens just one contact by fraction e. These readings are extra
information. Access to the aggregate history alone does not provide them. -/
structure Readings where
  baseline : ℝ
  weakenRight : ℝ
  weakenLeft : ℝ
  k : ℝ

def probe (e : ℝ) (x : Site) : Readings :=
  ⟨cover x.left x.right, cover x.left ((1-e)*x.right),
   cover ((1-e)*x.left) x.right, x.k⟩

def recover (e base sample : ℝ) : ℝ := (sample - (1-e)*base) / e

def decode (e : ℝ) (y : Readings) : Site :=
  ⟨recover e y.baseline y.weakenRight, recover e y.baseline y.weakenLeft, y.k⟩

theorem exact_recovery {e : ℝ} (he : e ≠ 0) (x : Site) : decode e (probe e x) = x := by
  cases x
  simp only [decode, probe, recover, cover, Site.mk.injEq]
  refine ⟨?_, ?_, trivial⟩ <;> field_simp <;> ring

/-- In this model the extra measurements suffice under every future input,
including for the original, clipped readout after reconstruction. -/
theorem recovered_paths {e : ℝ} (he : e ≠ 0) (B : ℝ) (x y : Site)
    (h : probe e x = probe e y) (w : List Move) :
    path (tick B) (view B) x w = path (tick B) (view B) y w := by
  have eq := congrArg (decode e) h
  rw [exact_recovery he, exact_recovery he] at eq
  rw [eq]

/-- Worst-case error per component when both measurements can err by δ.
An arbitrarily weak physical probe need not be an informative one. -/
theorem noise_bound {e δ b b' s s' : ℝ} (he : 0 < e) (he' : e ≤ 1)
    (hb : |b' - b| ≤ δ) (hs : |s' - s| ≤ δ) :
    |recover e b' s' - recover e b s| ≤ (2-e)*δ/e := by
  unfold recover
  rw [← sub_div, abs_div, abs_of_pos he]
  apply div_le_div_of_nonneg_right _ he.le
  rw [show s' - (1-e)*b' - (s - (1-e)*b) = (s' - s) - (1-e)*(b'-b) by ring]
  refine (abs_sub _ _).trans ?_
  rw [abs_mul, abs_of_nonneg (sub_nonneg.mpr he')]
  linarith [mul_le_mul_of_nonneg_left hb (sub_nonneg.mpr he')]

/-- Complementary modulation about a common level. At phases 0 and π
only the right and only the left contact, respectively, are attenuated.
This defines a response curve at a fixed base, not an autonomous oscillator. -/
def signal (x : Site) (e t : ℝ) : ℝ :=
  cover ((1-e/2 + e/2*Real.cos t)*x.left)
        ((1-e/2 - e/2*Real.cos t)*x.right)

theorem odd_response (x : Site) (e t : ℝ) :
    signal x e t - signal x e (t + Real.pi) = e * Real.cos t * (x.left - x.right) := by
  unfold signal cover
  rw [Real.cos_add_pi]
  ring

theorem common_mode_blind (x : Site) (r : ℝ) :
    cover (r*x.left) (r*x.right) = cover (r*(flip x).left) (r*(flip x).right) := by
  simp only [flip, cover]
  ring

def repeated (B : ℝ) (x : Site) (m : Move) (n : ℕ) : Site :=
  (List.replicate n m).foldl (tick B) x

theorem repeated_contacts (B : ℝ) (x : Site) (n : ℕ) :
    let l := repeated B x favorLeft n
    let r := repeated B x favorRight n
    (l.left, l.right) = (x.left, (1/2)^n * x.right) ∧
    (r.left, r.right) = ((1/2)^n * x.left, x.right) := by
  induction n generalizing x with
  | zero => simp [repeated]
  | succ n ih =>
    have l := (ih (tick B x favorLeft)).1
    have r := (ih (tick B x favorRight)).2
    simp only [repeated, List.replicate_succ, List.foldl_cons]
    unfold repeated at l r
    rw [l, r]
    simp only [tick, pow_succ, Prod.mk.injEq]
    exact ⟨⟨trivial, by ring⟩, by ring, trivial⟩

def choose (x : Site) (e : ℝ) : Move :=
  if signal x e Real.pi ≤ signal x e 0 then favorLeft else favorRight

/-- Essential control. A direct comparison of the two current strengths
duplicates this rule. The response alone cannot identify a planner. -/
theorem direct_comparison (x : Site) {e : ℝ} (he : 0 < e) :
    choose x e = if x.right ≤ x.left then favorLeft else favorRight := by
  have h := odd_response x e 0
  rw [Real.cos_zero, zero_add, mul_one] at h
  have s : signal x e Real.pi ≤ signal x e 0 ↔ x.right ≤ x.left := by
    rw [← sub_nonneg, h, mul_nonneg_iff_of_pos_left he, sub_nonneg]
  unfold choose
  simp only [s]

def terminal (B : ℝ) (x : Site) (m : Move) (n : ℕ) : ℝ :=
  (view B (repeated B x m n)).1

/-- For this attenuation law, one odd response orders the two committed
words at every horizon, even when the first clipped observations tie.
This says nothing about mixed words or a different path objective. -/
theorem phase_choice (B : ℝ) (x : Site) {e : ℝ} (he : 0 < e) (n : ℕ) :
    terminal B x (choose x e) n =
      max (terminal B x favorLeft n) (terminal B x favorRight n) := by
  have h := odd_response x e 0
  rw [Real.cos_zero, zero_add, mul_one] at h
  have q : 0 ≤ 1 - (1/2:ℝ)^n :=
    sub_nonneg.mpr (pow_le_one₀ (by norm_num) (by norm_num))
  obtain ⟨l, r⟩ := repeated_contacts B x n
  have gap : cover (repeated B x favorLeft n).left (repeated B x favorLeft n).right -
      cover (repeated B x favorRight n).left (repeated B x favorRight n).right =
      (1 - (1/2:ℝ)^n) * (x.left - x.right) := by
    obtain ⟨ll, lr⟩ := Prod.mk.inj l
    obtain ⟨rl, rr⟩ := Prod.mk.inj r
    rw [ll, lr, rl, rr]
    unfold cover
    ring
  unfold choose
  split_ifs with hsign
  · have sign : 0 ≤ x.left - x.right :=
      nonneg_of_mul_nonneg_right (h ▸ sub_nonneg.mpr hsign : 0 ≤ e * (x.left - x.right)) he
    exact (max_eq_left (min_le_min_left B
      (sub_nonneg.mp (gap.symm ▸ mul_nonneg q sign)))).symm
  · have sign : x.left - x.right ≤ 0 := by
      apply nonpos_of_mul_nonpos_right _ he
      rw [← h]
      exact sub_nonpos.mpr (le_of_not_ge hsign)
    exact (max_eq_right (min_le_min_left B
      (sub_nonpos.mp (gap.symm ▸ mul_nonpos_of_nonneg_of_nonpos q sign)))).symm

end Site
end ControlledResponse

open ControlledResponse
#print axioms sufficient_iff_paths
#print axioms same_value
#print axioms update_eq
#print axioms passive_alias
#print axioms immediate_tie
#print axioms delayed_split
#print axioms insufficient
#print axioms delayed_coupling_gap
#print axioms sharp_regret
#print axioms exact_recovery
#print axioms recovered_paths
#print axioms noise_bound
#print axioms odd_response
#print axioms common_mode_blind
#print axioms direct_comparison
#print axioms repeated_contacts
#print axioms phase_choice
