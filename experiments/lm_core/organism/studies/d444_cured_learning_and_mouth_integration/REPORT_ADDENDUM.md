# Stage S10-A2 (`d444_cured_learning_and_mouth_integration`) — Superseding Dual-Family Adversarial Audit & Scoping Addendum

**OFFICIAL SUPERSEDING STATUS: `EARNED (SCOPE-QUALIFIED — 3/3 EMPIRICAL PRIMARIES + 1/1 WAVE-23 THM-3 NUMERICAL REALIZATION; PENDING OPUS 5.5 R2 SIGN-OFF)`**

- **Audit Date:** 2026-12-03
- **Audited Commits:** Commit 1 pre-fresh lock `b229de1b7` (`17/17` SHA-256 verified) | Commit 2 sealed fresh `n = 20` `b34e60593`
- **External Referee (Family A — Claude Opus 5.5 `[1m]` `xhigh` R1):** `MAJOR_REVISIONS` (`1B / 4M / 9m`) — verbatim archive in [`reviews/opus_r1_review.md`](reviews/opus_r1_review.md). All 5 required revisions (`#1–#5` below) are formally adopted verbatim in this superseding addendum without modifying any locked code or sealed fresh artifact.
- **Internal Referee (Family B — Cold-Start Live-Probing Neon `xhigh` R1):** **`APPROVE_WITH_SCOPING`** (`0B / 1M / 4m`) — verbatim archive in [`reviews/neon_r1_review.md`](reviews/neon_r1_review.md).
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

## 2. Explicit Adoption of All 5 Opus 5.5 R1 Required Revisions (+ Neon `M1` & All Minors)

### Revision #1 — Scope `CLM-3` (`MOUTH-1/3`) Strictly to Unbounded Linear-Alignment (`FiniteNudge`) EP (`Closes Opus B1 & Neon M1`)
- **Retraction of over-broad prose in `REPORT.md` L81 & `d444_probes.py` L29–30, L1081–1083:** The claim that *"local saturation is specifically causal under skewed recurrent reverberation"* and that feedforward MSE calibration cures `d442 B1` for general EP rules is **formally retracted**.
- **Exact calibrated physical scope (matching Wave 23 Lean 4 Theorem 1`(c)` verbatim):**
  - Under **unbounded linear-alignment (`FiniteNudge`, $L = -\langle h, p \rangle$) EP** with `6×` Zipf skew and identical isotropic decay `(eta, wd)` on both blocks, **NO scalar isotropic decay can simultaneously achieve zero-input filler silence and rare-word reverberation**: Opus's 810-config sweep (`15 eta x 18 wd x 3 epochs`) topped out at `joint = 0.152`, Neon's 396-config sweep topped out at `joint = 0.1733` (`rare <= 0.150` at `sil = 1.000`), and the locked `77`-pt dev grid gave `0.0000` (`Uncapped_DevGrid`) / `0.0758` (`Uncapped_BestSilent`) vs. **`LocalSpecCap_EP_Mouth = 0.9333` (`sil = 1.0000, rare = 0.9333`, `20/0/0`)**. Note also (`Opus m4`): locality is a pure-physics architectural choice (avoiding `eigh`/`svd`), not uniquely required for the score itself (a non-local global spectral clip achieves `0.951`), and the reverberation readout is a slow-decay persistence test (`g_rare >= 0.45`, `Opus m5`).
  - Under **self-limiting quadratic recurrent MSE-EP** (`L = 1/2 ||h - A p||^2`) on the **exact same `6×`-skewed recurrent reverberation task** at subcritical target amplitude `A = 2.0` ($g^*(2.0) = 0.80 < g_{\mathrm{crit}} = 1.0$), **no cap is needed**: Opus measured uncapped recurrent MSE-EP at **`joint = 0.9467` (`sil = 1.000`, `10/5/5` vs. `LocalSpecCap`)**, and Neon measured **`0.9508`** (`0.9567` at `200` epochs; even at `A = 1.0`, `0.496` vs. `0.000`). This empirically confirms Wave 23 Lean 4 Theorem 1`(c)`'s exact dichotomy: bounded MSE-EP self-limits naturally whenever $g^*(A) < g_{\mathrm{crit}}$ (crossing $1.0$ only at supercritical target amplitudes $A \ge 2.5$), whereas unbounded `FiniteNudge` / linear-alignment EP requires spectral/row-norm capping!

### Revision #2 — Reclassify `G1`, `G5`, `G6` (& `G4` Construction Clauses) Into `unit_checks` & Withdraw `S4`, `S5` From the Secondary Family (`Closes Opus M1 & M2`)
- **Retraction of `REPORT.md` header claim `"Zero Analytic / Construction Tautologies"` across `6/6` empirical gates:**
  - Moved cleanly to **`unit_checks` (analytic / deterministic / construction verifications, now `17/17`):**
    - `G1` (`clm1_obeta2_vs_obeta_empirical_scaling`: deterministic Taylor-order identity on noise-free settles),
    - `G5` (`clm4_adaptive_hard_gt_easy_and_budget_match`: analytically determined by Wave 23 Thm 3 with self-referenced `t_ceil`),
    - `G6` (`clm4_zero_contrast_cmin0_false_commit`: head-start rival always wins at `t = 1` by construction),
    - `G4`'s cap-enforced silence clause (`sil = 1.000` for all `g_max ∈ [0.30, 0.99]`) and separate feedforward MSE clause.
  - **Remaining strictly empirical falsifiable gates (`3/3` PASS):**
    1. `G2` (`clm1_eps_dose_response_and_sign_null`),
    2. `G3` (`clm2_oja_noisy_recovery_and_continual_cos`),
    3. `G4_empirical` (`clm3_finite_nudge_zipf_impossibility`: `LocalSpecCap` rare reverb `0.9333` vs. `Uncapped_DevGrid` `0.0000` & `Uncapped_BestSilent` `0.0758`).
- **Secondary Family Pruning (`m = 6` → `m = 4` non-redundant secondaries):**
  - **`S4`** (`4 ×` `CLM-4` primary on `13/20` seeds, `r = 0.8636`) and **`S5`** (zero-variance `+1.0000` on every seed by construction) are **formally withdrawn** from the confirmatory secondary family.
  - Remaining **`4/4` strictly non-redundant directional BH-FDR secondaries (`m = 4`, `q = 0.05`):** `S1_devtuned` (`+0.0873`, `19/1/0`, `p = 3.815e-06`, `q_m4 = 3.815e-06`), `S2_reframed` (`+0.1937`, `20/0/0`, `q_m4 = 2.543e-06`), `S3` (`+0.8575`, `20/0/0`, `q_m4 = 2.543e-06`), `S6` (`+0.0175`, `20/0/0`, `q_m4 = 2.543e-06`).

### Revision #3 — Relabel `S1` to the Dev-Tuned Overlay Arm & Disclose Wider `CLM-1` Grid (`Closes Opus m1, m2 & Neon m1`)
- **`S1` re-anchored to the sealed dev-tuned comparator:** `s1_hardoff_vs_overlay16_devtuned_ref` (`HardOff_CenteredEP 0.7767` vs. independently dev-tuned `StaticOverlay_DevTuned_Eps16 0.6894`) = **`+0.0873` (`19/1/0`, exact `p = 3.815e-06`, BH `q_m4 = 3.815e-06`)**, superseding the matched-`(beta, eta)` `S1` value (`+0.1252`). Note also that the 5-point `ε` dose-response curve is mean-monotone (`0.7767 → 0.7685 → 0.7367 → 0.6515 → 0.5073`) and individually non-increasing on `6/20` seeds.
- **`CLM-1` wider-grid calibration (`Opus m2`, `Neon`):** Beyond the locked `6×6` grid (`+0.2025`), Opus's extended `11×9` uncentered grid finds `(beta=3.5, eta=0.38)` at `0.6237` (Neon's `80`-pt grid found `0.6104`), calibrating the compute-matched Centered vs. Uncentered EP advantage (`420 == 420` batch-settles) to **`+0.1529` (still `20/0/0`, `p = 1.91e-06`)**.

### Revision #4 — Reframe `S2` & Scope `CLM-2` (`LEARNING-3`) to Fixed Day-2 Duration ($\Sigma \eta$ Matched) (`Closes Opus M3, M4, m8, m9 & Neon m2`)
- **What survives unconditionally (`CLM-2` Primary CONFIRMED):** With genuinely **identical uniform isotropic weight decay on all weights** (`1.89e-15` verified, zero decay exemption), **100% unlabeled pure-physics Oja/Stiefel subspace learning** (`r = 8` given a priori, `0` `svd`/`eigh`/`qr`, `0` antipodal pairs), and **exact `4,096 B` total `X + Y` byte parity**, `Protected_Orth_EP` (`0.9295` HMean) beats:
  - EVERY 4-pair `4,096 B` replay strategy (`+0.1418` locked; `+0.14` to `+0.20`, `20/0/0` across label centroids, superposition, k-means, random mixing, PCA+LS, and Neon's `135`-pt sweep),
  - **Float32 8-centroid replay at exact `4,096 B` (`+0.014`, `20/0/0` — Opus live probe!)**, and
  - Holds under amplitude-sensitive relative MSE (`0.42` vs. `0.59`, `Opus m8`, noting Day-1 amplitude shrinks `0.76 → 0.40` under uniform decay).
- **Mandatory Scoping & `S2` Reframing:**
  1. **Fixed Day-2 duration ($\Sigma \eta$ matched) scope (`Opus M4`, `Neon m2`):** Because uniform isotropic weight decay acts continuously on `W` while `U^⊥` learns, holding fixed `η` across longer horizons (`12 → 24 → 48` Day-2 epochs) decays `Protected`'s `U`-component norm (`0.9295 → 0.854 → 0.447` at `wd = 0.006`), whereas retuning `η ∝ 1/H` (keeping cumulative decay $\Sigma \eta \lambda$ matched) or setting `wd = 0` (`0.9330–0.934`) preserves retention; by contrast, `8`-centroid replay (`2×` bytes) is horizon-stable, and switching `8`-centroid replay to separate additive learning rates narrows its gap to `Protected` from `0.053` to `0.015`.
  2. **`S2` reframing (`Opus M3`):** `S2` (`+0.1937` on the 4 blind `ker(Φ)` axes) measures **total Day-1 retention advantage on the blind subspace**, NOT pure isolation of `ker(Φ)` from the 4 replayed axes — because under mixed Day-2 conflict, optimal 4-centroid replay sets `rf = 0.05` (`b = 0` with separate rates), retaining only `0.794` even on its 4 replayed axes (`~2/3` of the gap appears on both halves, while forcing high `rf = 0.95` lifts the 4 replayed axes to `0.9957` and flips the 4 blind `ker(Φ)` axes to `-0.4720`).

### Revision #5 — Reclassify `CLM-4` Explicitly as a Numerical Realization of Wave 23 Theorem 3 (`Closes Opus M1, m3, m6`)
- **`CLM-4` is formally scoped as a deterministic/low-noise (`σ√dt ≈ 0.005`) numerical instantiation of Wave 23 Theorem 3** (not an independent empirical discovery law): because `c_min = 0.72` sits above the known head-start contrast ceiling `0.60` (`r_2/r_1 ∈ [1.8, 2.5]`), `Adaptive = 1.0000` and `ZeroContrast_Cmin0 = 0.0000` follow directly from Theorem 3 (widening head-starts to `[4, 6]` drops accuracy to `0.01`, confirming the exact threshold boundary).
- **Genuine numerical receipt retained:** Under identical raw max-amplitude readout on every arm, `Adaptive_LeaderContrast` (`mean_t = 46.98` ticks) beats every fixed horizon `t <= 47` on `20/20` fresh seeds (including per-seed fresh oracle `max_{t <= 47} = 0.8346`, `20/0/0`), while fixed-budget readout requires `t = 72–74` (`+53–57%` more ticks) to reach `1.0000`. Note also `BestFixedT` and `FixedBudget_MeanT` both evaluate `t = 47` on independent RNG streams (`t = 47` hits the upper edge of `[1..47]`), and `Replay_Centroid_ComputeMatched` hits `rf = 0.02` (`1/16` discrete batch floor, `Opus m3`).

### Documentation Precision Fixes (`Closes Opus m7 & Neon m3`)
- `CLM-3` dev grid is `7 × 11 = 77` points (`7` `eta` × `11` `wd`, not `70`); `CLM-2` `rf` grid has `8` values (`[0.02..0.90]`, not `6`); `CLM-1` matched compute is `420` batch-settles (`14 ep × 10 batches × 3 = 21 ep × 10 batches × 2`, not `42`); `REPORT.md` L56 reports `max` Oja orth error (`5.50e-16`, true mean `4.04e-16`); `G4` enforces `max_loop_gain < 0.85` alongside silence and reverb.

---

## 3. Clean Final Scorecard of Stage S10-A2 (`d444`)

| Organ / Rung | Scoped Status | Calibrated Fresh `n = 20` Receipt |
|---|---|---|
| **`LEARNING-1/2` (`CLM-1`)** | **CONFIRMED (Empirical)** | Compute-matched (`420 == 420` batch-settles) Centered vs. Uncentered EP: `+0.2025` locked / **`+0.1529` vs. wider `11×9` grid (`20/0/0`)**; dev-tuned stationary overlay (`ε = 1.6`): **`+0.0873` (`19/1/0`, `p = 3.82e-6`)**; exact 5-block FD `cos = 1.000000000`. |
| **`LEARNING-3` (`CLM-2`)** | **CONFIRMED (Empirical, Fixed-Horizon Scoped)** | Unlabeled pure-physics Oja/Stiefel (`r = 8`, identical uniform decay, `4,096 B`) vs. every `4,096 B` 4-pair replay (`+0.1418` locked / `+0.14–0.20`, `20/0/0`) and float32 8-centroid `4,096 B` replay (**`+0.014`, `20/0/0`**) at fixed Day-2 duration ($\Sigma \eta$ matched). |
| **`MOUTH-1/3` (`CLM-3`)** | **CONFIRMED (Empirical, `FiniteNudge`-Scoped)** | Under unbounded `FiniteNudge` EP (`6×` Zipf skew), `LocalSpecCap = 0.9333` beats `77`-pt locked (`0.0000`/`0.0758`) and `810`-pt uncapped (`<= 0.152`, `20/0/0`); under self-limiting recurrent MSE-EP (`A = 2.0`), uncapped reaches `0.9467–0.9508` with zero cap needed (confirming Wave 23 Thm 1`(c)`). |
| **Wave 23 Thm 3 (`CLM-4`)** | **VERIFIED NUMERICAL REALIZATION** | Raw max-amplitude `Adaptive_LeaderContrast` (`46.98` ticks, `1.0000`) beats every fixed `t <= 47` (`20/0/0`, oracle `0.8346`; fixed needs `t = 72–74`); `S4`/`S5` withdrawn from confirmatory secondaries; `G1/G5/G6` reclassified to `unit_checks` (`17/17` unit, `3/3` strictly empirical gates). |
