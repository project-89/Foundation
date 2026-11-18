/-
Rung 0 (substrate) — THE SETTLED LATTICE: what a lattice that learns by the bulk CLR looks like once it has stopped
moving.

THE CLAIM IN WORDS. Once a lattice that learns by the bulk CLR has SETTLED, its phases see an ordinary fixed lattice whose
couplings solve a self-consistency equation; a bond that learns never pays more for a twist than a frozen bond; and a
bond whose alignment is at or below `4/r` has no positive resting coupling.

SETTING. The bulk CLR on a bond with coupling `k` and alignment `c = cos Δφ` is `k̇ = η[R₀(k)·c − 2k/r]` (`clrDrift`,
`CLR.lean`). In-tree it is the mobility-weighted gradient `k̇ = −m(k)·(U′(k) − c)` with mobility `m(k) = η·R₀(k)` and
cost slope `U′(k) = 2k/(r·R₀(k))` (`clrDrift_eq_mobility_form`, `clrCost`, `JointCoherenceAscent.lean`). The bond energy
at coupling `k` and alignment `c` is `E(k, c) = −k·c + U(k)` (`bondEnergy`).

WHAT IS PROVEN HERE.
(A) Single bond, ABSTRACT cost. `U` differentiable on `(0,∞)` with derivative `s`, `s` strictly increasing there.
    A1 `restingCoupling_unique`, `restingCoupling_existsUnique`, `restingCoupling_strictMono`: the resting coupling
       `k*(c)` (the `k > 0` with `s k = c`) is unique, and strictly increasing in `c` ("less alignment, weaker resting
       coupling").
    A2 `bondEnergy_lt_of_ne`, `bondEnergy_le`: a resting coupling `k₀` (`s k₀ = c`) is the unique minimiser of
       `k ↦ −k·c + U(k)` on `(0,∞)` (Lagrange mean-value theorem; no convexity library needed).
    A3 `frozen_twist_cost`, `learning_twist_cost_le_frozen`, `learning_twist_cost_lt_frozen`: a frozen bond at
       coupling `k₁` pays `k₁(1 − c)` to be twisted from alignment `1` to `c`; a learning bond that re-rests at `k_c`
       pays `E(k_c, c) − E(k₁, 1) ≤ k₁(1 − c)`. The weak bound holds for EVERY `k₁ > 0` (only `k_c` must rest); the
       strict bound (`c ≠ 1`) uses `k₁` resting at alignment `1`.
    A4 `restEnergy_sub_le`, `restEnergy_sub_ge`, `restEnergy_strictAnti`: for resting points `k₁` at `c₁` and `k₂` at
       `c₂`, `−k₂(c₂ − c₁) ≤ E(c₂) − E(c₁) ≤ −k₁(c₂ − c₁)` (envelope bounds; each bound needs only ONE of the two to
       rest); hence the resting energy strictly decreases in the alignment.
(B) CLR instance.
    B1 `R0_lt_half` (`R₀(k) < k/2` for `k > 0`; NEW here, from `gS1_strictAnti` and `tendsto_ratio_zero`),
       `ratio_strictMonoOn` (`k/R₀(k)` strictly increasing), `clrCostSlope_strictMonoOn` (the CLR cost slope is strictly
       increasing for `r > 0`), `four_div_lt_clrCostSlope` (`U′(k) > 4/r` for every `k > 0`).
    B2 `clrDrift_neg_of_le_four_div` (the DEATH LINE: `c ≤ 4/r`, `η > 0`, `r > 0` ⇒ drift `< 0` at every `k > 0`),
       `four_div_lt_of_rest` (a positive resting coupling forces `c > 4/r`), `clrDrift_eq_zero_iff` (rest ⇔ `U′(k) = c`),
       `clr_resting_existsUnique_iff` (a positive resting coupling exists, and is then unique, IFF `c > 4/r`; existence
       rides `Bessel.scha_fixed_point_existsUnique_uncond`).
    B3 `clr_restingCoupling_strictMono`, `clr_learning_twist_cost_le_frozen`, `clr_learning_twist_cost_lt_frozen`:
       A1 and A3 for the CLR drift (`U = clrCost r`).
(C) Settled states of the thermal joint flow (`ThermalJointCoherenceAscent.lean`, finite phase alphabet).
    `eq_of_entropyProduction_eq_zero`, `entropyProduction_eq_zero_iff_eq` (NEW here, not in-tree before): for
       complete-support rates in detailed balance with `g`, zero entropy production at `p` forces `p = g` (and
       conversely).
    `thermal_settled`: with every mobility `m_e > 0` and `T > 0`, if `d/dt 𝒞_T = 0` at time `t` then `σ(q) = 0`,
       `q = Gibbs_T(k)`, and `U′(k_e) = ⟨c_e⟩_{Gibbs_T(k)}` on every bond (the self-consistency equation).
    `thermal_settled_iff`: the converse also holds (`d/dt 𝒞_T = 0` ⇔ Gibbs + self-consistency).
    `thermal_clr_settled`: the CLR instance; in a settled lattice with positive couplings every bond's Gibbs
       alignment satisfies `2k_e/(r·R₀(k_e)) = ⟨c_e⟩_{Gibbs_T(k)}` and lies strictly above the death line `4/r`.
(D) The fold condition (plain calculus). `fold_slopes`: a double root of `f(x) = u(x/T) − s(x)` at `k` (`f k = 0`,
    `f′(k) = 0`) gives `s(k) = u(k/T)` and `s′(k) = u′(k/T)/T`. `fold_elasticity_eq`: hence the elasticities agree,
    `(k/T)·u′(k/T)/u(k/T) = k·s′(k)/s(k)` (meaningful when `T ≠ 0` and `u(k/T) ≠ 0`; Lean's `x/0 = 0` makes the
    identity hold without those hypotheses, so they are not taken). `fold_of_elasticity_eq`: the converse (root +
    equal elasticities + `k ≠ 0` + `u(k/T) ≠ 0` ⇒ `f′(k) = 0`).
(E) Stability (17 November). `stable_iff_elasticity_lt`: at a root `u(k/T) = s(k)` with `s(k) > 0`, the bracket
    `u(x/T) − s(x)` falls through the root iff `(k/T)·u′/u < k·s′/s`. `stable_elasticity_lt_one`: if the rule's cost
    elasticity is below one, a stable resting coupling needs the lattice's alignment elasticity below one.
    `clrCostSlope_hasDerivAt`, `clrCostSlope_elasticity_eq`, `clrCostSlope_elasticity_lt_one`: the bulk CLR's cost
    elasticity is `1 − k·R₀′(k)/R₀(k) = 2 + k·R₀(k) − k/R₀(k)`, below one at every `k > 0` (from `R0_deriv_pos`).
    `clr_stable_elasticity_lt_one`: so a stable resting coupling of the bulk CLR needs the lattice's alignment
    elasticity below one. What the lattice's alignment `u` is, and where its elasticity is below one, is NOT in Lean
    (it is measured: the fixed-lattice table of DESIGN 11.281).

HONEST SCOPE (do not round up).
- FINITE ALPHABET. (C) lives on a finite phase-configuration set with complete-support rates
  (`StrictFiniteMarkovRates`), as in `ThermalJointCoherenceAscent.lean`. The torus / diffusion limit is not covered.
- ENSEMBLE ALIGNMENT. In (C) the couplings are driven by the ensemble alignment `⟨c_e⟩_q`, not by a single sampled
  configuration. A lattice whose couplings follow instantaneous noisy alignments is not covered.
- "SETTLED" IS A HYPOTHESIS. (C) characterises the instants at which the thermal capital's rate is zero. Nothing here
  says that a trajectory reaches or approaches such a state, nor that a simulation settles; convergence of the
  coupled flow is not proved.
- (A) is single-bond. A1-A4 compare resting points of one bond at different alignments; in a lattice the alignment
  of a bond is itself set by the others. The "frozen bond" of A3 is the same bond held at its aligned resting coupling.
- HOMOGENEOUS CLOSURE IN (D) IS AN ASSUMPTION. (D) is calculus about two scalar functions. Reading `s` as the CLR cost
  slope and `u(β)` as the Gibbs mean alignment of a homogeneous lattice at coupling-over-temperature `β`, so that the
  settled self-consistency of (C) reduces to `s(k) = u(k/T)`, requires every bond to share one coupling and one mean
  alignment. That reduction is NOT derived here; nor is the existence of the fold, nor the claim that the living and
  unstable branches meet there as `T` rises.
- The death line `c ≤ 4/r` is a statement about one bond's drift at fixed alignment `c`. The alignment `c` itself is
  bounded by `1`, so for `r ≤ 4` no bond has a positive resting coupling at any alignment.
- `R0_lt_half` was carried as frontier in `ProjectedAscent.lean` and noted "true but not in the tree" in
  `JointCoherenceAscentExtensions.lean`; it is proved here from in-tree facts (`gS1_strictAnti`, `tendsto_ratio_zero`).
  The `CLRBondCollapse` file named in project notes for 2026-10-19 is not in the library.
- PRIOR ART. A2-A4 are the standard Legendre-transform / envelope facts for a convex cost; the fold condition is the
  standard tangency condition for a double root. Nothing here is claimed as new mathematics.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.JointCoherenceAscent
import Foundation.Rung0_Substrate.JointCoherenceConvergence
import Foundation.Rung0_Substrate.JointCoherenceConvergenceUC
import Foundation.Rung0_Substrate.WeylDenominator
import Foundation.Rung0_Substrate.BesselTuran
import Foundation.Rung0_Substrate.R0Monotone
import Foundation.Rung0_Substrate.FiniteMarkovThermodynamics
import Foundation.Rung0_Substrate.ThermalJointCoherenceAscent

namespace Foundation.Rung0

namespace SettledLattice

open Foundation.Meta
open Set Filter Topology
open JointCoherenceAscent

noncomputable section

/-! ## (A) Single bond, abstract strictly convex cost -/

/-- The bond energy at coupling `k` and alignment `c`: `E(k, c) = −k·c + U(k)`. -/
def bondEnergy (U : ℝ → ℝ) (k c : ℝ) : ℝ := -k * c + U k

section Abstract

variable {U s : ℝ → ℝ}

/-- **A1 (uniqueness).** With a strictly increasing cost slope `s` on `(0,∞)`, two positive resting couplings at the
same alignment coincide. -/
theorem restingCoupling_unique (hs : StrictMonoOn s (Ioi 0)) {k1 k2 c : ℝ} (hk1 : 0 < k1) (hk2 : 0 < k2)
    (h1 : s k1 = c) (h2 : s k2 = c) : k1 = k2 :=
  hs.injOn (mem_Ioi.mpr hk1) (mem_Ioi.mpr hk2) (h1.trans h2.symm)

/-- **A1 (existence-uniqueness).** For `c` in the range of `s` on `(0,∞)`, the resting coupling is unique. -/
theorem restingCoupling_existsUnique (hs : StrictMonoOn s (Ioi 0)) {c : ℝ} (hc : ∃ k, 0 < k ∧ s k = c) :
    ∃! k, 0 < k ∧ s k = c := by
  obtain ⟨k0, hk0, h0⟩ := hc
  exact ⟨k0, ⟨hk0, h0⟩, fun k ⟨hk, hkc⟩ => restingCoupling_unique hs hk hk0 hkc h0⟩

/-- **A1 (monotone).** Less alignment, weaker resting coupling: if `s k₁ = c₁`, `s k₂ = c₂` and `c₁ < c₂`, then
`k₁ < k₂`. -/
theorem restingCoupling_strictMono (hs : StrictMonoOn s (Ioi 0)) {k1 k2 c1 c2 : ℝ} (hk1 : 0 < k1) (hk2 : 0 < k2)
    (h1 : s k1 = c1) (h2 : s k2 = c2) (hc : c1 < c2) : k1 < k2 := by
  rw [← h1, ← h2] at hc
  exact (hs.lt_iff_lt (mem_Ioi.mpr hk1) (mem_Ioi.mpr hk2)).mp hc

/-- **A2 (strict minimum).** If `U′ = s` on `(0,∞)`, `s` is strictly increasing there and `s k₀ = c`, then `k₀` is the
unique minimiser of the bond energy `k ↦ −k·c + U(k)` on `(0,∞)`: every other `k > 0` has strictly larger energy.
Proof: Lagrange's mean-value theorem on `[min, max]` of `k, k₀`; the slope `s ξ − c` has the sign of `ξ − k₀`. -/
theorem bondEnergy_lt_of_ne (hU : ∀ k, 0 < k → HasDerivAt U (s k) k) (hs : StrictMonoOn s (Ioi 0))
    {k0 k c : ℝ} (hk0 : 0 < k0) (hk : 0 < k) (hrest : s k0 = c) (hne : k ≠ k0) :
    bondEnergy U k0 c < bondEnergy U k c := by
  have hf : ∀ x, 0 < x → HasDerivAt (fun y => U y - c * y) (s x - c) x := by
    intro x hx
    have h := (hU x hx).sub ((hasDerivAt_id' x).const_mul c)
    convert h using 1
    ring
  have hcont : ∀ a b : ℝ, 0 < a → ContinuousOn (fun y => U y - c * y) (Icc a b) :=
    fun a b ha x hx => (hf x (lt_of_lt_of_le ha hx.1)).continuousAt.continuousWithinAt
  have key : U k0 - c * k0 < U k - c * k := by
    rcases hne.lt_or_gt with hlt | hgt
    · -- k < k0: the slope on (k, k0) is negative
      obtain ⟨ξ, hξ, hξeq⟩ := exists_hasDerivAt_eq_slope (fun y => U y - c * y) (fun x => s x - c) hlt
        (hcont k k0 hk) (fun x hx => hf x (lt_trans hk hx.1))
      have hden : 0 < k0 - k := sub_pos.mpr hlt
      have h2 : (s ξ - c) * (k0 - k) = (U k0 - c * k0) - (U k - c * k) :=
        (eq_div_iff hden.ne').mp hξeq
      have hsξ : s ξ < s k0 := hs (mem_Ioi.mpr (lt_trans hk hξ.1)) (mem_Ioi.mpr hk0) hξ.2
      have h3 : (s ξ - c) * (k0 - k) < 0 := mul_neg_of_neg_of_pos (by linarith) hden
      linarith
    · -- k0 < k: the slope on (k0, k) is positive
      obtain ⟨ξ, hξ, hξeq⟩ := exists_hasDerivAt_eq_slope (fun y => U y - c * y) (fun x => s x - c) hgt
        (hcont k0 k hk0) (fun x hx => hf x (lt_trans hk0 hx.1))
      have hden : 0 < k - k0 := sub_pos.mpr hgt
      have h2 : (s ξ - c) * (k - k0) = (U k - c * k) - (U k0 - c * k0) :=
        (eq_div_iff hden.ne').mp hξeq
      have hsξ : s k0 < s ξ := hs (mem_Ioi.mpr hk0) (mem_Ioi.mpr (lt_trans hk0 hξ.1)) hξ.1
      have h3 : 0 < (s ξ - c) * (k - k0) := mul_pos (by linarith) hden
      linarith
  unfold bondEnergy
  linarith

/-- **A2 (minimum form).** A resting coupling `k₀` (`s k₀ = c`) minimises the bond energy at fixed alignment `c`:
`−k₀·c + U(k₀) ≤ −k·c + U(k)` for every `k > 0`. -/
theorem bondEnergy_le (hU : ∀ k, 0 < k → HasDerivAt U (s k) k) (hs : StrictMonoOn s (Ioi 0))
    {k0 k c : ℝ} (hk0 : 0 < k0) (hk : 0 < k) (hrest : s k0 = c) :
    bondEnergy U k0 c ≤ bondEnergy U k c := by
  rcases eq_or_ne k k0 with h | h
  · rw [h]
  · exact (bondEnergy_lt_of_ne hU hs hk0 hk hrest h).le

/-- **A4 (upper envelope bound).** Let `k₂` rest at `c₂` (`s k₂ = c₂`). Then for every `k₁ > 0` and every `c₁`
(in particular for `k₁` resting at `c₁`): `E(k₂, c₂) − E(k₁, c₁) ≤ −k₁·(c₂ − c₁)`. (A2 at alignment `c₂`, tested
against `k₁`; only `k₂` needs to rest.) -/
theorem restEnergy_sub_le (hU : ∀ k, 0 < k → HasDerivAt U (s k) k) (hs : StrictMonoOn s (Ioi 0))
    {k1 k2 c1 c2 : ℝ} (hk1 : 0 < k1) (hk2 : 0 < k2) (h2 : s k2 = c2) :
    bondEnergy U k2 c2 - bondEnergy U k1 c1 ≤ -k1 * (c2 - c1) := by
  have hmin := bondEnergy_le hU hs hk2 hk1 h2
  have e : bondEnergy U k1 c2 = bondEnergy U k1 c1 - k1 * (c2 - c1) := by unfold bondEnergy; ring
  linarith

/-- **A4 (lower envelope bound).** Let `k₁` rest at `c₁` (`s k₁ = c₁`). Then for every `k₂ > 0` and every `c₂`
(in particular for `k₂` resting at `c₂`): `−k₂·(c₂ − c₁) ≤ E(k₂, c₂) − E(k₁, c₁)`. (A2 at alignment `c₁`, tested
against `k₂`; only `k₁` needs to rest.) -/
theorem restEnergy_sub_ge (hU : ∀ k, 0 < k → HasDerivAt U (s k) k) (hs : StrictMonoOn s (Ioi 0))
    {k1 k2 c1 c2 : ℝ} (hk1 : 0 < k1) (hk2 : 0 < k2) (h1 : s k1 = c1) :
    -k2 * (c2 - c1) ≤ bondEnergy U k2 c2 - bondEnergy U k1 c1 := by
  have hmin := bondEnergy_le hU hs hk1 hk2 h1
  have e : bondEnergy U k2 c1 = bondEnergy U k2 c2 + k2 * (c2 - c1) := by unfold bondEnergy; ring
  linarith

/-- **A4 (monotone).** The resting energy strictly decreases with alignment: if `k₂` rests at `c₂` and `c₁ < c₂`, then
`E(k₂, c₂) < E(k₁, c₁)` for every `k₁ > 0` (in particular for `k₁` resting at `c₁`). -/
theorem restEnergy_strictAnti (hU : ∀ k, 0 < k → HasDerivAt U (s k) k) (hs : StrictMonoOn s (Ioi 0))
    {k1 k2 c1 c2 : ℝ} (hk1 : 0 < k1) (hk2 : 0 < k2) (h2 : s k2 = c2) (hc : c1 < c2) :
    bondEnergy U k2 c2 < bondEnergy U k1 c1 := by
  have h := restEnergy_sub_le (c1 := c1) hU hs hk1 hk2 h2
  have hpos : 0 < k1 * (c2 - c1) := mul_pos hk1 (sub_pos.mpr hc)
  linarith

/-- **A3 (frozen cost).** A bond frozen at coupling `k₁` pays exactly `k₁·(1 − c)` to be twisted from alignment `1` to
alignment `c`. -/
theorem frozen_twist_cost (U : ℝ → ℝ) (k1 c : ℝ) :
    bondEnergy U k1 c - bondEnergy U k1 1 = k1 * (1 - c) := by
  unfold bondEnergy; ring

/-- **A3 (a learning bond pays at most what a frozen bond pays).** Let `k_c` rest at alignment `c`. A bond that sits at
coupling `k₁ > 0` under full alignment and, once twisted to `c`, re-rests at `k_c` pays
`E(k_c, c) − E(k₁, 1) ≤ k₁·(1 − c)`, the frozen bond's cost (`frozen_twist_cost`). In the intended reading `k₁` rests at
alignment `1`; the bound holds for every `k₁ > 0`, so that hypothesis is not needed. -/
theorem learning_twist_cost_le_frozen (hU : ∀ k, 0 < k → HasDerivAt U (s k) k) (hs : StrictMonoOn s (Ioi 0))
    {k1 kc c : ℝ} (hk1 : 0 < k1) (hkc : 0 < kc) (hc : s kc = c) :
    bondEnergy U kc c - bondEnergy U k1 1 ≤ k1 * (1 - c) := by
  have h := restEnergy_sub_le (c1 := 1) hU hs hk1 hkc hc
  linarith

/-- **A3 (strict).** If the twist is real (`c ≠ 1`), the learning bond pays strictly less than the frozen bond. -/
theorem learning_twist_cost_lt_frozen (hU : ∀ k, 0 < k → HasDerivAt U (s k) k) (hs : StrictMonoOn s (Ioi 0))
    {k1 kc c : ℝ} (hk1 : 0 < k1) (hkc : 0 < kc) (h1 : s k1 = 1) (hc : s kc = c) (hc1 : c ≠ 1) :
    bondEnergy U kc c - bondEnergy U k1 1 < k1 * (1 - c) := by
  have hne : k1 ≠ kc := by
    intro h
    apply hc1
    rw [← hc, ← h, h1]
  have hlt := bondEnergy_lt_of_ne hU hs hkc hk1 hc hne
  have e := frozen_twist_cost U k1 c
  linarith

end Abstract

/-! ## (B) The CLR instance -/

/-- `k / R₀(k)` is strictly increasing on `(0,∞)` (equivalent to `gS1_strictAnti`: `R₀(k)/k` strictly decreasing). -/
theorem ratio_strictMonoOn : StrictMonoOn (fun k => k / Bessel.R0 k) (Ioi 0) := by
  intro a ha b hb hab
  have ha' : (0 : ℝ) < a := ha
  have hb' : (0 : ℝ) < b := hb
  have hRa := JointCoherenceConvergence.R0_pos_of_pos a ha'
  have hRb := JointCoherenceConvergence.R0_pos_of_pos b hb'
  have h : Bessel.R0 b / b < Bessel.R0 a / a := gS1_strictAnti ha hb hab
  rw [div_lt_div_iff₀ hb' ha'] at h
  show a / Bessel.R0 a < b / Bessel.R0 b
  rw [div_lt_div_iff₀ hRa hRb]
  linarith

/-- `k / R₀(k) > 2` for every `k > 0`: the ratio is strictly increasing and tends to `2` as `k → 0⁺`
(`tendsto_ratio_zero`). -/
theorem two_lt_ratio {k : ℝ} (hk : 0 < k) : 2 < k / Bessel.R0 k := by
  have hk2 : (0 : ℝ) < k / 2 := by positivity
  have hle : 2 ≤ (k / 2) / Bessel.R0 (k / 2) := by
    refine le_of_tendsto JointCoherenceConvergenceUC.tendsto_ratio_zero ?_
    filter_upwards [Ioo_mem_nhdsGT hk2] with x hx
    exact ratio_strictMonoOn.monotoneOn (mem_Ioi.mpr hx.1) (mem_Ioi.mpr hk2) hx.2.le
  have hlt : (k / 2) / Bessel.R0 (k / 2) < k / Bessel.R0 k :=
    ratio_strictMonoOn (mem_Ioi.mpr hk2) (mem_Ioi.mpr hk) (by linarith)
  linarith

/-- **`R₀(k) < k/2` for every `k > 0`** (the sharp small-coupling bound; `R₀′(0) = 1/2` and `R₀(k)/k` strictly
decreasing). Previously carried as frontier (`ProjectedAscent.lean`) and noted as not in the tree
(`JointCoherenceAscentExtensions.lean`); proved here from `gS1_strictAnti` and `tendsto_ratio_zero`. -/
theorem R0_lt_half {k : ℝ} (hk : 0 < k) : Bessel.R0 k < k / 2 := by
  have hR := JointCoherenceConvergence.R0_pos_of_pos k hk
  have h := two_lt_ratio hk
  rw [lt_div_iff₀ hR] at h
  linarith

/-- The CLR cost slope as `(2/r)·(k/R₀(k))`. -/
theorem clrCostSlope_eq_ratio (r k : ℝ) : clrCostSlope r k = 2 / r * (k / Bessel.R0 k) := by
  unfold clrCostSlope
  rw [div_mul_div_comm]

/-- **B1 (strictly increasing cost slope).** For `r > 0` the CLR cost slope `U′(k) = 2k/(r·R₀(k))` is strictly
increasing on `(0,∞)`; so the CLR cost `clrCost r` is strictly convex there and A1-A4 apply to it. -/
theorem clrCostSlope_strictMonoOn {r : ℝ} (hr : 0 < r) : StrictMonoOn (clrCostSlope r) (Ioi 0) := by
  intro a ha b hb hab
  rw [clrCostSlope_eq_ratio, clrCostSlope_eq_ratio]
  exact mul_lt_mul_of_pos_left (ratio_strictMonoOn ha hb hab) (by positivity)

/-- **B1 (the `4/r` floor).** For `r > 0` and `k > 0`, the CLR cost slope exceeds `4/r`: `2k/(r·R₀(k)) > 4/r`
(from `R₀(k) < k/2`). -/
theorem four_div_lt_clrCostSlope {r k : ℝ} (hr : 0 < r) (hk : 0 < k) : 4 / r < clrCostSlope r k := by
  rw [clrCostSlope_eq_ratio]
  have h := two_lt_ratio hk
  have h2r : 0 < 2 / r := by positivity
  calc 4 / r = 2 / r * 2 := by ring
    _ < 2 / r * (k / Bessel.R0 k) := mul_lt_mul_of_pos_left h h2r

/-- **B2 (the DEATH LINE).** If the alignment is at or below `4/r` (`η > 0`, `r > 0`), the bulk CLR drift is strictly
negative at every positive coupling: there is no positive resting coupling, and every positive coupling decays. -/
theorem clrDrift_neg_of_le_four_div {η r c k : ℝ} (hη : 0 < η) (hr : 0 < r) (hc : c ≤ 4 / r) (hk : 0 < k) :
    clrDrift η r c k < 0 := by
  rw [clrDrift_eq_mobility_form η r c k hk hr.ne']
  have hm : 0 < clrMobility η k := mul_pos hη (JointCoherenceConvergence.R0_pos_of_pos k hk)
  have hs := four_div_lt_clrCostSlope hr hk
  have hgap : 0 < clrCostSlope r k - c := by linarith
  have hprod := mul_pos hm hgap
  linarith

/-- **B2 (converse).** A positive resting coupling of the bulk CLR (`η > 0`, `r > 0`) forces the alignment strictly
above the death line: `c > 4/r`. -/
theorem four_div_lt_of_rest {η r c k : ℝ} (hη : 0 < η) (hr : 0 < r) (hk : 0 < k)
    (hrest : clrDrift η r c k = 0) : 4 / r < c := by
  by_contra h
  have := clrDrift_neg_of_le_four_div hη hr (not_lt.mp h) hk
  linarith

/-- Rest of the bulk CLR at a positive coupling is exactly `U′(k) = c` (the mobility `η R₀(k)` is nonzero). -/
theorem clrDrift_eq_zero_iff {η r c k : ℝ} (hη : η ≠ 0) (hr : r ≠ 0) (hk : 0 < k) :
    clrDrift η r c k = 0 ↔ clrCostSlope r k = c := by
  rw [clrDrift_eq_mobility_form η r c k hk hr]
  have hm : clrMobility η k ≠ 0 := mul_ne_zero hη (JointCoherenceConvergence.R0_pos_of_pos k hk).ne'
  constructor
  · intro h
    have h' := (mul_eq_zero.mp h).resolve_left (neg_ne_zero.mpr hm)
    linarith
  · intro h
    rw [h, sub_self, mul_zero]

/-- **B2 (existence-uniqueness iff).** For `η > 0`, `r > 0`: the bulk CLR at alignment `c` has a positive resting
coupling, and then exactly one, IFF `c > 4/r`. Existence rides `Bessel.scha_fixed_point_existsUnique_uncond`
(`(r/2)·c > 2`); uniqueness is A1 with `clrCostSlope_strictMonoOn`. -/
theorem clr_resting_existsUnique_iff {η r c : ℝ} (hη : 0 < η) (hr : 0 < r) :
    (∃! k, 0 < k ∧ clrDrift η r c k = 0) ↔ 4 / r < c := by
  constructor
  · rintro ⟨k, ⟨hk, hrest⟩, -⟩
    exact four_div_lt_of_rest hη hr hk hrest
  · intro hc
    have hc' : 2 < r / 2 * c := by
      rw [div_lt_iff₀ hr] at hc
      linarith
    obtain ⟨K, ⟨hK, hKfix⟩, -⟩ := Bessel.scha_fixed_point_existsUnique_uncond hc'
    have e : 2 * K / r = c * Bessel.R0 K := by
      rw [div_eq_iff hr.ne']
      linear_combination 2 * hKfix
    have hrest : clrDrift η r c K = 0 := by
      unfold clrDrift
      rw [e, sub_self, mul_zero]
    refine ⟨K, ⟨hK, hrest⟩, ?_⟩
    rintro k ⟨hk, hk0⟩
    exact restingCoupling_unique (clrCostSlope_strictMonoOn hr) hk hK
      ((clrDrift_eq_zero_iff hη.ne' hr.ne' hk).mp hk0) ((clrDrift_eq_zero_iff hη.ne' hr.ne' hK).mp hrest)

/-- **B3 (A1 for the CLR).** Two positive resting couplings of the bulk CLR at alignments `c₁ < c₂` satisfy `k₁ < k₂`:
less alignment, weaker resting coupling. -/
theorem clr_restingCoupling_strictMono {η r c1 c2 k1 k2 : ℝ} (hη : 0 < η) (hr : 0 < r) (hk1 : 0 < k1) (hk2 : 0 < k2)
    (h1 : clrDrift η r c1 k1 = 0) (h2 : clrDrift η r c2 k2 = 0) (hc : c1 < c2) : k1 < k2 :=
  restingCoupling_strictMono (clrCostSlope_strictMonoOn hr) hk1 hk2
    ((clrDrift_eq_zero_iff hη.ne' hr.ne' hk1).mp h1) ((clrDrift_eq_zero_iff hη.ne' hr.ne' hk2).mp h2) hc

/-- **B3 (A3 for the CLR).** With the CLR cost `U = clrCost r`: a bond at coupling `k₁ > 0` under full alignment
(in the intended reading, its resting coupling there) that re-rests at `k_c` under alignment `c` pays
`E(k_c, c) − E(k₁, 1) ≤ k₁(1 − c)`, at most the frozen bond's twist cost. -/
theorem clr_learning_twist_cost_le_frozen {η r c k1 kc : ℝ} (hη : 0 < η) (hr : 0 < r) (hk1 : 0 < k1)
    (hkc : 0 < kc) (hc : clrDrift η r c kc = 0) :
    bondEnergy (clrCost r) kc c - bondEnergy (clrCost r) k1 1 ≤ k1 * (1 - c) :=
  learning_twist_cost_le_frozen (fun k hk => clrCost_hasDerivAt r k hk) (clrCostSlope_strictMonoOn hr) hk1 hkc
    ((clrDrift_eq_zero_iff hη.ne' hr.ne' hkc).mp hc)

/-- **B3 (strict, for the CLR).** If `k₁` rests at full alignment, `k_c` rests at `c`, and `c ≠ 1`, the learning bond
pays strictly less than the frozen bond. -/
theorem clr_learning_twist_cost_lt_frozen {η r c k1 kc : ℝ} (hη : 0 < η) (hr : 0 < r) (hk1 : 0 < k1)
    (hkc : 0 < kc) (h1 : clrDrift η r 1 k1 = 0) (hc : clrDrift η r c kc = 0) (hc1 : c ≠ 1) :
    bondEnergy (clrCost r) kc c - bondEnergy (clrCost r) k1 1 < k1 * (1 - c) :=
  learning_twist_cost_lt_frozen (fun k hk => clrCost_hasDerivAt r k hk) (clrCostSlope_strictMonoOn hr) hk1 hkc
    ((clrDrift_eq_zero_iff hη.ne' hr.ne' hk1).mp h1) ((clrDrift_eq_zero_iff hη.ne' hr.ne' hkc).mp hc) hc1

/-! ## (C) Settled states of the thermal joint flow -/

section Thermal

open FiniteMarkovThermodynamics

section Markov

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- **Zero entropy production pins the law.** For complete-support rates in detailed balance with `g`, a strict law
`p` with zero entropy production equals `g`: edge balance `p_i q_ij = p_j q_ji` and `g_i q_ij = g_j q_ji` with
`q_ji > 0` give `p_i g_j = g_i p_j`; summing over `j` gives `p_i = g_i`. -/
theorem eq_of_entropyProduction_eq_zero (rates : StrictFiniteMarkovRates ι)
    (p g : StrictProbabilityDistribution ι) (hbal : rates.DetailedBalance g)
    (hσ : rates.entropyProduction p = 0) : ∀ i, p.probability i = g.probability i := by
  have hedge := (rates.entropyProduction_eq_zero_iff_edgeBalance p).mp hσ
  have hcross : ∀ i j, p.probability i * g.probability j = g.probability i * p.probability j := by
    intro i j
    by_cases hij : i = j
    · subst hij; ring
    · have hq : 0 < rates.rate j i := rates.offDiagonal_positive j i (Ne.symm hij)
      have he : p.probability i * rates.rate i j = p.probability j * rates.rate j i := hedge i j
      have hb : g.probability i * rates.rate i j = g.probability j * rates.rate j i := hbal i j
      have key : (p.probability i * g.probability j - g.probability i * p.probability j) * rates.rate j i = 0 := by
        linear_combination (-p.probability i) * hb + g.probability i * he
      have := (mul_eq_zero.mp key).resolve_right hq.ne'
      linarith
  intro i
  calc p.probability i = p.probability i * ∑ j, g.probability j := by rw [g.total, mul_one]
    _ = ∑ j, p.probability i * g.probability j := by rw [Finset.mul_sum]
    _ = ∑ j, g.probability i * p.probability j := Finset.sum_congr rfl fun j _ => hcross i j
    _ = g.probability i * ∑ j, p.probability j := by rw [Finset.mul_sum]
    _ = g.probability i := by rw [p.total, mul_one]

/-- **Zero entropy production ⇔ equilibrium** (complete-support rates in detailed balance with `g`). -/
theorem entropyProduction_eq_zero_iff_eq (rates : StrictFiniteMarkovRates ι)
    (p g : StrictProbabilityDistribution ι) (hbal : rates.DetailedBalance g) :
    rates.entropyProduction p = 0 ↔ ∀ i, p.probability i = g.probability i := by
  refine ⟨eq_of_entropyProduction_eq_zero rates p g hbal, fun hpg => ?_⟩
  rw [rates.entropyProduction_eq_zero_iff_edgeBalance p]
  intro i j
  show p.probability i * rates.rate i j = p.probability j * rates.rate j i
  rw [hpg i, hpg j]
  exact hbal i j

end Markov

open ThermalJointCoherenceAscent

variable {Ω : Type*} [Fintype Ω] [Nonempty Ω] [DecidableEq Ω] {m : ℕ}

/-- **SETTLED ⇔ GIBBS + SELF-CONSISTENCY (general mobility).** In the setting of `thermal_joint_dissipation` with
`T > 0` and every mobility `m_e > 0`: the thermal free capital's rate is zero at `t` IFF the phase law is the Gibbs law
of the current couplings, `q = Gibbs_T(k)`, and every bond satisfies the self-consistency `U′(k_e) = ⟨c_e⟩_{Gibbs_T(k)}`.
So a settled learning lattice is, for its phases, an ordinary fixed lattice at the couplings `k`, and those couplings
solve `U′(k_e) = ⟨c_e⟩_{Gibbs_T(k)}`. -/
theorem thermal_settled_iff (T : ℝ) (hT : 0 < T) (c : Ω → Fin m → ℝ) (U u mob : ℝ → ℝ)
    (q : ℝ → Ω → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (rates : StrictFiniteMarkovRates Ω) (p : StrictProbabilityDistribution Ω)
    (hbal : rates.DetailedBalance (gibbs T c (k t)))
    (hvalue : ∀ ω, q t ω = p.probability ω)
    (hq : ∀ ω, HasDerivAt (fun s => q s ω) (rates.probabilityVelocity p ω) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (-(mob (k t e)) * (u (k t e) - meanAlign c p.probability e)) t)
    (hU : ∀ e, HasDerivAt U (u (k t e)) (k t e))
    (hmob : ∀ e, 0 < mob (k t e)) :
    deriv (fun s => thermalCapital T U c (q s) (k s)) t = 0 ↔
      (∀ ω, p.probability ω = (gibbs T c (k t)).probability ω) ∧
        ∀ e, u (k t e) = meanAlign c (gibbs T c (k t)).probability e := by
  have hD := thermal_joint_dissipation T hT.ne' c U u mob q k t rates p hbal hvalue hq hk hU
  rw [hD.deriv]
  have hσ0 := rates.entropyProduction_nonnegative p
  have hterm : ∀ e, 0 ≤ mob (k t e) * (u (k t e) - meanAlign c p.probability e) ^ 2 :=
    fun e => mul_nonneg (hmob e).le (sq_nonneg _)
  have hsum0 : 0 ≤ ∑ e, mob (k t e) * (u (k t e) - meanAlign c p.probability e) ^ 2 :=
    Finset.sum_nonneg fun e _ => hterm e
  have hmeanEq : (∀ ω, p.probability ω = (gibbs T c (k t)).probability ω) →
      ∀ e, meanAlign c p.probability e = meanAlign c (gibbs T c (k t)).probability e := by
    intro hpg e
    unfold meanAlign
    exact Finset.sum_congr rfl fun ω _ => by rw [hpg ω]
  constructor
  · intro hzero
    have hTσ0 := mul_nonneg hT.le hσ0
    have hTσ : T * rates.entropyProduction p = 0 := by linarith
    have hσ : rates.entropyProduction p = 0 := (mul_eq_zero.mp hTσ).resolve_left hT.ne'
    have hsum : ∑ e, mob (k t e) * (u (k t e) - meanAlign c p.probability e) ^ 2 = 0 := by linarith
    have hpg := eq_of_entropyProduction_eq_zero rates p (gibbs T c (k t)) hbal hσ
    refine ⟨hpg, fun e => ?_⟩
    have he := (Finset.sum_eq_zero_iff_of_nonneg (fun e _ => hterm e)).mp hsum e (Finset.mem_univ e)
    have hsq : (u (k t e) - meanAlign c p.probability e) ^ 2 = 0 :=
      (mul_eq_zero.mp he).resolve_left (hmob e).ne'
    have hz : u (k t e) - meanAlign c p.probability e = 0 := (pow_eq_zero_iff two_ne_zero).mp hsq
    rw [← hmeanEq hpg e]
    linarith
  · rintro ⟨hpg, hself⟩
    have hσ : rates.entropyProduction p = 0 :=
      (entropyProduction_eq_zero_iff_eq rates p (gibbs T c (k t)) hbal).mpr hpg
    have hsum : ∑ e, mob (k t e) * (u (k t e) - meanAlign c p.probability e) ^ 2 = 0 := by
      refine Finset.sum_eq_zero fun e _ => ?_
      rw [hmeanEq hpg e, hself e, sub_self]
      ring
    rw [hσ, hsum]
    ring

/-- **SETTLED STATE (general mobility, forward form).** Under the hypotheses of `thermal_settled_iff`, a zero capital
rate at `t` forces zero entropy production `σ(q) = 0`, the Gibbs law `q = Gibbs_T(k)`, and the self-consistency
`U′(k_e) = ⟨c_e⟩_{Gibbs_T(k)}` on every bond. -/
theorem thermal_settled (T : ℝ) (hT : 0 < T) (c : Ω → Fin m → ℝ) (U u mob : ℝ → ℝ)
    (q : ℝ → Ω → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (rates : StrictFiniteMarkovRates Ω) (p : StrictProbabilityDistribution Ω)
    (hbal : rates.DetailedBalance (gibbs T c (k t)))
    (hvalue : ∀ ω, q t ω = p.probability ω)
    (hq : ∀ ω, HasDerivAt (fun s => q s ω) (rates.probabilityVelocity p ω) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (-(mob (k t e)) * (u (k t e) - meanAlign c p.probability e)) t)
    (hU : ∀ e, HasDerivAt U (u (k t e)) (k t e))
    (hmob : ∀ e, 0 < mob (k t e))
    (hzero : deriv (fun s => thermalCapital T U c (q s) (k s)) t = 0) :
    rates.entropyProduction p = 0 ∧
      (∀ ω, p.probability ω = (gibbs T c (k t)).probability ω) ∧
        ∀ e, u (k t e) = meanAlign c (gibbs T c (k t)).probability e := by
  obtain ⟨hpg, hself⟩ :=
    (thermal_settled_iff T hT c U u mob q k t rates p hbal hvalue hq hk hU hmob).mp hzero
  exact ⟨(entropyProduction_eq_zero_iff_eq rates p (gibbs T c (k t)) hbal).mpr hpg, hpg, hself⟩

/-- **THE SETTLED CLR LATTICE.** Noisy phases (finite alphabet, rates in detailed balance with `Gibbs_T(k)`, `T > 0`)
and the bulk A_K driven by the ensemble alignment, `η > 0`, `r > 0`, positive couplings. If the thermal capital's rate
is zero at `t`, then the phases are at the Gibbs law of the current couplings, every bond solves the self-consistency
`2k_e/(r·R₀(k_e)) = ⟨c_e⟩_{Gibbs_T(k)}`, and every bond's Gibbs alignment lies strictly above the death line `4/r`. -/
theorem thermal_clr_settled (η r T : ℝ) (hη : 0 < η) (hr : 0 < r) (hT : 0 < T)
    (c : Ω → Fin m → ℝ) (q : ℝ → Ω → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (rates : StrictFiniteMarkovRates Ω) (p : StrictProbabilityDistribution Ω)
    (hbal : rates.DetailedBalance (gibbs T c (k t)))
    (hvalue : ∀ ω, q t ω = p.probability ω)
    (hq : ∀ ω, HasDerivAt (fun s => q s ω) (rates.probabilityVelocity p ω) t)
    (hpos : ∀ e, 0 < k t e)
    (hk : ∀ e, HasDerivAt (fun s => k s e) (clrDrift η r (meanAlign c p.probability e) (k t e)) t)
    (hzero : deriv (fun s => thermalCapital T (clrCost r) c (q s) (k s)) t = 0) :
    (∀ ω, p.probability ω = (gibbs T c (k t)).probability ω) ∧
      ∀ e, clrCostSlope r (k t e) = meanAlign c (gibbs T c (k t)).probability e ∧
        4 / r < meanAlign c (gibbs T c (k t)).probability e := by
  have hk' : ∀ e, HasDerivAt (fun s => k s e)
      (-(clrMobility η (k t e)) * (clrCostSlope r (k t e) - meanAlign c p.probability e)) t := by
    intro e
    rw [← clrDrift_eq_mobility_form η r _ _ (hpos e) hr.ne']
    exact hk e
  have hU : ∀ e, HasDerivAt (clrCost r) (clrCostSlope r (k t e)) (k t e) :=
    fun e => clrCost_hasDerivAt r (k t e) (hpos e)
  have hmob : ∀ e, 0 < clrMobility η (k t e) :=
    fun e => mul_pos hη (JointCoherenceConvergence.R0_pos_of_pos _ (hpos e))
  obtain ⟨-, hpg, hself⟩ := thermal_settled T hT c (clrCost r) (clrCostSlope r) (clrMobility η) q k t rates p
    hbal hvalue hq hk' hU hmob hzero
  refine ⟨hpg, fun e => ⟨hself e, ?_⟩⟩
  rw [← hself e]
  exact four_div_lt_clrCostSlope hr (hpos e)

end Thermal

/-! ## (D) The fold condition -/

/-- **The fold, slope form.** Let `f(x) = u(x/T) − s(x)` with `u′(k/T) = u'` and `s′(k) = s'`. A double root of `f`
at `k` (`f(k) = 0`, `f′(k) = 0`) means equal values and matched slopes: `s(k) = u(k/T)` and `s′(k) = u′(k/T)/T`. -/
theorem fold_slopes (u s : ℝ → ℝ) (u' s' T k : ℝ)
    (hu : HasDerivAt u u' (k / T)) (hs : HasDerivAt s s' k)
    (hroot : u (k / T) - s k = 0)
    (hfold : HasDerivAt (fun x => u (x / T) - s x) 0 k) :
    s k = u (k / T) ∧ s' = u' / T := by
  have h1 : HasDerivAt (fun x => x / T) (1 / T) k := (hasDerivAt_id' k).div_const T
  have hcomp : HasDerivAt (fun x => u (x / T) - s x) (u' * (1 / T) - s') k := (hu.comp k h1).sub hs
  have hslope : u' * (1 / T) - s' = 0 := hcomp.unique hfold
  refine ⟨by linarith, ?_⟩
  rw [div_eq_mul_one_div]
  linarith

/-- **THE FOLD CONDITION.** Let `f(x) = u(x/T) − s(x)` with `u′(k/T) = u'` and `s′(k) = s'`. If `f` has a double root
at `k` (`f(k) = 0` and `f′(k) = 0`), the elasticities agree: `(k/T)·u′(k/T)/u(k/T) = k·s′(k)/s(k)`.
The intended hypotheses `T > 0`, `k > 0`, `u(k/T) ≠ 0` are NOT needed for the identity as stated in Lean (where
`x/0 = 0`); the identity is a statement about elasticities only when `T ≠ 0` and `u(k/T) ≠ 0` (otherwise both sides are
`0` by that convention). The content is `fold_slopes`. -/
theorem fold_elasticity_eq (u s : ℝ → ℝ) (u' s' T k : ℝ)
    (hu : HasDerivAt u u' (k / T)) (hs : HasDerivAt s s' k)
    (hroot : u (k / T) - s k = 0)
    (hfold : HasDerivAt (fun x => u (x / T) - s x) 0 k) :
    k / T * u' / u (k / T) = k * s' / s k := by
  obtain ⟨hsk, hs'⟩ := fold_slopes u s u' s' T k hu hs hroot hfold
  rw [hsk, hs']
  ring

/-- **The fold condition, converse.** If `f(x) = u(x/T) − s(x)` has a root at `k ≠ 0`, `u(k/T) ≠ 0`, and the
elasticities agree, then `f′(k) = 0`: the root is a double root. -/
theorem fold_of_elasticity_eq (u s : ℝ → ℝ) (u' s' T k : ℝ) (hk : k ≠ 0)
    (hu : HasDerivAt u u' (k / T)) (hs : HasDerivAt s s' k)
    (hroot : u (k / T) - s k = 0)
    (hel : k / T * u' / u (k / T) = k * s' / s k)
    (hne : u (k / T) ≠ 0) :
    HasDerivAt (fun x => u (x / T) - s x) 0 k := by
  have h1 : HasDerivAt (fun x => x / T) (1 / T) k := (hasDerivAt_id' k).div_const T
  have hcomp : HasDerivAt (fun x => u (x / T) - s x) (u' * (1 / T) - s') k := (hu.comp k h1).sub hs
  have hsk : s k = u (k / T) := by linarith
  rw [hsk] at hel
  have h2 : k / T * u' = k * s' := (div_left_inj' hne).mp hel
  have h3 : k * (u' * (1 / T)) = k * s' := by rw [← h2]; ring
  have h4 : u' * (1 / T) = s' := mul_left_cancel₀ hk h3
  convert hcomp using 1
  linarith

/-! ## Node records -/

/-! ### (E) Stability of a resting point: the rule's elasticity against the lattice's (17 November, the lead) -/

/-- (E1) At a root `u (k / T) = s k` with positive cost slope, the bracket `u (x / T) - s x` that drives the coupling
has a negative slope (`u' / T - s' < 0`: a stable resting coupling) if and only if the elasticity of the lattice's
alignment, `(k / T) u' / u (k / T)`, is below the elasticity of the rule's cost slope, `k s' / s k`. -/
theorem stable_iff_elasticity_lt (u s : ℝ → ℝ) (u' s' T k : ℝ) (hk : 0 < k)
    (hroot : u (k / T) = s k) (hpos : 0 < s k) :
    u' / T - s' < 0 ↔ k / T * u' / u (k / T) < k * s' / s k := by
  rw [hroot, div_eq_mul_inv (k / T * u') (s k), div_eq_mul_inv (k * s') (s k)]
  have hinv : 0 < (s k)⁻¹ := inv_pos.mpr hpos
  have h2 : k / T * u' = k * (u' / T) := by ring
  constructor
  · intro h
    have h1 : u' / T < s' := by linarith
    have h3 : k * (u' / T) < k * s' := mul_lt_mul_of_pos_left h1 hk
    rw [h2]
    exact mul_lt_mul_of_pos_right h3 hinv
  · intro h
    have h3 : k / T * u' < k * s' := lt_of_mul_lt_mul_right h hinv.le
    rw [h2] at h3
    have h1 : u' / T < s' := lt_of_mul_lt_mul_left h3 hk.le
    linarith

/-- (E2) "A lattice that learns cannot rest where it cooperates too strongly." If the rule's cost elasticity is
below one at `k`, a stable resting coupling needs the lattice's alignment elasticity below one there. (For the
bulk CLR the hypothesis `hrule` is `clrCostSlope_elasticity_lt_one` below.) -/
theorem stable_elasticity_lt_one (u s : ℝ → ℝ) (u' s' T k : ℝ) (hk : 0 < k)
    (hroot : u (k / T) = s k) (hpos : 0 < s k) (hstable : u' / T - s' < 0) (hrule : k * s' / s k < 1) :
    k / T * u' / u (k / T) < 1 :=
  lt_trans ((stable_iff_elasticity_lt u s u' s' T k hk hroot hpos).mp hstable) hrule

/-- (E3) The slope of the CLR cost slope. For `r ≠ 0` and `k > 0`,
`d/dk [2k/(r·R₀(k))] = 2(R₀(k) − k·R₀′(k)) / (r·R₀(k)²)` with `R₀′(k) = 1 − R₀(k)² − R₀(k)/k`
(`Bessel.hasDerivAt_R0`). -/
theorem clrCostSlope_hasDerivAt {r k : ℝ} (hr : r ≠ 0) (hk : 0 < k) :
    HasDerivAt (clrCostSlope r)
      (2 * (Bessel.R0 k - k * (1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k)) / (r * Bessel.R0 k ^ 2)) k := by
  have hR0 : Bessel.R0 k ≠ 0 := (JointCoherenceConvergence.R0_pos_of_pos k hk).ne'
  have hnum : HasDerivAt (fun x : ℝ => 2 * x) (2 * 1) k := (hasDerivAt_id' k).const_mul (2 : ℝ)
  have hden : HasDerivAt (fun x : ℝ => r * Bessel.R0 x) (r * (1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k)) k :=
    (Bessel.hasDerivAt_R0 k hk.ne').const_mul r
  have hne : r * Bessel.R0 k ≠ 0 := mul_ne_zero hr hR0
  have h : HasDerivAt (fun x : ℝ => 2 * x / (r * Bessel.R0 x))
      ((2 * 1 * (r * Bessel.R0 k) - 2 * k * (r * (1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k)))
        / (r * Bessel.R0 k) ^ 2) k :=
    hnum.div hden hne
  have hfun : clrCostSlope r = fun x : ℝ => 2 * x / (r * Bessel.R0 x) := by
    funext x
    rfl
  have hval : 2 * (Bessel.R0 k - k * (1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k)) / (r * Bessel.R0 k ^ 2)
      = (2 * 1 * (r * Bessel.R0 k) - 2 * k * (r * (1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k)))
        / (r * Bessel.R0 k) ^ 2 := by
    rw [div_eq_div_iff (mul_ne_zero hr (pow_ne_zero 2 hR0)) (pow_ne_zero 2 hne)]
    ring
  rw [hfun, hval]
  exact h

/-- Plain algebra behind (E4), with `ρ` standing for `R₀(k)` and `d` for `R₀′(k)`. -/
theorem elasticity_algebra {r k ρ d : ℝ} (hr : r ≠ 0) (hk : k ≠ 0) (hρ : ρ ≠ 0) :
    k * (2 * (ρ - k * d) / (r * ρ ^ 2)) / (2 * k / (r * ρ)) = 1 - k * d / ρ := by
  have h1 : 2 * k / (r * ρ) ≠ 0 := div_ne_zero (mul_ne_zero two_ne_zero hk) (mul_ne_zero hr hρ)
  rw [div_eq_iff h1]
  field_simp

/-- (E4) The cost elasticity of the bulk CLR: `k·s′(k)/s(k) = 1 − k·R₀′(k)/R₀(k)` for `s = clrCostSlope r`,
`r ≠ 0`, `k > 0` (`s'` is the slope of `s` at `k`). It does not depend on `r`. -/
theorem clrCostSlope_elasticity_eq {r k s' : ℝ} (hr : r ≠ 0) (hk : 0 < k)
    (hs : HasDerivAt (clrCostSlope r) s' k) :
    k * s' / clrCostSlope r k = 1 - k * (1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k) / Bessel.R0 k := by
  have hR0 : Bessel.R0 k ≠ 0 := (JointCoherenceConvergence.R0_pos_of_pos k hk).ne'
  have hs' : s' = 2 * (Bessel.R0 k - k * (1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k)) / (r * Bessel.R0 k ^ 2) :=
    hs.unique (clrCostSlope_hasDerivAt hr hk)
  rw [hs']
  exact elasticity_algebra hr hk.ne' hR0

/-- (E4') The same elasticity in closed form, `2 + k·R₀(k) − k/R₀(k)`. -/
theorem clrCostSlope_elasticity_eq' {r k s' : ℝ} (hr : r ≠ 0) (hk : 0 < k)
    (hs : HasDerivAt (clrCostSlope r) s' k) :
    k * s' / clrCostSlope r k = 2 + k * Bessel.R0 k - k / Bessel.R0 k := by
  have hR0 : Bessel.R0 k ≠ 0 := (JointCoherenceConvergence.R0_pos_of_pos k hk).ne'
  have hk0 : k ≠ 0 := hk.ne'
  rw [clrCostSlope_elasticity_eq hr hk hs]
  field_simp
  ring

/-- **(E5) The bulk CLR's cost elasticity is below one at every positive coupling** (`r ≠ 0`): it is
`1 − k·R₀′(k)/R₀(k)` and `R₀′(k) > 0` (`Bessel.R0_deriv_pos`). -/
theorem clrCostSlope_elasticity_lt_one {r k s' : ℝ} (hr : r ≠ 0) (hk : 0 < k)
    (hs : HasDerivAt (clrCostSlope r) s' k) : k * s' / clrCostSlope r k < 1 := by
  have hR := JointCoherenceConvergence.R0_pos_of_pos k hk
  have hd := Bessel.R0_deriv_pos k hk
  rw [clrCostSlope_elasticity_eq hr hk hs]
  have hpos : 0 < k * (1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k) / Bessel.R0 k := div_pos (mul_pos hk hd) hR
  linarith

/-- **(E6) A lattice that learns by the bulk CLR cannot rest where its alignment answers the coupling more than
in proportion.** At a root `u (k / T) = clrCostSlope r k` (`r > 0`, `k > 0`) through which the bracket
`u (x / T) - clrCostSlope r x` falls (`u' / T - s' < 0`, `s'` the slope of the cost slope at `k`), the elasticity of
the alignment, `(k / T)·u' / u (k / T)`, is below one. `u` is any function and `u'` any number: that `u` is a
lattice's alignment and `u'` its slope is the reading, not a hypothesis (the homogeneous closure is NOT derived). -/
theorem clr_stable_elasticity_lt_one (u : ℝ → ℝ) (u' s' T r k : ℝ) (hr : 0 < r) (hk : 0 < k)
    (hroot : u (k / T) = clrCostSlope r k) (hs : HasDerivAt (clrCostSlope r) s' k)
    (hstable : u' / T - s' < 0) : k / T * u' / u (k / T) < 1 := by
  have h4 : (0 : ℝ) < 4 / r := by positivity
  exact stable_elasticity_lt_one u (clrCostSlope r) u' s' T k hk hroot
    (lt_trans h4 (four_div_lt_clrCostSlope hr hk)) hstable (clrCostSlope_elasticity_lt_one hr.ne' hk hs)

def node_bondEnergy_lt_of_ne : NodeMeta :=
  { decl := ``bondEnergy_lt_of_ne, rung := 0, kind := .proven, root := .mathematics,
    title := "A2: with U′ = s strictly increasing on (0,∞), a resting coupling s k₀ = c is the unique minimiser of the bond energy −k·c + U(k) on (0,∞)",
    paper := "this file (SettledLattice.lean); standard Legendre/convexity fact" }

def node_restingCoupling_strictMono : NodeMeta :=
  { decl := ``restingCoupling_strictMono, rung := 0, kind := .proven, root := .mathematics,
    title := "A1: resting couplings (s k = c, s strictly increasing) are unique and strictly increasing in the alignment c",
    paper := "this file (SettledLattice.lean)" }

def node_learning_twist_cost_le_frozen : NodeMeta :=
  { decl := ``learning_twist_cost_le_frozen, rung := 0, kind := .proven, root := .mathematics,
    title := "A3: a learning bond that re-rests at alignment c pays E(k_c,c) − E(k₁,1) ≤ k₁(1−c), the frozen bond's twist cost, for every k₁ > 0 (strict when c ≠ 1 and k₁ rests at 1: learning_twist_cost_lt_frozen)",
    paper := "this file (SettledLattice.lean); envelope bound from A2" }

def node_R0_lt_half : NodeMeta :=
  { decl := ``R0_lt_half, rung := 0, kind := .proven, root := .mathematics,
    title := "R₀(k) < k/2 for k > 0 (k/R₀(k) strictly increasing with limit 2 at 0⁺): the carried frontier of ProjectedAscent, from gS1_strictAnti + tendsto_ratio_zero",
    paper := "ProjectedAscent.lean (frontier note); WeylDenominator.gS1_strictAnti; JointCoherenceConvergenceUC.tendsto_ratio_zero" }

def node_clrDrift_neg_of_le_four_div : NodeMeta :=
  { decl := ``clrDrift_neg_of_le_four_div, rung := 0, kind := .proven, root := .rooted,
    title := "DEATH LINE: c ≤ 4/r, η > 0, r > 0 ⇒ bulk CLR drift η(R₀(k)c − 2k/r) < 0 at every k > 0 (no positive resting coupling)",
    paper := "this file (SettledLattice.lean); rides clrDrift_eq_mobility_form + R0_lt_half" }

def node_clr_resting_existsUnique_iff : NodeMeta :=
  { decl := ``clr_resting_existsUnique_iff, rung := 0, kind := .proven, root := .rooted,
    title := "Bulk CLR at alignment c (η, r > 0) has a positive resting coupling, and then exactly one, IFF c > 4/r",
    paper := "this file (SettledLattice.lean); existence rides Bessel.scha_fixed_point_existsUnique_uncond" }

def node_entropyProduction_eq_zero_iff_eq : NodeMeta :=
  { decl := ``entropyProduction_eq_zero_iff_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "Complete-support rates in detailed balance with g: zero entropy production at p ⇔ p = g",
    paper := "FiniteMarkovThermodynamics.entropyProduction_eq_zero_iff_edgeBalance + detailed balance" }

def node_thermal_settled_iff : NodeMeta :=
  { decl := ``thermal_settled_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "SETTLED ⇔ GIBBS + SELF-CONSISTENCY: in the thermal joint flow with positive mobilities and T > 0, d/dt 𝒞_T = 0 ⇔ q = Gibbs_T(k) and U′(k_e) = ⟨c_e⟩_{Gibbs_T(k)} on every bond",
    paper := "ThermalJointCoherenceAscent.thermal_joint_dissipation; this file" }

def node_thermal_clr_settled : NodeMeta :=
  { decl := ``thermal_clr_settled, rung := 0, kind := .proven, root := .rooted,
    title := "SETTLED CLR LATTICE: zero thermal-capital rate ⇒ q = Gibbs_T(k), 2k_e/(r R₀(k_e)) = ⟨c_e⟩_{Gibbs_T(k)}, and every Gibbs alignment > 4/r (finite alphabet, ensemble alignment; settling itself not proved)",
    paper := "ThermalJointCoherenceAscent.thermal_joint_coherence_ascent; this file" }

def node_fold_elasticity_eq : NodeMeta :=
  { decl := ``fold_elasticity_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "FOLD: a double root of u(k/T) − s(k) with u(k/T) ≠ 0 has equal elasticities (k/T)u′/u = k s′/s (homogeneous closure s(k) = u(k/T) NOT derived)",
    paper := "this file (SettledLattice.lean); plain calculus" }

def node_stable_iff_elasticity_lt : NodeMeta :=
  { decl := ``stable_iff_elasticity_lt, rung := 0, kind := .proven, root := .mathematics,
    title := "STABLE REST ⇔ ELASTICITIES: at a root u(k/T) = s(k) with s(k) > 0, the bracket falls through the root iff (k/T)u′/u < k s′/s (homogeneous closure NOT derived)",
    paper := "this file (SettledLattice.lean); plain algebra; DESIGN 11.288, 11.292" }

def node_clrCostSlope_elasticity_lt_one : NodeMeta :=
  { decl := ``clrCostSlope_elasticity_lt_one, rung := 0, kind := .proven, root := .unrooted,
    title := "The bulk CLR's cost elasticity k·U″/U′ = 1 − k·R₀′/R₀ = 2 + k·R₀ − k/R₀ is below one at every k > 0 (r ≠ 0; independent of r)",
    paper := "this file (SettledLattice.lean); rides Bessel.hasDerivAt_R0 + Bessel.R0_deriv_pos" }

def node_clr_stable_elasticity_lt_one : NodeMeta :=
  { decl := ``clr_stable_elasticity_lt_one, rung := 0, kind := .proven, root := .unrooted,
    title := "STABLE REST UNDER THE BULK CLR: at a root u(k/T) = 2k/(r R₀(k)) through which the bracket falls, (k/T)u′/u < 1 (u is any function; homogeneous closure NOT derived; where a lattice's alignment elasticity is below one is measured, not proved)",
    paper := "this file (SettledLattice.lean); DESIGN 11.281, 11.288, 11.294 (addendum)" }

end

end SettledLattice

end Foundation.Rung0
