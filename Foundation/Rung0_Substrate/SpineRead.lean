/-
Rung 0 (substrate) — THE READ'S SIGNAL IS A SPINE BINDING ENERGY; THE L1 LAW OF NEAR-COPIES; THE READ'S TOLERANCES.

THE ORGANISM PIECES (experiments/lm_core/nursery_gate_v0/v15):
* `gated_read.register_drive`: the physical read's familiarity signal for a register unit u is the magnitude of its input
  current from the clamped sensory layer, `|Σ_j C_uj w_j|` (normalized by the key-row norm, fixed at 1.2 by the key
  writer, and by the clamp's norm √11: one constant). The slow store's index units (`index_claims_phys`) use the same
  current through the released register's own rows.
* The read's size-aware comparisons (`excess_wta` ε = 0.05: the memories within ε of the best excess m − S(n) settle
  together; the store's claim `margin` = 0.05: the index answers only when its excess beats every committed register's
  by the margin) and the familiarity threshold θ_new = 0.5.

WHAT IS PROVEN (kernel-checked; Mathlib + Spine + SpineGauge + L1Law):
* `bindingEnergy_eq`: for Hermitian C, the part of the organism's coupling energy −½ Re(w†Cw) carried by the bonds
  between a unit u and a set S of units is `−Re(conj(w_u) h)`, h = Σ_{j∈S} C_uj w_j the unit's input field.
* ROOTING: `bindingEnergy_eq_spine`: for EVERY complex C that energy IS the sum over the u–S bonds (both orientations)
  of twisted spine A_H bond energies, K = |C|/2 and A = arg C (`SpineGauge.organism_energy_eq_twistedEnergy`'s
  summands).
* `well_ge`, `well_attained`, `binding_depth`: over the unit's phase φ at amplitude a ≥ 0, its binding energy is
  `−Re(conj(a e^{iφ}) h) ≥ −a|h|`, with equality at φ = arg h. So the read's drive |h| is the DEPTH OF THE UNIT'S BINDING WELL per unit amplitude: a spine energy, not
  a controller statistic.
* ROOTING THE FAMILIARITY STATISTIC: `keyMatch_eq_spine`: FamiliarityGate's `keyMatch` (the read's familiarity test,
  StoreIndexRead's index claim) times the norms is minus the spine binding energy at the unit's best phase.
* THE FAILURE-DEPRESSION LEMMA (`failure_depression_uncommits`, `organism_failure_uncommits`): a failure scales the
  register's output block by 1 − ρ and its along-code power by (1 − ρ)²; at or below saturation it un-commits whenever
  ρ > 1 − 1/√2. `physCommitted_spine_iff` states PhysicalCommit's predicate on the spine binding power.
* ROOTING THE COMMIT STATE: `alongCodePower_eq_spine`: PhysicalCommit's along-code output power P = act² is (1/|S|) times
  the sum over the register's units of their squared binding depths to the output layer held at the code, each a twisted
  spine A_H energy at the unit's best phase. So `physCommitted Psat P Q` is a predicate on spine energies.
* THE NEAR-COPY L1 LAW. `sNear_eq_moment_ratio`: a fresh observation of a near-copy (code overlap ρc with the memory's
  stimulus; each memory observation overlaps it by ρ ρc on average) has moment-ratio match ρc·S(n) with an
  n-observation memory. `nearExcess`: its size-aware excess is −(1 − ρc) S(n).
* THE READ'S TOLERANCES, DERIVED. `nearCopy_excluded_iff`: at the expected matches the excess WTA keeps a near-copy's
  memory out of the original's settle iff ε < (1 − ρc) S(n). `protected_nearCopies_resolved`: if ε < (1 − ρ₀) ρ then
  EVERY near-copy the identity guard protects (ρc ≤ ρ₀) is resolved at EVERY memory size n ≥ 1, because S(n) ≥ S(1) = ρ.
  `tolerance_bound_tight`: at ε ≥ (1 − ρ₀) ρ the protected near-copy ρc = ρ₀ of a one-observation memory is not
  resolved. So (1 − ρ₀) ρ = (1 − ρ₀) f R² is the LARGEST tolerance that resolves every protected near-copy; the store
  margin obeys the same bound (`storeClaim_nearCopy_iff`, the same algebra).
  `familiar_all_iff`: every same-stimulus presentation clears the familiarity threshold θ at the expected match, for
  every memory size, iff θ ≤ S(1) = ρ.
* `organism_tolerance`, `organism_familiarity`: with the W1 numbers (f = 11/16, R² = (I₁(4)/I₀(4))² ≥ 0.7456, receipt)
  and the identity guard's protected overlap ρ₀ = 0.9: (1 − ρ₀) f R² > 0.05 and f R² > 0.5. The code's ε = margin = 0.05
  and θ_new = 0.5 sit just inside the derived bounds 0.0513 and 0.5127.

SCOPE (do not round up):
- Matches are taken at their expected values (moment ratios), as in L1Law; sampling noise is not modelled. The bounds
  are the expected-value conditions; the noise is why the code's constants sit at, not far below, them.
- ρ₀ (the identity guard's protected overlap, 0.9) remains a DESIGN CHOICE; the derivations move three constants onto
  it and onto the world's f and R.
- The binding-energy rooting is for the coupling term only (no Landau potential, inhibition, triad, clamp, noise).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.SpineGauge
import Foundation.Rung0_Substrate.L1Law
import Foundation.Rung0_Substrate.FamiliarityGate
import Foundation.Rung0_Substrate.PhysicalCommit

namespace Foundation.Rung0.SpineRead

open Foundation.Rung0 Foundation.Rung0.Spine Foundation.Rung0.SpineGauge Foundation.Meta
open scoped InnerProductSpace

variable {n : ℕ}

/-! ## The read's current is a binding energy -/

/-- The bonds between unit `u` and the units of `S` in the organism's coupling energy `−½ Re(w†Cw)`: both
orientations `(u, j)` and `(j, u)` of every bond, `j ∈ S`. -/
noncomputable def bindingEnergy (C : Fin n → Fin n → ℂ) (w : Fin n → ℂ) (u : Fin n) (S : Finset (Fin n)) : ℝ :=
  -(1 / 2 : ℝ) * (∑ j ∈ S, ((starRingEnd ℂ) (w u) * C u j * w j + (starRingEnd ℂ) (w j) * C j u * w u)).re

/-- The unit's input field from `S`: `h = Σ_{j∈S} C_uj w_j` (`gated_read.register_drive` reads `|h|`). -/
noncomputable def inputField (C : Fin n → Fin n → ℂ) (w : Fin n → ℂ) (u : Fin n) (S : Finset (Fin n)) : ℂ :=
  ∑ j ∈ S, C u j * w j

/-- **THE BINDING ENERGY OF A UNIT IS −Re(conj(w_u) h).** For Hermitian C the two orientations of each bond are
complex conjugates, so the u–S part of `−½ Re(w†Cw)` is `−Re(conj(w_u) Σ_j C_uj w_j)`. -/
theorem bindingEnergy_eq (C : Fin n → Fin n → ℂ) (hC : ∀ i j, C j i = (starRingEnd ℂ) (C i j))
    (w : Fin n → ℂ) (u : Fin n) (S : Finset (Fin n)) :
    bindingEnergy C w u S = -((starRingEnd ℂ) (w u) * inputField C w u S).re := by
  unfold bindingEnergy inputField
  rw [Finset.mul_sum, Complex.re_sum, Complex.re_sum, Finset.mul_sum, ← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [hC u j]
  simp only [Complex.add_re, Complex.mul_re, Complex.mul_im, Complex.conj_re, Complex.conj_im]
  ring

/-- The u–S bonds of twisted spine A_H (both orientations), the summands of `SpineGauge.twistedEnergy`. -/
noncomputable def spineBinding (K : Coupling (Fin n)) (A : Twist n) (s : State n) (u : Fin n) (S : Finset (Fin n)) : ℝ :=
  - ∑ j ∈ S, (Kr K u j * ((s u).amp : ℝ) * ((s j).amp : ℝ) * Real.Angle.cos (bondPhase A s u j)
             + Kr K j u * ((s j).amp : ℝ) * ((s u).amp : ℝ) * Real.Angle.cos (bondPhase A s j u))

/-- **ROOTING THE READ'S CURRENT (spine states).** For EVERY complex coupling C and spine state s, the u–S binding
energy of the amplitudes `w_i = a_i e^{iφ_i}` IS the sum of the twisted spine A_H bond energies of the u–S bonds
(K = |C|/2, A = arg C). -/
theorem bindingEnergy_state_eq_spine (C : Fin n → Fin n → ℂ) (s : State n) (u : Fin n) (S : Finset (Fin n)) :
    bindingEnergy C (fun i => toComplex (s i)) u S = spineBinding (complexCoupling C) (complexTwist C) s u S := by
  unfold bindingEnergy spineBinding
  simp only [bond_term_state, Complex.re_sum, Complex.add_re, Complex.re_ofReal_mul, re_toCircle,
    Real.Angle.cos_neg]
  rw [neg_mul, Finset.mul_sum]
  congr 1
  refine Finset.sum_congr rfl (fun j _ => ?_)
  simp only [Kr, complexCoupling, NNReal.coe_div, coe_nnnorm]
  push_cast
  ring

/-- **ROOTING THE READ'S CURRENT.** At every Cartesian configuration w, the u–S binding energy IS the sum of the
twisted spine A_H bond energies of the u–S bonds of the oscillators `(arg w_i, |w_i|)`. -/
theorem bindingEnergy_eq_spine (C : Fin n → Fin n → ℂ) (w : Fin n → ℂ) (u : Fin n) (S : Finset (Fin n)) :
    bindingEnergy C w u S
      = spineBinding (complexCoupling C) (complexTwist C) (fun i => ofComplex (w i)) u S := by
  rw [← bindingEnergy_state_eq_spine]
  simp only [toComplex_ofComplex]

/-- Over the unit's phase, the binding energy is at least `−a|h|` (amplitude `a ≥ 0`). -/
theorem well_ge (h : ℂ) (a φ : ℝ) (ha : 0 ≤ a) :
    -(a * ‖h‖) ≤ -(((starRingEnd ℂ) ((a : ℂ) * Complex.exp (φ * Complex.I))) * h).re := by
  have hre := Complex.re_le_norm (((starRingEnd ℂ) ((a : ℂ) * Complex.exp (φ * Complex.I))) * h)
  have hn : ‖(starRingEnd ℂ) ((a : ℂ) * Complex.exp (φ * Complex.I))‖ = a := by
    rw [Complex.norm_conj, norm_mul, Complex.norm_exp_ofReal_mul_I, mul_one, Complex.norm_real,
      Real.norm_of_nonneg ha]
  rw [norm_mul, hn] at hre
  linarith

/-- **THE DRIVE IS THE DEPTH OF THE BINDING WELL.** At the phase `arg h` the binding energy is exactly `−a|h|`. -/
theorem well_attained (h : ℂ) (a : ℝ) :
    -(((starRingEnd ℂ) ((a : ℂ) * Complex.exp (h.arg * Complex.I))) * h).re = -(a * ‖h‖) := by
  have hh := Complex.norm_mul_exp_arg_mul_I h
  have hc : (starRingEnd ℂ) (Complex.exp (h.arg * Complex.I)) * Complex.exp (h.arg * Complex.I) = 1 := by
    rw [← Complex.exp_conj, ← Complex.exp_add, map_mul, Complex.conj_ofReal, Complex.conj_I,
      show (h.arg : ℂ) * -Complex.I + (h.arg : ℂ) * Complex.I = 0 by ring, Complex.exp_zero]
  have key : (starRingEnd ℂ) (Complex.exp (h.arg * Complex.I)) * h = (‖h‖ : ℂ) := by
    calc (starRingEnd ℂ) (Complex.exp (h.arg * Complex.I)) * h
        = (starRingEnd ℂ) (Complex.exp (h.arg * Complex.I)) * ((‖h‖ : ℂ) * Complex.exp (h.arg * Complex.I)) := by
          rw [hh]
      _ = (‖h‖ : ℂ) * ((starRingEnd ℂ) (Complex.exp (h.arg * Complex.I)) * Complex.exp (h.arg * Complex.I)) := by
          ring
      _ = (‖h‖ : ℂ) := by rw [hc, mul_one]
  have hprod : ((starRingEnd ℂ) ((a : ℂ) * Complex.exp (h.arg * Complex.I))) * h = ((a * ‖h‖ : ℝ) : ℂ) := by
    rw [map_mul, Complex.conj_ofReal, mul_assoc, key]
    push_cast
    ring
  rw [hprod, Complex.ofReal_re]

/-! ## The binding well of one unit; the commit state's power -/

/-- With the other units fixed, unit `u ∉ S` at complex amplitude `z` has binding energy `−Re(conj z · h)`, where the
input field `h` does not depend on `z`. -/
theorem bindingEnergy_update_eq (C : Fin n → Fin n → ℂ) (hC : ∀ i j, C j i = (starRingEnd ℂ) (C i j))
    (w : Fin n → ℂ) (u : Fin n) (S : Finset (Fin n)) (hu : u ∉ S) (z : ℂ) :
    bindingEnergy C (Function.update w u z) u S = -((starRingEnd ℂ) z * inputField C w u S).re := by
  rw [bindingEnergy_eq C hC, Function.update_self]
  have hf : inputField C (Function.update w u z) u S = inputField C w u S := by
    unfold inputField
    refine Finset.sum_congr rfl (fun j hj => ?_)
    have hju : j ≠ u := fun h => hu (h ▸ hj)
    rw [Function.update_of_ne hju]
  rw [hf]

/-- **THE READ'S DRIVE IS THE DEPTH OF THE UNIT'S BINDING WELL.** For `u ∉ S` at amplitude `a ≥ 0`, over every phase
the binding energy is at least `−a‖h‖`, and at the phase `arg h` it equals `−a‖h‖`. So `‖h‖` (`register_drive`
before its constant normalization) is the well's depth per unit amplitude. -/
theorem binding_depth (C : Fin n → Fin n → ℂ) (hC : ∀ i j, C j i = (starRingEnd ℂ) (C i j))
    (w : Fin n → ℂ) (u : Fin n) (S : Finset (Fin n)) (hu : u ∉ S) (a : ℝ) (ha : 0 ≤ a) :
    (∀ φ : ℝ, -(a * ‖inputField C w u S‖)
        ≤ bindingEnergy C (Function.update w u ((a : ℂ) * Complex.exp (φ * Complex.I))) u S) ∧
    bindingEnergy C (Function.update w u ((a : ℂ) * Complex.exp ((inputField C w u S).arg * Complex.I))) u S
      = -(a * ‖inputField C w u S‖) := by
  refine ⟨fun φ => ?_, ?_⟩
  · rw [bindingEnergy_update_eq C hC w u S hu]
    exact well_ge _ a φ ha
  · rw [bindingEnergy_update_eq C hC w u S hu]
    exact well_attained _ a

/-- The output power of a register (units `U`) along a configuration of the output layer `S` (the code's phases at
unit amplitude in `w`): `(1/|S|) Σ_{u∈U} ‖h_u‖²`. For a W1 action code this is PhysicalCommit's `P = act²`,
`act = ‖c_aᴴ v‖ / 4` (commit_arms.phys_committed; |S| = 16). -/
noncomputable def alongCodePower (C : Fin n → Fin n → ℂ) (w : Fin n → ℂ) (U S : Finset (Fin n)) : ℝ :=
  (1 / (S.card : ℝ)) * ∑ u ∈ U, ‖inputField C w u S‖ ^ 2

/-- **ROOTING THE COMMIT STATE'S POWER.** A register's along-code output power is `(1/|S|)` times the sum over its
units of the squared depth of each unit's binding well to the output layer held at the code: the twisted spine A_H
energy of its output bonds at the unit's best phase (`PhysicalCommit.physCommitted` is a predicate on spine
energies). -/
theorem alongCodePower_eq_spine (C : Fin n → Fin n → ℂ) (hC : ∀ i j, C j i = (starRingEnd ℂ) (C i j))
    (w : Fin n → ℂ) (U S : Finset (Fin n)) (hUS : Disjoint U S) :
    alongCodePower C w U S = (1 / (S.card : ℝ)) * ∑ u ∈ U,
      (spineBinding (complexCoupling C) (complexTwist C)
        (fun i => ofComplex (Function.update w u (((1 : ℝ) : ℂ) * Complex.exp ((inputField C w u S).arg * Complex.I)) i))
        u S) ^ 2 := by
  unfold alongCodePower
  congr 1
  refine Finset.sum_congr rfl (fun u hu => ?_)
  have huS : u ∉ S := Finset.disjoint_left.mp hUS hu
  rw [← bindingEnergy_eq_spine, (binding_depth C hC w u S huS 1 zero_le_one).2]
  ring

/-! ## The commit state on spine energies; the failure-depression lemma -/

/-- **THE PHYSICAL COMMIT STATE ON SPINE ENERGIES.** `PhysicalCommit.physCommitted` with `P` the register's along-code
output power is the same predicate with `P` the spine binding power of `alongCodePower_eq_spine`. -/
theorem physCommitted_spine_iff (C : Fin n → Fin n → ℂ) (hC : ∀ i j, C j i = (starRingEnd ℂ) (C i j))
    (w : Fin n → ℂ) (U S : Finset (Fin n)) (hUS : Disjoint U S) (Psat Q : ℝ) :
    PhysicalCommit.physCommitted Psat (alongCodePower C w U S) Q ↔
      PhysicalCommit.physCommitted Psat ((1 / (S.card : ℝ)) * ∑ u ∈ U,
        (spineBinding (complexCoupling C) (complexTwist C)
          (fun i => ofComplex (Function.update w u (((1 : ℝ) : ℂ) * Complex.exp ((inputField C w u S).arg * Complex.I)) i))
          u S) ^ 2) Q := by
  rw [alongCodePower_eq_spine C hC w U S hUS]

/-- The register's output block (the bonds between its units `U` and the output layer `S`, both orientations) scaled
by `c`: the learner's failure depression (`depress`, `c = 1 − ρ`). -/
noncomputable def scaleBlock (C : Fin n → Fin n → ℂ) (U S : Finset (Fin n)) (c : ℝ) : Fin n → Fin n → ℂ :=
  fun i j => if (i ∈ U ∧ j ∈ S) ∨ (i ∈ S ∧ j ∈ U) then (c : ℂ) * C i j else C i j

/-- Scaling a block by a real factor keeps the coupling Hermitian. -/
theorem scaleBlock_herm (C : Fin n → Fin n → ℂ) (hC : ∀ i j, C j i = (starRingEnd ℂ) (C i j))
    (U S : Finset (Fin n)) (c : ℝ) :
    ∀ i j, scaleBlock C U S c j i = (starRingEnd ℂ) (scaleBlock C U S c i j) := by
  intro i j
  unfold scaleBlock
  by_cases h : (i ∈ U ∧ j ∈ S) ∨ (i ∈ S ∧ j ∈ U)
  · have h' : (j ∈ U ∧ i ∈ S) ∨ (j ∈ S ∧ i ∈ U) := by tauto
    rw [if_pos h', if_pos h, map_mul, Complex.conj_ofReal, hC i j]
  · have h' : ¬((j ∈ U ∧ i ∈ S) ∨ (j ∈ S ∧ i ∈ U)) := by tauto
    rw [if_neg h', if_neg h, hC i j]

/-- A unit of the register sees its input field from the output layer scaled by `c`. -/
theorem inputField_scaleBlock (C : Fin n → Fin n → ℂ) (U S : Finset (Fin n)) (c : ℝ) (w : Fin n → ℂ)
    (u : Fin n) (hu : u ∈ U) :
    inputField (scaleBlock C U S c) w u S = (c : ℂ) * inputField C w u S := by
  unfold inputField scaleBlock
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun j hj => ?_)
  rw [if_pos (Or.inl ⟨hu, hj⟩)]
  ring

/-- **A DEPRESSION SCALES THE OUTPUT POWER BY ITS SQUARE.** -/
theorem alongCodePower_scaleBlock (C : Fin n → Fin n → ℂ) (U S : Finset (Fin n)) (c : ℝ) (w : Fin n → ℂ) :
    alongCodePower (scaleBlock C U S c) w U S = c ^ 2 * alongCodePower C w U S := by
  unfold alongCodePower
  rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl (fun u hu => ?_)
  rw [inputField_scaleBlock C U S c w u hu, norm_mul, Complex.norm_real, Real.norm_eq_abs, mul_pow, sq_abs]
  ring

/-- **THE FAILURE-DEPRESSION LEMMA.** A failure scales the register's output bonds by `1 − ρ`, so its along-code
power, the spine binding power of its units to the output layer held at the code (`alongCodePower_eq_spine`), scales
by `(1 − ρ)²`. A register at or below saturation then leaves the physical commit state whenever `(1 − ρ)² < 1/2`,
i.e. `ρ > 1 − 1/√2 ≈ 0.293`; the learner's `ρ = 1/2` is one (`PhysicalCommit.depress_uncommits`). -/
theorem failure_depression_uncommits (C : Fin n → Fin n → ℂ) (w : Fin n → ℂ) (U S : Finset (Fin n))
    {Psat Q ρ : ℝ} (hsat : 0 < Psat) (hP : alongCodePower C w U S ≤ Psat) (hρ : (1 - ρ) ^ 2 < 1 / 2) :
    ¬ PhysicalCommit.physCommitted Psat (alongCodePower (scaleBlock C U S (1 - ρ)) w U S) ((1 - ρ) ^ 2 * Q) := by
  rw [alongCodePower_scaleBlock]
  exact PhysicalCommit.depress_uncommits hsat hP (sq_nonneg _) hρ

/-- The organism's failure (`ρ = 1/2`, power × 1/4). -/
theorem organism_failure_uncommits (C : Fin n → Fin n → ℂ) (w : Fin n → ℂ) (U S : Finset (Fin n))
    {Psat Q : ℝ} (hsat : 0 < Psat) (hP : alongCodePower C w U S ≤ Psat) :
    ¬ PhysicalCommit.physCommitted Psat (alongCodePower (scaleBlock C U S (1 - 1 / 2)) w U S) ((1 - 1 / 2) ^ 2 * Q) :=
  failure_depression_uncommits C w U S hsat hP (by norm_num)

/-! ## FamiliarityGate's key match is the binding depth -/

/-- Register unit `r`'s key row on the clamped set `P` as FamiliarityGate's `K` (the conjugated coupling row). -/
noncomputable def keyRow (C : Fin n → Fin n → ℂ) (r : Fin n) (P : Finset (Fin n)) : EuclideanSpace ℂ (Fin n) :=
  (WithLp.equiv 2 (Fin n → ℂ)).symm (fun j => if j ∈ P then (starRingEnd ℂ) (C r j) else 0)

/-- The clamped configuration on `P` as FamiliarityGate's `u`. -/
noncomputable def clampVec (w : Fin n → ℂ) (P : Finset (Fin n)) : EuclideanSpace ℂ (Fin n) :=
  (WithLp.equiv 2 (Fin n → ℂ)).symm (fun j => if j ∈ P then w j else 0)

/-- `⟨K, u⟩ = Σ_{j∈P} C_rj w_j`: the inner product of the key row and the clamp is the unit's input field. -/
theorem inner_keyRow_clampVec (C : Fin n → Fin n → ℂ) (w : Fin n → ℂ) (r : Fin n) (P : Finset (Fin n)) :
    (⟪keyRow C r P, clampVec w P⟫_ℂ : ℂ) = inputField C w r P := by
  have h : ∀ j, (starRingEnd ℂ) (if j ∈ P then (starRingEnd ℂ) (C r j) else 0) * (if j ∈ P then w j else 0)
      = if j ∈ P then C r j * w j else 0 := by
    intro j; split_ifs <;> simp
  simp only [keyRow, clampVec, PiLp.inner_apply, WithLp.equiv_symm_apply, RCLike.inner_apply']
  rw [Finset.sum_congr rfl (fun j _ => h j), ← Finset.sum_filter, Finset.filter_mem_eq_inter, Finset.univ_inter]
  rfl

/-- **ROOTING THE FAMILIARITY STATISTIC.** FamiliarityGate's key match of register unit `r` (`r ∉ P`) against the
clamp, times the two norms, is minus the twisted spine A_H binding energy of `r`'s bonds to the clamped layer at `r`'s
best phase: the depth of its binding well. The index units (StoreIndexRead) read the same quantity through the
released register's rows. -/
theorem keyMatch_eq_spine (C : Fin n → Fin n → ℂ) (hC : ∀ i j, C j i = (starRingEnd ℂ) (C i j))
    (w : Fin n → ℂ) (r : Fin n) (P : Finset (Fin n)) (hr : r ∉ P)
    (hK : 0 < ‖keyRow C r P‖) (hu : 0 < ‖clampVec w P‖) :
    FamiliarityGate.keyMatch (keyRow C r P) (clampVec w P) * (‖keyRow C r P‖ * ‖clampVec w P‖)
      = -spineBinding (complexCoupling C) (complexTwist C)
          (fun i => ofComplex (Function.update w r (((1 : ℝ) : ℂ) * Complex.exp ((inputField C w r P).arg * Complex.I)) i))
          r P := by
  unfold FamiliarityGate.keyMatch
  rw [inner_keyRow_clampVec, div_mul_cancel₀ _ (mul_pos hK hu).ne', ← bindingEnergy_eq_spine,
    (binding_depth C hC w r P hr 1 zero_le_one).2]
  ring

/-! ## The L1 law of near-copies -/

/-- Expected (moment-ratio) match of a fresh observation of a NEAR-COPY, code overlap `ρc` with the memory's
stimulus, against an `n`-observation memory: `ρc · S(n)`. -/
noncomputable def sNear (ρ ρc : ℝ) (n : ℕ) : ℝ := ρc * L1Law.sLaw ρ n

/-- **THE NEAR-COPY L1 LAW.** Each of the memory's `n` observations overlaps the near-copy observation by `ρ ρc` on
average, so `E⟨Σ u_i, u'⟩ = n ρ ρc` while `E|Σ u_i|² = n + n(n − 1)ρ` is unchanged: the moment ratio is `ρc S(n)`. -/
theorem sNear_eq_moment_ratio (ρ ρc : ℝ) (n : ℕ) (hn : 1 ≤ n) (hρ0 : 0 ≤ ρ) (hρ1 : ρ ≤ 1) :
    ((n : ℝ) * (ρ * ρc)) / Real.sqrt (n + n * (n - 1) * ρ) = sNear ρ ρc n := by
  rw [sNear, ← L1Law.sLaw_eq_moment_ratio ρ n hn hρ0 hρ1]
  ring

/-- A near-copy's size-aware excess against the original's memory: `ρc S(n) − S(n) = −(1 − ρc) S(n)`. -/
theorem nearExcess (ρ ρc : ℝ) (n : ℕ) : sNear ρ ρc n - L1Law.sLaw ρ n = -((1 - ρc) * L1Law.sLaw ρ n) := by
  unfold sNear; ring

/-- The excess WTA with tolerance `ε`: a memory whose excess is below the best excess minus `ε` takes no part in the
settle (`gated_read.drive_index_read`, `excess_wta`). -/
def excluded (ε exBest exOther : ℝ) : Prop := exOther < exBest - ε

/-- **WHEN THE READ RESOLVES A NEAR-COPY.** At the expected matches (the presentation's own memory at excess 0, the
near-copy's memory at `nearExcess`), the near-copy's memory is excluded iff `ε < (1 − ρc) S(n)`. -/
theorem nearCopy_excluded_iff (ρ ρc ε : ℝ) (n : ℕ) :
    excluded ε 0 (sNear ρ ρc n - L1Law.sLaw ρ n) ↔ ε < (1 - ρc) * L1Law.sLaw ρ n := by
  unfold excluded; rw [nearExcess]; constructor <;> intro h <;> linarith

/-- **THE TOLERANCE THAT RESOLVES EVERY PROTECTED NEAR-COPY.** If `ε < (1 − ρ₀) ρ`, every near-copy with `ρc ≤ ρ₀` is
resolved for every memory size `n ≥ 1` (`S(n) ≥ S(1) = ρ`). -/
theorem protected_nearCopies_resolved (ρ ρ₀ ρc ε : ℝ) (n : ℕ) (hn : 1 ≤ n) (hρ : 0 < ρ) (hρ1 : ρ ≤ 1)
    (hρ₀ : ρ₀ ≤ 1) (hc : ρc ≤ ρ₀) (hε : ε < (1 - ρ₀) * ρ) :
    excluded ε 0 (sNear ρ ρc n - L1Law.sLaw ρ n) := by
  rw [nearCopy_excluded_iff]
  have hS : ρ ≤ L1Law.sLaw ρ n := by
    have h := L1Law.sLaw_mono ρ (le_refl 1) hn hρ hρ1
    rwa [L1Law.sLaw_one] at h
  have hρc : 0 ≤ 1 - ρc := by linarith
  calc ε < (1 - ρ₀) * ρ := hε
    _ ≤ (1 - ρc) * ρ := mul_le_mul_of_nonneg_right (by linarith) hρ.le
    _ ≤ (1 - ρc) * L1Law.sLaw ρ n := mul_le_mul_of_nonneg_left hS hρc

/-- **THE BOUND IS TIGHT.** At `ε ≥ (1 − ρ₀) ρ`, the protected near-copy `ρc = ρ₀` of a one-observation memory is not
resolved. -/
theorem tolerance_bound_tight (ρ ρ₀ ε : ℝ) (hε : (1 - ρ₀) * ρ ≤ ε) :
    ¬ excluded ε 0 (sNear ρ ρ₀ 1 - L1Law.sLaw ρ 1) := by
  rw [nearCopy_excluded_iff, L1Law.sLaw_one]; linarith

/-- The store's claim (`margin`): the index answers iff its excess beats the best committed register's by the margin.
At the expected matches of a presentation of the index memory's own stimulus against a near-copy's register, it
claims iff `margin < (1 − ρc) S(n_reg)`: the same algebra, so the same bound. -/
theorem storeClaim_nearCopy_iff (ρ ρc margin : ℝ) (nReg : ℕ) :
    (0 : ℝ) > (sNear ρ ρc nReg - L1Law.sLaw ρ nReg) + margin ↔ margin < (1 - ρc) * L1Law.sLaw ρ nReg := by
  rw [nearExcess]; constructor <;> intro h <;> linarith

/-- **THE FAMILIARITY THRESHOLD.** Every same-stimulus presentation clears `θ` at the expected match for every memory
size `n ≥ 1` iff `θ ≤ S(1) = ρ`. -/
theorem familiar_all_iff (ρ θ : ℝ) (hρ : 0 < ρ) (hρ1 : ρ ≤ 1) :
    (∀ n : ℕ, 1 ≤ n → θ ≤ L1Law.sLaw ρ n) ↔ θ ≤ ρ := by
  constructor
  · intro h; simpa [L1Law.sLaw_one] using h 1 (le_refl 1)
  · intro h n hn
    have hm := L1Law.sLaw_mono ρ (le_refl 1) hn hρ hρ1
    rw [L1Law.sLaw_one] at hm
    linarith

/-! ## A mixed key favours its majority stimulus (d199, d201) -/

/-- The numerator of a mixed key's moment-ratio match: a key summing `nA` observations of A and `nS` observations of
its near-copy S (code overlap ρc) has `E⟨key, u_A⟩ = nA ρ + nS ρ ρc` against a fresh A observation and
`nA ρ ρc + nS ρ` against a fresh S observation (both share the key's normalization). -/
def mixedMatchA (ρ ρc : ℝ) (nA nS : ℕ) : ℝ := nA * ρ + nS * (ρ * ρc)
def mixedMatchS (ρ ρc : ℝ) (nA nS : ℕ) : ℝ := nA * (ρ * ρc) + nS * ρ

/-- **A MIXED KEY FAVOURS ITS MAJORITY STIMULUS.** For `ρ > 0` and `ρc < 1`, the key matches A better than S exactly
when it holds more A observations: `nS < nA ↔ match_S < match_A`. A register that commits S's action with a key
accumulated mostly from A (the captured duplicate of d199) answers A's presentations with S's action; a key built from
the committing streak alone (d201: nA = 0) favours S. -/
theorem mixedKey_favours_majority (ρ ρc : ℝ) (nA nS : ℕ) (hρ : 0 < ρ) (hc : ρc < 1) :
    mixedMatchS ρ ρc nA nS < mixedMatchA ρ ρc nA nS ↔ nS < nA := by
  unfold mixedMatchA mixedMatchS
  have hk : 0 < ρ * (1 - ρc) := mul_pos hρ (by linarith)
  have key : (nA : ℝ) * ρ + nS * (ρ * ρc) - (nA * (ρ * ρc) + nS * ρ) = ((nA : ℝ) - nS) * (ρ * (1 - ρc)) := by ring
  constructor
  · intro h
    have : 0 < ((nA : ℝ) - nS) * (ρ * (1 - ρc)) := by linarith
    have h2 : 0 < (nA : ℝ) - nS := pos_of_mul_pos_left this hk.le
    exact_mod_cast (by linarith : (nS : ℝ) < nA)
  · intro h
    have h2 : (nS : ℝ) < nA := by exact_mod_cast h
    have : 0 < ((nA : ℝ) - nS) * (ρ * (1 - ρc)) := mul_pos (by linarith) hk
    linarith

/-! ## The band under noise (d197) -/

/-- **WITH NOISE, THE BAND MUST SHRINK.** If the near-copy memory's excess may exceed its expected value by up to `δ`
(presentation noise), it stays out of the original's settle for every such realization iff `ε < (1 − ρc) S(n) − δ`. -/
theorem nearCopy_excluded_noisy_iff (ρ ρc ε δ : ℝ) (n : ℕ) :
    (∀ e : ℝ, e ≤ δ → excluded ε 0 (sNear ρ ρc n - L1Law.sLaw ρ n + e)) ↔ ε < (1 - ρc) * L1Law.sLaw ρ n - δ := by
  unfold excluded
  rw [nearExcess]
  constructor
  · intro h; have := h δ le_rfl; linarith
  · intro h e he; linarith

/-- **THE DERIVED BAND IS ZERO FOR YOUNG NEAR-COPY REGISTERS.** When the noise bound reaches the one-observation gap of
a protected near-copy, `δ ≥ (1 − ρ₀) S(1) = (1 − ρ₀) ρ`, no nonnegative band excludes it at `n = 1`: only an
exclusive winner (ε = 0, with ties at the noise bound itself) can. -/
theorem noisy_band_empty (ρ ρ₀ ε δ : ℝ) (hε : 0 ≤ ε) (hδ : (1 - ρ₀) * ρ ≤ δ) :
    ¬ (∀ e : ℝ, e ≤ δ → excluded ε 0 (sNear ρ ρ₀ 1 - L1Law.sLaw ρ 1 + e)) := by
  rw [nearCopy_excluded_noisy_iff, L1Law.sLaw_one]
  linarith

/-! ## The near band of the release guard (d192) -/

/-- **A PROTECTED NEAR-COPY FALLS IN THE NEAR BAND.** For `ρc ≤ ρ₀ < 1` and a memory with positive expected self-match,
a near-copy's expected match `ρc S(n)` lies below the band's upper edge `(1 + ρ₀)/2 · S(n)`, and above any lower edge
`θ_lo ≤ ρc S(n)`: the separation report's guard band [P95_OTHER, (1 + ρ₀)/2 S(n)) marks it. -/
theorem nearCopy_in_band (ρ ρ₀ ρc θlo : ℝ) (n : ℕ) (hc : ρc ≤ ρ₀) (h₀ : ρ₀ < 1) (hS : 0 < L1Law.sLaw ρ n)
    (hlo : θlo ≤ ρc * L1Law.sLaw ρ n) :
    θlo ≤ sNear ρ ρc n ∧ sNear ρ ρc n < (1 + ρ₀) / 2 * L1Law.sLaw ρ n := by
  unfold sNear
  refine ⟨hlo, ?_⟩
  have : ρc < (1 + ρ₀) / 2 := by linarith
  exact mul_lt_mul_of_pos_right this hS

/-- **THE SAME STIMULUS NEVER FALLS IN THE NEAR BAND.** Its expected match `S(n)` is at or above the upper edge
`(1 + ρ₀)/2 · S(n)` whenever `ρ₀ ≤ 1`. -/
theorem same_not_in_band (ρ ρ₀ : ℝ) (n : ℕ) (h₀ : ρ₀ ≤ 1) (hS : 0 ≤ L1Law.sLaw ρ n) :
    ¬ (L1Law.sLaw ρ n < (1 + ρ₀) / 2 * L1Law.sLaw ρ n) := by
  intro h
  have : (1 + ρ₀) / 2 * L1Law.sLaw ρ n ≤ L1Law.sLaw ρ n := by
    have hk : (1 + ρ₀) / 2 ≤ 1 := by linarith
    nlinarith
  linarith

/-! ## The organism's numbers -/

/-- **THE READ'S 0.05 TOLERANCE AND MARGIN ARE INSIDE THE DERIVED BOUND.** With f = 11/16 (W1 shows 11 of 16 sites),
R² ≥ 0.7456 (receipt: (I₁(4)/I₀(4))² = 0.74567) and the protected overlap ρ₀ = 0.9: `0.05 < (1 − ρ₀) f R²`. -/
theorem organism_tolerance (R2 : ℝ) (hR : 0.7456 ≤ R2) : (0.05 : ℝ) < (1 - 0.9) * ((11 / 16) * R2) := by
  nlinarith

/-- **θ_new = 0.5 IS INSIDE THE DERIVED BOUND.** With f = 11/16 and R² ≥ 0.7456: `0.5 < f R² = S(1)`. -/
theorem organism_familiarity (R2 : ℝ) (hR : 0.7456 ≤ R2) : (0.5 : ℝ) < (11 / 16) * R2 := by
  nlinarith

/-! ## Registered nodes -/

def node_bindingEnergy_eq : NodeMeta :=
  { decl := ``bindingEnergy_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "For Hermitian C, the bonds between a unit u and a set S carry the energy -Re(conj(w_u) h), h = sum_j C_uj w_j the unit's input field",
    paper := "SpineRead.lean; v15/gated_read.py register_drive" }

def node_bindingEnergy_state_eq_spine : NodeMeta :=
  { decl := ``bindingEnergy_state_eq_spine, rung := 0, kind := .proven, root := .rooted,
    title := "A unit's binding energy to a set of units, for spine states, is the sum of the twisted spine A_H bond energies (K = |C|/2, A = arg C) of those bonds",
    paper := "SpineRead.lean; SpineGauge.bond_term_state" }

def node_bindingEnergy_eq_spine : NodeMeta :=
  { decl := ``bindingEnergy_eq_spine, rung := 0, kind := .proven, root := .rooted,
    title := "ROOTING THE READ'S CURRENT: a unit's binding energy to a set of units is the sum of twisted spine A_H bond energies (K = |C|/2, A = arg C) of those bonds",
    paper := "SpineRead.lean; SpineGauge.organism_energy_eq_twistedEnergy; v15/gated_read.py register_drive" }

def node_well_ge : NodeMeta :=
  { decl := ``well_ge, rung := 0, kind := .proven, root := .mathematics,
    title := "Over a unit's phase at amplitude a, its binding energy -Re(conj(a e^{i phi}) h) is at least -a|h|",
    paper := "SpineRead.lean" }

def node_well_attained : NodeMeta :=
  { decl := ``well_attained, rung := 0, kind := .proven, root := .mathematics,
    title := "THE READ'S DRIVE IS THE DEPTH OF THE BINDING WELL: at phase arg h the binding energy is exactly -a|h|",
    paper := "SpineRead.lean; v15/gated_read.py register_drive" }

def node_bindingEnergy_update_eq : NodeMeta :=
  { decl := ``bindingEnergy_update_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "With the other units fixed, a unit at amplitude z outside S has binding energy -Re(conj z h), h independent of z",
    paper := "SpineRead.lean" }

def node_binding_depth : NodeMeta :=
  { decl := ``binding_depth, rung := 0, kind := .proven, root := .mathematics,
    title := "THE READ'S DRIVE IS THE DEPTH OF THE UNIT'S BINDING WELL: over every phase the binding energy is at least -a|h|, attained at arg h",
    paper := "SpineRead.lean; v15/gated_read.py register_drive" }

def node_alongCodePower_eq_spine : NodeMeta :=
  { decl := ``alongCodePower_eq_spine, rung := 0, kind := .proven, root := .rooted,
    title := "ROOTING THE COMMIT STATE'S POWER: a register's along-code output power (PhysicalCommit's P = act^2) is (1/|S|) times the sum of the squared twisted spine A_H binding energies of its units to the output layer held at the code",
    paper := "SpineRead.lean; PhysicalCommit.lean; v15/commit_arms.py phys_committed" }

def node_physCommitted_spine_iff : NodeMeta :=
  { decl := ``physCommitted_spine_iff, rung := 0, kind := .proven, root := .rooted,
    title := "THE PHYSICAL COMMIT STATE ON SPINE ENERGIES: physCommitted with P the along-code output power is the same predicate with P the spine binding power of the register's units",
    paper := "SpineRead.lean; PhysicalCommit.lean; v15/commit_arms.py phys_committed" }

def node_alongCodePower_scaleBlock : NodeMeta :=
  { decl := ``alongCodePower_scaleBlock, rung := 0, kind := .proven, root := .mathematics,
    title := "Scaling a register's output block by c scales its along-code output power by c^2",
    paper := "SpineRead.lean; learner_v015 depress" }

def node_failure_depression_uncommits : NodeMeta :=
  { decl := ``failure_depression_uncommits, rung := 0, kind := .proven, root := .controller,
    title := "THE FAILURE-DEPRESSION LEMMA: a failure scales the register's output bonds by 1 - rho and its along-code power by (1 - rho)^2; at or below saturation it leaves the commit state whenever (1 - rho)^2 < 1/2 (rho > 0.293)",
    paper := "SpineRead.lean; PhysicalCommit.depress_uncommits; learner_v015 depress (rho = 1/2); lean_correspondence RewardGatedSuccessorCredit r0 (the MISMATCH row)" }

def node_organism_failure_uncommits : NodeMeta :=
  { decl := ``organism_failure_uncommits, rung := 0, kind := .proven, root := .controller,
    title := "The organism's failure (rho = 1/2, output power x 1/4) un-commits a register at or below saturation",
    paper := "SpineRead.lean; learner_v015 depress" }

def node_inner_keyRow_clampVec : NodeMeta :=
  { decl := ``inner_keyRow_clampVec, rung := 0, kind := .proven, root := .mathematics,
    title := "The inner product of a register unit's key row and the clamped sensory configuration is the unit's input field",
    paper := "SpineRead.lean; FamiliarityGate.keyMatch" }

def node_keyMatch_eq_spine : NodeMeta :=
  { decl := ``keyMatch_eq_spine, rung := 0, kind := .proven, root := .rooted,
    title := "ROOTING THE FAMILIARITY STATISTIC: FamiliarityGate's key match times the norms is minus the twisted spine A_H binding energy of the register unit to the clamped layer at its best phase",
    paper := "SpineRead.lean; FamiliarityGate.lean; StoreIndexRead.lean; v15/gated_read.py register_drive, index_claims_phys" }

def node_sNear_eq_moment_ratio : NodeMeta :=
  { decl := ``sNear_eq_moment_ratio, rung := 0, kind := .proven, root := .mathematics,
    imports := ["SCOPE: the expected match is approximated by the ratio of the first and second moments (the L1 law's approximation)"],
    title := "THE NEAR-COPY L1 LAW: a fresh observation of a near-copy with code overlap rho_c matches an n-observation memory of the original at rho_c S(n) (moment ratio)",
    paper := "SpineRead.lean; L1Law.lean; v15/DESIGN.md section 5.2" }

def node_nearExcess : NodeMeta :=
  { decl := ``nearExcess, rung := 0, kind := .proven, root := .mathematics,
    title := "A near-copy's size-aware excess against the original's memory is -(1 - rho_c) S(n)",
    paper := "SpineRead.lean" }

def node_nearCopy_excluded_iff : NodeMeta :=
  { decl := ``nearCopy_excluded_iff, rung := 0, kind := .proven, root := .controller,
    title := "At the expected matches the read's excess WTA (tolerance eps) keeps a near-copy's memory out of the original's settle iff eps < (1 - rho_c) S(n)",
    paper := "SpineRead.lean; v15/gated_read.py drive_index_read excess_wta" }

def node_protected_nearCopies_resolved : NodeMeta :=
  { decl := ``protected_nearCopies_resolved, rung := 0, kind := .proven, root := .controller,
    title := "THE READ'S TOLERANCE, DERIVED: eps < (1 - rho0) rho resolves every near-copy the identity guard protects (rho_c <= rho0) at every memory size",
    paper := "SpineRead.lean; v15/gated_read.py drive_index_read; v15/DESIGN.md section 5.5 (rho0 = 0.9)" }

def node_tolerance_bound_tight : NodeMeta :=
  { decl := ``tolerance_bound_tight, rung := 0, kind := .proven, root := .controller,
    title := "The bound is tight: at eps >= (1 - rho0) rho the protected near-copy rho_c = rho0 of a one-observation memory is not resolved",
    paper := "SpineRead.lean" }

def node_storeClaim_nearCopy_iff : NodeMeta :=
  { decl := ``storeClaim_nearCopy_iff, rung := 0, kind := .proven, root := .controller,
    title := "The slow store's claim over a near-copy's register (margin) holds at the expected matches iff margin < (1 - rho_c) S(n_reg): the tolerance's bound",
    paper := "SpineRead.lean; v15/gated_read.py drive_index_read margin" }

def node_familiar_all_iff : NodeMeta :=
  { decl := ``familiar_all_iff, rung := 0, kind := .proven, root := .controller,
    title := "THE FAMILIARITY THRESHOLD, DERIVED: every same-stimulus presentation clears theta at the expected match for every memory size iff theta <= S(1) = rho",
    paper := "SpineRead.lean; v15 theta_new" }

def node_mixedKey_favours_majority : NodeMeta :=
  { decl := ``mixedKey_favours_majority, rung := 0, kind := .proven, root := .controller,
    title := "A MIXED KEY FAVOURS ITS MAJORITY STIMULUS: a key of nA observations of A and nS of its near-copy matches A better than S iff nA > nS (the captured duplicate of d199; d201 re-keys from the committing streak)",
    paper := "SpineRead.lean; v15/DESIGN.md 9.15; v15/combined_arms.py CommitRekeyMixin" }

def node_nearCopy_excluded_noisy_iff : NodeMeta :=
  { decl := ``nearCopy_excluded_noisy_iff, rung := 0, kind := .proven, root := .controller,
    title := "Under excess noise up to delta a near-copy's memory stays out of the original's settle iff eps < (1 - rho_c) S(n) - delta",
    paper := "SpineRead.lean; v15/combined_arms.py EvidenceLeversExclusiveU3 (d197)" }

def node_noisy_band_empty : NodeMeta :=
  { decl := ``noisy_band_empty, rung := 0, kind := .proven, root := .controller,
    title := "THE DERIVED BAND IS ZERO FOR YOUNG NEAR-COPY REGISTERS: once the noise reaches (1 - rho0) S(1), no nonnegative band excludes a protected near-copy of a one-observation memory",
    paper := "SpineRead.lean; v15/DESIGN.md 9.12 (d196 read mixing, d197)" }

def node_nearCopy_in_band : NodeMeta :=
  { decl := ``nearCopy_in_band, rung := 0, kind := .proven, root := .controller,
    title := "THE RELEASE GUARD'S BAND, DERIVED: a protected near-copy's expected match rho_c S(n) lies below (1 + rho0)/2 S(n) (and above any lower edge it clears)",
    paper := "SpineRead.lean; v15/separation_arms.py NearGuardMixin (d192)" }

def node_same_not_in_band : NodeMeta :=
  { decl := ``same_not_in_band, rung := 0, kind := .proven, root := .controller,
    title := "The same stimulus's expected match S(n) never falls in the near band [., (1 + rho0)/2 S(n))",
    paper := "SpineRead.lean; v15/separation_arms.py NearGuardMixin (d192)" }

def node_organism_tolerance : NodeMeta :=
  { decl := ``organism_tolerance, rung := 0, kind := .proven, root := .controller,
    imports := ["receipt: R = I1(4)/I0(4) = 0.863520 (W1 presentation noise kappa 4; scipy.special.iv), R^2 = 0.74567; f = 11/16 (W1 shows 11 of 16 sites); rho0 = 0.9 is the identity guard's protected overlap (v15/DESIGN.md section 5.5)"],
    title := "The read's 0.05 tolerance and margin sit inside the derived bound (1 - rho0) f R^2 = 0.0513 for the W1 organism",
    paper := "SpineRead.lean; v15/gated_read.py DI_KW_V3" }

def node_organism_familiarity : NodeMeta :=
  { decl := ``organism_familiarity, rung := 0, kind := .proven, root := .controller,
    imports := ["receipt: R^2 = (I1(4)/I0(4))^2 = 0.74567; f = 11/16"],
    title := "theta_new = 0.5 sits inside the derived bound S(1) = f R^2 = 0.5127 for the W1 organism",
    paper := "SpineRead.lean; v15 theta_new" }

end Foundation.Rung0.SpineRead
