# Next-Wave Physics Track E (`d399_wseq_v22_falsifiers` / `wseq_continuous_clock`): Preregistered `n = 20` Continuous-Clock, Phase-Preserving Scalar & `γ_f` Band-Cliff Falsifier Report

> ## Promotable Claim (Narrowed, Audited, Self-Attested Local Lock)
> **`d399_wseq_v22_falsifiers`.** Preregistered simulation; fresh seeds `301–320` (`n = 20`, no overlap found in a structured scan of `9` prior local JSON files (`5` unique) plus `0` plain-text integer hits in those JSONs); frozen code `c91132…`/`502568…`; local lock `d61f4217…` (`2026-11-26T04:09:02.909807+00:00`, self-attested until committed in git). Primary test: exact two-sided Wilcoxon signed-rank, Holm–Bonferroni within `6` declared families (`35` tests); secondary: exact two-sided binomial sign test. All colliding seeds (`T2: [303]`, `T3: [308, 315]`, `T4: []`) are retained in headline means.
>
> **0. EP isolation.** When the pacemaker gate is closed through all encoding and EP windows (`max_gate = 0.0`), directed sequential couplings have exactly zero effect on EP-learned couplings: bit-identical to a `W = 0` twin on `20/20` seeds. This holds by construction. With the gate forced open (`broken_gate`), the cloned EP gradient's relative Frobenius error is `25.6% ± 8.0%` (end-to-end `max|ΔC| = 0.1219`).
>
> **1. Readout kernel (Falsifier 1 — NO SIGNIFICANT DIFFERENCE (0/4 Holm-sig, min raw p = 0.0625; NOT an equivalence test)).** On a shared trained organism, a scalar weight `W_r[j,i]` injected along a locally learned postsynaptic unit template `w_hat_j` replaced the rank-1 `2×2` complex block `W_seq_c[j,:,i,:]`. This drops exactly one factor: the presynaptic phase projection `f_hat_i^H z_i`.
> - No statistically significant difference in strict joint accuracy: T2 `90.5%` vs `91.0%` (`7.5 tu`, raw Wilc `p = 1.0000`) and `72.5%` vs `76.0%` (`12.0 tu`, raw Wilc `p = 0.2131`); T3 `88.00%` vs `85.75%` (raw Wilc `p = 0.0625`); T4 `94.5%` vs `96.0%` (raw Wilc `p = 1.0000`). All raw `p ≥ 0.0625`.
> - 95% t-based CIs for `(complex − scalar)`: T2 `7.5 tu` `[-1.9, +2.9] pp`, T2 `12.0 tu` `[-1.1, +8.1] pp`, T3 `[-4.3, -0.2] pp` (excludes 0; scalar arm is slightly higher), T4 `[-1.6, +4.6] pp`. For scale: re-scoring the same organisms on a shifted rollout stream moved the complex arm's `J7.5` by `5.0 pp` (single replicate: `C0` `86.0%` vs `F1` `91.0%`).
> - At mouth gain `2.4`, `scalar_phase_preserving` beat the naive scalar (`scalar_real_naive`, which copies the presynaptic internal phase) on `3/3` tasks (T2 `19/1/0`, T3 `19/1/0`, T4 `19/1/0`; max Holm `p = 0.000011`). The naive arm fails in mouth readout rather than register routing (T4: register `≥ 2 rev` `97.0%` vs mouth `42.0%`). All `13/13` `d394` control comparisons survive Holm (`Holm p ≤ 0.000027`).
>
> **2. `γ_f` schedule band (Falsifier 2 — 5/5 HOLM-SIGNIFICANT (SCHEDULE-ARITHMETIC WEIGHT WALLS; LOWER WALL NO FUNCTIONAL T2 EFFECT; S9 HOLDS ON {8, 26})).** At fixed `seq_scale = 26`:
> - The `A→C` skip weight rises between `γ_f = 0.13` (`0.0345` all / `0.0015` on `19/20` distinct) and `0.11` (`0.0834` / `0.0534`) / `0.10` (`0.2795` / `0.2647`), and the forward weight vanishes between `0.50` (`0.2542`) and `0.75` (`0.0000`).
> - This is **consistent with** schedule arithmetic `ln(1/θ_fast)/Δt = (0.116, 0.684) /tu` (`θ_fast = 0.12`, computed `Δt = 18.2` and `3.1 tu`, bracketed to `(0.11, 0.13)` and `(0.50, 0.75)`; lower wall moves with `gap_steps`, `race_steps`, `tune_steps`, `recall_steps`, and `ep_steps`, whereas the upper wall moves only with `gap_steps` and `race_steps`; both move with `fast_floor`).
> - The lower wall has **no functional effect on T2** (`J7.5 = 91.0%` at `0.10`, `91.0%` at `0.11`, `91.0%` at `0.13`; distinct-home seed `316` still has `A→C = 0.0290` at `0.13`). The preregistered upper-wall test (`0.13 vs 0.75` on `J7.5`) cannot locate `0.684` because fixed-drive rollout already fails between `0.30` (`89.0%`) and `0.50` (`0.0%`).
>
> **3. `S9` constant release on T3.** Removing the dwell timer at assigned constant `seq_scale = 8.0` (close to the treatment's instantaneous hop-moment gate amplitude `8.56`) halved hub dwell (`0.48` vs `1.01 tu`) and reduced joint accuracy from `85.75%` to `24.75%` (`20/0/0`, Holm `p = 0.000010`). Only levels `{8.0, 26.0}` were tested.
>
> **4. Clock & episode boundaries (Falsifier 3, T2 only — 40-TU EP LEAK (SIG, 20/20 SEEDS, NO T2 COST); 200-TU BIT-EXACT EP (20/20) WITH 23.0 pp POST-GATE DEFICIT; UNFORCED D->A (SIG); PHASE-GATED CLAMP C4 D->A=0 (20/20, SIG)).**
> - Without per-cue phase resets, a `40 tu` pacemaker (`C2a`) opens the gate during encoding and EP (`e2e max ΔC = 0.1279` on `20/20` seeds), with **no measured T2 cost** (`J7.5 = 89.0%` / `J12 = 72.0%` vs `C0` `86.0%` / `72.5%`).
> - A `200 tu` pacemaker with `pm_gate_width = 0.03` (changed from `0.14`) and phase-locked cue onsets (`C2b`) keeps `C` bit-identical (`20/20` seeds), but incurs an unexplained **functional rollout deficit**: `J12` falls from `72.5%` to `45.0%`, and latency-corrected `Jpg7.5` falls from `82.0%` to `59.0%` (`-23.0 pp`, descriptive / not formally tested). With `pm_gate_thresh` left at `0.16` on a `5×` slower clock, the gate half-opens about `0.18–0.20 rad` past `π`, which is the `6.39 tu` delay; a threshold scaled to the clock was not tried. On T2, this `200 tu` configuration (period `200 tu`, gate width `0.03`, threshold left at `0.16`) is a net functional loss.
> - Unforced `55 tu` training ITIs (`C3a`/`C3b`) stay lit `96.8%` / `96.7%` of the time and create cross-episode `D→A` couplings (`0.2232` / `0.1605`, Holm `p ≤ 0.000092`).
> - A **protocol-tuned, pacemaker-phase-gated global clamp** (`C4`: `-8.0` on `Φ_pm ∈ [4.20, 6.26] rad`, tuned on dev seeds) gave `D→A` exactly `0` on `20/20` seeds, whereas `C3b` had nonzero `D→A` on `16/20` seeds (test result `16/4/0`, Holm `p = 0.000092`), while preserving bit-exact `C` on `20/20` seeds (similar `-22.0 pp` post-gate rollout deficit to `C2b`). External `-8` clamps remain before every cue, every carving re-race, and every `C3b`/`C4` evaluation rollout.
>
> **5. `S2` & `S10` (Falsifier 4 — S2 0/3 SIG (FLOOR EFFECT, NEGATIVE TREND); S10 RETRY UNEXERCISED (0/180 VARIANTxTASK DRAWS); BAR 0.65 DISTINCT 57/60 -> 60/60).**
> - Clearing mouth oscillators during `run_gap` (`S2`) had no significant effect (`0/3` Holm-sig; consistently negative trend, T3 CI `[-3.92, -0.08] pp`) and suffers from a baseline floor effect (`max_rev = 0.0015`).
> - `accept_bar = 0.65` yielded `60/60` distinct homes (up from `57/60`) with `t3_carved_new` distribution `{5: 20}` (zero over-splitting in T3) and rescued T3 seeds `[308, 310, 315]` (`85.75% → 92.50%`, raw Wilc `p = 0.2500`; note seed `[310]` had distinct homes at baseline).
> - The `rerace_match_retry` branch was **never entered** (`0` triggers in `180` variant×task draws in `S10`, and `0` triggers across `20` seeds in Block 0), so the retry-logic fix is **untested**; observed collisions were false accepts on the first race at `accept_bar = 0.50` (every baseline T3 collision `[308, 315]` coincided with `t3_carved_new < 5`: `[308, 315]`).
>
> **Required Qualifications:**
> - **Not equivalence:** `F1_scalar_eq` reports non-significance, not an equivalence test. For scale: re-scoring the same organisms on a shifted rollout stream moved the complex arm's `J7.5` by `5.0 pp` (single replicate).
> - **Scalar arm scope:** Drive is unmatched (`W_r ≥ ‖W_c‖_F` and `|f_hat^H z| ≤ ‖z‖`, so scalar push `≥` complex push), and `W_r`'s presynaptic eligibility trace is still `‖fast_vec_i‖` (the norm of a complex 2-vector running average).
> - **Substrate scope:** Results apply only to this phase-static gradient-flow substrate (real drift coefficients, Hermitian couplings, zero carrier frequency), `2` units/register, `R = 16`, tasks T2–T4, `10` rollouts/seed; untested with carrier rotation.
> - **Schedule dependence:** The `γ_f` walls `(0.116, 0.684) /tu` are schedule arithmetic (`ln(1/θ_fast)/Δt`): the lower wall moves with `gap_steps`, `race_steps`, `tune_steps`, `recall_steps`, and `ep_steps`; the upper wall moves only with `gap_steps` and `race_steps`; both move with `fast_floor`.
> - **Scaffold labels:** The carving controller, `argmax`/`accept_bar` bookkeeping, `wait_for_pacemaker_window` phase-locked onsets, the rectangular `C4` trough, per-cue/per-rollout `-8` clamps, and EP are protocol scaffold, not intrinsic substrate physics.
> - **Provenance:** `P1`: no overlap found in a structured scan of `9` prior local JSON files (`5` unique) plus `0` plain-text integer hits in those JSONs (`6` prose/review files mention `301+`/`301–320` as future work only). `P2`: actual runtime import trace loads `10` `lm_core` files strictly from `foundation-lean-integrate2` (`HEAD = c91c85c65855000638697026ee1039bf62d28346`, empty `git log` on `experiments/lm_core/organism` since lock, all `9` organism modules byte-identical to `foundation-organism`, run-time `git status` had uncommitted Lean files strictly outside `lm_core/organism/`, plus bit-exact seed-`301` rerun). `PREREG_LOCK.json` is locally self-attested until committed in git and is not embedded in shard JSONs; dev-script hashes were taken at report time.

*Generated deterministically by [`generate_report.py`](file:///Users/parzival/workspace/foundation-scratch/wseq_continuous_clock/generate_report.py) with `1004` independent checks (zero statistical imports from `run_v2_2.py`; `35/35` preregistered + `2` secondary paired tests recomputed from raw per-seed vectors; `140` shard-vs-merged block checks), `0` markdown table lint errors, and bit-exact seed-`301` full-rerun check (`MATCH = YES`).*

---

## 1. Provenance (`P1`, `P2`), Lock Scope & Block 0 EP Isolation (`301–320`, `n = 20`)

- **Local preregistration lock (self-attested):** [`PREREG_LOCK.json`](file:///Users/parzival/workspace/foundation-scratch/wseq_continuous_clock/PREREG_LOCK.json) (`locked_at_utc = 2026-11-26T04:09:02.909807+00:00`, SHA-256 `d61f4217562f44f77ec353112216b78cd2b2f0559bb3a704edaf65113f35c583`) has filesystem mtime strictly earlier than both shard files and `results_fresh.json`. `run_v2_2.py --suite fresh` checks `seq_organism_v2_2.py` and `run_v2_2.py` SHA-256 digests against `PREREG_LOCK.json` before running. Because no git commit or external timestamp anchors the lock yet, and shard files do not embed `prereg_lock_sha256`, the lock is locally self-attested.
- **`P1` seed freshness check:** Structured scan of `9` prior local JSON files (`5` unique) across `3` directories (`d394_directed_seq_v2_1`, `directed_seq_v2_1`, `directed_seq_v2`) found `0` overlapping seeds (evaluated prior seeds found: `[101, 102, 103, 104, 105, 201, 202, 203, 204, 205, 206, 207, 208, 209, 210]`). A supplementary plain-text non-float integer search for `301–320` across all `.json`, `.py`, and `.md` files in those directories found `0` JSON hits and `6` prose/review files mentioning `301+`/`301–320` strictly as future-work cohorts. Full scan logged in [`audit_crosscheck_extract.json`](file:///Users/parzival/workspace/foundation-scratch/wseq_continuous_clock/audit_crosscheck_extract.json).
- **`P2` actual loaded modules & dependency provenance:** Running in `OUT_DIR` under the evaluation environment and importing `seq_organism_v2_2` + `run_v2_2` loads `10` `lm_core` files strictly from `foundation-lean-integrate2` (`all_loaded_lm_core_from_integrate2 = True`), and all `9` loaded `lm_core/organism/*.py` files are byte-identical to `foundation-organism` (`all_byte_identical = True`). `foundation-lean-integrate2` `HEAD = c91c85c65855000638697026ee1039bf62d28346`; `git log --since=2026-11-26T04:09:02.909807+00:00 -- experiments/lm_core/organism` is `''` (no commits since lock). Run-time `git status` inside `results_fresh.json` showed `'M Foundation.lean\n?? Foundation/Rung0_Substrate/HopfBellObstruction.lean'` (uncommitted Lean files outside `experiments/lm_core/organism/`, where live scoped `git status` is `''`). Versions: Python `3.11.2`, numpy `2.3.5`, scipy `1.17.0`, numba `0.64.0`.
- **Block 0 EP isolation (`301–320`, `n = 20`, `18` episodes × `4` cues):** `max_pm_gate_during_encode_ep = 0.0`, peak end phase `2.8704 rad < π`, `max_hermiticity_error = 0.0`, `max_bit_exact_grad_diff = 0.0`, `max_bit_exact_C_diff = 0.0`, `max_bit_exact_state_diff = 0.0`, `max_e2e_C_diff_pm_vs_zero = 0.0` (`20/20` seeds bit-exact by construction), `rerace_match_retry = 0` triggers across `20` seeds, mean `‖W_seq_c‖_F = 1.4571`. Under `broken_gate` (`pm_gate_mode = 0`), cloned EP gradient relative error is `25.59% ± 8.01%` (`±3.75%`) and end-to-end `max|ΔC|` is `0.1219 ± 0.0288` (`±0.0135`).

---

## 2. Falsifier 1: Readout Kernel — Dropping Presynaptic Phase Projection (`d394` §5.3 & Opus `N3`)

**What F1 isolates & scope:** `W_seq_c[j,:,i,:]` is rank-1 by construction (`w_max · w_hat_j f_hat_i^H`), pushing `w_hat_j (f_hat_i^H z_i)`, whereas `scalar_phase_preserving` pushes `w_hat_j · W_r[j,i] · ‖z_i‖`. Thus F1 isolates dropping the presynaptic phase projection `f_hat_i^H z_i`. Key scope qualifications: (i) this substrate is a phase-static gradient flow (real drift, Hermitian couplings, zero carrier frequency; global-phase-invariant mouth score), so absolute phase of `w_hat_j` has no carrier to beat against — behavior with a carrier frequency is untested; (ii) `post_vec[j]` vs `W_seq_c`'s left singular vector `|cos| = 0.999970` (min `0.999845`) is an implementation sanity check (both are running averages of the same normalized `w_j`), not independent evidence; (iii) drive is unmatched (`W_r ≥ ‖W_c‖_F` and `|f_hat^H z| ≤ ‖z‖`, so scalar push `≥` complex push; `W_r` is not separately logged); (iv) `W_r`'s eligibility trace is still `‖fast_vec_i‖` (norm of a complex 2-vector running average). Rail-hit instrumentation covers all T2 main arms (`0` hits) and T4 main arms (`0` hits) against `AMP_MAX = 6.0`; T3 and the T2 mouth-gain sweep are not instrumented for rail hits.

### 2.1 Test 2: 4-Step Chain `A→B→C→D` (`301–320`, `n = 20`, Distinct Homes: `19/20`)

| Arm (`301–320`, `n = 20`) | Strict Joint `7.5 tu` (All / Distinct) | Strict Joint `12.0 tu` (All / Distinct) | Reg `p4` / Exact `12 tu` | Mouth Exact `12 tu` | Gated Peak Unit Amp (`g>0`, Rail Hits) | Paired vs `directed_complex` (`7.5 tu` Primary) |
|---|---:|---:|---:|---:|---:|---|
| `directed_complex` | `91.0% ± 22.9%` (`±10.7%`) / `95.8%` | `76.0% ± 20.4%` (`±9.5%`) / `80.0%` | `92.5%` / `76.5%` | `89.5%` | `1.499` (`0`) | ref (`19/20` distinct) |
| `scalar_phase_preserving` | `90.5% ± 22.6%` (`±10.6%`) / `95.3%` | `72.5% ± 20.0%` (`±9.3%`) / `76.3%` | `92.5%` / `72.5%` | `87.0%` | `1.508` (`0`) | `3/15/2`, raw Wilc `1.000000` (Holm `1.000000`, ns), Sign `1.000000` |
| `scalar_real_naive` | `27.0% ± 21.8%` (`±10.2%`) / `28.4%` | `27.0% ± 23.9%` (`±11.2%`) / `28.4%` | `92.0%` / `61.0%` | `43.0%` | `1.491` (`0`) | `19/1/0`, raw Wilc `0.000004` (Holm `0.000027`, SIG), Sign `0.000004` |
| `sym_edge` | `0.5% ± 2.2%` (`±1.0%`) / `0.5%` | `0.0% ± 0.0%` (`±0.0%`) / `0.0%` | `24.5%` / `0.0%` | `0.0%` | `1.565` (`0`) | `19/1/0`, raw Wilc `0.000004` (Holm `0.000027`, SIG), Sign `0.000004` |
| `zero` | `0.0% ± 0.0%` (`±0.0%`) / `0.0%` | `0.0% ± 0.0%` (`±0.0%`) / `0.0%` | `0.0%` / `0.0%` | `0.0%` | `1.433` (`0`) | `19/1/0`, raw Wilc `0.000004` (Holm `0.000027`, SIG), Sign `0.000004` |
| `shuffled` | `2.0% ± 6.2%` (`±2.9%`) / `2.1%` | `0.0% ± 0.0%` (`±0.0%`) / `0.0%` | `12.0%` / `0.0%` | `0.0%` | `1.501` (`0`) | `19/1/0`, raw Wilc `0.000004` (Holm `0.000027`, SIG), Sign `0.000004` |

- **T2 `7.5 tu` (`complex − scalar`):** diff `+0.50 pp`, 95% CI `[-1.9, +2.9] pp`, `3/15/2`, raw Wilc `1.000000` (Holm `1.000000`, ns), Sign `1.000000`.
- **T2 `12.0 tu` (`complex − scalar`):** diff `+3.50 pp`, 95% CI `[-1.1, +8.1] pp`, `9/7/4`, raw Wilc `0.213135` (Holm `0.639404`, ns), Sign `0.266846`. Note `reg_prefix4_12tu` is `92.5%` vs `92.5%` (identical chain completion; the `3.5 pp` difference comes from extra post-`D` activity). For scale: re-scoring the same organisms on a shifted rollout stream moved the complex arm's `J7.5` by `5.0 pp` (single replicate).
- **T2 `7.5 tu` (`scalar_phase_preserving` vs `scalar_real_naive`):** diff `+63.50 pp`, `19/1/0`, raw Wilc `0.000004` (Holm `0.000011`, SIG), Sign `0.000004`.

#### Test 2 Mouth-Gain Sweep (`1.0 / 1.6 / 2.4 / 3.2 / 4.0`, `n = 20`, 5 Rollouts/Seed, Separate Noise Stream, `J7.5 / J12 / M12`)

| Arm | Gain `1.0` | Gain `1.6` | Gain `2.4` | Gain `3.2` | Gain `4.0` |
|---|---:|---:|---:|---:|---:|
| `directed_complex` | `11% / 7% / 33%` | `85% / 64% / 88%` | `88% / 67% / 87%` | `88% / 67% / 82%` | `88% / 66% / 80%` |
| `scalar_phase_preserving` | `14% / 8% / 41%` | `86% / 69% / 87%` | `89% / 71% / 86%` | `89% / 71% / 82%` | `89% / 71% / 82%` |
| `scalar_real_naive` | `1% / 1% / 10%` | `19% / 19% / 38%` | `38% / 34% / 49%` | `49% / 40% / 60%` | `57% / 46% / 60%` |

- **Mouth-gain dependence:** `scalar_real_naive` is still climbing at gain `4.0` (`1% → 57%`), shrinking the `scalar_phase_preserving` advantage from `51 pp` at gain `2.4` to `32 pp` at gain `4.0`. Note also that at gain `2.4`, `scalar_real_naive` scores `27.0%` on the 10-rollout headline stream vs `38%` on the 5-rollout gain-sweep stream.

### 2.2 Test 3: Context-Branched `P→A→B` vs `Q→A→C` & `S9` Constant Release (`301–320`, `n = 20`, Distinct Homes: `18/20`)

| Arm (`301–320`, `n = 20`) | Strict Joint Both (All / Distinct) | Reg / Mouth Exact | Hub Dwell | Inst. Hop-Moment Gate Amp. | Paired vs `directed_ctx` |
|---|---:|---:|---:|---:|---|
| `directed_ctx` | `85.75% ± 16.00%` (`±7.49%`) / `89.72%` | `87.0%` / `88.8%` | `1.01 tu` | `8.56` | ref (`18/20` distinct) |
| `scalar_phase_preserving_ctx` | `88.00% ± 16.65%` (`±7.79%`) / `92.22%` | `88.2%` / `89.5%` | `1.00 tu` | `8.51` | `1/13/6`, raw Wilc `0.062500` (Holm `0.250000`, ns), Sign `0.125000` |
| `scalar_real_naive_ctx` | `51.25% ± 19.86%` (`±9.29%`) / `52.22%` | `82.2%` / `62.0%` | `0.97 tu` | `8.11` | `19/1/0`, raw Wilc `0.000004` (Holm `0.000027`, SIG), Sign `0.000004` |
| `directed_ctx_nofat_8` | `24.75% ± 12.08%` (`±5.65%`) / `26.11%` | `56.8%` / `41.2%` | `0.48 tu` | `8.00` (assigned) | `20/0/0`, raw Wilc `0.000002` (Holm `0.000010`, SIG), Sign `0.000002` |
| `directed_ctx_nofat_26` | `0.00% ± 0.00%` (`±0.00%`) / `0.00%` | `43.0%` / `0.2%` | `0.14 tu` | `26.00` (assigned) | `20/0/0`, raw Wilc `0.000002` (Holm `0.000010`, SIG), Sign `0.000002` |
| `ctx_off` | `46.50% ± 10.89%` (`±5.10%`) / `46.94%` | `46.5%` / `49.5%` | `1.18 tu` | `8.86` | `18/2/0`, raw Wilc `0.000008` (Holm `0.000027`, SIG), Sign `0.000008` |
| `sym_both_edge` | `1.00% ± 2.05%` (`±0.96%`) / `1.11%` | `1.5%` / `2.5%` | `1.00 tu` | `8.51` | `20/0/0`, raw Wilc `0.000002` (Holm `0.000025`, SIG), Sign `0.000002` |
| `zero` | `0.00% ± 0.00%` (`±0.00%`) / `0.00%` | `0.0%` / `0.0%` | `0.62 tu` | `0.00` | `20/0/0`, raw Wilc `0.000002` (Holm `0.000025`, SIG), Sign `0.000002` |
| `shuffled` | `1.50% ± 6.71%` (`±3.14%`) / `0.00%` | `1.5%` / `1.5%` | `1.10 tu` | `8.68` | `20/0/0`, raw Wilc `0.000002` (Holm `0.000025`, SIG), Sign `0.000002` |

- **T3 (`complex − scalar`):** diff `-2.25 pp`, 95% CI `[-4.3, -0.2] pp` (excludes 0; scalar arm slightly higher), `1/13/6`, raw Wilc `0.062500` (Holm `0.250000`, ns), Sign `0.125000`.
- **T3 (`scalar_phase_preserving_ctx` vs `scalar_real_naive_ctx`):** diff `+36.75 pp`, `19/1/0`, raw Wilc `0.000004` (Holm `0.000011`, SIG), Sign `0.000004`.
- **`S9` scope note:** `Inst. Hop-Moment Gate Amp.` is `seq_scale × rel_gate` at the single sample preceding a hop (not time-integrated drive; omits `W` and projection). For `nofat` arms, `8.00` and `26.00` are assigned constants rather than measured values; because `nofat_8` delivers `8.0` from the first gated step (whereas the dwell timer ramps from `0` after `fatigue > 0.42`), hops fire earlier (`0.48` vs `1.01 tu`). Because only constant levels `{8.0, 26.0}` were tested, this shows failure at the hop-moment amplitude rather than proving no constant drive could substitute.

### 2.3 Test 4: Sustained Forward Cyclic Hopping (`301–320`, `n = 20`, Distinct Homes: `20/20`)

| Arm (`301–320`, `n = 20`) | Strict Joint ≥ 2 Rev (All / Distinct) | Reg / Mouth ≥ 2 Rev | Mean Fwd / Mouth Hops | Gated Peak Unit Amp (`g>0`, Rail Hits) | Paired vs `directed_cycle` |
|---|---:|---:|---:|---:|---|
| `directed_cycle` | `96.0% ± 9.4%` (`±4.4%`) / `96.0%` | `97.5%` / `97.0%` | `13.62` / `13.12` | `1.459` (`0`) | ref (`20/20` distinct) |
| `scalar_phase_preserving_cycle` | `94.5% ± 15.7%` (`±7.4%`) / `94.5%` | `97.5%` / `95.5%` | `13.45` / `12.96` | `1.516` (`0`) | `1/19/0`, raw Wilc `1.000000` (Holm `1.000000`, ns), Sign `1.000000` |
| `scalar_real_naive_cycle` | `35.5% ± 35.2%` (`±16.5%`) / `35.5%` | `97.0%` / `42.0%` | `14.24` / `6.17` | `1.502` (`0`) | `19/1/0`, raw Wilc `0.000004` (Holm `0.000027`, SIG), Sign `0.000004` |
| `sym_edge` | `0.5% ± 2.2%` (`±1.0%`) / `0.5%` | `0.5%` / `2.0%` | `0.86` / `0.86` | `1.621` (`0`) | `20/0/0`, raw Wilc `0.000002` (Holm `0.000025`, SIG), Sign `0.000002` |
| `zero` | `0.0% ± 0.0%` (`±0.0%`) / `0.0%` | `0.0%` / `0.0%` | `0.02` / `0.07` | `1.407` (`0`) | `20/0/0`, raw Wilc `0.000002` (Holm `0.000025`, SIG), Sign `0.000002` |
| `shuffled` | `11.0% ± 27.3%` (`±12.8%`) / `11.0%` | `16.0%` / `12.0%` | `2.48` / `2.01` | `1.559` (`0`) | `20/0/0`, raw Wilc `0.000002` (Holm `0.000025`, SIG), Sign `0.000002` |

- **T4 (`complex − scalar`):** diff `+1.50 pp`, 95% CI `[-1.6, +4.6] pp`, `1/19/0`, raw Wilc `1.000000` (Holm `1.000000`, ns), Sign `1.000000`.
- **T4 (`scalar_phase_preserving_cycle` vs `scalar_real_naive_cycle`):** diff `+59.00 pp`, `19/1/0`, raw Wilc `0.000004` (Holm `0.000011`, SIG), Sign `0.000004`.

---

## 3. Falsifier 2: `γ_f` Schedule-Band Sweep (`ln(1/θ_fast)/Δt`, `301–320`, `n = 20`)

The analytic walls follow directly from schedule arithmetic `ln(1/θ_fast)/Δt` with `θ_fast = 0.12` (`ln = 2.120`): adjacent edges experience `Δt = (gap_steps + race_steps) · DT = 3.1 tu` (`0.684 /tu`), and skip edges experience `Δt = 3.1 + 15.1 = 18.2 tu` (`0.1165 /tu`). The **lower** wall moves with `gap_steps`, `race_steps`, `tune_steps`, `recall_steps`, and `ep_steps`; the **upper** wall moves only with `gap_steps` and `race_steps`; both move with `fast_floor`. This verifies trace decay against threshold on this training schedule rather than a substrate law; empirically, the sweep brackets the walls to `(0.11, 0.13)` and `(0.50, 0.75) /tu`, consistent with `(0.116, 0.684) /tu`.

| `γ_f` (`/tu`) | Schedule-Band Position | Distinct Homes | `T2 fwd` Mean | `T2 skip (A→C)` All / Distinct | `T2 skip (B→D)` | `T2 rev` | `T2 Joint 7.5 tu` | `T2 Joint 12.0 tu` |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `0.10` | Below lower wall (`< 0.1165`) | `19/20` | `0.8503` | `0.2795` / `0.2647` | `0.2953` | `0.0005` | `91.0%` | `75.5%` |
| `0.11` | Just below lower wall (`< 0.1165`) | `19/20` | `0.8465` | `0.0834` / `0.0534` | `0.0949` | `0.0005` | `91.0%` | `76.0%` |
| `0.13` | Inside schedule band (d394 nominal) | `19/20` | `0.8352` | `0.0345` / `0.0015` | `0.0427` | `0.0005` | `91.0%` | `76.0%` |
| `0.30` | Inside schedule band (mid-band) | `19/20` | `0.6839` | `0.0250` / `0.0008` | `0.0349` | `0.0003` | `89.0%` | `76.5%` |
| `0.50` | Weight survives / fixed-drive rollout fails | `19/20` | `0.2542` | `0.0070` / `0.0001` | `0.0130` | `0.0001` | `0.0%` | `4.0%` |
| `0.75` | Above upper wall (`> 0.684`) | `19/20` | `0.0000` | `0.0000` / `0.0000` | `0.0000` | `0.0000` | `0.0%` | `0.0%` |

- **`F2_band::skip_AC::gf0.10_vs_gf0.13`:** diff `+0.2450`, `19/0/1`, raw Wilc `0.000004` (Holm `0.000011`, SIG), Sign `0.000040`.
- **`F2_band::skip_AC::gf0.11_vs_gf0.13`:** diff `+0.0490`, `19/0/1`, raw Wilc `0.000006` (Holm `0.000011`, SIG), Sign `0.000040`.
- **`F2_band::T2_7_5tu::gf0.13_vs_gf0.75`:** diff `+0.9100`, `19/1/0`, raw Wilc `0.000004` (Holm `0.000011`, SIG), Sign `0.000004`.
- **Empirical caveats:** (1) The lower wall has **no functional T2 effect** (`J7.5 = 91.0%` across `0.10–0.13`), and distinct-home seed `316` still shows `A→C = 0.0290` at `0.13` (on colliding seed `[303]`, `A→C` measures a 1-hop edge). (2) The preregistered upper-wall test (`0.13 vs 0.75` on `J7.5`) cannot locate `0.684 /tu` because fixed-drive (`seq_scale = 26`) rollout already drops to `0.0%` at `0.50`; the informative upper-wall datum is the descriptive weight decay `0.2542` at `0.50` vs `0.0000` at `0.75`.

---

## 4. Falsifier 3: Continuous-Clock & Episode-Boundary Falsifier (`d394` §5.2 & `N4`, T2 Only, `301–320`, `n = 20`)

All `7` conditions run 16-episode T2 training + 10-rollout evaluation (`roll_steps = 1600`). Teleport counts are measured on the trained organism and evaluation clone (max `0` across `C2a–C4`); home probes run on separate clones that still call `set_pacemaker_phase`, and `C0`/`C1` additionally use protocol `pm_active = False` pauses during `run_iti` gaps, carving re-races, and `free_roll` gaps. **`C2b`, `C3b`, and `C4` also change `pm_gate_width` from `0.14` to `0.03`** (while keeping `pm_gate_thresh = 0.16` unscaled on the `5×` slower `200 tu` clock). Stimulus onset in `C2a–C4` remains phase-locked via `wait_for_pacemaker_window`. External `-8` clamps remain active in `run_gap` before every cue and carving re-race, and in `free_roll` (`run_gap(100)` + `wait_for_pacemaker_window(suppressed=True)`, ~`180 tu` before every `C3b` and `C4` rollout).

| Condition (`301–320`, `n = 20`) | Measured Teleports | Max Train Gate | `e2e max ΔC` vs `W=0` | Train ITI Lit Frac | Cross-Ep `D→A` Norm | Gate Open `tu` | `J7.5` / `J12` / `Jpg7.5` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `C0_d394_scaffold` | `1800` | `0.0000` | `0.00000` (max `0.00000`) | n/a | `0.0000` | `1.68` | `86.0%` / `72.5%` / `82.0%` |
| `C1_no_free_roll_clear` | `1800` | `0.0000` | `0.00000` (max `0.00000`) | n/a | `0.0000` | `1.68` | `86.0%` / `72.5%` / `82.0%` |
| `C2a_cont_iti_suppressed_40tu` | `0` | `1.0000` | `0.12785` (max `0.19404`) | `0.2%` | `0.0007` | `1.81` | `89.0%` / `72.0%` / `83.0%` |
| `C2b_cont_iti_suppressed_200tu` | `0` | `0.0000` | `0.00000` (max `0.00000`) | `0.1%` | `0.0000` | `6.39` | `10.0%` / `45.0%` / `59.0%` |
| `C3a_cont_iti_unforced_40tu` | `0` | `1.0000` | `0.13115` (max `0.21973`) | `96.8%` | `0.2232` | `1.81` | `75.0%` / `43.0%` / `56.5%` |
| `C3b_cont_iti_unforced_200tu` | `0` | `0.0000` | `0.00000` (max `0.00000`) | `96.7%` | `0.1605` | `6.39` | `9.5%` / `39.0%` / `53.0%` |
| `C4_pm_rest_trough_200tu` | `0` | `0.0000` | `0.00000` (max `0.00000`) | `51.9%` | `0.0000` | `6.39` | `10.0%` / `46.0%` / `60.0%` |

- **`F3_clock::e2e_dC::C2a_40tu_vs_C0`:** diff `+0.1279`, `20/0/0`, raw Wilc `0.000002` (Holm `0.000011`, SIG), Sign `0.000002`.
- **`F3_clock::e2e_dC::C2a_40tu_vs_C2b_200tu`:** diff `+0.1279`, `20/0/0`, raw Wilc `0.000002` (Holm `0.000011`, SIG), Sign `0.000002`.
- **`F3_clock::D_to_A::C3a_unf40_vs_C2a_sup40`:** diff `+0.2225`, `19/1/0`, raw Wilc `0.000004` (Holm `0.000015`, SIG), Sign `0.000004`.
- **`F3_clock::D_to_A::C3b_unf200_vs_C2b_sup200`:** diff `+0.1605`, `16/3/1`, raw Wilc `0.000031` (Holm `0.000092`, SIG), Sign `0.000275`.
- **`F3_clock::D_to_A::C3b_unf200_vs_C4_trough200`:** diff `+0.1605`, `16/4/0`, raw Wilc `0.000031` (Holm `0.000092`, SIG), Sign `0.000031`.
- **`F3_clock::T2_7_5tu::C0_vs_C1_no_clear`:** diff `+0.0000`, `0/20/0`, raw Wilc `1.000000` (Holm `1.000000`, ns), Sign `1.000000`.
- **Degenerate/duplicate F3 tests:** Several `F3_clock` tests compare against controls that are `0` by construction (certifying nonzero values across seeds); `C2a_40tu_vs_C0` and `C2a_40tu_vs_C2b_200tu` are identical (`duplicate = True`).
- **`C2b`/`C4` functional deficit (not just latency):** With `pm_gate_thresh` left at `0.16` on a `5×` slower clock, the gate half-opens about `0.18–0.20 rad` past `π`, which is the `6.39 tu` delay; a threshold scaled to the clock was not tried. Extending the scoring window by this delay still leaves a `-23.0 pp` (`C2b`) / `-22.0 pp` (`C4`) post-gate deficit vs `C0` (`59.0%` / `60.0%` vs `82.0%`; `J12` `45.0%` / `46.0%` vs `72.5%`, descriptive / untested; untested candidates include gate flickering at `pm_gate_width = 0.03` and initial-register decay during the `~6 tu` closed interval). Because `C2a`'s EP leak (`ΔC = 0.1279`) caused no measured T2 drop (`J7.5 = 89.0%`, `J12 = 72.0%`), this `200 tu` configuration (period `200 tu`, gate width `0.03`, threshold left at `0.16`) is a net functional loss on T2.
- **`C4` honest classification:** `C4_pm_rest_trough_200tu` is a **protocol-tuned, pacemaker-phase-gated global clamp** (`-8.0` on `Φ_pm ∈ [4.20, 6.26] rad`, tuned on dev `101–105` into the unused protocol phase range), not an intrinsic rest state (`51.9%` train ITI lit `≈` time spent lit before `4.20 rad`, estimated). `C4` gave `D→A` exactly `0` on `20/20` seeds vs nonzero `D→A` on `16/20` seeds in `C3b` (`16/4/0`). Purely local adaptation (`C4b_local_adapt`) failed on dev `101–105` and was excluded prior to lock.
- **`C1` structural insensitivity:** On T2, `ctx_gain = 0`, plasticity is off, and terminal `D` has no outgoing edge, making the `0/20/0` tie structurally guaranteed. Only the secondary T3 check is informative: `C0_clear = 85.75%`, `C1_no_clear_chained = 84.00%` (`7/10/3`, raw Wilc `0.253906`, Sign `0.343750`), `C1_no_clear_with_iti = 84.75%` (`7/6/7`, raw Wilc `0.848267`, Sign `1.000000`).

---

## 5. Falsifier 4: Mouth-in-Gap (`S2`) & Upstream Collision Fix (`S10`) (`301–320`, `n = 20`)

### 5.1 `S2`: `clear_mouth_in_gap` Ablation

| Setting (`301–320`, `n = 20`) | `T2 Joint 7.5 tu` | `T2 Joint 12.0 tu` | `T2 max_rev` | `T2 skip (A→C)` | `T3 Joint Both` | `T4 Joint ≥ 2 Rev` |
|---|---:|---:|---:|---:|---:|---:|
| `clear_mouth_false` | `91.0%` | `76.0%` | `0.0015` | `0.0345` | `85.75%` | `96.0%` |
| `clear_mouth_true` | `90.0%` | `74.5%` | `0.0015` | `0.0344` | `83.75%` | `95.5%` |

- **`F4_s2_s10::S2_T2_7_5tu::clear_mouth_true_vs_false`:** diff `-1.00 pp`, 95% CI `[-3.09, +1.09] pp`, `0/19/1`, raw Wilc `1.000000` (Holm `1.000000`, ns), Sign `1.000000`.
- **`F4_s2_s10::S2_T3_joint::clear_mouth_true_vs_false`:** diff `-2.00 pp`, 95% CI `[-3.92, -0.08] pp`, `1/12/7`, raw Wilc `0.062500` (Holm `0.250000`, ns), Sign `0.070312`.
- **`F4_s2_s10::S2_T4_2rev::clear_mouth_true_vs_false`:** diff `-0.50 pp`, 95% CI `[-1.55, +0.55] pp`, `0/19/1`, raw Wilc `1.000000` (Holm `1.000000`, ns), Sign `1.000000`.
- **`S2` caveat:** Baseline `T2 max_rev` is already near zero (`0.0015`), creating a floor effect that cannot test the residual-reverse-edge hypothesis; furthermore, the direction of `clear_mouth_true` is consistently negative across all three tasks (T3 95% CI `[-3.92, -0.08] pp`).

### 5.2 `S10`: `rerace_match_retry` & `accept_bar = 0.65` Across `60` Task Draws (`20` Seeds × `3` Tasks; `180` Variant×Task Draws)

| Variant (`301–320`, `n = 20`) | `T2` Distinct | `T3` Distinct | `T4` Distinct | Total Distinct (`/60`) | Retry Triggers (`T2/T3/T4`) | `t3_carved_new` Dist. | `T3 Joint Both` |
|---|---:|---:|---:|---:|---:|---|---:|
| `baseline_v21` | `19/20` | `18/20` | `20/20` | `57/60` | `0/0/0` | `{4: 2, 5: 18}` | `85.75% ± 16.00%` (`±7.49%`) |
| `fix_logic_only_bar50` | `19/20` | `18/20` | `20/20` | `57/60` | `0/0/0` | `{4: 2, 5: 18}` | `85.75% ± 16.00%` (`±7.49%`) |
| `fix_logic_plus_bar65` | `20/20` | `20/20` | `20/20` | `60/60` | `0/0/0` | `{5: 20}` | `92.50% ± 4.73%` (`±2.21%`) |

- **`F4_s2_s10::S10_T3_joint::bar65_fix_vs_baseline`:** diff `+6.75 pp`, 95% CI `[-1.00, +14.50] pp`, `3/17/0`, raw Wilc `0.250000` (Holm `0.750000`, ns), Sign `0.250000`.
- **Exact `S10` mechanism & factual accounting:**
  1. The `rerace_match_retry` branch fired **`0` triggers in `180` variant×task draws** (and `0` triggers across `20` seeds in Block 0), so the retry-logic fix was **never exercised** (`fix_logic_only_bar50` is identical to `baseline_v21`, and `fix_logic_plus_bar65` is identical to `accept_bar = 0.65` alone).
  2. Observed baseline collisions (`T2: [303]`, `T3: [308, 315]`, `T4: []`) were **false accepts on the first race at `accept_bar = 0.50`**: every baseline T3 collision coincided with `t3_carved_new < 5` (`[308, 315]`), and seed `303` in Block 0 carved `3` registers for `4` cues with `0` retries.
  3. The `3` T3 wins under `accept_bar = 0.65` are seeds **`[308, 310, 315]`**: only `2` baseline collisions were in T3 (`[308, 315]`), while seed `[310]` had distinct homes at baseline (showing the distinct-homes probe misses some baseline failures). Of the `18` non-colliding T3 seeds, `17` tied identically.
  4. `t3_carved_new` under `accept_bar = 0.65` is `{5: 20}` (zero over-splitting in T3). Latent code defect disclosed: both the unused-register search and the retry fallback in `seq_organism_v2_2.py` take `argmax` after `-10` suppression without asserting the winner is actually unused.

---

## 6. Per-Seed Preregistered Breakdown (`301–320`, All `20` Fresh Seeds)

| Seed | T2 Dist (`dir / spp / naive` `7.5 tu`) | T3 Dist (`dir / spp / nf8`) | T4 Dist (`dir / spp / naive` `≥2r`) | `C2a` `dC` | `C2b` `dC` | `C3b` `D→A` | `C4` `D→A` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `301` | `True` (`100%` / `100%` / `10%`) | `True` (`95%` / `95%` / `20%`) | `True` (`90%` / `90%` / `90%`) | `0.0974` | `0.0000` | `0.249` | `0.000` |
| `302` | `True` (`100%` / `100%` / `40%`) | `True` (`95%` / `95%` / `20%`) | `True` (`100%` / `100%` / `0%`) | `0.1576` | `0.0000` | `0.012` | `0.000` |
| `303` | `False` (`0%` / `0%` / `0%`) | `True` (`95%` / `95%` / `30%`) | `True` (`100%` / `100%` / `10%`) | `0.1071` | `0.0000` | `0.000` | `0.000` |
| `304` | `True` (`80%` / `90%` / `30%`) | `True` (`90%` / `95%` / `35%`) | `True` (`100%` / `100%` / `70%`) | `0.1622` | `0.0000` | `0.103` | `0.000` |
| `305` | `True` (`70%` / `70%` / `40%`) | `True` (`90%` / `90%` / `30%`) | `True` (`100%` / `100%` / `90%`) | `0.0920` | `0.0000` | `0.243` | `0.000` |
| `306` | `True` (`100%` / `100%` / `50%`) | `True` (`95%` / `95%` / `50%`) | `True` (`100%` / `100%` / `70%`) | `0.1005` | `0.0000` | `0.000` | `0.000` |
| `307` | `True` (`100%` / `100%` / `50%`) | `True` (`100%` / `100%` / `20%`) | `True` (`100%` / `100%` / `0%`) | `0.1048` | `0.0000` | `0.262` | `0.000` |
| `308` | `True` (`90%` / `90%` / `10%`) | `False` (`50%` / `50%` / `15%`) | `True` (`60%` / `30%` / `20%`) | `0.1648` | `0.0000` | `0.058` | `0.000` |
| `309` | `True` (`100%` / `100%` / `60%`) | `True` (`95%` / `100%` / `20%`) | `True` (`100%` / `100%` / `0%`) | `0.1614` | `0.0000` | `0.315` | `0.000` |
| `310` | `True` (`100%` / `90%` / `30%`) | `True` (`50%` / `50%` / `5%`) | `True` (`90%` / `90%` / `50%`) | `0.1648` | `0.0000` | `0.051` | `0.000` |
| `311` | `True` (`100%` / `90%` / `70%`) | `True` (`85%` / `95%` / `20%`) | `True` (`100%` / `100%` / `30%`) | `0.1324` | `0.0000` | `0.000` | `0.000` |
| `312` | `True` (`100%` / `90%` / `0%`) | `True` (`85%` / `95%` / `40%`) | `True` (`100%` / `100%` / `10%`) | `0.1940` | `0.0000` | `0.138` | `0.000` |
| `313` | `True` (`90%` / `90%` / `40%`) | `True` (`95%` / `95%` / `30%`) | `True` (`100%` / `100%` / `0%`) | `0.1053` | `0.0000` | `0.095` | `0.000` |
| `314` | `True` (`100%` / `100%` / `10%`) | `True` (`95%` / `95%` / `20%`) | `True` (`100%` / `100%` / `80%`) | `0.1435` | `0.0000` | `0.513` | `0.000` |
| `315` | `True` (`100%` / `100%` / `20%`) | `False` (`50%` / `50%` / `10%`) | `True` (`90%` / `90%` / `0%`) | `0.0962` | `0.0000` | `0.092` | `0.000` |
| `316` | `True` (`90%` / `100%` / `10%`) | `True` (`95%` / `95%` / `50%`) | `True` (`100%` / `100%` / `70%`) | `0.1195` | `0.0000` | `0.065` | `0.000` |
| `317` | `True` (`100%` / `100%` / `10%`) | `True` (`90%` / `85%` / `15%`) | `True` (`90%` / `90%` / `70%`) | `0.1065` | `0.0000` | `0.550` | `0.000` |
| `318` | `True` (`100%` / `100%` / `10%`) | `True` (`85%` / `95%` / `15%`) | `True` (`100%` / `100%` / `0%`) | `0.1102` | `0.0000` | `0.407` | `0.000` |
| `319` | `True` (`100%` / `100%` / `50%`) | `True` (`85%` / `95%` / `20%`) | `True` (`100%` / `100%` / `0%`) | `0.0949` | `0.0000` | `0.000` | `0.000` |
| `320` | `True` (`100%` / `100%` / `0%`) | `True` (`95%` / `95%` / `30%`) | `True` (`100%` / `100%` / `50%`) | `0.1418` | `0.0000` | `0.056` | `0.000` |

---

## 7. Dev Verification (`101–105`), Determinism, Actual Loaded Modules (`P2`) & SHA-256 Manifest

- **Dev verification (`101–105`, `n = 5`, runtime `233.2s`):** T2 `7.5 tu` `dir/spp/naive = 94.0% / 92.0% / 34.0%`; T3 `dir/spp/nf8 = 90.0% / 97.0% / 27.0%`; T4 `dir/spp/naive = 98.0% / 98.0% / 36.0%`; `C2a e2e ΔC = 0.1248`, `C2b e2e ΔC = 0.000000`, `C3b D→A = 0.1971`, `C4 D→A = 0.0000`.
- **Bit-exact determinism (`determinism_check.json`):** Independent full rerun of fresh seed `301` matched `results_fresh_shard_0_of_2.json` bit-for-bit across all `7` evaluation blocks (`bit_exact_match = True`). Reconstructed rerun command logged in [`AUDIT_MANIFEST.json`](file:///Users/parzival/workspace/foundation-scratch/wseq_continuous_clock/AUDIT_MANIFEST.json).
- **Actual loaded non-stdlib/non-site modules (`P2`, runtime import trace from `OUT_DIR`, `HEAD = c91c85c65855000638697026ee1039bf62d28346`, all `lm_core/organism` modules byte-identical to `foundation-organism` = `True`):**

| Loaded Module | Resolved Path | SHA-256 Digest |
|---|---|---|
| `lm_core` | `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/__init__.py` | `a49d7db2037ef85a9304be338b00d2ea3ea0d6861b461770570ecbcd1fa48a34` |
| `lm_core.organism` | `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/__init__.py` | `2f69dabe7c9bd47f19b273667b4a65e0520ffd73b7f513fc0ff192a2b65ed794` |
| `lm_core.organism.body` | `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/body.py` | `ae0541455bec6f3d2e8f958760b6172baf2c6e7a2b60be1868539ffaeb90ef0e` |
| `lm_core.organism.dynamics` | `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/dynamics.py` | `5edc8a3de05d569437f6c52d6c94ee46c67c84efe8dfa323be502481be0502fa` |
| `lm_core.organism.filing` | `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/filing.py` | `9db799b959fb8c740eca87969b3a60055779ed48ddfe5e87dfd02804abea0f09` |
| `lm_core.organism.keys` | `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/keys.py` | `d0793fd3ac1e5d033279e0b7fc4c05459afeb642e2b088540649bb863a8b2b12` |
| `lm_core.organism.measurements` | `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/measurements.py` | `bc9861d364c931fc12120ef2aadb2447f90eb517b36d654558ae752e9ed20743` |
| `lm_core.organism.organism` | `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/organism.py` | `27456fb2abe0aca51cc6bb64e2ae96e1b509f670d5557faefb72997c5ac94c67` |
| `lm_core.organism.pacemaker` | `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/pacemaker.py` | `b19ed768ba7790518b9ce939e60580764911289fb05c7c923eed0d014426421f` |
| `lm_core.organism.substrate` | `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/substrate.py` | `de665b400c43e62ed43ba288c5c76696426224909ac53c65e7b2305a728a8ba4` |
| `run_v2_2` | `/Users/parzival/workspace/foundation-scratch/wseq_continuous_clock/run_v2_2.py` | `50256859841e475deeb77a96874b65927d351afe4eaf05b0dc65441c21f5423c` |
| `seq_organism_v2_2` | `/Users/parzival/workspace/foundation-scratch/wseq_continuous_clock/seq_organism_v2_2.py` | `c91132ed09789c8265702eb8f9149e8c78a28745ff285af252558a988aa8ef6c` |

- **Workspace artifact SHA-256 manifest** (note: `seq_organism_v2_2.py`, `run_v2_2.py`, and `results_dev.json` were hashed at lock time in `PREREG_LOCK.json`; dev-script hashes `dev_explore_v2_2.py` and `dev_diag_c2_c4_s10.py` were recorded at report time):

| Artifact File | SHA-256 Digest |
|---|---|
| [`seq_organism_v2_2.py`](file:///Users/parzival/workspace/foundation-scratch/wseq_continuous_clock/seq_organism_v2_2.py) | `c91132ed09789c8265702eb8f9149e8c78a28745ff285af252558a988aa8ef6c` |
| [`run_v2_2.py`](file:///Users/parzival/workspace/foundation-scratch/wseq_continuous_clock/run_v2_2.py) | `50256859841e475deeb77a96874b65927d351afe4eaf05b0dc65441c21f5423c` |
| [`PREREG_LOCK.json`](file:///Users/parzival/workspace/foundation-scratch/wseq_continuous_clock/PREREG_LOCK.json) | `d61f4217562f44f77ec353112216b78cd2b2f0559bb3a704edaf65113f35c583` |
| [`dev_explore_v2_2.py`](file:///Users/parzival/workspace/foundation-scratch/wseq_continuous_clock/dev_explore_v2_2.py) | `8b19a64b70ec15c58c251c68ab2017eb046f55bced9591ab7383ae8f262d77ef` |
| [`dev_diag_c2_c4_s10.py`](file:///Users/parzival/workspace/foundation-scratch/wseq_continuous_clock/dev_diag_c2_c4_s10.py) | `200c6888dc106661d0d9188cc01a4dfae253a22d2abc10db8ef9f96a48c226fb` |
| [`results_dev.json`](file:///Users/parzival/workspace/foundation-scratch/wseq_continuous_clock/results_dev.json) | `ecbe9c177ec54575b491946d930fbf377c89b7c125ff8c14ffbe2330a0a23930` |
| [`results_fresh_shard_0_of_2.json`](file:///Users/parzival/workspace/foundation-scratch/wseq_continuous_clock/results_fresh_shard_0_of_2.json) | `97073fddb848620c2e556d5664ab637e7a2cd08e809d1d10f9e569d1cd922211` |
| [`results_fresh_shard_1_of_2.json`](file:///Users/parzival/workspace/foundation-scratch/wseq_continuous_clock/results_fresh_shard_1_of_2.json) | `bc4fc379245514c65e01c808baae166a5426829d723f64b004fbbb24a7a48805` |
| [`results_fresh.json`](file:///Users/parzival/workspace/foundation-scratch/wseq_continuous_clock/results_fresh.json) | `5bfb7373197a7bc039ad542ed68ec54c07885dac1c568b0f6aaeb59b28563063` |
| [`determinism_check.json`](file:///Users/parzival/workspace/foundation-scratch/wseq_continuous_clock/determinism_check.json) | `b985bafd50bc5f0790f548c132abb31abb03e19d7beea6df9b719b32fa22cc99` |
| [`generate_report.py`](file:///Users/parzival/workspace/foundation-scratch/wseq_continuous_clock/generate_report.py) | `3def6e5595e20b4ada4b3511570e6eb30730fab52de066c1da55f8ad8cd30750` |

