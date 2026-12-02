# Adversarial Scientific Referee Forensic Audit — Stage S4 (`d435_stage_s4_closed_loop_unified_living_mind`)

**Auditor:** Fresh Independent Referee (`gemini-4-neon-xhigh`)
**Date:** 2026-12-02 UTC
**Target Worktree (Strictly Read-Only Verified):** `/Users/parzival/workspace/oneirocom/project89/wt-d435-stage-s4-closed-loop` (`exp/d435-stage-s4-closed-loop`, Base `bca4ae897`, Pre-Fresh Lock `26f284b34`, Sealed Fresh HEAD `1077b426c5efa75bcafc6e7eaf03acc5a7b4f1a6`)
**Probe Scripts & Raw Outputs:** `/tmp/d435_neon_r1_probes/` (`track1_audit.py`, `counter_probe_a.py`, `counter_probe_b.py`, `counter_probe_c.py`, `counter_probe_d.py`, `counter_probe_e.py`, `inspect_details.py`, `audit_49_gates.py`, and corresponding `.json` outputs)

---

## Executive Verdict

- **Audit Verdict:** **`MAJOR_ISSUES`**
- **Stage Gate Verdict:** **`STAGE S4 EARNED (SCOPE-QUALIFIED — REQUIRES READ-ONLY REPORT_ADDENDUM.md)`**
- **Severity Counts:** **`0 Blocking / 4 Major / 5 Minor`**

| ID | Severity | Rung / Scope | One-Line Summary |
|---|---|---|---|
| **`M1`** | **MAJOR** | `S4-4`, `S4-6`, Gate #49, §2 | Undisclosed `r_gap_rest = 0.025, sigma_gap = 0.010` resting-ring gap ODE (`0` mentions in `REPORT.md`) masks `DampedSafeBgHbar`'s `-0.1193` `Probe E` collapse under `OldGap`, inflates `S4 vs S0_NoCC_90` by `77.5%`, drives `100%` of fresh Tight `M=64` `0.15 → 0.00`, and directly trips Gate #49 (`9/20` seeds `live > oracle`). |
| **`M2`** | **MAJOR** | `S4-1` (`M3` Claim) | Module 26 `crystallize_gauge_algebra_live` runs on a separate `proto_body` to generate synthetic benchmark `world_ops` (re-discovered via offline Procrustes), while `wire.crystallized_om4` is passive metadata (`0.0` runtime effect on `y/K/V`); Organs 2–5 ARE genuinely closed-loop inside one episode. |
| **`M3`** | **MAJOR** | `S4-2` (`D6`, B1/B2) | On real 3-company `exp_next_15`, unweighted `EqualPooled` (`0.7167`) numerically outperforms `EquivWeighted` (`0.6833`, `-0.0333`, `p = 0.186`), showing covariance pooling—not `tau_s` weighting—drives the `D6` win; plus undisclosed `1/2`-corrupt-anchor (`0.1047`) and `K = 5` collusion (`0.0500`) collapse boundaries. |
| **`M4`** | **MAJOR** | `S4-5` (`Probe D-PTB`) | `DampedSafeBgHbar` (`p = 0.958` vs `BlindFixed`; `0.0000` vs `OldGap_Uncond`) and `RestingGap` (`p = 0.844`) are inert on PTB; `S4`'s real edge over `S0` comes from lower `h_bar ≈ 0.788` / `trace_leak = 0.30` higher firing rate (`15.48%` vs `14.49%/14.18%`), and `REPORT.md` omits null `BlindFixed` attribution, `S0_NoCC_Sym` test, and WT-2 `<unk>` reversal (`p = 2.67e-5`). |
| **`m1`** | **MINOR** | `REPORT.md` §2 | Hardcoded prose typo in `generate_report.py:128` prints `delta_safe = 0.12`, whereas locked `S4BodyConfig.h_match_delta_safe` is **`0.11`**. |
| **`m2`** | **MINOR** | `S4-6` (`d435_discovery.py`) | Split-half `g_oob` guard preserves `1.60 rad` coherent-drift robustness with active ops and `0` FPs across isotropic `sigma = 0..5.0`, but on an `n_ops = 0` all-filler stream with coherent drift `>= 0.25 rad` splits the unimodal drift cluster into `16/40` (WT-2) to `36/40` (`S^63`) FPs; small-angle detection floor is `~0.20 rad` (`0.0` at `<= 0.15 rad`). |
| **`m3`** | **MINOR** | `S4-3` (`Probe B`, `D8`) | `S4-3` is 100% fair and matched on live transport across factored/unfactored arms, but `process_raw_relational_fact_stream` uses a multi-token lookahead loop (`t+1` & `while op_flags[k_end]`) and `D8` (`NoTransport`) is structurally near `0.0000` by design. |
| **`m4`** | **MINOR** | `S4-1` (`D1`, Depth Curve) | `D1` (`lesion_no_module26_cartan`) is algebraically forced `0.0000` (disclosed in `REPORT.md` L70), and `96%` of Primary `S4-1`'s `+0.0917` mean margin comes from `L = 8` (`L = 2` is `0/20/0`, `L = 4` is `+0.0109`). |
| **`m5`** | **MINOR** | `REPORT.md` §2 (`LEDGER.md`) | §2 is substantively honest (refusing an unqualified `0 COMPUTED` badge), but omits the `r_gap_rest = 0.025, sigma_gap = 0.010` radial attractor & `mag <= 1e-12` branch, `amp_max` clamping, and `[-20, 2]` exponent clipping. |

### Why Stage S4 Is Earned (Scope-Qualified) — Zero Blocking Findings
Despite four substantive attribution/scoping findings (`M1–M4`), **zero** findings compromise the validity, purity, or statistical confirmation of the sealed study:
1. **Cryptographic & Git Integrity:** `41/41` SHA-256 locks verified independently; `26f284b34..1077b426c` contains strictly `6` additive (`A`) fresh files (`0` locked files touched); clean `git status`; `test_parsed_at_load == False` across PTB, WT-2, and `exp_next_15`.
2. **Pure Physics / Zero-AI / Literal Zero-`argmax` Body Purity:** Independent AST audit across all `20` executed `.py` files confirms `0` bare `ast.Assert`, `0` forbidden imports (`scipy`, ML, autograd, `pickle`), and **literal `0` explicit, disguised, or manual `argmax`/sorting/ranking loops anywhere inside `d435_body.py`**.
3. **Statistical Exactness:** Independent recomputation of all `6` Primary Holm-Bonferroni (`m = 6`) and all `15` Secondary BH-FDR (`q = 0.05`) exact `2^20` DP Wilcoxon tests, Student-t 95% CIs, means, SDs, and W/T/L gives **`0/21` discrepancies**.
4. **All `6/6` Primary Claims Survive Matched-Comparator Unbundling:** Even after equalizing `RestingGap` on `S0_AsymCC_90` (`S4-4`: `+0.1103`, `20/0/0`, `p = 1.91e-6`), matching live transport on `UnfacM24` (`S4-3`: `8.0` live steps on both arms, `+0.1914` at `L = 128` across 8 seeds), verifying `Probe D-PTB` is gap-neutral (`p = 0.844`) and strictly 1st-ever-look (`+0.001261`, `20/0/0`), confirming `DampedSafeBgHbar` genuinely cured historical outlier `43428` (`7 → 0`) even under `OldGap`, and proving Gate #49 is a benign over-accuracy effect (`99.26%` of `DirectOracle`, not a bypass), every primary confirmatory conclusion stands — provided a read-only `REPORT_ADDENDUM.md` corrects the mechanistic attributions (`M1–M4`) and minor gaps (`m1–m5`).

---

## Audit Track 1 — Cryptographic Lock, Git Integrity, AST Purity, Arithmetic & All 49 Gates

Executed via `/tmp/d435_neon_r1_probes/track1_audit.py` and `/tmp/d435_neon_r1_probes/audit_49_gates.py`.

1. **Git Integrity (`PASS`):**
   - `HEAD`: `1077b426c5efa75bcafc6e7eaf03acc5a7b4f1a6`; `git status --short`: clean (empty).
   - `git diff --name-status 26f284b34..1077b426c`: strictly `6` additive (`A`) fresh files (`REPORT.md`, `artifacts/probe_e_isolated_fresh.json`, `artifacts/py_pyo_parity.json`, `audit_extract.json`, `results_d435.json`, `stage_s4_baseline_ledger.json`); **`0` locked files modified**.
2. **Pre-Fresh Cryptographic Lock (`PASS — 41/41 MATCH`):**
   - `PREREG_LOCK.json` SHA-256: `5e969f5fe721f0372994bb5bd2e04f06772fec50516a3abdd4216ba066b91fe1`.
   - Independently re-hashed all `41` locked paths (`8` `d435` code files + `13` external read-only modules/references + `16` frozen datasets including `ptb.train/valid/test`, `exp_next_15` 3-company traces, WikiText-2, Wikidata v4 + `4` dev artifacts): **`41/41` exact SHA-256 match, `0` mismatches**.
   - `fresh_files_present_at_lock == []`; `test_parsed_at_load == False` at top-level and inside PTB (`n_test_tokens: null`), WT-2 (`test_chunk_token_counts: null`), and `exp_next_15` (`n_test_problems: 0`).
3. **Independent Expanded AST & Zero-`argmax`-in-Body Audit (`PASS`):**
   - Scanned all `20` executed `.py` files (`8` `d435` + `12` read-only external modules): **`0` bare `ast.Assert`**, **`0` forbidden imports/symbols** (`scipy`, `torch`, `jax`, `sklearn`, `autograd`, `pickle`, etc.).
   - Scanned `d435_body.py` (`2,169` lines) for explicit, disguised, and manual ranking/sorting operations: **`0` ranking hits**. Every single `.max()`, `.min()`, `np.maximum`, `np.minimum`, `np.where`, `np.nonzero`, and comparison-in-loop (`62` call sites dumped and inspected line-by-line) is strictly one of: (i) scalar numerical clamps (`amp_max`, `[-20, 2]`, `1e-12`/`1e-30` division guards), (ii) read-only diagnostic/audit maxima (`min_delta_c`, `max_noether_norm_err`, `max_orth`, `max_outer_filler_drift`, `max_abs_state_diff`), (iii) half-wave ReLU `np.maximum(0.0, h)`, (iv) bank/lit boolean mask routing (`np.where(in_use_bank, mu_fam, -12.0)`, `np.where(lit, p, 0.0)`), or (v) iterating physically lit registers for local `C1` Hebbian updates (`lit_ids = np.nonzero(lit_write)[0]`).
4. **Independent Arithmetic & Nonparametric Verification (`PASS — 0/21 DISCREPANCIES`):**
   - Recomputed all `6` Primary Holm-Bonferroni (`m = 6`) and all `15` Secondary Directional BH-FDR (`m = 15`, `q = 0.05`) contrasts directly from `results_d435.json["per_seed"]` (`n = 20`) using an independent `2^m` DP Wilcoxon implementation and exact `t_{0.975, 19} = 2.093024054408263`: **`0` discrepancies** across `mean_diff`, `sd_diff_ddof1`, `student_t_ci95_low/high`, `wins/ties/losses`, `exact_wilcoxon_p_exact`, `holm_adj_p`, and `bh_q`.
5. **All `49` Sanity Gates (`48/49` Passed; Exact 1-to-1 Match; Zero Dead-Code Gates):**
   - Exact 1-to-1 identity verified between `PREREG_LOCK.json["implementation_sanity_gates"]["specs"]`, `run_d435.py:SANITY_GATE_SPECS`, and `results_d435.json["implementation_sanity_gates"]["gates"]` (`49` gates).
   - No dead-code or tautological gates found (`s44_probe_a_anchor_drift_exact_zero` hashes `U_out`/`W_in` pre- and post-Probe A; `s41_cartan_max_commutator_lt` verifies numerical commutativity of the fitted Cartan comparator; all non-bypass `body.K`-mutation gates mutate live `K` and assert large accuracy drops).
   - **Flagged Gate #31 (49th overall): `s44_probe_a_direct_oracle_exceeds_live_c0_mean_gt = +0.002636` vs `> 0.005` (FAIL).** Per-seed breakdown across the 20 fresh seeds (`inspect_details.py`): `min = -0.013812`, `max = +0.031390`, with **`9` seeds negative (`live > oracle`), `2` exact `0.000000` ties, and `9` positive (`oracle > live`)**. In dev (`n = 4`), `43502` was ALREADY negative (`-0.014925`) and `43501` tied (`0.000000`), and the dev gate ONLY passed (`+0.015958 > 0.005`) because `43503` suffered a single 2-OOV merge (`n_act = 63`, `+0.070946`). Root cause diagnosed with 100% precision under Finding **`M1`** below.

---

## Audit Track 2 — Live Counter-Probes & Deep Findings

### Finding `M1` [MAJOR — Highest Priority]: Undisclosed `r_gap_rest = 0.025, sigma_gap = 0.010` Resting-Baseline Gap ODE Confound & Misattribution to `DampedSafeBgHbar` (`S4-4`, `S4-6`, Flagged Gate #49)

**Code Inspection (`d435_body.py:86-89, 1009-1075` vs `d434_body.py:99-101, 1318-1360` vs `d431_body.py:281-284`):**
- `d435_body.py` replaced `d434`'s zero-centered inter-cue gap ODE (`r_rest = 0.0, sigma_gap = 0.12`) with a radial resting-ring attractor `dr/dt = -lambda_gap (r - r_gap_rest) + sigma_gap dW` using `r_gap_rest = 0.025` and a **`12×` smaller noise amplitude `sigma_gap = 0.010`**.
- Physically, `_run_decoupled_gap_ode` IS pure continuous stochastic ODE dynamics (zero `argmax`, zero index routing, exponential erasure of prior winner `r_prior_winner = 0.0283` vs mean `0.0253`). **However**, live measurement (`counter_probe_a.py`) proves it collapses the initial radial coefficient of variation (`CV`) and max/min ratio by **`10×–28×`**:

| Gap Mechanism | `r_mean` | `r_sd` | `r_cv = SD/mean` | `r_max / r_min` | `p_max` |
|---|---:|---:|---:|---:|---:|
| **`d435` `RestingGap` (`r=0.025, sigma=0.010`)** | `0.025269` | `0.002353` | **`0.0931`** | **`1.564`** | `0.000931` |
| `d434` `OldGap` (`r=0.0, sigma=0.12`) | `0.036087` | `0.018148` | `0.5029` | `15.096` | `0.008447` |
| `d431` `S0 ClearGap` (`init_amp=0.04`) | `0.031823` | `0.016733` | `0.5258` | `44.138` | `0.007713` |

- Because all `M` oscillators now begin every `C0` race at nearly identical radius (`0.0253 ± 0.0024`), `C0` transforms from a noisy Rayleigh-seeded race into a **near-deterministic physical winner-take-all**. Critically, **`REPORT.md` mentions neither `r_gap_rest` nor `sigma_gap` even ONCE (`0` hits)**, attributing the `d434 → d435` leaps in `S4-4` and `S4-6` implicitly to `DampedSafeBgHbar` while pitting `RestingGap` `S4` against `ClearGap` `S0_NoCC_90` and `S0_AsymCC_90`!

#### Live `2×3` Factorial Unbundling Receipts (`counter_probe_a.py`, All `20` Fresh Seeds `43511–43530` + Historical Seed `43428`)

**1. `Probe A` (`38,494`-way Honest `strict_vs_anchors` MRR, `n = 20` Fresh Seeds):**

| Arm (`GapMode × BodyRegime`) | `strict_vs_anchors` MRR | `oov64` Top-1 | `n_act` | `Oracle − Arm` | Seeds `Arm > Oracle` | Queries `Live > Or` / `Or > Live` |
|---|---:|---:|---:|---:|---:|---:|
| `OldGap × DampedSafe` | `0.309536` | `0.319478` | `63.85` | `+0.048315` | `1/20` | `121 / 308` |
| `OldGap × Uncond` (`d434`) | `0.309536` | `0.319478` | `63.85` | `+0.048315` | `1/20` | `121 / 308` |
| `OldGap × BlindFixed` | `0.274302` | `0.283664` | `62.10` | `+0.083549` | `2/20` | `135 / 462` |
| **`RestingGap × DampedSafe` (`d435` reported)** | **`0.355214`** | **`0.367837`** | `64.10` | **`+0.002636`** | **`9/20`** | **`41 / 49`** |
| `RestingGap × Uncond` | `0.355214` | `0.367837` | `64.10` | `+0.002636` | `9/20` | `41 / 49` |
| `RestingGap × BlindFixed` (`D10` baseline) | `0.294266` | `0.303867` | `62.50` | `+0.063585` | `6/20` | `88 / 395` |
| `ClearGap × S0_NoCC_90` (`d435` reported parity) | `0.317769` | `0.329192` | `63.95` | `+0.040081` | `1/20` | `121 / 269` |
| **`RestingGap × S0_NoCC_90` (Gap-Matched!)** | **`0.346806`** | **`0.359378`** | `63.90` | `+0.011045` | `4/20` | `53 / 87` |
| `ClearGap × S0_AsymCC_90` (`S4-4` reported) | `0.233820` | `0.247679` | `63.90` | `+0.124031` | `0/20` | `141 / 589` |
| **`RestingGap × S0_AsymCC_90` (Gap-Matched!)** | **`0.244889`** | **`0.259327`** | `63.75` | `+0.112962` | `0/20` | `138 / 527` |
| `DirectOracle` ceiling | `0.357851` | `0.369233` | — | `0.000000` | — | — |

Key paired `20`-seed Wilcoxon unbundling contrasts on `Probe A`:
- **`RestingGap − OldGap` on `DampedSafe`:** **`+0.045678`** (`20/0/0`, `p = 1.907e-6`) — **100%** of the `0.3095 → 0.3552` jump is `RestingGap`; `DampedSafe == Uncond` to 6 decimal places under both gaps!
- **`S4 vs S0_NoCC_90` (Reported vs Gap-Matched):** `REPORT.md` L109 claims `+0.037445` (`19/0/1`, `p = 3.815e-6`), but **`77.5%` (`+0.029036`, `18/0/2`, `p = 2.10e-4`) is a pure `RestingGap vs ClearGap` comparator mismatch!** Under matched `RestingGap`, `S4 − S0_NoCC_90` drops to **`+0.008409` (`13/1/6`, `p = 0.0446`)**; under `OldGap`, `OldGap_DampedSafe` actually **loses** to `ClearGap_S0_NoCC_90` (`-0.008233`, `8/1/11`, `p = 0.293`)!
- **Primary `S4-4` (`S4 vs S0_AsymCC_90`) Survives Cleanly:** Under matched `RestingGap`, `Δ = +0.110325` (`20/0/0`, `p = 1.907e-6`, vs reported `+0.121394`); under `OldGap`, `Δ = +0.075716` (`19/0/1`, `p = 5.72e-6`). (`D10` and `D12` were already gap-matched inside `LivingMindS4Body`.)
- **Exact Root Cause of Flagged Gate #49 (`+0.002636` vs `> 0.005`):** Confirmed `z_pb_vs_sym_cos == 1.000000` and `RestingGap_DampedSafe == DirectZsym` to 6 decimal places (zero pullback discrepancy, zero bypass; `body.K`-mutation drops MRR by `>= 0.176`). Because `RestingGap` cuts `C0`'s stochastic error rate by `~10×` (`oov64 = 0.367837` vs `DirectOracle = 0.369233`), only `49` queries have `oracle > live` while `41` borderline queries where `DirectOracle` barely missed among the `64` OOVs are flipped into hits by `C0`'s `0.05 * birth_dir` perturbation (`net +8/3564` queries = `+0.002636`, tipping `9/20` seeds negative). Gate #49's `> 0.005` threshold was an artifact of `d434`'s noisy `OldGap` (`+0.048315`).

**2. Historical Outlier `43428`, Fresh Tight `M = 64` (`n = 20`), and Detached `Probe E` (`n = 20`):**

| Regime (`GapMode × h_bar`) | Seed `43428` Starved (`Top-1`, `max h_bar`) | Fresh Tight `M=64` Starved (`0`-Starved, `Top-1`) | **`Probe E` Detached `Top-1` (`n_act`)** |
|---|---|---|---|
| `OldGap × Uncond` (`d434` exact) | `7` (`0.9023`, `0.9078`) | `0.150` (`18/20`, `0.9736`) | **`0.892448` (`62.75`)** |
| **`OldGap × DampedSafe`** | **`0` (`0.9961`, `0.8601`)** | `0.150` (`18/20`, `0.9736`) | **`0.773177` (`54.45`) ← COLLAPSE (`-0.1193`)!** |
| `OldGap × BlindFixed` | `2` (`0.9648`, `0.8428`) | `0.150` (`18/20`, `0.9736`) | — |
| `RestingGap × Uncond` | **`7` (`0.8906`, `0.9068`) ← NOT CURED!** | **`0.000` (`20/20`, `0.9828`)** | **`0.996094` (`64.10`)** |
| **`RestingGap × DampedSafe` (`d435`)** | **`0` (`1.0000`, `0.8602`)** | **`0.000` (`20/20`, `0.9828`)** | **`0.996094` (`64.10`)** |
| `RestingGap × BlindFixed` | `0` (`1.0000`, `0.8429`) | `0.000` (`20/20`, `0.9842`) | — |

This table exposes the exact causal split:
- **`DampedSafeBgHbar` genuinely cured `43428` (`7 → 0`)** even under `OldGap` (`max_h_bar: 0.9078 → 0.8601`), whereas `RestingGap` alone left `43428` at `7` starved rares (`0.8906`).
- **On the 20 fresh Tight `M = 64` seeds**, `Uncond` never hit a high-`h_bar` cascade (`max_h_bar = 0.821`), so `OldGap_DampedSafe == OldGap_Uncond == OldGap_BlindFixed` (`0.150` starved, `18/20` zero-starved, `0.9736`), and **`100%` of the fresh `0.150 → 0.000` elimination and `+0.0092` Top-1 lift came from `RestingGap`!**
- **On `Probe E`, `DampedSafeBgHbar` ALONE caused severe cluster collapse under `OldGap` (`0.8924 → 0.7732`, `n_act: 62.75 → 54.45`)**, and ONLY the undisclosed `RestingGap` masked that regression and boosted BOTH `Uncond` and `DampedSafe` identically to `0.9961`!

---

### Finding `M2` [MAJOR]: `S4-1` Module 26 `Om_final` Is Environment Generation + Passive Metadata, Not Live Closed-Loop Episode Coupling (`M3` Claim Overstated)

**Code Audit (`d435_probes.py:559-582, 732-747`; `d435_body.py:681-687, 732-783, 1449-1531`) & Live Counter-Probe C2 (`counter_probe_c.py`):**
1. **Separate `proto_body` vs Episode `body`:** `eval_s41_closed_loop_unified_mind` instantiates `proto_body = LivingMindS4Body(...)` (L559) strictly to run `crystallize_gauge_algebra_live` once per seed and lift `Om_final` into the **synthetic environment's ground-truth `world_ops`** (`R_set_a`, `R_set_b`, L572–582). Offline polar Procrustes (`d435_discovery.py`, L652–660) then fits `sector_op_matrices` and `fused_op_map` from the noisy stream generated by `world_ops`. Inside `_run_closed_loop_arm` (L741), each trial creates a **separate** `body = LivingMindS4Body(...)` whose wire executes Procrustes-fitted `sector_op_matrices`, NOT `Om_final`.
2. **Live Passive-Metadata Receipt (`C2_s41_om4_coupling_test`):** Passing `crystallized_om4 = None`, all zeros, or Gaussian random matrices into `MetriplecticGaugeWireS4` yields **`0.0` max absolute difference** in `y_out`, `body.K`, and `body.V` (`crystallized_om4_is_passive_metadata_in_episode = True`). `self.crystallized_om4` is stored, serialized in `R3`, and never read by `transport_step` or `run_closed_loop_unified_episode`.
3. **What IS Authentically Closed-Loop in `S4-1`:** Organs 2–5 (`d435_discovery` split-half filler separation `F1 = 1.0` + continuous verifier-free multi-sector `tau_s` [`0.8687` vs `0.1329`] + live multi-sector `wire.transport_step` [`448` live steps/seed, Noether err `1.11e-15`] + `I_outer ⊕ Q_in` zero-`argmax` `C0/C1` [`0.0` outer filler drift, `1.0000` `body.K`-mutation drop]) ARE genuinely coupled inside ONE `LivingMindS4Body` episode. Primary `S4-1` (`+0.0917` multi-depth mean, `20/0/0`) is a completely real multi-sector `tau_s` win (`L = 8` `Comp = 1.0000` vs `UniformSector = 0.4719`, with identical `Q_in = 0.6531` across both). Only the claim that Module 26 `Om_final` itself runs inside the closed loop to populate the wire is overstated (`M2`).

---

### Finding `M3` [MAJOR]: `S4-2` Real `exp_next_15` (`D6`) Driven by Covariance Pooling (`EqualPooled 0.7167 > EquivWeighted 0.6833`), Plus Exact Anchor-Corruption & `K = 5` Collusion Boundaries

Executed via `/tmp/d435_neon_r1_probes/counter_probe_b.py` (`n = 20` fresh seeds).

1. **Real 3-Company `exp_next_15` Leakage & Comparator Audit (`B3`):**
   - **Zero leakage confirmed:** `270` train / `180` test problems, `0` overlapping `problem_id`s, `traces_test` never touched (`eval_s42` reads `traces_train` only; `domain_verifier_free_taus` are bit-identical across all 20 fresh folds).
   - **`BestSingleCompany` (`0.5667`) is CONSERVATIVE:** Defined at `d435_probes.py:1404` as the **per-fold oracle maximum** across the 3 donors (`0.5667` > fixed best donor `Phi-4-mini = 0.4833`, `Qwen3-4B = 0.4556`, `Gemma-3-4B = 0.4056`). Both multi-company pooled arms decisively beat it (`EquivWeighted`: `+0.1167`, `14/4/2`, `p = 8.85e-4`; `EqualPooled`: `+0.1500`, `15/3/2`, `p = 1.02e-3`) and crush `Phi-4-mini` (`+0.2000`, `p = 1.07e-4`; `+0.2333`, `p = 7.63e-5`).
   - **Critical Attribution Gap (`EquivWeighted − EqualPooled = −0.0333`, `3/10/7`, `p = 0.186`):** Although `tau_s` ranks true donor fidelity well per domain (`d2_aff_mod13`: Qwen `0.915` [97.8%] > Phi4 `0.599` [85.6%] > Gemma `0.252` [35.6%]; `d3_dihedral_d4`: Gemma `0.224` [47.8%] >> Phi4 `0.036`, Qwen `0.022`), aggressively down-weighting the two noisier donors in `d1` and `d3` sacrifices cross-company **rival-error cancellation** in `fuse_sector_covariances_polar`, causing `EqualPooled` (`0.7167`) to outperform `EquivWeighted` (`0.6833`) by `+3.33 pp`! `REPORT.md` L84 prints `EqualPooled = 0.7167` in passing without disclosing that `D6`'s gain comes from unweighted covariance pooling rather than `tau_s` weighting.
2. **Noisy & Corrupted Anchor Stress on `m_anchor = 2` (`B1`):**
   - Clean `m_anchor = 1` (`1.0000`) and continuous spherical anchor noise up to **`sigma = 1.00` (45°!)** (`1.0000`, `tau_clean = 0.250` vs `tau_wrong = 0.014`) are impressively rock-solid.
   - **Exact Byzantine Failure Boundary:** Corrupting **`1/2` anchor to wrong sector `B1`** ties `tau_clean == tau_B1 == 0.0625` and collapses live `C0` accuracy to **`0.1047 ± 0.0627`** (`1/2` random-wrong anchor drops to `0.7703 ± 0.4082`). Scaling to `m_anchor = 4` (`1/4` wrong `B1`) restores `1.0000` (`tau_clean = 0.316` vs `0.015`).
3. **`K = 5` Zero-Verifier Consensus Collusion Converse (`B2`):**
   - `K5 (2 clean + 3 distinct wrong)` (`D5`): **`1.0000`** (`tau_clean = 0.4995` vs `tau_wrong_max = 0.0006`).
   - `K5 (2 clean + 2 colluding wrong + 1 distinct)`: **`0.4719 ± 0.4648`** (`tau_clean = 0.2515` vs `tau_wrong_max = 0.2484` — exact symmetry tie).
   - **`K5 (2 clean + 3 colluding wrong)`:** collapses to **`0.0500 ± 0.0411`** (`tau_clean = 0.0270` vs `tau_wrong_max = 0.3153` — sharp empirical verification of Wave 18 Thm 1(c)'s converse!).
   - `K3 (1 clean + 2 distinct wrong)`: `0.3281 ± 0.4237` (information-theoretic floor).

---

### Finding `M4` [MAJOR]: `S4-5` Penn Treebank `Probe D-PTB` — `DampedSafeBgHbar` & `RestingGap` Are Inert (`0.0000` Share), Lower `h_bar ≈ 0.788` Drives `S4 > S0`, & Key Null / WT-2 `<unk>` Disclosures Omitted From `REPORT.md`

Executed via `/tmp/d435_neon_r1_probes/counter_probe_d.py` (`8` fresh PTB chunks + `5` seeds `D14` settling) and `/tmp/d435_neon_r1_probes/audit_49_gates.py` (all `20` chunks).

1. **Zero-Leakage 1st-Ever-Look PTB Verified (`PASS`):** `d435_data.py:299-358` builds `mkn`, `U_out/W_in`, `W_sem`, `pullback_u_cue`, and `R_flat_val` strictly from `ptb.train.txt` (`include_test = False`). Primary `S4-5` (`+0.001261` NLL over `NoOsc`, `20/0/0`, `p = 1.907e-6`; `5.15%` / `3.64%` de-bundled shares on `2-scale` / `Uni+BiCache`; `<unk>` NLL neutral `+0.000016`, `7/0/13`, `p = 0.165`; `Top-1 = +0.000000`, `MRR = +0.000054`, `p = 0.0266`) is **100% genuine**.
2. **Live Unbundling (`counter_probe_d.py`, `8` Fresh PTB Chunks + `20`-Chunk `audit_extract.json`):**

| PTB Arm (`8` Chunks) | Mean NLL | Gain vs `NoOsc` | `pct_queried_lit` | `mean_hbar` |
|---|---:|---:|---:|---:|
| `NoOsc` | `5.019030` | `0.000000` | `—` | `—` |
| `RestingGap_S4_DampedSafe` (`d435`) | `5.017768` | `+0.001262` | `16.21%` | `0.7882` |
| `OldGap_S4_DampedSafe` | `5.017752` | `+0.001278` | `16.50%` | `0.7882` |
| `OldGap_S4_Uncond` (`d434`) | `5.017752` | `+0.001278` | `16.50%` | `0.7882` |
| `RestingGap_S4_BlindFixed` | `5.017763` | `+0.001267` | `16.07%` | `0.7929` |
| `ClearGap_S0_NoCC_Sym` (`d435`) | `5.017859` | `+0.001171` | `15.33%` | `~0.81–0.83` |
| `RestingGap_S0_NoCC_Sym` (Gap-Matched) | `5.017904` | `+0.001126` | `14.38%` | `~0.81–0.83` |
| `ClearGap_S0_AsymCC` (`D13`) | `5.017840` | `+0.001190` | `15.08%` | `~0.81–0.83` |
| `RestingGap_S0_AsymCC` (Gap-Matched) | `5.017981` | `+0.001049` | `13.88%` | `~0.81–0.83` |

   - **`RestingGap` vs `OldGap` on `S4`:** `-0.000016` (`4/0/4`, `p = 0.844`) — completely neutral on PTB!
   - **`DampedSafeBgHbar` is inert on PTB:** `OldGap_S4_DampedSafe == OldGap_S4_Uncond == 5.017752`, and across all 20 chunks `s4_vs_matched_blind_fixed_bg = +0.000006` (`9/2/9`, `p = 0.9578` — pure null!).
   - **True driver of `S4 > S0` (`+0.000090` vs `S0_NoCC_Sym`, `15/0/5`, `p = 0.0177`; `D13: +0.000120` vs `S0_AsymCC`, `16/0/4`, `p = 0.0124`; matched `RestingGap` widens edge to `+0.000136` / `+0.000212`):** `S4` runs at a lower familiarity bar (`mean_query_hbar = 0.7884` vs `S0`'s `fam_bar ≈ 0.81–0.83`) with `trace_leak = 0.30`, yielding a higher episodic firing rate (`15.48%` vs `14.49%` / `14.18%` across 20 chunks).
   - **Omissions in `REPORT.md`:** `audit_extract.json` computes `matched_attribution_contrasts` (including the null `BlindFixed` test `p = 0.958`), `oscillator_firing_rates`, and WT-2 non-primary `<unk>` NLL significant reversal (`-0.000266`, `3/0/17`, `p = 2.67e-5`) — none of which are reported in `REPORT.md`.
3. **`D14` Exact-Constant-`g1_eff` Settling Verified Clean (`PASS`):** `max |Δg1_eff| = 1.776e-15` (`g1_eff = 6.343828125` identically across all 6 `Δ` levels; zero norm/drive trick!). Genuine rivalry span holds under BOTH `RestingGap` (`+3.0688` ticks, `Top-1 = 1.0000` at `Δ = 0.05`) and `OldGap` (`+2.2734` ticks, `Top-1 = 0.7641` at `Δ = 0.05` — a clean, authentic physics benefit of `RestingGap`!).

---

### Verification of `S4-3` (`Probe B` Lag-128) & `S4-6` (`d435_discovery.py`) + Minor Findings (`m1–m5`)

1. **`S4-3` Matched Live-Transport Fairness Confirmed (`counter_probe_c.py`, `8` Fresh Seeds, Lag `128`):**
   - `min ||[R_a, R_b]||_F = 11.1267`; `oracle_vs_disc_mask_max_diff_unfac = 0.0`.
   - **BOTH factored and unfactored arms run identical `8.0` live `wire.transport_step` calls/episode:**
     - `LiveTransport, leak = 0.30`: `Fact12_12 = 0.8477` (`fact=0.9766, qin=0.7188, swap=0.0%`) vs `UnfacM24 = 0.6563` (`fact=0.5313, qin=0.7813, swap=17.2%`).
     - `LiveTransport, leak = 0.00`: `Fact12_12 = 0.6719` (`fact=0.9844, qin=0.3594, swap=0.0%`) vs `UnfacM24 = 0.5625` (`fact=0.6094, qin=0.5156, swap=10.9%`).
     - `NoTransport` (`D8`): BOTH collapse to `fact = 0.0000` (`~50%` order-swap error rate).
   - **`m3` [MINOR]:** `process_raw_relational_fact_stream` still uses a multi-token lookahead loop (`t+1` & `while op_flags[k_end]`) symmetrically across all arms (disclosed in §2), and `D8` is structurally forced near `0.0000` (`W_in[op_2]` is decoy #4).

2. **`S4-6` `d435_discovery.py` Stress Audit (`counter_probe_e.py`, WT-2 & Isotropic `S^63`):**
   - **Major Genuine Win Over `d434`:** `0` FPs across **every** isotropic noise level `sigma ∈ {0.0, 0.05, 0.14, 0.30, 0.50, 1.0, 2.0, 5.0}` on BOTH WT-2 and `S^63` (where `d434` suffered up to `39/40` FPs); preserves `1.0000` F1 across **`0.00..1.60 rad` coherent filler drift** WITH 6 Haar ops (failing identically to `d434` only at `1.80 rad`); **beats `d434`** on `50%` mixed coherent filler drift at `1.00 rad` (`1.0000` vs `0.375`); rescues WT-2 small-angle ops down to `0.25 rad` (`1.0000` vs `d434 = 0.0000`).
   - **`m2` [MINOR] — Exact Failure Boundaries:** (i) On an **`n_ops = 0` all-filler stream with coherent drift `>= 0.25 rad`**, coherent fillers pass `g_oob > 0.010 & z_oob > 3.0`, causing the `len(coh_obs) == n_obs` branch to bisect the unimodal drift cluster into **`16.0/40` FPs on WT-2 (`fill_F1 = 0.7492`)** and **`36.0/40` FPs on `S^63` (`fill_F1 = 0.1812`)** (`0` FPs for `drift <= 0.20 rad`); (ii) active ops below `0.20 rad` fall beneath `g_oob_floor = 0.010` (`F1 = 0.0` at `<= 0.15 rad`, `0.611` at `0.20 rad` on WT-2).

3. **Additional Minor Findings:**
   - **`m1` [MINOR]:** `REPORT.md` L26 (`generate_report.py:128`) prints hardcoded `delta_safe = 0.12`, contradicting locked `S4BodyConfig.h_match_delta_safe = 0.11` (`d435_body.py:98`, `PREREG_LOCK.json:278`).
   - **`m4` [MINOR]:** `S4-1` `D1` (`lesion_no_module26_cartan`) is algebraically forced `0.0000` (disclosed at L70), and `96%` of Primary `S4-1`'s `+0.0917` margin is carried by `L = 8` (`L = 2: +0.0000 [0/20/0]`, `L = 4: +0.0109 [7/13/0]`, `L = 8: +0.2641 [20/0/0]`).
   - **`m5` [MINOR]:** `REPORT.md` §2 (`LEDGER.md` table) omits: (i) the `r_gap_rest = 0.025, sigma_gap = 0.010` resting-ring attractor and `mag <= 1e-12` branch in `_run_decoupled_gap_ode`, (ii) hard `amp_max` radial clamping, and (iii) `[-20, 2]` exponent clipping.

---

## Required Read-Only `REPORT_ADDENDUM.md` Checklist (To Finalize Stage S4 Gate Cleanly)

Without altering any locked `d435` code or sealed `results_d435.json`, append a read-only `REPORT_ADDENDUM.md` recording:
1. Full `2×3` `RestingGap (r_gap_rest = 0.025, sigma_gap = 0.010)` vs `OldGap` factorial attribution across `Probe A` (including gap-matched `S0_NoCC_90 = 0.3468` and `S0_AsymCC_90 = 0.2449`), `43428`, fresh Tight `M = 64`, `Probe E` (disclosing `OldGap_DampedSafe = 0.7732` vs `RestingGap_DampedSafe = 0.9961`), and Flagged Gate #49's exact `41 vs 49` query / `9/20` negative-seed diagnosis.
2. Honest `S4-1` scoping: Organs 2–5 are genuinely closed-loop inside one episode, whereas Module 26 `Om_final` generates `world_ops` on `proto_body` and `wire.crystallized_om4` is passive metadata (`0.0` runtime effect).
3. Honest `S4-2` (`D6`) scoping: covariance-level pooling (`EqualPooled = 0.7167`) outperforms `EquivWeighted` (`0.6833`, `-0.0333`, `p = 0.186`), plus the exact `1/2`-corrupt-anchor (`0.1047`) and `K = 5` collusion (`0.0500`) boundaries.
4. Honest `S4-5` (`Probe D-PTB`) disclosures: `s4_vs_matched_blind_fixed_bg` (`+0.000006`, `p = 0.958`), `s4_vs_matched_s0_nocc_sym` (`+0.000090`, `p = 0.0177`), `mean_query_hbar = 0.7884` & firing-rate table, and non-primary WT-2 `<unk>` NLL reversal (`-0.000266`, `p = 2.67e-5`).
5. Correction of `delta_safe = 0.12 → 0.11`, updated `LEDGER.md` §2 entry for `_run_decoupled_gap_ode` + clamps, and exact `d435_discovery.py` `n_ops = 0` coherent-drift (`>= 0.25 rad`) & small-angle (`<= 0.15 rad`) boundaries.
