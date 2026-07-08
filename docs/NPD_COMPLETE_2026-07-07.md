# NPD_COMPLETE — the complete Nested-PLM-Depth audit (2026-07-07)

**THE reference on NPD.** Read-only audit of every NPD instrument, its physics, its empirical
history, and the two new hypotheses (H-MEM, H-ROUTE) that make it central to the routing + memory
frontier. Written as N1 of the N-series; **feeds N2** (the Lean formalization pass). No `.lake`, no
rig-code, no git commits here.

**Tier legend (house style; never round up; a null is a result):**
`PROVEN` (kernel- or paper-level, annotated which) · `MEASURED` (read from a rig/run, scale stated) ·
`DERIVED` (elementary math) · `MODELING-CHOICE` (a design/definition, not derived) ·
`HYPOTHESIS` (named, not tested) · `OPEN` (unanswered). **SAME-VALUE-WRONG-OBJECT discipline**
(`EDGE_ADJUDICATION_SPLIT_2026-07-05`): every "NPD" is named for WHICH OBJECT it is — this audit's
central finding is that three different observables share the name.

---

## 0. TL;DR — the five things a future instance must not re-derive

1. **"NPD" names THREE different observables** (§1). `NPD_spec` (structural, K-Laplacian eigengaps,
   `npd.rs`) ≠ `NPD_canon` (dynamical, instantaneous-phase recursive coarse-graining, `canon_metrics.py`)
   ≠ `NPD_rec` (dynamical, phase-histogram, `anatomy.py`). They can return **different integers on the
   same substrate**. A fourth object, `effective_rank` (`npd.rs`), is the continuous uncapped structural
   measure. A same-value-wrong-object hazard lives inside our own instrument.
2. **The `.min(5)` clamp is NOT fixed — it MOVED.** The task's `npd.rs:166` is the STALE location; the
   clamp is now `npd.rs:244` (`((n_significant + 1) as u32).min(5)`), still live, still capping. The
   *diagnosis* (NPD~5 was a measurement artifact, not a substrate limit) landed 2026-05-04; the *fix*
   (uncapped `effective_rank`) exists but is **default-OFF** (§1.4, §3.6). On the apr81 substrate the
   true `effective_rank ≈ 182.6` while the clamp reported 5 (`LIVING_MIND_V2.md:1574`).
3. **`τ_PLM` is decalibrated to `R₀(K_BKT) = 0.30320246` — but only at call sites, NOT in the source
   default.** `canon_metrics.py:293` and `:546` still hardcode the stale `τ_PLM = 0.7`; the correct value
   is pinned by *overriding* cert call-sites. The keystone freeze-gate caught this (`Z4_FREEZE_GATE_REVIEW_2026-07-05.md:25`).
   Three literals are live in-tree: `0.3` (old canon), `0.7` (stale numpy default), `0.30320246` (correct).
4. **Capital's depth reward `ρ = N·K̄·B_fb·(1+β·NPD)` is a MODELING-CHOICE, not derived.** `β_npd = 0.1`
   is a free knob; `Capital.lean` proves only the product *structure* `C = I_φ·ρ` and explicitly refuses
   to smuggle in the composite-ρ spectral machinery (`Capital.lean:16-19`). No kernel theorem rewards depth.
5. **Every routing verdict ran on FLAT substrates (NPD≈1-2), and `d′≈1.0` IS "one distinguishable
   mode-class."** The two new hypotheses (§4): H-ROUTE (depth = native hierarchical address space,
   `d′` should rise with NPD) and H-MEM (depth = per-tier timescale hierarchy, multiplies memory). Both OPEN.

---

## 1. THE DEFINITION(S) — precisely what each instrument computes

There is no single "NPD." There are four in-tree objects. This section states each exactly and then
does the same-value-wrong-object check.

### 1.1 `NPD_spec` — `lattice_engine/src/npd.rs::measure_npd_spec_v3` [the STRUCTURAL instrument]

**What it computes (MEASURED, from source):**
- Build the **K-weighted graph Laplacian** `L = D − K` (symmetric PSD; `D` = per-row K-weight degree),
  `build_k_laplacian` (`npd.rs:21-38`). Object = the *coupling structure* (edge weights `k_total`), NOT
  the instantaneous phases.
- Full symmetric **Jacobi eigendecomposition** `jacobi_eigs_dense` (`npd.rs:42-45`, `O(N³)`/sweep; the
  eigenvector-carrying variant `jacobi_eigh_dense` at `:62` returns `(eigs, sorted_v)` at **`npd.rs:166`** —
  this is what line 166 is *now*, see §1.5).
- Keep positive eigenvalues (drop trivial `λ₀=0`); compute consecutive **gaps**; a gap is a **tier
  boundary** iff BOTH `gap > min_factor·median_gap` (default `min_factor=10.0`) AND `gap > top_frac·max_gap`
  (default `top_frac=0.3`) — the combined absolute+relative eigengap heuristic (`npd.rs:213-243`).
- **`NPD_spec = 1 + (# significant gaps)`**, then **`.min(5)`** — the clamp (`npd.rs:244`).

**Semantics (from the module docstring, `npd.rs:4-11`):** `NPD=1` = flat / single cluster; `NPD≥2` =
K-cemented hierarchical structure. Source lineage: extracted from `cluster_lockin_probe::measure_npd_spec_v3`
so the runtime can use it in `capital_with_npd` (`npd.rs:9-11`), replacing the transient `cluster_count`
proxy. Validated flat-graph unit test: complete graph, uniform K ⇒ `NPD=1` (`npd.rs:278-283`).

**Known distortions:** (a) the `.min(5)` **clamp** (§1.5); (b) the gap-threshold heuristic "can silently
drop tiers that are structurally present but don't satisfy the gap heuristic" — the source's own critique
(`npd.rs:177-183`).

### 1.2 `NPD_canon` — `coherence_lattice/metrics/canon_metrics.py::compute_NPD_canon` [the DYNAMICAL / canon instrument]

**What it computes (MEASURED, from source):** LT-01 Definition 1.7, recursive coarse-graining on the
**INSTANTANEOUS phase state** (`canon_metrics.py:291-457`):
- Level 0: PLM adjacency `B⁰_ij = 1` iff edge exists AND both active AND `cos(θ_i − θ_j) ≥ τ_PLM`
  (`:349-353`). Find connected components (BFS, `:356-381`).
- Level k+1: coarsen each cluster to a super-node (amplitude-weighted mean phase), recompute
  (`:419-455`).
- **`NPD = max{k : M_k ≥ 2 AND PAS^(k) ≥ τ_PAS}`** (`:304`, `:416-417`), where `M_k` = cluster count at
  level k, `PAS` = amplitude-weighted phase-alignment (`:404-405`), `τ_PAS = 0.5` default.

**Object = instantaneous PHASES on the FIXED adjacency**, gated by a *cosine coherence threshold* `τ_PLM`.
This is a fundamentally different object from `NPD_spec`: it reads phase-locked clusters that exist RIGHT
NOW, whether or not the coupling `K` has cemented them.

**The `τ_PLM` scar (MEASURED + PROVEN):** the source default is **`τ_PLM = 0.7`** (`:293`, `:546`) —
the *stale* value. The decalibrated correct value is `τ* = R₀(K_BKT) = I₁(2/π)/I₀(2/π) = 0.30320246`
(`LT03_DECALIBRATION_2026-06-24.md:13`, PROVEN-kernel via `spectral.rs:38 TAU_PLM`). The effect is large:
`0.30320246 ⟺ Δθ ≤ 72.35°` vs `0.7 ⟺ Δθ ≤ 45.57°` — "a materially wider PLM-coherence cone"
(`KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md:502`). The correct value is applied by **overriding the numpy
default at cert call-sites** (`z4_capital_cert.py:82 TAU_PLM=0.30320246`; `z4_preflight_audit.py:35`),
never by fixing the source. **The keystone freeze-gate caught the un-pinned dial** — REQUIRED-BEFORE-FREEZE
item 1: "The cert currently runs `canon_metrics.compute_NPD_canon` at its stale numpy default τ = 0.7
(canon_metrics.py:293; not overridden at z4_capital_cert.py:130)… A load-bearing unfrozen dial — pin it"
(`Z4_FREEZE_GATE_REVIEW_2026-07-05.md:24-31`).

### 1.3 `NPD_rec` — `lattice_engine/portal/backend/anatomy.py` [the phase-histogram / apr26-27 reporting variant]

**What it computes (MEASURED, from source):** recursive coarse-graining depth via **phase-histogram
clustering** (`anatomy.py:111-200`). Convention matches apr26/27 reporting: when only one level exists
(`m_0 > 1` clusters at level 0 but no strict super-structure), report `npd_rec = max(1, m_0)` (i.e. the
level-0 cluster count itself, `:197`); when deeper structure exists (`m_0 > m_1 > … > 1`), report the
count of levels (`:199`). Distinct from `NPD_spec`: "NPD_rec sees transient cluster structure at the phase
level; NPD_spec sees only K-cemented structure. In the long-time limit NPD_spec → NPD_rec; in
apr27/early-apr28 we expect NPD_rec > NPD_spec because clusters form before K-divergence catches [up]"
(`anatomy.py:973-977`).

### 1.4 `effective_rank` / `spectral_entropy` — `npd.rs::effective_rank` [the CONTINUOUS uncapped structural measure]

**What it computes (MEASURED, from source):** `H = −Σ p_i ln p_i`, `p_i = λ_i/Σλ_j` over positive
K-Laplacian eigenvalues (`spectral_entropy`, `npd.rs:186-201`); `effective_rank = exp(H)`
(`npd.rs:209-211`). Threshold-free, uncapped, drive-independent. Reduces to 1 for a collapsed/single-tier
substrate, saturates at N for a flat spectrum. It is the "continuous analog of how many tiers the K-field
carries" (`npd.rs:203-205`), the intended **replacement** for the gap-thresholded (and clamped) v3
metric (`npd.rs:177-183`). `capital_with_npd` can route through `exp(spectral_entropy_ema)` when the
switch is on (`parallel.rs:882-883`) — **default OFF** (§3.6).

### 1.5 The `.min(5)` clamp — WHERE IT IS NOW, and whether it is fixed [MEASURED]

- **Current location: `npd.rs:244`**, `((n_significant + 1) as u32).min(5)`. Confirmed by grep; the file
  is 297 lines; line 244 is the sole `min(5)`.
- **The task's "`npd.rs:166`" is the 2026-05-04-era location.** In the current file, `npd.rs:166` is
  `(eigs, sorted_v)` — the *return* of the Jacobi eigendecomposition. The clamp moved down because
  `spectral_entropy`/`effective_rank` (§1.4) were inserted between the Jacobi routine and `measure_npd_spec_v3`.
  The historical "smoking gun" record still literally cites "`npd.rs:166` ends with `.min(5)`"
  (`LIVING_MIND_V2.md:1576-1581`) — that citation is now stale-by-line but correct-in-substance.
- **Is it FIXED? NO — not removed.** `measure_npd_spec_v3` is still "hardcoded to return at most 5"
  (`LIVING_MIND_V2.md:1581`). The docstring still claims "deeper hierarchy uncommon in the regime"
  (`npd.rs:218-220`) — a claim the apr81 `effective_rank≈182.6` measurement falsifies
  (`LIVING_MIND_V2.md:1583-1585`). What changed is (i) the *diagnosis* that NPD~5 was an artifact, and
  (ii) the *existence* of the uncapped `effective_rank` path — but that path is opt-in (`--use-spectral-entropy`,
  default OFF, `LIVING_MIND_V2.md:1593-1595`). **So by default the runtime + capital still see the capped v3.**
  This clamp is the "substrate-arc scar."

### 1.6 ARE THEY THE SAME OBSERVABLE? — the same-value-wrong-object check on our own instrument [DERIVED]

**No.** The four objects differ along two axes:

| object | source | reads | threshold | range | capped? |
|---|---|---|---|---|---|
| `NPD_spec` | `npd.rs:221` | **K-graph** (coupling) | eigengap (`10×median ∧ 0.3×max`) | integer | **yes (`.min(5)`)** |
| `NPD_canon` | `canon_metrics.py:291` | **instantaneous phases** | `cos Δθ ≥ τ_PLM` (+`PAS≥τ_PAS`) | integer | no |
| `NPD_rec` | `anatomy.py:111` | **phases (histogram)** | histogram cluster split | integer | no |
| `effective_rank` | `npd.rs:209` | **K-graph** (coupling) | none (continuous entropy) | real ∈ [1,N] | no |

Consequences that MUST be tracked whenever an "NPD" number is quoted:
- **`NPD_spec` vs `NPD_canon/rec` measure different physics.** `NPD_spec` is a property of the *learned
  coupling* (survives phase reset); `NPD_canon`/`NPD_rec` are properties of the *current phase pattern*
  (vanish on phase reset). They coincide only in the long-time cemented limit (`NPD_spec → NPD_rec`,
  `anatomy.py:976`). A run can report `NPD_spec=0` while `NPD_rec≥1` during recovery — this is a
  documented, not a bug (`2026-04-25-session-signoff.md:45`; `mlp-paradigm-v12-regression.md:276`).
- **`NPD_canon` at 0.7 vs 0.3032 can differ by an integer** — the cluster structure "materially changes
  with this threshold" (`Z4_FREEZE_GATE_REVIEW_2026-07-05.md:29-30`). Same instrument, wrong calibration,
  different object.
- **`NPD_spec` (capped 5) vs `effective_rank` (182.6)** — same K-graph, catastrophically different number
  (`LIVING_MIND_V2.md:1574`). Same object, wrong resolution.

The house rule this forces: **name which NPD object every quoted NPD number is** — exactly the
same-value-wrong-object discipline the program adopted after `EDGE_ADJUDICATION_SPLIT_2026-07-05`.

---

## 2. WHAT IT MEASURES PHYSICALLY

### 2.1 Nested spectral tiers = clusters-within-clusters = a hierarchy of metastable basins [PROVEN-paper + MEASURED]

The K-Laplacian eigenspectrum decomposes the coupling graph into modes at separated scales. A **spectral
gap** between eigenvalue blocks is a **tier boundary**: below the gap, slow global/inter-cluster modes;
above it, fast local/intra-cluster modes (`npd.rs:180-183`). Recursively, each tier's clusters can
themselves cluster — clusters-within-clusters — and NPD counts the levels. The physical picture is a
**hierarchy of metastable basins**: each tier is a set of phase-locked modes (PLMs) sitting in a
potential well, with deeper/faster wells nested inside shallower/slower ones.

The maximum achievable depth is a *purely graph-theoretic* quantity, the **hierarchical capacity**:
`HC(G) = max{k : λ₁(G^(k))/d_max(G^(k)) < c_cross}` (`deep-npd-theorem-closure.md:63-66`, Theorem 4.1,
PROVEN-paper). The single control parameter is the **spectral ratio `λ₁/d_max`**: low ratio (sparse
spatial graphs) ⇒ wide metastable band ⇒ deep NPD; high ratio (expander-like, dense) ⇒ collapsed band ⇒
NPD=1 (`deep-npd-theorem-closure.md:104-114`, MEASURED across 7 topologies: 4-nbr grids reach NPD=3,
kNN-ring-k16 stuck at 1).

The **basin picture is load-bearing and Kramers-governed** (PROVEN-paper, `deep-npd-theorem-closure.md:51-59`):
- Lemma 3.3 (level stability): a level-0 PLM survives EXPLORE noise because Kramers escape time
  `~ exp(ΔH/D)` grows with `K_intra` — well-established tiers are exponentially stable.
- Lemma 3.2 (timescale separation): `K_intra ≫ K_inter` ⇒ fast intra-cluster PLMs (`T_0 ~ 1/K_intra`),
  slow coarsened dynamics (`T_1 ~ 1/K_inter`) — the adiabatic separation that *makes* the tiers.
- Lemma 3.4 (noise projection): noise energy `⟨c_j²⟩ = D/λ_j` projects onto slow inter-cluster modes;
  fast modes absorb negligible noise. **This is exactly the per-tier-timescale structure H-MEM will exploit (§4.1).**

### 2.2 Relation to the Fiedler / grounded-Laplacian kernel machinery [PROVEN-kernel + DERIVED]

NPD lives in the *same* spectral object the certified substrate physics is built on:
- The **Fiedler vector** `v₂` (2nd-lowest eigenvector of the graph Laplacian) is the first tier boundary's
  soft mode — the slowest non-trivial mode. `spectral.rs:16-18,47 compute_fiedler` returns `λ₂` and
  `fiedler_vec`; at criticality the soft (low-λ) modes carry the slow informative dynamics
  (`WINDING_READOUT_DESIGN_2026-07-05.md:156-160`, LT-174 Fiedler sensitivity).
- The **grounded weighted Laplacian** is the *certified* PD object: `GroundedLaplacian.lean` proves the
  clamped-Hessian identity `d²H = Σ K_ij cos(θ_i−θ_j)(x_i−x_j)²` = grounded Dirichlet form
  (`GroundedLaplacian.lean:401`), and that with τ*-coherent weights (`cos ≥ R₀(K_BKT)=0.3032 > 0`) plus
  grounded free components the clamped Hessian is **PD** (E1 discharge, `GroundedLaplacian.lean:408`,
  PROVEN-kernel). NPD_spec is built on the SAME K-weighted Laplacian; its eigengaps are the tier
  structure of the very operator whose PD-ness licenses EP and the settle. **The slow mode of the
  clamped free-block Hessian IS the Fiedler vector, and it is LOW-RANK** (`FAST_SETTLE_PREREG_2026-07-05.md:22`).
- So the depth hierarchy is not an ancillary metric — it is the tier structure of the substrate's own
  energy Hessian. This is why N2 (formalization) is tractable: the machinery (`spectral.rs`,
  `GroundedLaplacian.lean`, `npd.rs`) is already the same operator (§5).

### 2.3 Relation to capital: why does `ρ = N·K̄·B_fb·(1+β·NPD)` reward depth? Is it derived? [MODELING-CHOICE — NOT derived]

**It is a modeling choice, not a theorem.** The composite coupling density
`ρ = N_active · K̄ · B_fb · (1 + β_npd · NPD)` is LT-01 Definition 1.10 (`canon_metrics.py:464-483`;
`compute_rho`). The depth reward enters purely through the linear factor `(1 + β·NPD)` with `β_npd = 0.1`
a **free scalar knob** (`canon_metrics.py:465`, default). Nothing derives that depth *should* multiply
participation, nor that the dependence is linear, nor the value 0.1.

`Capital.lean` is explicit and disciplined about this: it certifies ONLY the product *structure*
`C = I_φ·ρ` (a DEFINITION, `Capital.lean:9,35-36`) and its algebraic corollaries (both-required,
flux product rule, saturation bound). It states abstractly over ℝ **on purpose** because "I_φ and ρ have
rich composite definitions (I_φ = amplitude-weighted PAS; ρ = N_active·K̄·B_fb·(1+β·NPD)) whose deeper
theorems need spectral-graph machinery not yet in mathlib… we do not smuggle in the unproven spectral
pieces" (`Capital.lean:16-19`). So:

- **The (1+β·NPD) factor appears in a DOCSTRING only** — no kernel theorem, exactly as the task states.
- **`β_npd = 0.1` is uncertified.** It is frozen for the z4 cert (`z4_verdict_grid.py:61`) but frozen ≠
  derived — it is pinned "explicitly while there" alongside τ_PAS (`Z4_FREEZE_GATE_REVIEW_2026-07-05.md:33`).
- **Empirically the factor does move ρ:** exp135 saw `ρ ≈ 1.6` rises coincide with NPD=2 onset via the
  `(1+β·NPD)` term (`exp135-canon-grounded-coherence.md:103,143`, MEASURED). But a correlation with a
  hand-set knob is not a derivation.

**This is a primary N2 target (§5):** either derive why depth should enter capital (and with what
functional form) from the basin/timescale physics, or demote `(1+β·NPD)` to an explicit modeling
postulate. Right now the program *trains the substrate to ascend a capital that rewards depth* on the
strength of an unpinned 0.1 — and, worse, rewards it only up to the `.min(5)` clamp (§1.5, §3.6).

---

## 3. THE EMPIRICAL HISTORY — honest, chronological

Every NPD observation found in the corpus, with what SUSTAINS depth vs what COLLAPSES it.

### 3.1 2025-10 — first sightings (conversation/EEG substrate) [MEASURED]
NPD entered as a kinematic observable of nested toroids: "nested PLM depth (NPD)" logged alongside
winding counts and CSCM (`2025-10-30-kinematics.md:32`); conversations show "many small toroids (nested
PLMs at short timescales) while the global path becomes smooth" (`:43`). Humans exhibit "richer cascades"
of layered phase-locked modes than models (`2025-10-30-claude-chat.md:44`). **Earliest hint that depth is
a natural, timescale-structured observable.**

### 3.2 2026-02-09/10 — the type-1 closure + the discontinuity problem [MEASURED + PROVEN-paper]
NPD is integer-valued and discontinuous in `(φ,a)` (`type1-closures…:91`); the continuous heat-kernel
proxy "caps at 1.5 instead of converging to integer NPD=2" (`:110`) — the *first* record of an NPD ceiling
that turned out to be an artifact. `deep-npd-theorem-closure.md` then CLOSED the deep-NPD gap: **NPD ≥ 2
on 6/7 topologies, NPD = 3 on 2D grids**; root cause of the prior "always stuck at 1" was a
100×-too-small Euler-Maruyama noise bug, not a substrate limit (`:22-35,100,122-124`). Key finding:
**transient NPD_rec dominates over persistent NPD_spec** — deep NPD comes from EXPLORE-phase multi-cluster
states, coupling-divergence ratios stayed near 1.0 (`:116-120`).

### 3.3 2026-02-22 — the τ_PLM=0.7 suppression (exp134) and canon-correct emergence (exp135) [MEASURED]
- **exp134** (`exp134-thinking-lattice.md:85`, 2026-02-22): "**NPD stuck at 1**: No hierarchical PLM
  structure in any condition. Either `tau_PLM=0.7` is too high, or 30 words / 20 epochs isn't enough."
  Proposed fix (`:124`): test `τ_PLM` 0.3, 0.5. **This is the direct empirical antecedent of the LT-03
  decalibration** — the stale 0.7 cone was too tight and suppressed NPD; 0.30320246 (72° cone) is exactly
  the relief.
- **exp135** (`exp135-canon-grounded-coherence.md`, 2026-02-22): with canon-correct computation,
  **NPD=2 emerges** when hierarchical structure forms (`:74`); THINKING reaches NPD=2 earlier (cycle 1)
  than SILENT (cycle 3) — "thinking dynamics facilitate hierarchical structure" (`:78,109`); ρ rises to
  ~1.6 via the `(1+β·NPD)` factor at NPD=2 (`:103,143`).

### 3.4 2026-04 (apr26-28) — basin-trapping, the Kramers framing, Mechanisms S1/S2 [MEASURED]
The **apr26 discovery**: NPD plateaus are **basin-trapping** events — "**NPD=3 visited 3× and reverted
within 5K each time**" (`fields.rs:968-969`, verbatim). Framed via **Kramers**: escape time `~ exp(ΔE/T)`;
if noise `T` is too low relative to basin depth, the system is stuck (`fields.rs:970-972`). Two canonical
runtime interventions were built (both **default-OFF**, `apr45+`):
- **Mechanism S1 — NPD-tier preservation gate** (`fields.rs:925-963`, `parallel.rs:1034-1041`): rejects a
  Hebbian spawn batch iff it would drop cluster count below tolerance — prevents tiers from being torn
  down.
- **Mechanism S2 — Kramers escape pulses on NPD stagnation** (`fields.rs:966-1010`, `parallel.rs:1043-1058`):
  when cluster-count range over a rolling window ≤ `drop_tolerance` AND cooldown elapsed, fire transient
  turbulence — multiply ω by `1 + amplitude·𝒩(0,1)` for `duration` steps. Multiplicative-gaussian (not
  additive) so the L0 semantic drive direction is preserved while frequencies are shaken (`fields.rs:980-982`).
Also apr48+: the **`NPD_spec` EMA + `spectral_entropy` EMA** telemetry and the `npd_spec_achieved_max`
ratchet with a capital penalty when current NPD drops below the achieved max (`parallel.rs:860-904`) —
"reconsolidation ratchets it back, preventing NPD_spec from [collapsing]" (`:841`).

**What sustains depth (synthesis):** `K_intra/K_inter` divergence (consolidation), community structure
`R_crit < 1` (SBM-like, `parallel.rs:787,1155-1161`), sparse spatial topology (low `λ₁/d_max`), EXPLORE
noise to nucleate vortex pairs (`LM-31…:132`, "EXPLORE needed to nucleate vortex pairs and grow NPD
hierarchy"), and the S1 gate. **What collapses it:** insufficient noise (Kramers-trapped), dense/expander
connectivity, too-tight τ_PLM, reconsolidation reversal without the S1/S2 gates, and too-short
`T_consolidate` (the LT-03 retrodiction: "the T=600 run is precisely the one that hit the NPD=1 ceiling",
`LT03_DECALIBRATION_2026-06-24.md:86`).

### 3.5 2026-04-17..25 — head-PLM anatomy, NPD_rec vs NPD_spec in the transformer [MEASURED]
On a real 26B transformer (v12 arc): HC(G)=3 (three levels of hierarchical capacity available), but
**NPD_spec=0** (no persistent spectral tier separation yet) with transient `NPD_rec` during recovery
(`head-plm-anatomy-validated.md:67-71`; `plm_analysis.py` computes NPD_spec + NPD_rec via Ng-Jordan-Weiss
clustering, `v12-gemma4-it-beyond-baseline.md:126`). The signature `NPD_rec=1, NPD_spec=0` reproduced but
did NOT heal in one regression — diagnosis: the structure-formation mechanism still worked; "the gradient
direction stopped being productive. Different problem" (`2026-04-25-session-signoff.md:45`).

### 3.6 2026-05-04 — the NPD~5 clamp exposed as a measurement artifact [MEASURED — the substrate-arc scar]
On apr81-v2 (AutoMathText, n=417 active, step 499999): `K_intra/K_inter` ratios 7-15× (well above
`R_crit≈2.5`), spectral tier boundaries 9-10 at `J_k>1.5`, and **`effective_rank = exp(spectral_entropy)
= 182.62`** — "the substrate has ~183 distinguishable mode scales" (`LIVING_MIND_V2.md:1567-1574`). Yet
runtime telemetry showed "NPD ema = 5.0 sustained" — hitting the **`.min(5)` clamp** (`LIVING_MIND_V2.md:1576-1589`,
the smoking gun). The reframe: "**NPD~5 was a measurement artifact**"; the uncapped `effective_rank` path
exists but is default-OFF, "so CLR-ascent rewards depth up to 5 and ignores additional structure"
(`:1595-1598`). The reframed bottleneck was declared *downstream* of substrate richness (projector
`hidden_d=32` bottleneck; capital trained against the capped metric; drive mode-coverage; K-patch closure —
`LIVING_MIND_V2.md:1606-1634`). **This is the scar the task flags: NPD~5 was a hardcoded clamp, not a
substrate ceiling.**

### 3.7 2026-06-20 — learned-K sustains criticality (the depth-relevant control result) [MEASURED]
A degree- and weight-preserving shuffle of a trained checkpoint's K-field collapses the CRITICAL fraction
**from 59% to ~23% across three seeds** — "learned K-placement is load-bearing for criticality"
(`living_mind_paper/02_substrate_physics.md:66-68`, MEASURED). Criticality is a property *of the learned
coupling geometry*, not of the running activity — the same coupling geometry whose eigengaps are NPD_spec.
**Implication for NPD:** the depth hierarchy is carried by the learned K, and criticality is
running-sustained on that structure — so depth and criticality are two reads of the same learned
coupling manifold.

### 3.8 2026-06-24 — the LT-03 decalibration of τ_PLM [PROVEN-kernel identification]
`τ_PLM = 0.3` → DEFINED as `R₀(K_BKT) = 0.30320246` (`LT03_DECALIBRATION_2026-06-24.md:13-37`). Honest
framing: a *definitional grounding* ("free input eliminated by identification with a kernel-certified
constant at zero empirical cost"), NOT an empirical derivation — "no experiment currently distinguishes
0.300 from 0.3032" (`:31-33`). Engine fix `spectral.rs` TAU_PLM 0.3→0.30320246, commit 1b46c82b
(`STATE.md:29`). **But the numpy default in `canon_metrics.py` was never changed** (§1.2) — the source
remains 0.7; only overriding call-sites carry the correct value.

### 3.9 2026-07-05 — the winding readout smoke: F4_wind read passively, at chance [MEASURED — feeds §4.2]
The winding-readout design's pre-freeze smoke measured F4 (per-plaquette winding + toroidal holonomy) as a
readout feature on a flat critical torus: **routing accuracy F4_wind = 0.167 = chance** (`WINDING_READOUT_DESIGN_2026-07-05.md:410-411`,
chance=0.125). Winding features carried no routing signal — **because no vortices were present to read on a
flat substrate** (the smoke uses fixed coupling, homogeneous torus). The imprint machinery EXISTS
(`l1_direct_check.py:201 imprint_vortex_pair` writes a v/av pair, net winding 0; `edge_memory_v2.py:80-82,220-221`
injects equilibrium vortices) but winding was only ever READ passively, **never WRITTEN as a routing key**
(§4.2).

---

## 4. THE TWO NEW HYPOTHESES — stated precisely (for D / N2)

**Framing (2026-07-07 reframe):** every routing verdict to date ran on FLAT substrates (NPD≈1-2). The
routing success threshold is `DPRIME_MIN = 1.0` (`DG_KEY_ENCODER_PREREG_2026-07-06.md:165`;
`L0_KEYED_ROUTER_PREREG_2026-07-07.md:241`) — and the observed `d′≈1.0` IS the statement "**one
distinguishable mode-class**." A deep-NPD substrate has a TREE of distinguishable basins = a native
hierarchical ADDRESS SPACE. This turns depth from a capital-cosmetic into the candidate missing mechanism
for BOTH the routing gap (pattern separation without an encoder) and the memory horizon.

### 4.1 H-MEM — depth multiplies memory (per-tier timescale hierarchy) [HYPOTHESIS]

**Statement:** each nested tier k contributes its own relaxation timescale `T_k`, and a deep-NPD substrate
carries a *superposition of power-law memory bands*, one per tier, so total memory capacity /horizon grows
with NPD rather than being a single critical band.

**Why it is plausible (the in-tree hooks):**
- T-MEM certified **power-law (divergent-horizon) memory at the QLRO critical edge on FLAT lattices**
  (`TMEM_CAPACITY_2026-07-05.md:7-8,157-166`; `EDGE_MEMORY_V2_VERDICT_2026-07-05.md` CONFIRMED). The
  physical bridge: "a critical medium has excitations at all timescales… scale-free relaxation spectrum"
  (`TMEM_CAPACITY_2026-07-05.md:165`).
- The NPD basin physics *already* provides a **per-tier timescale ladder**: `T_0 ~ 1/K_intra` (fast intra),
  `T_1 ~ 1/K_inter` (slow inter), adiabatically separated (`deep-npd-theorem-closure.md:46-49`, Lemma 3.2);
  Lemma 3.4 says noise projects onto the slow inter-cluster modes (`:56-59`). Deeper NPD = more separated
  timescales = a longer/broader relaxation spectrum.
- Kramers: deeper basins have longer escape times `exp(ΔH/D)` (`deep-npd-theorem-closure.md:51-54`) — a
  literal per-tier horizon.

**The precise open question (connect to T-MEM):** does each tier contribute its OWN power-law band (so the
autocorrelation kernel `C(t)` is a *sum* of tier bands with tier-specific exponents/cutoffs), and does
total capacity therefore rise with NPD? T-MEM's current result is a *single* critical band on a flat
lattice; whether depth STACKS bands is untested. **Falsifier design (feeds N2/D):** on a nested-NPD
substrate, fit `C(t)` — H-MEM predicts multiple power-law regimes (one per tier timescale) and a memory
horizon that grows with measured NPD; the flat-substrate null predicts a single band independent of NPD.

### 4.2 H-ROUTE — depth = address space (pattern separation from structure) [HYPOTHESIS]

**Statement:** `d′` should RISE with NPD. A flat substrate has `d′≈1.0` = one distinguishable mode-class;
a deep-NPD substrate has a tree of distinguishable basins = a native hierarchical address space, providing
**pattern separation (the missing dentate-gyrus function) from STRUCTURE, not from a learned encoder.**

**Why it is plausible (the in-tree hooks):**
- Every routing FAIL ran on flat substrates; the routing rigs threshold at `d′ > 1.0` and observe it near
  the floor (`DG_KEY_ENCODER_PREREG_2026-07-06.md:164-165`; `SETTLE_TIMECOURSE_KEY_PREREG_2026-07-06.md:161`;
  `L0_KEYED_ROUTER_PREREG_2026-07-07.md:240-241`). `d′≈1` literally = one mode-class = NPD≈1.
- The tier tree is a discrete label hierarchy: `NPD_spec≥2` means the K-graph carries ≥2 separable
  basin classes (`npd.rs:6-7`); recursively, an address is a path down the tier tree. This is address
  space arising from the coupling geometry — no DG-encoder required.

**THE WINDING SUB-HYPOTHESIS (the sharpest, topologically-protected form):** the five routing FAILs all
reduce to "the coupling smoothly erases a CONTINUOUS address" — a continuous key is homotopically trivial
and the smooth coupling flow can relax it away. An **integer winding number** is a homotopy class the
coupling CANNOT smoothly erase (core-tearing required) — a **topologically protected address**. The
imprint machinery EXISTS (`l1_direct_check.py:201`, `edge_memory_v2.py:80-82,220-221`) but winding was
only ever READ passively and, on flat substrates, read at chance (`F4_wind=0.167`, §3.9) because no
vortices were present. **Winding has NEVER been WRITTEN as a key.** H-ROUTE-winding: writing a vortex
charge as the address (nucleated by EXPLORE noise, `LM-31…:132`) yields a discrete, coupling-stable,
separable key — `d′` should jump because the classes are integer-labeled and protected. NPD connects here
because vortex nucleation is *how new tiers form* (EXPLORE nucleates vortex pairs → new spectral gap →
NPD+1), so winding-keying and depth-building are the same operation.

**Falsifier design (feeds N2/D):** sweep NPD (via topology `λ₁/d_max` or K-consolidation depth) and measure
`d′` on the routing task; H-ROUTE predicts monotone `d′↑` with NPD, crossing `DPRIME_MIN=1.0` at NPD≥2.
The winding arm: write a vortex-charge key vs a continuous phase key on the SAME substrate; H-ROUTE-winding
predicts the winding key survives the coupling settle (stable `d′`) where the continuous key decays.

---

## 5. WHAT FORMALIZATION NEEDS (feeds N2) + OPEN QUESTIONS RANKED

### 5.1 What N2 can build on (the machinery already certified) [PROVEN-kernel]
- The K-weighted Laplacian is shared across `npd.rs` (NPD_spec, effective_rank) and
  `GroundedLaplacian.lean` (the certified PD Hessian). NPD_spec eigengaps are the tier structure of the
  SAME operator whose PD-ness is proven (`GroundedLaplacian.lean:401,408`). N2 should EXTEND this node,
  not duplicate it.
- `R₀(K_BKT)=0.30320246` is kernel-certified (`Bessel.lean`, `R0Interval.lean`; `spectral.rs:38`) — the
  τ_PLM/τ* threshold is a solved import.
- `Capital.lean` already isolates exactly what is unproven: the composite-ρ spectral pieces
  (`Capital.lean:16-19`) — the `(1+β·NPD)` factor is the named frontier node.

### 5.2 What N2 must decide/formalize (ranked by leverage)
1. **[HIGHEST] A single canonical NPD definition, or a proven equivalence between NPD_spec and
   NPD_canon/NPD_rec** in the cemented limit. Right now three instruments share a name and disagree
   (§1.6). N2 should formalize `HC(G)` (the graph-theoretic ceiling, `deep-npd-theorem-closure.md:63`) as
   the definitional anchor and prove `NPD_spec ≤ HC(G)` and `NPD_spec → NPD_rec` (cemented limit). Retire
   or bound the `.min(5)` clamp (§1.5) — formalize NPD on `effective_rank`, which is uncapped and
   threshold-free.
2. **[HIGH] Derive or explicitly postulate the capital depth reward.** Either derive why NPD enters ρ
   (and the functional form) from the per-tier-timescale / basin physics (§2.1, §4.1), or demote
   `(1+β·NPD)` to a stated modeling postulate with `β_npd` named as free (§2.3). This is the honest
   resolution of "capital rewards depth" — it is currently a docstring with an unpinned 0.1.
3. **[HIGH] Formalize the per-tier timescale ladder (H-MEM substrate).** The Lemma 3.2/3.4 timescale
   separation (`deep-npd-theorem-closure.md:46-59`) is paper-level; lifting it to kernel gives H-MEM its
   spine — a theorem that NPD tiers ⇒ separated relaxation bands in `C(t)`.
4. **[MEDIUM] Formalize winding as a coupling-invariant (H-ROUTE-winding).** The homotopy-class /
   core-tearing argument (§4.2) is the topologically-protected-address claim; a Lean statement that an
   integer winding is invariant under smooth coherent-weight coupling flow (no vortex crossing) would
   ground the winding-key design.

### 5.3 OPEN QUESTIONS, ranked
1. **Does depth multiply memory?** (H-MEM) — does `C(t)` gain a power-law band per tier; does horizon grow
   with NPD? Untested; T-MEM is flat-lattice only (§4.1). **OPEN.**
2. **Does `d′` rise with NPD?** (H-ROUTE) — is depth the native address space that closes the routing gap
   without an encoder? All routing ran flat; untested. **OPEN.**
3. **Does a WRITTEN winding key beat a continuous key?** (H-ROUTE-winding) — winding read passively at
   chance; never written. **OPEN, and the sharpest single experiment.**
4. **Should capital's depth reward be `effective_rank`, not clamped NPD_spec?** The default trains against
   a metric capped at 5 while the substrate carries ~183 modes (§3.6). Switching could reshape what CLR
   carves — untested over a long cold-start (`LIVING_MIND_V2.md:1615-1620`). **OPEN.**
5. **Is `β_npd = 0.1` (and linearity) right?** No derivation, no sensitivity sweep on the depth-reward
   form. **OPEN.**
6. **Do the S1/S2 substrate-lock mechanisms actually deepen sustained NPD?** Built apr45+, default-OFF,
   never run as the canonical baseline (§3.4). **OPEN.**

---

## Appendix — instrument file:line index (verify before citing)
| object | file:line |
|---|---|
| `NPD_spec` (`measure_npd_spec_v3`) | `lattice_engine/src/npd.rs:221-245` |
| the `.min(5)` clamp (current) | `lattice_engine/src/npd.rs:244` |
| `npd.rs:166` (now = Jacobi return, NOT the clamp) | `lattice_engine/src/npd.rs:166` |
| `spectral_entropy` / `effective_rank` | `lattice_engine/src/npd.rs:186-201, 209-211` |
| `build_k_laplacian` | `lattice_engine/src/npd.rs:21-38` |
| `NPD_canon` (`compute_NPD_canon`) | `coherence_lattice/metrics/canon_metrics.py:291-457` |
| stale `τ_PLM=0.7` default | `coherence_lattice/metrics/canon_metrics.py:293, 546` |
| `ρ` (`compute_rho`, `1+β·NPD`, `β=0.1`) | `coherence_lattice/metrics/canon_metrics.py:464-483` |
| `NPD_rec` (phase histogram) | `lattice_engine/portal/backend/anatomy.py:111-200, 973-977` |
| `capital_with_npd` / `npd_spec_ema` / `spectral_entropy_ema` switch | `lattice_engine/src/parallel.rs:860-904` |
| Mechanism S1 (NPD-tier preservation) | `lattice_engine/src/fields.rs:925-963`; `parallel.rs:1034-1041` |
| Mechanism S2 (Kramers escape, apr26 basin-trapping) | `lattice_engine/src/fields.rs:966-1010`; `parallel.rs:1043-1058` |
| `Capital.lean` (product structure only; ρ docstring) | `foundation/Foundation/Rung0_Substrate/Capital.lean:16-19, 36` |
| grounded-Laplacian PD / Fiedler | `foundation/Foundation/Rung0_Substrate/GroundedLaplacian.lean:401, 408`; `lattice_engine/src/spectral.rs:16-18,47` |
| `τ* = R₀(K_BKT) = 0.30320246` | `lattice_engine/src/spectral.rs:38`; `LT03_DECALIBRATION_2026-06-24.md:13` |
| freeze-gate catch of un-pinned τ_PLM | `foundation/docs/Z4_FREEZE_GATE_REVIEW_2026-07-05.md:24-31` |
| HC(G) capacity + deep-NPD experiment | `journal/theory/2026-02-10-deep-npd-theorem-closure.md:63-66, 100-120` |
| NPD~5 clamp = artifact; effective_rank=182.6 | `lattice_engine/docs/LIVING_MIND_V2.md:1558-1620` |
| learned-K criticality (shuffle 59%→23%) | `foundation/docs/living_mind_paper/02_substrate_physics.md:66-68` |
| winding imprint (v/av pair) | `foundation/experiments/ep_kuramoto/l1_direct_check.py:201` |
| F4_wind read passively at chance | `foundation/docs/WINDING_READOUT_DESIGN_2026-07-05.md:410-411` |
| routing `DPRIME_MIN=1.0` | `foundation/docs/DG_KEY_ENCODER_PREREG_2026-07-06.md:165` |
