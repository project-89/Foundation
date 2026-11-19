/-
Rung 0 (substrate) — THE PRICE OF COUPLING AS A STATE: the bulk CLR under a conserved total (DESIGN 11.295).

The plain bulk CLR charges every bond the same chosen price: `K̇ = η[R₀(K)·c − 2K/r]`, `1/r` the coupling cost
(`CLR.lean`). `r` was never derived. This file is the exact part of the alternative in which the price is not chosen
but read off the lattice: every bond follows `K̇_e = η[R₀(K_e)·c_e − 2λK_e]` with ONE common `λ`, fixed at each
instant by the demand that a total over the bonds does not change. Two totals are treated.

A. THE SQUARE BUDGET `Σ K_e²` (the rule registered in DESIGN 11.295): `λ = Σ g_e K_e / (2 Σ K_e²)`, `g_e = R₀(K_e)c_e`.
   `sum_mul_sqDrift`, `sqPrice_unique`   the price conserves `Σ K²`, and no other price does.
   `sqDrift_eq_zero_iff`, `sq_rest_iff_plain_rest`   the rule rests exactly where every bond is at rest under the
       plain CLR with one common `r = 1/λ`: the budget rule has the plain rule's rest states and no others.
   `sqPrice_uniform`, `sqDrift_uniform`   at uniform coupling `k`: `λ = R₀(k)·ū/(2k)` (`ū` the mean alignment), and a
       bond's drift is `R₀(k)(c_e − ū)`. A uniform lattice does not drift as a whole.
   `sum_gain_mul_sqDrift`, `sq_budget_conserved`, `sq_budget_ascent`   along a trajectory `Σ K²` has derivative zero,
       and AT FROZEN ALIGNMENTS `Σ c_e log I₀(K_e)` has derivative `η Σ (drift_e)² ≥ 0`.
B. THE COST BUDGET `Σ W(K_e)`, `W′(k) = 2k/R₀(k)` (`W = clrCost 1`, the plain rule's own cost with `r = 1`):
   `μ = Σ k_e c_e / (2 Σ k_e²/R₀(k_e))`.
   `joint_dissipation_conserved`   general mobility and cost: with the price that conserves `Σ W`, the Kuramoto energy
       `H = −Σ k_e cos Δφ_e` ITSELF falls along the joint flow, `dH/dt = −Σ(∂H/∂φ)² − Σ m_e(μ w_e − c_e)²`, with the
       alignment moving with the phases (no frozen alignment, no timescale separation).
   `cost_budget_joint_descent`   the instance for the bulk CLR's mobility `η R₀(k)`.
   `costPrice_uniform_eq`   at uniform coupling the two prices are the same number.

C. WRITE, THEN RESCALE TO A FIXED LENGTH (the keys' rule WITHOUT its trace: a key in keys.py is the direction of a
   growing trace and moves less with age; this part has no trace. DESIGN, addendum to 11.305).
   `write_then_rescale_sq`   a row that takes a write `ε·g` and is rescaled to length `L` holds `Σ K² = L²` exactly.
   `write_then_rescale_hasDerivAt`   to first order in `ε` its entries move by `sqDrift g K`: write-then-rescale IS
       the square-budget rule, with the write in the place of the gain. (For `g = y·x` this is the classical
       derivation of Oja's rule from normalised Hebbian learning, Oja 1982; no novelty is claimed.) Real entries; a
       complex row of `n` entries is a real row of `2n` with the same sum of squares and the same rule.
   `hebbian_sq_budget_joint_descent`   THE MATCHING: with a plain Hebbian gain (`cos Δφ`, constant mobility) the
       square budget is the total under which the energy falls jointly. Which total a price must hold is fixed by
       the gain's mobility: constant ↔ `Σ K²`, the CLR's `η R₀(K)` ↔ `Σ W(K)`.
D. THE COST BUDGET WITH NOISE (ensemble form; rides `ThermalJointCoherenceAscent.thermal_joint_dissipation`).
   `thermal_dissipation_conserved`, `thermal_cost_budget_ascent`   a finite phase alphabet whose law follows rates in
       detailed balance with the Gibbs law of the current couplings at temperature `T`, couplings driven by the
       ensemble alignment under the cost budget: `Σ W` is conserved and `⟨A⟩ + T·S` never falls (rate
       `T·σ + Σ η R₀(k)(μW′(k) − ⟨c⟩)²`). Reading (not a theorem here): a rest state has the Gibbs law and
       `⟨c_e⟩ = μ W′(k_e)` on every bond, which is the stationarity of `T·log Z_T(k)` on the surface of fixed total
       cost; that it is the maximum there is NOT proved.
E. A PATTERN IN THE COUPLINGS OF A UNIFORM LATTICE (added after the looks of DESIGN 11.298 and 11.299, in which
   both budget lattices lost bonds below their edge).
   `sq_budget_pattern_rate`, `cost_budget_pattern_rate`   uniform lattice at coupling `k`, alignment `ū`; a pattern
       `v` with `Σ v = 0` that the alignments answer with one factor `χ`. Under EITHER budget rule every bond's
       drift moves, to first order, by `patternRate k ū χ · v_e`, `patternRate = R₀(k)(χ − ū(1/k − R₀′(k)/R₀(k)))`.
       The common price does not move to first order (`sqPrice_line_hasDerivAt`, `costPriceLine_hasDerivAt`), so the
       two rules have the same linear part about a uniform lattice.
   `patternRate_neg_iff`   the pattern shrinks exactly when `k·χ/ū < 1 − k·R₀′(k)/R₀(k)`: the alignment's elasticity
       below the elasticity of the plain rule's cost slope, the number that decides the plain rule's fold
       (`SettledLattice.stable_iff_elasticity_lt`, `clrCostSlope_elasticity_eq`). Holding a total removes the uniform
       mode and leaves the same condition to the patterns that keep the total.
F. THE PLAIN HEBBIAN GAIN UNDER THE SQUARE BUDGET (DESIGN 11.302: the rule `K̇_e = η[cos Δφ_e − 2λK_e]`, Oja's rule on
   the bonds; part C has its energy statement).
   `hebb_budget_pattern_rate`, `hebb_pattern_neg_iff`   part E's argument with `R₀` replaced by one: the pattern's
       rate is `(χ − ū/k)·v_e`, and it shrinks exactly when `k·χ/ū < 1`. The bound does not depend on the coupling,
       so no budget is singled out (under the Bessel gain the bound `1 − k·R₀′/R₀` is 0.38 at `k = 1.5`, 0.73 at 3).
   `sqPrice_smul`, `sqDrift_smul`, `phaseGrad_smul`, `hebbian_budget_no_scale`   a common factor on the couplings
       leaves the Hebbian budget drift unchanged and multiplies the Kuramoto force: the lattice has no scale.
   `sqDrift_of_coupling_zero`   a coupling at zero moves at its gain (not at rest under the Hebbian gain).
G. THE HEBBIAN SQUARE BUDGET WITH NOISE, AND THE COMMON TANGENT (DESIGN 11.302 item 3, 11.303).
   `thermal_hebbian_sq_budget_ascent`   part D's ensemble statement for the Hebbian gain under the square budget:
       `Σ k²` is conserved and `⟨A⟩ + T·S` never falls. Reading: slow learning climbs `T·log Z` on the sphere.
   `two_phase_ge_uniform`   the common tangent in one line: a lattice divided into a part at budget `x_m` per bond and
       a part at zero is at least as high as the uniform lattice of the same total whenever `f/x` is no smaller at
       `x_m`. With the fixed lattice's table this puts the whole lattice highest only below about 0.85 of its edge
       (the table and the number are not Lean; the boundary between the parts is not counted).
H. WHICH PATTERN IS THE MOST DANGEROUS (the step DESIGN 11.300 left as an assumption).
   `eigen_abs_le_rowSum`   a response matrix with no negative entry and equal row sums `ρ` answers no pattern more
       strongly than the uniform change: `|χ| ≤ ρ`.
   `hebb_every_pattern_shrinks`, `clr_every_pattern_shrinks`   so every pattern shrinks while the UNIFORM elasticity
       `k·ρ/ū` (the `g` of the fixed lattice's table) is below one (Hebbian gain) or below the cost slope's (Bessel
       gain). That a ferromagnetic rotator lattice's response has no negative entry is Ginibre's inequality (1970);
       it is a hypothesis of these theorems, not proved here, and holds for phases in exact equilibrium.
The priced (fixed `r`) counterparts already in the library: `JointCoherenceAscent.joint_coherence_ascent` (CLR gain,
cost `clrCost r`), `ThermalJointCoherenceAscent.thermal_joint_coherence_ascent` and `thermal_joint_ascent_hebbian`
(Hebbian gain, cost `k²/r`).

HONEST SCOPE (do not round up).
- Part C's energy statement is for the Kuramoto bond model of `JointCoherenceAscent`. That the organism's key write
  is the coupling-gradient of the organism's own energy (complex amplitudes, Hermitian couplings) is NOT proved here.
- Neither rule gives `r` a value. The total (and the temperature) remain as states: the free number has moved from
  the price to the budget. The rest states are the plain rule's, one for each `r`; the budget picks which.
- For the SQUARE budget the joint statement of part B is NOT proved, and it is not true in general: at frozen phases
  the square-budget rule can RAISE `H` (two bonds, `k = (0.05, 1)`, `c = (0.5, 1)`: the coupling part of `dH/dt` is
  `+0.0044`; a numerical check, not Lean, foundation-scratch/budget_lean/two_bond_check.py). What it climbs at frozen
  alignments is `Σ c_e log I₀(K_e)`, which the phase flow does not descend.
- Parts A to C are deterministic. Part D has noise only in the ENSEMBLE form: a finite phase alphabet, and couplings
  driven by the ensemble alignment `⟨c⟩_q`, not by one noisy trajectory's `cos`. The lattice runs of 11.295 and 11.296
  are single trajectories on continuous phases with Langevin noise, a clip at zero and an Euler step; none of that is
  here. Positivity of the couplings and `Σ K² ≠ 0` are hypotheses.
- ROOT FLAGS. Rooted (their statements contain a spine object): `sq_rest_iff_plain_rest` and `sqDrift_eq_clrDrift`
  (`clrDrift`), `joint_dissipation_conserved`, `cost_budget_joint_descent`, `hebbian_sq_budget_joint_descent`
  (`JointCoherenceAscent.energy`). Mathematics (any gain, any vectors): `sq_budget_conserved`,
  `write_then_rescale_hasDerivAt`. UNROOTED, rooting owed: `sq_budget_ascent`, `thermal_cost_budget_ascent` and the
  three theorems of part E are stated over this file's own `sqDrift`, explicit rule expressions and `patternRate`;
  `sqDrift_eq_clrDrift` is the rooting lemma, but the registry's gate follows definitions and its list of spine
  objects, and adding `sqDrift` to that list is not mine to do.
- Part I (a dangling bond dies): `dangling_bond_shrinks`, `sqDrift_dangling_neg`, `body_price_ge_iff`,
  `dangling_bond_shrinks_beside_body`. NOT "the sea is absorbing": that was this part's first heading and its
  theorem's first name, and the runs of DESIGN 11.306 refuted that reading (a band of weak bonds beside a body that
  met this hypothesis narrowed all the same, row by row: two neighbouring sea sites that both touch the ordered body
  are aligned through it, and neither is a site with one bond). A bond to a site with no other bond has thermal gain `R₀(k/T)` (the free site integrates out;
  that reading is the model and is not proved). Under the Hebbian square budget it shrinks at ANY size while the
  price is at least `1/(4T)`, which a uniform body sets exactly when `kb/T ≤ 2ū`. This is one direction only: it
  does not say a dangling bond grows back when the body is colder, it is about the thermal average (slow
  learning) and not a noisy run, and it says nothing about a sea site that touches the body by two bonds.
- Part J (what the held total leaves, DESIGN 11.306): `gathered_coupling`, `gathered_card`, `body_fraction`,
  `gathering_cools`, `weak_share_of_fractions`, `weak_share_pos_iff`. Algebra only: with a share `w` of the bonds at
  zero and the rest at one coupling, the held total fixes that coupling at `K/√(1 − w)`, so the body stands at
  `√(1 − w)` times the lattice's fraction of its edge, and a body at the fraction `b` of its own edge needs the share
  `1 − (b/f)²`. It assumes two values only (bonds at the boundary are in between: the runs of 11.306 sit 0.01 to 0.05
  below it) and that the edge scales with the coupling, for the body as for the whole lattice. It holds for any
  two-valued pattern, frozen or not, so it is not evidence of coexistence. It does NOT say at which `b` a body
  stands (0.82 to 0.95 in the runs of 11.306, by shape and side), nor that a lattice with `b < f` is gathered.
- Part F has part E's limits (first order, one factor `χ`, slow learning). It does NOT say the uniform lattice is
  the best state where the pattern shrinks: by the common-tangent construction on the fixed lattice's table (pencil,
  DESIGN 11.302) the whole lattice has the largest `T·log Z` on the sphere only below about 0.84 of its
  Kosterlitz-Thouless temperature and is metastable from there to where `k·χ/ū` reaches one (about 1.08). The scale
  statement is for the deterministic drift and force; noise and the Euler step are in the run's control, not here.
  Root flags of part F: `hebbian_budget_no_scale` is rooted (`JointCoherenceAscent.phaseGrad`); the two pattern
  theorems are unrooted like part E's; `sqDrift_of_coupling_zero` is mathematics.
- Part E is first order, about the uniform lattice, with the alignments given as differentiable functions of the
  pattern's size that answer it with ONE factor `χ` (an eigen-pattern of the alignment's response; for a lattice,
  the phases at their fixed-lattice statistics, i.e. slow learning). It is not a statement about a noisy run, about
  which `χ` a lattice has, or about what happens once the pattern is large. In DESIGN 11.298 and 11.299 the lattices
  lost bonds at 0.92 of the edge temperature, where this condition with the long-wavelength `χ` of the fixed-lattice
  table still gives a shrinking pattern (`k·χ/ū = 0.49` against `0.57`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.JointCoherenceAscent
import Foundation.Rung0_Substrate.ThermalJointCoherenceAscent
import Foundation.Rung0_Substrate.BesselDeriv
import Foundation.Rung0_Substrate.JointCoherenceConvergence
import Foundation.Rung0_Substrate.SettledLattice

namespace Foundation.Rung0
open Foundation.Meta

namespace BudgetRule

noncomputable section

open JointCoherenceAscent

/-! ### A. The square budget: the price that holds `Σ K²` -/

variable {ι : Type*} [Fintype ι]

/-- The price of the square budget, `λ = Σ g_e K_e / (2 Σ K_e²)` (`g_e` the bond's gain, `R₀(K_e)·c_e` in the CLR). -/
def sqPrice (g K : ι → ℝ) : ℝ := (∑ e, g e * K e) / (2 * ∑ e, K e ^ 2)

/-- The drift of a bond under the square budget, `g_e − 2λK_e` (per unit learning rate). -/
def sqDrift (g K : ι → ℝ) (e : ι) : ℝ := g e - 2 * sqPrice g K * K e

/-- For any price `lam`: `Σ K_e (g_e − 2·lam·K_e) = Σ g_e K_e − 2·lam·Σ K_e²`. -/
theorem sum_mul_drift_at (g K : ι → ℝ) (lam : ℝ) :
    ∑ e, K e * (g e - 2 * lam * K e) = (∑ e, g e * K e) - 2 * lam * ∑ e, K e ^ 2 := by
  rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun e _ => by ring

/-- **The price conserves the square budget**: `Σ K_e · drift_e = 0`. -/
theorem sum_mul_sqDrift (g K : ι → ℝ) (hK : ∑ e, K e ^ 2 ≠ 0) : ∑ e, K e * sqDrift g K e = 0 := by
  unfold sqDrift
  rw [sum_mul_drift_at]
  unfold sqPrice
  field_simp
  ring

/-- **No other price conserves it**: a common price `lam` with `Σ K_e (g_e − 2·lam·K_e) = 0` is `sqPrice`. -/
theorem sqPrice_unique (g K : ι → ℝ) (hK : ∑ e, K e ^ 2 ≠ 0) (lam : ℝ)
    (h : ∑ e, K e * (g e - 2 * lam * K e) = 0) : lam = sqPrice g K := by
  rw [sum_mul_drift_at] at h
  unfold sqPrice
  rw [eq_div_iff (mul_ne_zero two_ne_zero hK)]
  linarith

/-- **Dissipation identity**: `Σ g_e · drift_e = Σ drift_e²`. -/
theorem sum_gain_mul_sqDrift (g K : ι → ℝ) (hK : ∑ e, K e ^ 2 ≠ 0) :
    ∑ e, g e * sqDrift g K e = ∑ e, sqDrift g K e ^ 2 := by
  have h0 := sum_mul_sqDrift g K hK
  have h1 : ∑ e, sqDrift g K e ^ 2 =
      ∑ e, g e * sqDrift g K e - 2 * sqPrice g K * ∑ e, K e * sqDrift g K e := by
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun e _ => ?_
    unfold sqDrift
    ring
  rw [h1, h0]
  ring

/-- **Rest under the square budget = one common price.** Every drift vanishes exactly when some single `lam` has
`g_e = 2·lam·K_e` on every bond. -/
theorem sqDrift_eq_zero_iff (g K : ι → ℝ) (hK : ∑ e, K e ^ 2 ≠ 0) :
    (∀ e, sqDrift g K e = 0) ↔ ∃ lam : ℝ, ∀ e, g e = 2 * lam * K e := by
  constructor
  · intro h
    exact ⟨sqPrice g K, fun e => by have := h e; unfold sqDrift at this; linarith⟩
  · rintro ⟨lam, hl⟩ e
    have hsum : ∑ e, K e * (g e - 2 * lam * K e) = 0 :=
      Finset.sum_eq_zero fun e _ => by rw [hl e]; ring
    have hp := sqPrice_unique g K hK lam hsum
    unfold sqDrift
    rw [← hp, hl e]
    ring

/-- The plain bulk CLR at `r = 1/lam` is the rule with price `lam` (true for every `lam`, in Lean's `1/0 = 0`). -/
theorem clrDrift_one_div (η lam c K : ℝ) :
    clrDrift η (1 / lam) c K = η * (c * Bessel.R0 K - 2 * lam * K) := by
  unfold clrDrift
  rw [one_div, div_inv_eq_mul]
  ring

/-- **The square-budget CLR rests exactly on the plain CLR's rest states.** With gains `c_e R₀(K_e)`: every bond is at
rest under the budget rule iff there is ONE `lam` such that every bond is at rest under the plain bulk CLR with
`r = 1/lam`. -/
theorem sq_rest_iff_plain_rest (c K : ι → ℝ) (hK : ∑ e, K e ^ 2 ≠ 0) :
    (∀ e, sqDrift (fun e => c e * Bessel.R0 (K e)) K e = 0) ↔
      ∃ lam : ℝ, ∀ e, clrDrift 1 (1 / lam) (c e) (K e) = 0 := by
  rw [sqDrift_eq_zero_iff _ K hK]
  refine exists_congr fun lam => forall_congr' fun e => ?_
  rw [clrDrift_one_div]
  constructor
  · intro h; rw [h]; ring
  · intro h; linarith


/-- **ROOTING LEMMA: the square-budget rule is the spine's bulk CLR at the price read off the state.** With the CLR's
gain `c_e·R₀(K_e)`, a bond's drift under the square budget is `clrDrift` at unit rate with `r = 1/λ`, `λ` the price
`sqPrice` of the current couplings and alignments. (Real division: at `λ = 0` both sides are `c·R₀(K)`.) -/
theorem sqDrift_eq_clrDrift (c K : ι → ℝ) (e : ι) :
    sqDrift (fun e => c e * Bessel.R0 (K e)) K e
      = clrDrift 1 (1 / sqPrice (fun e => c e * Bessel.R0 (K e)) K) (c e) (K e) := by
  rw [clrDrift_one_div]
  unfold sqDrift
  ring

/-- **The price at uniform coupling**: with every `K_e = k ≠ 0` and gains `ρ·c_e`, `λ = ρ·ū / (2k)`, `ū` the mean of
the `c_e`. (For the CLR `ρ = R₀(k)`, so the `r` read off the state is `1/λ = 2k / (R₀(k)·ū)`.) -/
theorem sqPrice_uniform [Nonempty ι] (c : ι → ℝ) (k ρ : ℝ) (hk : k ≠ 0) :
    sqPrice (fun e => ρ * c e) (fun _ => k) = ρ * ((∑ e, c e) / Fintype.card ι) / (2 * k) := by
  have hN : (Fintype.card ι : ℝ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  have h1 : ∑ e, ρ * c e * k = ρ * k * ∑ e, c e := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun e _ => by ring
  have h2 : ∑ _e : ι, k ^ 2 = Fintype.card ι * k ^ 2 := by
    rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  unfold sqPrice
  rw [h1, h2]
  field_simp

/-- **A uniform lattice does not drift as a whole**: at uniform coupling a bond's drift is `ρ(c_e − ū)`. -/
theorem sqDrift_uniform [Nonempty ι] (c : ι → ℝ) (k ρ : ℝ) (hk : k ≠ 0) (e : ι) :
    sqDrift (fun e => ρ * c e) (fun _ => k) e = ρ * (c e - (∑ e, c e) / Fintype.card ι) := by
  unfold sqDrift
  rw [sqPrice_uniform c k ρ hk]
  field_simp

/-- **`Σ K²` is conserved along the square-budget flow.** If every coupling moves at `η · sqDrift`, the total
`Σ K_e²` has derivative zero. The gains `g` are whatever they are at the instant `t` (alignments may be moving). -/
theorem sq_budget_conserved (K : ℝ → ι → ℝ) (g : ι → ℝ) (η t : ℝ) (hK : ∑ e, K t e ^ 2 ≠ 0)
    (hk : ∀ e, HasDerivAt (fun s => K s e) (η * sqDrift g (K t) e) t) :
    HasDerivAt (fun s => ∑ e, K s e ^ 2) 0 t := by
  have hsq : ∀ e, HasDerivAt (fun s => K s e ^ 2) (2 * K t e * (η * sqDrift g (K t) e)) t := by
    intro e
    have h := (hk e).mul (hk e)
    convert h using 1
    · funext s
      simp [pow_two]
    · ring
  have h2 : HasDerivAt (fun s => ∑ e, K s e ^ 2) (∑ e, 2 * K t e * (η * sqDrift g (K t) e)) t := by
    have := HasDerivAt.sum (u := Finset.univ) (fun e _ => hsq e)
    convert this using 1
    funext s
    simp
  refine h2.congr_deriv ?_
  have h0 := sum_mul_sqDrift g (K t) hK
  have h3 : ∑ e, 2 * K t e * (η * sqDrift g (K t) e) = 2 * η * ∑ e, K t e * sqDrift g (K t) e := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun e _ => by ring
  rw [h3, h0]
  ring

/-- **At frozen alignments the square-budget CLR climbs `Σ c_e log I₀(K_e)`**, at the rate `η Σ drift_e²`. The `c_e`
are constants here: with moving phases this function is not a Lyapunov function of the joint flow (see the header). -/
theorem sq_budget_ascent (K : ℝ → ι → ℝ) (c : ι → ℝ) (η t : ℝ) (hK : ∑ e, K t e ^ 2 ≠ 0)
    (hk : ∀ e, HasDerivAt (fun s => K s e)
      (η * sqDrift (fun e => c e * Bessel.R0 (K t e)) (K t) e) t) :
    HasDerivAt (fun s => ∑ e, c e * Real.log (Bessel.I0 (K s e)))
      (η * ∑ e, sqDrift (fun e => c e * Bessel.R0 (K t e)) (K t) e ^ 2) t := by
  set D : ι → ℝ := sqDrift (fun e => c e * Bessel.R0 (K t e)) (K t) with hD
  have hterm : ∀ e, HasDerivAt (fun s => c e * Real.log (Bessel.I0 (K s e)))
      (c e * (Bessel.R0 (K t e) * (η * D e))) t := by
    intro e
    have h1 := (Bessel.hasDerivAt_log_I0 (K t e)).comp t (hk e)
    exact h1.const_mul (c e)
  have h2 : HasDerivAt (fun s => ∑ e, c e * Real.log (Bessel.I0 (K s e)))
      (∑ e, c e * (Bessel.R0 (K t e) * (η * D e))) t := by
    have := HasDerivAt.sum (u := Finset.univ) (fun e _ => hterm e)
    convert this using 1
    funext s
    simp
  refine h2.congr_deriv ?_
  have h0 := sum_gain_mul_sqDrift (fun e => c e * Bessel.R0 (K t e)) (K t) hK
  rw [← h0, Finset.mul_sum]
  exact Finset.sum_congr rfl fun e _ => by ring

/-! ### B. The cost budget: the price that holds `Σ W(k_e)`, and the joint descent of the energy -/

variable {n m : ℕ}

/-- **Joint dissipation under a conserved total cost (general mobility).** Phases follow the Kuramoto flow; each
coupling follows `k̇_e = −m_e (μ·w(k_e) − cos Δφ_e)` with ONE price `μ`, and `μ` is such that the total `Σ_e W(k_e)`
(`W′ = w`) is not changing (`hμ`). Then `Σ W` has derivative zero and the energy `H = −Σ k_e cos Δφ_e` itself has
derivative `−Σ_i (∂H/∂φ_i)² − Σ_e m_e (μ·w(k_e) − cos Δφ_e)²`. The alignment moves with the phases. -/
theorem joint_dissipation_conserved (g : BondGraph n m) (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ)
    (W w mob : ℝ → ℝ) (μ t : ℝ)
    (hφ : ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (-(mob (k t e)) * (μ * w (k t e) - Real.cos (bondDiff g (φ t) e))) t)
    (hW : ∀ e, HasDerivAt W (w (k t e)) (k t e))
    (hμ : ∑ e, w (k t e) * (-(mob (k t e)) * (μ * w (k t e) - Real.cos (bondDiff g (φ t) e))) = 0) :
    HasDerivAt (fun s => ∑ e, W (k s e)) 0 t ∧
      HasDerivAt (fun s => energy g (φ s) (k s))
        (-(∑ i, phaseGrad g (φ t) (k t) i ^ 2) -
          ∑ e, mob (k t e) * (μ * w (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) t := by
  have hW0 : HasDerivAt (fun s => ∑ e, W (k s e)) 0 t := by
    have := HasDerivAt.sum (u := Finset.univ) (fun e _ => (hW e).comp t (hk e))
    rw [hμ] at this
    convert this using 1
    funext s
    simp
  have hG : HasDerivAt (fun s => energy g (φ s) (k s) + ∑ e, μ * W (k s e))
      (-(∑ i, phaseGrad g (φ t) (k t) i ^ 2) -
        ∑ e, mob (k t e) * (μ * w (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) t :=
    joint_dissipation g φ k (fun x => μ * W x) (fun x => μ * w x) mob t hφ hk
      (fun e => (hW e).const_mul μ)
  refine ⟨hW0, ?_⟩
  have h := hG.sub (hW0.const_mul μ)
  convert h using 1
  · funext s
    simp [Finset.mul_sum]
  · ring

/-- The rule with price `μ`, `η[R₀(k)·c − 2μk]`, in mobility form: `−ηR₀(k)·(μ·W′(k) − c)` with `W′ = clrCostSlope 1`
(`k > 0`). -/
theorem priced_rule_eq_mobility_form (η μ c k : ℝ) (hk : 0 < k) :
    η * (Bessel.R0 k * c - 2 * μ * k) = -(clrMobility η k) * (μ * clrCostSlope 1 k - c) := by
  have hR : Bessel.R0 k ≠ 0 := (div_pos (Bessel.I1_pos k hk) (Bessel.I0_pos k)).ne'
  unfold clrMobility clrCostSlope
  field_simp
  ring

/-- **THE COST-BUDGET CLR LOWERS THE ENERGY, PHASES MOVING.** Phases follow the spine's A_φ (Kuramoto, identical
frequencies); every coupling follows `k̇_e = η[R₀(k_e) cos Δφ_e − 2μ k_e]` with one price `μ` that satisfies the price
equation `Σ k_e cos Δφ_e = 2μ Σ k_e²/R₀(k_e)` at the instant `t`. Then, with positive couplings and `η ≥ 0`:
the total cost `Σ clrCost 1 (k_e)` has derivative zero, and the Kuramoto energy `H = −Σ k_e cos Δφ_e` has derivative
`−Σ_i (∂H/∂φ_i)² − Σ_e η R₀(k_e)(μ·W′(k_e) − cos Δφ_e)² ≤ 0`. -/
theorem cost_budget_joint_descent (g : BondGraph n m) (η μ : ℝ) (hη : 0 ≤ η)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (hpos : ∀ e, 0 < k t e)
    (hφ : ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (η * (Bessel.R0 (k t e) * Real.cos (bondDiff g (φ t) e) - 2 * μ * k t e)) t)
    (hμ : ∑ e, k t e * Real.cos (bondDiff g (φ t) e) = 2 * μ * ∑ e, k t e ^ 2 / Bessel.R0 (k t e)) :
    HasDerivAt (fun s => ∑ e, clrCost 1 (k s e)) 0 t ∧
      HasDerivAt (fun s => energy g (φ s) (k s))
        (-(∑ i, phaseGrad g (φ t) (k t) i ^ 2) -
          ∑ e, clrMobility η (k t e) *
            (μ * clrCostSlope 1 (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) t ∧
      deriv (fun s => energy g (φ s) (k s)) t ≤ 0 := by
  have hk' : ∀ e, HasDerivAt (fun s => k s e)
      (-(clrMobility η (k t e)) * (μ * clrCostSlope 1 (k t e) - Real.cos (bondDiff g (φ t) e))) t := by
    intro e
    rw [← priced_rule_eq_mobility_form η μ _ _ (hpos e)]
    exact hk e
  have hterm : ∀ e, clrCostSlope 1 (k t e) *
      (-(clrMobility η (k t e)) * (μ * clrCostSlope 1 (k t e) - Real.cos (bondDiff g (φ t) e))) =
      2 * η * (k t e * Real.cos (bondDiff g (φ t) e)) -
        4 * η * μ * (k t e ^ 2 / Bessel.R0 (k t e)) := by
    intro e
    have hR : Bessel.R0 (k t e) ≠ 0 :=
      (div_pos (Bessel.I1_pos (k t e) (hpos e)) (Bessel.I0_pos (k t e))).ne'
    unfold clrMobility clrCostSlope
    field_simp
    ring
  have hsum : ∑ e, clrCostSlope 1 (k t e) *
      (-(clrMobility η (k t e)) * (μ * clrCostSlope 1 (k t e) - Real.cos (bondDiff g (φ t) e))) = 0 := by
    rw [Finset.sum_congr rfl fun e _ => hterm e, Finset.sum_sub_distrib, ← Finset.mul_sum,
      ← Finset.mul_sum, hμ]
    ring
  obtain ⟨hW0, hE⟩ := joint_dissipation_conserved g φ k (clrCost 1) (clrCostSlope 1) (clrMobility η) μ t
    hφ hk' (fun e => clrCost_hasDerivAt 1 (k t e) (hpos e)) hsum
  refine ⟨hW0, hE, ?_⟩
  rw [hE.deriv]
  have h1 : 0 ≤ ∑ i, phaseGrad g (φ t) (k t) i ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have h2 : 0 ≤ ∑ e, clrMobility η (k t e) *
      (μ * clrCostSlope 1 (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2 :=
    Finset.sum_nonneg fun e _ => mul_nonneg (clrMobility_nonneg η _ hη (hpos e)) (sq_nonneg _)
  linarith

/-- **At uniform coupling the two prices are one number**: the square-budget price `R₀(k)·ū/(2k)` solves the cost
budget's price equation `Σ k·c_e = 2μ Σ k²/R₀(k)`. The two rules differ only through the spread of the couplings. -/
theorem costPrice_uniform_eq [Nonempty ι] (c : ι → ℝ) (k : ℝ) (hk : 0 < k) :
    ∑ e, k * c e =
      2 * sqPrice (fun e => Bessel.R0 k * c e) (fun _ => k) * ∑ _e : ι, k ^ 2 / Bessel.R0 k := by
  have hR : Bessel.R0 k ≠ 0 := (div_pos (Bessel.I1_pos k hk) (Bessel.I0_pos k)).ne'
  have hN : (Fintype.card ι : ℝ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  rw [sqPrice_uniform c k (Bessel.R0 k) hk.ne', Finset.sum_const, Finset.card_univ, nsmul_eq_mul,
    ← Finset.mul_sum]
  field_simp

/-! ### C. Write, then rescale to a fixed length (the keys' rule without its trace) is the square budget -/

/-- **A write followed by a rescale to the fixed length `L` holds `Σ K²` exactly**, at every write size `ε`. -/
theorem write_then_rescale_sq (g K : ι → ℝ) (L ε : ℝ) (hS : ∑ i, (K i + ε * g i) ^ 2 ≠ 0) :
    ∑ e, (L * (K e + ε * g e) / Real.sqrt (∑ i, (K i + ε * g i) ^ 2)) ^ 2 = L ^ 2 := by
  have hS0 : 0 ≤ ∑ i, (K i + ε * g i) ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have h : ∀ e, (L * (K e + ε * g e) / Real.sqrt (∑ i, (K i + ε * g i) ^ 2)) ^ 2 =
      L ^ 2 / (∑ i, (K i + ε * g i) ^ 2) * (K e + ε * g e) ^ 2 := by
    intro e
    rw [div_pow, Real.sq_sqrt hS0, mul_pow]
    ring
  rw [Finset.sum_congr rfl fun e _ => h e, ← Finset.mul_sum]
  field_simp

/-- **To first order in the write size, write-then-rescale IS the square-budget rule.** A row `K` of length `L`
(`Σ K² = L²`, `L > 0`) receives the write `ε·g` and is rescaled to length `L`: the derivative of entry `e` in `ε` at
`ε = 0` is `sqDrift g K e = g_e − 2λK_e`, `λ = Σ g K / (2 Σ K²)`. So every statement of part A holds for such a row
with the write in the place of the gain: its price is forced, and (`sqDrift_eq_zero_iff`) it is at rest exactly when
what is written is a multiple of the row itself. -/
theorem write_then_rescale_hasDerivAt (g K : ι → ℝ) (L : ℝ) (hL : 0 < L) (hK : ∑ i, K i ^ 2 = L ^ 2) (e : ι) :
    HasDerivAt (fun ε : ℝ => L * (K e + ε * g e) / Real.sqrt (∑ i, (K i + ε * g i) ^ 2))
      (sqDrift g K e) 0 := by
  have hlin : ∀ i, HasDerivAt (fun ε : ℝ => K i + ε * g i) (g i) 0 := by
    intro i
    have h := ((hasDerivAt_id' (0 : ℝ)).mul_const (g i)).const_add (K i)
    exact h.congr_deriv (one_mul _)
  have hsq : ∀ i, HasDerivAt (fun ε : ℝ => (K i + ε * g i) ^ 2) (2 * K i * g i) 0 := by
    intro i
    have h := (hlin i).mul (hlin i)
    convert h using 1
    · funext ε
      simp [pow_two]
    · ring
  have hS : HasDerivAt (fun ε : ℝ => ∑ i, (K i + ε * g i) ^ 2) (∑ i, 2 * K i * g i) 0 := by
    have := HasDerivAt.sum (u := Finset.univ) (fun i _ => hsq i)
    convert this using 1
    funext ε
    simp
  have hsum : ∑ i, 2 * K i * g i = 2 * ∑ i, g i * K i := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by ring
  have hne : ∑ i, (K i + (0 : ℝ) * g i) ^ 2 ≠ 0 := by
    simp only [zero_mul, add_zero]
    rw [hK]
    exact pow_ne_zero 2 hL.ne'
  have hne' : Real.sqrt (∑ i, (K i + (0 : ℝ) * g i) ^ 2) ≠ 0 := by
    simp only [zero_mul, add_zero]
    rw [hK, Real.sqrt_sq hL.le]
    exact hL.ne'
  have hd : HasDerivAt (fun ε : ℝ => Real.sqrt (∑ i, (K i + ε * g i) ^ 2)) ((∑ i, g i * K i) / L) 0 := by
    have h := hS.sqrt hne
    refine h.congr_deriv ?_
    simp only [zero_mul, add_zero]
    rw [hK, Real.sqrt_sq hL.le, hsum]
    exact mul_div_mul_left _ _ two_ne_zero
  have hn : HasDerivAt (fun ε : ℝ => L * (K e + ε * g e)) (L * g e) 0 := (hlin e).const_mul L
  have hq := hn.div hd hne'
  refine hq.congr_deriv ?_
  simp only [zero_mul, add_zero]
  rw [hK, Real.sqrt_sq hL.le]
  unfold sqDrift sqPrice
  rw [hK]
  field_simp

/-- **A plain Hebbian gain is MATCHED by the square budget.** Phases follow the Kuramoto flow; every coupling follows
`k̇_e = η[cos Δφ_e − 2μ k_e]` (the gain is the alignment itself, with no Bessel factor: constant mobility) with one
price `μ` satisfying `Σ k_e cos Δφ_e = 2μ Σ k_e²`. Then `Σ k_e²` has derivative zero and the Kuramoto energy has
derivative `−Σ_i (∂H/∂φ_i)² − Σ_e η(2μ k_e − cos Δφ_e)² ≤ 0` (`η ≥ 0`). The total that a price must hold for the energy
to fall is fixed by the gain's mobility: constant mobility ↔ `Σ K²`; the CLR's `η R₀(K)` ↔ `Σ W(K)` (part B). -/
theorem hebbian_sq_budget_joint_descent (g : BondGraph n m) (η μ : ℝ) (hη : 0 ≤ η)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (hφ : ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (η * (Real.cos (bondDiff g (φ t) e) - 2 * μ * k t e)) t)
    (hμ : ∑ e, k t e * Real.cos (bondDiff g (φ t) e) = 2 * μ * ∑ e, k t e ^ 2) :
    HasDerivAt (fun s => ∑ e, k s e ^ 2) 0 t ∧
      HasDerivAt (fun s => energy g (φ s) (k s))
        (-(∑ i, phaseGrad g (φ t) (k t) i ^ 2) -
          ∑ e, η * (μ * (2 * k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) t ∧
      deriv (fun s => energy g (φ s) (k s)) t ≤ 0 := by
  have hk' : ∀ e, HasDerivAt (fun s => k s e)
      (-η * (μ * (2 * k t e) - Real.cos (bondDiff g (φ t) e))) t :=
    fun e => (hk e).congr_deriv (by ring)
  have hW : ∀ e, HasDerivAt (fun x : ℝ => x ^ 2) (2 * k t e) (k t e) := by
    intro e
    simpa using hasDerivAt_pow 2 (k t e)
  have hterm : ∀ e, 2 * k t e * (-η * (μ * (2 * k t e) - Real.cos (bondDiff g (φ t) e))) =
      2 * η * (k t e * Real.cos (bondDiff g (φ t) e)) - 4 * η * μ * k t e ^ 2 := fun e => by ring
  have hsum : ∑ e, 2 * k t e * (-η * (μ * (2 * k t e) - Real.cos (bondDiff g (φ t) e))) = 0 := by
    rw [Finset.sum_congr rfl fun e _ => hterm e, Finset.sum_sub_distrib, ← Finset.mul_sum,
      ← Finset.mul_sum, hμ]
    ring
  obtain ⟨hW0, hE⟩ : HasDerivAt (fun s => ∑ e, k s e ^ 2) 0 t ∧
      HasDerivAt (fun s => energy g (φ s) (k s))
        (-(∑ i, phaseGrad g (φ t) (k t) i ^ 2) -
          ∑ e, η * (μ * (2 * k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) t :=
    joint_dissipation_conserved g φ k (fun x => x ^ 2) (fun x => 2 * x) (fun _ => η) μ t hφ hk' hW hsum
  refine ⟨hW0, hE, ?_⟩
  rw [hE.deriv]
  have h1 : 0 ≤ ∑ i, phaseGrad g (φ t) (k t) i ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have h2 : 0 ≤ ∑ e, η * (μ * (2 * k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2 :=
    Finset.sum_nonneg fun e _ => mul_nonneg hη (sq_nonneg _)
  linarith

/-! ### D. The cost budget with noise (ensemble form) -/

section Thermal

open ThermalJointCoherenceAscent FiniteMarkovThermodynamics

variable {Ω : Type*} [Fintype Ω] [Nonempty Ω] [DecidableEq Ω]

/-- **Thermal joint dissipation under a conserved total cost (general mobility).** Noisy phases: a finite phase
alphabet whose law follows the master equation of rates in detailed balance with the Gibbs law of the CURRENT
couplings, temperature `T`. Couplings: `k̇_e = −m_e (μ·w(k_e) − ⟨c_e⟩_q)` with one price `μ` that keeps `Σ W(k_e)`
(`W′ = w`) from changing. Then `Σ W` has derivative zero and `⟨A_k⟩_q + T·S[q]` (the thermal capital with no cost
term) has derivative `T·σ(q) + Σ_e m_e (μ·w(k_e) − ⟨c_e⟩_q)²`. -/
theorem thermal_dissipation_conserved (T : ℝ) (hT : T ≠ 0) (c : Ω → Fin m → ℝ) (W w mob : ℝ → ℝ) (μ : ℝ)
    (q : ℝ → Ω → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (rates : StrictFiniteMarkovRates Ω) (p : StrictProbabilityDistribution Ω)
    (hbal : rates.DetailedBalance (gibbs T c (k t)))
    (hvalue : ∀ ω, q t ω = p.probability ω)
    (hq : ∀ ω, HasDerivAt (fun s => q s ω) (rates.probabilityVelocity p ω) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (-(mob (k t e)) * (μ * w (k t e) - meanAlign c p.probability e)) t)
    (hW : ∀ e, HasDerivAt W (w (k t e)) (k t e))
    (hμ : ∑ e, w (k t e) * (-(mob (k t e)) * (μ * w (k t e) - meanAlign c p.probability e)) = 0) :
    HasDerivAt (fun s => ∑ e, W (k s e)) 0 t ∧
      HasDerivAt (fun s => thermalCapital T (fun _ => 0) c (q s) (k s))
        (T * rates.entropyProduction p +
          ∑ e, mob (k t e) * (μ * w (k t e) - meanAlign c p.probability e) ^ 2) t := by
  have hW0 : HasDerivAt (fun s => ∑ e, W (k s e)) 0 t := by
    have := HasDerivAt.sum (u := Finset.univ) (fun e _ => (hW e).comp t (hk e))
    rw [hμ] at this
    convert this using 1
    funext s
    simp
  have hD : HasDerivAt (fun s => thermalCapital T (fun x => μ * W x) c (q s) (k s))
      (T * rates.entropyProduction p +
        ∑ e, mob (k t e) * (μ * w (k t e) - meanAlign c p.probability e) ^ 2) t :=
    thermal_joint_dissipation T hT c (fun x => μ * W x) (fun x => μ * w x) mob q k t rates p hbal hvalue hq hk
      (fun e => (hW e).const_mul μ)
  refine ⟨hW0, ?_⟩
  have h := hD.add (hW0.const_mul μ)
  convert h using 1
  · funext s
    unfold thermalCapital
    simp [Finset.mul_sum]
  · ring

/-- **THE COST-BUDGET CLR WITH NOISE: ALIGNMENT PLUS `T`·ENTROPY NEVER FALLS.** Noisy phases as above, `T > 0`; every
coupling follows `k̇_e = η[R₀(k_e)⟨c_e⟩_q − 2μ k_e]`, driven by the ENSEMBLE alignment, with one price `μ` satisfying
`Σ k_e ⟨c_e⟩_q = 2μ Σ k_e²/R₀(k_e)`. With positive couplings and `η ≥ 0`: `Σ clrCost 1 (k_e)` has derivative zero and
`⟨A_k⟩_q + T·S[q]` has derivative `T·σ(q) + Σ_e η R₀(k_e)(μ·W′(k_e) − ⟨c_e⟩_q)² ≥ 0`. -/
theorem thermal_cost_budget_ascent (η μ T : ℝ) (hη : 0 ≤ η) (hT : 0 < T)
    (c : Ω → Fin m → ℝ) (q : ℝ → Ω → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (rates : StrictFiniteMarkovRates Ω) (p : StrictProbabilityDistribution Ω)
    (hbal : rates.DetailedBalance (gibbs T c (k t)))
    (hvalue : ∀ ω, q t ω = p.probability ω)
    (hq : ∀ ω, HasDerivAt (fun s => q s ω) (rates.probabilityVelocity p ω) t)
    (hpos : ∀ e, 0 < k t e)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (η * (Bessel.R0 (k t e) * meanAlign c p.probability e - 2 * μ * k t e)) t)
    (hμ : ∑ e, k t e * meanAlign c p.probability e = 2 * μ * ∑ e, k t e ^ 2 / Bessel.R0 (k t e)) :
    HasDerivAt (fun s => ∑ e, clrCost 1 (k s e)) 0 t ∧
      HasDerivAt (fun s => thermalCapital T (fun _ => 0) c (q s) (k s))
        (T * rates.entropyProduction p +
          ∑ e, clrMobility η (k t e) *
            (μ * clrCostSlope 1 (k t e) - meanAlign c p.probability e) ^ 2) t ∧
      0 ≤ deriv (fun s => thermalCapital T (fun _ => 0) c (q s) (k s)) t := by
  have hk' : ∀ e, HasDerivAt (fun s => k s e)
      (-(clrMobility η (k t e)) * (μ * clrCostSlope 1 (k t e) - meanAlign c p.probability e)) t := by
    intro e
    rw [← priced_rule_eq_mobility_form η μ _ _ (hpos e)]
    exact hk e
  have hterm : ∀ e, clrCostSlope 1 (k t e) *
      (-(clrMobility η (k t e)) * (μ * clrCostSlope 1 (k t e) - meanAlign c p.probability e)) =
      2 * η * (k t e * meanAlign c p.probability e) -
        4 * η * μ * (k t e ^ 2 / Bessel.R0 (k t e)) := by
    intro e
    have hR : Bessel.R0 (k t e) ≠ 0 :=
      (div_pos (Bessel.I1_pos (k t e) (hpos e)) (Bessel.I0_pos (k t e))).ne'
    unfold clrMobility clrCostSlope
    field_simp
    ring
  have hsum : ∑ e, clrCostSlope 1 (k t e) *
      (-(clrMobility η (k t e)) * (μ * clrCostSlope 1 (k t e) - meanAlign c p.probability e)) = 0 := by
    rw [Finset.sum_congr rfl fun e _ => hterm e, Finset.sum_sub_distrib, ← Finset.mul_sum,
      ← Finset.mul_sum, hμ]
    ring
  obtain ⟨hW0, hE⟩ := thermal_dissipation_conserved T hT.ne' c (clrCost 1) (clrCostSlope 1) (clrMobility η) μ
    q k t rates p hbal hvalue hq hk' (fun e => clrCost_hasDerivAt 1 (k t e) (hpos e)) hsum
  refine ⟨hW0, hE, ?_⟩
  rw [hE.deriv]
  have h1 : 0 ≤ T * rates.entropyProduction p := mul_nonneg hT.le (rates.entropyProduction_nonnegative p)
  have h2 : 0 ≤ ∑ e, clrMobility η (k t e) *
      (μ * clrCostSlope 1 (k t e) - meanAlign c p.probability e) ^ 2 :=
    Finset.sum_nonneg fun e _ => mul_nonneg (clrMobility_nonneg η _ hη (hpos e)) (sq_nonneg _)
  linarith

/-- **THE HEBBIAN SQUARE-BUDGET RULE WITH NOISE: ALIGNMENT PLUS `T`·ENTROPY NEVER FALLS** (ensemble form). Noisy
phases: a finite phase alphabet whose law follows rates in detailed balance with the Gibbs law of the current
couplings at temperature `T > 0`. Every coupling follows `k̇_e = η[⟨c_e⟩ − 2μ k_e]` (the gain is the ensemble
alignment itself, no Bessel factor) with one price `μ` satisfying `Σ k_e ⟨c_e⟩ = 2μ Σ k_e²`. Then `Σ k_e²` has
derivative zero and `⟨A⟩ + T·S` has derivative `T·σ + Σ η(2μ k_e − ⟨c_e⟩)² ≥ 0`. No positivity of the couplings is
needed. Reading (not a theorem here): with the phases at the Gibbs law, `⟨A⟩ + T·S = T·log Z_T(k)`, so slow learning
under this rule climbs `T·log Z` on the sphere `Σ k² = const`; its rest states are the stationary points of `T·log Z`
there, and the uniform lattice is one of them at every temperature. Which of them is the highest is NOT decided here
(DESIGN 11.302, item 3: by the common tangent the whole lattice is highest only below about 0.85 of its edge). -/
theorem thermal_hebbian_sq_budget_ascent (η μ T : ℝ) (hη : 0 ≤ η) (hT : 0 < T)
    (c : Ω → Fin m → ℝ) (q : ℝ → Ω → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (rates : StrictFiniteMarkovRates Ω) (p : StrictProbabilityDistribution Ω)
    (hbal : rates.DetailedBalance (gibbs T c (k t)))
    (hvalue : ∀ ω, q t ω = p.probability ω)
    (hq : ∀ ω, HasDerivAt (fun s => q s ω) (rates.probabilityVelocity p ω) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e) (η * (meanAlign c p.probability e - 2 * μ * k t e)) t)
    (hμ : ∑ e, k t e * meanAlign c p.probability e = 2 * μ * ∑ e, k t e ^ 2) :
    HasDerivAt (fun s => ∑ e, k s e ^ 2) 0 t ∧
      HasDerivAt (fun s => thermalCapital T (fun _ => 0) c (q s) (k s))
        (T * rates.entropyProduction p +
          ∑ e, η * (μ * (2 * k t e) - meanAlign c p.probability e) ^ 2) t ∧
      0 ≤ deriv (fun s => thermalCapital T (fun _ => 0) c (q s) (k s)) t := by
  have hk' : ∀ e, HasDerivAt (fun s => k s e)
      (-η * (μ * (2 * k t e) - meanAlign c p.probability e)) t :=
    fun e => (hk e).congr_deriv (by ring)
  have hW : ∀ e, HasDerivAt (fun x : ℝ => x ^ 2) (2 * k t e) (k t e) := by
    intro e
    simpa using hasDerivAt_pow 2 (k t e)
  have hterm : ∀ e, 2 * k t e * (-η * (μ * (2 * k t e) - meanAlign c p.probability e)) =
      2 * η * (k t e * meanAlign c p.probability e) - 4 * η * μ * k t e ^ 2 := fun e => by ring
  have hsum : ∑ e, 2 * k t e * (-η * (μ * (2 * k t e) - meanAlign c p.probability e)) = 0 := by
    rw [Finset.sum_congr rfl fun e _ => hterm e, Finset.sum_sub_distrib, ← Finset.mul_sum,
      ← Finset.mul_sum, hμ]
    ring
  obtain ⟨hW0, hE⟩ := thermal_dissipation_conserved T hT.ne' c (fun x => x ^ 2) (fun x => 2 * x) (fun _ => η) μ
    q k t rates p hbal hvalue hq hk' hW hsum
  refine ⟨hW0, hE, ?_⟩
  rw [hE.deriv]
  have h1 : 0 ≤ T * rates.entropyProduction p := mul_nonneg hT.le (rates.entropyProduction_nonnegative p)
  have h2 : 0 ≤ ∑ e, η * (μ * (2 * k t e) - meanAlign c p.probability e) ^ 2 :=
    Finset.sum_nonneg fun e _ => mul_nonneg hη (sq_nonneg _)
  linarith

end Thermal

/-! ### E. A pattern in the couplings of a uniform budget lattice: its first-order rate -/

/-- The first-order rate of a zero-sum pattern in the couplings of a uniform lattice at coupling `k`, mean alignment
`ū`, when the alignment answers the pattern with the factor `χ`: `R₀(k)·(χ − ū·(1/k − R₀′(k)/R₀(k)))`. -/
noncomputable def patternRate (k ū χ : ℝ) : ℝ :=
  Bessel.R0 k * (χ - ū * (1 / k - (1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k) / Bessel.R0 k))

theorem line_hasDerivAt (k ve : ℝ) : HasDerivAt (fun ε : ℝ => k + ε * ve) ve 0 := by
  have h := ((hasDerivAt_id' (0 : ℝ)).mul_const ve).const_add k
  exact h.congr_deriv (one_mul _)

theorem R0_line_hasDerivAt (k ve : ℝ) (hk : 0 < k) :
    HasDerivAt (fun ε : ℝ => Bessel.R0 (k + ε * ve))
      ((1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k) * ve) 0 := by
  have h' : HasDerivAt Bessel.R0 (1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k) (k + (0 : ℝ) * ve) := by
    have hk0 : k + (0 : ℝ) * ve = k := by simp
    rw [hk0]
    exact Bessel.hasDerivAt_R0 k hk.ne'
  exact h'.comp (0 : ℝ) (line_hasDerivAt k ve)

/-- One bond of a priced rule on the line `K(ε) = k + ε·v`: if the common price does not move to first order and
sits at the uniform lattice's value, the bond's drift moves by `patternRate · v_e`. -/
theorem priced_line_hasDerivAt (k ū χ ve : ℝ) (hk : 0 < k) (c p : ℝ → ℝ)
    (hc : HasDerivAt c (χ * ve) 0) (hc0 : c 0 = ū)
    (hp : HasDerivAt p 0 0) (hp0 : p 0 = Bessel.R0 k * ū / (2 * k)) :
    HasDerivAt (fun ε : ℝ => c ε * Bessel.R0 (k + ε * ve) - 2 * p ε * (k + ε * ve))
      (patternRate k ū χ * ve) 0 := by
  have hR0 : Bessel.R0 k ≠ 0 := (JointCoherenceConvergence.R0_pos_of_pos k hk).ne'
  have h := (hc.mul (R0_line_hasDerivAt k ve hk)).sub ((hp.const_mul (2 : ℝ)).mul (line_hasDerivAt k ve))
  convert h using 1
  simp only [hc0, hp0, zero_mul, add_zero, mul_zero]
  unfold patternRate
  field_simp
  ring

/-- The square budget's price does not move to first order along a zero-sum pattern. -/
theorem sqPrice_line_hasDerivAt [Nonempty ι] (k ū χ : ℝ) (hk : 0 < k) (v : ι → ℝ) (hv : ∑ i, v i = 0)
    (c : ι → ℝ → ℝ) (hc : ∀ i, HasDerivAt (c i) (χ * v i) 0) (hc0 : ∀ i, c i 0 = ū) :
    HasDerivAt (fun ε : ℝ => sqPrice (fun i => c i ε * Bessel.R0 (k + ε * v i)) (fun i => k + ε * v i)) 0 0 := by
  have hnum_i : ∀ i, HasDerivAt (fun ε : ℝ => c i ε * Bessel.R0 (k + ε * v i) * (k + ε * v i))
      (v i * (χ * Bessel.R0 k * k + ū * (1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k) * k + ū * Bessel.R0 k)) 0 := by
    intro i
    have h := ((hc i).mul (R0_line_hasDerivAt k (v i) hk)).mul (line_hasDerivAt k (v i))
    convert h using 1
    simp only [Pi.mul_apply, hc0 i, zero_mul, add_zero]
    ring
  have hnum : HasDerivAt (fun ε : ℝ => ∑ i, c i ε * Bessel.R0 (k + ε * v i) * (k + ε * v i))
      (∑ i, v i * (χ * Bessel.R0 k * k + ū * (1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k) * k + ū * Bessel.R0 k)) 0 := by
    have := HasDerivAt.sum (u := Finset.univ) (fun i _ => hnum_i i)
    convert this using 1
    funext ε
    simp
  have hnum0 : ∑ i, v i * (χ * Bessel.R0 k * k + ū * (1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k) * k + ū * Bessel.R0 k) = 0 := by
    rw [← Finset.sum_mul, hv, zero_mul]
  have hsq_i : ∀ i, HasDerivAt (fun ε : ℝ => (k + ε * v i) ^ 2) (v i * (2 * k)) 0 := by
    intro i
    have h := (line_hasDerivAt k (v i)).mul (line_hasDerivAt k (v i))
    convert h using 1
    · funext ε
      simp [pow_two]
    · simp only [zero_mul, add_zero]
      ring
  have hden : HasDerivAt (fun ε : ℝ => 2 * ∑ i, (k + ε * v i) ^ 2) (2 * ∑ i, v i * (2 * k)) 0 := by
    have := HasDerivAt.sum (u := Finset.univ) (fun i _ => hsq_i i)
    have h2 := this.const_mul (2 : ℝ)
    convert h2 using 1
    funext ε
    simp
  have hden0 : 2 * ∑ i, v i * (2 * k) = 0 := by
    rw [← Finset.sum_mul, hv, zero_mul, mul_zero]
  have hne : 2 * ∑ i, (k + (0 : ℝ) * v i) ^ 2 ≠ 0 := by
    simp only [zero_mul, add_zero]
    have hpos : 0 < ∑ _i : ι, k ^ 2 := Finset.sum_pos (fun _ _ => by positivity) Finset.univ_nonempty
    exact (mul_pos two_pos hpos).ne'
  have h := hnum.div hden hne
  rw [hnum0, hden0] at h
  simp only [zero_mul, mul_zero, sub_zero, zero_div] at h
  exact h

/-- On the uniform lattice the square budget's price is `R₀(k)·ū / 2k`. -/
theorem sqPrice_line_zero [Nonempty ι] (k ū : ℝ) (hk : 0 < k) (v : ι → ℝ) (c : ι → ℝ → ℝ) (hc0 : ∀ i, c i 0 = ū) :
    sqPrice (fun i => c i 0 * Bessel.R0 (k + (0 : ℝ) * v i)) (fun i => k + (0 : ℝ) * v i)
      = Bessel.R0 k * ū / (2 * k) := by
  have hN : (Fintype.card ι : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr Fintype.card_ne_zero
  unfold sqPrice
  simp only [hc0, zero_mul, add_zero, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  field_simp

/-- **A PATTERN UNDER THE SQUARE BUDGET.** Uniform lattice at coupling `k > 0` with alignment `ū` on every bond; a
pattern `v` with `Σ v = 0`; the alignments answer the pattern with one factor `χ` (`v` is an eigen-pattern of the
alignment's response). Then every bond's drift under the square-budget rule moves, to first order, by
`patternRate k ū χ · v_e`. -/
theorem sq_budget_pattern_rate [Nonempty ι] (k ū χ : ℝ) (hk : 0 < k) (v : ι → ℝ) (hv : ∑ i, v i = 0)
    (c : ι → ℝ → ℝ) (hc : ∀ i, HasDerivAt (c i) (χ * v i) 0) (hc0 : ∀ i, c i 0 = ū) (e : ι) :
    HasDerivAt (fun ε : ℝ => sqDrift (fun i => c i ε * Bessel.R0 (k + ε * v i)) (fun i => k + ε * v i) e)
      (patternRate k ū χ * v e) 0 :=
  priced_line_hasDerivAt k ū χ (v e) hk (c e)
    (fun ε => sqPrice (fun i => c i ε * Bessel.R0 (k + ε * v i)) (fun i => k + ε * v i))
    (hc e) (hc0 e) (sqPrice_line_hasDerivAt k ū χ hk v hv c hc hc0) (sqPrice_line_zero k ū hk v c hc0)

/-- The cost budget's price along the line `K(ε) = k + ε·v`. -/
noncomputable def costPriceLine (k : ℝ) (v : ι → ℝ) (c : ι → ℝ → ℝ) (ε : ℝ) : ℝ :=
  (∑ i, (k + ε * v i) * c i ε) / (2 * ∑ i, (k + ε * v i) ^ 2 / Bessel.R0 (k + ε * v i))

/-- The cost budget's price does not move to first order along a zero-sum pattern. -/
theorem costPriceLine_hasDerivAt [Nonempty ι] (k ū χ : ℝ) (hk : 0 < k) (v : ι → ℝ) (hv : ∑ i, v i = 0)
    (c : ι → ℝ → ℝ) (hc : ∀ i, HasDerivAt (c i) (χ * v i) 0) (hc0 : ∀ i, c i 0 = ū) :
    HasDerivAt (costPriceLine k v c) 0 0 := by
  have hR0pos : 0 < Bessel.R0 k := JointCoherenceConvergence.R0_pos_of_pos k hk
  have hnum_i : ∀ i, HasDerivAt (fun ε : ℝ => (k + ε * v i) * c i ε) (v i * (ū + k * χ)) 0 := by
    intro i
    have h := (line_hasDerivAt k (v i)).mul (hc i)
    convert h using 1
    simp only [hc0 i, zero_mul, add_zero]
    ring
  have hnum : HasDerivAt (fun ε : ℝ => ∑ i, (k + ε * v i) * c i ε) (∑ i, v i * (ū + k * χ)) 0 := by
    have := HasDerivAt.sum (u := Finset.univ) (fun i _ => hnum_i i)
    convert this using 1
    funext ε
    simp
  have hnum0 : ∑ i, v i * (ū + k * χ) = 0 := by rw [← Finset.sum_mul, hv, zero_mul]
  have hden_i : ∀ i, HasDerivAt (fun ε : ℝ => (k + ε * v i) ^ 2 / Bessel.R0 (k + ε * v i))
      (v i * ((2 * k * Bessel.R0 k - k ^ 2 * (1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k)) / Bessel.R0 k ^ 2)) 0 := by
    intro i
    have hsq : HasDerivAt (fun ε : ℝ => (k + ε * v i) ^ 2) (v i * (2 * k)) 0 := by
      have h := (line_hasDerivAt k (v i)).mul (line_hasDerivAt k (v i))
      convert h using 1
      · funext ε
        simp [pow_two]
      · simp only [zero_mul, add_zero]
        ring
    have hne : Bessel.R0 (k + (0 : ℝ) * v i) ≠ 0 := by
      simp only [zero_mul, add_zero]
      exact hR0pos.ne'
    have h := hsq.div (R0_line_hasDerivAt k (v i) hk) hne
    convert h using 1
    simp only [zero_mul, add_zero]
    field_simp
  have hden : HasDerivAt (fun ε : ℝ => 2 * ∑ i, (k + ε * v i) ^ 2 / Bessel.R0 (k + ε * v i))
      (2 * ∑ i, v i * ((2 * k * Bessel.R0 k - k ^ 2 * (1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k)) / Bessel.R0 k ^ 2)) 0 := by
    have := HasDerivAt.sum (u := Finset.univ) (fun i _ => hden_i i)
    have h2 := this.const_mul (2 : ℝ)
    convert h2 using 1
    funext ε
    simp
  have hden0 : 2 * ∑ i, v i * ((2 * k * Bessel.R0 k - k ^ 2 * (1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k)) / Bessel.R0 k ^ 2) = 0 := by
    rw [← Finset.sum_mul, hv, zero_mul, mul_zero]
  have hne : 2 * ∑ i, (k + (0 : ℝ) * v i) ^ 2 / Bessel.R0 (k + (0 : ℝ) * v i) ≠ 0 := by
    simp only [zero_mul, add_zero]
    have hpos : 0 < ∑ _i : ι, k ^ 2 / Bessel.R0 k :=
      Finset.sum_pos (fun _ _ => div_pos (by positivity) hR0pos) Finset.univ_nonempty
    exact (mul_pos two_pos hpos).ne'
  have h := hnum.div hden hne
  rw [hnum0, hden0] at h
  simp only [zero_mul, mul_zero, sub_zero, zero_div] at h
  exact h

/-- On the uniform lattice the cost budget's price is the same number, `R₀(k)·ū / 2k`. -/
theorem costPriceLine_zero [Nonempty ι] (k ū : ℝ) (hk : 0 < k) (v : ι → ℝ) (c : ι → ℝ → ℝ) (hc0 : ∀ i, c i 0 = ū) :
    costPriceLine k v c 0 = Bessel.R0 k * ū / (2 * k) := by
  have hN : (Fintype.card ι : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr Fintype.card_ne_zero
  have hR0 : Bessel.R0 k ≠ 0 := (JointCoherenceConvergence.R0_pos_of_pos k hk).ne'
  unfold costPriceLine
  simp only [hc0, zero_mul, add_zero, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  field_simp

/-- **A PATTERN UNDER THE COST BUDGET: THE SAME RATE.** Same setting as `sq_budget_pattern_rate`, for the rule that
holds `Σ W(k_e)`: every bond's drift moves, to first order, by the same `patternRate k ū χ · v_e`. So the two budget
rules have the same linear part about a uniform lattice. -/
theorem cost_budget_pattern_rate [Nonempty ι] (k ū χ : ℝ) (hk : 0 < k) (v : ι → ℝ) (hv : ∑ i, v i = 0)
    (c : ι → ℝ → ℝ) (hc : ∀ i, HasDerivAt (c i) (χ * v i) 0) (hc0 : ∀ i, c i 0 = ū) (e : ι) :
    HasDerivAt (fun ε : ℝ => c e ε * Bessel.R0 (k + ε * v e) - 2 * costPriceLine k v c ε * (k + ε * v e))
      (patternRate k ū χ * v e) 0 :=
  priced_line_hasDerivAt k ū χ (v e) hk (c e) (costPriceLine k v c)
    (hc e) (hc0 e) (costPriceLine_hasDerivAt k ū χ hk v hv c hc hc0) (costPriceLine_zero k ū hk v c hc0)

/-- **THE PATTERN SHRINKS EXACTLY WHEN THE ALIGNMENT'S ELASTICITY IS BELOW THE COST SLOPE'S.** With `ū > 0`:
`patternRate < 0 ⟺ k·χ/ū < 1 − k·R₀′(k)/R₀(k)`. The right side is the elasticity of the plain rule's cost slope
(`SettledLattice.clrCostSlope_elasticity_eq`), the same number that decides the plain rule's fold
(`SettledLattice.stable_iff_elasticity_lt`), there for the uniform mode, here for a pattern that keeps the total. -/
theorem patternRate_neg_iff (k ū χ : ℝ) (hk : 0 < k) (hū : 0 < ū) :
    patternRate k ū χ < 0 ↔
      k * χ / ū < 1 - k * (1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k) / Bessel.R0 k := by
  have hR0pos : 0 < Bessel.R0 k := JointCoherenceConvergence.R0_pos_of_pos k hk
  have hR0 : Bessel.R0 k ≠ 0 := hR0pos.ne'
  have key : patternRate k ū χ = Bessel.R0 k * ū / k *
      (k * χ / ū - (1 - k * (1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k) / Bessel.R0 k)) := by
    unfold patternRate
    field_simp
  have hpos : 0 < Bessel.R0 k * ū / k := div_pos (mul_pos hR0pos hū) hk
  rw [key]
  constructor
  · intro h
    by_contra hcon
    rw [not_lt] at hcon
    have := mul_nonneg hpos.le (sub_nonneg.mpr hcon)
    linarith
  · intro h
    exact mul_neg_of_pos_of_neg hpos (sub_neg.mpr h)

/-! ### F. The plain Hebbian gain under the square budget: its pattern rate, no scale, no rest at zero -/

/-- The Hebbian price does not move to first order along a zero-sum pattern. -/
theorem hebbPrice_line_hasDerivAt [Nonempty ι] (k ū χ : ℝ) (hk : 0 < k) (v : ι → ℝ) (hv : ∑ i, v i = 0)
    (c : ι → ℝ → ℝ) (hc : ∀ i, HasDerivAt (c i) (χ * v i) 0) (hc0 : ∀ i, c i 0 = ū) :
    HasDerivAt (fun ε : ℝ => sqPrice (fun i => c i ε) (fun i => k + ε * v i)) 0 0 := by
  have hnum_i : ∀ i, HasDerivAt (fun ε : ℝ => c i ε * (k + ε * v i)) (v i * (χ * k + ū)) 0 := by
    intro i
    have h := (hc i).mul (line_hasDerivAt k (v i))
    convert h using 1
    simp only [hc0 i, zero_mul, add_zero]
    ring
  have hnum : HasDerivAt (fun ε : ℝ => ∑ i, c i ε * (k + ε * v i)) (∑ i, v i * (χ * k + ū)) 0 := by
    have := HasDerivAt.sum (u := Finset.univ) (fun i _ => hnum_i i)
    convert this using 1
    funext ε
    simp
  have hnum0 : ∑ i, v i * (χ * k + ū) = 0 := by
    rw [← Finset.sum_mul, hv, zero_mul]
  have hsq_i : ∀ i, HasDerivAt (fun ε : ℝ => (k + ε * v i) ^ 2) (v i * (2 * k)) 0 := by
    intro i
    have h := (line_hasDerivAt k (v i)).mul (line_hasDerivAt k (v i))
    convert h using 1
    · funext ε
      simp [pow_two]
    · simp only [zero_mul, add_zero]
      ring
  have hden : HasDerivAt (fun ε : ℝ => 2 * ∑ i, (k + ε * v i) ^ 2) (2 * ∑ i, v i * (2 * k)) 0 := by
    have := HasDerivAt.sum (u := Finset.univ) (fun i _ => hsq_i i)
    have h2 := this.const_mul (2 : ℝ)
    convert h2 using 1
    funext ε
    simp
  have hden0 : 2 * ∑ i, v i * (2 * k) = 0 := by
    rw [← Finset.sum_mul, hv, zero_mul, mul_zero]
  have hne : 2 * ∑ i, (k + (0 : ℝ) * v i) ^ 2 ≠ 0 := by
    simp only [zero_mul, add_zero]
    have hpos : 0 < ∑ _i : ι, k ^ 2 := Finset.sum_pos (fun _ _ => by positivity) Finset.univ_nonempty
    exact (mul_pos two_pos hpos).ne'
  have h := hnum.div hden hne
  rw [hnum0, hden0] at h
  simp only [zero_mul, mul_zero, sub_zero, zero_div] at h
  exact h

/-- On the uniform lattice the Hebbian price is `ū / 2k`. -/
theorem hebbPrice_line_zero [Nonempty ι] (k ū : ℝ) (hk : 0 < k) (v : ι → ℝ) (c : ι → ℝ → ℝ) (hc0 : ∀ i, c i 0 = ū) :
    sqPrice (fun i => c i 0) (fun i => k + (0 : ℝ) * v i) = ū / (2 * k) := by
  have hN : (Fintype.card ι : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr Fintype.card_ne_zero
  unfold sqPrice
  simp only [hc0, zero_mul, add_zero, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  field_simp

/-- **A PATTERN UNDER THE HEBBIAN SQUARE BUDGET.** Uniform lattice at coupling `k > 0` with alignment `ū` on every
bond; a pattern `v` with `Σ v = 0`; the alignments answer the pattern with one factor `χ`. Under the rule
`K̇_e = c_e − 2λK_e` (the gain is the alignment itself, no Bessel factor) every bond's drift moves, to first order, by
`(χ − ū/k) · v_e`. It is `patternRate` (part E) with `R₀` replaced by one. -/
theorem hebb_budget_pattern_rate [Nonempty ι] (k ū χ : ℝ) (hk : 0 < k) (v : ι → ℝ) (hv : ∑ i, v i = 0)
    (c : ι → ℝ → ℝ) (hc : ∀ i, HasDerivAt (c i) (χ * v i) 0) (hc0 : ∀ i, c i 0 = ū) (e : ι) :
    HasDerivAt (fun ε : ℝ => sqDrift (fun i => c i ε) (fun i => k + ε * v i) e) ((χ - ū / k) * v e) 0 := by
  have hp := hebbPrice_line_hasDerivAt k ū χ hk v hv c hc hc0
  have hp0 : sqPrice (fun i => c i 0) (fun _ : ι => k) = ū / (2 * k) := by
    have := hebbPrice_line_zero k ū hk v c hc0
    simpa using this
  have h := (hc e).sub ((hp.const_mul (2 : ℝ)).mul (line_hasDerivAt k (v e)))
  convert h using 1
  simp only [zero_mul, add_zero, mul_zero]
  rw [hp0]
  field_simp
  ring

/-- **UNDER THE HEBBIAN GAIN THE PATTERN SHRINKS EXACTLY WHEN THE ALIGNMENT'S ELASTICITY IS BELOW ONE**, at every
coupling: `χ − ū/k < 0 ↔ k·χ/ū < 1`. Under the CLR's Bessel gain the bound is the cost slope's elasticity, which
depends on `k` (`patternRate_neg_iff`); here no coupling is singled out. -/
theorem hebb_pattern_neg_iff (k ū χ : ℝ) (hk : 0 < k) (hū : 0 < ū) :
    χ - ū / k < 0 ↔ k * χ / ū < 1 := by
  rw [div_lt_one hū, sub_neg, lt_div_iff₀ hk, mul_comm]

/-- A common factor on the couplings divides the price by it. -/
theorem sqPrice_smul (g K : ι → ℝ) (a : ℝ) (ha : a ≠ 0) :
    sqPrice g (fun i => a * K i) = sqPrice g K / a := by
  unfold sqPrice
  have h1 : ∑ e, g e * (a * K e) = a * ∑ e, g e * K e := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun e _ => by ring
  have h2 : ∑ e, (a * K e) ^ 2 = a ^ 2 * ∑ e, K e ^ 2 := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun e _ => by ring
  rw [h1, h2]
  by_cases hS : ∑ e, K e ^ 2 = 0
  · simp [hS]
  · field_simp

/-- **THE SQUARE-BUDGET DRIFT AT FIXED GAINS HAS NO SCALE**: a common factor `a ≠ 0` on every coupling leaves every
bond's drift unchanged. With the Hebbian gain (the alignments, which depend on the phases alone) this is the whole
rule, so `(K, T, η)` and `(aK, aT, a²η)` are one lattice on a clock `a` times faster (the Kuramoto force is linear in
the couplings, `phaseGrad_smul`). With the CLR's gain `c_e R₀(K_e)` the gains themselves change with `a`. -/
theorem sqDrift_smul (g K : ι → ℝ) (a : ℝ) (ha : a ≠ 0) (e : ι) :
    sqDrift g (fun i => a * K i) e = sqDrift g K e := by
  unfold sqDrift
  rw [sqPrice_smul g K a ha]
  field_simp

/-- **A coupling at zero moves at its gain**: under the Hebbian gain a dead bond between aligned neighbours grows
back (`c_e > 0`); under the CLR's gain `c_e R₀(K_e)` it is at rest, since `R₀(0) = 0`. -/
theorem sqDrift_of_coupling_zero (g K : ι → ℝ) (e : ι) (h : K e = 0) : sqDrift g K e = g e := by
  unfold sqDrift
  rw [h]
  ring

/-- The Kuramoto force is linear in the couplings. -/
theorem phaseGrad_smul (g : BondGraph n m) (φ : Fin n → ℝ) (k : Fin m → ℝ) (a : ℝ) (i : Fin n) :
    phaseGrad g φ (fun e => a * k e) i = a * phaseGrad g φ k i := by
  unfold phaseGrad
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun e _ => by ring

/-- **THE HEBBIAN BUDGET LATTICE HAS NO SCALE OF ITS OWN.** On a bond graph, a common factor `a ≠ 0` on every
coupling multiplies the Kuramoto force on every phase by `a` and leaves every bond's drift under the Hebbian
square-budget rule (gain `cos Δφ_e`) unchanged. So `(K, T, η)` and `(aK, aT, a²η)` are the same lattice on a clock
`a` times faster, and the budget is not a parameter beside `K/T` and `η/K²`. (The noise and the time step are not in
this statement; the lattice run of DESIGN 11.302, control H-C2, shows the full step bit for bit for `a = 2`.) -/
theorem hebbian_budget_no_scale (g : BondGraph n m) (φ : Fin n → ℝ) (k : Fin m → ℝ) (a : ℝ) (ha : a ≠ 0) :
    (∀ i, phaseGrad g φ (fun e => a * k e) i = a * phaseGrad g φ k i) ∧
      ∀ e, sqDrift (fun e => Real.cos (bondDiff g φ e)) (fun e => a * k e) e
        = sqDrift (fun e => Real.cos (bondDiff g φ e)) k e :=
  ⟨fun i => phaseGrad_smul g φ k a i, fun e => sqDrift_smul _ k a ha e⟩

/-- **THE COMMON TANGENT, IN ONE LINE.** `f` is a quantity per bond as a function of the bond's budget `x` (for the
Hebbian budget lattice `x = K²` and `f = T·log Z` per bond of a uniform lattice, with `f 0 = 0`). A lattice in which a
share `θ` of the bonds carries the budget `x_m` each and the rest carry none has the same total budget as a uniform
lattice at `x = θ·x_m`, and its total is `θ·f(x_m)` (the boundary between the two parts is not counted). If `f/x` is
at least as large at `x_m` as at `x`, the divided lattice is at least as high: `f(x) ≤ θ·f(x_m)`. So a uniform lattice
is the highest of these only where `f(x)/x` has its maximum at or below its own `x`. -/
theorem two_phase_ge_uniform (f : ℝ → ℝ) (x xm θ : ℝ) (hx : 0 < x) (hxm : 0 < xm) (hθ : θ * xm = x)
    (h : f x / x ≤ f xm / xm) : f x ≤ θ * f xm := by
  have h1 : f x * xm ≤ f xm * x := (div_le_div_iff₀ hx hxm).mp h
  have hθ' : θ = x / xm := by
    field_simp
    exact hθ
  rw [hθ', div_mul_eq_mul_div, le_div_iff₀ hxm]
  linarith

/-! ### H. Which pattern is the most dangerous: none answers more strongly than the uniform change -/

/-- **NO PATTERN ANSWERS MORE STRONGLY THAN THE UNIFORM CHANGE** (the row-sum bound). `M e f` is the response of bond
`e`'s alignment to bond `f`'s coupling. If no entry is negative and every row has the same sum `ρ` (the response of
one bond's alignment to a change of all couplings together), then a pattern `v ≠ 0` that the alignments answer with
one factor `χ` (`M v = χ v`) has `|χ| ≤ ρ`. -/
theorem eigen_abs_le_rowSum (M : ι → ι → ℝ) (ρ χ : ℝ) (v : ι → ℝ)
    (hM : ∀ e f, 0 ≤ M e f) (hrow : ∀ e, ∑ f, M e f = ρ)
    (hv : ∀ e, ∑ f, M e f * v f = χ * v e) (hne : ∃ e, v e ≠ 0) : |χ| ≤ ρ := by
  classical
  obtain ⟨e0, he0⟩ := hne
  haveI : Nonempty ι := ⟨e0⟩
  obtain ⟨e, -, he⟩ := Finset.exists_max_image Finset.univ (fun e => |v e|) Finset.univ_nonempty
  have hpos : 0 < |v e| := lt_of_lt_of_le (abs_pos.mpr he0) (he e0 (Finset.mem_univ e0))
  have h1 : |χ| * |v e| = |∑ f, M e f * v f| := by rw [hv e, abs_mul]
  have h2 : |∑ f, M e f * v f| ≤ ∑ f, M e f * |v f| := by
    refine (Finset.abs_sum_le_sum_abs _ _).trans (le_of_eq ?_)
    exact Finset.sum_congr rfl fun f _ => by rw [abs_mul, abs_of_nonneg (hM e f)]
  have h3 : ∑ f, M e f * |v f| ≤ ∑ f, M e f * |v e| :=
    Finset.sum_le_sum fun f _ => mul_le_mul_of_nonneg_left (he f (Finset.mem_univ f)) (hM e f)
  have h4 : ∑ f, M e f * |v e| = ρ * |v e| := by rw [← Finset.sum_mul, hrow e]
  have h5 : |χ| * |v e| ≤ ρ * |v e| := by
    rw [h1]
    exact (h2.trans h3).trans (le_of_eq h4)
  exact le_of_mul_le_mul_right h5 hpos

/-- **UNDER THE HEBBIAN SQUARE BUDGET EVERY PATTERN SHRINKS WHILE THE UNIFORM ELASTICITY IS BELOW ONE**, given a
response with no negative entry. With `ρ` the response of a bond's alignment to a change of all couplings together
(so `k·ρ/ū` is `g = d ln ū / d ln k` of the fixed lattice): if `g < 1`, every pattern the alignments answer with one
factor has a negative first-order rate `χ − ū/k`. The long wavelength, whose `χ` comes nearest `ρ`, is the most
dangerous, and no pattern is more dangerous than it. That the response of a ferromagnetic lattice of plane rotators
has no negative entry is Ginibre's inequality (1970); it is a HYPOTHESIS here, not proved, and it is a statement about
phases in exact equilibrium. -/
theorem hebb_every_pattern_shrinks (M : ι → ι → ℝ) (ρ χ k ū : ℝ) (v : ι → ℝ)
    (hM : ∀ e f, 0 ≤ M e f) (hrow : ∀ e, ∑ f, M e f = ρ)
    (hv : ∀ e, ∑ f, M e f * v f = χ * v e) (hne : ∃ e, v e ≠ 0)
    (hk : 0 < k) (hū : 0 < ū) (hg : k * ρ / ū < 1) : χ - ū / k < 0 := by
  have hχ : χ ≤ ρ := (le_abs_self χ).trans (eigen_abs_le_rowSum M ρ χ v hM hrow hv hne)
  have h : k * χ / ū < 1 :=
    lt_of_le_of_lt (div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left hχ hk.le) hū.le) hg
  exact (hebb_pattern_neg_iff k ū χ hk hū).mpr h

/-- **THE SAME FOR THE CLR'S BESSEL GAIN**: every pattern shrinks while the uniform elasticity is below the cost
slope's, `k·ρ/ū < 1 − k·R₀′(k)/R₀(k)` (same hypothesis on the response). -/
theorem clr_every_pattern_shrinks (M : ι → ι → ℝ) (ρ χ k ū : ℝ) (v : ι → ℝ)
    (hM : ∀ e f, 0 ≤ M e f) (hrow : ∀ e, ∑ f, M e f = ρ)
    (hv : ∀ e, ∑ f, M e f * v f = χ * v e) (hne : ∃ e, v e ≠ 0)
    (hk : 0 < k) (hū : 0 < ū)
    (hg : k * ρ / ū < 1 - k * (1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k) / Bessel.R0 k) :
    patternRate k ū χ < 0 := by
  have hχ : χ ≤ ρ := (le_abs_self χ).trans (eigen_abs_le_rowSum M ρ χ v hM hrow hv hne)
  have h : k * χ / ū < 1 - k * (1 - Bessel.R0 k ^ 2 - Bessel.R0 k / k) / Bessel.R0 k :=
    lt_of_le_of_lt (div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left hχ hk.le) hū.le) hg
  exact (patternRate_neg_iff k ū χ hk hū).mpr h

/-! ### I. A bond to a site with no other bond dies while the price is at least `1 / (4T)` (this does not make a
sea of weak bonds absorbing: DESIGN 11.306) -/

/-- **A DANGLING BOND SHRINKS, AT ANY SIZE, WHILE THE PRICE IS AT LEAST `1 / (4T)`.** A bond of coupling `k > 0` to a
site that has no other bond has thermal gain `R₀(k / T)`: the free site's phase integrates out. (That reading of the
gain is the model; it is not proved here.) Under the Hebbian square budget the bond's drift is `R₀(k / T) − 2λk`,
and that is negative whenever `λ ≥ 1 / (4T)`, because `R₀(x) < x / 2`. -/
theorem dangling_bond_shrinks {k T lam : ℝ} (hk : 0 < k) (hT : 0 < T) (hlam : 1 / (4 * T) ≤ lam) :
    Bessel.R0 (k / T) - 2 * lam * k < 0 := by
  have h := SettledLattice.R0_lt_half (div_pos hk hT)
  have e : k / T / 2 = 2 * (1 / (4 * T)) * k := by field_simp; ring
  have h2 : 2 * (1 / (4 * T)) * k ≤ 2 * lam * k := mul_le_mul_of_nonneg_right (by linarith) hk.le
  linarith

/-- The same as a statement about the square-budget drift: a bond whose gain is `R₀(K_e / T)` has negative drift
while the price read off the whole lattice is at least `1 / (4T)`. -/
theorem sqDrift_dangling_neg (g K : ι → ℝ) {T : ℝ} (hT : 0 < T) (e : ι) (hK : 0 < K e)
    (hg : g e = Bessel.R0 (K e / T)) (hlam : 1 / (4 * T) ≤ sqPrice g K) : sqDrift g K e < 0 := by
  unfold sqDrift
  rw [hg]
  exact dangling_bond_shrinks hK hT hlam

/-- A uniform body of coupling `kb` and mean gain `ū` sets the price `ū / (2 kb)` (`sqPrice_uniform`). It is at least
`1 / (4T)` exactly when `kb / T ≤ 2ū`. -/
theorem body_price_ge_iff {kb ū T : ℝ} (hkb : 0 < kb) (hT : 0 < T) : 1 / (4 * T) ≤ ū / (2 * kb) ↔ kb / T ≤ 2 * ū := by
  rw [div_le_div_iff₀ (by positivity) (by positivity), div_le_iff₀ hT]
  constructor <;> intro h <;> nlinarith

/-- **A DANGLING BOND SHRINKS BESIDE A BODY WITH `kb / T ≤ 2ū`.** At the price a uniform body sets, every dangling bond
shrinks, whatever its size: a site that hangs by ONE bond loses it. This is not a statement about a sea of weak
bonds beside the body: its sites touch each other and are aligned through the body (DESIGN 11.306, where such a sea
shrank while this hypothesis held). Near its Kosterlitz-Thouless edge a body has
`kb / T` near 1.1 and `ū` near 0.7, so the condition holds there; it fails for a cold body (`kb / T > 2`). -/
theorem dangling_bond_shrinks_beside_body {k kb ū T : ℝ} (hk : 0 < k) (hkb : 0 < kb) (hT : 0 < T) (h : kb / T ≤ 2 * ū) :
    Bessel.R0 (k / T) - 2 * (ū / (2 * kb)) * k < 0 :=
  dangling_bond_shrinks hk hT ((body_price_ge_iff hkb hT).mpr h)

/-! ### J. What the held total leaves: a gathered lattice has one free number (DESIGN 11.306) -/

/-- **THE BODY'S COUPLING UNDER A HELD TOTAL.** The bonds hold `Σ K² = N·K²`. If a share `w < 1` of them stands at
zero and the rest at one coupling `k`, then `(1 − w)·k² = K²`, and so `k = K / √(1 − w)`. -/
theorem gathered_coupling {K k w : ℝ} (hK : 0 ≤ K) (hk : 0 ≤ k) (hw : w < 1) (h : (1 - w) * k ^ 2 = K ^ 2) :
    k = K / Real.sqrt (1 - w) := by
  have h1 : 0 < 1 - w := by linarith
  have hs : 0 < Real.sqrt (1 - w) := Real.sqrt_pos.mpr h1
  rw [eq_div_iff hs.ne']
  have e : (k * Real.sqrt (1 - w)) ^ 2 = K ^ 2 := by
    rw [mul_pow, Real.sq_sqrt h1.le]
    linarith
  calc k * Real.sqrt (1 - w) = Real.sqrt ((k * Real.sqrt (1 - w)) ^ 2) :=
        (Real.sqrt_sq (mul_nonneg hk hs.le)).symm
    _ = Real.sqrt (K ^ 2) := by rw [e]
    _ = K := Real.sqrt_sq hK

/-- **THE FINITE FORM.** Couplings over finitely many bonds whose squares sum to `N·K₀²` (`N` the number of bonds),
each bond either at `k` (the set `S`) or at zero: the number of bonds at `k`, times `k²`, is `N·K₀²`. With
`w = 1 − |S| / N` this is the hypothesis `(1 − w)·k² = K₀²` of `gathered_coupling`. -/
theorem gathered_card (K : ι → ℝ) (k K₀ : ℝ) (S : Finset ι) (hS : ∀ e ∈ S, K e = k) (hSc : ∀ e, e ∉ S → K e = 0)
    (h : ∑ e, K e ^ 2 = Fintype.card ι * K₀ ^ 2) : (S.card : ℝ) * k ^ 2 = Fintype.card ι * K₀ ^ 2 := by
  have e1 : ∑ e ∈ S, K e ^ 2 = ∑ e, K e ^ 2 :=
    Finset.sum_subset (Finset.subset_univ S) (fun e _ he => by rw [hSc e he]; norm_num)
  have e2 : ∑ e ∈ S, K e ^ 2 = S.card * k ^ 2 := by
    rw [Finset.sum_congr rfl (fun e he => by rw [hS e he]), Finset.sum_const, nsmul_eq_mul]
  rw [← e2, e1, h]

/-- **THE BODY'S TEMPERATURE AS A FRACTION OF ITS OWN EDGE.** The edge of a lattice of uniform coupling `c` is at
`T = a·c` for one number `a > 0` (only `c / T` matters). A lattice at the fraction `T / (a·K)` of its edge that
holds a share `w` of its bonds at zero has a body at that fraction times `√(1 − w)` of the body's own edge, IF the
body's edge is `a·k` too (a body without holes; a perforated body's edge is not known to be). The relation holds
for any pattern with two values of coupling, frozen or not: it is not evidence of what kind of state a lattice is in. -/
theorem body_fraction {K k w T a : ℝ} (hK : 0 < K) (hk : 0 < k) (ha : 0 < a) (hw : w < 1)
    (h : (1 - w) * k ^ 2 = K ^ 2) : T / (a * k) = T / (a * K) * Real.sqrt (1 - w) := by
  have h1 : 0 < 1 - w := by linarith
  have hs : 0 < Real.sqrt (1 - w) := Real.sqrt_pos.mpr h1
  rw [gathered_coupling hK.le hk.le hw h]
  field_simp

/-- **GATHERING COOLS THE BODY.** With a share `0 < w < 1` of the bonds at zero, the body stands strictly inside the
fraction of the edge the whole lattice stood at. -/
theorem gathering_cools {K k w T a : ℝ} (hK : 0 < K) (hk : 0 < k) (ha : 0 < a) (hT : 0 < T) (hw0 : 0 < w)
    (hw : w < 1) (h : (1 - w) * k ^ 2 = K ^ 2) : T / (a * k) < T / (a * K) := by
  rw [body_fraction hK hk ha hw h]
  have one_sq : (1 : ℝ) ^ 2 = 1 := one_pow 2
  have h1 : Real.sqrt (1 - w) < 1 := by
    rw [Real.sqrt_lt' one_pos, one_sq]
    linarith
  have hpos : 0 < T / (a * K) := by positivity
  nlinarith

/-- **THE WEAK SHARE A BODY NEEDS.** A body that stands at the fraction `b` of its own edge, in a lattice at the
fraction `f` of its edge, holds the share `1 − (b / f)²` of the bonds at zero. -/
theorem weak_share_of_fractions {f b w : ℝ} (hf : 0 < f) (hw : w < 1) (h : b = f * Real.sqrt (1 - w)) :
    w = 1 - (b / f) ^ 2 := by
  have h1 : 0 ≤ 1 - w := by linarith
  have e : b / f = Real.sqrt (1 - w) := by
    rw [h]
    field_simp
  rw [e, Real.sq_sqrt h1]
  ring

/-- That share is positive exactly when `b < f`: a lattice colder than the body's own setting has no room for a
bond at zero. (A lattice warmer than it need not be gathered at all: most whole runs of DESIGN 11.306 are.) -/
theorem weak_share_pos_iff {f b : ℝ} (hf : 0 < f) (hb : 0 < b) : 0 < 1 - (b / f) ^ 2 ↔ b < f := by
  have hq : 0 < b / f := div_pos hb hf
  constructor
  · intro h
    have h1 : b / f < 1 := by nlinarith
    rwa [div_lt_one hf] at h1
  · intro h
    have h1 : b / f < 1 := (div_lt_one hf).mpr h
    nlinarith

/-! ### K. Where a divided lattice begins to pay, and where the whole one stops being stable (DESIGN 11.308) -/

/-- **THE YIELD OF THE BUDGET AND WHERE IT TURNS.** `A` is `T·log Z` per bond of the uniform lattice as a function of
`x = K/T`, and `u` its derivative there (the alignment per bond). The yield per unit of budget, `A(x) / x²`, has the
derivative `(x·u − 2·A(x)) / x³`. -/
theorem yield_hasDerivAt (A : ℝ → ℝ) (u x : ℝ) (hx : x ≠ 0) (hA : HasDerivAt A u x) :
    HasDerivAt (fun y => A y / y ^ 2) ((x * u - 2 * A x) / x ^ 3) x := by
  have h2 : HasDerivAt (fun y : ℝ => y ^ 2) (2 * x) x := by simpa using hasDerivAt_pow 2 x
  have h := hA.div h2 (pow_ne_zero 2 hx)
  convert h using 1
  field_simp

/-- For `x > 0` the yield rises exactly where `2·A(x) < x·u`. -/
theorem yield_deriv_pos_iff {A u x : ℝ} (hx : 0 < x) : 0 < (x * u - 2 * A) / x ^ 3 ↔ 2 * A < x * u := by
  rw [div_pos_iff_of_pos_right (pow_pos hx 3), sub_pos]

/-- **THE PRICE AND WHERE IT TURNS.** The price the whole lattice reads is the alignment over twice the coupling. With
`u'` the derivative of the alignment, `u(x) / x` has the derivative `(x·u' − u(x)) / x²`. -/
theorem price_hasDerivAt (u : ℝ → ℝ) (u' x : ℝ) (hx : x ≠ 0) (hu : HasDerivAt u u' x) :
    HasDerivAt (fun y => u y / y) ((x * u' - u x) / x ^ 2) x := by
  have h := hu.div (hasDerivAt_id x) hx
  convert h using 1
  simp only [id_eq]
  field_simp

/-- **A BAND IN A BOX.** A banded lattice of side `L` gains `δ` per bond over `2L²` bonds and pays `c` per unit length
on two boundaries of length `L`. It is the higher state exactly when the side exceeds `c / δ`. -/
theorem band_pays_iff {L δ c : ℝ} (hL : 0 < L) (hδ : 0 < δ) : 0 < 2 * L ^ 2 * δ - 2 * L * c ↔ c / δ < L := by
  rw [div_lt_iff₀ hδ]
  constructor
  · intro h
    nlinarith
  · intro h
    nlinarith

/-! ### L. A weak bond helped by its neighbours, and the price as a band narrows (DESIGN 11.312; in twelve stored
runs of DESIGN 11.304 a band stopped narrowing where the price times `4T` was 1.14 to 1.17, at six temperatures) -/

/-- **A HELPED WEAK BOND AND THE PRICE.** Model: a weak bond of coupling `k > 0` whose mean alignment answers in
proportion to it, `c·k / (2T)`. A dangling bond has `c = 1` to first order (`R₀(x) ≈ x / 2`;
`dangling_bond_shrinks` is the exact statement for it); a bond whose ends are also joined through other bonds has
`c > 1`. That the answer is linear, and the value of `c`, are the model; they are not proved here. Under the
Hebbian square budget the bond's drift is `c·k/(2T) − 2λk`, and it is negative exactly when the price `λ` is above
`c / (4T)`. -/
theorem helped_bond_shrinks_iff {k T lam c : ℝ} (hk : 0 < k) (hT : 0 < T) :
    c * k / (2 * T) - 2 * lam * k < 0 ↔ c / (4 * T) < lam := by
  rw [sub_neg, div_lt_iff₀ (by positivity), div_lt_iff₀ (by positivity)]
  constructor
  · intro h
    by_contra hc
    have hc' : lam * (4 * T) ≤ c := not_lt.mp hc
    nlinarith [mul_le_mul_of_nonneg_right hc' hk.le]
  · intro h
    nlinarith [mul_lt_mul_of_pos_right h hk]

/-- A uniform body of coupling `kb` and mean alignment `ū` sets the price `ū / (2 kb)` (`sqPrice_uniform`). It is
above `c / (4T)` exactly when `c·(kb / T) < 2ū`: in the body's own variable `x = kb / T`, when `c < 2u(x)/x`. -/
theorem body_price_gt_iff {kb ū T c : ℝ} (hkb : 0 < kb) (hT : 0 < T) :
    c / (4 * T) < ū / (2 * kb) ↔ c * (kb / T) < 2 * ū := by
  rw [div_lt_div_iff₀ (by positivity) (by positivity), mul_div_assoc', div_lt_iff₀ hT]
  constructor <;> intro h <;> nlinarith

/-- **A NARROWER BAND, A WARMER BODY.** Under a held total a body beside a share `w` of bonds at zero stands at
`x / √(1 − w)` (`gathered_coupling`, with `x = K / T` the whole lattice's value). A smaller share gives a smaller
value. -/
theorem body_point_lt {x w₁ w₂ : ℝ} (hx : 0 < x) (h12 : w₁ < w₂) (h2 : w₂ < 1) :
    x / Real.sqrt (1 - w₁) < x / Real.sqrt (1 - w₂) := by
  have hs1 : 0 < Real.sqrt (1 - w₁) := Real.sqrt_pos.mpr (by linarith)
  have hs2 : 0 < Real.sqrt (1 - w₂) := Real.sqrt_pos.mpr (by linarith)
  have hlt : Real.sqrt (1 - w₂) < Real.sqrt (1 - w₁) := Real.sqrt_lt_sqrt (by linarith) (by linarith)
  exact (div_lt_div_iff₀ hs1 hs2).mpr (mul_lt_mul_of_pos_left hlt hx)

/-- **WHERE THE ALIGNMENT PER UNIT COUPLING FALLS.** On an interval of positive `x` on which `x·u′(x) < u(x)`
(beyond the whole lattice's own onset, where `u(x)/x` is largest: `price_hasDerivAt`), `u(x)/x` falls strictly. -/
theorem price_strictAntiOn {u u' : ℝ → ℝ} {a b : ℝ} (ha : 0 < a)
    (hu : ∀ x ∈ Set.Icc a b, HasDerivAt u (u' x) x) (h : ∀ x ∈ Set.Ioo a b, x * u' x < u x) :
    StrictAntiOn (fun y => u y / y) (Set.Icc a b) := by
  have hd : ∀ x ∈ Set.Icc a b, HasDerivAt (fun y => u y / y) ((x * u' x - u x) / x ^ 2) x := fun x hx =>
    price_hasDerivAt u (u' x) x (lt_of_lt_of_le ha hx.1).ne' (hu x hx)
  refine strictAntiOn_of_deriv_neg (convex_Icc a b) (fun x hx => (hd x hx).continuousAt.continuousWithinAt) ?_
  intro x hx
  rw [interior_Icc] at hx
  have hx0 : 0 < x := lt_trans ha hx.1
  rw [(hd x (Set.Ioo_subset_Icc_self hx)).deriv]
  exact div_neg_of_neg_of_pos (by linarith [h x hx]) (by positivity)

/-- **NARROWING A BAND RAISES THE PRICE.** Where `u(x)/x` falls with `x`, the narrower of two bands has the body
with the larger `u/x`: the price `u(x_b) / (2 x_b T)` is higher. So a band that narrows because the price is below
a threshold raises the price as it goes. -/
theorem narrowing_raises_price {u : ℝ → ℝ} {s : Set ℝ} (hanti : StrictAntiOn (fun y => u y / y) s) {x w₁ w₂ : ℝ}
    (hx : 0 < x) (h12 : w₁ < w₂) (h2 : w₂ < 1) (m₁ : x / Real.sqrt (1 - w₁) ∈ s) (m₂ : x / Real.sqrt (1 - w₂) ∈ s) :
    u (x / Real.sqrt (1 - w₂)) / (x / Real.sqrt (1 - w₂)) < u (x / Real.sqrt (1 - w₁)) / (x / Real.sqrt (1 - w₁)) :=
  hanti m₁ m₂ (body_point_lt hx h12 h2)

/-- **AT MOST ONE SHARE AT WHICH THE PRICE MEETS A GIVEN THRESHOLD.** With `u(x)/x` falling, two shares whose bodies
have the same `u/x` are the same share. -/
theorem stop_share_unique {u : ℝ → ℝ} {s : Set ℝ} (hanti : StrictAntiOn (fun y => u y / y) s) {x w₁ w₂ c : ℝ}
    (hx : 0 < x) (h1 : w₁ < 1) (h2 : w₂ < 1) (m₁ : x / Real.sqrt (1 - w₁) ∈ s) (m₂ : x / Real.sqrt (1 - w₂) ∈ s)
    (e₁ : u (x / Real.sqrt (1 - w₁)) / (x / Real.sqrt (1 - w₁)) = c)
    (e₂ : u (x / Real.sqrt (1 - w₂)) / (x / Real.sqrt (1 - w₂)) = c) : w₁ = w₂ := by
  rcases lt_trichotomy w₁ w₂ with h | h | h
  · have := narrowing_raises_price hanti hx h h2 m₁ m₂
    rw [e₁, e₂] at this
    exact absurd this (lt_irrefl c)
  · exact h
  · have := narrowing_raises_price hanti hx h h1 m₂ m₁
    rw [e₁, e₂] at this
    exact absurd this (lt_irrefl c)

/-! ### M. If a band widens above one price and narrows below another (DESIGN 11.313 and its addendum: bands planted
narrow widened until the price times `4T` stood at one level, 1.19, at three sides; narrowing showed no one level in
2,400 learning times, so the lower level below is a hypothesis those runs do not support) -/

/-- **A ROW WITH NO REST BUT ZERO.** Model: the bonds of one row move together at coupling `k`, their mean alignment
is `u k`, and under the Hebbian square budget their drift is `u k − 2λk`. That a row moves as one coordinate is the
model. If the alignment per unit coupling is at most `M` at `k` and twice the price is above `M`, the drift there is
negative. With that bound at every positive coupling the row falls all the way. -/
theorem row_falls_above {u : ℝ → ℝ} {M lam k : ℝ} (hk : 0 < k) (hM : u k / k ≤ M) (hlam : M < 2 * lam) :
    u k - 2 * lam * k < 0 := by
  have h1 : u k ≤ M * k := (div_le_iff₀ hk).mp hM
  nlinarith

/-- A row whose alignment per unit coupling at `k` is above twice the price grows there. -/
theorem row_held_below {u : ℝ → ℝ} {lam k : ℝ} (hk : 0 < k) (h : 2 * lam < u k / k) : 0 < u k - 2 * lam * k := by
  have h1 : 2 * lam * k < u k := (lt_div_iff₀ hk).mp h
  linarith

/-- **A STRONG REST BESIDE THE WEAK ONE.** If the drift `u k − 2λk` is positive at `k₁` and negative at `k₂ ≥ k₁`, with
`u` continuous between, it vanishes strictly between them. Together with `helped_bond_shrinks_iff` (the weak state
holds while the price is above `c / (4T)`): for a price between the weak answer's slope and the largest alignment per
unit coupling, the row has a weak rest and a strong one. -/
theorem strong_rest_exists {u : ℝ → ℝ} {lam k₁ k₂ : ℝ} (h12 : k₁ ≤ k₂) (hu : ContinuousOn u (Set.Icc k₁ k₂))
    (h1 : 0 < u k₁ - 2 * lam * k₁) (h2 : u k₂ - 2 * lam * k₂ < 0) : ∃ k ∈ Set.Ioo k₁ k₂, u k - 2 * lam * k = 0 := by
  have hc : ContinuousOn (fun k => u k - 2 * lam * k) (Set.Icc k₁ k₂) := hu.sub (by fun_prop)
  obtain ⟨k, hk, hk0⟩ := intermediate_value_Ioo' h12 hc ⟨h2, h1⟩
  exact ⟨k, hk, hk0⟩

/-- **THE PRICE AS A FUNCTION OF THE WEAK SHARE FALLS.** `narrowing_raises_price`, said of the function: where
`u(x)/x` falls, the body's alignment per unit coupling falls strictly with the weak share `w`. -/
theorem share_price_strictAntiOn {u : ℝ → ℝ} {s : Set ℝ} (hanti : StrictAntiOn (fun y => u y / y) s) {x : ℝ}
    (hx : 0 < x) :
    StrictAntiOn (fun w => u (x / Real.sqrt (1 - w)) / (x / Real.sqrt (1 - w)))
      {w | w < 1 ∧ x / Real.sqrt (1 - w) ∈ s} := by
  intro w₁ h₁ w₂ h₂ h12
  exact narrowing_raises_price hanti hx h12 h₂.1 h₁.2 h₂.2

/-- On a set where `p` falls strictly, `p v < p w` exactly when `w < v`, and the same with `≤`. -/
theorem strictAnti_lt_iff {p : ℝ → ℝ} {s : Set ℝ} (hp : StrictAntiOn p s) {v w : ℝ} (hv : v ∈ s) (hw : w ∈ s) :
    p v < p w ↔ w < v := by
  constructor
  · intro h
    by_contra hn
    exact absurd h (not_lt.mpr (hp.antitoneOn hv hw (not_lt.mp hn)))
  · intro h
    exact hp hw hv h

theorem strictAnti_le_iff {p : ℝ → ℝ} {s : Set ℝ} (hp : StrictAntiOn p s) {v w : ℝ} (hv : v ∈ s) (hw : w ∈ s) :
    p v ≤ p w ↔ w ≤ v :=
  ⟨fun h => not_lt.mp fun h' => absurd ((strictAnti_lt_iff hp hw hv).mpr h') (not_lt.mpr h), fun h => hp.antitoneOn hw hv h⟩

/-- **TWO THRESHOLDS, TWO SHARES.** Let `p` fall strictly with the weak share on `s`. If the price equals a lower
threshold `a` at the share `wa` and a higher one `b` at the share `wb`, then `wb < wa`: the share at the higher price
is the smaller. -/
theorem threshold_shares_lt {p : ℝ → ℝ} {s : Set ℝ} (hp : StrictAntiOn p s) {a b wa wb : ℝ}
    (hwa : wa ∈ s) (hwb : wb ∈ s) (ea : p wa = a) (eb : p wb = b) (hab : a < b) : wb < wa := by
  subst ea eb
  exact (strictAnti_lt_iff hp hwa hwb).mp hab

/-- **IF THERE ARE TWO LEVELS.** Hypothesis: a band widens while the price is above `b` and narrows while it is below
`a`. Neither level is derived. In DESIGN 11.313 widening did end at one level on three sides, with the share taken
as the budget's `1 − (K₀ / k_b)²`; one lower level was not found. With `p` falling strictly in the share, the price
lies between the two levels exactly at the shares between `wb` and `wa`; it is above `b` exactly below `wb`
(`above_threshold_iff`), and below `a` exactly above `wa` (`below_threshold_iff`). -/
theorem between_thresholds_iff {p : ℝ → ℝ} {s : Set ℝ} (hp : StrictAntiOn p s) {a b wa wb w : ℝ}
    (hwa : wa ∈ s) (hwb : wb ∈ s) (hw : w ∈ s) (ea : p wa = a) (eb : p wb = b) :
    (a ≤ p w ∧ p w ≤ b) ↔ (wb ≤ w ∧ w ≤ wa) := by
  subst ea eb
  rw [strictAnti_le_iff hp hwa hw, strictAnti_le_iff hp hw hwb]
  exact and_comm

theorem above_threshold_iff {p : ℝ → ℝ} {s : Set ℝ} (hp : StrictAntiOn p s) {b wb w : ℝ}
    (hwb : wb ∈ s) (hw : w ∈ s) (eb : p wb = b) : b < p w ↔ w < wb := by
  subst eb
  exact strictAnti_lt_iff hp hwb hw

theorem below_threshold_iff {p : ℝ → ℝ} {s : Set ℝ} (hp : StrictAntiOn p s) {a wa w : ℝ}
    (hwa : wa ∈ s) (hw : w ∈ s) (ea : p wa = a) : p w < a ↔ wa < w := by
  subst ea
  exact strictAnti_lt_iff hp hw hwa

/-- **ONE WIDTH EXACTLY WHEN THE TWO THRESHOLDS ARE ONE.** The two shares coincide exactly when the two levels do. -/
theorem threshold_shares_eq_iff {p : ℝ → ℝ} {s : Set ℝ} (hp : StrictAntiOn p s) {a b wa wb : ℝ}
    (hwa : wa ∈ s) (hwb : wb ∈ s) (ea : p wa = a) (eb : p wb = b) : wa = wb ↔ a = b := by
  subst ea eb
  exact ⟨fun h => by rw [h], fun h => StrictAntiOn.injOn hp hwa hwb h⟩

def node_sq_rest_iff_plain_rest : NodeMeta :=
  { decl := ``sq_rest_iff_plain_rest, rung := 0, kind := .proven, root := .rooted,
    title := "SQUARE-BUDGET CLR (price λ = Σ R₀cK / 2ΣK², holds ΣK²): rests exactly where every bond rests under the plain bulk CLR with ONE common r = 1/λ (the budget picks which plain rest state; r is not given a value)",
    paper := "this file (BudgetRule.lean); DESIGN 11.295" }

def node_sqDrift_eq_clrDrift : NodeMeta :=
  { decl := ``sqDrift_eq_clrDrift, rung := 0, kind := .proven, root := .rooted,
    title := "ROOTING LEMMA: with the CLR's gain c·R₀(K), a bond's drift under the square budget is the spine's clrDrift at unit rate with r = 1/λ, λ the price read off the current couplings and alignments",
    paper := "this file (BudgetRule.lean); CLR.lean clrDrift; DESIGN 11.295" }

def node_sq_budget_conserved : NodeMeta :=
  { decl := ``sq_budget_conserved, rung := 0, kind := .proven, root := .mathematics,
    title := "Square-budget CLR: ΣK² has derivative zero along the flow (the price is forced: sqPrice_unique); at uniform coupling λ = R₀(k)ū/(2k) and a bond drifts by R₀(k)(c − ū)",
    paper := "this file (BudgetRule.lean); DESIGN 11.295" }

def node_sq_budget_ascent : NodeMeta :=
  { decl := ``sq_budget_ascent, rung := 0, kind := .proven, root := .unrooted,
    title := "Square-budget CLR at FROZEN alignments climbs Σ c·log I₀(K) at rate η Σ drift² (not a Lyapunov function of the joint flow: with moving phases the energy can rise under this rule — numerical, not Lean)",
    paper := "this file (BudgetRule.lean); DESIGN 11.295" }

def node_joint_dissipation_conserved : NodeMeta :=
  { decl := ``joint_dissipation_conserved, rung := 0, kind := .proven, root := .rooted,
    title := "Joint dissipation under a conserved total cost: one price μ holding ΣW(k) ⇒ dH/dt = −‖∂H/∂φ‖² − Σ m(μW′ − c)² for the Kuramoto energy itself (living alignment, general mobility)",
    paper := "this file (BudgetRule.lean); rides JointCoherenceAscent.joint_dissipation" }

def node_cost_budget_joint_descent : NodeMeta :=
  { decl := ``cost_budget_joint_descent, rung := 0, kind := .proven, root := .rooted,
    title := "COST-BUDGET CLR: k̇ = η[R₀(k)c − 2μk] with μ = Σkc / 2Σ(k²/R₀) conserves Σ clrCost 1 (k) and lowers H = −Σ k cos Δφ jointly with the phases (deterministic; positive couplings; the budget stays a free number)",
    paper := "this file (BudgetRule.lean); DESIGN 11.295" }

def node_write_then_rescale_hasDerivAt : NodeMeta :=
  { decl := ``write_then_rescale_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "WRITE-THEN-RESCALE = SQUARE BUDGET: a row of fixed length L that takes a write ε·g and is rescaled moves, to first order in ε, by g − 2λK with λ = Σ gK / 2ΣK² (the organism's key rule, real entries; holds ΣK² exactly at every ε: write_then_rescale_sq)",
    paper := "this file (BudgetRule.lean); organism keys.py (the Hebbian trace) + dynamics.py; DESIGN 11.295" }

def node_hebbian_sq_budget_joint_descent : NodeMeta :=
  { decl := ``hebbian_sq_budget_joint_descent, rung := 0, kind := .proven, root := .rooted,
    title := "MATCHED PAIRS: a plain Hebbian gain (constant mobility) under the square budget ΣK² lowers the Kuramoto energy jointly with the phases; the CLR's Bessel mobility needs the cost budget ΣW instead (the total a price must hold is fixed by the gain's mobility)",
    paper := "this file (BudgetRule.lean); rides joint_dissipation_conserved; DESIGN 11.295, 11.296" }

def node_thermal_cost_budget_ascent : NodeMeta :=
  { decl := ``thermal_cost_budget_ascent, rung := 0, kind := .proven, root := .unrooted,
    title := "COST-BUDGET CLR WITH NOISE (ensemble form, finite phase alphabet, detailed balance): Σ clrCost 1 (k) conserved and ⟨A⟩ + T·S non-decreasing, rate T·σ + Σ ηR₀(μW′ − ⟨c⟩)²; rest states are stationary points of T·log Z on the fixed-cost surface (reading; maximum not proved)",
    paper := "this file (BudgetRule.lean); rides ThermalJointCoherenceAscent.thermal_joint_dissipation; DESIGN 11.296" }

def node_sq_budget_pattern_rate : NodeMeta :=
  { decl := ``sq_budget_pattern_rate, rung := 0, kind := .proven, root := .unrooted,
    title := "A PATTERN UNDER THE SQUARE BUDGET: about a uniform lattice (coupling k, alignment ū), a zero-sum pattern v that the alignments answer with one factor χ moves every bond's drift, to first order, by R₀(k)(χ − ū(1/k − R₀′/R₀))·v_e; the price does not move to first order",
    paper := "this file (BudgetRule.lean); DESIGN 11.299, 11.300" }

def node_cost_budget_pattern_rate : NodeMeta :=
  { decl := ``cost_budget_pattern_rate, rung := 0, kind := .proven, root := .unrooted,
    title := "A PATTERN UNDER THE COST BUDGET: THE SAME RATE as under the square budget; the two budget rules have the same linear part about a uniform lattice",
    paper := "this file (BudgetRule.lean); DESIGN 11.299, 11.300" }

def node_patternRate_neg_iff : NodeMeta :=
  { decl := ``patternRate_neg_iff, rung := 0, kind := .proven, root := .unrooted,
    title := "THE PATTERN SHRINKS IFF THE ALIGNMENT'S ELASTICITY k·χ/ū IS BELOW THE COST SLOPE'S 1 − k·R₀′/R₀: the plain rule's fold condition, applied to a pattern that keeps the total (first order, slow learning; not a statement about a noisy run)",
    paper := "this file (BudgetRule.lean); SettledLattice.stable_iff_elasticity_lt; DESIGN 11.299, 11.300" }

def node_hebb_budget_pattern_rate : NodeMeta :=
  { decl := ``hebb_budget_pattern_rate, rung := 0, kind := .proven, root := .unrooted,
    title := "A PATTERN UNDER THE HEBBIAN SQUARE BUDGET (gain = the alignment, no Bessel factor): about a uniform lattice a zero-sum pattern v that the alignments answer with one factor χ moves every bond's drift, to first order, by (χ − ū/k)·v_e; the price does not move to first order",
    paper := "this file (BudgetRule.lean); DESIGN 11.302" }

def node_hebb_pattern_neg_iff : NodeMeta :=
  { decl := ``hebb_pattern_neg_iff, rung := 0, kind := .proven, root := .unrooted,
    title := "UNDER THE HEBBIAN GAIN THE PATTERN SHRINKS IFF THE ALIGNMENT'S ELASTICITY k·χ/ū IS BELOW ONE, at every coupling: no budget is singled out (the CLR's bound 1 − k·R₀′/R₀ depends on k); first order, slow learning, not a statement about a noisy run or about metastability",
    paper := "this file (BudgetRule.lean); patternRate_neg_iff; DESIGN 11.302" }

def node_hebbian_budget_no_scale : NodeMeta :=
  { decl := ``hebbian_budget_no_scale, rung := 0, kind := .proven, root := .rooted,
    title := "THE HEBBIAN BUDGET LATTICE HAS NO SCALE: a common factor a on the couplings multiplies the Kuramoto force by a and leaves every bond's Hebbian square-budget drift unchanged, so (K, T, η) and (aK, aT, a²η) are one lattice on a faster clock (deterministic part; the full noisy step is shown bit for bit in DESIGN 11.302, a = 2)",
    paper := "this file (BudgetRule.lean); DESIGN 11.302 control H-C2" }

def node_sqDrift_of_coupling_zero : NodeMeta :=
  { decl := ``sqDrift_of_coupling_zero, rung := 0, kind := .proven, root := .mathematics,
    title := "A COUPLING AT ZERO MOVES AT ITS GAIN under the square budget: with the Hebbian gain a bond at zero between aligned neighbours grows back; with the CLR's gain c·R₀(K) it is at rest (R₀(0) = 0)",
    paper := "this file (BudgetRule.lean); DESIGN 11.302" }

def node_thermal_hebbian_sq_budget_ascent : NodeMeta :=
  { decl := ``thermal_hebbian_sq_budget_ascent, rung := 0, kind := .proven, root := .unrooted,
    title := "HEBBIAN SQUARE-BUDGET RULE WITH NOISE (ensemble form, finite phase alphabet, detailed balance): Σk² conserved and ⟨A⟩ + T·S non-decreasing, rate T·σ + Σ η(2μk − ⟨c⟩)²; slow learning climbs T·log Z on the sphere (reading); which stationary point is highest is not decided here",
    paper := "this file (BudgetRule.lean); rides thermal_dissipation_conserved; DESIGN 11.302, 11.303" }

def node_two_phase_ge_uniform : NodeMeta :=
  { decl := ``two_phase_ge_uniform, rung := 0, kind := .proven, root := .mathematics,
    title := "THE COMMON TANGENT IN ONE LINE: a lattice with a share θ of its bonds at budget x_m each and the rest at zero has the uniform lattice's total budget x = θ·x_m and is at least as high, f(x) ≤ θ·f(x_m), whenever f/x is no smaller at x_m (boundary not counted)",
    paper := "this file (BudgetRule.lean); DESIGN 11.302 item 3" }

def node_eigen_abs_le_rowSum : NodeMeta :=
  { decl := ``eigen_abs_le_rowSum, rung := 0, kind := .proven, root := .mathematics,
    title := "ROW-SUM BOUND: a matrix with no negative entry and every row sum ρ has |χ| ≤ ρ for every eigen-pattern (no pattern in the couplings is answered more strongly than the uniform change)",
    paper := "this file (BudgetRule.lean); DESIGN 11.302 addendum (the step 11.300 left open)" }

def node_hebb_every_pattern_shrinks : NodeMeta :=
  { decl := ``hebb_every_pattern_shrinks, rung := 0, kind := .proven, root := .unrooted,
    title := "HEBBIAN SQUARE BUDGET: every eigen-pattern shrinks to first order while the uniform elasticity k·ρ/ū is below one, GIVEN a response with no negative entry (Ginibre 1970, a hypothesis here; exact-equilibrium phases); the long wavelength is the most dangerous pattern",
    paper := "this file (BudgetRule.lean); hebb_pattern_neg_iff; DESIGN 11.302, 11.303" }

def node_clr_every_pattern_shrinks : NodeMeta :=
  { decl := ``clr_every_pattern_shrinks, rung := 0, kind := .proven, root := .unrooted,
    title := "BESSEL-GAIN BUDGET RULES: every eigen-pattern shrinks to first order while the uniform elasticity is below the cost slope's 1 − k·R₀′/R₀, given a response with no negative entry (the same hypothesis)",
    paper := "this file (BudgetRule.lean); patternRate_neg_iff; DESIGN 11.300, 11.301" }

def node_dangling_bond_shrinks : NodeMeta :=
  { decl := ``dangling_bond_shrinks, rung := 0, kind := .proven, root := .unrooted,
    title := "HEBBIAN SQUARE BUDGET: a bond to a site with no other bond (thermal gain R₀(k/T), the model's reading) shrinks at any size while the price is at least 1/(4T)",
    paper := "this file (BudgetRule.lean); SettledLattice.R0_lt_half; DESIGN 11.303, 11.304 (holes heal, bands stay)" }

def node_dangling_bond_shrinks_beside_body : NodeMeta :=
  { decl := ``dangling_bond_shrinks_beside_body, rung := 0, kind := .proven, root := .unrooted,
    title := "HEBBIAN SQUARE BUDGET: beside a uniform body with kb/T ≤ 2ū every bond to a site with no other bond shrinks (one bond, thermal averages; NOT a statement about a sea of weak bonds, DESIGN 11.306)",
    paper := "this file (BudgetRule.lean); body_price_ge_iff; DESIGN 11.304" }

def node_body_fraction : NodeMeta :=
  { decl := ``body_fraction, rung := 0, kind := .proven, root := .mathematics,
    title := "HELD TOTAL, GATHERED LATTICE: with a share w of the bonds at zero the body stands at the lattice's fraction of its edge times √(1 − w) of its own edge (algebra; one free number)",
    paper := "this file (BudgetRule.lean); gathered_coupling, gathered_card; DESIGN 11.306 (post hoc reading)" }

def node_weak_share_of_fractions : NodeMeta :=
  { decl := ``weak_share_of_fractions, rung := 0, kind := .proven, root := .mathematics,
    title := "HELD TOTAL: a body at the fraction b of its own edge in a lattice at the fraction f holds the share 1 − (b/f)² at zero, positive exactly when b < f (algebra)",
    paper := "this file (BudgetRule.lean); weak_share_pos_iff, gathering_cools; DESIGN 11.306" }

def node_yield_hasDerivAt : NodeMeta :=
  { decl := ``yield_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "THE BUDGET'S YIELD: with A = T log Z per bond of the uniform lattice and u its derivative (the alignment), A(x)/x² has derivative (x·u − 2A)/x³; a divided lattice begins to pay where x·u = 2A (calculus; the reading rides two_phase_ge_uniform)",
    paper := "this file (BudgetRule.lean); yield_deriv_pos_iff, price_hasDerivAt, two_phase_ge_uniform; DESIGN 11.303, 11.308" }

def node_band_pays_iff : NodeMeta :=
  { decl := ``band_pays_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "A BAND IN A BOX: a gain δ per bond over 2L² bonds against a cost c per unit length on two boundaries of length L pays exactly when L > c/δ (algebra)",
    paper := "this file (BudgetRule.lean); DESIGN 11.308" }

def node_helped_bond_shrinks_iff : NodeMeta :=
  { decl := ``helped_bond_shrinks_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "A HELPED WEAK BOND: a bond whose alignment answers with c·k/(2T) shrinks under the Hebbian square budget exactly when the price is above c/(4T); at a uniform body's price, exactly when c·(kb/T) < 2ū (algebra; the linear answer and c are the model)",
    paper := "this file (BudgetRule.lean); body_price_gt_iff, dangling_bond_shrinks (c = 1, exact); DESIGN 11.312" }

def node_narrowing_raises_price : NodeMeta :=
  { decl := ``narrowing_raises_price, rung := 0, kind := .proven, root := .mathematics,
    title := "A BAND THAT NARROWS RAISES THE PRICE: under a held total a narrower band has a body at smaller x, and where u(x)/x falls (x·u′ < u) its u/x is larger; at most one share meets a given threshold (calculus and order)",
    paper := "this file (BudgetRule.lean); body_point_lt, price_strictAntiOn, stop_share_unique, price_hasDerivAt; DESIGN 11.312" }

def node_between_thresholds_iff : NodeMeta :=
  { decl := ``between_thresholds_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "IF A BAND WIDENS ABOVE ONE PRICE AND NARROWS BELOW ANOTHER: where the price falls strictly with the weak share, it lies between the two levels exactly at the shares between the two shares at which it equals them, above the higher level exactly below the smaller share, below the lower level exactly above the larger; the two shares are one exactly when the two levels are (order arithmetic; the hypothesis is not derived, and DESIGN 11.313 supports the upper level only)",
    paper := "this file (BudgetRule.lean); threshold_shares_lt, above_threshold_iff, below_threshold_iff, threshold_shares_eq_iff, share_price_strictAntiOn; DESIGN 11.313" }

def node_strong_rest_exists : NodeMeta :=
  { decl := ``strong_rest_exists, rung := 0, kind := .proven, root := .mathematics,
    title := "A ROW WITH A STRONG REST: if the drift u(k) − 2λk of one coordinate is positive at one coupling and negative at a larger one, with u continuous between, it vanishes strictly between; above the largest alignment per unit coupling there is no rest but zero (intermediate value; that a row moves as one coordinate is a model)",
    paper := "this file (BudgetRule.lean); row_falls_above, row_held_below, helped_bond_shrinks_iff; DESIGN 11.313" }

end

end BudgetRule

end Foundation.Rung0
