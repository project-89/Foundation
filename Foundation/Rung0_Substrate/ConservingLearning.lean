/-
Rung 0 (substrate) — A LEARNING LAW THAT CONSERVES: when is a dressed kink's mass its energy? (DESIGN 11.315)

One dimension. A chain of phases with slope `q`, bond alignment `a(q) = 1 − q²/2` (the small-angle form), couplings
`K` that rest at `K₀·a` under the Hebbian cost `−K a + K²/(2K₀)`, a pinning `V(θ)`, wave speed `c = 1`.

Every learning rule of this library runs downhill, and DESIGN 11.287 showed in a toy what that means for a moving
defect: it is stopped. With the same cost made conserving, a kink coasted and was heavier while its rest energy
was lower. This file is the exact part of the account registered in DESIGN 11.315:

  `first_integral_hasDerivAt`      the rest kink's first integral `θ′U′(θ′) − U(θ′) − V(θ)` is constant
  `inertia_sub_energy`, `inertia_ge_energy`, `inertia_gt_energy`
                                   with bare inertia, a medium whose couplings dip where it is bent carries a kink
                                   whose inertia exceeds its rest energy, by the dip weighted with the slope squared
  `borrowed_inertia_speed`, `speed_const_iff_borrowed`
                                   the wave speed is the same inside the dip as outside exactly when a site's
                                   inertia is its coupling over `c²`
  `bond_dual_le`, `bond_dual_eq`   the bond's law as a Legendre dual: `max_K (K A − K²/(2K₀)) = K₀A²/2` at `K = K₀A`
  `cov_first_integral`, `cov_first_integral_le`, `cov_dip_invariant`, `cov_kink_at_every_speed`
                                   a bond that learns from `A = 1 − q²/2 + v²q²/2` (alignment in space plus agitation
                                   in time) and lends its coupling as inertia: the moving profile depends on slope and
                                   speed only through `(1 − v²)q²`, the coupling at the centre does not depend on the
                                   speed, and a kink exists at every speed below one
  `space_first_integral`, `space_first_integral_le`, `space_no_kink_above`
                                   couplings that rest on the alignment in space alone: the first integral never
                                   exceeds `(1 − v²)²/6`, so above the speed `√(1 − √(12h))` no smooth kink is left

WHAT THIS IS NOT. Algebra and one-variable calculus about profile equations. Nothing here is about a lattice, noise,
two dimensions, or matter. The covariance of a Lagrangian `P(X)` is a known fact of field theory (k-defects); what
is recorded is its reading as a learning rule and what the space-only rule does instead. The identification of the
finite sums of `inertia_sub_energy` with a kink's inertia and energy is the continuum statement of DESIGN 11.315,
not proved here.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.ConservingLearning

open Foundation.Meta

/-- **THE REST KINK'S FIRST INTEGRAL.** If the profile obeys its Euler–Lagrange equation `(U'(θ'))' = V'(θ)`, the
quantity `θ' U'(θ') − U(θ') − V(θ)` does not change along the chain. -/
theorem first_integral_hasDerivAt {θ q U U' V V' : ℝ → ℝ} {q' x : ℝ}
    (hθ : HasDerivAt θ (q x) x) (hq : HasDerivAt q q' x)
    (hU : HasDerivAt U (U' (q x)) (q x)) (hV : HasDerivAt V (V' (θ x)) (θ x))
    (hEL : HasDerivAt (fun y => U' (q y)) (V' (θ x)) x) :
    HasDerivAt (fun y => q y * U' (q y) - U (q y) - V (θ y)) 0 x := by
  have h1 : HasDerivAt (fun y => q y * U' (q y)) (q' * U' (q x) + q x * V' (θ x)) x := hq.mul hEL
  have h2 : HasDerivAt (fun y => U (q y)) (U' (q x) * q') x := hU.comp x hq
  have h3 : HasDerivAt (fun y => V (θ y)) (V' (θ x) * q x) x := hV.comp x hθ
  have h := (h1.sub h2).sub h3
  convert h using 1
  ring

/-- **A SOFTENED MEDIUM CARRIES A KINK HEAVIER THAN ITS ENERGY.** Over any finite set of places: with bare inertia
the slow kink's inertia is `∑ q²` (times `K₀`, the wave speed being one), its rest energy is `∑ K q²` by the first
integral, and the difference is the dip weighted with the slope squared. -/
theorem inertia_sub_energy {ι : Type*} (s : Finset ι) (K q : ι → ℝ) (K₀ : ℝ) :
    K₀ * ∑ i ∈ s, q i ^ 2 - ∑ i ∈ s, K i * q i ^ 2 = ∑ i ∈ s, (K₀ - K i) * q i ^ 2 := by
  rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun i _ => by ring

theorem inertia_ge_energy {ι : Type*} (s : Finset ι) (K q : ι → ℝ) {K₀ : ℝ} (hK : ∀ i ∈ s, K i ≤ K₀) :
    ∑ i ∈ s, K i * q i ^ 2 ≤ K₀ * ∑ i ∈ s, q i ^ 2 := by
  have h := inertia_sub_energy s K q K₀
  have hn : 0 ≤ ∑ i ∈ s, (K₀ - K i) * q i ^ 2 :=
    Finset.sum_nonneg fun i hi => mul_nonneg (sub_nonneg.mpr (hK i hi)) (sq_nonneg _)
  linarith

/-- With a strict dip at one place where the kink has a slope, the inertia is strictly above the energy. -/
theorem inertia_gt_energy {ι : Type*} (s : Finset ι) (K q : ι → ℝ) {K₀ : ℝ} (hK : ∀ i ∈ s, K i ≤ K₀)
    {j : ι} (hj : j ∈ s) (hdip : K j < K₀) (hq : q j ≠ 0) :
    ∑ i ∈ s, K i * q i ^ 2 < K₀ * ∑ i ∈ s, q i ^ 2 := by
  have h := inertia_sub_energy s K q K₀
  have hpos : 0 < ∑ i ∈ s, (K₀ - K i) * q i ^ 2 :=
    Finset.sum_pos' (fun i hi => mul_nonneg (sub_nonneg.mpr (hK i hi)) (sq_nonneg _))
      ⟨j, hj, mul_pos (sub_pos.mpr hdip) (by positivity)⟩
  linarith

/-- **BORROWED INERTIA: ONE WAVE SPEED EVERYWHERE.** If a site's inertia is its coupling over `c²`, the local wave
speed squared, coupling over inertia, is `c²` whatever the coupling; and that is the only inertia with this property. -/
theorem borrowed_inertia_speed {K c : ℝ} (hK : 0 < K) (hc : c ≠ 0) : K / (K / c ^ 2) = c ^ 2 := by
  field_simp

theorem speed_const_iff_borrowed {K ρ c : ℝ} (hρ : 0 < ρ) (hc : c ≠ 0) : K / ρ = c ^ 2 ↔ ρ = K / c ^ 2 := by
  constructor
  · intro h
    have hK : K = c ^ 2 * ρ := by field_simp at h; linarith
    rw [hK]; field_simp
  · intro h
    have hρ' : ρ ≠ 0 := hρ.ne'
    have hK : K = ρ * c ^ 2 := by rw [h]; field_simp
    rw [hK]; field_simp

/-- **THE BOND'S LAW AS A LEGENDRE DUAL.** A coupling that answers the signal `A` under the Hebbian cost: no value of
`K` does better than `K = K₀ A`, where `K A − K²/(2K₀)` equals `K₀ A²/2`. -/
theorem bond_dual_le {K K₀ A : ℝ} (hK₀ : 0 < K₀) : K * A - K ^ 2 / (2 * K₀) ≤ K₀ * A ^ 2 / 2 := by
  have h : K₀ * A ^ 2 / 2 - (K * A - K ^ 2 / (2 * K₀)) = (K - K₀ * A) ^ 2 / (2 * K₀) := by
    field_simp; ring
  have h2 : 0 ≤ (K - K₀ * A) ^ 2 / (2 * K₀) := by positivity
  linarith

theorem bond_dual_eq {K₀ A : ℝ} (hK₀ : 0 < K₀) : K₀ * A * A - (K₀ * A) ^ 2 / (2 * K₀) = K₀ * A ^ 2 / 2 := by
  field_simp; ring

/-- **THE COVARIANT LAW: THE MOVING PROFILE DEPENDS ON SLOPE AND SPEED ONLY THROUGH `(1 − v²) q²`.** For the bond that
learns from `A = 1 − q²/2 + v² q²/2` (alignment in space plus agitation in time) and lends its coupling as inertia,
the travelling kink's first integral is `K₀ (y/2 − 3y²/8)` with `y = (1 − v²) q²`. -/
theorem cov_first_integral (K₀ q v : ℝ) :
    K₀ * (1 - q ^ 2 / 2 + v ^ 2 * q ^ 2 / 2) ^ 2 / 2
        - q * K₀ * (1 - q ^ 2 / 2 + v ^ 2 * q ^ 2 / 2) * (-q + v ^ 2 * q) - K₀ / 2
      = K₀ * ((1 - v ^ 2) * q ^ 2 / 2 - 3 * ((1 - v ^ 2) * q ^ 2) ^ 2 / 8) := by
  ring

/-- The covariant law has no speed of its own: the first integral never exceeds `K₀/6`, at any speed. -/
theorem cov_first_integral_le (K₀ : ℝ) (hK₀ : 0 ≤ K₀) (y : ℝ) : K₀ * (y / 2 - 3 * y ^ 2 / 8) ≤ K₀ / 6 := by
  have h : K₀ / 6 - K₀ * (y / 2 - 3 * y ^ 2 / 8) = K₀ * (3 / 8) * (y - 2 / 3) ^ 2 := by ring
  have h2 : 0 ≤ K₀ * (3 / 8) * (y - 2 / 3) ^ 2 := by positivity
  linarith

/-- **CONTRACTION AND THE COUPLING AT THE CENTRE.** If the slope at speed `v` is the rest slope over `√(1 − v²)`, the
signal `A`, hence the coupling, is the rest one: the dip does not depend on the speed. -/
theorem cov_dip_invariant {q₀ v : ℝ} (hv : v ^ 2 < 1) :
    1 - (q₀ / Real.sqrt (1 - v ^ 2)) ^ 2 / 2 + v ^ 2 * (q₀ / Real.sqrt (1 - v ^ 2)) ^ 2 / 2 = 1 - q₀ ^ 2 / 2 := by
  have hs : 0 < 1 - v ^ 2 := by linarith
  have hsq : Real.sqrt (1 - v ^ 2) ^ 2 = 1 - v ^ 2 := Real.sq_sqrt hs.le
  have hne : Real.sqrt (1 - v ^ 2) ≠ 0 := (Real.sqrt_pos.mpr hs).ne'
  rw [div_pow, hsq]
  field_simp
  ring

/-- **THE SPACE-ONLY LAW: THE FIRST INTEGRAL AND ITS CEILING.** For couplings that rest on the alignment in space
alone, `U(q) = K₀ (q²/2 − q⁴/8)`, the travelling kink's first integral `q U' − U − v² q²/2` (inertia one, `K₀ = 1`)
is `(1 − v²) q²/2 − 3 q⁴/8`, and it never exceeds `(1 − v²)²/6`. -/
theorem space_first_integral (q v : ℝ) :
    q * (q - q ^ 3 / 2) - (q ^ 2 / 2 - q ^ 4 / 8) - v ^ 2 * q ^ 2 / 2 = (1 - v ^ 2) * q ^ 2 / 2 - 3 * q ^ 4 / 8 := by
  ring

theorem space_first_integral_le (q v : ℝ) : (1 - v ^ 2) * q ^ 2 / 2 - 3 * q ^ 4 / 8 ≤ (1 - v ^ 2) ^ 2 / 6 := by
  have h : (1 - v ^ 2) ^ 2 / 6 - ((1 - v ^ 2) * q ^ 2 / 2 - 3 * q ^ 4 / 8) = 3 / 8 * (q ^ 2 - 2 * (1 - v ^ 2) / 3) ^ 2 := by
    ring
  have h2 : (0 : ℝ) ≤ 3 / 8 * (q ^ 2 - 2 * (1 - v ^ 2) / 3) ^ 2 := by positivity
  linarith

/-- **THE SPACE-ONLY LAW'S OWN SPEED LIMIT.** A kink must pass the top of the pinning, where the first integral equals
`2h`. If `(1 − v²)² < 12 h` no slope does that: above the speed `√(1 − √(12h))` no smooth kink is left. -/
theorem space_no_kink_above {h v : ℝ} (hfast : (1 - v ^ 2) ^ 2 < 12 * h) (q : ℝ) :
    (1 - v ^ 2) * q ^ 2 / 2 - 3 * q ^ 4 / 8 < 2 * h := by
  have := space_first_integral_le q v
  linarith

/-- Under the covariant law the same top is passed at every speed below one as soon as it is passed at rest:
with `y = 2/3` the first integral is `K₀/6`, and `y = (1 − v²) q²` is reached by the slope `√(2/(3(1 − v²)))`. -/
theorem cov_kink_at_every_speed {K₀ v : ℝ} (hv : v ^ 2 < 1) :
    ∃ q : ℝ, K₀ * ((1 - v ^ 2) * q ^ 2 / 2 - 3 * ((1 - v ^ 2) * q ^ 2) ^ 2 / 8) = K₀ / 6 := by
  have hs : 0 < 1 - v ^ 2 := by linarith
  refine ⟨Real.sqrt (2 / (3 * (1 - v ^ 2))), ?_⟩
  have hq : Real.sqrt (2 / (3 * (1 - v ^ 2))) ^ 2 = 2 / (3 * (1 - v ^ 2)) := Real.sq_sqrt (by positivity)
  have hy : (1 - v ^ 2) * Real.sqrt (2 / (3 * (1 - v ^ 2))) ^ 2 = 2 / 3 := by
    rw [hq]; field_simp
  rw [hy]; ring

/-! ### Registry records -/

def node_inertia_gt_energy : NodeMeta :=
  { decl := ``inertia_gt_energy, rung := 0, kind := .proven, root := .mathematics,
    imports := ["the model: a kink's slow inertia with bare inertia is K₀ times the sum of the slope squared, and its rest energy is the sum of coupling times slope squared (the first integral); neither identification is derived here"],
    title := "A SOFTENED MEDIUM CARRIES A KINK HEAVIER THAN ITS ENERGY: where the couplings dip below K₀ on a place of nonzero slope, K₀ Σ q² exceeds Σ K q², by the dip weighted with the slope squared (finite sums)",
    paper := "this file (ConservingLearning.lean); inertia_sub_energy, inertia_ge_energy, first_integral_hasDerivAt; DESIGN 11.315" }

def node_speed_const_iff_borrowed : NodeMeta :=
  { decl := ``speed_const_iff_borrowed, rung := 0, kind := .proven, root := .mathematics,
    title := "ONE WAVE SPEED EVERYWHERE EXACTLY WHEN INERTIA IS BORROWED: coupling over inertia equals c² if and only if the inertia is the coupling over c²",
    paper := "this file (ConservingLearning.lean); borrowed_inertia_speed; DESIGN 11.315" }

def node_cov_first_integral : NodeMeta :=
  { decl := ``cov_first_integral, rung := 0, kind := .proven, root := .mathematics,
    imports := ["the model: a bond that learns from alignment in space plus agitation in time and lends its coupling as inertia, small-angle alignment 1 − q²/2 (a known covariant field theory read as a learning rule)"],
    title := "THE COVARIANT LAW: the travelling kink's first integral is K₀(y/2 − 3y²/8) with y = (1 − v²)q², never above K₀/6; the coupling at the centre does not depend on the speed and a kink exists at every speed below one",
    paper := "this file (ConservingLearning.lean); cov_first_integral_le, cov_dip_invariant, cov_kink_at_every_speed, bond_dual_le, bond_dual_eq; DESIGN 11.315" }

def node_space_no_kink_above : NodeMeta :=
  { decl := ``space_no_kink_above, rung := 0, kind := .proven, root := .mathematics,
    imports := ["the model: couplings always at rest for the alignment in space, U(q) = q²/2 − q⁴/8, bare inertia one, pinning of height 2h"],
    title := "THE SPACE-ONLY LAW HAS A SPEED LIMIT OF ITS OWN: the travelling kink's first integral (1 − v²)q²/2 − 3q⁴/8 never exceeds (1 − v²)²/6, so where (1 − v²)² < 12h it cannot reach the top of the pinning and no smooth kink is left",
    paper := "this file (ConservingLearning.lean); space_first_integral, space_first_integral_le; DESIGN 11.315" }

end Foundation.Rung0.ConservingLearning
