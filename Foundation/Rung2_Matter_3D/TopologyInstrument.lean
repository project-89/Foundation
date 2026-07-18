/-
Topology-instrument design slice.

This module formalizes only an ideal-real transcription of the trace/atan
expression preserved from the parent Rust source.  It proves that the current
expression has a strictly negative identity floor on the declared degree-four
diamond graph, including globally rotated and a specific pure-gauge identity
fixture.  It does not prove a homotopy degree, π₃ charge, particle identity, or
binary32 conformance.

Exact source custody and the remaining f32 obligations are recorded in
`docs/PHY_TOPOLOGY_INSTRUMENT_SOURCE_MANIFEST_2026-07-18.json` and
`docs/PHY_TOPOLOGY_INSTRUMENT_PREREG_2026-07-18.md`.
-/
import Mathlib
import Foundation.Meta

set_option autoImplicit false

namespace Foundation.Rung2.TopologyInstrument

open Matrix Foundation.Meta

/-- Ideal-real analogue of the Rust denominator cutoff `1e-8f32`. -/
noncomputable def rustDenomCutoff : ℝ := 1 / 100000000

/-- Scalar numerator used by the current Rust atan trace summand. -/
def rustTraceNumer (trA trB trAB : ℝ) : ℝ :=
  trAB - trA * trB + trA + trB - 1

/-- Scalar denominator used by the current Rust atan trace summand. -/
def rustTraceDenom (trA trB trAB : ℝ) : ℝ :=
  1 + trA + trB + trAB

/-- Ideal-real reference for one current Rust neighbor-pair contribution.
This deliberately does not model `f32` rounding. -/
noncomputable def rustAtanSummandRef (trA trB trAB : ℝ) : ℝ :=
  let denom := rustTraceDenom trA trB trAB
  if rustDenomCutoff < |denom| then
    Real.arctan (rustTraceNumer trA trB trAB / denom)
  else
    0

/-- At identity rotations, one pair contributes `arctan (-1/10)`. -/
theorem rustAtanSummandRef_identity :
    rustAtanSummandRef 3 3 3 = Real.arctan ((-1 : ℝ) / 10) := by
  norm_num [rustAtanSummandRef, rustTraceDenom, rustTraceNumer, rustDenomCutoff]

/-- Degree-four identity-site reference: six unordered neighbor pairs, divided by `4π`. -/
noncomputable def degreeFourIdentityLocalRef : ℝ :=
  6 * rustAtanSummandRef 3 3 3 / (4 * Real.pi)

/-- Four outgoing entries generate six unordered index pairs.  This counts
entries, not distinct neighbors or oriented three-cells. -/
theorem degreeFourUnorderedPairCount : Nat.choose 4 2 = 6 := by decide

theorem degreeFourIdentityLocalRef_eq :
    degreeFourIdentityLocalRef =
      6 * Real.arctan ((-1 : ℝ) / 10) / (4 * Real.pi) := by
  rw [degreeFourIdentityLocalRef, rustAtanSummandRef_identity]

/-- The ideal-real current meter fails the degree-four identity null strictly, not just numerically. -/
theorem degreeFourIdentityLocalRef_neg : degreeFourIdentityLocalRef < 0 := by
  rw [degreeFourIdentityLocalRef_eq]
  have hatan : Real.arctan ((-1 : ℝ) / 10) < 0 := by norm_num
  have hnum : 6 * Real.arctan ((-1 : ℝ) / 10) < 0 :=
    mul_neg_of_pos_of_neg (by norm_num) hatan
  have hden : 0 < 4 * Real.pi := mul_pos (by norm_num) Real.pi_pos
  exact div_neg_of_neg_of_pos hnum hden

noncomputable def identityTotalRef (siteCount : ℕ) : ℝ :=
  (siteCount : ℝ) * degreeFourIdentityLocalRef

/-- For every nonempty finite lattice, the ideal-real identity total is strictly negative. -/
theorem identityTotalRef_neg {siteCount : ℕ} (hsite : 0 < siteCount) :
    identityTotalRef siteCount < 0 := by
  exact mul_neg_of_pos_of_neg (Nat.cast_pos.mpr hsite) degreeFourIdentityLocalRef_neg

/-- The Rust diamond builder's declared site-count formula, separated from any physical metric claim. -/
def diamondSiteCount (L : ℕ) : ℕ := 2 * L ^ 3

/-- Closed-form linear/volume scaling of the ideal-real identity bias. -/
theorem identityTotalRef_diamond_eq (L : ℕ) :
    identityTotalRef (diamondSiteCount L) =
      3 * (L : ℝ) ^ 3 * Real.arctan ((-1 : ℝ) / 10) / Real.pi := by
  rw [identityTotalRef, degreeFourIdentityLocalRef_eq]
  simp only [diamondSiteCount, Nat.cast_mul, Nat.cast_ofNat, Nat.cast_pow]
  field_simp [Real.pi_ne_zero]
  ring

/-- Every positive-size declared diamond lattice has a strictly negative identity total. -/
theorem identityTotalRef_diamond_neg {L : ℕ} (hL : 0 < L) :
    identityTotalRef (diamondSiteCount L) < 0 := by
  apply identityTotalRef_neg
  simp [diamondSiteCount, hL]

/-- One combined finite-lattice contract: exact closed form and strict identity-null failure. -/
theorem identityTotalRef_diamond_contract {L : ℕ} (hL : 0 < L) :
    identityTotalRef (diamondSiteCount L) =
        3 * (L : ℝ) ^ 3 * Real.arctan ((-1 : ℝ) / 10) / Real.pi ∧
      identityTotalRef (diamondSiteCount L) < 0 :=
  ⟨identityTotalRef_diamond_eq L, identityTotalRef_diamond_neg hL⟩

abbrev Mat3 := Matrix (Fin 3) (Fin 3) ℝ

/-- Bare relative matrix used before the trace summand. -/
def bareRelative (Ri Rj : Mat3) : Mat3 := Ri.transpose * Rj

/-- Dressed relative matrix used by the current dressed total. -/
def dressedRelative (Ri V Rj : Mat3) : Mat3 := Ri.transpose * V * Rj

/-- Common left multiplication by an orthogonal matrix preserves every bare relative matrix. -/
theorem bareRelative_commonLeft (H Ri Rj : Mat3)
    (hH : H.transpose * H = 1) :
    bareRelative (H * Ri) (H * Rj) = bareRelative Ri Rj := by
  simp only [bareRelative, Matrix.transpose_mul]
  rw [Matrix.mul_assoc]
  rw [← Matrix.mul_assoc H.transpose H Rj, hH, Matrix.one_mul]

/-- With identity gauge links, a globally rotated identity frame field still has identity dressed links. -/
theorem dressedRelative_globalIdentity (H : Mat3)
    (hH : H.transpose * H = 1) :
    dressedRelative H 1 H = 1 := by
  simpa [dressedRelative] using hH

/-- A specific exact pure-gauge construction makes a dressed relative matrix
the identity.  This is an algebraic matrix fact, not a certified local gauge
law for the Rust data structure. -/
theorem dressedRelative_pureGauge (Ri Rj : Mat3)
    (hRi : Ri.transpose * Ri = 1) (hRj : Rj.transpose * Rj = 1) :
    dressedRelative Ri (Ri * Rj.transpose) Rj = 1 := by
  calc
    Ri.transpose * (Ri * Rj.transpose) * Rj =
        (Ri.transpose * Ri) * (Rj.transpose * Rj) := by
      simp only [Matrix.mul_assoc]
    _ = 1 := by rw [hRi, hRj, Matrix.one_mul]

/-- Matrix-level ideal-real summand: traces of `A`, `B`, and the ordered product `A*B`. -/
noncomputable def matrixAtanSummandRef (A B : Mat3) : ℝ :=
  rustAtanSummandRef (trace A) (trace B) (trace (A * B))

theorem matrixAtanSummandRef_one :
    matrixAtanSummandRef 1 1 = Real.arctan ((-1 : ℝ) / 10) := by
  norm_num [matrixAtanSummandRef, Matrix.trace, rustAtanSummandRef_identity]

/-- The globally rotated identity null gives the same nonzero pair bias. -/
theorem globalRotatedIdentity_summand (H : Mat3)
    (hH : H.transpose * H = 1) :
    matrixAtanSummandRef (dressedRelative H 1 H) (dressedRelative H 1 H) =
      Real.arctan ((-1 : ℝ) / 10) := by
  rw [dressedRelative_globalIdentity H hH, matrixAtanSummandRef_one]

/-- The exact pure-gauge identity fixture also exposes the same nonzero pair
bias in the ideal-real transcription. -/
theorem localGaugeEquivalentIdentity_summand (Ri Rj : Mat3)
    (hRi : Ri.transpose * Ri = 1) (hRj : Rj.transpose * Rj = 1) :
    matrixAtanSummandRef
        (dressedRelative Ri (Ri * Rj.transpose) Rj)
        (dressedRelative Ri (Ri * Rj.transpose) Rj) =
      Real.arctan ((-1 : ℝ) / 10) := by
  rw [dressedRelative_pureGauge Ri Rj hRi hRj, matrixAtanSummandRef_one]

/-- Two independently chosen outgoing pure-gauge links both reduce to identity,
so an actual neighbor-pair summand has the same floor. -/
theorem localGaugeEquivalentPair_summand (Ri Rj Rk : Mat3)
    (hRi : Ri.transpose * Ri = 1)
    (hRj : Rj.transpose * Rj = 1)
    (hRk : Rk.transpose * Rk = 1) :
    matrixAtanSummandRef
        (dressedRelative Ri (Ri * Rj.transpose) Rj)
        (dressedRelative Ri (Ri * Rk.transpose) Rk) =
      Real.arctan ((-1 : ℝ) / 10) := by
  rw [dressedRelative_pureGauge Ri Rj hRi hRj,
    dressedRelative_pureGauge Ri Rk hRi hRk, matrixAtanSummandRef_one]

/-- Four raw outgoing entries produce the six explicit unordered index pairs
used by the current dressed Rust loop.  Neighbor matrices may repeat: this is
an entry-multiplicity contract, not a distinct-neighbor theorem. -/
noncomputable def pureGaugeDegreeFourLocalRef
    (Ri R0 R1 R2 R3 : Mat3) : ℝ :=
  let g (Rj : Mat3) := dressedRelative Ri (Ri * Rj.transpose) Rj
  (matrixAtanSummandRef (g R0) (g R1) +
      matrixAtanSummandRef (g R0) (g R2) +
      matrixAtanSummandRef (g R0) (g R3) +
      matrixAtanSummandRef (g R1) (g R2) +
      matrixAtanSummandRef (g R1) (g R3) +
      matrixAtanSummandRef (g R2) (g R3)) /
    (4 * Real.pi)

/-- The four-entry pure-gauge local expression equals the degree-four identity
floor, for four independently selected exact orthogonal neighbor frames. -/
theorem pureGaugeDegreeFourLocalRef_eq (Ri R0 R1 R2 R3 : Mat3)
    (hRi : Ri.transpose * Ri = 1)
    (hR0 : R0.transpose * R0 = 1)
    (hR1 : R1.transpose * R1 = 1)
    (hR2 : R2.transpose * R2 = 1)
    (hR3 : R3.transpose * R3 = 1) :
    pureGaugeDegreeFourLocalRef Ri R0 R1 R2 R3 =
      degreeFourIdentityLocalRef := by
  simp only [pureGaugeDegreeFourLocalRef]
  rw [localGaugeEquivalentPair_summand Ri R0 R1 hRi hR0 hR1,
    localGaugeEquivalentPair_summand Ri R0 R2 hRi hR0 hR2,
    localGaugeEquivalentPair_summand Ri R0 R3 hRi hR0 hR3,
    localGaugeEquivalentPair_summand Ri R1 R2 hRi hR1 hR2,
    localGaugeEquivalentPair_summand Ri R1 R3 hRi hR1 hR3,
    localGaugeEquivalentPair_summand Ri R2 R3 hRi hR2 hR3,
    degreeFourIdentityLocalRef_eq]
  ring

/-- A finite four-entry neighbor schedule.  Repeated targets are allowed so the
definition matches raw Rust edge-entry multiplicity. -/
noncomputable def pureGaugeSiteRef {n : ℕ}
    (R : Fin n → Mat3) (nbr : Fin n → Fin 4 → Fin n) (i : Fin n) : ℝ :=
  pureGaugeDegreeFourLocalRef (R i)
    (R (nbr i 0)) (R (nbr i 1)) (R (nbr i 2)) (R (nbr i 3))

theorem pureGaugeSiteRef_eq {n : ℕ}
    (R : Fin n → Mat3) (nbr : Fin n → Fin 4 → Fin n)
    (hR : ∀ i, (R i).transpose * R i = 1) (i : Fin n) :
    pureGaugeSiteRef R nbr i = degreeFourIdentityLocalRef := by
  exact pureGaugeDegreeFourLocalRef_eq
    (R i) (R (nbr i 0)) (R (nbr i 1)) (R (nbr i 2)) (R (nbr i 3))
    (hR i) (hR (nbr i 0)) (hR (nbr i 1)) (hR (nbr i 2)) (hR (nbr i 3))

/-- Exact-real finite total for the four-entry pure-gauge fixture. -/
noncomputable def pureGaugeFiniteTotalRef {n : ℕ}
    (R : Fin n → Mat3) (nbr : Fin n → Fin 4 → Fin n) : ℝ :=
  ∑ i, pureGaugeSiteRef R nbr i

/-- The composed site/total theorem requested by the design referee. -/
theorem pureGaugeFiniteTotalRef_eq {n : ℕ}
    (R : Fin n → Mat3) (nbr : Fin n → Fin 4 → Fin n)
    (hR : ∀ i, (R i).transpose * R i = 1) :
    pureGaugeFiniteTotalRef R nbr = identityTotalRef n := by
  simp [pureGaugeFiniteTotalRef, pureGaugeSiteRef_eq R nbr hR,
    identityTotalRef]

/-- Degree-four local reference evaluated on a common orthogonal frame and identity gauge links. -/
noncomputable def globalRotatedIdentityLocalRef (H : Mat3) : ℝ :=
  6 * matrixAtanSummandRef (dressedRelative H 1 H) (dressedRelative H 1 H) /
    (4 * Real.pi)

theorem globalRotatedIdentityLocalRef_eq (H : Mat3)
    (hH : H.transpose * H = 1) :
    globalRotatedIdentityLocalRef H = degreeFourIdentityLocalRef := by
  rw [globalRotatedIdentityLocalRef, globalRotatedIdentity_summand H hH,
    degreeFourIdentityLocalRef_eq]

theorem globalRotatedIdentityLocalRef_neg (H : Mat3)
    (hH : H.transpose * H = 1) :
    globalRotatedIdentityLocalRef H < 0 := by
  rw [globalRotatedIdentityLocalRef_eq H hH]
  exact degreeFourIdentityLocalRef_neg

/-- Registry node for the narrow result actually proved here. -/
def node_topology_identity_floor : NodeMeta :=
  { decl := ``identityTotalRef_diamond_contract, rung := 2, kind := .proven,
    title := "Current topology meter ideal-real identity floor is extensive and negative",
    paper := "foundation/docs/PHY_TOPOLOGY_INSTRUMENT_PREREG_2026-07-18.md" }

#print axioms degreeFourIdentityLocalRef_neg
#print axioms identityTotalRef_diamond_eq
#print axioms identityTotalRef_diamond_neg
#print axioms bareRelative_commonLeft
#print axioms globalRotatedIdentity_summand
#print axioms identityTotalRef_diamond_contract
#print axioms globalRotatedIdentityLocalRef_neg
#print axioms dressedRelative_pureGauge
#print axioms localGaugeEquivalentIdentity_summand
#print axioms localGaugeEquivalentPair_summand
#print axioms pureGaugeDegreeFourLocalRef_eq
#print axioms pureGaugeFiniteTotalRef_eq

end Foundation.Rung2.TopologyInstrument
