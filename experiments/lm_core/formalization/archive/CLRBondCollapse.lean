/-
Rung 0 (substrate) — THE CLR BOND-SURVIVAL LINE: a bond keeps a positive coupling under the bulk CLR exactly when
its mean alignment exceeds 4/r. Discharges the carried "c ≤ 2 nonexistence" of `ProjectedAscent.lean`.

THE PHYSICS. The bulk/Shannon channel of the Coherence Learning Rule (`CLR.lean`, A_K) drives each bond's coupling by
  K̇ = η [c · R₀(K) − 2K/r],      c = the bond's mean alignment cos Δφ, 1/r = the coupling cost.
Its positive equilibria are the self-consistent couplings K = (c r/2) R₀(K) (`ProjectedAscent.scha_fixed_point_exists`
proves one exists when c r/2 > 2; `BesselTuran.scha_fixed_point_existsUnique_uncond` proves it is unique). The other
half, that NO positive equilibrium exists when c r/2 ≤ 2, was carried frontier: it needs R₀(K) < K/2. This file proves
R₀(K) < K/2 from the Turán-derived `scha_sharp` and closes the bifurcation:

  a bond whose mean alignment is at most 4/r loses its coupling (the drift is strictly negative at every K > 0),
  and a bond whose mean alignment exceeds 4/r has a positive equilibrium.

At r* = 6.92 the line is 4/r* ≈ 0.578 (`CLR.lean`'s "(r/2)·c > 2 existence boundary", until now a numeric remark).

WHY IT MATTERS FOR IDENTITY (v15/DESIGN.md 10, 10.10). "Identity = coherence" in the substrate: a register is the set
of units its learned couplings hold together, and a bond survives iff the hearings it integrates keep its phase
relation aligned on average above 4/r. With `NestedDepth` (a level splits iff its coherence-gated graph is
disconnected; `splits_of_cut`, `not_splits_of_coherent`), the register partition is the connected-component partition
of the surviving-bond graph. The threshold is derived from the CLR, not chosen.

WHAT IS PROVEN (kernel-checked; Mathlib + the Bessel/CLR files):
* `R0_pos`: R₀(K) > 0 for K > 0.
* `R0_lt_half`: R₀(K) < K/2 for K > 0 (g = K/2 − R₀ has g(0) = 0 and g′ = R₀/K + R₀² − 1/2 > R₀²/2 ≥ 0 by
  `scha_sharp`).
* `clrDrift_neg_of_alignment_le`: c ≤ 4/r, K > 0 ⇒ K̇ < 0 (the bond decays while it has any coupling).
* `clr_no_positive_equilibrium`: c ≤ 4/r ⇒ no K > 0 has K̇ = 0 (the carried c ≤ 2 nonexistence, in CLR form).
* `clr_positive_equilibrium`: c > 4/r ⇒ some K > 0 has K̇ = 0.
* `clr_bond_survives_iff`: (∃ K > 0, K̇ = 0) ↔ 4/r < c. THE SURVIVAL LINE.

SCOPE (do not round up):
- The bulk channel only, for a single bond with a fixed mean alignment c (the time average of cos Δφ over the hearings
  the bond integrates). Trajectory convergence (K(t) → 0 below the line) follows from the drift sign by the usual
  monotone-bounded argument but is not stated as an ODE theorem here.
- Simulation, NOT proven (v15/DESIGN.md 10.11): in the W1 world model a register holding two stimuli at code overlap
  0.67 (50/50) has 18–31 % of its bonds at or below 4/r* against 0–0.4 % for a one-stimulus register, but the
  surviving bonds still CONNECT the register (1.0–1.1 components). The survival line DETECTS co-tenancy; it does not by
  itself SEPARATE the two stimuli (that needs recruitment of a fresh assembly).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.BesselDeriv
import Foundation.Rung0_Substrate.EntropySpectrum
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.ProjectedAscent
import Foundation.Rung0_Substrate.BesselTuran

namespace Foundation.Rung0.CLRBondCollapse

open Foundation.Meta Foundation.Bessel Foundation.Rung0
open Real Set

/-- `R₀(K) > 0` for `K > 0` (`I₁ > 0`, `I₀ > 0`). -/
theorem R0_pos {K : ℝ} (hK : 0 < K) : 0 < R0 K := by
  unfold R0
  exact div_pos (I1_pos K hK) (I0_pos K)

/-- **`R₀(K) < K/2` for `K > 0`.** The function `g(K) = K/2 − R₀(K)` vanishes at 0 and has derivative
`R₀/K + R₀² − 1/2` on `(0, ∞)`, which `scha_sharp` (`K(1 − R₀²) < 2R₀`) makes larger than `R₀²/2 ≥ 0`; so `g` is
strictly increasing on `[0, ∞)`. -/
theorem R0_lt_half {K : ℝ} (hK : 0 < K) : R0 K < K / 2 := by
  set g : ℝ → ℝ := fun x => x / 2 - R0 x with hg
  have hcont : ContinuousOn g (Ici 0) :=
    ((continuous_id.div_const 2).sub continuous_R0).continuousOn
  have hderiv : ∀ x ∈ interior (Ici (0:ℝ)), 0 < deriv g x := by
    intro x hx
    rw [interior_Ici] at hx
    have hx0 : (0:ℝ) < x := hx
    have hR := hasDerivAt_R0 x hx0.ne'
    have h1 : HasDerivAt (fun y : ℝ => y / 2) (1 / 2) x := by
      simpa using (hasDerivAt_id x).div_const 2
    have hG : HasDerivAt g (1 / 2 - (1 - R0 x ^ 2 - R0 x / x)) x := h1.sub hR
    rw [hG.deriv]
    set q := R0 x / x with hq
    have hqx : q * x = R0 x := by rw [hq]; field_simp
    have hs := scha_sharp x hx0
    have hpos : 0 < x * (R0 x ^ 2 + q - 1 / 2) := by
      nlinarith [hs, hqx, sq_nonneg (R0 x), mul_nonneg hx0.le (sq_nonneg (R0 x))]
    have hy : 0 < R0 x ^ 2 + q - 1 / 2 := by
      by_contra hneg
      push Not at hneg
      nlinarith [mul_nonpos_iff.mpr (Or.inl ⟨hx0.le, hneg⟩)]
    linarith
  have hmono : StrictMonoOn g (Ici 0) := strictMonoOn_of_deriv_pos (convex_Ici 0) hcont hderiv
  have h0 : g 0 = 0 := by simp [hg, R0_zero]
  have hlt : g 0 < g K := hmono (show (0:ℝ) ∈ Ici 0 from Set.self_mem_Ici) (show K ∈ Ici 0 from hK.le) hK
  rw [h0] at hlt
  simp only [hg] at hlt
  linarith

/-- **Below the survival line the bond decays.** If the bond's mean alignment is at most `4/r`, the bulk CLR drift
is strictly negative at every positive coupling. -/
theorem clrDrift_neg_of_alignment_le {η r c K : ℝ} (hη : 0 < η) (hr : 0 < r) (hc : c ≤ 4 / r) (hK : 0 < K) :
    clrDrift η r c K < 0 := by
  unfold clrDrift
  have hR := R0_pos hK
  have hhalf := R0_lt_half hK
  have h2K : 0 < 2 * K / r := by positivity
  have hin : c * R0 K < 2 * K / r := by
    rcases le_or_gt c 0 with h0 | h0
    · have : c * R0 K ≤ 0 := by nlinarith
      linarith
    · have h1 : c * R0 K < c * (K / 2) := mul_lt_mul_of_pos_left hhalf h0
      have h2 : c * (K / 2) ≤ 4 / r * (K / 2) := mul_le_mul_of_nonneg_right hc (by positivity)
      have h3 : 4 / r * (K / 2) = 2 * K / r := by field_simp; ring
      linarith
  have hneg : c * R0 K - 2 * K / r < 0 := by linarith
  exact mul_neg_of_pos_of_neg hη hneg

/-- **No positive equilibrium below the line** (the carried "c ≤ 2 nonexistence" of `ProjectedAscent.lean`, in CLR
form: `c r/2 ≤ 2`). -/
theorem clr_no_positive_equilibrium {η r c : ℝ} (hη : 0 < η) (hr : 0 < r) (hc : c ≤ 4 / r) :
    ¬ ∃ K, 0 < K ∧ clrDrift η r c K = 0 := by
  rintro ⟨K, hK, h0⟩
  have := clrDrift_neg_of_alignment_le hη hr hc hK
  linarith

/-- **A positive equilibrium above the line.** If the mean alignment exceeds `4/r`, the self-consistent coupling
`K = (c r/2) R₀(K)` exists (`scha_fixed_point_exists` with gain `c r/2 > 2`), and it zeroes the drift. -/
theorem clr_positive_equilibrium {η r c : ℝ} (hr : 0 < r) (hc : 4 / r < c) :
    ∃ K, 0 < K ∧ clrDrift η r c K = 0 := by
  have h4 : 4 < c * r := (div_lt_iff₀ hr).mp hc
  have hc' : 2 < c * r / 2 := by linarith
  obtain ⟨K, hK, hfix⟩ := scha_fixed_point_exists hc'
  refine ⟨K, hK, ?_⟩
  unfold clrDrift
  have hrne : r ≠ 0 := hr.ne'
  have hcR : c * R0 K = 2 * K / r := by
    field_simp
    linear_combination (-2) * hfix
  rw [hcR]
  ring

/-- **THE SURVIVAL LINE.** Under the bulk CLR a bond has a positive equilibrium coupling iff its mean alignment
exceeds `4/r`. -/
theorem clr_bond_survives_iff {η r c : ℝ} (hη : 0 < η) (hr : 0 < r) :
    (∃ K, 0 < K ∧ clrDrift η r c K = 0) ↔ 4 / r < c := by
  constructor
  · intro h
    by_contra hle
    push Not at hle
    exact clr_no_positive_equilibrium hη hr hle h
  · exact clr_positive_equilibrium hr

/-! ## Registered nodes -/

def node_R0_lt_half : NodeMeta :=
  { decl := ``R0_lt_half, rung := 0, kind := .proven, root := .mathematics,
    title := "R0(K) < K/2 for K > 0 (the von Mises mean resultant lies below its small-K tangent; from scha_sharp)",
    paper := "CLRBondCollapse.lean; closes the c <= 2 nonexistence carried in ProjectedAscent.lean" }

def node_clrDrift_neg_of_alignment_le : NodeMeta :=
  { decl := ``clrDrift_neg_of_alignment_le, rung := 0, kind := .proven, root := .rooted,
    title := "Bulk CLR: a bond with mean alignment c <= 4/r has strictly negative drift at every K > 0 (it decays)",
    paper := "CLRBondCollapse.lean; CLR.lean (A_K); v15/DESIGN.md 10.11" }

def node_clr_bond_survives_iff : NodeMeta :=
  { decl := ``clr_bond_survives_iff, rung := 0, kind := .proven, root := .rooted,
    title := "THE CLR SURVIVAL LINE: a bond has a positive equilibrium coupling under the bulk CLR iff its mean alignment exceeds 4/r (0.578 at r* = 6.92)",
    paper := "CLRBondCollapse.lean; CLR.lean; ProjectedAscent.scha_fixed_point_exists; v15/DESIGN.md 10.11" }

end Foundation.Rung0.CLRBondCollapse
