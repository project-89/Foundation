---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003z
version: 1.0.0
last_updated: 2026-12-18
status: complete
author: Neon
contributors: [Astra]

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-program-001
    relationship: updates
  - doc_id: coherence-bridge-003z-001
    relationship: reports
child_docs: []
related_docs:
  - doc_id: coherence-bridge-review-003z
    relationship: verified_by

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [CliffordCLR, zero-support persistence, shock attenuation, skew coherence gradient, parity cancellation]

# SYNCHRONIZATION
last_sync: 2026-12-18
sync_notes: Report CB-003Z confirmatory results, post-lock nonlinear fidelity, parity cancellation, differential shock attenuation, and CB-004 handoff diagnostics.
---

# Can a whisper-quiet interior trickle hold an unsupported living slab flat, absorb a shock, and sculpt a reversible coherence slope?

## Conceptual Story

### 1. What we were testing
After our previous experiment showed that gentle interior pacing can hold a living lattice's outer walls up even after external wall support is switched completely off — and that stopping the pulses makes the walls drift smoothly downward — we tested three bold extensions over a much longer zero-support stretch:
- Can keeping a tiny, steady maintenance trickle running in the interior arrest that downward drift, beat spending the same maintenance allowance in widely spaced bursts, and lose its advantage when actuator travel is locked to the burst control?
- If we hit the unsupported walls with a sudden downward shock while external support stays completely off, does the trickle-held slab absorb the disturbance like a normally supported slab instead of collapsing?
- Instead of pushing both walls equally, can we add an orthogonal antisymmetric interior rhythm to tilt coherence cleanly from one side of the slab to the other — and mirror-invert that slope on the exact same starts with identical effort — creating a clean, steady, boundary-free coherence slope for our upcoming probe-and-clock universality test?

### 2. Did it pass, fail, or come back mixed?
**The results came back decisively mixed in the single most illuminating way possible:**
- **Every single one of our nine preregistered statistical comparisons passed by an overwhelming landslide** — seven of them by a clean sweep on every single independent start. Continuous gentle trickle crushed both stopping early and the strongest three-burst maintenance schedule; locking actuator travel reversed the win in both the flat-holding and gradient channels; the shocked zero-support slab beat shocked coasting on every start and genuinely attenuated the disturbance; and the antisymmetric interior rhythm sculpted and cleanly mirror-inverted both the outer-wall coupling slope and the living gauge-alignment slope on every single start.
- **Yet four of the seven strict operational corridor and safety gates missed — all for one single, unified physical reason.** The frozen linear model predicted the gentle trickle's lift almost perfectly, *but* the unassisted zero-support collapse itself deepened nonlinearly over the longer horizon. Because we intentionally kept the trickle budget locked at the unadjusted linear prediction rather than tuning it, the unsupported wall baseline settled just across the lower edge of the strict corridor. That single small baseline offset simultaneously cost the flat-holding corridor count, masked the shock's real attenuation in raw unsubtracted wall height, dipped the centered wall of the tilted arms just past the corridor line, and pulled the lowest tilted wall a hair beneath our prespecified terminal safety margin.

### 3. Mechanically, why did the living lattice behave that way?
Two crisp nonlinear mechanisms explain the entire experiment without a single loose end:
- **Why the flat baseline sat slightly low:** When external wall support vanishes for a long stretch, an unsupported wall falls down the curved mobility response of the living lattice, accelerating its own drop slightly faster than a straight-line approximation predicts. Meanwhile, the continuous interior trickle delivered nearly all of the straight-line lift we asked for — cancelling almost nine-tenths of the deepened collapse at less than a third of the initial lift-up power rate — which simply left the uncompensated nonlinear deepening sitting right at the corridor edge.
- **Why the reversible coherence gradient was astonishingly clean and exact:** In the antisymmetric tilt channel, one half of the interior rises (slightly softening local mobility) while the opposite half lowers (slightly stiffening local mobility). By mirror symmetry, **first-order nonlinearity cancels cleanly across the left-right reversal!** As a result, the reversible zero-support coherence slope reached virtually its exact target amplitude, formed a smooth monotonic ramp across every layer of both the coupling fabric and the living gauge field, drifted less than one to two percent across the terminal window, and showed essentially zero unwanted symmetry leakage.
- **How the shock actually behaved:** Subtracting each shocked trajectory from its matched unshocked twin showed that the zero-support trickle slab damped the sudden wall kick at virtually the exact same rate as a fully supported slab. The disturbance really shrank; it was only the slightly sagging unadjusted baseline underneath that kept raw wall height from rising back above its immediate post-kick mark.

### 4. What this tells us to do next
CB-003Z just delivered **the exact physical stage needed for CB-004 (testing whether a massive probe, a massless signal, and a material lattice clock respond universally like gravity or split apart like ordinary elastic strain)**. In the terminal zero-support window, the reversible coherence slope already passed amplitude, symmetry, and stationarity with huge margins — and the data itself tells us the exact, modest adjustment (raising the flat steady-state trickle by about one-quarter, still well below half the initial lift-up power rate) that centers the zero-support baseline right on anchor and restores full safety margin above the warning floor. We are ready to move directly into designing and auditing **CB-004** on this clean, reversible, zero-wall-load coherence gradient.

---

## Technical Details & Receipts

### 1. Provenance, Integrity, and Byte-Exact Replay

- **Pre-run lock commit:** `3844718c53583520c3f620c9d2a839589cd18586` (`pre_run_bundle_sha256: afce8870c79841a69e22d8d33562699a084f49035f866d7a206dde6fc96041b5`, 139 bundle entries after R1/R2 independent audit `CLEAR`, 0 P0 / 0 P1 in [review-003z.md](review-003z.md)).
- **Raw archive commit:** `b87d58560` (`32` fresh preparations `world-0-0.npz`..`world-3-7.npz`, `832` post-settlement branches, `34,304` live updates, `557,056` gauge sweeps, `0` physical detachments, `0` upper-domain violations).
- **Foundation pin:** `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf` (`N = 11`, `L = 2`, `T = 16`, `BLOCK = 16`, `DT = 3/64`).
- **All 9 integrity gates passed:** `engine`, `response`, `settle`, `reference`, `domain`, `living` (globally AND separately over branch updates `t = 21..40`), `reconstruction`, `work`, and `zero_tail` all `True`.
- **Independent verification & clean replay:**
  - [SteadyGradient.lean](SteadyGradient.lean) recompiled from detached lock commit with `-DwarningAsError=true`, matching [receipts/lean-003z.log](receipts/lean-003z.log) byte-for-byte on standard axioms only (`propext`, `Classical.choice`, `Quot.sound`).
  - [steady_study.py](steady_study.py) `verify receipts/cb-003z` rebuilt `summary.json` byte-exactly.
  - [steady_audit.py](steady_audit.py) independently verified every parity reset, shock boundary, zero-support load tail, 9-test Holm family, and all 7 verdicts (`max_storage_err = 7.98e-17`, `max_travel_err = 4.86e-16`).
  - Full independent clean replay from a detached sparse checkout of `3844718c5` matched all `36/36` files in `receipts/cb-003z` byte-for-byte (`diff -rq` exit code 0, recorded in [receipts/replay-003z.log](receipts/replay-003z.log) and [receipts/check-003z.log](receipts/check-003z.log)).

### 2. Confirmatory 9-Test Holm Family (`n = 32` preparations, `α = 0.05`)

**All 9 confirmatory Holm tests passed (`all_nine_holm_passed = True`), seven by a 32–0 shutout:**

| # | Test | Comparison | W–L–T | Raw `p` | Holm `p_adj` | Complete Mean Change | Pass |
|---:|---|---|---:|---:|---:|---:|:---:|
| 1 | `trickle_vs_coast_mse` | `trickle` vs `coast` (MSE `21..40`) | `32–0–0` | `4.66e-10` | **`4.19e-9`** | `−1339.17 × 10⁻⁶` | **PASS** |
| 2 | `trickle_vs_maint_sparse_mse` | `trickle` vs `(17,19,21)` (MSE `21..40`) | `32–0–0` | `4.66e-10` | **`4.19e-9`** | `−177.09 × 10⁻⁶` | **PASS** |
| 3 | `trickle_shock_vs_coast_shock_mse` | `trickle_shock` vs `coast_shock` (MSE `21..40`) | `32–0–0` | `4.66e-10` | **`4.19e-9`** | `−1975.46 × 10⁻⁶` | **PASS** |
| 4 | `trickle_shock_attenuation` | `RMS(trickle_shock − trickle, 36..40) < 0.020` | `29–3–0` | `2.56e-6` | **`5.11e-6`** | `−0.00556` (`RMS = 0.01444`) | **PASS** |
| 5 | `grad_plus_vs_grad_minus_wall` | `grad_plus` vs `grad_minus` (`K_L − K_R`) | `32–0–0` | `4.66e-10` | **`4.19e-9`** | `+0.07552` | **PASS** |
| 6 | `grad_plus_vs_grad_sparse_wall` | `grad_plus` vs `(9,12,14)` (`K_L − K_R`) | `32–0–0` | `4.66e-10` | **`4.19e-9`** | `+0.01973` | **PASS** |
| 7 | `maint_sparse_vs_trickle_distance_mse` | `(17,19,21)` vs `trickle_distance` (MSE `21..40`) | `32–0–0` | `4.66e-10` | **`4.19e-9`** | `−434.36 × 10⁻⁶` | **PASS** |
| 8 | `grad_sparse_vs_grad_distance_wall` | `(9,12,14)` vs `grad_distance` (`K_L − K_R`) | `28–4–0` | `1.93e-5` | **`1.93e-5`** | `+0.00376` | **PASS** |
| 9 | `grad_plus_vs_grad_minus_gauge` | `grad_plus` vs `grad_minus` (`c_L − c_R`) | `32–0–0` | `4.66e-10` | **`4.19e-9`** | `+0.00937` | **PASS** |

### 3. Seven Independent Operational Verdicts

| Verdict | Status | Exact Reason / Metrics |
|---|:---:|---|
| `maint_pacing_passed` | **PASS** | Tests 2 (`32–0`) and 7 (`32–0`) passed. |
| `grad_pacing_passed` | **PASS** | Tests 6 (`32–0`, `2.09×` gradient) and 8 (`28–4`) passed. |
| `gauge_reversal_passed` | **PASS** | `32/32` intact, Test 9 (`32–0`), opposite shifts vs `trickle` (`+0.00476` / `−0.00461`). |
| `persistence_passed` | FAIL | `32/32` intact, `0/64` below `0.90`, Test 1 `32–0`, `zero_tail=True`, **but** unadjusted linear `b_ss_high` settled at `−0.0207` at `t=40`, giving `4/32` (`24/64` repeats) within `±0.020` (`< 24/32`). |
| `shock_recovery_passed` | FAIL | `32/32` intact, Tests 3 (`32–0`) & 4 (`29–3`, `RMS=0.01444`) passed, **but** raw unsubtracted rebound `m_{36..40} − m_{17} = −0.00708` (`2/32`) due to the `−0.014` baseline sag of unadjusted `trickle`. |
| `grad_reversal_passed` | FAIL | `32/32` intact, Test 5 `32–0` (`+0.03827` / `−0.03725` rel `trickle`), **but** centered-wall stays `2/32` (`grad_plus`) and `1/32` (`grad_minus`) due to the same `−0.018` (`t=40: −0.023`) baseline offset. |
| `probe_readiness_passed` | FAIL | `amp_ok=True`, `symmetry_ok=True`, `stationarity_ok=True`, **but** `safety_ok=False` by `0.0018` (`mean_min_wall_36_40 = 0.90818` vs `0.91000` threshold, `3/64` repeats `< 0.90` on `grad_plus`). |

### 4. All Thirteen Arms (`t = 21..40`, `n = 32` preparations, 0 detachments)

| Arm | Intact | Both Stay (`/32`) | Center Stay (`/32`) | `<0.90` Win (`/64`) | Wall MSE (`×10⁻⁶`) | Mean Err (`21..40`) | `t = 40` Err | Wall Gap `K_L−K_R` | Int Gap `K_1−K_9` | Gauge Gap `c_L−c_R` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `full_support` | `32/32` | `31` | `31` | `0` | `42.53` | `−0.00187` | `−0.00232` | `+0.00035` | `+0.00007` | `+0.00002` |
| `full_support_shock` | `32/32` | `4` | `8` | `0` | `341.36` | `−0.01719` | `−0.01549` | `−0.00001` | `−0.00015` | `−0.00005` |
| `trickle` | `32/32` | `4` | `4` | `0` | **`290.10`** | `−0.01564` | `−0.02074` | `−0.00045` | `−0.00014` | `−0.00003` |
| `maint_sparse` | `32/32` | `0` | `0` | `0` | `467.19` | `−0.01849` | `−0.03773` | `−0.00063` | `−0.00030` | `−0.00009` |
| `trickle_distance` | `32/32` | `0` | `0` | `3` | `901.55` | `−0.02759` | `−0.04513` | `−0.00027` | `−0.00018` | `+0.00001` |
| `coast` | `32/32` | `0` | `0` | `57` | `1629.27` | `−0.03661` | `−0.06468` | `−0.00031` | `−0.00008` | `−0.00009` |
| `sham` | `32/32` | `0` | `0` | `64` | `16225.34` | `−0.12463` | `−0.16769` | `−0.00022` | `−0.00020` | `−0.00012` |
| `trickle_shock` | `32/32` | `0` | `0` | `0` | `1009.52` | `−0.03105` | `−0.03431` | `+0.00007` | `+0.00010` | `+0.00008` |
| `coast_shock` | `32/32` | `0` | `0` | `64` | `2984.98` | `−0.05211` | `−0.07917` | `+0.00014` | `+0.00038` | `+0.00012` |
| `grad_plus` | `32/32` | `0` | `2` | `3` | `711.05` | `−0.01756` | `−0.02317` | **`+0.03782`** | **`+0.13180`** | **`+0.00473`** |
| `grad_minus` | `32/32` | `0` | `1` | `0` | `718.48` | `−0.01779` | `−0.02316` | **`−0.03770`** | **`−0.13161`** | **`−0.00464`** |
| `grad_sparse` | `32/32` | `0` | `3` | `0` | `399.10` | `−0.01623` | `−0.02161` | `+0.01809` | `+0.05302` | `+0.00203` |
| `grad_distance` | `32/32` | `0` | `6` | `0` | `338.13` | `−0.01564` | `−0.02092` | `+0.01433` | `+0.05092` | `+0.00178` |

### 5. Post-Lock Nonlinear Physics & CB-004 Handoff Diagnostics (`receipts/followup-003z.json`)

- **Executed-policy nonlinear fidelity (even channel, relative to `full_support`):**
  - Untreated `sham` dropped **`1.092×`** deeper than linear over `t = 21..40` (`−0.12275 ± 0.00045` vs `−0.11239`) and **`1.164×`** deeper at `t = 40` (`−0.16537` vs `−0.14209`).
  - Interior lift relative to `sham` achieved **`97.8% ± 0.6%`** linear fidelity on `trickle` (cancelling `88.8%` of the deepened drop), `100.7% ± 0.7%` on `coast`, `98.1% ± 0.6%` on `maint_sparse`, and `99.4% ± 0.6%` on `trickle_distance`.
  - **Implied nonlinear steady-state trickle:** cancelling `100%` of the `t = 40` zero-support drop requires `b_ss_high ≈ 0.002069`/step (`1.27×` linear fixed point, still only **`39.9%`** of CB-003Y's ramp power rate).
- **Parity cancellation of mobility softening (`R'(K_I)`):**
  - Under `trickle`, uniform interior lift softens `R'(K_I)` by **`−10.01%`** vs `full_support`.
  - Under `grad_plus`, left interior layer `1` softens an extra **`−6.61%`** while right interior layer `9` stiffens **`+8.03%`**; across `(grad_plus + grad_minus)/2` vs `trickle`, mean `R'(K_I)` shifts only **`+0.34%`**, explaining the `95.5–98.7%` linear fidelity of the reversible odd gradient and the tiny `−0.00254 ± 0.00058` second-order even shift `C_K`.
- **Differential shock restoration (`r_a(t) = m_{a,shock}(t) − m_a(t)`, `t = 36..40`):**
  - `full_support`: `−0.01945 ± 0.00005 → −0.01366 ± 0.00042` (`31.7%` attenuated).
  - `trickle` (`j = 0`): `−0.01935 ± 0.00006 → −0.01408 ± 0.00057` (`29.6%` attenuated; statistically indistinguishable from `full_support`: diff `−0.00043 ± 0.00065`, `11–21`, `p = 0.110`).
  - `coast` (`j = 0`): `−0.01935 ± 0.00006 → −0.01465 ± 0.00041` (`26.8%` attenuated; vs `trickle`: diff `+0.00056 ± 0.00068`, `18–14`, `p = 0.597`).
- **Terminal CB-004 readiness window (`t = 36..40`) & 11-layer monotonic zero-support profile:**
  - **Amplitude (`amp_ok = True`):** `D_K_wall = +0.03947 ± 0.00024` (`98.7%` of `0.040`), `D_K_int = +0.11557 ± 0.00018`, `D_c_wall = +0.004193 ± 0.000085`.
  - **Symmetry (`symmetry_ok = True`):** unwanted even symmetry leakage of `D_K` = **`+0.000049 ± 0.000278`** (`max |D_even|` across all 11 layers = `0.00014` in `K`, `0.00011` in `c`), nonlinear common shift `C_K = −0.002536 ± 0.000576`, residual odd asymmetry = `+0.000452 ± 0.000602` (all well within `0.005`).
  - **Stationarity (`stationarity_ok = True`):** relative drift across `t = 36..40` (`36..37` vs `39..40`) is **`0.81%`** on `D_K_wall`, **`2.03%`** on `D_K_int`, and **`0.71%`** on `D_c_wall` (contrasted with `20.1%` interior settling across the earlier `t = 21..40` window).
  - **11-layer monotonic living-gauge ramp `D_c` (`0..10`, `×10⁻³`):** `[+2.10, +1.96, +1.65, +1.15, +0.60, 0.00, −0.60, −1.15, −1.65, −1.96, −2.10]`, with vertical interlayer plaquettes locked (`|D_p,vert| ≤ 10⁻⁵`).
  - **Interactive view:** [steady-003z.html](steady-003z.html) (rebuilt from [steady_view.html.in](steady_view.html.in) by [steady_followup.py](steady_followup.py)).
