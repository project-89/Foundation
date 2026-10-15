/-
Rung 0 (substrate) — DIRECT NONRECIPROCAL PHASE FLOW HAS NO C² SCALAR POTENTIAL.

The ordinary Kuramoto energy sees only the symmetric part of a coupling.  A genuinely directed
coupling therefore has to be stated as a vector field, not smuggled into that energy.  This file
defines the finite directed phase field

  F_i(φ) = ∑_j K_ij sin(φ_j - φ_i)

and proves the narrow obstruction: if one off-diagonal pair satisfies `K i j ≠ K j i`, then no C²
scalar function can have `-F` as its gradient everywhere.  The contradiction is witnessed at the
explicit all-zero phase.  Along the `j` basis direction, the `i` component has derivative `K i j`
because `cos 0 = 1`; the reversed mixed partial is `K j i`; Clairaut forces equality.

SCOPE.  This rules out a global C² scalar-gradient representation of this exact direct field.  It
does not rule out every Lyapunov function, an integrating factor, a local potential on a restricted
set, or a gradient-plus-current decomposition.  It proves no routing, useful work, stability,
learning, EP legality, Living-Mind capability, or rung credit.  Bipartiteness is not required.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Cancellation
import Foundation.Rung0_Substrate.Kuramoto

namespace Foundation.Rung0
open Foundation.Meta
open InnerProductSpace

variable {n : ℕ}

/-- One coordinate of the directly postulated finite directed phase field.  Unlike
`kuramotoGrad`, this definition does not symmetrize the coupling through an energy. -/
noncomputable def directPhaseComponent (K : Fin n → Fin n → ℝ) (i : Fin n)
    (φ : EuclideanSpace ℝ (Fin n)) : ℝ :=
  ∑ j : Fin n, K i j * Real.sin (φ j - φ i)

/-- The full directly postulated finite phase field, assembled from its coordinates. -/
noncomputable def directNonreciprocalFlow (K : Fin n → Fin n → ℝ)
    (φ : EuclideanSpace ℝ (Fin n)) : EuclideanSpace ℝ (Fin n) :=
  ∑ i : Fin n, (directPhaseComponent K i φ) • EuclideanSpace.single i (1 : ℝ)

/-! ### Exact gradient–current decomposition. -/

/-- The pointwise coupling split is preserved by each coordinate of the direct field. -/
theorem directPhaseComponent_coupling_split (K : Fin n → Fin n → ℝ) (i : Fin n)
    (φ : EuclideanSpace ℝ (Fin n)) :
    directPhaseComponent K i φ =
      directPhaseComponent (symPart K) i φ + directPhaseComponent (antisymPart K) i φ := by
  unfold directPhaseComponent
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [coupling_split K i j]
  ring

/-- The direct field is linear in the coupling, so `K = K⁺ + K⁻` becomes an exact vector
split.  This is an algebraic identity only; it grants neither part a dynamical interpretation. -/
theorem directNonreciprocalFlow_coupling_split (K : Fin n → Fin n → ℝ)
    (φ : EuclideanSpace ℝ (Fin n)) :
    directNonreciprocalFlow K φ =
      directNonreciprocalFlow (symPart K) φ +
        directNonreciprocalFlow (antisymPart K) φ := by
  classical
  unfold directNonreciprocalFlow
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [directPhaseComponent_coupling_split, add_smul]

/-- Coordinate form of the energy gradient.  The transpose contribution is explicit: the
`i` coordinate sees `(K i j + K j i) sin(φ i - φ j)`. -/
theorem kuramotoGrad_apply_eq_direct_pair_sum (K : Fin n → Fin n → ℝ)
    (φ : EuclideanSpace ℝ (Fin n)) (i : Fin n) :
    kuramotoGrad K φ i = ∑ j, (K i j + K j i) * Real.sin (φ i - φ j) := by
  classical
  simp [kuramotoGrad]
  simp_rw [mul_sub, Finset.sum_sub_distrib]
  simp only [Pi.single_apply]
  simp
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [show φ j - φ i = -(φ i - φ j) by ring, Real.sin_neg]
  ring

/-- The direct flow of the symmetric coupling is exactly **minus one half** of the Kuramoto
energy gradient.  The minus sign comes from `sin(φ j - φ i) = -sin(φ i - φ j)`; the
factor one half comes from the two oriented terms exposed by
`kuramotoGrad_apply_eq_direct_pair_sum`. -/
theorem directNonreciprocalFlow_symPart_eq_neg_half_kuramotoGrad
    (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n)) :
    directNonreciprocalFlow (symPart K) φ = (-1 / 2 : ℝ) • kuramotoGrad K φ := by
  classical
  ext i
  simp [directNonreciprocalFlow]
  rw [kuramotoGrad_apply_eq_direct_pair_sum]
  simp [directPhaseComponent, symPart]
  rw [Finset.sum_eq_single i]
  · simp only [Pi.single_eq_same, mul_one]
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    rw [show φ j - φ i = -(φ i - φ j) by ring, Real.sin_neg]
    ring
  · intro j _ hji
    simp [hji]
  · simp

/-- **EXACT GRADIENT–CURRENT SPLIT.**  For every finite coupling and phase state, the directly
postulated field is minus one half of the Kuramoto energy gradient plus the direct field generated
by the antisymmetric coupling.  This proves only the stated algebraic decomposition: it does not
show that the residual is nonzero, bounded, stable, useful, routing-capable, EP-legal, non-settling,
or capable of work. -/
theorem directNonreciprocalFlow_eq_neg_half_kuramotoGrad_add_antisym
    (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n)) :
    directNonreciprocalFlow K φ =
      (-1 / 2 : ℝ) • kuramotoGrad K φ +
        directNonreciprocalFlow (antisymPart K) φ := by
  rw [directNonreciprocalFlow_coupling_split,
    directNonreciprocalFlow_symPart_eq_neg_half_kuramotoGrad]

/-- A two-site finite witness makes the orientation, minus sign, factor one half, and residual
placement concrete.  With only `K₀₁ = 2` and phases `(0, π/2)`, the direct field is `2e₀`,
the negative-half-gradient term is `e₀-e₁`, and the antisymmetric residual is `e₀+e₁`.
Their sum is therefore the original field. -/
theorem directNonreciprocalFlow_two_site_witness :
    let K : Fin 2 → Fin 2 → ℝ := fun i j => if i = 0 ∧ j = 1 then 2 else 0
    let φ : EuclideanSpace ℝ (Fin 2) :=
      (Real.pi / 2) • EuclideanSpace.single 1 (1 : ℝ)
    directNonreciprocalFlow K φ = 2 • EuclideanSpace.single 0 (1 : ℝ) ∧
    (-1 / 2 : ℝ) • kuramotoGrad K φ =
      EuclideanSpace.single 0 (1 : ℝ) - EuclideanSpace.single 1 (1 : ℝ) ∧
    directNonreciprocalFlow (antisymPart K) φ =
      EuclideanSpace.single 0 (1 : ℝ) + EuclideanSpace.single 1 (1 : ℝ) := by
  dsimp
  constructor
  · ext i
    fin_cases i <;> simp [directNonreciprocalFlow, directPhaseComponent, Fin.sum_univ_two]
  constructor
  · ext i
    fin_cases i <;> simp [kuramotoGrad, Fin.sum_univ_two]
  · ext i
    fin_cases i <;>
      simp [directNonreciprocalFlow, directPhaseComponent, antisymPart, Fin.sum_univ_two]

/-- On the all-zero phase line in the `j` direction, the distinct `i` component is exactly
`K i j * sin t`.  This makes the orientation and sign of the directed edge explicit. -/
theorem directPhaseComponent_basisLine {K : Fin n → Fin n → ℝ} {i j : Fin n}
    (hij : i ≠ j) (t : ℝ) :
    directPhaseComponent K i (t • EuclideanSpace.single j (1 : ℝ)) = K i j * Real.sin t := by
  classical
  unfold directPhaseComponent
  rw [Finset.sum_eq_single j]
  · simp [hij]
  · intro k _ hkj
    simp [hkj, hij]
  · simp

/-- The cross derivative of the directed `i ← j` phase component at zero is `K i j`.
The factor is `cos 0 = 1`, not a phase at which cosine vanishes. -/
theorem directPhaseComponent_basisLine_hasDerivAt {K : Fin n → Fin n → ℝ}
    {i j : Fin n} (hij : i ≠ j) :
    HasDerivAt
      (fun t : ℝ => directPhaseComponent K i (t • EuclideanSpace.single j (1 : ℝ)))
      (K i j) 0 := by
  convert (Real.hasDerivAt_sin 0).const_mul (K i j) using 1
  · funext t
    exact directPhaseComponent_basisLine hij t
  · simp

/-- **NO-POTENTIAL THEOREM.**  For a distinct directed pair with `K i j ≠ K j i`, the exact
direct phase field cannot be the negative gradient of a globally C² scalar potential.

The potential hypothesis is expressed by its first derivative `Φ'`: on every coordinate basis
vector it equals minus the corresponding direct-flow component.  `hΦ1` and `hΦ2` are the genuine
C² witnesses needed by Mathlib's `second_derivative_symmetric`; mixed-partial symmetry is derived,
not assumed. -/
theorem directNonreciprocalFlow_no_scalarPotential
    (K : Fin n → Fin n → ℝ) (i j : Fin n) (hij : i ≠ j) (hasym : K i j ≠ K j i) :
    ¬ ∃ (Φ : EuclideanSpace ℝ (Fin n) → ℝ)
        (Φ' : EuclideanSpace ℝ (Fin n) → EuclideanSpace ℝ (Fin n) →L[ℝ] ℝ)
        (Φ'' : EuclideanSpace ℝ (Fin n) →L[ℝ]
          EuclideanSpace ℝ (Fin n) →L[ℝ] ℝ),
      (∀ φ, HasFDerivAt Φ (Φ' φ) φ) ∧
      HasFDerivAt Φ' Φ'' 0 ∧
      (∀ (φ : EuclideanSpace ℝ (Fin n)) (k : Fin n),
        Φ' φ (EuclideanSpace.single k (1 : ℝ)) = -directPhaseComponent K k φ) := by
  rintro ⟨Φ, Φ', Φ'', hΦ1, hΦ2, hpotential⟩
  let ei : EuclideanSpace ℝ (Fin n) := EuclideanSpace.single i (1 : ℝ)
  let ej : EuclideanSpace ℝ (Fin n) := EuclideanSpace.single j (1 : ℝ)
  have hline_i : HasDerivAt (fun t : ℝ => t • ei) ei 0 := by
    simpa using (hasDerivAt_id (x := (0 : ℝ))).smul_const ei
  have hline_j : HasDerivAt (fun t : ℝ => t • ej) ej 0 := by
    simpa using (hasDerivAt_id (x := (0 : ℝ))).smul_const ej
  have happly_i : HasFDerivAt (fun φ => Φ' φ ei) (Φ''.flip ei) 0 := by
    simpa using hΦ2.clm_apply (hasFDerivAt_const (x := (0 : EuclideanSpace ℝ (Fin n))) ei)
  have happly_j : HasFDerivAt (fun φ => Φ' φ ej) (Φ''.flip ej) 0 := by
    simpa using hΦ2.clm_apply (hasFDerivAt_const (x := (0 : EuclideanSpace ℝ (Fin n))) ej)
  have hmixed_ij_raw : HasDerivAt (fun t : ℝ => Φ' (t • ej) ei) (Φ'' ej ei) 0 := by
    simpa [Function.comp_def] using
      HasFDerivAt.comp_hasDerivAt_of_eq (x := (0 : ℝ))
        (f := fun t : ℝ => t • ej) happly_i hline_j (by simp)
  have hmixed_ji_raw : HasDerivAt (fun t : ℝ => Φ' (t • ei) ej) (Φ'' ei ej) 0 := by
    simpa [Function.comp_def] using
      HasFDerivAt.comp_hasDerivAt_of_eq (x := (0 : ℝ))
        (f := fun t : ℝ => t • ei) happly_j hline_i (by simp)
  have hmixed_ij : Φ'' ej ei = -(K i j) := by
    have hleft : HasDerivAt
        (fun t : ℝ => -directPhaseComponent K i (t • EuclideanSpace.single j (1 : ℝ)))
        (Φ'' ej ei) 0 := by
      simpa [ei, ej, hpotential] using hmixed_ij_raw
    exact hleft.unique (directPhaseComponent_basisLine_hasDerivAt hij).neg
  have hmixed_ji : Φ'' ei ej = -(K j i) := by
    have hleft : HasDerivAt
        (fun t : ℝ => -directPhaseComponent K j (t • EuclideanSpace.single i (1 : ℝ)))
        (Φ'' ei ej) 0 := by
      simpa [ei, ej, hpotential] using hmixed_ji_raw
    exact hleft.unique (directPhaseComponent_basisLine_hasDerivAt hij.symm).neg
  have hsym : Φ'' ej ei = Φ'' ei ej := second_derivative_symmetric hΦ1 hΦ2 ej ei
  apply hasym
  linarith

def node_directPhaseComponent_basisLine_hasDerivAt : NodeMeta :=
  { decl := ``directPhaseComponent_basisLine_hasDerivAt, rung := 0, kind := .proven, root := .unrooted,
    title := "DIRECT PHASE FIELD CROSS-PARTIAL: at the explicit zero phase, the i←j component differentiated along basis j is K_ij because cos(0)=1; orientation and sign are visible",
    paper := "BIPARTITE_NONRECIPROCITY_2026-07-08.md §3; LMFORMAL-0003" }

def node_directNonreciprocalFlow_no_scalarPotential : NodeMeta :=
  { decl := ``directNonreciprocalFlow_no_scalarPotential, rung := 0, kind := .proven, root := .unrooted,
    title := "DIRECT NONRECIPROCAL FLOW OBSTRUCTION: if one distinct pair has K_ij≠K_ji, the directly postulated finite phase field F_i=Σ_j K_ij sin(φ_j−φ_i) is not −∇Φ for any global C² scalar Φ; explicit cross partials at zero contradict Clairaut; no routing, Lyapunov, stability, EP, or capability claim",
    paper := "BIPARTITE_NONRECIPROCITY_2026-07-08.md §3; LMFORMAL-0003" }

def node_directNonreciprocalFlow_symPart_eq_neg_half_kuramotoGrad : NodeMeta :=
  { decl := ``directNonreciprocalFlow_symPart_eq_neg_half_kuramotoGrad,
    rung := 0, kind := .proven, root := .rooted,
    title := "SYMMETRIC DIRECT-FLOW FACTOR: the directly postulated flow generated by K⁺ is exactly (−1/2)·kuramotoGrad(K); the theorem statement exposes both the orientation sign and the factor two, without a stability or capability claim",
    paper := "LMFORMAL-0007" }

def node_directNonreciprocalFlow_eq_neg_half_kuramotoGrad_add_antisym : NodeMeta :=
  { decl := ``directNonreciprocalFlow_eq_neg_half_kuramotoGrad_add_antisym,
    rung := 0, kind := .proven, root := .rooted,
    title := "DIRECT FLOW EXACT SPLIT: F_direct(K) = (−1/2)·kuramotoGrad(K) + F_direct(K⁻) for every finite K and phase state; algebra only—no residual nonzero, boundedness, routing, EP, recurrence, work, or Living-Mind credit",
    paper := "LMFORMAL-0007" }

def node_directNonreciprocalFlow_two_site_witness : NodeMeta :=
  { decl := ``directNonreciprocalFlow_two_site_witness, rung := 0, kind := .proven, root := .rooted,
    title := "TWO-SITE SPLIT WITNESS: K₀₁=2 at phases (0,π/2) gives direct field 2e₀, negative-half-gradient e₀−e₁, and antisymmetric residual e₀+e₁; a finite sign/factor/orientation check, not a dynamics claim",
    paper := "LMFORMAL-0007" }


/-- Instantaneous power injected into the Kuramoto energy gradient by the
antisymmetric residual of the directly postulated phase flow. -/
noncomputable def nonreciprocalResidualPower
    (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n)) : ℝ :=
  ⟪kuramotoGrad K φ, directNonreciprocalFlow (antisymPart K) φ⟫_ℝ

/-- Exact energy-rate decomposition for the direct nonreciprocal phase field. -/
theorem kuramotoGrad_inner_directNonreciprocalFlow
    (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n)) :
    ⟪kuramotoGrad K φ, directNonreciprocalFlow K φ⟫_ℝ =
      (-1 / 2 : ℝ) * ‖kuramotoGrad K φ‖ ^ 2 + nonreciprocalResidualPower K φ := by
  rw [directNonreciprocalFlow_eq_neg_half_kuramotoGrad_add_antisym]
  simp only [inner_add_right, real_inner_smul_right, real_inner_self_eq_norm_sq]
  rfl

/-- Along a trajectory following the direct field, the energy derivative is
the dissipative symmetric contribution plus the antisymmetric residual power. -/
theorem kuramotoEnergy_directNonreciprocalFlow_hasDerivAt
    (K : Fin n → Fin n → ℝ) (traj : ℝ → EuclideanSpace ℝ (Fin n)) (t : ℝ)
    (htraj : HasDerivAt traj (directNonreciprocalFlow K (traj t)) t) :
    HasDerivAt (fun s => kuramotoEnergy K (traj s))
      ((-1 / 2 : ℝ) * ‖kuramotoGrad K (traj t)‖ ^ 2 +
        nonreciprocalResidualPower K (traj t)) t := by
  have h := (kuramoto_hasGradientAt K (traj t)).hasFDerivAt.comp_hasDerivAt t htraj
  rw [show (toDual ℝ (EuclideanSpace ℝ (Fin n)) (kuramotoGrad K (traj t)))
      (directNonreciprocalFlow K (traj t)) =
        ⟪kuramotoGrad K (traj t), directNonreciprocalFlow K (traj t)⟫_ℝ by
      rw [toDual_apply_apply]] at h
  rwa [kuramotoGrad_inner_directNonreciprocalFlow] at h

/-- The direct flow is instantaneously non-increasing in the Kuramoto energy
exactly when residual power does not exceed the half-gradient threshold. -/
theorem directNonreciprocalFlow_nonpositive_iff
    (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n)) :
    ⟪kuramotoGrad K φ, directNonreciprocalFlow K φ⟫_ℝ ≤ 0 ↔
      nonreciprocalResidualPower K φ ≤ (1 / 2 : ℝ) * ‖kuramotoGrad K φ‖ ^ 2 := by
  rw [kuramotoGrad_inner_directNonreciprocalFlow]
  constructor <;> intro h <;> linarith

/-- Residual power above the half-gradient threshold forces instantaneous
energy ascent. -/
theorem directNonreciprocalFlow_strict_ascent
    (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n))
    (h : (1 / 2 : ℝ) * ‖kuramotoGrad K φ‖ ^ 2 <
      nonreciprocalResidualPower K φ) :
    0 < ⟪kuramotoGrad K φ, directNonreciprocalFlow K φ⟫_ℝ := by
  rw [kuramotoGrad_inner_directNonreciprocalFlow]
  linarith

/-- Trajectory-facing form of the exact threshold.  This is an instantaneous
derivative statement at `t`, not a claim of sustained ascent or descent. -/
theorem kuramotoEnergy_directNonreciprocalFlow_deriv_nonpos_iff
    (K : Fin n → Fin n → ℝ) (traj : ℝ → EuclideanSpace ℝ (Fin n)) (t : ℝ)
    (htraj : HasDerivAt traj (directNonreciprocalFlow K (traj t)) t) :
    deriv (fun s => kuramotoEnergy K (traj s)) t ≤ 0 ↔
      nonreciprocalResidualPower K (traj t) ≤
        (1 / 2 : ℝ) * ‖kuramotoGrad K (traj t)‖ ^ 2 := by
  rw [(kuramotoEnergy_directNonreciprocalFlow_hasDerivAt K traj t htraj).deriv]
  constructor <;> intro h <;> linarith

/-- Excess residual power gives a strictly positive instantaneous energy
derivative along the exact direct field. -/
theorem kuramotoEnergy_directNonreciprocalFlow_deriv_pos
    (K : Fin n → Fin n → ℝ) (traj : ℝ → EuclideanSpace ℝ (Fin n)) (t : ℝ)
    (htraj : HasDerivAt traj (directNonreciprocalFlow K (traj t)) t)
    (hpower : (1 / 2 : ℝ) * ‖kuramotoGrad K (traj t)‖ ^ 2 <
      nonreciprocalResidualPower K (traj t)) :
    0 < deriv (fun s => kuramotoEnergy K (traj s)) t := by
  rw [(kuramotoEnergy_directNonreciprocalFlow_hasDerivAt K traj t htraj).deriv]
  linarith

noncomputable def nonreciprocalPowerWitnessK : Fin 4 → Fin 4 → ℝ :=
  fun i j =>
    if i = 0 ∧ j = 2 then 2
    else if i = 0 ∧ j = 3 then 2
    else if i = 2 ∧ j = 1 then 1
    else 0

private noncomputable def nonreciprocalPowerVec4
    (a b c d : ℝ) : EuclideanSpace ℝ (Fin 4) :=
  WithLp.toLp 2 (![a, b, c, d] : Fin 4 → ℝ)

@[simp] private theorem nonreciprocalPowerVec4_apply_zero (a b c d : ℝ) :
    nonreciprocalPowerVec4 a b c d 0 = a := rfl
@[simp] private theorem nonreciprocalPowerVec4_apply_one (a b c d : ℝ) :
    nonreciprocalPowerVec4 a b c d 1 = b := rfl
@[simp] private theorem nonreciprocalPowerVec4_apply_two (a b c d : ℝ) :
    nonreciprocalPowerVec4 a b c d 2 = c := rfl
@[simp] private theorem nonreciprocalPowerVec4_apply_three (a b c d : ℝ) :
    nonreciprocalPowerVec4 a b c d 3 = d := rfl

noncomputable def nonreciprocalPowerWitnessPhi : EuclideanSpace ℝ (Fin 4) :=
  nonreciprocalPowerVec4 (Real.pi / 2) (3 * Real.pi / 2) Real.pi 0

private theorem sin_three_pi_div_two : Real.sin (3 * Real.pi / 2) = -1 := by
  rw [show 3 * Real.pi / 2 = Real.pi + Real.pi / 2 by ring, Real.sin_add]
  simp

theorem nonreciprocalPowerWitnessK_nonnegative (i j : Fin 4) :
    0 ≤ nonreciprocalPowerWitnessK i j := by
  simp only [nonreciprocalPowerWitnessK]
  split_ifs <;> norm_num

theorem nonreciprocalPowerWitness_grad :
    kuramotoGrad nonreciprocalPowerWitnessK nonreciprocalPowerWitnessPhi =
      nonreciprocalPowerVec4 0 1 1 (-2) := by
  ext i
  fin_cases i
  all_goals simp [kuramotoGrad_apply_eq_direct_pair_sum, nonreciprocalPowerWitnessK,
    nonreciprocalPowerWitnessPhi, nonreciprocalPowerVec4, Fin.sum_univ_four,
    sin_three_pi_div_two]
  all_goals norm_num

theorem nonreciprocalPowerWitness_direct :
    directNonreciprocalFlow nonreciprocalPowerWitnessK nonreciprocalPowerWitnessPhi =
      nonreciprocalPowerVec4 0 0 1 0 := by
  ext i
  fin_cases i <;>
    simp [directNonreciprocalFlow, directPhaseComponent, nonreciprocalPowerWitnessK,
      nonreciprocalPowerWitnessPhi, nonreciprocalPowerVec4, Fin.sum_univ_four,
      sin_three_pi_div_two]

theorem nonreciprocalPowerWitness_residual :
    directNonreciprocalFlow (antisymPart nonreciprocalPowerWitnessK)
      nonreciprocalPowerWitnessPhi =
      nonreciprocalPowerVec4 0 (1 / 2) (3 / 2) (-1) := by
  have hsplit := directNonreciprocalFlow_eq_neg_half_kuramotoGrad_add_antisym
    nonreciprocalPowerWitnessK nonreciprocalPowerWitnessPhi
  rw [nonreciprocalPowerWitness_grad, nonreciprocalPowerWitness_direct] at hsplit
  calc
    directNonreciprocalFlow (antisymPart nonreciprocalPowerWitnessK)
        nonreciprocalPowerWitnessPhi =
        nonreciprocalPowerVec4 0 0 1 0 -
          (-1 / 2 : ℝ) • nonreciprocalPowerVec4 0 1 1 (-2) := by
      apply (eq_sub_iff_add_eq).2
      rw [add_comm]
      exact hsplit.symm
    _ = nonreciprocalPowerVec4 0 (1 / 2) (3 / 2) (-1) := by
      ext i
      fin_cases i <;> norm_num [nonreciprocalPowerVec4]

theorem nonreciprocalPowerWitness_grad_norm_sq :
    ‖kuramotoGrad nonreciprocalPowerWitnessK nonreciprocalPowerWitnessPhi‖ ^ 2 = 6 := by
  rw [nonreciprocalPowerWitness_grad, ← real_inner_self_eq_norm_sq]
  rw [PiLp.inner_apply, Fin.sum_univ_four]
  change 0 * 0 + 1 * 1 + 1 * 1 + (-2) * (-2) = (6 : ℝ)
  norm_num

theorem nonreciprocalPowerWitness_residualPower :
    nonreciprocalResidualPower nonreciprocalPowerWitnessK
      nonreciprocalPowerWitnessPhi = 4 := by
  rw [nonreciprocalResidualPower, nonreciprocalPowerWitness_grad,
    nonreciprocalPowerWitness_residual]
  rw [PiLp.inner_apply, Fin.sum_univ_four]
  simp [RCLike.inner_apply]
  norm_num

theorem nonreciprocalPowerWitness_rate :
    ⟪kuramotoGrad nonreciprocalPowerWitnessK nonreciprocalPowerWitnessPhi,
      directNonreciprocalFlow nonreciprocalPowerWitnessK
        nonreciprocalPowerWitnessPhi⟫_ℝ = 1 := by
  rw [nonreciprocalPowerWitness_grad, nonreciprocalPowerWitness_direct]
  rw [PiLp.inner_apply, Fin.sum_univ_four]
  simp [RCLike.inner_apply]

/-- The nonnegative four-site witness is an actual directional-derivative
example: along the tangent line generated by its direct field, the Kuramoto
energy derivative at zero is exactly `1`. -/
theorem nonreciprocalPowerWitness_energy_hasDerivAt :
    HasDerivAt
      (fun t : ℝ => kuramotoEnergy nonreciprocalPowerWitnessK
        (nonreciprocalPowerWitnessPhi +
          t • directNonreciprocalFlow nonreciprocalPowerWitnessK
            nonreciprocalPowerWitnessPhi))
      1 0 := by
  let traj : ℝ → EuclideanSpace ℝ (Fin 4) := fun t =>
    nonreciprocalPowerWitnessPhi +
      t • directNonreciprocalFlow nonreciprocalPowerWitnessK
        nonreciprocalPowerWitnessPhi
  have htraj : HasDerivAt traj
      (directNonreciprocalFlow nonreciprocalPowerWitnessK (traj 0)) 0 := by
    convert
      (hasDerivAt_const (x := (0 : ℝ)) nonreciprocalPowerWitnessPhi).add
        ((hasDerivAt_id (x := (0 : ℝ))).smul_const
          (directNonreciprocalFlow nonreciprocalPowerWitnessK
            nonreciprocalPowerWitnessPhi)) using 1
    all_goals simp [traj]
  have hrate := kuramotoEnergy_directNonreciprocalFlow_hasDerivAt
    nonreciprocalPowerWitnessK traj 0 htraj
  have hzero : traj 0 = nonreciprocalPowerWitnessPhi := by simp [traj]
  rw [hzero, nonreciprocalPowerWitness_grad_norm_sq,
    nonreciprocalPowerWitness_residualPower] at hrate
  norm_num at hrate
  simpa [traj] using hrate

def node_kuramotoGrad_inner_directNonreciprocalFlow : NodeMeta :=
  { decl := ``kuramotoGrad_inner_directNonreciprocalFlow, rung := 0, kind := .proven, root := .rooted,
    title := "DIRECT-FLOW POWER BALANCE: ⟨∇H,F_direct⟩ = (−1/2)·‖∇H‖² + ⟨∇H,F_antisym⟩ exactly; instantaneous algebra only—no Lyapunov, recurrence, routing, memory, or capability claim",
    paper := "LMFORMAL-0008" }

def node_kuramotoEnergy_directNonreciprocalFlow_hasDerivAt : NodeMeta :=
  { decl := ``kuramotoEnergy_directNonreciprocalFlow_hasDerivAt,
    rung := 0, kind := .proven, root := .rooted,
    title := "DIRECT-FLOW ENERGY RATE: a differentiable trajectory with φ̇=F_direct has dH/dt=(−1/2)‖∇H‖²+residualPower at the stated time",
    paper := "LMFORMAL-0008" }

def node_kuramotoEnergy_directNonreciprocalFlow_deriv_nonpos_iff : NodeMeta :=
  { decl := ``kuramotoEnergy_directNonreciprocalFlow_deriv_nonpos_iff,
    rung := 0, kind := .proven, root := .rooted,
    title := "DIRECT-FLOW INSTANTANEOUS THRESHOLD: dH/dt≤0 iff antisymmetric residual power is at most (1/2)‖∇H‖²; no sustained-dynamics conclusion",
    paper := "LMFORMAL-0008" }

def node_nonreciprocalPowerWitness_energy_hasDerivAt : NodeMeta :=
  { decl := ``nonreciprocalPowerWitness_energy_hasDerivAt,
    rung := 0, kind := .proven, root := .rooted,
    title := "NONRECIPROCAL POWER NONVACUITY: an explicit four-site nonnegative K has ‖∇H‖²=6, residualPower=4, and directional derivative dH/dt=1>0; local witness only",
    paper := "LMFORMAL-0008" }

/-! ### Gain-controlled residual power.

The scalar `gain` below scales only the accepted antisymmetric residual.  The reciprocal
coefficient remains exactly `-1/2`, so unit gain mechanically recovers the already-certified
direct field.  Every result in this section is pointwise or an instantaneous derivative at one
time.  No result supplies a gain-selection law, a global safe gain, sustained dynamics, useful
work, routing, learning, or Living-Mind capability.
-/

/-- Gain changes only the accepted antisymmetric residual; the reciprocal dissipative
coefficient remains exactly minus one half. -/
noncomputable def gainControlledNonreciprocalFlow
    (gain : ℝ) (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n)) :
    EuclideanSpace ℝ (Fin n) :=
  (-1 / 2 : ℝ) • kuramotoGrad K φ +
    gain • directNonreciprocalFlow (antisymPart K) φ

/-- Unit gain is definitionally the accepted direct-flow split. -/
theorem gainControlledNonreciprocalFlow_one
    (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n)) :
    gainControlledNonreciprocalFlow 1 K φ = directNonreciprocalFlow K φ := by
  rw [gainControlledNonreciprocalFlow, one_smul]
  exact (directNonreciprocalFlow_eq_neg_half_kuramotoGrad_add_antisym K φ).symm

/-- Exact pointwise energy-rate pairing for arbitrary real gain. -/
theorem kuramotoGrad_inner_gainControlledNonreciprocalFlow
    (gain : ℝ) (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n)) :
    ⟪kuramotoGrad K φ, gainControlledNonreciprocalFlow gain K φ⟫_ℝ =
      (-1 / 2 : ℝ) * ‖kuramotoGrad K φ‖ ^ 2 +
        gain * nonreciprocalResidualPower K φ := by
  rw [gainControlledNonreciprocalFlow]
  simp only [inner_add_right, real_inner_smul_right, real_inner_self_eq_norm_sq]
  rfl

/-- Trajectory-facing exact energy rate at the stated time. -/
theorem kuramotoEnergy_gainControlledNonreciprocalFlow_hasDerivAt
    (gain : ℝ) (K : Fin n → Fin n → ℝ)
    (traj : ℝ → EuclideanSpace ℝ (Fin n)) (t : ℝ)
    (htraj : HasDerivAt traj (gainControlledNonreciprocalFlow gain K (traj t)) t) :
    HasDerivAt (fun s => kuramotoEnergy K (traj s))
      ((-1 / 2 : ℝ) * ‖kuramotoGrad K (traj t)‖ ^ 2 +
        gain * nonreciprocalResidualPower K (traj t)) t := by
  have h := (kuramoto_hasGradientAt K (traj t)).hasFDerivAt.comp_hasDerivAt t htraj
  rw [show (toDual ℝ (EuclideanSpace ℝ (Fin n)) (kuramotoGrad K (traj t)))
      (gainControlledNonreciprocalFlow gain K (traj t)) =
        ⟪kuramotoGrad K (traj t), gainControlledNonreciprocalFlow gain K (traj t)⟫_ℝ by
      rw [toDual_apply_apply]] at h
  rwa [kuramotoGrad_inner_gainControlledNonreciprocalFlow] at h

/-- Total, division-free nonpositive-rate criterion. -/
theorem gainControlledNonreciprocalFlow_nonpositive_iff
    (gain : ℝ) (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n)) :
    ⟪kuramotoGrad K φ, gainControlledNonreciprocalFlow gain K φ⟫_ℝ ≤ 0 ↔
      gain * nonreciprocalResidualPower K φ ≤
        (1 / 2 : ℝ) * ‖kuramotoGrad K φ‖ ^ 2 := by
  rw [kuramotoGrad_inner_gainControlledNonreciprocalFlow]
  constructor <;> intro h <;> linarith

/-- The same total criterion for the actual derivative of a matching trajectory. -/
theorem kuramotoEnergy_gainControlledNonreciprocalFlow_deriv_nonpos_iff
    (gain : ℝ) (K : Fin n → Fin n → ℝ)
    (traj : ℝ → EuclideanSpace ℝ (Fin n)) (t : ℝ)
    (htraj : HasDerivAt traj (gainControlledNonreciprocalFlow gain K (traj t)) t) :
    deriv (fun s => kuramotoEnergy K (traj s)) t ≤ 0 ↔
      gain * nonreciprocalResidualPower K (traj t) ≤
        (1 / 2 : ℝ) * ‖kuramotoGrad K (traj t)‖ ^ 2 := by
  rw [(kuramotoEnergy_gainControlledNonreciprocalFlow_hasDerivAt
    gain K traj t htraj).deriv]
  constructor <;> intro h <;> linarith

/-- Zero residual power is nonpositive for every real gain. -/
theorem gainControlledNonreciprocalFlow_nonpositive_of_residualPower_eq_zero
    (gain : ℝ) (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n))
    (hP : nonreciprocalResidualPower K φ = 0) :
    ⟪kuramotoGrad K φ, gainControlledNonreciprocalFlow gain K φ⟫_ℝ ≤ 0 := by
  apply (gainControlledNonreciprocalFlow_nonpositive_iff gain K φ).2
  rw [hP, mul_zero]
  positivity

/-- Nonpositive residual power is nonpositive for every nonnegative gain.  The gain premise is
load-bearing: a negative gain reverses the sign of a negative residual power. -/
theorem gainControlledNonreciprocalFlow_nonpositive_of_residualPower_nonpos
    (gain : ℝ) (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n))
    (hgain : 0 ≤ gain) (hP : nonreciprocalResidualPower K φ ≤ 0) :
    ⟪kuramotoGrad K φ, gainControlledNonreciprocalFlow gain K φ⟫_ℝ ≤ 0 := by
  apply (gainControlledNonreciprocalFlow_nonpositive_iff gain K φ).2
  exact (mul_nonpos_of_nonneg_of_nonpos hgain hP).trans (by positivity)

/-- With positive residual power, division is sound and gives the exact gain threshold for an
arbitrary real gain. -/
theorem gainControlledNonreciprocalFlow_nonpositive_iff_gain_le
    (gain : ℝ) (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n))
    (hP : 0 < nonreciprocalResidualPower K φ) :
    ⟪kuramotoGrad K φ, gainControlledNonreciprocalFlow gain K φ⟫_ℝ ≤ 0 ↔
      gain ≤ ((1 / 2 : ℝ) * ‖kuramotoGrad K φ‖ ^ 2) /
        nonreciprocalResidualPower K φ := by
  rw [gainControlledNonreciprocalFlow_nonpositive_iff]
  exact (le_div_iff₀ hP).symm

/-- Positive-denominator threshold corollary.  This is a pointwise sufficient condition, not a
global gain-selection rule or controller interval. -/
theorem gainControlledNonreciprocalFlow_nonpositive_of_gain_le
    (gain : ℝ) (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n))
    (hP : 0 < nonreciprocalResidualPower K φ)
    (hgain : gain ≤ ((1 / 2 : ℝ) * ‖kuramotoGrad K φ‖ ^ 2) /
      nonreciprocalResidualPower K φ) :
    ⟪kuramotoGrad K φ, gainControlledNonreciprocalFlow gain K φ⟫_ℝ ≤ 0 :=
  (gainControlledNonreciprocalFlow_nonpositive_iff_gain_le gain K φ hP).2 hgain

/-- Gain-weighted residual work is bounded instantaneously by Cauchy--Schwarz. -/
theorem abs_gain_mul_nonreciprocalResidualPower_le
    (gain : ℝ) (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n)) :
    |gain * nonreciprocalResidualPower K φ| ≤
      |gain| * ‖kuramotoGrad K φ‖ *
        ‖directNonreciprocalFlow (antisymPart K) φ‖ := by
  rw [abs_mul]
  rw [mul_assoc]
  apply mul_le_mul_of_nonneg_left _ (abs_nonneg gain)
  exact abs_real_inner_le_norm _ _

/-- The accepted four-site control resolves the gain law to `-3 + 4 * gain`. -/
theorem nonreciprocalPowerWitness_gainControlled_rate (gain : ℝ) :
    ⟪kuramotoGrad nonreciprocalPowerWitnessK nonreciprocalPowerWitnessPhi,
      gainControlledNonreciprocalFlow gain nonreciprocalPowerWitnessK
        nonreciprocalPowerWitnessPhi⟫_ℝ = -3 + 4 * gain := by
  rw [kuramotoGrad_inner_gainControlledNonreciprocalFlow,
    nonreciprocalPowerWitness_grad_norm_sq,
    nonreciprocalPowerWitness_residualPower]
  ring

/-- The unit-gain witness still ascends, so reversing the threshold is false. -/
theorem nonreciprocalPowerWitness_gain_one_not_nonpositive :
    ¬ ⟪kuramotoGrad nonreciprocalPowerWitnessK nonreciprocalPowerWitnessPhi,
      gainControlledNonreciprocalFlow 1 nonreciprocalPowerWitnessK
        nonreciprocalPowerWitnessPhi⟫_ℝ ≤ 0 := by
  rw [nonreciprocalPowerWitness_gainControlled_rate]
  norm_num

def node_gainControlledNonreciprocalFlow_one : NodeMeta :=
  { decl := ``gainControlledNonreciprocalFlow_one, rung := 0, kind := .proven, root := .unrooted,
    title := "GAIN-CONTROLLED UNIT SEAM: gain=1 recovers the accepted direct nonreciprocal field exactly because gain scales only its antisymmetric residual",
    paper := "LMFORMAL-0018" }

def node_kuramotoGrad_inner_gainControlledNonreciprocalFlow : NodeMeta :=
  { decl := ``kuramotoGrad_inner_gainControlledNonreciprocalFlow,
    rung := 0, kind := .proven, root := .rooted,
    title := "GAIN-CONTROLLED POINTWISE POWER: ⟨∇H,F_gain⟩=(−1/2)‖∇H‖²+gain·residualPower exactly; instantaneous identity only",
    paper := "LMFORMAL-0018" }

def node_kuramotoEnergy_gainControlledNonreciprocalFlow_hasDerivAt : NodeMeta :=
  { decl := ``kuramotoEnergy_gainControlledNonreciprocalFlow_hasDerivAt,
    rung := 0, kind := .proven, root := .rooted,
    title := "GAIN-CONTROLLED ENERGY RATE: a differentiable trajectory matching the declared field has the exact pointwise energy derivative; no sustained-dynamics claim",
    paper := "LMFORMAL-0018" }

def node_gainControlledNonreciprocalFlow_nonpositive_iff : NodeMeta :=
  { decl := ``gainControlledNonreciprocalFlow_nonpositive_iff,
    rung := 0, kind := .proven, root := .rooted,
    title := "TOTAL GAIN THRESHOLD: instantaneous rate≤0 iff gain·residualPower≤(1/2)‖∇H‖², without division or a hidden sign case",
    paper := "LMFORMAL-0018" }

def node_kuramotoEnergy_gainControlledNonreciprocalFlow_deriv_nonpos_iff : NodeMeta :=
  { decl := ``kuramotoEnergy_gainControlledNonreciprocalFlow_deriv_nonpos_iff,
    rung := 0, kind := .proven, root := .rooted,
    title := "TRAJECTORY GAIN THRESHOLD: the actual instantaneous derivative obeys the same total division-free criterion under the explicit velocity hypothesis",
    paper := "LMFORMAL-0018" }

def node_gainControlledNonreciprocalFlow_nonpositive_of_residualPower_eq_zero : NodeMeta :=
  { decl := ``gainControlledNonreciprocalFlow_nonpositive_of_residualPower_eq_zero,
    rung := 0, kind := .proven, root := .rooted,
    title := "ZERO-POWER CASE: zero antisymmetric residual power gives a nonpositive instantaneous rate for every real gain",
    paper := "LMFORMAL-0018" }

def node_gainControlledNonreciprocalFlow_nonpositive_of_residualPower_nonpos : NodeMeta :=
  { decl := ``gainControlledNonreciprocalFlow_nonpositive_of_residualPower_nonpos,
    rung := 0, kind := .proven, root := .rooted,
    title := "NONPOSITIVE-POWER CASE: residualPower≤0 gives a nonpositive instantaneous rate when gain≥0; the gain sign premise is explicit and load-bearing",
    paper := "LMFORMAL-0018" }

def node_gainControlledNonreciprocalFlow_nonpositive_iff_gain_le : NodeMeta :=
  { decl := ``gainControlledNonreciprocalFlow_nonpositive_iff_gain_le,
    rung := 0, kind := .proven, root := .rooted,
    title := "POSITIVE-POWER DIVISION THRESHOLD: for residualPower>0 and arbitrary real gain, rate≤0 iff gain≤((1/2)‖∇H‖²)/residualPower",
    paper := "LMFORMAL-0018" }

def node_gainControlledNonreciprocalFlow_nonpositive_of_gain_le : NodeMeta :=
  { decl := ``gainControlledNonreciprocalFlow_nonpositive_of_gain_le,
    rung := 0, kind := .proven, root := .rooted,
    title := "POSITIVE-POWER POINTWISE SUFFICIENCY: the explicit positive-denominator threshold implies nonpositive instantaneous rate; not a global controller",
    paper := "LMFORMAL-0018" }

def node_abs_gain_mul_nonreciprocalResidualPower_le : NodeMeta :=
  { decl := ``abs_gain_mul_nonreciprocalResidualPower_le,
    rung := 0, kind := .proven, root := .rooted,
    title := "INSTANTANEOUS RESIDUAL WORK BOUND: |gain·P| is bounded by |gain| times the gradient and antisymmetric-residual norms via Cauchy--Schwarz",
    paper := "LMFORMAL-0018" }

def node_nonreciprocalPowerWitness_gainControlled_rate : NodeMeta :=
  { decl := ``nonreciprocalPowerWitness_gainControlled_rate,
    rung := 0, kind := .proven, root := .rooted,
    title := "FOUR-SITE GAIN WITNESS: the accepted finite state has exact instantaneous rate −3+4·gain; local sign/factor/orientation control only",
    paper := "LMFORMAL-0018" }

def node_nonreciprocalPowerWitness_gain_one_not_nonpositive : NodeMeta :=
  { decl := ``nonreciprocalPowerWitness_gain_one_not_nonpositive,
    rung := 0, kind := .proven, root := .rooted,
    title := "UNIT-GAIN ASCENT CONTROL: the accepted four-site witness has positive instantaneous rate at gain=1, refuting a reversed threshold",
    paper := "LMFORMAL-0018" }

end Foundation.Rung0
