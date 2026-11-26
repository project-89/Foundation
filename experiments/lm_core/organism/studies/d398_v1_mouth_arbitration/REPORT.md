# Living Mind Physics Experiment 2 (`v1_mouth_arbitration` / `d398`): Half-Key Router Selectivity, Maturity Gating & Student-Regime Coupling on Unmodified Real `v1`

## Promotable Claim (Opus 5.5 Audited Scope)

> **`d398` (`v1_mouth_arbitration`), prereg locked `2026-11-26T01:07:10Z`, fresh seeds `241–260` (`n = 20`) & `241–250` (`n = 10`).**
>
> 1. **Router selectivity (`S9`).** Raising the half-key router thresholds (`min_partner_count` `3 → 8`, `min_overlap` `4 → 10`) reduced op routing of never-seen random bandit cues during a `256`-cue × `16`-rep stream from `684/40960` (`1.67%`) to **`8/40960` (`0.0195%`, `85.5×` lower)**, lower on `10/10` fresh seeds (`241–250`; worst seed `245` at `4/4096 = 0.098%`), while keeping `100%` factored coverage of `G2` train and test **evaluation presentations** (`train_mouth_diag` & `test_mouth_diag` `factored_frac = 1.0000` / `1.0000` min across `20/20` seeds, vs `1255/1344` overall train+eval reads in `N4` where early training precedes slot factoring). Every logged trigger had overlap `≥ 15`, so `min_partner_count` `3 → 8` is the likely driver, though the two thresholds were not ablated separately.
> 2. **Maturity gating (`0/8` stream flips by construction).** The per-slot positive-EP maturity factor `g_mat` made op current identically zero (`J_eff = 0`, `I_op = 0`) on all `8` remaining standard-stream routes, so mouth flips were impossible by construction (`0/8`; guaranteed by `N4` bit-identity). This is a **design property**, not an empirical flip-rate measurement (and `0/8` alone would only bound flip rate `< 36.9%` two-sided 95% Clopper–Pearson).
> 3. **Silencing the op during training does not rescue the non-exact basin (`E1–E3`, `E6` FAIL).** Gating op current to `J_eff ≈ 0.08–0.11` on familiar cues — bundled with six other active changes (`min_overlap`, `min_partner_count`, `wd_W`, `neg_scale`, softmax mouth `mouth_beta=6.0`, `γ`) — left the held-out exact-solve rate unchanged: `G2` `8/20` (`40%`, Wilson `[0.22, 0.61]`) and `G2_perm` `8/20` (`16/16` op grid `9/20`), versus `8/20` for the **`d393`-style baseline (reimplementation, not bit-matched against `d393`)** on `G2_perm` (`5` both / `3` student-only / `3` baseline-only / `9` neither; **paired 95% CI on the exact-rate difference `[-0.22, +0.22]` (Newcombe); effects up to about `±0.22` cannot be excluded**; mean-accuracy difference 95% `t`-CI `[-0.19, +0.22]`). `E1`, `E2`, `E3`, and `E6` fail; `E5` passes at raw `α` only (`Holm 0.137` and `0.060`); `E4` is a non-rejection (`TOST ±0.15` fails, `90% CI [-0.249, +0.192]`).
>
> **Required qualifications:**
> - **(a) Set-A retention was NOT tested (vacuous).** `run_256_stream` only called `op_organ.sense_halves` — `v1` never processed the random stream (`respond`/`learn_from_reward` were never called), `0/1440` Set-A presentations routed to the op in either arm, and the `d393`-style baseline matched `1.000` with `0` Set-A flips identically.
> - **(b) `g_v1` operates as a task-calibrated familiarity switch.** Across all `100` fresh runs, train mean `k_v1 ∈ [0.630, 0.707]` and test mean `k_v1 ∈ [0.413, 0.429]` never overlap; fixed `τ_v1 = 0.56` (`s_v1 = 0.035`, set from dev seed-101 midpoint and never varied in dev) yields `g_v1 ∈ [0.019, 0.278]` on train vs `[0.962, 0.975]` on test. It measures holistic familiarity (not correctness), only scales `I_op` (never suppresses `I_v1`, e.g., `S1` `G2_perm` `v1_zeroed 0.386` vs `0.335` coupled), and `g_mat` is a non-decaying positive-reward counter saturating at `40`.
> - **(c) Exposure-length scope.** `min_partner_count = 8` is an absolute count against `16` reps/cue (`2×` threshold); longer exposures (`64`, `256` reps/cue) are untested.
> - **(d) `S9` slot-cap protocol deviation.** `expand_max_slots(320)` capped the slot bank at `320` despite prereg text stating `"uncapped"`, and `19/20` standard-stream runs (`9/10` baseline, `10/10` student) saturated at `320` slots on at least one half; `E7` is therefore downgraded to **`PASS WITH PROTOCOL DEVIATION`**.
> - **(e) Non-exact basin cause remains open.** Per-seed phase cross-tabulation (Section 4.5) shows unconstrained readout phases on `S^1` cross freely in both directions (`10/15` starting in the target order left it; `14/25` starting outside entered it across `40` student runs over `20` initializations), and `0/30` runs ending in a wrong cyclic order solved exactly vs `24/30` coupled (`25/30` `16/16` grid) ending in the right order; what selects the final cyclic order remains open.
> - **(f) `v1` alone scores `0.000` on held-out cues** across all `20/20` `S1` clean-pickle counterfactuals on the rule arms.
> - **(g) Exploratory post-adversarial `G2` retention (confounded).** Under the adversarial rewarded stream (`p = 0.25`), the `d393`-style baseline degraded from `G2` `0.495 → 0.143` (seed `242: 1.000→0.333`, `245: 1.000→0.014`, `247: 0.854→0.000`), while `arbitrated_student` moved `0.500 → 0.493` (seed `245: 1.000→0.931` after `4` triggers, expected value `4 × 0.25 = 1.0` rewarded update, not a logged count). This contrast is exploratory and confounded by trigger count and `neg_scale`, and is **consistent with damage via the shared `(W, c_a)` and/or mixed-route updates to trained `G2` slots; not isolated**.

---

## 1. Pre-Registered Endpoint Scorecard (Fresh Seeds `241–260` / `241–250`)

| ID | Pre-Registered Criterion | Observed | Audit-Repaired Verdict |
|---|---|---|---|
| **E1** | arbitrated_student_g2 lower 95% t-CI > 0.50 | mean=0.513, 95% t-CI [0.302, 0.724]; exact 8/20 (Wilson [0.22, 0.61]) | **FAIL (no rescue detected)** |
| **E2** | arbitrated_student_g2_perm lower 95% t-CI > 0.50 | mean=0.542, 95% t-CI [0.341, 0.743]; exact 8/20 (Wilson [0.22, 0.61]), 16/16 op grid 9/20 (Wilson [0.26, 0.66]) | **FAIL (no rescue detected)** |
| **E3** | arbitrated_student_g2_perm > baseline_d393_J16_g2_perm (paired Wilcoxon 1-sided p < 0.05) | diff=+0.016 (t-CI [-0.19, +0.22]), 1s p=0.3665; exact 8/20 vs 8/20 (5 both / 3 student-only / 3 baseline-only / 9 neither; paired 95% CI on exact-rate diff [-0.22, +0.22] Newcombe; effects up to about ±0.22 cannot be excluded) | **FAIL (no rescue detected; 7 bundled changes)** |
| **E4** | arbitrated_student_g2 vs arbitrated_student_g2_perm statistically indistinguishable (two-sided Wilcoxon p > 0.05 or \|diff\| < 0.15) | diff=-0.029, 2s p=0.7294; TOST 90% CI [-0.249, +0.192] fails ±0.15 | **PASS — non-rejection (S_4 built in; TOST ±0.15 fails)** |
| **E5** | Both arbitrated_student_g2 and arbitrated_student_g2_perm > arbitrated_student_xor (paired Wilcoxon 1-sided p < 0.05) | G2 raw p=0.0404 (Holm 0.1374, sign 10/8 p=0.4073, CI [-0.028, +0.430]); G2_perm raw p=0.0100 (Holm 0.0598) | **PASS at raw α only (fails Holm; XOR impossible for rank-1 U(1))** |
| **E6** | Both arbitrated_student_g2 and arbitrated_student_g2_perm > arbitrated_student_rate_matched_null (paired Wilcoxon 1-sided p < 0.01) | G2 raw p=0.0275, G2_perm raw p=0.0276 (Holm both 0.1374) | **FAIL (passes raw 0.05 only; fails 0.01 & Holm)** |
| **E7** | On fresh S9 (n=10, 241-250, 256-cue uncapped stream), arbitrated_student trigger rate < 0.001 (0.1%) AND post-stream Set-A retention >= 0.95 with 0 Set-A mouth flips, strictly beating baseline_d393_J16 trigger/flip rates | router trig=8/40960 (0.0195% vs base 1.67%, 85.5× drop, 10/10 seeds; worst s245=4/4096=0.098%); 0/8 stream flips by construction (J_eff=0); Set-A vacuous (0 routes in both arms; 1.000 both); trigger-only comparison implemented | **PASS WITH PROTOCOL DEVIATION (320-slot cap saturated in 19/20 runs; router selectivity only, not arbitration)** |

---

## 2. Provenance, `N4` Bit-Identity, `gate.py` Inspection & EP Gradchecks

- **Unmodified `v1` Core Provenance:** `lm_core/organism/*.py` + `fast_lattice` tree SHA-256 **`3e7b7ef57143efec266ff5b6dfb3a4ad95b69c3b467c68c4183a94e16f16db52`** (matches `PREREG_LOCK.json` bit-for-bit; live `HEAD = b77887b4`, working tree `status = ''`), latest `v1`-core file mtime **`2026-11-23T00:56:37Z`** (`17` files). `git diff --name-only 9bdcd974..bf889d76` (`17` files, full list in `audit_provenance_extract.json`) touched only `studies/d396_su2_shared_twin_v24/` and `nursery_gate_v0/v15/DESIGN.md`; `git diff --name-only 9bdcd974..HEAD` on `lm_core/organism/*.py` and `fast_lattice` is empty (`0` files changed).
- **Runtime Gate Config (`d1244`):** `/Users/parzival/workspace/foundation-runs/d1244/gate_l/FCXP0KSL_R64_W64_life_101.json` SHA-256 **`d65970e1c51a814769e51cd240094d34ee5e425d858756dd704c5455556dfcba`**, UTC mtime **`2026-11-13T12:08:51Z`** (loaded read-only; not locked in `PREREG_LOCK.json` at run time, hashed and timestamped here).
- **`gate.evaluate` Split-Leak Check (`lm_core/organism/gate.py:169`, manual source inspection):** Manual inspection of lines `169–179` (excerpt archived in `audit_provenance_extract.json`) confirms the 4th positional argument (`0` for train, `1` for test) is passed solely to `_evaluation_streams(key)` as an RNG seed and sets no attribute on `org`.
- **Fresh Run Verification (runtime-enforced, immune to `python -O`):** All **`120/120`** fresh run JSONs (`100` factor + `20` `S9`) match locked `arbitrated_organ.py` and `run_experiments.py` SHA-256 digests (`0` mismatches) and pass `S10` trace-to-gate action alignment (`100/100`; note `S10` compares logged `resp.action` against `gate.evaluate`, checking trace alignment rather than independent physics). Full `runs/` directory inventory (`229` files: `{'devtune': 98, 'fresh_factor': 100, 'n4_v1': 1, 's9_dev': 10, 's9_fresh': 20}`) confirms **`0` dev files touching fresh seeds `241–260`**, and a full `121`-file SHA-256 manifest of all fresh runs + `n4_v1.json` is archived in `audit_provenance_extract.json`.
- **`N4` Active Op-Branch `I_op = 0` Bit-Identity (`seed 101`, `per_cue = 96`, `eval_reps = 24`):** **`PASS`** — `1255/1255` op-branch calls (`total_reads = 1344`), **`0` SHA-256 diffs across all 11 mutable arrays**, exact match on `train_reward_rate` (`0.778125`), `train_acc` (`0.9`), and `test_acc` (`0.0`). Scope note: `N4` verifies zero-current equivalence and RNG isolation; nonzero op-current mouth injection is corroborated by `S1` (`op_off = 0.000` vs `coupled`/`v1_zeroed`).
- **Script & Lock SHA-256 Digests:**
  - `arbitrated_organ.py` (EXACT MATCH to `PREREG_LOCK.json`, mtime `2026-11-26T00:41:23Z`): `0a0fe77028fbaf8f064ae5fed260f64b16ac493dddda47a8ebc8fa8c49e246ad`
  - `run_experiments.py` (EXACT MATCH to `PREREG_LOCK.json`, mtime `2026-11-26T00:54:20Z`): `458dafe6504f06588fb3e580e5d00860297b0555dee02394f83d13837e166df1`
  - `lock_prereg.py` (EXACT MATCH to `PREREG_LOCK.json`, mtime `2026-11-26T00:56:07Z`): `87e52c0369335da0fd10e06cc472f55ab07bc7c99e302e7aeb9e24c3168ddf0c`
  - `dev_tune.json` (EXACT MATCH to `PREREG_LOCK.json`, mtime `2026-11-26T01:07:10Z`): `4f072a8902a9493cdac5ce0d908864d5003f7df8d690a3891a9e4330c6c223f8`
  - `generate_report.py` (**prereg locked:** `3f7051bba6967754c36b3e2d85d8d6db809d4ac6cfc247ca7922abd26302bc69`; **current audit-repaired:** `4f6e27ec6f4238d7315d7339d44efa28e5576c092c6b5fc818ba39781d3e38b4`). *R2 provenance disclosure:* The original locked `generate_report.py` (`3f7051bb...`) was overwritten in place, so no preserved on-disk `3f7051bb...` file exists for a verbatim `diff -u` or `3f7051bb`-re-run `cmp` of `results.json`; instead, every summary in `results.json` and `REPORT.md` reconciles directly against the `120` locked per-seed `runs/*.json` files.

### EP Finite-Difference Gradcheck (Positive-Reward Student / Mixed-Reward Baseline, Init + Trained `S3`)

*Label correction:* For `arbitrated_student` (`neg_scale = 0.0`), the `2` `reward = 0` trials are skipped identically (`0` write), so the gradcheck verifies exact symmetric two-phase EP on the `2` positive-reward trials only across the `14` parameter directions (with unused slot directions identically zero). For the `d393`-style baseline (`neg_scale = 1/3`), all `4` mixed-reward trials (`2` positive, `2` negative) are active.

| Configuration | Init Ideal (`β=1e-3, tol=1e-12`) All / `c`-only | Init Actual (`β=0.05, 250 steps`) All / `c`-only | Trained `S3` Fresh `241–260` Min / Mean (All & `c`-only) |
|---|---|---|---|
| **Arbitrated Student (`γ=0.5, neg_scale=0.0`, pos-reward only)** | `1.0000000000` / `1.0000000000` | `0.9999955598` / `0.9999841806` | `0.999995` / `0.999999` (`c`: `0.999989` / `0.999999`) |
| `d393`-style baseline (`γ=0.7, neg_scale=1/3`, mixed-reward) | `1.0000000000` / `1.0000000000` | `0.9999181344` / `0.9999680506` | `0.999997` / `0.999999` (`c`: `0.999992` / `0.999999`) |

---

## 3. Dev Exploration Summary (`dev_tune.json`, Seeds `101–105` ONLY — Multi-Parameter Candidates)

*Scope & R3 provenance disclosures:* Candidates below vary `3–10` settings simultaneously (not a clean `2×2` ablation). **Dev XOR sample-size caveat:** `full_local_ns00`, `student_g15_mat40_bar60`, and `student_g035_mat40_bar60` ran `XOR` on **1 dev seed only (`seed 101`, `n = 1`)**, whereas `student_boltzmouth_g05` ran `XOR` on all `5` dev seeds (`n = 5`, mean `0.236`). Selection of `student_boltzmouth_g05` drew on: (i) dev `G2` (`0.619`, `dev_tune.json`) and `5`-seed `XOR` (`0.236`); (ii) dev `S9` trigger rate `0.0049%` (`1/20,480`), **archived** in `dev_tune.json` (`sha=4f072a8902a9...`, `mtime=2026-11-26T01:07:10Z`) and `5` pre-lock `runs/s9_dev_arbitrated_student_s101..105.json` files (all `< lock`); (iii) seed-101 `k_v1` cluster probe (`τ_v1 = 0.56`, never varied in dev; script `dev_probe_router_and_kv1.py`, `sha=82bd52acc598...`, `mtime=2026-11-25T23:32:51Z < lock`, **stdout output not archived**); and (iv) an offline `30`-init real-`v1` win-distribution sweep (base script `dev_sweep_ep_fast.py`, `sha=2c64f0c7f28c...`, `mtime=2026-11-26T00:17:54Z < lock`; follow-up inline `γ=0.3–0.7` sweep reporting `24/30` = `80%` exact at `γ=0.50, wd_W=0.16` **not archived**). **Crucially, that dev offline replay (`24/30`, `80%` exact) did NOT hold up on fresh seeds (`8/20`, `40%` exact)**, and dev `101–105` pooled `G2`+`G2_perm` (`0.460` vs `0.461` baseline) already predicted parity (`student_g035_mat40_bar60` scored `0.494`; `student_g15_mat40_bar60` had `4/10` exact). One dict entry in `DEV_CANDIDATES` (`student_g15_mat40_simple`) was never run and is omitted. All `6` pre-lock dev script paths, SHAs, and UTC mtimes are archived in `audit_provenance_extract.json`.

| Dev Candidate (`101–105`, `G2`/`G2_perm` `n = 5`) | `G2` Test (Exact) | `G2_perm` Test (Exact) | Pooled `G2`+`G2_perm` (Exact) | `XOR` Test (`n` shown) | Train/Test `J_eff` |
|---|---|---|---|---|---|
| `fixed_J16_ns33` | `0.635` (`2/5`) | `0.287` (`0/5`) | `0.461` (`2/10`) | `—` | `1.60` / `1.60` |
| `fixed_J16_ns00` | `0.289` (`0/5`) | `0.299` (`1/5`) | `0.294` (`1/10`) | `—` | `1.60` / `1.60` |
| `op_coh_only_ns00` | `0.318` (`1/5`) | `0.297` (`1/5`) | `0.308` (`2/10`) | `—` | `1.42` / `1.16` |
| `full_local_ns33` | `0.415` (`1/5`) | `0.349` (`1/5`) | `0.382` (`2/10`) | `—` | `0.10` / `1.24` |
| `full_local_ns00` | `0.568` (`2/5`) | `0.243` (`1/5`) | `0.406` (`3/10`) | `0.333` (`n=1`) | `0.10` / `1.26` |
| `student_g15_mat40_bar60` | `0.522` (`2/5`) | `0.412` (`2/5`) | `0.467` (`4/10`) | `0.500` (`n=1`) | `0.09` / `1.52` |
| `student_g035_mat40_bar60` | `0.497` (`1/5`) | `0.490` (`2/5`) | `0.494` (`3/10`) | `0.493` (`n=1`) | `0.12` / `1.64` |
| `student_g04_bar52_ov10_pc8` | `0.525` (`1/5`) | `0.315` (`1/5`) | `0.420` (`2/10`) | `—` | `0.11` / `1.48` |
| `student_boltzmouth_g05` | `0.619` (`2/5`) | `0.300` (`1/5`) | `0.460` (`3/10`) | `0.236` (`n=5`) | `0.09` / `1.28` |

---

## 4. Fresh Cohort Results (`241–260`, `n = 20`, Canonical `10/6` Split)

### 4.1 Executive Arm Summary (With Exact-Solve Wilson 95% CIs & `v1`-Alone Reference)

Note: `baseline_d393_J16_g2_perm` is a **`d393`-style baseline (reimplementation, not bit-matched against a `d393` record)**. Compared to it, `arbitrated_student_*` bundles `7` active changes: `min_overlap` (`4→10`), `min_partner_count` (`3→8`), `wd_W` (`0.08→0.16`), `neg_scale` (`1/3→0.0`), local gating (`g_v1*g_coh*g_mat`), softmax mouth readout (`mouth_beta=6.0`), and `boltz_gamma` (`0.7→0.5`).

| Arm (`241–260`, `n = 20`) | Realized Train RR | Train Acc (Mean ± SD) | Held-Out Test Acc (Mean ± SD) | 95% `t`-CI | Exact `≥0.95` (95% Wilson CI) | `16/16` Grid (95% Wilson CI) | Train / Test `J_eff` | Test `I_v1` / `I_op` RMS | `S1` `v1`-Alone Test (`n=5`) |
|---|---|---|---|---|---|---|---|---|---|
| `baseline_d393_J16_g2_perm` | `0.788` | `0.896 ± 0.111` | **`0.526 ± 0.406`** | `[0.337, 0.716]` | **`8/20`** (`[0.22, 0.61]`) | `8/20` (`[0.22, 0.61]`) | `1.60` / `1.60` | `0.616` / `2.126` | `0.000` |
| `arbitrated_student_g2` | `0.808` | `0.881 ± 0.087` | **`0.513 ± 0.451`** | `[0.302, 0.724]` | **`8/20`** (`[0.22, 0.61]`) | `8/20` (`[0.22, 0.61]`) | `0.08` / `1.42` | `0.632` / `1.373` | `0.000` |
| `arbitrated_student_g2_perm` | `0.807` | `0.844 ± 0.059` | **`0.542 ± 0.430`** | `[0.341, 0.743]` | **`8/20`** (`[0.22, 0.61]`) | `9/20` (`[0.26, 0.66]`) | `0.11` / `1.40` | `0.640` / `1.354` | `0.000` |
| `arbitrated_student_xor` | `0.819` | `0.858 ± 0.086` | **`0.312 ± 0.168`** | `[0.234, 0.391]` | **`0/20`** (`[0.00, 0.16]`) | `0/20` (`[0.00, 0.16]`) | `0.10` / `1.45` | `0.643` / `1.402` | `0.000` |
| `arbitrated_student_rate_matched_null` | `0.823` | `0.272 ± 0.141` | **`0.295 ± 0.176`** | `[0.213, 0.378]` | **`0/20`** (`[0.00, 0.16]`) | `0/20` (`[0.00, 0.16]`) | `0.03` / `1.30` | `0.605` / `1.228` | `0.229` |

- **Exploratory exact-solve contrast:** Both cyclic student arms achieve `8/20` coupled `≥ 0.95` (`8/20` and `9/20` exact `16/16` grids) versus `0/20` on both `arbitrated_student_xor` and `arbitrated_student_rate_matched_null` (exploratory exact 1-sided sign/McNemar test `8` vs `0`: **`p = 0.0039`**). Against the `d393`-style baseline on `G2_perm` (`8/20` vs `8/20`), the paired `2×2` exact table is **`5` both / `3` student-only / `3` baseline-only / `9` neither** (paired 95% Newcombe CI on exact-rate difference **`[-0.22, +0.22]`**; effects up to about `±0.22` cannot be excluded).
- **Seed-block heterogeneity warning (`n = 20`, S1):** Exact solves by seed half — `arbitrated_student_g2` shows **no split**: `241–250` **`4/10`** (`mean 0.500`) vs `251–260` **`4/10`** (`0.526`). By contrast, `G2_perm` splits across halves: `241–250` student **`1/10`** (`0.367`), baseline **`2/10`** (`0.372`) vs `251–260` student **`7/10`** (`0.717`), baseline **`6/10`** (`0.681`). Because cross-process determinism holds on the student arm (`10/10` `S9` pre-stream `G2` scores match `arbitrated_student_g2` factor runs identically, including seeds `248–249` run in separate processes; no `baseline_d393_J16_g2` factor arm exists), this reflects **world- or rule-specific variation or chance (process artifacts excluded)**.

### 4.2 Paired Wilcoxon, Exact Sign Test, Unpaired Mann–Whitney & Holm–Bonferroni (`m = 8`)

| Comparison | Mean Diff (95% `t`-CI) | Pos/Neg/Tie | Wilcoxon Raw `p` | Holm-Adjusted `p` | Exact Sign `p` | Unpaired Mann–Whitney Rank-Biserial `r` (on paired data, `p`) |
|---|---|---|---|---|---|---|
| arbitrated_student_g2_perm > baseline_d393_J16_g2_perm (E3) | `+0.0156` (`[-0.191, +0.222]`) | `8/7/5` | `0.3665` | **`0.7330`** | `0.5000` | `-0.013` (`0.5334`) |
| arbitrated_student_g2 vs arbitrated_student_g2_perm (E4, S_4) | `-0.0288` (`[-0.296, +0.238]`) | `7/7/6` | `0.7294` | **`0.7330`** | `1.0000` | `-0.065` (`0.7249`) |
| arbitrated_student_g2 > arbitrated_student_xor (E5) | `+0.2010` (`[-0.028, +0.430]`) | `10/8/2` | `0.0404` | **`0.1374`** | `0.4073` | `+0.140` (`0.2251`) |
| arbitrated_student_g2_perm > arbitrated_student_xor (E5) | `+0.2299` (`[+0.056, +0.404]`) | `11/6/3` | `0.0100` | **`0.0598`** | `0.1662` | `+0.203` (`0.1357`) |
| arbitrated_student_g2 > arbitrated_student_rate_matched_null (E6) | `+0.2177` (`[+0.015, +0.421]`) | `11/7/2` | `0.0275` | **`0.1374`** | `0.2403` | `+0.152` (`0.2060`) |
| arbitrated_student_g2_perm > arbitrated_student_rate_matched_null (E6) | `+0.2465` (`[+0.048, +0.446]`) | `11/7/2` | `0.0276` | **`0.1374`** | `0.2403` | `+0.233` (`0.1034`) |
| arbitrated_student_g2 > U_ops random perm ablation | `+0.3052` (`[+0.097, +0.514]`) | `13/5/2` | `0.0069` | **`0.0481`** | `0.0481` | `+0.310` (`0.0448`) |
| arbitrated_student_g2_perm > U_ops random perm ablation | `+0.3156` (`[+0.126, +0.506]`) | `12/2/6` | `0.0026` | **`0.0204`** | `0.0065` | `+0.375` (`0.0199`) |

### 4.3 Clean Pickled-Copy `S1` Counterfactuals (Fresh Seeds `241–245`, `n = 5`)

Each counterfactual (`coupled`, `op_off_true_v1`, `v1_zeroed_true_op`) evaluated on an independent `pickle.loads(pickle.dumps(org))` copy (zero state drift). **`v1` alone (`op_off`) scores `0.000` on held-out cues in `20/20` rule-arm counterfactuals.** Note that arbitration only scales `I_op` and never reduces `I_v1`, so on `G2_perm` zeroing `v1` scores `0.386` vs `0.335` coupled (and `mouth_beta=6.0` caps `|I_op| <= J_eff`, yielding test `I_op/I_v1 ≈ 2.1` for student vs `3.45` for baseline).

| Arm (`241–245`, `n = 5`) | Train (`coupled` / `op_off` / `v1_zeroed`) | Test (`coupled` / `op_off` / `v1_zeroed`) |
|---|---|---|
| `baseline_d393_J16_g2_perm` | `0.907` / `0.883` / `0.865` | **`0.494`** / `0.000` / `0.489` |
| `arbitrated_student_g2` | `0.896` / `0.870` / `0.454` | **`0.633`** / `0.000` / `0.633` |
| `arbitrated_student_g2_perm` | `0.804` / `0.764` / `0.402` | **`0.335`** / `0.000` / `0.386` |
| `arbitrated_student_xor` | `0.790` / `0.777` / `0.407` | **`0.315`** / `0.000` / `0.333` |
| `arbitrated_student_rate_matched_null` | `0.271` / `0.270` / `0.252` | **`0.293`** / `0.229` / `0.276` |

### 4.4 `U_ops` Slot-Permutation Ablations & Bijective `Z_4` Grid Classification (`241–260`)

| Arm (`241–260`, `n = 20`) | Coupled Test Acc | `U_ops` Random Perm | `U_ops` Derangement | Bijective `Z_4`-Additive (any `π`) | Exact Rule Match (`16/16`) |
|---|---|---|---|---|---|
| `baseline_d393_J16_g2_perm` | `0.526` | `—` | `—` | `8/20` | `8/20` |
| `arbitrated_student_g2` | `0.513` | `0.208` | `0.082` | `8/20` | `8/20` |
| `arbitrated_student_g2_perm` | `0.542` | `0.226` | `0.053` | `9/20` | `9/20` |
| `arbitrated_student_xor` | `0.312` | `—` | `—` | `0/20` | `0/20` |
| `arbitrated_student_rate_matched_null` | `0.295` | `—` | `—` | `0/20` | `0/20` |

### 4.5 Per-Seed Readout-Phase Order Cross-Tabulation (`init_class × final_class × exact_solve`, S3)

Unconstrained unit-circle phases `c_0..c_3` have no barrier preventing crossings; cyclic order is not an invariant of these dynamics. Across both student cyclic arms (**`40` runs over `20` initializations**, since initial phase orders are identical across arms per seed), **`10/15`** runs starting in the target cyclic order crossed *out* of it, while **`14/25`** runs starting outside crossed *into* it (`P(exact | start_wrong) = 11/25 = 44.0%` vs `P(exact | start_right) = 5/15 = 33.3%`). Sharpening by final order across all `60` cyclic runs: **`0/30`** runs ending in a wrong cyclic order solved exactly, versus **`24/30`** coupled `≥ 0.95` (**`25/30`** exact `16/16` grid) among runs ending in the right order (`0/21` vs `16/19` coupled / `17/19` grid in the `40` student runs). Final order is roughly independent of initial order, so the failure basin corresponds to settling in a wrong cyclic order (partly structural, because the right cyclic order is required for an exact `Z_4` grid), while what selects that order remains **open**.

| Arm (`241–260`, `n = 20`) | Target Order | Started Right → Ended Right / Wrong | Started Wrong → Ended Right / Wrong | Exact `≥0.95` (`start_right` / `start_wrong`) | Exact `16/16` (`end_wrong` / `end_right`) |
|---|---|---|---|---|---|
| `baseline_d393_J16_g2_perm` | `[0, 2, 1, 3]` | `4/7` / `3/7` | `7/13` / `6/13` | `3/7` / `5/13` | `0/9` / `8/11` |
| `arbitrated_student_g2` | `[0, 1, 2, 3]` | `3/8` / `5/8` | `6/12` / `6/12` | `3/8` / `5/12` | `0/11` / `8/9` |
| `arbitrated_student_g2_perm` | `[0, 2, 1, 3]` | `2/7` / `5/7` | `8/13` / `5/13` | `2/7` / `6/13` | `0/10` / `9/10` |

---

## 5. `S9` 256-Cue Random Stream (320-Slot Cap) & Exploratory Post-Adversarial `G2` (Fresh Seeds `241–250`, `n = 10`)

**Protocol-deviation & mechanism disclosures:** (i) `expand_max_slots(320)` capped the half-key banks at `320` slots despite prereg wording `"uncapped"`, and **`19/20`** standard runs (`9/10` baseline, `10/10` student) saturated at `320` slots (`s = -1` thereafter). (ii) The `85.5×` trigger drop (`8` vs `684`, lower on `10/10` seeds) is a **router selectivity** effect (not arbitration; standard stream executes `0` EP updates). Every logged trigger had masked overlap `≥ 15` (student `18–21`, baseline `15–21`), so `min_overlap = 10` never bound; `min_partner_count 3→8` is the likely driver (unisolated) against `16` reps/cue (`2×` threshold). (iii) `0/8` stream flips is guaranteed **by construction** (`pos_ep = 0 ⇒ g_mat = 0 ⇒ J_eff = 0 ⇒ I_op = 0`, where `N4` ensures bit-identity; `0/8` alone bounds flip rate `< 36.9%` two-sided 95% Clopper–Pearson; mixed orig+new and Set-A routes are grouped in `"new"`, and `paired_clean_pickle_mouth_flip` does not assert `factored == True`). (iv) **Set-A retention was NOT tested** (`run_256_stream` never ran `v1.respond`/`learn_from_reward`, `0/1440` Set-A cues routed to op in either arm, and baseline matched `1.000` / `0` flips). (v) The `E7` code evaluated trigger-rate dominance only.

| Arm (`241–250`, `n = 10`, `cap=320`) | `256`-Cue Triggers (`both-G2` / `other`) | Trigger Rate | Stream Flips (`J_eff=0` by design for student) | Cap Saturated (`std`) | Set-A Post (`vacuous: 0 routes`, `coupled` / `op_off`) | `G2` Pre / Post-Std | **Exploratory:** `G2` Post-Adv (`p=0.25`) | Adv Triggers / Flips |
|---|---|---|---|---|---|---|---|---|
| `baseline_d393_J16` | `684` (`0` / `684`) | **`1.6699%`** | `288/400` (`72.0%`) | `9/10` | `1.000` / `1.000` (`0` flips) | `0.495` / `0.499` | **`0.143`** | `684` / `276/400` |
| `arbitrated_student` | `8` (`0` / `8`) | **`0.0195%`** | `0/8` (`0.0%`) | `10/10` | `1.000` / `1.000` (`0` flips) | `0.500` / `0.500` | **`0.493`** | `8` / `0/8` |

### 5.1 Exploratory Per-Seed Post-Adversarial `G2` Accuracy (`241–250`, Confounded by Trigger Count & `neg_scale`)

| Seed | `d393`-style `G2` Pre → Post-Adv (`adv_trigs`) | `arbitrated_student` `G2` Pre → Post-Adv (`adv_trigs`, `adv_J_eff`) |
|---|---|---|
| `241` | `0.549` → **`0.229`** (`58`) | `1.000` → **`1.000`** (`2`, `J=0.020`) |
| `242` | `1.000` → **`0.333`** (`83`) | `0.167` → **`0.167`** (`0`, `J=—`) |
| `243` | `0.160` → **`0.000`** (`85`) | `1.000` → **`1.000`** (`2`, `J=0.000`) |
| `244` | `0.583` → **`0.208`** (`98`) | `0.000` → **`0.000`** (`0`, `J=—`) |
| `245` | `1.000` → **`0.014`** (`49`) | `1.000` → **`0.931`** (`4`, `J=0.001`) |
| `246` | `0.021` → **`0.000`** (`50`) | `1.000` → **`1.000`** (`0`, `J=—`) |
| `247` | `0.854` → **`0.000`** (`75`) | `0.167` → **`0.167`** (`0`, `J=—`) |
| `248` | `0.451` → **`0.354`** (`51`) | `0.000` → **`0.000`** (`0`, `J=—`) |
| `249` | `0.167` → **`0.111`** (`66`) | `0.500` → **`0.500`** (`0`, `J=—`) |
| `250` | `0.167` → **`0.181`** (`69`) | `0.167` → **`0.167`** (`0`, `J=—`) |

---

## 6. Per-Seed Fresh Held-Out Accuracy & Readout-Phase Geometry (`241–260`)

| Seed | `baseline_d393_J16_g2_perm` (`acc`, `init→final`, `mg°`) | `arbitrated_student_g2` (`acc`, `init→final`, `mg°`) | `arbitrated_student_g2_perm` (`acc`, `init→final`, `mg°`) | `arbitrated_student_xor` (`acc`) | `arbitrated_student_rate_matched_null` (`acc`) |
|---|---|---|---|---|---|
| `241` | `1.000*` `[0, 2, 1, 3]→[0, 2, 1, 3]` `89°` | `1.000*` `[0, 2, 1, 3]→[0, 1, 2, 3]` `87°` | `0.167` `[0, 2, 1, 3]→[0, 1, 3, 2]` `2°` | `0.167` | `0.333` |
| `242` | `0.056` `[0, 1, 2, 3]→[0, 2, 1, 3]` `36°` | `0.167` `[0, 1, 2, 3]→[0, 1, 3, 2]` `66°` | `0.167` `[0, 1, 2, 3]→[0, 1, 3, 2]` `75°` | `0.285` | `0.264` |
| `243` | `0.174` `[0, 2, 1, 3]→[0, 1, 2, 3]` `7°` | `1.000*` `[0, 2, 1, 3]→[0, 1, 2, 3]` `73°` | `0.333` `[0, 2, 1, 3]→[0, 1, 3, 2]` `42°` | `0.458` | `0.167` |
| `244` | `0.243` `[0, 1, 2, 3]→[0, 1, 2, 3]` `56°` | `0.000` `[0, 1, 2, 3]→[0, 2, 1, 3]` `55°` | `0.083` `[0, 1, 2, 3]→[0, 1, 3, 2]` `78°` | `0.167` | `0.368` |
| `245` | `1.000*` `[0, 1, 2, 3]→[0, 2, 1, 3]` `70°` | `1.000*` `[0, 1, 2, 3]→[0, 1, 2, 3]` `72°` | `0.924*` `[0, 1, 2, 3]→[0, 2, 1, 3]` `44°` | `0.500` | `0.333` |
| `246` | `0.167` `[0, 1, 2, 3]→[0, 1, 2, 3]` `13°` | `1.000*` `[0, 1, 2, 3]→[0, 1, 2, 3]` `62°` | `0.333` `[0, 1, 2, 3]→[0, 2, 1, 3]` `72°` | `0.000` | `0.667` |
| `247` | `0.167` `[0, 1, 3, 2]→[0, 1, 2, 3]` `64°` | `0.167` `[0, 1, 3, 2]→[0, 2, 1, 3]` `40°` | `0.333` `[0, 1, 3, 2]→[0, 1, 2, 3]` `45°` | `0.333` | `0.264` |
| `248` | `0.333` `[0, 1, 3, 2]→[0, 1, 2, 3]` `17°` | `0.000` `[0, 1, 3, 2]→[0, 2, 1, 3]` `57°` | `0.000` `[0, 1, 3, 2]→[0, 1, 2, 3]` `28°` | `0.000` | `0.167` |
| `249` | `0.417` `[0, 2, 1, 3]→[0, 1, 2, 3]` `10°` | `0.500` `[0, 2, 1, 3]→[0, 2, 1, 3]` `62°` | `0.333` `[0, 2, 1, 3]→[0, 1, 2, 3]` `66°` | `0.167` | `0.333` |
| `250` | `0.167` `[0, 1, 2, 3]→[0, 1, 3, 2]` `52°` | `0.167` `[0, 1, 2, 3]→[0, 2, 1, 3]` `60°` | `1.000*` `[0, 1, 2, 3]→[0, 2, 1, 3]` `67°` | `0.500` | `0.715` |
| `251` | `0.403` `[0, 1, 2, 3]→[0, 1, 2, 3]` `56°` | `0.111` `[0, 1, 2, 3]→[0, 1, 3, 2]` `59°` | `1.000*` `[0, 1, 2, 3]→[0, 2, 1, 3]` `74°` | `0.500` | `0.368` |
| `252` | `1.000*` `[0, 2, 1, 3]→[0, 2, 1, 3]` `75°` | `1.000*` `[0, 2, 1, 3]→[0, 1, 2, 3]` `74°` | `1.000*` `[0, 2, 1, 3]→[0, 2, 1, 3]` `74°` | `0.333` | `0.333` |
| `253` | `1.000*` `[0, 1, 2, 3]→[0, 2, 1, 3]` `81°` | `0.000` `[0, 1, 2, 3]→[0, 1, 3, 2]` `88°` | `1.000*` `[0, 1, 2, 3]→[0, 2, 1, 3]` `72°` | `0.333` | `0.000` |
| `254` | `0.167` `[0, 1, 3, 2]→[0, 2, 1, 3]` `56°` | `1.000*` `[0, 1, 3, 2]→[0, 1, 2, 3]` `61°` | `1.000*` `[0, 1, 3, 2]→[0, 2, 1, 3]` `56°` | `0.500` | `0.354` |
| `255` | `0.000` `[0, 2, 1, 3]→[0, 1, 3, 2]` `83°` | `0.000` `[0, 2, 1, 3]→[0, 1, 3, 2]` `37°` | `0.000` `[0, 2, 1, 3]→[0, 1, 3, 2]` `79°` | `0.500` | `0.000` |
| `256` | `0.264` `[0, 2, 1, 3]→[0, 2, 1, 3]` `50°` | `0.333` `[0, 2, 1, 3]→[0, 2, 1, 3]` `66°` | `0.167` `[0, 2, 1, 3]→[0, 1, 2, 3]` `53°` | `0.333` | `0.271` |
| `257` | `1.000*` `[0, 1, 2, 3]→[0, 2, 1, 3]` `67°` | `1.000*` `[0, 1, 2, 3]→[0, 1, 2, 3]` `77°` | `0.000` `[0, 1, 2, 3]→[0, 1, 2, 3]` `68°` | `0.167` | `0.167` |
| `258` | `1.000*` `[0, 2, 1, 3]→[0, 2, 1, 3]` `52°` | `0.819` `[0, 2, 1, 3]→[0, 1, 2, 3]` `46°` | `1.000*` `[0, 2, 1, 3]→[0, 2, 1, 3]` `58°` | `0.500` | `0.333` |
| `259` | `0.972*` `[0, 1, 3, 2]→[0, 2, 1, 3]` `35°` | `1.000*` `[0, 1, 3, 2]→[0, 1, 2, 3]` `34°` | `1.000*` `[0, 1, 3, 2]→[0, 2, 1, 3]` `45°` | `0.167` | `0.333` |
| `260` | `1.000*` `[0, 1, 3, 2]→[0, 2, 1, 3]` `81°` | `0.000` `[0, 1, 3, 2]→[0, 2, 1, 3]` `65°` | `1.000*` `[0, 1, 3, 2]→[0, 2, 1, 3]` `83°` | `0.333` | `0.139` |

*Asterisk (`*`) marks an exact `16/16` op action grid (`exact_rule_match`); full per-seed grid categories for all `100` runs are archived in `audit_provenance_extract.json`.*
