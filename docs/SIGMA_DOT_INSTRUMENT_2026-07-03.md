# The σ̇ Instrument — trajectory-level entropy production for the T4 speed-limit program, validated on known answers (2026-07-03)

*Closes the named T4 instrument gap: `LEARNING_THERMODYNAMICS_2026-07-02.md` §3 ("the program has
no instrument for the physical entropy-production rate σ̇ — the existing 'entropy production'
code is a spectral dS/dK, a different object") and `EP_GAP_LEDGER_2026-07-03.md` POLISH
("Instrument gap: no σ̇ estimator exists yet"). Artifacts:
`foundation/experiments/ep_kuramoto/sigma_dot_instrument.py` (+ `sigma_dot_results.json`), which
reuses the exact `ep_toy.py` task instance (seed 0, identical module-level draw order;
task-identity check: pattern-0 clamped-Hessian min-eig 0.504115660050 vs the stored
`ep_toy_results.json` value, match = True, bit-exact). Every number below is from the committed
in-tree run (`python3 sigma_dot_instrument.py`, 376.7 s, deterministic, **exit 0, all five
pre-set verdicts PASS**).*

**Labels**: the instrument (Part 1) is **EMPIRICAL — validated on cases with known answers**
(exact equilibrium sampling, quadrature ground truth, the Jarzynski identity). The T4 material
(Part 2) is **EXPLORATORY — scoping for the T4 theorem, NOT a test of a stated inequality**;
T4's precise form is unproven and unspecified, and nothing in Part 2 gates the verdicts.

---

## 0. What this document establishes

1. **[EMPIRICAL, validated]** A trajectory-level estimator of the **medium (bath) entropy
   production** σ̇_med = Q̇/T for overdamped Langevin Kuramoto dynamics, with Sekimoto
   stochastic-energetics heat bookkeeping in the **Stratonovich midpoint convention**, passes all
   five validation gates: equilibrium-zero within 3 SE (three independent cases, including the
   ep_toy 20-oscillator network), per-trajectory first-law closure at O(dt) (measured log-slopes
   1.01/1.01/1.00), driven-quench dS_med within 2.4 SE of quadrature ground truth (4 step sizes),
   Jarzynski ⟨e^(−W/T)⟩ = e^(−ΔF/T) within 2.5 SE (4 batches), and the Itô control (§1.4)
   within 0.78% of its corrected analytic prediction (§2).
2. **[EMPIRICAL + derivation]** The **Itô-scored heat is +⟨|∇U|²⟩/T, not −⟨|∇U|²⟩/T** (in σ̇
   units). An earlier draft of the instrument carried the wrong sign in the docstring and in the
   `ito_predicted_rate` field; the measured value (+1.7405 at K=2, T=0.5 vs |prediction| 1.7270)
   fixed the sign — caught in adversarial re-review, derivation in §1.4, now asserted by verdict
   V5. The discretization convention is load-bearing: same data, left-point scoring, gives a
   ~4400 SE spurious positive rate where midpoint scoring gives zero.
3. **[EMPIRICAL]** The equilibrium detectability floor of the estimator is
   SE(σ̇) ≈ 1.1/(√n_traj · τ) on the von Mises test case — **1/τ, not 1/√τ** (§2.4): at fixed
   potential the fluctuating part of Q is the boundary term −ΔU, which is bounded. The in-code
   note's √(n·τ) form is the correct *shape for a genuine NESS* (bulk-accumulating Q); at strict
   equilibrium the floor falls faster. Signals below this floor are unmeasurable at a given budget.
4. **[EXPLORATORY]** T4 scoping on the exact ep_toy task with thermal (Langevin) settling:
   EP learning survives finite temperature up to T = 0.1 and fails at T = 0.3 (by the
   loss_final < 0.5·loss_initial criterion); cumulative descent-per-dissipation
   η = −ΔL/Q_diss falls monotonically from 0.148 (T=0) to 0.024 (T=0.3); the best observed
   10-epoch block ratio is 0.668 (T=0.01). These are the empirical shapes a stated T4 inequality
   must accommodate — they test nothing yet (§3).
5. **[FRONTIER]** What the real T4 theorem still needs from and beyond this instrument: an
   Ṡ_sys estimator, the theorem statement itself, and the toy→engine bridge (§5).

---

## 1. Instrument spec

### 1.1 Dynamics and conventions (stated once, used everywhere)

Overdamped Langevin, unit mobility (γ = 1, k_B = 1), Euler–Maruyama:

    dθ = −∇_θ U(θ; λ) dt + √(2T) dW        (free coordinates)
    θ_{n+1} = θ_n − ∇U(θ_n) dt + √(2T dt) ξ_n,   ξ ~ N(0, I)

Clamped coordinates (inputs) do not move: no drift, no noise, no heat. Potential
U(θ; W, β) = H(θ; W) + β·C(θ) with H = −½ Σ_ij W_ij cos(θ_i − θ_j) (the `ep_toy.py` convention,
matching `Foundation/Rung0_Substrate/Kuramoto.lean` up to the symmetric-pair parametrization) and
C = Σ_o (1 − cos(θ_o − target_o)).

### 1.2 Heat (Sekimoto), work, first law

Heat dissipated INTO the bath along a segment at fixed λ = (W, β), Sekimoto stochastic
energetics:

    Q = −∫ ∇U(θ) ∘ dθ            (∘ = Stratonovich)

**Discretization convention (load-bearing)**: midpoint rule,

    δQ_n = −∇U( (θ_n + θ_{n+1})/2 ) · (θ_{n+1} − θ_n),

i.e. the systematic force F = −∇U evaluated at the midpoint of the realized increment. The
midpoint rule reproduces dU|fixed-λ = ∇U ∘ dθ to O(|δθ|³) per step, which is what makes the
first law close. Work happens only *between* segments, at fixed θ (instantaneous quenches):
δW = U(θ; λ_new) − U(θ; λ_old). First law per segment: ΔU = −Q, so the per-trajectory residual
**r = ΔU + Q is the instrument's built-in self-test**, expected O(dt) per unit time — verified
in §2.2, gated by verdict V2.

### 1.3 Entropy — scope of what is measured

ΔS_med = Q/T and σ̇_med = Q/(T·τ). **This instrument measures the MEDIUM (bath) entropy
production only.** The system (Shannon) entropy change ΔS_sys needs a density estimate and is
NOT measured at trajectory level; total EP = ΔS_med + ΔS_sys. In the quench validation, ΔS_sys
is known analytically (von Mises) and total EP is cross-checked via (⟨W⟩ − ΔF)/T. In a NESS,
S_sys is constant and σ̇_med IS the total EP rate.

### 1.4 The Itô control — corrected sign, with derivation

The control: score the *same* equilibrium trajectories with the Itô (left-point) rule
δQ_ito = −∇U(θ_n)·δθ and compare to the midpoint rule.

**Derivation (Itô vs Stratonovich discretization of dQ = F ∘ dθ, F = −∇U).** With
δθ = F dt + √(2T) dW, the left-point force is *independent* of the noise increment, so
E[F·dW] = 0 and only the drift term survives:

    E[δQ_ito] = ⟨|F|²⟩ dt = +⟨|∇U|²⟩ dt.

The Stratonovich midpoint rule adds the Itô correction −T⟨∇²U⟩ dt (from the ½ δθᵀ(∇∇U)δθ
cross-term, E[δθ_i δθ_j] = 2T dt δ_ij at leading order). At Gibbs equilibrium, integration by
parts gives ⟨∇²U⟩ = ⟨|∇U|²⟩/T, so the correction cancels the drift term **exactly**:
E[δQ_strat] = 0. Itô-scoring keeps the +⟨|∇U|²⟩ drift term and loses the −T·Laplacian
compensation, hence

    σ̇_ito = E[δQ_ito]/(T dt) = **+⟨|∇U|²⟩/T > 0.**

**Erratum, recorded honestly:** the instrument's first draft claimed −⟨|∇U|²⟩/T in both the
docstring and the JSON `ito_predicted_rate` field. The measurement (+1.7405, i.e. positive and
equal to |prediction| to within 0.78%) refuted the drafted sign; adversarial re-review confirmed
the bug; docstring, prediction field, and the V5 verdict now carry the corrected **+** sign.
The residual +0.78% (dt = 0.01) / +0.43% (dt = 0.005) is the O(dt) Euler–Maruyama stationary
bias — it halves with dt, as it should.

---

## 2. Validation on known answers [EMPIRICAL — all verdicts PASS]

### 2.1 Equilibrium: σ̇ = 0, and the Itô control — verdicts V1, V5

| case | dt | n_traj | σ̇_med (measured) | gate | Itô-scored rate | prediction +⟨\|∇U\|²⟩/T | rel dev | verdict |
|---|---|---|---|---|---|---|---|---|
| von Mises K=2, T=0.5, τ=20, exact-equilibrium start | 0.01 | 20,000 | −0.00013 ± 0.00039 | \|mean\| < 3 SE ✓ | +1.7405 ± 0.0008 | +1.7270 (analytic) | +0.78% | **PASS** |
| von Mises, same | 0.005 | 20,000 | +0.00029 ± 0.00040 | ✓ | +1.7344 ± 0.0007 | +1.7270 (analytic) | +0.43% | **PASS** |
| ep_toy network N=20, T=0.1, burn-in 60, τ_meas=20 | 0.01 | 512 | +0.00479 ± 0.00859 | ✓ | +45.938 ± 0.040 | +45.834 (empirical ⟨\|∇U\|²⟩_free/T = 4.58341/0.1) | +0.23% | **PASS** |

- **V1 equilibrium-zero: PASS** (gate is 3 SE; all three cases in fact sit within 1 SE:
  0.33 / 0.74 / 0.56 SE).
- **V5 Itô control: PASS** — gate is *relative* (2%), not pure-SE: at n_traj = 2×10⁴ the Itô
  estimator resolves its own O(dt) discretization bias (+0.78% ≈ 18 SE), so an SE-gate would
  fail on a real-but-irrelevant bias; 2% covers the O(dt) bias with margin while a sign error is
  off by 200%. Both the positive sign and the magnitude are asserted. The network prediction uses
  the trajectory-measured ⟨|∇U|²⟩ on free coordinates (no analytic value exists there); the
  measurement consumes no RNG draws, so the trajectories are unchanged by adding it.
- Contrast that carries the whole point of the convention section: on identical data the
  midpoint rule gives 0.00 ± 0.0004 and the left-point rule gives +1.74 — the discretization
  convention is not a detail, it is the difference between measuring entropy production and
  measuring ⟨|∇U|²⟩/T.

### 2.2 First-law closure — verdict V2

Per-trajectory residual |ΔU + Q| per segment, gate: mean ≤ 0.05·dt·τ, plus O(dt) scaling:

| segment | dt | mean \|ΔU+Q\| | max | tolerance | margin |
|---|---|---|---|---|---|
| vM equilibrium, τ=20 | 0.01 | 3.43×10⁻³ | 1.92×10⁻² | 1.00×10⁻² | 2.9× |
| vM equilibrium, τ=20 | 0.005 | 1.70×10⁻³ | 9.25×10⁻³ | 5.00×10⁻³ | 2.9× |
| network, τ_meas=20 | 0.01 | 2.87×10⁻³ | 1.13×10⁻² | 1.00×10⁻² | 3.4× |
| quench relax, τ=40 | 0.02 | 9.84×10⁻³ | 6.03×10⁻² | 4.00×10⁻² | 4.0× |
| quench relax, τ=40 | 0.01 | 4.90×10⁻³ | 3.06×10⁻² | 2.00×10⁻² | 4.0× |
| quench relax, τ=40 | 0.005 | 2.44×10⁻³ | 1.59×10⁻² | 1.00×10⁻² | 4.1× |
| quench relax, τ=40 | 0.0025 | 1.22×10⁻³ | 6.47×10⁻³ | 5.00×10⁻³ | 4.0× |

Closure-error scaling across the quench dt-ladder: local log-slopes **1.01, 1.01, 1.00** —
the predicted O(dt¹), clean. **V2: PASS.** The gate discriminates the convention, not just
numerics: a left-point-scored heat would leave a residual ~⟨|∇U|²⟩·τ ≈ 17 on the vM case,
~1.7×10³ times over tolerance.

### 2.3 Driven quench with analytic ground truth, and Jarzynski — verdicts V3, V4

Instantaneous quench K1=1 → K2=2 at T=0.5 on the von Mises oscillator, exact equilibrium start
at K1, relax τ=40 at K2. Quadrature ground truth: ⟨W⟩ = −0.697775, Δ⟨U⟩ = −1.029271,
⟨Q⟩ = +0.331496, ΔF = −0.800490, **ΔS_med = +0.662992**, ΔS_sys = −0.457562,
ΔS_tot = (⟨W⟩−ΔF)/T = +0.205430 (identity ΔS_med + ΔS_sys − ΔS_tot = +4.4×10⁻¹⁶). Note the
instrument-relevant anatomy: ΔS_med > 0 and ΔS_sys < 0 with total EP > 0 — the medium and
system entries have opposite signs here, which is exactly why measuring only σ̇_med must be
labeled as such (§1.3).

| dt | n_traj | ⟨W⟩ (meas) | ⟨Q⟩ (meas) | ΔS_med (meas) | dev vs analytic | Jarzynski ⟨e^(−W/T)⟩ | vs e^(−ΔF/T) = 4.9579 |
|---|---|---|---|---|---|---|---|
| 0.02 | 20,000 | −0.6974 ± 0.0029 | +0.3306 ± 0.0064 | +0.6612 ± 0.0128 | −0.14 SE | 4.9578 ± 0.0157 | −0.0 SE |
| 0.01 | 20,000 | −0.7046 ± 0.0028 | +0.3166 ± 0.0063 | +0.6332 ± 0.0126 | −2.37 SE | 4.9953 ± 0.0155 | +2.41 SE |
| 0.005 | 20,000 | −0.6993 ± 0.0028 | +0.3277 ± 0.0064 | +0.6553 ± 0.0127 | −0.60 SE | 4.9615 ± 0.0157 | +0.23 SE |
| 0.0025 | 10,000 | −0.6947 ± 0.0041 | +0.3333 ± 0.0091 | +0.6666 ± 0.0183 | +0.20 SE | 4.9432 ± 0.0224 | −0.66 SE |

**V3 (all |dev| ≤ 3 SE): PASS. V4 (all Jarzynski |dev| ≤ 3 SE): PASS.** Honest note on the
dt=0.01 row, the only one above 1 SE: its three ~2.4 SE deviations are **coherent, not
independent** — ⟨W⟩ sits −2.42 SE low, and for an instantaneous quench W is a function of the
initial samples alone, so a slightly atypical θ₀ batch propagates to Q (first law), ΔS_med, and
e^(−W/T) together. There is no dt trend (the finest step sits at +0.20 SE), so this is sampling,
not discretization.

### 2.4 Sampling-noise floor [EMPIRICAL]

vM K=2, T=0.5 equilibrium, SE of the σ̇ estimate over (n_traj, τ) ∈ {100, 1000, 10000} ×
{10, 40, 160}: the nine cells collapse under SE·√n_traj·τ to 1.03–1.15 (e.g. n=10⁴, τ=160:
SE = 7.2×10⁻⁵). So the floor is

    SE(σ̇_med) ≈ 1.1 / (√n_traj · τ)     [this case; 1/τ, NOT 1/√τ]

with an analytic cross-check: at fixed λ, per-trajectory Q = −ΔU + O(dt·τ), and ΔU is a bounded
boundary term, so sd(Q) ≈ √2·sd_eq(U) = √2·K·sd(cos θ) = 0.554, giving SE = 0.554/(T·τ·√n) =
1.109/(√n·τ) — matching the collapse constant. Caveat recorded: the in-code note states a
√(n·τ) shape; that is the right form for a *genuine NESS* (Q accumulates in the bulk, variance
∝ τ) but at strict equilibrium the floor falls as 1/τ. For T4 use the conservative reading:
**a claimed σ̇ is only measurable if it exceeds ~1.1/(√n·τ) (equilibrium-floor) at the chosen
budget** — a NESS-side floor should be re-measured in situ.

---

## 3. T4 empirical scoping [EXPLORATORY — scoping for T4, NOT a test of a stated inequality]

*T4's precise form (which σ̇, which constants, the ⟨‖∇I_H‖²⟩ factor of the Cauchy–Schwarz
route) is UNPROVEN and unspecified — `LEARNING_THERMODYNAMICS_2026-07-02.md` §3. Nothing here
gates the verdicts; these are the empirical shapes a stated inequality must accommodate.*

EP training on the exact ep_toy task with **Langevin settling at temperature T** replacing
deterministic settling; the finite-T gradient estimate is the contrast of thermal time-averages
ĝ = (⟨∂H/∂W⟩₊β − ⟨∂H/∂W⟩₋β)/(2β) — the `FiniteTempEP.lean` object (EP_GAP_LEDGER Gap 2)
evaluated empirically. Config: 150 epochs, β = 0.1 symmetric, lr = 0.05, dt = 0.01, 1000
settle + 1000 measure steps per segment, full per-epoch thermodynamic ledger (loss, Q per
segment, K-update work, |ĝ|², closure). Loss criterion for "LEARNS": final < 0.5 × initial.

| T | loss initial → final | learns? | Q_diss total | ΔS_med = Q/T | η = −ΔL/Q (cumulative) | max 10-epoch block η | closure max |
|---|---|---|---|---|---|---|---|
| 0 | 4.6420 → 1.8118 | LEARNS | 19.165 | — (finite Q at T=0) | 0.1477 | 0.4348 | 1.6×10⁻³ |
| 0.001 | 4.6408 → 1.6709 | LEARNS | 23.166 | 23,166 | 0.1282 | 0.3962 | 1.8×10⁻³ |
| 0.003 | 4.5929 → 1.7077 | LEARNS | 24.140 | 8,047 | 0.1195 | 0.4784 | 2.0×10⁻³ |
| 0.01 | 4.6157 → 1.7917 | LEARNS | 25.161 | 2,516 | 0.1122 | 0.668 | 2.7×10⁻³ |
| 0.03 | 4.6070 → 2.0711 | LEARNS | 39.309 | 1,310 | 0.0645 | 0.2501 | 5.0×10⁻³ |
| 0.1 | 4.5384 → 1.8268 | LEARNS | 45.878 | 458.8 | 0.0591 | 0.112 | 2.0×10⁻² |
| 0.3 | 4.7412 → 2.6249 | FAILS | 88.321 | 294.4 | 0.0240 | 0.0468 | 7.4×10⁻² |

Observations (descriptive only):

1. **EP learning survives thermal settling** up to T = 0.1 on this instance and fails the 0.5×
   criterion at T = 0.3 (loss still decreases, 4.74 → 2.62, but stalls high). The thermal
   gradient estimate ĝ works as `FiniteTempEP` says it should, at usable temperatures.
2. **Descent-per-dissipation η = −ΔL/Q_diss decreases monotonically in T** (0.148 → 0.024,
   6.1× across the sweep). Any T4-shaped bound relating loss-descent rate to σ̇ must sit above
   the best observed block ratio, 0.668 (T = 0.01, epochs 130–140 block).
3. **The T→0 budget variable is Q, not ΔS_med**: Q_diss stays finite as T→0 (19.165 at T = 0 —
   deterministic descent heat), while ΔS_med = Q/T diverges (23,166 at T = 0.001). A speed
   limit stated in σ̇ alone cannot be uniform in T down to T = 0; the T = 0 column is the
   degenerate edge a correct statement must handle (or exclude).
4. Dissipation anatomy: for T ≤ 0.01, Q_diss is nearly T-flat (19.2 → 25.2) and dominated by
   relaxation of K-update work; by T ≥ 0.03 bath heat takes over (free-phase share rises from
   9.0/19.2 at T = 0 to 58.5/88.3 at T = 0.3). W_switch ≡ 0 identically in the ledger — a
   bookkeeping identity, not a measurement: the ±β replicas are cloned from the same free state,
   so their switch-on works cancel exactly.
5. Closure stays ≤ 7.4×10⁻² per epoch-segment worst-case across the sweep (T = 0.3), i.e. the
   ledger's first law holds through training, not just in Part-1 validation.

---

## 4. Honest scope (read before citing)

1. **Toy scale, one instance**: N = 20 oscillators, the seed-0 ep_toy task, von Mises single
   oscillator for ground truth. Nothing here is engine-scale, language, or L0/L1.
2. **Overdamped, unit mobility, k_B = 1**: no inertia, no underdamped regime, no
   position-dependent mobility. Heat and EP definitions are tied to this dynamics class.
3. **Only MEDIUM entropy is measured at trajectory level** (§1.3). ΔS_sys enters the validation
   only through the von Mises analytic values. Total-EP claims from this instrument alone are
   valid **only in a NESS**; the quench anatomy (ΔS_med = +0.663 vs ΔS_tot = +0.205 here) shows
   how wrong "σ̇_med ≈ σ̇_tot" can be in a transient.
4. **Discretization-dependent**: the midpoint (Stratonovich) convention is load-bearing (§1.4,
   §2.1); first-law closure is O(dt), not exact; the Itô control itself shows the O(dt)
   Euler–Maruyama stationary bias (+0.78% at dt = 0.01). All Part-1 gates were passed at the
   stated dt values; a different integrator needs re-validation.
5. **The scoping's ĝ is a finite-time-average estimator** (1000-step windows); its variance and
   settling bias are not characterized here (Gap-4 machinery in `EP_BOUNDS_2026-07-03.md` covers
   the deterministic-settling analogue; the thermal version is open).
6. **Work protocol is quench-only** (parameter jumps at fixed θ). Continuous driving
   (λ̇ ≠ 0 during a segment) is not implemented; Jarzynski was validated in the regime where W
   is an initial-state function — the identity is exact there, which is what makes it a
   *validation* target rather than a physics result.
7. **Toy→engine gaps inherited**: the engine substrate runs off-equilibrium with heterogeneous
   ω and a fixed substep budget (`EP_KURAMOTO_2026-07-02.md` §4, items 1, 3, 7–8); none of that
   is addressed by this instrument.

---

## 5. What the real T4 theorem needs from this instrument [FRONTIER]

The T4 target (`LEARNING_THERMODYNAMICS_2026-07-02.md` §3): a finite-time bound of the shape

    (dI_H/dt)² ≤ D · σ̇ · ⟨‖∇I_H‖²⟩        (Cauchy–Schwarz route, form NOT yet fixed)

in the formalism LT-18 §7 already uses. The route and what each side needs:

- **The bound side is LT-18 §7's log-Sobolev machinery** (`18_entropy_bridge_theorem.md`
  §7.1–7.3, CANON with proof sketch, not kernel-proven): the KL-dissipation identity
  d/dt D_KL(ρ_t‖ρ_β) = −D ∫ ρ_t |∇ln(ρ_t/ρ_β)|² — whose right-hand side IS the total
  entropy-production rate of the relaxing ensemble (up to the D/T dictionary) — plus the
  log-Sobolev constant α_LS ≥ λ₁(L_K)/(1 + βK·d_max) giving exponential contraction. A T4
  statement would bound observable-descent rates by this dissipation functional.
- **The measurable side is what this instrument now supplies**: σ̇_med = Q̇/T at trajectory
  level, validated to zero at equilibrium within 3 SE, against analytic ground truth to 2.4 SE
  when driven, first-law-closed at O(dt), with a quantified detectability floor (§2.4). This is
  the number an experimental T4 check would put on the right-hand side — in a NESS it is the
  total σ̇; elsewhere it is a lower-bound component of it.
- **Still missing, named**:
  1. **An Ṡ_sys estimator** (density/score estimation over the ensemble) — without it, total-EP
     statements are NESS-only. This is the system-entropy half of the instrument gap; only the
     medium half is closed here.
  2. **The T4 statement itself** — which σ̇ (medium, total, or the KL-dissipation functional),
     which observable (I_H, the loss, or C), which constants. Until stated, Part 2 stays
     labeled EXPLORATORY and cannot be upgraded.
  3. **The toy→engine bridge** — settle-mode/ω-frames/thermal-vs-annealed
     (`EP_KURAMOTO_2026-07-02.md` §4 items 1, 3, 7) before any engine-side σ̇ is meaningful.
  4. **The scoping→theorem link**: the measured η = −ΔL/Q shapes (§3: monotone in T, block
     maximum 0.668, finite-Q degenerate T=0 edge) are the constraint data a candidate T4
     inequality must clear on this instance before being worth proving in general.

---

## 6. Status ledger

| Claim | Label |
|---|---|
| σ̇_med estimator (Sekimoto midpoint heat, quench work, ΔS_med = Q/T) | EMPIRICAL — validated on known answers, all 5 verdicts PASS |
| Equilibrium σ̇ = 0 within 3 SE (vM ×2 dt, network) | EMPIRICAL — V1 PASS |
| First-law closure O(dt), mean ≤ 0.05·dt·τ, slopes 1.01/1.01/1.00 | EMPIRICAL — V2 PASS |
| Quench ΔS_med vs quadrature within 2.4 SE (4 dt), coherent-batch note | EMPIRICAL — V3 PASS |
| Jarzynski ⟨e^(−W/T)⟩ vs e^(−ΔF/T) within 2.5 SE (4 batches) | EMPIRICAL — V4 PASS |
| Itô-scored rate = **+⟨|∇U|²⟩/T** (sign corrected; +0.78%/+0.43%/+0.23% agreement) | EMPIRICAL + derivation — V5 PASS; erratum recorded §1.4 |
| Noise floor SE ≈ 1.1/(√n·τ) at equilibrium (1/τ law, boundary-term argument) | EMPIRICAL + analytic cross-check (this case) |
| T4 scoping table (survival to T=0.1, η monotone ↓, T=0 finite-Q edge) | EXPLORATORY — scoping for T4, NOT a test of a stated inequality |
| T4 theorem, Ṡ_sys estimator, engine bridge | FRONTIER — named, §5 |

*Discipline note: every number in this document is from `sigma_dot_results.json` as produced by
the committed `sigma_dot_instrument.py` run of 2026-07-04 (376.7 s, exit 0; task identity to
`ep_toy` verified bit-exactly; the same Part-1A draw order was independently reproduced in
adversarial re-review before the sign fix, giving identical equilibrium numbers). The verdict
gates (3 SE, 0.05·dt·τ, 2% relative for the Itô control) are stated in the script header with
their measured margins; the Itô gate is relative rather than SE-based because the estimator
resolves its own O(dt) bias — the reasoning is in the code comment above `ITO_REL_TOL`. This
document updates nothing else; ledger/tracker lines belong to the orchestrator.*
