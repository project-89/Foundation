/-
Rung 0 (substrate) — THE COHERENCE-GATED RULE IS THE CYCLE-AVERAGED SPINE CLR; ITS THRESHOLD IS THE CLR RELATION.

`CoherenceGatedPlasticity` (the rule organ's local rule, nursery D18–D19) treats each organ coupling as a phase
oscillator entrained by sleep replay: replayed stimulus b delivers a drive phasor `u_b = e^{iψ_b}` with weight `w_b`;
the coupling locks to `arg Z`, `Z = Σ w_b u_b`, and grows iff the consistency `C = |Z|/W` exceeds `ρ·C_max`
(`drift_pos_iff`). The threshold `ρ` was set to the exact `ρ*` of `ConsistencyThreshold`, a separately derived
controller constant (knob audit S05: "κ_T: CLR-type renormalisation, needs theory").

The spine already has a plastic-coupling law, A_K = the CLR, `Spine.clr η λ Δφ K = η (R₀(K) cos Δφ − 2λK)`. This file
shows the coherence-gated rule IS that law averaged over a replay cycle at the locked phase:

WHAT IS PROVEN (kernel-checked; Mathlib + Spine + Bessel):
* `locked_cos_sum`: at the locked phase `arg Z`, `Σ_b w_b cos(ψ_b − arg Z) = |Z|`.
* `clr_locked_sum` (rooted): `Σ_b w_b · clr η λ (ψ_b − arg Z) K = η (R₀(K) |Z| − 2λK W)`: the weighted spine CLR drift
  of a coupling locked to its replayed drives is the coherence-gated rule's drift with `ρ V = 2λK W / R₀(K)`.
* `clr_locked_pos_iff` (rooted): for `η > 0`, `R₀(K) > 0`, `W > 0`, the averaged CLR grows the coupling iff
  `2λK / R₀(K) < |Z| / W`. So the rule's threshold `ρ·C_max` IS `2λK/R₀(K)`: the CLR's own fixed-point relation
  `R₀(K) C = 2λK` (Spine.clr = 0 at cos Δφ = C), not a separate constant.

SCOPE: cycle-averaged dynamics; the drives are unit phasors (exact votes; `noisy_unanimous_resultant_ge` covers noisy
ones as a lower bound); K is held fixed over the cycle (slow coupling). Which entries carry the rule, and how the body
measures the drives, are not stated.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.CoherenceGatedPlasticity

namespace Foundation.Rung0.SpineCoherenceGate

open Foundation.Rung0 Foundation.Meta

/-- **THE LOCKED PROJECTION.** At the locked phase `arg Z` the weighted cosines of the drive phases sum to `|Z|`. -/
theorem locked_cos_sum {ι : Type*} (s : Finset ι) (w ψ : ι → ℝ) :
    ∑ b ∈ s, w b * Real.cos (ψ b - (∑ b ∈ s, (w b : ℂ) * Complex.exp ((ψ b : ℂ) * Complex.I)).arg)
      = ‖∑ b ∈ s, (w b : ℂ) * Complex.exp ((ψ b : ℂ) * Complex.I)‖ := by
  set Z : ℂ := ∑ b ∈ s, (w b : ℂ) * Complex.exp ((ψ b : ℂ) * Complex.I) with hZ
  have hterm : ∀ b, w b * Real.cos (ψ b - Z.arg)
      = ((w b : ℂ) * Complex.exp ((ψ b : ℂ) * Complex.I) * Complex.exp (-((Z.arg : ℂ) * Complex.I))).re := by
    intro b
    rw [mul_assoc, ← Complex.exp_add,
      show (ψ b : ℂ) * Complex.I + -((Z.arg : ℂ) * Complex.I) = ((ψ b - Z.arg : ℝ) : ℂ) * Complex.I by push_cast; ring,
      Complex.re_ofReal_mul, Complex.exp_ofReal_mul_I_re]
  rw [Finset.sum_congr rfl (fun b _ => hterm b), ← Complex.re_sum, ← Finset.sum_mul, ← hZ]
  have hpolar : Z = (‖Z‖ : ℂ) * Complex.exp ((Z.arg : ℂ) * Complex.I) := (Complex.norm_mul_exp_arg_mul_I Z).symm
  have hone : Complex.exp ((Z.arg : ℂ) * Complex.I) * Complex.exp (-((Z.arg : ℂ) * Complex.I)) = 1 := by
    rw [← Complex.exp_add, add_neg_cancel, Complex.exp_zero]
  calc (Z * Complex.exp (-((Z.arg : ℂ) * Complex.I))).re
      = ((‖Z‖ : ℂ) * Complex.exp ((Z.arg : ℂ) * Complex.I) * Complex.exp (-((Z.arg : ℂ) * Complex.I))).re := by
        rw [← hpolar]
    _ = ‖Z‖ := by rw [mul_assoc, hone, mul_one, Complex.ofReal_re]

/-- **THE COHERENCE-GATED RULE IS THE AVERAGED SPINE CLR.** The weighted spine CLR drift of a coupling locked to its
replayed drives (`Δφ_b = ψ_b − arg Z`) is `η (R₀(K) |Z| − 2λK W)`. -/
theorem clr_locked_sum (η lam K : ℝ) {ι : Type*} (s : Finset ι) (w ψ : ι → ℝ) :
    ∑ b ∈ s, w b * Spine.clr η lam (ψ b - (∑ b ∈ s, (w b : ℂ) * Complex.exp ((ψ b : ℂ) * Complex.I)).arg) K
      = η * (Bessel.R0 K * ‖∑ b ∈ s, (w b : ℂ) * Complex.exp ((ψ b : ℂ) * Complex.I)‖
          - 2 * lam * K * ∑ b ∈ s, w b) := by
  rw [← locked_cos_sum s w ψ]
  unfold Spine.clr
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib, Finset.mul_sum]
  refine Finset.sum_congr rfl (fun b _ => ?_)
  ring

/-- **THE RULE'S THRESHOLD IS THE CLR RELATION.** With `η > 0`, `R₀(K) > 0` and total weight `W > 0`, the averaged
spine CLR grows the coupling iff the consistency `|Z|/W` exceeds `2λK/R₀(K)`: `CoherenceGatedPlasticity`'s `ρ·C_max`
is `2λK/R₀(K)`, the point where `Spine.clr` vanishes at `cos Δφ = C`. -/
theorem clr_locked_pos_iff (η lam K : ℝ) {ι : Type*} (s : Finset ι) (w ψ : ι → ℝ)
    (hη : 0 < η) (hR : 0 < Bessel.R0 K) (hW : 0 < ∑ b ∈ s, w b) :
    0 < ∑ b ∈ s, w b * Spine.clr η lam (ψ b - (∑ b ∈ s, (w b : ℂ) * Complex.exp ((ψ b : ℂ) * Complex.I)).arg) K
      ↔ 2 * lam * K / Bessel.R0 K
          < ‖∑ b ∈ s, (w b : ℂ) * Complex.exp ((ψ b : ℂ) * Complex.I)‖ / ∑ b ∈ s, w b := by
  rw [clr_locked_sum, div_lt_div_iff₀ hR hW, mul_pos_iff_of_pos_left hη, sub_pos]
  constructor <;> intro h <;> linarith

/-! ## Registered nodes -/

def node_locked_cos_sum : NodeMeta :=
  { decl := ``locked_cos_sum, rung := 0, kind := .proven, root := .mathematics,
    title := "At the locked phase arg Z the weighted cosines of the drive phases sum to |Z|",
    paper := "SpineCoherenceGate.lean; CoherenceGatedPlasticity.locked_projection" }

def node_clr_locked_sum : NodeMeta :=
  { decl := ``clr_locked_sum, rung := 0, kind := .proven, root := .rooted,
    title := "THE COHERENCE-GATED RULE IS THE AVERAGED SPINE CLR: the weighted spine CLR drift of a coupling locked to its replayed drives is eta (R0(K) |Z| - 2 lambda K W)",
    paper := "SpineCoherenceGate.lean; Spine.clr; CoherenceGatedPlasticity.drift_pos_iff; nursery D18-D19" }

def node_clr_locked_pos_iff : NodeMeta :=
  { decl := ``clr_locked_pos_iff, rung := 0, kind := .proven, root := .rooted,
    title := "THE RULE ORGAN'S THRESHOLD IS THE CLR RELATION: the averaged spine CLR grows the coupling iff the consistency |Z|/W exceeds 2 lambda K / R0(K)",
    paper := "SpineCoherenceGate.lean; Spine.clr; ConsistencyThreshold; knob audit S05" }

end Foundation.Rung0.SpineCoherenceGate
