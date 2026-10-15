/-
Rung 0 (substrate) — THE MOUTH (readout layer) as more substrate: the output layer is EP-trainable by
the SAME finite-temperature equilibrium-propagation rule as the substrate (T2), and the winner-take-all
(WTA) output layer is a bona-fide Kuramoto gradient system whose clean-winner condition is elementary
algebra (T3, the STATIC/energy leg only).

Design: docs/MOUTH_LEAN_DESIGN_2026-07-08.md; prose companion docs/MOUTH_AS_LATTICE_2026-07-08.md.

  T2 — EP-ENERGY-GENERAL.  `finiteTempEP` (FiniteTempEP.lean:206) is architecture-agnostic: an arbitrary
      finite inhabited config type `ι`, an arbitrary energy `u : ℝ → ι → ℝ`, NO cosine baked in (verified
      by reading the file in full — the only real hypothesis is `hu`, differentiability of `u` in the
      trained coupling). So the readout-layer EP statement is a FREE INSTANTIATION at the JOINT microstate
      type (substrate ⊕ output oscillators), training one Mouth bond `J`:
        • `mouthCouplingEP` — the general readout instantiation (`= finiteTempEP` at `ι := JointCfg`).
        • `mouth_bond_hasDerivAt` — the `hu` discharge for a bond that enters the joint energy AFFINELY
          in `J` (`u J c = u₀ c + (J−J₀)·w c`): a one-line affine-derivative combinator (the readout's
          `hu` is STRICTLY EASIER than the substrate's — a single bond is linear).
        • `mouthCouplingEP_affine` — the readout bond is EP-trainable with `hu` AUTO-DISCHARGED.
      HONEST SCOPE (design T2.4): FREE for the MAGNITUDE coupling at the Gibbs-average level. NOT a proof
      the Mouth trains end-to-end for free. CORRECTION (docs/DELTA_QUESTION_2026-07-08.md; ERRATA_2026-07-09
      E5): BOTH the magnitude J AND the phase-offset δ are EP-trainable by `finiteTempEP` — δ enters through
      the cosine, `∂_δ u = J·sin(ψ_a−θ_r−δ)` (generically nonzero), so the SAME general-parameter identity
      applies; the cancellation theorem annihilates the NON-RECIPROCAL `{P⁻,Q⁺}` sector, NOT a Hermitian
      phase twist (a phase inside a cosine is EP-trainable, `zeeman_ear_phase_hasDerivAt`/`zeemanEarPhaseEP`,
      Zeeman.lean). The carried caveats are SHARED by J and δ: the two-phase estimator's validity rides the
      OPEN GAP-3 trajectory question, which the multi-basin WTA layer SHARPENS; `finiteTempEP` covers the
      static gradient identity, no more.

  T3 — WTA-IS-A-GRADIENT-SYSTEM (the STATIC/energy leg only; the DYNAMICAL "selects the right winner"
      leg is OPEN — it rides the Flow/GAP-3 frontier and is deliberately NOT claimed here).
        • The WTA energy (lateral inhibition = NEGATIVE couplings among outputs) is `kuramotoEnergy` at a
          coupling matrix with negative entries. `kuramotoEnergy` is defined for ARBITRARY real `K`
          (Kuramoto.lean:36), and every substrate lemma is sign-agnostic, so "the whole thing is one
          gradient system, bounded below" rides existing nodes with NO new theorem — landed as the two
          FREE `example`s below (compile-checked; no new node needed).
        • The CLEAN-WINNER algebra IS new kernel content — the quantitative core of winner-selection's
          STATIC condition (2 outputs, fields h₁>h₂, inhibition g=−K_lat>0, intended winner (0,π)):
            `wta_hess_det`         — the Hessian determinant at (0,π): (h₁+g)(g−h₂)−g² = g(h₁−h₂)−h₁h₂.
            `wta_clean_winner_iff` — (0,π) is a stable min (det>0) IFF  h₁h₂ < g·(h₁−h₂)  [the margin law].
            `wta_energy_gap`       — E(π,0)−E(0,π) = 2·(h₁−h₂): the basin-depth advantage is twice the margin.
            `wta_nowinner_det`     — the both-on (0,0) determinant: (h₁−g)(h₂−g)−g² = h₁h₂−g(h₁+h₂)
                                     (weak g ⇒ averaging / no symbol; the failure mode).
      HONEST SCOPE (design T3.4/T3.6): the ALGEBRA is `ring`-trivial PROVEN-KERNEL. "this 2×2 IS the
      Hessian and det>0∧tr>0 ⇒ local min" is DERIVED/MED (a posDef-Hessian⇒strict-min argument, reuse
      GroundedLaplacian). "the settle LANDS in the winner basin" is OPEN — the same Flow/GAP-3 frontier;
      for large g BOTH (0,π) and (π,0) are stable (bistability), so WHICH is reached is the trajectory
      question the algebra does NOT settle. The margin law says the winner basin EXISTS and is deepest;
      it does NOT say the physics reaches it. The two are kept apart by construction.

ANTI-CIRCULARITY: no derived canon VALUE (R₀, 2/π, α, K_BKT) appears in any hypothesis binder — every
statement is a structural fact about `exp(β·u)` / sums of cosines / free reals, carrying no constant.
The clean-winner condition `g·(h₁−h₂) > h₁h₂` carries only the free reals h₁,h₂,g.

HONEST STATUS: `proven` (all recorded nodes kernel-certified, no sorry; basis = the blessed three).
The winner-SELECTION dynamics is OPEN and is NOT recorded as a node.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.FiniteTempEP
import Foundation.Rung0_Substrate.Kuramoto

namespace Foundation.Rung0
open Foundation.Meta InnerProductSpace

/-! ### T2 — EP-ENERGY-GENERAL : the readout layer is EP-trainable by the SAME rule as the substrate. -/

/-- **THE READOUT-LAYER EP INSTANTIATION (FREE).** `finiteTempEP` at `ι := JointCfg` — an arbitrary
finite inhabited type of joint (substrate ⊕ output-oscillator) microstates — training one Mouth bond
`J`: the K-gradient of the expected loss under the FREE Gibbs ensemble equals the negated nudge-response
of the thermal average of `∂_J u`. Because `finiteTempEP` is architecture-agnostic (arbitrary `ι`,
arbitrary energy `u`, NO cosine baked in), the Mouth learns by the IDENTICAL two-phase EP rule as the
substrate the moment its energy `u` is written down — a pure instantiation, no new theorem, no new
axiom. Proof term: `finiteTempEP` itself. -/
theorem mouthCouplingEP {JointCfg : Type*} [Fintype JointCfg] [Nonempty JointCfg]
    (β : ℝ) (u : ℝ → JointCfg → ℝ) (u' L : JointCfg → ℝ) (J₀ : ℝ)
    (hu : ∀ c, HasDerivAt (fun J => u J c) (u' c) J₀) :
    HasDerivAt (fun J => gibbsMeanOf β (u J) L)
      (-(deriv (fun lam => gibbsMeanOf β (fun c => u J₀ c - lam * L c) u') 0)) J₀ :=
  finiteTempEP β u u' L J₀ hu

/-- **THE READOUT BOND'S `hu` DISCHARGE (CHEAP).** A single output bond `J_{a,r}` enters the joint energy
ADDITIVELY and LINEARLY: `u J c = u₀ c + (J − J₀)·w c` (with `w c = ∂_J u = cos(ψ_a − θ_r − δ)/K` for a
cosine bond, but ANY real `w` — the discharge is `w`-agnostic). Then `∂_J u = w`, a one-line affine
derivative. So the Mouth's `hu` is strictly easier than the substrate's (a single bond is linear, the
substrate differentiates the full field). -/
theorem mouth_bond_hasDerivAt {JointCfg : Type*} (u₀ w : JointCfg → ℝ) (J₀ : ℝ) (c : JointCfg) :
    HasDerivAt (fun J => u₀ c + (J - J₀) * w c) (w c) J₀ := by
  have h : HasDerivAt (fun J : ℝ => (J - J₀) * w c) (w c) J₀ := by
    simpa using ((hasDerivAt_id J₀).sub_const J₀).mul_const (w c)
  exact h.const_add (u₀ c)

/-- **THE READOUT BOND IS EP-TRAINABLE, `hu` AUTO-DISCHARGED (FREE).** For an affine-in-`J` output bond
`u J c = u₀ c + (J − J₀)·w c`, the finite-temperature EP identity holds with `∂_J u = w` supplied
automatically by `mouth_bond_hasDerivAt`: `∂_J ⟨L⟩_free = −∂_λ|₀ ⟨w⟩_nudged`. The readout coupling is
trained by the two-phase contrast of local thermal averages of `w` — no new theorem, no new axiom, and
`hu` discharged with no cosine assumption. -/
theorem mouthCouplingEP_affine {JointCfg : Type*} [Fintype JointCfg] [Nonempty JointCfg]
    (β : ℝ) (u₀ w L : JointCfg → ℝ) (J₀ : ℝ) :
    HasDerivAt (fun J => gibbsMeanOf β (fun c => u₀ c + (J - J₀) * w c) L)
      (-(deriv (fun lam => gibbsMeanOf β (fun c => u₀ c - lam * L c) w) 0)) J₀ := by
  have h := finiteTempEP β (fun J c => u₀ c + (J - J₀) * w c) w L J₀
    (fun c => mouth_bond_hasDerivAt u₀ w J₀ c)
  simpa only [sub_self, zero_mul, add_zero] using h

/-! ### T3 — WTA-IS-A-GRADIENT-SYSTEM : the STATIC/energy leg (the dynamical selection leg is OPEN). -/

/-- FREE: the WTA energy (lateral inhibition = negative couplings among outputs) is a bona-fide gradient
system — `kuramotoEnergy` is defined for ARBITRARY real `K` (negative entries legal), so the substrate's
own `kuramoto_hasGradientAt` covers it verbatim. No new theorem, no new axiom (compile-checked here,
recorded as no new node — it rides the existing `kuramoto_hasGradientAt`). -/
example {n : ℕ} (K_wta : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n)) :
    HasGradientAt (kuramotoEnergy K_wta) (kuramotoGrad K_wta φ) φ :=
  kuramoto_hasGradientAt K_wta φ

/-- FREE: the WTA energy is bounded below (⇒ the LaSalle convergence hypothesis `hbdd` is automatic),
again by the sign-agnostic `kuramoto_bddBelow` (bound uses `|K_ij|`, works for negative `K`). -/
example {n : ℕ} (K_wta : Fin n → Fin n → ℝ) :
    BddBelow (Set.range (kuramotoEnergy K_wta)) :=
  kuramoto_bddBelow K_wta

/-- **WTA CLEAN-WINNER — the Hessian determinant (pure algebra).** For 2 outputs driven toward the same
"on" phase, fields `h₁,h₂`, inhibition `g = −K_lat > 0`, the Hessian of the WTA energy at the intended
winner `(0,π)` is `[[h₁+g, −g],[−g, g−h₂]]`; its determinant is `(h₁+g)(g−h₂) − g² = g(h₁−h₂) − h₁h₂`. -/
theorem wta_hess_det (h₁ h₂ g : ℝ) :
    (h₁ + g) * (g - h₂) - (-g) * (-g) = g * (h₁ - h₂) - h₁ * h₂ := by ring

/-- **WTA CLEAN-WINNER — the margin law.** The intended winner `(0,π)` is a stable minimum (Hessian
determinant `> 0`, with trace `> 0` automatic for `g,h > 0`) IFF `h₁·h₂ < g·(h₁−h₂)` — the inhibition
must beat the product over the margin. This is the STATIC clean-winner condition; it says the winner
basin EXISTS and is deepest, NOT that the settle reaches it (that is the OPEN Flow/GAP-3 leg). -/
theorem wta_clean_winner_iff (h₁ h₂ g : ℝ) :
    0 < (h₁ + g) * (g - h₂) - (-g) * (-g) ↔ h₁ * h₂ < g * (h₁ - h₂) := by
  rw [wta_hess_det]; constructor <;> intro h <;> linarith

/-- **WTA CLEAN-WINNER — the energy gap (basin-depth = twice the margin).** With
`E(ψ₁,ψ₂) = −h₁ cos ψ₁ − h₂ cos ψ₂ + g cos(ψ₁−ψ₂)`, the two winner candidates differ in energy by
`E(π,0) − E(0,π) = 2·(h₁−h₂)`: the intended winner `(0,π)` is deeper by twice the field margin. -/
theorem wta_energy_gap (h₁ h₂ g : ℝ) :
    (-h₁ * Real.cos Real.pi - h₂ * Real.cos 0 + g * Real.cos (Real.pi - 0))
  - (-h₁ * Real.cos 0 - h₂ * Real.cos Real.pi + g * Real.cos (0 - Real.pi))
      = 2 * (h₁ - h₂) := by
  simp only [Real.cos_pi, Real.cos_zero, sub_zero, zero_sub, Real.cos_neg]; ring

/-- **WTA FAILURE MODE — no winner (averaging).** If inhibition `g` is too weak the both-on state
`(0,0)` is stable instead: its Hessian `[[h₁−g, g],[g, h₂−g]]` has determinant
`(h₁−g)(h₂−g) − g² = h₁h₂ − g(h₁+h₂)`, so `(0,0)` is a min iff `g < h₁h₂/(h₁+h₂)` — both outputs align
with the drive, the layer averages and emits no symbol. Cure: raise `g`. -/
theorem wta_nowinner_det (h₁ h₂ g : ℝ) :
    (h₁ - g) * (h₂ - g) - g * g = h₁ * h₂ - g * (h₁ + h₂) := by ring

/-! ### Node records — the Mouth (readout layer), Rung 0. -/

/-- T2: the readout-layer EP instantiation (FREE). -/
def node_mouthCouplingEP : NodeMeta :=
  { decl := ``mouthCouplingEP, rung := 0, kind := .proven, root := .mathematics,
    title := "MOUTH-LEARNS-BY-EP (FREE): finiteTempEP at ι := joint (substrate ⊕ output-oscillator) microstates, training one Mouth bond J — the readout learns by the SAME two-phase EP rule as the substrate (finiteTempEP is architecture-agnostic: arbitrary ι, arbitrary energy u, NO cosine). Instantiation, no new axiom",
    paper := "docs/MOUTH_LEAN_DESIGN_2026-07-08.md T2.2; docs/MULTIBAND_LEAN_OBLIGATIONS_2026-07-08.md; FiniteTempEP.lean:206 (general ι, general u)" }

/-- T2: the readout bond's `hu` discharge (affine in J). -/
def node_mouth_bond_hasDerivAt : NodeMeta :=
  { decl := ``mouth_bond_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "MOUTH bond hu discharge (CHEAP): a single output bond enters the joint energy AFFINELY in J (u J c = u₀ c + (J−J₀)·w c) ⇒ ∂_J u = w, one-line affine derivative — the readout's hu is strictly easier than the substrate's (a single bond is linear); w-agnostic (no cosine assumption)",
    paper := "docs/MOUTH_LEAN_DESIGN_2026-07-08.md T2.3 (affine-in-J discharge)" }

/-- T2: the readout bond is EP-trainable with `hu` auto-discharged (FREE). -/
def node_mouthCouplingEP_affine : NodeMeta :=
  { decl := ``mouthCouplingEP_affine, rung := 0, kind := .proven, root := .mathematics,
    title := "MOUTH bond EP-trainable (FREE, hu auto-discharged): for an affine-in-J output bond u J c = u₀ c + (J−J₀)·w c, ∂_J⟨L⟩_free = −∂_λ|₀⟨w⟩_nudged — the readout coupling is trained by the two-phase contrast of thermal averages of ∂_J u = w. Composes finiteTempEP + mouth_bond_hasDerivAt",
    paper := "docs/MOUTH_LEAN_DESIGN_2026-07-08.md T2.2/T2.3; HONEST scope: BOTH magnitude J AND phase δ EP-trainable (δ enters via cosine, ∂_δ u = J·sin; DELTA_QUESTION_2026-07-08.md, ERRATA E5, Zeeman.lean); shared carried caveat: estimator rides OPEN GAP-3 (multi-basin WTA sharpens it)" }

/-- T3: the WTA clean-winner Hessian determinant (pure algebra). -/
def node_wta_hess_det : NodeMeta :=
  { decl := ``wta_hess_det, rung := 0, kind := .proven, root := .mathematics,
    title := "WTA clean-winner Hessian det: (h₁+g)(g−h₂)−g² = g(h₁−h₂)−h₁h₂ (the determinant of the WTA energy's Hessian at the intended winner (0,π); pure ring)",
    paper := "docs/MOUTH_LEAN_DESIGN_2026-07-08.md T3.4 (T3-L3a)" }

/-- T3: the WTA clean-winner margin law (det>0 iff g·margin > product). -/
def node_wta_clean_winner_iff : NodeMeta :=
  { decl := ``wta_clean_winner_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "WTA MARGIN LAW: (0,π) is a stable min (Hessian det>0) IFF h₁h₂ < g·(h₁−h₂) — inhibition beats product over margin. STATIC: says the winner basin EXISTS and is deepest, NOT that the settle reaches it (dynamical selection is OPEN, Flow/GAP-3)",
    paper := "docs/MOUTH_LEAN_DESIGN_2026-07-08.md T3.4 (T3-L3b); dynamical winner-selection leg OPEN (do NOT conflate with the static min condition)" }

/-- T3: the WTA winner energy gap = twice the field margin. -/
def node_wta_energy_gap : NodeMeta :=
  { decl := ``wta_energy_gap, rung := 0, kind := .proven, root := .mathematics,
    title := "WTA energy gap: E(π,0)−E(0,π)=2·(h₁−h₂) for E=−h₁cosψ₁−h₂cosψ₂+g cos(ψ₁−ψ₂) — the intended winner (0,π) is deeper by twice the field margin (basin-depth advantage)",
    paper := "docs/MOUTH_LEAN_DESIGN_2026-07-08.md T3.4 (T3-L3c)" }

/-- T3: the WTA no-winner (averaging) failure-mode determinant. -/
def node_wta_nowinner_det : NodeMeta :=
  { decl := ``wta_nowinner_det, rung := 0, kind := .proven, root := .mathematics,
    title := "WTA no-winner (averaging) failure: the both-on (0,0) Hessian det (h₁−g)(h₂−g)−g² = h₁h₂−g(h₁+h₂) ⇒ (0,0) is a min iff g < h₁h₂/(h₁+h₂) (weak inhibition ⇒ layer averages, emits no symbol). Cure: raise g",
    paper := "docs/MOUTH_LEAN_DESIGN_2026-07-08.md T3.5 (failure mode 1)" }

end Foundation.Rung0
