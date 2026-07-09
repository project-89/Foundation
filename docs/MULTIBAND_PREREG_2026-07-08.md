# MULTI-BAND PREREG — the matched-DOF CAPACITY crux (Q1) and the cross-band VALUE-TRANSFORM (Q2, break B3)

**STATUS: PREREGISTRATION. FROZEN BOTH-WAY BEFORE ANY SCORING RUN.** This document freezes — before any
number that could adjudicate is produced — the two sharp questions, the two matched-DOF substrate
constructions, the fairness guards (asserted in code), the **metric pre-certification** clause (the
anti-PPL guard), the frozen both-way tokens with pinned margins, the adjudication precedence, seeds, grid,
and the runtime/CPU budget. It is the frozen spec of the rig `experiments/ep_kuramoto/multiband_substrate.py`
(BUILD + SMOKE ONLY; its verdict grid is GATED — `--run` refuses until this prereg is git-committed clean,
the house `prereg_committed()` idiom, `deep_substrate.py:829`). **No token is scored by the agent that
wrote this file. The orchestrator reviews, commits, and fires when the CPU is free.**

> **✔ FILENAME RECONCILED (referee P1, 2026-07-08).** The rig's gate constant was repointed (option b) to
> this file's actual on-disk path — `PREREG = "docs/MULTIBAND_PREREG_2026-07-08.md"` (the rig `PREREG`
> constant, `multiband_substrate.py`). The gate now RESOLVES this path AND still REFUSES `--run` because
> the prereg is not yet git-committed (verified: "is not git-tracked (commit it BEFORE launch)") — the
> fail-safe is intact and this is exactly the pre-launch state. The build agent had guessed
> `MULTIBAND_SUBSTRATE_PREREG_...` before the D-agent's path was fixed; same document, filename only.

> **✔ SMOKE STATE (2026-07-08, post-referee-fixes; `multiband_substrate_results_smoke.json`).** `smoke_pass
> = True` across `PYTHONHASHSEED ∈ {0,1,12345}` (byte-identical digest `e72fa1c4d267e13b`). Fairness PASSES
> (G-DOF, G-BUDGET rel-err **0.0**, G-SIGN); all three metrics pre-certify AND the frozen adjudicator is now
> proven **REACHABLE** (M1 eigvec 1.000/0.500; M2 capacity stored **0.931** ≥ 0.80, foreign 0.455; M3
> transform exact fid_T **1.000**/fid_id **0.509**/**margin 0.491**, random fid_T 0.079/fid_id 0.087 — plants
> adjudicate exact→**WORKS**, identity→**TRIVIAL-COPY**, random→**NO-TRANSFORM**). **The three referee watch-items
> are now FIXED, not merely flagged:** (i) **P2** — the Q2 `WORKS` token is re-based on the **margin**
> `fid_T − fid_id ≥ FID_MARGIN = 0.25` (the old absolute `fid_id ≤ 0.30` gate was unreachable — exact
> fid_id ≈ 0.5); (ii) **P3** — a **knee-interior guard** was added and `UNRESOLVED` joins the Q1 token set,
> so identical grid-saturation (smoke: both knee=1) now returns `UNRESOLVED`, not a blind `BANDS-EQUIVALENT`;
> (iii) **P5** — the capacity sweep projects **~55–58 min** (bench-noise-dependent single-cell
> extrapolation) and the runtime budget is amended to **~60 min** (§9). Additionally **P4** — a reported-only cross-band noise `ρ` + sign-law `Φ(K,ρ)` measurement was added
> (§4). See §11 for the durable observations.

**Tiers (never rounded up; a NULL is a result):** DERIVED · IMPORTED-THEOREM · EMPIRICAL (a measured
in-tree number) · DESIGN-CHOICE · HYPOTHESIS · CONJECTURE-ours. Every claim carries its tier.

---

## §0 THE RECOVERED THREAD, AND WHY THIS IS A NEW TEST

The archived engine carried **three phase-bands per oscillator** as a live mechanism:

- `PARADIGM_HANDOFF_2026_05_05_COMPREHENSIVE.md:164` — *"Multi-band L0/L1 (apr66/apr67): 3 bands
  geometric offsets on S¹."* [verified on disk]
- `lattice_engine/src/metal_transformer.rs:314-330` — *"Multi-band phase representation (LT-185 Tier 2 /
  EXP-103 canon). Each (layer, head) carries `num_bands` parallel phase channels with geometric offsets
  evenly distributed on S¹: `band_offsets[b] = -π + 2π·b/num_bands`… combined with uniform `band_weights =
  1/B`."* [verified on disk]

**It was never fairly tested.** The apr64–75 retrospective is explicit:

- `SESSION_HANDOFF_2026_04_30.md:11` — *"Multi-band L0/L1, mom_scale, projector training, accumulator,
  direct-bias — all variations (apr64-75) settled within 1% of each other on PPL. The metric was
  structurally insensitive."* [verified on disk]
- `SESSION_HANDOFF_2026_04_30.md:18` — *"PPL is structurally insensitive to L1 contributions because L1
  lives in directions PPL doesn't measure."* [verified on disk]

Multi-band is a candidate mechanism buried under a **blind ruler** — the program's recurring metric-shape
trap (the same failure that hid the routing signal under a transport ruler and hid deep depth under the
gap-count instrument: `DEEP_SUBSTRATE_DIAGNOSIS_2026-07-08.md §3`, the eigenGAP closed as ~1/L while the
eigenVECTORS still segmented perfectly). **This prereg avoids the trap BY CONSTRUCTION:** every scoring
metric must pass a positive control (it CAN register planted band-structure) AND a negative control (a
planted null sits at floor) at smoke, BEFORE it may score anything (§2). **A metric that fails
pre-certification VOIDS the run — it is not silently swapped for another metric.** (The 2026-07-08 session
already exercised this: M2 failed pre-cert at an interim snapshot and was correctly held VOID — never
rescued by a metric swap — until its implementation was repaired to recover a planted pattern; §11.)

---

## §1 THE TWO SHARP QUESTIONS

### Q1 — CAPACITY (the matched-DOF crux)

Per-oscillator bands are an **addressing axis orthogonal to nested depth**: bands raise the *per-site base*,
nesting raises the *exponent* (the m^D picture, §10, tiered CONJECTURE-ours). `K=3` bands on `N` sites is
`3N` phase-DOF — so the **only fair null is matched total DOF**: `N` sites × 3 co-located, cross-band-coupled
bands (arm **MB**) versus `3N` sites × 1 band (arm **SB**), at the **same total coupling budget**
(Σ over bonds of |K|). The frozen question:

> Does **co-located band structure** (bands sharing a site, coupled cross-band) buy **separable-coordinate
> capacity** that the same DOF + budget spent on **more sites** does not?

**Primary ruler (M2): the associative-memory confusion knee.** Store `P` **binary phase patterns**
`ξ ∈ {0, π}` in the arm's bond graph (matched storage mass); recall from a corrupted cue; the **knee** =
the largest `P` recovered before confusion — the operational meaning of m^D (how many distinct patterns fit
before they collide). **[DESIGN-CHOICE, reconciled with the rig (referee P1):** the rig stores **binary**
`{0,π}` patterns, not continuous-random ones. The cos-Hebbian coupling `J_ij = cos(ξ_i − ξ_j)` makes a
binary `ξ` an **exact equilibrium** (`sin(ξ_i − ξ_j) = 0`) on *any* bond graph and the `P=1` ground state,
so recall is a genuine attractor descent rather than a settle toward an approximate fixed point — the
scientifically cleaner Hopfield addressing-topology form. Capacity still tracks the arm's connectivity
topology. **This harmonizes BOTH ways to the better choice:** the prereg now specifies what the rig does.**]
**Secondary certifier (M1): eigenVECTOR tier-recovery** (the deep-substrate instrument,
`deep_substrate.py:302/311`) on the arm's within-band bond graph — it certifies the addressing topology
*can* register planted structure (a pre-cert), it is not the capacity token itself.

**Both-way tokens** (frozen §6): `BANDS-BUY-CAPACITY` / `BANDS-EQUIVALENT-TO-SITES` (the honest null) /
`BANDS-HURT` / `UNRESOLVED` (referee P3: the knee is pinned at a grid end-point for at least one arm — the
confusion onset was not observed *inside* the grid, so the ratio is blind; distinct from the RESOLVED tie
`BANDS-EQUIVALENT-TO-SITES`).

### Q2 — VALUE-TRANSFORM (break B3)

The attention-correspondence prereg marks break **B3** as the piece with the weakest lattice claim:

- `ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md:127-133` — *"B3 — the value projection W_V. For a single
  scalar phase there is no analog; V=I is forced… W_V acquires a lattice analog only in a multi-band /
  multi-harmonic substrate, where it becomes a cross-band mixing / gain matrix… the transformer's value
  projection is the piece with the weakest lattice claim."* [verified on disk]
- `ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md:334` — *"PARTIAL→CORRESPONDENCE-SUPPORTED if a multi-band
  substrate gives W_V a working cross-band analog (§2.4 B3 'unless')."* [verified on disk]

The frozen question:

> Can **structured cross-band n:m coupling** (the theta-gamma cross-frequency-coupling form
> `K_x·cos(n·θ^(a) − m·θ^(b) − φ)`) carry content **clamped in band a** to a **TRANSFORMED completion read
> in band b** — a genuine non-identity map `T(x) = wrap((n·x − φ)/m)` — where a single-band substrate at
> **matched DOF provably cannot** (B3: V=I forced)?

The read band is **gain-down** (`K_WITHIN_READ = 0.15`): the output band is *written by the cross-band
mixing*, not by its own lateral self-organisation — the direct lattice realization of B3's "cross-band
mixing / gain matrix" (Nunley's value-gate). Scored by transform-fidelity `fid_T` vs the identity-copy
`fid_id`. The single-band matched-DOF control **MUST run and MUST fail** (`fid_T` at chance) for the
positive token.

**Both-way tokens** (frozen §6): `CROSS-BAND-TRANSFORM-WORKS` (B3's "unless" holds — the substrate gains a
W_V analog) / `NO-TRANSFORM` (B3 refuted on our object — the break stands) / `TRIVIAL-COPY` (band-b copies
band-a — a **VOID** guard, §7).

---

## §2 THE METRIC PRE-CERTIFICATION CLAUSE (the anti-PPL guard — MANDATORY, HARD GATE, runs FIRST)

`precertify_metrics()` runs BEFORE any arm is scored. **Every metric must
pass a positive control (planted structure DETECTED) AND a negative control (a null NOT detected):**

| metric | POSITIVE control | POS pass | NEGATIVE control | NEG pass |
|---|---|---|---|---|
| **M1 eigvec-recovery** (Q1 addressing) | planted 4-cluster imprint on the arm graph | acc ≥ `EIGVEC_TAU_REC = 0.85` | the SAME graph, **shuffled** labels | acc < 0.85 (→ chance 0.25) |
| **M2 capacity knee** (Q1 primary) | one stored pattern, corrupted cue | overlap ≥ `TAU_RECALL = 0.80` | a **foreign** (unstored) cue | overlap < 0.80 (→ ~0) |
| **M3 transform-fidelity** (Q2) | band-b = the exact `T(φ_a)` | `fid_T ≥ FID_HI = 0.70` | band-b random | `fid_T < FID_LO = 0.30` |

**M3 ADJUDICATOR-REACHABILITY plants (referee P2, added to the pre-cert HARD GATE).** Beyond the metric
pos/neg controls, `precertify_metrics()` now also verifies the *frozen adjudicator is reachable* by running
three plants through `adjudicate_transform()` and asserting the token: an **exact transform** `band-b =
T(φ_a)` MUST adjudicate `CROSS-BAND-TRANSFORM-WORKS`; an **identity copy** `band-b = φ_a` MUST adjudicate
`TRIVIAL-COPY`; a **random** band-b MUST adjudicate `NO-TRANSFORM` (plants drawn at `L_cert = max(L,12)` so
the `~1/√N` chance floor is resolved). This closes the P2 hole: under the *old* absolute `fid_id ≤ FID_LO`
gate the exact-transform plant scored `fid_id ≈ 0.5 > 0.30` and adjudicated `NO-TRANSFORM` — **a perfect
transform failed adjudication, so the `WORKS` token was UNREACHABLE.** The margin re-basing (§6) makes it
reachable; the pre-cert now *proves* it (smoke: exact fid_T 1.000/fid_id 0.509/margin 0.491 → WORKS). If any
plant mis-adjudicates, the run VOIDs.

**Failure semantics (frozen, non-negotiable):** if any metric fails EITHER control, the verdict is **VOID
for that metric**; the metric is **not** replaced to rescue the run — the void IS the result, and the
design is revised in a NEW prereg. This is the direct antidote to the apr64–75 blind-ruler survival
(`SESSION_HANDOFF_2026_04_30.md:11,18`): a ruler must prove it can see the thing before it is trusted to
say the thing is absent.

**The eigvec ruler's known soft link, carried honestly:** on the certified vehicle the finest tier recovers
at **0.904** (not 1.000) at L≥48 (`DEEP_SUBSTRATE_DIAGNOSIS_2026-07-08.md §4`). `τ_rec = 0.85` clears it;
per-tier accuracy is logged so a degrading tier surfaces.

---

## §3 THE TWO ARMS — matched DOF (3N osc) + matched budget (Σ|K| = B_tot)

Base torus `L×L`, `N = L²` sites, `K = 3` bands. (`build_multiband()`, `build_singleband_matched()`.)

### MB arm (co-located multi-band)
`N` sites × 3 bands → `3N` oscillators (node = `band·N + site`). Bonds:
- **within-band spatial:** the standard XY torus bonds reused per band → `K·2N = 6N` bonds, coupling
  `K_WITHIN = 0.90` (the QLRO-edge operating point, `rc.K_CRIT`).
- **cross-band CFC:** the n:m form on **consecutive** band pairs (0-1, 1-2 — the delta→theta→gamma
  nesting), one bond per site per pair → `(K−1)·N = 2N` bonds, coupling `K_X = 2.40`. **This is the
  co-location structure the null cannot have.**
- `budget_MB = 6N·|K_WITHIN| + 2N·|K_X|`. (At L=4: `96·0.9 + 32·2.4 = 163.2`.)

### SB arm (matched-DOF single-band null)
`K·L² = 3N` sites on a `(3L)×L` rectangular torus (`torus_neighbors()`), one band → `3N` oscillators,
`6N` torus bonds. The single coupling `k_single` is set so `6N·|k_single| = budget_MB` **exactly**
(BUDGET-MATCH). The extra DOF are spent on **more sites**, not co-located bands. (At L=4: `k_single = 163.2
/ 96 = 1.70`.)

**Fairness invariants (frozen; bond COUNT is deliberately NOT matched — matching it would forbid the very
cross-band structure under test):** (i) **G-DOF** `dof_MB == dof_SB == 3N`; (ii) **G-BUDGET**
`|budget_SB − budget_MB| / budget_MB < BUDGET_TOL = 1e-9`; (iii) **G-SIGN** all couplings > 0. All three
asserted in `assert_fairness()`. *Smoke 2026-07-08:* G-DOF ✓, G-BUDGET
rel-err **0.0** ✓, G-SIGN ✓ (§11).

---

## §4 THE INSTRUMENTS (frozen)

### M2 — capacity confusion knee (Q1 primary; `capacity_knee()`)
Flatten the arm to an oscillator bond graph (`_arm_bond_graph()`; MB = within-band per band + cross-band
1:1 on consecutive pairs; SB = the torus bonds — **both budget-matched**). Store `P` **binary phase
patterns** `ξ ∈ {0, π}` by Hebbian coupling `J_ij = c_store·(1/P)·Σ_p cos(ξ_i^p − ξ_j^p)` added to the
graph, with `c_store = STORE_PER_OSC·D/(2·n_bonds)` — this **matches both the total storage mass
and the mean per-oscillator drive across arms**, so capacity measures ONLY how the identical budget is
*routed* (co-located bands vs more sites). (Binary `{0,π}` — the Hopfield addressing-topology form,
reconciled with the rig in §1: cos-Hebbian makes each `ξ` an *exact* equilibrium and the `P=1` ground
state, so recall is a genuine attractor descent.) Recall each pattern from a cue with `CUE_CORRUPT_FRAC` (an
M2-tuning knob, §5 †) of oscillators randomized; overlap `m_p = |mean exp(i(θ − ξ^p))|`; **recovered iff
`m_p ≥ TAU_RECALL = 0.80`
AND `argmax_p m == p`** (no confusion). `knee` = the largest `P` with mean-recovery ≥
`KNEE_RECOVERY_FLOOR = 0.50`; `α_knee = knee/D`. **Anti-cheat:** settled overlap must beat the corrupted-cue
overlap by ≥ `RECALL_MARGIN = 0.10` (else recall is echoing the cue, not recalling). **Knee-interior guard
(referee P3):** the knee must be INTERIOR to the P-grid — `0 < knee < max(P_grid)` — for BOTH arms, else the
cell is `UNRESOLVED` (a knee pinned at either grid end-point means the confusion onset was never observed
inside the grid, so the MB-vs-SB ratio is blind even though the stored-vs-foreign pre-cert passed).

### M1 — eigvec tier-recovery (Q1 certifier; `eigvec_recovery()`, ds idiom READ-ONLY)
Spectral-clustering on the `q` lowest K-Laplacian eigenVECTORS (`ds._low_evecs_sparse`,
`ds._recovery_acc`), Hungarian-matched to the planted partition. Certifies the arm's addressing topology
can register planted structure; scale-robust where the eigenGAP is not.

### M3 — transform-fidelity (Q2; `transform_fidelity()`, `value_transform()`)
Clamp band-a (band 0) to a smooth low-spatial-frequency content field `φ_a` (`_smooth_field()`); settle
MB with the read band (band 1) gain-down (`K_WITHIN_READ = 0.15`); read `θ_b`. `T(x) = wrap((n·x − φ)/m)`
with `(n,m) = (2,1)` (frequency multiplication — a genuine non-identity map; `m=1` avoids the sub-harmonic
2-fold degeneracy `m>1` introduces, a legitimacy/void guard) and `φ = PHI_CFC = 0.40`.
`fid_T = |mean exp(i(θ_b − T(φ_a)))|`, `fid_id = |mean exp(i(θ_b − φ_a))|`. **Adjudicated on the MARGIN**
`fid_T − fid_id` (referee P2, §6), NOT on absolute `fid_id`: the `(2,1)` map is partially correlated with
identity on a coherent field, so `fid_id ≈ 0.5` even for an EXACT transform (the field's own order
parameter). **Single-band control:** split the SB torus into a clamped a-region and a read b-region; with
only attractive XY and **no n:m channel** it cannot produce the transform (`fid_T → chance`) — the direct
realization of the B3 break.

> **SB-control gain-asymmetry disclosure (referee P7).** The MB read band is gain-*down*
> (`K_WITHIN_READ = 0.15`) so its output is *written by the cross-band mixing*; the SB control has no
> cross-band channel to gate, so its single band runs at **full** `k_single = 1.70` (no gain-down). This
> asymmetry is **direction-safe for the `WORKS` token**: full within-band coupling gives the SB control the
> *strongest* chance to self-organize a coherent read (and, via the a→b spatial bonds, to track the
> *identity* of the clamped a-region), yet it still cannot synthesize the non-identity `(2,1)` frequency-
> multiplication map — pure attractive XY diffusion has no harmonic-mixing term. So if the SB control's
> `fid_T` stays at chance (the `WORKS` requirement `fid_T_SB ≤ FID_LO`), it does so *a fortiori*; the
> asymmetry can only make the SB control look *better*, never worse. Disclosed, not hidden.

### Causal control (`causal_control()`)
Clamp band-a to two different patterns, read band-b; `response = 1 − PLV(θ_b^A, θ_b^{A'})`. Band-b responds
iff the cross-band channel is live: `response(K_x>0) > 0.15` AND `response(K_x=0) < 0.05`. *Smoke:*
resp_on **0.874**, resp_off **0.0** ✓ (§11).

### Cross-band noise `ρ` + sign-law `Φ(K,ρ)` — REPORTED-ONLY (referee P4; `measure_rho()`, `phi_sign_law()`)
The theory doc's `NPD_BAND_CAPACITY §2.4` derives a matched-DOF **sign law** `Φ(K,ρ) = K·log(ρ+1) −
log(ρ+1/K) − (K−1)·log 2`, with `ρ = σ_c²/σ_i²` the ratio of the site-**common** to band-**independent**
phase-noise variance, and `Φ(3,ρ) = 0` at `ρ* ≈ 0.49`. The rig now **measures `ρ`** (during a settle it
decomposes each site's per-band phase fluctuations into a site-common mean and band-independent residual,
`σ_i² = Var(indep)·K/(K−1)`, `σ_c² = Var(common) − σ_i²/K`) and reports `Φ(K,ρ)` and its predicted sign
**alongside** the Q1 result. **This is REPORTED-ONLY, never a token:** the Q1 verdict is the knee-ratio
(interior-guarded) above; `ρ`/`Φ` are the sign-law's first empirical data point, reported so the theory's
prediction can be checked against the measured knee — not used to adjudicate. *Smoke (toy L=4):* `ρ = 0.417`
→ `Φ = −0.054` → sign-law would predict `BANDS-HURT` (`ρ < ρ*`); at verdict scale this is re-measured and
reported next to the knee token.

---

## §5 FROZEN CONSTANTS (all [DESIGN-CHOICE] unless noted; frozen BEFORE any scoring)

| constant | value | role |
|---|---|---|
| `K_BANDS` | 3 | bands/oscillator (apr66/67 canon) |
| `K_WITHIN` | 0.90 | within-band XY coupling (QLRO edge, `rc.K_CRIT`) |
| `K_X` | 2.40 | cross-band CFC coupling |
| `K_WITHIN_READ` | 0.15 | read-band gain-down (B3 value-gate) |
| `(N_CFC, M_CFC)` | (2, 1) | n:m map — non-identity, degeneracy-free |
| `PHI_CFC` | 0.40 | cross-band phase offset φ |
| `STORE_PER_OSC` | 10.0 † | matched Hebbian storage mass + per-osc drive |
| `TAU_RECALL` | 0.80 | pattern recovered iff overlap ≥ this ∧ argmax |
| `CUE_CORRUPT_FRAC` | 0.50 † | recall cue corruption |
| `KNEE_RECOVERY_FLOOR` | 0.50 | knee = largest P with mean-recovery ≥ this |
| `RECALL_MARGIN` | 0.10 | recall must beat the corrupted cue by this |
| `FID_HI` / `FID_LO` | 0.70 / 0.30 | transform-fidelity high/low bands |
| `FID_MARGIN` | 0.25 | Q2 `WORKS` margin `fid_T − fid_id ≥ this` (referee P2; pinned between exact-transform margin ~0.50 and copy margin ~0) |
| `EIGVEC_TAU_REC` | 0.85 | eigvec-recovery pre-cert threshold (ds:124) |
| `BUDGET_TOL` | 1e-9 | G-BUDGET machine tolerance |
| `SEEDS` | [101,102,103] | fresh; 2/3 majority |
| `L_SMOKE` / `L_VERDICT` | 4 / 12 | D = 48 / 432 |
| `CAP_PGRID_VERDICT` | [1,2,4,8,16,24,32,48,64] | capacity sweep |
| anneal/burn/relax (verdict) | 4000 / 4000 / 6000 | settle budget |

† **M2 storage-tuning knobs** (`STORE_PER_OSC`, `CUE_CORRUPT_FRAC`): these set only whether the capacity
ruler *pre-certifies* (recovers a planted pattern), NOT any token threshold. The build agent finalizes them
at the pre-cert-passing value; the current snapshot is 10.0 / 0.50 (an earlier 6.0 / 0.30 failed pre-cert,
§11). Freeze at whatever value passes pre-cert at verdict scale; they do not touch the frozen adjudicator
margins (§6).

---

## §6 FROZEN BOTH-WAY TOKENS + MARGINS (committed BEFORE any row; NEVER relabeled)

Adjudicated 2/3-seed majority, seeds {101,102,103}. (`adjudicate_capacity()`, `adjudicate_transform()`.)

### Q1 — CAPACITY (`ratio = knee_MB / knee_SB`; interior-guarded, referee P3)
- **UNRESOLVED** [token — the honest end-point, checked FIRST]: the knee is NOT interior to the P-grid for
  at least one arm (`knee = 0` or `knee = max(P_grid)`) ⇒ the confusion onset was not observed inside the
  grid and the ratio is blind. **Distinct from BANDS-EQUIVALENT** (which is a RESOLVED interior tie). If
  returned by top-saturation, the grid is extended upward and re-run (§9).
- **BANDS-BUY-CAPACITY** [token]: both knees interior AND `ratio ≥ CAP_BUY_RATIO = 1.30` (co-located bands
  raise the confusion knee vs the matched-DOF site null at matched budget).
- **BANDS-EQUIVALENT-TO-SITES** [token — the honest null]: both knees interior AND `CAP_HURT_RATIO < ratio <
  CAP_BUY_RATIO` (`1/1.30 ≈ 0.769 < ratio < 1.30`; co-location is nothing special).
- **BANDS-HURT** [token]: both knees interior AND `ratio ≤ CAP_HURT_RATIO ≈ 0.769` (cross-band coupling
  actively lowers capacity).

### Q2 — VALUE-TRANSFORM (MARGIN-based, referee P2)
- **CROSS-BAND-TRANSFORM-WORKS** [token]: `fid_T_MB ≥ FID_HI = 0.70` AND the **margin** `fid_T_MB − fid_id_MB
  ≥ FID_MARGIN = 0.25` (band-b tracks the n:m map SUBSTANTIALLY better than a copy) AND the **single-band
  control at chance** (`fid_T_SB_control ≤ FID_LO = 0.30`), 2/3 seeds. ⇒ B3's "unless" holds; the substrate
  gains a W_V analog. **(Margin, not absolute `fid_id ≤ FID_LO` — that was UNREACHABLE by a perfect
  transform: exact `fid_id ≈ 0.5`, referee P2.)**
- **TRIVIAL-COPY** [VOID token]: `fid_id_MB ≥ FID_HI = 0.70` (a strong copy) **OR** small/negative margin
  with `fid_id_MB ≥ FID_LO` (band-b tracks the identity at least as well as the transform — copy-like, not a
  transform). ⇒ VOID; the void guard fires FIRST (§7). Revise in a new prereg.
- **NO-TRANSFORM** [token]: `fid_T_MB ≤ FID_LO = 0.30` (band-b decorrelated from the map, `fid_id` also
  below the chance band), OR a transform is present but the margin is insufficient / the SB control did not
  fall to chance (the honest fallback). ⇒ B3 refuted on our object; the correspondence break stands.

---

## §7 ADJUDICATION PRECEDENCE (strict order; the first that trips decides)

1. **Fairness VOID.** If G-DOF ∨ G-BUDGET ∨ G-SIGN fails → **VOID** (arms not comparable). No token.
2. **Metric pre-certification VOID (§2).** If any scoring metric fails its pos OR neg control — **or the M3
   adjudicator-reachability plants mis-adjudicate (referee P2)** — → **VOID for that metric**; the metric is
   NOT swapped. If a question's primary ruler is voided, that question is VOID pending a revision. *(The
   clause gates Q1 on M2's pre-cert and Q2 on M3's pre-cert + adjudicator reachability.)*
3. **Causal VOID (Q2).** If the causal control fails (band-b does not respond to K_x, or responds with
   K_x=0) → the Q2 channel is not live → VOID.
4. **A0 anti-cheat (Q1).** Capacity recall must beat the corrupted cue by `RECALL_MARGIN` (else it echoes
   the cue). Failure voids the knee.
5. **Knee-interior UNRESOLVED (Q1, referee P3).** If either arm's knee is NOT interior to the P-grid
   (`0 < knee < max(P_grid)` fails) → **UNRESOLVED**, before any BUY/EQUIVALENT/HURT token. This is a
   RESOLVED-ness end-point, distinct from the interior tie BANDS-EQUIVALENT.
6. **TRIVIAL-COPY VOID (Q2).** `fid_id_MB ≥ FID_HI = 0.70`, **or** small/negative margin with `fid_id_MB ≥
   FID_LO` (referee P2) → **TRIVIAL-COPY** (void), before any positive/negative transform token.
7. **Both-way tokens (§6)** by frozen margins, 2/3-seed majority.
8. **AMBIGUOUS.** If seeds disagree such that dropping one flips the token → **AMBIGUOUS**, reported loudly,
   never relabeled toward a pole.

---

## §8 ANTI-SMUGGLING CONTRACT (asserted in code; `anti_smuggling_asserts()`)

- **(1) Only band-vs-sites varies** — matched DOF + budget (§3). [assert]
- **(2) The cross-band channel is CAUSAL** — band-b moves iff K_x>0 (§4 causal control). [assert]
- **(3) The transform token requires the void guard** — `fid_id` high ⇒ TRIVIAL-COPY, baked into the
  adjudicator (§6/§7). [structural]
- **(4) Capacity recall beats the corrupted cue** — `cue_beat_median > RECALL_MARGIN`. [assert when caps
  supplied] *(Checked when caps are supplied to the assert; current snapshot: M2 functional, §11.)*
- **(5) Fresh seeds** {101,102,103}; **(6) no raw `hash()`** — all randomness from
  `np.random.default_rng(seed)`; determinism proved by a `hashlib` digest (`determinism_digest()`)
  invariant across `PYTHONHASHSEED`. [assert `SEEDS == [101,102,103]`]

---

## §9 SEEDS, GRID, RUNTIME BUDGET, CPU DISCIPLINE

- **Seeds:** {101,102,103}, 2/3-seed majority.
- **Grid:** Q1 capacity sweep `P ∈ [1,2,4,8,16,24,32,48,64]`; Q2 map `(n,m)=(2,1)`, `φ=0.40`, consecutive
  band pairs. Base torus: **smoke L=4** (D=48), **verdict L=12** (D=432).
- **Runtime (budget AMENDED to ≤ ~60 min, referee P5):** `project_runtime()` micro-benchmarks one cell and
  extrapolates. *Smoke projection 2026-07-08 (post-fix):* the **Q2 transform** verdict is ~16 s (6 settles);
  the reported-only **ρ** is ~8 s (3 settles); the **Q1 capacity sweep** is ~**0.92–0.96 h** (1194
  settles = `Σ(P) × arms × seeds`) — total **~55–58 min** (bench-noise-dependent single-cell
  extrapolation). **Per P5 we AMEND the budget to ~60 min rather
  than weaken the instrument**: the P-grid and settle budget are the frozen resolution the knee-interior
  guard (§4, P3) needs, and trimming them below the projected knee region would blind the very
  discrimination Q1 exists to make. The ~5-min headroom absorbs bench noise. (Should a verdict return
  UNRESOLVED by top-saturation, the grid is extended upward in a revision — that is the only sanctioned grid
  change, and it *raises* runtime, handled by re-scheduling not by trimming.)
- **CPU DISCIPLINE (hard):** **5 verdicts are running on this machine.** This rig **MUST NOT fire while
  they hold the CPU.** Smoke is SMALL (< 2 min at L=4, measured 0.5 s) and is the only thing run. The
  verdict is the orchestrator's, launched when the machine is free.

---

## §10 THE m^D COUNTING — tiered CONJECTURE-ours (NOT scored; the theory this test probes)

The capacity ansatz [**CONJECTURE-ours**, until derived]:

> Separable-coordinate capacity ~ `m^D`, where **`m`** = per-circle resolution set by the phase-noise floor
> (a Fisher / phase-diffusion argument — how finely one collective circle coordinate is distinguished
> before diffusion blurs it), **`D`** = effective circle-dimensions = bands × depth.

Anchors (verified): a phase-locked cluster ⇒ one collective circle coordinate; `k` clusters ⇒ a `T^k` slow
manifold; NPD = nested spectral/coherence tiers (`Foundation/Rung0_Substrate/NestedDepth.lean`;
`NPD_COMPLETE_2026-07-07.md`). **Bands raise the base `m`** (Q1 tests whether they do, at matched DOF);
**nesting raises the exponent `D`** (the deep-substrate NPD ladder). The capacity law from
`DEEP_SUBSTRATE_DIAGNOSIS_2026-07-08.md §2.2` (`gap_ratio ≈ 2.5·contrast/L`; recovery holds via
eigenVECTORS as the gap closes; finest tier softens to 0.904) predicts *where* recovery should degrade — a
capacity number that violates it is flagged, not scored. **m^D is CONJECTURE-ours and is NOT a token.**

---

## §11 THE 2026-07-08 SMOKE (honest snapshot; `multiband_substrate_results_smoke.json`; runtime 0.5 s)

*The rig is under active build-agent iteration; the numbers below are the current snapshot and moved during
authoring (M2 was non-functional at an earlier snapshot — stored 0.528 — and was repaired to 0.931; the
anti-PPL clause caught it in the interim, exactly as designed). The **durable observations** after the
"Durable" heading are what the D-agent stands behind regardless of further iteration.*

| stage | current snapshot (post-referee-fixes) |
|---|---|
| S1 fairness | **PASS** — MB 48 DOF/128 bonds/budget 163.2; SB 48 DOF/96 bonds/k_single 1.70/budget 163.2; G-BUDGET rel-err **0.0** |
| S2 pre-cert M1 eigvec | **PASS** — planted 1.000 (≥0.85), shuffled 0.500 (<0.85) |
| S2 pre-cert M2 capacity | **PASS** — stored overlap **0.931** (≥0.80); foreign 0.455 (<0.80) |
| S2 pre-cert M3 transform | **PASS** — exact fid_T **1.000**/fid_id **0.509**/**margin 0.491**; random fid_T 0.079/fid_id 0.087 (plants at `L_cert=12`) |
| S2 M3 adjudicator plants (P2) | **PASS/REACHABLE** — exact→**CROSS-BAND-TRANSFORM-WORKS**, identity→**TRIVIAL-COPY**, random→**NO-TRANSFORM** |
| S3 build+settle+eigvec | pass — eigvec MB 1.000 SB 1.000 |
| S4 causal | **PASS** — resp_on 0.874, resp_off 0.000 |
| S5 capacity knee (smoke) | knee **1 on both arms** (recovery 1.0 @P=1, 0 above) → NOT interior at L=4 → **UNRESOLVED** (P3 guard; no longer a blind BANDS-EQUIVALENT) |
| S6 transform (tiny) | fid_T_MB 0.677, fid_id_MB 0.561, fid_T_SB 0.164 (tiny-scale; not a token) |
| S6b ρ + Φ (reported-only, P4) | ρ **0.417**, Φ(3,ρ) **−0.054** → sign-law would predict **BANDS-HURT** (ρ < ρ*≈0.49; REPORTED-ONLY, not a token) |
| S7 adjudicators | all **7** tokens fire on synthetics (Q1 4-way incl. UNRESOLVED, Q2 3-way) — **pass** |
| S8 anti-smuggling | **PASS** (G-DOF/G-BUDGET/G-SIGN/causal/seeds) |
| determinism digest | `e72fa1c4d267e13b` — **byte-identical across `PYTHONHASHSEED ∈ {0,1,12345}`** |
| runtime projection | Q2 ~16 s + ρ ~8 s + Q1 capacity sweep = **~55–58 min** (bench-noise-dependent; budget amended to ~60 min, P5) |
| **`smoke_pass`** | **True** (all seeds) |

**Durable observations (the D-agent stands behind these regardless of further build iteration):**

1. **The fairness crux is clean and the channel is real.** Matched DOF + matched budget to machine zero
   (rel-err 0.0), and the cross-band channel is causal (band-b responds 0.874 with K_x on, 0.000 off). The
   band-vs-sites contrast is the ONLY thing that differs — the crux is honestly set.
2. **Discrimination is a VERDICT-SCALE question, invisible at smoke — and now GUARDED.** At L=4 both arms
   give knee=1 and eigvec=1.000 — the metrics agree because the substrate is tiny. Whether co-location
   *buys* capacity can only appear in the capacity SWEEP at L=12 (D=432). **Referee P3 fix:** because both
   knees pin at the grid *bottom* (knee=1 is not the interior of `[1,…,64]` — recovery never crosses the
   floor *above* P=1), the L=4 toy now correctly returns **UNRESOLVED**, not a blind `BANDS-EQUIVALENT`. The
   knee-interior guard makes the "both arms saturate identically" blind-spot an explicit token, not a silent
   tie. The pre-certification proves the rulers *can* see structure and *do* floor on nulls; it does not
   (and cannot) pre-decide the token.
3. **Q2 `WORKS` threshold tension — RESOLVED (referee P2).** For the `(2,1)` map, `fid_id = |mean e^{i(θ_b −
   φ_a)}|` reduces (at the exact transform) to the *order parameter of the content field* — ≈ 0.50 on the
   smooth `φ_a` (pre-cert logs fid_id 0.509). Under the *old* absolute `fid_id ≤ FID_LO = 0.30` gate **a
   perfectly correct transform adjudicated NO-TRANSFORM — the `WORKS` token was UNREACHABLE.** Fixed by
   re-basing `WORKS` on the **margin** `fid_T − fid_id ≥ FID_MARGIN = 0.25` and firing `TRIVIAL-COPY` on
   small margin + above-chance fid_id (§6). The pre-cert now *proves* reachability: exact→WORKS (margin
   0.491), identity→TRIVIAL-COPY, random→NO-TRANSFORM (§2, §11 table).
4. **Runtime — RESOLVED by budget amendment (referee P5).** The capacity sweep projects **~55–58 min**
   (`Σ(P) × arms × seeds` = 1194 settles at L=12; bench-noise-dependent) + Q2 ~16 s + reported-only ρ ~8 s.
   Rather
   than trim the P-grid or settle budget (which are the frozen resolution the knee-interior guard needs), the
   budget is **amended to ~60 min** (§9). The instrument is not weakened for a deadline.
6. **ρ + sign-law Φ(K,ρ) are now MEASURED and reported (referee P4).** The rig measures the cross-band
   noise ratio ρ and reports Φ(K,ρ) alongside Q1 as the theory's first data point — reported-only, never a
   token. Smoke toy: ρ 0.417 → Φ −0.054 → the sign-law *would* predict BANDS-HURT (ρ < ρ*≈0.49); the
   verdict Q1 token remains the interior-guarded knee ratio, checked *against* this prediction, not by it.
5. **The anti-PPL clause demonstrably works.** It held M2 VOID while it was broken (stored 0.528) and
   admitted it only once it recovered a planted pattern (0.931). No metric was silently swapped to rescue a
   run — the exact failure mode this program keeps hitting.

---

## §12 PROVENANCE / CITATION-VERIFICATION LOG (every citation opened on disk this session)

| citation | file:line | claim used | verified |
|---|---|---|---|
| archived 3-band engine | `PARADIGM_HANDOFF_2026_05_05_COMPREHENSIVE.md:164` | "Multi-band L0/L1 (apr66/apr67): 3 bands geometric offsets on S¹" | ✓ read |
| engine multi-band impl | `lattice_engine/src/metal_transformer.rs:314-330` | num_bands parallel phase channels, `band_offsets[b]=-π+2π·b/num_bands`, weights 1/B | ✓ read |
| PPL-blindness (metric-shape trap) | `SESSION_HANDOFF_2026_04_30.md:11` | "all variations settled within 1% … the metric was structurally insensitive" | ✓ read |
| PPL-blindness (why) | `SESSION_HANDOFF_2026_04_30.md:18` | "L1 lives in directions PPL doesn't measure" | ✓ read |
| break B3 | `ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md:127-133` | W_V no single-band analog; "unless multi-band → cross-band mixing/gain matrix" | ✓ read |
| B3 "unless" → this test | `ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md:334` | PARTIAL→SUPPORTED if a multi-band substrate gives W_V a working cross-band analog | ✓ read |
| CFC bio-anchor (multi-band) | `bibliography.md:390-393` | Giraud & Poeppel 2012: delta/theta/gamma multi-band phase-locking; "primary bio-anchor for multi-band coherence" | ✓ read |
| CFC bio-anchor (θ-γ) | `bibliography.md:42-43` | Canolty et al. 2006 Science: gamma power phase-locked to theta (the n:m CFC form) | ✓ read |
| eigvec-recovery ruler | `deep_substrate.py:302,311` + `DEEP_SUBSTRATE_DIAGNOSIS_2026-07-08.md §4` | scale-robust deep-substrate instrument (1.000@L=96, finest 0.904) | ✓ read |
| nested-torus / NPD kernel | `Foundation/Rung0_Substrate/NestedDepth.lean` | NPD = coherence-gated recursive coarse-graining depth; T^k slow manifold | ✓ read |
| geometry / dynamics reuse | `edge_memory_v2.py:160,194` | `lattice_neighbors`, `grad_H_bonds` (per-bond K) — imported READ-ONLY | ✓ read |
| prereg gate idiom | `deep_substrate.py:829` | `prereg_committed()` refuses `--run` until this file is committed clean | ✓ read |
| the rig (this prereg's instrument) | `multiband_substrate.py` funcs: `build_multiband`/`build_singleband_matched`/`assert_fairness`/`causal_control`/`capacity_knee`/`transform_fidelity`/`value_transform`/`precertify_metrics`/`adjudicate_capacity`/`adjudicate_transform` | build/fairness/causal/capacity/transform/pre-cert/adjudicators | ✓ read |

---

## §13 SCOPE / DISCIPLINE LEDGER

- **New files only.** This prereg + `multiband_substrate.py` (owned by the build agent — imported READ-ONLY
  understanding here; **not edited by the D-agent**). `deep_substrate`, `edge_memory_v2`, `routing_check`,
  `flash_routing` are used READ-ONLY by the rig; the shared harness modules are NEVER edited.
- **No lake.** No Lean, kernel, or registry touched.
- **Verdict GATED.** `--run` refuses until this prereg is committed clean (`prereg_committed()`), AND — per
  §2/§7 — **Q1 additionally requires M2 to pass pre-certification and Q2 requires M3 pre-cert + adjudicator
  reachability** (all pass at the 2026-07-08 post-fix smoke; the gate still refuses because the prereg is
  uncommitted — fail-safe verified).
- **Frozen both-way tokens BEFORE any scoring** (§6). Matched-DOF + matched-budget asserted IN CODE (§3).
  Positive AND negative controls for every metric, pre-certified at smoke (§2, §11).
- **Reproducible.** No raw `hash()`; seeded `np.random.default_rng`; `hashlib` determinism digest
  (`e72fa1c4d267e13b`) invariant across `PYTHONHASHSEED`.
- **No git commits from the D-agent.** The orchestrator reviews, reconciles the filename (top banner),
  commits, and fires the verdict when the CPU is free.
- **CPU.** 5 verdicts running; smoke SMALL (0.5 s at L=4); no heavy launch.
- **Referee punch-list — ALL RESOLVED (2026-07-08):** **P1** prereg-filename reconciled (rig repointed to
  the on-disk path; gate resolves + still refuses uncommitted) and rig DESIGN-CHOICEs reconciled into the
  prereg (binary `{0,π}` Hopfield storage, §1/§4). **P2** Q2 `WORKS` re-based on the margin `fid_T − fid_id ≥
  FID_MARGIN = 0.25` (was unreachable under absolute fid_id ≤ FID_LO); pre-cert now proves the three plants
  adjudicate WORKS / TRIVIAL-COPY / NO-TRANSFORM. **P3** knee-interior guard + `UNRESOLVED` token added
  (Q1 4-way). **P4** cross-band ρ + sign-law Φ(K,ρ) measured and reported-only (§4). **P5** runtime budget
  amended to ~60 min (~55.5 min projected). **P6/P7** theory citation + SB gain-asymmetry disclosure (§4;
  theory doc). Nothing left open but the orchestrator's **commit + fire**. M2's pre-cert passes (stored
  0.931; foreign 0.455) — watch the foreign-overlap margin at verdict scale.

*Nothing above is claimed proven. The archived 3-band mechanism (§0) is a real engine artifact tested only
under a blind ruler; this is the fair test it never got. Q1 and Q2 are frozen both-way and will not be
relabeled whichever pole fires — and Q1 will not fire at all until its ruler earns its pre-certification.*
