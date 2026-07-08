# THE DEEP-SUBSTRATE TEST — does NESTED DEPTH (NPD) extend MEMORY and open the ROUTING ADDRESS-SPACE? — FROZEN PRE-REGISTRATION (2026-07-07)

**STATUS: DESIGN + FROZEN PRE-REGISTRATION (no lake, no Lean node touched; python scoping only — the
verdict rig is a FOLLOW-ON build, gated on orchestrator commit).** This freezes — BEFORE any verdict
run — the substrate ladder, the NPD instrument calibration, the fairness guards, the two verbatim
pipelines, the anti-smuggling contract, and the both-way tokens/margins for both hypotheses. Nothing
here is a verdict. The build note (§9) says exactly what the rig must contain; the rig, when built, is
GATED: it will refuse `--run` until THIS file is git-committed clean (house idiom
`prereg_committed()`, copied from `edge_memory_v2.py:1093` / `attractor_2pi.py`).

**Tiers (never rounded up; a NULL is a result; a rhyme is not a theorem):** **KERNEL** (Lean node,
blessed-three axiom basis, no sorry) · **PROVEN-PAPER** · **DERIVED** (composed from labelled inputs) ·
**STANDARD-lit** (textbook / web-verified) · **IMPORTED** · **EMPIRICAL** (a measured in-tree number) ·
**DESIGN-CHOICE** (a frozen rig parameter) · **HYPOTHESIS / FRONTIER** (open) · **SPECULATIVE-GROUNDED**
(a pre-run expectation reasoned from in-tree facts, explicitly NOT asserted — the verdict decides).

**Both-way falsifiers are frozen (§6) BEFORE any run. This document may be appended-to below the freeze
line but never edited above it.**

---

## §0 THE THESIS, AND WHY THIS IS A NEW KIND OF SUBSTRATE TEST

Michael's central claim (2026-07-07): *"the depth and richness of the substrate is critical, even for
memory."* This prereg makes that claim empirical on the frozen certified vehicles.

**NPD (Nested PLM Depth)** [DEFINITION, in-tree] = the count of nested spectral tiers carried by the
coupling structure — how many levels of clusters-within-clusters the K-field holds.
`lattice_engine/src/npd.rs:1-16` (docstring): *"NPD = number of significant gaps in the K-Laplacian
eigenspectrum + 1. Each gap corresponds to a tier separation in the multi-cluster hierarchy. NPD = 1
means flat (single cluster); NPD ≥ 2 means K-cemented hierarchical structure."* The canonical
coarse-graining definition (Def 1.7) lives at `coherence_lattice/metrics/canon_metrics.py:279-407`
(`compute_NPD_canon`), `NPD = max{k : M_k ≥ 2 ∧ PAS^(k) ≥ τ_PAS}` (canon_metrics.py:304).

**Every verdict to date ran on FLAT substrates (NPD ≈ 1–2).** Both the memory certifications and the
routing FAILs used the flat critical torus. Two open questions follow, one per functional axis:

- **THE MEMORY CONNECTION.** `EDGE_MEMORY_V2` CONFIRMED *certified scale-free (power-law) memory in a
  marginal window* on the FLAT XY torus (`EDGE_MEMORY_V2_VERDICT_2026-07-05.md` Column A: β ∈
  {1.12, 1.30, 1.60} POWER-MARGINAL 3/3 seeds). Whether **DEPTH multiplies memory** — per-tier
  timescale bands, deeper basins → longer horizons — is OPEN. [HYPOTHESIS]

- **THE ROUTING CONNECTION (new reframe, 2026-07-07).** Every routing verdict ran flat, and the flash
  fingerprint reported `d′ ≈ 1.0`. `d′ ≈ 1.0` **is** the statement "one distinguishable mode-class."
  A deep-NPD substrate would carry a TREE of distinguishable basins = a native hierarchical ADDRESS
  SPACE = **pattern separation** (the missing dentate-gyrus function; `FLASH_ROUTING_PREREG_2026-07-06.md`
  §0-1) arising from STRUCTURE, not from an encoder. Whether the flash pipeline's separation `d′` and
  routing accuracy RISE with NPD is OPEN. [HYPOTHESIS]

**Why this is not a re-run of the five routing FAILs.** The five FAILs (content-route, RESONANCE, GAUGE,
FLASH-fp on flat, and the winding read; `FLASH_ROUTING_PREREG_2026-07-06.md` §0) each asked a FLAT
medium to carry an address the coupling then scrambled. This asks a **prior structural question**: does
adding NESTED DEPTH to the substrate — at the SAME operating point, everything else matched — change what
memory and routing the substrate can support AT ALL? The address here is not injected into the dynamics;
it is BUILT INTO the quenched coupling as a tree of basins, and the pipelines READ what the structure
already affords.

**This tests ONE of two separable questions.** *Does depth HELP?* (this prereg) is distinct from *can
depth be GROWN?* (a different, harder question). Deep NPD is a KNOWN HAZARD to sustain: the substrate-arc
history records basin-trapping — NPD = 3 visited and reverted within ~5K steps under the engine's grow
dynamics (Kramers-escape framing), and the scar that `.min(5)` clamps NPD in the instrument itself
(`npd.rs:244`, `((n_significant + 1) as u32).min(5)` — see §2). To isolate *does depth help* from *can
depth be grown*, **all arms use QUENCHED, IMPRINTED hierarchical K — the depth is stamped in and held
fixed, never grown.** A NULL here (depth doesn't help even when handed for free) and a NULL on growth are
two different findings; this rig can only speak to the first, and says so.

---

## §1 THE TWO SHARP QUESTIONS (design the rig around THESE)

> **(H-MEM) MEMORY vs DEPTH.** At the matched critical operating point, as NPD climbs a ladder, does the
> memory horizon τ_e and the power-law band structure CHANGE? Specifically: does **each nested tier add
> its own timescale band** (a spectrum of τ's), and does the horizon **EXTEND with depth** or merely
> **FRAGMENT** into shorter tier-local memories at fixed total?

> **(H-ROUTE) ADDRESS-SPACE vs DEPTH.** At the same matched point, does the flash pipeline's pattern-
> separation `d′` (= inter-key sep S / intra-key noise Nz; `flash_routing.py:324,362`) and routing
> accuracy RISE with NPD? I.e. does **pattern separation emerge from structure** — different keys landing
> in different basins of the tree — with NO encoder added?

**Both questions read the SAME ladder of substrates.** Only NPD varies across arms (§4). H-MEM runs the
`EDGE_MEMORY_V2` observables verbatim; H-ROUTE runs the `flash_routing` pipeline verbatim,
capacity-compliant. The winding key (§8) is a flagged FRONTIER, NOT scored this pass.

---

## §2 THE NPD INSTRUMENT — DECALIBRATED, AND ITS TWO KNOWN SCARS

The realized NPD of every arm must be MEASURED, not assumed, with a **decalibrated** instrument. Two
in-tree facts are load-bearing and both are cited so no stale dial rides the verdict:

**(1) The stale-τ catch (freeze-gate, cite it).** `compute_NPD_canon` ships a numpy default
`τ_PLM = 0.7` (`canon_metrics.py:293`, and again at `:546`). The Z4 freeze-gate review CAUGHT this as a
stale, load-bearing, unfrozen dial: *"the cert currently runs `canon_metrics.compute_NPD_canon` at its
stale numpy default τ = 0.7 (canon_metrics.py:293; not overridden) — neither old-canon 0.3 nor the
decalibrated τ* = R₀(K_BKT) = 0.30320246 (LT-03; engine commit 1b46c82b). Pin it."*
(`Z4_FREEZE_GATE_REVIEW_2026-07-05.md:25-30`). **FROZEN for this rig [DESIGN-CHOICE, load-bearing]: every
NPD reading passes `tau_PLM = 0.30320246` EXPLICITLY** (= R₀(K_BKT) canon, `spectral.rs:38`), overriding
the shipped 0.7. `τ_PAS = 0.5`, `τ = 0.1` frozen at their canon defaults (`canon_metrics.py:293`). The
verdict must NOT rely on the numpy default. **Verify at run start:** assert the passed `tau_PLM ==
0.30320246` (machine-equal), and FAIL LOUDLY if the default path is hit.

**(2) The `.min(5)` clamp scar.** The spectral instrument `measure_npd_spec_v3` clamps its output:
`((n_significant + 1) as u32).min(5)` (`npd.rs:244` — note: the task brief cited this scar as
"npd.rs:166"; the live clamp is at `:244` in the current tree; cited honestly). Our ladder tops out at
NPD_target = 3 (§3), comfortably below the clamp, so the clamp does NOT bite this design — but the rig
must ASSERT `realized_NPD < 5` on every arm, so that any silent saturation against the clamp surfaces as
a rig failure rather than a spurious flat reading. As a clamp-independent cross-check the rig ALSO logs
the threshold-free **spectral entropy** `H = −Σ pᵢ ln pᵢ` of the K-Laplacian spectrum (`npd.rs:19-40`
docstring: it *"responds smoothly … the ENTIRE harmonic decomposition counts,"* unlike the gap-threshold
`measure_npd_spec_v3` which *"can silently drop tiers that are structurally present but don't satisfy the
gap heuristic"*). H is a monotone corroborator of the imprinted depth; it is NOT a token.

**NPD is descriptive here, not formal.** NPD enters the capital density only as a DOCSTRING term:
`ρ = N_active·K̄·B_fb·(1 + β·NPD)` (`compute_rho`, `canon_metrics.py:465-483`, `beta_npd = 0.1`; and the
`Capital.lean:17` docstring `ρ = N_active·K̄·B_fb·(1+β·NPD)`). **There is NO kernel theorem for the NPD
term** — it is un-formalized (no blessed-three node). This rig therefore treats NPD as a MEASURED
substrate covariate, and any capital claim is EMPIRICAL/DESIGN-CHOICE, never KERNEL. [Honest gap.]

---

## §3 THE SUBSTRATE LADDER — QUENCHED HIERARCHICAL K AT A FIXED OPERATING POINT

Three arms, one operating point, NPD the ONLY structural variable. All are L² sites on the periodic torus
(the `edge_memory_v2` / `flash_routing` vehicle), D = 1, coupling budget matched (§4).

| Arm | structure | NPD_target | how the depth is stamped |
|---|---|---|---|
| **A0 — FLAT** | uniform critical torus (the incumbent vehicle) | **1** | homogeneous K = β on every bond (the `edge_memory_v2.py` / `flash_routing.py` default substrate) |
| **A1 — 1-LEVEL** | clusters (single stochastic-block partition) | **2** | K-graded: intra-block bonds up, inter-block bonds down, mean-K rescaled to β exactly |
| **A2 — 2-LEVEL** | clusters-of-clusters (nested SBM, the growable-L1 route) | **3** | recursive block partition; a two-tier K contrast (intra-sub > intra-super > inter), mean-K rescaled to β exactly |

- **Structure family [DESIGN-CHOICE].** Hierarchically-modular coupling graphs — nested / degree-corrected
  stochastic-block (the same clusters-of-clusters route the engine's growable L1 uses; cf. the
  SHARED-MANIFOLD reframe). A0 is the flat torus; A1/A2 add 1/2 nested tiers.
- **QUENCHED, IMPRINTED — never grown [DESIGN-CHOICE, load-bearing].** The hierarchy is stamped into K at
  init and HELD FIXED (no plasticity, no ascent). This is deliberate: it separates *does depth help*
  (this test) from *can depth be grown / sustained against basin-trapping* (out of scope; §0). The
  imprint machinery is in-tree and reused rather than reinvented — `l1_direct_check.py:200` (`def
  imprint_vortex_pair`) is the precedent for stamping a fixed harmonic profile into θ; the K-graded
  block construction is the `Z4_UNIFORM_K_PREREG` graded-arm machinery (`σ_K/K̄` contrast knob,
  `Z4_UNIFORM_K_PREREG_2026-07-07.md:119`) generalized to a nested partition.
- **Depth realized, not assumed.** Each arm's realized NPD is measured with the §2 decalibrated
  instrument and must equal its target (±0; A1 → 2, A2 → 3) on ≥2/3 seeds, else the arm is FLAGGED
  DEPTH-NOT-REALIZED and its rows are censored (the imprint failed — a rig failure, not a physics
  result).
- **Depth is the ONLY thing that climbs.** Degree, mean-K, operating point are matched across ALL three
  arms (§4). A2 is A1 with one more nesting level and nothing else moved.

---

## §4 FAIRNESS GUARDS — ONLY NPD VARIES (discipline ported from Z4_UNIFORM_K)

The fairness discipline is taken VERBATIM in spirit from `Z4_UNIFORM_K_PREREG_2026-07-07.md` §3 (the
"graded control is the ONLY variable" contract, `:331-335`). Every guard is asserted in code at run
start.

- **G-DEG — DEGREE matched (structural identity) [DESIGN-CHOICE].** All three arms share the SAME node
  set and the SAME per-site degree histogram. On the torus base graph every site has degree 4; the block
  structure re-WEIGHTS existing bonds, it does not rewire. **Verify:** per-site degree histogram identical
  across arms (cf. `Z4_UNIFORM_K_PREREG:161-166`, `{4: L²}` on both arms).
- **G-MEAN — MEAN-K matched EXACTLY [DESIGN-CHOICE, load-bearing].** The block K-contrast is rescaled so
  `mean(K_b) = β` to machine precision on EVERY arm; total coupling budget `Σ_b K_b = 2L²·β` identical.
  **Verify per seed:** `|mean(K_b) − β| < 1e-12` (cf. `Z4_UNIFORM_K_PREREG:169-172`). The named confound —
  "depth shifted the mean coupling off-criticality" — is impossible by construction.
- **G-OP — OPERATING-POINT matched (the deciding guard) [DESIGN-CHOICE, load-bearing].** Match by the
  physically-meaningful measure: **matched order parameter r (matched distance-into-phase)**, not merely
  matched β. Both hypotheses read at the matched-r critical cell. If block disorder shifts the effective
  transition, each arm is swept and compared at its matched-r cell with the FROZEN interpolation rule of
  `Z4_UNIFORM_K_PREREG:186-198`. **Guard:** if `max|Δr| > 0.05` at fixed β, the fixed-β reading is FLAGGED
  CONFOUNDED and the matched-r alignment is MANDATORY. A per-arm `r_c`-shift estimate corroborates
  (`|Δβ_c| ≤ 0.10` ⇒ matched-β ≈ matched-r).
- **G-CRIT — CRITICALITY matched.** Report r AND τ_e (H-MEM) / the fraction-critical proxy per arm so the
  comparison is at matched criticality, not just matched β — the same r/τ_e fairness the
  `Z4_UNIFORM_K` design uses. (Learned-K is known load-bearing for criticality on the growable substrate:
  a degree-and-weight-preserving K-shuffle drops CRITICAL 59% → ~23%,
  `LIVING_MIND_ARCHITECTURE_2026-07-06.md:3003-3009` — which is exactly why the imprint here is
  STRUCTURED, not shuffled; the arms are matched to each OTHER, not to a shuffle null.)
- **G-SEED.** Fresh seeds {101, 102, 103}, 2/3-seed majority for every token (fresh-runs discipline; no
  reuse of prior frozen data into rows).

**The one-variable claim:** with G-DEG (structural), G-MEAN (machine-exact), G-OP (matched-r) and G-CRIT
held, the ONLY thing that changes A0 → A1 → A2 is nested depth. Any Δ in the tokens is attributable to
NPD.

---

## §5 THE TWO PIPELINES — VERBATIM, PER HYPOTHESIS

### 5.1 H-MEM — the EDGE_MEMORY_V2 vehicle, run per arm

Reuse `edge_memory_v2.py` observables ARM-AGNOSTICALLY (the `Z4_UNIFORM_K` pattern: swap the substrate,
keep the instrument). Frozen observables:

- **A(t)** = the stored `e^{iθ}` autocorrelation over `N_CORR_SITES = 256` tracked sites
  (`edge_memory_v2.py:76`); **τ_e** = memory horizon; the **POWER / EXPONENTIAL / STRETCHED** shape token
  from the bidirectionally-calibrated estimator (G2 battery, `EDGE_MEMORY_V2_PREREG_2026-07-05.md:17-28`).
- **Equilibration hardening reused verbatim:** annealed coupling-ramp init + β-dependent burn
  (`edge_memory_v2.py:79-85`); the QLRO equilibrium is reached by INJECTION not slow annihilation
  (`:81-82,:220-221`) — the same discipline that made v1's L=96 flaw disappear. This matters doubly for
  A1/A2: deep basins equilibrate slower, so the burn is scaled per arm by the same
  `BURN_BETA_MULT_CAP` machinery and the equilibration is asserted (drift gate), else the cell is
  censored (under-equilibration masquerading as short memory is the exact v1-helicity trap;
  `EDGE_MEMORY_V2_VERDICT:B`).
- **The depth read:** does the A(t) decay carry ONE band (a single τ_e) or a SPECTRUM of bands (a
  per-tier τ ladder)? Fit for multi-timescale structure (a sum-of-power/exponential decomposition,
  frozen fit rule in §9) and report the band count vs realized NPD.

### 5.2 H-ROUTE — the flash_routing pipeline, VERBATIM, capacity-compliant

Reuse `flash_routing.py` UNCHANGED except the substrate W is the ladder arm. Frozen, verbatim:

- **Primary fingerprint** `FP_PRIMARY = "F3_plm"` (the LM-05 PLM histogram, `flash_routing.py:104-105`),
  `FP_BINS_VERDICT = 64` (LM-05 `CANONICAL_FP_HIST_BINS`, `flash.rs:23`; `flash_routing.py:88`).
- **Pattern separation** `d′ = S/Nz` (inter-key sep / intra-key noise, `flash_routing.py:324,362`),
  precond `DPRIME_MIN = 1.0` (`:117`). Routing accuracy + `frac_margin_pos` per the CA3 completion
  retrieval (`ca3_retrieve`, `:200`).
- **Capacity-compliant [load-bearing].** `L_INT_VERDICT = 15 ⇒ N_INT = 225 ⇒ floor(0.038·225) = 8 ≥ R = 8`
  (`flash_routing.py:77-98,:86`; classical phasor capacity `PHASOR_ALPHA_C = 0.038`,
  `ROUTING_SCOUT_I0SOFTMAX §2.2`). **A depth-null is a SEPARATION null, not a capacity artifact** — the
  capacity curve is MEASURED, not assumed (`flash_routing.py:412`, §3 capacity curve).
- **Anti-triviality guard reused verbatim (§7).** The key is θ-derived ONLY, never the ground-truth ID
  (`flash_routing.py:376`, `anti_triviality_guard`).
- **The depth read:** does `d′` rise monotonically A0 → A1 → A2? Does a query fingerprint retrieve the
  value bound to the MATCHING basin more accurately as the tree deepens? A rising `d′` with NPD is
  pattern separation FROM STRUCTURE.

---

## §6 FROZEN BOTH-WAY TOKENS + MARGINS (committed BEFORE any row)

Scored at the matched-r critical cell (§4 G-OP), 2/3-seed majority, decalibrated NPD verified per arm
(§2). Read A0 (NPD 1) → A1 (NPD 2) → A2 (NPD 3) as a dose-response; report the FULL ladder always, even
when a token fires early.

### H-MEM — memory vs depth (three-way, mutually exclusive)

- **DEPTH-EXTENDS-MEMORY** [token]: `τ_e` INCREASES monotonically with realized NPD AND the POWER shape
  token is preserved (not degraded to EXPONENTIAL), with `τ_e(A2)/τ_e(A0) ≥ 1.5` (≥1.5× horizon
  extension) on ≥2/3 seeds. Sub-token **PER-TIER-BANDS**: the A(t) decomposition shows a band count that
  TRACKS NPD (≥ NPD distinct timescales on A2). ⇒ depth is a memory RESOURCE.
- **DEPTH-NEUTRAL** [token]: `τ_e` flat within ±30% across the ladder AND shape token unchanged
  (`0.7 ≤ τ_e(A2)/τ_e(A0) ≤ 1.5`). ⇒ memory is set by the operating point, not the nesting.
- **DEPTH-FRAGMENTS** [token]: total/longest `τ_e` DROPS (`τ_e(A2)/τ_e(A0) ≤ 0.5`, ≥2× shortening) OR the
  POWER shape degrades to EXPONENTIAL/AMBIGUOUS at matched-r, EVEN IF per-tier local bands appear. ⇒
  depth splits one long memory into several short ones; horizon does not extend.

### H-ROUTE — address-space vs depth (two-way)

- **DEPTH-OPENS-ADDRESSES** [token]: separation `d′` RISES monotonically with realized NPD AND
  `d′(A2) − d′(A0) ≥ 0.5` AND `d′(A2) > DPRIME_MIN = 1.0` (crosses the pattern-sep precond that the FLAT
  arm sat at ≈1.0), AND routing accuracy rises with `frac_margin_pos` clearing at A2. ⇒ a hierarchical
  address space emerges from STRUCTURE; the missing dentate-gyrus separation is a substrate property.
- **DEPTH-IRRELEVANT-TO-ROUTING** [token]: `d′` flat within ±0.3 across the ladder (no monotone rise;
  `d′(A2) − d′(A0) < 0.5`) AND accuracy unchanged. ⇒ separation is NOT a function of nesting depth
  (encoder still required; the flat-substrate `d′≈1.0` ceiling is not a depth artifact).

**A NULL on either axis is a RESULT** and upgrades the corresponding thesis premise ("depth is critical
for memory/routing") to REFUTED-ON-THIS-VEHICLE. Report LOUDLY the dose-response even for nulls.

---

## §7 ANTI-SMUGGLING CONTRACT (per-rig, asserted in code)

1. **Only NPD varies (§4).** Assert G-DEG (identical degree histogram), G-MEAN (`|mean K − β| < 1e-12`),
   G-OP (`max|Δr| ≤ 0.05` or matched-r alignment engaged), per arm, at run start. FAIL the run if any
   guard trips silently.
2. **NPD is MEASURED with the decalibrated instrument (§2).** Assert `tau_PLM == 0.30320246` on every
   NPD call; assert `realized_NPD < 5` (clamp-clear); assert `realized_NPD == target` (±0, ≥2/3 seeds) or
   censor the arm as DEPTH-NOT-REALIZED.
3. **H-ROUTE key is θ-only, never the ID.** Reuse `flash_routing.anti_triviality_guard`
   (`flash_routing.py:376`): the fingerprint pipeline receives only settled θ; intra-key fingerprint
   noise `> 0` (a true-ID key would show zero). Capacity-compliant (`R ≤ floor(0.038·N_INT)`) so a null
   is separation, not capacity.
4. **QUENCHED, not grown.** Assert no plasticity / no K-update during a run — the depth is imprinted and
   frozen (§3). This rig cannot and does not claim anything about grown/sustained depth.
5. **Fresh seeds, no data reuse.** {101,102,103}; prior frozen `edge_memory_v2` / `flash_routing` data is
   NOT read into rows (fresh-runs discipline, G1 pattern from `EDGE_MEMORY_V2_PREREG`).
6. **Equilibration gate (H-MEM).** Deep arms get scaled burn + a drift gate; under-equilibrated cells are
   censored, never scored as short memory (the v1-helicity trap, `EDGE_MEMORY_V2_VERDICT:B`).

---

## §8 THE WINDING CONNECTION — FLAGGED FRONTIER, NOT SCORED THIS PASS

The five routing FAILs converge on one diagnostic: *the coupling smoothly ERASES a CONTINUOUS address*
(the S2 cancellation / medium-scrambles-the-phases thesis, `FLASH_ROUTING_PREREG_2026-07-06.md §0`). An
INTEGER WINDING is different in kind: it is a homotopy class the coupling CANNOT smoothly erase
(core-tearing required) — a **topologically protected address**. The imprint machinery already EXISTS:
`l1_direct_check.py:200` (`imprint_vortex_pair`) stamps a v(+1)/av(−1) harmonic profile (net winding 0,
torus-legal); `edge_memory_v2.py:81-82,:220-221` injects the equilibrium vortex gas. But winding was only
ever READ PASSIVELY — the `F4_wind` fingerprint family (`flash_routing.py:104,:134-135`;
`winding_readout_proto.py:135`) returned `d′ ≈ 0` because **no vortices were present to read**. It was
never WRITTEN as a key.

**This is noted as the natural SEQUEL, NOT scored here.** A deep-NPD substrate whose tiers are keyed by
IMPRINTED WINDING (write the topological charge, then read `F4_wind`) is the test of whether
topologically-protected addresses survive the medium where the five continuous addresses failed. It is
out of scope for this pass (this pass isolates *does nested depth help* with the existing verbatim
readouts); flagged so the frozen design does not silently omit the most promising downstream lever.
[FRONTIER / SPECULATIVE-GROUNDED — the verdict of a FUTURE rig decides.]

---

## §9 THE RIG SPEC (build is a FOLLOW-ON; gated on orchestrator commit)

The verdict rig — `experiments/ep_kuramoto/deep_substrate.py` (proposed) — when built must:

1. **`prereg_committed()` gate** copied from `edge_memory_v2.py:1093` / `attractor_2pi.py`: refuse
   `--run` unless THIS file is committed clean. Smoke (default, numpy-only) proves machinery + guards +
   the fingerprint/decay deliverables ONLY; no token in smoke.
2. **Substrate builder** (§3): flat torus (A0) + K-graded nested-SBM imprinter (A1/A2), reusing the
   `Z4_UNIFORM_K` graded-arm rescaler (mean-K → β exact) generalized to a recursive partition; quenched,
   no plasticity.
3. **NPD instrument** (§2): call `compute_NPD_canon` (or `measure_npd_spec_v3`) with `tau_PLM =
   0.30320246` EXPLICIT; log spectral-entropy H corroborator; assert `realized_NPD` = target and `< 5`.
4. **Fairness asserts** (§4, §7): G-DEG / G-MEAN / G-OP / G-CRIT / G-SEED at run start; matched-r
   alignment with the frozen interpolation rule.
5. **H-MEM leg:** import `edge_memory_v2` observables arm-agnostically; A(t) over 256 sites; annealed +
   β-scaled burn; drift/equilibration gate; the FROZEN multi-timescale decomposition (a sum of
   ≤ 3 power/exp components, AIC-selected, frozen fit rule) → band count vs NPD; τ_e; POWER/EXP shape
   token from the G2-calibrated estimator.
6. **H-ROUTE leg:** import `flash_routing` VERBATIM (F3_plm primary, 64 bins, `L_INT=15`/`N_INT=225`,
   `DPRIME_MIN=1.0`, capacity curve, `anti_triviality_guard`); report `d′`, accuracy, `frac_margin_pos`
   per arm.
7. **Adjudicator:** emit the §6 both-way tokens per hypothesis from the ladder, 2/3-seed majority, at the
   matched-r cell; print the FULL dose-response for every token; write `deep_substrate_results.json`.
8. **Anti-smuggling** (§7) hard-gates the run.

**The orchestrator fires the verdict; the orchestrator re-verifies. No git commits from this agent.**

---

## §10 SCOPE / DISCIPLINE LEDGER

- **No lake, no Lean, no kernel node touched this pass.** The NPD-in-ρ term is DOCSTRING-only
  (`Capital.lean:17`, `canon_metrics.py:465-483`) — un-formalized, NOT a theorem; treated as a measured
  covariate. [Honest gap.]
- **This tests *does depth HELP*, not *can depth be GROWN*.** Quenched imprint, held fixed. Basin-trapping
  (NPD=3 reverted in ~5K grow-steps; Kramers escape) is the reason growth is out of scope, and is exactly
  why the imprint is used. [Honest scope boundary.]
- **Every claim is tiered; nothing rounded up; a NULL is a result on both axes.**
- **Citations verified in-tree at file:line** (npd.rs:1-16/:19-40/:244; canon_metrics.py:279-407/:293/
  :465-483/:546; Z4_FREEZE_GATE_REVIEW_2026-07-05.md:25-30; Z4_UNIFORM_K_PREREG_2026-07-07.md:161-198/
  :331-335; edge_memory_v2.py:76/:79-85/:81-82/:220-221; EDGE_MEMORY_V2_VERDICT_2026-07-05.md Column A;
  flash_routing.py:77-98/:104-105/:117/:134-135/:200/:324/:362/:376/:412; l1_direct_check.py:200;
  winding_readout_proto.py:135; LIVING_MIND_ARCHITECTURE_2026-07-06.md:3003-3009; Capital.lean:17).
- **Correction on record:** the task brief located the `.min(5)` clamp at `npd.rs:166`; the live clamp is
  at `npd.rs:244`. Cited as found, not as briefed (INTEGRITY: verify before attributing).

--- FREEZE LINE (nothing above this line is edited after commit) ---
