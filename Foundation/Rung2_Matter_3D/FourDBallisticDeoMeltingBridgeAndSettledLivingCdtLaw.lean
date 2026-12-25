import Foundation.Meta
import Foundation.Rung0_Substrate.WeylDenominator
import Foundation.Rung2_Matter_3D.FourDRelaxedNonWrappingCdtAndAutonomousFluidActiveControlLaw

/-!
# Module 122 (Rung 2.25 / `Target 3C-2` — Non-Reversible Ballistic DEO Parallel Tempering,
# Exact Equi-Rejection Optimality, Joint `(V, κ_0, Δ, K_4, ε)` Coupling-Bridge Detailed Balance,
# Settled Living `CliffordCLR` Separation, and Multi-RT Continuum Gating: `EXP-LP-122`)

**Core Paradigm:** "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
ALWAYS ON A LIVING LATTICE (`dK/dt ≠ 0`)."

**Scientific Purpose (`Target 3C-2` Follow-Up & Paper 07F M2 Coupling Settlement):**
In the preceding baseline `EXP-LP-120A` (locked at commit `efa41c33f`), centered non-wrapping
`V-PT` using randomized EO/OE double sweeps achieved `4/4` non-wrapping profiles with minimum
adjacent acceptance `0.08212` (at `5k`) and maximum walker spans of `14/17` (Warm) and `12/17`
(Cold) at `12.5k`, yet hit three concrete limitations:
1. Volume-only randomized EO/OE double-sweep `V-PT` produced `RT = 1/1` at `5k` and `RT = 0/0`
   at `6.5k`, `9k`, and `12.5k`;
2. Fixed `(κ_0, Δ) = (2.20, 0.60)` restricted tempering to volume shifts alone without a
   coupling-tempering (`κ_0`) bridge (note: in `EXP-LP-122`, fixed-`N_4` `κ_0 ∈ [2.20, 3.40]`
   markedly increases round-trip transport — `0 → 8 → 9` in Part 2 single-sweep comparison and
   `36` total RTs in Part 4 — yet direct top-slot replay on `5k` measures `N32/N41 ≈ 0.675–0.680`
   and `0/30` Phase-A frames vs. the `< 0.20` Phase-A threshold, so verified Phase-A melting and
   droplet-memory erasure are explicitly NOT claimed);
3. In `EXP-LP-120A` Part 2, the Living `CliffordCLR` (`dK/dt ≠ 0`) 3-arm run already executed with
   strict inter-slice teleportation `T_strict(28 ⊕ 82)` active (`TELEPORT_PERMILLE = 40` inherited
   from `EXP-LP-119`), but over `8.16M` moves/chain left a residual two-start `κ_0` gap (`0.1312`)
   and tail half-drift (`0.1314`). `EXP-LP-122` Part 3's tighter bare-coupling settlement
   (`gap = 0.0009`, `half-drift = 0.0035`) accompanies longer relaxation (`24M` moves/chain),
   `TELE_PERMILLE = 20`, and 2-point epoch averaging together (without isolating individual causal
   factors), while spatial-geometry `R1` hysteresis remains open (`R1_living_wc_gap = 0.1159`).

Module 122 formalizes the exact closed-form Markov, optimization, joint-action swap, interval
separation, and strengthened continuum-gating laws accompanying `EXP-LP-122`:

Structure of Module 122 (5 registered nodes: 3 `.mathematics` + 2 `.rooted` `eft_interface_bridged`):
1. **Part 1 (`.mathematics` — Non-Reversible DEO Global Balance, Ballistic Speedup & Equi-Rejection):**
   - **(1A)** Exact global balance of finite-state Markov kernel composition: any row-stochastic
     detailed-balance kernel preserves stationary measure `π`, and the lifted 4-factor deterministic
     even-odd (`DEO`) round `P_odd ∘ K_loc ∘ P_even ∘ K_loc` strictly preserves `π` identically
     whenever `K_loc, P_even, P_odd` each preserve `π` — accompanied by an explicit 3-state witness
     proving `P_even ∘ P_odd` genuinely breaks detailed balance while preserving uniform `π`;
   - **(1B)** Exact Syed–Bouchard-Côté–Deligiannidis–Doucet (*JRSS-B* 2022) ballistic-vs.-diffusive
     round-trip rate inequality: for `N ≥ 2` gaps and rejection rates `r_k ∈ [0, 1)` with ladder
     impedance `I(r) = ∑_k r_k / (1 - r_k)`,
     `0 < τ_SEO(N, r) < τ_DEO(N, r) ≤ 1/2` and `τ_DEO / τ_SEO = (N + I(r)) / (1 + I(r))`;
   - **(1C)** Exact Cauchy–Schwarz equi-rejection optimality and uniqueness: for `N ≥ 1`,
     `r_k ∈ [0, 1)`, and total barrier `Λ = ∑_k r_k < N`,
     `I(r) ≥ (N Λ) / (N - Λ)` and `τ_DEO(N, r) ≤ (N - Λ) / (2 (N + (N - 1) Λ))`, with equality
     **if and only if** `∀ k, r_k = Λ / N`.
   *(Hard boundary: exact finite-state Markov and Syed-et-al. idealized asymptotic round-trip laws;
   empirical 4D CDT round-trip rates, bake-off gains, and acceptance profiles are audited in
   `EXP-LP-122`.)*
2. **Part 2 (`.mathematics` — Exact Joint `(V, κ_0, Δ, K_4, ε)` Coupling-Bridge Swap Law):**
   - **(2A)** Exact bilinear decomposition, involution antisymmetry (`A ↔ B`), and pure-`κ_0`
     specialization `ΔS = (κ_{0,a} - κ_{0,b})(N_{0,A} - N_{0,B})` of the full 5-parameter 4D CDT
     swap action difference `jointSwapDeltaS122`;
   - **(2B)** Exact pairwise Metropolis detailed balance under arbitrary joint `(κ_0, K_4, Δ, ε, V)`
     slot parameters;
   - **(2C)** Exact small-volume coupling-bridge barrier reduction: under linear-in-volume vertex
     variance `Var(N_0) = σ_0^2 V`, crossing `Δκ_0 ≠ 0` at `0 < V_min < V_0` reduces the expected
     quadratic swap barrier strictly by factor `V_min / V_0 < 1` and strictly increases `exp(-B)`.
   *(Hard boundary: exact bare-action algebraic, Metropolis DB, and Gaussian variance-scaling laws;
   realized non-Gaussian 4D CDT `N_0` fluctuations and empirical top-slot phase diagnostics —
   which did NOT reach Phase A at `κ_0 = 3.40` — are audited in `EXP-LP-122` and its R2 correction.)*
3. **Part 3 (`.mathematics` — Settled Living `CliffordCLR` Separation & 4-Gate Continuum Qualification):**
   - **(3A)** Conditional Living `CliffordCLR` Bessel root ordering (`K_liv < K_1` above `c · r > 4`)
     combined with settled two-start interval separation: when `|K_A - K_B| ≤ δ < m` and both starts
     lie at least `m` below `K_1`, then `max K_A K_B < K_1`, their midpoint stays at least `m` below
     `K_1`, and both `±δ` residual bands remain strictly disjoint from `K_1`;
   - **(3B)** Strengthened 4-gate continuum qualification `continuumPointQualified122` requiring
     non-wrapping (`T_blob < T`), multi-round-trip mixing (`2 ≤ rt_min`), closed two-start gap
     (`gap ≤ tol`), and bounded tail half-drift (`half_drift ≤ drift_tol`): strictly implies Module
     120's `continuumPointQualified` and strictly disqualifies any wrapped, single-RT (`rt_min = 1`),
     zero-RT (`rt_min = 0`), unclosed, or drifting volume point.
4. **Part 4 (`.rooted`, `eft_interface_bridged`):** Constructive bridge (`Part 4A`) and non-vacuous
   existence witness (`Part 4B`) instantiating any Rung-0 `SubstrateSpec S` (`r_4D = 5, r_5D = 7`)
   via Module 120 onto Parts 1–3.
-/

namespace Foundation.Rung2.FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw

open Foundation.Meta
open Foundation.Bessel
open Foundation.Rung0
open Foundation.Rung2.UnifiedPhysicsInterface
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
open Foundation.Rung2.LivingAutonomousSingleGraphSelfGravitationLaw
open Foundation.Rung2.LivingJointVariationalAdjointAnisotropicHopAndShapiroLaw
open Foundation.Rung2.FourDNonLocalTeleportAndVolumeTemperingRelaxationLaw
open Foundation.Rung2.FourDRelaxedNonWrappingCdtAndAutonomousFluidActiveControlLaw

noncomputable section

/-! ##########################################################################################
    PART 1: NON-REVERSIBLE DEO GLOBAL BALANCE, BALLISTIC SPEEDUP & EQUI-REJECTION OPTIMALITY
    ########################################################################################## -/

section Part1NonReversibleDeoAndEquiRejection

/-- Global balance (stationarity preservation) for a finite-state Markov transition kernel `K`
with respect to a target distribution `π`: `∑_x π(x) K(x, y) = π(y)`. -/
def preservesStationary {α : Type*} [Fintype α] (π : α → ℝ) (K : α → α → ℝ) : Prop :=
  ∀ y : α, (∑ x : α, π x * K x y) = π y

/-- Pairwise detailed balance (reversibility) for `K` with respect to `π`. -/
def detailedBalance {α : Type*} (π : α → ℝ) (K : α → α → ℝ) : Prop :=
  ∀ x y : α, π x * K x y = π y * K y x

/-- Row-stochasticity of a finite-state kernel `K`: `∑_y K(x, y) = 1`. -/
def rowStochastic {α : Type*} [Fintype α] (K : α → α → ℝ) : Prop :=
  ∀ x : α, (∑ y : α, K x y) = 1

/-- Matrix composition of two finite-state Markov transition kernels `(K₁ ∘ K₂)(x, z) = ∑_y K₁(x, y) K₂(y, z)`. -/
def markovComp {α : Type*} [Fintype α] (K₁ K₂ : α → α → ℝ) (x z : α) : ℝ :=
  ∑ y : α, K₁ x y * K₂ y z

/-- Full 2-step non-reversible Deterministic Even-Odd (`DEO`) parallel-tempering cycle:
`K_loc` → `P_even` → `K_loc` → `P_odd`. -/
def deoRoundKernel {α : Type*} [Fintype α] (K_loc P_even P_odd : α → α → ℝ) : α → α → ℝ :=
  markovComp (markovComp (markovComp K_loc P_even) K_loc) P_odd

/-- Concrete 3-state even-pair involution kernel swapping `0 ↔ 1` and fixing `2`. -/
def swapEven3 (x y : Fin 3) : ℝ :=
  if (x.val = 0 ∧ y.val = 1) ∨ (x.val = 1 ∧ y.val = 0) ∨ (x.val = 2 ∧ y.val = 2) then 1 else 0

/-- Concrete 3-state odd-pair involution kernel swapping `1 ↔ 2` and fixing `0`. -/
def swapOdd3 (x y : Fin 3) : ℝ :=
  if (x.val = 0 ∧ y.val = 0) ∨ (x.val = 1 ∧ y.val = 2) ∨ (x.val = 2 ∧ y.val = 1) then 1 else 0

/-- Uniform stationary distribution `1 / 3` on `Fin 3`. -/
def unif3 (_ : Fin 3) : ℝ := (1 : ℝ) / 3

/-- Syed et al. (2022) ladder communication impedance `I(r) = ∑_{k=0}^{N-1} r_k / (1 - r_k)` for
`N` adjacent gaps with per-gap rejection rates `r_k ∈ [0, 1)`. -/
def ladderImpedance {N : ℕ} (r : Fin N → ℝ) : ℝ :=
  ∑ k : Fin N, r k / (1 - r k)

/-- Idealized reversible Stochastic Even-Odd (`SEO`) asymptotic round-trip rate per swap sweep:
`τ_SEO(N, r) = 1 / (2 (N + I(r)))`. -/
def seoRoundTripRate (N : ℕ) (r : Fin N → ℝ) : ℝ :=
  1 / (2 * ((N : ℝ) + ladderImpedance r))

/-- Idealized non-reversible Deterministic Even-Odd (`DEO`) asymptotic round-trip rate per swap
sweep: `τ_DEO(N, r) = 1 / (2 (1 + I(r)))`. -/
def deoRoundTripRate (N : ℕ) (r : Fin N → ℝ) : ℝ :=
  1 / (2 * (1 + ladderImpedance r))

/-- Closed-form equi-rejection optimal `DEO` round-trip rate for `N` gaps and total rejection
barrier `Λ = ∑_k r_k < N`: `τ_DEO*(N, Λ) = (N - Λ) / (2 (N + (N - 1) Λ))`. -/
def deoEquiRejectionOptRate (N : ℕ) (Λ : ℝ) : ℝ :=
  ((N : ℝ) - Λ) / (2 * ((N : ℝ) + ((N : ℝ) - 1) * Λ))

private lemma preservesStationary_of_db {α : Type*} [Fintype α] {π : α → ℝ} {K : α → α → ℝ}
    (hdb : detailedBalance π K) (hrow : rowStochastic K) :
    preservesStationary π K := by
  intro y
  calc
    ∑ x : α, π x * K x y = ∑ x : α, π y * K y x :=
      Finset.sum_congr rfl fun x _ => hdb x y
    _ = π y * ∑ x : α, K y x := (Finset.mul_sum _ _ _).symm
    _ = π y * 1 := by rw [hrow y]
    _ = π y := mul_one _

private lemma preservesStationary_comp {α : Type*} [Fintype α] {π : α → ℝ}
    {K₁ K₂ : α → α → ℝ}
    (h1 : preservesStationary π K₁) (h2 : preservesStationary π K₂) :
    preservesStationary π (markovComp K₁ K₂) := by
  intro z
  unfold markovComp
  calc
    ∑ x : α, π x * ∑ y : α, K₁ x y * K₂ y z
      = ∑ x : α, ∑ y : α, (π x * K₁ x y) * K₂ y z := by
          refine Finset.sum_congr rfl fun x _ => ?_
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun y _ => ?_
          ring
    _ = ∑ y : α, ∑ x : α, (π x * K₁ x y) * K₂ y z := Finset.sum_comm
    _ = ∑ y : α, (∑ x : α, π x * K₁ x y) * K₂ y z := by
          refine Finset.sum_congr rfl fun y _ => (Finset.sum_mul _ _ _).symm
    _ = ∑ y : α, π y * K₂ y z := Finset.sum_congr rfl fun y _ => by rw [h1 y]
    _ = π z := h2 z

private lemma cauchy_schwarz_reciprocal_identity {N : ℕ} (u : Fin N → ℝ)
    (hu : ∀ k : Fin N, 0 < u k) :
    let S : ℝ := ∑ k : Fin N, u k
    ∑ k : Fin N, ((N : ℝ) * u k - S) ^ 2 / u k =
      S * (S * (∑ k : Fin N, 1 / u k) - (N : ℝ) ^ 2) := by
  intro S
  have hterm : ∀ k : Fin N,
      ((N : ℝ) * u k - S) ^ 2 / u k =
        (N : ℝ) ^ 2 * u k - 2 * (N : ℝ) * S + S ^ 2 * (1 / u k) := by
    intro k
    have hne : u k ≠ 0 := (hu k).ne'
    field_simp [hne]
    ring
  calc
    ∑ k : Fin N, ((N : ℝ) * u k - S) ^ 2 / u k
      = ∑ k : Fin N, ((N : ℝ) ^ 2 * u k - 2 * (N : ℝ) * S + S ^ 2 * (1 / u k)) :=
          Finset.sum_congr rfl fun k _ => hterm k
    _ = (∑ k : Fin N, (N : ℝ) ^ 2 * u k) - (∑ _k : Fin N, 2 * (N : ℝ) * S) +
          (∑ k : Fin N, S ^ 2 * (1 / u k)) := by
          rw [Finset.sum_add_distrib, Finset.sum_sub_distrib]
    _ = (N : ℝ) ^ 2 * S - (N : ℝ) * (2 * (N : ℝ) * S) + S ^ 2 * (∑ k : Fin N, 1 / u k) := by
          have h1 : (∑ k : Fin N, (N : ℝ) ^ 2 * u k) = (N : ℝ) ^ 2 * S := by
            rw [← Finset.mul_sum]
          have h2 : (∑ _k : Fin N, 2 * (N : ℝ) * S) = (N : ℝ) * (2 * (N : ℝ) * S) := by
            rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
          have h3 : (∑ k : Fin N, S ^ 2 * (1 / u k)) = S ^ 2 * (∑ k : Fin N, 1 / u k) := by
            rw [← Finset.mul_sum]
          rw [h1, h2, h3]
    _ = S * (S * (∑ k : Fin N, 1 / u k) - (N : ℝ) ^ 2) := by ring

/-- **Part 1 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(1A) Exact Non-Reversible DEO Global Balance & Concrete Non-Reversibility Witness:**
  Any row-stochastic detailed-balance kernel preserves `π`; `deoRoundKernel K_loc P_even P_odd`
  strictly preserves `π` whenever `K_loc, P_even, P_odd` each preserve `π`; and on `Fin 3`,
  `swapEven3` and `swapOdd3` each satisfy detailed balance and row-stochasticity for `unif3`,
  their composition `markovComp swapEven3 swapOdd3` preserves `unif3`, yet breaks detailed balance
  (`unif3 0 * (swapEven3 ∘ swapOdd3)(0, 2) ≠ unif3 2 * (swapEven3 ∘ swapOdd3)(2, 0)`);
- **(1B) Syed et al. (2022) Ballistic-vs.-Diffusive Speedup:** For all `N ≥ 2` and `r_k ∈ [0, 1)`,
  `0 ≤ I(r)`, `0 < τ_SEO(N, r) < τ_DEO(N, r) ≤ 1 / 2`, and
  `τ_DEO(N, r) / τ_SEO(N, r) = (N + I(r)) / (1 + I(r))`;
- **(1C) Exact Cauchy–Schwarz Equi-Rejection Optimality & Uniqueness:** For all `N ≥ 1` and
  `r_k ∈ [0, 1)` with `Λ = ∑_k r_k`, we have `Λ < N`, `(N Λ) / (N - Λ) ≤ I(r)`,
  `τ_DEO(N, r) ≤ τ_DEO*(N, Λ)`, and equality `τ_DEO(N, r) = τ_DEO*(N, Λ)` holds **if and only if**
  `∀ k, r_k = Λ / N`. -/
theorem nonreversible_deo_global_balance_ballistic_speedup_and_equirejection_law :
    ((∀ {α : Type} [Fintype α] (π : α → ℝ) (K : α → α → ℝ),
        detailedBalance π K → rowStochastic K → preservesStationary π K) ∧
      (∀ {α : Type} [Fintype α] (π : α → ℝ) (K_loc P_even P_odd : α → α → ℝ),
        preservesStationary π K_loc → preservesStationary π P_even → preservesStationary π P_odd →
        preservesStationary π (deoRoundKernel K_loc P_even P_odd)) ∧
      (detailedBalance unif3 swapEven3 ∧ rowStochastic swapEven3 ∧
        detailedBalance unif3 swapOdd3 ∧ rowStochastic swapOdd3 ∧
        preservesStationary unif3 (markovComp swapEven3 swapOdd3) ∧
        unif3 0 * markovComp swapEven3 swapOdd3 0 2 ≠
          unif3 2 * markovComp swapEven3 swapOdd3 2 0)) ∧
    (∀ (N : ℕ) (r : Fin N → ℝ), 2 ≤ N → (∀ k, 0 ≤ r k ∧ r k < 1) →
      0 ≤ ladderImpedance r ∧
      0 < seoRoundTripRate N r ∧
      seoRoundTripRate N r < deoRoundTripRate N r ∧
      deoRoundTripRate N r ≤ 1 / 2 ∧
      deoRoundTripRate N r / seoRoundTripRate N r =
        ((N : ℝ) + ladderImpedance r) / (1 + ladderImpedance r)) ∧
    (∀ (N : ℕ) (r : Fin N → ℝ), 1 ≤ N → (∀ k, 0 ≤ r k ∧ r k < 1) →
      let Λ : ℝ := ∑ k : Fin N, r k
      Λ < (N : ℝ) ∧
      ((N : ℝ) * Λ) / ((N : ℝ) - Λ) ≤ ladderImpedance r ∧
      deoRoundTripRate N r ≤ deoEquiRejectionOptRate N Λ ∧
      (deoRoundTripRate N r = deoEquiRejectionOptRate N Λ ↔ ∀ k : Fin N, r k = Λ / (N : ℝ))) := by
  refine ⟨⟨?_, ?_, ?_⟩, ?_, ?_⟩
  · intro α _ π K hdb hrow
    exact preservesStationary_of_db hdb hrow
  · intro α _ π K_loc P_even P_odd hloc hev hodd
    unfold deoRoundKernel
    exact preservesStationary_comp
      (preservesStationary_comp (preservesStationary_comp hloc hev) hloc) hodd
  · have hdbE : detailedBalance unif3 swapEven3 := by
      intro x y
      fin_cases x <;> fin_cases y <;> norm_num [unif3, swapEven3]
    have hrowE : rowStochastic swapEven3 := by
      intro x
      rw [Fin.sum_univ_three]
      fin_cases x <;> norm_num [swapEven3]
    have hdbO : detailedBalance unif3 swapOdd3 := by
      intro x y
      fin_cases x <;> fin_cases y <;> norm_num [unif3, swapOdd3]
    have hrowO : rowStochastic swapOdd3 := by
      intro x
      rw [Fin.sum_univ_three]
      fin_cases x <;> norm_num [swapOdd3]
    have hpres : preservesStationary unif3 (markovComp swapEven3 swapOdd3) :=
      preservesStationary_comp (preservesStationary_of_db hdbE hrowE)
        (preservesStationary_of_db hdbO hrowO)
    have hneq :
        unif3 0 * markovComp swapEven3 swapOdd3 0 2 ≠
          unif3 2 * markovComp swapEven3 swapOdd3 2 0 := by
      unfold markovComp
      rw [Fin.sum_univ_three, Fin.sum_univ_three]
      norm_num [unif3, swapEven3, swapOdd3]
    exact ⟨hdbE, hrowE, hdbO, hrowO, hpres, hneq⟩
  · intro N r hN hr
    have hI_nonneg : 0 ≤ ladderImpedance r := by
      unfold ladderImpedance
      refine Finset.sum_nonneg fun k _ => ?_
      have hk := hr k
      exact div_nonneg hk.1 (by linarith)
    have hN_gt1 : (1 : ℝ) < (N : ℝ) := by exact_mod_cast (by omega : 1 < N)
    have hden_deo : 0 < 2 * (1 + ladderImpedance r) := by linarith
    have hden_seo : 0 < 2 * ((N : ℝ) + ladderImpedance r) := by linarith
    have hden_lt : 2 * (1 + ladderImpedance r) < 2 * ((N : ℝ) + ladderImpedance r) := by linarith
    unfold seoRoundTripRate deoRoundTripRate
    refine ⟨hI_nonneg, div_pos one_pos hden_seo,
      one_div_lt_one_div_of_lt hden_deo hden_lt, ?_, ?_⟩
    · rw [div_le_div_iff₀ hden_deo (by norm_num : (0 : ℝ) < 2)]
      linarith
    · have h1 : 1 + ladderImpedance r ≠ 0 := by linarith
      have h2 : (N : ℝ) + ladderImpedance r ≠ 0 := by linarith
      field_simp [h1, h2]
  · intro N r hN hr
    dsimp only
    set Λ : ℝ := ∑ k : Fin N, r k
    set u : Fin N → ℝ := fun k => 1 - r k
    have hu_pos : ∀ k : Fin N, 0 < u k := fun k => by
      dsimp only [u]; linarith [(hr k).2]
    have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (by omega : 0 < N)
    have hΛ_nonneg : 0 ≤ Λ := Finset.sum_nonneg fun k _ => (hr k).1
    have hS_eq : (∑ k : Fin N, u k) = (N : ℝ) - Λ := by
      calc
        ∑ k : Fin N, (1 - r k)
          = (∑ _k : Fin N, (1 : ℝ)) - ∑ k : Fin N, r k := by rw [Finset.sum_sub_distrib]
        _ = (N : ℝ) - Λ := by
            rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
    have hS_pos : 0 < (N : ℝ) - Λ := by
      rw [← hS_eq]
      have hne_univ : (Finset.univ : Finset (Fin N)).Nonempty := by
        refine ⟨⟨0, by omega⟩, Finset.mem_univ _⟩
      exact Finset.sum_pos (fun k _ => hu_pos k) hne_univ
    have hΛ_lt : Λ < (N : ℝ) := by linarith
    have hI_eq : ladderImpedance r = (∑ k : Fin N, 1 / u k) - (N : ℝ) := by
      unfold ladderImpedance
      have hpt : ∀ k : Fin N, r k / (1 - r k) = 1 / u k - 1 := by
        intro k
        have hne : u k ≠ 0 := (hu_pos k).ne'
        dsimp only [u] at hne ⊢
        field_simp [hne]
        ring
      calc
        ∑ k : Fin N, r k / (1 - r k)
          = ∑ k : Fin N, (1 / u k - 1) := Finset.sum_congr rfl fun k _ => hpt k
        _ = (∑ k : Fin N, 1 / u k) - ∑ _k : Fin N, (1 : ℝ) := by rw [Finset.sum_sub_distrib]
        _ = (∑ k : Fin N, 1 / u k) - (N : ℝ) := by
            rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
    have hcs := cauchy_schwarz_reciprocal_identity u hu_pos
    dsimp only at hcs
    rw [hS_eq] at hcs
    have hsum_nonneg : 0 ≤ ∑ k : Fin N, ((N : ℝ) * u k - ((N : ℝ) - Λ)) ^ 2 / u k :=
      Finset.sum_nonneg fun k _ => div_nonneg (sq_nonneg _) (le_of_lt (hu_pos k))
    have hprod_nonneg : 0 ≤ ((N : ℝ) - Λ) * (∑ k : Fin N, 1 / u k) - (N : ℝ) ^ 2 := by
      have hmul : 0 ≤ ((N : ℝ) - Λ) * (((N : ℝ) - Λ) * (∑ k : Fin N, 1 / u k) - (N : ℝ) ^ 2) := by
        linarith
      exact nonneg_of_mul_nonneg_right hmul hS_pos
    have hI_ge : ((N : ℝ) * Λ) / ((N : ℝ) - Λ) ≤ ladderImpedance r := by
      rw [hI_eq, div_le_iff₀ hS_pos]
      nlinarith
    have hden_opt_pos : 0 < (N : ℝ) + ((N : ℝ) - 1) * Λ := by
      have hN1 : (0 : ℝ) ≤ (N : ℝ) - 1 := by
        have : (1 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN
        linarith
      nlinarith
    have hone_plus_opt :
        1 + ((N : ℝ) * Λ) / ((N : ℝ) - Λ) = ((N : ℝ) + ((N : ℝ) - 1) * Λ) / ((N : ℝ) - Λ) := by
      field_simp [hS_pos.ne']
      ring
    have hopt_eq :
        deoEquiRejectionOptRate N Λ = 1 / (2 * (1 + ((N : ℝ) * Λ) / ((N : ℝ) - Λ))) := by
      unfold deoEquiRejectionOptRate
      rw [hone_plus_opt]
      field_simp [hS_pos.ne', hden_opt_pos.ne']
    have hden_lower_pos : 0 < 2 * (1 + ((N : ℝ) * Λ) / ((N : ℝ) - Λ)) := by
      rw [hone_plus_opt]
      exact mul_pos (by norm_num) (div_pos hden_opt_pos hS_pos)
    have hden_r_pos : 0 < 2 * (1 + ladderImpedance r) := by linarith
    have hrate_le : deoRoundTripRate N r ≤ deoEquiRejectionOptRate N Λ := by
      unfold deoRoundTripRate
      rw [hopt_eq]
      exact one_div_le_one_div_of_le hden_lower_pos (by linarith)
    refine ⟨hΛ_lt, hI_ge, hrate_le, ?_⟩
    constructor
    · intro heq
      unfold deoRoundTripRate at heq
      rw [hopt_eq] at heq
      have hden_eq : 2 * (1 + ladderImpedance r) = 2 * (1 + ((N : ℝ) * Λ) / ((N : ℝ) - Λ)) := by
        have hinv := congrArg Inv.inv heq
        simpa [one_div] using hinv
      have hI_eq_opt : ladderImpedance r = ((N : ℝ) * Λ) / ((N : ℝ) - Λ) := by linarith
      have hrecip_eq : ((N : ℝ) - Λ) * (∑ k : Fin N, 1 / u k) - (N : ℝ) ^ 2 = 0 := by
        rw [hI_eq] at hI_eq_opt
        have hmul : ((∑ k : Fin N, 1 / u k) - (N : ℝ)) * ((N : ℝ) - Λ) = (N : ℝ) * Λ := by
          exact (eq_div_iff hS_pos.ne').mp hI_eq_opt
        linarith
      have hsum_zero : ∑ k : Fin N, ((N : ℝ) * u k - ((N : ℝ) - Λ)) ^ 2 / u k = 0 := by
        rw [hcs, hrecip_eq, mul_zero]
      have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun k _ =>
        div_nonneg (sq_nonneg _) (le_of_lt (hu_pos k)))).mp hsum_zero
      intro k
      have hk0 : ((N : ℝ) * u k - ((N : ℝ) - Λ)) ^ 2 / u k = 0 := hall k (Finset.mem_univ k)
      have hsq0 : ((N : ℝ) * u k - ((N : ℝ) - Λ)) ^ 2 = 0 :=
        (div_eq_zero_iff.mp hk0).resolve_right (hu_pos k).ne'
      have hlin0 : (N : ℝ) * u k - ((N : ℝ) - Λ) = 0 := sq_eq_zero_iff.mp hsq0
      dsimp only [u] at hlin0
      have hNr : (N : ℝ) * r k = Λ := by linarith
      exact (eq_div_iff hN_pos.ne').mpr (by linarith)
    · intro hall
      have hsum_zero : ∑ k : Fin N, ((N : ℝ) * u k - ((N : ℝ) - Λ)) ^ 2 / u k = 0 := by
        refine Finset.sum_eq_zero fun k _ => ?_
        have hlin : (N : ℝ) * u k - ((N : ℝ) - Λ) = 0 := by
          dsimp only [u]
          rw [hall k]
          field_simp [hN_pos.ne']
          ring
        rw [hlin]
        simp
      have hrecip_zero : ((N : ℝ) - Λ) * (∑ k : Fin N, 1 / u k) - (N : ℝ) ^ 2 = 0 := by
        have hmul : ((N : ℝ) - Λ) * (((N : ℝ) - Λ) * (∑ k : Fin N, 1 / u k) - (N : ℝ) ^ 2) = 0 := by
          linarith
        exact (mul_eq_zero.mp hmul).resolve_left hS_pos.ne'
      have hI_opt : ladderImpedance r = ((N : ℝ) * Λ) / ((N : ℝ) - Λ) := by
        rw [hI_eq]
        exact (eq_div_iff hS_pos.ne').mpr (by linarith)
      unfold deoRoundTripRate
      rw [hopt_eq, hI_opt]

end Part1NonReversibleDeoAndEquiRejection

/-! ##########################################################################################
    PART 2: JOINT `(V, κ_0, Δ, K_4, ε)` COUPLING-BRIDGE SWAP LAW & SMALL-VOLUME SCALING
    ########################################################################################## -/

section Part2JointMeltingBridgeSwapAndBarrierScaling

/-- Exact full 5-parameter 4D CDT swap action difference
`ΔS_swap = (S_b(A) + S_a(B)) - (S_a(A) + S_b(B))` matching `genpt_action_120a` / `EXP-LP-122`. -/
def jointSwapDeltaS122
    (κ0_a K4_a Δ_a ε_a V_a κ0_b K4_b Δ_b ε_b V_b N0_A N41_A N32_A N0_B N41_B N32_B : ℝ) : ℝ :=
  (cdtTotalN4Action κ0_b K4_b Δ_b ε_b V_b N0_A N41_A N32_A +
    cdtTotalN4Action κ0_a K4_a Δ_a ε_a V_a N0_B N41_B N32_B) -
  (cdtTotalN4Action κ0_a K4_a Δ_a ε_a V_a N0_A N41_A N32_A +
    cdtTotalN4Action κ0_b K4_b Δ_b ε_b V_b N0_B N41_B N32_B)

/-- Exact pairwise Metropolis acceptance probability `min(1, exp(-ΔS))`. -/
def metroAccept122 (dS : ℝ) : ℝ :=
  min 1 (Real.exp (-dS))

/-- Expected quadratic swap barrier `(1 / 2) * (Δκ_0)^2 * σ_0^2 * V` for a pure `κ_0` step `Δκ_0`
under linear-in-volume vertex variance `Var(N_0) = σ_0^2 * V`. -/
def gaussianKappaSwapBarrier (dκ σ0_sq V : ℝ) : ℝ :=
  (1 / 2) * dκ ^ 2 * σ0_sq * V

/-- **Part 2 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(2A) Exact Bilinear Decomposition, Involution Antisymmetry & Pure-`κ_0` Specialization:**
  `jointSwapDeltaS122` decomposes identically into `N_0`, `N_4`, `N_{4,41}`, and quadratic volume
  differences, satisfies exact antisymmetry under configuration exchange `A ↔ B`, and reduces at
  fixed `(K_4, Δ, ε, V)` to `(κ_{0,a} - κ_{0,b}) * (N_{0,A} - N_{0,B})`;
- **(2B) Exact Full-Action Pairwise Metropolis Detailed Balance:** For arbitrary slot tuples
  `(κ_0, K_4, Δ, ε, V)` and configurations `(A, B)`,
  `exp(-(S_aa + S_bb)) * metroAccept122 ΔS = exp(-(S_ab + S_ba)) * metroAccept122 (-ΔS)`;
- **(2C) Small-Volume Coupling-Bridge Barrier Scaling:** Under linear-in-volume vertex
  variance `σ_0^2 V` (`σ_0^2 > 0`, `dκ ≠ 0`), placing a `κ_0` bridge at `0 < V_min < V_0`
  strictly reduces the swap barrier by factor `V_min / V_0 < 1` and strictly raises `exp(-B)`. -/
theorem joint_melting_bridge_swap_db_and_small_volume_barrier_law :
    ((∀ κ0_a K4_a Δ_a ε_a V_a κ0_b K4_b Δ_b ε_b V_b N0_A N41_A N32_A N0_B N41_B N32_B : ℝ,
        jointSwapDeltaS122 κ0_a K4_a Δ_a ε_a V_a κ0_b K4_b Δ_b ε_b V_b
            N0_A N41_A N32_A N0_B N41_B N32_B =
          ((κ0_a - κ0_b) + 6 * (Δ_a - Δ_b)) * (N0_A - N0_B) +
          (K4_b - K4_a) * ((N41_A + N32_A) - (N41_B + N32_B)) +
          (Δ_b - Δ_a) * (N41_A - N41_B) +
          (ε_b * (N41_A + N32_A - V_b) ^ 2 + ε_a * (N41_B + N32_B - V_a) ^ 2 -
           ε_a * (N41_A + N32_A - V_a) ^ 2 - ε_b * (N41_B + N32_B - V_b) ^ 2)) ∧
      (∀ κ0_a K4_a Δ_a ε_a V_a κ0_b K4_b Δ_b ε_b V_b N0_A N41_A N32_A N0_B N41_B N32_B : ℝ,
        jointSwapDeltaS122 κ0_a K4_a Δ_a ε_a V_a κ0_b K4_b Δ_b ε_b V_b
            N0_B N41_B N32_B N0_A N41_A N32_A =
          -jointSwapDeltaS122 κ0_a K4_a Δ_a ε_a V_a κ0_b K4_b Δ_b ε_b V_b
            N0_A N41_A N32_A N0_B N41_B N32_B) ∧
      (∀ κ0_a κ0_b K4 Δ ε V N0_A N41_A N32_A N0_B N41_B N32_B : ℝ,
        jointSwapDeltaS122 κ0_a K4 Δ ε V κ0_b K4 Δ ε V N0_A N41_A N32_A N0_B N41_B N32_B =
          (κ0_a - κ0_b) * (N0_A - N0_B))) ∧
    (∀ κ0_a K4_a Δ_a ε_a V_a κ0_b K4_b Δ_b ε_b V_b N0_A N41_A N32_A N0_B N41_B N32_B : ℝ,
      let S_aa := cdtTotalN4Action κ0_a K4_a Δ_a ε_a V_a N0_A N41_A N32_A
      let S_bb := cdtTotalN4Action κ0_b K4_b Δ_b ε_b V_b N0_B N41_B N32_B
      let S_ab := cdtTotalN4Action κ0_b K4_b Δ_b ε_b V_b N0_A N41_A N32_A
      let S_ba := cdtTotalN4Action κ0_a K4_a Δ_a ε_a V_a N0_B N41_B N32_B
      let dS := jointSwapDeltaS122 κ0_a K4_a Δ_a ε_a V_a κ0_b K4_b Δ_b ε_b V_b
                  N0_A N41_A N32_A N0_B N41_B N32_B
      Real.exp (-(S_aa + S_bb)) * metroAccept122 dS =
        Real.exp (-(S_ab + S_ba)) * metroAccept122 (-dS)) ∧
    (∀ dκ σ0_sq V_min V_0 : ℝ, dκ ≠ 0 → 0 < σ0_sq → 0 < V_min → V_min < V_0 →
      0 < gaussianKappaSwapBarrier dκ σ0_sq V_min ∧
      gaussianKappaSwapBarrier dκ σ0_sq V_min < gaussianKappaSwapBarrier dκ σ0_sq V_0 ∧
      gaussianKappaSwapBarrier dκ σ0_sq V_min / gaussianKappaSwapBarrier dκ σ0_sq V_0 = V_min / V_0 ∧
      Real.exp (-gaussianKappaSwapBarrier dκ σ0_sq V_0) <
        Real.exp (-gaussianKappaSwapBarrier dκ σ0_sq V_min)) := by
  refine ⟨⟨?_, ?_, ?_⟩, ?_, ?_⟩
  · intros
    unfold jointSwapDeltaS122 cdtTotalN4Action
    ring
  · intros
    unfold jointSwapDeltaS122 cdtTotalN4Action
    ring
  · intros
    unfold jointSwapDeltaS122 cdtTotalN4Action
    ring
  · intro κ0_a K4_a Δ_a ε_a V_a κ0_b K4_b Δ_b ε_b V_b N0_A N41_A N32_A N0_B N41_B N32_B
    dsimp only
    set S_aa := cdtTotalN4Action κ0_a K4_a Δ_a ε_a V_a N0_A N41_A N32_A
    set S_bb := cdtTotalN4Action κ0_b K4_b Δ_b ε_b V_b N0_B N41_B N32_B
    set S_ab := cdtTotalN4Action κ0_b K4_b Δ_b ε_b V_b N0_A N41_A N32_A
    set S_ba := cdtTotalN4Action κ0_a K4_a Δ_a ε_a V_a N0_B N41_B N32_B
    set dS := (S_ab + S_ba) - (S_aa + S_bb)
    have hdS_eq :
        jointSwapDeltaS122 κ0_a K4_a Δ_a ε_a V_a κ0_b K4_b Δ_b ε_b V_b
          N0_A N41_A N32_A N0_B N41_B N32_B = dS := rfl
    rw [hdS_eq]
    unfold metroAccept122
    rcases le_or_gt dS 0 with hle | hgt
    · have h1 : (1 : ℝ) ≤ Real.exp (-dS) := Real.one_le_exp (by linarith)
      have h2 : Real.exp (-(-dS)) ≤ 1 := by
        rw [neg_neg]
        exact Real.exp_le_one_iff.mpr hle
      rw [min_eq_left h1, min_eq_right h2, mul_one, neg_neg, ← Real.exp_add]
      congr 1
      dsimp only [dS]
      ring
    · have h1 : Real.exp (-dS) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
      have h2 : (1 : ℝ) ≤ Real.exp (-(-dS)) := by
        rw [neg_neg]
        exact Real.one_le_exp (le_of_lt hgt)
      rw [min_eq_right h1, min_eq_left h2, mul_one, ← Real.exp_add]
      congr 1
      dsimp only [dS]
      ring
  · intro dκ σ0_sq V_min V_0 hdκ hσ hVmin hVlt
    have hdκ_pos : 0 < dκ ^ 2 := sq_pos_of_ne_zero hdκ
    have hfac_pos : 0 < (1 / 2 : ℝ) * dκ ^ 2 * σ0_sq := by positivity
    have hV0_pos : 0 < V_0 := by linarith
    unfold gaussianKappaSwapBarrier
    have hpos : 0 < (1 / 2) * dκ ^ 2 * σ0_sq * V_min := mul_pos hfac_pos hVmin
    have hlt : (1 / 2) * dκ ^ 2 * σ0_sq * V_min < (1 / 2) * dκ ^ 2 * σ0_sq * V_0 :=
      mul_lt_mul_of_pos_left hVlt hfac_pos
    refine ⟨hpos, hlt, ?_, Real.exp_lt_exp.mpr (by linarith)⟩
    field_simp [hfac_pos.ne', hV0_pos.ne']

end Part2JointMeltingBridgeSwapAndBarrierScaling

/-! ##########################################################################################
    PART 3: SETTLED LIVING `CliffordCLR` SEPARATION & 4-GATE MULTI-RT CONTINUUM QUALIFICATION
    ########################################################################################## -/

section Part3SettledLivingSeparationAndMultiRtGating

/-- Settled two-start living `CliffordCLR` interval separation hypothesis: Phase-A and Phase-B
starts `(K_A, K_B)` agree within residual gap `δ`, while both sit below the uncoupled `c ≡ 1`
reference `K_1` by margin `m > δ ≥ 0`. -/
def livingSettledSeparated (K_A K_B K_1 δ m : ℝ) : Prop :=
  |K_A - K_B| ≤ δ ∧ K_A + m ≤ K_1 ∧ K_B + m ≤ K_1 ∧ 0 ≤ δ ∧ δ < m

/-- Strengthened 4-gate continuum qualification for a finite-size 4D CDT volume point in
`EXP-LP-122`:
1. Non-wrapping periodic temporal ring (`T_blob < T`);
2. Multi-round-trip ballistic mixing (`2 ≤ rt_min`, tightening Module 120's `1 ≤ rt_min`);
3. Closed two-start hysteresis gap (`gap ≤ tol`);
4. Bounded production-tail half-drift (`half_drift ≤ drift_tol`). -/
def continuumPointQualified122
    (T_blob T : ℝ) (rt_min : ℕ) (gap tol half_drift drift_tol : ℝ) : Prop :=
  T_blob < T ∧ 2 ≤ rt_min ∧ gap ≤ tol ∧ half_drift ≤ drift_tol

/-- **Part 3 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(3A) Conditional Living `CliffordCLR` Ordering & Settled Two-Start Disjointness:**
  Whenever positive stationary equilibria `K_liv, K_1 > 0` exist for `0 < c < 1, r > 0` (above the
  `c · r > 4` death line), `K_liv < K_1`; and whenever `livingSettledSeparated K_A K_B K_1 δ m`
  holds, then `max K_A K_B < K_1`, the midpoint `(K_A + K_B) / 2` lies below `K_1` by at least `m`,
  and both residual `±δ` uncertainty bands stay strictly below `K_1` (`K_A + δ < K_1`, `K_B + δ < K_1`);
- **(3B) Strengthened 4-Gate Multi-RT Continuum Qualification:** `continuumPointQualified122`
  strictly implies Module 120's `continuumPointQualified`, and failing any single gate — periodic
  wrapping (`T ≤ T_blob`), insufficient round trips (`rt_min < 2`, including `rt_min = 0` and
  `rt_min = 1`), unclosed hysteresis (`tol < gap`), or excessive tail half-drift
  (`drift_tol < half_drift`) — strictly disqualifies the volume point. -/
theorem settled_living_clr_separation_and_multi_rt_continuum_gating_law :
    ((∀ c r K_liv K_1 : ℝ, 0 < c → c < 1 → 0 < r → 0 < K_liv → 0 < K_1 →
        c * R0 K_liv = 2 * K_liv / r → R0 K_1 = 2 * K_1 / r → K_liv < K_1) ∧
      (∀ K_A K_B K_1 δ m : ℝ, livingSettledSeparated K_A K_B K_1 δ m →
        max K_A K_B < K_1 ∧
        (K_A + K_B) / 2 + m ≤ K_1 ∧
        K_A + δ < K_1 ∧
        K_B + δ < K_1)) ∧
    ((∀ T_blob T : ℝ, ∀ rt_min : ℕ, ∀ gap tol half_drift drift_tol : ℝ,
        continuumPointQualified122 T_blob T rt_min gap tol half_drift drift_tol →
        continuumPointQualified T_blob T rt_min gap tol) ∧
      (∀ T_blob T : ℝ, ∀ rt_min : ℕ, ∀ gap tol half_drift drift_tol : ℝ,
        T ≤ T_blob → ¬ continuumPointQualified122 T_blob T rt_min gap tol half_drift drift_tol) ∧
      (∀ T_blob T : ℝ, ∀ rt_min : ℕ, ∀ gap tol half_drift drift_tol : ℝ,
        rt_min < 2 → ¬ continuumPointQualified122 T_blob T rt_min gap tol half_drift drift_tol) ∧
      (∀ T_blob T : ℝ, ∀ rt_min : ℕ, ∀ gap tol half_drift drift_tol : ℝ,
        tol < gap → ¬ continuumPointQualified122 T_blob T rt_min gap tol half_drift drift_tol) ∧
      (∀ T_blob T : ℝ, ∀ rt_min : ℕ, ∀ gap tol half_drift drift_tol : ℝ,
        drift_tol < half_drift →
          ¬ continuumPointQualified122 T_blob T rt_min gap tol half_drift drift_tol)) := by
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_, ?_, ?_, ?_⟩⟩
  · exact living_bath_symmetric_amplification_and_strict_continuum_gating_law.1.1
  · intro K_A K_B K_1 δ m hsep
    obtain ⟨_hgap, hA, hB, hδ, hm⟩ := hsep
    have hm_pos : 0 < m := by linarith
    refine ⟨max_lt (by linarith) (by linarith), by linarith, by linarith, by linarith⟩
  · intro T_blob T rt_min gap tol half_drift drift_tol hq
    obtain ⟨hnw, hrt, hgap, _⟩ := hq
    exact ⟨hnw, by omega, hgap⟩
  · intro T_blob T rt_min gap tol half_drift drift_tol hwrap hq
    exact not_lt_of_ge hwrap hq.1
  · intro T_blob T rt_min gap tol half_drift drift_tol hrt hq
    obtain ⟨_, hrt2, _, _⟩ := hq
    omega
  · intro T_blob T rt_min gap tol half_drift drift_tol hgap hq
    exact not_le_of_gt hgap hq.2.2.1
  · intro T_blob T rt_min gap tol half_drift drift_tol hdrift hq
    exact not_le_of_gt hdrift hq.2.2.2

end Part3SettledLivingSeparationAndMultiRtGating

/-! ##########################################################################################
    PART 4: `.rooted` MOTHER-PRIMITIVE BRIDGE & NON-VACUOUS WITNESS (`eft_interface_bridged`)
    ########################################################################################## -/

section Part4RootedBridgeAndWitness

/-- **Part 4A Headline Bridge (`root := .rooted`, `eft_interface_bridged`):**
Constructively instantiates any Rung-0 `SubstrateSpec S` (`r_4D = 5`, `K_inf = S.K_4D`) via
Module 120 Part 4A and conjoins **exactly** the following 11 projected conjuncts:
1. Vacuum `CliffordCLR` equilibrium (`alignedCliffordCLR_U1 = 0`), `K_inf > 0`, `F_Bessel K_inf > 0`,
   cohesive `γ_PPN = 1`, and zero-tadpole stabilized cohesive equilibrium `(1, 0, 1)`;
2. Part 1A/1B/1C projected exact `DEO` global balance preservation (`deoRoundKernel`), Syed et al.
   ballistic speedup (`τ_SEO < τ_DEO` for `N ≥ 2`), and exact Cauchy–Schwarz equi-rejection upper
   bound (`τ_DEO ≤ τ_DEO*`);
3. Part 2B/2C projected exact full-action 5-parameter joint swap Metropolis detailed balance and
   strict small-volume coupling-bridge barrier reduction (`V_min / V_0 < 1` and `exp(-B(V_0)) < exp(-B(V_min))`);
4. Part 3A/3B projected conditional Living `CliffordCLR` ordering (`K_liv < K_1`), settled two-start
   interval disjointness (`max K_A K_B < K_1`, `K_A + δ < K_1`, `K_B + δ < K_1`), and strict
   disqualification of single-RT (`rt_min = 1`) or excess-drift continuum volume points.
*(Hard boundary: exact closed-form Markov, optimization, bare-action DB, and gating laws; empirical
4D CDT bake-off, settled Living equilibration, and continuum UV scaling are audited in `EXP-LP-122`.)* -/
theorem four_d_ballistic_deo_melting_bridge_and_settled_living_cdt_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    let K_inf := S.K_4D
    alignedCliffordCLR_U1 S.η 6 (5 / 6) K_inf = 0 ∧
    0 < K_inf ∧
    0 < F_Bessel K_inf ∧
    gammaPPNCohesive (5 / 3) 1 = 1 ∧
    (stabilizedCohesiveCellEnergy 1 0 1 = 0 ∧ stabilizedCohesiveDerivU 1 0 1 = 0) ∧
    (∀ {α : Type} [Fintype α] (π : α → ℝ) (K_loc P_even P_odd : α → α → ℝ),
      preservesStationary π K_loc → preservesStationary π P_even → preservesStationary π P_odd →
      preservesStationary π (deoRoundKernel K_loc P_even P_odd)) ∧
    (∀ (N : ℕ) (r : Fin N → ℝ), 2 ≤ N → (∀ k, 0 ≤ r k ∧ r k < 1) →
      seoRoundTripRate N r < deoRoundTripRate N r) ∧
    (∀ (N : ℕ) (r : Fin N → ℝ), 1 ≤ N → (∀ k, 0 ≤ r k ∧ r k < 1) →
      deoRoundTripRate N r ≤ deoEquiRejectionOptRate N (∑ k : Fin N, r k)) ∧
    (∀ κ0_a K4_a Δ_a ε_a V_a κ0_b K4_b Δ_b ε_b V_b N0_A N41_A N32_A N0_B N41_B N32_B : ℝ,
      let S_aa := cdtTotalN4Action κ0_a K4_a Δ_a ε_a V_a N0_A N41_A N32_A
      let S_bb := cdtTotalN4Action κ0_b K4_b Δ_b ε_b V_b N0_B N41_B N32_B
      let S_ab := cdtTotalN4Action κ0_b K4_b Δ_b ε_b V_b N0_A N41_A N32_A
      let S_ba := cdtTotalN4Action κ0_a K4_a Δ_a ε_a V_a N0_B N41_B N32_B
      let dS := jointSwapDeltaS122 κ0_a K4_a Δ_a ε_a V_a κ0_b K4_b Δ_b ε_b V_b
                  N0_A N41_A N32_A N0_B N41_B N32_B
      Real.exp (-(S_aa + S_bb)) * metroAccept122 dS =
        Real.exp (-(S_ab + S_ba)) * metroAccept122 (-dS)) ∧
    (∀ dκ σ0_sq V_min V_0 : ℝ, dκ ≠ 0 → 0 < σ0_sq → 0 < V_min → V_min < V_0 →
      gaussianKappaSwapBarrier dκ σ0_sq V_min / gaussianKappaSwapBarrier dκ σ0_sq V_0 = V_min / V_0 ∧
      Real.exp (-gaussianKappaSwapBarrier dκ σ0_sq V_0) <
        Real.exp (-gaussianKappaSwapBarrier dκ σ0_sq V_min)) ∧
    ((∀ c r K_liv K_1 : ℝ, 0 < c → c < 1 → 0 < r → 0 < K_liv → 0 < K_1 →
        c * R0 K_liv = 2 * K_liv / r → R0 K_1 = 2 * K_1 / r → K_liv < K_1) ∧
      (∀ K_A K_B K_1 δ m : ℝ, livingSettledSeparated K_A K_B K_1 δ m →
        max K_A K_B < K_1 ∧ K_A + δ < K_1 ∧ K_B + δ < K_1) ∧
      (∀ T_blob T gap tol half_drift drift_tol : ℝ,
        ¬ continuumPointQualified122 T_blob T 1 gap tol half_drift drift_tol) ∧
      (∀ T_blob T : ℝ, ∀ rt_min : ℕ, ∀ gap tol half_drift drift_tol : ℝ,
        drift_tol < half_drift →
          ¬ continuumPointQualified122 T_blob T rt_min gap tol half_drift drift_tol)) := by
  have h120 := four_d_relaxed_nonwrapping_cdt_and_autonomous_fluid_active_control_bridge S hr4
  dsimp only at h120 ⊢
  obtain ⟨hvac, hKpos, hFpos, hgam1, hstab0, _, _, _, _, _, _, _, ⟨hkliv, _, _, _⟩⟩ := h120
  have h1 := nonreversible_deo_global_balance_ballistic_speedup_and_equirejection_law
  have h2 := joint_melting_bridge_swap_db_and_small_volume_barrier_law
  have h3 := settled_living_clr_separation_and_multi_rt_continuum_gating_law
  refine ⟨hvac, hKpos, hFpos, hgam1, hstab0, h1.1.2.1, ?_, ?_, h2.2.1, ?_,
    ⟨hkliv, ?_, ?_, h3.2.2.2.2.2⟩⟩
  · intro N r hN hr
    exact (h1.2.1 N r hN hr).2.2.1
  · intro N r hN hr
    exact (h1.2.2 N r hN hr).2.2.1
  · intro dκ σ0_sq V_min V_0 hdκ hσ hVmin hVlt
    have hb := h2.2.2 dκ σ0_sq V_min V_0 hdκ hσ hVmin hVlt
    exact ⟨hb.2.2.1, hb.2.2.2⟩
  · intro K_A K_B K_1 δ m hsep
    have hs := h3.1.2 K_A K_B K_1 δ m hsep
    exact ⟨hs.1, hs.2.2.1, hs.2.2.2⟩
  · intro T_blob T gap tol half_drift drift_tol
    exact h3.2.2.2.1 T_blob T 1 gap tol half_drift drift_tol (by omega)

/-- **Part 4B Non-Vacuous Witness (`root := .rooted`, `eft_interface_bridged`):**
Constructive non-vacuous existence witness on `canonicalSubstrate_exists` projecting **exactly**
the following 12 conjuncts: `r_4D = 5`, `r_5D = 7`, vacuum `CliffordCLR` equilibrium, `K_4D > 0`,
`F_Bessel K_4D > 0`, `γ_PPN = 1`, `DEO` global balance preservation, Syed et al. ballistic speedup
(`τ_SEO < τ_DEO`), equi-rejection optimality (`τ_DEO ≤ τ_DEO*`), small-volume coupling-bridge
barrier reduction (`V_min / V_0`), conditional Living `K_liv < K_1` separation, and single-RT
continuum disqualification. (Exact 5-parameter joint swap Metropolis detailed balance is proved in
Part 2B and projected in Part 4A, and is intentionally omitted from this witness projection.) -/
theorem four_d_ballistic_deo_melting_bridge_and_settled_living_cdt_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      0 < S.K_4D ∧
      0 < F_Bessel S.K_4D ∧
      gammaPPNCohesive (5 / 3) 1 = 1 ∧
      (∀ {α : Type} [Fintype α] (π : α → ℝ) (K_loc P_even P_odd : α → α → ℝ),
        preservesStationary π K_loc → preservesStationary π P_even → preservesStationary π P_odd →
        preservesStationary π (deoRoundKernel K_loc P_even P_odd)) ∧
      (∀ (N : ℕ) (r : Fin N → ℝ), 2 ≤ N → (∀ k, 0 ≤ r k ∧ r k < 1) →
        seoRoundTripRate N r < deoRoundTripRate N r) ∧
      (∀ (N : ℕ) (r : Fin N → ℝ), 1 ≤ N → (∀ k, 0 ≤ r k ∧ r k < 1) →
        deoRoundTripRate N r ≤ deoEquiRejectionOptRate N (∑ k : Fin N, r k)) ∧
      (∀ dκ σ0_sq V_min V_0 : ℝ, dκ ≠ 0 → 0 < σ0_sq → 0 < V_min → V_min < V_0 →
        gaussianKappaSwapBarrier dκ σ0_sq V_min / gaussianKappaSwapBarrier dκ σ0_sq V_0 = V_min / V_0) ∧
      (∀ c r K_liv K_1 : ℝ, 0 < c → c < 1 → 0 < r → 0 < K_liv → 0 < K_1 →
        c * R0 K_liv = 2 * K_liv / r → R0 K_1 = 2 * K_1 / r → K_liv < K_1) ∧
      (∀ T_blob T gap tol half_drift drift_tol : ℝ,
        ¬ continuumPointQualified122 T_blob T 1 gap tol half_drift drift_tol) := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := four_d_ballistic_deo_melting_bridge_and_settled_living_cdt_bridge S hr4
  dsimp only at hbr
  obtain ⟨hvac, hKpos, hFpos, hgam1, _, hdeo, hspd, hopt, _, hbar, ⟨hkliv, _, hrt1, _⟩⟩ := hbr
  refine ⟨S, hr4, hr5, hvac, hKpos, hFpos, hgam1, hdeo, hspd, hopt, ?_, hkliv, hrt1⟩
  intro dκ σ0_sq V_min V_0 hdκ hσ hVmin hVlt
  exact (hbar dκ σ0_sq V_min V_0 hdκ hσ hVmin hVlt).1

end Part4RootedBridgeAndWitness

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 122)
    ########################################################################################## -/

section RegisteredNodes

def node_nonreversible_deo_global_balance_ballistic_speedup_and_equirejection_law : NodeMeta :=
  { decl := ``nonreversible_deo_global_balance_ballistic_speedup_and_equirejection_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Finset.sum_comm, Finset.sum_nonneg, Finset.sum_eq_zero_iff_of_nonneg, Fin.sum_univ_three, one_div_lt_one_div_of_lt}",
      "MODEL: finite-state Markov global balance (preservesStationary), lifted 4-factor DEO round kernel P_odd o K_loc o P_even o K_loc, 3-state non-reversible involution witness on Fin 3, and Syed-Bouchard-Cote-Deligiannidis-Doucet (JRSS-B 2022) ladder impedance I(r) = sum_k r_k/(1 - r_k), SEO rate 1/(2(N + I(r))), DEO rate 1/(2(1 + I(r)))",
      "SCOPE: proves directly (1A) row-stochastic detailed balance implies stationarity preservation, lifted DEO round strictly preserves pi identically whenever K_loc, P_even, P_odd each preserve pi, plus a concrete 3-state witness where swapEven3 o swapOdd3 preserves unif3 while breaking detailed balance; (1B) strict ballistic speedup 0 < tau_SEO < tau_DEO <= 1/2 and exact ratio (N + I(r))/(1 + I(r)) for all N >= 2 and r_k in [0, 1); and (1C) exact Cauchy-Schwarz equi-rejection lower bound (N Lambda)/(N - Lambda) <= I(r), optimal rate tau_DEO <= (N - Lambda)/(2(N + (N - 1) Lambda)), and exact uniqueness iff r_k = Lambda / N for all k. HARD BOUNDARY: idealized finite-state Markov and Syed et al. asymptotic round-trip identities; empirical 4D CDT round-trip rates and bake-off gains are audited in EXP-LP-122"
    ],
    title := "PART 1 (MOD 122) — NON-REVERSIBLE DEO GLOBAL BALANCE, BALLISTIC SPEEDUP & EQUI-REJECTION OPTIMALITY",
    paper := "Foundation/Rung2_Matter_3D/FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw.lean (Module 122, Part 1)" }

def node_joint_melting_bridge_swap_db_and_small_volume_barrier_law : NodeMeta :=
  { decl := ``joint_melting_bridge_swap_db_and_small_volume_barrier_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDNonLocalTeleportAndVolumeTemperingRelaxationLaw.cdtTotalN4Action (Module 119 Part 1)",
      "IMPORTED: Mathlib.{Real.exp_add, Real.exp_lt_exp, Real.one_le_exp, Real.exp_le_one_iff, field_simp}",
      "MODEL: full 5-parameter 4D CDT swap action difference jointSwapDeltaS122 across arbitrary (kappa0, K4, Delta, eps, V) slots, pairwise Metropolis acceptance min(1, exp(-dS)), and Gaussian linear-in-volume vertex variance barrier (1/2) dkappa^2 sigma0^2 V",
      "SCOPE: proves directly (2A) exact bilinear decomposition of jointSwapDeltaS122, exact involution antisymmetry under A <-> B, and pure-kappa0 specialization (kappa0_a - kappa0_b)(N0_A - N0_B); (2B) exact pairwise Metropolis detailed balance exp(-(S_aa + S_bb)) * min(1, exp(-dS)) = exp(-(S_ab + S_ba)) * min(1, exp(dS)); and (2C) exact small-volume coupling-bridge barrier reduction factor V_min / V_0 < 1 and strict exp(-B) gain when crossing Delta kappa0 at 0 < V_min < V_0. HARD BOUNDARY: bare-action algebra, Metropolis DB, and Gaussian variance-scaling law; non-Gaussian 4D CDT vertex fluctuations and empirical top-slot phase diagnostics (which stayed in CROSSOVER/PHASE_C_DS with 0/30 Phase-A frames at kappa0 = 3.40 on V1 replay) are audited in EXP-LP-122 and its R2 correction"
    ],
    title := "PART 2 (MOD 122) — JOINT (V, κ_0, Δ, K_4, ε) MELTING-BRIDGE SWAP DB & SMALL-VOLUME BARRIER SCALING",
    paper := "Foundation/Rung2_Matter_3D/FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw.lean (Module 122, Part 2)" }

def node_settled_living_clr_separation_and_multi_rt_continuum_gating_law : NodeMeta :=
  { decl := ``settled_living_clr_separation_and_multi_rt_continuum_gating_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDRelaxedNonWrappingCdtAndAutonomousFluidActiveControlLaw.living_bath_symmetric_amplification_and_strict_continuum_gating_law (Module 120 Part 3)",
      "IMPORTED: Mathlib.{max_lt, linarith, omega}",
      "MODEL: conditional Living CliffordCLR Bessel root ordering K_liv < K_1 (above c*r > 4), settled two-start separation predicate livingSettledSeparated (|K_A - K_B| <= delta < m and K_A + m <= K_1, K_B + m <= K_1), and strengthened 4-gate continuum qualification continuumPointQualified122 (T_blob < T, 2 <= rt_min, gap <= tol, half_drift <= drift_tol)",
      "SCOPE: proves directly (3A) conditional Living CliffordCLR ordering K_liv < K_1 whenever both positive stationary roots exist, plus strict disjointness of max(K_A, K_B), midpoint (K_A + K_B)/2 + m <= K_1, and +/-delta residual bands below K_1 under livingSettledSeparated; and (3B) strict refinement of Module 120's continuumPointQualified and strict disqualification of wrapped (T <= T_blob), insufficient-RT (rt_min < 2, including rt_min = 0 and rt_min = 1), unclosed (tol < gap), or drifting (drift_tol < half_drift) volume points. HARD BOUNDARY: fixed-point, interval-separation, and gating laws; empirical Living equilibration and 4-volume continuum qualification are audited in EXP-LP-122"
    ],
    title := "PART 3 (MOD 122) — SETTLED LIVING CLIFFORD-CLR SEPARATION & 4-GATE MULTI-RT CONTINUUM GATING",
    paper := "Foundation/Rung2_Matter_3D/FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw.lean (Module 122, Part 3)" }

def node_four_d_ballistic_deo_melting_bridge_and_settled_living_cdt_bridge : NodeMeta :=
  { decl := ``four_d_ballistic_deo_melting_bridge_and_settled_living_cdt_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.FourDRelaxedNonWrappingCdtAndAutonomousFluidActiveControlLaw.four_d_relaxed_nonwrapping_cdt_and_autonomous_fluid_active_control_bridge (Module 120 Part 4A)",
      "SCOPE (eft_interface_bridged): constructive bridge instantiating SubstrateSpec (r_4D = 5) onto 11 explicitly projected conjuncts (vacuum CliffordCLR, K_4D > 0, F_Bessel > 0, gamma_PPN = 1, stabilized cohesive equilibrium, DEO global balance preservation, Syed et al. ballistic speedup tau_SEO < tau_DEO, Cauchy-Schwarz equi-rejection upper bound tau_DEO <= tau_DEO*, exact 5-parameter joint swap Metropolis DB, small-volume melting-bridge barrier reduction V_min / V_0, conditional Living K_liv < K_1 with settled two-start disjointness, and strict single-RT / excess-drift continuum disqualification). Empirical 4D CDT algorithmic bake-off, settled Living 3-arm equilibration, and 4-volume continuum UV scaling remain audited in EXP-LP-122"
    ],
    title := "PART 4A (MOD 122) — ROOTED BALLISTIC DEO, MELTING BRIDGE & SETTLED LIVING 4D CDT BRIDGE",
    paper := "Foundation/Rung2_Matter_3D/FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw.lean (Module 122, Part 4A)" }

def node_four_d_ballistic_deo_melting_bridge_and_settled_living_cdt_witness : NodeMeta :=
  { decl := ``four_d_ballistic_deo_melting_bridge_and_settled_living_cdt_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.UnifiedPhysicsInterface.canonicalSubstrate_exists",
      "ROOTED: four_d_ballistic_deo_melting_bridge_and_settled_living_cdt_bridge (Module 122 Part 4A)",
      "SCOPE (eft_interface_bridged): non-vacuous constructive existence witness projecting r_4D = 5, r_5D = 7, vacuum CliffordCLR equilibrium, K_4D > 0, F_Bessel K_4D > 0, gamma_PPN = 1, DEO global balance preservation, ballistic speedup tau_SEO < tau_DEO, equi-rejection upper bound, small-volume melting-bridge barrier reduction V_min / V_0, conditional Living K_liv < K_1 separation, and single-RT continuum disqualification"
    ],
    title := "PART 4B (MOD 122) — NON-VACUOUS BALLISTIC DEO, MELTING BRIDGE & SETTLED LIVING 4D CDT WITNESS",
    paper := "Foundation/Rung2_Matter_3D/FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw.lean (Module 122, Part 4B)" }

end RegisteredNodes

end

end Foundation.Rung2.FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw
