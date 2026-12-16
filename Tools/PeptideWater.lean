/-
Exact real arithmetic for a finite contact and water model. Contact loads
are computed from equilibrium rewards at the current geometry. The live
lattice still advances its strengths by the alignment-dependent CLR step.
The uniform cluster is a counting example. It assumes no particular spatial
embedding or achievable contact graph. The results give no guarantees about
floating-point execution, convergence or recovery of an experimental fold.
-/
import Tools.CoupledTwist

set_option autoImplicit false
noncomputable section
namespace PeptideWater

/-- Reward from a site with total incident half-load x and capacity H. -/
def sat (H x : ℝ) : ℝ := H * x / (H + x)

section Site
variable {H x y d : ℝ}

theorem sat_bounds (hH : 0 < H) (hx : 0 ≤ x) : 0 ≤ sat H x ∧ sat H x < H := by
  unfold sat
  refine ⟨by positivity, (div_lt_iff₀ (by positivity : 0 < H + x)).2 ?_⟩
  exact mul_lt_mul_of_pos_left (lt_add_of_pos_left _ hH) hH

theorem sat_loss (hH : 0 < H) (hx : 0 ≤ x) :
    x - sat H x = x ^ 2 / (H + x) := by
  unfold sat
  field_simp
  ring

theorem sat_increment (hH : 0 < H) (hx : 0 ≤ x) (hd : 0 ≤ d) :
    sat H (x + d) - sat H x = H ^ 2 * d / ((H + x) * (H + (x + d))) := by
  unfold sat
  field_simp
  ring

theorem sat_strictMono (hH : 0 < H) : StrictMonoOn (sat H) (Set.Ici 0) := by
  intro x hx y _ hxy
  have hx' : 0 ≤ x := hx
  have hd := sub_pos.mpr hxy
  have h := sat_increment hH hx' hd.le
  have hy := hx'.trans hxy.le
  rw [show x + (y - x) = y by ring] at h
  apply sub_pos.mp
  rw [h]
  positivity

/-- The same positive extra load gives strictly less additional reward
at a more heavily occupied site. -/
theorem sat_diminishing (hH : 0 < H) (hx : 0 ≤ x) (hxy : x < y) (hd : 0 < d) :
    sat H (y + d) - sat H y < sat H (x + d) - sat H x := by
  rw [sat_increment hH (hx.trans hxy.le) hd.le, sat_increment hH hx hd.le]
  apply div_lt_div_of_pos_left (by positivity) (by positivity)
  have hy := hx.trans hxy.le
  exact mul_lt_mul_of_pos (by linarith) (by linarith) (by positivity) (by positivity)

theorem sat_subadditive (hH : 0 < H) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    sat H (x + y) ≤ sat H x + sat H y := by
  rcases hx.eq_or_lt with h | hx
  · simp [← h, sat]
  rcases hy.eq_or_lt with h | hy
  · simp [← h, sat]
  have h := sat_diminishing hH le_rfl hx hy
  rw [zero_add, show sat H 0 = 0 by simp [sat], sub_zero] at h
  linarith only [h]

/-- Sharing one capacity across all partners cannot give more reward
than assigning a fresh capacity to every partner. -/
theorem sat_sum_le {A : Type*} (hH : 0 < H) (p : A → ℝ) (hp : ∀ i, 0 ≤ p i)
    (s : Finset A) : sat H (∑ i ∈ s, p i) ≤ ∑ i ∈ s, sat H (p i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [sat]
  | @insert i s hi ih =>
    rw [Finset.sum_insert hi, Finset.sum_insert hi]
    exact (sat_subadditive hH (hp i) (Finset.sum_nonneg fun j _ => hp j)).trans
      (add_le_add_right ih _)

end Site

/-- A uniform cluster has one reward a per unordered pair. -/
def additive (a : ℝ) (n : ℕ) : ℝ := a * n * ((n : ℝ) - 1) / 2

theorem additive_increment (a : ℝ) (n : ℕ) :
    additive a (n + 1) - additive a n = a * n := by
  unfold additive
  push_cast
  ring

theorem additive_growing {a : ℝ} (ha : 0 < a) (n : ℕ) :
    additive a (n + 1) - additive a n < additive a (n + 2) - additive a (n + 1) := by
  rw [additive_increment a (n + 1), additive_increment]
  exact mul_lt_mul_of_pos_left (by exact_mod_cast Nat.lt_succ_self n) ha

section Contacts
variable {S : Type*} [Fintype S] [LinearOrder S]

/-- S indexes eligible nonpolar residues. Aggregate all nonpolar links
between two residues in w before applying saturation. Count each pair
once, ignoring diagonal entries. -/
def pairs (w : S → S → ℝ) : ℝ := ∑ i, ∑ j, if i < j then w i j else 0

def load (w : S → S → ℝ) (i : S) : ℝ :=
  (∑ j, if i = j then 0 else w i j) / 2

theorem load_nonneg {w : S → S → ℝ} (hw : ∀ i j, 0 ≤ w i j) (i : S) :
    0 ≤ load w i := by
  apply div_nonneg _ (by norm_num)
  exact Finset.sum_nonneg fun j _ => by split <;> [exact le_rfl; exact hw i j]

/-- Halving each endpoint's incident sum counts every contact exactly once. -/
theorem sum_load {w : S → S → ℝ} (hs : ∀ i j, w i j = w j i) :
    ∑ i, load w i = pairs w := by
  have splitPair (i j : S) : (if i = j then 0 else w i j) =
      (if i < j then w i j else 0) + (if j < i then w j i else 0) := by
    rcases lt_trichotomy i j with h | h | h
    · simp [h, h.ne, h.not_gt]
    · simp [h]
    · simp [h, h.ne', h.not_gt, hs i j]
  unfold load pairs
  simp only [splitPair, Finset.sum_add_distrib, ← Finset.sum_div]
  rw [Finset.sum_comm (f := fun i j => if j < i then w j i else 0)]
  ring

theorem uniform_load (a : ℝ) (i : S) :
    load (fun _ _ => a) i = a * ((Fintype.card S : ℝ) - 1) / 2 := by
  have h (j : S) : (if i = j then 0 else a) = a - (if i = j then a else 0) := by
    split <;> simp
  simp [load, h, Finset.sum_sub_distrib]
  ring

theorem uniform_pairs (a : ℝ) :
    pairs (fun _ _ : S => a) = additive a (Fintype.card S) := by
  rw [← sum_load (fun _ _ => rfl)]
  simp [uniform_load, additive]
  ring

def saturated (H : S → ℝ) (w : S → S → ℝ) : ℝ := ∑ i, sat (H i) (load w i)

theorem saturated_ceiling [Nonempty S] {H : S → ℝ} (hH : ∀ i, 0 < H i)
    {w : S → S → ℝ} (hw : ∀ i j, 0 ≤ w i j) :
    saturated H w < ∑ i, H i :=
  Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty
    fun i _ => (sat_bounds (hH i) (load_nonneg hw i)).2

/-- Exact reward and a linear upper bound for every nonempty uniform cluster. -/
theorem uniform_saturated [Nonempty S] {a H : ℝ} (ha : 0 < a) (hH : 0 < H) :
    saturated (fun _ => H) (fun _ _ : S => a) =
      Fintype.card S * sat H (a * ((Fintype.card S : ℝ) - 1) / 2) ∧
    saturated (fun _ => H) (fun _ _ : S => a) < Fintype.card S * H := by
  constructor
  · simp [saturated, uniform_load]
  · simpa using saturated_ceiling (H := fun _ : S => H) (w := fun _ _ => a)
      (fun _ => hH) (fun _ _ => ha.le)

/-- Once each load exceeds capacity, even the ceiling is below the
additive reward on the same cluster. -/
theorem uniform_comparison [Nonempty S] {a H : ℝ} (ha : 0 < a) (hH : 0 < H)
    (hdense : H < a * ((Fintype.card S : ℝ) - 1) / 2) :
    saturated (fun _ => H) (fun _ _ : S => a) < Fintype.card S * H ∧
    Fintype.card S * H < pairs (fun _ _ : S => a) := by
  refine ⟨(uniform_saturated (S := S) ha hH).2, ?_⟩
  rw [uniform_pairs]
  unfold additive
  convert mul_lt_mul_of_pos_left hdense (by positivity : 0 < (Fintype.card S : ℝ)) using 1
  ring

/-- The energy penalty is the sum of rewards relinquished by each site. -/
def correction (H : S → ℝ) (w : S → S → ℝ) : ℝ :=
  ∑ i, (load w i - sat (H i) (load w i))

theorem correction_nonneg {H : S → ℝ} (hH : ∀ i, 0 < H i) {w : S → S → ℝ}
    (hw : ∀ i j, 0 ≤ w i j) : 0 ≤ correction H w := by
  refine Finset.sum_nonneg fun i _ => ?_
  have hx := load_nonneg hw i
  rw [sat_loss (hH i) hx]
  exact div_nonneg (sq_nonneg _) (add_nonneg (hH i).le hx)

theorem corrected_reward (H : S → ℝ) {w : S → S → ℝ} (hs : ∀ i j, w i j = w j i) :
    -pairs w + correction H w = -saturated H w := by
  rw [correction, Finset.sum_sub_distrib, sum_load hs, saturated]
  ring

end Contacts

/-- Exposed, buried and compensated, buried and uncompensated. -/
theorem water_partition {B u : ℝ} (hB : B ∈ Set.Icc (0 : ℝ) 1)
    (hu : u ∈ Set.Icc (0 : ℝ) 1) :
    0 ≤ 1 - B ∧ 0 ≤ B * (1 - u) ∧ 0 ≤ B * u ∧
    (1 - B) + B * (1 - u) + B * u = 1 := by
  exact ⟨sub_nonneg.mpr hB.2, mul_nonneg hB.1 (sub_nonneg.mpr hu.2),
    mul_nonneg hB.1 hu.1, by ring⟩

/-- The shell occupancy s and bare partner scores b give valid fractions,
including an empty partner set or a perfectly aligned partner. -/
theorem water_fractions {A : Type*} [Fintype A] {s : ℝ} (hs : 0 ≤ s)
    (b : A → ℝ) (hb : ∀ j, b j ∈ Set.Icc (0 : ℝ) 1) :
    s / (6 + s) ∈ Set.Icc (0 : ℝ) 1 ∧
    (∏ j, (1 - b j)) ∈ Set.Icc (0 : ℝ) 1 := by
  have hn (j : A) : 0 ≤ 1 - b j := sub_nonneg.mpr (hb j).2
  refine ⟨⟨by positivity, (div_le_iff₀ (by positivity : 0 < 6 + s)).2 (by linarith)⟩,
    Finset.prod_nonneg (fun j _ => hn j), Finset.prod_le_one (fun j _ => hn j) ?_⟩
  exact fun j _ => sub_le_self _ (hb j).1

section Motion
open ElasticBend (Model Proposal State valid energy advance bendSq allowance)
open CoupledTwist (Point within sweep pair_bound)

/-- X carries the existing twists, bends and side-chain phases. P indexes
the mobile peptide angles. All coordinates can enter the position map. -/
structure Geometry (X P : Type*) where
  chain : X
  omega : P → ℝ

/-- The reward matrix is evaluated at equilibrium for each geometry.
Neither these data nor the polar charge depends on transient strengths.
S indexes eligible nonpolar residues, A the polar groups. -/
structure Budget (G S A : Type*) where
  H : S → ℝ
  hH : ∀ i, 0 < H i
  reward : G → S → S → ℝ
  hw : ∀ g i j, 0 ≤ reward g i j
  B : G → A → ℝ
  u : G → A → ℝ
  hB : ∀ g i, B g i ∈ Set.Icc (0 : ℝ) 1
  hu : ∀ g i, u g i ∈ Set.Icc (0 : ℝ) 1

variable {G S A I J : Type*} [Fintype S] [LinearOrder S] [Fintype A]
variable (C : Budget G S A)

def charge (g : G) : ℝ :=
  correction C.H (C.reward g) + 1.60 * ∑ i, C.B g i * C.u g i

theorem charge_nonneg (g : G) : 0 ≤ charge C g :=
  add_nonneg (correction_nonneg C.hH (C.hw g))
    (mul_nonneg (by norm_num) (Finset.sum_nonneg fun i _ =>
      (water_partition (C.hB g i) (C.hu g i)).2.2.1))

/-- Leave all alignment and stiffness data untouched. Any peptide-angle
spring belongs to the original model's geometric energy. -/
def corrected (M : Model G I J) : Model G I J :=
  { M with
    other := fun g => M.other g + charge C g
    ho := fun g => (M.ho g).trans (le_add_of_nonneg_right (charge_nonneg C g)) }

variable [Fintype I] [Fintype J] (M : Model G I J)

theorem corrected_energy (s : State G J) :
    energy (corrected C M) s = energy M s + charge C s.1 := by
  simp only [energy, ElasticBend.spring, corrected]
  ring

/-- The fixed-geometry CLR step and its exact energy drop are unchanged.
In particular the original weighted descent estimate still holds. -/
theorem corrected_descent (s : State G J) (hs : valid s) :
    let t := advance M s
    advance (corrected C M) s = t ∧ valid t ∧
    energy (corrected C M) s - energy (corrected C M) t = energy M s - energy M t ∧
    energy (corrected C M) t + 5 / 6 * (∑ j, M.weight j * (t.2 j - s.2 j)^2) ≤
      energy (corrected C M) s := by
  obtain ⟨hv, hd⟩ := ElasticBend.bond_descent (corrected C M) s hs
  refine ⟨rfl, hv, ?_, hd⟩
  rw [corrected_energy, corrected_energy]
  exact add_sub_add_right_eq_sub _ _ _

/-- Full energy acceptance and a single centered displacement guard act
on each complete sweep, including any simultaneous peptide-angle change. -/
theorem live_schedule {X P R : Type*} [Fintype R]
    (budget : Budget (Geometry X P) S A) (base : Model (Geometry X P) I J)
    (ca : Geometry X P → R → Point) (s : State (Geometry X P) J) (hs : valid s)
    (schedule : List (List (Proposal (Geometry X P) J))) :
    let model := corrected budget base
    let t := schedule.foldl (sweep model ca true) s
    valid t ∧ energy model t ≤ energy model s ∧
      bendSq model t.1 ≤ allowance model (energy model s) ∧
      within (ca s.1) (ca t.1) schedule.length ∧
      ∀ i j, |dist (ca s.1 i) (ca s.1 j) - dist (ca t.1 i) (ca t.1 j)| ≤
        (schedule.length : ℝ) / 4 := by
  obtain ⟨hv, hd, hb, hm⟩ :=
    CoupledTwist.finite_schedule (corrected budget base) ca true s hs schedule
  exact ⟨hv, hd, hb, hm, pair_bound hm⟩

end Motion

#print axioms sat_bounds
#print axioms sat_loss
#print axioms sat_increment
#print axioms sat_strictMono
#print axioms sat_diminishing
#print axioms sat_subadditive
#print axioms sat_sum_le
#print axioms additive_increment
#print axioms additive_growing
#print axioms load_nonneg
#print axioms sum_load
#print axioms uniform_load
#print axioms uniform_pairs
#print axioms saturated_ceiling
#print axioms uniform_saturated
#print axioms uniform_comparison
#print axioms correction_nonneg
#print axioms corrected_reward
#print axioms water_partition
#print axioms water_fractions
#print axioms charge_nonneg
#print axioms corrected_energy
#print axioms corrected_descent
#print axioms live_schedule
end PeptideWater
