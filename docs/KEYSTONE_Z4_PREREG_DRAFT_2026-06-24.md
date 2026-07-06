# KEYSTONE PRE-REGISTRATION (DRAFT): does z=4 / d=3 crystallize from coherence ascent?

**STATUS: DRAFT — FRONTIER — NOTHING CLAIMED. NOT YET RUN. NOT YET FROZEN.**

*Scoping/thinking document, 2026-06-24. This drafts the pre-registration for the program's
decisive keystone experiment — Conjecture S ("the whole game", `COHERENCE_FIRST_FOUNDATION.md`
§5:200-219) — in both its local and global forms. It diagnoses exactly why the first attempt
degenerated (`certs/z4_capital/` — B_fb ≡ 0 on bipartite graphs), analyzes candidate observables
that do not degenerate, and proposes the frozen protocol. **No simulation for the verdict has been
run. Every numeric in this doc is either (a) a cited corpus value with file:line, or (b) a
verification computed fresh during this scoping pass and labeled as such.** Per the program's
pre-registration discipline (STATE.md:163-167: observable + verdict fixed blind, adversarial
verification substituting for human blind-approval), this draft becomes the frozen protocol only
after an independent adversarial pass signs off on §4 — until then it binds nothing.*

**Discipline inherited:** verify before assert; run every number; a negative result is a result;
never round a label up. (STATE.md:177-183 Process note; foundation METHODOLOGY.)

---

## 1. The question, both forms

### 1.1 Why this is the keystone

Conjecture S (`COHERENCE_FIRST_FOUNDATION.md:202-207`): plastic coupling (A_K) under coherence
ascent (Theorem L) drives the multiplicity to crystallize the coupling structure — graph, effective
spatial dimension, oscillator target space — that maximizes *sustainable coherence capital*; the
observed configuration (d=3, SO(3), dynamical-K) is the global attractor. Status: **OPEN — the
keystone** (spine:209-213). Closing it moves dimension, the graph, and z=4 "from the axiom column
to the theorem column — and with them, the whole program from 'selected' to 'derived'"
(spine:211-213).

Today z=4 is **hand-fed in 100% of experiments** (`genesis.rs:90` = `DiamondGraph::cubic_3d(l)`,
verified this pass; spine:356-357) and labeled **✗ hand-fed** in the constant-to-rung map
(spine:320). The α skeleton `1/V = R₀⁻⁴ = 118.32` (~97% of ln(1/α)) rests on this exponent
(`EXP_Z4_EMERGENCE_SPEC.md:90-92`). `OPEN_DERIVATIONS.md:64-69` lists graph crystallization as
keystone #1 of two; `:81` lists `z=4` under "Imported, not derived."

Every *selection* route fails (spine:215-219): the simplex/Dirac argument forces only z≥3 +
no-antipodes; propagator matching is circular; the metastable band has no z-selectivity.
What IS proven (in this repo's Lean, kernel-certified): the **floor** z ≥ d+1 for bipartite
NN bonds spanning ℝ^d and its **saturation** by the diamond simplex —
`Foundation/Rung2_Matter_3D/BravaisBound.lean:118-136` (`bravais_rank_bound`,
`diamond_z_ge_four`, `bravais_bound_tight`, `diamond_tetrahedron_spans`), with the honest scope
comment at `BravaisBound.lean:116-118`: "NOT the (open) dynamical selection of z = exactly d+1."
The gap between "z≥4 proven, z=4 achievable" and "z=4 *selected by the dynamics*" is exactly
this experiment.

### 1.2 Local form

> At the living operating point (K tied to K_BKT = 2/π), does the **equiangular tetrahedron
> (z=4 simplex)** *strictly* maximize **native coherence capital** — I_φ / PLV / C, never energy,
> never an imported fermion/Coulomb criterion — over the fixed competitor set of equal-length,
> ℝ³-spanning, non-antipodal bond geometries
> {z=3 octant tripod, z=4 simplex, non-antipodal z=5 cone, z=6 trigonal antiprism, hyperhoneycomb}?

Source: spine:445-449 (the block-quoted "one experiment"); pre-registered local spec
`EXP_Z4_EMERGENCE_SPEC.md:107-120` (claim + PASS/FAIL/AMBIGUOUS). The observable pre-commitment
(native capital, never energy) is load-bearing because **energy provably selects FCC z=12**
(LT-82 Thm 6.1, `3d_geometry_selection_theorem.md:291`; spec:130-132) — an energy-judged
experiment would "disprove" z=4 trivially and wrongly.

### 1.3 Global form

> Replace the hard-coded diamond with an amorphous/random initial graph (or a CLR-on-connectivity
> rule that evolves the edge set) and test whether local d→3 and z→4 emerge.

Source: spine:458-469 (the experiment statement at :463-465). Its falsifier, stated in the spine itself (:465-467): *"if nothing near
diamond/z=4 crystallizes from a generic graph, then d=3/z=4 are permanently inputs and
'self-interference generates the graph' (Axiom G's graph-half, Conjecture S) is false."*
The local form is the bounded, runnable-now question; the global form is the unbuilt rung
(§6 below). A local PASS makes the global experiment worth its cost; a local FAIL redirects it.

---

## 2. Diagnosis of the blocker: why B_fb = 1−μ₂ ≡ 0 on the competitor set

### 2.1 The observable and the exact spectral reason

The canonical richness factor ρ = N_active · K̄ · B_fb · (1 + β·NPD) (LT-01 Def 1.10,
`coherence_lattice/metrics/canon_metrics.py:464-483`) contains the feedback bandwidth
**B_fb = 1 − μ₂(P_active)**, where P = D⁻¹W is the K-weighted random-walk matrix and μ₂ is the
**second-largest eigenvalue MAGNITUDE** (SLEM) — `canon_metrics.py:202-275`, the magnitude-sort
at `:262-267`.

**The spectral fact:** on a connected bipartite graph, the walk operator's spectrum is symmetric
under λ ↔ −λ (the walk is 2-periodic: the sublattice-alternating vector ε_i = ±1 satisfies
Pε = −ε, and conjugation by diag(ε) maps P → −P's spectrum onto itself). Hence **−1 ∈ spec(P)
exactly**, so μ₂ = |−1| = 1 and **B_fb = 0 identically — for every bipartite graph, regardless of
geometry, coordination, or coupling values.**

**Verified fresh this pass** (numpy, periodic minimum-image patches): diamond (L=3, N=216),
SC (L=6, N=216), BCC (L=5, N=250) all have min eig(P) = −1.000000 exactly;
B_fb(SLEM) = {7.8e-16, −1.8e-15, −2.2e-16} — zero to machine precision. This reproduces the
blocked run: `certs/z4_capital/z4_capital_result.json` has B_fb ∈ [9.3e-14, 1.15e-13] and
C/N ∈ [1.9e-15, 2.3e-15] across all three lattices, verdict `:145`:
"DEGENERATE / EXPERIMENT BLOCKED."

**Why the whole competitor set is bipartite:** bipartiteness is the *Dirac requirement* — the
chiral Bloch Hamiltonian H = [[0,f],[f*,0]] with protected nodal lines needs the two-sublattice
grading (spine:280-282; proven as `node_chiral_grading`, `Foundation/Rung2_Matter_3D/Dirac.lean:52-55`).
So the constraint that *defines* the admissible candidates annihilates the observable on all of
them. The cert's degeneracy guard (`z4_capital_cert.py:182-199`) correctly refused to rank
eigensolver noise; without it, a spurious "REVERSAL: diamond first" would have been declared from
~1e-13 numerical dust.

### 2.2 The general lesson (three parts)

1. **An observable degenerates on the competitor set whenever it is a function of a property
   shared by ALL admissible competitors.** Here: bipartite ⇒ spectrum symmetric ⇒ SLEM = 1.
   The dual failure mode is **monotone-triviality**: raw I_φ at fixed per-bond K is
   monotone-increasing in z in the documented MC regime (LT-82 §8,
   `3d_geometry_selection_theorem.md:250-256`: I_φ(dia)=0.905 < SC 0.941 < BCC 0.956 at r=5;
   spec finding 2, `EXP_Z4_EMERGENCE_SPEC.md:46-49`) — carrying information only about z, none
   about angular geometry. The design space is bracketed by these two traps:
   **degenerate-identical** (B_fb) and **monotone-trivial** (raw I_φ, energy).
   → Mandatory **pre-flight degeneracy audit** (§4.7 step 0) before any observable is frozen.

2. **The obvious repairs are not neutral.** The natural fixes for B_fb — signed λ₂ (exclude the
   structural −1 parity mode) or lazy walk P' = (I+P)/2 — both computed fresh this pass:
   B_fb(signed 1−λ₂) = **0.1340 diamond / 0.1667 SC / 0.1910 BCC**; lazy = exactly half those.
   Two consequences, both load-bearing:
   - For z-regular graphs, 1−λ₂(P) = λ₁(L_norm) = λ₁(L)/d_max — i.e. the repaired B_fb **is**
     LT-82's "NPD spectral ratio" (diamond value 0.134 matches
     `3d_geometry_selection_theorem.md:295` exactly). But LT-82 counts a LOW ratio as
     diamond-favoring ("sparser graph = deeper NPD", `:241`) while B_fb enters ρ multiplicatively
     as a POSITIVE factor — so repaired-B_fb **penalizes** diamond (slowest mixing), in direct
     tension with the NPD term. The capital product carries an internal tug-of-war; the verdict
     will hinge on the balance, and that balance must be frozen blind, not tuned.
   - **Discrepancy found (recorded, not resolved):** LT-82 `:295` claims λ₁/d_max = 0.134 "for
     both" diamond and BCC; fresh recompute gives BCC = 0.191 (L=5, N=250, NN periodic patch).
     Size- or definition-dependence suspected (these gaps scale ~L⁻²; see next item). Flagged
     upstream; does not block this pre-reg but the LT-82 BCC number should not be transcribed.

3. **Spectral-gap observables vanish in the thermodynamic limit.** 1−λ₂ ~ c_g·(2π/L)² for
   periodic patches (verified: SC L=6 analytic (1−cos(2π/6))/3 = 0.1667 = the measured value).
   Fixed-L comparisons therefore conflate geometry (the prefactor c_g) with finite size.
   Any gap-bearing observable must be compared at matched tiers with cross-tier consistency
   required, or via the size-free prefactor.

### 2.3 A second latent defect found this pass: the size-confound in `C_per_site`

The canon's K̄ = Σ_edges K σσ′ / (N_active² + ε) (`canon_metrics.py:140,193`) already carries a
1/N²: for a z-regular patch K̄ ≈ zK/(2N) — verified against the blocked run
(4·2.17/(2·216) = 0.0201 = the recorded K_bar, `z4_capital_result.json:18-21`). Hence
ρ = N_active·K̄·B_fb·(1+βNPD) is already ~intensive, and the cert's `C_per_site = C/N`
(`z4_capital_cert.py:135`) divides by N **again** — a spurious N⁻¹ that hands a ×(216/250)
penalty to BCC purely for having more sites. In the degenerate run this was masked by the B_fb
noise floor, but in any repaired rerun it would bias the verdict. **Fix frozen into §4: the
intensive capital is Ĉ = I_φ·ρ with the canonical K̄ (no further /N), and size-stability of Ĉ
across tiers is a mandatory pre-flight check.**

---

## 3. Candidate native observables that do NOT degenerate

Standing user requirement: resonance-NATIVE primitives only (phases, amplitudes, the K field,
PLV/I_φ, capital) — never embedding-derived geometry (memory:
`feedback_native_observables_2026_04_26`). Each candidate is assessed for: nativity, degeneracy
risk on the (all-bipartite) lattice panel, and bias from bipartite/non-bipartite asymmetry on the
finite-cluster panel (where some competitor realizations may acquire odd cycles when grown — a
non-bipartite competitor would get raw-SLEM B_fb > 0 *for free* while every bipartite candidate
gets 0: a systematic, not statistical, bias).

**A hard structural fact governing all candidates (stated before choosing):** scalar-phase
Kuramoto/XY dynamics on a graph is **embedding-blind** — the Hamiltonian sees only (adjacency,
K), never bond *directions*. A bare z-star is graph-isomorphic to K_{1,z} for ANY angular
arrangement, so on single-star realizations *every* angular candidate at fixed z degenerates
totally. Bond angles acquire physical meaning only through the **extended structure they
generate** (loop/girth structure, e.g. diamond's girth-6 hexagons; spectral dimension). This is
why realization must be extended-patch or grown-cluster (spec LOCKED §9.2,
`EXP_Z4_EMERGENCE_SPEC.md:17`), and why the non-antipodal constraint is physical (antipodal pairs
change the generated lattice). It also bounds what a phase-only experiment can ever claim: it
tests the *graph-topological* shadow of the angular geometry, not the embedding itself (see §6.4).

| # | Candidate | Native? | Degeneracy risk | Bipartite-asymmetry bias |
|---|---|---|---|---|
| A | Time-averaged equilibrium capital ⟨I_φ·ρ⟩ under the actual CLR flow, B_fb repaired to signed gap, K̄ canonical (no double-/N) | YES — all factors are functions of (θ, a, K, adj) | LOW after repair (spread verified at fixed L: 0.134/0.167/0.191); but composite: repaired-B_fb anti-diamond vs NPD pro-diamond tension (§2.2.2); β_npd=0.1 an unexamined weight; NPD integer/threshold-coarse; requires the partial-order regime (NPD>0) — a regime dial that must be frozen | Repair removes the raw-SLEM asymmetry exactly; MUST verify + report per-realization bipartiteness |
| B | Intensive I_φ / PLV at matched coupling (two legs: per-bond K=2/π locked; per-site budget z·K matched as fairness control) | YES — the primitive alignment observable | MODERATE: monotone-z trap documented in MC regime (LT-82 `:253-256`); the living regime *reversed* it once (leak, §4.1) — trap is regime-dependent, so the regime protocol must be frozen geometry-blind | None (I_φ is spectrum-free) |
| C | Spectral entropy / effective rank of the K-weighted Laplacian (engine metric `lattice_engine/src/npd.rs:186-210`, production default since 2026-05-05) | YES — spectrum of the substrate's own K field | LOW for degeneracy (uses the whole spectrum; symmetric spectra fine); MODERATE for monotone-triviality (band-structure-determined; may reduce to a smooth function of z — pre-flight required) | None significant |
| D | Sustained-coherence band width W_D = D_high−D_low over which the geometry holds I_φ ≥ τ_I with NPD ≥ 1 (the LT-03/07 noise-band machinery; `OPEN_DERIVATIONS.md:56`) | YES | LOW for degeneracy; risk is *overlap* (band edges differ less than seed scatter); band-edge thresholds = two more dials to freeze; the LT-03/07 tight constants are calibrated, not derived (`OPEN_DERIVATIONS.md:56`) — the instrument is empirical | None |
| E | Vortex-line persistence time (seeded line, survival under noise; machinery exists: `papers/publication/clr_bkt_soc/clr_vortex_kbulk_cert.py` pin_core path, verified) | YES — topological charge of the phase field | Does not degenerate, BUT: winding lives on plaquettes — girth 6 (diamond) vs 4 (SC/BCC) means the loop observable itself differs per lattice (subtle unfairness); ill-defined on non-tiling clusters — cannot run on the full spine panel (realizability gap, spec:64-71, bites hardest here) | Plaquette-definition asymmetry, worse than bipartite asymmetry |

**Assessment.** E is the most physics-meaningful (it operationalizes *why* Rung-2 promotion is
forced — persistent matter, spine:280-282) but cannot cover the competitor set; defer to a
follow-up on the lattice panel only. D operationalizes "**sustainable** coherence capital" —
Conjecture S's literal phrase (spine:205) — but multiplies compute by the sweep and adds two
threshold dials; adopt as SECONDARY-class robustness follow-up, not verdict-bearing in v1.
C is non-canonical (not the LT-01 C) — adopt as a reported diagnostic column, never the verdict.
**A and B are the verdict-bearing pair — and this is not a free choice: it is what the
2026-06-20 LOCKED record already fixed** (spec:16-19: "I_φ/PLV primary + per-site C secondary;
PASS requires both to agree"), amended only where the blocker forces repair (§4.2).

---

## 4. The pre-registration (PROPOSED FROZEN PROTOCOL — pending adversarial sign-off)

### 4.1 Disclosure: what has already been seen (the leak), and why the primary stays blind

The 2026-06-20 LOCKED section (spec:12-31) fixed observable and verdict **before any data**.
The diagnostic cert then ran and DEGENERATED — but its raw I_φ column was declared "a valid
signal" (`z4_capital_result.json:145`), and it is **known**: in the living
(Kuramoto+Shannon-CLR, noise 0.2, r=6, free-K) regime, diamond ranked FIRST on raw I_φ
(0.99972 > SC 0.97176 > BCC 0.95015; `z4_capital_result.json:14-16,55-57,96-98`) — the
*opposite* of the LT-82 MC ordering. Two consequences, handled here rather than hidden:

1. **The observable choice cannot be re-opened post-leak.** Choosing I_φ-primary NOW would be
   suspect — except that I_φ-primary was locked on 2026-06-20 *before* the cert ran. Therefore
   this pre-reg **retains the existing lock unchanged** (primary = intensive I_φ/PLV; secondary =
   canonical capital; both-must-agree). Retention of a pre-data lock is the only move that keeps
   the primary blind.
2. **The remaining post-leak degrees of freedom are regime and panel.** The leaked ordering came
   from one regime (full-sync, I_φ→0.9997, NPD=0 — the wrong operating point by the cert's own
   verdict). The regime is therefore pinned by a **geometry-blind pooled criterion** (§4.4), and
   the genuinely unseen data lives in the expanded panels (§4.3). A diamond-first outcome in a
   near-identical regime to the leak carries correspondingly reduced evidential weight; the
   verdict rule accounts for this by requiring the result to hold at the pooled-criterion
   operating point and its flanks, not at the leaked point.

### 4.2 Observables (retained lock + forced amendments)

- **PRIMARY: intensive I_φ (amplitude-weighted PAS/PLV, canonical def
  `canon_metrics.py:73-131`), time-averaged over the post-convergence window.** [Retained from
  LOCKED §9.3.]
- **SECONDARY: intensive canonical capital Ĉ = ⟨I_φ · ρ⟩ with two forced repairs** (each a
  response to a demonstrated defect, neither chosen after seeing a non-degenerate capital
  number — none exists):
  - **B_fb → B_fb\* = 1 − λ₂(P), the signed spectral gap** (excludes the structural bipartite −1
    mode; equals the SLEM on any non-bipartite realization up to the −λ₂ mirror). Rationale §2.1;
    known direction of its bias (anti-diamond, §2.2.2) disclosed *now*, before data.
  - **No double-/N: Ĉ = I_φ·ρ with canonical K̄; `C_per_site` retired** (§2.3).
- **Verdict = PASS requires primary and secondary to agree** [retained from LOCKED §9.3].
- **Reported diagnostic columns (non-verdict):** full factor decomposition (I_φ, N_active, K̄,
  B_fb\*, NPD, ρ), spectral entropy per site (candidate C), realized z̄ distribution,
  bipartiteness flag per realization, converged-fraction, energy-per-site **labeled as the
  contrast column, never the verdict** (spec §8:202-210).

### 4.3 Competitor panels (frozen; exclusions must be reported, never silent)

The spine §9 set is not uniformly space-filling (spec finding 5, `EXP_Z4_EMERGENCE_SPEC.md:64-71`:
z=5 cone and the trigonal antiprism do not tile ℝ³; the corpus pins coordinates for z=4 only).
Resolution: two frozen panels, both reported in full.

- **Panel P1 — space-filling lattices (periodic patches):** diamond z=4; SC z=6 and BCC z=8
  (antipodal — labeled as such; retained as the documented-trap controls, exactly the LT-82 set);
  **hyperhoneycomb z=3 pending source-verification** — *speculation, labeled:* training-data
  knowledge says the hyperhoneycomb ((10,3)-b net, β-Li₂IrO₃ family) IS a space-filling z=3
  non-antipodal net, which would give P1 a below-z=4 bracket; the spec's finding-5 tiling list
  omitted it, and its coordinates are NOT in the corpus (spec:68) — they must be locked from a
  cited crystallographic source before the run, or the candidate is dropped WITH that reported.
- **Panel P2 — the spine non-antipodal star set, grown-cluster realization:** {z=3 octant tripod,
  z=4 tetrahedron, z=5 non-antipodal cone, z=6 trigonal antiprism}. Realization rule, frozen:
  **bipartite sign-alternating geometric growth** — parity-p sites emit bonds along (−1)^p·{δ};
  grow to graph radius R=6 from a seed site; merge sites within ε = 0.05·|δ|; measure on interior
  shells (graph distance ≤ R−2) only; report surface fraction, realized z̄ distribution, merge
  count, and bipartiteness. (For the tetrahedron this rule generates diamond exactly — the
  consistency anchor between panels.) A geometry that cannot grow a consistent extended structure
  (pathological merges, degree blow-up) has that *reported as a measured property*, not silently
  excluded — inability to extend IS low sustainable structure, but it is reported as a
  realization outcome, never converted into a capital number by fiat.
- z=3/5/6 star coordinates: **to be locked from cited sources, not invented from memory**
  (spec §3:153-156 honesty constraint stands). z=4 coordinates are kernel-verified
  (`Diamond.lean`, cited at spec:148).

### 4.4 Simulation protocol (frozen)

- **Dynamics:** Kuramoto phase flow + Shannon-CLR bulk coupling evolution, ported verbatim from
  `papers/publication/clr_bkt_soc/clr_vortex_kbulk_cert.py:220-236` (verified to exist and read
  this pass), standalone numpy — no engine dependency (foundation rule; spec §7:194-196).
- **Coupling legs** (both run; verdict from leg-1):
  - **Leg 1 (LOCKED §9.1): K frozen at K_BKT = 2/π per bond** (pure phase dynamics at
    marginality; the spine §9 framing "at K = K_BKT", spine:445-446). Note the CLR cannot *hold* K
    there — the bulk flow provably repels from 2/π (spine:94-95) — so "at K_BKT" means static-K.
  - **Leg 2 (fairness control): matched per-site budget** — every geometry gets total per-site
    coupling z·K = 4·(2/π), i.e. the budget that puts the z=4 candidate exactly at marginality;
    competitors get identical totals. This is the sourcing pass's "THE determinant" question
    (spec:23-31) given a frozen answer. A leg-1/leg-2 verdict flip ⇒ AMBIGUOUS (this is the
    already-locked normalization-flip rule, spec:187-188).
  - **Leg 3 (reported, non-verdict): free-running CLR** at shared (η_K=0.01, λ=1/r, r=6) — the
    actual flow; equilibrium K then differs per geometry (leaked run: 2.17/1.73/1.34) and is
    itself a reported observable.
- **Noise (the regime dial, pinned geometry-blind):** bisect the noise amplitude D on the POOLED
  mean I_φ across all panel members jointly until pooled ⟨I_φ⟩ ∈ [0.65, 0.75] (partial order —
  the regime where NPD can be > 0, per the blocker's own requirement,
  `z4_capital_result.json:145` clause (b)). Freeze D\* from that bisection (which never sees a
  per-geometry ranking); measure at D\* and flanks {0.5·D\*, 1.5·D\*}. Verdict at D\*;
  a flank flip ⇒ AMBIGUOUS.
- **Sizes:** two tiers, N matched within panels as closely as the cells permit
  (tier-1 ≈ 216–250 sites; tier-2 ≈ 432–512). Verdict from tier-2; tier-1 = consistency check;
  Ĉ size-stability across tiers is pre-flight check (ii) (§2.3).
- **Seeds:** 16 per (geometry × leg × noise × tier) — exceeds the spec's ≥8 (spec:175); under
  the exchangeable null, unanimous per-seed rank has sign-test p = 2⁻¹⁶ ≈ 1.5e-5.
- **Run length / convergence:** 20,000 CLR steps × 5 phase substeps, dt = 0.1, with a REAL
  convergence criterion (sliding-window Δ⟨observables⟩ < tol ⇒ converged=true and stop;
  "stopped at max_steps" reported as unconverged, never relabeled — spec:176-179). Time-averaging
  window = the final 25% of the converged run.
- **Estimated cost:** (4+4 geometries) × 3 legs × 3 noise × 2 tiers × 16 seeds ≈ 2,300 runs of
  the blocked cert's scale (which completed 12 runs quickly in numpy) — order a few CPU-days,
  embarrassingly parallel. *Estimate, not measured.*

### 4.5 Verdict criteria (fixed in advance; inherits the 2026-06-20 lock)

Let Δ = X(z=4) − max_{g≠4} X(g) with combined standard error σ_Δ (SEM-combined over converged
seeds), evaluated at leg-1, D\*, tier-2, per panel.

- **PASS** ⟺ Δ > 3σ_Δ on the PRIMARY (I_φ) **AND** on the SECONDARY (Ĉ) **AND** z=4 ranks first
  in every seed on the primary [retained: spec:185,189-190] **AND** no flip at the flanks or on
  leg-2 **AND** the result holds on BOTH panels (P1 with its z<4 bracket present, P2).
- **FAIL** ⟺ some g ≠ 4 has X(g) ≥ X(z=4) − 3σ_Δ on the primary (tie-or-better at 3σ)
  [retained: spec:186] at leg-1/D\*/tier-2 on either panel.
- **AMBIGUOUS** ⟺ anything else — including: primary/secondary disagreement, leg or flank flips,
  panel disagreement, pooled-criterion bisection failure (no D with pooled partial order), or
  P2 realization pathologies that leave < 3 measurable competitors. Reported loudly; **never
  relabeled PASS** [retained: spec:118-120,209-210].

**Falsifiers, stated both ways:**
- *If z=4 ties or loses:* the local form of Conjecture S is **refuted as posed** — native
  coherence capital does not select z=4 on this set; z=4 remains an INPUT (`OPEN_DERIVATIONS.md:81`);
  the winner and gap are recorded; S's surviving routes are the explicit complexity free energy
  F = E − T·S_complexity (OPEN in the canon: `3d_geometry_selection_theorem.md:305,336`) and the
  global form (§6) — which a local FAIL makes *more* decisive, not less.
- *If z=4 wins:* first concrete emergence instance for Conjecture S — **an EMPIRICAL result, not
  a theorem** (spec §7:197-201): it does not make z=4 `proven`; it makes the analytic variational
  theorem ("C[{δ}] strictly maximized at the equiangular simplex") worth attempting, and the
  α skeleton's exponent stops resting on a wholly untested selection.

### 4.6 Adversarial-verification protocol (substituting for human blind-approval, per STATE.md:165-167)

1. **Freeze gate (before any run):** an independent agent (no involvement in this draft) checks:
   the protocol file is committed; the verdict code implements §4.5 literally (diff against the
   spec); the coordinates entered for z=3/5/6/hyperhoneycomb match their cited sources; the §4.7
   pre-flight artifacts exist and pass. Sign-off recorded in the cert directory.
2. **Run:** executed exactly once per the frozen grid; all raw artifacts (per-seed JSON) committed
   before any verdict text is written.
3. **Blind re-derivation:** a second independent agent recomputes the verdict from the raw
   artifacts + the frozen §4.5 rules WITHOUT seeing the first verdict. Disagreement ⇒ both
   verdicts published with the discrepancy; no reconciliation-by-editing.
4. **Negative-control audit:** the adversarial agent additionally re-runs 2 randomly chosen
   (geometry, seed) cells from scratch and checks bit-level protocol compliance (seed handling,
   convergence flags).

### 4.7 Pre-flight degeneracy audit (step 0 — the blocker's lesson, now mandatory)

Before the verdict run, on EVERY panel realization, compute the full observable vector at three
synthetic reference states (uniform-random phases; fully-synced; a mid-order state) and verify:
(i) no observable is identical across the panel within 10× its machine-noise floor (the B_fb
failure class); (ii) Ĉ is size-stable across tiers on synced states (the §2.3 failure class);
(iii) the primary is not a strictly monotone function of z across BOTH panels at the synthetic
states (the raw-I_φ failure class — if it is, that is reported and the experiment is re-posed,
not run to a foregone conclusion). All three artifacts are committed and checked at the freeze
gate. **If any check fails, the experiment is BLOCKED again and says so — a blocked experiment
honestly reported is a result** (this is exactly what `certs/z4_capital/` did right).

---

## 5. What receives the result in Lean (either way)

**Unaffected either way (already kernel-certified, scoped to the floor):**
`node_bravais_bound` / `node_diamond_z_ge_four` / `node_bravais_tight` / `node_diamond_spans`
(`BravaisBound.lean:118-136`), `node_simplex_equiangular` / `node_diamond_equiangular`
(`Simplex.lean:91-98`), `node_diamond_simplex` (`Diamond.lean:41-44`), the chiral/Clifford pair
(`Dirac.lean:52-59`), the codim-2 ladder (`CodimTwo.lean:66-84`). These prove z ≥ d+1 + saturation
and are explicitly NOT the dynamical selection (`BravaisBound.lean:116-118`).

**On PASS:** a new node of kind `.empirical` (Gate-5 script = the locked cert; `Foundation/Meta.lean:21-27`
NodeKind), rung 2 — e.g. `node_z4_native_capital_selection` — enters `generated/registry.yaml`
via gen_views, citing this pre-reg + the artifacts. A companion `.frontier` node opens for the
analytic variational theorem (the actual gap-closure; spec:197-201). The constant-map row
(spine:320) upgrades z=4 from "✗ hand-fed" to "empirical emergence instance (local form);
analytic theorem open"; `OPEN_DERIVATIONS.md` keystone-1 and STATE.md "Open frontiers"
(:145-152) update accordingly. **The `imported/selected` label is NOT removed** — only the
eventual theorem removes it (`OPEN_DERIVATIONS.md:107-109` migration discipline).

**On FAIL:** an `.empirical` NEGATIVE node — the disproof is recorded and migrated as a negative,
never dropped (the LT-214/LT-215 precedent, `OPEN_DERIVATIONS.md:94-99`). Conjecture S's local
route closes; the spine §5/§9 and keystone-1 entries are edited to say so; the global form (§6)
becomes the only remaining route, and its priority rises.

**On AMBIGUOUS/BLOCKED:** no registry node; the pre-reg + artifacts are committed as the record;
the specific degeneracy/flip is added to §2's lesson list and the experiment is re-posed.

---

## 6. Global-form roadmap sketch (the amorphous-graph experiment)

*This section is a sketch, not a pre-registration. Its own pre-reg is written only after the
local form lands.*

### 6.1 What a CLR-on-connectivity rule needs that the current engine lacks

Verified this pass: `lattice_engine/src/graph.rs` `SparseGraph` is construction-time-static
(`from_edges`, `:48`); grep finds **no** edge-birth/rewire machinery anywhere in
`lattice_engine/src/`. The CLR evolves K on a fixed edge list; bonds can die (K→0) but never be
born. Required additions:

1. **A native edge-proposal rule.** Candidates must be proposed WITHOUT an embedding (there is
   none — the graph is supposed to be prior to space). Resonance-native option: 2-hop Hebbian
   closure — propose (i,k) when windowed pairwise PLV between i and k (both currently coupled
   through common neighbors) exceeds a threshold; O(N·z²) candidates, not O(N²).
2. **A strict coupling budget,** so the graph cannot trivially densify toward complete (which
   maximizes raw sync): global ΣK conservation or the λ-tax extended to edge creation — the
   Fiedler budget-neutrality principle (ΣS_ij = 0, spine:97-99) is the existing template.
3. **Native structure readouts:** z-histogram and its concentration; girth/motif census (hexagon
   fraction — diamond's signature); **spectral dimension d_s** from walk-return scaling (native:
   uses only the graph/K); K-weighted-covariance metric (LT-38) as the emergent-geometry readout.
4. **Crystallization detection criteria frozen in advance** — what counts as "near diamond/z=4"
   (e.g. z̄ ∈ [3.8, 4.2] with variance below a locked bound, bipartite fraction, hexagon
   dominance, d_s ∈ [2.7, 3.3]) — else the verdict is unfixable.

**Smuggling audit (the design risk):** the proposal rule must not encode z=4 covertly — e.g. a
rule that penalizes triangles smuggles in bipartiteness; a rule with a per-node degree cap of 4
begs the question outright. The rule gets its own adversarial review before any run.

### 6.2 What phase-only dynamics can and cannot crystallize

Because scalar-phase dynamics is embedding-blind (§3), the global experiment on abstract graphs
can crystallize **graph properties only**: z → 4, bipartite/girth-6 structure, d_s → 3. The full
geometric claim (the *tetrahedron*, embedded d=3) needs either the SO(3)/frame sector (Rung 3
machinery) or the emergent-metric readout — a second phase, honestly out of scope for v1.
"d→3" in the v1 falsifier means **spectral dimension**, stated now to prevent goalpost drift.

### 6.3 Honest compute estimate

Numpy prototype: N = 500–2000 nodes, edge dynamics O(N·z²) per step, 10⁵–10⁶ steps, 32 seeds ×
~20 parameter configs (λ, D, η_K, proposal threshold) → order 50–200 CPU-hours; workstation-scale,
embarrassingly parallel. Design + smuggling-audit is the real cost: ~1–2 weeks. Rust port only if
the prototype shows any basin at all. *Estimates, not measurements.*

### 6.4 The global falsifier (verbatim commitment)

Spine:465-467, adopted as-is: **"if nothing near diamond/z=4 crystallizes from a generic graph,
then d=3/z=4 are permanently inputs and 'self-interference generates the graph' (Axiom G's
graph-half, Conjecture S) is false."** Both directions bind: a reproducible z≈4/bipartite/
d_s≈3 basin from generic seeds is Conjecture S established in its strongest available empirical
form; a swept null (across the frozen parameter grid, with the smuggling audit passed) is the
program's answer that dimension and coordination are axioms — recorded, not euphemized.

---

## 7. Findings and discrepancies from this scoping pass (record, per discipline)

1. **Bipartite B_fb ≡ 0 confirmed from first principles and numerically** (fresh recompute:
   −1 ∈ spec(P) exact on diamond/SC/BCC patches; SLEM B_fb ≤ 2e-15). The blocked verdict
   (`z4_capital_result.json:145`) is correct as written.
2. **Latent size-confound in the blocked cert's `C_per_site`** (§2.3): canonical K̄ already
   carries 1/N²; dividing C by N again introduces a spurious N⁻¹. Verified against the run's own
   numbers (K̄ = zK/2N to 3 digits). Must be fixed in any rerun; fixed in §4.2.
3. **The repaired B_fb equals LT-82's NPD spectral ratio for regular graphs and points
   ANTI-diamond** (0.134 dia < 0.167 SC < 0.191 BCC, fresh) — the capital product carries an
   internal factor tension that the pre-flight audit and frozen verdict must absorb, not exploit.
4. **Discrepancy vs LT-82:** `3d_geometry_selection_theorem.md:295` claims λ₁/d_max = 0.134 for
   BCC; fresh recompute gives 0.191 (L=5 NN periodic patch). Size/definition dependence suspected
   (gaps scale ~L⁻²). Flag upstream; do not transcribe the LT-82 BCC value.
5. **Information leak recorded:** the degenerate run's raw-I_φ column (diamond FIRST in the
   living regime — reversing LT-82's MC ordering) is known to this program. Handled in §4.1 by
   retaining the pre-leak lock and pinning the regime geometry-blind.
6. **The 2026-05-29 "z=4 investigation" has no standalone journal artifact where expected:**
   `journal/theory/2026-05-3*.md` does not exist; the only `2026-05-2*` theory journal
   (2026-05-29 gravity-prefactor) contains zero z=4/crystallization content. The investigation's
   record IS the spine §5:215-219 + §9, with the unretargetability cross-check in
   `papers/publication/coherence_lattice_alpha/ALPHA_RIGOR_INVESTIGATION_HANDOFF.md:15`
   ("only z=4 lands near 137; z=5→517").
7. **Hyperhoneycomb tiling status is unpinned in the corpus** (spec:64-71 omits it from the
   tiling list; coordinates absent). Its P1 candidacy is speculation pending a cited source
   (§4.3) — labeled as such.
8. **Free-CLR equilibrium K is geometry-dependent** (leaked run: 2.17/1.73/1.34 for z=4/6/8) —
   the living regime couples I_φ and K through cos̄, so "matched coupling" is leg-dependent by
   construction; hence the three-leg design (§4.4).

---

*DRAFT v0.1, 2026-06-24. Nothing in this document is a result. The local experiment is not run;
the global experiment is not built; Conjecture S is exactly as open as it was this morning. What
this document fixes is the one thing a keystone experiment cannot recover after the fact: the
honesty of its protocol.*

---
---

# ═══ FREEZE LINE ═══  (everything above is the frozen §4 protocol body; do not reshape it)

# AMENDMENTS (2026-07-06) — PRE-FREEZE-COMPLETION, per `Z4_FREEZE_GATE_REVIEW_2026-07-05.md`

**Status of this section:** appended BELOW the freeze line, clearly marked **pre-freeze-completion**
per the gate review. These amendments *complete* the two REQUIRED-BEFORE-FREEZE blockers and the
precision fixes the adversarial reviewer listed; they do **not** reshape the frozen §4 body — every
change either pins an already-load-bearing dial with provenance, applies an already-approved §4.2
forced repair, or sharpens wording the reviewer flagged as loose. They land *before* the run is
fired. Nothing here is a result: the keystone experiment is still NOT RUN. What is now closed is the
freeze-gate checklist. Verdict of the gate: **FREEZE-READY-WITH-AMENDMENTS**; this section discharges
the amendments. Artifacts live in `certs/z4_capital/`.

## A.1 — BLOCKER A: the load-bearing thresholds are now pinned (with provenance)

The cert ran `canon_metrics.compute_NPD_canon` at its stale numpy default **τ_PLM = 0.7**
(`canon_metrics.py:293`), not overridden at the call site. Since the secondary verdict Ĉ rides on
NPD, whose cluster structure changes materially with this threshold, τ_PLM was an unfrozen dial.
**Pinned, at the `z4_capital_cert.py` call site (`measure()`) and identically in the pre-flight:**

| dial | frozen value | provenance (verified this pass) |
|---|---|---|
| **τ_PLM** | **0.30320246** | = R₀(K_BKT) = I₁(2/π)/I₀(2/π); recomputed fresh this pass = 0.303202461669737 (→ 0.30320246 at 8 s.f.). LT-03 decalibration; engine commit 1b46c82b. **Overrides** the canon numpy default 0.7. Effect: 0.30320246 ⟺ Δθ ≤ 72.35° (cos⁻¹) vs 0.7 ⟺ 45.57° — a materially wider PLM-coherence cone. |
| **τ_PAS** | **0.5** | canon default, now pinned explicitly (NPD level-acceptance threshold). |
| **β_npd** | **0.1** | canon default, now pinned explicitly (`compute_rho` NPD weight). |

The pin is a two-line change at the observable call sites (`compute_NPD_canon(..., tau_PLM=TAU_PLM,
tau_PAS=TAU_PAS)` and `compute_rho(..., beta_npd=BETA_NPD)`), with `TAU_PLM=0.30320246`,
`TAU_PAS=0.5`, `BETA_NPD=0.1` as module constants carrying the provenance in-line. The shared
`canon_metrics.py` is **not** modified (its LT-01 defaults stand for other callers); the frozen
protocol overrides them at the cert level, which is where a per-experiment freeze belongs.

## A.2 — §4.6 diff-check list (additions the freeze-gate agent verifies verbatim)

The §4.6 step-1 freeze gate now checks, in addition to its existing four items, that the committed
cert/pre-flight contain **all** of:

1. `τ_PLM == 0.30320246` at the `compute_NPD_canon` call site (NOT the numpy default 0.7, NOT 0.3);
2. `τ_PAS == 0.5` pinned explicitly at the call site;
3. `β_npd == 0.1` pinned explicitly at the `compute_rho` call site;
4. **B_fb is the uniform signed gap** `1 − λ₂(P)` (`compute_B_fb_signed`), never the magnitude SLEM;
5. **secondary = Ĉ = I_φ·ρ** with canonical K̄ and **no further /N** (`C_per_site` retired);
6. the competitor coordinates entered match `competitor_coordinates.json` and its cited sources
   (diamond kernel-cross-checked vs `Diamond.lean:21-25`);
7. the §4.7 pre-flight artifact `z4_preflight_result.json` exists and its `overall_pass == true`.

## A.3 — BLOCKER B: competitor coordinates locked from cited sources → `competitor_coordinates.json`

All bond-vector sets are locked in the frozen data file `certs/z4_capital/competitor_coordinates.json`,
each with a source citation. Bipartiteness (Dirac-admissibility) was **verified this pass** (open-BC
BFS 2-coloring, N up to 1000).

| competitor | z | panel | source (cited) | antipodal | bipartite | spans ℝ³ |
|---|---|---|---|---|---|---|
| diamond (tetrahedron) | 4 | P1 & P2 | Ashcroft&Mermin Ch.4; **kernel** `Diamond.lean:21-25` (δᵢ·δⱼ=−1, |δ|²=3, Σδ=0) — cross-check PASSED | no | yes | yes |
| simple cubic | 6 | P1 | Ashcroft&Mermin Ch.4; Kittel | yes (trap control) | yes | yes |
| BCC | 8 | P1 | Ashcroft&Mermin Ch.4; Kittel | yes (trap control) | yes | yes |
| **srs / (10,3)-a / K4 / Laves** | 3 | P1 | Wikipedia "Laves graph" (8-vertex period-4 list, edges at √2, 120° coplanar); RCSR net `srs`; K4 crystal (Sunada, *Notices AMS* 55(2), 2008); SrSi₂ (Wells 1977; MP mp-496) | no | **yes (verified)** | yes (net) |
| octant tripod | 3 | P2 | GEOMETRIC (trigonal-pyramidal C3v; the ⊕-octant axes; only R³-spanning non-antipodal symmetric 3-star) | no | yes (grown) | yes |
| z=5 cone | 5 | P2 | GEOMETRIC (C5v pentagonal cone, polar 60°, azimuth 72°k). **No crystal exists** — z=5 does not tile ℝ³ (§4.3; spec finding-5). | no | yes (grown) | yes |
| z=6 trigonal antiprism | 6 | P2 | GEOMETRIC (D3 staggered triangles, polar 45°/75°). **No crystal** — antiprism does not tile ℝ³. | no | yes (grown) | yes |

**Hyperhoneycomb ((10,3)-b): DROPPED-with-report** (per the gate's drop clause). It is a real,
bipartite z=3 net — β-Li₂IrO₃, space group Fddd (No.70), a=5.9104/b=8.4562/c=17.8271 Å, Z=16
(Takayama et al. PRL 114, 077202 (2015); Modic et al. Nat. Commun. 5, 4203 (2014); O'Brien-Hermanns-
Trebst arXiv:1511.05569 Table 1) — but its exact isotropic equal-length bond set is **not cleanly
sourceable from open references** (the real Ir-Ir bonds are unequal — z-bond ≠ x,y zigzag bonds — and
the 16-site orthorhombic cell injects an anisotropy confound the §1.2 "equal-length" requirement
forbids; the CIF/appendix needed for clean coordinates was not obtained despite a genuine multi-source
search). Per BLOCKER B ("or drop hyperhoneycomb with that reported"), it is **dropped**, and the
cleanly-sourced, exactly-isotropic, verified-bipartite **srs / (10,3)-a** net is locked as the P1
z<4 bracket — authorized by the gate's explicit naming of "srs/K4-lattice" as an acceptable z=3 net
and by §4.3's own "locked from a cited source … or dropped" clause. This **preserves** P1's below-z=4
bracket rather than leaving it empty. (Both (10,3)-a and (10,3)-b are z=3 non-antipodal space-filling
nets; srs is the fully-symmetric equal-bond one.) The full decision is recorded in the data file's
`_hyperhoneycomb_decision` block.

## A.4 — Precision fixes (the reviewer's three)

**(a) Uniform signed-gap wording** — replaces §4.2's loose "equals the SLEM … up to the −λ₂ mirror":
> **B_fb\* = 1 − λ₂(P)** where λ₂ is the **second-largest ALGEBRAIC (signed) eigenvalue** of the
> reversible walk P = D⁻¹W. This signed gap is applied **UNIFORMLY on every realization** — bipartite
> or not, on both panels, at every state — **never** the magnitude SLEM, and **never** conditional on
> bipartiteness. On a bipartite graph it deterministically excludes the structural −1 parity mode; on
> a non-bipartite realization it is the ordinary spectral gap. No realization ever receives the
> raw-SLEM "> 0 for free" asymmetry (§3). Implemented as `compute_B_fb_signed`; the magnitude-SLEM
> `canon_metrics.compute_B_fb` is not used for the verdict.

**(b) Operationalize the un-leaked secondary's decisive weight** — sharpens §4.1's "reduced
evidential weight":
> The 2026-06-20 leak touched **only** the primary raw-I_φ column, and only at the **full-sync**
> operating point (I_φ→0.9997, NPD=0), where the **secondary Ĉ fully degenerated** (B_fb≡0, NPD=0)
> and was therefore **entirely unseen**. Operational rule, frozen: **the un-leaked SECONDARY Ĉ
> carries the decisive blind weight.** Concretely — a diamond-first outcome counts toward PASS only
> when it is carried by the SECONDARY Ĉ at the pooled-blind D\* operating point (the quantity that was
> never observed), not by the primary I_φ near the leaked full-sync point. The primary must still
> pass (§4.5), but the *decisive* blind evidence is Ĉ(D\*), by construction unseen at the leak.

**(c) Two pre-flight refinements** (§4.7):
1. **Size-stability also at D\*.** §4.7 check (ii) is evaluated not only on the fully-synced synthetic
   state but also on the **mid-order** synthetic state (κ=2 von Mises, ⟨I_φ⟩≈0.70), which stands in
   for the partial-order D\* regime at pre-flight time (before the dynamical D\* bisection is run).
   The size-stable quantity is the intensive coupling-density factor
   Q = (N_active·K̄)/(z̄·K_BKT/2), which is size-**invariant** for the correct (no-double-/N)
   definition and would scale as 1/N under the retired `C_per_site`; check (ii) PASSES iff
   |Q(tier2)/Q(tier1) − 1| < tol at BOTH the synced (gate, tol 1e-4) and mid-order (D\* refinement,
   tol 0.25) states.
2. **The 10× machine-noise floor, operationally.** For each observable O and realization, the
   **1× machine-noise floor** ε_mach(O) = std of O recomputed over 6 repeats under floating-point-scale
   jitter (phases perturbed by 1e-10, couplings by 1e-11). Check (i) requires the panel spread
   (max − min of O over the panel) to exceed **10·max_realization ε_mach(O)**. This is what makes the
   B_fb≡0 failure class detectable: the magnitude-SLEM B_fb has panel values ~1e-13 (dust) that do not
   clear 10× its floor, whereas the signed gap has spread ~0.05–0.16 that clears it by ~10¹⁰.

## A.5 — §4.7 PRE-FLIGHT DEGENERACY AUDIT: **PASS** (runnable, NOT the verdict)

Run this pass: `python3 certs/z4_capital/z4_preflight_audit.py` → `z4_preflight_result.json`,
`overall_pass = true`. Panels built from the locked coordinates: **P1** {diamond z4 N216/512, srs z3
N216/512, sc z6 N216/512, bcc z8 N250/432} all bipartite; **P2** grown clusters {octant_tripod z3,
tetrahedron z4 (regenerates diamond — the P1↔P2 anchor), cone_z5, antiprism_z6} all bipartite, with
realized z̄_interior = nominal z, surface/merge/truncation reported. The three checks, **verbatim**
from §4.7, with results:

> **(i) no observable is identical across the panel within 10× its machine-noise floor (the B_fb
> failure class);** — **PASS.** Tightest structural margin: spread 1.203e-3 vs 10×floor 4.473e-12.
> Cure contrast: max|B_fb_SLEM| over all realizations/states = 6.36e-13 (physically zero on every
> bipartite graph — the dust the block flagged); signed-gap B_fb\* ∈ [0.0307, 0.1910] everywhere.

> **(ii) Ĉ is size-stable across tiers on synced states (the §2.3 failure class);** — **PASS.** The
> intensive factor Q is tier-invariant to ~1e-13 for all 8 geometries (synced gate); Ĉ tier-ratio =
> the pure B_fb gap-scaling ratio (no extra 1/N). Retired-`C_per_site` contrast: its intensive factor
> = 1/N (tier-ratio 0.422 ≠ 1). Refinement (D\* mid-order): Q tier-invariant there too.

> **(iii) the primary is not a strictly monotone function of z across BOTH panels at the synthetic
> states (the raw-I_φ failure class — if it is, that is reported and the experiment is re-posed, not
> run to a foregone conclusion);** — **PASS.** `both-panels-strictly-monotone-in-z? = False` at all
> six (tier × state) combinations. (Synthetic states are dynamics-free: I_φ is geometry-blind, so the
> raw-I_φ z-monotone trap is a DYNAMICAL-regime property, not an observable-machinery artifact.)

All three artifacts committed under `certs/z4_capital/`. **A blocked check would have re-BLOCKED the
experiment and said so; none did.**

## A.6 — Nice-to-have diagnostic columns (REPORTED-ONLY, non-verdict)

Added to the cert output (and tabulated per z in the coordinates file), never entering the verdict:
- **K_bulk = z·K_BKT²** (α-paper algebra given marginality, `paper.tex:712-720`; = **16/π² = 1.62114**
  at z=4; the G2 hook, `G2_SECTOR_G:48,51`). Values: z3 1.21585, z4 1.62114, z5 2.02642, z6 2.43171,
  z8 3.24228.
- **SCHA screening R₀(K_bulk) = I₁/I₀** (von Mises order parameter at the bulk coupling; its
  z-dependence is the CLR-SCHA screening hook): z3 0.51766, z4 0.62468, z5 0.70207, z6 0.75736,
  z8 0.82641.

*(Forward hook, non-blocking, from the companion reformulation `Z4_CONSTRAINED_ASCENT_2026-07-05.md`:
the ACTIVE-SET signature — sign of ∂Ĉ/∂z across the competitor coordinations — is computable from the
same run outputs as a reported-only column; it does not enter the frozen verdict and is not part of
this freeze.)*

## A.7 — Exact keystone-run launch command (for the orchestrator)

```bash
# 0) GATE (must PASS before firing; overall_pass=true):
python3 foundation/certs/z4_capital/z4_preflight_audit.py

# 1) FIRE the keystone — leg-1 (FROZEN VERDICT leg: static K = K_BKT = 2/pi), 16 seeds,
#    20000 CLR steps x 5 substeps, on the frozen P1 space-filling panel:
python3 foundation/certs/z4_capital/z4_capital_cert.py \
    --seeds 16 --steps 20000 --noise 0.2 --r 6.0 \
    --eta-k 0 --k-init 0.6366197723675814 \
    --out foundation/certs/z4_capital/z4_capital_result.json
```

The command fires the **frozen observable machinery** (τ_PLM=0.30320246, τ_PAS=0.5, β_npd=0.1,
signed-gap B_fb\*, Ĉ=I_φ·ρ) at the **leg-1 static-K verdict leg** on panel P1. The full verdict grid
around it — leg-2 (matched per-site budget z·K) and leg-3 (free-CLR, `--eta-k 0.01`), the
geometry-blind pooled D\* noise bisection with flanks {0.5·D\*, 1.5·D\*}, tier-2 (`--k-init` fixed,
larger `L` per `competitor_coordinates.json` tiers), and the P2 grown-cluster panel — is the frozen
protocol of §4.4–4.5, orchestrated as repeated invocations of this same cert/observable engine;
the verdict is read per §4.5 (PASS ⟺ Δ>3σ on I_φ AND Ĉ AND z=4 first every seed AND no leg/flank/panel
flip). Adversarial verification proceeds per §4.6 (blind re-derivation + negative-control audit).
