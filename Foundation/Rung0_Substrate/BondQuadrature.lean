/-
Rung 0 (substrate) — INTAKE CANDIDATE N-QUAD: THE SINGLE-BOND QUADRATURE IDENTITY.

THE STATEMENT. On one frustrated/twisted bond with energy
    `H(K, φ, θᵢ, θⱼ) = − K cos(θᵢ − θⱼ − φ)`,   `D := (θᵢ − θⱼ) − φ`,
the two learning channels are the two QUADRATURES of a single unit bond phasor `B := e^{iD}`:
    `−∂H/∂K = cos D  = Re B`            (the medium / correlation channel — CLR reads this one)
    `−∂H/∂φ = K sin D = K · Im B`       (the current / twist channel — the trace law reads this one)
and the twist-gradient is exactly the antisymmetric two-site projection of the settle FORCE:
    `∂H/∂φ = − ∂H/∂θᵢ|_bond = + ∂H/∂θⱼ|_bond`.

WHY / LOAD-BEARING STEP. `twist_eq_neg_force` — the bond derivative identity `∂H/∂φ = −∂H/∂θᵢ`. This is
the ONE new step the quadrature conjecture rests on: the trace law does NOT differentiate `H` with
respect to `φ`; it differentiates the settle FORCE `g = ∇_θ H` along the coupling, a
velocity-sensitivity. Those two objects are a priori different, and they coincide only THROUGH this
identity. Without it, the identification of the trace's `sin Δ` drive with the twist/current channel is
unjustified. Stated here as a conclusion about the derivative VALUES, forced by uniqueness of the
derivative — so it cannot be satisfied vacuously by a convenient choice of `dφ`, `dθ`.

The TRIVIALITY TRAP is `quadrature_unit_phasor` / the individual derivative computations: writing
`cos D` and `sin D` as `Re`/`Im` of `e^{iD}` is a repackaging of `Complex.exp_mul_I` and proves nothing
about the substrate. They are recorded as the statement of the correspondence, but the content is that
the two DERIVATIVES of the bond energy land in those two slots, and that the φ-slot is the force.

SCOPE — what this node does NOT claim. It is exact PER BOND and AT THE LEADING HARMONIC only. It does
NOT claim the identity survives free-phase averaging over a frustrated multi-bond network (higher
harmonics of the settle can contribute), does NOT establish the CLR drift law `K̇ = η[c·R₀(K) − 2K/r]`
(frozen `CLR.lean` does that separately), and does NOT claim the two quadratures are the Re/Im of one
AMPLITUDE-weighted phasor: the correct object is the UNIT phasor, since the medium quadrature is
amplitude-blind (`∂/∂K` carries no `K`) while the learning quadrature is amplitude-weighted (`∂/∂φ`
carries `K`). That asymmetry is recorded in `quadrature_amplitude_asymmetry`.

Source: `coherence-lattice-compression/docs/analysis/QUADRATURE_CONJECTURE_2026-07-20.md` §1.1–§1.3.
HONEST STATUS: `proven` (kernel-clean, no sorry).
-/

import Mathlib
import Foundation.Meta

namespace Foundation.Rung0

open Foundation.Meta

/-! ### The single twisted bond -/

/-- The twisted / frustrated single-bond energy `H = − K cos(θᵢ − θⱼ − φ)`. -/
noncomputable def bondH (K φ θi θj : ℝ) : ℝ := -K * Real.cos (θi - θj - φ)

/-- The twisted argument `D = (θᵢ − θⱼ) − φ`. -/
noncomputable def bondArg (φ θi θj : ℝ) : ℝ := θi - θj - φ

/-! ### The three partial derivatives -/

/-- **K-channel (medium / correlation).** `∂H/∂K = − cos D`, with NO `K` prefactor. -/
theorem hasDerivAt_bondH_K (K φ θi θj : ℝ) :
    HasDerivAt (fun k => bondH k φ θi θj) (-Real.cos (bondArg φ θi θj)) K := by
  simpa [bondH, bondArg, neg_mul] using ((hasDerivAt_id K).neg.mul_const
    (Real.cos (θi - θj - φ)))

/-- **Twist channel (current).** `∂H/∂φ = − K sin D`, which DOES carry the amplitude `K`. -/
theorem hasDerivAt_bondH_phi (K φ θi θj : ℝ) :
    HasDerivAt (fun p => bondH K p θi θj) (-K * Real.sin (bondArg φ θi θj)) φ := by
  have hu : HasDerivAt (fun p => θi - θj - p) (-1) φ := by
    simpa using (hasDerivAt_id φ).const_sub (θi - θj)
  have := (hu.cos).const_mul (-K)
  simpa [bondH, bondArg, mul_comm, mul_assoc, mul_left_comm] using this

/-- **Settle force (bond contribution).** `∂H/∂θᵢ = + K sin D`. -/
theorem hasDerivAt_bondH_thetaI (K φ θi θj : ℝ) :
    HasDerivAt (fun t => bondH K φ t θj) (K * Real.sin (bondArg φ θi θj)) θi := by
  have hu : HasDerivAt (fun t => t - θj - φ) 1 θi := by
    simpa using ((hasDerivAt_id θi).sub_const θj).sub_const φ
  have := (hu.cos).const_mul (-K)
  simpa [bondH, bondArg, mul_comm, mul_assoc, mul_left_comm] using this

/-! ### THE LOAD-BEARING IDENTITY — twist = −force -/

/-- **THE LOAD-BEARING THEOREM (twist = −force).** For the single bond, the twist-gradient equals minus
the settle-force component: `∂H/∂φ = −∂H/∂θᵢ`. Stated as a conclusion about arbitrary derivative VALUES
`dφ`, `dθ` — they are pinned by uniqueness of the derivative, so the identity cannot be met vacuously.

This is what licenses identifying the trace law's drive (a sensitivity of the FORCE `∇_θ H` along the
coupling) with the twist/current channel `∂H/∂φ`. The two are a priori distinct objects; they coincide
only through this bond identity. -/
theorem twist_eq_neg_force {K φ θi θj dφ dθ : ℝ}
    (hφ : HasDerivAt (fun p => bondH K p θi θj) dφ φ)
    (hθ : HasDerivAt (fun t => bondH K φ t θj) dθ θi) :
    dφ = -dθ := by
  rw [hφ.unique (hasDerivAt_bondH_phi K φ θi θj),
      hθ.unique (hasDerivAt_bondH_thetaI K φ θi θj)]
  ring

/-- **The mirrored leg:** `∂H/∂θⱼ = −∂H/∂θᵢ`, i.e. the force is bond-antisymmetric, so the twist-gradient
is its antisymmetric two-site projection (the NULL-BROADCAST antisymmetry, at the bond level). -/
theorem hasDerivAt_bondH_thetaJ (K φ θi θj : ℝ) :
    HasDerivAt (fun t => bondH K φ θi t) (-(K * Real.sin (bondArg φ θi θj))) θj := by
  have hu : HasDerivAt (fun t => θi - t - φ) (-1) θj := by
    simpa using ((hasDerivAt_const θj θi).sub (hasDerivAt_id θj)).sub_const φ
  have := (hu.cos).const_mul (-K)
  simpa [bondH, bondArg, mul_comm, mul_assoc, mul_left_comm] using this

/-! ### The quadrature correspondence (the repackaging — recorded, NOT the claim) -/

/-- The unit bond phasor `B = e^{iD}`. -/
noncomputable def bondPhasor (φ θi θj : ℝ) : ℂ :=
  Complex.exp ((bondArg φ θi θj : ℂ) * Complex.I)

/-- **The quadrature correspondence (TRIVIALITY TRAP — recorded for the statement, not the content).**
`Re B = cos D` and `Im B = sin D`. This is `Complex.exp_mul_I` and carries no substrate content; the
content is that the two bond-energy DERIVATIVES land in these two slots. -/
theorem quadrature_unit_phasor (φ θi θj : ℝ) :
    (bondPhasor φ θi θj).re = Real.cos (bondArg φ θi θj) ∧
    (bondPhasor φ θi θj).im = Real.sin (bondArg φ θi θj) := by
  constructor <;>
    simp [bondPhasor, Complex.exp_mul_I, Complex.cos_ofReal_re, Complex.sin_ofReal_re]

/-- **The two channels ARE the two quadratures (with the honest amplitude weighting).**
`−∂H/∂K = Re B` (amplitude-blind) and `−∂H/∂φ = K · Im B` (amplitude-weighted). -/
theorem quadrature_channels (K φ θi θj : ℝ) :
    -(-Real.cos (bondArg φ θi θj)) = (bondPhasor φ θi θj).re ∧
    -(-K * Real.sin (bondArg φ θi θj)) = K * (bondPhasor φ θi θj).im := by
  obtain ⟨hre, him⟩ := quadrature_unit_phasor φ θi θj
  constructor
  · rw [hre]; ring
  · rw [him]; ring

/-- **The amplitude asymmetry (honest scope).** The two quadratures are NOT the Re/Im of one single
amplitude-weighted phasor `K e^{iD}`: the K-channel carries no `K`, the φ-channel does. Witnessed at
`K = 2`, `D = 0`, where the K-gradient is `1` but `(K e^{iD}).re = 2`. -/
theorem quadrature_amplitude_asymmetry :
    ∃ K φ θi θj : ℝ, -(-Real.cos (bondArg φ θi θj)) ≠ ((K : ℂ) * bondPhasor φ θi θj).re := by
  refine ⟨2, 0, 0, 0, ?_⟩
  simp [bondPhasor, bondArg]

def node_twist_eq_neg_force : NodeMeta :=
  { decl := ``twist_eq_neg_force, rung := 0, kind := .proven,
    title := "SINGLE-BOND QUADRATURE, load-bearing leg: the twist-gradient IS minus the settle force (∂H/∂φ = −∂H/∂θᵢ) — the identity licensing the trace law's force-sensitivity to be read as the current/twist channel; NOT the Re/Im repackaging of e^{iD}",
    paper := "QUADRATURE_CONJECTURE_2026-07-20.md §1.1-§1.3" }

def node_quadrature_channels : NodeMeta :=
  { decl := ``quadrature_channels, rung := 0, kind := .proven,
    title := "the medium (−∂H/∂K = Re B) and current (−∂H/∂φ = K·Im B) channels are the two quadratures of the UNIT bond phasor B = e^{iD}, with the amplitude weighting stated honestly (see quadrature_amplitude_asymmetry)",
    paper := "QUADRATURE_CONJECTURE_2026-07-20.md §1.2" }

end Foundation.Rung0
