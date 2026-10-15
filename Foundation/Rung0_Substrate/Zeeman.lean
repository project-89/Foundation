/-
Rung 0 (substrate) — THE PHASE-CLAMP / ZEEMAN INPUT CHANNEL: the EP-clean ear that resolves THE FORK.

THE FORK (docs/THE_CHANNEL_2026-07-08.md; docs/DRIVE_MAPS_2026-07-08.md §2.4; docs/THE_EAR_2026-07-08.md
§2.2). The engine injects the token drive as a per-site NATURAL FREQUENCY `ω` (organism.rs:272,
`omega[i]=drive[i]`), i.e. the tilt energy `−∑ᵢ ωᵢ θᵢ`. That tilt is CEI-2-automatic (its mixed Hessian
block is `H_FS = I`, so it drives EVERY mode of `H_FF`, including the softest — the separation-amplified
direction), BUT it is NOT EP-clean: `−∑ωᵢθᵢ` is LINEAR in the angle, hence multivalued on the torus and
UNBOUNDED BELOW on the cover, so `kuramoto_bddBelow` FAILS for it — no Gibbs equilibrium, EP's premise
gone (`THE_EAR §2.2`). The EP-clean alternative — an off-diagonal coupling — was feared to miss the soft
modes. This file lands the RESOLUTION: the PHASE-CLAMP / ZEEMAN field

    E_in(θ) = − ∑ᵢ hᵢ · cos(θᵢ − φᵢ)         (couple site i to a CLAMPED reference oscillator at φᵢ)

is a genuine, PERIODIC, BOUNDED-BELOW energy (so EP applies), AND — because it is a sum of cosines with
EXACTLY the shape of the substrate — every substrate lemma covers it verbatim.

WHAT LANDS HERE (kernel-clean, blessed three, no sorry):
  • `zeemanEnergy_bddBelow`   — E_in ≥ −∑|hᵢ| (the STRONGEST target). Same proof as `kuramoto_bddBelow`,
      single-index: `cos ≤ 1 ⇒ hᵢcos ≤ |hᵢ|`. This is EXACTLY the step the ω-tilt's LINEAR term `ωᵢθᵢ`
      cannot take (there is no `abs_id_le_one`; `id : ℝ→ℝ` is unbounded above). Periodicity restores the
      bound; that is the whole (i).
  • `drivenEnergy_bddBelow`   — the DRIVEN total `kuramotoEnergy K + zeemanEnergy h φ ≥ −∑|Kᵢⱼ| −∑|hᵢ|`
      stays bounded below, so the settle/Gibbs machinery (`kuramoto_binding_omegaLimit_subset_critical`,
      `finiteTempEP`) transfers to the phase-clamped substrate — unlike the ω-tilt.
  • `zeeman_hasGradientAt`    — the Zeeman force field `(∇E_in)ₖ = hₖ sin(θₖ − φₖ)`: a DIAGONAL per-site
      field (the k-th force depends only on site k's phase and reference). This diagonality IS the crux of
      (iii): `H_FS` for the phase-clamp is DIAGONAL in the site basis, `H_FS = diag(∂force/∂param)` — a
      full-rank (generic) diagonal, NOT the identity. It drives every mode whose soft eigenvector has
      support where the diagonal is nonzero (see the doc's soft-mode analysis; combining the h- and
      φ-channels the per-site drive is unit-norm `sin²+cos²=1`, so no site is ever blind).
  • `zeeman_ear_mag_hasDerivAt`/`zeemanEarMagEP`   — (ii), MAGNITUDE channel: hᵢ enters the per-state
      energy AFFINELY (`u = u₀ + (h−h₀)·w`, `w = cos(θᵢ−φᵢ)/K_T`), so it is EP-trained by the IDENTICAL
      rule as a Mouth/substrate bond (mirrors `Mouth.lean:81,92`).
  • `zeeman_ear_phase_hasDerivAt`/`zeemanEarPhaseEP`  — (ii), PHASE channel: φᵢ enters through the cosine,
      `∂_φ u = (hᵢ/K_T)·sin(θᵢ−φᵢ)` (the QUADRATURE torque), non-affine but still one-line differentiable,
      so `finiteTempEP` trains φᵢ too (the δ-precedent, `docs/DELTA_QUESTION_2026-07-08.md`: a phase inside
      a cosine IS EP-trainable). So BOTH hᵢ and φᵢ of the ear are EP-clean.

CONSEQUENCE (the fork dissolves): the phase-clamp ear is BOTH EP-clean (this file) AND soft-mode-driving
(diagonal-but-generically-full-rank `H_FS`, `zeeman_hasGradientAt` + the doc). The engine simply has the
WRONG input channel (ω instead of a clamped-reference cosine) — a fixable defect, not a wall. HONEST
residual: the phase-clamp's `H_FS` is a state-dependent DIAGONAL, not the ω-tilt's pristine `H_FS = I`, so
soft-mode driving is "automatic" only in the combined (h,φ) sense and uniform only near the deep-locked
operating point (there `H_FS^φ = −h·cos(ψ) → −h·I`). See docs/THE_CHANNEL_2026-07-08.md §(iii)–(iv).

ANTI-CIRCULARITY: no derived canon VALUE (R₀, 2/π, α, K_BKT, z=4) appears in any hypothesis — every
statement is a structural fact about `cos`/`sin` / sums / free reals, carrying no constant.

HONEST STATUS: `proven` (all recorded nodes kernel-certified, no sorry; basis = the blessed three).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.FiniteTempEP
import Foundation.Rung0_Substrate.Kuramoto

namespace Foundation.Rung0
open Foundation.Meta InnerProductSpace

variable {n : ℕ}

/-! ### (i) THE PHASE-CLAMP / ZEEMAN ENERGY, PERIODIC AND BOUNDED BELOW. -/

/-- The phase-clamp / Zeeman input energy: couple each free site `i` to a CLAMPED reference oscillator
whose phase `φ i` encodes the token, with field strength `h i`:
`E_in(θ) = − ∑ᵢ h i · cos(θ i − φ i)`. A sum of cosines — the exact shape of `kuramotoEnergy`, single
index — hence PERIODIC in every `θ i` and (next lemma) bounded below. Contrast the ω-tilt `−∑ωᵢθᵢ`,
which is LINEAR in the angle, multivalued on the torus, and unbounded below. -/
noncomputable def zeemanEnergy (h φ : Fin n → ℝ) (θ : EuclideanSpace ℝ (Fin n)) : ℝ :=
  - ∑ i : Fin n, h i * Real.cos (θ i - φ i)

/-- **The phase-clamp energy is bounded below, globally: `E_in ≥ −∑ᵢ |h i|`** (from `cos ≤ 1` and
`h i · cos ≤ |h i|`). This is the STRONGEST target of THE CHANNEL: it is `kuramoto_bddBelow`
(`Kuramoto.lean:51`) with a single index, and the ONE step it takes — `Real.abs_cos_le_one` bounding each
term by `|h i|` — is EXACTLY the step the ω-tilt's linear term `ωᵢ θᵢ` CANNOT take (`id : ℝ → ℝ` is
unbounded above; there is no `abs_id_le_one`). Periodicity buys the bound ⇒ a Gibbs equilibrium exists ⇒
`finiteTempEP` applies. This is the whole of (i). -/
theorem zeemanEnergy_bddBelow (h φ : Fin n → ℝ) :
    BddBelow (Set.range (zeemanEnergy h φ)) := by
  refine ⟨- ∑ i : Fin n, |h i|, ?_⟩
  rintro _ ⟨θ, rfl⟩
  show - ∑ i : Fin n, |h i| ≤ zeemanEnergy h φ θ
  rw [zeemanEnergy, neg_le_neg_iff]
  refine Finset.sum_le_sum (fun i _ => ?_)
  calc h i * Real.cos (θ i - φ i)
      ≤ |h i * Real.cos (θ i - φ i)| := le_abs_self _
    _ = |h i| * |Real.cos (θ i - φ i)| := abs_mul _ _
    _ ≤ |h i| * 1 := mul_le_mul_of_nonneg_left (Real.abs_cos_le_one _) (abs_nonneg _)
    _ = |h i| := mul_one _

/-- Generic utility: the range of a POINTWISE SUM of two functions to `ℝ` is bounded below whenever each
summand's range is (`f ≥ a`, `g ≥ b` ⇒ `f + g ≥ a + b`). Used to bound the DRIVEN total energy. -/
theorem bddBelow_range_add {α : Type*} (f g : α → ℝ)
    (hf : BddBelow (Set.range f)) (hg : BddBelow (Set.range g)) :
    BddBelow (Set.range (fun x => f x + g x)) := by
  obtain ⟨a, ha⟩ := hf
  obtain ⟨b, hb⟩ := hg
  refine ⟨a + b, ?_⟩
  rintro _ ⟨x, rfl⟩
  exact add_le_add (ha ⟨x, rfl⟩) (hb ⟨x, rfl⟩)

/-- **The DRIVEN total energy stays bounded below**: `kuramotoEnergy K + zeemanEnergy h φ ≥ −∑|K| − ∑|h|`.
So the phase-clamped substrate keeps EVERYTHING the pure substrate had — the LaSalle/binding convergence
(`kuramoto_binding_omegaLimit_subset_critical`, which needs `hbdd`) and the Gibbs equilibrium that grounds
`finiteTempEP`. This is precisely what the ω-tilt DESTROYS (`kuramoto_bddBelow` fails for `−∑ωᵢθᵢ`), and
what makes the phase-clamp the EP-clean input channel. -/
theorem drivenEnergy_bddBelow (K : Fin n → Fin n → ℝ) (h φ : Fin n → ℝ) :
    BddBelow (Set.range (fun θ : EuclideanSpace ℝ (Fin n) =>
      kuramotoEnergy K θ + zeemanEnergy h φ θ)) :=
  bddBelow_range_add _ _ (kuramoto_bddBelow K) (zeemanEnergy_bddBelow h φ)

/-! ### (iii) THE ZEEMAN FORCE FIELD IS DIAGONAL — the crux of soft-mode driving. -/

/-- The Zeeman gradient field, in vector (Riesz) form: `∇E_in(θ) = ∑ᵢ h i · sin(θ i − φ i) · eᵢ`.
Coordinate-wise `(∇E_in)ₖ = h k · sin(θ k − φ k)` — a DIAGONAL per-site field: the force on site `k`
depends only on site `k`'s own phase and its own clamped reference. This diagonality is the crux of (iii):
the mixed Hessian block `H_FS = ∂(force)/∂(drive param)` of the phase-clamp is DIAGONAL in the site basis,
NOT the ω-tilt's identity — a generically full-rank diagonal that drives every mode with soft-eigenvector
support (see docs/THE_CHANNEL_2026-07-08.md §iii). -/
noncomputable def zeemanGrad (h φ : Fin n → ℝ) (θ : EuclideanSpace ℝ (Fin n)) :
    EuclideanSpace ℝ (Fin n) :=
  ∑ i : Fin n, (h i * Real.sin (θ i - φ i)) • EuclideanSpace.single i (1 : ℝ)

open InnerProductSpace in
/-- **The phase-clamp energy has gradient `zeemanGrad` at every point.** Kernel-certified via the same
`HasFDerivAt` combinator chain as `kuramoto_hasGradientAt` (`PiLp.hasFDerivAt_apply → .sub_const → .cos →
.const_smul → .sum`) plus the Riesz identification `toDual(eᵢ) = projᵢ`. The gradient is DIAGONAL (single
`single i`, no `eᵢ − eⱼ`): the input map couples to each free coordinate through its own site alone. -/
theorem zeeman_hasGradientAt (h φ : Fin n → ℝ) (θ : EuclideanSpace ℝ (Fin n)) :
    HasGradientAt (zeemanEnergy h φ) (zeemanGrad h φ θ) θ := by
  rw [hasGradientAt_iff_hasFDerivAt]
  have hbuild : HasFDerivAt (zeemanEnergy h φ)
      (-(∑ i : Fin n,
          (h i) • ((-Real.sin (θ i - φ i)) •
            (EuclideanSpace.proj i : StrongDual ℝ (EuclideanSpace ℝ (Fin n)))))) θ := by
    apply HasFDerivAt.neg
    refine HasFDerivAt.fun_sum (fun i _ => ?_)
    exact ((((PiLp.hasFDerivAt_apply (𝕜 := ℝ) (f := θ) (i := i)).sub_const (φ i)).cos).const_smul (h i))
  have heq : (toDual ℝ (EuclideanSpace ℝ (Fin n))) (zeemanGrad h φ θ)
      = -(∑ i : Fin n,
          (h i) • ((-Real.sin (θ i - φ i)) •
            (EuclideanSpace.proj i : StrongDual ℝ (EuclideanSpace ℝ (Fin n))))) := by
    ext w
    simp only [zeemanGrad, toDual_apply_apply, sum_inner, real_inner_smul_left,
      EuclideanSpace.inner_single_left, map_one, one_mul, ContinuousLinearMap.neg_apply,
      ContinuousLinearMap.coe_sum', Finset.sum_apply, ContinuousLinearMap.smul_apply,
      EuclideanSpace.coe_proj, smul_eq_mul]
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    ring
  rw [heq]; exact hbuild

/-! ### (ii) THE EAR IS EP-CLEAN — BOTH the field strength hᵢ AND the reference phase φᵢ. -/

/-- **THE MAGNITUDE-CHANNEL `hu` DISCHARGE.** The field strength `h` enters the joint per-state energy
AFFINELY: `u h c = u₀ c + (h − h₀)·w c` (with `w c = ∂_h u = cos(θᵢ(c) − φᵢ)/K_T` for the Zeeman bond, but
ANY real `w` — the discharge is `w`-agnostic). Then `∂_h u = w`, a one-line affine derivative. Mirror of
`Mouth.lean:81` for the INPUT (ear) side. -/
theorem zeeman_ear_mag_hasDerivAt {JointCfg : Type*} (u₀ w : JointCfg → ℝ) (h₀ : ℝ) (c : JointCfg) :
    HasDerivAt (fun hh => u₀ c + (hh - h₀) * w c) (w c) h₀ := by
  have h : HasDerivAt (fun hh : ℝ => (hh - h₀) * w c) (w c) h₀ := by
    simpa using ((hasDerivAt_id h₀).sub_const h₀).mul_const (w c)
  exact h.const_add (u₀ c)

/-- **THE MAGNITUDE FIELD IS EP-TRAINABLE (`hu` AUTO-DISCHARGED).** For an affine-in-`h` Zeeman bond
`u h c = u₀ c + (h − h₀)·w c`, the finite-temperature EP identity holds with `∂_h u = w`:
`∂_h ⟨L⟩_free = −∂_λ|₀ ⟨w⟩_nudged`. The ear's field strength is trained by the two-phase contrast of local
thermal averages of `w` — the IDENTICAL rule as a Mouth output bond (`Mouth.lean:92`) or a substrate
bond. No new theorem, no new axiom. -/
theorem zeemanEarMagEP {JointCfg : Type*} [Fintype JointCfg] [Nonempty JointCfg]
    (β : ℝ) (u₀ w L : JointCfg → ℝ) (h₀ : ℝ) :
    HasDerivAt (fun hh => gibbsMeanOf β (fun c => u₀ c + (hh - h₀) * w c) L)
      (-(deriv (fun lam => gibbsMeanOf β (fun c => u₀ c - lam * L c) w) 0)) h₀ := by
  have h := finiteTempEP β (fun hh c => u₀ c + (hh - h₀) * w c) w L h₀
    (fun c => zeeman_ear_mag_hasDerivAt u₀ w h₀ c)
  simpa only [sub_self, zero_mul, add_zero] using h

/-- **THE PHASE-CHANNEL `hu` DISCHARGE.** The reference phase `φ` enters the joint energy through the
COSINE: `u φ c = u₀ c + Jc c · cos(yc c − φ)` (with `Jc c = hᵢ/K_T`, `yc c = θᵢ(c)`). Then
`∂_φ u = Jc c · sin(yc c − φ)` — the QUADRATURE torque, non-affine but still one-line differentiable. The
δ-precedent (`docs/DELTA_QUESTION_2026-07-08.md`): a phase inside a cosine has a perfectly good, generically
nonzero derivative, so it is NOT outside EP. -/
theorem zeeman_ear_phase_hasDerivAt {JointCfg : Type*} (u₀ Jc yc : JointCfg → ℝ) (φ₀ : ℝ) (c : JointCfg) :
    HasDerivAt (fun φ => u₀ c + Jc c * Real.cos (yc c - φ)) (Jc c * Real.sin (yc c - φ₀)) φ₀ := by
  have hx : HasDerivAt (fun φ : ℝ => yc c - φ) (-1) φ₀ := by
    simpa using (hasDerivAt_id φ₀).const_sub (yc c)
  have hco : HasDerivAt (fun φ : ℝ => Real.cos (yc c - φ)) (Real.sin (yc c - φ₀)) φ₀ := by
    simpa using hx.cos
  exact (hco.const_mul (Jc c)).const_add (u₀ c)

/-- **THE REFERENCE PHASE IS EP-TRAINABLE (`hu` AUTO-DISCHARGED).** A free instantiation of `finiteTempEP`
at the trained parameter `φ` (the clamped reference / token code), with `∂_φ u = Jc·sin(yc − φ)` supplied
by `zeeman_ear_phase_hasDerivAt`: `∂_φ ⟨L⟩_free = −∂_λ|₀ ⟨Jc·sin(yc − φ)⟩_nudged`. So the phase channel of
the ear — the part that CARRIES the encoded meaning — is trained by the SAME two-phase contrast as the
magnitude. BOTH hᵢ and φᵢ are EP-clean: the whole phase-clamp input is one learning law (this closes (ii)
and refutes "a phase inside a cosine is outside EP"). -/
theorem zeemanEarPhaseEP {JointCfg : Type*} [Fintype JointCfg] [Nonempty JointCfg]
    (β : ℝ) (u₀ Jc yc L : JointCfg → ℝ) (φ₀ : ℝ) :
    HasDerivAt (fun φ => gibbsMeanOf β (fun c => u₀ c + Jc c * Real.cos (yc c - φ)) L)
      (-(deriv (fun lam => gibbsMeanOf β (fun c => (u₀ c + Jc c * Real.cos (yc c - φ₀)) - lam * L c)
            (fun c => Jc c * Real.sin (yc c - φ₀))) 0)) φ₀ :=
  finiteTempEP β (fun φ c => u₀ c + Jc c * Real.cos (yc c - φ))
    (fun c => Jc c * Real.sin (yc c - φ₀)) L φ₀ (fun c => zeeman_ear_phase_hasDerivAt u₀ Jc yc φ₀ c)

/-! ### Node records — the phase-clamp / Zeeman input channel, Rung 0. -/

/-- (i): the phase-clamp energy is bounded below (the strongest target). -/
def node_zeemanEnergy_bddBelow : NodeMeta :=
  { decl := ``zeemanEnergy_bddBelow, rung := 0, kind := .proven, root := .unrooted,
    title := "PHASE-CLAMP/ZEEMAN energy bounded below E_in = −∑ hᵢ cos(θᵢ−φᵢ) ≥ −∑|hᵢ| (Real.abs_cos_le_one, the exact step the ω-tilt's LINEAR term ωᵢθᵢ cannot take — no abs_id_le_one). Periodicity ⇒ bounded ⇒ Gibbs ⇒ EP applies; the EP-clean input channel that dissolves THE FORK",
    paper := "docs/THE_CHANNEL_2026-07-08.md §(i); mirrors Kuramoto.lean:51 kuramoto_bddBelow single-index; contrast THE_EAR §2.2 (ω-tilt fails bddBelow)" }

/-- (i): the DRIVEN total (substrate + phase-clamp) stays bounded below. -/
def node_drivenEnergy_bddBelow : NodeMeta :=
  { decl := ``drivenEnergy_bddBelow, rung := 0, kind := .proven, root := .rooted,
    title := "DRIVEN total bounded below: kuramotoEnergy K + zeemanEnergy h φ ≥ −∑|Kᵢⱼ| −∑|hᵢ| — the phase-clamped substrate KEEPS binding-convergence + Gibbs equilibrium (what the ω-tilt destroys). The EP premise transfers to the driven system",
    paper := "docs/THE_CHANNEL_2026-07-08.md §(i)/(ii); composes kuramoto_bddBelow + zeemanEnergy_bddBelow" }

/-- (iii): the Zeeman force field is DIAGONAL — the H_FS crux. -/
def node_zeeman_hasGradientAt : NodeMeta :=
  { decl := ``zeeman_hasGradientAt, rung := 0, kind := .proven, root := .unrooted,
    title := "PHASE-CLAMP force field (∇E_in)ₖ = hₖ sin(θₖ−φₖ) — DIAGONAL per-site (HasFDerivAt chain + Riesz toDual(eᵢ)=projᵢ, mirror of kuramoto_hasGradientAt). H_FS = ∂(force)/∂(param) is DIAGONAL in the site basis, generically full-rank, NOT the ω-tilt's identity — the crux of soft-mode driving (iii)",
    paper := "docs/THE_CHANNEL_2026-07-08.md §(iii); mirrors Kuramoto.lean:79 kuramoto_hasGradientAt (single single_i, no eᵢ−eⱼ)" }

/-- (ii) magnitude: the field-strength hu discharge (affine). -/
def node_zeeman_ear_mag_hasDerivAt : NodeMeta :=
  { decl := ``zeeman_ear_mag_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "EAR MAGNITUDE hu discharge (CHEAP): field strength h enters the joint energy AFFINELY (u = u₀ + (h−h₀)·w) ⇒ ∂_h u = w, one-line affine derivative; w-agnostic. Mirror of Mouth.lean:81 for the INPUT side",
    paper := "docs/THE_CHANNEL_2026-07-08.md §(ii); mirrors Mouth.lean:81 mouth_bond_hasDerivAt" }

/-- (ii) magnitude: the field strength is EP-trainable (hu auto-discharged). -/
def node_zeemanEarMagEP : NodeMeta :=
  { decl := ``zeemanEarMagEP, rung := 0, kind := .proven, root := .mathematics,
    title := "EAR MAGNITUDE EP-trainable (FREE): for an affine-in-h Zeeman bond, ∂_h⟨L⟩_free = −∂_λ|₀⟨w⟩_nudged — the ear's field strength trained by the SAME two-phase contrast as a Mouth/substrate bond. Composes finiteTempEP + zeeman_ear_mag_hasDerivAt",
    paper := "docs/THE_CHANNEL_2026-07-08.md §(ii); mirrors Mouth.lean:92 mouthCouplingEP_affine" }

/-- (ii) phase: the reference-phase hu discharge (through the cosine). -/
def node_zeeman_ear_phase_hasDerivAt : NodeMeta :=
  { decl := ``zeeman_ear_phase_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "EAR PHASE hu discharge: reference phase φ enters through the cosine (u = u₀ + Jc·cos(yc−φ)) ⇒ ∂_φ u = Jc·sin(yc−φ), the QUADRATURE torque — non-affine but one-line differentiable. The δ-precedent: a phase inside a cosine is NOT outside EP",
    paper := "docs/THE_CHANNEL_2026-07-08.md §(ii); docs/DELTA_QUESTION_2026-07-08.md §3 (mouth_phase_hasDerivAt)" }

/-- (ii) phase: the reference phase is EP-trainable (hu auto-discharged). -/
def node_zeemanEarPhaseEP : NodeMeta :=
  { decl := ``zeemanEarPhaseEP, rung := 0, kind := .proven, root := .mathematics,
    title := "EAR PHASE EP-trainable: finiteTempEP at trained parameter φ (the clamped token code), ∂_φ⟨L⟩_free = −∂_λ|₀⟨Jc·sin(yc−φ)⟩_nudged — the meaning-carrying phase channel trained by the SAME rule as the magnitude. BOTH hᵢ AND φᵢ EP-clean ⇒ the phase-clamp input is ONE learning law (closes (ii))",
    paper := "docs/THE_CHANNEL_2026-07-08.md §(ii); docs/DELTA_QUESTION_2026-07-08.md §3 (mouthPhaseEP); composes finiteTempEP + zeeman_ear_phase_hasDerivAt" }

end Foundation.Rung0
