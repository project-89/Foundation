/-
Rung 0 (mathematics, used by the organism's sleep refit) — THE STORE'S RIDGE BY EVIDENCE MAXIMIZATION (knob audit S06).

THE ORGANISM PIECE (v15 `store_evidence_arms.evidence_ridge`, d195/d196): the sleep refit solves the triad store
`T = (XᴴX + λI)⁻¹XᴴY`; the ridge λ was hand-set to 1 (`LS_LAMBDA`). Bayesian linear regression (MacKay 1992) replaces
it: with prior precision α on each coefficient and noise precision β, choose α, β to maximize the evidence, and
λ = α/β. The code iterates `γ = Σ_k βs_k/(α + βs_k)`, `α = γ/‖m‖²` (per output; D outputs share α, β).

THE MODEL IN THE EIGENBASIS of `XᵀX = diag(s_k)` (k over the M feature directions, `s_k ≥ 0`), with `c_k` the data's
projections (`Xᵀt` in that basis), the posterior mean is `m_k = β c_k/(α + β s_k)` and the minimized energy
`E(m) = (β/2)‖t − Xm‖² + (α/2)‖m‖²` equals `(β/2)‖t‖² − Σ_k β²c_k²/(2(α + βs_k))`. Up to α-free terms the log evidence
is therefore
  `F(α) = (M/2) log α + Σ_k [β²c_k²/(2(α + βs_k)) − ½ log(α + βs_k)]`.

WHAT IS PROVEN (kernel-checked; Mathlib):
* `postMean_energy`: per direction, `(β/2)(−2 m c + s m²) + (α/2) m² = −β²c²/(2(α + βs))` at the posterior mean (the
  minimized energy in closed form).
* `logEvidence_hasDerivAt`: `F′(α) = M/(2α) − Σ_k [½ m_k² + 1/(2(α + βs_k))]`.
* `logEvidence_stationary_iff`: `F′(α) = 0 ⟺ α Σ_k m_k² = γ`, `γ = Σ_k βs_k/(α + βs_k)` (the number of well-determined
  directions): the code's update `α = γ/‖m‖²` is exactly the stationarity condition of the evidence. No tuned constant.

SCOPE: one real output and the α-condition. D outputs sharing α add their `‖m‖²` and their γ's (each output has the
same structure), and a complex output is two real ones; the β-condition `β = (N − γ)/‖t − Xm‖²` follows the same way.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.EvidenceRidge

open Foundation.Meta

variable {M : ℕ}

/-- The posterior mean along one direction. -/
noncomputable def postMean (α β s c : ℝ) : ℝ := β * c / (α + β * s)

/-- The minimized energy along one direction, in closed form. -/
theorem postMean_energy {α β s c : ℝ} (h : α + β * s ≠ 0) :
    β / 2 * (-2 * postMean α β s c * c + s * postMean α β s c ^ 2) + α / 2 * postMean α β s c ^ 2 =
      -(β ^ 2 * c ^ 2 / (2 * (α + β * s))) := by
  unfold postMean
  field_simp
  ring

/-- The log evidence in α (α-free terms dropped). -/
noncomputable def logEvidence (β : ℝ) (s c : Fin M → ℝ) (α : ℝ) : ℝ :=
  (M : ℝ) / 2 * Real.log α + ∑ k, (β ^ 2 * c k ^ 2 / (2 * (α + β * s k)) - Real.log (α + β * s k) / 2)

/-- **THE EVIDENCE'S α-DERIVATIVE.** For `α > 0`, `β ≥ 0`, `s_k ≥ 0`:
`F′(α) = M/(2α) − Σ_k [½ m_k² + 1/(2(α + βs_k))]`. -/
theorem logEvidence_hasDerivAt {β : ℝ} {s c : Fin M → ℝ} {α : ℝ} (hα : 0 < α) (hβ : 0 ≤ β) (hs : ∀ k, 0 ≤ s k) :
    HasDerivAt (logEvidence β s c)
      ((M : ℝ) / (2 * α) - ∑ k, (postMean α β (s k) (c k) ^ 2 / 2 + 1 / (2 * (α + β * s k)))) α := by
  have hpos : ∀ k, 0 < α + β * s k := fun k => by have := mul_nonneg hβ (hs k); linarith
  unfold logEvidence
  have h1 : HasDerivAt (fun a : ℝ => (M : ℝ) / 2 * Real.log a) ((M : ℝ) / 2 * α⁻¹) α :=
    (Real.hasDerivAt_log hα.ne').const_mul _
  have h2 : ∀ k ∈ (Finset.univ : Finset (Fin M)), HasDerivAt
      (fun a : ℝ => β ^ 2 * c k ^ 2 / (2 * (a + β * s k)) - Real.log (a + β * s k) / 2)
      (-(β ^ 2 * c k ^ 2) * 2 / (2 * (α + β * s k)) ^ 2 - (α + β * s k)⁻¹ / 2) α := by
    intro k _
    have hl : HasDerivAt (fun a : ℝ => 2 * (a + β * s k)) 2 α := by
      have := ((hasDerivAt_id α).add_const (β * s k)).const_mul 2
      simpa using this
    have hinv := hl.inv (by have := hpos k; positivity)
    have hq : HasDerivAt (fun a : ℝ => β ^ 2 * c k ^ 2 / (2 * (a + β * s k)))
        (β ^ 2 * c k ^ 2 * -(2 / (2 * (α + β * s k)) ^ 2)) α := by
      have := hinv.const_mul (β ^ 2 * c k ^ 2)
      simpa [div_eq_mul_inv] using this
    have hlog : HasDerivAt (fun a : ℝ => Real.log (a + β * s k) / 2) ((α + β * s k)⁻¹ * 1 / 2) α := by
      have := ((hasDerivAt_id α).add_const (β * s k)).log (hpos k).ne'
      simpa using this.div_const 2
    convert hq.sub hlog using 1
    ring
  have h3 := HasDerivAt.fun_sum h2
  convert h1.add h3 using 1
  have e : ∀ k, -(β ^ 2 * c k ^ 2) * 2 / (2 * (α + β * s k)) ^ 2 - (α + β * s k)⁻¹ / 2 =
      -(postMean α β (s k) (c k) ^ 2 / 2 + 1 / (2 * (α + β * s k))) := by
    intro k
    unfold postMean
    have := (hpos k).ne'
    field_simp
    ring
  rw [Finset.sum_congr rfl (fun k _ => e k), Finset.sum_neg_distrib]
  have := hα.ne'
  field_simp
  ring

/-- The number of well-determined directions `γ = Σ_k βs_k/(α + βs_k)`. -/
noncomputable def gammaEff (α β : ℝ) (s : Fin M → ℝ) : ℝ := ∑ k, β * s k / (α + β * s k)

/-- **THE EVIDENCE FIXED POINT IS ITS STATIONARITY.** For `α > 0`, `β ≥ 0`, `s_k ≥ 0`:
`F′(α) = 0 ⟺ α Σ_k m_k² = γ`, i.e. the code's update `α = γ/‖m‖²`. -/
theorem logEvidence_stationary_iff {β : ℝ} {s c : Fin M → ℝ} {α : ℝ} (hα : 0 < α) (hβ : 0 ≤ β)
    (hs : ∀ k, 0 ≤ s k) :
    ((M : ℝ) / (2 * α) - ∑ k, (postMean α β (s k) (c k) ^ 2 / 2 + 1 / (2 * (α + β * s k))) = 0) ↔
      α * ∑ k, postMean α β (s k) (c k) ^ 2 = gammaEff α β s := by
  have hpos : ∀ k, 0 < α + β * s k := fun k => by have := mul_nonneg hβ (hs k); linarith
  have hsplit : ∀ k, β * s k / (α + β * s k) = 1 - α / (α + β * s k) := by
    intro k; have := (hpos k).ne'; field_simp; ring
  have hgam : gammaEff α β s = (M : ℝ) - α * ∑ k, 1 / (α + β * s k) := by
    unfold gammaEff
    rw [Finset.sum_congr rfl (fun k _ => hsplit k), Finset.sum_sub_distrib, Finset.mul_sum]
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
    congr 1
    refine Finset.sum_congr rfl (fun k _ => ?_)
    rw [mul_one_div]
  rw [hgam, Finset.sum_add_distrib]
  have e2 : ∑ k, 1 / (2 * (α + β * s k)) = (∑ k, 1 / (α + β * s k)) / 2 := by
    rw [Finset.sum_div]
    refine Finset.sum_congr rfl (fun k _ => ?_)
    have := (hpos k).ne'
    field_simp
  have e1 : ∑ k, postMean α β (s k) (c k) ^ 2 / 2 = (∑ k, postMean α β (s k) (c k) ^ 2) / 2 := by
    rw [Finset.sum_div]
  rw [e1, e2]
  constructor
  · intro h
    have h' : (M : ℝ) / (2 * α) = (∑ k, postMean α β (s k) (c k) ^ 2) / 2 + (∑ k, 1 / (α + β * s k)) / 2 := by
      linarith
    field_simp at h'
    linarith
  · intro h
    field_simp
    linarith

/-! ## Registered nodes -/

def node_postMean_energy : NodeMeta :=
  { decl := ``postMean_energy, rung := 0, kind := .proven, root := .mathematics,
    title := "At the posterior mean the regression energy along one eigen-direction is -beta^2 c^2 / (2 (alpha + beta s))",
    paper := "EvidenceRidge.lean" }

def node_logEvidence_hasDerivAt : NodeMeta :=
  { decl := ``logEvidence_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "The log evidence's alpha-derivative: M/(2 alpha) - sum_k (m_k^2/2 + 1/(2 (alpha + beta s_k)))",
    paper := "EvidenceRidge.lean" }

def node_logEvidence_stationary_iff : NodeMeta :=
  { decl := ``logEvidence_stationary_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "THE STORE'S RIDGE IS DERIVED: the evidence is stationary in alpha iff alpha ||m||^2 = gamma (MacKay's update, which v15 evidence_ridge iterates in place of LS_LAMBDA = 1)",
    paper := "EvidenceRidge.lean; v15/store_evidence_arms.py; knob audit S06" }

end Foundation.Rung0.EvidenceRidge
