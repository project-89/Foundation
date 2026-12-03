# d452 (Stage S11-v3): Round 1 hostile forensic referee report

## Overall verdict: **REJECT** for the integrated four-organ promotion. **2 Blockers / 4 Majors / 5 Minors**

The record holds up. Custody, the 19/19 lock, bit-exact determinism and the exact statistics all reproduced live.

The cures for my d451 findings are real as written:
- variable-length episodes;
- a certified `dt`;
- archive-free comparators in the max-comparator set;
- non-one-hot support;
- a learned base LM;
- an independent oracle;
- closed ground-truth leaks.

Live probing breaks two of the four organ claims:
- **LANGUAGE:** `Full_Integrated_Mind` emits exactly what a register-aware template filler would. The template comparator was hard-wired to register 0.
- **ARCHIVE:** `FoldCoreArchive` is a pass-through. The "necessity" comes from a pre-interference snapshot that the design selects with oracle knowledge.

W24-1 and W24-2 survive, but only with scoping.

| Rung | Reported primary | Strongest fair probe (fresh n=20, post-hoc, diagnostic only) | Outcome |
|---|---:|---|---|
| W24-1 | +0.201 | Best period k ∈ 1..24 chosen per seed for FixedTick; best of 12 τ values per seed for Abelian | Main still ahead (0.932 vs 0.744 / 0.711). **Survives.** The gate itself is just a threshold (M1). |
| W24-2 | +0.552 | Discrete table at π/8 steps (16 angles), oracle operators, same StrictMin | **0.9523 vs 0.9477** (table wins 6, ties 14, loses 0) |
| W24-3 | +0.502 | Plain Day-1 snapshot, no FoldCoreArchive | **J = 0.9451 vs 0.9361** |
| W24-4 | +0.267 | Template filler that is given `ctx_reg`, the same input every arm already receives | **Identical utterances 1280/1280**, so the margin is 0.000 |

## 1. Custody, lock, determinism and stats: all PASS (live)

| Check | Live receipt |
|---|---|
| Commits | `fdd429365` locks 15 files with no fresh outputs. `c0feb29ab` adds only `REPORT.md`, `results_d452.json`, `audit_extract.json` and `py_pyo_parity.json`. |
| `--verify-lock` | `verified: true`, **19/19**, `lock_sha256 337e2eef…7263`, selection sha `82701de9…e0da` verified. |
| Seed 45230 under `-I -B` and `-I -B -O` | Both give `55b6651a…fbae`, equal to the pooled `per_seed` row bit-exactly. |
| Seed 45211 under `-O` with unit checks | `ea7d1ae1…9a21`, bit-exact. |
| Wilcoxon | Brute-force enumeration of all 2^20 sign patterns gives **p = 1.907e-06** for all 8 contrasts, every one 20/0/0. |
| Holm (m=4) | **7.629e-06**, exact match. |
| BH (m=4) | **1.907e-06**, exact match. |
| 4x4 Primary×Secondary Pearson r | Matches REPORT to 4 dp. max \|r\| = **0.5350** (W24_4 × S4). |
| `d452_body.py` AST (my own scan) | 0 asserts, 0 banned names, 0 forbidden imports. All 49 `If`/`IfExp` tests are numeric guards, physics thresholds or DFA logic. None is keyed to an arm or regime. |

## 2. Blockers

### B1. W24-4: Full is a register-aware template filler, and the margin comes from handicapping the comparators

**What is genuinely cured.** Both causality checks now hold on all 20 seeds, not just 45211:
- Replacing `p_base` with N(0, 25) noise collapses Full from 0.8625 to 0.0055 (minimum drop 0.781).
- Removing the DFA drops it to 0.3023 (minimum drop 0.484).
- Minimum PoE support is 3 on every seed.

**What `p_base` actually carries.**
- I replaced the 5,000-sentence corpus LM with a scalar register indicator: logit 0 if the token's register equals `ctx_reg`, otherwise −3, −4.3 or −6.
- That gives **1280/1280 identical utterances** across all 20 seeds, at all three gaps.
- The corpus LM's entire causal role is to pick 1 of 3 register spellings of one grounded content token. The DFA chain applied to the grounding mask is extensionally a fixed slot order.

**Full's output is exactly the template.** Every one of Full's 1280 utterances is the template order with every token in register `ctx_reg`.

**The template comparator was handicapped.**
- `Sense_Plus_Memory_TemplateFiller` is coded as "always register variant 0, ignoring p_base" (`d452_probes.py:1930-1938`, `:2005-2012`).
- Full reads `ctx_reg` at `:1900`.
- Given the same input, the template ties Full exactly. The vsTemplate margin of +0.534 is entirely the handicap.

**SentenceGate is a compute-cap artifact again (as in d451).**

| SG samples | Ext success |
|---|---:|
| 1024 (locked) | 0.509 |
| 2048 | 0.580 |
| 4096 | 0.645 |
| 8192 | 0.755 |
| 16384 | 0.820 |

- At 16384 samples the gap to Full is 0.042, below the gate's 0.14 clause.
- REPORT's "~10,000x samples" (`REPORT.md:83`) is false: a 16x budget closes about 88% of the gap.

**What the primary actually measures.** On 19/20 seeds the binding comparator for the W24-4 primary is `Ablate_EuclideanSense_Only`. The primary is therefore an SPD-sense test, not a language test.

**What survives:**
- SPD sense disambiguation: diagonal whitening with the best shrink chosen per seed still only reaches 0.622.
- Z₂ polarity (blind arm 0.427).
- Live `W_sleep` consumption: the AFW2 swap gives Known 0.000 on 20/20 seeds.
- Leak cures: `r_hat` comes from `q_rel` (`:1868`), the null uses `mem_hit` (`:1908`), and the parser is independent (`:1442-1543`).

### B2. W24-3: FoldCoreArchive is causally inert, and the necessity comes from oracle data selection

**The vault is a pass-through.**
- The Haar rotation is real: ‖Q−I‖ ranges 9.62–9.94.
- But building `W_sleep` from the raw Day-1 means, skipping the vault, changes W by at most 1.3e-15. AB/BC/AC/J are identical (0.9937 / 0.8562 / 0.9583 / 0.9361), and W24-4 downstream is unchanged at 0.8625.
- The in-loop vault (`d452_vault.py:580-649`) is an identity transport.

**A plain copy beats it.** A Day-1 snapshot with no FoldCoreArchive scores **J = 0.9451**, above 0.9361.

**The necessity depends on oracle selection of what to archive.**
- Only Day-1 is folded, before Day-1.5 (`d452_probes.py:1245-1250`).
- Archiving both Day-1 and Day-1.5, with no oracle label saying which is "interference", collapses to **J = 0.476** (AB 0.360, AC 0.354).

**The ground truth is a design choice.**
- Day-1.5 is the newer and more frequent evidence: 12 vs 8 exposures, weight 0.9 vs 0.25 (`:1107-1115`, `:1228-1231`).
- Scored against Day-1.5 as truth, awake gets AB **0.996** and sleep gets **0.002**.

**The archive-free comparators fail because they never get the Day-1 data.**

| Archive-free variant | Best result (best setting per seed) |
|---|---|
| `W + ηW²`, η ∈ [0.01, 16] | AC 0.103 |
| `W + aW² + bW³` | AC 0.142 |
| Backward-recall, wider η | AC 0.090 |
| Online RLS (λ, ff) grid | AB up to 0.985, but BC collapses to 0.12 |

So the clauses `afW2_AC ≤ 0.35`, `afBwd_AC ≤ 0.35` and vsCompMax are guaranteed by the design (the binding comparator is `OnlineRLS` on 20/20 seeds). This is d451 B2 in a new form.

**What survives:** offline sleep replay of a *retained pre-interference snapshot* restores A→B and builds a real A→C bridge inside the same 48×48 W.

## 3. Majors

**M1. W24-1: the resonance gate is a threshold, and an oracle tick schedule drives the rollout.**
- Replacing `ResonantOnsetGate` with a stateless onset detector (`coh > 0.55` and the previous tick not above it) gives **bit-identical accuracy on 20/20 seeds** (0.9321).
- The rollout steps and cost windows come from the oracle `tick_role` (`d452_probes.py:495`, `:525-532`). That contradicts "ZERO oracle boundary flags" (`PROTOCOL.md:8`).
- The cue is the only coherent pair of consecutive ticks in an i.i.d. stream. Even a single-tick D₄-subspace energy separates cue ticks at AUC 0.967.

**M2. W24-2: neither "continuous" nor "StrictMin" is earned at the claimed scale.**
- **Continuity:**
  - A π/8 discrete table with oracle operators is ≥ main on 20/20 seeds.
  - Snapping main's own plan to π/8 costs only 0.005.
  - A learned π/16 table trails main by just 0.033 (main wins 18, ties 1, loses 1).
  - The +0.81 margin over D₄ comes from lattice resolution: π/2 steps against a 0.38 rad arrival tolerance.
- **The comparators:**
  - `SymbolicTable16` uses random Gaussian centroids, despite the comment "exact D_4 orbit prototypes" (`:728-731`).
  - It only ever executes +π/2 (`:906`).
- **StrictMin:**
  - The primary's binding comparator is the NoRelax null on 16/20 seeds.
  - A no-dynamics "reset θ to root m₀" arm beats StrictMin: **0.9953 vs 0.9477** (19 wins, 1 tie, 0 losses).
  - The potential matters only because the harness multiplies the actuation angle by the carrier's phase-lock gain (`:914-918`).
- **Genuine:** the non-Abelian advantage (the Abelian arm with continuous Cartan-torus IK reaches only 0.340), and the RK4 certificate.

**M3. The gates still contain tautologies, so "Zero Algebraic / Constructional Tautologies" (`REPORT.md:100`) is false again (d451 M4 recurs).** Section 5 classifies each clause.

**M4. The secondary family replicates the primaries instead of testing new hypotheses.**
- S1 and S2 use the same arm pair as the primary's binding comparator on 14/20 and 16/20 seeds respectively.
- S3 and S4 reuse the same trained W and world. Only the test noise is redrawn.
- The r < 0.8 rule passes only because test noise dominates the between-seed variance.
- d451 asked for S1 to move to `unit_checks`. That was not done.

## 4. Minors

- **m1.** The p_base and DFA causality checks run on seed 45211 only (`run_d452.py:730`, `d452_probes.py:2241`). They hold on all 20 live; run them on every seed.
- **m2. Byte accounting is decorative and unmatched.**
  - `AwakeEndOfDayOrth` lists arrays it never uses as transient (`:1299`).
  - The sleep arm lists `a_unfolded`/`b_unfolded` twice (`:1283-1284`).
  - `W_day2` has to persist from Day 2 until sleep, yet it is counted as "transient".
  - Persistent memory is 27,648 B for sleep vs 18,432 B for the archive-free arms.
  - The runtime-W parity is true by definition (every arm is a 48×48 float64 matrix).
- **m3. The RK4 bound uses hard-coded eigenvalues** (`d452_body.py:1168`).
  - They are correct: `eigvalsh` gives {2.0, 3.5}, so \|R\| = 0.6704 and dt_max = 0.796.
  - The ±0.55 certificate box is narrower than the operating drift: σ = 0.54, so 31% of coordinates fall outside it.
  - Wider boxes: ±1.0 still gives 500/500; ±1.4 gives 474/500.
- **m4. The "pure_physics_ast_clean_all_executed_files" label overstates.**
  - Outside the body, it bans only imports and graph identifiers.
  - `d452_probes.py` has 8 `argmax` calls, and `d452_vault.py` has 35 `linalg` uses (`qr`/`svd`/`eigh`/`det`), which sit on the main W24-3 path.
  - The body also contains a `best_sc` argmax-by-loop (`:341-371`, unused) that slips past the `best_*` ban list.
- **m5.** The `sys.setprofile` audit traces dev seed 45201 only (`d452_stats.py:518`).

## 5. Empirical gate falsifiability audit

| Gate | Genuinely empirical clauses | Constructional clauses |
|---|---|---|
| G1 | `main`, `ad_cb_margin` (AD/CB 0.936 vs at most 0.743 at the Abelian's best τ) | `vsFixedTick` and the FixedTick-bound `vsCompMax`: variable length defeats any fixed period by design |
| G2 | `main` | `vsExactD4` and `vsSymTab16` (resolution and handicap artifacts); `vsCompMax` and `s2` (carrier-gain coupling; root reset 0.995) |
| G3 | `sleepJoint`/`AB`/`BC`/`AC`, `awakeBC` (but AB and AC rest on oracle archive selection) | `vsCompMax`, `afW2_AC`, `afBwd_AC`: these comparators never see the Day-1 data |
| G4 | `full`, plus the Euclidean part of `vsCompMax` | `vsTemplate` (handicap), `vsSG1024` (compute cap), `vsNo4P` (the corpus is built so a position-blind bias can't order the tokens), `afW2SwapDrop` (measures whether a snapshot exists) |
| G5 | Passes numerically | The secondaries replicate the primaries (M4) |

## 6. Per-rung verdicts

| Rung | Passes clean (live) | Needs scoping or withdrawal | Rung verdict |
|---|---|---|---|
| **W24-1 THOUGHT** | L_ep ∈ {7..13}; unit norm to 3.3e-16; no `restore_inner_start`; h_outer drift 0; gate 120/120 hits, 0 false opens; AD/CB separation is genuine; the primary survives every strengthened comparator | Recast the gate as a coherence-onset detector, or show resonance beats a threshold. Drive the rollout from the gate, not `tick_role` (M1). | **APPROVE_WITH_SCOPING**, as "onset-gated multi-step rollout of learned non-commuting operators detects intermediate hazards on variable-length streams" |
| **W24-2 N2** | RK4 certified at the locked `dt`; identical StrictMin on every arm; non-Abelian advantage (0.948 vs 0.340) | Withdraw the size of the "continuous" advantage, and withdraw StrictMin necessity (M2) | **APPROVE_WITH_SCOPING (narrow)**, as "learned non-Abelian so(3)^16 steering at sub-π/2 resolution, with carrier restoration" |
| **W24-3 ARCHIVE** | Haar Q non-identity; error ≤ 6e-15; SHA-256 path real; A→C bridge real | B2 | **WITHDRAW the ARCHIVE attribution.** Keep "sleep replay of a retained pre-interference snapshot", with the oracle selection disclosed. |
| **W24-4 LANGUAGE** | p_base and DFA causal on 20/20; support 3; leaks closed; SPD sense, Z₂ polarity and live `W_sleep` wiring all genuine | B1 | **WITHDRAW LANGUAGE.** Keep SPD sense, polarity and the live wiring. |

### Path to approval

A new pre-registered stage on new fresh seeds is needed.

1. **W24-4.** Give every baseline `ctx_reg`. Make register and content choice depend on contextual statistics that a scalar lookup can't reproduce. Lock the SentenceGate budget at its plateau.
2. **W24-3.** Archive every day and replay by a non-oracle rule. Add a plain snapshot comparator with matched bytes. Show a capability that a raw copy lacks, for example transport across minds with different frames.
3. **W24-2.** Put π/8 and π/16 tables (both learned and oracle) and a root-reset arm into the max-comparator set.
4. **W24-1.** Use a noisy-cue regime where a threshold false-fires but the bistable latch does not.
5. **Gates.** Move the constructional clauses into `unit_checks`. Make each secondary test a hypothesis distinct from its primary.

All of this ran read-only: every probe was piped through stdin from `/tmp` under `-I -B`. `git status --short --ignored` is empty, and no `__pycache__` was created in the worktree or the external FoldCore directory.
