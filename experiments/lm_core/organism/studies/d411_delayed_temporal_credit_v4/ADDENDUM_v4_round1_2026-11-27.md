# Post-Lock Unlocked Addendum — Wave 6 Track 6C (`d411_delayed_temporal_credit_v4`)

- **Date:** 2026-11-27
- **Status:** Unlocked interpretive & diagnostic addendum addressing every finding (`M1–M3`, `TEMPORAL-1` clarification, and disclosures `m1–m13`) from Opus 5.5 Round-1 Audit (`reviews/opus55_r1_review.md`).
- **Strict Immutability Guarantee:** ZERO locked files (`temporal_credit_tasks.py`, `oscillator_credit_engine.py`, `dev_sweep_d411_v4.py`, `run_d411_temporal_credit_v4.py`, `generate_report.py`, `dev_sweep_d411_v4.json`), `PREREG_LOCK.json`, `results_d411_v4.json`, `results_d411_v4_progress.jsonl`, or `REPORT.md` were edited after lock creation (`2026-11-27T19:16:39Z`). All pre-registered per-rung verdicts (`TEMPORAL-1 = CONFIRMED`, `TEMPORAL-2 = CONFIRMED`, `TEMPORAL-3 = CONFIRMED`) remain unchanged; this addendum corrects and calibrates what those verdicts scientifically establish.
- **Supplementary Post-Hoc File:** `exploratory_v4_r1_diagnostics.json` (read-only post-hoc computation from `results_d411_v4.json`; does not modify any locked artifact or verdict).

---

## 1. `M1` (`TEMPORAL-2`): Retraction of Hardcoded `kappa` Claim & Effective-Learning-Rate Interpretation

1. **Explicit Retraction:** The sentence in `REPORT.md` §4 stating *"graded causal dependence is established by `kappa in {0.25, 0.50}` (`S10`, `S11`)"* is **retracted**. It was a hardcoded prose string in `generate_report.py` that is contradicted by the data:
   - `S11` (`kappa = 1.00 - kappa = 0.25`) is **null** (`+0.0202`, exact DP `p = 0.3533`, BH `q = 0.4297`).
   - The empirical `kappa` curve is flat and non-monotone across positive `kappa`: `kappa = 0.00` gives `0.2968` (chance / zero update norm), `kappa = 0.25` gives `0.8275`, `kappa = 0.50` gives `0.8220`, and `kappa = 1.00` gives `0.8478`.
   - `S10` (`kappa = 0.50 - 0.00 = +0.5252`) therefore contrasts learning against zero-update non-learning, not a graded dose-response curve.
2. **Calibrated Mechanistic Finding (Single Effective-Learning-Rate Curve):** Across all Task A conditions, held-out accuracy collapses onto a single monotone function of effective step size `lr_eff = lr * gamma_e^Delta * kappa` (independent of delay `Delta` and distractor exposure):

| Condition | `lr_eff = lr * gamma_e^Delta * kappa` | Mean Held-Out Acc ± SD (`n = 20`) |
|---|---:|---:|
| `Delta = 32, gamma_e = 0.80` | `1.58e-05` | `0.3438 ± 0.1108` |
| `Delta = 16, gamma_e = 0.80` | `5.63e-04` | `0.7632 ± 0.1128` |
| `Delta = 0, lr * 0.80^16` (Opus R2 delay-equiv) | `5.63e-04` | `0.7622 ± 0.1372` |
| `Delta = 32, gamma_e = 0.90` | `6.87e-04` | `0.7913 ± 0.1330` |
| `Delta = 4, kappa = 0.25` | `2.05e-03` | `0.8275 ± 0.0858` |
| `Delta = 4, kappa = 0.50` | `4.10e-03` | `0.8220 ± 0.1297` |
| `Delta = 6, gamma_e = 0.80` | `5.24e-03` | `0.8515 ± 0.1090` |
| `Delta = 4, gamma_e = 0.80` | `8.19e-03` | `0.8478 ± 0.1102` |
| `Delta = 2, gamma_e = 0.80` | `1.28e-02` | `0.8295 ± 0.1224` |
| `Delta = 0, gamma_e = 0.80` | `2.00e-02` | `0.8635 ± 0.0883` |
| `Delta = 32, gamma_e = 1.00` | `2.00e-02` | `0.8637 ± 0.1039` |

- **Scientific Interpretation:** A 32-step distractor-filled delay at `gamma_e = 1.00` (`0.8637`) incurs zero accuracy loss relative to immediate reward at `Delta = 0` (`0.8635`), and `S5` (`Delta=0` with `lr * 0.80^16` vs `Delta=16`) yields `-0.0010` (`95% CI [-0.0343, +0.0323]`, `p = 0.8825` — consistent with pure learning-rate attenuation; formal equivalence is not claimed because no TOST margin was pre-registered, though the 95% CI excludes differences exceeding `~0.035`).
- **Scope Boundary:** Because the commit-gated eligibility trace is a 144-float digital buffer storing the commit-slot centered EP score outside the fast oscillator phases, it is completely insulated from fast-phase erasure. `TEMPORAL-2` therefore establishes that **strictly forward-in-time, bond-local discounted REINFORCE via centered EP works reliably on the reciprocal Kuramoto body**; it does **not** test whether the physical oscillator substrate itself stores memory across distractors.

---

## 2. `M2` (`TEMPORAL-3`): Re-Anchoring `M_SR` Necessity on `S28` & Reporting the `0.50` Cue-Blind Floor

1. **Honest Characterization of `TC5`:** Because Phase R1 updates only `w_R` and `EP_MF_Q` never reads `w_R`, `EP_MF_Q`'s cached Q-values encode the pre-flip rewards and its offline consolidation reinforces the old (now-wrong) routes (`post = 0.0457`). Moreover, dev calibration (`101–105`) already showed `EP_MF_Q` near `0.008` vs `EP_SR_PermutedM` near `0.214`. Thus **`TC5` (`+0.8540`, `20/20`, Holm `p = 9.54e-06`) establishes that offline SR-guided distillation into physical body `W` outperforms a model-free comparator that is guaranteed to fail under Hop-2-only reward revaluation** — `TC5` alone does NOT isolate transition alignment in `M_SR`.
2. **Where `M_SR` Necessity Actually Rests (`S28`):** The stringent, norm-matched causal isolation of learned transition alignment in `M_SR[u]` is pre-registered secondary contrast **`S28` (`EP_SR` vs `EP_SR_PermutedM`)**: **`+0.6058`** (`95% CI [+0.5110, +0.7005]`, `20/20` positive, exact DP `p = 1.91e-06`, BH `q = 3.18e-06`, BY `q = 1.40e-05`), matched on starting physical body `W_sr`, revalued `w_R_reval`, 732 parameter count, offline replay stream, and offline EP bond update norm (`0.02625` vs `0.02228`).
3. **Post-Hoc Comparison Against the `0.50` Cue-Blind Floor (Latin Square):** Under the Latin-square transition table, any cue-blind constant action achieves `0.500` new-viable accuracy (whereas `EP_MF_Q` at `0.0457` and `EP_SR_PermutedM` at `0.2940` sit below `0.500` because they start from an entrenched pre-flip body). Post-hoc, unadjusted test of `EP_SR_post - 0.500` (`exploratory_v4_r1_diagnostics.json`):
   - **Mean above cue-blind floor:** `+0.3998` (`95% CI [+0.3213, +0.4782]`), **`19/19` non-zero seeds positive** (1 exact tie at `0.500`), exact DP `p = 3.81e-06` (`2 / 524288`).
   - **Per-seed resolution tiers (4 Hop-1 prototypes → steps of `0.25`):**
     - `14/20` seeds reach `>= 0.995` (all 4 Hop-1 cues switched),
     - `4/20` seeds (`641, 642, 651, 654`) reach `0.750` (3/4 cues switched),
     - **`2/20` seeds (`650` at `0.500`, `652` at `0.515`) show no cue-specific revaluation beyond the `0.50` cue-blind floor** (only 2/4 cues switched).

---

## 3. `M3` (`TEMPORAL-3`): Reframing `EP_SR_LaggedCritic` & Untested `EP_SR` Consolidation Ceiling

1. **Retraction of "Remarkably… therefore" Prose:** The sentence in `REPORT.md` §8 describing `EP_SR_LaggedCritic`'s `1.0000` revaluation as *"Remarkably… therefore… a clean demonstration of latent transition learning"* is reframed: because the `M_SR[u]` TD target `z_1 + gamma_sr * z_2` contains **no reward term**, reward-free transition acquisition in `EP_SR_LaggedCritic` holds **by construction**.
2. **Untested `EP_SR` Consolidation Ceiling (`0.900` vs `1.000`):** The gap between `EP_SR_LaggedCritic` (`1.0000` on `20/20` seeds) and `EP_SR` (`0.8998`, with 6 seeds below `0.99`) reveals an untested ceiling on `EP_SR` policy rewiring with two candidate causes: (a) reduced exploration coverage in `EP_SR` (median `min_x0_u1_visits = 5.5`, min `0`, vs `EP_SR_LaggedCritic` median `14.0`, min `1`), and/or (b) **pre-flip body entrenchment** in `W_sr` (93.5% old-viable basins vs near-random 52.8% in `EP_SR_LaggedCritic`) resisting 400 steps of offline EP consolidation. Post-hoc exploratory inspection (`exploratory_v4_r1_diagnostics.json`) notes that zero-shot `Q_SR_reval` already scores `1.0000` on all `20/20` seeds (including `650` and `652`, whose `min_x0_u1_visits` were `10` and `13`, above the cohort median; Spearman `rho(min_visits, post_acc) = -0.51`, `p = 0.022`), pointing toward pre-flip body entrenchment rather than missing `M_SR` coverage, though this remains **untested** without a dedicated controlled experiment.

---

## 4. `TEMPORAL-1` Clarification & Post-Hoc Per-Action $O(\beta^2)$ Ratios

1. **Exact Basis of Confirmation:** Across all `320` action-checks (`20 seeds × 4 actions × {direct_cost, boltzmann_score} × {W0, W_trained}`), **`0/320` entered the quadratic-ratio branch** because every single action had `rel_err(0.002) <= 1e-4` (worst case `6.79e-05` on `W0`, `8.66e-05` on `W_trained` — `10x` tighter than v3's `1e-3` tolerance, with `min_cos(0.001) >= 1 - 2.5e-10`). Accordingly, **`TEMPORAL-1` is confirmed through the pre-registered parity branch (`rel(0.002) <= 1e-4` and `cos(0.001) >= 0.9999`); the quadratic-ratio branch was invoked `0/320` times.**
2. **Post-Hoc Descriptive Per-Action `rel_004 / rel_002` and `rel_002 / rel_001` Ratios (`exploratory_v4_r1_diagnostics.json`, NOT pre-registered):**

| Body & Objective (`80` actions each) | `min cos(0.001)` | `max rel(0.004 / 0.002 / 0.001)` | Per-Action `rel_004 / rel_002` Median `[Q25, Q75]` (Min / Max) | `rel_004/002` in `[3.5, 4.5]` (`[3.2, 5.0]`) | Per-Action `rel_002 / rel_001` Median `[Q25, Q75]` |
|---|---:|---|---|---:|---|
| `W0` Direct Cost | `0.999999999957` | `1.20e-4 / 2.99e-5 / 1.07e-5` | `3.78 [3.45, 4.01]` (`2.57 / 4.62`) | `55/80` (`67/80`) | `2.11 [1.48, 2.85]` |
| `W0` Boltzmann Score | `0.999999999872` | `2.64e-4 / 6.79e-5 / 1.93e-5` | `3.81 [3.31, 4.01]` (`0.97 / 4.45`) | `57/80` (`61/80`) | `2.72 [1.34, 3.52]` |
| `W_trained` Direct Cost | `0.999999999964` | `9.04e-5 / 2.39e-5 / 1.02e-5` | `3.42 [2.72, 3.79]` (`1.57 / 4.47`) | `37/80` (`46/80`) | `1.53 [1.24, 2.20]` |
| `W_trained` Boltzmann Score | `0.999999999754` | `3.42e-4 / 8.66e-5 / 2.31e-5` | `3.78 [2.47, 3.98]` (`1.00 / 4.52`) | `52/80` (`56/80`) | `2.35 [1.18, 3.20]` |

Actions whose `rel_002` sits near `1e-6–1e-5` ride on the additive central-FD/solver floor (~few `1e-6`), explaining why `rel_004/rel_002` clusters tightly near `3.8–4.0` while `rel_002/rel_001` attenuates toward `1.5–2.7` below the `1e-4` floor.

---

## 5. Required Methodological Disclosures (`m1–m13`)

- **`m5` (`S4` / `S5` RNG streams):** While `W0` and the 8 cue prototypes are shared across `Delta` conditions on a seed, the episode cue/noise tensors and action-sampling uniforms are keyed on `delta` (`delta * 997`, `delta_val * 131`). Thus `S4` and `S5` are shared-initial-body comparisons, not paired-trajectory comparisons.
- **`m7` (Settling non-convergence maxima & per-seed fragility, `N2`):** Mean non-convergence at `PROD_MAX_STEPS = 5000` is `<= 0.329%` across all 14 reported arm×task conditions, but per-seed maxima exceed `0.5%` in `11/14` conditions (highest `1.366%` on Task A `EP_SR`). In `max_steps = 10000` sensitivity runs (seeds `641–643`), Task A `EP_Elig` shifts by up to one cue (`±0.125`: seed `641` `0.750 → 0.875`, seed `642` `0.750 → 0.690`), confirming that single-seed Task A values remain sensitive at `~±0.125` while all large primary effects (`TC1–TC5`, `+0.55` to `+0.85`) remain unaffected.
- **`m9` (Fixed-reward `M_SR` inertness):** During fixed-reward Task B training, `M_SR` enters the Hop-1 policy gradient exclusively through the policy-weighted baseline `V_bar(z_1)`. Because a state-only baseline does not change the expected policy gradient, the nulls `S14, S15, S17, S24, S25` are expected by construction.
- **`m10` (`EP_TD_noSR` zero-update null & `W_DECAY` shrinkage during consolidation):** In Phase R3 offline consolidation, `EP_TD_noSR` (`M = I`) has action-independent Q-values and therefore zero advantage (`upd_norm = 1.64e-18`), making it a zero-update null by construction. Its `+0.0082` post-minus-pre drift arises from `400` steps of `W_DECAY = 0.0005` shrinking `W` by `0.9995^400 ≈ 0.819x` across every arm (a decay shrinkage not included in the `upd_norm` column).
- **`m11` (Third harness port — offline replay stream):** In addition to the harness-provided `g_commit` and Hop-2 TD timing ports, Phase R3 offline consolidation receives a harness-provided fresh stream of 400 Hop-1 sensory samples drawn from the true Hop-1 codebook (`reval_offline`).
- **`m1`, `m2`, `m3`, `m4`, `m6`, `m8`, `m12`, `m13`:**
  - The hash chain is self-attested (not anchored to a pre-run git commit); `dev_sweep_d411_v4.json` embeds the engine/task SHAs but not `dev_sweep_d411_v4.py`'s SHA (`3530d96af46490eaf2d1556193d67767cefa073b4e948e54894aae7e31005fcf`); `all_hashes_match` in `generate_report.py` prints `True` after `_require` assertions pass rather than computing a boolean accumulator; full SHA-256 digests including `determinism_seed641_opt0.json` and `opt1.json` are recorded in `exploratory_v4_r1_diagnostics.json`.
  - Engine docstring line 79 mentions `<0.35%` from seed 101 `Delta=4` profiling, whereas dev seed 101 `Delta=2` reached `0.4125%`.
  - Mutation 1 (`uncentered`) has worst-case `cos = 0.9857` (margin `0.0043` below `0.99`), which is softmax-peakedness dependent and should be tested across multiple states in future designs.
  - `BPTT_Ref` in Task A computes `advantage * grad log P(a_0)` at `t = 0` from a stored episode (an offline-replay function-approximator reference, not a delayed temporal-credit mechanism); Task A primaries (`TC1, TC2, TC4`) compare against zero-aligned-signal controls (`NoElig, LaggedElig, TraceZero`).
  - Because `EP_Elig` and `EP_SR` both selected `gamma_e = 0.80` on dev, `S16 == S15` and `S23 == S22` (effective unique secondary family size is `43`, so `m = 45` BH/BY is slightly conservative); `S30` logs `t_stat = 0` when `sd = 0`; per-seed revaluation accuracy has `1/4` resolution (4 Hop-1 prototypes); `is_physical_organism: True` denotes the hybrid reciprocal physical body + digital forward controller rather than purely analog memory.

---

## 6. Round-2 Errata (2026-11-27, Per `reviews/opus55_r2_signoff.md` §5–§6)

Per Opus 5.5 Round-2 Sign-Off (`SIGN-OFF PASS` across `TEMPORAL-1`, `TEMPORAL-2`, `TEMPORAL-3`, and overall v4 closure), the following six wording and citation errata clarify the unlocked addendum above without modifying any locked artifact, code file, results JSON, or `REPORT.md`:

- **`n1` (§1 `lr_eff` wording):** Replace "single monotone function" and "zero accuracy loss" with: held-out accuracy follows a single saturating curve in `lr_eff = lr * gamma_e^Delta * kappa` within seed-level noise (~1 SE `≈ 0.025`; three small sub-1-SE inversions occur at `2.05e-3 → 4.10e-3` `-0.0055`, `5.24e-3 → 8.19e-3` `-0.0038`, and `8.19e-3 → 1.28e-2` `-0.018`), directly matched at `S5` (`-0.0010`) and `Delta=0` vs `Delta=32, gamma_e=1.0` (`+0.0002`). This collapse is expected by construction for a commit-gated digital buffer and confirms no `Delta`-dependent implementation leak.
- **`n2` (§2 `S28` norm & floor wording):** Replace "norm-matched" with "comparable offline EP update norm" (`0.02625` vs `0.02228`, ratio `0.85`). Report both `S28 = +0.6058` (`EP_SR` vs `EP_SR_PermutedM`, which includes `EP_SR_PermutedM` finishing `0.206` below the `0.50` cue-blind floor) AND `EP_SR`'s margin above the `0.50` cue-blind floor (`+0.3998`, `95% CI [+0.3213, +0.4782]`, `19/19` non-tied seeds, exact DP `p = 3.81e-06`).
- **`n3` (§3.2 `EP_SR` stall interpretation):** Replace "pointing toward pre-flip body entrenchment rather than missing `M_SR` coverage" with: **coverage is disfavored (`rho = -0.51`, `p = 0.022` on heavily tied post-hoc data), and the cause of the `6/20` stall remains unknown / untested** (pre-flip old-viable rate is `0.944` on the 6 stalled seeds vs `0.931` on the other 14).
- **`n4` (§3.2 `Q_SR_reval` citation):** The figure `zeroshot_critic_gated_sr_new_viable_acc = 1.0000` on `20/20` seeds comes from `audit_extract.json` (`revaluation_diagnostics.zeroshot_qsr_new_viable`, min `1.0`, max `1.0`) and `results_d411_v4.json` (`per_seed[*].revaluation_suite.zeroshot_critic_gated_sr_new_viable_acc`), NOT `exploratory_v4_r1_diagnostics.json`.
- **`n5` (§4 `TEMPORAL-1` ratio prose & exact parity rule):** Replace "clusters tightly near `3.8–4.0`" with the exact table figures (`W_trained` direct cost median `3.42`, IQR `[2.72, 3.79]`, `37/80` in `[3.5, 4.5]`; worst-error maxima ratios `max_rel_004/max_rel_002` are `4.03, 3.89, 3.78, 3.95`). Replace "below the `1e-4` floor" with "below the `1e-4` branch threshold" (the FD/solver floor is `~1e-6`). Exact locked parity-branch rule (`PREREG_LOCK.json`): `cos(beta=0.001) >= 0.9999` AND (`if rel_err(0.002) <= 1e-4: rel_err(0.001) <= 1e-3`, met with `> 40x` margin since `max rel_err(0.001) = 2.31e-05`).
- **`n6` (§5 `m13` wording):** `EP_Elig` selected `gamma_e = 0.80` from `{0.75, 0.80, 0.85}`, whereas `EP_SR`'s `gamma_e = 0.80` was fixed in the dev grid (not selected).
