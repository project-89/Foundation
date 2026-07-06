# Learning Without Backprop: The Equilibrium-Propagation Stack

*Living Mind paper, part 4. How the substrate learns — a physics-based gradient, run twice, read
off the bonds. This part carries the derivation from a kernel-certified theorem, through a
certified error budget and five physical guards, into working Rust that ships the missing half of
a rule the engine was already running. It is written to be read whole: by a researcher who will
re-derive it, and by a funder who needs to know exactly what is proven, what is measured, and what
is still a frontier. Every claim carries a tier; every number carries a file:line or a commit.*

---

## 0. Tier vocabulary (mandatory on every claim)

| tier | meaning |
|---|---|
| **PROVEN-KERNEL** | Lean-certified, resting on the blessed-three axioms. |
| **PROVEN-PAPER** | rigorous derivation, hypotheses named, pinned citations. |
| **MEASURED** | a frozen-token numerical verdict; the commit or results file is cited. |
| **DERIVED** | an algebraic/textbook consequence of proven pieces, citation given. |
| **CARRIED** | standard physics imported and named, not re-derived here. |
| **HYPOTHESIS** | stated, not yet established. |
| **REFUTED** | a pre-registered negative; the frozen FAIL is cited. |
| **IN-FLIGHT** | a gated experiment; the prereg/gate commit is cited. |

Shared notation (used exactly): phases `θ_i` on the circle; learned symmetric coupling `K_ij`;
program temperature `D` (noise), with `β = K/D` the inverse temperature (LT-18); the
Kuramoto/XY energy `H = −Σ_{i<j} K_ij cos(θ_i − θ_j)`; order parameter `r`; capital
`Ĉ = I_φ·ρ`; the von Mises mean resultant `R₀(K) = I₁(K)/I₀(K)`; `K_BKT = 2/π ≈ 0.6366`
(program units); `τ* = R₀(K_BKT) = 0.30320246`; the EP nudge strength `β_n` (symmetric ±);
Fiedler value `λ₂`; **QLRO** the critical quasi-long-range-ordered phase.

**The one-sentence claim this part establishes.** *Run the physics twice — free, then
output-nudged — difference a local quantity at each bond, and that difference equals the gradient
of the predictive loss with respect to the coupling; follow it and the slow K-flow descends a free
energy.* The spatial half of that sentence is now PROVEN-KERNEL, MEASURED at toy scale, and shipped
in the engine (commit `902f837c`). The temporal half is a named, honestly-bounded frontier. There
is no backprop-replacement claim here — there is a theorem, its certificate, its guards, its port,
and its boundary.

---

## 1. The theorem — equilibrium propagation on the substrate's own energy

### 1.1 The setting is not borrowed — it is the certified substrate

Equilibrium propagation (EP) requires exactly one structural thing: a system with **symmetric
interactions** that **settles to equilibria of an energy**. The foundation certified precisely
this object first, for its own reasons. The substrate energy is kernel-certified at
`Foundation/Rung0_Substrate/Kuramoto.lean:36-37`,

    H(θ) = − Σ_{i,j} K_ij · cos(θ_i − θ_j),

with gradient `(∇H)_k = Σ_j (K_kj + K_jk) sin(θ_k − θ_j)` (`Kuramoto.lean:69-71`), and the ascent
law is UNCONDITIONAL: every ω-limit point of the gradient flow `θ̇ = −∇H` is a phase-locked mode
(`kuramoto_converges_to_PLMs`, `KuramotoFlowGlobal.lean:338-340`). Because `cos` is even, `H`
depends only on the symmetric part of `K` — symmetry is automatic in the energy parametrization.
**[PROVEN-KERNEL]** EP's precondition is not an assumption we bolt on; it is a theorem the
substrate already satisfies by construction.

Partition the oscillators into clamped **input** units `I` (held at the input encoding), free
hidden units, and free **output** units `O`. Fix a target pattern `t` and the cost

    C(θ) = Σ_{o∈O} (1 − cos(θ_o − t_o)),    ∂C/∂θ_o = sin(θ_o − t_o).

### 1.2 The finite-temperature theorem, kernel-certified

The load-bearing statement is not the zero-temperature envelope form — it is the
finite-temperature one, because the substrate settles into a **Gibbs ensemble** (A9″ noise,
`β = K/D` per LT-18), not a cold minimum. At temperature `T` the settled state is
`ρ_β(i) ∝ exp(β·u_i)` with `u = −H/K` the per-state coherence; nudging the output toward the
target is **tilting the free energy by the loss**, `u ↦ u − λ·L`. The capstone theorem, certified
with no `sorry` at finite ensemble in `Foundation/Rung0_Substrate/FiniteTempEP.lean:206-211`,
reads verbatim:

```lean
theorem finiteTempEP (β : ℝ) (u : ℝ → ι → ℝ) (u' L : ι → ℝ) (K₀ : ℝ)
    (hu : ∀ i, HasDerivAt (fun K => u K i) (u' i) K₀) :
    HasDerivAt (fun K => gibbsMeanOf β (u K) L)
      (-(deriv (fun lam => gibbsMeanOf β (fun i => u K₀ i - lam * L i) u') 0)) K₀
```

In words — the header's own gloss (`FiniteTempEP.lean:16-22`):

    ∂_K ⟨L⟩_free  =  β·Cov_free(L, ∂_K u)  =  −(d/dλ)|₀ ⟨∂_K u⟩_{u−λL}.

**The K-gradient of the expected loss under the FREE ensemble equals the negated nudge-response of
the thermal average of `∂_K u`.** The second equilibrium *is* the gradient computation — no
backpropagation, no adjoint pass. The proof rests on three certified lemmas
(`FiniteTempEP.lean:38-45`): the tilt-derivative `gibbsTilt_hasDerivAt`
(`(d/dλ)|₀⟨A⟩_{u−λL} = −β·Cov_free(A,L)` — "the EP engine"), the score identity with task cost
`gibbsLossGrad_hasDerivAt` (`∂_K⟨L⟩ = β·Cov_free(L, ∂_K u)` — LT-21's identity with `L` in place of
`I_H`), and covariance symmetry `gibbsCov_symm` (the hinge). The sign convention is
compiler-verified (`FiniteTempEP.lean:34-36`): the loss-penalizing tilt forces the one explicit
negation in the capstone. **[PROVEN-KERNEL — closes GAP 2 of the EP ledger,
`EP_GAP_LEDGER_2026-07-03.md:47`; 3 nodes, blessed-three axioms.]**

The statement is **exact at finite ensemble** — there is no small-λ approximation anywhere; it is a
genuine derivative identity, so the two-phase estimator's `λ → 0` limit is exact by definition of
the derivative (`FiniteTempEP.lean:55-57`, `195-201`). Zero-temperature EP (the Scellier–Bengio
envelope form at a settled minimum) is the `β → ∞` limit — **[CARRIED]**, not proven in the kernel;
the continuum/Langevin version on `T^N` is **[CARRIED]** physics.

### 1.3 What the gradient looks like on a bond — contrastive Hebbian in `cos Δθ`

Since `∂H/∂K_ij = −cos(θ_i − θ_j)`, the zero-temperature specialization of the theorem
(`EP_KURAMOTO_2026-07-02.md` §2.2, §2.4) makes the update read

    ΔK_ij ∝ cos(θ_i − θ_j)|_nudged − cos(θ_i − θ_j)|_free.

*Strengthen the couplings whose alignment improves when the outputs are pulled toward the target;
weaken those whose alignment degrades.* Hebbian in the nudged phase, anti-Hebbian in the free
phase — the classical contrastive-Hebbian structure, expressed in the very alignment variable
`cos Δθ` the substrate's instrument stack already measures. **[PROVEN-PAPER — immediate corollary.]**
T5's amplitude closure sharpens it further: the update simplifies from `Δ[a_i a_j cos Δθ]` to
plain `Δ[cos Δθ]` (`EP_GAP_LEDGER_2026-07-03.md:60-62`). **[CARRIED]**

### 1.4 Why the symmetric ±β nudge is MANDATORY, not a nicety

EP is used at finite nudge `β_n`, and always with **both signs**: measure `cos Δθ` at `+β_n` and at
`−β_n`, and form the symmetric contrast `(cos_+ − cos_−)/2β_n`. This is not a variance-reduction
flourish. It is the difference between an estimator and noise on any rig that does not settle to
machine precision.

The finite-nudge bias is `O(β_n)` one-sided but `O(β_n²)` symmetric — the symmetric difference
cancels the second-order term (Laborieux et al. 2021, arXiv:2006.03824, **[CARRIED]**). The deeper
reason is the *free-phase truncation* cancellation, derived at paper level in
`EP_BOUNDS_2026-07-03.md` §1.3: propagating the truncation error through the ±β protocol, the two
nudged settle-maps differ only at `O(β_n)`, so

    EP_N^sym − EP_∞^sym = J[(M_+^N − M_-^N) e_F + β_n(M_+^N + M_-^N) s]/2β_n,

and **the free-phase error `e_F` enters through `(M_+^N − M_-^N) = O(β_n·N·ρ^{N−1})` — it cancels
at first order.** The one-sided estimator has no such cancellation; its free-phase error enters
divided by `β_n`: `C_1s ~ ‖e₀‖/β_n`. On an unconverged free phase the one-sided estimate is
dominated by a term that has nothing to do with the gradient. **[DERIVED-LOCAL]**

This is not a paper subtlety — it is a **measured trap**. On the toy at a 3-step settle, warm
start (`EP_BOUNDS_2026-07-03.md` §1.5), the one-sided estimate collapses to

    cos(EP₃^1s, ∇C*) = 0.006,   rel-err 3.07,

while the symmetric estimate at the same depth holds `cos = 0.79`. The one-sided estimator was
**DESTROYED** by the free-phase error the symmetric one cancels. **[MEASURED, toy — the mandate.]**
Every downstream rig, and the engine port, treats symmetric ±β nudging as a hard build constraint
(`EP_GAP_LEDGER_2026-07-03.md:238-240`).

### 1.5 The retrodiction: EP explains a two-year-old null

The theorem does more than found a rule — it retrodicts a measurement the program made long before
this analysis. The shipped bulk CLR (kernel-certified as a gradient flow, `CLR.lean:29-37`) is

    K̇ = η[c·R₀(K) − 2K/r],   c = cos Δφ,

the free-phase Gibbs half of the contrastive rule: `c·R₀(K) = ⟨cos Δφ⟩_free`, with `R₀(K)` the
thermal gain (the fingerprint of finite temperature) and the coherence-ascent sign, and **no
target information at all** (`EP_KURAMOTO_2026-07-02.md` §2.5). A free-phase-only Hebbian rule
carries zero bits about the task, because in EP the task lives entirely in the *contrast*. That is
exactly why exp17 measured `corr(ΔI_H, ΔL_CE) = 0.095, p = 0.46`
(`LM-01_clr_predictive_energy.md:22`): the coherence the CLR ascends is orthogonal to the loss
**because the contrastive term that would inject the task was never there.** The decoupling was a
mystery in 2025; the theorem retrodicts it. **[MEASURED (exp17) + PROVEN-PAPER account.]**

So the program held two halves of one rule: LT-21's score identity had the gradient *structure*
with the wrong objective (`I_H` not `C`, provably orthogonal); the Dec-18 propose/test/accept rule
had the right objective (predictive energy) with no gradient *structure* (greedy, one bit per
probe). **EP is the completion of both.** **[PROVEN-PAPER, `EP_KURAMOTO_2026-07-02.md` §2.5.]**

---

## 2. The certified error budget — settling depth is an accuracy knob with a certificate

A theorem that holds only at infinite settling is a theorem about a machine no one runs. The
program's second contribution is a **certified error budget**: how far the finite-depth estimate
sits from the true gradient, as a function of the settle depth `N`, the step size `τ`, and the
softest curvature.

### 2.1 The bias bound

Near a nondegenerate clamped free minimum (hypothesis **E1**, §3.3), the N-step-truncated EP
estimate converges to the fully-settled one geometrically
(`EP_BOUNDS_2026-07-03.md:118-122`):

    ‖EP_N − EP_∞‖ ≤ C · ρ^N ≤ C · e^{−μτN},   ρ = 1 − τμ + O(β_n),   μ = λ_min(clamped Hessian),

with the certified prefactor `C_sym = ‖J‖(‖s‖ + …)` where `s = H₀⁻¹∇_F C(θ*)` is the
adjoint/sensitivity vector (`EP_BOUNDS_2026-07-03.md:120`). Combined with the finite-`β_n` floor
this gives the full certificate `‖EP_N^sym − ∇C*‖ ≤ C·e^{−μτN} + c₂·β_n²`. The truncated-RBP
argument (Liao et al. 2018, arXiv:1803.06396) specialized to our energy; `EP_N` is **exactly
N-term Neumann-RBP evaluated through the physics** rather than a side network — stiff modes recover
first, soft modes last, so a short settle returns a *curvature-filtered* gradient, not a uniformly
shrunk one. **[DERIVED-LOCAL, paper level; Lean node FRONTIER.]**

The bound is not decoration — it was checked against the toy's actual Hessian spectrum. Fitted
decay rates match the parameter-free clamped-Hessian prediction to **0.4–2.5%, R² ≥ 0.999997**, on
all six patterns, *including* a second-order effect the naive prediction misses: the softer of the
two ±β nudged Hessians sets the symmetric rate (`EP_BOUNDS_2026-07-03.md` §1.4). **[MEASURED, toy —
the quantitative match test, PASS.]**

### 2.2 The certified depth N* and the variance separation

Inverting the bound gives the certified settle depth

    N* = ⌈ ln(C₀/ε) / (−ln(1 − τ·μ_min)) ⌉,

the depth at which the truncation error drops below a target `ε`. Two of its consequences are
load-bearing:

- **The zeroth-order rule pays `√(πP/2)` per update.** An isotropic random-direction proposal (the
  Dec-18 class) aligns with the true gradient at `|cos| ~ 1/√P`; settled EP aligns at `0.999994`.
  At the toy `P = 175` this is a **16.6×** per-update separation, measured to 0.3%
  (`EP_BOUNDS_2026-07-03.md` §2); at production L1 scale `P ~ 10⁴–10⁵` the factor is 125–396
  (extrapolation by formula). Over 300 matched-norm updates: exact `−79.6%`, EP `−90.3%`,
  zeroth-order `−7.1%` — the ordering **EP ≈ exact ≫ zeroth-order**. **[DERIVED-STANDARD +
  MEASURED, toy.]**
- **The practically-loaded cell, `N = 3`.** A 3-step settle is truncation-dominated: **412× the
  finite-β_n bias floor**, ~22% of the gradient magnitude retained, but `cos = 0.81` direction and
  0.79× exact descent per unit norm — *weak, not dead*. Certification on that toy instance needs
  `N ≈ 240–480`. **[MEASURED, toy; do not blanket-generalize — the transferable object is the
  formula `N*(μ,τ,β_n)`, not the instance number.]**

**[Status: `EP_BOUNDS_2026-07-03.md` + `ep_bounds.py`, 5/5 pre-set verdicts, referee-reproduced
bit-exact — GAP 4, `EP_GAP_LEDGER_2026-07-03.md:92`.]**

---

## 3. The guards as physics — five things that must be true, each an O(E)-or-less check

EP is exact only inside a set of physical preconditions. The program's discipline is to make each
precondition a **runtime certificate** rather than a hope: *conditional-and-certified beats
universal-and-unprovable* (`EP_GAP_LEDGER_2026-07-03.md` App. C item 1). Five guards, each wired,
each cheap.

### 3.1 (a) The A9′ cold-phase gate — measure only where EP is viable

EP is a `K/D`-ratio statement, and the substrate's A9′ cycle time-multiplexes `D` at fixed `K`. The
band-intersection check converted the engine's canonical noise into toy temperature units and swept
EP viability directly (`BAND_INTERSECTION_2026-07-04.md`). Verdict: **PHASE-RESOLVED NESTING**. The
NOISE phase (`D = 1.5`, `β_th ≈ 1.1–2.0`) maps **OUTSIDE** the EP-viability band (`β_crit ≈ 2.7–3.4`
per bond, `T_crit ≈ 0.15` toy units) — confirmed by direct simulation, where EP training fails the
pre-registered criterion at the NOISE-mapped temperature. CONSOLIDATE (`D = 0`) and ANNEAL
(`D = 0.05`, `β_th ≈ 40`) map far inside it. **[MEASURED, toy units + DERIVED unit conversion.]**

The physics is decisive and the resolution is free: *gradient learning cold, escape hot; the
architecture already alternates.* "Learn best at criticality" (a K-side claim) and "EP dies hot" (a
K/D claim) live on different axes and collide only in the NOISE phase, where no one proposes to take
a gradient. The guard is a phase-flag read.

### 3.2 (c) The k_eff reciprocity trap — the load-bearing subtle one

EP is valid only for gradient dynamics, i.e. symmetric force. The audit
(`EP_GAP_LEDGER_2026-07-03.md` Appendix A) found L1's stored `K` symmetric in practice — all seven
deployed writers verified even — **but violable**, with the most dangerous break path being
`α_inter < 1`: the structure-preserving consolidate leaves the *stored* `K` symmetric while making
the *force* `k_eff` non-reciprocal (`k_eff[e] ≠ k_eff[rev[e]]` when only one endpoint is in NOISE,
`parallel.rs:4471-4487`). Every stored-K check passes; the gradient is silently biased. Asymmetric
force exits the energy-based setting, and EP then only approximates the gradient with bias
proportional to the asymmetry (Scellier et al. 2018, arXiv:1808.04873, **[CARRIED]**). The deployed
default `α_inter = 1.0` makes this a no-op, so the engine is EP-eligible today — but the guard MUST
ship to catch a config regression. **[Precondition DISCHARGED-WITH-OBLIGATION; O(1) + O(E) checks,
not research.]**

### 3.3 (d) The coherence gate — the E1 positive-definiteness certificate, O(E)-checkable

EP's silent precondition is **E1**: the free phase settles to an isolated nondegenerate minimum. In
general this is not provable — frustrated landscapes have incoherent critical points — so the
program did something better than prove it universally: it made it a per-measurement certificate.
The theorem `kuramoto_coherent_critical_strict` (`GroundedLaplacian.lean`, **[PROVEN-KERNEL]**,
blessed-three, 71→74 nodes; `E1_DISCHARGE_2026-07-04.md`) establishes that the clamped Kuramoto
Hessian **is the grounded weighted graph Laplacian** with edge weights `w_ij = K_ij·cos(θ_i − θ_j)`,
and that if every free-incident bond is coherent (`w_ij ≥ 0`, equivalently `cos Δθ ≥ τ*` on positive
couplings) and every free component is grounded through positive-weight edges to a clamped vertex,
then the Hessian is **positive definite** ⇒ isolated nondegenerate strict local minimum ⇒ **E1
certified at this measurement.**

The certificate is one pass over the unordered edges plus one BFS — `O(V + E)`, no eigensolve
(`coherence_gate.rs:1-41`). The margin quantity is `min_cos` against `τ* = R₀(K_BKT) = 0.30320246`
(`coherence_gate.rs:49`); a τ*-coherent bond passes with `|Δθ| ≤ 72.35° < 90°`. On FAIL:
**SKIP-UPDATE-AND-COUNT** — no K change, increment a counter. The gate is **SUFFICIENT, not
necessary** (`coherence_gate.rs:26-28`): frustrated mixed-sign instances can be PD while failing the
sign check, and the EP toy is exactly such an instance — so the skip rate is a first-class metric,
not a bug. This is the retrodiction the program did not plan: `τ* = 0.3032`, the hand-tuned PLM
threshold from months earlier, turned out to be exactly the PD-certificate boundary in E1's state
half (`EP_GAP_LEDGER_2026-07-03.md` App. C item 5). The theory retrodicted a constant it was never
shown. **[PROVEN-KERNEL certificate; the trajectory half — reaching a coherent point — stays a
named open, handled by the runtime skip, not by a universal proof.]**

### 3.4 (b) Symmetric nudging and (e) certified depth — already stated

Guard (b) is §1.4 (symmetric ±β mandatory). Guard (e) is §2's `N*` from `μ_min = λ₂` of the
grounded Laplacian — which the engine already computes as the weighted Fiedler value
(`spectral.rs` `compute_fiedler_weighted`). Both wire into the port below.

### 3.5 The frozen-ω window — the honest physics delta

The engine's drift begins with heterogeneous natural frequencies `ω_i` (`kuramoto.rs:89`), and
heterogeneous `ω` breaks the gradient-flow structure outright (no energy descends;
`EP_KURAMOTO_2026-07-02.md` §2.3e — "a real physics delta, not bookkeeping"). The ω-restored
vehicle test confirmed the danger: with `ω ≠ 0` the extra sector is **chaotic drift, not an orderly
limit cycle**, and no harmonic memory was found (`OMEGA_VEHICLE_TEST_2026-07-04.md`, harmonic-memory
**REFUTED**). The port's discipline is exact within its window: snapshot `ω`, zero it for the three
probe settles, restore it after. EP thereby measures the `ω = 0` reduction of the substrate; whether
that reduction is the right operating point is a named frontier (§6). **[Guard mechanism BUILD;
scope OPEN.]**

---

## 4. The fast-certified settle — criticality is rank-1, and the naive fix is a trap

At the QLRO edge — the marginal memory phase the substrate wants to sit at — the softest Hessian
eigenvalue `μ_min → 0`, so `N*` **explodes** (measured `N* ∈ [1899, 2776]`; a 3-seed verdict took
4.9 h, `FAST_SETTLE_PREREG_2026-07-05.md` §0). The question is whether the *same* EP gradient can be
computed faster without silently breaking the learning — the classic fast-but-wrong hazard.

### 4.1 The measured spectrum: the critical slowing is rank-1

The clamped free-block Hessian is the grounded Laplacian, so its softest eigenvector is exactly the
**Fiedler vector `v₂`** the engine already computes. Measured at the critical operating point
(`FAST_SETTLE_PREREG_2026-07-05.md` §2):

| seed | λ₁ | λ₂ | λ₃ | gap λ₂/λ₁ |
|---|---|---|---|---|
| 42 | 0.1567 | 0.4390 | 0.5398 | 2.80 |
| 43 | 0.1245 | 0.4030 | 0.5238 | 3.24 |
| 44 | 0.1826 | 0.3539 | 0.5670 | 1.94 |

**One dominant soft mode, cleanly gapped, then a smooth O(1) bulk.** The critical slowing is
essentially **rank-1** — and the deflation gain `λ₂/λ₁` *grows* as the operating point becomes more
critical (seed 43, most critical, has the largest gap), so the method's value increases exactly
where the wall is worst. **[MEASURED, pre-benchmark.]**

### 4.2 The trap, told because it is instructive

The obvious move is a deflated-Newton step on the soft mode, `Δθ_soft = c/λ₁`. It is **FAST-BUT-WRONG**
(`FAST_SETTLE_PREREG_2026-07-05.md` §3.2, §10). With `λ₁ ≈ 0.15` the amplification `1/λ₁ ≈ 6.7`
makes the "Newton" step run away on the **periodic** Kuramoto energy — which is not globally
quadratic — landing in a **wrong basin** of the rugged XY reservoir: measured rel-err `10²–10³` and
**silent basin hops** (a different valid critical point, `‖g‖` small but wrong). A trust cap and a
runaway abort each *reduced but did not eliminate* the failures (82% fallback on the most critical
seed). This is exactly the trap the ops discipline names, hit and measured. **[REFUTED variant —
disclosed because a fast-but-wrong estimator is worse than a slow-but-right one.]**

### 4.3 The safe realization: Richardson extrapolation of plain GD's own sequence

The shipped algorithm never leaves plain gradient descent's basin. Run plain GD for `N_fix` steps
(byte-identical to brute's first `N_fix` steps ⇒ brute's basin, guaranteed); at that near-equilibrium
point the tail is exactly geometric with the *known* rate `ρ_i = 1 − τλ_i`, so **Richardson-extrapolate
each soft coordinate to its plain-GD limit** — `a_∞ = (a_n − ρ^gap·a_{n−gap})/(1 − ρ^gap)` — and
accept the jump only if it reduces `max|grad|` (it moves along the soft subspace and cannot cross a
barrier). If not converged, continue plain GD to `N*` (self-heal to brute quality at no extra cost).
**Extrapolation of a convergent sequence cannot hop basins; the deflated-Newton leap can. That is the
whole difference.** **[DERIVED — algorithmic, from the measured spectrum.]**

The benchmark verdict (`fast_settle.py --mode benchmark`, `FAST_SETTLE_PREREG_2026-07-05.md` §10)
was **FAST-CERTIFIED-CONFIRMED**: median MEASURED speedup **2.42×** (per seed 2.42 / 2.83 / 1.70,
tracking the DERIVED `λ₂/λ₁` gap × 0.86 overhead), gradient cosine ≥ 0.99999 on every seed, and the
truncation bias **measured below the PROVEN EP_BOUNDS bound with 7–28× headroom**:

| seed | cos(fast, brute_N*) | certified bias | proven bound | headroom |
|---|---|---|---|---|
| 42 | 1.000000 | 2.52e-4 | 7.12e-3 | 28× |
| 43 | 0.999997 | 7.31e-4 | 1.17e-2 | 16× |
| 44 | 0.999997 | 1.36e-3 | 9.76e-3 | 7× |

End-to-end training equivalence held to a 1.2–1.3% weight-trajectory match. **[MEASURED, toy
vehicle; the transferable objects are the deflation structure and the certified-bias bound, not the
instance constants.]** This lever is what turns the compute wall into a demo: on a projected
Raspberry Pi 5 it is the difference between ~10–50 tok/s and 3–16 tok/s for a 1k-oscillator
continual-learning demo (`THROUGHPUT_BENCH_2026-07-05.md` §4, **[PROJECTED — hardware model
flagged]**).

---

## 5. The engine port — the substrate was already running half the equation

### 5.1 The discovery: the deployed CLR update IS EP's free-phase half

The port's central finding is that the engine did not need a new subsystem. The main L1 step
(`HighPerfLattice::step`, `parallel.rs:4359`) already runs the free settle every step
(`parallel.rs:4523`), and its K-update — the fused CLR — **is the free-phase-only half of EP**. The
spec identified the line as `parallel.rs:5242` (as read pre-port; the port commit added 644 lines
to the file, so in the current tree the line is `parallel.rs:5387`):

    dk_clr = eta_clr · c_elig[e] · delta_ih − base_decay_effective

where `c_elig[e]` is the EMA of `cos(θ_j − θ_i)` (`clr.rs:83-84`) — exactly the free-phase Gibbs
mean-alignment, with the `R₀(K)` thermal gain and the coherence-ascent sign, and **no target
information**. `EP_KURAMOTO_2026-07-02.md` §2.5 names the three deltas from EP: (1) the nudged phase
is absent — "and with it, ALL task information"; (2) the sign is coherence-ascent not cost-descent;
(3) the `R₀(K)` gain marks the annealed object. **The port supplies delta (1); (2) and (3) follow
from the contrast form.** Every physical ingredient EP needs was already present: the nudge force
`β_n·sin(t_o − θ_o)` is form-identical to the canonical drive already in the drift loop
(`parallel.rs:5043`), and the contrastive readout `cos(Δθ)` per edge is the existing
`cos_delta_cache` (`parallel.rs:5185`). **[MEASURED, code — form/instrument identity;
`EP_ENGINE_PORT_SPEC_2026-07-05.md` §1.]**

### 5.2 What the port added — the EP window

The new work is an `ep_window()` inserted between the free settle and the K-update
(`parallel.rs:4668`, hook; `parallel.rs:5764`, body), firing only when `ep_enabled` and a
phase-coded target are present and Guard (a) passes. It runs its own **ω-frozen, noise-off** free/±β
settles on a scratch copy of θ (the running substrate is untouched), applies the contrastive
K-update, and marks EP-fired edges so phase 5's CLR steps aside (replace, not augment — the
double-driving fix, `parallel.rs:5365-5375`). The core pieces:

- **the probe settle** (`ep_settle_probe`, `parallel.rs:5513`) — Jacobi GD with `ω` frozen to 0
  (`parallel.rs:5537`), the nudge `β_n·sin(target − θ)` on output nodes (`parallel.rs:5546`), a
  Gershgorin step `frac/L`, and a plateau detector for the f32 settle floor;
- **the measurement** (`ep_measure`, `parallel.rs:5650`) — free settle → coherence gate + `λ₂` +
  `N*` → **both** ±β settles warm-started from the free endpoint (Guard b) → the contrast
  `ep_grad[e] = (cos_minus[e] − cos_plus[e])/2β_n` (`parallel.rs:5689`);
- **the five guards** — reciprocity config-gate as a hard `assert!` + field invariant as a
  `debug_assert!` (`parallel.rs:5780-5788`), the cold-phase gate (`ep_output_nodes_cold`,
  `parallel.rs:5748`), the coherence gate (`ep_coherence_gate`, `parallel.rs:5595`, wrapping
  `coherence_gate::gate`), and `N*` from the grounded Fiedler `λ₂` (`ep_grounded_lambda2` +
  `ep_nstar`, `parallel.rs:5610-5644`).

**Total: ~1670 LOC** (commit `902f837c`: 1671 insertions across `parallel.rs` +644, new
`coherence_gate.rs` 281, new `bin/ep_parity.rs` 744, `lib.rs` +1, `spectral.rs` ±1), within the
spec's 900–1700 estimate. **Default OFF is bit-identical**: `ep_enabled = false` makes `ep_window()`
an early-return no-op, verified A/B bit-identical (`to_bits` exact) over 40 full `step()` cycles.
**[MEASURED, commit `902f837c`; DESIGN — strict superset of today's engine.]**

### 5.3 The parity gate — PARITY-CONFIRMED, verbatim

The frozen DONE-test (`bin/ep_parity.rs`, `EP_ENGINE_PORT_SPEC_2026-07-05.md` §5) re-runs the toy's
N=20 (6 in / 10 hidden / 4 out, P=175) protocol **on the engine's own ported settle and contrast**,
so the numbers are directly comparable to `ep_toy_results.json`. From
`out/ep_parity/ep_parity_results.json` (commit `902f837c`, runtime 31.9 s):

- **V1 — gradient cosine.** `cos((cos_minus−cos_plus)/2β_n, finite-diff gradient) = 0.99987` at
  `β_n = 0.001`, rising as `β_n → 0`, clearing the frozen `≥ 0.99` bar. (The f32 settle floor
  ~1e-6 caps it below the toy's 10-digit f64 result — disclosed; the bar is met decisively.)
- **V2 — E1 nondegeneracy.** Clamped Hessians positive-definite on all 6 patterns (Cholesky min
  pivots `[0.955, 0.881, 0.596, 0.888, 1.332, 0.995]`); FD-vs-implicit cross-check max rel-err
  `0.0359`.
- **V3 — descent ordering.** EP `4.006 → 0.281` (**−93.0%**) ≈ exact (implicit adjoint,
  `4.006 → 0.937`, −76.6%, lr-limited) ≫ zeroth-order (random-sign, `4.006 → 3.858`, flat). The
  arm ordering **EP ≈ exact ≫ zeroth-order** holds.
- **V4 — leak certificate + gate soundness.** Free-equilibrium target-independence
  `max|Δθ| = 0.0` exactly (no future target leaks into the past measurement); coherence-gate
  `PASS ⇒ Hessian-PD` verified. On this frustrated mixed-sign toy the gate skips **6/6 (100%)** —
  the documented E1 sufficient-not-necessary conservatism, `pass_implies_pd = true`.

**PARITY-CONFIRMED = true.** **[MEASURED, commit `902f837c`.]** One honest deviation is recorded
in-code: the spec's §2.6 wrote the contrast sign as ascending the cost; it was resolved against
`ep_toy.py::ep_estimate` (the frozen vehicle, the arbiter) so the parity cos-test is `+1` and
training descends (`parallel.rs:5681-5684`). *The engine now completes the equation it was already
running half of.*

---

## 6. The honest boundary — spatial credit is exact, temporal credit is a named frontier

This is where the paper earns its credibility. The port is **not** sold as a backprop replacement,
because a pre-registered run said it is not one — and that negative is reported at full strength.

### 6.1 The spatial half is exact; the temporal half is Branch 4

The EP vehicle verdict (`EP_VEHICLE_VERDICT_2026-07-04.md`, frozen 5-branch rule, 3 seeds
{42,43,44}, prereg committed *before* the run at `4c68470`) fired **BRANCH 4 — EP UNDERPERFORMS**,
stable across all leave-one-out subsets. On a recurrent Kuramoto vehicle (P=468, 12-token grammar,
25 epochs, T=0):

| metric | EP | BPTT (oracle) | zeroth-order |
|---|---|---|---|
| final held-out next-token acc | 0.637 | **0.720** | 0.205 |

EP `≫` zeroth-order (0.432 gap, decisively — EP is a genuine gradient method), but EP `<` BPTT by
0.083 on all three seeds. Per the frozen rule, both triage suspects cleared (N* held and tracked
the basin, live; β_n = 0.003 clean), so: **EP-on-the-recurrent-vehicle is REFUTED at this scale — a
pre-registered negative, recorded, not softened.** **[REFUTED, `EP_VEHICLE_VERDICT_2026-07-04.md`.]**

And yet the theorem is simultaneously **CONFIRMED**: `cos(ĝ_EP_settled, ĝ_implicit) = 1.0000000` to
ten digits on all seeds — **at the settled state EP computes the exact equilibrium gradient.** The
deficit is not a gradient-correctness failure. It is **carry-localized**: resetting the recurrent
carried state each window shrinks the gap `0.083 → 0.028`, and the two arms move in opposite
directions on the reset (EP *gains* +0.026, BPTT *loses* −0.029). BPTT's entire edge is exact
backprop-through-time on the recurrent carry — **cross-block temporal credit, which is OUTSIDE the
equilibrium theorem** (the QS/adiabatic frontier). EP nails the within-block spatial credit exactly
and misses the between-block temporal carry; BPTT gets both. **[MEASURED — the theorem holds; the
practical bet, on a recurrent substrate, does not.]**

### 6.2 The carry inverts at the critical edge — real sign-reversal, ambiguous top-line

The obvious next question — does sitting at the QLRO edge, where the substrate has a long algebraic
memory, close the carry gap? — was pre-registered and run (`CRITICAL_CARRY_PREREG_2026-07-05.md`,
critical 2D-XY reservoir at `K_int = 0.90`, N=116, P=1692, seeds {42,43,44}). The frozen branch
fired **AMBIGUOUS** (`ratio = EP/BPTT = 0.900`, inside the deep-basin band (0.82, 0.95);
leave-one-out flips AMBIGUOUS / A_GAP_CLOSES / AMBIGUOUS), so the top-line result is: *the edge is
temporally inert for this vehicle at this scale — also a result*
(`critical_carry_results.json` verdict block).

But underneath the ambiguous top-line, **a real mechanism sign-reversal appears**. The
carry-ablation gap **inverts**: at the deep basin it is `+0.028` (BPTT ahead after reset), at the
critical edge it is **`−0.086`** (EP *ahead* after reset — `EP 0.538 > BPTT 0.452`). The reason is
that at the edge the carry helps BPTT *even more* (`bptt_carry_delta = −0.123` vs deep `−0.029`):
the QLRO medium's long memory is *more* exploitable by exact through-time credit, so ablating it
flips EP ahead. The carry-with-live gap stays in-band (hence AMBIGUOUS) while the ablation mechanism
sign-reverses. **[MEASURED — critical-carry AMBIGUOUS at top-line; the carry-ablation sign-reversal
is real and reported as such, neither inflated to a win nor buried.]**

### 6.3 The surrounding refutation lattice — negatives are first-class content

The credibility of this stack rests as much on what was killed as on what was built. Around the EP
line, the same discipline produced a lattice of pre-registered negatives, each labeled and pinned:

- **holonomy = backprop, no-backprop conjecture REFUTED.** The cross-block temporal gradient *is* a
  path-ordered holonomy — but that holonomy IS the adjoint = backprop (`cos(reverse-costate,
  forward-transpose) = 1.0`); the geometric word adds zero computational content, and the local
  no-backprop regime is range-1 abelian (a scalar trace, no non-abelian win)
  (`EP_GAP_LEDGER_2026-07-03.md:157-171`, `TOPOLOGICAL_ELIGIBILITY_TRACE_2026-07-04.md`). **[REFUTED.]**
- **harmonic-memory chaos null.** Restoring `ω ≠ 0` to give the carry a continuous persistent phase
  produced chaotic drift, not an orderly limit cycle; harmonic memory **REFUTED**, diagnosis-only
  PASS (`OMEGA_VEHICLE_TEST_2026-07-04.md`). **[REFUTED.]**
- **basin-credit null.** The smooth cross-block gradient is exponentially negligible (`‖Φ‖ ≈ 1e-5`);
  the real carry memory is a *discrete basin flip* (a π₀-like attractor-selection quantity), not a
  smooth gradient (`BASIN_CREDIT_T_2026-07-04.md`, `EP_GAP_LEDGER_2026-07-03.md:167-171`).
  **[REFUTED — temporal credit here is discrete/combinatorial, not smooth-gradient.]**
- **substrate-not-readout.** Grounding L1's drive in L0 geometry is GENUINE_INERT across both
  encodings — the bottleneck is the readout channel, not the input; and the deployed readout is a
  2-layer MLP on `last_phase_delta` that discards PLM/winding structure (§12.7/§12.8,
  `EP_ENGINE_PORT_SPEC_2026-07-05.md` §7 item 4). EP changes how L1's K *learns*, not how L1's
  computation *reaches behavior*; the two are orthogonal work items and neither closes the other.
  **[REFUTED as a lead; HYPOTHESIS as a bottleneck — do not lean on "readout is the bottleneck" as
  settled.]**
- **capital-max z=4 and ROUTING** — the criticality/routing lines' own pre-registered nulls, carried
  in the surrounding program record. **[REFUTED / IN-FLIGHT per the registry.]**

None of these was relabeled after the fact. They are the reason the positive claims — the certified
theorem, the certified budget, the parity-confirmed port — can be trusted: the apparatus that
reported them is the same one that reported the failures.

---

## 7. Status ledger

| claim | tier | provenance |
|---|---|---|
| Finite-T EP: `∂_K⟨L⟩_free = −∂_λ|₀⟨∂_K u⟩_nudged`, exact at finite ensemble | **PROVEN-KERNEL** | `FiniteTempEP.lean:206-211` (`finiteTempEP`, 3 nodes) |
| EP update = contrastive Hebbian in `cos Δθ` | **PROVEN-PAPER** | `EP_KURAMOTO_2026-07-02.md` §2.4 |
| Deployed CLR = free-phase-only half of EP; exp17 null retrodicted | **PROVEN-PAPER** + **MEASURED** | `EP_KURAMOTO` §2.5; `LM-01_clr_predictive_energy.md:22` |
| Symmetric ±β mandatory; one-sided DESTROYED at truncation (cos 0.006) | **DERIVED-LOCAL** + **MEASURED** | `EP_BOUNDS_2026-07-03.md` §1.3, §1.5 |
| Bias bound `‖EP_N−EP_∞‖ ≤ C·e^{−μτN}`; rate = Hessian prediction 0.4–2.5% | **DERIVED-LOCAL** + **MEASURED** | `EP_BOUNDS_2026-07-03.md` §1.3, §1.4 |
| Variance separation `√(πP/2)` (16.6 at P=175, 125–396 at production) | **DERIVED-STANDARD** + **MEASURED** | `EP_BOUNDS_2026-07-03.md` §2 |
| E1 = grounded-Laplacian PD certificate, O(E)-checkable; `τ*` retrodicted | **PROVEN-KERNEL** | `GroundedLaplacian.lean`; `coherence_gate.rs` |
| A9′ phase-resolved nesting (NOISE outside, ANNEAL/CONSOLIDATE inside) | **MEASURED** + **DERIVED** | `BAND_INTERSECTION_2026-07-04.md` |
| Criticality rank-1; Fiedler deflation = safe Richardson; 2.42×; bias 7–28× under bound | **MEASURED** + **DERIVED** | `FAST_SETTLE_PREREG_2026-07-05.md` §2, §10 |
| Naive deflated-Newton FAST-BUT-WRONG (basin hops) | **REFUTED** (variant) | `FAST_SETTLE_PREREG_2026-07-05.md` §3.2 |
| Engine port: EP window, 5 guards, ~1670 LOC, default-off bit-identical, PARITY-CONFIRMED | **MEASURED** | commit `902f837c`; `ep_parity_results.json` |
| EP underperforms BPTT on recurrent carry (Branch 4); equilibrium gradient cos=1.0 | **REFUTED** (practical) + **MEASURED** (theorem) | `EP_VEHICLE_VERDICT_2026-07-04.md` |
| Critical-carry top-line AMBIGUOUS; carry-ablation gap inverts +0.028 → −0.086 | **MEASURED** | `critical_carry_results.json` verdict |
| holonomy=backprop; harmonic-memory chaos; basin-credit; substrate-not-readout | **REFUTED** | `EP_GAP_LEDGER_2026-07-03.md`; `OMEGA_VEHICLE_TEST`; `BASIN_CREDIT_T` |
| Language-scale EP; beating BPTT; ω≠0 operating point; temporal carry | **FRONTIER** (not claimed) | `EP_ENGINE_PORT_SPEC_2026-07-05.md` §7 |

**The finished sentence, with its scope written into its hypotheses:** *gradient descent via
entropy and free energy* is proven mathematics — certified per-measurement, on the symmetric
substrate, in the cold phase, at certified settling depth. The spatial half is done and shipped.
The temporal half is a named frontier, not an overclaim. That distinction is the paper.

---

*Discipline note: every `file:line` was read against the working tree; all EP performance numbers
are TOY scale (N=20, P=175, or the N=116 critical vehicle) — engine-scale is FRONTIER by formula
only. The Lean theorem is quoted verbatim from `FiniteTempEP.lean`. The parity numbers are quoted
verbatim from `out/ep_parity/ep_parity_results.json` at HEAD commit `902f837c`. No git commit is
made by this document — the orchestrator commits.*
