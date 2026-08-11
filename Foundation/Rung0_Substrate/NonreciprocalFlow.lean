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
  { decl := ``directPhaseComponent_basisLine_hasDerivAt, rung := 0, kind := .proven,
    title := "DIRECT PHASE FIELD CROSS-PARTIAL: at the explicit zero phase, the i←j component differentiated along basis j is K_ij because cos(0)=1; orientation and sign are visible",
    paper := "BIPARTITE_NONRECIPROCITY_2026-07-08.md §3; LMFORMAL-0003" }

def node_directNonreciprocalFlow_no_scalarPotential : NodeMeta :=
  { decl := ``directNonreciprocalFlow_no_scalarPotential, rung := 0, kind := .proven,
    title := "DIRECT NONRECIPROCAL FLOW OBSTRUCTION: if one distinct pair has K_ij≠K_ji, the directly postulated finite phase field F_i=Σ_j K_ij sin(φ_j−φ_i) is not −∇Φ for any global C² scalar Φ; explicit cross partials at zero contradict Clairaut; no routing, Lyapunov, stability, EP, or capability claim",
    paper := "BIPARTITE_NONRECIPROCITY_2026-07-08.md §3; LMFORMAL-0003" }

end Foundation.Rung0
