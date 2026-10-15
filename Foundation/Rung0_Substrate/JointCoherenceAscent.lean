/-
Rung 0 (substrate) — JOINT COHERENCE ASCENT: Kuramoto phases and the bulk CLR (A_K) are ONE gradient flow.

THE GAP THIS CLOSES (docs/COHERENCE_FIRST_FOUNDATION.md §8; Capital.lean; Ascent.lean). The canon ascent law
(LT-01 Thm 7.1 / spine Theorem L, `dC/dt ≥ 0`) is circular as proved (A10.2 assumes the ascent). What was proven in-tree:
the phase flow descends the Kuramoto energy at FIXED couplings (`Kuramoto.lean`, `LaSalle.lean`), and each bond's bulk
CLR drift descends its OWN von Mises potential at FIXED alignment `c = cos Δφ` (`CLR.lean`, N-CLR-GRAD). The joint
process, in which `c` moves with the phases and `K` moves with the CLR, was open: the two flows descend two different
functions, and the ledger lists A_K as "plausibly derivable as ∇_K C (open)".

WHAT IS PROVEN HERE.
(1) `joint_dissipation` / `joint_descent` (general). On any finite bond graph, let the phases follow the Kuramoto flow
    `φ̇ = −∂H/∂φ` of the edge energy `H(φ,k) = −Σ_e k_e cos Δφ_e`, and let each coupling follow a MOBILITY-WEIGHTED
    gradient of `G = H + Σ_e U(k_e)`: `k̇_e = −m_e·(U′(k_e) − cos Δφ_e)`. Then, exactly,
        d/dt G = −Σ_i (∂H/∂φ_i)² − Σ_e m_e (U′(k_e) − cos Δφ_e)²,
    so `G` is non-increasing whenever every mobility `m_e ≥ 0`. No timescale separation and no frozen `c` are assumed:
    the alignment `c_e = cos Δφ_e` moves with the phases.
(2) `clrDrift_eq_mobility_form` (the instance). The spine's bulk A_K drift `η[R₀(k)·c − 2k/r]` IS that coupling law, with
    mobility `m(k) = η·R₀(k)` and cost slope `U′(k) = 2k/(r·R₀(k))`, for every `k > 0`. `clrCost` constructs such a `U`
    by the fundamental theorem of calculus (`clrCost_hasDerivAt`).
(3) `joint_coherence_ascent` (the headline). For the spine's A_φ (Kuramoto, identical frequencies) together with the
    bulk A_K, on every trajectory whose couplings stay positive and with `η ≥ 0`, the FREE COHERENCE CAPITAL
        𝒞(φ, k) = Σ_e k_e cos Δφ_e − Σ_e U(k_e)
    satisfies d𝒞/dt = Σ_i (∂H/∂φ_i)² + η Σ_e R₀(k_e)(U′(k_e) − cos Δφ_e)² ≥ 0.
    `Σ_e k_e cos Δφ_e = S·Ā` is a product of structural richness (total coupling `S = Σ_e k_e`) and alignment (the
    coupling-weighted mean alignment `Ā`), so 𝒞 is "alignment × richness, net of a convex maintenance cost".

HONEST SCOPE (do not round up).
- The capital that ascends is 𝒞 above, NOT the canon composite `C = I_φ·ρ` with I_φ = global PAS and
  ρ = N_active·K̄·B_fb·(1+β·NPD). Nothing here says the canon composite is monotone; the program's registered replay
  QC-1 (Decision 6a54924e) found the canon composite does NOT track learning while a structure-level capital does.
- Scope of the dynamics: phase-only units (a ≡ 1), identical natural frequencies (or a co-rotating frame),
  deterministic flow (no Langevin noise), and the BULK A_K channel only. The Fiedler/structural channel, amplitudes,
  heterogeneous frequencies, and the noisy (Fokker–Planck free-energy) version are not covered.
- Positivity of the couplings along the trajectory is a hypothesis here. The bulk drift vanishes at `k = 0`
  (`R₀(0) = 0`), which is why it is natural, but its invariance is not proved in this file.
- The metric is state-dependent: the flow is the gradient of `G` in `dφ² + Σ_e dk_e²/(η R₀(k_e))`. That is what
  "A_K = natural gradient of the capital" means here; it is not the Euclidean gradient (whose mixed partials disagree
  by the factor R₀).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.EntropySpectrum

namespace Foundation.Rung0
open Foundation.Meta

namespace JointCoherenceAscent

noncomputable section

variable {n m : ℕ}

/-- A finite bond graph: bond `e` joins `src e` and `dst e` (one coupling per bond). -/
structure BondGraph (n m : ℕ) where
  src : Fin m → Fin n
  dst : Fin m → Fin n

/-- The phase difference across bond `e`. -/
def bondDiff (g : BondGraph n m) (φ : Fin n → ℝ) (e : Fin m) : ℝ := φ (g.src e) - φ (g.dst e)

/-- Edge-form Kuramoto energy `H(φ,k) = −Σ_e k_e cos Δφ_e`. -/
def energy (g : BondGraph n m) (φ : Fin n → ℝ) (k : Fin m → ℝ) : ℝ :=
  -∑ e, k e * Real.cos (bondDiff g φ e)

/-- `∂H/∂φ_i = Σ_e k_e sin Δφ_e ([i = src e] − [i = dst e])`. -/
def phaseGrad (g : BondGraph n m) (φ : Fin n → ℝ) (k : Fin m → ℝ) (i : Fin n) : ℝ :=
  ∑ e, k e * Real.sin (bondDiff g φ e) *
    ((if i = g.src e then (1 : ℝ) else 0) - (if i = g.dst e then (1 : ℝ) else 0))

/-- The key index swap: `Σ_i v_i ∂H/∂φ_i = Σ_e k_e sin Δφ_e (v_{src e} − v_{dst e})`. -/
theorem sum_mul_phaseGrad (g : BondGraph n m) (φ v : Fin n → ℝ) (k : Fin m → ℝ) :
    ∑ i, v i * phaseGrad g φ k i =
      ∑ e, k e * Real.sin (bondDiff g φ e) * (v (g.src e) - v (g.dst e)) := by
  unfold phaseGrad
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun e _ => ?_
  have h1 : ∑ i, v i * (k e * Real.sin (bondDiff g φ e) *
      ((if i = g.src e then (1 : ℝ) else 0) - (if i = g.dst e then (1 : ℝ) else 0))) =
      k e * Real.sin (bondDiff g φ e) *
        (∑ i, (if i = g.src e then v i else 0) - ∑ i, (if i = g.dst e then v i else 0)) := by
    rw [mul_sub, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    split_ifs <;> ring
  rw [h1, Finset.sum_ite_eq' Finset.univ (g.src e) v, Finset.sum_ite_eq' Finset.univ (g.dst e) v]
  simp

/-- **Joint dissipation identity (general mobility).** Phases follow the Kuramoto flow `φ̇ = −∂H/∂φ`; couplings follow
the mobility-weighted gradient `k̇_e = −m_e (u(k_e) − cos Δφ_e)` of `G = H + Σ_e U(k_e)`, with `U′ = u`. Then
`d/dt G = −Σ_i (∂H/∂φ_i)² − Σ_e m_e (u(k_e) − cos Δφ_e)²` exactly, with the alignment moving with the phases. -/
theorem joint_dissipation (g : BondGraph n m) (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ)
    (U u mob : ℝ → ℝ) (t : ℝ)
    (hφ : ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (-(mob (k t e)) * (u (k t e) - Real.cos (bondDiff g (φ t) e))) t)
    (hU : ∀ e, HasDerivAt U (u (k t e)) (k t e)) :
    HasDerivAt (fun s => energy g (φ s) (k s) + ∑ e, U (k s e))
      (-(∑ i, phaseGrad g (φ t) (k t) i ^ 2) -
        ∑ e, mob (k t e) * (u (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) t := by
  set kd : Fin m → ℝ := fun e => -(mob (k t e)) * (u (k t e) - Real.cos (bondDiff g (φ t) e)) with hkd
  set φd : Fin n → ℝ := fun i => -phaseGrad g (φ t) (k t) i with hφd
  -- each bond term of the energy
  have hbond : ∀ e, HasDerivAt (fun s => k s e * Real.cos (bondDiff g (φ s) e))
      (kd e * Real.cos (bondDiff g (φ t) e) +
        k t e * (-Real.sin (bondDiff g (φ t) e) * (φd (g.src e) - φd (g.dst e)))) t := by
    intro e
    have hd : HasDerivAt (fun s => bondDiff g (φ s) e) (φd (g.src e) - φd (g.dst e)) t :=
      (hφ (g.src e)).sub (hφ (g.dst e))
    have hc : HasDerivAt (fun s => Real.cos (bondDiff g (φ s) e))
        (-Real.sin (bondDiff g (φ t) e) * (φd (g.src e) - φd (g.dst e))) t := by
      exact (Real.hasDerivAt_cos (bondDiff g (φ t) e)).comp t hd
    exact (hk e).mul hc
  have hE : HasDerivAt (fun s => energy g (φ s) (k s))
      (-∑ e, (kd e * Real.cos (bondDiff g (φ t) e) +
        k t e * (-Real.sin (bondDiff g (φ t) e) * (φd (g.src e) - φd (g.dst e))))) t := by
    have := (HasDerivAt.sum (u := Finset.univ) (fun e _ => hbond e)).neg
    unfold energy
    convert this using 1
    funext s
    simp
  have hUs : HasDerivAt (fun s => ∑ e, U (k s e)) (∑ e, u (k t e) * kd e) t := by
    have := HasDerivAt.sum (u := Finset.univ) (fun e _ => (hU e).comp t (hk e))
    convert this using 1
    funext s
    simp
  refine (hE.add hUs).congr_deriv ?_
  -- algebra: collect the phase part and the coupling part
  have hswap := sum_mul_phaseGrad g (φ t) φd (k t)
  have hphase : ∑ e, k t e * Real.sin (bondDiff g (φ t) e) * (φd (g.src e) - φd (g.dst e)) =
      -∑ i, phaseGrad g (φ t) (k t) i ^ 2 := by
    rw [← hswap, ← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp only [hφd]; ring
  have hcoup : ∑ e, (-(kd e * Real.cos (bondDiff g (φ t) e)) + u (k t e) * kd e) =
      -∑ e, mob (k t e) * (u (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2 := by
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun e _ => ?_
    simp only [hkd]; ring
  have hsplit : -∑ e, (kd e * Real.cos (bondDiff g (φ t) e) +
        k t e * (-Real.sin (bondDiff g (φ t) e) * (φd (g.src e) - φd (g.dst e)))) +
      ∑ e, u (k t e) * kd e =
      ∑ e, (-(kd e * Real.cos (bondDiff g (φ t) e)) + u (k t e) * kd e) +
        ∑ e, k t e * Real.sin (bondDiff g (φ t) e) * (φd (g.src e) - φd (g.dst e)) := by
    rw [← Finset.sum_neg_distrib, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun e _ => ?_
    ring
  rw [hsplit, hcoup, hphase]
  ring

/-- **Joint descent.** With nonnegative mobilities, `G = H + Σ U(k_e)` is non-increasing along the joint flow. -/
theorem joint_descent (g : BondGraph n m) (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ)
    (U u mob : ℝ → ℝ) (t : ℝ)
    (hφ : ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (-(mob (k t e)) * (u (k t e) - Real.cos (bondDiff g (φ t) e))) t)
    (hU : ∀ e, HasDerivAt U (u (k t e)) (k t e))
    (hmob : ∀ e, 0 ≤ mob (k t e)) :
    deriv (fun s => energy g (φ s) (k s) + ∑ e, U (k s e)) t ≤ 0 := by
  rw [(joint_dissipation g φ k U u mob t hφ hk hU).deriv]
  have h1 : 0 ≤ ∑ i, phaseGrad g (φ t) (k t) i ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have h2 : 0 ≤ ∑ e, mob (k t e) * (u (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2 :=
    Finset.sum_nonneg fun e _ => mul_nonneg (hmob e) (sq_nonneg _)
  linarith

/-! ### The instance: the spine's bulk A_K is this coupling law -/

/-- The coupling mobility of the bulk CLR: `m(k) = η·R₀(k)`. -/
def clrMobility (η k : ℝ) : ℝ := η * Bessel.R0 k

/-- The cost slope `U′(k) = 2k / (r·R₀(k))`. -/
def clrCostSlope (r k : ℝ) : ℝ := 2 * k / (r * Bessel.R0 k)

/-- **A_K is the mobility-weighted gradient.** For `k > 0` and `r ≠ 0`, the spine's bulk drift
`η[R₀(k)·c − 2k/r]` (`clrDrift`, `CLR.lean`) equals `−η R₀(k)·(U′(k) − c)` with `U′ = clrCostSlope r`. -/
theorem clrDrift_eq_mobility_form (η r c k : ℝ) (hk : 0 < k) (hr : r ≠ 0) :
    clrDrift η r c k = -(clrMobility η k) * (clrCostSlope r k - c) := by
  have hR : Bessel.R0 k ≠ 0 := (div_pos (Bessel.I1_pos k hk) (Bessel.I0_pos k)).ne'
  unfold clrDrift clrMobility clrCostSlope
  field_simp
  ring

/-- The mobility is nonnegative on nonnegative learning rates and positive couplings. -/
theorem clrMobility_nonneg (η k : ℝ) (hη : 0 ≤ η) (hk : 0 < k) : 0 ≤ clrMobility η k :=
  mul_nonneg hη (div_pos (Bessel.I1_pos k hk) (Bessel.I0_pos k)).le

/-- The structure cost `U(k) = ∫₁^k 2s/(r·R₀(s)) ds` (defined up to the irrelevant constant fixed by the base point 1). -/
def clrCost (r k : ℝ) : ℝ := ∫ s in (1 : ℝ)..k, clrCostSlope r s

/-- `U′ = clrCostSlope` on `k > 0` (fundamental theorem of calculus; the slope is continuous where `R₀ > 0`). -/
theorem clrCost_hasDerivAt (r k : ℝ) (hk : 0 < k) : HasDerivAt (clrCost r) (clrCostSlope r k) k := by
  have hcont : ContinuousOn (clrCostSlope r) (Set.Ioi 0) := by
    intro x hx
    have hR : Bessel.R0 x ≠ 0 := (div_pos (Bessel.I1_pos x hx) (Bessel.I0_pos x)).ne'
    unfold clrCostSlope
    by_cases hr : r = 0
    · subst hr; simpa using continuousWithinAt_const
    · exact ((continuous_const.mul continuous_id).continuousAt.div
        (continuous_const.mul Bessel.continuous_R0).continuousAt (mul_ne_zero hr hR)).continuousWithinAt
  have hsub : Set.uIcc (1 : ℝ) k ⊆ Set.Ioi 0 := by
    intro x hx
    rcases Set.mem_uIcc.mp hx with h | h
    · exact lt_of_lt_of_le one_pos h.1
    · exact lt_of_lt_of_le hk h.1
  have hint : IntervalIntegrable (clrCostSlope r) MeasureTheory.volume 1 k :=
    (hcont.mono hsub).intervalIntegrable
  have hmeas : StronglyMeasurableAtFilter (clrCostSlope r) (nhds k) MeasureTheory.volume :=
    hcont.stronglyMeasurableAtFilter isOpen_Ioi k hk
  exact intervalIntegral.integral_hasDerivAt_right hint hmeas (hcont.continuousAt (isOpen_Ioi.mem_nhds hk))

/-- Free coherence capital `𝒞(φ,k) = Σ_e k_e cos Δφ_e − Σ_e U(k_e)`: alignment × richness (`Σ_e k_e cos Δφ_e = S·Ā`)
net of the convex structure cost `U`. -/
def freeCapital (g : BondGraph n m) (r : ℝ) (φ : Fin n → ℝ) (k : Fin m → ℝ) : ℝ :=
  ∑ e, k e * Real.cos (bondDiff g φ e) - ∑ e, clrCost r (k e)

/-- **JOINT COHERENCE ASCENT.** Phases follow the spine's A_φ (Kuramoto, identical frequencies); couplings follow the
bulk A_K (`k̇_e = clrDrift η r (cos Δφ_e) k_e`). Along any trajectory whose couplings are positive, with `η ≥ 0` and
`r ≠ 0`, the free coherence capital has derivative
`Σ_i (∂H/∂φ_i)² + Σ_e η R₀(k_e)(U′(k_e) − cos Δφ_e)² ≥ 0`: it never decreases. The alignment moves with the phases;
no timescale separation is assumed. -/
theorem joint_coherence_ascent (g : BondGraph n m) (η r : ℝ) (hη : 0 ≤ η) (hr : r ≠ 0)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (hpos : ∀ e, 0 < k t e)
    (hφ : ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e) (clrDrift η r (Real.cos (bondDiff g (φ t) e)) (k t e)) t) :
    HasDerivAt (fun s => freeCapital g r (φ s) (k s))
        (∑ i, phaseGrad g (φ t) (k t) i ^ 2 +
          ∑ e, clrMobility η (k t e) * (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) t ∧
      0 ≤ deriv (fun s => freeCapital g r (φ s) (k s)) t := by
  have hk' : ∀ e, HasDerivAt (fun s => k s e)
      (-(clrMobility η (k t e)) * (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e))) t := by
    intro e
    rw [← clrDrift_eq_mobility_form η r _ _ (hpos e) hr]
    exact hk e
  have hU : ∀ e, HasDerivAt (clrCost r) (clrCostSlope r (k t e)) (k t e) :=
    fun e => clrCost_hasDerivAt r (k t e) (hpos e)
  have hG := joint_dissipation g φ k (clrCost r) (clrCostSlope r) (clrMobility η) t hφ hk' hU
  have hneg : HasDerivAt (fun s => freeCapital g r (φ s) (k s))
      (∑ i, phaseGrad g (φ t) (k t) i ^ 2 +
        ∑ e, clrMobility η (k t e) * (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) t := by
    have := hG.neg
    convert this using 1
    · funext s; simp only [Pi.neg_apply]; unfold freeCapital energy; ring
    · ring
  refine ⟨hneg, ?_⟩
  rw [hneg.deriv]
  have h1 : 0 ≤ ∑ i, phaseGrad g (φ t) (k t) i ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have h2 : 0 ≤ ∑ e, clrMobility η (k t e) * (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2 :=
    Finset.sum_nonneg fun e _ => mul_nonneg (clrMobility_nonneg η _ hη (hpos e)) (sq_nonneg _)
  linarith

/-- Node records. -/
def node_joint_dissipation : NodeMeta :=
  { decl := ``joint_dissipation, rung := 0, kind := .proven, root := .rooted,
    title := "Joint dissipation: Kuramoto phases + mobility-weighted coupling gradient descend G = H + ΣU at rate −‖∂H/∂φ‖² − Σ m(U′−c)² (living alignment)",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §4, §8 (Theorem L, A_K)" }

def node_clrDrift_eq_mobility_form : NodeMeta :=
  { decl := ``clrDrift_eq_mobility_form, rung := 0, kind := .proven, root := .rooted,
    title := "A_K bulk drift η[R₀c − 2k/r] = −ηR₀(k)(U′(k) − c), U′ = 2k/(rR₀): the CLR is the natural gradient of the joint functional",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §3 (A_K; 'plausibly derivable as ∇_K C')" }

def node_joint_coherence_ascent : NodeMeta :=
  { decl := ``joint_coherence_ascent, rung := 0, kind := .proven, root := .rooted,
    title := "JOINT COHERENCE ASCENT: under A_φ (identical ω) + bulk A_K with positive couplings, free capital Σk cosΔφ − ΣU(k) never decreases",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §4 Theorem L (non-circular joint form; scope: bulk channel, a≡1, deterministic)" }

end

end JointCoherenceAscent

end Foundation.Rung0
