/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.CorridorBalance`
- Milestone: `CB-003N` (Stationary affine corridor moments & precision rate)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/CorridorBalance.lean`, sha256 `2b7a8f0ef78e833c59add6684542f24959b6cae5a0e29ca904fc6984c3864767`)
- Declarations: `7` public + `4` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003N. Scalar comparison at a fixed observation interval T.

The moment recurrences are hypotheses. For x' = a x + b + ε they need
zero mean innovations of variance Q uncorrelated with x. One measured
interval does not establish that the same law holds over later intervals.
The clearance statement concerns a multiple of stationary standard
deviation about the stationary mean. A nonzero shift, a probability model
or a survival criterion requires additional information.
-/
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.CorridorBalance
open Filter Topology
noncomputable section

def meanStar (a b : ℝ) := b / (1-a)
def varianceStar (a Q : ℝ) := Q / (1-a^2)
def rate (a T : ℝ) := (1-a)/T
def diffusion (Q T : ℝ) := Q/(2*T)
def precision (a Q R : ℝ) := (1-a^2)*R^2/Q

private theorem square_lt {a : ℝ} (ha : |a| < 1) : a^2 < 1 := by
  rw [← sq_abs]
  exact pow_lt_one₀ (abs_nonneg a) ha (by decide)

private theorem fixed_iff {a : ℝ} (b x : ℝ) (ha : a < 1) :
    a*x + b = x ↔ x = b/(1-a) := by
  rw [eq_div_iff (sub_pos.mpr ha).ne']
  constructor <;> intro h <;> linarith only [h]

/-- The bias b shifts the unique fixed mean. It does not enter the variance. -/
theorem stationary {a : ℝ} (b Q m V : ℝ) (ha : |a| < 1) :
    (a*m + b = m ∧ a^2*V + Q = V) ↔
      (m = meanStar a b ∧ V = varianceStar a Q) := by
  exact and_congr (fixed_iff b m (abs_lt.mp ha).2) (fixed_iff Q V (square_lt ha))

private theorem affine {a b : ℝ} (x : ℕ → ℝ) (ha : a < 1)
    (step : ∀ n, x (n+1) = a*x n + b) (n : ℕ) :
    x n = b/(1-a) + a^n * (x 0 - b/(1-a)) := by
  induction n with
  | zero => ring
  | succ n ih =>
    have h := (fixed_iff b (b/(1-a)) ha).mpr rfl
    rw [step, ih, pow_succ]
    linarith only [h]

/-- Exact relaxation and variance accumulation, including uncertain starts. -/
theorem moments {a b Q : ℝ} (m V : ℕ → ℝ) (ha : |a| < 1)
    (hm : ∀ n, m (n+1) = a*m n + b) (hv : ∀ n, V (n+1) = a^2*V n + Q) (n : ℕ) :
    m n = meanStar a b + a^n * (m 0 - meanStar a b) ∧
    V n = varianceStar a Q + (a^2)^n * (V 0 - varianceStar a Q) :=
  ⟨affine m (abs_lt.mp ha).2 hm n, affine V (square_lt ha) hv n⟩

private theorem affine_limit {a b : ℝ} (x : ℕ → ℝ) (ha : |a| < 1)
    (step : ∀ n, x (n+1) = a*x n + b) : Tendsto x atTop (𝓝 (b/(1-a))) := by
  have decay := tendsto_pow_atTop_nhds_zero_iff.mpr ha
  have t := (decay.mul_const (x 0 - b/(1-a))).const_add (b/(1-a))
  rw [zero_mul, add_zero] at t
  exact t.congr (fun n => (affine x (abs_lt.mp ha).2 step n).symm)

theorem converge {a b Q : ℝ} (m V : ℕ → ℝ) (ha : |a| < 1)
    (hm : ∀ n, m (n+1) = a*m n + b) (hv : ∀ n, V (n+1) = a^2*V n + Q) :
    Tendsto m atTop (𝓝 (meanStar a b)) ∧ Tendsto V atTop (𝓝 (varianceStar a Q)) := by
  have h : |a^2| < 1 := by rw [abs_of_nonneg (sq_nonneg a)]; exact square_lt ha
  exact ⟨affine_limit m ha hm, affine_limit V h hv⟩

/-- Finite-interval definitions. They do not assert infinitesimal rates. -/
theorem calibration (a Q : ℝ) {T : ℝ} (ht : 0 < T) :
    a = 1 - rate a T * T ∧ Q = 2 * diffusion Q T * T := by
  unfold rate diffusion
  constructor <;> field_simp
  ring

/-- A symmetric probe removes the offset if both means share an affine law.
The central displacement still measures the offset, even if a is small. -/
theorem symmetric_probe (a b : ℝ) {δ : ℝ} (hd : 0 < δ) :
    ((a*δ + b) - (a*(-δ) + b))/(2*δ) = a ∧
    ((a*δ + b) + (a*(-δ) + b))/2 = b := by
  constructor
  · field_simp
    ring
  · ring

/-- The finite-interval factor cannot be dropped at large kT. -/
theorem precision_rate (a R : ℝ) {Q T : ℝ} (hq : 0 < Q) (ht : 0 < T) :
    precision a Q R =
      (rate a T * R^2 / diffusion Q T) * (1 - rate a T*T/2) := by
  unfold precision rate diffusion
  field_simp
  ring

/-- Exact squared clearance about the fixed mean, with z in standard deviations. -/
theorem clearance (R z : ℝ) {a Q : ℝ} (ha : |a| < 1) (hq : 0 < Q) :
    z^2 ≤ precision a Q R ↔ z^2 * varianceStar a Q ≤ R^2 := by
  unfold precision varianceStar
  rw [le_div_iff₀ hq, ← mul_div_assoc, div_le_iff₀ (sub_pos.mpr (square_lt ha)),
    mul_comm (1-a^2)]

#print axioms stationary
#print axioms moments
#print axioms converge
#print axioms calibration
#print axioms symmetric_probe
#print axioms precision_rate
#print axioms clearance

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_precision_rate : NodeMeta :=
  { decl := ``precision_rate,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: affine corridor recursion; SCOPE: CB-003N precision accounting", "PROVENANCE: lock-introduced (CB-003N, sha256=2b7a8f0ef78e833c)"],
    title := "CB-003N [lock-introduced] — Stationary affine AR(1) corridor variance and precision rate",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/CorridorBalance.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.CorridorBalance
