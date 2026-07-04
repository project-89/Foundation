# Equilibrium Propagation on the Kuramoto Energy — the load-bearing theorem for backprop-free learning, honestly staged (2026-07-02)

*Executes the T2 verdict of `LEARNING_THERMODYNAMICS_2026-07-02.md:94-98`: record the honest
downgrade of the Dec-18 rule, state the Kuramoto-EP theorem rigorously, and build the missing
nudged-settling phase in miniature. Companion artifact:
`foundation/experiments/ep_kuramoto/ep_toy.py` (+ `ep_toy_results.json`), which demonstrates the
mechanism numerically at toy scale. Every file:line citation below was read this session; every
number was produced by the cited run.*

**Label taxonomy used throughout**: PROVEN (kernel-certified in Lean, or proved at paper level —
always annotated which) / EMPIRICAL (measured, scale stated) / IMPORTED (from literature, citation
verified) / REFUTED / FRONTIER (open, named).

---

## 0. What this document establishes

1. **[RECORDED]** The Dec-18 propose/test/accept rule is greedy zeroth-order descent — NOT
   equilibrium propagation, not gradient-matching (§1).
2. **[PROVEN, paper level]** The Scellier–Bengio EP theorem holds for the program's own
   kernel-certified Kuramoto energy, under hypotheses stated exactly, with the global-phase
   degeneracy identified and handled (§2).
3. **[PROVEN, paper level]** The EP update on the Kuramoto energy is *contrastive Hebbian in the
   alignment* — structurally the CLR's cos-drive evaluated contrastively — and the precise sense
   in which the shipped CLR is the free-phase-only half of EP is worked out, including where the
   R₀(K) gain lives (§2.5). Sharpest form: **LT-21's score-identity gradient IS finite-temperature
   EP with the wrong objective; the Dec-18 rule has the right objective with no gradient
   structure; EP is the completion of both.**
4. **[EMPIRICAL, toy scale — 20 oscillators, 6 patterns, NOT engine scale, NOT language]** The
   nudged-settling mechanism exists and matches ground-truth gradients on our native energy:
   cosine similarity 0.99999995 at β=10⁻³ (one-sided), relative error scaling O(β) one-sided /
   O(β²) symmetric as the theorem predicts; training with the EP rule descends the task cost
   −92.7% while a magnitude-matched random-sign control stays flat (§3).
5. **[FRONTIER]** The concrete gap list between the engine's settling machinery and an EP-capable
   nudged phase, from bounded recon of the Rust engine (§4).

---

## 1. The honest downgrade: what the Dec-18 rule actually computes

### 1.1 The rule, as specified and as shipped

The Dec-18 mechanism (the program's flagship "CLR can replace backprop" move) is specified in
`journal/2025-12-18-clr-replaces-backprop.md:42-46`:

> Two-state compare protocol:
> 1. Measure current predictive energy
> 2. Propose K update targeting correct tokens
> 3. Apply tentatively and remeasure
> 4. Accept if energy decreased AND legality holds

Canonized at `lattice_engine/docs/canon/LM-01_clr_predictive_energy.md:66-73` (accept iff
`E_after < E_before − ε_pred-improve` AND `legality(K_after)`), and shipped as a Rust library at
`lattice_engine/src/clr_predictive_energy.rs:21-27` with the acceptance predicate at `:74-79`
(`ΔE = E_after − E_before < −pred_improve_threshold`). Status: PROPOSED, library-only, never
integrated (LM-01 promotion log, `LM-01_clr_predictive_energy.md:146-147`).

### 1.2 What it computes — precisely

Per probe, the rule evaluates the loss at two points, `ℓ(K)` and `ℓ(K + ΔK_proposal)`, and commits
the proposal iff the difference clears a threshold and a legality gate. Formally (the program's own
referee, `papers/current/hybrid_lm/no_backprop_theorems.md:55-63` "Update rule class"):

- **It is zeroth-order**: only function *values* enter; no derivative of ℓ is ever formed.
- **The acceptance decision extracts ≤ 1 bit per probe** (sign of ΔE relative to −ε). The update
  *direction* is the proposal itself, drawn from the proposal family 𝒢 — eligibility traces,
  novelty masks — not from any gradient.
- **It is greedy coordinate/proposal descent**: `no_backprop_theorems.md:141-159` (Theorem 4)
  proves exactly this — the process converges to a *proposal-limited fixed point*: a K at which no
  candidate in 𝒢 gives an ε-improvement. That is the honest convergence guarantee, and it is
  relative to 𝒢, not to the loss landscape. `no_backprop_theorems.md:204-217` (§4) names the
  object: "a finite-difference, proposal-limited descent."
- **Efficiency/variance implication**: to recover the information content of one d-dimensional
  gradient, a sign-only probe scheme needs O(d) settled forward evaluations (one per independent
  direction; d = number of plastic couplings, ~10⁴–10⁵ in production). EP (§2) extracts the entire
  d-dimensional gradient from **two** settled evaluations. The gap is a factor of ~d in
  settles-per-gradient. This is the standard zeroth-order-vs-implicit-differentiation separation
  (SPSA-style methods trade this as dimension-dependent estimator variance; the accept/reject
  variant discards even the magnitude information SPSA keeps).

### 1.3 What it is NOT

- **Not equilibrium propagation**: EP's defining structure — a *nudged second settling* whose
  perturbation-response encodes the gradient — is absent. There is no nudged phase anywhere in the
  program (referee verdict, `LEARNING_THERMODYNAMICS_2026-07-02.md:94-98`).
- **Not gradient-matching in any sense**: no unbiasedness result (expected update ∝ ∇ℓ), no
  per-coordinate magnitude correspondence, no convergence-rate equivalence. Nothing in the Dec-18
  arc claims or measures alignment between accepted updates and ∇_K ℓ.

### 1.4 What it honestly retains

Theorems 1–3 of `no_backprop_theorems.md:93-138` DO hold for it: monotone one-step improvement on
the measured objective, unconditional stability under clamping, finite acceptances per fixed
sample. These are real guarantees EP does not give without extra care (EP can ascend under finite-β
bias or branch-hopping — observed in the toy, §3.4). The correct summary is not "the Dec-18 rule
is worthless" but: **it is a safe, slow, proposal-limited optimizer; EP is the theorem-backed
gradient estimator the program reached for and did not build.** Downgrade RECORDED.

---

## 2. The theorem: equilibrium propagation on the Kuramoto energy

### 2.1 Setting — the program's own certified energy

The substrate energy is kernel-certified at `foundation/Foundation/Rung0_Substrate/Kuramoto.lean:36-37`:

    H(φ) = − Σ_{i,j} K_ij · cos(φ_i − φ_j)

with gradient `(∇H)_k = Σ_j (K_kj + K_jk) sin(φ_k − φ_j)` (`Kuramoto.lean:69-71`,
`kuramoto_hasGradientAt` at `:79`), and the ascent law UNCONDITIONAL: every ω-limit point of the
gradient flow `φ̇ = −∇H` is a phase-locked mode, `kuramoto_converges_to_PLMs`
(`KuramotoFlowGlobal.lean:338-340`, axiom basis = the blessed three).

Since cos is even, H depends only on the symmetric part of K. Define the unordered-pair weights
`W_ij := K_ij + K_ji` and write, for the rest of this document,

    H(θ; W) = − Σ_{i<j} W_ij cos(θ_i − θ_j),   W symmetric.

**EP's structural requirement — symmetric interactions settling to equilibria — is exactly what
the foundation certified**: the flow is a gradient flow of an energy (symmetry is automatic in the
energy parametrization), and it converges to critical points. [PROVEN, kernel]. What the kernel
does NOT provide: that the reached critical point is an *isolated nondegenerate minimum* — the
ω-limit set may contain degenerate critical points, and the global phase mode (§2.3) guarantees
degeneracy in the unclamped system. That gap is exactly hypothesis (E1) below. [FRONTIER in Lean;
checked numerically in the toy.]

Partition the oscillators into clamped **input** units I (phases held at the input encoding),
free **hidden** units, and free **output** units O. Let θ_F denote the free coordinates. Fix a
target pattern t and the cost

    C(θ) = Σ_{o∈O} (1 − cos(θ_o − t_o)),      ∂C/∂θ_o = sin(θ_o − t_o).

### 2.2 Statement and proof

**Hypotheses.**
- **(E1) Nondegenerate free equilibrium.** θ* is a critical point of θ_F ↦ H(θ; W) (inputs
  clamped) with invertible Hessian ∇²_FF H(θ*; W), and it is a local minimum.
- **(E2) Smoothness.** H and C are C² in all arguments. (Here both are analytic — sums of
  cosines — so this is automatic.)
- **(E3) Branch continuation.** For |β| small, θ^β denotes the critical point of
  θ_F ↦ H + β·C obtained by continuation from θ* (the implicit-function branch), and the nudged
  settling procedure converges to *this* branch (guaranteed for β small enough when settling is
  initialized at θ*, by (E1)).
- **(E4) No direct K-dependence of the cost.** C depends on θ only (true for the cost above).

**Theorem (EP on the Kuramoto energy).** Under (E1)–(E4), the settled cost
`C*(W) := C(θ*(W))` is differentiable in W near W₀, and for every trainable pair (i,j):

    dC*/dW_ij = lim_{β→0} (1/β) · [ ∂H/∂W_ij(θ^β) − ∂H/∂W_ij(θ*) ]
              = lim_{β→0} (1/β) · [ cos(θ_i − θ_j)|_{θ*} − cos(θ_i − θ_j)|_{θ^β} ] ,

i.e. the EP estimate ΔEP_ij := [∂H/∂W_ij(θ^β) − ∂H/∂W_ij(θ*)]/β converges to the true gradient of
the settled cost, with one-sided error O(β) and symmetric-nudge (±β) error O(β²).

**Proof** (Scellier–Bengio's argument, self-contained at this level; original: Scellier & Bengio
2017, arXiv:1602.05179 [IMPORTED, citation verified via arXiv this session]).

By (E1)+(E2) and the implicit function theorem, there is a C¹ (here C^ω) family
(W, β) ↦ θ^β(W) of critical points of H + βC with θ⁰(W₀) = θ*, defined for (W, β) in a
neighborhood of (W₀, 0), and the Hessian of H + βC at θ^β stays invertible by continuity. Define
the **equilibrated total energy**

    G(W, β) := H(θ^β(W); W) + β·C(θ^β(W)).

Because θ^β is a critical point of θ_F ↦ H + βC and only free coordinates move, the envelope
theorem gives (the ∂θ^β/∂· terms are annihilated by stationarity):

    ∂G/∂β   = C(θ^β(W)),                        (i)
    ∂G/∂W_ij = ∂H/∂W_ij(θ^β(W); W)              (ii)   [using (E4)]
             = −cos(θ_i^β − θ_j^β).

G is C² in (W, β) (composition of smooth functions with the smooth implicit branch), so mixed
partials commute (Clairaut):

    dC*/dW_ij = ∂/∂W_ij [ C(θ⁰(W)) ]            by definition of C*
              = ∂/∂W_ij [ ∂G/∂β |_{β=0} ]       by (i)
              = ∂/∂β [ ∂G/∂W_ij ] |_{β=0}       by Clairaut
              = ∂/∂β [ −cos(θ_i^β − θ_j^β) ] |_{β=0}   by (ii)
              = lim_{β→0} (1/β) [ ∂H/∂W_ij(θ^β) − ∂H/∂W_ij(θ*) ].

The one-sided finite-β estimate is the forward difference of a smooth function of β, hence O(β)
biased; the symmetric difference (±β) cancels the second-order term, hence O(β²) (bias-reduction
variant: Laborieux et al. 2021, arXiv:2006.03824 [IMPORTED, verified]). ∎

**Status: PROVEN at paper level.** Nothing here is kernel-certified; the Lean tree contributes
the energy, its gradient, and convergence-to-critical-points. A Lean EP node would need the IFT
branch and the envelope argument — well-posed, none of it exotic; the named blocker is (E1) as a
*proved* property of reached equilibria rather than a hypothesis. [FRONTIER]

### 2.3 Where Kuramoto threatens the hypotheses — and the handling

**(a) The global phase mode — (E1) fails without gauge handling.** H(θ + c·1) = H(θ) for every
c ∈ ℝ, so at *every* critical point of the unclamped system the Hessian annihilates the uniform
vector 1: there are no nondegenerate critical points at all. This is not a technicality — the
certified `kuramoto_converges_to_PLMs` deliberately concludes only `∇H = 0` on ω-limit sets, and
those sets can be whole gauge orbits. Two standard remedies:

1. **Clamp inputs** (what EP wants anyway): if every connected component of the free-unit
   interaction graph attaches to at least one clamped unit, the translation mode is excluded from
   the free subspace and (E1) becomes generic. The toy verifies this directly: unclamped Hessian
   min-|eigenvalue| = 1.4×10⁻¹⁵ with eigenvector aligned 1.000000 with 1/√N; clamped free
   Hessians min-eigenvalues 0.42–0.67, strictly positive (§3.2).
2. **Gauge-fix** θ_N = 0 (or work in phase differences) when nothing is clamped.

**(b) Multistability.** H is 2π-periodic in every phase difference and generically has many local
minima. The theorem is *local*: it computes the gradient of the cost of the *current branch*
θ*_branch(W). As W trains, the settled branch can hop basins; C*(W) is then only piecewise smooth,
and any gradient method (EP or exact) sees discontinuities. Observed in the toy at aggressive
learning rates — the *exact-gradient* arm bounces too, confirming it is a landscape property, not
an EP defect (§3.4).

**(c) Saddles.** Gradient-descent settling avoids strict saddles from generic initializations
(measure zero exceptions); (E1) asks for a minimum and the toy checks it per pattern.

**(d) Noise.** The theorem is deterministic. The engine's settling is Langevin (D > 0,
`kuramoto.rs:5`). Either probe at D≈0 (the deterministic-probe discipline the program already
prescribes for the accept rule, `no_backprop_theorems.md:264-266`) or use the finite-temperature
form (§2.5, the score identity). [FRONTIER for the engine]

**(e) Natural frequencies ω ≠ 0.** The engine's drift begins with ω_i (`kuramoto.rs:89`).
Heterogeneous ω breaks the gradient-flow structure outright (no energy descends; the certified
foundation flow has no ω term — `kuramotoField = −kuramotoGrad`, `KuramotoFlow.lean:35`). EP
requires ω = 0 or a common rotating frame. [FRONTIER for the engine — this is a real physics
delta, not bookkeeping.]

### 2.4 The structural observation: EP on Kuramoto is contrastive Hebbian in the alignment

Since ∂H/∂W_ij = −cos(θ_i − θ_j), the EP gradient-descent update `ΔW_ij = −η·ΔEP_ij` reads

    ΔW_ij ∝ cos(θ_i − θ_j)|_nudged − cos(θ_i − θ_j)|_free .

**Strengthen the couplings whose alignment improves when the outputs are nudged toward the
target; weaken those whose alignment degrades.** Hebbian in the nudged phase, anti-Hebbian in the
free phase — the classical contrastive-Hebbian structure, here in the phase-alignment variable
cos Δθ that the program's whole instrument stack already measures. [PROVEN, immediate from §2.2]

### 2.5 The CLR correspondence — precisely what the CLR is missing to BE EP

The shipped bulk CLR (kernel-certified as a gradient flow at
`foundation/Foundation/Rung0_Substrate/CLR.lean:29-37`):

    K̇ = η [ c·R₀(K) − 2K/r ],   c = cos Δφ  (the bond's alignment),

Rust realization: `dk = η·elig·ΔI_H − 2ηλ·K` (`lattice_engine/src/clr.rs:4,471`) with
`elig` = EMA of cos(θ_j − θ_i) (`clr.rs:61,83-84`).

**Where R₀ fits.** For a von Mises variable θ ~ vM(μ, K): E[cos(θ − ν)] = R₀(K)·cos(μ − ν)
(expand cos((θ−μ)+(μ−ν)); E[cos(θ−μ)] = I₁(K)/I₀(K) = R₀(K), E[sin(θ−μ)] = 0 by symmetry). So
under the bond's von Mises marginal — the same single-bond reduction the certified potential
already uses (`LEARNING_THERMODYNAMICS_2026-07-02.md:27-30`: V is "alignment-weighted single-bond
free energy") — the CLR's Hebbian term is exactly

    c·R₀(K) = ⟨cos Δφ⟩_free = ⟨ −∂H/∂K_ij ⟩_free ,

the **free-phase thermal expectation of the EP integrand**. The R₀(K) gain is the fingerprint of
finite temperature: zero-temperature EP evaluates cos at settled samples; the thermal version
takes Gibbs expectations, and R₀ is the resulting gain on the mean-alignment. (The kernel already
certifies the enabling identity `d/dK log I₀ = R₀`, `CLR.lean:33-44`.)

**The three deltas between the CLR and EP:**

1. **The nudged phase is absent** — and with it, ALL task information. In EP the gradient lives
   entirely in the *contrast*; a free-phase-only rule carries zero bits about the target. This is
   not a new criticism — it is the *explanation* of the Dec-18 empirical decoupling: exp17
   measured corr(ΔI_H, ΔL_CE) = 0.095, p = 0.46 (`LM-01_clr_predictive_energy.md:22`). A
   free-only Hebbian rule ascends coherence, and coherence is orthogonal to the task **because
   the contrastive term that would inject the task was never there.** The decoupling is
   RETRODICTED by the theorem (the null predates this analysis — same discipline as the T5 doc's
   WS2-B framing). Note the constrained-functional doc (§3.iv) derives the SAME null from
   multiplier inactivity; the two accounts are non-exclusive readings of one measurement, and
   neither owns it until a discriminating test separates them.
2. **The sign convention is the coherence-ascent sign, not the cost-descent sign.** EP's free
   term enters *negative* (anti-Hebbian); the CLR's free term enters *positive*. The CLR is not
   "half of EP with the other half missing" — it is the missing-nudge limit with the sign that
   optimizes the energy's own alignment (coherence) instead of any external cost.
3. **The R₀(K) gain marks it as the annealed object.** A finite-temperature EP would contrast two
   Gibbs expectations, ⟨cos Δφ⟩_nudged − ⟨cos Δφ⟩_free — R₀-type gains appear in both and cancel
   at leading order, leaving a susceptibility. The CLR kept the thermal gain and dropped the
   contrast.

**The sharpest form of the correspondence.** LT-21's score-identity gradient
(`papers/current/lattice_theory/canon/v4_2026-02-14/21_coherent_learning_rule.md:341-445`,
Theorem 3.3) is, in the canon's full form,
`∇J = (1/D)·Cov[I_H, a_i a_j C_ij]/H_max − 2λK + O(ηT)`; displayed below is its a ≡ 1,
unnormalized, decay-stripped specialization (the covariance kernel — the part the EP
correspondence rides; the a_i a_j weight and H_max normalization carry over verbatim):

    ∇_{K_ij} E_μ_K[I_H] ⊃ β·Cov_β[ I_H, cos Δφ_ij ]   (score/covariance term).

Run the same score-identity computation with the *task cost* C in place of I_H (C has no direct
K-dependence, so the direct term vanishes and the identity is exact; β_T = inverse temperature):

    ∇_{K_ij} E_μ_K[C] = −β_T·Cov_μ_K[ C, ∂H/∂K_ij ] = +β_T·Cov_μ_K[ C, cos Δφ_ij ] .

That covariance IS finite-temperature equilibrium propagation: contrasting
E[∂H/∂K_ij] between the nudged Gibbs measure ∝ e^{−β_T(H+βC)} and the free one, divided by β,
gives −β_T·Cov[∂H/∂K_ij, C] = +β_T·Cov[cos Δφ_ij, C] in the β→0 limit — the same expression, and
its zero-noise limit is the §2.2 deterministic formula. So the program's two halves each hold
half of EP:

- **LT-21 has the gradient structure with the wrong objective** (I_H instead of C — provably
  orthogonal to the task, exp17);
- **Dec-18 has the right objective (predictive energy) with no gradient structure** (greedy
  accept/reject, §1).

**EP is the completion of both**: LT-21's covariance form evaluated on the task cost, or
equivalently the Dec-18 two-state compare upgraded from "probe one proposal, keep the sign" to
"nudge the outputs, read the full gradient off every bond's alignment shift." [PROVEN at paper
level, given LT-21's own hypotheses CLR-A1..A4 for the finite-T form.]

### 2.6 The honest efficiency question

EP costs **two settlings per update** (free + nudged) versus one forward pass for the Dec-18 rule
— but the Dec-18 rule needs O(d) probes to assemble what EP gets in those two settles (§1.2), so
per-gradient EP wins by ~d/2. Amortizations exist and are verified imports:

- **Symmetric nudging** (±β, two nudged settles, O(β²) bias): Laborieux et al. 2021,
  arXiv:2006.03824. Used in the toy's training arm.
- **Continual EP** (weights update *during* the nudged relaxation; local in time; equivalent to
  BPTT gradients in the small-lr, small-β limit): Ernoult et al. 2020, arXiv:2005.04168.
- The free phase is what the engine already computes in normal operation — the *marginal* cost of
  EP over running the substrate at all is one extra (short, warm-started) nudged settle.
- EP's second phase transports genuine error-derivative information (equivalence with recurrent
  backprop: Scellier & Bengio 2017, arXiv:1711.08416).

---

## 3. The toy demonstration — the nudged settling phase in miniature

**Artifact**: `foundation/experiments/ep_kuramoto/ep_toy.py`; results:
`foundation/experiments/ep_kuramoto/ep_toy_results.json`. numpy only, no engine. Reproduce:
`python3 ep_toy.py` (397 s measured, deterministic, seed 0; all four pre-set verdicts PASS).

**Scope label — read this first**: this is a **toy-scale EMPIRICAL anchor for §2's theorem**:
N = 20 oscillators (6 clamped inputs / 10 hidden / 4 outputs), all-to-all symmetric random
couplings (175 trainable weights), 6 patterns of random input phases → random target output
phases. It demonstrates that the nudged-phase mechanism exists and matches gradients **on our
native energy at this scale**. It does NOT show engine-scale behavior, language learning, or
anything about L0/L1 — those remain FRONTIER.

Ground truth is computed two independent ways and cross-checked per pattern (max relative
disagreement 1.2×10⁻⁶): central finite differences of the settled cost (re-settle per perturbed
weight, warm-started for branch continuation, δ = 10⁻⁵) and implicit differentiation
(adjoint solve through the settled Hessian).

### 3.1 Gradient matching as β→0 (theorem check) — PASS

Mean over 6 patterns, EP estimate vs finite-difference truth across all 175 weights:

| β | cos-sim (1-sided) | rel-err (1-sided) | cos-sim (symmetric) | rel-err (symmetric) |
|---|---|---|---|---|
| 0.001 | 0.999999946 | 4.217e-04 | 1.000000000 | 8.616e-07 |
| 0.003 | 0.999999517 | 1.265e-03 | 1.000000000 | 2.026e-06 |
| 0.010 | 0.999994644 | 4.217e-03 | 1.000000000 | 2.003e-05 |
| 0.030 | 0.999951944 | 1.266e-02 | 0.999999984 | 1.800e-04 |
| 0.100 | 0.999471414 | 4.233e-02 | 0.999998021 | 2.000e-03 |
| 0.300 | 0.995353358 | 1.282e-01 | 0.999836667 | 1.807e-02 |
| 0.500 | 0.987294368 | 2.160e-01 | 0.998670974 | 5.087e-02 |

The error scalings are exactly the theorem's: one-sided rel-err ≈ 0.42·β (linear across the whole
sweep: 4.217e-4/10⁻³ = 4.233e-2/10⁻¹ = 0.42), symmetric rel-err ≈ 0.2·β² for β ≥ 0.01
(2.003e-5/10⁻⁴ = 1.800e-4/9×10⁻⁴ = 0.20), with a small numerical floor ~10⁻⁶ visible in the
symmetric estimate at β = 10⁻³ (8.6e-7 measured vs 2e-7 pure-quadratic; settle tolerance 10⁻¹²).
Errors are monotone in β throughout.

### 3.2 Hypothesis (E1) and the gauge mode — PASS

- Inputs clamped: free-space Hessian minimum eigenvalues at the 6 settled free states:
  0.504, 0.416, 0.667, 0.434, 0.503, 0.513 — strictly positive; nondegenerate minima; (E1) holds.
- Nothing clamped (control): Hessian eigenvalue nearest zero = −1.4×10⁻¹⁵, eigenvector alignment
  with 1/√N = 1.000000. The global-phase zero mode is real and exact; clamping removes it. §2.3(a)
  is not hypothetical.

### 3.3 Training with the EP rule — PASS

Symmetric nudge β = 0.1, lr = 0.05, 800 epochs, batch = all 6 patterns, warm-started settles.

| arm | initial cost | final cost | change |
|---|---|---|---|
| EP rule | 4.6017 | 0.3342 | **−92.7%** |
| random-sign control (same magnitudes) | 4.6017 | 4.7214 | +2.6% (flat/worse) |
| exact gradient (implicit diff) | 4.6017 | 0.0279 | −99.4% |

Zero settle non-convergences in any arm (800 epochs × 6 patterns × 3 settles). The EP learning
curve tracks the exact-gradient curve through the bulk of the descent. The random-sign control —
identical per-weight update magnitudes, signs randomized — does nothing (slightly worse than
start): the signal is in the contrastive signs, exactly as §2.4 says. Full curves in
`ep_toy_results.json`.

### 3.4 Honest negatives observed at toy scale

1. **Finite-β bias floor.** The EP arm plateaus (~0.33) above the exact-gradient arm (~0.03):
   descent stalls when the true gradient magnitude reaches the O(β²) bias of the β = 0.1
   symmetric nudge. Known effect (Laborieux et al.); the fix is β-annealing or smaller β at the
   cost of noise-sensitivity. Not hidden: it is the practical price of finite nudging.
2. **Basin hopping at aggressive lr.** At lr = 0.15 BOTH the EP arm and the exact-gradient arm
   bounce non-monotonically (verified in scratch runs this session): C*(W) is only piecewise
   smooth (§2.3(b)), and this is a landscape property, not an EP defect. lr = 0.05 descends
   smoothly for both.
3. At β ≥ 0.3 one-sided estimates degrade visibly (rel-err 13–22%) — "small nudge" is a real
   constraint, not a formality.

---

## 4. From toy to engine — what the nudged phase needs (bounded recon)

How settling works in the engine today (`lattice_engine/src/kuramoto.rs:62-121`,
`KuramotoSolver::step`): Euler–Maruyama on
`dθ_i/dt = ω_i + Σ_j K_ij sin(θ_j − θ_i) + drive + √(2D)·ξ`, with `substeps = 4` per solver call
(`kuramoto.rs:38`) — the substrate is a *running* dynamical system, never settled to equilibrium.
The gaps, concretely:

1. **A settle mode.** Run substeps to a convergence criterion (‖drift‖_∞ < tol) with noise off,
   instead of a fixed 4-substep budget. The deterministic-probe discipline for this already exists
   in the program's own checklist (`no_backprop_theorems.md:264-266`: "Probes run with noise=0 and
   fixed settle steps"). Warm-starting makes nudged settles short (toy: free settles ~10³ iters
   from cold, nudged settles converge from the free state far faster).
2. **The nudge port already exists.** The EP nudge for cost C = Σ(1−cos(θ_o − t_o)) is the force
   −β·∂C/∂θ_o = β·sin(t_o − θ_o) — **identical in form to the canonical drive**
   `d_int = β·sin(θ_PLM − θ)` (`papers/drive_system_derivation/DRIVE_SYSTEM.md:48`) with the
   attractor pointed at the *target* instead of the PLM, and to the solver's existing `drive`
   argument (`kuramoto.rs:74,98-101`). The nudged phase is the canonical drive machinery pointed
   at the answer. No new force channel is needed.
3. **ω = 0 or a common rotating frame** during probe settles. `kuramoto.rs:89` seeds drift with
   `phase.omega[i]`; heterogeneous ω destroys the gradient-flow structure (§2.3(e)). Zeroing ω
   during the two probe settles (state save/restore around them) is the minimal surgery.
4. **K symmetry enforced or verified.** The engine stores each undirected edge twice with
   independent K values (`graph.rs:22,47`; per-directed-edge `coupling.k_total(e)`). The canon-CLR
   update is symmetric by construction (cos is even), but other K-writers (K-patch reinjection,
   A9 controllers, B_succ-adjacent paths) are unverified. Asymmetric K exits the energy-based
   setting; the vector-field generalization of EP exists but only approximates the gradient with
   bias proportional to the asymmetry (Scellier et al. 2018, arXiv:1808.04873 [IMPORTED,
   verified]). Verify symmetry first; it may already hold on the CLR-governed edges.
5. **The measurement instrument already exists.** The EP update needs cos(Δθ) per edge at two
   equilibria — the eligibility trace *already computes* EMA cos(Δθ) per edge (`clr.rs:83-84`).
   Implementation shape: snapshot per-edge cos at free equilibrium, re-read at nudged equilibrium,
   subtract, scale by η/β. The contrastive CLR is a ~small diff on the existing trace machinery,
   not a new subsystem.
6. **Phase-coded targets.** The toy clamps target *phases*. In the engine the target is a token;
   either encode it through the existing token→phase drive path (golden-ratio encoding,
   `kuramoto.rs:66-67`) to get t_o, or define C in logit space and chain through the readout
   Jacobian (one dense Jacobian-vector product through the Mouth/projector — cheap relative to a
   settle). The right choice is an experiment, not a derivation.
7. **Noise: anneal or go thermal.** Either D→0 probe settles (item 1), or keep D > 0 and estimate
   the finite-temperature covariance form (§2.5: gradient = +β_T·Cov[C, cos Δφ_ij], update its
   negative — estimable from the same trajectory statistics the CLR already collects). The
   covariance route needs no second settle at all — but its estimator variance vs the two-settle
   route is an open empirical question. [FRONTIER]
8. **Budget honesty.** Two settlings per update where production currently spends a fixed
   4–50-substep budget per token means EP-as-stated changes the compute shape of training. C-EP
   (update during the nudged relaxation) and infrequent EP updates (every k tokens, amortized over
   the always-running free phase) are the known mitigations (§2.6). Whether the substrate's
   equilibria are even the right operating points — production runs it *off* equilibrium by
   design — is the deepest open question and belongs to the same frontier as the §2.3(d,e)
   violations. [FRONTIER — named, not hand-waved]

**Falsification path for the whole arc**: implement items 1–3 + 5 on a small Rust lattice, rerun
the toy protocol (β-sweep vs finite-difference truth on the engine's own settled states). If
cos-sim does not approach 1 as β→0 there, the engine's settling violates one of (E1)–(E4) in a
way the recon missed — that would itself be a publishable negative for the "engine as energy-based
model" reading.

---

## 5. Status ledger

| Claim | Label |
|---|---|
| Dec-18 rule = greedy zeroth-order proposal descent, not EP, not gradient-matching | RECORDED (definitional + referee: `no_backprop_theorems.md` Thm 4, `LEARNING_THERMODYNAMICS_2026-07-02.md:94-98`) |
| EP theorem on Kuramoto energy (hypotheses E1–E4, gauge mode handled) | PROVEN (paper level; Lean node FRONTIER) |
| EP update = contrastive Hebbian in cos Δθ | PROVEN (immediate corollary) |
| CLR bulk = free-phase Gibbs half of contrastive rule; R₀ = thermal gain; LT-21 score identity = finite-T EP with I_H in place of C | PROVEN (paper level, under LT-21's CLR-A1..A4 for the finite-T form) |
| exp17 decoupling (I_H ⊥ L_CE) explained by missing contrastive term | EMPIRICAL (exp17) + theoretical account (this doc §2.5) |
| Gradient matching, error scalings, (E1) checks, EP training descends vs random-sign | EMPIRICAL (toy scale ONLY: N=20, 6 patterns) |
| Finite-β bias floor; basin-hopping at high lr | EMPIRICAL (toy scale) — honest negatives |
| Engine-scale EP; language learning by EP; equilibria as engine operating points | FRONTIER (not claimed) |
| Kuramoto EP in hardware/literature precedent | IMPORTED (EP on coupled phase oscillators listed in Scellier 2024, arXiv:2406.00879, verified) |

*Discipline note: all file:line citations were read this session; all numbers in §3 are from
`ep_toy_results.json` produced by the committed script; scratch-run numbers (lr=0.15 bounce,
β=0.03 bounce) are labeled as scratch and reproducible from the script's functions.*
