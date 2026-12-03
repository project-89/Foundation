# Adversarial Referee Review — Stage S10-A2 (`d444_cured_learning_and_mouth_integration`)

- **Referee:** `Neon xhigh` (Cold-Start Live-Probing Adversarial Referee, Round 1)
- **Target Worktree:** `/Users/parzival/workspace/oneirocom/project89/wt-d444-cured-learning-mouth` (branch `exp/d444-cured-learning-mouth`, strictly read-only — `git status --porcelain --ignored` verified `0` bytes before and after)
- **Commits Audited:** Commit 1 Lock `b229de1b7` (13 files, `0` fresh files) -> Commit 2 Fresh `n = 20` `b34e60593` (`4` fresh files only, `0` code/lock diffs)
- **Environment:** `/Users/parzival/.pyenv/shims/python3` (`3.11.2`, NumPy `2.3.5`, FoldCoreArchive `0.2.2`), `PYTHONDONTWRITEBYTECODE=1`, single-threaded BLAS (`OMP/OPENBLAS/MKL = 1`)
- **Finding Counts:** **`0B / 1M / 4m`** (`0` Blockers, `1` Major Scoping Qualification, `4` Minors)
- **VERDICT:** **`APPROVE_WITH_SCOPING`**

---

## Executive Verdict Rationale

Stage S10-A2 (`d444`) is a **remarkably thorough, clean, and reproducible cure** of every `d442` Blocker (`B1, B2`), Major (`M1–M6`), and Minor (`m1–m6`). Every single custody, purity, determinism, statistical, and core confirmatory invariant survived aggressive live adversarial probing:

- **Custody, Lock, Purity & Determinism:** `17/17` locked files SHA-256 verified (`lock_sha256 = e1a4382ad447e4fc4ccdb46c0c409c587ee769bbb148efd044ca519f1e5f8da2`); `0` bare asserts and `0` forbidden imports across all `12` executed files; `0` forbidden AST hits and `0` `"argmax"` strings in `d444_body.py`; `0` `pickle` / banned calls across `28,631,271` live `sys.setprofile` calls on full fresh seed `44411`; bit-exact `python3 == python3 -O == results_d444.json` on BOTH `44411` and `44420`; bit-exact dev-grid reproduction (`selection_sha256 = 4682f94373d5a37627a9ba4728efd5911e7ae8330cda801dcc896db13a2020e5`); bit-exact independent recomputation of all `2^20` DP Wilcoxon p-values, Holm (`4/4`), Directional BH-FDR (`6/6`), and Student-t 95% CIs (`20/0/0` wins across all `10` contrasts; `0` duplicate secondaries).
- **All 4 Primary Confirmatory Rungs (`CLM-1..CLM-4`) Hold Under Wider Adversarial Sweeps:**
  - `CLM-1`: Exact `420 == 420` batch-settle parity, exact 5-block FD gradcheck (`cos = 1.000000000` on all 5 blocks), genuine stationary skew overlay (`phase_advance = 0`), and even an **80-point wider `(beta, eta)` oracle sweep** on `Uncentered_ComputeMatched_EP` peaks at only `0.6104` across all 20 fresh seeds (losing `20/0/0`, diff `+0.1662`, to locked `HardOff_CenteredEP` `0.7767`).
  - `CLM-2`: Machine-precision proof (`1.894e-15`) of identical uniform isotropic weight decay with **zero decay exemption** on `U_hat`, 100% unlabeled Oja/Stiefel (`0` `svd`/`eigh`/`qr`), exact `4,096 B` `X + Y` parity, and across an **adversarial 99-point `(eta, rf)` sweep + 36-point unweighted sweep**, NO 4-centroid (`4,096 B`) replay exceeds `0.7888` vs. `Protected_Orth_EP` `0.9295` (`20/0/0`), with raising `rf` explicitly driving the 4-D blind kernel `ker(Phi)` negative (`-0.4720`) while `span` hits `0.9957`.
  - `CLM-3` (Linear-Alignment / Hebbian EP): Across an **adversarial 396-point wider/denser uncapped sweep** (`221`-pt wide grid + `175`-pt ultra-fine `g_fill ~ 1.0` boundary zoom), uncapped linear-alignment EP never exceeds `joint = 0.1733` (`rare <= 0.150` at `sil = 1.000`), vs. `LocalSpecCap_EP_Mouth` `0.9333` (`20/0/0`).
  - `CLM-4`: Identical raw max-amplitude readout on all 4 arms; exhaustive integer sweep `t = 1..150` across all 20 fresh seeds proves `Adaptive_LeaderContrast` (`mean_t = 46.98`, `acc = 1.0000`) beats EVERY fixed `t <= 47` (even per-seed oracle `max_{t <= 47}` is `0.8346`, `20/0/0` wins; fixed horizon only hits `1.0000` at `t = 72`, `1.53x` higher mean compute), and our `10`-point `c_min` sweep empirically traces the exact Wave 23 Thm 3 rival-peak phase transition across `1 - r_1/r_2 in [0.4444, 0.6000]`.

**Why `APPROVE_WITH_SCOPING` (`0B / 1M / 4m`) instead of unconditional `APPROVE`:**
- **`M1` (Major Scoping Qualification on `CLM-3`):** `REPORT.md` line 81 and `d444_probes.py` lines 29–30 & 1081–1083 claim that the `Feedforward_MSE_EP` calibration *"confirms EP-legal MSE self-limits naturally without caps **when reverberation is not required**; local saturation is specifically causal **under skewed recurrent reverberation**."* Our live adversarial probe running **Uncapped Recurrent MSE-EP** (`L = 0.5 ||h - s_tgt p||^2`, `s_tgt = 2.0`, `eta = 0.35`, `wd = 0.00` or `0.02`, ZERO spectral cap) on the **exact same `6x` Zipf-skewed recurrent silence + sustained-reverberation task** across ALL 20 fresh seeds (`44411..44430`) achieves **`sil = 1.0000, rare = 0.9508, joint = 0.9508`** (`g_fill = 0.899, g_rare = 0.871`) — actually *exceeding* `LocalSpecCap_EP_Mouth` (`0.9333`) and remaining stable at `200` epochs (`sil = 1.0000, joint = 0.9567` at `eta = 0.20, wd = 0.02`)! Analytically, recurrent MSE-EP self-limits to fixed-point gain $g^*(s_{\mathrm{tgt}}) = \alpha + (\lambda_4/4) s_{\mathrm{tgt}}^2 - x_{\mathrm{in}}/s_{\mathrm{tgt}}$ (`0.80 < 1.0` at `s_tgt = 2.0`, crossing `1.0` at `s_tgt = 2.5` where $g^*(2.5) = 1.031$). Thus the true causal distinction — matching Wave 23 Lean 4 Theorem 1`(c)` — is **unbounded linear-alignment / Hebbian EP (`L = -<h, p>`) or supercritical target-amplitude MSE ($g^*(s_{\mathrm{tgt}}) > g_{\mathrm{crit}}$) vs. self-limiting subcritical-target MSE-EP**, NOT "feedforward vs. recurrent reverberation." No fresh re-run or code change is required to seal `d444`, because the pre-registered `CLM-3` contrast genuinely tests linear-alignment EP (Wave 23 Thm 1`(a)+(b)`), but canon claims MUST be scoped accurately to that regime!

---

## Detailed Checklist Audit & Live-Probe Evidence

### 1. Custody, Lock, Purity, Stats, Parity & Dev Grid Reproduction

| Check | Live Verification Result | Status |
|---|---|---|
| Clean worktree (`git status --porcelain --ignored`) | `0` bytes before AND after all probes | PASS |
| Commit 1 (`b229de1b7`) vs Commit 2 (`b34e60593`) | Commit 1: `13` files, `0` fresh files (`fresh_files_present_at_lock = []`); Commit 2: strictly `4` fresh files (`REPORT.md`, `results_d444.json`, `audit_extract.json`, `artifacts/py_pyo_parity.json`), `0` code/lock diffs | PASS |
| `run_d444.py --verify-lock` + independent SHA-256 check | `17/17` verified, `0` mismatches (`lock_sha256 = e1a4382ad447e4fc4ccdb46c0c409c587ee769bbb148efd044ca519f1e5f8da2`) | PASS |
| AST & text purity across all `12` executed `.py` files | `0` bare `assert`s, `0` forbidden imports, `0` forbidden AST hits in `d444_body.py` (`eigh`/`svd`/`qr`/`det`/`argmax`/`sort`/etc.), `0` `"argmax"` substrings in `d444_body.py` | PASS |
| Live `sys.setprofile` (`call` & `c_call`) on full fresh seed `44411` | `28,631,271` traced calls: `pickle_calls = []`, `body_banned = []`, `0` `scipy`/ML/autograd modules or calls (`before_pickle = True` only from NumPy startup; `marshal.loads` is Python's stdlib `.pyc` loader) | PASS |
| Independent `2^20` DP Wilcoxon, Holm (`m=4`), BH-FDR (`m=6`), Student-t 95% CIs | Exact match on all `10/10` contrasts (`20/0/0` wins; raw `p = 2/1048576 = 1.907349e-06`; Holm `p_adj = 7.629395e-06`; BH `q = 1.907349e-06`; mean, SD, and 95% CIs exact to 6 decimals); `audit_extract.json == results_d444.json \ {per_seed}` (`True`) | PASS |
| Duplicate / collinearity scan across all `10` contrasts (`45` pairs) | `0` exact duplicates; max non-constant `|r| = 0.8636` (`CLM-4` primary vs. `S4`, see `m4`) | PASS |
| Bit-exact `python3 == python3 -O == results_d444.json` | Seed `44411` (`run_unit_checks=True`): `py == pyO == stored = c3ac3f126150804d...`; Seed `44420` (`run_unit_checks=False`): `py == pyO == stored = 743ba58019253146...` | PASS |
| Bit-exact dev-grid reproduction (`run_dev_hyperparam_grid_search`) | Recomputed `selection_sha256 = 4682f94373d5a37627a9ba4728efd5911e7ae8330cda801dcc896db13a2020e5`, `canonical_payload exact = True` (`202.7s`, 4 workers) | PASS |
| Inert config field audit (`S10A2BodyConfig`, `D444Config`) | `0` unused/inert fields (every field referenced at least once beyond declaration) | PASS |

---

### 2. `CLM-1` (Compute-Matched Centered vs. Uncentered EP + Stationary `eps` Dose-Response)

- **Exact Equal Batch-Settle Budget:** Verified `total_batch_settles == 420.0` across all `20/20` fresh seeds for BOTH `HardOff_CenteredEP` (`14` epochs × `10` batches × `3` settles = `420`) and `Uncentered_ComputeMatched_EP` (`21` epochs × `10` batches × `2` settles = `420`).
- **Stationary Skew Overlay (`phase_advance = 0`):** Verified `Om = body.wire.hidden_skew_overlay(24)` on seed `44411` has `||Om||_F = 3.838608`, `||Om + Om^T||_max = 0.00e+00`, and exact time-constancy across calls (`array_equal = True`). The 5-point stationary `eps` dose-response (`0.0 -> 0.3 -> 0.8 -> 1.6 -> 2.4`) drops monotonically in test accuracy (`0.7767 -> 0.7685 -> 0.7367 -> 0.6515 -> 0.5073`) and deterministic gradient cosine (`0.999752 -> 0.965561`).
- **Exact 5-Block FD Gradcheck (seed `44411`, `beta = 0.005`, `steps = 250`):**
  - Overall 5-block cosine = **`1.000000000`**
  - Per-block cosines: `K_fast = 1.000000000`, `W_ear = 1.000000000`, `J_mouth = 1.000000000`, `b_h = 1.000000000`, `b_y = 1.000000000`.
- **Adversarial 80-Point Wider `(beta, eta)` Sweep on `Uncentered_ComputeMatched_EP`** (`beta in [0.03..5.00]`, `eta in [0.05..4.50]` on fresh seeds `44411..44415`, top-3 re-evaluated on ALL `20` fresh seeds):

| Uncentered `(beta, eta)` (Oracle from 80-pt wider grid) | 5-Seed Mean | All-20 Fresh Mean | Locked Centered (`0.55, 0.70`) | Diff (Cent − Unc) | W/T/L (All 20) |
|---|---:|---:|---:|---:|---:|
| Locked dev `(1.40, 1.15)` | `0.5750` | `0.5742` | `0.7767` | `+0.2025` | `20/0/0` |
| Oracle #1 `(1.40, 1.85)` | `0.6250` | `0.5921` | `0.7767` | `+0.1846` | `19/0/1` |
| Oracle #2 `(2.20, 3.00)` | `0.5842` | `0.5588` | `0.7767` | `+0.2179` | `19/0/1` |
| Oracle #3 `(2.20, 0.18)` | `0.5808` | `0.6104` | `0.7767` | `+0.1662` | `20/0/0` |

- **35-Point Wider Sweep on `StaticOverlay(eps=1.6)`** (`beta in [0.15..3.50]`, `eta in [0.38..3.00]` on fresh seeds `44411..44415`): Best wider point is `(0.55, 1.15)` (`0.6867` vs. Centered `0.7408` on those 5 seeds), confirming dev selection hit the exact peak! And on all 20 fresh seeds, `HardOff_CenteredEP` beats dev-tuned `StaticOverlay_DevTuned_Eps16` by **`+0.087292`** (`19/1/0`, `min = 0.0000`, exact Wilcoxon `p = 2/524288 = 3.815e-06`) — see minor docstring alignment note `m1`.

---

### 3. `CLM-2` (Wave 23 Thm 2: Unlabeled Oja/Stiefel vs. Total-Byte-Matched `4,096 B` Replay)

- **Machine-Precision Uniform Isotropic Weight Decay Proof (ZERO Decay Exemption!):**
  - On seed `44411` (`n_steps_d2 = 144`, `eta = 0.80`, `lam = 0.006`), `expected_uniform_scale = (1 - 0.80 * 0.006)^144 = 0.500142` (`||W_before @ U_hat||_F = 3.4588 -> ||W_after @ U_hat||_F = 1.7299`, exact ratio `0.500142`).
  - Measured `||W_after @ U_hat - scale * (W_before @ U_hat)||_F = 1.894e-15`! This algebraically proves BOTH (i) zero decay exemption on `U_hat` (in fact `Protected` suffers `3.2x` larger decay per step than `Replay` at `eta = 0.25`!) and (ii) zero Day-2 gradient leakage onto `U_hat`.
- **Unlabeled Structure-Agnostic Oja/Stiefel & Exact `4,096 B` Parity:** Verified `fit_oja_protected_subspace(X1_tr_m, rank=8, ...)` receives only unlabeled `X1_tr_m` (zero labels, zero `svd`/`eigh`/`qr`, zero antipodal priors), achieving `mean ||U^T U - I_8||_F = 4.04e-16` (`max = 5.50e-16`), `mean rel_err = 0.1076`. Exact `4,096 B` total `X + Y` parity verified across all `20/20` seeds (`Protected`: `4,096 B X + 0 B Y`; `Replay_Centroid` & `Replay_Exemplar`: `2,048 B X + 2,048 B Y = 4,096 B`).
- **Adversarial 99-Point `(eta, rf)` Sweep + 36-Point Unweighted Replay Sweep on 4-Centroid (`4,096 B`) Replay** (`eta in [0.05..8.00]`, `rf in [0.00..0.95]` on fresh seeds `44411..44415`):

| `rf` (4-Centroid `4,096 B`) | Best `eta` | `HMean` | Full Day-1 Cos | `span` (4 Replayed Axes) | `ker(Phi)` (4 Blind Axes) | Day-2 Cos |
|---:|---:|---:|---:|---:|---:|---:|
| `0.00` (Naive) | `0.25` | `0.7744` | `0.7058` | `0.7117` | `0.6999` | `0.8579` |
| `0.02` | `0.25` | `0.7828` | `0.7318` | `0.7514` | `0.7122` | `0.8415` |
| **`0.05` (Dev-locked & Global Opt!)** | **`0.25`** | **`0.7885`** | `0.7653` | `0.8002` | `0.7303` | `0.8132` |
| `0.10` | `0.25` | `0.7815` | `0.8095` | `0.8595` | `0.7594` | `0.7555` |
| `0.20` | `0.25` | `0.7098` | `0.8696` | `0.9264` | `0.8127` | `0.5997` |
| `0.35` | `0.55` | `0.6791` | `0.5975` | `0.9493` | `0.2457` | `0.7866` |
| `0.50` | `0.55` | `0.6292` | `0.7319` | `0.9789` | `0.4849` | `0.5519` |
| `0.80` | `1.50` | `0.3729` | `0.4487` | `0.9930` | **`-0.0955`** | `0.3190` |
| `0.95` | `5.00` | `0.1629` | `0.2618` | **`0.9957`** | **`-0.4720`** | `0.1183` |
| Unweighted `g2 + 0.1 gr` (best of 36) | `0.25` | **`0.7888`** | `0.7613` | `0.8243` | `0.6984` | `0.8183` |
| **`Protected_Orth_EP` (`4,096 B`)** | **`0.80`** | **`0.9295`** *(20-seed)* | `0.9268` | `0.9257` | **`0.9278`** | `0.9323` |

- **Verdict on 4-Centroid Replay:** Dev selection (`eta = 0.25, rf = 0.05`) hit the **exact global optimum** across all 99 convex points AND matches the 36-point unweighted ceiling (`0.7888`). Raising `rf` to protect the 4 stored centroids (`span -> 0.9957`) forces larger `eta` to compensate `(1 - rf)`, which catastrophically flips the 4 replay-blind `ker(Phi)` axes negative (`-0.4720`) — a textbook live realization of Wave 23 Theorem 2 Rank-Nullity impossibility!
- **Why `Protected_Orth_EP` (`0.9295`) Beat `8`-Centroid `Replay_OracleFullSubspace_Ref` (`0.8766`, `8,192 B`) & Long-Horizon Scope (`m2`):**
  - Mechanism decomposition on seed `44411`:
    - At `wd = 0.006, ep = 12`: `Oracle8` (`eta = 4.0, rf = 0.50`) must take a `5x` larger step size (`eta * lam = 0.024/step`) to fight `(1 - rf) = 0.50` damping and Day-1/Day-2 gradient opposition on `U`, dragging `||W||_F` down (`4.523` vs `4.945`) and capping `D2 = 0.8276` (`HMean = 0.8782`; wider grid best `rf = 0.40 -> 0.8941`; unweighted `g2 + 0.7 gr -> 0.9154`, still below `Protected`'s `0.9283`).
    - At `wd = 0.000, ep = 12`: removing weight decay lets `Oracle8` jump to `HMean = 0.9344` (`D1 = 0.9420, D2 = 0.9268`), surpassing `Protected` (`0.9196`).
    - At `wd = 0.006, ep = 40` (`480` steps): uniform shrinkage `(1 - 0.0048)^480 = 0.099` shrinks `W @ U_hat` to `10%` while unprojected `O(rel_err = 0.108)` Day-2 leakage into `U_true \cap U_hat^perp` accumulates unattenuated, dropping `Protected` `D1` to `0.4134` (`HMean = 0.5796`), whereas at `wd = 0.000, ep = 40`, `Protected` holds `HMean = 0.9330` (`D1 = 0.9247, D2 = 0.9413`). See `m2` below.

---

### 4. `CLM-3` (Wave 23 Thm 1: `6x` Zipf Skew Recurrent Reverberation vs. `Uncapped` & Recurrent MSE-EP)

- **Identical Block Equations & Pure Local Gershgorin Cap:** Verified `step_recurrent_mouth_zipf` applies identical `exp(-eta * wd)` and `eta` to `J_fill` and `J_rare` with identical Centered `+/-beta` linear-alignment EP gradient (`compute_recurrent_block_ep_grad_batch`), and `enforce_local_gershgorin_cap` uses pure local per-row L1 scaling (`min(s_i, s_j) J_ij`, `0` `eigh`/`svd`).
- **Adversarial 396-Point Wider/Denser `(eta, wd)` Sweep on `Uncapped` Linear-Alignment EP** (fresh seeds `44411..44415`):
  - `221`-point wide grid (`eta in [0.005..3.00]`, `wd in [0.002..15.0]`): Global maximum uncapped `joint = 0.1733` (`eta = 2.0, wd = 0.90`: `sil = 0.200, rare = 0.673, g_fill = 6.758, g_rare = 0.657`). Best completely silent uncapped point (`sil = 1.000`): `eta = 0.040, wd = 0.002 -> joint = 0.1500` (`g_fill = 1.035, g_rare = 0.125`).
  - `175`-point ultra-fine boundary zoom (`eta in {0.05..0.55}`, `wd in linspace(0.30, 2.00, 35)`): Best uncapped `joint = 0.1357` (`eta = 0.05, wd = 0.45`, `sil = 0.960, rare = 0.140`).
  - `LocalSpecCap` silence vs. reverb curve (`eta = 0.2, wd = 0.02`, 5 fresh seeds): monotonically smooth across `g_max in [0.40..0.97]` (`sil = 1.0000` everywhere; `rare`: `0.5633` at `0.40` -> `0.7767` at `0.55` -> `0.8900` at `0.65` -> `0.9467` at `0.75` -> **`0.9567`** at `0.82` -> `0.9667` at `0.97`).
- **CRITICAL ADVERSARIAL PROBE — Recurrent MSE-EP on the EXACT SAME `6x` Zipf-Skewed Silence + Reverberation Task (`M1`):**
  Replacing linear-alignment nudge `-beta <h, p>` with quadratic MSE nudge `+0.5 beta ||h - s_tgt p||^2` on the exact same two-block `J_fill, J_rare` `6x`-skewed silence + sustained-reverberation task:

| Recurrent MSE-EP Arm | `s_tgt` | Best `(eta, wd)` | Seeds / Epochs | `sil` | `rare` | `joint` | Mean `g_fill` (`max`) | Mean `g_rare` |
|---|---:|---|---|---:|---:|---:|---:|---:|
| **Uncapped Recurrent MSE-EP** | `1.5` | `(0.35, 0.00)` | 5 fresh / 30 ep | `1.0000` | `0.8100` | `0.8100` | `0.639` | `0.605` |
| **Uncapped Recurrent MSE-EP** | **`2.0`** | **`(0.35, 0.00)`** | **ALL 20 fresh / 30 ep** | **`1.0000`** | **`0.9508`** | **`0.9508`** | `0.899` (`1.029`) | `0.871` |
| **Uncapped Recurrent MSE-EP** | **`2.0`** | **`(0.35, 0.02)`** | **ALL 20 fresh / 30 ep** | **`1.0000`** | **`0.9450`** | **`0.9450`** | `0.892` (`1.021`) | `0.832` |
| **Uncapped Recurrent MSE-EP** | `2.0` | `(0.20, 0.02)` | 5 fresh / **200 ep** | **`1.0000`** | **`0.9567`** | **`0.9567`** | `0.840` (`0.876`) | `0.764` |
| **Uncapped Recurrent MSE-EP** | `1.8` | `(0.35, 0.00)` | 5 fresh / **200 ep** | **`1.0000`** | **`0.9267`** | **`0.9267`** | `0.784` (`0.839`) | `0.767` |
| Uncapped Recurrent MSE-EP | `2.5` | `(0.15, 0.02)` | 5 fresh / 100 ep | `0.6300` | `0.9867` | `0.6228` | `1.083` (`1.318`) | `1.029` |
| Uncapped Recurrent MSE-EP | `3.0` | `(0.15, 0.35)` | 5 fresh / 30 ep | `0.7400` | `0.8800` | `0.6537` | `1.142` | `0.590` |
| Capped Recurrent MSE-EP (`g_max=0.82`) | `3.0` | `(0.15, 0.00)` | 5 fresh / 30 ep | `1.0000` | `0.9467` | `0.9467` | `0.656` | `0.667` |
| `d444` `LocalSpecCap_EP_Mouth` (Lin-Align) | — | `(0.20, 0.02)` | ALL 20 fresh / 30 ep | `1.0000` | `0.9333` | `0.9333` | `0.748` | `0.702` |

  - **Analytical Explanation:** For pattern $p_k$ with 4 entries of $\pm 1/2$ ($p_k^3 = \frac{1}{4} p_k$), the exact recurrent MSE fixed-point gain where $h^* = s_{\mathrm{tgt}} p_k$ is $g^*(s_{\mathrm{tgt}}) = \alpha + \frac{\lambda_4}{4} s_{\mathrm{tgt}}^2 - \frac{x_{\mathrm{in}}}{s_{\mathrm{tgt}}} = 1 + 0.0625 s_{\mathrm{tgt}}^2 - 0.90/s_{\mathrm{tgt}}$. At $s_{\mathrm{tgt}} = 2.0$, $g^*(2.0) = 0.80 < 1.0$ (subcritical and self-limiting for BOTH `J_fill` and `J_rare` even under `6x` Zipf skew!), whereas at $s_{\mathrm{tgt}} = 2.5$ ($g^* = 1.031 > 1.0$) and $s_{\mathrm{tgt}} = 3.0$ ($g^* = 1.2625 > 1.0$), uncapped MSE crosses the seizure threshold while `LocalSpecCap` remains unconditionally safe (`sil = 1.0000`). Note also that at `s_tgt = 2.0, wd = 0.0, ep = 100`, training noise (`0.45`) caused a transient excursion (`g_fill max = 1.241, sil = 0.830`) that tiny `wd = 0.02` + `eta = 0.20` eliminated (`sil = 1.000` at both `100` and `200` epochs), whereas `LocalSpecCap` enforces a deterministic hard bound $\rho(J) \le 0.82 < 1.0$ regardless of loss, target scale, or noise.

---

### 5. `CLM-4` (Wave 23 Thm 3: Noisy Rival Head-Start `p = 0.25 < pCrit` Halting)

- **Identical Raw Max-Amplitude Readout:** Verified `ok = int(int(np.argmax(amps)) == int(q["tgt"]))` on ALL 4 arms (`d444_probes.py` line 1244), strictly independent RNG streams per arm (`arm_stream_id = 0, 1, 2, 3`), exact unit-sphere `loheRHS` ODE (zero `n_lit = 2` trough).
- **Exhaustive Integer Sweep `t in 1..150` Across ALL 20 Fresh Seeds (`44411..44430`):**
  - Exact `_run_clm4_arm` sweep for EVERY integer `t in 1..55`: best fixed `t <= 47` is `t* = 47` (`overall = 0.8325`, `easy = 1.0000`, `hard = 0.3300`). Even **per-seed oracle** $\max_{t \le 47} \text{acc}(t)$ has `mean = 0.8346`, `max = 0.8583` — beaten **`20/0/0`** by `Adaptive_LeaderContrast` (`1.0000`, `mean_t = 46.98`, range `[45.51, 48.19]`)!
  - Full `t = 1..150` trajectory milestones (all 20 fresh seeds): `t=1 -> 0.0000`, `t=10 -> 0.7500` (`easy=1.0000, hard=0.0000`), `t=47 -> 0.8325`, `t=54 -> >=0.90`, `t=59 -> >=0.95`, `t=65 -> >=0.99`, **`t=72 -> 1.0000`** (`1.53x` higher mean compute than `Adaptive_LeaderContrast`!).
- **10-Point `c_min` Sweep Across ALL 20 Fresh Seeds** (exact Wave 23 Thm 3 rival-peak threshold $1 - r_1/r_2 \in [1 - 1/1.8, 1 - 1/2.5] = [0.4444, 0.6000]$):

| `c_min` | Easy Acc | Hard Acc | Overall Acc | `mean_t` | `t_easy` | `t_hard` | Wave 23 Thm 3 Regime |
|---:|---:|---:|---:|---:|---:|---:|---|
| `0.00` | `0.0000` | `0.0000` | `0.0000` | `1.00` | `1.00` | `1.00` | Below `0.444` (instant rival commit) |
| `0.25` | `0.0000` | `0.0000` | `0.0000` | `1.00` | `1.00` | `1.00` | Below `0.444` (instant rival commit) |
| `0.44` | `0.2972` | `0.0233` | `0.2288` | `3.62` | `3.90` | `2.79` | Lower edge `1 - 1/1.8 = 0.4444` |
| `0.50` | `0.6522` | `0.3400` | `0.5742` | `14.05` | `8.28` | `31.37` | Inside `[0.4444, 0.6000]` transition |
| `0.55` | `0.9811` | `0.6567` | `0.9000` | `26.60` | `13.23` | `66.70` | Upper interior transition |
| `0.60` | `1.0000` | `0.9967` | `0.9992` | `38.85` | `14.44` | `112.09` | Upper edge `1 - 1/2.5 = 0.6000` |
| `0.65` | `1.0000` | `1.0000` | `1.0000` | `42.02` | `15.51` | `121.57` | Safely above rival peak (`> 0.60`) |
| **`0.72`** | **`1.0000`** | **`1.0000`** | **`1.0000`** | **`46.98`** | **`17.27`** | **`136.11`** | **Pre-registered blind threshold** |
| `0.85` | `1.0000` | `1.0000` | `1.0000` | `60.67` | `22.18` | `176.12` | High contrast (still `1.0000`) |
| `0.95` | `1.0000` | `1.0000` | `1.0000` | `82.80` | `30.87` | `238.57` | Very high contrast (`1.0000`) |

---

### 6. Gate Honesty Audit (`6` Empirical Gates vs. `14` Unit Checks)

- **`0` Tautological Empirical Gates:** Every former `d442` construction/analytic identity (`wire_orth`, `fd_gradcheck`, `subcritical_hollow`, `haar_so64_vault`, `gershgorin_cap`, `byte_budget`) has been cleanly segregated into `unit_checks` (`14/14`). All `6` `empirical_gates` are genuinely falsifiable physical/empirical checks evaluated across all `20` fresh seeds:
  1. `clm1_obeta2_vs_obeta_empirical_scaling`: finite-`beta` scaling slopes across nonlinear discrete-settled coupled EP on 20 random fresh initializations/inputs (`min slope_c = 2.02 >= 1.85`, `max slope_u = 0.93 <= 1.15`, `min ratio = 14.4x > 5x`).
  2. `clm1_eps_dose_response_and_sign_null`: end-to-end training drop `acc(0) - acc(2.4) = +0.269 > 0.10` + sign-flip negative control `max = 0.167 < 0.25`.
  3. `clm2_oja_noisy_recovery_and_continual_cos`: noisy unlabeled Oja recovery `max err = 0.1120 < 0.15` + Day-1/Day-2 continual cosine `0.927 / 0.932`.
  4. `clm3_zipf_skew_impossibility_and_mse_cal`: recurrent linear-EP Zipf impossibility (`sil=1.000, rare=0.933, unc=0.000`) + feedforward MSE self-limiting calibration (`mse=1.000, max_loop_gain=0.593 < 0.85`).
  5. `clm4_adaptive_hard_gt_easy_and_budget_match`: adaptive settling depth `min(t_hard - t_easy) = +114.0 > 40`, `hard=1.000, easy=1.000, mean_t=47.0 <= 47+3`.
  6. `clm4_zero_contrast_cmin0_false_commit`: premature `c_min = 0` negative control (`0.0000 < 0.15`).

---

## Structured Findings Summary (`0B / 1M / 4m`)

### Blockers (`0B`)
- None.

### Major / Scoping Findings (`1M`)
- **`M1` (Major Scoping Qualification — `CLM-3` Recurrent MSE-EP Self-Limiting Boundary):**
  - **Location:** `REPORT.md` L81; `d444_probes.py` L29–30, L1081–1083.
  - **Issue:** The study claims the feedforward MSE calibration *"confirms EP-legal MSE self-limits naturally without caps **when reverberation is not required**; local saturation is specifically causal **under skewed recurrent reverberation**."* Live probing proves **Uncapped Recurrent MSE-EP** (`s_tgt = 2.0`, `eta = 0.35`, `wd = 0.00/0.02`, zero spectral cap) achieves **`joint = 0.9508` (`sil = 1.0000, rare = 0.9508`) across ALL 20 fresh seeds** on the exact same `6x`-skewed recurrent reverberation task, remaining silent and accurate even at `200` epochs (`joint = 0.9567` at `eta = 0.20, wd = 0.02`).
  - **Required Scope Statement (for canon/synthesis; no code or fresh re-run needed):** Scope `CLM-3` honestly to match Wave 23 Lean 4 Theorem 1`(c)`: local Gershgorin spectral saturation (`LocalSpecCap`) is causally required under **unbounded linear-alignment / Hebbian EP (`L = -<h, p>`)** or **supercritical target-amplitude MSE ($g^*(s_{\mathrm{tgt}}) > g_{\mathrm{crit}}$, e.g., $s_{\mathrm{tgt}} \ge 2.5$)** — and serves as an unconditional hard stability guarantee independent of target scale or noise — whereas **bounded subcritical-target MSE-EP ($g^*(s_{\mathrm{tgt}}) < g_{\mathrm{crit}}$)** self-limits naturally even under `6x`-skewed recurrent reverberation.

### Minor Findings (`4m`)
- **`m1` (`CLM-1` `S1` docstring vs. metric alignment):** `d444_probes.py` L14 associates `(S1)` with `"independently dev-tuned StaticOverlay_DevTuned(eps=1.6)"`, whereas `S1_CLM1_HardOff_vs_StaticOverlayEps16_TestAcc` (L598) actually diffs `HardOff_CenteredEP` against matched-`(beta, eta)` `eps_dose_response["1.6"]` (`+0.125208`, `20/0/0`). However, the stored dev-tuned contrast `s1_hardoff_vs_overlay16_devtuned_ref` (`+0.087292`, `19/1/0`, `min = 0.0`, exact Wilcoxon `p = 3.815e-06`) is also strongly confirmed, and a 35-pt wider oracle sweep on `StaticOverlay(eps=1.6)` confirms the result holds under oracle tuning.
- **`m2` (`CLM-2` finite-horizon / noisy-Oja-basis scope under nonzero uniform weight decay):** At `12` Day-2 epochs (`wd = 0.006`), `Protected_Orth_EP` (`0.9295`) crushes all byte-matched 4-centroid replay (`<= 0.7888`) and even beats convex-combined `2x`-byte `Oracle8` (`0.8766`) because `Oracle8` pays `5x` higher decay per step (`eta = 4.0`). At long horizons (`40` epochs = `480` steps) with `wd = 0.006` and noisy Oja error `rel_err = 0.108`, `(1 - eta*lam)^T = 0.099` shrinks `W @ U_hat` below accumulated `O(rel_err)` Day-2 leakage (`D1 -> 0.4134`), whereas at `wd = 0.0` `Protected` retains `HMean = 0.9330` at `40` epochs. Document this exact finite-horizon / subspace-accuracy scope boundary alongside Wave 23 Thm 2.
- **`m3` (Report & docstring label typos — zero numerical impact):**
  - `generate_report.py` L150 (`REPORT.md` L56) prints `agg['clm2_max_oja_orth_err']` (`5.50e-16`) with label **`mean`** instead of **`max`** (true mean is `4.04e-16` — conservative).
  - `d444_probes.py` comments/docstrings have minor stale numbers vs. actual executed `D444Config` (`L20` lists 6 `rf` values instead of actual 8; `L27/L1707` say `7 x 10 = 70`-pt grid instead of actual `7 x 11 = 77`-pt grid; `REPORT.md` L34 writes `14 epochs x 3 settles = 420` omitting `x 10 batches/epoch`; `run_d444.py` L109 gate rule string omits `max_loop_gain < 0.85` enforced in L437).
- **`m4` (`CLM-4` `S4` high correlation with Primary `CLM-4`):** Because `easy_acc = 1.0000` on all 20 seeds for both `Adaptive` and fixed `t = 47` (and both `BestFixedT` and `FixedBudget_MeanT` select `t = 47`), `S4` (`hard_acc` diff vs `BestFixedT`) correlates at `r = +0.8636` with Primary `CLM-4` (`overall_acc` diff vs `max` of 3 arms on independent RNG streams). Not a duplicate or exact affine alias (`d442`'s `r = 1.0000` bug is cured), but note transparently in the secondary correlation inventory.
