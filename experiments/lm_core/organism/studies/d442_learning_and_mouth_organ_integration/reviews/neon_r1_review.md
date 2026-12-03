# Stage S10-A (`d442_learning_and_mouth_organ_integration`) — Adversarial Referee Review (`Neon xhigh`, Round 1)

- **Target Worktree:** `/Users/parzival/workspace/oneirocom/project89/wt-d442-learning-mouth` (strictly read-only; verified `git status --porcelain --ignored` clean before and after audit)
- **Branch / Commits:** `exp/d442-learning-mouth-integration` | Commit 1 pre-fresh lock `ad77ac12f` | Commit 2 sealed fresh `n = 20` `f86b2e902`
- **VERDICT:** **`APPROVE_WITH_SCOPING`**
- **Issue Tallies:** **`0B / 4M / 5m`** (`0` Blockers, `4` Major Scoping/Calibration Findings, `5` Minor Hygiene/Reporting Findings)

---

## Executive Summary

Stage S10-A (`d442`) represents a major methodological turnaround from the rejected `d441` study. Custody, cryptographic pre-registration (`17/17` locked files, `0` touched post-lock), bit-exact dev hyperparameter grid reproduction (`selection_sha256 = fd18667f8c0821776065bb65718ebcdda5be23eafef8fefb55b6916ae3de9556`), bit-exact `python3 == python3 -O` determinism, exact `2^20` DP Wilcoxon + Holm + BH-FDR inference, strict AST/text/live-runtime purity (`0` bare `assert`s, `0` `"argmax"` strings or ranking/sorting/SVD ops in `d442_body.py`, `0` `scipy`/ML/`pickle` runtime calls during full seed execution), and clean separation of `8/8` empirical gates from `10/10` deterministic unit checks all pass independent verification without defect.

All four primary confirmatory contrasts (`LM-1..LM-4`) and both architectural cures (`B1` subcritical `mu_recall = -0.25` hollow inhibition at `n_steps = 200` and `500`; `Neon M1` Haar `SO(64)` product-bundle vault with continuous oscillator-keyed lookup under `Q_true` vs. `Q_wrong`) survive ruthless live adversarial probing, with **`LM-1` (`LEARNING-1/2`) completely airtight** even under extended `(beta, eta)` tuning and a compute-matched 3-settle Uncentered EP counterfactual.

However, live adversarial counterfactuals uncover **four substantive scoping and calibration boundaries (`M1..M4`)** across `LM-2`, `LM-3`, and `LM-4` that must be stated explicitly alongside confirmatory credit so the study's claims are not over-generalized beyond what the experiments actually isolate:

1. **`M1` (`LM-2` Denoising Asymmetry in 2,048-Byte Comparison):** `Protected_Orth_EP` compresses 48 noisy samples per axis via class-mean differences (`means[0] - means[1]`), whereas `ReplayOnly_MatchedBytes` was given 4 single un-denoised exemplars in `R^64` where single-sample noise norm `0.30 * sqrt(64) = 2.40 > proto_scale = 2.20` (`SNR < 1`). A full 20-seed 2×2 symmetric denoising factorial confirms `Protected_Orth_EP`'s orthogonal protection effect is **real and statistically significant** under matched denoising (`+0.0195`, `17/0/3`, `p = 1.02e-3` against 4 denoised centroids at locked `rf <= 0.50`; `+0.0224`, `17/0/3`, `p = 2.61e-4` when both use 4 raw noisy exemplars), while using `0` labels and `0` replay compute—but ~75% of the headline `+0.0814` margin and all of `S5` (`+0.2146`, which reverses to `-0.0067` vs. centroids) came from denoising asymmetry, and centroid replay at expanded `rf = 0.67` reaches `0.8581` (statistical tie vs. `0.8629`, `p = 0.498`).
2. **`M2` (`LM-3` Weak-Decay Regime Scope):** At fixed weak `FiniteNudge` weight decay (`wd_r = 12.0`, `wd = 1/12`), `Capped_EP_Mouth` (`0.8221`) decisively cures a genuine zero-input `FillerLoop` pitchfork bifurcation (`Uncapped` `||h_fill|| = 6.126` at `x = 0` vs. `0.012` for Capped). However, an extended `(wd_r, eta)` sweep on `Uncapped_SameG` reveals a sharp bifurcation boundary between `wd_r = 2.0` (`g_loop = 2.57`, `acc = 0.4261`) and `wd_r = 1.0` (`g_loop = 0.69`, `acc = 0.8194`); across all 20 fresh seeds, uncapped strong isotropic decay `Uncapped(wd_r = 0.5, eta = 0.015)` maintains `g_loop = 0.11 < 1` and achieves **`0.8267`** vs. `Capped(wd_r = 12, eta = 0.025) = 0.8225` (`p = 0.760`). Thus `LM-3` proves hard capping rescues `FiniteNudge` mouths *in the weak-decay regime where passive decay fails to keep `g_loop < 1`*, not that hard projection caps outperform strong uniform decay.
3. **`M3` (`LM-3` `DeltaRule_Readout_DevTuned` Attribution & Omitted EP-Legal `loss_type="mse"` Control):** `REPORT.md` tags `DeltaRule_Readout_DevTuned` (`0.9981`) as `*(non-EP supervised ref)*`, implying the `0.8221 -> 0.9981` gap reflects EP-legality. Live probing proves **100% EP-legal MSE EP (`loss_type="mse"`, already implemented in `d442_body.py` and used in `LM-1`/`LM-2`) achieves `0.9983` on `FRESH[:10]` with `g_loop = 0.292` and identical Capped vs. Uncapped accuracy**. Filler capture and capping necessity are therefore specifically scoped to **unbounded linear reward-nudge (`FiniteNudge`, `L = -y · y_tgt`)**, not EP-legality generally.
4. **`M4` (`LM-4` Non-Monotonic Double-Lighting Trough Magnification):** Sweeping every fixed horizon `t in 1..180` across all 20 fresh seeds confirms `Adaptive_C12_Halting` (`1.0000`, mean `62.47` ticks) genuinely defeats **every** fixed `t <= 63` on **`20/20` seeds**—including the oracle peak `t = 51` (`0.9583`, `mean = +0.0417`, `p = 1.91e-6`), and also beats every `t <= 63` under pure continuous `y_out` cosine `>= 0.90` (`0.9604` max at `t = 63`). However, fixed-budget accuracy is strongly **non-monotonic** (`0.9583` at `t = 51` -> drops to `0.7937` at `t = 60` and `0.8146` at `t = 63` -> recovers to `0.9542` at `t = 75`) because the close rival transiently crosses `theta_lit = 0.25` around `t = 53..70` (`356/960` Hard queries have `n_lit == 2` at `t = 63`, `0` wrong single-winners, `0` unlit). Consequently, `t_fixed_dev = 63` sits inside this transient trough, inflating the apparent margin 4.4× from the true best-fixed-budget advantage (`+0.0417`) to `+0.1854`.

---

## Detailed Audit Evidence by Checklist Item

### 1. Custody, Pre-Registration Lock, Purity, Dev Grid & Exact Statistics — **PASS (0B / 0M / 2m)**

| Verification Check | Method & Independent Live Evidence | Result |
|---|---|---|
| `--verify-lock` (`17/17`) | Executed `run_d442.py --verify-lock` + independent manual SHA-256 verification of all 17 entries (`7` code, `5` dev artifacts, `5` external `foldcore_archive v0.2.2` files). `lock_sha256 = d71126a876a2eebe2099a612948968a9981019abbd9ee9b3c8be7956d5235e43`. | **PASS (`17/17`, `0` mismatches)** |
| Commit 1 vs. Commit 2 custody | `git ls-tree ad77ac12f` has `13` pre-fresh files (`fresh_files_present_at_lock == []`); `git diff --name-only ad77ac12f..f86b2e902` contains ONLY the `4` fresh artifacts (`results_d442.json`, `audit_extract.json`, `REPORT.md`, `artifacts/py_pyo_parity.json`); `0` locked files modified post-lock. | **PASS** |
| `d442_body.py` AST & text purity | Independent AST walk + raw text scan of `d442_body.py`: `0` AST hits for `{argmax, argmin, argsort, argpartition, partition, sorted, sort, svd, eigh, eig, qr, cholesky, pinv, lstsq, solve}`; raw text counts: `"argmax" = 0`, `"svd" = 0`, `"sort" = 1` (strictly `json.dumps(..., sort_keys=True)` at L1019). | **PASS** |
| Zero `scipy`/ML/`pickle`/asserts (all 12 files) | AST audit of all `12` executed `.py` files (`7` in `d442` + `5` external): `0` bare `assert`s, `0` forbidden imports. Live `sys.setprofile` (`call` & `c_call`) over a **full** `evaluate_single_seed(44211, ...)` execution (after `numpy` startup): `loaded_banned = []`, `pickle_calls_during_full_eval = []`. | **PASS** |
| Dev grid reproduction | Independently executed `run_dev_hyperparam_grid_search(DEV_SEEDS, D442Config(), workers=2)` (`433.1s`): produced `selection_sha256 = fd18667f8c0821776065bb65718ebcdda5be23eafef8fefb55b6916ae3de9556` — **bit-exact match** to locked `artifacts/dev_selected_hyperparams.json`. | **PASS (Bit-Exact)** |
| Zero duplicate secondaries | Inspected all `4` primary (`P1..P4`) vs. `8` secondary (`S1..S8`) definitions in `d442_probes.py` (L111–129, L1698–1713): every secondary tests a strictly distinct metric or arm pairing from all primaries and other secondaries. | **PASS (`0` duplicates)** |
| Exact `2^20` DP Wilcoxon + Holm + BH-FDR + t-CI | Independently recomputed from raw `results_d442.json["per_seed"]` (`n = 20`, seeds `44211..44230`): all `4` primary exact `p` (`10/1048576 = 9.537e-6` for `LM-1`; `2/1048576 = 1.907e-6` for `LM-2/3/4`), Holm `p_adj` (`7.629e-6` × 3, `9.537e-6` × 1), `8` secondary exact `p` & BH `q` (`1.907e-6` × 8), means, and Student-t 95% CIs (`t_{0.975, 19} = 2.093024`) match `audit_extract.json` to `1e-18`. | **PASS (Bit-Exact)** |
| Bit-exact `python3 == python3 -O` | Independently executed fresh `seed = 44211` (`sha256 = 919729173c76b2d8...`) and `seed = 44220` (`sha256 = 369f8db57f042f7d...`) under both `python3` and `python3 -O`: `py == pyo == results_d442.json` bit-for-bit on both seeds. | **PASS (2/2 seeds)** |
| `unit_checks` vs. `empirical_gates` separation | `8` `empirical_gates` are strictly falsifiable physical-law/negative-control checks (FD gradchecks, `O(beta^2)` vs. `O(beta)` slopes, sign-mutation null, subcritical hollow cure, Haar `SO(64)` equivariance & wrong-frame control, mouth bounds & uncapped runaway, adaptive settling separation & budget); `10` `unit_checks` cleanly isolate hygiene, custody, determinism, byte-budget invariant, and wire/serialization construction. | **PASS** |

- **Minor `m1` (`REPORT_DEV.md` dev-mode verdict header inconsistency):** In `run_d442.py` (L325–329, L511–515), dev mode (`n = 5`, where exact two-sided Wilcoxon `p_min = 2/32 = 0.0625 > 0.05`) overrides `passed` and `n_sec_conf` to `wins == 5`, causing `REPORT_DEV.md` to report `Primary Holm 4/4` (marking `p_adj = 0.25000` as `**CONFIRMED**`) and `Secondary Directional BH-FDR 8/8` in the header while every secondary table row displays `UNCONFIRMED` (`BH q = 0.06250`). Sealed fresh `n = 20` (`is_fresh = True`) uses strict Holm `< 0.05` and BH `< 0.05`, so confirmatory validity is unaffected.
- **Minor `m5` (Runtime-pickle trace scope in `check_seed_disjointness.py`):** `audit_live_sys_modules()` profiles only `verify_s10a_body_unit_checks()` rather than `evaluate_single_seed()`; our independent profile confirmed zero `pickle` calls during full single-seed evaluation as well (and `ProcessPoolExecutor` is runner IPC only).

---

### 2. `LM-1` (`LEARNING-1/2`: Centered `+/-beta` Finite-T EP & Hard-Off Invariant #2) — **PASS (0B / 0M / 0m)**

All adversarial probes on `LM-1` passed cleanly without caveats:

1. **Exact Energy-ODE Identity & 5-Block Live FD Gradcheck:** On a fresh random body (`seed = 99911`), numerical central differences of `ep_total_energy` match `-dh/dt, -dy/dt` to `<= 1.78e-9` across both `loss_type in {"mse", "reward"}` and `beta in {0.0, +0.35, -0.35}`. Full 5-block central FD gradcheck (`beta = 0.01`, `settle_steps = 250`) yields:
   - `mse`: `cos = 0.9999999994`, `rel_err = 4.372e-5` (`K: 0.999999999`, `W: 0.999999999`, `J: 0.999999999`, `bh: 0.999999999`, `by: 0.999999999`).
   - `reward`: `cos = 0.9999999996`, `rel_err = 9.400e-5` (all 5 blocks `>= 0.999999999`).
2. **Stationary Nonreciprocal Overlay (`phase_advance = 0`):** Inspected `d442_body.py` (L232–246, L492, L502–503, L639, L653–654) and probed `body.wire.hidden_skew_overlay(24)`: exact skew-symmetry `max|Om + Om^T| = 0.00e+00`, non-trivial norm `||Om||_F = 3.4876`, bit-identical across calls/phases/epochs.
3. **Zero Grid-Boundary Bias (Extended `(beta, eta)` Probe):**
   - `DevTuned_Uncentered_EP` across a **56-point extended grid** (`beta in [0.10, 0.25, 0.50, 0.85, 1.35, 2.00, 3.00, 4.50]`, `eta in [0.10, 0.30, 0.55, 0.80, 1.20, 1.85, 2.80]`): DEV optimum remains **literally identical** at `(beta = 1.35, eta = 0.80)`, `dev_acc = 0.6100` (`FRESH[:10] = 0.6112` vs. `HardOff_CenteredEP = 0.7417`).
   - `StaticOverlay_On` across a **49-point extended grid** (`beta in [0.10..3.00]`, `eta in [0.20..3.60]`): DEV optimum remains **literally identical** at `(beta = 0.50, eta = 1.30)`, `dev_acc = 0.5175` (`FRESH[:10] = 0.5367`).
4. **Matched-`beta` Finite-T Grad Cosine & Compute-Matched 3-Settle Counterfactual:**
   - Because `S1` evaluates Finite-T grad cosine at each arm's dev-selected `beta` (`0.50` vs. `1.35`), we re-probed at **matched `beta`** across 5 fresh seeds (`44211..44215`): Centered dominates at both `beta = 0.50` (`0.5032` vs. Uncentered `0.2154`, StaticOverlay `0.4507`) and `beta = 1.35` (`0.7377` vs. Uncentered `0.3416`, StaticOverlay `0.7008`).
   - Because Centered EP runs 3 settles/batch (`free, +beta, -beta`) vs. Uncentered's 2 settles/batch (`free, +beta`), we built a **compute-matched 3-settle Uncentered EP** averaging two independent `+beta` settles per batch: DEV best was `0.6183` at `(2.0, 1.3)`, achieving only **`0.6067`** on `FRESH[:10]` vs. `HardOff_CenteredEP = 0.7417` (`+0.1350` win for Centered EP).
5. **Single Loss Seed Inspection (`19/0/1`):** The lone fresh loss (`seed = 44228`, `diff = -0.0417`) is benign finite-sample variance (`HardOff = 0.6833`, `Uncentered = 0.7250`), with `HardOff` still achieving lower held-out MSE (`0.3859` vs. `0.4119`).

---

### 3. `LM-2` (`LEARNING-3` + `B1` Subcritical Hollow + `Neon M1` Haar `SO(64)` Vault) — **PASS WITH SCOPING (0B / 1M / 1m)**

1. **Identical `W_ear`-Only Parameter Block & Exact `2,048`-Byte Match:** Verified directly on `seed = 44211`: all four learning arms (`Protected_Orth_EP`, `Naive_EP_DevTunedEta`, `ReplayOnly_MatchedBytes`, `ReplayOnly_UnlimitedFullBuffer`) have exact `dK = dJ = dbh = dby = 0.0` (only `W_ear` updates; zero `1.8x` gain boost). `Protected_Orth_EP` stores `4` float64 vectors in `R^64` (`2,048 B`, `0` label bytes); `ReplayOnly_MatchedBytes` stores `pool_B_matched[0]` and `pool_C_matched[0]` at exact `2,048 B` of `X` inputs (plus `128 B` of `Y` target vectors).
2. **`M1` (Major Scoping Finding — Denoising Asymmetry in 2,048-Byte Continual EP):**
   In `d442_probes.py`, `Protected_Orth_EP` extracts its 4 stored vectors via `_register_lm2_stage_2d_basis` (L569–579) using **48-sample class-mean differences** (`means[0] - means[1]`, noise reduced by `sqrt(48) ≈ 6.93×`), whereas `ReplayOnly_MatchedBytes` stores **4 single un-denoised training exemplars** in `R^64` where single-sample observation noise norm is `0.30 * sqrt(64) = 2.40 > proto_scale = 2.20` (`SNR < 1`). We ran a full **all-20-fresh-seed 2×2 symmetric denoising factorial** (plus stratified all-4-label raw exemplars):

   | Arm (`W_ear`-Only, `2,048 B` of `X`) | Tuning (`eta`, `rf`) | Stage A | Stage B | Stage C | Fresh `n=20` HMean | Contrast vs. Matched Arm (`W/T/L`, exact `p`) |
   |---|---|---:|---:|---:|---:|---|
   | `Protected_Orth_EP` (48-sample mean diffs, locked) | `0.55`, — | `0.9667` | `0.9546` | `0.6054` | **`0.8629`** | Baseline |
   | `ReplayOnly_MatchedBytes` (4 raw noisy exemplars, locked) | `0.04`, `0.50` | `0.9587` | `0.9296` | `0.3908` | `0.7815` | `+0.0814` (`20/0/0`, `1.91e-6`) |
   | `ReplayOnly` (4 raw noisy, all-4-labels `A02+B13`, `FRESH[:10]`) | `0.10`, `0.67` | `0.888` | `0.966` | `0.511` | `0.8053` | Prot wins `10/10` vs. `0.8592` |
   | `Protected_Orth_EP` (4 raw noisy exemplars -> GS) | `0.04`, — | `0.9471` | `0.9292` | `0.4696` | **`0.8039`** | **`+0.0224` vs. raw Replay (`17/0/3`, `2.61e-4`)** |
   | `ReplayOnly_Centroids` (4 class centroids, locked `rf<=0.50`) | `0.25`, `0.50` | `0.9104` | `0.9629` | `0.6121` | `0.8435` | **`+0.0195` (`17/0/3`, `1.02e-3`)** *(Stage C `-0.0067`)* |
   | `ReplayOnly_Centroids` (4 class centroids, extended `rf=0.67`) | `1.10`, `0.67` | `0.9125` | `0.9521` | `0.6712` | `0.8581` | `+0.0049` (`11/0/9`, `p = 0.498`, tie) |

   - **Takeaway:** Orthogonal-complement protection **genuinely outperforms byte-matched replay under symmetric denoising** (`+0.0224`, `p = 2.61e-4` when both use 4 raw samples; `+0.0195`, `p = 1.02e-3` when both use 4 denoised class summaries inside the locked `rf <= 0.50` grid) AND does so with **0 label bytes and 0 replay compute** (even beating 48×-memory `ReplayOnly_UnlimitedFullBuffer` `0.8553`). However, **~75% of the reported `+0.0814` gap and all of `S5` (`+0.2146` Stage C gap)** are driven by comparing denoised basis vectors against noisy single exemplars, and centroid replay at `rf = 0.67` ties `Protected_Orth_EP` statistically. Claims for `LM-2` must explicitly state `"against raw-exemplar 2,048 B replay"` and disclose the symmetric-denoising effect size (`~+0.020`).
3. **Minor `m2` (Projected weight decay & `Y` bytes):** `Protected_Orth_EP` also projects weight decay onto `W_perp` (`d442_body.py` L814–816); ablating decay projection drops `FRESH[:10]` HMean from `0.8592` to `0.7595` (`Stage A = 0.733`), which is mathematically consistent with `RegularizedProtectedInnovation.lean` (`dW @ Q_prot = 0`) and worth noting explicitly alongside gradient projection.
4. **Subcritical `mu_recall = -0.25` Hollow (`j != i`) Cure (`B1`, `n_steps = 200` AND `500`) — PASS:** Live-probed across `n_act in {1, 2, 4, 8, 16}` at BOTH `n_steps = 200` and `n_steps = 500` (`12` trials each):
   - `n_act = 1`: Hollow achieves **`12/12` (`100%`)** at both `200` and `500` steps; Self-Inclusive `d440` mutant achieves **`0/12` (`0%`)** at both `200` (`max_p0 = 4.441e-4`) and `500` (`max_p0 = 4.133e-4 << 0.25`) — confirming genuine global attraction to `a* = 0` with zero truncation artifact.
   - `n_act in {2, 4, 8, 16}`: Hollow achieves **`12/12` (`100%`)** across every `n_act` and horizon.
5. **Haar `SO(64)` Product-Bundle Vault (`Neon M1`) — PASS:** Live-probed on fresh random Haar `Q_true`, `Q_wrong in SO(64)` (`||Q_true - I||_F = 11.323`, `det = +1.000000`) with `12` folded pages and noisy continuous oscillator recall (`sigma = 0.12`): `max ||v_B - Q_true v_A|| = 2.256e-15`, `Q_true` geometric-keyed symbolic lookup = **`12/12` (`100%`)** vs. `Q_wrong` = **`1/12` (`8.3%`)**.

---

### 4. `LM-3` (`MOUTH-1/3`: Physical Mouth Under Zipfian 5× Filler Capture) — **PASS WITH SCOPING (0B / 2M / 1m)**

1. **Exact Mouth FD Gradcheck & Matched Baseline Verification — PASS:** Live central FD gradcheck at `beta = 0.01`, `g_test = 1.00`, `loss_type = "reward"` yields `cos(g_J, fd_J) = 0.9999999983`, `cos(g_by, fd_by) = 0.9999999999`, `cos(g_W, fd_W) = 0.9999999999`, `SignMutation = -0.9999999983`. Across all 20 fresh seeds, `Capped` and `Uncapped` start from identical `d1_bytes` with `preD1 = 1.0000` (`min = 1.0000`) at matched `g_test = 1.00` and `wd = 1/12`.
2. **Genuine `FillerLoop` Pitchfork Mechanism & Zero `eta`-Boundary Bias — PASS:**
   - Extended 13-point `eta` sweep (`0.0005` to `0.200`) on `Uncapped_SameG` at matched `wd_r = 12.0` confirms DEV optimum is strictly interior at `eta = 0.008` (`mean = 0.3744`, `g_loop = 4.36`), with smaller `eta <= 0.002` frozen at `0.3333` (`D2=D3=0.000`) and larger `eta >= 0.025` collapsing to `0.2972 -> 0.1983`.
   - Deep mechanistic probe on `seed = 44211` confirms the filler capture norm (`||h_fill|| = 5.068` vs. `0.644`) is a **true `FillerLoop` pitchfork bifurcation** bounded by the cubic confinement (`max|H| = 3.161 < 8.0`, `max|Y| = 4.822 < 8.0` — never hitting the `[-8, 8]` clip!): initializing with **zero sensory input (`x = 0`, tiny perturbation `0.05`)** decays to `||h_fill|| = 0.012` for `Capped` (`g_loop = 0.85 < 1`) but explodes to a huge **self-sustained parasitic fixed point `||h_fill|| = 6.126`, `y = [-4.77, +3.23..+3.67]`** for `Uncapped` (`g_loop = 13.57 > 1`)!
3. **`M2` (Major Scoping Finding — Strong Isotropic `FiniteNudge` Decay `wd_r <= 1.0` Matches Capping Without Hard Caps):**
   Sweeping `(wd_r, eta)` on `Uncapped_SameG` (`g = 1.00`, `loss_type = "reward"`) exposes a razor-sharp `FillerLoop` phase transition right across `g_loop = 1.0`:
   - `wd_r = 40.0`: `0.3706` (`g_loop = 4.92`) | `wd_r = 12.0`: `0.3744` (`g_loop = 4.36`) | `wd_r = 2.0`: `0.4261` (`g_loop = 2.57`)
   - `wd_r = 1.0`: **`0.8194`** (`g_loop = 0.69`, `||h_fill|| = 0.619`) | `wd_r = 0.5`: **`0.8528`** on DEV (`g_loop = 0.11`, `||h_fill|| = 0.427`)
   - Across **all 20 fresh seeds**, `Uncapped(wd_r = 0.5, eta = 0.015)` achieves **`0.8267`** (`g_loop = 0.11`, identical to `Capped(wd_r = 0.5)` because caps never activate!) vs. `Capped(wd_r = 12, eta = 0.025) = 0.8225` (`diff = -0.0042`, `W/L = 8/11`, `p = 0.760`).
   - **Takeaway:** This powerfully **validates** `FillerLoop`'s `g_loop < 1` bifurcation law, while scoping `LM-3` strictly to the **weak-decay (`wd = 1/12`) regime**: explicit `AnswerHomeostasis + FillerLoop` capping prevents capture when passive decay cannot keep `g_loop < 1`, whereas sufficiently strong uniform `FiniteNudge` decay (`wd >= 1.0`) also enforces `g_loop < 1` smoothly in this 5× Zipfian task.
4. **`M3` (Major Scoping Finding — `DeltaRule_Readout_DevTuned` Attribution & Omitted EP-Legal `loss_type="mse"` Control):**
   Running `LM-3` (`g = 1.00`, `wd_r = 12.0`) with **100% EP-legal MSE Equilibrium Propagation (`loss_type = "mse"`, already in `d442_body.py`)** yields:
   - `EP (loss="mse", Capped)`: `dev_eta = 0.2`, `FRESH[:10]` rare acc = **`0.9983`**, `g_loop = 0.292`, `||h_fill|| = 0.472`
   - `EP (loss="mse", Uncapped)`: `dev_eta = 0.2`, `FRESH[:10]` rare acc = **`0.9983`**, `g_loop = 0.292`, `||h_fill|| = 0.472`
   - `DeltaRule (Uncapped or Capped)`: `dev_eta = 0.07`, `FRESH[:10]` rare acc = **`0.9986`**, `g_loop = 0.314`, `||h_fill|| = 0.482`
   - **Takeaway:** `REPORT.md` labels `DeltaRule_Readout_DevTuned` (`0.9981`) as `*(non-EP supervised ref)*`, suggesting its advantage over `Capped_EP_Mouth` (`0.8221`) is due to non-EP supervision. In reality, **EP-legal MSE EP achieves the exact same `0.9983` with zero runaway and zero caps needed** because quadratic MSE nudges `-beta (y - y_tgt)` self-limit once `y ≈ y_tgt`, whereas linear `FiniteNudge` reward nudges `+beta y_tgt` never vanish. `LM-3` claims must explicitly scope filler capture and capping necessity to **unbounded linear reward-nudge (`FiniteNudge`) EP**, and clarify that the `0.8221 -> 0.9981` gap reflects linear reward vs. self-limiting MSE rather than EP vs. non-EP.
5. **Minor `m3` (`LM-3` runaway gate completeness):** `lm3_capped_mouth_bounds_and_uncapped_runaway` checks `Uncapped_SameG_MatchedEta` `min g_loop = 11.12 > 1.0`; we verified `Uncapped_SameG_IndepTunedEta` also runs away on `20/20` fresh seeds (`min g_loop = 4.04`, mean `4.50`).

---

### 5. `LM-4` (Equal-Compute-Budget Adaptive Settling Speed-Accuracy Law) — **PASS WITH SCOPING (0B / 1M / 1m)**

1. **Strictly Independent RNG Streams, Fixed `c_min = 0.80`, and Full `t <= 63` Dominance — PASS:**
   - Verified `lm4_c_min_fixed = 0.80` (never tuned) and strictly disjoint `SeedSequence` streams (`1000+qi`, `2000+qi` for Easy/Hard adaptive; `3000/4000`, `5000/6000`, `7000/8000` for fixed arms).
   - Verified our trajectory tracer matches `body.query_associative_recall` bit-for-bit (`max_diff = 0.00e+00`), and swept **every integer `t in 1..180` across all 20 fresh seeds (`1,920` queries/tick)**:
     - `Adaptive_C12_Halting` (`mean t = 62.47` ticks): **`1.0000`** on `20/20` fresh seeds (`min = 1.0000`).
     - **Beats EVERY fixed `t <= 63` on `20/20` seeds** under both the official metric (best fixed `t <= 63` is `t = 51` at `0.9583`; `Adaptive - Fixed(51)` = `+0.0417`, `min = +0.0104`, `W/T/L = 20/0/0`, exact `p = 1.907e-6`) AND pure continuous `y_out` cosine `>= 0.90` ignoring `n_lit == 1` (best fixed `t <= 63` is `t = 63` at `0.9604`).
     - Also holds under **common random numbers (shared ODE noise)** (`Adaptive = 0.9979` vs. `Fixed(63) = 0.8271` on 5 fresh seeds) and on **symmetric odd rival slots `8 + 2*p + 1`** (`Adaptive Hard = 0.9958` vs. `Fixed(63) Hard = 0.6500`).
2. **`M4` (Major Scoping/Calibration Finding — Non-Monotonic Double-Lighting Trough at `t = 53..70`):**
   Full trajectory inspection (`seed = 44211..44230`) reveals a striking non-monotonic curve for fixed-budget recall:
   - `t = 45`: `official = 0.2906` (`a_tgt < 0.5`)
   - `t = 50–51`: `official` peaks at **`0.9583`** (`Easy = 0.9990`, `Hard = 0.9177`), because `a_tgt` crosses `sqrt(theta_lit) = 0.5` (`0.6257`) while `a_riv` is still just below `0.5` (`0.4954`, `n_lit = 1`, `C_12 = 0.208 << 0.80`)!
   - `t = 53–70`: `a_riv` transiently crosses `0.5` (`0.5226 -> 0.5770 -> 0.5023`) before mutual inhibition crushes it back down, producing a **double-lighting (`n_lit = 2`) trough**: `official` drops to **`0.7937` at `t = 60`** and **`0.8146` at `t = 63`** (`356/960` Hard queries have `n_lit = 2`, `0` wrong single-winners, `0` unlit; meanwhile continuous `y_out` cosine `>= 0.90` rises monotonically `0.9010 -> 0.9375 -> 0.9604`, and non-physical oracle `argmax(amps)` is `0.9974`).
   - `t = 75–180`: mutual inhibition finishes resolving competition (`0.9542` at `t = 75`, `0.9771` at `t = 80`, `0.9995` at `t = 180`).
   - **Takeaway:** `Adaptive_C12_Halting` genuinely demonstrates superior equal-compute settling because `C_12 >= 0.80` refuses premature low-contrast halting at `t = 51` (`C_12 ≈ 0.21`) and waits until true single-winner separation (`t ≈ 77`), beating **every** fixed `t <= 63` on `20/20` seeds. However, reporting `+0.1854` (`1.0000` vs. `0.8146`) without disclosing that `t = 63` sits inside a non-monotonic `n_lit = 2` trough overstates the equal-budget advantage by **4.4×** relative to the best fixed budget `t = 51 <= 63` (`+0.0417`, `20/0/0`) and `y_out`-cosine readout (`+0.0396`).
3. **Minor `m4` (Hard-slot symmetry & `t = 180` noise flips):** `_eval_lm4_unified_bank` queries only even rival indices `8 + 2*(qi % 4)` (live-probed odd indices behave symmetrically), and `FixedBudget_tMax_UpperBound` (`0.9984`) exhibits 3/960 noise-induced rival flips under independent ODE noise (`1/960` under stream `3000`).

---

## Final Ruling & Required Scoping Additions

**VERDICT: `APPROVE_WITH_SCOPING` (`0B / 4M / 5m`)**

All 4 primary rungs (`4/4` Holm `p_adj <= 9.54e-6`), all 8 non-duplicate secondaries (`8/8` BH `q = 1.91e-6`, `0` reversals), all 8 empirical gates, all 10 unit checks, `17/17` lock custody, and bit-exact determinism are **confirmed genuine and reproducible**. Confirmatory credit for Stage S10-A (`d442`) is warranted **subject to explicitly recording the 4 scoping qualifications (`M1..M4`)** in the study summary / follow-on documentation:

1. **`LM-2` (`M1`):** Scope the `+0.0814` headline margin specifically to **raw-exemplar 2,048-byte replay** and note that under symmetric class-mean denoising (`4` centroids = `2,048 B` of `X`), `Protected_Orth_EP` retains a real `+0.0195` (`17/0/3`, `p = 1.02e-3`) advantage at locked `rf <= 0.50` with zero label bytes and zero replay compute (narrowing to a statistical tie at `rf = 0.67`).
2. **`LM-3` (`M2`, `M3`):** Scope `LM-3` explicitly to **unbounded linear reward-nudge (`FiniteNudge`, `-y · y_tgt`) EP in the weak-decay (`wd = 1/12`) regime**, noting (a) strong isotropic `FiniteNudge` decay (`wd >= 1.0`, `wd_r <= 1.0`) also preserves `g_loop < 1` and matches `Capped_EP_Mouth` (`0.8267` vs. `0.8225`, `p = 0.76`), and (b) EP-legal quadratic MSE EP (`loss_type = "mse"`) achieves `0.9983` with zero runaway (`g_loop = 0.292`), matching `DeltaRule_Readout_DevTuned` (`0.9981`).
3. **`LM-4` (`M4`):** Disclose the non-monotonic `n_lit = 2` transient trough (`t = 53..70`) alongside the `t = 63` headline, noting that `Adaptive_C12_Halting` (`1.0000`) genuinely beats **every** fixed `t <= 63` on `20/20` seeds, with a `+0.0417` (`20/0/0`, `p = 1.91e-6`) margin over the oracle best fixed horizon `t = 51` (`0.9583`) and `+0.0396` over continuous `y_out` cosine at `t = 63` (`0.9604`).
