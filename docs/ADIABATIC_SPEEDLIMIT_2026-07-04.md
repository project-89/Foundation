# The Principled-Completeness Pair — the two-timescale adiabatic theorem and the T4 speed limit (2026-07-04)

*Executes Appendix C item 4 of `EP_GAP_LEDGER_2026-07-03.md:241-245` ("correctness doesn't
wait"): (1) the two-timescale adiabatic theorem — slow K on EP estimates descends the θ-averaged
F̄, with the timescale ratio as the smallness parameter and the QUASI-STATIC footnote elevated to
a named hypothesis; (2) the T4 speed limit — the theorem side of the σ̇ instrument
(`SIGMA_DOT_INSTRUMENT_2026-07-03.md`), derived for our generator and CHECKED per-epoch against
the existing `sigma_dot_results.json` scoping data. Companions:
`UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md` §2.3 (T-PD — the constrained big sibling),
`EP_BOUNDS_2026-07-03.md` (settling bias + variance, both ingredients here),
`E1_DISCHARGE_2026-07-04.md` (the coherence certificate the deterministic settling face uses).
Artifacts: `foundation/experiments/ep_kuramoto/speed_limit_check.py`
(+ `speed_limit_results.json`) and `speed_limit_probe_t0001.py`
(+ `speed_limit_probe_t0001.json`).*

**Labels, per claim, never rounded up**: **PROVEN-PAPER** (complete paper-level proof in this
document, hypotheses named; standard-regularity citations stated where used) ·
**THEOREM-STATED + PROOF-SKETCH** (precise statement, proof route named, full proof deferred) ·
**DERIVED** (paper-level derivation resting on a named carried ingredient) · **EMPIRICAL**
(measured, provenance cited) · **IMPORTED** (external result/shape, verification status stated) ·
**FRONTIER** (open, named).

---

## 0. What this document establishes

1. **[PROVEN-PAPER, conditional on A1–A8]** The per-step descent lemma of the two-timescale
   adiabatic theorem: the slow K-update following the symmetric-nudge EP estimate decreases the
   θ-averaged objective F̄(K) in conditional expectation, down to a floor set by the estimator
   bias b and variance σ² — with explicit constants (smoothness Λ ≤ 2P‖L‖∞/T² via a third-cumulant
   identity, proven in Lemma A1 and verified numerically to 4.4×10⁻⁵).
2. **[THEOREM-STATED + PROOF-SKETCH]** The full two-timescale stochastic-approximation statement:
   the interpolated slow iterate tracks the averaged ODE K̇ = −∇F̄(K) with error O(ε),
   ε = (K-update rate)/(θ-mixing rate), and converges a.s. to the critical set under
   Robbins–Monro steps. Borkar's two-timescale template is the route; the controlled-Markov-noise
   extension it needs is cited-not-transcribed (standing discipline,
   `UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md:231-235`). This is the unconstrained interior
   slice of T-PD.
3. **[NAMED HYPOTHESIS]** The quasi-static footnote, elevated: **hypothesis QS** — streaming
   input makes the energy PIECEWISE-CONSTANT in time; every settle is at fixed clamp; per-token
   EP is licensed exactly by this. §1.6 states precisely what breaks if clamps move mid-settle
   (four failure modes).
4. **[PROVEN-PAPER, modulo stated standard regularity]** The T4 speed limit for overdamped
   Langevin at fixed (K, clamp, T):
   **|d⟨L⟩/dt| ≤ √(σ̇_tot · χ_L)**, χ_L := T·⟨|∇_θL|²⟩, σ̇_tot = ⟨|v|²⟩/T the TOTAL entropy
   production rate. **Which σ̇ it bounds is now answered: the total.** The medium form
   |d⟨L⟩/dt| ≤ √(σ̇_med·χ_L) — the form the instrument can measure — holds under the named
   ORDERING hypothesis Ṡ_sys ≤ 0, is exact in a NESS, and is FALSE in general transients
   (counterexample §2.3). The T=0 edge (scoping observation 3) is resolved: in the variable
   Tσ̇ the bound is uniform down to T = 0, where it degenerates to exact pointwise
   Cauchy–Schwarz with Tσ̇ → Q̇.
5. **[EMPIRICAL — 6/7 pre-set gates PASS; the 7th (a conservative screen) fired by design and
   was adjudicated by a committed ensemble probe]** The bound checked per epoch at every scoping
   temperature against the EXISTING `sigma_dot_results.json` trajectories, **reconstructed
   bit-exactly** (SV1: 8 ledger arrays × 7 arms, 8,400/8,400 floats identical, max relative
   difference 0.0) and instrumented with the one quantity the frozen JSON lacked
   (X = ∫⟨|∇_θL|²⟩dt). T=0 exact-form check: 894 epoch×pattern cells, max ratio LHS/RHS =
   0.460, **zero violations** — the derivation survives the one test with no thermodynamic
   escape hatch. Finite-T medium-form window checks: zero batch violations at all seven
   temperatures (778 testable epochs); 3 per-pattern violations out of 4,106 testable cells,
   all realization-level fluctuations — the single one beyond the crude noise proxy was
   investigated per pre-commitment with an M = 64 ensemble probe
   (`speed_limit_probe_t0001.py`): **the true ensemble bound holds at the flagged cell with
   4.9× margin (ratio 0.204)** — proxy artifact, not a derivation or discretization error.
   10-epoch block corollary: 98/98 blocks hold, including the η = 0.668 block at T = 0.01
   (clears its bound 21×). Supplementary open-loop ensemble arms (M = 24, T ∈ {0.01, 0.3}):
   zero violations beyond 3 SE. Details and slack profiles in §3.

---

# PART 1 — THE TWO-TIMESCALE ADIABATIC THEOREM

## 1.1 Setting and the descended object

Free phases θ ∈ T^F (clamped inputs held fixed — `ep_toy.py:68-69` partition; engine: the
EP-on-L1 scope of Gap 1(b), `EP_GAP_LEDGER_2026-07-03.md:23-43`). Coupling K ∈ 𝒦 ⊂ ℝ^P compact
(engine K-cap), energy H(θ; K) = −Σ_{i<j} K_ij cos(θ_i − θ_j) — **linear in K**, with
|∂_{K_e}H| ≤ 1 (the pair observable A_e := ∂_{K_e}H = −cos(θ_i − θ_j)). Loss L(θ; x) =
Σ_o (1 − cos(θ_o − t_o(x))), bounded (‖L‖∞ ≤ 2·n_out), K-independent.

Fast layer at fixed (K, x): overdamped Langevin at temperature T,
dθ = −∇U dt + √(2T) dW on free coordinates, invariant measure ρ_{K,x} ∝ e^{−U/T}
(instrument conventions, `SIGMA_DOT_INSTRUMENT_2026-07-03.md` §1.1). Engine dictionary: T = D,
and the kernel's β·u with u = −H/K equals −H/D — LT-18 §2.4's "noise IS inverse temperature"
(`18_entropy_bridge_theorem.md:114-122`), so everything below transports to the kernel's Gibbs
conventions (`GibbsEntropy.lean`).

**The descended object.** Per clamp, ℓ(K, x) := ⟨L⟩_{ρ_{K,x}}; over the stream,

    F̄(K) := E_{x~𝒟} [ ℓ(K, x) ]  =  E_{x~𝒟} E_{θ~Gibbs(K,x)} [ L ].

Two faces, both already certified at finite ensemble:

- **Hellmann–Feynman face**: ℓ(K,x) = ∂_λ|₀ F_λ(K,x) with F_λ = −T ln ∫ e^{−(U+λL)/T} the
  λ-nudged free energy — so "descends the θ-averaged free energy" means: descends the
  λ-derivative of the tilted free energy, the object `HellmannFeynman.lean`
  (`gibbsFree_hasDerivAt`:46, `gibbsFree_linear_hasDerivAt`:79, kernel-certified) differentiates
  in K.
- **FiniteTempEP face**: ∇_K ℓ = −(1/T) Cov_{ρ}(L, ∂_K U) = −(∂_λ)|₀ ⟨∂_K u⟩_nudged — the EP
  estimator estimates EXACTLY this (`FiniteTempEP.lean`: `gibbsTilt_hasDerivAt`:103,
  `gibbsLossGrad_hasDerivAt`:150, capstone `finiteTempEP`:206; kernel-certified at finite
  ensemble; continuum carried).

Slow layer: at token n, clamp x_n, the rig settles, measures, contrasts ±λ, and updates

    K_{n+1} = K_n − η ĝ_n,      ĝ_n = symmetric-nudge EP estimate at (K_n, x_n).

## 1.2 Named hypotheses

- **(A1) Bounded trigonometric observables.** Automatic here: |A_e| ≤ 1, ‖L‖∞ ≤ 2n_out, all
  θ- and K-derivatives bounded on 𝒦 compact; H linear in K.
- **(A2) Uniform mixing on the viability band.** α := inf_{K∈𝒦_feas, x} α_LS(K, x) > 0.
  Corpus route: LT-18 §7.3, Prop 7.1 — D_KL(ρ_t‖ρ_eq) ≤ D_KL(ρ_0‖ρ_eq)·e^{−2·T·α_LS·t} with
  α_LS ≥ λ₁(L_K)/(1 + βK d_max) (`18_entropy_bridge_theorem.md:501-533`) — **status: CANON with
  proof sketch, NOT kernel-proven** (the standing LT-18 §7.3 ingredient, per the task's own
  flag); the coherence floor keeps λ₁(L_K) bounded below (T-PD's H1 insight,
  `UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md:203-209`): **the feasible band certifies its own
  mixing**.
- **(A3) = QS, quasi-static clamping.** Named in full in §1.6. Clamps piecewise constant; each
  settle+measure window at one fixed (K_n, x_n).
- **(A4) Certified settling.** Two faces, use whichever the rig runs:
  *deterministic face* — settle depth N ≥ N*(μ, τ, β) per `EP_BOUNDS_2026-07-03.md` §1.3
  (|EP_N − EP_∞| ≤ C·e^{−μτN}, μ = softest clamped-Hessian eigenvalue; symmetric nudging
  mandatory — one-sided is destroyed by unconverged free phases, §1.5 there), with μ > 0
  checkable at runtime by the E1 coherence+grounding certificate
  (`E1_DISCHARGE_2026-07-04.md`, `GroundedLaplacian.lean`);
  *stochastic face* — settle time t_s with mixing defect δ := e^{−α·T·t_s}·√(2 D̄₀) (D̄₀ a bound
  on the initial KL from the previous window), via Csiszár–Kullback (LT-18 §7.2:489-498).
  **The quantitative certification of the stochastic face (LSI → certified thermal-average
  estimator) is the ledger's named next theorem (Appendix C item 2) — carried here as an
  ingredient, not proven.**
- **(A5) Estimator variance.** Var(ĝ_n | K_n) ≤ σ² < ∞. Automatic from (A1)
  (|ĝ_e| ≤ 1/λ ⇒ σ² ≤ P/λ² crude); quantitatively characterized in `EP_BOUNDS_2026-07-03.md` §2
  (the √(πP/2) separation machinery).
- **(A6) Data sampling.** x_n i.i.d. ~ 𝒟 (an ergodic-Markov stream folds its own mixing into
  the noise term of the SA template; not developed here).
- **(A7) Step size.** η ≤ 1/(2Λ) with Λ from Lemma A1; iterates remain in the interior of 𝒦
  (engine cap not hit; the projected variant is standard SA machinery, omitted — H4 of T-PD is
  the honest flag for the constrained case).
- **(A8) Fixed-temperature bookkeeping.** T fixed along the arc. If the engine's β = K/D makes
  temperature K-dependent, the slow field acquires the S_G·D/K² correction — the named lemma G4
  (`UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md` §1.2, §6-G4), carried, not resolved here: the
  EP estimator measures the fixed-β partial gradient, and descent of F̄ then requires G4 either
  included or bounded.

## 1.3 Lemma A1 (smoothness of F̄) — PROVEN-PAPER

**Claim.** Under (A1), for T > 0, ℓ(·, x) ∈ C²(𝒦) with

    ∂_e ℓ = −(1/T)·Cov_ρ(L, A_e),
    ∂_f ∂_e ℓ = (1/T²)·κ₃(L, A_e, A_f)      (joint third central moment),

hence ‖∇²ℓ‖_op ≤ Λ := 2P‖L‖∞/T², and the same for F̄ (average of ℓ over x).

**Proof.** With ρ ∝ e^{−U/T} and U linear in K (∂_f∂_e U = 0): differentiating ⟨L⟩ under the
integral (dominated convergence, all integrands bounded — (A1)) gives
∂_e⟨L⟩ = −(1/T)[⟨L A_e⟩ − ⟨L⟩⟨A_e⟩]. Differentiating again, each Gibbs average contributes its
own covariance:

    ∂_f∂_e ℓ = (1/T²)[ Cov(L·A_e, A_f) − ⟨A_e⟩Cov(L, A_f) − ⟨L⟩Cov(A_e, A_f) ]
             = (1/T²)·E[(L−⟨L⟩)(A_e−⟨A_e⟩)(A_f−⟨A_f⟩)]  =  (1/T²)·κ₃(L, A_e, A_f).

(The second equality is the standard cumulant expansion; verified numerically this session on a
random 5-state ensemble: finite-difference Hessian vs (1/T²)κ₃, relative error 4.4×10⁻⁵ at
h = 10⁻⁵ — consistent with pure finite-difference error.) Bound: |κ₃| ≤ 2‖L‖∞·σ(A_e)σ(A_f) ≤
2‖L‖∞ (Cauchy–Schwarz on the last two factors; Var(A) ≤ 1 since |A| ≤ 1). As a quadratic form,
v ↦ (1/T²)κ₃(L, A_v, A_v) with A_v = Σ v_e A_e gives ‖∇²ℓ‖_op ≤ (2‖L‖∞/T²)·λ_max(Cov(A)) ≤
2P‖L‖∞/T². ∎

*Honest remark (cold edge):* Λ ∝ 1/T² blows up as T → 0. At T = 0 the correct smoothness input
is the deterministic settled branch, which is only PIECEWISE smooth (basin hops —
`ep_toy.py:58-63`); the T = 0 theory is `EP_KURAMOTO_2026-07-02.md` §2 (E1–E4), not this lemma.
The two faces meet at the named open seam: how cold can T go before the Gibbs face's constants
lose to the branch face's basin hopping. [FRONTIER]

## 1.4 Lemma A2 (bias decomposition of the EP estimate) — DERIVED

Conditional on K_n and clamp x_n, write ĝ_n = ∇ℓ(K_n, x_n) + b_n + ξ_n with E[ξ_n] = 0. Then
‖b_n‖ ≤ b := b_curv + b_mix, where:

- **b_curv = c₂λ²** — the symmetric ±λ nudge cancels the O(λ) term; the O(λ²) remainder has
  constant c₂ bounded by third λ-derivatives of the tilted averages, finite under (A1). This is
  the finite-β bias floor of `EP_BOUNDS_2026-07-03.md` (§1.5: the floor the truncation error must
  sink below; `ep_toy.py:60-63`'s measured plateau).
- **b_mix ≤ (2√P·‖A‖∞/(2λ))·√(2D̄₀)·e^{−α·T·t_s}** — each of the two nudged thermal averages is
  off its Gibbs value by at most ‖A‖∞·√(2 D_KL) (Csiszár–Kullback, LT-18 §7.2), the KL decays
  exponentially at rate 2αT (LT-18 §7.3 under (A2)), and the 1/(2λ) contrast amplifies the
  residual — the stochastic twin of EP_BOUNDS' ‖e₀‖/β amplification, and the same moral:
  **symmetric nudging plus certified settling depth are load-bearing, not optional.**
- Measurement-window time-averaging contributes bias of the same e^{−αTt} class (folded into
  b_mix) and fluctuation (folded into ξ_n, bounded by (A5)).
- Data sampling (A6): ∇ℓ(K, x_n) − ∇F̄(K) is zero-mean across tokens — into ξ_n.

*Status:* paper-level given (A2)/(A4); the sharp constants of the stochastic face await the
Appendix-C-item-2 certification theorem. [DERIVED with named carried ingredient]

## 1.5 Theorem A (two-timescale adiabatic descent)

> **Theorem A.** Assume (A1)–(A8). Let Λ be Lemma A1's constant, b Lemma A2's total bias bound,
> σ² the (A5) variance bound.
>
> **(i) Descent in expectation per step [PROVEN-PAPER].** For η ≤ 1/(2Λ):
>
>     E[ F̄(K_{n+1}) | K_n ]  ≤  F̄(K_n) − (η/4)‖∇F̄(K_n)‖² + (3/2)η b² + (Λη²/2)σ².
>
> In particular F̄ strictly decreases in conditional expectation whenever
> ‖∇F̄(K_n)‖² > 6b² + 2Λησ², and telescoping over N steps:
>
>     min_{n<N} E‖∇F̄(K_n)‖²  ≤  4[F̄(K₀) − F̄_min]/(ηN) + 6b² + 2Λησ²
>
> — convergence of the slow flow to an O(b + √(Λη)·σ)-neighborhood of the critical set of the
> θ-averaged objective. The bias b carries the mixing rate through b_mix ∝ e^{−αTt_s}/λ: **the
> error constant is tied to the LSI constant and the estimator variance exactly as the ledger's
> POLISH entry demanded** (`EP_GAP_LEDGER_2026-07-03.md:110-113`).
>
> **(ii) Adiabatic tracking and a.s. convergence [THEOREM-STATED + PROOF-SKETCH].** Let
> ε := (η·G)/(α·T·τ_w) — the ratio of the K-drift per window (G = sup‖ĝ‖, τ_w = window
> duration) to the fast relaxation rate. Then the piecewise-linear interpolation of {K_n} stays
> within O(ε + b) of the flow of K̇ = −∇F̄(K) on compact time intervals, and with Robbins–Monro
> steps (Σηₙ = ∞, Σηₙ² < ∞) K_n → {∇F̄ = 0} a.s.
> *Route:* Borkar-style two-timescale stochastic approximation, with the fast chain as
> CONTROLLED MARKOV NOISE (not martingale-difference — the fast state carries memory); the
> Markov-noise extension exists in the SA literature but its exact citation must be pinned
> before proof work, per the standing do-not-transcribe discipline
> (`UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md:228-235`). The (A2) LSI supplies the uniform
> fast-equilibration that template needs; (A7) interior-iterates removes the projection; the
> constrained/projected-dual version is exactly T-PD (H1–H6), of which this is the interior
> slice. **Full stochastic-approximation proof deferred — honest label.**

**What is genuinely proven vs stated, in one line:** the *per-step descent-in-expectation lemma
is fully proven at paper level* (it is the biased-SGD descent lemma with all constants derived
from Gibbs identities rather than assumed); the *almost-sure two-timescale limit theorem is
stated with its proof route and its two carried ingredients named* (LSI constant; Markov-noise
SA citation).

## 1.6 Hypothesis QS — the quasi-static footnote, as a named hypothesis

**QS (quasi-static clamping).** The streaming input enters as a piecewise-constant clamp
schedule: during window n the potential is U(θ; K_n, x_n) with both arguments FROZEN; all
transitions (token arrival, K-update) are instantaneous parameter switches between windows, at
fixed θ. Consequences used above: the window's settled law is ρ_{K_n,x_n}; FiniteTempEP applies
verbatim per window; **per-token EP is licensed exactly by this piecewise constancy** — each
token's measurement is a fixed-clamp equilibrium contrast, which is why the estimator can be
both local and exact.

**What breaks if clamps change during settling** (rate ‖ẋ‖ ≠ 0 inside a window):

1. **The Gibbs premise fails.** The settled state is no longer ρ_{K,x} for any fixed x; the
   thermal averages the contrast differences are averages over a time-inhomogeneous law, and
   `finiteTempEP`'s equality ∂_K⟨L⟩ = −∂_λ⟨∂_Ku⟩ no longer refers to anything the rig computed.
2. **The bias order degrades.** The mixing defect is no longer O(e^{−αTt_s}) but
   O(‖ẋ‖·τ_relax) — a lag bias that does NOT vanish with longer settling (the target moves);
   Lemma A2's b_mix and with it Theorem A's floor lose their exponential smallness.
3. **The thermodynamic bookkeeping breaks.** Work acquires λ̇-driving terms inside segments;
   the σ̇ instrument's validated protocol (work ONLY at quench boundaries,
   `SIGMA_DOT_INSTRUMENT_2026-07-03.md` §1.2, §4 item 6) no longer accounts the energy, and its
   Jarzynski-validated regime does not cover the check.
4. **The descended object dissolves.** F̄'s definition presumes the per-window Gibbs family;
   under mid-window drift the natural object is a lagged time-average with no descent lemma
   unless ‖ẋ‖/(αT) is itself made a smallness parameter — a different (adiabatic-in-x) theorem,
   not proven anywhere in the program.

---

# PART 2 — THE SPEED LIMIT (T4's theorem side)

## 2.1 Setting

Exactly the instrument's dynamics class (`SIGMA_DOT_INSTRUMENT_2026-07-03.md` §1.1): overdamped
Langevin, unit mobility, k_B = 1, on the free-coordinate torus at fixed parameters
λ = (K, clamp, β_nudge):

    dθ = −∇U(θ) dt + √(2T) dW      (free coordinates; clamped ones immobile),

Fokker–Planck ∂_t ρ = ∇·(ρ∇U) + TΔρ = −∇·(ρ v) with the **mean local velocity**

    v(θ, t) := −∇U(θ) − T∇ln ρ_t(θ).

L any C¹ observable of θ (for the check: the loss C, K-independent). Standard stochastic
thermodynamics (Sekimoto/Seifert; the instrument's own conventions):
Ṡ_med = Q̇/T with Q̇ = −⟨v·∇U⟩ the heat rate into the bath at fixed λ, Ṡ_sys = −d/dt ∫ρ ln ρ,
σ̇_tot := Ṡ_med + Ṡ_sys.

*Regularity, stated once:* U smooth on a compact torus ⇒ ρ_t smooth and positive for t > 0
(standard parabolic regularity); all integrations by parts below are boundary-free on the torus.
[Standard; not re-proven here.]

## 2.2 Theorem B (the speed limit) — PROVEN-PAPER

> **Theorem B.** At fixed λ and T > 0, for every C¹ observable L and every t > 0:
>
>     |d⟨L⟩/dt|  ≤  √( ⟨|v|²⟩_t · ⟨|∇L|²⟩_t )  =  √( σ̇_tot(t) · χ_L(t) ),
>
> with  χ_L(t) := T·⟨|∇L|²⟩_t  and  T·σ̇_tot(t) = ⟨|v|²⟩_t.

**Proof.** (i) *Current identity.* d⟨L⟩/dt = ∫L ∂_tρ = −∫L ∇·(ρv) = ∫ρ ∇L·v = ⟨∇L·v⟩
(continuity equation + parts). (ii) *Cauchy–Schwarz* in L²(ρ_t):
|⟨∇L·v⟩| ≤ √(⟨|∇L|²⟩⟨|v|²⟩). (iii) *EP identity.* Ṡ_med + Ṡ_sys
= −(1/T)⟨v·∇U⟩ − ⟨v·∇ln ρ⟩ = −(1/T)⟨v·(∇U + T∇ln ρ)⟩ = +(1/T)⟨|v|²⟩, using
Ṡ_sys = −∫∂_tρ ln ρ = ∫∇·(ρv) ln ρ = −⟨v·∇ln ρ⟩ and Q̇ = −d⟨U⟩/dt|_λ = −⟨v·∇U⟩. Hence
⟨|v|²⟩ = T·σ̇_tot and the claim. ∎

**Which σ̇ it bounds: the TOTAL.** This closes the "which σ̇, which observable, which constants"
gap named in `SIGMA_DOT_INSTRUMENT_2026-07-03.md` §5 item 2: σ̇ = σ̇_tot; observable = any C¹ L (the
loss C for the check; I_H equally); constant = χ_L = T⟨|∇L|²⟩. The proposed Cauchy–Schwarz shape
of `LEARNING_THERMODYNAMICS_2026-07-02.md` §3-T4, (dI_H/dt)² ≤ D·σ̇·⟨‖∇I_H‖²⟩, **is exactly
Theorem B under the dictionary D = T** — the theorem catches up to its own instrument with the
previously unspecified σ̇ now pinned as the total.

*Honesty on novelty [IMPORTED-shape]:* the mathematical form — observable-rate bounded by
√(entropy production × gradient susceptibility) via the mean-velocity Cauchy–Schwarz — is the
standard route of the stochastic-thermodynamic speed-limit literature (Benamou–Brenier/Wasserstein
formulations; Dechant–Sasa-class short-time bounds). What is done here is: derived cleanly for
OUR generator (clamped torus, the instrument's exact conventions), the σ̇ ambiguity settled, the
corpus dictionary wired (§2.4), and the bound CHECKED on the frozen scoping data (§3). No
novelty claim on the inequality's shape.

## 2.3 Corollaries — the measurable forms

**B1 (medium form — what the instrument measures) [PROVEN-PAPER under a named hypothesis].**
σ̇_tot = σ̇_med + Ṡ_sys. Under the **ORDERING hypothesis (ORD): Ṡ_sys ≤ 0** (the ensemble's
Shannon entropy non-increasing — the learning-relevant direction: settling into a more ordered
state after a coupling-increasing update; cf. the instrument's quench validation where
ΔS_sys = −0.4576 < 0 for K: 1→2, `SIGMA_DOT_INSTRUMENT_2026-07-03.md` §2.3):

    |d⟨L⟩/dt| ≤ √( σ̇_med · χ_L ),      σ̇_med = Q̇/T.

In a NESS, Ṡ_sys = 0 and medium = total exactly (the instrument doc's own §1.3 scope).
**Without ORD the medium form is FALSE in general**: at an equilibrium-tilted transient with
ρ = ρ_eq(1 + εφ), v = −Tε∇φ + O(ε²); choose φ with ⟨∇φ·∇U⟩_eq = 0 but ⟨∇φ·∇L⟩_eq ≠ 0 — then
Q̇ = O(ε²) while d⟨L⟩/dt = O(ε): the medium side vanishes at leading order, the loss still
moves. The total form is the theorem; the medium form is a corollary with its hypothesis
written on it. (This is the same warning as the instrument's transient anatomy:
ΔS_med = +0.663 vs ΔS_tot = +0.205 on the validation quench.)

**B2 (integrated span form) [PROVEN-PAPER].** Over a span S at fixed λ (Cauchy–Schwarz in time):

    |⟨L⟩(t₂) − ⟨L⟩(t₁)| ≤ ∫_S |d⟨L⟩/dt| dt ≤ √( ∫_S⟨|v|²⟩dt · ∫_S⟨|∇L|²⟩dt )
                        = √( (Q_S + T·ΔS_sys,S) · X_S ),      X_S := ∫_S ⟨|∇L|²⟩ dt,

and under integrated ORD (ΔS_sys,S ≤ 0):  |Δ⟨L⟩| ≤ √(Q_S · X_S) — heat and gradient
susceptibility, both trajectory-measurable, no density estimate needed. Spans may be chained
across instantaneous parameter quenches: quenches move no θ and (for K-independent L) no ⟨L⟩,
and heat is additive over the constituent fixed-λ stretches.

**B3 (window lemma — for measure-window ledgers) [PROVEN-PAPER].** Let L̄₁, L̄₂ be time-averages
of ⟨L⟩ over two congruent windows of length τ_m whose starts are separated by τ_ep ≥ τ_m. Then

    |L̄₂ − L̄₁| ≤ ∫_S w(u)|d⟨L⟩/du| du ≤ √( ∫_S⟨|v|²⟩du · ∫_S⟨|∇L|²⟩du ),

S = [start of window 1, end of window 2], where the overlap weight w(u) ∈ [0,1] (ramp–plateau–
ramp) is bounded by 1 on both Cauchy–Schwarz factors. *Proof:* write
L̄₂ − L̄₁ = (1/τ_m)∫₀^{τ_m}[⟨L⟩(a+τ_ep+s) − ⟨L⟩(a+s)]ds, expand each difference as the integral
of d⟨L⟩/du over [a+s, a+τ_ep+s], and note each u is covered by a fraction ≤ 1 of the s-range. ∎
This is the exact form the per-epoch check uses (the ledger records window means, not
endpoints), with S = (measure window of epoch e−1) ∪ (full segment of epoch e).

**B4 (cost-specific √-loss speed limit) [PROVEN-PAPER].** For our cost
C = Σ_o(1−cos(θ_o−t_o)): sin²δ = (1−cosδ)(1+cosδ) ≤ 2(1−cosδ) pointwise, so
**|∇C|² ≤ 2C** and ⟨|∇C|²⟩ ≤ 2⟨C⟩. Hence

    |d√⟨C⟩/dt| ≤ √( T·σ̇_tot / 2 ):

the loss can descend at most √(Tσ̇_tot/2) per unit time in √loss units — a speed limit with NO
system-specific constant at all. (The pointwise inequality is verified as invariant SV2 on
every recorded step of the check, §3.)

**B5 (the T = 0 edge — scoping observation 3 resolved) [PROVEN-PAPER].** In the variable
𝒦(t) := T·σ̇_tot(t) = ⟨|v|²⟩ the bound |d⟨L⟩/dt| ≤ √(𝒦·⟨|∇L|²⟩) is **uniform in T down to
T = 0**: as T → 0, v → −∇U and 𝒦 → ⟨|∇U|²⟩ = Q̇, which stays finite — exactly the scoping's
"the T→0 budget variable is Q, not ΔS_med" (`SIGMA_DOT_INSTRUMENT_2026-07-03.md` §3, obs. 3).
At T = 0 the statement degenerates to pointwise Cauchy–Schwarz along the deterministic path:
|dL/dt| = |∇L·θ̇| ≤ √(|∇L|²·|θ̇|²) with |θ̇|² = |∇U|² = Q̇ — UNCONDITIONAL (no ORD needed, no
ensemble needed). This is why the T = 0 arm is the check's hard gate: any violation there is a
discretization or derivation error, with no thermodynamic escape hatch.

**B6 (block-η form) [PROVEN-PAPER].** For any span with Q_S > 0 and ORD:
η_S := −Δ⟨L⟩/Q_S ≤ √(X_S/Q_S). The scoping's efficiency variable η is bounded by the
gradient-susceptibility-to-heat ratio; the best observed block (η = 0.668 at T = 0.01,
`SIGMA_DOT_INSTRUMENT_2026-07-03.md` §3) must clear this — checked in §3.4.

## 2.4 Corpus dictionary and the relaxation budget

- **LT-18 §7.1 is the RHS.** At fixed λ, v = −T∇ln(ρ_t/ρ_eq), so
  ⟨|v|²⟩ = T²∫ρ|∇ln(ρ/ρ_eq)|² and therefore **σ̇_tot = −(d/dt)D_KL(ρ_t‖ρ_eq)** — the KL-
  dissipation identity of `18_entropy_bridge_theorem.md:472-485` (D = T dictionary). The
  instrument doc's §5 anticipated exactly this: "a T4 statement would bound observable-descent
  rates by this dissipation functional." It now does, with equality of the two functionals
  proven above, not assumed.
- **Relaxation budget corollary.** Integrating: ∫_S T σ̇_tot dt = T·[D_KL(t₁) − D_KL(t₂)] ≤
  T·D_KL(ρ_{t₁}‖ρ_eq), so per settle |Δ⟨L⟩| ≤ √(T·D_KL(start) · X_S): total loss motion per
  settle is budgeted by the initial KL to equilibrium. With LT-18 §7.3's exponential KL decay
  this also bounds loss motion in the measurement window by the settling defect — the same
  quantity Lemma A2's b_mix controls. The two halves of this document meet here.
- **Benamou–Brenier remark.** ⟨|v|²⟩ ≥ |Ẇ₂|² (the continuity-equation velocity majorizes the
  Wasserstein metric speed), giving the Lipschitz-observable variant
  |d⟨L⟩/dt| ≤ Lip(L)·|Ẇ₂|. Neither form dominates the other (ours averages the gradient under
  ρ_t; BB optimizes the velocity field); ours is the one whose both sides the instrument can
  estimate.

## 2.5 What Theorem B does NOT close (named, unchanged)

1. **Ṡ_sys estimator** — still missing (instrument gap, medium half only closed); without it
   the TOTAL form is checkable only where ORD or NESS reasoning applies, and ORD itself is not
   directly measurable at trajectory level. [FRONTIER]
2. **The stochastic estimator certification** (Appendix C item 2) — Lemma A2's constants.
3. **The toy→engine bridge** — heterogeneous ω, substep budgets, off-equilibrium operation
   (`EP_KURAMOTO_2026-07-02.md` §4 items 1, 3, 7–8) — untouched here.
4. **T3 disambiguation** (Fisher information of the estimator vs D) — separate item, not this
   document.

---

# PART 3 — THE EMPIRICAL CHECK [EMPIRICAL]

*Artifacts: `speed_limit_check.py` → `speed_limit_results.json` (committed run: 1,178.5 s;
6/7 pre-set gates PASS; script exit 1 by the SV4 conservative screen, adjudicated below) and
`speed_limit_probe_t0001.py` → `speed_limit_probe_t0001.json` (the pre-committed
investigation of the one screen flag: 82.6 s, exit 0, adjudication PROXY-ARTIFACT). Every
number below is from those two committed runs.*

## 3.1 Design: instrumenting the frozen data, not re-rolling it

The existing `sigma_dot_results.json` scoping ledger has per-epoch loss and heat but NOT the
gradient-susceptibility factor X = ∫⟨|∇_θL|²⟩dt (its `gnorm2` is |ĝ|² — the K-space EP
estimate, a different object). So the check re-runs `sigma_dot_instrument.train_arm` with
IDENTICAL seeds (1000+i) and IDENTICAL rng draw order, adding recorders that consume no
randomness: X over full segment and measure window, heat over the measure window, endpoint
cost, ∫C dt (for the SV2 invariant), half-window cost means (a fluctuation proxy). **Anchor
verdict SV1: all 8 stored ledger arrays × 7 arms — 8,400/8,400 floats — are reproduced
bit-exactly (max relative difference 0.0)**, so the new recorders describe THE EXISTING frozen
trajectories, and the check is genuinely against the existing scoping data, not a re-roll.
SV2 (the pointwise |∇C|² ≤ 2C invariant behind Cor. B4) holds on every recorded step of every
arm (max margin −7.2×10⁻⁴, i.e. strictly inside).

Two supplementary ENSEMBLE arms (new runs, labeled so) address the proxy gap: the theorem's
⟨·⟩ is an ensemble average, but the scoping arms are single-trajectory-per-pattern (time
averages as ergodic proxies). A closed-loop EP training run with M = 24 clones per pattern
(T ∈ {0.01, 0.3}, 50 epochs) generates a K schedule; an OPEN-LOOP fresh-seed ensemble then
replays that frozen schedule, giving true ensemble means on both sides of the bound with
per-cell standard errors.

## 3.2 The hard gate: T = 0 exact form (SV3 — PASS)

Per epoch e ≥ 1 and pattern p: |C_end[e] − C_end[e−1]| ≤ √(Q_full[e]·X_full[e]) (span =
exactly segment e; the K-quench moves nothing, Cor. B5's unconditional form). Result: **894
cells checked, max ratio LHS/RHS = 0.460, zero violations** (the 1.05 discretization-headroom
gate was never approached). The max-ratio cell is epoch 17, pattern 2 (LHS 0.804 vs RHS
1.747) — the deterministic arm comes within 2.2× of saturating the bound during its steepest
early descent. The derivation survives the one test with no thermodynamic escape hatch.

## 3.3 Medium-form window checks at all seven temperatures (SV4 — screen fired, adjudicated)

Cor. B3's span form, batch (P = 6 patterns pooled) and per-pattern:
|L̄[e] − L̄[e−1]| ≤ (1/P)√(max(Q_span,0)·X_span), Q_span = measure-window heat of e−1 + full
segment heat of e (medium form: the T·ΔS_sys term dropped; spans with Q_span ≤ 0 are N/A —
the medium form is inapplicable there by its own hypothesis). Per-arm results (149 epoch-pairs
per arm):

| T | batch hold / viol / N/A | batch max ratio | per-pattern hold / viol / N/A | pat. max ratio |
|---|---|---|---|---|
| 0     | 149 / 0 / 0  | 0.170 | 894 / 0 / 0    | 0.352 |
| 0.001 | 137 / 0 / 12 | 0.230 | 658 / 1 / 235  | 1.579 |
| 0.003 | 109 / 0 / 40 | 0.397 | 570 / 1 / 323  | 1.148 |
| 0.01  | 109 / 0 / 40 | 0.204 | 564 / 0 / 330  | 0.902 |
| 0.03  | 99 / 0 / 50  | 0.188 | 497 / 0 / 397  | 0.668 |
| 0.1   | 86 / 0 / 63  | 0.200 | 463 / 0 / 431  | 0.713 |
| 0.3   | 89 / 0 / 60  | 0.215 | 457 / 1 / 436  | 1.875 |

**Batch level: zero violations anywhere** (778 testable epoch-pairs; max ratio 0.397 — ≥ 2.5×
margin at every temperature). The N/A count grows with T: at equilibrated epochs the span heat
fluctuates around zero, so more spans fail the medium form's Q > 0 applicability condition —
at T = 0 there are none (deterministic heat is nonnegative).

**Per-pattern level: 3 violations out of 4,106 testable cells** (0.07%), all single-epoch,
single-pattern, ratio ≤ 1.9. Two (T = 0.003 e30 p1, ratio 1.15; T = 0.3 e102 p1, ratio 1.87)
fall within 3× the half-window fluctuation proxy — realization noise. One — **T = 0.001,
epoch 14, pattern 2 (LHS 0.1021, RHS 0.0647, ratio 1.58)** — exceeded the crude proxy, so the
SV4 screen FAILED the run by design ("a violation = discretization or derivation error,
investigate before reporting"). The investigation:

**The probe (`speed_limit_probe_t0001.py`, committed, exit 0).** The theorem is an ensemble
statement; the flagged number substitutes ONE realization on both sides. Adjudication rule,
pre-stated in the probe header: replay the frozen arm's exact K schedule (bit-exact prefix,
seed 1001) under a fresh-noise M = 64 open-loop ensemble; if the ensemble bound holds at the
flagged cell the flag is a proxy artifact; if it violates, it is a real error — at T = 0.001
the T·ΔS_sys escape is unavailable (rescuing LHS ≈ 0.1 against Q ≈ 10⁻⁴ would need
ΔS_sys ≈ 10² nats in one epoch, impossible for a 14-dimensional free torus). Result:

- Ensemble window form at the flagged cell: LHS 0.0748 vs RHS 0.3668 — **ratio 0.204, holds
  with 4.9× margin.** Whole probe: 109 endpoint cells hold, 0 violations, 5 N/A (none carrying
  signal beyond 3 SE).
- Why the realization flagged: (i) its window-loss step (−0.1021) is a ~1-clone-sd excursion
  (per-clone distribution: mean −0.0748, sd 0.0271); (ii) its realization span heat was
  8.2×10⁻⁵ — 32× below the ensemble mean 2.6×10⁻³. One realization put a fluctuation
  excursion on the LHS and a near-zero realization heat on the RHS simultaneously — a failure
  mode of the proxy, not of the inequality, which never claimed to bound single realizations.

**Adjudication: PROXY-ARTIFACT. Theorem B and its corollaries stand; the screen did exactly
its job.** (It also exposes the half-window noise proxy as an underestimator of between-epoch
realization fluctuation — soft-mode excursions with relaxation time comparable to the window
length decorrelate between epochs but average out within them; per-clone between-epoch sd
0.027 vs within-window proxy ≈ 0.011.)

## 3.4 The block corollary and the 0.668 block (SV5 — PASS)

Cor. B6 on the scoping's own 10-epoch blocks: **all 98 blocks (7 arms × 14) hold.** The
scoping's best block — T = 0.01, epochs [130,140], stored η = −ΔL/Q_tot = 0.668
(`SIGMA_DOT_INSTRUMENT_2026-07-03.md` §3) — clears the theorem by a wide margin: |ΔL̄| =
0.2715 vs bound 5.812 (ratio 0.047); in the η-form, 0.668 ≤ RHS/Q_tot = 14.30 — a 21×
clearance. (The stored η divides by TOTAL heat including both nudged replicas; the theorem's
constraint runs on free-segment span heat and the √(Q·X) shape, so the two numbers answer
different questions — the check confirms they are consistent, not competing.) The tightest
block anywhere is T = 0, epochs [20,30], ratio 0.100.

## 3.5 Ensemble arms — the ⟨·⟩ made real (SV6 — PASS)

Open-loop ensembles (M = 24 clones per pattern, frozen K schedule from a closed-loop generator
arm, fresh noise; 50 epochs): per-epoch endpoint check
|⟨C⟩_M[e] − ⟨C⟩_M[e−1]| ≤ √(max(Q̄[e],0)·X̄[e]) per pattern, with 3-SE attribution.

- **T = 0.01** (closed-loop loss 4.626 → 2.953): 175 cells hold / 1 violation / 118 N/A. The
  one violation (e36 p1: LHS 0.1022 vs RHS 0.0337) has excess 0.068 < 3 SE = 0.084 —
  statistically indistinguishable from its bound at M = 24. All 30 endpoint blocks hold (max
  block ratio 0.354).
- **T = 0.3** (closed-loop loss 4.482 → 2.760): 150 hold / 1 violation / 143 N/A; the
  violation (e3 p2, ratio 1.013) has excess 0.003 against 3 SE = 0.444. All 30 blocks hold
  (max block ratio 0.456).

**Zero violations beyond 3 SE.** The N/A fractions are large here (ensemble-mean heat
fluctuates around zero at equilibrated epochs, and by late epochs the arms are
near-stationary); block-level checks — where the signal is 10× the per-epoch noise — hold
everywhere with ≥ 2× margin. A violation beyond 3 SE with Q̄ > 0 would have forced the
ORD-vs-error investigation; none occurred.

## 3.6 Honest scope of the check

1. **Toy scale, one instance** — the ep_toy seed-0 task, N = 20, inherited from the whole
   ep_kuramoto line; nothing engine-scale.
2. **Single-trajectory proxy at the main arms**: the scoping arms' time averages stand in for
   ⟨·⟩. This bit exactly once in 4,106 testable cells (§3.3) and the ensemble probe resolved it; but it
   means per-pattern ratios near 1 at the main arms measure realization fluctuation as much as
   bound tightness. The ensemble arms close the gap only at two temperatures, M = 24 (probe:
   one cell at T = 0.001, M = 64).
3. **The medium form's N/A spans are untestable, not confirmed**: 2,152 of 6,258 per-pattern
   spans had Q_span ≤ 0, where the medium form is inapplicable and the total form would need
   the still-missing Ṡ_sys estimator (§2.5). The clean sheet on testable spans does not
   certify those; the probe at least confirms (at its 5 N/A cells) that no loss signal beyond
   3 SE hides there.
4. **Tightness was not measured**: max testable ratios 0.46 (T = 0 exact), 0.40 (batch),
   0.90 (per-pattern) — this is a CHECK (consistency, sign, scale), not a saturation
   experiment. A protocol engineered to approach equality (quasi-static driving) is the
   natural follow-up if tightness ever matters.
5. **Discretization**: X is accumulated at post-update points (O(dt) convention), heat by the
   instrument's midpoint rule; the T = 0 gate carried 5% headroom for this, unused (max 0.460).
6. **ORD is untested** — no Ṡ_sys estimator exists (unchanged frontier); the check never
   needed the escape hatch on testable spans, which is evidence the medium form is usable in
   the learning regime, not a confirmation of ORD itself.

---

## 4. Status ledger

| Claim | Label |
|---|---|
| Lemma A1: ∇²F̄ = (1/T²)κ₃, Λ ≤ 2P‖L‖∞/T² | PROVEN-PAPER (+ numeric verification 4.4×10⁻⁵) |
| Lemma A2: bias b = c₂λ² + O(e^{−αTt_s}/λ) | DERIVED (constants carried: LSI = LT-18 §7.3 CANON-sketch; stochastic certification = Appendix C item 2, open) |
| Theorem A(i): per-step descent of F̄ in expectation, explicit floor 6b² + 2Λησ² | PROVEN-PAPER, conditional on A1–A8 |
| Theorem A(ii): O(ε) tracking of K̇ = −∇F̄, a.s. convergence | THEOREM-STATED + PROOF-SKETCH (Borkar template; Markov-noise citation to pin; full SA proof deferred) |
| Hypothesis QS + four break modes | NAMED HYPOTHESIS (as tasked) |
| Theorem B: \|d⟨L⟩/dt\| ≤ √(σ̇_tot·χ_L), σ̇ = TOTAL | PROVEN-PAPER (modulo stated standard regularity); shape IMPORTED from stochastic-thermodynamics speed-limit literature |
| Cor. B1 medium form under ORD; false in general (counterexample) | PROVEN-PAPER under named hypothesis |
| Cor. B2–B3 integrated/window forms | PROVEN-PAPER |
| Cor. B4 √-loss limit √(Tσ̇/2), constant-free | PROVEN-PAPER |
| Cor. B5 T = 0 uniformity in Tσ̇ (scoping obs. 3 resolved) | PROVEN-PAPER |
| SV1 bit-exact reconstruction of the frozen scoping arms (8,400/8,400 floats) | EMPIRICAL (PASS, max rel diff 0.0) |
| SV2 invariant \|∇C\|² ≤ 2C on every recorded step | EMPIRICAL (PASS, all arms) |
| SV3 T = 0 exact form: 894 cells, max ratio 0.460, 0 violations | EMPIRICAL (PASS — the derivation's hard gate) |
| SV4 medium window form: batch 0 violations at all 7 T; per-pattern 3/4,106, screen fired on 1 | EMPIRICAL (screen FAIL by design → adjudicated PROXY-ARTIFACT by the committed M = 64 ensemble probe: ensemble ratio 0.204 at the flagged cell, probe exit 0) |
| SV5 block corollary: 98/98 blocks, 0.668-block ratio 0.047 (η-form clearance 21×) | EMPIRICAL (PASS) |
| SV6 ensemble arms: 0 violations beyond 3 SE (M = 24, T ∈ {0.01, 0.3}) | EMPIRICAL (PASS) |
| Ṡ_sys estimator; stochastic estimator certification; engine bridge | FRONTIER (named, unchanged) |

---

*Discipline note. Sources read this session with file:line for every load-bearing citation:
`EP_GAP_LEDGER_2026-07-03.md` (:23-43, :47-62, :92-107, :110-119, :241-245) ·
`SIGMA_DOT_INSTRUMENT_2026-07-03.md` (§1.1-1.4, §2.3, §3, §5) ·
`UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md` (§1.2, §2.3 T-PD H1–H6, §6 G3–G5) ·
`LEARNING_THERMODYNAMICS_2026-07-02.md` (§3-T4) · `EP_BOUNDS_2026-07-03.md` (§1.3, §1.5, §2) ·
`EP_KURAMOTO_2026-07-02.md` (§2.1-2.2) · `18_entropy_bridge_theorem.md` (:114-122, :472-533) ·
`FiniteTempEP.lean` (:103, :150, :206) · `HellmannFeynman.lean` (:46, :79) · `ep_toy.py`
(:58-69, :107-124) · `sigma_dot_instrument.py` (:192-229, :478-547). Numbers run this session:
the κ₃ Hessian identity (rel err 4.4×10⁻⁵), the descent-lemma constants (sympy, exact), and
everything in `speed_limit_results.json` (committed run, 1,178.5 s, exit 1 by the SV4 screen)
+ `speed_limit_probe_t0001.json` (committed probe, 82.6 s, exit 0). The two theorem-side
carried items are flagged inline: LT-18 §7.3's LSI (CANON-sketch) and the Markov-noise SA
citation (to pin before proof work). This document updates nothing else; ledger/tracker lines
belong to the orchestrator.*
