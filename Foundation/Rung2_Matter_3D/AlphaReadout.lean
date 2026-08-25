/-
Rung 2 (matter / 3D) -- the conditional alpha-readout fixed-point skeleton.

This file formalizes the map used by `certs/alpha_readout/alpha_cert.py`:

  a |-> R0(K_BKT)^4 * (pi/4)^(1/sqrt(exp 1) + a/(2*pi)).

The mathematics below is unconditional once that map is defined: it is positive,
continuous, strictly decreasing, and has exactly one fixed point in `[0,1]`.

The physical inputs are not derived here. In particular, `K_BKT = 2/pi` is imported,
the coordination `z = 4` is selected, and the shell/exponent factors are model inputs.
The theorem does not identify the fixed point with the physical fine-structure constant
and does not certify the numerical reciprocal `137.032...`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.R0Interval
import Foundation.Rung1_EM_2D.Critical

namespace Foundation.Rung2

open Foundation.Meta

/-- A positive coordinated exponential readout map. The natural power `r ^ z` and
real power `base ^ (...)` are kept separate so the selected coordination is visible. -/
noncomputable def coordinatedAlphaMap
    (r base offset slope : ℝ) (z : ℕ) (a : ℝ) : ℝ :=
  r ^ z * base ^ (offset + slope * a)

theorem coordinatedAlphaMap_pos
    {r base offset slope : ℝ} {z : ℕ}
    (hr : 0 < r) (hbase : 0 < base) (a : ℝ) :
    0 < coordinatedAlphaMap r base offset slope z a := by
  exact mul_pos (pow_pos hr z) (Real.rpow_pos_of_pos hbase _)

theorem coordinatedAlphaMap_continuous
    {r base offset slope : ℝ} {z : ℕ} (hbase : 0 < base) :
    Continuous (coordinatedAlphaMap r base offset slope z) := by
  unfold coordinatedAlphaMap
  have hexponent : Continuous (fun a : ℝ => offset + slope * a) := by
    fun_prop
  exact continuous_const.mul
    ((Real.continuous_const_rpow hbase.ne').comp hexponent)

/-- A base in `(0,1)` reverses the positive affine exponent order. Thus the
readout map is strictly decreasing; no contraction estimate is needed for uniqueness. -/
theorem coordinatedAlphaMap_strictAnti
    {r base offset slope : ℝ} {z : ℕ}
    (hr : 0 < r) (hbase : 0 < base) (hbase_one : base < 1)
    (hslope : 0 < slope) :
    StrictAnti (coordinatedAlphaMap r base offset slope z) := by
  have hexponent : StrictMono (fun a : ℝ => offset + slope * a) := by
    intro a b hab
    nlinarith
  have hrpow : StrictAnti (fun x : ℝ => base ^ x) :=
    Real.strictAnti_rpow_of_base_lt_one hbase hbase_one
  intro a b hab
  exact mul_lt_mul_of_pos_left
    ((hrpow.comp_strictMono hexponent) hab) (pow_pos hr z)

/-- Strict decrease makes any fixed point globally unique. -/
theorem coordinatedAlphaMap_fixedPoint_unique
    {r base offset slope a b : ℝ} {z : ℕ}
    (hr : 0 < r) (hbase : 0 < base) (hbase_one : base < 1)
    (hslope : 0 < slope)
    (ha : coordinatedAlphaMap r base offset slope z a = a)
    (hb : coordinatedAlphaMap r base offset slope z b = b) :
    a = b := by
  by_contra hab
  rcases lt_or_gt_of_ne hab with hab | hba
  · have hanti :=
      (coordinatedAlphaMap_strictAnti (offset := offset) (z := z)
        hr hbase hbase_one hslope) hab
    rw [ha, hb] at hanti
    exact (not_lt_of_ge hab.le) hanti
  · have hanti :=
      (coordinatedAlphaMap_strictAnti (offset := offset) (z := z)
        hr hbase hbase_one hslope) hba
    rw [ha, hb] at hanti
    exact (not_lt_of_ge hba.le) hanti

/-- Endpoint brackets plus continuity give a fixed point on a closed interval. -/
theorem coordinatedAlphaMap_exists_fixedPoint_of_bracket
    {r base offset slope lo hi : ℝ} {z : ℕ}
    (hbase : 0 < base) (hlohi : lo ≤ hi)
    (hlo : lo ≤ coordinatedAlphaMap r base offset slope z lo)
    (hhi : coordinatedAlphaMap r base offset slope z hi ≤ hi) :
    ∃ a ∈ Set.Icc lo hi, coordinatedAlphaMap r base offset slope z a = a := by
  exact exists_mem_Icc_isFixedPt
    (coordinatedAlphaMap_continuous hbase).continuousOn hlohi hlo hhi

/-- The bracketed fixed point is unique, with uniqueness valid beyond the interval. -/
theorem coordinatedAlphaMap_existsUnique_of_bracket
    {r base offset slope lo hi : ℝ} {z : ℕ}
    (hr : 0 < r) (hbase : 0 < base) (hbase_one : base < 1)
    (hslope : 0 < slope) (hlohi : lo ≤ hi)
    (hlo : lo ≤ coordinatedAlphaMap r base offset slope z lo)
    (hhi : coordinatedAlphaMap r base offset slope z hi ≤ hi) :
    ∃! a : ℝ,
      a ∈ Set.Icc lo hi ∧ coordinatedAlphaMap r base offset slope z a = a := by
  obtain ⟨a, haIcc, ha⟩ :=
    coordinatedAlphaMap_exists_fixedPoint_of_bracket hbase hlohi hlo hhi
  refine ⟨a, ⟨haIcc, ha⟩, ?_⟩
  intro b hb
  exact (coordinatedAlphaMap_fixedPoint_unique (offset := offset) (z := z)
    (a := a) (b := b) hr hbase hbase_one hslope ha hb.2).symm

/-! ### Concrete conditional readout -/

/-- Selected diamond coordination. This is an explicit model input, not an emergent theorem. -/
def alphaSelectedCoordination : ℕ := 4

/-- The kernel-bounded resultant evaluated at the imported BKT coupling. -/
noncomputable def alphaReadoutInput : ℝ :=
  Foundation.Bessel.R0 Foundation.Rung1.K_BKT

/-- Shell base used by the current alpha readout model. -/
noncomputable def alphaShellBase : ℝ := Real.pi / 4

/-- Offset used by the current alpha readout model. -/
noncomputable def alphaExponentOffset : ℝ := 1 / Real.sqrt (Real.exp 1)

/-- Linear self-consistency slope used by the current alpha readout model. -/
noncomputable def alphaExponentSlope : ℝ := 1 / (2 * Real.pi)

/-- The concrete conditional alpha readout map. -/
noncomputable def alphaReadoutMap : ℝ → ℝ :=
  coordinatedAlphaMap alphaReadoutInput alphaShellBase alphaExponentOffset
    alphaExponentSlope alphaSelectedCoordination

theorem alphaReadoutInput_pos : 0 < alphaReadoutInput := by
  have h := Foundation.Bessel.R0_two_div_pi_bound.1
  unfold alphaReadoutInput Foundation.Rung1.K_BKT
  linarith

theorem alphaReadoutInput_lt_one : alphaReadoutInput < 1 := by
  have h := Foundation.Bessel.R0_two_div_pi_bound.2
  unfold alphaReadoutInput Foundation.Rung1.K_BKT
  linarith

theorem alphaShellBase_mem_Ioo : alphaShellBase ∈ Set.Ioo (0 : ℝ) 1 := by
  constructor
  · unfold alphaShellBase
    positivity
  · unfold alphaShellBase
    rw [div_lt_one (by norm_num : (0 : ℝ) < 4)]
    exact Real.pi_lt_four

theorem alphaExponentSlope_pos : 0 < alphaExponentSlope := by
  unfold alphaExponentSlope
  positivity

theorem alphaExponentOffset_pos : 0 < alphaExponentOffset := by
  unfold alphaExponentOffset
  positivity

theorem alphaReadoutMap_strictAnti : StrictAnti alphaReadoutMap := by
  exact coordinatedAlphaMap_strictAnti alphaReadoutInput_pos
    alphaShellBase_mem_Ioo.1 alphaShellBase_mem_Ioo.2 alphaExponentSlope_pos

theorem alphaReadoutMap_continuous : Continuous alphaReadoutMap := by
  exact coordinatedAlphaMap_continuous alphaShellBase_mem_Ioo.1

theorem alphaReadoutMap_zero_pos : 0 < alphaReadoutMap 0 := by
  exact coordinatedAlphaMap_pos alphaReadoutInput_pos alphaShellBase_mem_Ioo.1 0

theorem alphaReadoutMap_one_lt_one : alphaReadoutMap 1 < 1 := by
  have hinputPow : alphaReadoutInput ^ alphaSelectedCoordination < 1 := by
    have h := pow_lt_one₀ alphaReadoutInput_pos.le alphaReadoutInput_lt_one
      (by norm_num : (4 : ℕ) ≠ 0)
    simpa [alphaSelectedCoordination] using h
  have hexponent : 0 ≤ alphaExponentOffset + alphaExponentSlope * (1 : ℝ) := by
    exact add_nonneg alphaExponentOffset_pos.le
      (mul_nonneg alphaExponentSlope_pos.le zero_le_one)
  have hshell : alphaShellBase ^
      (alphaExponentOffset + alphaExponentSlope * (1 : ℝ)) ≤ 1 :=
    Real.rpow_le_one alphaShellBase_mem_Ioo.1.le alphaShellBase_mem_Ioo.2.le hexponent
  unfold alphaReadoutMap coordinatedAlphaMap
  calc
    alphaReadoutInput ^ alphaSelectedCoordination *
        alphaShellBase ^ (alphaExponentOffset + alphaExponentSlope * 1)
        ≤ alphaReadoutInput ^ alphaSelectedCoordination * 1 := by
          exact mul_le_mul_of_nonneg_left hshell
            (pow_nonneg alphaReadoutInput_pos.le _)
    _ < 1 := by simpa using hinputPow

/-- The selected readout map has exactly one fixed point in `[0,1]`.

This is a theorem about the displayed model map. It is not a numerical enclosure,
not a derivation of the imported/selected inputs, and not an identification with
the physical fine-structure constant. -/
theorem alphaReadout_existsUnique_unitInterval :
    ∃! a : ℝ, a ∈ Set.Icc (0 : ℝ) 1 ∧ alphaReadoutMap a = a := by
  exact coordinatedAlphaMap_existsUnique_of_bracket alphaReadoutInput_pos
    alphaShellBase_mem_Ioo.1 alphaShellBase_mem_Ioo.2 alphaExponentSlope_pos
    zero_le_one alphaReadoutMap_zero_pos.le alphaReadoutMap_one_lt_one.le

def node_coordinatedAlphaMap_strictAnti : NodeMeta :=
  { decl := ``coordinatedAlphaMap_strictAnti, rung := 2, kind := .proven,
    title := "coordinated readout is strictly decreasing for a base in (0,1) and positive slope",
    paper := "foundation/docs/ALPHA_READOUT_FORMAL_2026-08-24.md" }

def node_coordinatedAlphaMap_fixedPoint_unique : NodeMeta :=
  { decl := ``coordinatedAlphaMap_fixedPoint_unique, rung := 2, kind := .proven,
    title := "strictly decreasing coordinated readout has at most one fixed point",
    paper := "foundation/docs/ALPHA_READOUT_FORMAL_2026-08-24.md" }

def node_coordinatedAlphaMap_existsUnique_of_bracket : NodeMeta :=
  { decl := ``coordinatedAlphaMap_existsUnique_of_bracket, rung := 2, kind := .proven,
    title := "continuous coordinated readout with endpoint brackets has a unique fixed point",
    paper := "foundation/docs/ALPHA_READOUT_FORMAL_2026-08-24.md" }

def node_alphaReadout_existsUnique : NodeMeta :=
  { decl := ``alphaReadout_existsUnique_unitInterval, rung := 2, kind := .proven,
    title := "conditional alpha readout: unique fixed point in [0,1]; imports 2/pi and selects z=4; NOT a physical alpha derivation or 137.032 enclosure",
    paper := "foundation/docs/ALPHA_READOUT_FORMAL_2026-08-24.md; certs/alpha_readout/alpha_cert.py" }

end Foundation.Rung2
