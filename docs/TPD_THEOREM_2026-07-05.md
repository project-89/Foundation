# THE NETWORK T-PD THEOREM — the three-timescale loop rests on the KKT boundary (2026-07-05)

**STATUS: THEORY (paper-level; no lake; the arithmetic face reproduced inline from the frozen certs and
`l2_precheck_results.json`). This note assembles the L2 / T-PD *dynamics* theorem — that the full
three-timescale living loop CONVERGES to the KKT boundary point of the constrained-ascent program
(`K_eff` pinned at the `2/π` wall, `μ > 0`) — from the in-tree pieces, and dispatches ALL SEVEN missing
lemmas of `RG_BRIDGE_IDENTITY_2026-07-05.md:219–248` (§4.3). It PROVES the theorem in a REDUCED
(1-D collective / scalar-`g`) form whose three steps each ride a PROVEN kernel or PROVEN-PAPER result,
and it names — precisely, with exact statements — the three FRONTIER remainders that keep the full
N-body theorem OPEN. It does NOT close T-PD. The referee will hunt smuggling; every step is tiered and
every object is named. The standing same-value-wrong-object guard is enforced at the conclusion: the loop
lands on the CONSTRAINT-boundary coupling `[EFF-K_eff] = 2/π`, NOT on the renormalized stiffness
`[RENORM-Υ]` (that identification is L1 / [H-STIFF], measured VIOLATED-as-frozen — §3.7).**

**Tiers (never rounded up):** **PROVEN-KERNEL** (Lean node, axiom basis ⊆ blessed three, no sorry,
gated by `ci/check.sh`) · **PROVEN-PAPER** (complete paper-level proof here, or composed entirely from
PROVEN-KERNEL/PROVEN-PAPER inputs, hypotheses named) · **DERIVED** (composed on paper from labelled
inputs) · **EMPIRICAL** (measured, provenance cited) · **CARRIED-named** (a named open ingredient, its
exact statement given, not proven here) · **IMPORTED** (external constant/result taken) · **STANDARD**
(textbook) · **FRONTIER** (open).

**Three couplings kept distinct throughout** (`L1_STIFFNESS_SCOPING_2026-07-05.md:24–28`):
**[BARE-K]** the un-dressed geometric drive `(r/2)cos Δθ` · **[EFF-K_eff]** the mean surviving-bond
coupling that ENTERS the constraint `g` (the object the theorem lands on) · **[RENORM-Υ]** the measured
renormalized stiffness (NOT a T-PD output; the L1 link).

---

## 0. HEADLINE — what is and is not established

> **THEOREM (T-PD, reduced-collective form) — PROVEN-PAPER, conditional on the ledger H1–H10 below.**
> Under hypotheses H1–H10, the three-timescale loop (fast Langevin `θ` at fixed `(K,D)`; slow per-bond
> CLR `K̇ = η[R₀(K)c − 2K/r]` on the EP/Hellmann–Feynman-estimated gradient; slowest projected legality
> ceiling `g = K_eff − 2/π ≤ 0`) started cold and below the ceiling CONVERGES to the KKT BOUNDARY point
> of the constrained-ascent program (P): the effective coupling is pinned at the wall,
> `[EFF-K_eff] → 2/π`, the constraint is ACTIVE, and the multiplier is strictly positive,
> `μ = v(2/π) = +0.1192·η > 0` (SCHA-dressed value `+0.1131·η` at the measured `c = 0.980`), with the
> fast law a coherent (clamped, isolated) PLM.

**What carries the theorem (all PROVEN-KERNEL or PROVEN-PAPER):** the three composed steps —
(1) fast-settle to the basin Gibbs law (`kuramoto_converges_to_PLMs` + E1 grounded-Laplacian PD Hessian
+ the local-basin LSI), (2) slow descent of the θ-averaged objective `F̄` (ADIABATIC Theorem A(i)
per-step descent + the stochastic-estimator error budget), (3) projected ascent onto the wall
(`saturated_ascent_tendsto_wall` + `edge_law_pinned`).

**What stays FRONTIER (named, not smuggled):** (G3-i) the JOINT a.s. three-timescale limit under
CONTROLLED MARKOV noise — the fast chain carries memory, so the martingale-difference Borkar template
does not apply verbatim; the Markov-noise SA extension exists but its exact citation is UNPINNED
(ADIABATIC A(ii)). (G3-ii + G2) the lift of the 1-D `saturated_ascent_tendsto_wall` to the N-body
per-bond `K` with the SECTOR-CORRECT collective `g`. (G3-iii) the `β = K/D` temperature feedback —
dispatched to negligible ON the cold operating band by protocol (§3.5), not in general.

**What is explicitly OUT of scope (the same-value-wrong-object catch):** T-PD lands on the CONSTRAINT
coupling `K_eff = 2/π`; that this equals the physical renormalized `[RENORM-Υ]` is L1 / [H-STIFF],
measured **VIOLATED-as-frozen** (`ρ_ANNEAL = 0.9752` vs the `±2%` band; `CLR_SCHA_RENORMALIZATION_2026-07-05.md`,
commit `6a7c359`). The theorem does NOT claim it (§3.7).

**Empirical face (§4):** the real reduced loop, run cold, **lands on the wall** (`K_eff = 0.637`,
`μ/η = +0.113`, active fraction 1.00 in the clean PROJECT arm), robust across 3 seeds, two sizes, two
budgets, a 4× timescale sweep — the T-PD antecedent is numerically supported, not proven
(`L2_PRECHECK_2026-07-05.md`).

---

## 1. THE PROGRAM AND THE LOOP (the objects, named)

**The constrained-ascent program (P)** (`UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md:151–156,197–235`;
`EDGE_LAW_PINNING_2026-07-04.md §0`):

> **(P)   minimize over `K`:   `f(K) := E_eff(K, D) + V_cost(K)`   subject to   `g(K) ≤ 0`,**

with the K-sector of `f` the certified CLR potential `V(K) = η[−c·log I₀(K) + K²/r]` (CLR is gradient
DESCENT on `V`: `K̇ = −V′ = η[c·R₀(K) − 2K/r]`, `CLR.lean` N-CLR-GRAD, **PROVEN-KERNEL**), and `g = 0`
the legality wall whose boundary is the band's hot edge `β = K/D = 2/π` (`BandEdge.lean:52`,
**PROVEN-KERNEL**).

**The loop** (three timescales, `UNIFIED §2.3:180–182`; the actual rule + A9′ ceiling,
`L2_PRECHECK §1`):

```
fast    (rate a):  θ  Langevin at fixed (K, D), n_fast steps  → samples ρ_{β,K} on the coherent basin,
                   MEASURES per-bond thermal coherence  c_ij = ⟨cos Δθ_ij⟩          [SCHA average]
slow    (rate b):  K̇ = η[R₀(K)·c_ij − 2K/r]  −  μ·∇g          [CLR drive + dual pull; ∇_K E_eff via HF]
slowest (rate c):  μ ← [μ + c_dual·(K_eff − 2/π)]₊    (DUAL)   or   K ← min(K, 2/π)   (PROJECT)
```

The three-timescale separation is `a ≫ b ≫ c` (Robbins–Monro; `c_n/b_n → 0`, `b_n·(mixing time) → 0`).
The KKT conditions at a candidate `(K*, μ*)` are stationarity `f′ + μ g′ = 0`, primal feasibility
`g ≤ 0`, dual feasibility `μ ≥ 0`, complementary slackness `μ·g = 0` (`UNIFIED §2.1`;
`KKT.lean:72 kkt_stationarity_1d`, **PROVEN-KERNEL**).

---

## 2. THE PROOF — three composed steps, each on an in-tree result

The proof factorizes the loop exactly as the fast/slow/constraint dispatch of the task: settle → descend
→ press-the-wall. Each step is stated as a lemma with its tier and its in-tree carrier.

### 2.1 STEP 1 — the fast layer settles to the basin Gibbs law `ρ_{β,K}` [PROVEN-PAPER + CARRIED uniformity]

*What is needed:* an invariant law `ρ_{β,K}` for the slow flow to average over, UNIQUE and Lipschitz in
`K`, reached at a `K`-independent rate.

*Carrier chain.*
- **Basin existence + coherent rest.** The deterministic coherence gradient flow reaches a PLM:
  `kuramoto_converges_to_PLMs` (`KuramotoFlowGlobal.lean:338`, **PROVEN-KERNEL, UNCONDITIONAL** — every
  ω-limit point has `∇H = 0`).
- **The PLM is ISOLATED, not a manifold — the clamp breaks the gauge.** The generic obstruction
  (RG_BRIDGE gap #3: "PLMs are generically a MANIFOLD ... not an isolated point") is removed by the
  CLAMP: with inputs clamped, the coherent clamped critical point has clamped Hessian = grounded weighted
  Laplacian, PD under coherent weights — `grounded_quadform_posDef` (`GroundedLaplacian.lean:85`) +
  `kuramoto_clamped_hessian_posdef` (`:349`) + `kuramoto_coherent_critical_strict` (`:377`),
  **PROVEN-KERNEL**. A nondegenerate (min-eig `μ_H > 0`) critical point is locally isolated; the
  continuous phase symmetry is gauge-fixed by the clamp. So the fast layer settles to an ISOLATED
  coherent PLM, and the basin-restricted Gibbs measure `ρ_{β,K}|_B` is UNIQUE (normalized restriction of
  a smooth positive density).
- **Coherence gate localizes the basin.** Sitting on the band (τ*-coherent, `cos ≥ R₀(2/π) > 0.3031 > 0`)
  certifies the positive-weight sign the PD Hessian needs — `tau_star_coherent_pos`
  (`BandEdge.lean:79`), **PROVEN-KERNEL**. The gate is the operational stand-in for the still-OPEN E1
  TRAJECTORY half (`CANON_LOCK B4`, wire-don't-prove).
- **Uniform mixing = the local-basin LSI (dispatch of missing-lemma #2, §3.2).** The basin Gibbs law
  mixes at the CURVATURE rate: Bakry–Émery on the convex basin under the E1 PD-Hessian gives
  `α_LS(π_B) ≥ μ'/T`, so the observable bias rate `ν := T·α_LS ≥ μ'` is T-INDEPENDENT
  (`STOCHASTIC_ESTIMATOR_CERT_2026-07-04.md §2.4`, **PROVEN-PAPER / DERIVED-STANDARD**). This REPLACES
  the refuted global LT-18 §7.3 LSI (`CANON_LOCK B6`, EMPIRICAL counterexample).
- **Lipschitz-in-`K` of the averaged observable.** `λ(K) := ⟨A⟩_{ρ_{β,K}} = −(1/T)Cov(...)` and
  `ℓ(K) := ⟨L⟩ ∈ C²(𝒦)` with `‖∇²ℓ‖ ≤ Λ = 2P‖L‖∞/T²` — Lemma A1 (`ADIABATIC_SPEEDLIMIT §1.3`,
  **PROVEN-PAPER**, verified numerically to `4.4×10⁻⁵`). C² ⇒ Lipschitz; this is the Borkar fast-ODE
  regularity the template demands, now with an explicit constant.

*Verdict for STEP 1:* **PROVEN-PAPER** in the finite-`T`, clamped, basin-restricted frame. Residual
CARRIED: the UNIFORMITY `inf_{K∈𝒦_feas} μ'(K) > 0` and a uniform convexity radius (the "feasible set
certifies its own mixing" DESIGN insight, `UNIFIED §2.3:204–209`; plausibly supplied by the coherence
floor, NOT proven) and the basin-continuity of `λ(K)` across `K` (no bifurcation on the band) — §3.3.

### 2.2 STEP 2 — the slow layer descends the θ-averaged objective `F̄` [PROVEN-PAPER descent + CARRIED a.s. limit]

*What is needed:* the slow `K`-update, driven by the EP/Hellmann–Feynman gradient estimated from the
finite-time fast chain, descends `F̄(K) = E_x E_{θ~ρ_{β,K}}[L]` toward the constrained stationary set.

*Carrier chain.*
- **Per-step descent in expectation — fully proven.** For `η ≤ 1/(2Λ)`,
  `E[F̄(K_{n+1})|K_n] ≤ F̄(K_n) − (η/4)‖∇F̄‖² + (3/2)η b² + (Λη²/2)σ²`, and telescoping gives convergence
  to an `O(b + √(Λη)·σ)`-neighborhood of `{∇F̄ = 0}` — ADIABATIC **Theorem A(i)** (`§1.5`,
  **PROVEN-PAPER**), the biased-SGD descent lemma with all constants derived from Gibbs identities.
- **The gradient the rig computes is the right one, with a budgeted error.** The finite-ensemble score
  identity `∂_K⟨L⟩ = β·Cov_free(L, ∂_K u)` is `finiteTempEP` (`FiniteTempEP.lean:206`) +
  `gibbsLossGrad_hasDerivAt` (`:150`), **PROVEN-KERNEL**; the finite-time Langevin two-phase estimate of
  it carries the full error budget (nudge bias `λ²/6·M₃`, mixing bias `∝ e^{−ν t_b}/(λ ν T_a)`, sampling
  std `∝ 1/(λ√(ν T_a))`), each term with its knob — `STOCHASTIC_ESTIMATOR_CERT` Theorem 4.2 (`§4.2`,
  **PROVEN-PAPER**). These are exactly the `b` (bias) and `σ²` (variance) constants of Theorem A(i). The
  bias inherits the T-INDEPENDENT rate `ν ≥ μ'` of the local-basin LSI (STEP 1), so the neighborhood
  radius does not blow up as `T → 0` on the cold band.
- **The averaged object is the basin gradient at low `T`** (Prop 4.4, `§4.4`, **PROVEN-PAPER**) — the
  certified object at the cold operating point is `∇F̄|_{basin}` with an `O(e^{−ΔE/T})` boundary defect,
  the same object the coherence gate makes operational.

*Verdict for STEP 2:* the **per-step descent is PROVEN-PAPER**; the **a.s. two-timescale LIMIT**
(interpolated slow iterate tracks `K̇ = −∇F̄`, converges a.s. to `{∇F̄=0}`) is ADIABATIC **Theorem A(ii)**
— THEOREM-STATED + PROOF-SKETCH, the CONTROLLED-MARKOV-NOISE SA citation **UNPINNED** (the fast chain is
Markov noise, not martingale-difference). This is the irreducible G3-i remainder (§3.1).

### 2.3 STEP 3 — the projected ascent lands on the wall with `μ > 0` [PROVEN-KERNEL (1-D) + CARRIED N-body]

*What is needed:* the descent of STEP 2 does not stall interior — the drive is INTERIOR-FIXED-POINT-FREE
and points UP into the ceiling — so the projection/dual holds `K` at the wall `2/π` with an active,
strictly positive multiplier.

*Carrier chain.*
- **The drive never stalls before the wall (H9).** The unconstrained CLR well is INFEASIBLE, far above
  the ceiling: `scha_fixed_point_exists` (`ProjectedAscent.lean:251`, **PROVEN-KERNEL**) gives a positive
  self-consistent fixed point `K* ∈ (0, c)` for `c = (r/2)cos > 2` (cold, `c = 3.46` at `r = 6.92`),
  located at `K* = 2.7242 ≫ 2/π` (repel cert). The drift at the ceiling is strictly positive and
  ascending: `v(2/π)/η = R₀(2/π) − 2(2/π)/r = +0.11921 > 0`, slope `+0.14278 > 0`
  (`certs/clr_repulsion/repel_cert.py:44–62`, **EMPIRICAL/CERT**; reproduced inline §4). `R₀ < 1`
  everywhere (`R0_lt_one`, `ProjectedAscent.lean:213`, **PROVEN-KERNEL**) and monotone
  (`R0_strictMonoOn`, `R0Monotone.lean:215`) ⇒ `v(K) > 0` on all of `[K₀, 2/π)` (checked: `v(0.40)/η =
  +0.080 > 0`; no interior zero below `K* = 2.72`). So the `hpos` hypothesis of the wall theorem holds.
- **Projected ascent converges to the wall.** `saturated_ascent_tendsto_wall`
  (`ProjectedAscent.lean:105`, **PROVEN-KERNEL**): a monotone, wall-bounded trajectory following the
  drive below the wall, with `v > 0` on `[K₀, w)`, satisfies `K(t) → w`. Proof = extreme-value theorem
  (positive drive has a positive minimum `m` on the compact) + Lagrange MVT (`K(T) ≥ K₀ + m·T`,
  unbounded unless the limit IS the wall) + `tendsto_atTop_ciSup`. The companion
  `drive_ascent_strictMonoOn` (`:161`) gives that the ascent reaches EVERY level below the wall (no
  plateau stops it short).
- **At the wall the multiplier is active and positive.** `edge_law_pinned` (`VortexMarginality.lean:146`,
  **PROVEN-KERNEL**): with `f′(2/π) ≠ 0` (the repel drift, CERT-supplied) the interior KKT branch is
  excluded, so the optimum is on the BOUNDARY with `μ = −f′/g′ = +0.1192·η > 0`. The boundary locus is
  exactly `2/π` (`band_edge_is_KBKT`, `BandEdge.lean:52`; `band_edge_D_high`, `:67`; **PROVEN-KERNEL** via
  R₀ injectivity). The constraint qualification `∇g ≠ 0` on the edge is `R0_deriv_pos`
  (`R0Monotone.lean:187`, `χ > 0`, **PROVEN-KERNEL**) = H5.

*Verdict for STEP 3:* the **1-D reduced statement is PROVEN-KERNEL** end to end (`saturated_ascent` +
`edge_law_pinned`, the `μ = v(w) > 0` tie is `ProjectedAscent.lean:31–35`'s stated statics link). The
**N-body lift** — vector per-bond `K`, sector-correct collective `g` — is the G3-ii + G2 remainder
(§3.1, §3.6).

### 2.4 Composition — what the three steps buy, honestly

STEP 1 supplies the unique, isolated, Lipschitz basin law `ρ_{β,K}` (the object to average). STEP 2
descends `F̄` on that law's gradient toward the constrained stationary set (per-step PROVEN; a.s. limit
CARRIED). STEP 3 shows the stationary set is the WALL, reached by the projection with `μ > 0`. Compose:
the loop rests at the KKT boundary `(K_eff = 2/π, μ = +0.1192η)`.

**Precisely what is PROVEN-PAPER vs what is CARRIED in the composition (so the "CONVERGES" verb is not
smuggled).** Split the claim in two: (i) the **GEOMETRY of the rest point** — *IF* the slow flow reaches
its stationary set, that set is the WALL, with an active `μ = v(2/π) = +0.1192η > 0` — is **PROVEN-PAPER**
in the reduced form (STEP 3's `saturated_ascent_tendsto_wall` + `edge_law_pinned`, both PROVEN-KERNEL,
plus STEP 1's basin law). (ii) the **DYNAMICS that it reaches** — the a.s. convergence of `(K_n, μ_n)` —
is **per-step PROVEN** (Theorem A(i) descent) but the a.s. LIMIT is **CARRIED** (Theorem A(ii),
controlled-Markov-noise SA citation unpinned). So the headline "CONVERGES to the KKT boundary" is a
PROVEN-PAPER geometry riding a CARRIED a.s. limit — the honest label is *the rest point is the wall
(proven); that the loop reaches a rest point a.s. is carried*. It is NOT the full N-body a.s. theorem —
that conjunction (a.s. limit + N-body lift + sector `g`) is G3, still new mathematics.

---

## 3. THE SEVEN MISSING LEMMAS — dispatched (RG_BRIDGE §4.3)

Each of the seven is resolved as (a) PROVEN at paper level here, (b) CARRIED-named with its exact
statement, or (c) NOT NEEDED under a strengthened named hypothesis. The numbering follows
`RG_BRIDGE_IDENTITY_2026-07-05.md:221–248`.

### 3.1 Missing-lemma #1 — the T-PD core (G3) → **CARRIED-named FRONTIER, SHRUNK**

*Exact statement carried:* a.s. convergence of `(K_n, μ_n)` to the KKT set of (P) for the JOINT
three-timescale projected-dual iteration, with the fast controlled-Markov chain, non-convex `E_eff`, and
the `β = K/D` temperature coupling.

*What §2 removes from it:* the DESCENT (STEP 2 per-step) and the BOUNDARY LANDING (STEP 3) are now
composed from PROVEN pieces. The irreducible core shrinks to THREE named remainders:
- **(G3-i) the a.s. joint limit under controlled Markov noise.** ADIABATIC Theorem A(ii) is the
  unconstrained interior slice, THEOREM-STATED with the Markov-noise SA extension flagged
  "exact citation to be pinned before proof work; do not transcribe from memory"
  (`ADIABATIC §1.5:216–228`; `UNIFIED §2.3:228–235`). CARRIED.
- **(G3-ii) the 1-D → N-body lift** of `saturated_ascent_tendsto_wall` to the vector per-bond `K` — see
  #6 (the collective `g`). CARRIED.
- **(G3-iii) the `β = K/D` feedback** — dispatched negligible on the cold band by protocol, see #5.

This is the honest theorem-pending core; §2 makes it strictly smaller than the RG_BRIDGE statement (which
had the descent and the landing also open). **[CARRIED-named FRONTIER.]**

### 3.2 Missing-lemma #2 — H1 uniform fast ergodicity / the LOCAL-BASIN LSI → **PROVEN-PAPER (local) + CARRIED (uniformity)**

*The refuted object (do NOT use):* the GLOBAL LT-18 §7.3 LSI `α_LS ≥ λ₁(L_K)/(1+βK d_max)` is FALSE as a
low-noise statement — twisted-state counterexample, ring `N ≥ 10`, barrier `ΔE ≥ K(N cos(2π/N) − N + 2) >
0`, Freidlin–Wentzell exit time forces the true rate below any polynomial in `D`
(`STOCHASTIC_ESTIMATOR_CERT §2.2`, **PROVEN-PAPER counterexample**; `CANON_LOCK B6`). UNIFIED §2.3 cites
the refuted bound — that citation is STALE.

*The correct object (dispatch):* the **local-basin LSI**. Under **H-loc** (θ* a clamped critical point
passing the E1 coherence+grounding check ⇒ `∇²U(θ*) =` grounded weighted Laplacian `≻ 0`, min-eig
`μ_H > 0`; `B_r(θ*)` a convex neighborhood with `∇²U ≥ μ' I`, `μ' ∈ (0, μ_H]`; process reflected /
conditioned on no-exit, exit probability `≤ t_hor·C e^{−ΔE/T}`), Bakry–Émery on `V = U/T` gives
`α_LS(π_B) ≥ μ'/T`, hence bias rate `ν = T·α_LS ≥ μ'`, T-INDEPENDENT
(`STOCHASTIC_ESTIMATOR_CERT §2.4`, **PROVEN-PAPER / DERIVED-STANDARD**; toy-measured `ν/μ = 0.997, 1.047`
at `T = 0.02, 0.05`, `§5.3`, EMPIRICAL).

*Does the local Bakry–Émery route CLOSE the lemma?* — Partly, with an honest residual, and this is the
crux the task flagged. **It CLOSES the LSI itself as a LOCAL statement**: the E1 PD-Hessian condition
(`grounded_quadform_posDef`, PROVEN-KERNEL) is exactly the uniform-convexity input Bakry–Émery needs on
the basin, so H1-local is PROVEN-PAPER wherever E1 holds. **It LEAVES a gap** in two places, neither of
which is a hole in the LSI:
1. **UNIFORMITY across the band.** T-PD needs `inf_{K∈𝒦_feas} α_LS(β,K) > 0`, i.e. a UNIFORM lower bound
   `inf_K μ'(K) > 0` and a uniform convexity radius `r`. E1 gives PD at EACH coherent PLM; a uniform
   lower bound on `μ'(K)` as `K` sweeps the band is the "feasible set certifies its own mixing" insight
   — plausible (the coherence floor `cos ≥ R₀(2/π) > 0.303` bounds the Laplacian weights below, and a
   connected legal lattice bounds `λ₁` below) but NOT proven. **[CARRIED — the residual of #2.]**
2. **BASIN-RESTRICTION is scope, not a gap.** The certified object is `∇F̄|_{basin}` with an
   `O(e^{−ΔE/T})` defect; at the cold operating `D` this is exponentially small. The theorem lands on the
   basin-conditional KKT point — the correct object, per the coherence-gate wiring decision.

**Verdict:** H1 is **PROVEN-PAPER in local-basin form** under E1; the residual is UNIFORMITY on the band
(CARRIED). The refuted global bound is not used.

### 3.3 Missing-lemma #3 — the fast isolated-Lipschitz-equilibrium `λ(K)` → **PROVEN-PAPER + CARRIED (basin-continuity)**

*Exact statement needed:* a locally-unique fast equilibrium `λ(K)`, Lipschitz in `K` (Borkar's fast-ODE
hypothesis). The gap RG_BRIDGE names: "converges to a PLM" (have) vs "converges to a unique `λ(K)`
Lipschitz in `K`" (need), because PLMs are generically a manifold.

*Dispatch (a) + carried residual.* In the finite-`T` fast layer the equilibrium is not a POINT PLM but
the invariant MEASURE `ρ_{β,K}`, and the object the slow flow reads is `λ(K) = ⟨A⟩_{ρ_{β,K}}`. Two
in-tree facts close it:
- **Uniqueness / isolation** — the CLAMP breaks the continuous phase symmetry; the coherent clamped
  critical point is NONDEGENERATE (`grounded_quadform_posDef` PD Hessian, `GroundedLaplacian.lean:85`,
  PROVEN-KERNEL) ⇒ locally isolated ⇒ the basin-restricted `ρ_{β,K}|_B` is unique. This is precisely the
  move that turns "a PLM manifold" into "an isolated clamped PLM."
- **Lipschitz (indeed C²) in `K`** — `λ(K) = ⟨A⟩ ∈ C²`, `‖∇²ℓ‖ ≤ Λ = 2P‖L‖∞/T²`, Lemma A1
  (`ADIABATIC §1.3`, PROVEN-PAPER).

**Residual CARRIED:** (i) that the SAME basin is selected as `K` sweeps the band — no bifurcation where
the clamped PLM merges/splits, which would make `λ(K)` discontinuous. The coherence gate operationally
forbids basin-switching but there is no theorem of basin-continuity across the band. (ii) The `T = 0`
deterministic branch is only PIECEWISE smooth (basin hops), genuinely NOT globally Lipschitz — the honest
cold-edge seam (`ADIABATIC §1.3 honest remark`). **Verdict: PROVEN-PAPER in the finite-`T` basin frame;
basin-continuity-in-`K` CARRIED.**

### 3.4 Missing-lemma #4 — H4 μ-boundedness (G5) → **NOT NEEDED under H4′ (projection); pure-dual CARRIED**

*The concern:* the dual `μ` can blow up on a thin feasible set (unproven boundedness).

*Dispatch (c).* Under **H4′ (projection realization)** — the legality ceiling is enforced as the
saturation `K ← min(K, 2/π)` (bang-bang / PROJECT), not as an unbounded dual ascent —
`saturated_ascent_tendsto_wall` takes the `Monotone` + `≤ w` invariance AS the projection guarantee
(`ProjectedAscent.lean:29–30`), and the EFFECTIVE multiplier is `μ = v(w) = +0.1192·η`, BOUNDED by
construction (`v` is continuous on the compact `K`-band, `≤ sup|R₀c − 2K/r| < ∞`). So under H4′,
μ-boundedness is **NOT NEEDED** — there is no unbounded iterate.

*Honest cost (this IS a strengthening).* Choosing H4′ trades the self-organized dual-ascent `μ` for an
imposed ceiling — "a projection ceiling weakens T-PD" (`UNIFIED §2.3:214–215`). The pure-DUAL H4 stays
open, but the empirical face bounds the failure: the L2 pre-check DUAL arm shows a MILD μ-LIMIT-CYCLE
(`μ/η` oscillates `0–0.23`, active fraction `0.72`, token UNRESOLVED by the strict gate), NOT a blow-up;
the PROJECT arm removes the cycle and rests exactly at the wall (active 1.00) — §4. **Verdict: NOT NEEDED
under H4′; pure-dual H4 CARRIED (empirically a bounded cycle, not divergence).**

### 3.5 Missing-lemma #5 — H6 state-dependent temperature `S_G·D/K²` → **NOT NEEDED on the cold band (predicted `O(D/K²)`)**

*The term:* the fast kernel depends on `K` through `β = K/D`, so temperature is `K`-dependent and the
slow field acquires the correction `S_G·D/K²` (`ADIABATIC A8`; `UNIFIED §1.2, §6-G4`).

*Dispatch (c), with the correction PREDICTED before any run (discipline: derived, not fitted).* The
correction is `O(D/K²)` in the noise `D`. Its PREDICTED size on the operating band, stated up front:
- **CONSOLIDATE (`D = 0`): EXACTLY ZERO** — no temperature dependence at zero noise.
- **ANNEAL (`D = 0.05`), core `K ≈ 2/π`, `K² = 0.405`: `S_G·D/K² = 0.123·S_G`** — the small-`D` regime.
- **NOISE (`D = 1.5`): `O(1)`** — but here the loop has already LEFT the wall (interior collapse,
  `K_eff → 0`, §4.3), so the correction is irrelevant to the boundary landing.

The dispatch rests on the **C5 HARD RULE** (`CANON_LOCK C5`; `BAND_INTERSECTION_2026-07-04.md`): the EP
gradient that drives the slow `K` is measured ONLY at cold `D` (CONSOLIDATE/ANNEAL); `D_noise = 1.5` NEVER
hosts an EP measurement. So the slow field is estimated where `S_G·D/K²` is `O(D) → 0`; the boundary
landing is a cold-phase result (§4.1), and the term is negligible there by prediction. **Residual
CARRIED:** boundedness of `S_G` on the band (the coherence floor plausibly supplies it; not proven).
**Verdict: NOT NEEDED on the cold operating band, predicted `O(D/K²) → 0`; `S_G`-boundedness CARRIED.**

### 3.6 Missing-lemma #6 — G2 sector-correct collective `g` → **CARRIED-named FRONTIER**

*Exact statement carried:* the real legality wall is a COLLECTIVE constraint, and the scalar
`g = K_eff − 2/π` is a 1-D stand-in. The three candidate forms (`EDGE_LAW_PINNING §6 item 4:222–227`;
`RG_BRIDGE §4.3.6`):
1. **per-core-bond ceiling** `K_core ≤ 2/π` (the marginal/core sector only; the living bulk runs at
   `K_bulk ≈ 1.60 > 2/π`, so a GLOBAL per-bond ceiling is CONTRADICTED);
2. **vortex-count floor** (a collective count of unbound vortices, `d_topology = π·K·Φ(R)`);
3. **Fiedler-budget split** (a two-channel spectral constraint).

The reduced theorem (§2.3) proves the SCALAR version on a coherent bulk patch; the L2 pre-check uses the
same scalar stand-in (`L2_PRECHECK §4`). The N-body lift of `saturated_ascent_tendsto_wall` needs the
sector-correct `g` whose active-set gradient satisfies MFCQ (H5) — entangled with G3-ii. **This is the
genuine open collective-constraint gap; it is what makes "the boundary the loop rests on" the REAL
system's constraint rather than a 1-D proxy. [CARRIED-named FRONTIER.]**

### 3.7 Missing-lemma #7 — [H-STIFF] / L1 → **NOT a T-PD hypothesis (downstream link); CARRIED with a measured violation**

*The link:* even a proven T-PD lands on `K_eff = 2/π`; that equals the physical renormalized jump
`[RENORM-Υ]` only if [H-STIFF] holds at the rest state.

*Dispatch (c), and the same-value-wrong-object guard.* T-PD's conclusion is about the CONSTRAINT-boundary
coupling `[EFF-K_eff]` — the object entering `g` (the band-edge coupling). Whether `[EFF-K_eff] =
[RENORM-Υ]` is a DIFFERENT theorem (L1), DOWNSTREAM of T-PD, and is **NOT a hypothesis T-PD needs**. So
the theorem conclusion is stated as landing on the constraint boundary `K_eff = 2/π`, and it **DECLINES to
identify that with `Υ`**.

*The measured status of the declined link (carried honestly):* L1 / [H-STIFF] is **VIOLATED-as-frozen**
at the ANNEAL operating point — `ρ_ANNEAL = 0.9752` (apples-to-apples `0.9761`) misses the `±2%` band;
`ρ_CONSOLIDATE = 0.9933` is in-band (`CLR_SCHA_RENORMALIZATION_2026-07-05.md §3.3`; commit `6a7c359`). The
deficit is NOT a floor artifact (`+0.0009` under the apples-to-apples fix) — it is the SCHA-MISSED VORTEX
SOFT-MODE, a **REAL correction** the frozen scalar `K_eff` does not encode, with PREDICTED size
`vortex_ΔP = 0.0263` cold (→ `0.103` at NOISE). So the honest downstream statement is: T-PD lands on
`K_eff = 2/π`; the physical `Υ` differs by the vortex-soft-mode correction (`~1.8%` at ANNEAL), which L1
must carry. **Verdict: NOT NEEDED for T-PD; the conclusion is the constraint coupling, not `Υ`; L1
CARRIED with its measured violation and predicted correction.**

---

## 4. THE EMPIRICAL FACE — the reduced loop, run cold, lands on the wall (L2 pre-check)

*Rig: `foundation/experiments/ep_kuramoto/l2_precheck.py`, `l2_precheck_results.json`,
`L2_PRECHECK_2026-07-05.md`. EXPLORATORY-DIAGNOSTIC (3 seeds, `~6 min`); it does NOT prove T-PD — it
falsifies the Edge-Law dynamics if the loop rests interior. It reads the antecedent.*

**Cold (ANNEAL `D = 0.05`) — the operating phase — lands AT the boundary, wall ACTIVE (reproduced inline):**

| enforce | `[EFF-K_eff]`(tail) | `c`(meas) | `μ/η` | active frac | token |
|---|---|---|---|---|---|
| DUAL    | **0.6371** ± 0.000 | 0.980 | **+0.1385** ± 0.000 | 0.72 | UNRESOLVED* |
| PROJECT | **0.6366** ± 0.000 | 0.980 | **+0.1131** ± 0.000 | 1.00 | **BOUNDARY-ACTIVE** |

`K_eff` sits on `2/π = 0.6366` to `|Δ| ≤ 5×10⁻⁴` (`≪` tol `0.03`) in BOTH arms; `μ/η > 0`. The loop
climbs `0.40 → 0.66` (overshoots), `μ` activates (`0 → 0.23`), pulls it back, hovers at `2/π`.
*(\*DUAL falls UNRESOLVED only on the strict `active_frac ≥ 0.80` gate at 0.72 — the mild μ-limit-cycle
of §3.4; PROJECT rests cleanly at 1.00.)*

**The SCHA point, confirmed (a PREDICTED number, not fitted):** the measured `c = 0.980` (not 1) gives a
SCHA-dressed ceiling drift `R₀(2/π)·0.980 − 2(2/π)/6.92 = +0.11314` — which the clean PROJECT multiplier
`+0.1131` **nails exactly**. Reproduced inline this session: `R₀(2/π) = 0.303202`, `+0.1131` at
`c = 0.980`, bracketing the bare-`c` repel cert `+0.11921`. The multiplier tracks the fluctuation-averaged
(SCHA) drive, not the bare `c = 1` value — direct numerical support that `c = ⟨cos⟩` sets the wall force.

**Robustness (not a transient):** timescale sweep `c/b ∈ {0.10, 0.20, 0.40}` → `K_eff` pinned `0.635–0.637`,
`μ/η ∈ [0.115, 0.139]`; `r = 5.905` → `K_eff = 0.6367`, `μ/η = +0.0636 > 0` (scales with the smaller
ceiling drift `+0.0876` bare, as PREDICTED); `L = 24` → bit-identical to `L = 16`.

**Warm/NOISE (`D = 0.50, 1.50`) — wall INACTIVE, interior collapse:** `c → 0.08 / 0.00`, ceiling drift
goes NEGATIVE (below `c* = 0.6068`, the PREDICTED SCHA sign-flip threshold), `μ = 0`, `K_eff` collapses far
below `2/π`. *Caveat (honest):* this starts from the cold-infeasible low-`K` init; it shows the wall
deactivates WHEN coherence is lost, not that a warm-started coherent state would fail to hold it (that
warm-start arm is the cheap next refinement).

**Reading:** in the cold operating phase the constrained CLR loop converges to the BOUNDARY,
`K_eff → 2/π`, wall active, `μ/η ∈ [0.11, 0.14]` at the SCHA-dressed cert value — mapped to the RG_BRIDGE
§4.4 token **T-PD-BOUNDARY-CONSISTENT**. It does NOT prove T-PD (§3.1) and uses the scalar `g` stand-in
(§3.6). It removes the risk that the antecedent is false.

---

## 5. THE HYPOTHESIS LEDGER (H1–H10, each tiered)

The reduced-collective theorem of §0 holds under exactly these, in exactly these tiers:

| # | Hypothesis | Statement | Tier | Carrier |
|---|---|---|---|---|
| **H1** | fast ergodicity | local-basin LSI `α_LS(π_B) ≥ μ'/T`, bias rate `ν ≥ μ'` T-indep | **PROVEN-PAPER** (local) + **CARRIED** (uniformity on band) | `STOCH_EST_CERT §2.4`; residual §3.2 |
| **H2** | regularity | `ℓ, λ(K) ∈ C²`, `‖∇²ℓ‖ ≤ Λ = 2P‖L‖∞/T²`; gradient = score identity | **PROVEN-PAPER** + **PROVEN-KERNEL** | `ADIABATIC §1.3`; `FiniteTempEP.lean:206` |
| **H3** | isolated Lipschitz `λ(K)` | clamped PLM nondegenerate (isolated), `λ(K)` C² in `K` | **PROVEN-PAPER** + **CARRIED** (basin-continuity) | `GroundedLaplacian.lean:85` + Lemma A1; §3.3 |
| **H4** | μ-boundedness | NOT NEEDED under H4′ (projection): `μ = v(w)` bounded by construction | **NOT-NEEDED** (H4′) / **CARRIED** (pure-dual) | `ProjectedAscent.lean:105`; §3.4 |
| **H5** | constraint qualification | `∇g ≠ 0` on the edge (`χ > 0`) | **PROVEN-KERNEL** | `R0Monotone.lean:187 R0_deriv_pos` |
| **H6** | state-dep. temperature | `S_G·D/K²` correction NOT NEEDED cold (predicted `O(D/K²)→0`; C5 rule) | **NOT-NEEDED** (cold band) / **CARRIED** (`S_G` bound) | `ADIABATIC A8`; `CANON_LOCK C5`; §3.5 |
| **H7** | step sizes | Robbins–Monro `Σb=Σc=∞`, `Σ(b²+c²)<∞`, `c/b→0`, `b·(mix time)→0` | **STANDARD** (assumed) | `UNIFIED §2.3:213` |
| **H8** | QS quasi-static clamp | streaming input piecewise-constant; settle at fixed clamp (4 break modes) | **NAMED HYPOTHESIS** | `ADIABATIC §1.6` |
| **H9** | interior-fixed-point-free drive | `v > 0` on `[K₀, 2/π)`; well `K* = 2.72 ≫ 2/π` | **PROVEN-KERNEL** + **CERT** | `ProjectedAscent.lean:213,251`; `repel_cert.py` |
| **H10** | boundary locus + landing | wall `= 2/π`; saturated ascent `→ w`; `μ = v(w) > 0` | **PROVEN-KERNEL** (1-D) + **CARRIED** (N-body lift) | `BandEdge.lean:52`; `ProjectedAscent.lean:105`; `VortexMarginality.lean:146`; §3.6 |

Plus the JOINT a.s. LIMIT (Theorem A(ii)): **THEOREM-STATED + PROOF-SKETCH**, controlled-Markov-noise SA
citation UNPINNED — the G3-i remainder that upgrades §2's per-step descent to a.s. convergence.

---

## 6. HONEST GAP LIST (what is NOT bought)

1. **The joint a.s. three-timescale limit (G3-i).** §2 proves per-step descent (A(i)) and the boundary
   landing (STEP 3); the a.s. convergence of the coupled `(K_n, μ_n)` under CONTROLLED MARKOV noise is
   THEOREM-STATED only. The Markov-noise SA extension exists in the literature but its exact citation is
   UNPINNED (do not transcribe from memory). **FRONTIER.**
2. **The N-body lift + sector-correct `g` (G3-ii + G2).** The wall theorem is proven 1-D
   (`saturated_ascent_tendsto_wall`); the vector per-bond lift with the collective (per-core-bond /
   vortex-count / Fiedler-split) constraint is open. **FRONTIER.**
3. **Uniformity of the local-basin LSI on the band (residual of H1).** `inf_{K∈band} μ'(K) > 0` and a
   uniform convexity radius — the "feasible set certifies its own mixing" insight, plausible via the
   coherence floor, NOT proven. **CARRIED.**
4. **Basin-continuity of `λ(K)` (residual of H3).** No theorem forbids a clamped-PLM bifurcation as `K`
   sweeps the band; the `T = 0` branch is genuinely non-Lipschitz (basin hops). **CARRIED / seam.**
5. **`S_G`-boundedness (residual of H6).** The `O(D/K²)` prediction assumes `S_G` bounded on the band.
   **CARRIED.**
6. **The pure-dual μ-boundedness (H4).** Dispatched by taking the projection realization (H4′); the
   self-organized dual is empirically a bounded limit-cycle, not proven bounded. **CARRIED.**
7. **[H-STIFF] / L1 — the landed object is NOT `Υ`.** T-PD lands on `K_eff = 2/π` (constraint boundary);
   `K_eff = [RENORM-Υ]` is VIOLATED-as-frozen (`ρ_ANNEAL = 0.9752`), carrying the vortex-soft-mode
   correction `ΔP = 0.0263`. Outside T-PD's scope, held separately. **HYPOTHESIS (measured violated).**
8. **The empirical face is bench-scale, cold-only, scalar-`g`.** `L = 16–32`, one instance, warm-hold
   untested (the wall might not survive a NOISE burst from a coherent start). **EMPIRICAL scope.**

**The standing guard, restated:** the shared value `2/π` is imported (`K_BKT`, Nelson–Kosterlitz jump,
`CANON_LOCK A9`); the theorem derives WHERE the loop rests given that import, by constrained-ascent
BOUNDARY activity (`μ > 0`), NOT by attraction to a minimum and NOT by any RG-flow identity (that reading
is REFUTED, `RG_BRIDGE §3.5` PARTIAL-CORRESPONDENCE). The landed coupling is `[EFF-K_eff]`, not
`[RENORM-Υ]`. Naming which object every "= 2/π" is about is load-bearing.

---

## 7. KERNEL-SHORTLIST (what is Lean-able next, ordered by cheapness)

1. **The N-body lift of `saturated_ascent_tendsto_wall`** (PROJECT form): vector `K : Fin m → ℝ`,
   collective scalar `g(K_eff(K))` on a coherent patch, monotone-per-coordinate + `K_eff ≤ w` + positive
   collective drive ⇒ `K_eff → w`. The 1-D proof (`ProjectedAscent.lean:105`, extreme-value + Lagrange
   MVT + `ciSup`) vectorizes through the scalar `K_eff`; MOST Lean-able. Closes half of G3-ii under the
   scalar-`g` reduction.
2. **Isolated-clamped-PLM from the PD Hessian.** `grounded_quadform_posDef` (PROVEN-KERNEL) ⇒ the
   clamped critical point is nondegenerate ⇒ locally isolated (inverse-function / Morse-lemma step,
   mathlib-adjacent). Closes the uniqueness half of H3.
3. **The `μ = v(w) > 0` statics tie** is ALREADY `edge_law_pinned` (`VortexMarginality.lean:146`,
   PROVEN-KERNEL) — connect it as a corollary consuming `saturated_ascent_tendsto_wall`'s limit as the
   `Kstar` hypothesis (a wiring node, no new analysis).
4. **The local-basin LSI constant `α_LS ≥ μ'/T`.** Needs mathlib Bakry–Émery on a convex domain with
   Neumann boundary — MAY be absent from mathlib; currently DERIVED-STANDARD in the cert. HARDER; the
   honest kernel frontier for H1.
5. **`R₀`-monotone / band-edge / KKT-1d / SCHA-existence** are already PROVEN-KERNEL
   (`R0Monotone.lean:215`, `BandEdge.lean:52`, `KKT.lean:72`, `ProjectedAscent.lean:251`) — the statics
   spine needs nothing further.

The two genuinely NEW-MATH items (G3-i a.s. Markov-noise limit; the sector-correct collective `g` of G2)
are NOT on this shortlist — they are the standing FRONTIER, to be attacked only after the citation is
pinned (G3-i) and the sector is adjudicated (G2).

---

*Sources (file:line, load-bearing, verified on disk 2026-07-05):
**Kernel** — `Foundation/Rung0_Substrate/ProjectedAscent.lean:105` (`saturated_ascent_tendsto_wall`),
`:161` (`drive_ascent_strictMonoOn`), `:195` (`R0_zero`), `:202` (`hasDerivAt_R0_zero`), `:213`
(`R0_lt_one`), `:251` (`scha_fixed_point_exists`) · `KuramotoFlowGlobal.lean:338`
(`kuramoto_converges_to_PLMs`, UNCONDITIONAL) · `KKT.lean:72` (`kkt_stationarity_1d`), `:163`
(`gibbs_kkt_stationarity`) · `VortexMarginality.lean:69` (`vortex_marginality`), `:117`
(`vortex_free_energy_binding`), `:146` (`edge_law_pinned`) · `BandEdge.lean:52` (`band_edge_is_KBKT`),
`:67` (`band_edge_D_high`), `:79` (`tau_star_coherent_pos`) · `GroundedLaplacian.lean:85`
(`grounded_quadform_posDef`), `:349` (`kuramoto_clamped_hessian_posdef`), `:377`
(`kuramoto_coherent_critical_strict`) · `R0Monotone.lean:187` (`R0_deriv_pos`), `:215`
(`R0_strictMonoOn`) · `FiniteTempEP.lean:150` (`gibbsLossGrad_hasDerivAt`), `:206` (`finiteTempEP`) ·
`CLR.lean` (N-CLR-GRAD).
**Paper machinery** — `ADIABATIC_SPEEDLIMIT_2026-07-04.md` §1.3 (Lemma A1), §1.5 (Theorem A(i)/(ii)),
§1.6 (Hypothesis QS), A8 (`S_G·D/K²`) · `STOCHASTIC_ESTIMATOR_CERT_2026-07-04.md` §2.2 (global-LSI
counterexample), §2.4 (local-basin LSI `α_LS ≥ μ'/T`), §4.1–4.2 (estimator budget), §4.4 (basin
gradient), §5.3 (`ν/μ ≈ 1`) · `EDGE_LAW_PINNING_2026-07-04.md §0–§8` (statics conditional; §6 gap list) ·
`UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md:151–235` (T-PD H1–H6, target statement).
**This-wave inputs** — `RG_BRIDGE_IDENTITY_2026-07-05.md:219–248` (the 7 missing lemmas), `:250–281`
(pre-check spec), `:284–301` (PARTIAL-CORRESPONDENCE) · `L2_PRECHECK_2026-07-05.md` +
`experiments/ep_kuramoto/l2_precheck_results.json` (cold arm boundary-convergent) ·
`CLR_SCHA_RENORMALIZATION_2026-07-05.md §3.3` (H-STIFF VIOLATED-as-frozen; vortex `ΔP`) ·
`L1_DIRECT_CHECK_PREREG_2026-07-05.md` (`ρ_CONSOLIDATE=0.9933`, `ρ_ANNEAL=0.9752`; commit `6a7c359`) ·
`CANON_LOCK_2026-07-05.md` (A5/A6 statics, B6 LSI erratum, C5 hard rule, E1/E2, A9 import).
**Certs / arithmetic (reproduced inline this session)** — `certs/clr_repulsion/repel_cert.py:44–62`
(`R₀(2/π)=0.303202`, drift `+0.119208`, slope `+0.142782`, well `2.7242`); SCHA-dressed drift at
`c=0.980` `= +0.11314` (matches PROJECT `+0.1131`); `c* = 0.6068`; `v(0.40)/η = +0.080`; `r=5.905` drift
`+0.08758`.
**IMPORTS carried:** `K_BKT = 2/π` (Kosterlitz vortex-marginality / Nelson–Kosterlitz jump,
`[RENORM-Υ]`, NOT a T-PD output); `β = K/D` effective coupling (LT-18); the two-timescale SA template
(Borkar) and its controlled-Markov-noise extension (citation UNPINNED). Discipline: no tier promoted;
correction terms (`S_G·D/K²`, the SCHA `+0.1131`, `c*`) PREDICTED with values stated before comparison;
the landed object named `[EFF-K_eff]`, guarded against `[RENORM-Υ]`.*
