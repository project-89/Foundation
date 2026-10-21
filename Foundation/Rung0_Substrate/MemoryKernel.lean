import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.PowerLawMemoryHorizon

/-!
# Rung 0 (substrate) — THE DERIVED MEMORY KERNEL: from a relaxation spectrum to a memory horizon

`PowerLawMemoryHorizon` and `SpatialTemporalMemoryBridge` take the temporal persistence kernel as a receipt: a
power law `A/(k+1)^α` has a divergent horizon for `α ≤ 1`, and a scaling premise `α = η/z` would supply it. This file
derives the kernel side from the substrate's own dynamics and proves what that implies.

THE PHYSICS. Near a stable state, the organism's Langevin dynamics relax along linear modes: a perturbation's overlap
with mode `i` decays as `e^{−λᵢ t}` (`λᵢ` the Hessian eigenvalues of the energy, v15/DESIGN.md 11.14). Sampled every
`Δt`, the persistence kernel is the finite mixture `Σᵢ cᵢ (e^{−λᵢΔt})^k` (`modeKernel`). A NEUTRAL mode (`λ = 0`, a
free oscillator phase) does not relax; it forgets by diffusion: a phase of an oscillator of amplitude `a` at temperature
`T` diffuses with `D = T/a²`, and a centered Gaussian displacement of variance `v = 2Dt` keeps coherence
`E[cos Δθ] = e^{−v/2} = e^{−Dt}` (`gaussian_phase_coherence`): again geometric in the sample index.

WHAT FOLLOWS (kernel-checked; Mathlib + PowerLawMemoryHorizon; no axiom, no sorry):
* `modeKernel_horizon_le`: a finite set of relaxing modes has a BOUNDED horizon, `≤ Σᵢ cᵢ/(1 − e^{−λᵢΔt})`.
* `modeKernel_horizon_le_gap`: with a SPECTRAL GAP `γ ≤ λᵢ` the horizon is `≤ (Σᵢ cᵢ)/(1 − e^{−γΔt})` uniformly.
* `gapped_cannot_dominate_powerLaw`: LONG MEMORY NEEDS A CLOSING GAP. No finite gapped substrate's kernel dominates a
  power-law kernel with `α ≤ 1`: scale-free persistence requires the gap to close (a critical point) or a continuum of
  slow modes (an infinite or critical system), never a finite system away from criticality.
* `singleMode_horizon_tendsto`, `horizon_diverges_as_gap_closes`: CRITICAL SLOWING DOWN. One mode's total horizon is
  `c/(1 − e^{−γΔt})`, and it diverges as `γ → 0⁺`.
* `gaussian_phase_coherence`, `phaseMemory_horizon_le`, `phaseMemory_diverges`: the neutral-phase kernel. Its horizon is
  `≤ 1/(1 − e^{−DΔt})` and diverges as `D = T/a² → 0⁺`: a stronger oscillator or a quieter substrate holds a phase
  longer. This is the memory the nursery organism actually shows (d231: the last input rings in the sensory phases).

NOT PROVEN HERE (receipts, named in the nodes): that the organism's dynamics linearize to these modes with weights `cᵢ`
(the Hessian correspondence, checked numerically in v15/DESIGN.md 11.14), and the phase-diffusion coefficient `T/a²`.
-/

namespace Foundation.Rung0.MemoryKernel

open Foundation.Meta Foundation.Rung0.PowerLawMemoryHorizon
open Filter Finset MeasureTheory ProbabilityTheory Complex
open scoped BigOperators Topology NNReal

/-- The persistence kernel of `m` linear relaxation modes sampled every `Δt`: mode `i` carries weight `c i` and decays at
rate `rate i`, so its sample `k` is `c i · (e^{−rate i · Δt})^k`. -/
noncomputable def modeKernel {m : ℕ} (c rate : Fin m → ℝ) (Δt : ℝ) (k : ℕ) : ℝ :=
  ∑ i, c i * Real.exp (-(rate i * Δt)) ^ k

theorem exp_neg_lt_one {x : ℝ} (hx : 0 < x) : Real.exp (-x) < 1 :=
  Real.exp_lt_one_iff.mpr (by linarith)

/-- A finite set of relaxing modes has a bounded memory horizon. -/
theorem modeKernel_horizon_le {m : ℕ} {c rate : Fin m → ℝ} {Δt : ℝ} (hc : ∀ i, 0 ≤ c i) (hr : ∀ i, 0 < rate i)
    (hΔ : 0 < Δt) (N : ℕ) :
    memoryHorizon (modeKernel c rate Δt) N ≤ ∑ i, c i / (1 - Real.exp (-(rate i * Δt))) := by
  unfold memoryHorizon modeKernel
  rw [Finset.sum_comm]
  apply Finset.sum_le_sum
  intro i _
  have h := geometric_memoryHorizon_le (hc i) (Real.exp_pos _).le (exp_neg_lt_one (mul_pos (hr i) hΔ)) N
  simpa [memoryHorizon] using h

/-- SPECTRAL GAP BOUND: if every rate is at least `γ > 0`, the horizon is at most `(Σ c)/(1 − e^{−γΔt})` for every `N`. -/
theorem modeKernel_horizon_le_gap {m : ℕ} {c rate : Fin m → ℝ} {Δt γ : ℝ} (hc : ∀ i, 0 ≤ c i) (hγ : 0 < γ)
    (hgap : ∀ i, γ ≤ rate i) (hΔ : 0 < Δt) (N : ℕ) :
    memoryHorizon (modeKernel c rate Δt) N ≤ (∑ i, c i) / (1 - Real.exp (-(γ * Δt))) := by
  refine (modeKernel_horizon_le hc (fun i => lt_of_lt_of_le hγ (hgap i)) hΔ N).trans ?_
  rw [Finset.sum_div]
  apply Finset.sum_le_sum
  intro i _
  have hden : 0 < 1 - Real.exp (-(γ * Δt)) := by
    have := exp_neg_lt_one (mul_pos hγ hΔ)
    linarith
  have hmono : Real.exp (-(rate i * Δt)) ≤ Real.exp (-(γ * Δt)) := by
    apply Real.exp_le_exp.mpr
    have := mul_le_mul_of_nonneg_right (hgap i) hΔ.le
    linarith
  exact div_le_div_of_nonneg_left (hc i) hden (by linarith)

/-- LONG MEMORY NEEDS A CLOSING GAP: no finite substrate with a spectral gap has a persistence kernel that dominates a
power-law kernel `A/(k+1)^α` with `α ≤ 1`. -/
theorem gapped_cannot_dominate_powerLaw {m : ℕ} {c rate : Fin m → ℝ} {Δt γ A α : ℝ} (hc : ∀ i, 0 ≤ c i)
    (hγ : 0 < γ) (hgap : ∀ i, γ ≤ rate i) (hΔ : 0 < Δt) (hA : 0 < A) (hα : α ≤ 1) :
    ¬ ∀ k, powerLawKernel A α k ≤ modeKernel c rate Δt k := by
  intro hdom
  have hbound : ∀ N, memoryHorizon (powerLawKernel A α) N ≤ (∑ i, c i) / (1 - Real.exp (-(γ * Δt))) :=
    fun N => (memoryHorizon_le_of_pointwise hdom N).trans (modeKernel_horizon_le_gap hc hγ hgap hΔ N)
  obtain ⟨N, hN⟩ := ((powerLaw_memoryHorizon_tendsto_atTop hA hα).eventually
    (eventually_gt_atTop ((∑ i, c i) / (1 - Real.exp (-(γ * Δt)))))).exists
  linarith [hbound N]

/-- One mode's finite horizons converge to its total horizon `c/(1 − e^{−γΔt})`. -/
theorem singleMode_horizon_tendsto (c : ℝ) {γ Δt : ℝ} (hγ : 0 < γ) (hΔ : 0 < Δt) :
    Tendsto (memoryHorizon (fun k => c * Real.exp (-(γ * Δt)) ^ k)) atTop
      (𝓝 (c / (1 - Real.exp (-(γ * Δt))))) := by
  have hs := (hasSum_geometric_of_lt_one (Real.exp_pos _).le (exp_neg_lt_one (mul_pos hγ hΔ))).mul_left c
  rw [div_eq_mul_inv]
  exact hs.tendsto_sum_nat

/-- CRITICAL SLOWING DOWN: as a mode's relaxation rate closes to `0⁺`, its total horizon diverges. -/
theorem horizon_diverges_as_gap_closes {c Δt : ℝ} (hc : 0 < c) (hΔ : 0 < Δt) :
    Tendsto (fun γ => c / (1 - Real.exp (-(γ * Δt)))) (𝓝[>] 0) atTop := by
  have hcont : Continuous (fun γ : ℝ => 1 - Real.exp (-(γ * Δt))) := by fun_prop
  have hf : Tendsto (fun γ : ℝ => 1 - Real.exp (-(γ * Δt))) (𝓝[>] 0) (𝓝[>] 0) := by
    refine tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within _ ?_ ?_
    · have h0 : (1 : ℝ) - Real.exp (-((0 : ℝ) * Δt)) = 0 := by simp
      have := (hcont.tendsto (0 : ℝ)).mono_left (nhdsWithin_le_nhds (s := Set.Ioi 0))
      rwa [h0] at this
    · filter_upwards [self_mem_nhdsWithin] with γ hγ
      have := exp_neg_lt_one (mul_pos (Set.mem_Ioi.mp hγ) hΔ)
      simp only [Set.mem_Ioi]
      linarith
  have := (tendsto_inv_nhdsGT_zero.comp hf).const_mul_atTop hc
  simpa [div_eq_mul_inv, Function.comp_def] using this

/-! ## The neutral-phase kernel -/

/-- A phase displaced by a centered Gaussian of variance `v` keeps mean coherence `E[cos Δθ] = e^{−v/2}`. -/
theorem gaussian_phase_coherence (v : ℝ≥0) :
    ∫ x, Real.cos x ∂(gaussianReal 0 v) = Real.exp (-(v : ℝ) / 2) := by
  have hint : Integrable (fun x : ℝ => cexp ((x : ℂ) * I)) (gaussianReal 0 v) := by
    refine (integrable_const (1 : ℝ)).mono' (by fun_prop) (ae_of_all _ fun x => ?_)
    rw [Complex.norm_exp_ofReal_mul_I]
  have hchar : ∫ x, cexp ((x : ℂ) * I) ∂(gaussianReal 0 v) = cexp ((-(v : ℝ) / 2 : ℝ) : ℂ) := by
    have h := charFun_gaussianReal (μ := 0) (v := v) 1
    rw [charFun_apply_real] at h
    have e1 : (fun x : ℝ => cexp ((x : ℂ) * I)) = fun x : ℝ => cexp (((1 : ℝ) : ℂ) * (x : ℂ) * I) := by
      funext x
      congr 1
      push_cast
      ring
    have e2 : (((-(v : ℝ) / 2 : ℝ)) : ℂ) = ((1 : ℝ) : ℂ) * ((0 : ℝ) : ℂ) * I - ((v : ℝ) : ℂ) * ((1 : ℝ) : ℂ) ^ 2 / 2 := by
      push_cast
      ring
    rw [e1, e2]
    exact h
  have hre : ∫ x, (cexp ((x : ℂ) * I)).re ∂(gaussianReal 0 v) = (∫ x, cexp ((x : ℂ) * I) ∂(gaussianReal 0 v)).re := by
    simpa using integral_re hint
  calc ∫ x, Real.cos x ∂(gaussianReal 0 v)
      = ∫ x, (cexp ((x : ℂ) * I)).re ∂(gaussianReal 0 v) := by
        congr 1
        funext x
        exact (Complex.exp_ofReal_mul_I_re x).symm
    _ = Real.exp (-(v : ℝ) / 2) := by
        rw [hre, hchar, ← Complex.ofReal_exp, Complex.ofReal_re]

/-- The neutral-phase horizon: coherence `e^{−DΔt k}` sampled every `Δt` has horizon at most `1/(1 − e^{−DΔt})`. -/
theorem phaseMemory_horizon_le {D Δt : ℝ} (hD : 0 < D) (hΔ : 0 < Δt) (N : ℕ) :
    memoryHorizon (fun k => Real.exp (-(D * Δt)) ^ k) N ≤ 1 / (1 - Real.exp (-(D * Δt))) := by
  have h := geometric_memoryHorizon_le zero_le_one (Real.exp_pos _).le (exp_neg_lt_one (mul_pos hD hΔ)) N
  simpa [memoryHorizon] using h

/-- A STRONGER OR QUIETER OSCILLATOR HOLDS ITS PHASE LONGER: with `D = T/a²`, the neutral-phase horizon diverges as
`T/a² → 0⁺`. -/
theorem phaseMemory_diverges {Δt : ℝ} (hΔ : 0 < Δt) :
    Tendsto (fun D => 1 / (1 - Real.exp (-(D * Δt)))) (𝓝[>] 0) atTop :=
  horizon_diverges_as_gap_closes one_pos hΔ

/-! ## Registered nodes -/

def node_modeKernel_horizon_le : NodeMeta :=
  { decl := ``modeKernel_horizon_le, rung := 0, kind := .proven, root := .mathematics,
    title := "A finite set of relaxing linear modes has a bounded memory horizon <= sum_i c_i/(1 - e^{-lambda_i dt})",
    paper := "MemoryKernel.lean; PowerLawMemoryHorizon.geometric_memoryHorizon_le; v15/DESIGN.md 11.14" }

def node_modeKernel_horizon_le_gap : NodeMeta :=
  { decl := ``modeKernel_horizon_le_gap, rung := 0, kind := .proven, root := .mathematics,
    title := "SPECTRAL GAP BOUND: rates >= gamma > 0 give memory horizon <= (sum c)/(1 - e^{-gamma dt}) for every N",
    paper := "MemoryKernel.lean; v15/DESIGN.md 11.14" }

def node_gapped_cannot_dominate_powerLaw : NodeMeta :=
  { decl := ``gapped_cannot_dominate_powerLaw, rung := 0, kind := .proven, root := .mathematics,
    title := "LONG MEMORY NEEDS A CLOSING GAP: no finite gapped mode kernel dominates a power law A/(k+1)^alpha with alpha <= 1",
    paper := "MemoryKernel.lean; PowerLawMemoryHorizon.powerLaw_memoryHorizon_tendsto_atTop; SpatialTemporalMemoryBridge; v15/DESIGN.md 11.14" }

def node_horizon_diverges_as_gap_closes : NodeMeta :=
  { decl := ``horizon_diverges_as_gap_closes, rung := 0, kind := .proven, root := .mathematics,
    title := "CRITICAL SLOWING DOWN: a mode's total horizon c/(1 - e^{-gamma dt}) diverges as gamma -> 0+",
    paper := "MemoryKernel.lean; v15/DESIGN.md 11.14" }

def node_gaussian_phase_coherence : NodeMeta :=
  { decl := ``gaussian_phase_coherence, rung := 0, kind := .proven, root := .mathematics,
    title := "A centered Gaussian phase displacement of variance v keeps coherence E[cos] = e^{-v/2}",
    paper := "MemoryKernel.lean; Mathlib charFun_gaussianReal" }

def node_phaseMemory_diverges : NodeMeta :=
  { decl := ``phaseMemory_diverges, rung := 0, kind := .proven, root := .mathematics,
    title := "A stronger or quieter oscillator holds its phase longer: the neutral-phase horizon diverges as D = T/a^2 -> 0+",
    paper := "MemoryKernel.lean; v15/DESIGN.md 11.14 (d231: the organism's memory is sensory phase persistence)",
    imports := ["phase diffusion coefficient D = T/a^2 for an oscillator of amplitude a under the spine noise law (receipt)"] }

end Foundation.Rung0.MemoryKernel
