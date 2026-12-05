# `d402_mute_home_partB` — Confirmatory Study of the `unit0_phasor` Bell-Readout Law

**Confirmatory Verdict:** **`PASS`** (Zero defects, zero inferiorities, zero inconclusives; primary Cohort 1 `n = 8` + Cohort 2 Fresh Gate `n = 16`, zero replacements, zero extensions).

---

## 1. Geometric Problem & Physical Law

In the Resonant Organism's two-unit register homes ($w = (w_0, w_1) \in \mathbb{C}^2 \setminus \{0\}$), the baseline `SoftCeilingBank` bell-readout law (`monopole`) drives the slow bank from the complex sum $w_0 + w_1$. Phase-equivariant continuous readouts on the unit sphere $S^3 \subset \mathbb{C}^2$ correspond to continuous sections of the degree-1 Hopf line bundle over $S^2$ (via the Hopf fibration $S^3 \to S^2$). Because this line bundle has Chern number $1$, every continuous $U(1)$-equivariant section must vanish on at least one Hopf fiber (generically on finitely many fibers, each a circle of codimension 2 in $S^3$, or complex line in $\mathbb{C}^2$). For `monopole`, that zero fiber is the anti-phase diagonal $\{w_0 = -w_1\}$: when two units in a carved home lock near relative phase $|\delta - \pi| \le 0.064\text{ rad}$, their monopole sum cancels and the slow bell collapses.

The candidate law `unit0_phasor` replaces the monopole sum with the phase-preserving single-unit phasor scaled by home amplitude, $r_\text{home} \cdot (w_0 / |w_0|)$ (with zero regularized at $w_0 = 0$ and exact radial magnitude $|w_0|$ logged live as $r_0$). Because `unit0_phasor` is discontinuous on the Hopf fiber $\{w_0 = 0\}$ (a circle in $S^3$, complex line in $\mathbb{C}^2$), it escapes the continuous-section obstruction on the anti-phase diagonal $\{w_0 = -w_1\}$ by relocating its topological defect to $\{w_0 = 0\}$. Our working physical hypothesis — evaluated descriptively via live $r_0$ telemetry below — is that lit Stuart-Landau register equilibria remain bounded away from $\{w_0 = 0\}$. The phase-discarding law `power_ceiling` removes the topological defect altogether by discarding complex phase and serves as the same-home upper-envelope physical normalizer in isolated probes.

This preregistered confirmatory study tests whether `unit0_phasor` removes anti-phase slow-bell collapse on fresh seeds while preserving non-inferiority on 32-back sequence recall, filler isolation, and Fresh Gate behavior, without triggering safety deterioration in read hygiene or shifting the non-band slow-bell scale.

---

## 2. Provenance, Blinding & Execution Record

| Field | Recorded Value (Source) |
|---|---|
| Preregistration ID | `mute_home_partB_unit0_phasor_v4_locked` (`PREREG_LOCK.json`) |
| Parent commit | `7f5b28658` (`git` at `2026-11-26T10:53:06Z`) |
| Single lock commit (`LOCK_SHA`) | `12e1fb544f565b57dac39b457bf78bc2e23fc0e2` (`git` at `2026-11-26T15:58:50Z`) |
| Stage 3 blinded exposure commit (`DESCENDANT_ALLOWLIST`: `LEDGER.md` + `exposure_only.json` only) | `9b0dee9b0f6677022298f11a5af4a6cfa009dfcc` (`git` at `2026-11-28T04:25:04Z`) |
| `PREREG_LOCK.json` SHA-256 | `df80bdea34385140fc507e4b071b08cf4d4cef0a05fbed62d4008fbd57e75f46` (verified against `12e1fb544`) |
| `exposure_only.json` SHA-256 | `8849aa9e2b015fd185bb872a7caa828b84cd9177dda14a4580cb090004506877` (verified against `9b0dee9b0`) |
| `stage2_gate_confirmatory.json` SHA-256 / APFS `birthtime` & `mtime` | `20a6ba9a5c104b45c04219649b27b1e99c583a84ecab66505919daaca810585b` / `2026-11-26T19:10:35Z` (birth & mtime identical) |
| `final_confirmatory_verdict.json` SHA-256 | `a7f019043c8c41ea9ff7064816bc549b33c9919020529001598f8225421153ca` |
| Pre-lock `joint_oc_decide.json` SHA-256 | `87c4ff7eb80a3e0eb98dbf98276d9055cfac300fefa462afe16854295fc84fb0` (verified against `12e1fb544`) |
| Recorded runtime stack (verified identical across all 80 runs) | `resolved_kernel=exact`, `sparse=False`, `noise_thread=False`, `optimize=0`, `HISTORY_VOCAB=16` (C1), `numpy=2.3.5`, `numba=0.64.0`, `llvmlite=0.46.0`, `machine=arm64` *(single-threaded BLAS/Numba env vars enforced by launcher, not serialized in run JSONs)* |
| Stage 2 Fresh Gate (`2601–2616`, `n = 16`, `16` seeds × 2 arms × (life + controls) = `64` runs) | `2026-11-26T16:01:36Z` to `2026-11-26T19:10:30Z` (`3.13` summed in-process elapsed hours; `3.14` summed per-run wall-clock hours) |
| Stage 3 Cohort 1 runs (`2801–2808`, `n = 8`, `16` full `d = 32, P = 256` lives + read-certs) | `2026-11-27T00:07:48Z` to `2026-11-28T04:24:12Z` (`108.19` summed in-process elapsed hours; `112.80` summed per-run wall-clock hours) |
| Pure law-trace & `E9` identical-arms checks | **100% pure** (`25,627,749` C1 calls incl. read-cert; `1,381,761` C2 calls); `E9` identical arms: `0/8` (C1), `0/16` (C2) |
| Pre-lock joint OC (`n_mc = 4,000`, `M2` min Gate rung margin = `4.23` pooled SDs) | `P(PASS; equiv) = 0.9708 ± 0.0027`, `P(FAIL; Δ=0) = 0.0293 ± 0.0027`, max boundary `P(PASS; Δ=-m) = 0.0500 ± 0.0034` *(Monte Carlo SEs; see `T4` below)* |
| External binary/scratch evidence hashed (`external_evidence_extracted.json`) | **`172`** files (all 16 `.final.pkl`, 16 `.trace.npz`, 16 `.r0.npz`, all original raw JSONs & manifests); extractor script `extract_external_evidence.py` SHA-256 `8a7c160416f0ffa4d938a4a263935219ad83500637272029fcd9b307926ab02b` |

> **Pre-lock OC `T4` assumption:** In the pre-lock joint OC simulation, candidate-body null rates for CL-all, CL-ctx, and S8 are assumed from archived monopole-trained bodies unless the optional pre-lock full-scale dev life R13(b) (seed 1303 at P=256) is run. **Applicability note:** Because `R13(b)` ran after the lock and did not feed the pre-lock simulation, `T4`'s assumption that candidate-body null rates come from monopole-trained bodies applies in full.

**Blinding sequence consistent with manifests and git history:** Stage 2 Fresh Gate (`2601–2616`) finished at `2026-11-26T19:10:30Z` and created `stage2_gate_confirmatory.json` (APFS `birthtime` & `mtime` `2026-11-26T19:10:35Z`, `GATE_PASS_PROCEED_TO_COHORT1`) `4h 57m` before Cohort 1 primary (`2801–2808`) launched at `2026-11-27T00:07:48Z` from an isolated detached worktree pinned to `12e1fb544`. Stage 3 `--exposure-only` evaluated monopole open-loop exposure strictly without computing `unit0_phasor` efficacy, found `exposure_met = True` (`9` monopole band homes across `5` lives, `7` collapsed `< 0.65`, exceeding `>= 4 / >= 3 / >= 2`), and committed `exposure_only.json` + its SHA-256 in `LEDGER.md` (`9b0dee9b0`) prior to unblinding Stage 4. *(Artifact-level limitation: static files cannot cryptographically prove no human inspected raw Cohort 1 JSONs before `9b0dee9b0`, nor did `stage2_gate_confirmatory.json` embed an internal UTC timestamp; however, `exposure_met = True` with `0` baseline-invalid seeds left zero branching, replacement, or extension choices open.)*

### 2.1 Logged Operational Deviations, Exact Commands & Commit Durability (`P1–P7`, `H8`)

1. **Cohort 1 output directory (`P1`):** Cohort 1 executed in `/Users/parzival/workspace/foundation-scratch/mute_home_partb_cohort1/` rather than the locked path `mute_home_partb_runs/cohort1_d32` in `PREREG_LOCK.json` (kept isolated from Stage 2; `find /Users/parzival/workspace/foundation-scratch -name 'C1_d32_28*' -not -path '*/mute_home_partb_cohort1/*'` returned empty, confirming no second Cohort 1 run exists under the locked path). Cohort 2 paths match the lock verbatim.
2. **Stage 2 verdict filename & timestamp (`P2`):** Saved as `stage2_gate_confirmatory.json` rather than the locked filename `stage2_gate_verdict.json`; JSON has no embedded UTC field, while APFS `birthtime` and `mtime` are both `2026-11-26T19:10:35Z` (`4h 57m` before Cohort 1 launched).
3. **Exploratory 3rd Gate arm omitted (`P3`):** `PREREG_LOCK.json` Stage 2 listed `~4.2 CPU-h across 3 arms`; only the 2 confirmatory arms (`monopole` and `unit0_phasor`, `64` runs, `3.13` summed in-process elapsed hours) ran (`exploratory_power_ceiling: null`). The omitted arm was exploratory and does not enter `decide()`.
4. **Post-lock timing of optional dev `R13(b)` seed `1303` (`P4`):** `PREREG_LOCK.json` listed `R13(b)` as an optional *pre-lock* dev check (with no stop/go gate). In execution, `LOCK_SHA = 12e1fb544` (freezing `R3` and `T1`) was committed at `2026-11-26T15:58:50Z`, and `R13(b)` launched **after** the lock at `2026-11-26T16:01:43Z` (`manifest.jsonl` `git_head: 12e1fb544`), finishing at `2026-11-26T22:59:41Z` (`1h 08m` before Cohort 1 launched). The artifacts show `R13(b)` launched after the lock and no earlier `R13(b)` run is recorded. Its end-of-run `runtime_record.git_head = c51950498` reflects concurrent Wave 4 commits (`d403–d406` & Lean 4, `2026-11-26T22:43:15Z`) advancing `W2` while `R13(b)` ran (`git merge-base --is-ancestor 12e1fb544 c51950498` passes and `git diff --stat 12e1fb544 c51950498` across `organism/` runtime, `d1213_law`, `d1215_homeostasis`, and `d402_mute_home_partB` is empty).
5. **Post-results band-level `r0` extraction (`H8`):** Although `T2` called for life/band `r0` reporting and locked `analyze_partb.py` computes `live_r0_by_home` internally, it serialized only `r0_life_stats` into `final_confirmatory_verdict.json`. Band-level `r0` statistics (plus signed per-life `S8`, raw all-homes `S8`, and `pos==0` win counts) were therefore extracted post-results by `extract_external_evidence.py` (outside the locked analyzer) from the hashed `.r0.npz`/`.trace.npz`/`.final.pkl` binaries and are labeled descriptive/post-results throughout.
6. **Commit durability & reproduction (`P5`):** Stage 3 commit `9b0dee9b0` currently lives on detached HEAD in `/Users/parzival/workspace/foundation-d402-lock`. Both `12e1fb544` and `9b0dee9b0` must be tagged and pushed immediately, and `9b0dee9b0` integrated into `W2` by `--no-ff` merge (never rebase/cherry-pick) so commit hashes remain intact. Because subsequent post-results commits sit outside `DESCENDANT_ALLOWLIST`, re-running locked `analyze_partb.py` in confirmatory mode requires checking out `9b0dee9b0` (and `analyze_partb.py` uses non-recursive `os.listdir`, so the staging subdir inside Cohort 1 does not affect Stage 4 reproduction).
7. **Bundle location & evidence binding (`P7`/`G5`):** Staging bundle path: `/Users/parzival/workspace/foundation-scratch/mute_home_partb_cohort1/promotion_bundle/`. `generate_report.py` runs over lightweight copied JSONs whose SHA-256s are cross-verified against the original scratch files and locked git blobs at `12e1fb544`/`9b0dee9b0`; all `172` external files are pinned in `external_evidence_extracted.json` via `extract_external_evidence.py`.
8. **Exact command lines (`P6`):**
   - Stage 2: `(cwd: /Users/parzival/workspace/foundation-lean-integrate2) python3 experiments/lm_core/organism/studies/d402_mute_home_partB/analyze_partb.py --gate-only --cohort2-dir /Users/parzival/workspace/foundation-scratch/mute_home_partb_runs/cohort2_gate --lock-commit 12e1fb544f565b57dac39b457bf78bc2e23fc0e2 --out /Users/parzival/workspace/foundation-scratch/mute_home_partb_runs/stage2_gate_confirmatory.json`
   - Stage 3: `python3 /Users/parzival/workspace/foundation-d402-lock/experiments/lm_core/organism/studies/d402_mute_home_partB/analyze_partb.py --cohort1-dir /Users/parzival/workspace/foundation-scratch/mute_home_partb_cohort1 --exposure-only --lock-commit 12e1fb544f565b57dac39b457bf78bc2e23fc0e2 --out /Users/parzival/workspace/foundation-d402-lock/experiments/lm_core/organism/studies/d402_mute_home_partB/exposure_only.json` *(operator attestation to be recorded in `LEDGER.md`: `analyze_partb.py` ran once on Cohort 1 prior to `9b0dee9b0` — this single `--exposure-only` call)*
   - Stage 4: `python3 /Users/parzival/workspace/foundation-d402-lock/experiments/lm_core/organism/studies/d402_mute_home_partB/analyze_partb.py --cohort1-dir /Users/parzival/workspace/foundation-scratch/mute_home_partb_cohort1 --cohort2-dir /Users/parzival/workspace/foundation-scratch/mute_home_partb_runs/cohort2_gate --exposure-json /Users/parzival/workspace/foundation-d402-lock/experiments/lm_core/organism/studies/d402_mute_home_partB/exposure_only.json --exposure-sha256 8849aa9e2b015fd185bb872a7caa828b84cd9177dda14a4580cb090004506877 --lock-commit 12e1fb544f565b57dac39b457bf78bc2e23fc0e2 --out /Users/parzival/workspace/foundation-scratch/mute_home_partb_cohort1/final_confirmatory_verdict.json`
   - Post-results external extract: `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR=/Users/parzival/workspace/foundation-scratch/mute_home_partb_cohort1/.numba_cache_w0 python3 /Users/parzival/workspace/foundation-scratch/mute_home_partb_cohort1/promotion_bundle/extract_external_evidence.py`

---

## 3. Confirmatory Primary, Guard & Safety Results (`B1`–`B4`, `S8`)

### 3.1 Physical Mute-Home Rescue (`B1(i)`) and Guards / Descriptive Diagnostics (`B1(ii)`, `S8`)

- **`B1(i-OL)` — Open-loop swap on monopole-trained bodies (`k = 9` near-$\pi$ band homes across `5` lives):**
  - Under **`monopole`**: **`7 / 9` (`77.8%`) collapsed below `0.65`** of same-home `power_ceiling` (range `0.0818`–`0.8621`).
  - Under **`unit0_phasor`**: **no collapse in `9/9` tested homes (including all `7` that collapsed under `monopole`)** (`0/9` failures; range **`0.8556`–`0.9988`**).
  - Exact Clopper-Pearson 95% upper bounds on failure probability: home-level one-sided **`0.2831`** (two-sided `0.3363`); life-level one-sided (`0/5` lives) **`0.4507`**.
- **`B1(i-CL-all)` — Isolated probes on candidate-trained bodies, all roles (`k' = 11` near-$\pi$ band homes across `6` lives):**
  - **No collapse in `11/11` tested homes** (`0/11` failures; range **`0.9183`–`1.0272`** of same-home `power_ceiling`).
  - Exact Clopper-Pearson 95% upper bounds: home-level one-sided **`0.2384`** (two-sided `0.2849`); life-level one-sided (`0/6` lives) **`0.3930`**.
  - *Clustering & non-independence caveat (`H6`):* Homes are clustered within lives (up to `4` of `9` OL homes occur in seed `2803`), and `B1(i-OL)` and `B1(i-CL-all)` share `5` `(seed, home)` pairs (`2801/88, 2803/67, 2803/123, 2807/116, 2808/19`), so they are not independent replications and must not be pooled into `k = 20`.
  - *Physical interpretation note:* Because `unit0_phasor` has instantaneous modulus $r_\text{home}$ matching `power_ceiling` whenever $w_0 \ne 0$, `unit0 / power` can differ from `1` only via the slow bell's response to phase motion. `B1(i)` therefore confirms designed physical behavior and slow-bell phase insensitivity (`>= 0.8556`); the primary empirical tests of downstream organism integrity are `B2`–`B4`, `S8`, and the read-hygiene safety check.
- **`B1(i-CL-ctx)` — Live closed-loop `pos==0` band context homes (`m = 2`, defect guard PASSED, confirmatory claim WITHHELD):**
  - *Exact code definitions (`analyze_partb.py` lines 653–664, 712–726, `H9`):* `slow_mean` is `org.substrate.amp_mean.reshape(nb, R)[-1][h]` (end-of-life running mean amplitude `amp_mean` of the slowest bank for register `h`); `nonband_ctx_slow_median` is the median of `slow_mean` over carved non-band `pos==0` context homes in that life; `read_share` is the mean squared bank reading energy `(train_rd ** 2).reshape(N, nb, R).sum(axis=1)` over training target trials matching `modal_pos0_cue`; `slow_rel = slow_mean / nonband_ctx_slow_median` and `read_rel = read_share / nonband_ctx_read_median`. (`pos==0` win counts below are post-results descriptive extracts via `extract_external_evidence.py`.)
  - `seed 2807`, `home 116` (`modal_pos0_cue = 2`, `pos==0` wins = `512` `>= 16`, `abs(δ − π) = 0.026643 rad`): `slow_rel = 0.9549` (`5.1895 / 5.4348`), `read_rel = 1.0193`.
  - `seed 2808`, `home 19` (`modal_pos0_cue = 5`, `pos==0` wins = `512` `>= 16`, `abs(δ − π) = 0.008168 rad`): `slow_rel = 1.2316` (`5.6771 / 4.6095`), `read_rel = 0.9847`.
  - **Defect guard vs. claim scope:** Passed as a defect guard (`0/2` failures), but because `m = 2 < 3`, live closed-loop context rescue is **withheld** as a confirmatory claim and reported descriptively only.
- **`B1(ii)` (Descriptive `T2` diagnostic) — Live $r_0 = |w_0|$ telemetry (`8` candidate lives, `1,081,235` life lit rows; `11` band homes, `18,768` band lit rows):**
  - Life-level (from locked `analyze_partb.py`): `r0_p05` spans `0.48427`–`0.48444`, `r0_min` spans `0.39723`–`0.45746`, and no lit row had `r0 < 0.25` (`frac_lt_025 = 0.000000` on all `8` lives).
  - Band-home level *(post-results descriptive extract computed outside the lock via `extract_external_evidence.py`; full table in §4.2)*: `r0_p05` spans `0.47885`–`0.48637`, `r0_min` spans `0.46363`–`0.47640`, and no band-home lit row had `r0 < 0.25` (`frac_lt_025 = 0.000000` on all `11/11` band homes).
- **`B1(iii) / S8` (Defect guard) — Non-band `pos==0` context slow-bell scale guard:**
  - Pooled definition (`analyze_partb.py` line 1267): `abs(median(u0_per_life_medians) / median(mono_per_life_medians) - 1)` = `abs(4.8208 / 4.8413 - 1)` = **`0.42%`** (bar `<= 10%`). *(Post-results descriptive extracts via `extract_external_evidence.py`: signed pooled median-of-medians `-0.42%`; pooling all raw non-band context homes directly gives `-1.34%`.)*
  - Per-life `abs(rel diff)` (locked analyzer) spans `0.12%`–`5.24%` (**`0 / 8`** exceeding `20%`); post-results signed per-life values span `-3.17%` to `+5.24%` (mixed signs explain why the pooled median difference is smaller than typical per-life magnitudes).

### 3.2 Confirmatory Paired Endpoint Summary (`B2`, `B3`, `B4`)

| Endpoint | Prereg Role | `n` | Margin `m` | Mean `Δ` (`unit0 - mono`) | SD `Δ` | 95% t-CI | Exact Sign-Flip `p_ni_1s` | Exact Sign-Flip `p_inf_1s` | Non-prereg Exact Wilcoxon `p_ni_1s` | Outcome |
|---|---|---:|---:|---:|---:|---|---:|---:|---:|---|
| **`B2` `eval.target`** | Primary NI | 8 | `0.020` | `-0.001953` | `0.005162` | `[-0.006268, +0.002362]` | `1/256` (`0.003906`) | `256/256` (`1.000000`) | `1/256` (`0.003906`) | **PASS NI** |
| **`B3` `share_no_filler_lit`** | Primary NI | 8 | `0.020` | `+0.000000` | `0.000000` | `[+0.000000, +0.000000]` *(degenerate, ceiling)* | `1/256` (`0.003906`) | `256/256` (`1.000000`) | `1/256` (`0.003906`) | **PASS NI** |
| `B3` `-share_other_lit_at_end` | Safety-only (`R3`/`T1`) | 8 | `0.100` | `+0.025938` | `0.082078` | `[-0.042681, +0.094557]` | n/a (safety-only) | `255/256` (`0.996094`) | n/a (safety-only) | No inferiority detected (safety-only) |
| `B3` `share_certified` | Safety-only (`R3`/`T1`) | 8 | `0.100` | `+0.000984` | `0.046440` | `[-0.037840, +0.039809]` | n/a (safety-only) | `256/256` (`1.000000`) | n/a (safety-only) | No inferiority detected (safety-only) |
| **`B4` Gate `train_success_B`** | Primary NI | 16 | `0.020` | `+0.001085` | `0.003522` | `[-0.000792, +0.002962]` | `1/65536` (`0.000015`) | `65536/65536` (`1.000000`) | `1/65536` (`0.000015`) | **PASS NI** (`16/16` R1–R5) |
| **`B4` Gate `-leak_eval`** | Primary NI | 16 | `0.020` | `+0.000267` | `0.001251` | `[-0.000399, +0.000934]` | `1/65536` (`0.000015`) | `65536/65536` (`1.000000`) | `1/65536` (`0.000015`) | **PASS NI** (`0` discordant) |

> **Preregistered `T1` Read-Hygiene Statement (verbatim):** Read hygiene: inferiority beyond 10 pp was not detected. This is a safety test at alpha=0.05/6, which at n=8 catches a 20 pp deterioration only about half the time. Non-inferiority is not established. Point estimates and 95% CIs are reported.

**Read-hygiene descriptive context (`H2`/`H3`):** Archived `A32l` monopole reference ranges are `share_other_lit_at_end ∈ [0.00935, 0.17617]` and `share_certified ∈ [0.79793, 0.99497]`. While all `8` concurrent `monopole` lives fell inside the archived `share_other_lit_at_end` range, one `unit0_phasor` life — **seed `2803`** — both exceeded the archived monopole maximum (`unit0_other_end = 0.2657 > 0.1762`) and deteriorated beyond the `-10 pp` safety margin (`Δ = -0.1134`). Across all `8` seeds, safety-test `p_inf = 255/256` (`0.996094`); the remaining `7` seeds had `Δ ∈ [-0.0267, +0.1207]`. In the favourable direction, `unit0_phasor` also lay outside the archived range on seed `2808` (`other_end = 0.0093 < 0.00935`) and seed `2808` (`certified = 1.0000 > 0.99497`).

---

## 4. Per-Home Physical & Band-Level `r0` Tables (`B1(i-OL)`, `B1(i-CL-all)`, `B1(ii)`)

### 4.1 `B1(i-OL)` Open-Loop Swap on Monopole-Trained Bodies (`k = 9`)

| Seed | Home | Role | `abs(δ − π)` (rad) | `power_ceiling` | `monopole` | `mono / power` | `unit0_phasor` | `unit0 / power` |
|---:|---:|---|---:|---:|---:|---:|---:|---:|
| `2801` | `88` | `filler` | `0.051915` | `4.1314` | `3.1893` | `0.7720` | `4.1237` | **`0.9982`** |
| `2803` | `46` | `target` | `0.013390` | `3.6724` | `0.3004` | `0.0818` | `3.5934` | **`0.9785`** |
| `2803` | `67` | `filler` | `0.060456` | `4.3569` | `3.7561` | `0.8621` | `4.2691` | **`0.9798`** |
| `2803` | `98` | `target` | `0.011491` | `3.6843` | `0.6647` | `0.1804` | `3.6799` | **`0.9988`** |
| `2803` | `123` | `filler` | `0.028621` | `4.4933` | `2.1908` | `0.4876` | `4.2755` | **`0.9515`** |
| `2805` | `16` | `target` | `0.011583` | `3.6907` | `0.8821` | `0.2390` | `3.6398` | **`0.9862`** |
| `2807` | `67` | `target` | `0.048965` | `4.0057` | `2.2144` | `0.5528` | `3.4275` | **`0.8556`** |
| `2807` | `116` | `context` | `0.018453` | `5.1438` | `2.1917` | `0.4261` | `4.8245` | **`0.9379`** |
| `2808` | `19` | `context` | `0.007702` | `5.0374` | `1.1382` | `0.2260` | `5.0299` | **`0.9985`** |

### 4.2 `B1(i-CL-all)` Isolated Probes & Post-Results Band-Level `B1(ii)` `r0` (`k' = 11`)

*(Band `r0` columns below are post-results descriptive extracts computed outside the locked analyzer via `extract_external_evidence.py` from hashed `.r0.npz` files.)*

| Seed | Home | Role | `abs(δ − π)` (rad) | `power_ceiling` | `unit0_phasor` | `unit0 / power` | Band `r0` `n_lit` | Band `r0_p05` | Band `r0_min` | Band `frac<0.25` |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `2801` | `88` | `filler` | `0.058302` | `4.4378` | `4.4405` | **`1.0006`** | `8192` | `0.48470` | `0.46574` | `0.000000` |
| `2803` | `67` | `filler` | `0.061197` | `4.2815` | `4.1961` | **`0.9800`** | `4096` | `0.48442` | `0.46626` | `0.000000` |
| `2803` | `123` | `filler` | `0.035314` | `5.0715` | `4.8116` | **`0.9488`** | `4096` | `0.48439` | `0.46535` | `0.000000` |
| `2804` | `62` | `target` | `0.004842` | `3.9697` | `4.0363` | **`1.0168`** | `440` | `0.48409` | `0.47629` | `0.000000` |
| `2806` | `24` | `target` | `0.021590` | `3.6154` | `3.3201` | **`0.9183`** | `290` | `0.48637` | `0.47275` | `0.000000` |
| `2806` | `73` | `target` | `0.053475` | `5.0750` | `5.0695` | **`0.9989`** | `127` | `0.48504` | `0.47525` | `0.000000` |
| `2806` | `112` | `target` | `0.025319` | `3.4757` | `3.5701` | **`1.0272`** | `135` | `0.47885` | `0.47364` | `0.000000` |
| `2807` | `38` | `target` | `0.038341` | `3.7352` | `3.7237` | **`0.9969`** | `253` | `0.48042` | `0.46784` | `0.000000` |
| `2807` | `116` | `context` | `0.026643` | `4.8387` | `4.6545` | **`0.9619`** | `512` | `0.48539` | `0.46363` | `0.000000` |
| `2808` | `19` | `context` | `0.008168` | `4.9488` | `4.9685` | **`1.0040`** | `512` | `0.48418` | `0.47083` | `0.000000` |
| `2808` | `117` | `target` | `0.029561` | `3.6799` | `3.6623` | **`0.9952`** | `115` | `0.48215` | `0.47640` | `0.000000` |

---

## 5. Per-Seed Confirmatory Tables

### 5.1 Cohort 1 Primary (`d = 32, P = 256`, seeds `2801–2808`, `n = 8`)

| Seed | `eval` (mono / unit0 / `Δ`) | Nulls max | `no_filler` (m/u) | `c6/recalls` (m / u) | `other_end` (m / u / `-Δ`) | `certified` (m / u / `Δ`) | `S8` signed diff *(post-results)* | Life `r0_p05` / `r0_min` |
|---:|---|---:|---|---|---|---:|---:|---|
| `2801` | `0.9922` / `0.9922` / `+0.0000` | `0.2682` | `1.000` / `1.000` | `5/275` / `7/223` | `0.0182` / `0.0314` / `-0.0132` | `0.9164` / `0.9731` / `+0.0567` | `-3.17%` | `0.4844` / `0.4238` |
| `2802` | `0.9948` / `0.9844` / `-0.0104` | `0.2682` | `1.000` / `1.000` | `23/197` / `31/230` | `0.1168` / `0.1348` / `-0.0180` | `0.9036` / `0.8739` / `-0.0296` | `+1.36%` | `0.4843` / `0.3993` |
| `2803` | `0.9896` / `0.9818` / `-0.0078` | `0.2630` | `1.000` / `1.000` | `23/151` / `38/143` | `0.1523` / `0.2657` / `-0.1134` | `0.8874` / `0.8322` / `-0.0552` | `-0.72%` | `0.4843` / `0.4153` |
| `2804` | `0.9922` / `0.9922` / `+0.0000` | `0.2448` | `1.000` / `1.000` | `30/185` / `9/210` | `0.1622` / `0.0429` / `+0.1193` | `0.9459` / `0.9619` / `+0.0160` | `-0.12%` | `0.4844` / `0.3972` |
| `2805` | `0.9896` / `0.9948` / `+0.0052` | `0.2344` | `1.000` / `1.000` | `17/197` / `3/222` | `0.0863` / `0.0135` / `+0.0728` | `0.9645` / `0.9775` / `+0.0130` | `+5.24%` | `0.4844` / `0.4156` |
| `2806` | `0.9844` / `0.9818` / `-0.0026` | `0.2734` | `1.000` / `1.000` | `19/253` / `17/167` | `0.0751` / `0.1018` / `-0.0267` | `0.9842` / `0.9222` / `-0.0620` | `+3.71%` | `0.4843` / `0.4161` |
| `2807` | `0.9896` / `0.9922` / `+0.0026` | `0.2734` | `1.000` / `1.000` | `14/173` / `3/202` | `0.0809` / `0.0149` / `+0.0661` | `0.9711` / `0.9802` / `+0.0091` | `-2.74%` | `0.4844` / `0.4561` |
| `2808` | `0.9870` / `0.9844` / `-0.0026` | `0.2552` | `1.000` / `1.000` | `26/200` / `2/215` | `0.1300` / `0.0093` / `+0.1207` | `0.9400` / `1.0000` / `+0.0600` | `-0.95%` | `0.4844` / `0.4575` |

### 5.2 Cohort 2 Fresh Gate (`FCXP0KSL`, `R = 64, W = 64`, `per_cue = 96, eval_reps = 24`, seeds `2601–2616`, `n = 16`)

| Seed | `R1–R5` (mono / unit0) | `train_success_B` (mono / unit0 / `Δ`) | `leak_eval` (mono / unit0 / `-Δ`) |
|---:|---|---|---|
| `2601` | PASS / PASS | `0.973958` / `0.973958` / `+0.000000` | `0.106557` / `0.105949` / `+0.000608` |
| `2602` | PASS / PASS | `0.973958` / `0.973958` / `+0.000000` | `0.096205` / `0.096516` / `-0.000311` |
| `2603` | PASS / PASS | `0.984375` / `0.984375` / `+0.000000` | `0.132346` / `0.128994` / `+0.003352` |
| `2604` | PASS / PASS | `0.984375` / `0.984375` / `+0.000000` | `0.101277` / `0.102627` / `-0.001350` |
| `2605` | PASS / PASS | `0.968750` / `0.972222` / `+0.003472` | `0.121589` / `0.119738` / `+0.001851` |
| `2606` | PASS / PASS | `0.982639` / `0.982639` / `+0.000000` | `0.102348` / `0.100807` / `+0.001541` |
| `2607` | PASS / PASS | `0.977431` / `0.991319` / `+0.013889` | `0.101827` / `0.101591` / `+0.000235` |
| `2608` | PASS / PASS | `0.977431` / `0.977431` / `+0.000000` | `0.106426` / `0.106595` / `-0.000169` |
| `2609` | PASS / PASS | `0.975694` / `0.975694` / `+0.000000` | `0.102169` / `0.101841` / `+0.000328` |
| `2610` | PASS / PASS | `0.989583` / `0.989583` / `+0.000000` | `0.096212` / `0.095853` / `+0.000359` |
| `2611` | PASS / PASS | `0.972222` / `0.972222` / `+0.000000` | `0.100817` / `0.100242` / `+0.000575` |
| `2612` | PASS / PASS | `0.975694` / `0.975694` / `+0.000000` | `0.107371` / `0.108016` / `-0.000645` |
| `2613` | PASS / PASS | `0.968750` / `0.968750` / `+0.000000` | `0.111376` / `0.111252` / `+0.000124` |
| `2614` | PASS / PASS | `0.980903` / `0.980903` / `+0.000000` | `0.105557` / `0.105301` / `+0.000256` |
| `2615` | PASS / PASS | `0.973958` / `0.973958` / `+0.000000` | `0.099440` / `0.101411` / `-0.001971` |
| `2616` | PASS / PASS | `0.982639` / `0.982639` / `+0.000000` | `0.104441` / `0.104946` / `-0.000505` |

---

## 6. Non-Confirmatory Post-Lock / Pre-Cohort-1 Dev Check (`R13(b)` Seed `1303`, `d = 32, P = 256`)

After `LOCK_SHA = 12e1fb544` froze `R3` and `T1` (`2026-11-26T15:58:50Z`) and before launching Cohort 1 (`2026-11-27T00:07:48Z`), a single full-scale `unit0_phasor` development life on archived seed `1303` (`P = 256`, `6.74` summed in-process elapsed hours, UTC `2026-11-26T16:01:43Z`–`2026-11-26T22:59:41Z`; **strictly dev-only, excluded from all confirmatory statistics, carries no preregistered stop/go rule, and does NOT count toward the confirmatory `B1(i-CL-ctx)` `m >= 3` threshold**) was checked in an **unpaired cross-version comparison** (launched at `12e1fb544`, with `W2` HEAD at `c51950498` by end of run, vs. archived `A32l_1303`):
- **Recall & physical diagnostics:** `eval.target = 0.9974` vs `0.9818` (`Δ = +0.0156`), `B1(i-CL-all)` ratio = `1.0116` on its natural `0.86°` anti-phase context home (`home 102`), live `B1(i-CL-ctx)` `slow_rel = 0.8850` / `read_rel = 0.9671`, `r0_min = 0.4467` across `135,122` lit rows (`0` below `0.25`), and `S8` non-band slow median difference = `0.59%`.
- **Full read-hygiene disclosure (`H4`, including adverse dev metric):** `share_no_filler_lit = 1.0000` vs `1.0000` (`Δ = +0.0000`), `share_other_lit_at_end = 0.2099` vs `0.0151` (**adverse `-Δ = -0.1948`, above the archived monopole max `0.1762`**), `share_certified = 0.9383` vs `0.9548` (`Δ = -0.0165`), and `owner_recalls = 162` vs `199`.

---

## 7. Scope: What Is Shown, Guards/Diagnostics, and What Is Not Shown

### 7.1 What IS Shown (Confirmatory Permitted Claims, Within Locked Scope)
1. **Physical anti-phase bell rescue (`B1(i-OL)` and `B1(i-CL-all)`):** In the standing Resonant Organism configuration (`write_keys="none"`, `context_mode="gain"`, `bank_source="slots"`, `write_gate="bells"`, `read_phase=False`, `KERNEL="exact"`, `SPARSE=0`, `NOISE_THREAD=0`, no pacemaker), `unit0_phasor` showed no slow-bell collapse in `9/9` tested open-loop band homes on monopole-trained bodies (including all `7` that collapsed under `monopole`; one-sided 95% Clopper-Pearson upper bound `0.2831` by home, `0.4507` by life) and in `11/11` tested isolated-probe band homes on candidate-trained bodies (`0/11` failures; one-sided 95% upper bound `0.2384` by home, `0.3930` by life).
2. **Non-inferiority on primary behavioral, filler-isolation, and Gate endpoints (`B2`, `B3`, `B4`):** 32-back sequence recall (`B2`, `m = 0.02`, `p_ni = 1/256`), filler isolation (`B3 share_no_filler_lit = 1.000` on all `16` Cohort 1 lives, `m = 0.02`, `p_ni = 1/256`), and Fresh Gate `FCXP0KSL` (`16/16` R1–R5 on both arms; `train_success_B` `p_ni = 1/65536`, `-leak_eval` `p_ni = 1/65536` at `m = 0.02`) are non-inferior.
3. **Read-hygiene safety (`B3` safety-only):** Read hygiene: inferiority beyond 10 pp was not detected. This is a safety test at alpha=0.05/6, which at n=8 catches a 20 pp deterioration only about half the time. Non-inferiority is not established. Point estimates and 95% CIs are reported.

### 7.2 Guards and Descriptive Diagnostics (Non-Claim Checks)
1. **Scale guard (`B1(iii) / S8`, defect guard):** Non-band `pos==0` context slow-bell median differed from `monopole` by `0.42%` pooled (bar `<= 10%`; post-results signed `-0.42%`) and `0.12%`–`5.24%` per life (`0/8` exceeding `20%`).
2. **Live `r0 = |w_0|` telemetry (`B1(ii)`, descriptive `T2` diagnostic):** Across `1,081,235` life-level lit rows (`8` candidate lives) and `18,768` band-home lit rows (`11` band homes, post-results extract), no lit row had `r0 < 0.25` (life-level minimum `0.3972`; band-home minimum `0.4636`).
3. **Live closed-loop `pos==0` band context guard (`B1(i-CL-ctx)`):** Defect guard passed (`0/2` failures on `2807/116` and `2808/19`); confirmatory claim withheld (`m = 2 < 3`).

### 7.3 What Is NOT Shown (Explicit Boundaries)
1. **Live closed-loop `pos==0` band context rescue (`B1(i-CL-ctx)`):** Only `m = 2` natural candidate `pos==0` band context homes occurred in the `8` primary lives (`0/2` failures), below the preregistered `m >= 3` threshold for a confirmatory closed-loop claim.
2. **No superiority claim** on sequence recall, read-cert hygiene, or Gate behavior.
3. **No separation of `unit0_phasor` complex phase from phase-discarding `power_ceiling`** (since `read_phase=False` in the standing configuration).
4. **Does not extend outside locked scope:** excludes `write_keys="all"`, `read_phase=True` / `phase_bells` / `phase_tick` / `gate_phase` / `bell_omega`, pacemaker (deferred to reserved seeds `2701–2708`), and fastmath/sparse kernels.
5. **Does not claim that mute homes affect aggregate task behavior** (the test establishes physical rescue in tested homes plus behavioral non-inferiority).
