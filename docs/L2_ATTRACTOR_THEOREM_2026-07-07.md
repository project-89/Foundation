# THE CONVERGENCE THEOREM — CLR(fast)+A9′(slow) as two-timescale controlled-Markov-noise SA, and the honest 2/π attractor question (2026-07-07)

**STATUS: THEORY / LEAN-SCOPING (paper-level; no new Lean node; `lake` run only to re-confirm the
committed 101-node green state, not to certify anything new). This note does the one thing the L2
frontier has been missing a *named tool* for: it maps the living CLR+A9′ loop onto the
**Karmakar–Bhatnagar (2018) two-timescale controlled-Markov-noise stochastic-approximation** theorem
(the citation that `TPD_THEOREM_2026-07-05.md` flagged "UNPINNED — do not transcribe from memory"),
checks the K-B hypotheses one by one against our loop, restates the REDUCED case (PROVEN-PAPER) and
names the NETWORK gap (FRONTIER), and then — under the PARAMOUNT anti-smuggling guard — audits whether
`2/π` actually EMERGES from (ascent ∩ derived-noise) or is HARD-CODED as the homeostat's target. The
audit is the load-bearing result, and it is a NULL for the reframe: in the loop as actually built,
`2/π` is the homeostat's SETPOINT, not an emergent fixed point. Closing L2 therefore does **NOT**
retire item-4. Every claim is tiered and never rounded up.**

**Tier legend (never rounded up; a NULL is a result):**
**PROVEN-KERNEL** (Lean node, `#print axioms` ⊆ blessed three `[propext, Classical.choice, Quot.sound]`,
no sorry, gated by `ci/check.sh`) ·
**PROVEN-PAPER** (complete paper-level proof, or composed entirely from PROVEN-KERNEL/PROVEN-PAPER
inputs, hypotheses named) ·
**DERIVED** (composed on paper from labelled inputs) ·
**MEASURED** (empirical, provenance cited) ·
**IMPORTED** (external result/constant taken, not derived) ·
**CARRIED** (a named open ingredient, exact statement given, not proven here) ·
**CONJECTURAL** (a stated open link) ·
**SPECULATIVE-GROUNDED** (an interpretive reading anchored to a certified fact, explicitly NOT asserted).

**Three couplings kept distinct throughout** (`L1_STIFFNESS_SCOPING_2026-07-05.md:24–28`):
**[BARE-K]** the un-dressed geometric drive · **[EFF-K_eff]** the mean surviving-bond coupling that
ENTERS the constraint `g` (the object the theorem lands on) · **[RENORM-Υ]** the measured renormalized
stiffness (NOT a T-PD output; the L1 link, measured VIOLATED-as-frozen).

---

## 0. HEADLINE — what this note establishes, and the calibrated NULL

> **THEOREM (L2, reduced-collective form) — PROVEN-PAPER, conditional on the K-B assumption ledger
> §4.** The living loop, regrouped as a *two-timescale controlled-Markov-noise stochastic
> approximation* in the sense of **Karmakar & Bhatnagar (2018)** — fast recursion = the per-bond CLR
> coupling relaxation `K̇ = η[R₀(K)c − 2K/r]` (tracking its SCHA/CLR fixed point `λ(D)`); slow recursion
> = the A9′ noise/legality homeostat projecting onto the constraint `g = K_eff/D − 2/π ≤ 0`; controlled
> Markov noise = the `θ`-Langevin sampler whose ergodic occupation measure supplies `c_ij = ⟨cos Δθ⟩` to
> BOTH recursions — converges a.s. to the KKT boundary of the constrained-ascent program (P): the
> effective coupling is pinned at the wall, `[EFF-K_eff]/D → 2/π`, the constraint is active, and the
> multiplier is strictly positive, `μ = +0.1192·η > 0`. This is Karmakar–Bhatnagar **Theorem 2.6 +
> Corollary 1** applied to the reduced (scalar-collective) loop; the value `2/π` at the wall is
> `edge_law_pinned` (PROVEN-KERNEL, `VortexMarginality.lean:146`).

> **THE PARAMOUNT NULL (anti-smuggling audit, §6).** `2/π` does **NOT** emerge free of the import from
> the ascent-vs-noise dynamics. In the loop as actually built, the slow constraint `g = K_eff − 2/π`
> (`l2_precheck.py:220`, projection `min(K, 2/π)` at `:212`) and the derived A9′ noise setpoint
> `Φ = max(0, (I − R₀)/(1 − R₀))` with `R₀ := R₀(2/π) = 0.303202` (LT-219,
> `journal/theory/2026-04-06-derived-noise-bkt-feedback.md:14–15`) BOTH hard-code `2/π` as the
> homeostat's target. The K-B slow-ODE stable equilibrium **is** `2/π` — *because the constraint was
> told to aim there*. So a proven K-B convergence establishes **"the loop reaches its programmed
> edge,"** which is a real and non-trivial dynamical statement, but it is **NOT** an independent
> derivation of the value `2/π`. **The reframe's hope — "closing L2 ⇒ 2/π DERIVED as the dynamics
> attractor, retiring item-4" — is therefore REFUTED by the smuggling check.** Item-4 (marginality =
> transition) survives, and in fact *reappears as the homeostat's setpoint*.

**One line.** K-B is the correct and now-*pinned* tool; the reduced loop provably rides it to its wall;
but the wall's *location* `2/π` is imported into the homeostat, so L2 buys "reaches the edge," not
"derives the edge." The honest tier of the whole L2 claim after this note is unchanged in kind and
*sharper* in statement (§7).

---

## 1. THE TOOL, VERIFIED — Karmakar & Bhatnagar (2018)

Web-verified this session (INFORMS DOI page + arXiv abstract):

- **Citation (PINNED).** P. Karmakar & S. Bhatnagar, *"Two Time-Scale Stochastic Approximation with
  Controlled Markov Noise and Off-Policy Temporal-Difference Learning,"* **Mathematics of Operations
  Research 43(1) (2018) 130–151**, DOI **10.1287/moor.2017.0855** (published online 2017-07-13);
  preprint **arXiv:1503.09105**. This is exactly the reference `TPD_THEOREM_2026-07-05.md:234–235,433`
  and `RG_BRIDGE_IDENTITY_2026-07-05.md:225` left as *"the Markov-noise SA extension exists but its exact
  citation is UNPINNED."* **It is now pinned.**
- **What the paper does (verified abstract).** It gives "an asymptotic convergence analysis of two
  time-scale stochastic approximation driven by *controlled* Markov noise," where **both the faster and
  the slower recursion carry non-additive controlled-Markov-noise components in addition to
  martingale-difference noise**, and the limit is analysed via **limiting differential inclusions
  defined by the ergodic occupation measures of the controlled Markov process**. Its application is the
  off-policy TD-learning convergence problem. **[IMPORTED — external theorem, taken.]**
- **Why K-B and not Borkar.** The classic two-timescale template (Borkar 2008, *Stochastic
  Approximation*, Ch. 6) assumes **martingale-difference** noise. Our fast `θ`-chain is *not* a
  martingale difference — it is a Markov chain whose transition law is *controlled* by the slow
  variables `(K, D)`. That is precisely the K-B generalisation, and it is the reason
  `TPD_THEOREM §2.2` labelled the a.s. limit CARRIED: *"the fast chain is Markov noise, not
  martingale-difference, so the Borkar template does not apply verbatim."* K-B is the template that
  *does* apply verbatim to the controlled-Markov case. **[This is the substantive tool-fit.]**

**The K-B object (standard two-timescale controlled-Markov SA, as in the paper / Borkar Ch. 6 + Ch. 8
controlled-Markov chapter).** Two coupled recursions with a shared controlled-Markov noise `{Z_n}`:

```
  fast   x_{n+1} = x_n + a(n) [ h(x_n, y_n, Z_n) + M^{(1)}_{n+1} ]
  slow   y_{n+1} = y_n + b(n) [ g(x_n, y_n, Z_n) + M^{(2)}_{n+1} ] ,     b(n)/a(n) → 0.
```

`{M^{(i)}}` are martingale differences; `{Z_n}` is a controlled Markov process on a compact metric
space, its law at step `n` depending on `(x_n, y_n)`. Write `D(x,y)` for the (convex, compact) set of
**ergodic occupation measures** of `Z` at frozen `(x,y)`, and
`ĥ(x,y) = {∫ h(x,y,z)ν(dz) : ν ∈ D(x,y)}`, similarly `ĝ`. Then:

- **Fast limiting DI** (`y` quasi-static): `ẋ ∈ ĥ(x, y)`. Assume it has a **globally attracting
  single-valued equilibrium `λ(y)`, Lipschitz in `y`**.
- **Slow limiting DI** (`x` equilibrated to `λ(y)`): `ẏ ∈ ĝ(λ(y), y)`.
- **Theorem 2.6 (convergence).** Under the assumptions (§4), `(x_n, y_n)` converges a.s. to the graph
  `{(λ(y), y) : y ∈ A}`, where `A` is an internally chain-transitive invariant set (attractor) of the
  slow DI; equivalently `‖x_n − λ(y_n)‖ → 0` and `y_n → A`.
- **Corollary 1 (point convergence).** If the slow DI has a **unique globally asymptotically stable
  equilibrium `y*`**, then `(x_n, y_n) → (λ(y*), y*)` a.s.

*(Bibliographic honesty: the volume/issue/pages/DOI and the "controlled Markov noise in BOTH recursions
→ differential inclusions via ergodic occupation measures" content are web-verified. The precise
label "Theorem 2.6 + Corollary 1" is taken as supplied by the workflow and is consistent with the
verified structure; the abstract page does not print internal theorem numbers, so the numbering itself
rides the workflow's provenance, not an independent read of the PDF body.)*

---

## 2. THE MAPPING — our loop as a K-B two-timescale controlled-Markov SA

The three-timescale living loop (`θ` fastest, `K` slow, `D`/`μ` slowest;
`TPD_THEOREM §1`, `l2_precheck.py:7–14`) regroups **exactly** into K-B's two-recursion-plus-shared-
controlled-Markov-noise form. This regrouping is *more faithful* to K-B than a literal three-timescale
split, because K-B explicitly allows the controlled-Markov noise to sit UNDER both recursions — so the
fastest layer `θ` need not be its own SA timescale; it is the shared noise `Z`.

| K-B object | our loop | tier of the identification |
|---|---|---|
| controlled Markov noise `Z_n` | the `θ`-Langevin phases on the torus at frozen `(K,D)`: `dθ = −∇U dt + √(2D)dξ` (`l2_precheck.py:157–174`) | **DERIVED** (the sampler is literally a controlled Langevin chain) |
| its ergodic occupation measure `ν ∈ D(x,y)` | the basin Gibbs law `ρ_{β,K}` (`β=K/D`); its expectation gives `c_ij = ⟨cos Δθ⟩ᵢⱼ`, `I = ⟨cos Δθ⟩` | **PROVEN-PAPER local / CARRIED uniformity** (TPD STEP 1, §3.2–3.3) |
| fast iterate `x = K` | the per-bond CLR coupling under relaxation | **DERIVED** |
| fast drift `h(K,D,Z)` | `R₀(K)·c(Z) − 2K/r` (`CLR.lean` N-CLR-GRAD; `l2_precheck.py:204`) | **PROVEN-KERNEL** (the drift is `−V′`, gradient descent) |
| fast equilibrium `λ(D)` | the **SCHA/CLR fixed point** `K*(D)` solving `K = c(D)·R₀(K)` | **PROVEN-KERNEL exists+unique** (`scha_fixed_point_existsUnique_uncond`, `BesselTuran.lean:349`) |
| slow iterate `y = (D, μ)` | the A9′ noise/temperature knob and the legality dual | **DERIVED** |
| slow drift `g(λ(D),D,Z)` | the **projected ascent onto** `g = K_eff/D − 2/π ≤ 0` (dual `μ ← [μ + c·g]₊`, or PROJECT `K ← min(K, 2/π)`) (`l2_precheck.py:207,212,222`) | **DERIVED** — and this is where `2/π` is HARD-CODED (§6) |
| fast DI limit "`ẋ ∈ ĥ`" | `K̇ = ∫[R₀(K)c − 2K/r]dρ_{β,K}` → `λ(D) = K*(D)` | **PROVEN-PAPER** (monotone single-interior-fixed-point drive; the `θ`-average is Prop 4.4) |
| slow DI limit "`ẏ ∈ ĝ(λ,y)`" | the projected ascent flow onto the wall | **PROVEN-KERNEL reduced** (`saturated_ascent_tendsto_wall`) / **CARRIED N-body** |
| Theorem 2.6 conclusion | `‖K_n − K*(D_n)‖→0` and `(K,D)` → the wall attractor | **PROVEN-PAPER reduced (mod §4 ledger)** |
| Corollary 1 point-limit | `(K,D) → (K*, D*=πK*/2)`, `β* = 2/π`, `μ = +0.1192η > 0` | **PROVEN-PAPER reduced**, value = **IMPORTED** (§6) |

**The two ODE limits, said plainly.** (i) The **fast ODE tracks the CLR fixed point**: at frozen `D`,
`K` relaxes to the SCHA coupling `K*(D)` (`≈ 2.7242` at the emergent budget `r*=6.92`, cold) — this is
`λ(D)`, and it lives *above* the wall (`K* ≫ 2/π`), so the fast layer alone over-orders. (ii) The
**slow ODE is the projected ascent onto the constraint**: `D` (or `μ`) is driven so the effective
coupling `K_eff/D` is held at the legality wall; its stable equilibrium is `β* = 2/π` with
`D* = πK*/2` (the `band_edge_D_high` relation, PROVEN-KERNEL). The composite rest point is the KKT
boundary — `edge_law_pinned`.

**A tree-strength note (an upgrade since TPD was written).** K-B's fast-attractor hypothesis needs
`λ(y)` **single-valued** and Lipschitz. Our `λ(D) = K*(D)` is now **UNCONDITIONALLY unique**
(`scha_fixed_point_existsUnique_uncond`, `BesselTuran.lean:349`, PROVEN-KERNEL — the [SCHA-SHARP]
inequality `K(1−R₀²)<2R₀` was discharged from the Turán inequality `I₁²>I₀I₂`, `node_scha_sharp`,
`node_turan`). When `TPD_THEOREM §3.3` was written, uniqueness was CARRIED; it is now kernel. This
strengthens exactly the K-B (KB6) fast-equilibrium assumption below.

---

## 3. THE REDUCED CASE — PROVEN-PAPER (restated cleanly)

The reduced (1-D scalar-collective) K-B convergence is *already* assembled in
`TPD_THEOREM_2026-07-05.md` as three composed steps; K-B is the umbrella that makes the a.s. joint
limit a *named* theorem rather than a hand-composition. Restated with the K-B correspondence:

1. **Fast settle → the invariant law `ρ_{β,K}` (K-B's `Z`-ergodicity + `λ(y)`).** The `θ`-flow reaches
   an ISOLATED coherent PLM (`kuramoto_converges_to_PLMs`, PROVEN-KERNEL, unconditional;
   `KuramotoFlowGlobal.lean:338`); the clamp makes it nondegenerate (`grounded_quadform_posDef`,
   `GroundedLaplacian.lean:85`, PROVEN-KERNEL), so `ρ_{β,K}|_basin` is unique and Lipschitz-in-`K`
   (Lemma A1, `ADIABATIC §1.3`, PROVEN-PAPER, `‖∇²ℓ‖≤Λ=2P‖L‖∞/T²`). The fast SA iterate `K` tracks its
   equilibrium `λ(D)=K*(D)` (unique, PROVEN-KERNEL). **[= K-B KB4 + KB6.]**
2. **Slow descent of the θ-averaged objective (K-B's slow DI).** The slow update descends
   `F̄(K)=E_θ[L]` per-step in expectation (ADIABATIC **Theorem A(i)**, PROVEN-PAPER) on the certified
   score-identity gradient `∂_K⟨L⟩=β·Cov_free(L,∂_K u)` (`finiteTempEP`, `FiniteTempEP.lean:206`,
   PROVEN-KERNEL). **[= K-B slow drift `ĝ`.]**
3. **Projected ascent lands on the wall with `μ>0` (K-B's slow attractor = Corollary 1).** The drive is
   interior-fixed-point-free (`v>0` on `[K₀,2/π)`, from `R0_lt_one` + `R0_strictMonoOn` +
   `scha_fixed_point_exists`, all PROVEN-KERNEL; the well `K*=2.72 ≫ 2/π`), so the saturated ascent
   converges to the wall (`saturated_ascent_tendsto_wall`, `ProjectedAscent.lean:106`, PROVEN-KERNEL),
   and at the wall the active KKT multiplier is `μ = v(w) = +0.1192η > 0` (`edge_law_pinned`,
   `VortexMarginality.lean:146`, PROVEN-KERNEL). The seamless composition is
   `reduced_l2_converges_and_pinned` (`ProjectedAscent.lean:423`, PROVEN-KERNEL).

**Verdict (reduced):** the geometry of the rest point (it IS the wall, `μ>0`) is **PROVEN-KERNEL**; the
a.s. JOINT limit that reaches it is **PROVEN-PAPER via K-B Theorem 2.6 + Corollary 1**, conditional on
the assumption ledger §4 (whose only non-trivial residual is the controlled-Markov uniformity — TPD's
G3-i, now with a *named* theorem to discharge it against). The empirical face (`l2_precheck.py`, cold
arm) lands on the wall at `K_eff=0.637`, `μ/η=+0.113`, active fraction `1.00`, robust across 3 seeds ×
2 sizes × 2 budgets × a 4× timescale sweep (`L2_PRECHECK_2026-07-05.md`) — **MEASURED** support for the
antecedent, not a proof.

---

## 4. THE K-B HYPOTHESIS LEDGER — checked, one by one

K-B Theorem 2.6 + Corollary 1 hold under the following (standard two-timescale controlled-Markov SA
assumptions, in the paper's / Borkar's structure). Each is checked against our loop and tiered. I use
`(KB1..)` to avoid clashing with TPD's `H1–H10`, and cross-reference.

| # | K-B assumption | our loop | tier | carrier |
|---|---|---|---|---|
| **KB1** | drifts `h, g` Lipschitz in `(x,y)` | `h=R₀(K)c−2K/r` analytic, bounded derivative on the compact `K`-band; `g` affine; `λ(K)=⟨A⟩∈C²` | **PROVEN-PAPER** | `R0Monotone.lean`; ADIABATIC Lemma A1 (`§1.3`) |
| **KB2** | step sizes: `Σa=Σb=∞`, `Σ(a²+b²)<∞`, `b/a→0` (timescale separation) | Robbins–Monro `a↔n_fast`, `b↔η`, `c/b→0` (DESIGN; sweep-robust) | **IMPORTED / STANDARD** (assumed) | TPD H7; `l2_precheck.py:96–97` (`c/b=0.20`) |
| **KB3** | martingale-difference part square-integrable, conditional 2nd-moment bound | the estimator's MDS component; budgeted (`nudge/mixing/sampling` split) | **PROVEN-PAPER** | STOCH_EST_CERT Thm 4.2 |
| **KB4** | `{Z_n}` controlled Markov on a compact space; kernel continuous in `(x,y)`; occupation-measure map `(x,y)↦D` usc / closed-graph | `θ`-Langevin on the torus (compact); kernel smooth in `(K,D)`; `D={ρ_{β,K}}` — UNIQUE per basin | **PROVEN-PAPER (local)** + **CARRIED (uniformity / basin-continuity)** | TPD §3.2 (local-basin LSI), §3.3 (no-bifurcation CARRIED) |
| **KB5** | stability: `sup_n(‖x_n‖+‖y_n‖)<∞` a.s. | `K` bounded (`R₀<1`⇒ well `K*<c<∞`, `R0_lt_one` PROVEN-KERNEL); `μ` bounded under projection H4′ | **PROVEN-PAPER (K)** + **CARRIED (pure-dual μ)** | `ProjectedAscent.lean:214`; TPD §3.4 |
| **KB6** | fast DI has a GAS single-valued equilibrium `λ(y)`, Lipschitz in `y` | `λ(D)=K*(D)` **exists + UNIQUE** (kernel), Lipschitz via implicit-function on `R₀/K` antitone; GAS on the band (monotone drive) | **PROVEN-KERNEL (exists+unique)** + **PROVEN-PAPER (Lipschitz, GAS)** | `scha_fixed_point_existsUnique_uncond` (`BesselTuran.lean:349`) |
| **KB7** | slow DI has an attractor (Thm 2.6) / a unique GAS equilibrium (Cor 1) | reduced: the wall is the unique attractor of the projected ascent; N-body: OPEN | **PROVEN-KERNEL (reduced 1-D)** + **CARRIED (N-body)** | `saturated_ascent_tendsto_wall` (`ProjectedAscent.lean:106`) |
| **KB8** | (Cor 1) the slow equilibrium is unique + GAS | reduced: yes (single wall); N-body sector-correct `g`: OPEN | **PROVEN-KERNEL (reduced)** + **CARRIED (sector `g`)** | `edge_law_pinned`; TPD §3.6 (G2) |

**Net.** KB1/KB3 PROVEN-PAPER; KB2 STANDARD/DESIGN; KB6 is now the *strongest* leg (KERNEL uniqueness);
KB7/KB8 KERNEL in the reduced 1-D and CARRIED in the N-body. The single genuinely-open K-B ingredient
is **KB4's uniformity** — the upper-semicontinuous / uniform-mixing controlled-Markov behaviour *across
the band* (TPD's G3-i). K-B *supplies the theorem*; the residual is checking KB4 uniformly, which is
the `inf_K μ'(K)>0` local-basin-LSI uniformity flagged CARRIED at `TPD §6.3`. So **the effect of
pinning the K-B citation is: the a.s. limit is no longer "template, chapter unknown" — it is a specific
theorem whose remaining input is a specific, named uniformity lemma.**

---

## 5. THE NETWORK (N-body) CASE — the FRONTIER gap, stated precisely

The reduced case runs the K-B recursion on a **scalar collective coordinate** `K_eff = Φ(K⃗)`. The real
substrate is an **N-body vector** `K⃗ : ι → ℝ` with the constraint a **collective** object. Three
precise things are missing; none is bought by §3–§4:

1. **The vector-`K` fast DI.** K-B KB6 needs `λ(D)` for the *vector* fast flow: each bond's CLR fixed
   point coupled through the shared `θ`-field. The **decoupled** product case is kernel
   (`product_saturated_ascent_tendsto_wall`, `ProjectedAscent.lean:401`), and the **collective-
   coordinate** lift is kernel *but with the collective drive ASSUMED, not derived*
   (`collective_saturated_ascent_tendsto_wall`, `BesselTuran.lean:375`). The genuinely coupled
   per-bond vector attractor `K⃗ → w⃗` under the cross-coupled T-PD flow is **CARRIED FRONTIER**.
2. **The sector-correct collective constraint `g` (G2).** `g = K_eff − 2/π` is a 1-D stand-in. The
   real wall is one of {per-core-bond ceiling `K_core ≤ 2/π` (the bulk runs at `K_bulk ≈ 1.60 > 2/π`,
   so a *global* per-bond ceiling is CONTRADICTED); vortex-count floor `d_topology = πKΦ(R)`;
   Fiedler-budget split}. K-B KB8's "unique GAS slow equilibrium" needs the *right* `g` whose active-set
   gradient satisfies MFCQ. **CARRIED FRONTIER** (`EDGE_LAW_PINNING_2026-07-04.md:222–227`; TPD §3.6).
3. **The joint a.s. limit under controlled Markov noise, uniformly (KB4).** K-B Theorem 2.6 is the
   theorem; applying it needs the ergodic-occupation-measure map usc **uniformly across the feasible
   band**, i.e. `inf_{K∈band} μ'(K) > 0` and a uniform convexity radius. Local Bakry–Émery gives it at
   each coherent PLM (kernel PD Hessian); the uniform-across-the-band statement is **CARRIED**
   (`TPD §3.2`, the "feasible set certifies its own mixing" insight, plausible via the coherence floor
   `cos ≥ R₀(2/π) > 0.303`, not proven).

These three are the **N-body T-PD frontier**. The reduced theorem is honest *because* it names them:
the loop is proven to ride K-B to *a* wall on a scalar collective; that the scalar collective is the
real system's sector-correct constraint, and that the vector flow reaches it, is new mathematics.

---

## 6. ★ THE PARAMOUNT ANTI-SMUGGLING AUDIT — does `2/π` EMERGE, or is it TOLD?

This is the load-bearing section. The reframe's prize is: *if `K/D → 2/π` from the coupled
(coherence-ascent-up) ∩ (derived-noise-homeostat) dynamics, then `2/π` is DERIVED as the dynamics
attractor and item-4 (marginality=transition, the BKT import) is retired as unnecessary.* The guard:
`2/π` must be the EMERGENT fixed point of ascent-vs-noise, NOT a band-edge the homeostat was told to
aim at. **I grepped the dynamics. It is told.**

### 6.1 What is genuinely `2/π`-free (the honest positives)

- **The ascent.** `K̇ = η[R₀(K)c − 2K/r]` contains **no `2/π`** (`l2_precheck.py:204`; `CLR.lean`). It
  drives `K` toward the SCHA well `K* ≈ 2.72` — an *over-ordered* target, `4.3× above` `2/π`. The
  coherence-gradient direction is a clean, import-free force. **[PROVEN-KERNEL, `2/π`-free.]**
- **The noise SCALE.** The LT-219 prefactor `D = πK·Φ` uses `π·K` = the vortex-pair creation energy
  `E_pair = πK` (`journal/theory/2026-04-06-derived-noise-bkt-feedback.md:22–27`). That `π` is the
  vortex-core energy coefficient (the same `π` in `F=(πK−2)ln`), **not** `2/π`. The noise *magnitude*
  is import-free. **[DERIVED, `2/π`-free.]**

### 6.2 What is HARD-CODED to `2/π` (the smuggle, found)

- **The A9′ noise SETPOINT (LT-219).** The derived-noise departure function is
  `Φ(I) = max(0, (I − R₀)/(1 − R₀))` — and the constant `R₀` in it is **defined as**
  `R₀ := I₁(K_BKT)/I₀(K_BKT) = R₀(2/π) = 0.303202` (`derived-noise-bkt-feedback.md:13–15`;
  master journal `2026-04-06-session-master-journal.md:433,444`). Its own stated fixed point is
  *"I_phase = R₀ (the BKT operating point) … the same operating point where α is derived"*
  (`:66–68`). So the homeostat's null (`Φ=0`, noise off) is placed EXACTLY at the coherence of the
  `2/π` band edge. By `band_edge_is_KBKT` (R₀ injectivity, PROVEN-KERNEL), `I=R₀(2/π) ⟺ K/D=2/π`. The
  noise homeostat is therefore **a coherence servo whose setpoint is `2/π` in coherence coordinates.**
  The LT-219 chain is even self-described as flowing *from* `K_BKT=2/π → R₀=0.303 → D=πK·Φ`
  (`master journal:432–444`). **The claim that LT-219 "contains no `2/π`" is, against its own
  derivation, FALSE: its `R₀` setpoint is `R₀(2/π)`.** "Zero free parameters" is true and means the
  opposite of "`2/π`-free" — it means the single import `2/π` fixes every parameter, *including the
  setpoint.*
- **The legality constraint `g` (l2_precheck).** The slow recursion enforces `g = K_eff − 2/π`
  (`l2_precheck.py:220`) and, in PROJECT mode, `K ← min(K, 2/π)` (`:212`). `K_BKT = 2/π` is set as
  the ceiling value at `:87` (`# the ceiling value [IMPORTED: NK jump / vortex marginality]`) and
  named `[IMPORTED]` at `:54`. **The wall's location is a literal.**

### 6.3 The verdict — the "emergence" is the band-edge identity run backwards

At the joint fixed point the noise servo forces `I = R₀(2/π)`, hence (von Mises `I = R₀(K/D)` +
R₀ injectivity) `K/D = 2/π` — but this is `band_edge_is_KBKT` *consumed*, not derived: you set the
coherence target to the `2/π` value and R₀ injectivity hands you back `K/D = 2/π`. The ascent supplies
the *force that presses the wall* (genuine, `2/π`-free) and the noise supplies the *magnitude* of the
homeostatic push (genuine, `2/π`-free), but the *place the wall sits* is the imported setpoint. **So
`2/π` does NOT emerge from ascent ∩ noise; it is the homeostat's target, and the coupled dynamics
faithfully converges to it — which is a statement about the CONTROLLER reaching its reference, not about
the reference being derived.**

### 6.4 What a genuine emergence would require (and why it routes back to item-4)

A non-smuggling homeostat would trigger noise on a `2/π`-free, topology-native criterion — **"are there
free (unbound) vortices?"** — rather than on the coherence proxy `I ≷ R₀(2/π)`. Then the marginal `β`
at which the servo rests would be *the coupling where a free vortex first costs zero free energy*, which
IS `2/π` by the marginality kernel (`vortex_marginality`: `F=0 ⟺ K=2/π`, PROVEN-KERNEL). *That* would
be an emergent `2/π`. But it is emergent **precisely because `F=0⟺K=2/π` is item-4's marginality
statement** — so the honest route to "`2/π` as the dynamics attractor" does not retire item-4; it
*runs through* it. The current LT-219 servo shortcuts item-4 by pre-computing its answer
(`τ* = R₀(2/π)`) into the setpoint. **Either way, L2 does not dispose of the marginality import; it
either imports the setpoint (as built) or invokes the marginality kernel (if rebuilt honestly).**

### 6.5 The kernel is clean — the smuggle is in the physics input, not the Lean

Crucially, the **Lean dynamics theorem carries no `2/π`.** `saturated_ascent_tendsto_wall`
(`ProjectedAscent.lean:106`) proves convergence to an **arbitrary wall `w : ℝ`** — `w` is a free
variable; `2/π` never appears. The value enters ONLY through the *separate, honestly-labelled* import
node `band_edge_is_KBKT` (which imports `2/π` via `τ*`). So the kernel keeps the value-agnostic
dynamics and the imported locus cleanly separated — there is no smuggle *in the certified mathematics*.
The smuggle would only occur if one wrote a "converges-to-`2/π`" node that hard-substitutes the band
edge into the dynamics; §8 declines to do exactly that.

---

## 7. THE HONEST TIER OF THE WHOLE L2 CLAIM, AFTER THIS NOTE

| L2 sub-claim | tier after this note | change vs `TWO_OVER_PI_FINAL_STATUS §2.5` |
|---|---|---|
| the a.s. convergence tool is a *named, verified* theorem (K-B 2018, MOR 43(1):130–151) | citation **PINNED** | ★ moved: was "UNPINNED — do not transcribe from memory" (TPD §2.2, §6.1) |
| reduced (scalar-collective) loop rides K-B to the KKT wall, `μ>0` | **PROVEN-PAPER** (mod KB4 uniformity) | unchanged in kind; the a.s. limit now has a theorem, not a template |
| the wall's *geometry* (it IS the wall, active `μ`) | **PROVEN-KERNEL** | unchanged (`reduced_l2_converges_and_pinned`) |
| fast equilibrium `λ(D)` unique (KB6) | **PROVEN-KERNEL** | ★ strengthened: was CARRIED at TPD §3.3, now kernel (`scha…_uncond`) |
| network (N-body vector) convergence + sector-correct `g` | **CARRIED FRONTIER** | unchanged |
| **`2/π` DERIVED as the dynamics attractor (retiring item-4)** | **REFUTED** (the setpoint is `2/π`) | ★ this note's NULL: the reframe's prize does not land |
| canon status of `2/π` | **IMPORTED** (unchanged) | unchanged — correctly |

**So:** L2 remains **FRONTIER** as a network theorem and **PROVEN-PAPER** as a reduced theorem, and its
*tool is now pinned*. What this note settles that was genuinely open is the **direction of the value
question**: closing L2 gives "*the living loop provably rests at its programmed legality edge*," a real
homeostatic-convergence result — but **not** "*the loop derives `2/π`." The marginality import
(item-4) is not retired by dynamics; it is either the homeostat's setpoint (as built) or the kernel the
honest servo would call. **The standing prohibition holds: "`2/π` closed" stays FORBIDDEN**, and L2 does
not weaken it.

### 7.1 The significance reading — SPECULATIVE-GROUNDED, not asserted

Grounded in a certified fact (`saturated_ascent_tendsto_wall` + `edge_law_pinned`, PROVEN-KERNEL): a
driven learning substrate does not *equilibrate to* a magnet's transition — it is a controller whose
ascent presses a legality ceiling and whose noise servo holds it there, so its operating point is
"*where the dynamics lands*," a homeostatically-maintained edge (`LIVING_MIND_ARCHITECTURE_2026-07-06.md
§3.I`). The reading that this edge is *constitutive of* a mind-like process ("held at its own phase
transition by its own homeostat") is a **SPECULATIVE-GROUNDED** interpretation — anchored to the kernel
edge, explicitly NOT a proven claim, and independent of the value `2/π` (the homeostat picks the
*phase*, not the number). It is offered as reading, not result.

---

## 8. LEAN SCOPING — what lands, what does not, what mathlib lacks

**The composition the reframe proposed — "the slow-ODE-stable-equilibrium = the constrained optimum,
composing `edge_law_pinned` + the ascent LaSalle" — is ALREADY a kernel node.** It is
`reduced_l2_converges_and_pinned` (`ProjectedAscent.lean:423`, PROVEN-KERNEL, blessed-three): it
composes `saturated_ascent_tendsto_wall` (the dynamics: `K(t)→w`) with `edge_law_pinned` (the statics:
active KKT multiplier `μ = v(w) = −f′(w) > 0`) into one statement, exactly "the slow-ODE equilibrium is
the constrained optimum." Its collective-coordinate N-body lift is `collective_saturated_ascent_tendsto_
wall` (`BesselTuran.lean:375`). The KB6 fast equilibrium is `scha_fixed_point_existsUnique_uncond`
(`BesselTuran.lean:349`). **No new node is needed for the honest content, and I add none.**

**Why I decline to add a "converges-to-`2/π`" node.** The only *new* thing such a node could state is
`K(t)/D → 2/π`, obtained by substituting `band_edge_is_KBKT` into `reduced_l2_converges_and_pinned`.
Per §6.5 that would move the imported value *inside* the dynamics theorem — formalising the smuggle. The
kernel is more honest keeping `w` free and the locus in a separate import node. **A NULL on the node
count is the correct, disciplined outcome here.**

**What mathlib genuinely lacks (the real Lean frontier for L2).** The K-B *machinery itself* is
entirely unformalised:
- No stochastic approximation at all (Robbins–Monro / Borkar) — mathlib has no SA convergence theorem.
- No **ODE method / asymptotic pseudotrajectories** (Benaïm) — the backbone of both Borkar and K-B.
- No **differential inclusions** with Marchaud/usc right-hand sides, no internally-chain-transitive-set
  theory.
- No **ergodic occupation measures of controlled Markov processes** — the exact object K-B's limit is
  built from.
- Even single-step inequality-**KKT** was absent and had to be built in-tree (`KKT.lean`, checked
  2026-07-03 against `Mathlib/Analysis/Calculus/LagrangeMultipliers.lean:24` TODO "Formalize
  Karush–Kuhn–Tucker theorem"), and **LaSalle** was built here (`LaSalle.lean`, mathlib-absent).

So the two-timescale controlled-Markov-noise SA theorem is **not kernelisable now** — it would require
formalising SA + the ODE method + differential inclusions + controlled-Markov ergodic theory, a
multi-year mathlib program. What is kernelisable and *already done* is the **statics + reduced-dynamics
skeleton** (the wall geometry, the fast equilibrium, the 1-D and collective ascent-to-wall); the
probabilistic a.s. limit stays PROVEN-PAPER on the imported K-B theorem.

**Build state (re-confirmed, not newly certified):** `git HEAD 8d7778a`; **101 `proven` nodes**;
`lake build` and the `gen_views` axiom gate (Gates 0–7 of `ci/check.sh`) are the committed green state;
no node added, no sorry, basis ⊆ blessed three. This note touched no `.lean` file.

---

## 9. HONEST GAP LIST (what is NOT bought)

1. **`2/π` as an emergent attractor.** NOT bought — it is the homeostat's setpoint (§6). The reframe's
   central hope is a NULL. **[the paramount result.]**
2. **KB4 uniformity** — the controlled-Markov occupation-measure map usc *uniformly across the band*
   (`inf_K μ'(K)>0`, uniform convexity radius). Local Bakry–Émery is kernel-PD; the uniform statement is
   **CARRIED** (TPD §3.2 residual). This is the single open K-B ingredient for the reduced theorem.
3. **The N-body vector convergence + sector-correct `g` (KB7/KB8 lift).** New mathematics; **FRONTIER**
   (§5).
4. **Pure-dual `μ`-boundedness (KB5)** — dispatched by the projection realisation H4′; the self-organised
   dual is empirically a bounded limit-cycle (`l2_precheck` DUAL arm, active 0.72), not proven bounded.
   **CARRIED.**
5. **The exact K-B theorem-body assumptions (A-numbering).** The volume/pages/DOI and the
   controlled-Markov two-recursion structure are web-verified; the precise internal numbering
   "Theorem 2.6 / Corollary 1" rides the workflow's provenance, not an independent read of the PDF body.
   **[bibliographic honesty.]**
6. **[H-STIFF] / L1.** Even a proven L2 lands on `K_eff = 2/π` (the constraint coupling), NOT the
   physical renormalized `Υ` (measured VIOLATED-as-frozen, `ρ_ANNEAL=0.9752`). Out of L2's scope, held
   separately. **HYPOTHESIS (measured violated).**

---

*Sources (file:line, verified on disk 2026-07-07):*
**Kernel** — `Foundation/Rung0_Substrate/ProjectedAscent.lean:106` (`saturated_ascent_tendsto_wall`),
`:401` (`product_saturated_ascent_tendsto_wall`), `:423` (`reduced_l2_converges_and_pinned`), `:214`
(`R0_lt_one`), `:252` (`scha_fixed_point_exists`) · `BesselTuran.lean:349`
(`scha_fixed_point_existsUnique_uncond`), `:375` (`collective_saturated_ascent_tendsto_wall`), `:400`
(`node_turan`), `:406` (`node_scha_sharp`) · `VortexMarginality.lean:69` (`vortex_marginality`), `:146`
(`edge_law_pinned`) · `BandEdge.lean:52` (`band_edge_is_KBKT`), `:67` (`band_edge_D_high`), `:79`
(`tau_star_coherent_pos`) · `KKT.lean:72` (`kkt_stationarity_1d`) · `GroundedLaplacian.lean:85`
(`grounded_quadform_posDef`) · `KuramotoFlowGlobal.lean:338` (`kuramoto_converges_to_PLMs`) ·
`FiniteTempEP.lean:206` (`finiteTempEP`) · `Ascent.lean` (`gradientFlow_descent`, LaSalle ascent core) ·
`R0Monotone.lean:215` (`R0_strictMonoOn`).
**Paper machinery** — `docs/TPD_THEOREM_2026-07-05.md` (the reduced three-step composition; H1–H10 ledger;
the CARRIED remainders G3-i/ii/iii) · `docs/ADIABATIC_SPEEDLIMIT_2026-07-04.md §1.3,1.5` (Lemma A1;
Theorem A(i)/(ii)) · `docs/EDGE_LAW_PINNING_2026-07-04.md §0–§8` (statics conditional; G2) ·
`docs/RG_BRIDGE_IDENTITY_2026-07-05.md §4` (L2 scoping; the 7 missing lemmas; CLR-flow ≠ K-flow) ·
`docs/TWO_OVER_PI_FINAL_STATUS_2026-07-07.md §2.5` (L2 = FRONTIER; item-4 the standing import).
**Empirical / dynamics** — `experiments/ep_kuramoto/l2_precheck.py:87,204,207,212,220,222` (the loop; the
hard-coded ceiling `2/π`), `l2_precheck_results.json`, `docs/L2_PRECHECK_2026-07-05.md` (cold arm
boundary-convergent).
**The LT-219 setpoint (anti-smuggling)** — `journal/theory/2026-04-06-derived-noise-bkt-feedback.md:9–16`
(`D=πK·Φ`, `Φ=max(0,(I−R₀)/(1−R₀))`, `R₀:=R₀(2/π)=0.303202`), `:34–38` (`D_BKT=πK_BKT=2`), `:66–68`
(fixed point `I=R₀` = the BKT operating point) · `journal/theory/2026-04-06-session-master-journal.md:432–444`
(the derivation chain `K_BKT=2/π → R₀=0.303 → D=πK·Φ`).
**LITERATURE (web-verified this session)** — P. Karmakar & S. Bhatnagar, *"Two Time-Scale Stochastic
Approximation with Controlled Markov Noise and Off-Policy Temporal-Difference Learning,"* **Mathematics
of Operations Research 43(1) (2018) 130–151**, DOI 10.1287/moor.2017.0855, arXiv:1503.09105 (Theorem 2.6
+ Corollary 1: two-timescale convergence via limiting differential inclusions from ergodic occupation
measures; controlled Markov noise in BOTH recursions) · V. S. Borkar, *Stochastic Approximation: A
Dynamical Systems Viewpoint* (2008), Ch. 6 (two-timescale, martingale-difference — the template K-B
generalises) · Kosterlitz & Thouless 1973 / Nelson–Kosterlitz 1977 (the `2/π` marginality import,
item-4, carried).
**IMPORTS carried:** `K_BKT = 2/π` (Kosterlitz vortex marginality / NK jump — item-4, the standing
import, and — per §6 — the LT-219 homeostat SETPOINT); `β=K/D` effective coupling (LT-18); the K-B
two-timescale controlled-Markov-noise SA theorem (external, taken). Discipline: no tier promoted; `2/π`
NOT claimed emergent (the paramount NULL); the landed object named `[EFF-K_eff]`, guarded against
`[RENORM-Υ]`; no git commits (orchestrator fires the E verdict).*
