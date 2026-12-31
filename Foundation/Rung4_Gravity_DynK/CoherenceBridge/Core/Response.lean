/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.Response`
- Milestone: `CB-001` (Spatial vs uniform response slope & CLR low-pass gain)
- Track / Clearinghouse Tier: `Core` (Mode B trunk-intake candidate)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/Response.lean`, sha256 `5239e868e7416eede914c65fff074f2a8e8e02853b4a44b8df9771b1107b4855`)
- Declarations: `7` public + `1` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
Coherence bridge, first response study. Imports the Rung 2.5 Foundation sources.

Two distinctions matter. An equilibrium value of the Jordan coefficient does not
specify how it changes during a disturbance. The single-bond alignment equation
does specify an infinitesimal transfer function once the alignment is prescribed.
No identification of a wave speed, a determinant, or a force with F is assumed.
-/
import Foundation.Rung2_Matter_3D.AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff
import Foundation.Rung2_Matter_3D.Curved5DDWFDiscretePQQualityAndDerivedSubstrateBridge
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.Response

open Foundation.Bessel (R0 I0_pos I1_pos)
open Foundation.Rung0 (capital)
open Foundation.Rung0.CliffordMotherPrimitive (R_U1_eq_R0)
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec)
open Foundation.Rung2.Curved5DDWFDiscretePQQualityAndDerivedSubstrateBridge
  (derivedAlphaF derivedAlphaF_pos derivedFJordan hasDerivAt_capital_R0)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1 alignedCliffordCLR_U1_one_eq)
open Foundation.Rung2.AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff
  (R_U1_deriv R_U1_deriv_bounds living_equilibrium_strictly_contractive_u1_su2)

noncomputable section

private lemma response_pos {K : ℝ} (hk : 0 < K) : 0 < R0 K :=
  div_pos (I1_pos K hk) (I0_pos K)

/-! ## What the background leaves free -/

/-- Witness family only. The positive coefficient multiplying the actual
coherence capital agrees with Module 73 at the background. The exponential
factor is an additional constitutive choice away from that point. -/
def extension (S : SubstrateSpec) (b K : ℝ) : ℝ :=
  1 + derivedAlphaF S * capital (R0 K) K * Real.exp (b * (K - S.K_4D))

/-- Every requested local slope is compatible with one background value
and F > 1 on the entire positive half-line. The exponential factor in
`extension` must be allowed to vary for this conclusion. -/
theorem arbitrary_slope (S : SubstrateSpec) (d : ℝ) :
    ∃ b : ℝ, extension S b S.K_4D = derivedFJordan S ∧
      (∀ K > 0, 1 < extension S b K) ∧ HasDerivAt (extension S b) d S.K_4D := by
  let f := fun K => derivedAlphaF S * capital (R0 K) K
  let p := derivedAlphaF S * (S.K_4D * (1 - R0 S.K_4D ^ 2))
  have hf : HasDerivAt f p S.K_4D :=
    (hasDerivAt_capital_R0 S.h_K4_pos.ne').const_mul (derivedAlphaF S)
  have hpos : 0 < f S.K_4D := mul_pos (derivedAlphaF_pos S) S.capital_4D_pos.1
  let b := (d - p) / f S.K_4D
  refine ⟨b, by simp [extension, derivedFJordan], ?_, ?_⟩
  · intro K hK
    exact lt_add_of_pos_right _ (mul_pos
      (mul_pos (derivedAlphaF_pos S) (mul_pos (response_pos hK) hK)) (Real.exp_pos _))
  · have he : HasDerivAt (fun K => Real.exp (b * (K - S.K_4D))) b S.K_4D := by
      simpa using ((((hasDerivAt_id' S.K_4D).sub_const S.K_4D).const_mul b).exp)
    have hd := (hf.mul he).const_add 1
    have hb : f S.K_4D * b = d - p := mul_div_cancel₀ _ hpos.ne'
    simp only [sub_self, mul_zero, Real.exp_zero, mul_one, hb, add_sub_cancel] at hd
    exact hd

/-- The alignment step is one-sided at full lock. This is the new
instantaneous drift at the old fixed point, before K relaxes. -/
theorem step_drift (S : SubstrateSpec) {c : ℝ} (hc : c < 1) :
    alignedCliffordCLR_U1 S.η S.r_4D c S.K_4D = S.η * R0 S.K_4D * (c - 1) ∧
    alignedCliffordCLR_U1 S.η S.r_4D c S.K_4D < 0 := by
  have h := (alignedCliffordCLR_U1_one_eq S.η S.r_4D S.K_4D).2.trans S.h_clr_4D
  have he : alignedCliffordCLR_U1 S.η S.r_4D c S.K_4D = S.η * R0 S.K_4D * (c - 1) := by
    unfold alignedCliffordCLR_U1 at h ⊢
    rw [R_U1_eq_R0] at h ⊢
    linarith
  exact ⟨he, he.symm ▸ mul_neg_of_pos_of_neg (mul_pos S.h_η_pos (response_pos S.h_K4_pos))
    (sub_neg.mpr hc)⟩

/-- The same CLR trajectory at step onset admits opposite nonzero time
derivatives of two readouts. This holds for any actual trajectory with the
stated right derivative and does not assert that either readout is physical. -/
theorem opposite_step_responses (S : SubstrateSpec) {c : ℝ} (hc : c < 1)
    {K : ℝ → ℝ} (h0 : K 0 = S.K_4D)
    (hk : HasDerivWithinAt K (alignedCliffordCLR_U1 S.η S.r_4D c S.K_4D)
      (Set.Ici 0) 0) :
    ∃ b₁ b₂ v : ℝ, 0 < v ∧
      extension S b₁ (K 0) = derivedFJordan S ∧
      extension S b₂ (K 0) = derivedFJordan S ∧
      (∀ k > 0, 1 < extension S b₁ k ∧ 1 < extension S b₂ k) ∧
      HasDerivWithinAt (extension S b₁ ∘ K) v (Set.Ici 0) 0 ∧
      HasDerivWithinAt (extension S b₂ ∘ K) (-v) (Set.Ici 0) 0 := by
  obtain ⟨b₁, he₁, hp₁, hd₁⟩ := arbitrary_slope S (-1)
  obtain ⟨b₂, he₂, hp₂, hd₂⟩ := arbitrary_slope S 1
  exact ⟨b₁, b₂, -alignedCliffordCLR_U1 S.η S.r_4D c S.K_4D,
    neg_pos.mpr (step_drift S hc).2, h0 ▸ he₁, h0 ▸ he₂, fun k h => ⟨hp₁ k h, hp₂ k h⟩,
    by simpa using hd₁.comp_hasDerivWithinAt_of_eq 0 hk h0.symm,
    by simpa using hd₂.comp_hasDerivWithinAt_of_eq 0 hk h0.symm⟩

/-! ## Driven local response -/

/-- Decay rate from the actual Jacobian, in the time units of η. -/
def rate (η r c K : ℝ) : ℝ := -deriv (alignedCliffordCLR_U1 η r c) K

/-- Along any differentiable perturbation of K and c by a common
infinitesimal parameter, differentiate the nonlinear CLR drift itself.
This proves the local variational RHS, without assuming a wave equation. -/
theorem drift_variation {η r c k : ℝ}
    (hη : 0 < η) (hr : 0 < r) (hc : 0 < c) (hk : 0 < k)
    (he : alignedCliffordCLR_U1 η r c k = 0)
    {K C : ℝ → ℝ} {x u : ℝ} (hk0 : K 0 = k) (hc0 : C 0 = c)
    (hK : HasDerivAt K x 0) (hC : HasDerivAt C u 0) :
    0 < rate η r c k ∧
    HasDerivAt (fun ε => alignedCliffordCLR_U1 η r (C ε) (K ε))
      (-rate η r c k * x + η * R0 k * u) 0 := by
  have hj := (living_equilibrium_strictly_contractive_u1_su2 hη hr hc hk).1 he
  unfold rate
  rw [hj.1.deriv]
  refine ⟨neg_pos.mpr hj.2, ?_⟩
  have hd := (R_U1_deriv_bounds hk).1.comp_of_eq 0 hK hk0.symm
  have ht := ((hC.mul hd).sub ((hK.const_mul 2).div_const r)).const_mul η
  unfold alignedCliffordCLR_U1
  convert ht using 1
  simp only [Function.comp_apply, hk0, hc0, R_U1_eq_R0]
  ring

/-- In-phase and quadrature coefficients for a unit cosine drive of
the linearized equation. -/
def inPhase (g b ω : ℝ) : ℝ := b * g / (g ^ 2 + ω ^ 2)
def quadrature (g b ω : ℝ) : ℝ := b * ω / (g ^ 2 + ω ^ 2)
def harmonic (g b ω t : ℝ) : ℝ :=
  inPhase g b ω * Real.cos (ω * t) + quadrature g b ω * Real.sin (ω * t)
def gainSq (g b ω : ℝ) : ℝ := inPhase g b ω ^ 2 + quadrature g b ω ^ 2

theorem harmonic_solution {g : ℝ} (hg : 0 < g) (b ω t : ℝ) :
    HasDerivAt (harmonic g b ω)
      (-g * harmonic g b ω t + b * Real.cos (ω * t)) t := by
  have hω : HasDerivAt (fun x => ω * x) ω t := by
    simpa using (hasDerivAt_id' t).const_mul ω
  have h := (hω.cos.const_mul (inPhase g b ω)).add (hω.sin.const_mul (quadrature g b ω))
  unfold harmonic
  convert h using 1
  have hp : 0 < g ^ 2 + ω ^ 2 := by positivity
  unfold inPhase quadrature
  field_simp
  ring

/-- Every solution of the linearized harmonic problem differs from
the particular solution by a purely decaying transient. -/
theorem transient {g : ℝ} (hg : 0 < g) {b ω : ℝ} {X : ℝ → ℝ}
    (hX : ∀ t, HasDerivAt X (-g * X t + b * Real.cos (ω * t)) t) (t : ℝ) :
    X t - harmonic g b ω t = (X 0 - harmonic g b ω 0) * Real.exp (-(g * t)) := by
  let W := fun s => (X s - harmonic g b ω s) * Real.exp (g * s)
  have hW (s : ℝ) : HasDerivAt W 0 s := by
    have hd := ((hX s).sub (harmonic_solution hg b ω s)).mul
      ((hasDerivAt_id' s).const_mul g).exp
    unfold W
    convert hd using 1
    rw [Pi.sub_apply]
    ring
  have eq := is_const_of_deriv_eq_zero (fun s => (hW s).differentiableAt)
    (fun s => (hW s).deriv) t 0
  simp only [W, mul_zero, Real.exp_zero, mul_one] at eq
  rw [Real.exp_neg, ← div_eq_mul_inv, eq_div_iff (Real.exp_pos _).ne']
  exact eq

/-- Only the scalar alignment channel is tested. A cosine is a direction
of differentiation around an interior alignment for a realizable two-sided
drive. A full-lock background requires a one-sided or biased drive.
Other coupled degrees of freedom can have different spectra. -/
theorem clr_gain_strictly_decreases {η r c k : ℝ}
    (hη : 0 < η) (hr : 0 < r) (hc : 0 < c) (hk : 0 < k)
    (he : alignedCliffordCLR_U1 η r c k = 0) :
    let g := rate η r c k
    let b := η * R0 k
    0 < g ∧ 0 < b ∧
    (∀ ω : ℝ, gainSq g b ω = b ^ 2 / (g ^ 2 + ω ^ 2)) ∧
    StrictAntiOn (gainSq g b) (Set.Ici 0) := by
  intro g b
  have hj := (living_equilibrium_strictly_contractive_u1_su2 hη hr hc hk).1 he
  have hg : 0 < g := by unfold g rate; rw [hj.1.deriv]; exact neg_pos.mpr hj.2
  have hb : 0 < b := mul_pos hη (response_pos hk)
  have hgain (ω : ℝ) : gainSq g b ω = b ^ 2 / (g ^ 2 + ω ^ 2) := by
    have hp : 0 < g ^ 2 + ω ^ 2 := by positivity
    unfold gainSq inPhase quadrature
    field_simp
  refine ⟨hg, hb, hgain, ?_⟩
  intro x hx y _ hxy
  rw [hgain, hgain]
  apply div_lt_div_of_pos_left (sq_pos_of_pos hb) (by positivity)
  exact add_lt_add_right (pow_lt_pow_left₀ hxy hx (by norm_num : 2 ≠ 0)) _

#print axioms arbitrary_slope
#print axioms step_drift
#print axioms opposite_step_responses
#print axioms drift_variation
#print axioms harmonic_solution
#print axioms transient
#print axioms clr_gain_strictly_decreases

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_arbitrary_slope : NodeMeta :=
  { decl := ``arbitrary_slope,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: equilibrium F(K) matching; SCOPE: equilibrium fits cannot fix response sign dF/dK", "PROVENANCE: lock-introduced (CB-001, sha256=5239e868e7416eed)"],
    title := "CB-001 [lock-introduced] — Equilibrium Jordan F leaves response slope free",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Response.lean" }

def node_opposite_step_responses : NodeMeta :=
  { decl := ``opposite_step_responses,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: fixed vs tracking continuation on common background; SCOPE: demonstrates sign indeterminacy", "PROVENANCE: lock-introduced (CB-001, sha256=5239e868e7416eed)"],
    title := "CB-001 [lock-introduced] — Opposite step responses from identical equilibrium",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Response.lean" }

def node_clr_gain_strictly_decreases : NodeMeta :=
  { decl := ``clr_gain_strictly_decreases,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["IMPORTED: Mod92.{R_U1_deriv, R_U1_deriv_bounds, living_equilibrium_strictly_contractive_u1_su2}; SCOPE: no finite-frequency resonance in isolated 1st-order CLR", "PROVENANCE: lock-introduced (CB-001, sha256=5239e868e7416eed)"],
    title := "CB-001 [lock-introduced] — First-order CLR transfer gain is strictly low-pass",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Response.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.Response
