# Independent Adversarial Empirical Audit: Stage S5 (`d436_stage_s5_true_5organ_closed_loop_living_mind`) — `gemini-4-neon-xhigh` (Round 1)

- **Verdict:** **`MAJOR_ISSUES`**
- **Severity Counts:** **`0 Blocking / 4 Major / 4 Minor`**
- **Audited Worktree & Commits:** `/Users/parzival/workspace/oneirocom/project89/wt-d436-stage-s5-closed-loop` (branch `exp/d436-stage-s5-closed-loop`, locked commit `12ea21eb5`, sealed confirmatory commit `566ecda7b`; strictly read-only — `git status --short` empty before and after audit).
- **Probe Workspace:** `/tmp/d436_neon_r1_probes/` (`track1_forensics.py`, `probe_s51_ruthless.py`, `probe_s52_s56_ruthless.py`, `probe_s53_s54_s55_ruthless.py`, `probe_followups.py`, `probe_micro.py`).

---

## Executive Assessment

**Track 1 (Forensic Integrity, Lock Hygiene, AST Purity, & Exact Statistics) is 100% CLEAN.** Pre-fresh cryptographic locking (`44/44` exact SHA-256 matches, `0` locked files modified between `12ea21eb5` and `566ecda7b`), AST purity across all `23` executed `.py` files (`0` bare `assert`s, `0` forbidden ML/scipy/pickle imports, LITERAL `0` explicit/disguised/manual `argmax`/sort operations in `d436_body.py`), seed disjointness (`0` overlap with `d431`–`d435`), strict causal zero-lookahead streaming (`0.0` bit-exact diff under wildly mutated future tails), `Probe E` detachment, and exact statistical recomputation (`max |diff| = 0.000e+00` across all 6 primary Holm-6 and 15 secondary BH-FDR contrasts) all pass without blemish.

**Track 2 (Ruthless Live-Probing Scientific & Causal Scrutiny) exposes 4 Major scientific/causal/robustness flaws (`[M1]`–`[M4]`) and 4 Minor defects (`[m1]`–`[m4]`) that directly contradict the claim that `d435 M1, M2, M3, and m2` are permanently closed:**
1. **`[M1]` (`S5-1` / `d435 M2` NOT closed):** Module 26 `Om_dot_a` RK4 (`solve_unified_metriplectic_ascent`, Phase A) contributes **LITERAL `0.000000`** to `S5-1` compositional or dual-task accuracy across 5/5 fresh seeds (`m26_steps=0` gives bit-identical `1.0000` comp / `dual_task_joint`; `Om=0` init converges *faster* without Module 26; Module 26 alone yields `0.0000`, identical to `LesionFrozenOm0`), **100% of the `+0.500000 ± 0.000000` gain comes from Phase B (`dexp^{-1}` fitting offline `M_riem`) vs unlearned random Cartan matrices**, AND all 96 eval episodes/seed run with `enable_live_module26=False` on fresh bodies after discarding pre-episode `body_adapt`!
2. **`[M2]` (`S5-2` / `d435 M3` brittle boundary):** `SoftHybrid` (`tau_gate=0.33, gate_width=0.08, p_soft=0.50`) collapses completely (`0.7167 -> 0.1389`, matching unweighted `Equal=0.1333`) under moderately self-consistent correlated-bias Byzantine donors (`bias_prob=0.60`, `byz_alg=0.4391`, still well below clean real donors), while legacy `S4_P4` holds at `0.6056` (`+0.4667` higher). Clean `exp_next_15` simultaneously sits on a narrow `tau_gate` cliff (`tau_gate=0.40` drops clean accuracy to `0.6389` by zeroing `Qwen3-4B` on `d3_dihedral_d4`, `shrunk_alg=0.3841`).
3. **`[M3]` (`S5-3`/`S5-6` / `d435 M1` NOT closed on `OldGap Probe E` + False Prose in `REPORT.md`):** `SmoothDampedBgHbar` failed its preregistered `OldGap Probe E` gate (`0.829167 < 0.86`, `8/20` seeds `< 0.86`, seed `43616` collapses to `0.3750` with `26/64` registers) and is **statistically significantly WORSE than `Uncond` (`0.901042`, `d434 S3 = 0.901302`) by `-0.071875` (`2/6/12`, `exact Wilcoxon p = 0.001343`)**, reproducing `d435`'s cluster-collapse regression (`d435_like = 0.8234`). Yet `generate_report.py` L162, L494, L499 hardcodes celebratory prose into `REPORT.md` L22, L201, L203 claiming `"eliminates d435's OldGap Probe E collapse"` and `"permanently curing d435's 0.7732 OldGap collapse!"` in direct contradiction of the failed gate.
4. **`[M4]` (`S5-6` / `d435 m2` NOT generally closed — catastrophic false-negative collapse):** `d436_discovery.py`'s unimodal bimodality guard suffers **100% false-negative collapse (`op_F1 = 0.0000`, `FN = 30/30`)** on active streams with heterogeneous operator angles (`[0.25..1.25]` + isotropic fillers), **50%–100% small-angle operator loss** on mixed-angle streams (`3@0.30 + 3@Haar`, `1@0.50 + 5@Haar`), **100% false-negative collapse (`op_F1 = 0.0000`, `FN = 30/30`)** on active `0.50`/`0.80 rad` operators with moderate coherent filler drift (`0.25 rad`), **100% FN at `0.20 rad`**, and **100% FP (`100/100`)** on `n_ops = 0` bimodal non-operator background drift.

---

## Track 1: Forensic Integrity, Lock Hygiene, Purity & Exact Statistics

| Audit Dimension | Verification Method | Independent Result | Status |
|---|---|---|---|
| **Git Cleanliness & Diff** | `git status --short`; `git diff 12ea21eb5..566ecda7b --stat` | Clean tree; diff adds ONLY 6 fresh files (`REPORT.md`, `audit_extract.json`, `results_d436.json`, `stage_s5_baseline_ledger.json`, `artifacts/probe_e_isolated_fresh.json`, `artifacts/py_pyo_parity.json`); **0 locked files touched**. | **PASS** |
| **Cryptographic Lock (`PREREG_LOCK.json`)** | `run_d436.py --verify-lock` + independent SHA-256 recomputation (`track1_forensics.py`) | **`44/44` exact SHA-256 matches** (`8` `d436` scripts + `16` external code/refs + `16` frozen datasets + `4` dev artifacts; `0` mismatches). Lock SHA-256 = `b1ac694353429aff9443ffa4161b066721bff5874e5d5e64220fba0904375d07`; `fresh_files_present_at_lock = []`; `test_parsed_at_load = False`. | **PASS** |
| **AST Purity (`23` Executed `.py` Files)** | Independent AST walk (`track1_forensics.py`) across all `8` `d436` + `15` external `.py` files | **`0` bare `ast.Assert`s**; **`0` forbidden imports** (`scipy`, `torch`, `jax`, `sklearn`, `mlx`, `autograd`, `optax`, `flax`, `pickle`, etc.). | **PASS** |
| **No-Argmax / No-Sort in `d436_body.py`** | Independent AST + manual inspection of all `44` `max`/`min`/`clip` calls & `44` `for`-`if` comparisons | **LITERAL `0` explicit, disguised, or manual `argmax`/`argmin`/`argsort`/`sort`/`sorted`/`partition`/`argpartition`/ranking-loop hits**. All `max`/`min` calls are elementwise ReLUs/clamps, scalar stability guard triggers (`p.max() > amp_max_sq`), or diagnostic error trackers. `d436_discovery` is imported ONLY inside unit test `verify_all_stage_s5_body_invariants` (L2383), never during online execution. | **PASS** |
| **Seed Disjointness (`d431`–`d435`)** | Independent set intersection (`43611..43630` vs `d431`–`d435` dev + fresh) | **`0` overlaps** (`seed_overlap_d431_d435 = []`). | **PASS** |
| **Primary Holm-6 (`m = 6`) Recomputation** | Independent `2^20` DP two-sided Wilcoxon, Student-$t$ CI ($t_{0.975,19}=2.093024054408263$), Holm adjustment directly from `results_d436.json` `per_seed` | **`max \|diff\| = 0.000e+00`** across all 6 contrasts (mean, SD, 95% CI, W/T/L, exact $p$, Holm $p$). `0` mismatches vs `audit_extract.json` & `REPORT.md`. | **PASS** |
| **Secondary BH-FDR (`m = 15`) Recomputation** | Independent `2^20` DP Wilcoxon + BH step-up $q$ directly from `results_d436.json` `per_seed` | **`max \|diff\| = 0.000e+00`** across all 15 contrasts (mean, SD, W/T/L, exact $p$, BH $q$). `0` mismatches vs `audit_extract.json`, `stage_s5_baseline_ledger.json`, & `REPORT.md`. | **PASS** |
| **60 Sanity Gates Audit** | Exact key/threshold comparison vs `PREREG_LOCK.json` + semantic review of all 60 gates | `60/60` exact key & threshold alignment; **`58/60` pass**, **`2/60` fail** (`s53_old_gap_probe_e_no_collapse_ge = 0.829167 < 0.86`, `s55_exact_const_g1_rivalry_monotonic_and_span = False`). Two semantic gate flaws flagged in Track 2 (`s51_m26_curvature_growth_all_seeds` checks Phase B `F_final` instead of Phase A `F_mid`; `REPORT.md` contradicts the failed `OldGap Probe E` gate). | **PASS (with 2 semantic flaws noted in Track 2)** |

---

## Track 2: Ruthless Live-Probing Findings

### Blocking Findings
None (`0 Blocking`). Track 1 integrity is spotless, and every module runs genuinely as coded without leakage, bypass, or fabricated data.

---

### Major Findings (`4 Major`)

#### `[M1]` `S5-1` Causal Attribution Failure: Module 26 `Om_dot_a` RK4 (Phase A) Contributes Literal `0.000000`, Adaptation Runs Pre-Episode on a Discarded Body (`enable_live_module26=False`), and `LesionFrozenOm0` Is an Unlearned Random-Cartan Strawman (`d435 M2` NOT Closed)
- **Code Locations:**
  - `d436_body.py` L1640–1731 (`step_live_module26_metriplectic_adaptation`), L1764–1776 (`run_true_5organ_closed_loop_episode`).
  - `d436_probes.py` L646–685 (pre-episode `body_adapt`), L737–745 (`_run_closed_loop_arm` passing `enable_live_module26=False`), L924–937 (`lesion_frozen_om0_no_live_module26`), L1048 (`m26_f_final_gt_f_init`).
  - `REPORT.md` L5, L36, L76–78.
- **Live Probe Scripts & Receipts:** `/tmp/d436_neon_r1_probes/probe_s51_ruthless.py` (`probe_s51_ruthless.json`) & `probe_micro.py`.
- **What Is Actually Happening:**
  1. **Module 26 Phase A (`solve_unified_metriplectic_ascent`) is causally inert (`Δ = 0.000000` across 5/5 fresh seeds `43611`–`43615`):**
     In `d436_body.py` L1670–1707, `step_live_module26_metriplectic_adaptation` splits into two decoupled stages:
     - *Phase A (Module 26 RK4, `m26_steps=24`):* Integrates autonomous `solve_unified_metriplectic_ascent` on synthetic Gaussian `K_sp, z_sp_init, A_skew` (`d436_probes.py` L652–657) completely unrelated to the episode or WT-2 world operators. Across all 20 fresh seeds, curvature barely moves: **`F_init = 0.007121 -> F_mid = 0.009898`** (`+0.002777`).
     - *Phase B (Sensory `dexp^{-1}` RK2, `adapt_steps=12`):* Uses `om_mid_stack` purely as an initial point and runs 12 RK2 steps of `exp_and_dexpinv_skew_so_d(om_cur, M_norm)` toward offline Riemannian regression matrices `M_riem = (Y^T X)(X^T X + 1e-3 I)^{-1}` precomputed in `d436_discovery.py` L509–510. Phase B drives `F_mid = 0.0099 -> F_final = 3630.5508` (`99.9999%` of curvature growth!) and completely overwrites Phase A.
     - **5-Seed Live Decomposition (`probe_s51_ruthless.py`, fresh seeds `43611`–`43615`):**

     | Variant (5 Fresh Seeds `43611`–`43615`) | Clean Op $\lVert \hat{R} - R_{\text{true}} \rVert_F$ | Comp Acc (`L=2,4,8`) | `Q_in` Acc | Dual-Task Joint (`43611`..`43615`) |
     |---|---:|---:|---:|---|
     | `1_S51_Full (Cartan + M26=24 + dexp=12)` | `0.9179`–`0.9526` | **`1.0000`** | identical | `0.9062, 0.8333, 0.9062, 0.8958, 0.8438` |
     | `2_NO_M26 (Cartan + M26=0 + dexp=12)` | `0.9177`–`0.9518` | **`1.0000`** | identical | **`0.9062, 0.8333, 0.9062, 0.8958, 0.8438` (`Δ = 0.000000`)** |
     | `3_NO_M26_ZeroInit (Om=0 + M26=0 + dexp=12)` | `0.9176`–`0.9518` | **`1.0000`** | identical | **`0.9062, 0.8333, 0.9062, 0.8958, 0.8438` (`Δ = 0.000000`)** |
     | `4_M26_ONLY (Cartan + M26=24 + dexp=0)` | `7.6496`–`7.7097` | **`0.0000`** | identical | `0.4062, 0.3333, 0.4062, 0.3958, 0.3438` (`-0.500000`) |
     | `5_LesionFrozenOm0 (Cartan + M26=0 + dexp=0)` | `7.6462`–`7.7149` | **`0.0000`** | identical | `0.4062, 0.3333, 0.4062, 0.3958, 0.3438` (`-0.500000`) |
     | `6_OfflinePolar_CleanSec` (`d436_discovery`) | **`0.7889`–`0.8239`** | **`1.0000`** | identical | `0.9062, 0.8333, 0.9062, 0.8958, 0.8438` (`Δ = 0.000000`) |

     - Even on **convergence speed**, Phase A provides zero benefit: at `adapt_steps = 1, 2, 4, 8`, `Om = 0` (`m26_steps = 0`) beats `Cartan + M26 = 24` on every single seed (e.g. seed `43611`: `adapt_1` Fro err `4.367` vs `4.902`; `adapt_4` `1.208` vs `1.306`).
  2. **NOT executed "live in-episode" inside ONE `LivingMindS5Body`:**
     `d436_probes.py` L672–685 instantiates a separate pre-episode `body_adapt`, runs `step_live_module26_metriplectic_adaptation` ONCE on warmup covariances, copies out `live_om_adapted`, and discards `body_adapt`. Then every evaluation episode in `_run_closed_loop_arm` (L737–745) constructs a fresh `LivingMindS5Body` and calls `body.run_true_5organ_closed_loop_episode(..., enable_live_module26=False)` (L741)! Calling this `"ACTIVE IN-EPISODE"` and `"Coupled Inside ONE Episode? YES — ALL 5 OF 5 ORGANS!"` (`REPORT.md` L36) overstates the actual evaluation harness.
  3. **Strawman primary comparator (`+0.500000 ± 0.000000` zero-variance tautology) & misleading curvature gate:**
     `LesionFrozenOm0` uses random Cartan `live_om_init` that has **never seen any warmup data** (`comp = 0.0000`), while `Q_in` is identical by construction (`0.0` outer drift, same `pair_seed`), forcing `dual_joint_diff = 0.5 * (1.0 - 0.0) = +0.500000 ± 0.000000`. Furthermore, gate `s51_m26_curvature_growth_all_seeds` (L1048) tests `F_final > F_init + 1.0` (`3630.55 > 1.007`), crediting Phase B's world-op curvature to Module 26, and `REPORT.md` L78 reports `F: 0.0071 -> 3630.5508` while omitting `F_mid = 0.0099`.
  4. **Fair Nuance (What *IS* Genuine):** Unlike `d435`'s dead `crystallized_om4` metadata, `MetriplecticGaugeWireS5.live_om_a` genuinely drives every operator transport step via `expm_skew_so_d(self.live_om_a[tid][s])`: Attack 1B mid-episode in-place mutation (`w_b.live_om_a[tok] *= 0.25` before op 2) produces `||z_work_a - z_work_b||_2 = 0.6778`, and sweeping `adapt_dt ∈ {0.0, 0.1, 0.3, 0.85}` smoothly moves `comp_acc` `0.0000 -> 0.3125 -> 1.0000 -> 1.0000`. Thus `dexp^{-1}` Lie-algebra transport is real, non-passive pure physics — **but Module 26 `Om_dot_a` RK4 itself is causally unused (`Δ = 0.000000`) and adaptation is pre-episode, not in-episode.**

---

#### `[M2]` `S5-2` Wave 19 `SoftHybrid` Suffers Sharp Collapse Under Moderately Self-Consistent Correlated-Bias Byzantine Donors (`bias_prob >= 0.60`) and Sits on a Razor-Thin `tau_gate` Cliff (`d435 M3` Only Partially Closed)
- **Code Locations:** `d436_discovery.py` L342–371 (`soft_hybrid_sector_weights`), `d436_probes.py` L210–217 (`s52_soft_tau_gate = 0.33`, `s52_byz_bias_prob = 0.35`), L1153–1200.
- **Live Probe Scripts & Receipts:** `/tmp/d436_neon_r1_probes/probe_s52_s56_ruthless.py` (`probe_s52_s56_ruthless.json`) & `probe_followups.py` (`DIAG 3`).
- **Live Probe Evidence (All `180` `exp_next_15` test problems, 3 real + 3 Byzantine donors):**

  | Byzantine `bias_prob` | Byzantine `shrunk_alg` | Byzantine `w_soft` | All Byz Zeroed? | **`S5 SoftHybrid`** | Unweighted `Equal` | Legacy `S4 P4` |
  |---:|---:|---:|:---:|---:|---:|---:|
  | `0.00` (pure random) | `0.1232` | `0.0000` | `True` | `0.7167` | `0.7389` | `0.6833` |
  | `0.20` | `0.1629` | `0.0000` | `True` | `0.7167` | `0.5389` | `0.7000` |
  | **`0.35` (`S5-2 D5` setting)** | **`0.2289`** | **`0.0000`** | **`True`** | **`0.7167`** | **`0.1444`** | **`0.7000`** |
  | `0.50` | `0.3516` | `0.1777` | `False` | `0.5889` | `0.1389` | **`0.6556`** |
  | **`0.60`** | **`0.4391`** | **`0.6590`** | **`False`** | **`0.1389` (COLLAPSE!)** | `0.1333` | **`0.6056` (`+0.4667`!)** |
  | **`0.70`** | **`0.5550`** | **`0.7447`** | **`False`** | **`0.1333` (COLLAPSE!)** | `0.1333` | **`0.4500` (`+0.3167`!)** |
  | `0.85` | `0.7428` | `0.8617` | `False` | `0.1278` | `0.1278` | `0.2111` |
  | `1.00` (det-wrong) | `0.9991` | `0.9995` | `False` | `0.1278` | `0.1278` | `0.1278` |

- **Root Cause & Cliff Fragility:**
  1. `S5-2` Part B ONLY tested `bias_prob = 0.35`, where 65% uniform hallucination keeps `byz_alg = 0.2289` comfortably below `tau_gate = 0.33`. As soon as a correlated-bias Byzantine donor reaches `bias_prob = 0.60` (`byz_alg = 0.4391`, still *much* lower than clean real donors `0.63`–`0.98` on `d1`/`d2`), the smoothstep gate saturates (`g = 1.0` at `s = 0.41`) and flat `p_soft = 0.50` assigns the 3 Byzantine donors `w_soft = 0.6590` each (with `2x` sample count!), **crashing `SoftHybrid` to `0.1389` (identical to unweighted `Equal`) while `S4_P4` preserves `0.6056`!**
  2. Raising `tau_gate` cannot fix this on `exp_next_15` without breaking clean accuracy: on `d3_dihedral_d4`, clean donor `Qwen3-4B` has `shrunk_alg = 0.3841` (`Phi-4-mini = 0.4346`, `Gemma-3-4B = 0.6876`). Our `tau_gate x p_soft` grid (`probe_followups.py` `DIAG 3`) shows `tau_gate = 0.40` immediately drops clean accuracy from `0.7167` to **`0.6389`** (`-0.0778`) by zeroing `Qwen3-4B`. Thus `tau_gate = 0.33` occupies a razor-thin `[0.23, 0.38]` window tuned to separate `0.2289` from `0.3841`.
  3. On clean `exp_next_15`, `SoftHybrid - EqualPooled = +0.000000 (0/20/0, p = 1.0)`, and `D4` (`SoftHybrid - S4_P4 = +0.033333`) was **`NOT_SIGNIFICANT`** (`7/10/3, p = 0.1855`). And on Part C (`D6`), `m_anchor = 2` collapsed to `0.1031` because `1/2` Byzantine anchors creates an exact `50/50` tie (`G_clean = G_B1 = 0.5`); `m_anchor = 3 (1/3 Byz)` already recovers `1.0000`, while `m_anchor = 4 (2/4 Byz)` collapses right back to `0.0813` (pure majority-voting threshold $b < m/2$).

---

#### `[M3]` `S5-3`/`S5-6` `SmoothDampedBgHbar` Fails Its Own `OldGap Probe E` Gate (`0.8292 < 0.86`), Regresses `-0.0719` (`p = 0.0013`) Below `d434 Uncond`, and Is Contradicted by Hardcoded Triumphalist Prose in `REPORT.md` (`d435 M1` NOT Closed Under `OldGap`)
- **Code Locations:**
  - `d436_body.py` L205–228 (`smooth_damped_bg_hbar_step`), L1170–1204 (`_step_homeostatic_h_bar`), L1477–1488.
  - `run_d436.py` L152, L1067–1070 (`s53_old_gap_probe_e_no_collapse_ge >= 0.86`).
  - `generate_report.py` L162, L494, L499 -> `REPORT.md` L22, L201, L203, L258.
- **Live Probe Scripts & Receipts:** `/tmp/d436_neon_r1_probes/probe_s53_s54_s55_ruthless.py` (`Attack 3A`) & `probe_followups.py` (`DIAG 1`).
- **20-Seed Fresh Comparison on Detached `Probe E` (`43611`–`43630`):**

  | `Probe E` Arm (`n = 20` Fresh Seeds `43611`–`43630`) | Mean Top-1 ± SD | Min Top-1 | Max Top-1 | Seeds `< 0.86` |
  |---|---:|---:|---:|---:|
  | `s5_rg` (`RestingGap + SmoothDamped`) | **`0.985938 ± 0.023176`** | `0.937500` | `1.000000` | `0/20` |
  | **`s5_og` (`OldGap + SmoothDamped` — `d436`)** | **`0.829167 ± 0.136107`** | **`0.375000` (`43616`)** | `0.958333` | **`8/20` (GATE FAIL!)** |
  | `s3_og` (`d434 LivingMindS3Body`, `OldGap Uncond`) | **`0.901302 ± 0.032172`** | `0.802083` | `0.942708` | `1/20` |
  | `s5_uncond_og` (`S5Body`, `OldGap + h_bar_smooth_damped=False`) | **`0.901042 ± 0.035446`** | `0.843750` | `0.958333` | `3/20` |
  | `d435_like_og` (`OldGap`, `h_cap_min=0.72, delta_safe=0.06`) | `0.823437 ± 0.142675` | `0.442708` | `0.958333` | `8/20` |

  - **Paired `S5_OldGap_SmoothDamped - S5_OldGap_Uncond`:** **`-0.071875` (`W/T/L = 2/6/12`, exact Wilcoxon `p = 0.001343`)!**
- **Exact Mechanistic Cause (Seed `43616` Epoch Trace, `DIAG 1`):**
  On clustered `Probe E` (`cluster_spread = 0.45`), within-cluster concepts have cosine `~0.83`. Under `OldGap`, `Uncond` rapidly raises `h_bar` to `0.848–0.855` by SetA epoch 1, recruiting **`63/64` concepts (`Top-1 = 0.9219`)**. In `SmoothDamped`, Michaelis-Menten headroom damping $\frac{h_{\text{cap}} - h_{\text{bar}}}{(h_{\text{cap}} - h_{\text{bar}}) + (bg - h_{\text{bar}})}$ cuts upward velocity roughly in half near `h_cap = 0.85`, trapping `h_bar` at **`0.8062 -> 0.8151 -> 0.8267`** across all 6 epochs! Distinct concepts inside the same cluster falsely light existing registers and merge into **`26/64` registers (`Top-1 = 0.3750`)**.
- **Direct Prose Contradiction in `REPORT.md`:** Despite failing `s53_old_gap_probe_e_no_collapse_ge` (`0.829167 < 0.86`, `REPORT.md` L258), `generate_report.py` L162, L494, L499 unconditionally emit:
  - `REPORT.md` L22: `AND eliminates d435's OldGap Probe E collapse (d435 M1, m1 closed).`
  - `REPORT.md` L201: `Isolated Detached Probe E (OldGap Collapse Cured!)`
  - `REPORT.md` L203: `OldGap SmoothDamped Top-1 = 0.829167 (n_act = 58.35, permanently curing d435's 0.7732 OldGap collapse!)`
  While `SmoothDamped` genuinely cures `43428` (`7 -> 0` under both gaps) and wins strongly under `RestingGap`, it did **not** eliminate `OldGap Probe E` cluster collapse (`-0.0719` vs `Uncond`, `p = 0.0013`).

---

#### `[M4]` `S5-6` Unimodal Coherent-Drift Discovery Guard (`d436_discovery.py`) Breaks Under Heterogeneous Real Operator Angles, Moderate Coherent Filler Drift, Small Angles (`0.20 rad`), and Bimodal Background Drift (`d435 m2` NOT Generally Closed)
- **Code Locations:** `d436_discovery.py` L137–294 (`discover_gauge_operators_from_stream_s5`, specifically L268–294).
- **Live Probe Scripts & Receipts:** `/tmp/d436_neon_r1_probes/probe_s52_s56_ruthless.py` (`Attack 6A`) & `probe_followups.py` (`DIAG 4`).
- **Adversarial Live Stress Results (5 fresh seeds each, WT-2 `D = 64`):**

  | Adversarial Regime (5 Fresh Seeds Each) | `op_F1` | `fill_F1` | Total `FP` | Total `FN` | `unim_rej` | Exact Failure Mechanism (`DIAG 4`) |
  |---|---:|---:|---:|---:|---:|---|
  | `n0` single-mode drift `θ ∈ [0.05..1.80]` & `U[0.05,0.55]` & iso `σ ∈ [0..2]` | `1.0000` | `1.0000` | **`0`** | `0` | `5/5` (`θ≥0.25`) | **Passes cleanly!** |
  | **`n0` bimodal bg: `20@0.00 + 20@0.35`** | **`0.0000`** | `0.6667` | **`100/100`** | `0` | `0/5` | Bimodal non-op drift passes bimodality check -> all 20 upper fillers called ops. |
  | **`n0` bimodal bg: `20@0.15 + 20@0.50`** | **`0.0000`** | `0.6667` | **`100/100`** | `0` | `0/5` | Same (`30@0.10 + 10@0.60` -> `FP = 50/50`). |
  | **`Active 6 ops θ_op = 0.20 + iso fillers`** | **`0.0000`** | `0.9302` | `0` | **`30/30`** | **`5/5`** | Cliff edge directly below tested `0.25 rad` (`op_F1 = 1.0` at `0.25`, `0.0` at `0.20`). |
  | **`Active SPREAD ops [0.25, 0.45, 0.65, 0.85, 1.05, 1.25] + iso`** | **`0.0000`** | `0.9302` | `0` | **`30/30`** | **`5/5`** | All 6 ops cleanly separated (`g_oob ∈ [0.021, 0.669]` vs fill `[-0.032, -0.015]`), but large `sd_coh` crushes `bnd_sdr = 0.1602 < 2.0` (L284–287) -> **rejects ALL 6 real ops!** |
  | **`Active MIXED ops 3@0.30 + 3@Haar + iso`** (also `3@0.25 + 3@1.20`) | **`0.6667`** | `0.9639` | `0` | **`15/30`** | `0/5` | L271 internal bimodality (`gap=0.9016, sdr=39.64`) splits real operators in half and **throws away all 3 real `0.30 rad` ops!** (`1@0.50 + 5@Haar` also drops the `0.50` op: `FN = 5/5`). |
  | **`Active fill=0.25 + 6 ops=0.50`** AND **`fill=0.25 + 6 ops=0.80`** | **`0.0000`** | `0.9302` | `0` | **`30/30`** | **`5/5`** | Partial filler crossings (`n_coh = 18/46`: 6 real `0.80` ops + 12 tail fillers) miss L271 `min_bimodal_gap = 0.25`, fall to L281 where `bnd_gap = 0.0003` compares filler vs filler -> **wipes out ALL 6 real `0.80 rad` ops!** |

- **Scientific Implication:** The guard works only under the narrow synthetic assumption that (a) all real operators share a tight, near-identical rotation angle (so `sd_coh` is tiny and `coh_obs` is never internally bimodal), AND (b) background fillers either all stay below `g_oob = 0.010` or all cross above it (`fill = 0.50 + Haar`), never straddling the threshold (`fill = 0.25`). In any realistic multi-scale operator stream, the guard triggers catastrophic false negatives.

---

### Minor Findings (`4 Minor`)

#### `[m1]` `S5-5` `D13` Gate Failure (`s55_exact_const_g1_rivalry_monotonic_and_span = False`) Is a Statistically Significant Physical Artifact of the Benchmark Vector Construction (`p = 0.0362`), Not Random Noise
- **Code Locations:** `d436_probes.py` L2591–2611; `run_d436.py` L821–822, L1099–1102.
- **Live Probe Receipt (`probe_s53_s54_s55_ruthless.py`, `Attack 5A`):**
  Across the 20 fresh seeds, `ticks(Δ=0.45) - ticks(Δ=0.60) = -0.019530 ± 0.039123` (`W/T/L = 6/1/13`, **exact Wilcoxon `p = 0.03619`**). To hold `mean(h_+^2)` exactly constant (`|Δg1_eff| = 1.78e-15`), `d436_probes.py` L2603–2605 pours `pos_rem2 = 0.36 - h2^2` uniformly into 30 positive background oscillators (`other[:30]`). At `Δ = 0.60` (`h2 = 0.05`), all 30 background oscillators receive `g_bg = 0.5957` (`> g2 = 0.4638`), whereas at `Δ = 0.45` (`h2 = 0.20, g2 = 0.9888`), all 30 drop to `g_bg = 0.5782`. The 30 slightly faster background oscillators inflate `tot_p_sum` in `dom_frac = lit_p_sum / tot_p_sum >= 0.98` slightly more than the single weak rival at `h2 = 0.20`, making `Δ = 0.60` settle slightly slower than `Δ = 0.45`.

#### `[m2]` `S5-5` `Probe D-PTB` Look #2: Verified Honest Numbers, But Zero Internal Advantage for Stage S5 Upgrades (`SmoothDamped`, `RestingGap`) Over Ablated Oscillators
- **Code Locations:** `d436_probes.py` L2304–2538; `REPORT.md` L156–187.
- **Independent Audit (`probe_micro.py`):** All PTB firing rates (`78574` tokens, `36371` queries, `5630` lit = `7.17%` all / `15.48%` queried, `mean_query_hbar = 0.7879`), de-bundled shares (`94.9%–96.4%` frozen `zero_nn`, `3.6%–5.1%` live oscillator), and strata numbers match `results_d436.json` exactly. While `S5-5` primary (`+0.001239 ± 0.000470` NLL, `~0.12%` PPL `151.21 -> 151.02`, `20/0/0`) and `D12` (`+0.000112`, `14/0/6`, `q = 0.0439`) are statistically confirmed, the two core S5 upgrades show **null effect on PTB**: `S5 vs BlindFixedBg = +0.000006 (8/3/9, p = 0.8084)` and `S5 RestingGap vs OldGap = +0.000006 (10/0/10, p = 0.9200)`, with `Top-1 Δ = +0.000000 (2/16/2, p = 1.0000)`.

#### `[m3]` `S5-4` `Probe B` Strictly Causal Streaming Verified Clean (`0.0` Prefix Diff), But Docstring Misdescribes Stream Construction
- **Code Locations:** `d436_probes.py` L1846, L1850–1851 vs L1979, L2015–2021; `d436_body.py` L1850–1966.
- **Live Probe Receipt (`probe_s53_s54_s55_ruthless.py`, `Attack 4A` & `probe_micro.py`):**
  1. `step_causal_token` passes our brutal zero-lookahead prefix-invariance stress test (**`max_abs_state_diff = 0.0`** across 12 prefix cuts with wildly mutated `+50`-token future tails containing random ops/fillers). Comparators (`StrictCausalStream12_12`, `UnfacM24NoGate`, `UnfacM24_OWG`, `Leak0` pair) are fairly matched at `8.0` live transport steps and `M = 24` total registers.
  2. However, `d436_probes.py` L1846 & L1850–1851 docstrings claim `raw_stream` embeds order-swapped twins `[e_0, op_a, op_b, v_0, e_0, op_b, op_a, v_1, ...]` sharing `e_0`. The actual code (L1979, L2015–2021) builds `[e_0, o_{0,1}, o_{0,2}, e_1, o_{1,1}, o_{1,2}, ...]` on 4 *distinct* entities (`replace=False`) in `store_mode="entity_to_transported"`, testing order sensitivity via `z_swapped` in the 48-way candidate matrix (L1996) rather than twin collisions inside the stream.

#### `[m4]` Minor Docstring-vs-Code Parameter/Threshold Drifts & `Probe A` Oracle Variance Forensics
- **Code Locations & Probe Receipts (`probe_followups.py` `DIAG 2`, `probe_micro.py`):**
  1. `d436_discovery.py` L27 and `d436_probes.py` L17, L1076 cite `tau_gate = 0.35`, whereas `D436Config.s52_soft_tau_gate = 0.33` (material because `0.33`–`0.40` spans the `Qwen3-4B = 0.3841` cliff).
  2. `d436_probes.py` L26 cites `Oracle - Live >= -0.01`, whereas `run_d436.py` L145 / `PREREG_LOCK.json` sets `>= -0.05`. Our query-level forensics on seeds `43611` and `43621` confirm `Live` beats `DirectOracle` (`8/20` seeds, mean `Oracle - Live = -0.001234`) strictly via `birth_trace_norm = 0.05` key perturbations and `sigma_noise = 0.008` C0 ODE noise tipping `~0.001–0.006` cosine near-ties (e.g., seed `43611` `qi=69` `'majapahit'`: `0.7306` vs `0.7323` -> `body.K` `0.7319` vs `0.7293`) — **100% genuine, zero argmax, zero label leak**.
  3. `REPORT.md` L37 lists `S5-2` Part C (`m_anchor = 4`) under `SoftHybrid`, whereas `d436_probes.py` L1328–1335 calls `estimate_grounded_equivariance_precision` with `power = 4.0` (though our live probe verified `SoftHybrid` also achieves `1.0000` on `m=4, 1/4 Byz`).

---

## Honest Closure Status of `d435` Findings (`M1`–`M4`, `m1`–`m5`)

| `d435` Item | Claimed in `REPORT.md` | Independent Audit Status |
|---|---|---|
| `d435 M1` (`RestingGap` attribution & `OldGap Probe E` cure) | Closed | **PARTIAL (`[M3]`)**: `RestingGap` attribution & gap-matching on `Probe A`/`PTB`/`43428` are **CLOSED**; `OldGap Probe E` collapse is **NOT CLOSED** (`0.8292 < 0.86`, `-0.0719` vs `Uncond`, `p = 0.0013`). |
| `d435 M2` (True 5-of-5 live Module 26 `Om_dot_a` closed loop) | Closed | **PARTIAL / OVERCLAIMED (`[M1]`)**: Passive `crystallized_om4` is eliminated (active `wire.live_om_a` via `dexp^{-1}`), **but** Module 26 Phase A is causally inert (`Δ = 0.000000`) and adaptation runs pre-episode on discarded `body_adapt` (`enable_live_module26=False` in eval). |
| `d435 M3` (Wave 19 `SoftHybrid` pooling on real + Byzantine) | Closed | **PARTIAL (`[M2]`)**: Clean `exp_next_15` + noisy Byzantine (`bias_prob = 0.35`) pass, **but** `SoftHybrid` collapses to `0.1389` at `bias_prob = 0.60` (`byz_alg = 0.4391`) where `S4_P4` retains `0.6056`. |
| `d435 M4` (`Probe D-PTB` sequential look & gap-matching) | Closed | **CLOSED** (2nd look transparently disclosed, all comparators gap-matched, de-bundled shares & all strata reported; note `[m2]` null internal S5 upgrade deltas). |
| `d435 m1` (Programmatic hyperparameters in `REPORT.md`) | Closed | **CLOSED** (note remaining docstring drifts `[m4]` and hardcoded prose `[M3]`). |
| `d435 m2` (Unimodal coherent-drift discovery guard) | Closed | **NOT GENERALLY CLOSED (`[M4]`)**: Fixes `n_ops = 0` unimodal drift, **but** induces 100% false-negative collapse on heterogeneous operator angles and `fill=0.25 + op=0.80` active streams. |
| `d435 m3` (Strictly causal single-token `Probe B`) | Closed | **CLOSED** (`0.0` bit-exact prefix invariance verified under mutated future tails; minor docstring fix `[m3]`). |
| `d435 m4` (Anti-passive-metadata live `wire.live_om_a`) | Closed | **CLOSED** for `wire.live_om_a` transport evaluation (mid-episode mutation `||Δz||_2 = 0.6778`), though Module 26 Phase A itself remains decoupled (`[M1]`). |
| `d435 m5` (Explicit stability clamps & `RestingGap` disclosure) | Closed | **CLOSED**. |

---

## Recommended Read-Only Full-`n=20` Diagnostics (Zero Locked Files Touched)

Before finalizing Stage `S5` or advancing to Stage `S6`, publish a **read-only `REPORT_ADDENDUM.md`** (strictly touching **0** locked files in `PREREG_LOCK.json`) containing full `n = 20` (`43611`–`43630`) paired quantifications of:
1. **`S5-1` Full-`n=20` Causal Decomposition (`[M1]`):** Report `Full (M26=24 + dexp=12)` vs `NoM26 (M26=0 + dexp=12)` vs `ZeroInit (Om=0 + M26=0 + dexp=12)` vs `M26_Only (M26=24 + dexp=0)` vs `OfflinePolar`, explicitly printing `F_init -> F_mid -> F_final`, acknowledging that Phase B (`dexp^{-1}` on pre-episode `body_adapt`) drives 100% of `S5-1` while Module 26 Phase A is causally neutral (`Δ = 0.000000`). For Stage `S6`, couple Module 26's `Om_dot_a` directly to sensory alignment **inside** the live episode stream (no discarded `body_adapt`, no `enable_live_module26=False`).
2. **`S5-2` Full-`n=20` Correlated-Bias Byzantine Breakdown Curve (`[M2]`):** Report `SoftHybrid` vs `S4_P4` vs `Equal` across `bias_prob ∈ {0.0, 0.20, 0.35, 0.50, 0.60, 0.70, 0.85, 1.0}` and clean `tau_gate` sensitivity, transparently scoping `SoftHybrid`'s defense to incoherent/noisy Byzantine donors (`byz_alg <= 0.33`) and motivating cross-sector consensus/grounding for correlated-bias adversaries (`byz_alg > 0.40`).
3. **`S5-3`/`S5-6` Honest Retraction of `OldGap Probe E` Cure Claim + Full-`n=20` `SmoothDamped` vs `Uncond` Table (`[M3]`):** Correct `REPORT.md` L22/L201/L203 in the addendum, reporting the exact 20-seed `OldGap Probe E` regression (`0.8292` vs `Uncond 0.9010`, `-0.0719`, `2/6/12`, `p = 0.001343`, including seed `43616 = 0.3750`) and explaining the Michaelis-Menten `h_bar` throttling mechanism under `OldGap`.
4. **`S5-6` Full-`n=20` Discovery Guard Operating Envelope (`[M4]`):** Quantify the false-negative failure modes (`SPREAD [0.25..1.25]`, `MIXED 3@0.30 + 3@Haar`, `fill=0.25 + op=0.80`, `θ_op = 0.20`) and bimodal `n_ops = 0` drift FP mode, defining the exact fix for `S6` (replace global `sd_coh` denominator and unconditional internal splitting with null-distribution/lower-tail separation against non-coherent tokens, only checking internal bimodality when `len(coh_obs) == n_obs` or fillers cross threshold).
5. **`S5-5` `D13` Exact-`g1_eff` Non-Monotonicity Explanation (`[m1]`):** Document the exact `p = 0.0362` `-0.0195` tick dip between `Δ = 0.60` and `0.45` caused by the 30 elevated background oscillators (`g_bg = 0.5957` vs `0.5782`), and note `[m2]`–`[m4]`.
