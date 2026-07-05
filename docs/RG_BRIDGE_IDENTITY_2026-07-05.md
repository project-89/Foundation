# THE RG BRIDGE — IS CLR + A9′ THE KOSTERLITZ RG FLOW? (the identity form) + L2 / T-PD scoping (2026-07-05)

**STATUS: THEORY / SCOPING (paper-level; no lake; small analytic + arithmetic checks only, shown
inline and reproduced from the certs). This note works the DEEPEST SPAN of the α↔homeostat bridge
honestly: is the CLR / A9′ substrate flow the Kosterlitz RG flow in different coordinates — a
substrate that PHYSICALLY IMPLEMENTS its own renormalization (bare = renormalized at the fixed point
by construction)? It PROVES nothing new. It writes the two flows side by side, attempts the
coordinate change, and returns a tiered verdict that does NOT exceed its evidence. Then it scopes L2
(the T-PD dynamics theorem): what it needs, what is available, what is missing, and the cheapest
pre-registerable numerical pre-check (spec only, DO NOT run big).**

**This is the FIFTH "SAME VALUE, WRONG OBJECT" front** (prior four: keystone F-form ·
holonomy-as-adjoint · U(1)-vs-SU(2) winding · 2/π bare-vs-renormalized-jump; `CANON_LOCK_2026-07-05.md:76`).
The trap here is the biggest yet: reading "shares the value `2/π` and a sign-flip at `2/π`" as "is the
same dynamical object." The referee habit applies to ourselves. Every claim below is tagged, and the
objects are named: **[K-FLOW]** the Kosterlitz RG trajectory in scale, vs **[CLR-FLOW]** the CLR
relaxation in time; **[BARE-K]** / **[EFF-K_eff]** / **[RENORM-Υ]** the three couplings
(`L1_STIFFNESS_SCOPING_2026-07-05.md:24–28`).

**Tiers (never rounded up):** **PROVEN** (Lean kernel, blessed-three axioms, no sorry) ·
**DERIVED** (composed on paper from labelled inputs) · **EMPIRICAL** (measured, provenance cited) ·
**SUGGESTED** (an observation in the data, not adjudicated) · **HYPOTHESIS** (a named open link) ·
**IMPORTED** (external constant/identification taken, not derived) · **STANDARD** (textbook 2D-XY /
BKT) · **DISANALOGY** (a structural mismatch, established) · **OPEN/FRONTIER** (not established).

---

## 1. STANDARD — the Kosterlitz RG flow (the object we are testing against)

**[STANDARD]** The Kosterlitz–Thouless recursion relations for the 2D XY model, in the stiffness `K`
(dimensionless renormalized coupling `= Υ/T`) and the vortex fugacity `y = e^{−βμ_core}`:

> `dK⁻¹/dl = 4π³ y²`      (equivalently `dK/dl = −4π³ K² y²`)
> `dy/dl   = (2 − πK) y`

- **Independent variable `l = ln(L/a)`** — the RG SCALE (coarse-graining / length). Not time.
- **Fixed LINE `y = 0`** for every `K` (a *line* of fixed points, all marginal in the `K`-direction:
  on `y=0`, `dK⁻¹/dl = 0`, so `K` does not move).
- **Critical endpoint `K = 2/π`**, where the fugacity eigenvalue `(2 − πK)` changes sign:
  - `K > 2/π`: `y` is **IRRELEVANT** → flows to `y=0` at finite `K_R > 2/π`. Bound-pair / QLRO phase.
  - `K < 2/π`: `y` is **RELEVANT** → grows, vortices unbind → disordered.
  - `K = 2/π`: marginal. The separatrix enters the endpoint `(K,y) = (2/π, 0)` from **above**.
- The transition is driven by the **`y²` back-reaction**: the *only* thing that renormalizes `K` down
  is the `4π³ y²` term (dielectric screening by bound pairs). At the transition this term is **O(1)** —
  it carries the whole `[BARE-K] → [RENORM-Υ]` collapse (`L1_STIFFNESS_SCOPING_2026-07-05.md:80–88`:
  square-lattice `1.12 → 2/π`, split ≈0.25 spin-wave + ≈0.23 vortex-pair).

The integral form of the first equation is the object the corpus already imported for the α VP running
(`1/K_R(l) = 1/K_bare + 4π³∫₀^l y(l′)² dl′`, `L1_STIFFNESS_SCOPING_2026-07-05.md:72–76`;
`VORTEX_VP_SCOPING.md:57`). **The two load-bearing structural facts of [K-FLOW]:** (i) `l` is a scale,
(ii) the transition lives in a *running* `y` whose `y²` term is the O(1) driver.

---

## 2. THE PROGRAM SIDE — CLR per-bond flow, A9′ noise, and the defect content

### 2.1 [CLR-FLOW] — the per-bond coupling relaxation (kernel + cert)

**[PROVEN, `CLR.lean` N-CLR-GRAD; paper.tex:733]** The CLR is gradient DESCENT on a per-bond
potential, in physical **time `t`**:

> `K̇ = η[R₀(K)·c_ij − 2K/r] = −η V′(K)`,   `V(K) = −c_ij·ln I₀(K) + K²/r`.

- **Independent variable `t`** — physical time, a RELAXATION, not a coarse-graining scale.
- **Single point attractor** at the well `K*` (`R₀(K*) = 2K*/(r·c_ij)`). Verbatim from the repel cert
  (`certs/clr_repulsion/repel_cert.py`, PASS; reproduced here):
  - `R₀(2/π) = 0.30320246`  (verified: `I₁/I₀` at `2/π`, matches to 1e-8)
  - `bulk well K* = 2.7242`  (at emergent budget `r* = 6.92`; `> 2/π` by 4.3×)
  - `drift at K_BKT (/η) = +0.119208`  (verified: `R₀(2/π) − 2(2/π)/6.92 = +0.11921`)
  - `d(K̇)/dK at K_BKT = +0.142782`  (verified: `R₀′(2/π) − 2/6.92 = +0.14278`, `> 0` ⇒ REPELS)
  *(The paper's chiral-geometry budget `r* = 5.905` gives a nearer well `K_eq = 2.112`, `paper.tex:748`;
  the well location is `r`-dependent but `K* ≫ 2/π` and the `+0.11921` REPEL at `2/π` are robust.)*
- **`2/π` is a HILLTOP (repeller) of [CLR-FLOW]**, not a fixed point. Single-λ self-tuning to `2/π` is
  REFUTED (LT-214; `CANON_LOCK_2026-07-05.md:70`). The flow pushes `K` **UP, toward the confined side
  `K > 2/π`**, into the well.

### 2.2 A9′ — the noise / temperature knob (β = K/D)

**[EMPIRICAL / DESIGN]** A9′ cycles the noise `D` (temperature) fast around the slow `K`:
`D = 1.5 / 0 / 0.05` for NOISE / CONSOLIDATE / ANNEAL (`LT_1_20_REVIEW.md:22`); `β := K/D` is the
effective coupling (LT-18, IMPORTED). Global `β` is ORDERED (`≫ 2/π`) in every phase
(`L1_STIFFNESS_SCOPING_2026-07-05.md:116–118`); the marginal `[EFF-K_eff] = 2/π` lives in the
single-vortex CORE sector, not the bulk (`EDGE_LAW_PINNING_2026-07-04.md:222–227`, gap G2).

### 2.3 The vortex / defect content — WHAT PLAYS `y`?

Three candidates, none clean:
- **(a) 1−C coherence deficit.** Mixes spin-wave AND vortex fluctuations; it is NOT the pure vortex
  fugacity. Over-counts (spin waves aren't defects).
- **(b) incoherent/defect-bond fraction** (bonds with `c_ij < τ* = R₀(2/π) = 0.3032`,
  `EDGE_LAW_PINNING_2026-07-04.md:104`). Closer to a vortex-core density, but a per-bond incoherence
  COUNT, not the topological-defect fugacity `e^{−βμ_core}`.
- **(c) the forced geometric fugacity** the Coulomb-gas route actually computed:
  `y₀ = R₀(2/π)⁶ = 7.7696×10⁻⁴` (`VORTEX_VP_SCOPING.md:65`; verified inline: `0.3032^6 = 7.770e-4`).
  This is the minimal diamond vortex = a `2π` winding round one girth-6 hexagon. **[IMPORTED, computed]**

**The decisive fact about the program's `y` (§4 uses it):** candidate (c) is a **geometry-FORCED
CONSTANT**, not a running RG variable. The KT screening it induces is
`x_vortex = 4π³ y₀² L_eff ≈ 3.0×10⁻³` (verified inline, `L_eff≈40`;
`L1_STIFFNESS_SCOPING_2026-07-05.md:173–180`) — **negligible, O(10⁻³)**. In the program the `y²`
back-reaction is NOT the driver; it is a `~0.3%` correction. This is the exact opposite hierarchy from
[K-FLOW], where the `y²` term is the O(1) transition driver.

---

## 3. THE MAPPING ATTEMPT — both flows side by side

| feature | [K-FLOW] Kosterlitz | [CLR-FLOW] CLR + A9′ | verdict |
|---|---|---|---|
| independent variable | RG **scale** `l = ln(L/a)` | physical **time** `t` | **DISANALOGY** (coarse-graining ≠ relaxation) |
| `K`-direction fixed set | a **LINE** `y=0`, marginal in `K` | a single **POINT well** `K*≈2.72` (attractor) | **DISANALOGY** |
| what moves `K` | ONLY the `4π³y²` back-reaction (O(1) at T_c) | the O(1) potential drift `R₀(K)−2K/r` (the DRIVE) | **DISANALOGY** — the drive is the novelty |
| `y` variable | RUNNING relevant/irrelevant fugacity | FORCED constant `y₀=R₀(2/π)⁶`; back-reaction O(10⁻³) | **DISANALOGY** |
| relevance flip at `2/π` | `dy/dl=(2−πK)y` vanishes at `K=2/π` | `F(R)=(πK_eff−2)ln(R/a)` vanishes at `K_eff=2/π` | **IDENTITY — but by IMPORT (see below)** |
| which side the point sits on | approached as a marginal ENDPOINT from above (attraction) | held at a WALL by constrained ASCENT, `μ>0` (repulsion into boundary) | **DISANALOGY of mechanism**, consistent in DIRECTION |
| pinning value | `K_R(T_c⁻) = 2/π` = renormalized jump | `[EFF-K_eff] = 2/π` = frozen-PLM local mean | same value; **[H-STIFF] gap** whether same object |

### 3.1 The coordinate change `(K, defect-density) → (K_R, y)` — the request is ILL-POSED

A coordinate change relates variables **at a fixed independent variable**. Here the independent
variables themselves do not map: [K-FLOW] evolves in scale `l`, [CLR-FLOW] in time `t`. There is no
established dictionary `l ↔ t`. To claim identity one would have to show that CLR time-relaxation
reproduces the *scale-by-scale* running `K_R(l)` of the KT recursion — and it does not: CLR relaxes to a
point in coupling-space, it does not coarse-grain. **So the "coordinate change" the span asks for is not
merely unfound — it is ill-posed at the level of the independent variable.** What CAN be aligned is the
FIXED-POINT CONDITION (the `y`-relevance boundary), not the flow. This is the crux of the same-object
guard: same fixed point ≠ same flow.

### 3.2 What MATCHES (and why the match is weaker than it looks)

**The relevance flip at exactly `2/π`.** Verified inline: at `K = 2/π`, the Kosterlitz eigenvalue
`2 − πK = 0.000000` and the vortex free-energy coefficient `πK − 2 = 0.000000` — **exact negatives,
both vanishing at `2/π`.** For `K > 2/π`: `y` irrelevant (`dy/dl < 0`) AND `F → +∞` (vortex confined).
For `K < 2/π`: `y` relevant AND `F → −∞` (pairs proliferate). This is the SAME marginal condition.

**But this match is IMPORTED, not independent.** The program's `F(R) = (πK_eff − 2)ln(R/a)` IS the
Kosterlitz vortex free energy — it is kernel-stated as such (`VortexMarginality.lean:vortex_marginality`,
PROVEN: three regimes + `K=2/π` the unique marginal coupling; `CANON_LOCK_2026-07-05.md:89`), and the α
paper's part (ii) cites Kosterlitz for it (`paper.tex:751`, `\cite{Kosterlitz1974,NelsonKosterlitz1977}`).
`K_BKT = 2/π` is the program's SINGLE IMPORT (A9, `CANON_LOCK_2026-07-05.md:29`). So "the relevance flip
matches at `2/π`" is the *same physics written twice*, not two flows that independently coincide. **It
cannot be counted as evidence for a flow-identity.** (This is A8: the α paper "derived the same pinning
informally" — role audit, not a new correspondence.)

**The one genuinely non-trivial partial match — the CLR ascent DIRECTION.** Beyond the imported `F(R)`
sign, there is a second, independent sign fact: the CLR drift at `2/π` is `+0.11921 > 0`, pushing `K`
toward `K > 2/π` — the **vortex-IRRELEVANT / confined side**. So the substrate's *own* dynamical drive
points to the same side Kosterlitz calls ordered, and a legality ceiling holds it at the edge from that
side. The direction of the CLR ascent is consistent with the Kosterlitz relevant/irrelevant split.
**[SUGGESTED — the strongest piece of the bridge; a direction-consistency, NOT a flow-identity.]**

### 3.3 What DIFFERS (established disanalogies)

1. **Independent variable** (§3.1): scale vs time. **[DISANALOGY]**
2. **`K`-fixed-set:** marginal line (K-FLOW) vs point attractor `K*≈2.72` (CLR-FLOW). The CLR **DRIVE**
   `R₀(K)−2K/r` has NO Kosterlitz counterpart. "The drive IS the novelty." **[DISANALOGY]**
3. **`y` is a forced constant** in the program (`y₀=R₀(2/π)⁶`), a running RG variable in Kosterlitz; the
   program's `y²` back-reaction is O(10⁻³), not the O(1) driver. **[DISANALOGY of hierarchy]**
4. **Pinning MECHANISM is OPPOSITE:** Kosterlitz *attracts* to a marginal endpoint (`f`-flat on the
   line); the Edge Law *repels* into a wall — `edge_law_pinned` proves the operating point is a BOUNDARY
   optimum with `f′ ≠ 0`, `μ = +0.1192η > 0`, **explicitly NOT attraction to a minimum**
   (`VortexMarginality.lean:146`, PROVEN; `EDGE_LAW_PINNING_2026-07-04.md:19–21`). Attraction vs
   constrained-ascent-into-a-ceiling are different geometries that happen to terminate at the same value.
   **[DISANALOGY of mechanism]**

### 3.4 "bare = renormalized at the fixed point by construction" = [H-STIFF] in disguise

The deepest reading of the span — the substrate physically implements its own renormalization, so
bare = renormalized at the rest state — is **exactly the open prize link L1 [H-STIFF]** restated:
`[EFF-K_eff] = [RENORM-Υ]/D` up to `O(x)` (`paper.tex:773`; `L1_STIFFNESS_SCOPING_2026-07-05.md:190–201`).
It is **HYPOTHESIS**, scoped to hold only in the COLD phase to `O(1%)` (`x_sw ≈ 0.006`,
`x_vortex ≈ 0.003`); it FAILS at O(1) on a frozen-J thermal lattice — the v1 measurement of `1.12 ≠ 2/π`
(`EDGE_MEMORY_V2_VERDICT_2026-07-05.md:39–41`, D4). **So the substrate does NOT run the KT recursion.**
What is true (scoped): at a cold frozen PLM the dressing is small, so the resting value is *close to* the
renormalized `2/π`. That is "thermal fluctuations are quenched at the rest state," NOT "the substrate
executed the RG flow."

### 3.5 HONEST VERDICT — **PARTIAL-CORRESPONDENCE (fixed point), DISANALOGY (flow)**

> The CLR/A9′ flow is **NOT** the Kosterlitz RG flow in different coordinates. It **rests AT the
> Kosterlitz fixed point `2/π`, by a different (constrained-ascent) mechanism, in a different variable
> (time not scale), with a forced-constant fugacity not a running one.** The shared marginality
> condition at `2/π` is an **IDENTITY by IMPORT** (the same `F(R)`), hence not independent evidence.
> The one non-trivial partial match is the **direction-consistency** of the CLR ascent with the
> vortex-irrelevant side (**SUGGESTED**). "Bare = renormalized at the fixed point" is **[H-STIFF]
> (HYPOTHESIS), scoped ~1% cold** — not "implements its own RG." **The identity claim, capped at its
> evidence, is: same value, same marginality condition (imported); different dynamical object.** This is
> the fifth same-value-wrong-object catch — logged, held at PARTIAL.

---

## 4. L2 / T-PD SCOPING — what the dynamics theorem needs

The Edge Law is a **conditional** (statics): *IF the loop's fixed point is a local optimum of (P), THEN
it lives on the edge `2/π` with `μ > 0`* (`EDGE_LAW_PINNING_2026-07-04.md:7–10`,
`VortexMarginality.lean:edge_law_pinned`, PROVEN). L2 must prove the **antecedent** — that the full
three-timescale loop actually converges to the KKT point of (P) = the boundary.

### 4.1 What the theorem needs (T-PD, `UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md:197–235`)

Three-timescale a.s. convergence of `(K_n, μ_n)` to the KKT set of (P), with the fast empirical law → `ρ_{β,K*}`:
```
fast    (rate a):  θ  — Langevin at fixed (K,D), samples ρ_{β,K}       [Gibbs sampling]
slow    (rate b):  K̇ = −η∇_K[E_eff + V_cost + μᵀg],  ∇_K E_eff via Hellmann–Feynman
slowest (rate c):  μ̇ = γ[g(K)]₊ dual ascent,  μ ← [μ + c·g(K)]₊     (g = K_eff − 2/π)
```

### 4.2 Assumptions AVAILABLE (kernel / established)

| need | available | tier / node |
|---|---|---|
| fast layer reaches a coherent rest state (the `ρ` to average over) | `kuramoto_converges_to_PLMs` (global Kuramoto, UNCONDITIONAL) | **PROVEN** `KuramotoFlowGlobal.lean` |
| fast landscape locally convex at a coherent PLM (isolated equilibrium, H2) | E1 STATE-half: clamped Hessian = grounded weighted Laplacian, PD under coherent weights | **PROVEN** `GroundedLaplacian.lean grounded_quadform_posDef` (B3) |
| the target KKT/boundary set | `edge_law_pinned`: `f′≠0` ⇒ boundary, `μ>0` | **PROVEN** `VortexMarginality.lean:146` |
| the boundary locus = `2/π` | `band_edge_is_KBKT`, `band_edge_D_high` (R₀ injectivity) | **PROVEN** `BandEdge.lean:52,67` |
| H5 constraint qualification (`∇I_φ≠0` on edge) | `R0_strictMonoOn` / `R0_deriv_pos` (χ>0) | **PROVEN** `R0Monotone.lean:215` |
| slow-field gradient has a certified form (H2, finite ensemble) | score identity `∂_K⟨L⟩ = β·Cov_free(L,∂_K u)` | **PROVEN** `FiniteTempEP.lean` (B1) |

### 4.3 MISSING lemmas (the gap list, ordered by how binding)

1. **The T-PD core itself (G3) — new mathematics.** The conjunction of (i) THREE timescales with a
   projected dual, (ii) non-convex `E_eff` (KKT-point, not global-optimum, convergence), (iii) the fast
   kernel depending on the slow `K` through BOTH landscape AND temperature `β = K/D`, (iv) the
   `g`-specific boundedness. **No corpus or standard result covers it.** Borkar two-timescale is a
   TEMPLATE, not a proof; its exact chapter/theorem numbers are UNPINNED
   (`UNIFIED_...:188–195,228–235`). **[FRONTIER]**
2. **H1 uniform fast ergodicity (LSI) on the feasible set — and it is MORE BROKEN than UNIFIED admits.**
   UNIFIED §2.3 offers LT-18 §7.3's global LSI bound as the corpus-internal sufficient condition
   (`UNIFIED_...:204–209`) — **but `CANON_LOCK_2026-07-05.md:40` (B6) records that LT-18 §7.3's LSI is
   FALSE as a global low-noise statement** (twisted-state counterexample), repaired only LOCALLY
   (Bakry-Émery). So H1 needs a **local-basin LSI lemma on the coherent feasible set**, not the broken
   global one. UNIFIED §2.3 predates the B6 erratum and cites the refuted bound. **[MISSING — flag the
   staleness]**
3. **Fast-layer isolated-Lipschitz-equilibrium lemma.** Borkar's fast-ODE hypothesis needs a
   *locally-unique* equilibrium `λ(K)`, *Lipschitz in K*. `kuramoto_converges_to_PLMs` gives convergence
   to *a* PLM, but PLMs are generically a MANIFOLD (continuous phase symmetry / multiple basins), not an
   isolated point varying Lipschitz-continuously with `K`. **This is precisely the gap between "converges
   to a PLM" (have) and "converges to a unique `λ(K)` Lipschitz in `K`" (need).** **[MISSING]**
4. **H4 μ-boundedness (G5).** The dual can blow up on a thin feasible set; unproven. A projection ceiling
   is the fallback but weakens T-PD (`UNIFIED_...:214–215,454–455`). **[MISSING]**
5. **H6 state-dependent-temperature term.** The `S_G·D/K²` correction must be included in the slow field
   or proven `O(negligible)` on the band (named lemma, G4; `UNIFIED_...:222–223`). **[MISSING]**
6. **G2 sector-correct collective `g`.** The scalar `g = K − 2/π` is a 1-D stand-in; the real wall
   (per-core-bond vs vortex-count floor vs Fiedler-budget split) is OPEN
   (`EDGE_LAW_PINNING_2026-07-04.md:222–227`). The KKT point the dynamics lands on must be the REAL
   constraint. **[MISSING / FRONTIER]**
7. **[H-STIFF] / L1** (§3.4). Even a proven T-PD lands on "`[EFF-K_eff] = 2/π`"; that equals the physical
   renormalized jump only if L1 holds at the rest state. **[HYPOTHESIS, the other prize link]**

### 4.4 The cheapest numerical PRE-CHECK — SPEC ONLY, DO NOT RUN BIG

**Question:** does a small CLR + band-constrained three-timescale sim actually converge to the boundary
(`K_eff → 2/π`, `μ → +0.1192η`), or does it rest interior (at the well `K*`, `μ→0`)? This does NOT prove
T-PD — it FALSIFIES the Edge-Law *dynamics* if the loop rests interior, and it is the dynamics analogue
of the L1 §4.4 statics ρ-check.

**Rig (small).** `L = 16–32` 2D-XY (or diamond) patch.
- fast: Langevin `θ` at fixed `(K,D)`, `n_fast` steps → samples `ρ_{β,K}`;
- slow: per-bond CLR `K̇ = η[R₀(K)c − 2K/r]` MINUS the dual pull `−μ∇g`, `n_K` fast-blocks per K-step;
- slowest: `μ ← [μ + c·(K_eff − 2/π)]₊`, with `c/b → 0` (timescale separation).

**Three objects to read (NAME each):** `[BARE-K]` CLR-frozen local mean · `[EFF-K_eff]` the coupling
entering `g` · the dual `μ`.

**Pre-registered BOTH-WAY tokens (freeze BEFORE launch — copy the v2 gate `prereg_committed()`,
`edge_memory_v2.py:1093–1110`: the run REFUSES `--run` unless the prereg is git-committed CLEAN):**

| token | condition | reading |
|---|---|---|
| **T-PD-BOUNDARY-CONSISTENT** | `K_eff → 2/π` (tol); `μ → +0.1192η > 0` (cert pass-band); `μ` bounded; fast law a legal PLM | numerical support for the antecedent |
| **EDGE-LAW-DYNAMICS-REFUTED** | `K_eff → K*≈2.72` (or any `≠2/π`) with `μ → 0` | the loop rests INTERIOR — the statics conditional is vacuous |
| **H4-FAILS-EMPIRICALLY** | `μ` unbounded / limit-cycles | μ-boundedness (G5) is the binding gap; a projection ceiling is mandatory |
| **TIMESCALE-INSUFFICIENT** | `(K,μ)` does not settle | rig verdict (need larger `a≫b≫c` separation), not physics |

**Guards (import the v2 lessons):** (1) timescale-separation SWEEP (vary `b/c`) — a boundary result must
be robust, else it is a transient; (2) ≥3 seeds; (3) read `μ(t)` history-dependence (integral action,
UNIFIED P2) — `μ` should track `∫g`, not instantaneous `g`; (4) confirm the fast law is a coherent PLM
(not a decohered state trivially satisfying `g`); (5) compare converged `μ` to the cert `+0.1192η` as a
**quantitative pass-band**, not just sign. **Cheap/decisive:** `O(N)` per fast step, `L≤32`; converts
"the antecedent is unproven" into "numerically supported / refuted at bench scale with a pre-committed
band."

---

## 5. VERDICT + the ordered next-theorem list for the bridge

### 5.1 Verdict (tiered — the identity claim held at its evidence)

- **Is CLR/A9′ the Kosterlitz RG flow in different coordinates?** **NO — DISANALOGY at the flow level**
  (scale≠time; point-attractor+drive ≠ marginal-line; forced-constant≠running fugacity;
  constrained-ascent≠endpoint-attraction). **[DERIVED, four established disanalogies]**
- **Does it share the Kosterlitz fixed point / marginality condition?** **YES — IDENTITY by IMPORT**
  (same `F(R)=(πK−2)ln(R/a)`, same flip at `2/π`); not independent evidence. **[IMPORTED]**
- **The one non-trivial partial match:** the CLR ascent direction agrees with the vortex-irrelevant
  side. **[SUGGESTED]**
- **"Substrate implements its own renormalization (bare=renorm at the fixed point)"?** **= [H-STIFF],
  HYPOTHESIS, scoped `~1%` cold.** NOT established; the substrate does not run the KT recursion, it rests
  where thermal dressing is quenched. **[HYPOTHESIS]**
- **Net:** the RG bridge is a **PARTIAL-CORRESPONDENCE anchored at a shared, imported fixed point** — the
  correct headline is "*rests at the Kosterlitz edge by constrained ascent*," not "*is the Kosterlitz
  flow*." The 5th same-object risk is logged and held at PARTIAL.

### 5.2 Ordered next-theorem list (the α↔homeostat prize = BOTH L1 and L2; do the cheap falsifiers first)

| # | item | tier target | why here |
|---|---|---|---|
| 1 | **T-PD boundary pre-check** (§4.4) | EMPIRICAL | cheapest; gates whether the antecedent is even TRUE before investing in the G3 proof. Both-way tokens; v2 gate. **DO FIRST.** |
| 2 | **L1 ρ = K_R/K_eff bench check** (`L1_STIFFNESS §4.4`, arms A/B/C) | EMPIRICAL | decides [H-STIFF] cold-phase to `O(1%)` + the band-selectivity escape. Independent of #1. |
| 3 | **v3 clean helicity leg** (hardened equilibration, ≥3 seeds) | EMPIRICAL | upgrades D5 (jump at the true edge) from SUGGESTED → certified; the single remaining Column-B measurement (`EDGE_MEMORY_V2_VERDICT_2026-07-05.md:50`). |
| 4 | **Fast isolated-Lipschitz-equilibrium lemma** (strengthen `kuramoto_converges_to_PLMs` to locally-unique `λ(K)`, Lipschitz in `K`) | PROVEN (kernel) | Borkar's fast-ODE hypothesis; gap #3 of §4.3. |
| 5 | **Local-basin LSI (H1 repair)** — Bakry-Émery on the coherent feasible set, NOT the refuted global LT-18 §7.3 | PROVEN (kernel) | B6 erratum makes this MANDATORY; gap #2. |
| 6 | **μ-boundedness (H4/G5)** or a projection-ceiling T-PD variant | PROVEN (kernel) | gap #4. |
| 7 | **H6 state-dependent-temperature negligibility** | DERIVED/PROVEN | gap #5. |
| 8 | **G2 sector-correct collective `g`** | DERIVED/PROVEN | gap #6; makes the KKT point the REAL constraint. |
| 9 | **T-PD proper (G3)** — assemble 4–8 into a.s. KKT-set convergence | FRONTIER (new math) | Borkar template; pin the theorem numbers. |
| 10 | **Composition**: L1(#2) + T-PD(#9) + v3(#3) ⇒ Edge-Law unconditional AND landing on the RENORMALIZED `2/π` = the unification E3 (both links closed) | HYPOTHESIS → DERIVED | only THEN is "rests at the fixed point" promotable — and even then to PARTIAL (constrained-ascent), never to flow-identity. |

**The standing guard (restated for this front):** never let the shared value `2/π` + shared marginality
condition be read as "same dynamical object." Name which coupling every claim is about
(`[BARE-K]` / `[EFF-K_eff]` / `[RENORM-Υ]`) and which flow (`[K-FLOW]` scale vs `[CLR-FLOW]` time). Every
prior same-object catch produced a DEEPER result than the naive claim; this one produces the honest
bridge headline — *rests-at-the-edge*, not *is-the-flow*.

---

*Sources (file:line, load-bearing, verified on disk 2026-07-05):
`papers/publication/coherence_lattice_alpha/paper.tex:733,741,748,751–765,773` (CLR potential; vortex
marginality theorem; `F(R)=(πK_eff−2)ln R`; [H-STIFF]) ·
`foundation/Foundation/Rung0_Substrate/VortexMarginality.lean:146` (`edge_law_pinned`, PROVEN),
`:vortex_marginality` (three regimes, PROVEN) ·
`foundation/Foundation/Rung0_Substrate/BandEdge.lean:52,67` (`band_edge_is_KBKT`, `band_edge_D_high`,
PROVEN) · `.../CLR.lean` (N-CLR-GRAD, PROVEN) · `.../GroundedLaplacian.lean` (E1 STATE-half, PROVEN) ·
`.../KuramotoFlowGlobal.lean` (`kuramoto_converges_to_PLMs`, PROVEN) · `.../R0Monotone.lean:215`
(`R0_strictMonoOn`, PROVEN) · `certs/clr_repulsion/repel_cert.py:44–62` (CERT: drift +0.119208, slope
+0.142782, well 2.7242 — all reproduced inline) · `foundation/docs/EDGE_LAW_PINNING_2026-07-04.md:7–10,19–21,222–227,266–289`
(statics conditional; G2; the dynamics-half gap list) ·
`foundation/docs/UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md:178–235,447–455` (T-PD statement H1–H6;
G3/G5) · `foundation/docs/L1_STIFFNESS_SCOPING_2026-07-05.md:24–28,72–88,116–118,173–201` (the three
couplings; bare→renorm; forced fugacity; [H-STIFF] lemma) ·
`foundation/docs/CANON_LOCK_2026-07-05.md:29,40,70,76,89` (A9 import; B6 LSI erratum; LT-214; same-object
guard; kernel nodes) · `foundation/docs/EDGE_MEMORY_V2_VERDICT_2026-07-05.md:39–41,50` (D4/D5) ·
`papers/publication/coherence_lattice_alpha/VORTEX_VP_SCOPING.md:57,65` (KT screening integral; `y₀=R₀⁶`)
· `.../ALPHA_RIGOR_INVESTIGATION_HANDOFF.md:55` (Coulomb-gas dielectric → `K_R→2/π`) ·
`foundation/experiments/ep_kuramoto/edge_memory_v2.py:1093–1110` (the `prereg_committed()` gate to copy).
IMPORTS carried: `K_BKT = 2/π` (Nelson–Kosterlitz universal jump, `[RENORM-Υ]`); `β=K/D` as effective
coupling (LT-18); the KT screening integral (RIGOR route).*
