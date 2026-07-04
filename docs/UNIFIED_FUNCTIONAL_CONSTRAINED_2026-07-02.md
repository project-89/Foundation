# The Constrained Unified Functional — design document (DRAFT, 2026-07-02)

*Status: **DESIGN**. This document designs the sharp object that the learning-thermodynamics
survey (`docs/LEARNING_THERMODYNAMICS_2026-07-02.md`) said T1 must NOT be — a fixed-λ
scalarized `F = E_pred + λE_coh − TS`. The empirical record (exp17), the LT-214 correction,
and the LT-154 null all say the validated coupling is the **constraint form**. This doc states
that form exactly, derives its KKT/multiplier structure, checks it against everything known,
and names the one Lean kernel and one numeric cert worth doing now.*

*Rigor labels, per claim: **PROVEN** (kernel-certified Lean or corpus proof-grade) ·
**EMPIRICAL** (measured, provenance cited) · **COMPUTED-HERE** (run this session, scipy/sympy,
cert-pending) · **IMPORTED** (external constant/theorem taken, not derived) · **REFUTED** ·
**DESIGN** (this doc's proposal) · **FRONTIER** (open). Labels are never rounded up.*

---

## 0. Why constrained, not scalarized (the three binding facts)

1. **exp17 orthogonality [EMPIRICAL].** Correlation between ΔI_H and ΔL_CE = **0.095,
   p = 0.46** — coherence and prediction loss are decoupled as learning signals
   (`lattice_engine/docs/canon/LM-01_clr_predictive_energy.md:22,52`; source rig
   `experiments/coherence_head/exp17/`, 2025-12-18). A fixed-λ scalarization predicts a
   systematic nonzero correlation on every update (§3.iv derives this); the data shows none.
   The fix that *worked* was not a better λ — it was the constraint form.

2. **The validated coupling IS a constraint [EMPIRICAL, gate-passed].** Doc 46 / WM-11 (LT-32),
   `papers/current/lattice_theory/canon/v4_2026-02-14/46_wm_predictive_energy_constrained_clr_consistency.md`:
   the SequenceCLR acceptance rule is
   `accept ⟺ dL_CE < −pred_improve AND coherence_ok` (lines 33–42) — *primary objective =
   predictive energy; coherence = legality constraint*. Closure audit **5/5 PASS** (lines
   146–147), monotone-restriction-under-tightening proven (Thm WM11-2), and 0.583 of active
   exp95 runs show joint loss-improvement + non-worse coherence (line 144). This is the only
   gate-passed coupling between E_pred and coherence found in this survey (corpus-wide
   exhaustiveness not claimed).

3. **LT-214 correction [REFUTED for the well; PROVEN for the repulsion].** The bulk CLR
   gradient flow **repels** K_BKT (`docs/COHERENCE_FIRST_FOUNDATION.md:94–95`: dK̇/dK = +0.143
   at K_BKT, r\*≈6.92; reproduced this session to +0.1428, §3.i) and the single-λ Lyapunov
   attractor at 2/π is **REFUTED proof-grade** (essential-singularity flatness + wrong-sign
   cliff, spine:120–155). Therefore the critical point **cannot** enter any unified functional
   as a minimum. It can only enter as a **constraint boundary (wall)** — which is also the only
   reading compatible with the surviving two-channel frontier, where the bulk is set "by a
   *budget constraint* rather than a potential minimum" (spine:157–161).

Also binding: **LT-154 [EMPIRICAL]** — thermal annealing at physical T_eff misses by 2+ orders
of magnitude (~400× noise amplitude needed;
`papers/current/lattice_theory/schwinger_gap_derivation_chain_and_open_frontiers.md:459,691`).
The functional must not model the controller's noise phases as plain thermodynamic relaxation
(§3.iii shows the constrained form doesn't).

---

## 1. The variational problem, stated exactly

### 1.1 Variables and layers

- **Fast**: phases θ = φ⃗ (amplitudes a⃗ deferred — see §6, T5 dependency), evolving by
  Langevin dynamics at noise D on the coupling energy H(θ; K)
  (spine A_H/A_φ, `COHERENCE_FIRST_FOUNDATION.md:77–81`).
- **Slow**: the coupling field K (per-bond), the learnable structure.
- **Slowest**: the multipliers μ (this doc's central claim: the "λ knob" lives here).
- **Temperature**: β = K/D — noise IS inverse temperature, definitional
  (LT-18 §2.4, `18_entropy_bridge_theorem.md:114–122`) [CANON].

### 1.2 Where entropy sits (not a bolted term)

The fast layer at fixed K relaxes to the Gibbs measure ρ_{β,K} ∝ exp(β·u), u = −H/K
(kernel conventions: `Foundation/Rung0_Substrate/GibbsEntropy.lean:49–61` [PROVEN identities]).
Its free energy is

    F_fast(β, K) = −(1/β) ln Z(β, K) = ⟨H/K⟩_β − S_G(β)/β

(LT-18 §3.4, `18_entropy_bridge_theorem.md:173–193`) [CANON]. **Entropy enters the unified
object only here** — inside the fast-variable free energy that defines the marginalization —
never as a `−TS` bolted onto the learning objective. The learning objective is the
fast-averaged predictive energy:

    E_eff(K, D) := ⟨ E_pred(θ; K, data) ⟩_{ρ_{β,K}},        β = K/D,

with E_pred the corpus's predictive-energy scalar (per-head E(q,k) = −qᵀWv, LM-01:56–62;
CE-delta proxy under teacher forcing, doc 46 §1) [CANON definition; which proxy is used is an
implementation choice, not theory].

**State-dependent temperature (derived here, cert-pending).** Because β = K/D, moving K moves
both the landscape and the temperature. With F = −(1/β)ln Z one has ∂F/∂β = S_G/β²
(verified symbolically this session, sympy: `dF/dβ − S/β² ≡ 0`) [COMPUTED-HERE], so the total
K-derivative of the fast free energy carries an **entropic correction**:

    dF_fast/dK |_total = ∂F/∂K |_β + (S_G/β²)·(1/D) = ∂F/∂K |_β + S_G·D/K².

The Hellmann–Feynman node LANDED in the parallel track (**PROVEN**, kernel-certified:
`HellmannFeynman.lean`, `gibbsFree_hasDerivAt` + `gibbsFree_linear_hasDerivAt`, blessed-three
axiom basis) and supplies the first term as `dF/dK|_β = −⟨∂_K u⟩`. *[Staleness fixed 2026-07-03.]*
Whether the slow flow should include or neglect the S_G·D/K² term is a named lemma (§6, G4).

### 1.3 The problem

> **(P)  minimize over K ∈ 𝒦:   E_eff(K, D) + V_cost(K)**
> **subject to:**
>
> **(a) Coherence legality — the metastable band (two-sided):**
>   - *coherence floor*: per-cluster phase alignment I_φ ≥ τ_PLM := R₀(K_BKT) = 0.30320246.
>     By the LT-03 de-calibration this is EXACTLY local supercriticality K/D ≥ K_BKT,
>     i.e. **D ≤ D_high = πK/2** (`docs/LT03_DECALIBRATION_2026-06-24.md:13,23–26`)
>     [DERIVED-identification; τ\* is a definitional grounding, K_BKT itself IMPORTED].
>   - *plasticity floor*: **D ≥ D_low = ΔH_min / ln(T_obs/τ₀)** — the Kramers first-passage
>     form that REPLACED the refuted Boltzmann criterion (`LT03_DECALIBRATION:57–73`)
>     [DERIVED-kinetic; T_obs/τ₀ is a named observational convention]. Below D_low the Gibbs
>     measure concentrates on a single synchronized cluster and multi-cluster (PLM) structure
>     is destroyed (`lattice_engine/src/a9.rs:19–24`).
>
> **(b) The vortex-marginality wall (a CONSTRAINT, not a well):**
>   the marginal/core sector of the K-field is held at the Kosterlitz marginality
>   g_wall: K_core ≤ K_BKT = 2/π (per-core-bond form), or its collective form
>   n_vortex ≥ n_min > 0 (topological-charge floor).
>   **Direction matters and the naive global form is wrong**: the living regime runs the BULK
>   at K_bulk ≈ 1.60 ≈ 16/π² > 2/π (spine:131–147, 1.597±0.009 measured), so a global
>   per-bond ceiling K ≤ K_BKT would contradict the measured operating point [EMPIRICAL].
>   What the corpus supports: *vortices are NECESSARY (one-sided wall below 2/π, PROVEN
>   necessity-only, spine:153)* and the bulk flow repels upward — so the wall binds the
>   **core sub-population** (bonds hosting vortex cores must not be flooded to the bulk value,
>   or the lattice over-orders into the dead cos≈0.9995 state, spine:131–134). The exact
>   collective form is an **OPEN design choice** (§6, G2); the candidate mechanism is the
>   two-channel Fiedler-budget split (spine:157–161) [FRONTIER].
>
> **(c) Resource budget:**
>   - the coupling cost K²/r already inside the certified potential —
>     V_cost(K) = Σ_bonds η K_ij²/r (`Foundation/Rung0_Substrate/CLR.lean:26–27`) [PROVEN
>     as the object the CLR descends];
>   - optionally recast as a hard budget Σ K² ≤ B with 1/r emerging as its dual multiplier
>     (§2.4) [DESIGN]; plus the amplitude capacity A_bound Σ aᵢ² ≤ E_max (spine:87)
>     [AXIOM, inert until T5].

The Fiedler/structural channel enters as the **equality constraint** it provably is:
h(K): Σ S_ij = 0 (budget-neutral redistribution, verified to 1e-14, spine:97–99;
`Foundation/Rung0_Substrate/Fiedler.lean`) [PROVEN]. It can move coupling onto cores but
cannot move the mean — exactly the algebra a Lagrangian equality constraint contributes.

---

## 2. The Lagrangian / KKT structure

### 2.1 The Lagrangian

    L(K, D; μ, ν) = E_eff(K, D) + V_cost(K)
                    + μ_coh · (τ_PLM − I_φ(K, D))          [coherence floor]
                    + μ_plast · (D_low(K) − D)             [plasticity floor]
                    + μ_wall · g_wall(K)                   [vortex marginality]
                    + ν · h(K)                             [Fiedler budget, equality]

with μ ≥ 0, ν free. KKT conditions at a candidate optimum (K*, D*):

- **Stationarity**: ∇_K [E_eff + V_cost] + μ·∇_K g + ν·∇_K h = 0 (and likewise in D).
- **Primal feasibility**: g ≤ 0, h = 0.
- **Dual feasibility**: μ ≥ 0.
- **Complementary slackness**: μᵢ gᵢ = 0 for each constraint.

### 2.2 λ IS the legality multiplier (the old knob, derived not set)

At any KKT point where the coherence constraint is **active**, stationarity reads
∇E_eff = −μ_coh ∇(τ\* − I_φ) − … , i.e. locally the dynamics are indistinguishable from
descent on `E_pred + μ_coh·E_coh` with E_coh := −I_φ. So the scalarization coefficient exists —
but it is **μ_coh(t): time-varying, state-dependent, and fixed by complementary slackness**:

    μ_coh(t) = 0                       whenever I_φ > τ_PLM (interior — exp17's regime),
    μ_coh(t) = |∂E_eff/∂b| / |∂I_φ/∂b| on the boundary (the marginal exchange rate along
                                        the constraint surface, b = boundary normal).

The fixed-λ scalarized F is the degenerate special case "constraint permanently active with
constant exchange rate" — the case exp17 empirically refutes. **[DESIGN — standard KKT algebra;
the content is the identification, and it is falsifiable (§5, P1/P2).]**

The doc-46 acceptance rule is the discrete realization: `accept ⟺ dL_CE < −θ AND legal` is
feasible-direction descent — move only along directions that improve the objective while
staying feasible — whose smooth limit is exactly the projected/KKT dynamics above [DESIGN;
rule itself EMPIRICAL-validated, doc 46 §5].

### 2.3 Multiplier dynamics under the three-timescale limit

    fast    (rate a):  θ — Langevin at fixed (K, D): samples ρ_{β,K}          [Gibbs sampling]
    slow    (rate b):  K̇ = −η ∇_K[E_eff + V_cost + μᵀg + νh],  ∇_K E_eff via Hellmann–Feynman
    slowest (rate c):  μ̇ = γ [g(K)]₊-driven dual ascent:  μ ← [μ + c·g(K)]₊

The slow flow descends the *averaged* free-energy landscape (the HF node's content: slow K
descends ⟨F⟩); the multiplier integrates constraint violation (dual ascent = integral action —
this is what makes μ(t) *history-dependent*, testably unlike any instantaneous λ; §5, P2).

**Convergence template [IMPORTED-EXTERNAL].** V. S. Borkar, *Stochastic Approximation: A
Dynamical Systems Viewpoint* (two-timescale chapter — Ch. 6 in the 1st ed., 2008; exact
theorem numbering to be pinned against the book before proof work — transcribed here from
standard knowledge, flagged). Template hypotheses: coupled iterates with step sizes
Σaₙ = Σbₙ = ∞, Σ(aₙ²+bₙ²) < ∞, bₙ/aₙ → 0; Lipschitz mean fields; martingale-difference noise
with conditionally bounded second moments; iterates bounded a.s.; the fast ODE has a globally
asymptotically stable equilibrium λ(y) for each frozen slow value, Lipschitz in y. Conclusion:
the slow iterate tracks the averaged ODE ẏ = g(λ(y), y) and converges to its attractor.

**What must be proven for OUR system (the new mathematics — T-PD, stated precisely):**

> **Theorem T-PD (target).** Let the fast layer be the Langevin diffusion on Tᴺ with
> generator L_{β,K} (invariant measure ρ_{β,K}), the slow layer
> K_{n+1} = K_n + b_n[−∇_K(E_eff+V_cost)(K_n) − μ_nᵀ∇g(K_n) + M_{n+1} + ε_n] with the
> Hellmann–Feynman gradient estimated from fast-chain samples (bias ε_n from incomplete
> mixing), and the dual layer μ_{n+1} = [μ_n + c_n g(K_n)]₊. Assume:
> - **(H1) Uniform fast ergodicity on the feasible set**: inf_{K∈𝒦_feas} α_LS(β,K) > 0.
>   *Corpus-internal sufficient condition*: LT-18 §7.3's log-Sobolev bound
>   α_LS ≥ λ₁(L_K)/(1 + βK d_max) (`18_entropy_bridge_theorem.md:501–533`) — and the
>   coherence floor keeps λ₁(L_K) bounded below (a PLM-legal lattice is connected with
>   coupling above threshold), so **the feasible set itself certifies the mixing hypothesis**
>   [DESIGN insight; LT-18 §7.3 is CANON with proof sketch, not kernel-proven].
> - **(H2) Regularity**: E_eff, g ∈ C¹ with Lipschitz gradients on 𝒦_feas; for E_eff this is
>   the HF derivative plus a fluctuation bound (finite ensemble: automatic from
>   `gibbsMean_hasDerivAt` + `gibbsVar` bounds; continuum: carried physics).
> - **(H3) Step sizes**: Robbins–Monro for b, c, with c_n/b_n → 0 and b_n · (mixing time) → 0.
> - **(H4) Boundedness**: K_n confined to a compact (engine K_max cap); μ_n bounded a.s. —
>   **needs proof or a projection ceiling; currently unproven** (§6, G5).
> - **(H5) Constraint qualification (MFCQ)** on the active set: active-constraint gradients
>   positively linearly independent. For the wall, ∇g_wall is a coordinate vector (trivial);
>   for the band, needs ∇I_φ ≠ 0 on the boundary — which follows from **R₀ strict
>   monotonicity (χ > 0)**, now **PROVEN** (`R0Monotone.lean`: `R0_deriv_pos`,
>   `R0_strictMonoOn` — landed same session). One node, two jobs; H5's MFCQ premise is
>   kernel-backed. *[Staleness fixed 2026-07-03.]*
> - **(H6) The state-dependent-temperature term**: the S_G·D/K² correction (§1.2) is either
>   included in the slow field or proven O(negligible) on the band (named lemma, §6 G4).
>
> **Conclusion**: (K_n, μ_n) converges a.s. to the set of KKT points of (P), and the fast
> empirical law converges to ρ_{β,K*}.
>
> **What exists vs what is new**: two-timescale martingale-noise convergence — exists
> (Borkar). Two-timescale with controlled Markov noise (the fast chain IS Markov noise, not
> martingale-difference) — exists in the SA literature (exact citation to be pinned; do not
> transcribe from memory). **New**: the conjunction of (i) THREE timescales with a projected
> dual, (ii) non-convex E_eff (KKT-point convergence, not global optimum), (iii) the fast
> kernel depending on the slow variable through BOTH the landscape and the temperature
> β = K/D, (iv) the multiplier-boundedness question for this g. That conjunction is T-PD,
> and no corpus or standard result covers it. **[FRONTIER — the honest theorem-pending core.]**

### 2.4 The budget recast (optional, falsifiable)

The certified cost K²/r can be read as the *soft form* of a hard budget Σ K² ≤ B whose dual
multiplier is 1/r. Under that reading the emergent r\* ≈ 6.92 (spine:95) is not a parameter but
**the equilibrium dual price of coupling** — and must covary with an imposed budget. [DESIGN;
prediction P4.]

---

## 3. Consistency checks against everything known

### (i) The CLR is the K-sector — with a sharp, computed surprise

**Reduction [PROVEN + COMPUTED-HERE].** Freeze the multipliers at zero (interior), restrict to
one bond, condition on the instantaneous alignment c = cos Δφ: the K-sector of L is exactly the
von Mises potential V(K) = η[−c·log I₀(K) + K²/r], and its gradient flow is the certified CLR
drift K̇ = η[c·R₀(K) − 2K/r] — kernel-proven, `CLR.lean:36–44` (N-CLR-GRAD). The constrained
functional therefore reproduces the CLR as its per-sample K-sector **by construction**.

**The surprise (all three numbers run this session, scipy — NOW CERT-ENFORCED:
`certs/annealed_extinction/annealed_extinction_cert.py`, wired into `ci/check.sh` 2026-07-03):**
which average the slow flow takes is load-bearing —

| Slow-flow candidate | Drift | Fixed points (r=6 / r=6.92) |
|---|---|---|
| PLM-conditioned (c ≈ 1, locked bonds) | η[R₀(K) − 2K/r] | **2.1725 / 2.7242** — reproduces the corpus bulk wells "2.17 at r=6 / 2.73 SOC" (spine:152) and the repulsion slope at K_BKT: **+0.1428** vs spine's +0.143 (spine:94–95) ✓ |
| Fully annealed Gibbs (c → ⟨cos⟩ = R₀(K), unit D) | η[R₀(K)² − 2K/r] (the "R₀² drive", spine:107–108) | **NONE for r < 8.2023** (min_K 2K/R₀(K)² = 8.2023 at K = 1.894) — at r\* ≈ 6.92 the annealed flow decays K → 0 |

**Consequence [COMPUTED-HERE + DESIGN]:** *the annealed Gibbs ensemble cannot sustain coupling
at the emergent resource level; coupling survives only because PLM-locked bonds hold c above
its annealed mean.* The K-sector of the unified functional must therefore be conditioned on
the **PLM (metastable) sector** — and the coherence-legality constraint (a) is precisely the
condition that keeps the fast marginal in that sector. The constraint is not a regularizer
bolted onto learning; **it is what makes the learning substrate exist at all.** This is a new,
sharp argument for the constrained form, and it is checkable (encode the 8.2023 threshold and
both fixed-point columns in the cert, §4.2).

### (ii) A9′ band-riding = primal-dual boundary tracking (the controller explained)

Mapping the state machine (`lattice_engine/src/a9.rs`) onto the multiplier dynamics:

| A9′ element | Primal-dual reading |
|---|---|
| **Consolidate**: noise = consolidate_d_frac × D_low (a9.rs:19–24, 364–366) | Primal descent riding the **lower boundary** of the band (D at its legal floor — complementary slackness with μ_plast active) |
| Trigger `saturated` (\|ΔI_H\| < ε_sat over window, a9.rs:358–359) | Primal stationarity detector: ∇ ≈ 0 at the current multipliers |
| Trigger `frozen_sync` (I_H > 0.95, a9.rs:360, default a9.rs:142) | **Constraint-activation event**: the over-ordering wall binds (the dead cos→1 state of spine:131–134 approaching) |
| **Noise** phase: D = d_low + d_topology, d_topology = π·K·Φ(R) the canonical vortex-nucleation budget (a9.rs:378–390, LM-31/LT-A9″ v2) | **Dual-ascent burst**: the noise a rising μ_wall would inject — sized by the topological budget, i.e., by the wall constraint's own physics |
| **Anneal**: ramp D back to consolidate level (a9.rs:405–422) | Multiplier decay after the violation clears |

The controller is a **bang-bang (relay) realization of primal-dual dynamics with μ quantized
into three levels**. This *explains* the state machine — including why 4/6 of its constants
fall inside windows *derivable from the constraints themselves* (LT03_DECALIBRATION table,
lines 79–86: D_noise window (1.121, 3.179) = "decohere global Fiedler mode ∧ keep neighbor
PLMs"; D_anneal window (0, 0.339) = "cluster-splitting Gibbs-inaccessible"), why the theory's
own window flags α_inter = 0.3 as ILLEGAL (line 85), and why T_consolidate = 600 retrodicts
the NPD=1 failure (line 86). **[DESIGN/FRONTIER — a mapping, not a theorem; made falsifiable
by P3.]**

### (iii) Why thermal relaxation fails (LT-154) but the controller works

LT-154 [EMPIRICAL]: annealing at physical T_eff misses gap closure by 2+ orders; recovery
would need ~400× the physical noise amplitude (schwinger doc:459,691). Under the constrained
functional this is *expected, not anomalous*:

- The transport-restoring configuration is **not the Gibbs minimum** of F at T_eff — the
  fragmented/polaron state is (LT-153, LT-160; schwinger doc §11.4–11.5) [EMPIRICAL].
- Equilibrium relaxation toward a non-minimum proceeds by Kramers escape: time ~ exp(ΔH/D).
  The de-calibrated D_low = ΔH_min/ln(T_obs/τ₀) is exactly this bookkeeping: within
  observation time T_obs, only barriers up to D·ln(T_obs/τ₀) are crossable — at physical
  T_eff, the needed barriers are exponentially out of reach; ~400× noise is what brute-force
  barrier crossing costs [DERIVED-kinetic form + EMPIRICAL magnitude].
- **Dual ascent is a different mechanism**: the multiplier term μᵀg(K) *reshapes the
  landscape* (tilts or removes the barrier) rather than waiting for noise to cross it.
  Multiplier motion is polynomial-time integral action; barrier crossing at fixed landscape is
  exponential-time. The A9″ noise phase injects the *topologically targeted* budget
  d_topology = π·K·Φ(R) (a9.rs:381–384) — landscape-aware forcing, not temperature.
- A fixed-λ scalarization also reshapes — but with one permanent tilt: too weak and it is the
  annealing regime (fails, as measured); strong enough to work and it permanently distorts
  E_pred (which exp17 would have detected as coupling). Only the *state-contingent* tilt
  threads both facts. **[DESIGN explanation; both anchors EMPIRICAL.]**

### (iv) exp17's orthogonality is a PREDICTION of the constrained form

Consider one accepted update δ. Under the **constrained form in the interior** (μ_coh = 0):
δ = −η∇E_pred + noise, so over an interior epoch

    corr(ΔI_H, ΔL_CE) ∝ ⟨∇I_H, ∇E_pred⟩ / (‖∇I_H‖·‖∇E_pred‖) + O(noise)

— the correlation equals the gradient alignment, with **no objective-induced coupling**.
Measured: 0.095, p = 0.46 → the gradients are unaligned in the sampled region and nothing
couples them. Under **fixed-λ scalarization**, δ = −η(∇E_pred + λ∇E_coh), and the update
itself injects a systematic component: E[ΔI_H] picks up −ηλ‖∇I_H‖²·(sign conventions) on
every step, forcing corr(ΔI_H, ΔL_CE) ≠ 0 *regardless of gradient alignment*, with magnitude
monotone in λ. So:

> **Constraint inactive ⇒ zero correlation** — exp17's null is the constrained functional's
> interior signature, not an embarrassment. The scalarized form cannot produce it without
> setting λ = 0, i.e., abandoning coherence coupling entirely. **[DERIVED-here at design
> level (elementary); input EMPIRICAL; sharpened into P1.]**

---

## 4. What to prove and what to simulate NOW

### 4.1 The Lean kernel: finite constrained-Gibbs KKT stationarity (one theorem)

Extends `GibbsEntropy.lean`; sits beside the parallel-track Hellmann–Feynman node. 1-D
(per-bond scalar K) with one inequality constraint — the honest finite kernel:

```lean
/-- KKT stationarity with complementary slackness, 1-D, one inequality constraint.
    Interior case: mathlib local-min ⇒ deriv = 0. Boundary case: one-sided derivative
    argument (short, new — mathlib has Lagrange equality multipliers, no inequality KKT). -/
theorem kkt_stationarity_1d
    (f g : ℝ → ℝ) (K✶ : ℝ)
    (hf : DifferentiableAt ℝ f K✶) (hg : DifferentiableAt ℝ g K✶)
    (hmin : IsLocalMinOn f {K | g K ≤ 0} K✶) (hfeas : g K✶ ≤ 0)
    (hcq : g K✶ = 0 → deriv g K✶ ≠ 0) :
    ∃ μ : ℝ, 0 ≤ μ ∧ μ * g K✶ = 0 ∧ deriv f K✶ + μ * deriv g K✶ = 0
```

**Gibbs instantiation** (the node that makes it *ours*): `f := fun K => gibbsMean (u K) β`
with `E_pred` as the observable, differentiability supplied by the Hellmann–Feynman node
(`dF/dK|_β = −⟨∂_K u⟩`, `STATE.md:168`) — giving `gibbs_kkt_stationarity`: **at a
constrained optimum of the finite-ensemble averaged predictive energy, the legality
multiplier exists, is nonnegative, vanishes off the boundary (complementary slackness =
exp17's regime), and equals the exchange rate on it.** [THEOREM-PENDING — both nodes are
days-scale; verify "no inequality-KKT in mathlib" by loogle at build time rather than
trusting this doc.]

### 4.2 The numeric cert (spec only — do not build in this doc's session)

`certs/unified_functional_pd/` — standalone numpy/scipy, no engine dependency (certs
discipline, `STATE.md:210–212`):

- **System**: N = 32 ring, Langevin fast layer at β = K/D (LT-18 §2.4); per-bond slow K by
  HF-estimated descent on ⟨E_pred⟩ + K²/r (E_pred = one-step phase-prediction error, or the
  LM-01 toy −qᵀWv); constraints I_φ ≥ τ\* = 0.3032 and D ∈ [D_low, πK̄/2]; dual
  μ ← [μ + c·g]₊ with c ≪ b ≪ fast rate.
- **Assertions**:
  - **A1 (band-riding emerges)**: under objective pressure toward incoherence, ≥ 50% of
    late-run steps have |g_coh| < ε with μ_coh > 0 (boundary-riding with active multiplier).
  - **A2 (exp17 signature)**: interior-epoch corr(ΔI_H, ΔE_pred) ∈ [−0.1, 0.1]; boundary-epoch
    |corr| > 0.3 with the KKT-predicted sign.
  - **A3 (multiplier recoverability)**: λ̂(t) from a logistic acceptance fit tracks the true
    μ(t) within 20% — validates the P2 instrument before it is pointed at real logs.
  - **A4 (no single λ)**: a fixed-λ arm swept over λ either violates the band or degrades
    E_pred relative to the primal-dual arm — no λ matches both.
  - **A5 (K-sector numbers)**: encode §3.i — bulk-well FPs 2.1725/2.7242, repulsion slope
    +0.1428, annealed-drive extinction threshold r_min = 8.2023.
- **Runtime**: minutes. Wire into `ci/check.sh` Gate 4 on landing.

---

## 5. Falsifiable predictions distinguishing CONSTRAINED from SCALARIZED

Each is measurable on an existing rig; each has a pre-stated outcome for both hypotheses.

**P1 — Stratified exp17 (the direct test).** Re-run/re-analyze the exp17-family correlation
*stratified by distance to the legality boundary* (|I_φ − τ\*|, and D − D_low), using existing
exp95 logs (`out/exp95_physics_first/*/logs/*.jsonl`, doc 46:140–144) or a cheap exp17 re-run
with the band distance logged.
- *Constrained predicts*: |corr(ΔI_H, ΔL_CE)| ≈ 0 in interior strata; sign-definite nonzero
  corr in near-boundary strata (multiplier active).
- *Scalarized (fixed λ > 0) predicts*: roughly uniform nonzero corr across strata.
- *Kill condition for this doc*: nonzero uniform corr, or zero corr even AT the boundary while
  the controller is demonstrably working, refutes the multiplier reading.

**P2 — The multiplier is integral, not instantaneous.** Fit a time-windowed logistic
acceptance model on SequenceCLR per-candidate traces (dL_CE, dI_H) → accept:
accept ~ σ(a·dL_CE + b·dI_H + const); λ̂(t) := b/a is the revealed exchange rate. (Doc 46 §6
names per-candidate trace logging as the pending promotion work — building it serves both.)
- *Constrained predicts*: λ̂(t) ≈ 0 in interior epochs; when the boundary binds, λ̂ rises with
  the **time-integrated** violation (dual ascent = integral action), not the instantaneous one
  — a testable phase lag.
- *Scalarized predicts*: λ̂(t) constant (up to noise) across epochs and lag-free.

**P3 — A9′ duty cycle scales with the violation integral.** From existing A9′ telemetry:
regress Noise-phase entry rate and dwell against the accumulated frozen-sync/saturation
excess (I_H − 0.95)₊ integrated since the last Noise phase.
- *Constrained (bang-bang dual) predicts*: entry rate ∝ violation integral; the LT-03 windows
  bound the slope.
- *Scalarized predicts nothing here* — a fixed λ has no state machine to explain.

**P4 — r is a dual price (budget recast, §2.4).** On the CLR SOC rigs (keystone2 certs),
impose an explicit Σ K² cap and vary it.
- *Constrained-budget predicts*: the emergent r\* shifts monotonically with the cap
  (multiplier = shadow price), and the bulk well tracks the §3.i fixed-point formula with the
  effective r.
- *Soft-cost-only predicts*: r is a fixed parameter; capping Σ K² below the free equilibrium
  just clips, without the well tracking the FP formula.

---

## 6. Honest gaps

**What this document is**: DESIGN throughout, except where labeled PROVEN (kernel citations),
EMPIRICAL (cited measurements), COMPUTED-HERE (§1.2 chain rule; §3.i fixed points 2.1725 /
2.7242, slope +0.1428, threshold r_min = 8.2023 — run with scipy this session, encoded nowhere
yet), or IMPORTED. Nothing here is a theorem about the real system until §4's nodes land.

- **G1 (theorem-pending, small)**: `kkt_stationarity_1d` + Gibbs instantiation (§4.1). *(The
  other two G1 items LANDED 2026-07-02/03: Hellmann–Feynman (`gibbsFree_hasDerivAt`) and R₀
  strict monotonicity (`R0_deriv_pos`/`R0_strictMonoOn`) are PROVEN, kernel-certified.)*
- **G2 (open design choice)**: the correct collective form of the vortex-marginality wall.
  Per-core-bond K ≤ 2/π vs vortex-count floor vs renormalized-stiffness form — unresolved;
  the naive *global* per-bond ceiling is CONTRADICTED by the living-regime K_bulk ≈ 1.60
  (spine:143). The two-channel Fiedler-budget mechanism (spine:157–161) is the candidate that
  would make the wall AND the bulk emerge from one budget constraint [FRONTIER, "low-to-
  moderate odds" per the spine's own assessment].
- **G3 (the big theorem)**: T-PD (§2.3) — three-timescale projected primal-dual with Langevin
  fast layer, non-convex objective, and state-dependent temperature. New mathematics; the
  Borkar citation is a template, not a proof, and its exact chapter/theorem numbers are
  UNVERIFIED-HERE (pin before proof work; same for the controlled-Markov-noise extension).
- **G4 (named lemma)**: the S_G·D/K² state-dependent-temperature correction (§1.2) — include
  in the slow field or bound it on the band. Derived here by chain rule (sympy-checked);
  its sign/units in engine conventions are unaudited.
- **G5 (unproven hypothesis)**: μ-boundedness (H4). Dual iterates can blow up when the
  feasible set is thin; a projection ceiling is the engineering fallback but weakens T-PD.
- **G6 (evidence thinness)**: exp17 is a single 2025-12-18 measurement on the coherence_head
  rig; P1's stratified re-measurement must run before "orthogonality" carries more weight than
  one p = 0.46 null. A negative result on P1 is a result — it kills §2.2's identification.
- **G7 (RESOLVED 2026-07-03 — amplitude stays OUT)**: this doc designs the (θ, K, μ) skeleton
  at a ≡ 1, and the heteroscedastic-rescue verdict is now in (**branch 5, PRECISION DIES** —
  `T5_RESCUE_PREREG_2026-07-02.md`): amplitude is behaviorally decorative on the tested rig
  family. The a ≡ 1 skeleton is therefore the RIGHT scope, not a deferral. Amplitude re-enters
  this functional only if a future NEW pre-registration (prereg §7's named escape routes)
  reverses the verdict.
- **G8 (speculation, flagged as such)**: the A9′ ≡ primal-dual mapping (§3.ii) and the
  r-as-dual-price recast (§2.4) are interpretations until P3/P4 run.

**Relation to the keystone**: the spine's z=4 selection functional (`F = E − T·S_complexity`,
survey §4) faces the same LT-214 obstruction — if the critical operating point of the
*crystallization* functional is also constraint-carried rather than minimum-carried, the
two-channel budget mechanism is the shared form. Whichever side (learning or crystallization)
lands the constrained functional first hands the other its structure. [FRONTIER.]

---

*Sources verified this session (file:line for every load-bearing citation):
`LEARNING_THERMODYNAMICS_2026-07-02.md` (all) · `COHERENCE_FIRST_FOUNDATION.md` §3–4
(:73–222) · canon LM-01 (:22,52,56–62) · doc 46 = `46_wm_predictive_energy_constrained_clr_consistency.md`
(:33–42,131–147) · LT-18 (:114–122,173–193,469–533) · `CLR.lean` (:26–44) ·
`GibbsEntropy.lean` (:49–61,72,100,142,150,173) · `LT03_DECALIBRATION_2026-06-24.md`
(:13,23–26,57–73,79–86) · `a9.rs` (:18–30,142,358–425) · schwinger frontiers doc (:459,691) ·
LT-21 (:341–357,449–455) · `STATE.md` (:167–168). Numbers run this session: R₀(2/π) =
0.303202461669737; D_high(K=2) = π; FPs 2.1725/2.7242; slopes +0.1428; r_min = 8.2023 at
K = 1.894; 16/π² = 1.6211; sympy dF/dβ − S/β² ≡ 0. Borkar chapter/theorem numbers and the
absence of inequality-KKT in mathlib are the two UNVERIFIED-HERE external claims, flagged
inline.*
