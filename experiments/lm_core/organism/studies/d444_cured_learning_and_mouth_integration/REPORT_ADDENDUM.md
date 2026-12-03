# Stage S10-A2 (`d444_cured_learning_and_mouth_integration`) — Superseding Dual-Family Adversarial Audit & Scoping Addendum

**OFFICIAL SUPERSEDING STATUS: `EARNED — UNANIMOUS DUAL-FAMILY APPROVE_WITH_SCOPING (0B / 0M)` (`3/3` Scoped Empirical Primaries `CLM-1..CLM-3` + `1/1` Verified Wave-23 Thm-3 Numerical Realization `CLM-4`)**

- **Audit Date:** 2026-12-03
- **Audited Commits:** Commit 1 pre-fresh lock `b229de1b7` (`17/17` SHA-256 verified) | Commit 2 sealed fresh `n = 20` `b34e60593`
- **External Referee (Family A — Claude Opus 5.5 `[1m]` `xhigh`):** R1 `MAJOR_REVISIONS` (`1B/4M/9m`, [`reviews/opus_r1_review.md`](reviews/opus_r1_review.md)) → **R2 `APPROVE_WITH_SCOPING` (`0B / 0M / 5m`)** ([`reviews/opus_r2_review.md`](reviews/opus_r2_review.md)); all 5 R2 text minors (`m1–m5`) polished below.
- **Internal Referee (Family B — Cold-Start Live-Probing Neon `xhigh`):** **R1 `APPROVE_WITH_SCOPING` (`0B / 1M / 4m`)** ([`reviews/neon_r1_review.md`](reviews/neon_r1_review.md)).
- **Custody Rule:** Zero locked files (`17/17` `PREREG_LOCK.json`) and zero sealed fresh artifacts (`results_d444.json`, `audit_extract.json`, `REPORT.md`, `artifacts/py_pyo_parity.json`) were edited. Wherever `REPORT.md` states broader or un-scoped claims, **this `REPORT_ADDENDUM.md` supersedes `REPORT.md`**.

---

## 1. Custody, Hygiene, Purity & Reproducibility (Unanimously Verified PASS)

Both referees independently verified every custody and statistical receipt:
- `run_d444.py --verify-lock`: **`17/17`** exact SHA-256 match (`lock_sha256 = e1a4382a...`); Commit 1 (`b229de1b7`) had `0` fresh files and Commit 2 (`b34e60593`) added strictly the `4` fresh files (`0` locked edits).
- AST & raw text across all `12` executed files: `0` bare `assert`s, `0` forbidden imports, `0` forbidden AST calls (`argmax..solve`, `eigh`, `svd`, `qr`, `det`) and `0` `"argmax"` strings in `d444_body.py`; live `sys.setprofile` on full fresh seed `44411` (`28.6M` traced calls) confirmed `0` `pickle` calls and `0` banned modules.
- Bit-exact `python3 == python3 -O == results_d444.json` parity confirmed on `44411` (`c3ac3f12...`) and `44420` (`743ba580...`).
- Bit-exact dev-grid reproduction confirmed (`selection_sha256 = 4682f94373d5...`).
- Exact `2^20` DP Wilcoxon + Holm + BH-FDR + Student-$t$ 95% CIs matched `audit_extract.json` identically.

---

## 2. Explicit Adoption of All 5 Opus 5.5 R1 Revisions + All R2 Minors (`m1–m5`) & Neon `M1/m1–m4`

### Revision #1 — Scope `CLM-3` (`MOUTH-1/3`) Strictly to Unbounded Linear-Alignment (`FiniteNudge`) EP (`Closes Opus B1, R2 m1–m2 & Neon M1`)
- **Retraction of over-broad prose in `REPORT.md` L81 & `d444_probes.py` L29–30, L1081–1083:** The claim that *"local saturation is specifically causal under skewed recurrent reverberation"* and that feedforward MSE calibration cures `d442 B1` for general EP rules is **formally retracted**.
- **Exact calibrated physical scope:**
  - Under **unbounded linear-alignment (`FiniteNudge`, $L = -\langle h, p \rangle$) EP** with `6×` Zipf skew and identical isotropic decay `(eta, wd)` on both blocks, **NO scalar isotropic decay can simultaneously achieve zero-input filler silence and rare-word reverberation**: Opus's 810-config sweep (`15 eta x 18 wd x 3 epochs`, `10` seeds) topped out at `joint = 0.152`, Neon's 396-config sweep topped out at `joint = 0.1733` (`rare <= 0.150` at `sil = 1.000`), and the locked `77`-pt dev grid gave `0.0000` joint (`rare = 0.4642, sil = 0.0000` for `Uncapped_DevGrid`) and `0.0758` joint (`rare = 0.0758, sil = 1.0000` for `Uncapped_BestSilent`) vs. **`LocalSpecCap_EP_Mouth = 0.9333` (`sil = 1.0000, rare = 0.9333`, `20/0/0`)**. Note also (`Opus R1 m4–m5, R2 m5`): locality is a pure-physics architectural choice avoiding `eigh`/`svd` (a non-local global spectral clip achieves `0.951`), `g_max = 0.82` is hand-set (smooth with no cliff), silence holds until `g_fill ≈ 1.05`, and the reverberation readout is a slow-decay persistence test (`g_rare >= 0.45`).
  - **Exploratory post-hoc Recurrent MSE-EP probes (NOT pre-registered; target amplitude `A` tuned by Opus on dev seeds and by Neon on fresh seeds `44411–44415`):** On the exact same `6×`-skewed recurrent task with self-limiting quadratic recurrent MSE-EP (`L = 1/2 ||h - A p||^2`) at `A = 2.0`, uncapped recurrent MSE-EP achieved `joint = 0.9467` (`sil = 1.000`, `10/5/5` vs. `LocalSpecCap`, Opus probe) and `0.9508` (`0.9567` at `200` epochs, Neon probe); even at `A = 1.0`, Opus measured `0.496` vs. `0.000`. These exploratory findings are **consistent with Wave 23 Lean 4 Theorem 1`(c)`** (which proves an abstract `mseFlow` remains bounded and subcritical under the explicit decay hypothesis $\lambda > (\|t\| + \|y_0 - t\|)/g_{\mathrm{crit}}$; note the probes ran at `wd = 0` outside that formal decay hypothesis, Neon's empirical fixed-point estimate $g^*(A)$ crosses $1.0$ at $A \approx 2.43$, and Neon logged a noise-driven excursion at `A = 2.0, wd = 0, 100` epochs with `silence = 0.830`, `max g_fill = 1.241`). Thus local Gershgorin capping serves both as a **strict causal necessity under unbounded `FiniteNudge` EP** AND as an **unconditional hard stability guarantee independent of target scale or noise excursions**.

### Revision #2 — Reclassify `G1`, `G5`, `G6` (& `G4` Construction Clauses) Into `unit_checks` & Withdraw `S4`, `S5` From the Secondary Family (`Closes Opus M1, M2 & R2 m4`)
- **Retraction of `REPORT.md` header claim `"Zero Analytic / Construction Tautologies"` across `6/6` empirical gates:**
  - Moved cleanly from `empirical_gates` to **`unit_checks` (analytic / deterministic / construction verifications: `14` original + `3` whole gates [`G1, G5, G6`] = `17/17`, plus `G4`'s two analytic/separate-task clauses noted as unit-level):**
    - `G1` (`clm1_obeta2_vs_obeta_empirical_scaling`: deterministic Taylor-order identity on noise-free settles),
    - `G5` (`clm4_adaptive_hard_gt_easy_and_budget_match`: analytically determined by Wave 23 Thm 3 with self-referenced `t_ceil`),
    - `G6` (`clm4_zero_contrast_cmin0_false_commit`: head-start rival always wins at `t = 1` by construction),
    - `G4`'s cap-enforced silence clause (`sil = 1.000` for all `g_max ∈ [0.30, 0.99]`) and separate feedforward MSE clause.
  - **Remaining strictly empirical falsifiable gates (`3/3` PASS):**
    1. `G2` (`clm1_eps_dose_response_and_sign_null`),
    2. `G3` (`clm2_oja_noisy_recovery_and_continual_cos`),
    3. `G4_empirical` (`clm3_finite_nudge_zipf_impossibility`: `LocalSpecCap` joint `0.9333` [`rare = 0.9333`] vs. `Uncapped_DevGrid` joint `0.0000` [`rare = 0.4642, sil = 0.0000`] & `Uncapped_BestSilent` joint `0.0758` [`rare = 0.0758, sil = 1.0000`]).
- **Secondary Family Pruning (`m = 6` → `m = 4` non-redundant secondaries):**
  - **`S4`** (`4 ×` `CLM-4` primary on `14/20` seeds, `r = 0.8636`) and **`S5`** (zero-variance `+1.0000` on every seed by construction) are **formally withdrawn** from the confirmatory secondary family.
  - Remaining **`4/4` strictly non-redundant directional BH-FDR secondaries (`m = 4`, `q = 0.05`):** `S1_devtuned` (`+0.0873`, `19/1/0`, `p = 3.815e-06`, `q_m4 = 3.815e-06`), `S2_reframed` (`+0.1937`, `20/0/0`, `q_m4 = 2.543e-06`), `S3` (`+0.8575`, `20/0/0`, `q_m4 = 2.543e-06`), `S6` (`+0.0175`, `20/0/0`, `q_m4 = 2.543e-06`).

### Revision #3 — Relabel `S1` to the Dev-Tuned Overlay Arm & Disclose Wider `CLM-1` Grid (`Closes Opus m1, m2 & Neon m1`)
- **`S1` re-anchored to the sealed dev-tuned comparator:** `s1_hardoff_vs_overlay16_devtuned_ref` (`HardOff_CenteredEP 0.7767` vs. independently dev-tuned `StaticOverlay_DevTuned_Eps16 0.6894`) = **`+0.087292` (`19/1/0`, exact `p = 3.815e-06`, BH `q_m4 = 3.815e-06`)**, superseding the matched-`(beta, eta)` `S1` value (`+0.125208`). The 5-point `ε` dose-response curve is mean-monotone (`0.7767 → 0.7685 → 0.7367 → 0.6515 → 0.5073`) and individually non-increasing on `6/20` seeds.
- **`CLM-1` wider-grid calibration (`Opus m2`, `Neon`):** Beyond the locked `6×6` grid (`+0.2025`), Opus's extended `11×9` uncentered grid finds `(beta=3.5, eta=0.38)` at `0.6237` (Neon's `80`-pt grid found `0.6104`), calibrating the compute-matched Centered vs. Uncentered EP advantage (`420 == 420` batch-settles) to **`+0.1529` (still `20/0/0`, `p = 1.91e-06`)**.

### Revision #4 — Reframe `S2` & Scope `CLM-2` (`LEARNING-3`) to Fixed Day-2 Duration ($\Sigma \eta$ Matched) (`Closes Opus M3, M4, m3, m8, m9, R2 m3, m5 & Neon m2`)
- **What survives within fixed Day-2 duration ($\Sigma \eta$ matched) scope (`CLM-2` Primary CONFIRMED):** With genuinely **identical uniform isotropic weight decay on all weights** (`1.89e-15` verified, zero decay exemption), **100% unlabeled pure-physics Oja/Stiefel subspace learning** (`r = 8` given a priori, `0` `svd`/`eigh`/`qr`, `0` antipodal pairs), and **exact `4,096 B` total `X + Y` byte parity**, `Protected_Orth_EP` (`0.9295` HMean) beats:
  - EVERY 4-pair `4,096 B` replay strategy (`+0.1418` locked; `+0.14` to `+0.20`, `20/0/0` across label centroids, superposition, k-means, random mixing, PCA+LS, and Neon's `135`-pt sweep),
  - **Float32 8-centroid replay at exact `4,096 B` (`+0.014`, `20/0/0` — Opus live probe!)**, and
  - Holds under amplitude-sensitive relative MSE (`0.42` vs. `0.59`, `Opus m8`, noting Day-1 amplitude shrinks `0.76 → 0.40` under uniform decay). Note also (`Opus m3, R2 m5`) that `Replay_Centroid_ComputeMatched`'s boundary pick `rf = 0.02` maps identically to `rf = 0.05` (`1/16` discrete batch floor at `d444_probes.py:846`).
- **Mandatory Horizon Scoping & `S2` Reframing:**
  1. **Fixed Day-2 duration ($\Sigma \eta$ matched) scope (`Opus M4, R2 m3`, `Neon m2`):** Wave 23 Lean 4 Theorem 2`(a)` covers only a **static rescaling `c • W`**, NOT uniform weight decay acting continuously while `U^⊥` keeps learning! Holding fixed `η` across longer Day-2 horizons (`12 → 24 → 48` epochs at `wd = 0.006`) decays `Protected`'s continual HMean (`0.9295 → 0.854 → 0.447`), whereas retuning `η ∝ 1/H` (keeping cumulative decay $\Sigma \eta \lambda$ matched) or setting `wd = 0` (`0.933–0.934`) preserves retention; by contrast, `8`-centroid replay (`2×` bytes) is horizon-stable, and switching `8`-centroid replay to separate additive learning rates narrows its gap to `Protected` from `0.053` to `0.015`.
  2. **`S2` reframing (`Opus M3`):** `S2` (`+0.1937` on the 4 blind `ker(Φ)` axes) measures **total Day-1 retention advantage on the blind subspace**, NOT pure isolation of `ker(Φ)` from the 4 replayed axes — because under mixed Day-2 conflict, optimal 4-centroid replay sets `rf = 0.05` (`b = 0` with separate rates), retaining only `0.794` even on its 4 replayed axes (`~2/3` of the gap appears on both halves, while forcing high `rf = 0.95` lifts the 4 replayed axes to `0.9957` and flips the 4 blind `ker(Φ)` axes to `-0.4720`).

### Revision #5 — Reclassify `CLM-4` Explicitly as a Numerical Realization of Wave 23 Theorem 3 (`Closes Opus M1, m3, m6 & R2 m5`)
- **`CLM-4` is formally scoped as a deterministic/low-noise (`σ√dt = 0.0046`) numerical instantiation of Wave 23 Theorem 3** (not an independent empirical discovery law), and **`REPORT.md` L84's `"Fixed Blind Threshold"` wording is formally retracted** because setting `c_min = 0.72` relies on knowing the head-start contrast ceiling `0.60` (`r_2/r_1 ∈ [1.8, 2.5]`; widening head-starts to `[4, 6]` drops accuracy to `0.01`).
- **Genuine numerical receipt retained:** Under identical raw max-amplitude readout on every arm, `Adaptive_LeaderContrast` (`mean_t = 46.98` ticks, `1.0000`) beats every fixed horizon `t <= 47` on `20/20` fresh seeds (including per-seed fresh oracle `max_{t <= 47} = 0.8346`, `20/0/0`), while fixed-budget readout requires `t = 72–74` (`+53–57%` more ticks) to reach `1.0000`. Note also `BestFixedT` and `FixedBudget_MeanT` both evaluate `t = 47` on independent RNG streams (`t = 47` sits at the upper edge of `[1..47]`).

### Documentation Precision Fixes (`Closes Opus m7 & Neon m3`)
- `CLM-3` dev grid is `7 × 11 = 77` points (`7` `eta` × `11` `wd`, not `70`); `CLM-2` `rf` grid has `8` values (`[0.02..0.90]`, not `6`); `CLM-1` matched compute is `420` batch-settles (`14 ep × 10 batches × 3 = 21 ep × 10 batches × 2`, not `42` at `d444_probes.py:11,145`); `REPORT.md` L56 reports `max` Oja orth error (`5.50e-16`, true mean `4.04e-16`); `G4` enforces `max_loop_gain < 0.85` at `run_d444.py:437` alongside silence and reverb.

---

## 3. Clean Final Scorecard of Stage S10-A2 (`d444` — Unanimous Dual-Family `APPROVE_WITH_SCOPING`, `0B / 0M`)

| Organ / Rung | Scoped Status | Calibrated Fresh `n = 20` Receipt |
|---|---|---|
| **`LEARNING-1/2` (`CLM-1`)** | **CONFIRMED (Empirical)** | Compute-matched (`420 == 420` batch-settles) Centered vs. Uncentered EP: `+0.2025` locked / **`+0.1529` vs. wider `11×9` grid (`20/0/0`)**; dev-tuned stationary overlay (`ε = 1.6`): **`+0.0873` (`19/1/0`, `p = 3.82e-6`, `q_m4 = 3.82e-6`)**; exact 5-block FD `cos = 1.000000000`. |
| **`LEARNING-3` (`CLM-2`)** | **CONFIRMED (Empirical, Fixed-Horizon Scoped)** | Unlabeled pure-physics Oja/Stiefel (`r = 8`, identical uniform decay, `4,096 B`) vs. every `4,096 B` 4-pair replay (`+0.1418` locked / `+0.14–0.20`, `20/0/0`) and float32 8-centroid `4,096 B` replay (**`+0.014`, `20/0/0`**) at fixed Day-2 duration ($\Sigma \eta$ matched). |
| **`MOUTH-1/3` (`CLM-3`)** | **CONFIRMED (Empirical, `FiniteNudge`-Scoped)** | Under unbounded `FiniteNudge` EP (`6×` Zipf skew), `LocalSpecCap = 0.9333` beats `77`-pt locked (`0.0000`/`0.0758`, `20/0/0`) and Opus's `810`-config uncapped sweep (`<= 0.152`, `10` seeds). *(Exploratory, not pre-registered: uncapped recurrent MSE-EP at tuned `A = 2.0` reaches `0.9467–0.9508`, consistent with Wave 23 Thm 1`(c)` under $\lambda > (\|t\|+\|y_0-t\|)/g_{\mathrm{crit}}$, with `wd = 0` noise excursion `sil = 0.830` at `100` ep.)* |
| **Wave 23 Thm 3 (`CLM-4`)** | **VERIFIED NUMERICAL REALIZATION** | Raw max-amplitude `Adaptive_LeaderContrast` (`46.98` ticks, `1.0000`) beats every fixed `t <= 47` (`20/0/0`, oracle `0.8346`; fixed needs `t = 72–74`); `S4`/`S5` withdrawn (`4/4` non-redundant BH-FDR secondaries); `G1/G5/G6` reclassified to `unit_checks` (`17/17` unit, `3/3` strictly empirical gates). |
