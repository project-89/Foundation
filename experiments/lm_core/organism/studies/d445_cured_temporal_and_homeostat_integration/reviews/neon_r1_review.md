# Adversarial Live-Probing Referee Review — Stage S10-B2 (`d445_cured_temporal_and_homeostat_integration`)

- **Referee:** `Neon xhigh` (Cold-Start Independent Live-Probing Audit, Round 1)
- **Target Worktree:** `/Users/parzival/workspace/oneirocom/project89/wt-d445-cured-temporal-homeostat` (branch `exp/d445-cured-temporal-homeostat`)
- **Commits Audited:** Commit 1 Lock `84043d961b2b99f07f8e000cb7e4633e5eccd29f` (`12` files, `0` fresh) | Commit 2 Sealed Fresh `a5213a3a975402f002f777e557342f53fa77d722` (`4` fresh files only)
- **Worktree Cleanliness:** `git status --porcelain --ignored` verified **empty** before and after all live probes (strictly read-only).
- **Finding Counts:** **`0B / 0M / 5m`** (`0` Blockers, `0` Majors, `5` Minors / Scoping Notes: `m1`–`m4` scientific claim-scoping boundaries, `m5` cosmetic comment/test-step nit)
- **VERDICT:** **`APPROVE_WITH_SCOPING`**

---

## Executive Summary

Stage S10-B2 (`d445_cured_temporal_and_homeostat_integration`) **genuinely and rigorously cures every `d443` blocker and major failure mode**. Every single chain-of-custody invariant, AST/runtime purity guarantee, bit-exact `python3 == python3 -O == JSON` parity check (`44511` and `44520`), exact `2^20` DP Wilcoxon / Holm / BH-FDR / Student-$t$ statistic, and full locked dev-grid hash (`selection_sha256 = c3cc159a9290a0af3b4cea8dc61d52b0bd013af57930cada572c4188f73a2626`) reproduced **bit-identically** under independent cold-start execution.

More importantly, all four physical rungs (`CTH-1` through `CTH-4`) and all five physical-causality laws withstood aggressive adversarial live probes that went well beyond the study's own diagnostics:
- **`CTH-1`:** Strictly unit-norm inputs (`max | ||x_t|| - 1.0 | = 2.220e-16`), `NormPow8` completely neutralized (`max | ||x_t||^8 - 1.0 | = 1.776e-15`, `0.7282` vs `TrueEMA = 0.7342`), and `CommitSlot_ResonanceGated_EP` (`0.9656` on 5 fresh seeds) maintains a **`+20.89 pp`** lead even against a **204-config post-hoc fresh-seed oracle `TrueEMA`** (`0.7567` best across `std`/`sqrt_T`/`l2_per_ep` normalization $\times$ `none`/`batch`/`loo`/`ema_r` baselines $\times$ `rho` up to `1.0` $\times$ `eta` up to `2500.0`). Full-episode multi-tick `BPTT_Oracle_Ref` FD gradchecks pass to `cos = 1.000000000000` (`rel_err = 2.08e-10` on `CTH-1`, `7.43e-11` on `CTH-2`).
- **`CTH-2`:** Clean orthogonal `2x2` (`WM x Credit`) dominance (`+41.7 pp` pure credit, `+47.6 pp` pure WM). A 150-config post-hoc `GatedWire_EMACredit` sweep peaked at `0.6813` on 5 fresh seeds (`rho_e = 0.99, eta = 350, base = none`) and regressed to **`0.5444`** across all 20 fresh seeds (`20/20` losses to `GatedWire_GatedCredit = 0.9744`, `mean diff = +43.00 pp`, `min diff = +13.75 pp`). Non-Abelian `(A, B)` vs `(B, A)` causality is confirmed under both `CommutingWire_I_Ablation` (`all4 = 0.2500`) and swept `AbelianNonIdWire_Diag` (best `all4 = 0.7263`, `(AB/BA) = 0.5025` chance). Under an adversarial **randomized/jittered cue-timing** test (`t1 ~ U{2..7}`, `t2 = t1 + U{3..9}`, test readout at final tick `t = 27` with zero cue-tick indices), `GatedWire_GatedCredit` still achieves **`0.9650` all-4 / `0.9375` `(AB/BA)`**.
- **`CTH-3`:** All 6 cells at `M = 64` and `M = 256` initialize genuinely uniform in $[-\pi, \pi]$ (observed mean `R_init` matches Rayleigh theory $\sqrt{\pi / (4M)}$: `0.1106` vs `0.1108` at `M = 64`; `0.0559` vs `0.0554` at `M = 256`). Unsupervised 1D 2-means uses zero regime labels and is order-invariant (`diff = 0.00e+00`). Under an **Extreme Phase-Swap** (`Critical`/`Hot` initialized at exact `R_init = 1.0000`, `Cold` at exact anti-phase `R_init = 0.0000`), endogenous selection still hits **`480/480` (`1.0000`)** (`Cold/Crit/Hot` acc = `1.0000 / 1.0000 / 0.9938`). A **255-point dense static `(T, h_bar)` grid (`15 x 17`)** caps at `0.5300` (`0.5633` even for a per-seed post-hoc oracle static) vs `Endogenous = 0.9912`.
- **`CTH-4`:** AST branch audit verifies **zero** `if arm`, **zero** `if T >=`, and **zero** `if regime` branches inside oscillator dynamics (`run_unified_life_oscillators`) or local Hebbian plasticity (`apply_uniform_hebbian_plasticity`, which does not even accept `T_noise`). Continuous `T` sweeps across `h_bar in {0.64, 0.74, 0.94}` confirm smooth physical Langevin-Hebbian degradation; a **90-point dense static grid (`10 x 9`)** confirms no static point beats `BestStatic_TH4 = 0.4167` vs `Endogenous = 0.9563`; `WireFrozen` drops `-59.18 pp` (10-seed probe; `-59.10 pp` sealed); removing the `AnswerHomeostasis` cap (`kappa = 1.05`) inflates norms to `1.1685` and degrades Day-1 retention by `-5.42 pp` (`-6.04 pp` sealed) via rival co-ignitions; and 100% of Day-2 recalls are clean single-slot ignitions (`multi = 0.0000`).
- **Gate Honesty:** All `8/8` `empirical_gates` are strictly falsifiable empirical checks; all `15/15` deterministic/analytic/hygiene/construction checks are cleanly segregated in `unit_checks`.

No code changes or re-runs are required. The verdict is **`APPROVE_WITH_SCOPING`** strictly to keep four mechanistic boundaries (`m1`–`m4`) crystal clear when citing `d445`.

---

## 1. Custody, Lock, Purity, Stats, Parity & Dev-Grid Audit

| Check | Independent Verification Result | Status |
|---|---|---|
| Pre-fresh lock (`run_d445.py --verify-lock`) | `verified = true`, `11/11` files verified, `lock_sha256 = 48b249ed37edf1070c2b0ec31c04f6c148c1bcc1ea286eb8a967a7d6d4588f7a`, `selection_sha256 = c3cc159a9290a0af3b4cea8dc61d52b0bd013af57930cada572c4188f73a2626` | **PASS** |
| Two-commit git custody (`84043d961` vs `a5213a3a9`) | Commit 1 adds 12 files (`PREREG_LOCK.json`, 6 `.py` files, 5 dev artifacts, `0` fresh files); Commit 2 adds strictly 4 fresh files (`REPORT.md`, `results_d445.json`, `audit_extract.json`, `artifacts/py_pyo_parity.json`), `0` edits to locked files | **PASS** |
| AST + raw text audit (all 6 `.py` files) | `0` bare `assert`s; `0` forbidden imports (`scipy`, `torch`, `jax`, `sklearn`, `pickle`, etc.); `0` forbidden AST symbols (`argmax..solve`, `eigh`, `svd`, `qr`, `det`, `sort`, `sorted`, etc.) in `d445_body.py`; `0` raw `"argmax"` strings in `d445_body.py` | **PASS** |
| Live `sys.setprofile` on full fresh seed `44511` | `evaluate_single_seed(44511, ..., run_unit_checks=True)` executed in fresh subprocess with `sys.setprofile`: **`0`** `pickle`/`_pickle` calls, **`0`** banned calls (`EVAL_ONLY_PROFILE_CALLS: []`), `unit_checks_passed = True` | **PASS** |
| Exact nonparametric inference & CIs (`n = 20`) | Recomputed independently from `results_d445.json["per_seed"]`: `0` mismatches across all 4 Primary Holm (`p = 2/1048576 = 1.907349e-06`, `p_adj = 7.629395e-06`, all `20/0/0`) and all 6 Secondary BH-FDR (`p = q = 1.907349e-06`, all `20/0/0`, `0` reversals). Simpson integration confirms `Student-t CDF(2.093024054408263, df=19) = 0.97500000000000` (`err = 5.66e-15`). `0` duplicate contrast vectors across all 10 contrasts. `audit_extract.json == results_d445.json - per_seed` (`True`). `REPORT.md` byte-identical to `generate_report(results_d445.json)` (`True`). | **PASS** |
| Bit-exact `python3 == python3 -O == results_d445.json` | Seed `44511` (`uc=True`): `py = pyO = json = 810fbefd292f52d4...` (`ALL_EQUAL=True`). Seed `44520` (`uc=False`): `py = pyO = json = afa7f17c334a9764...` (`ALL_EQUAL=True`). | **PASS** |
| Bit-exact dev-grid reproduction (`workers=4`) | Independent in-memory `run_dev_hyperparam_grid_search(DEV_SEEDS, D445Config(), workers=4)` (`130.42s`): `repro selection_sha256 == stored selection_sha256 == c3cc159a9290a0af3b4cea8dc61d52b0bd013af57930cada572c4188f73a2626`, `selected` and `grids` dicts bit-identical (`True`). | **PASS** |
| Dev-to-fresh generalization | Primary diffs generalize cleanly with zero dev overfitting: `CTH-1`: `+0.2028 -> +0.2029`; `CTH-2`: `+0.3588 -> +0.3766`; `CTH-3`: `+0.4550 -> +0.4644`; `CTH-4`: `+0.5312 -> +0.5396`. | **PASS** |

---

## 2. `CTH-1` Adversarial Live-Probing Audit (Equal-Norm `C0` Resonance Gating)

### Live-Probing Evidence
1. **Exact Unit-Norm Verification Across All 20 Fresh Seeds (`44511..44530`, std + noisy `S1`):**
   - `max | ||x_t||_2 - 1.0 | = 2.220e-16` (machine epsilon).
   - `max | ||x_t||_2^8 - 1.0 | = 1.776e-15` (`NormPow8_EqualNorm_Null` weight is algebraically identical to `1.0` at every tick; fresh `n = 20` accuracy `0.7282` matches `TrueEMA = 0.7342`, confirming zero norm shortcut).
2. **`C0` Quintic Stuart-Landau Resonance Separation (seed `44511`, `L = 32`):**
   - Standard stream: linear subspace projection `||U_sens x||` is `0.929 ± 0.027` (cues) vs `0.378 ± 0.099` (distractors); `C0` settled amplitude `||r*||` amplifies this into a sharp bistable gap `1.211 ± 0.069` (`min = 0.883`) vs `0.214 ± 0.067` (`max = 0.646`), cleanly bracketing the unsupervised 1D 2-means threshold `theta_res = 0.715607`.
   - Noisy overlap stream (`S1`, equal norm): `||U_sens x||` narrows to `0.826 ± 0.060` vs `0.481 ± 0.100`, yielding overlapping `||r*||` (`0.867 ± 0.194` vs `0.290 ± 0.085`), imperfect gate `F1 = 0.8372`, and still a `+37.50 pp` (`20/0/0`) win over matched `TrueEMA` (`0.9213` vs `0.5463`).
3. **Strengthened `TrueEMA` Adversarial Attack (204 configs, fresh seeds `44511..44515`, post-hoc oracle):**
   - Swept `norm in {std, sqrt_T, l2_per_ep}` $\times$ `baseline in {none, batch, loo, ema_r}` $\times$ `rho in {0.95, 0.995, 1.0}` $\times$ `eta` up to `2500.0`:
     - Best post-hoc oracle `TrueEMA`: **`0.7567`** (`L8=0.812, L16=0.780, L32=0.678` at `norm=l2_per_ep, base=ema_r, rho=1.0, eta=32.0`).
     - Locked `CommitSlot_ResonanceGated_EP` on the exact same 5 seeds: **`0.9656`** (`+20.89 pp` margin survives even against a 204-config post-hoc oracle!).
4. **Full-Episode `BPTT_Oracle_Ref` FD Gradcheck (independent 12-tick, `carry = 0.25`, 40 random coordinates):**
   - `CTH-1` (12 ticks, `t_dec = 4`): `cos = 1.000000000000`, `rel_err = 2.082e-10`.
   - `CTH-2` (12 ticks through live `SO(64)` wire, `t_dec = 7`): `cos = 1.000000000000`, `rel_err = 7.426e-11`.
5. **Pre-Existing Sensory Subspace Probe (`m1`):**
   - `U_sens` (`8 x 64`) is constructed at initialization via Householder `SO(64)` (`d445_body.py:500-501`) and task prototypes are taken from it (`protos = base_body.U_sens[:4]`, `d445_probes.py:480`).
   - Testing an EMA weighted directly by linear projection energy onto `U_sens` (no Stuart-Landau ODE) on the same 5 fresh seeds: `||U_sens x||^2` peaks at **`0.9311`** (`eta = 450.0`, `-3.45 pp` below `CommitSlot`'s `0.9656`), and `||U_sens x||^8` peaks at **`0.9644`** (`eta = 220.0`).
   - **Finding `m1` (Scoping):** Explicitly scope `CTH-1`/`CTH-2` claims as demonstrating endogenous bistable resonance gating **given a pre-existing structural sensory manifold `U_sens`** (analogous to an innate sensory filter bank / cochlea), NOT de novo unsupervised discovery of `U_sens` from unaligned stimuli. The quintic Stuart-Landau `C0` resonator physically realizes the high-order selectivity (`+3.45 pp` over quadratic subspace weighting, matching 8th-power weighting while producing bimodal amplitudes suitable for unsupervised 1D 2-means thresholding).

---

## 3. `CTH-2` Adversarial Live-Probing Audit (`2x2` Factorial & Non-Abelian `S_3` Wire)

### Live-Probing Evidence
1. **Strengthened `GatedWire_EMACredit` Adversarial Attack (150 configs across `norm`, `base`, `rho_e`, `eta`):**
   - On 5 fresh seeds (`44511..44515`), the post-hoc best config was `(norm=std, base=none, rho_e=0.99, eta=350.0)` at `0.6813`.
   - Evaluating that exact strongest candidate across **all 20 fresh seeds (`44511..44530`)**: mean accuracy regresses to **`0.5444`** (below the locked dev-grid winner `0.5578`), losing **`20/20`** seeds to `GatedWire_GatedCredit = 0.9744` (`mean diff = +0.4300`, `min diff = +0.1375`).
   - Why pure delayed credit fails even with matched gated working memory: although `z_work = Q_2 Q_1 z_0` persists across post-cue ticks `t = 12..23`, the body emits fresh Boltzmann action samples `acts_t` every tick while delayed reward `r_23` evaluates only the committed decision action at `t = 11`; un-gated EMA dilutes `phi_{11}` with 23 ticks of uncorrelated action-eligibility noise.
   - Wider 40-config sweep of `EMAWM_GatedCredit` (`rho_s in [0.3..0.99]`, `eta in [4..600]`) caps at **`0.5150`** (`rho_s = 0.96, eta = 220.0`), leaving the orthogonal pure-WM gap (`+47.6 pp` sealed) equally ironclad.
2. **Non-Abelian `(A, B)` vs `(B, A)` Failure Under BOTH Commuting Ablations:**
   - Independent `eta in {4, 16, 64, 128, 220}` sweeps on 5 fresh seeds:
     - `CommutingWire_I_Ablation`: best `all4 = 0.2500`, `(AB/BA) = 0.1000` (sealed `0.2500 / 0.2250`).
     - `AbelianNonIdWire_Diag` (non-identity commuting `SO(48)` wire, single shared frame `U_0` so `Q_A Q_B == Q_B Q_A`): best `all4 = 0.7263` ($\le 0.75$ theoretical Abelian ceiling), **`(AB/BA) = 0.5025`** (exact chance; sealed `0.7128 / 0.4881`).
     - `GatedWire_GatedCredit` (non-Abelian 4-frame `SO(48)` wire, `||[Q_A, Q_B]||_F = 9.83`): best `0.9875 / 0.9875` (sealed locked `0.9744 / 0.9625`).
3. **Zero Oracle Slot-1 / Slot-2 Tick Index — Adversarial Jittered-Timing Live Probe:**
   - Code inspection confirms `GatedWire_GatedCredit` uses strictly endogenous `w1_t = g_t (1 - occ_t)`, `w2_t = g_t occ_t` driven by `cue_cnt += g_t` (zero `t_c1`/`t_c2` in wire transport or eligibility trace).
   - **Live jitter test (5 fresh seeds):** Randomized per-episode `t1 ~ U{2..7}`, `t2 = t1 + U{3..9}` inside `T_ep = 28`, and evaluated held-out accuracy at final tick `t = 27` with **literally zero knowledge of `t1` or `t2` at test time**: `GatedWire_GatedCredit` achieved **`0.9650` all-4 / `0.9375` `(AB/BA)`**!
4. **Cosmetic Minor (`m5`):** Inline comment at `d445_probes.py:1873` lists stale grid counts (`8x6x2=96 + 5x5=25 + 4x5=20`), whereas the actual executed locked grid has `8x5x2 + 5x4 + 4x4 = 116` points (accurately reported in `REPORT.md`). Also, test evaluation (`d445_probes.py:454, 838`) adds `+8` settling steps on the readout tick (`t == t_cue` / `t == t_c2`) symmetrically across all arms (harmless; our jittered probe with constant `14` steps and readout at `t = 27` confirmed no reliance on it).

---

## 4. `CTH-3` Adversarial Live-Probing Audit (Uniform Init + Unsupervised 2-Means + Phase-Swap + `M = 64 -> 256`)

### Live-Probing Evidence
1. **Verified Identical Uniform $[-\pi, \pi]$ Initial Phases Across ALL 6 Cells:**
   - `_prepare_cth3_trial` (`d445_probes.py:978-979`) initializes `phases = rng.uniform(-math.pi, math.pi, size=m_tot)` identically across all 6 `(occ, regime)` cells when `swap_phases = False`.
   - Across all 20 fresh seeds (`120` cell means per scale):
     - `M = 64`: mean `R_init = 0.1106` (exact Rayleigh expectation $\sqrt{\pi/4}/\sqrt{64} = 0.1108$, range `[0.0760, 0.1525]`).
     - `M = 256`: mean `R_init = 0.0559` (exact Rayleigh expectation `0.0554`, range `[0.0377, 0.0753]`).
2. **Unsupervised 1D 2-Means & Zero-Retune `M = 64 -> 256` Transfer:**
   - `_calibrate_c4_thresholds_unsupervised_on_dev` (`d445_probes.py:1785-1786`) passes only unlabeled pooled `r_pool` and `nov_pool` into `calibrate_unsupervised_1d_threshold`; independent permutation test confirms exact order-invariance (`diff = 0.00e+00`).
   - Locked `M = 64` thresholds (`R_thresh = 0.5021, nov_thresh = 0.2353`) transfer to `M = 256` with `1.0000` regime accuracy, `0.9942` mean score, and `0.9750` worst-cell score.
3. **Independent Extreme Phase-Swap Stress Test (5 fresh seeds, `M = 64`, `480` trials):**
   - Stronger than `d445`'s own `N(0, 0.16)` Phase-Swap: initialized `Critical_Recall` and `Hot_Exploration` at **exact synchrony `R_init = 1.0000`** (`theta_k = 0.73`), and `Cold_Consolidation` at **exact anti-phase `R_init = 0.0000`** (`theta_k = 2*pi*k/M - pi`):
     - Selector accuracy: **`480/480` (`1.0000`)**.
     - `Cold_Consolidation`: `R_init = 0.0000 -> R_probe = 0.9895`, `acc = 1.0000`.
     - `Critical_Recall`: `R_init = 1.0000 -> R_probe = 0.0570`, `acc = 1.0000`.
     - `Hot_Exploration`: `R_init = 1.0000 -> R_probe = 0.0117`, `acc = 0.9938`.
4. **Independent 255-Point Dense Static Grid (`15 x 17`) + Per-Seed Post-Hoc Oracle Static (`M = 64`, 5 fresh seeds):**
   - Best dense static across 255 points: **`0.5300`** at `(T = 0.33, h_bar = 0.88)` (`Cold = 0.020, Crit = 0.570, Hot = 1.000`) and `(T = 0.26, h_bar = 0.78)` (`Cold = 0.020, Crit = 0.640, Hot = 0.930`), matching the locked 81-pt `BestStatic` (`0.5271`).
   - Even a **per-seed post-hoc 255-point oracle static** reaches only **`0.5633`** (range `[0.5500, 0.5833]`) vs `Endogenous = 0.9912`.
5. **Matched-Ambiguity `Critical_Recall` Boundary (`m2`):**
   - In `CTH-3` (`d445_probes.py:1016-1021`) and `CTH-4` (`d445_probes.py:1371-1375`), `Critical_Recall` uses higher rival mixing during the probe window (`w_riv = 0.58 ± 0.16`) than during the main recall window (`w_riv = 0.22`).
   - Live matched-ambiguity stress test (5 fresh seeds, `M = 64`, zero `sin()` modulation):
     - `Matched high-mix (probe=0.58, main=0.58)`: `p_cons = 0.761`, `R_probe = 0.021`, `sel_crit = 1.000`, `acc = 1.000`.
     - `Matched mid-mix (probe=0.45, main=0.45)`: `p_cons = 0.868`, `R_probe = 0.058`, `sel_crit = 1.000`, `acc = 1.000`.
     - `Matched low-mix (probe=0.22, main=0.22)`: `p_cons = 0.970 > p_crit = 0.90`, `R_probe = 0.961`, `sel_crit = 0.000`, `acc = 0.000`.
   - **Finding `m2` (Scoping):** The bifurcation does NOT require probe-vs-main mismatch or sinusoidal modulation (matched `w_riv = 0.45` and `0.58` both achieve `1.000/1.000`), but its physical detection envelope requires sufficient dual-attractor ambiguity during sensing (`p_cons < p_crit = 0.90`); mild interference (`w_riv = 0.22`) remains unimodal under `beta = 14` and classifies as `Cold`.

---

## 5. `CTH-4` Adversarial Live-Probing Audit (Zero Scripted Drift + Causal `SO(64)` Wire + Day-2 + Binding Cap)

### Live-Probing Evidence
1. **Exhaustive AST Branch Audit (`0` Scripted Drift / Arm / Regime Hacks):**
   - `run_unified_life_oscillators`: literally **1** `if` statement (`if t_val > 0.0`, skipping noise draw at `T = 0`).
   - `apply_uniform_hebbian_plasticity`: literally **1** `if` statement (`if use_answer_homeo_cap`); does not even receive `T_noise`, `regime`, or `arm`.
   - `select_homeo_point`: signature strictly `(R, nov, selector_params)`; literally **2** `if` statements (`if nov_val >= nov_thr`, `if r_val >= r_thr`).
   - `_run_cth4_arm`: no `arm` parameter; `if regime == ...` appears exclusively in environment cue synthesis (`L1356-1386`) and utility scoring (`L1423-1429`).
2. **Continuous Temperature Sweep (`T in [0.0, 0.05, 0.10, 0.20, 0.35, 0.56, 0.80]`, 5 fresh seeds):**
   - At `h_bar = 0.74`: `D1_ret` decays smoothly and physically from `1.0000` (`T=0.00`) $\to$ `0.4167` (`T=0.05`) $\to$ `0.1417` (`T=0.10`) $\to$ `0.1667` (`T=0.20, 0.35`) $\to$ `0.1500` (`T=0.56`) $\to$ `0.0333` (`T=0.80`); `D2_rec` rises from `0.0000` $\to$ `0.4750` (`T=0.35`) then degrades to `0.3875` (`T=0.80`). Identical smooth physical behavior confirmed at `h_bar = 0.64` and `h_bar = 0.94`.
3. **Mechanistic Dissection of `S6` Day-1 Loss Under `AlwaysHot` (`m3`):**
   - Inspecting final keys `K_bank` on seed `44511` decomposed `AlwaysHot (0.56, 0.74)` Day-1 loss (`1.000 -> 0.167`) into two 100% physical Langevin-Hebbian effects:
     - **Thermal immature-pool over-nucleation / duplicate-clone interference (dominant at `T = 0.05..0.56`):** sustained `T = 0.56` during Cold/Critical phases thermally nucleates all `36/36` immature slots, imprinting **`29` duplicate copies of Day-1 concepts** into slots `12..47` (leaving only `7` slots for Day-2 and causing `20/24` dual-slot collisions `imm_clash = 20` under the strict `sum(pm >= theta_lit) == 1` recall criterion).
     - **Direct Day-1 key-norm shrinkage (monotone in `T`, dominant by `T = 0.80`):** mean Day-1 key norm shrinks `1.028` (`Endo`) $\to$ `0.895` (`T = 0.56, h_bar = 0.74`, reducing Day-1-only retention `D1_ret(d1_only)` to `0.792`; `0.750` at `h_bar = 0.94`) $\to$ `0.817` (`T = 0.80`, collapsing `D1_ret(d1_only)` to **`0.250`**!).
   - **Finding `m3` (Scoping):** Both mechanisms emerge organically from the single uniform Langevin-Hebbian law with zero scripted drift; however, prose describing `S6` at `T = 0.56` should attribute the `+87.3 pp` gap accurately to **physical thermal-Hebbian degradation combining thermal over-nucleation/cloning interference in immature slots (dominant at `T = 0.56`) and direct Day-1 key-norm shrinkage (`-21..-25 pp` at `T = 0.56`, `-75 pp` at `T = 0.80`)**, rather than purely direct Day-1 weight erasure.
4. **Dense 90-Point Static Grid (`10 x 9`), Static Probe-Parity, `WireFrozen`, `NoCap`, and Day-2 Multiplicity:**
   - Dense 90-pt grid (5 fresh seeds): best static point anywhere in `[0.0, 0.90] x [0.12, 0.94]` is **`0.4167`** (`T = 0.0, h_bar in [0.58..0.86]`, `util = 0.2500, D1 = 1.0000, D2 = 0.0000`), matching locked `BestStatic_TH4 = 0.4167` vs `Endogenous = 0.9563`.
   - Static probe-parity check (giving static arms the same 22-step neutral probe before `main_stream`): `BestStatic` `0.4167 -> 0.4167`, `AlwaysHot` `0.2812 -> 0.2812`, `AlwaysCold` `0.3743 -> 0.3774` (zero bias).
   - `WireFrozen_Identity_Ablation` (10 fresh seeds): `Endo = 0.9536 -> WireFrozen = 0.3618` (**`-59.18 pp`**, matching sealed `-59.10 pp`).
   - `Endogenous_NoCap_Diag` (10 fresh seeds): removing `AnswerHomeostasis` (`kappa = 1.05`) inflates norms to **`1.1685`** and causes real Day-1 retention failure (`1.0000 -> 0.9458`, `-5.42 pp`; `7` rival co-ignitions on 5 seeds vs `0` with cap; sealed `-6.04 pp`).
   - Day-2 multiplicity (5 fresh seeds): **`100%`** of Day-2 hits are exact single-slot recalls (`exact1 = 0.8750, multi = 0.0000`).
5. **Known-Clock Covariant Parallel Transport Scope (`m4`):**
   - In `CTH-4` (`d445_probes.py:1343-1389`), world rotation `q_env = body.wire.eval_env_q_in(t_phase)` is inverted by `body.wire.transport_inverse(...)` (`Q_in^T Q_env = I` when live vs uninverted `Q_env` when `wire_frozen = True`).
   - **Finding `m4` (Scoping):** While genuinely causal (`-59.1 pp` collapse when frozen), scope `CTH-4`'s `SO(64)` wire explicitly as **known-clock covariant parallel transport** (maintaining canonical alignment with a phase-synchronized rotating world gauge), distinct from `CTH-2`'s uncancelled non-Abelian group-state computation `Q(r_2) Q(r_1) z_0`.

---

## 6. Gate Honesty Audit (`8` Empirical Gates vs `15` Unit Checks)

- **Zero tautological empirical gates (`0/8`).** Every single gate in `empirical_gates` tests a strictly falsifiable empirical outcome (held-out task accuracy, noisy-overlap F1 + L32 margin, orthogonal `2x2` factorial + wire ablation drops, 4-slice `CTH-3` margins, worst-cell transfer + Phase-Swap survival, 81-pt static 3-way ceiling, `CTH-4` utility/Day-1/Day-2/wire-drop, and `CTH-4` static margin + thermal-degradation drop).
- All `15/15` deterministic checks (zero asserts, AST/text purity, live `sys.setprofile`, seed disjointness, `python3 == python3 -O` parity, DP Wilcoxon identity, non-duplicate contrasts, equal-norm construction, `SO(64)` orth/det/comm/`I_outer` geometry, EP/BPTT FD gradchecks, `C4` signature, uniform `R_init`, `AnswerHomeostasis`/`SatCap` bounds, and `selection_sha256` custody) are cleanly isolated in `unit_checks`.

---

## Final Finding Register & Verdict

- **Blockers (`0`):** None.
- **Majors (`0`):** None.
- **Minors / Scoping Notes (`5`):**
  - `m1`: Scope `CTH-1`/`CTH-2` `C0` sensory manifold `U_sens` as a pre-existing structural resonator subspace (not learned online); `C0` bistability adds `+3.45 pp` over quadratic subspace weighting and enables unsupervised 1D 2-means thresholding.
  - `m2`: Scope `CTH-3`/`CTH-4` `Critical_Recall` bifurcation to its physical operating envelope (`p_cons < p_crit = 0.90` during sensing); matched `w_riv = 0.45` and `0.58` pass `1.000/1.000`, whereas matched low-ambiguity `w_riv = 0.22` crosses into the unimodal `Cold` basin (`p_cons = 0.970`).
  - `m3`: Scope `CTH-4` `S6` Day-1 protection (`+87.3 pp` vs `AlwaysHot` at `T = 0.56`) accurately as physical Langevin-Hebbian protection against **combined thermal immature-slot over-nucleation/cloning interference (dominant at `T = 0.56`) and direct Day-1 key-norm shrinkage (`-21..-25 pp` at `T = 0.56`, `-75 pp` at `T = 0.80`)**.
  - `m4`: Scope `CTH-4` `SO(64)` wire causality as **known-clock covariant parallel transport** (`Q_in(t)^T Q_env(t) = I`), distinct from `CTH-2`'s uncancelled non-Abelian group-state composition.
  - `m5`: Cosmetic inline comment mismatch at `d445_probes.py:1873` (`96/25/20` comment vs actual `80/20/16 = 116`-pt locked grid; `REPORT.md` is accurate) and symmetric `+8` extra test-tick settling steps at `d445_probes.py:454, 838`.

**FINAL VERDICT: `APPROVE_WITH_SCOPING` (`0B / 0M / 5m`)**
