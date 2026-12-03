# Stage S10-B (`d443_temporal_and_homeostat_integration`) — Adversarial Referee Audit (`Neon xhigh`, Round 1)

- **Target Worktree:** `/Users/parzival/workspace/oneirocom/project89/wt-d443-temporal-homeostat` (strictly read-only; `git status --porcelain --ignored` empty before and after audit)
- **Branch / Commits:** `exp/d443-temporal-homeostat-integration` | Commit 1 lock: `eeb38de0b5cea1b4a1f73fdd7aa8f96ad91edffa` | Commit 2 fresh `n = 20`: `21a2a7cd8439e2de8685c7de697b3de3a81bf9cb`
- **Issue Tally:** **`2B / 2M / 4m`** (`2` Blockers, `2` Majors, `4` Minors)
- **VERDICT:** **`MAJOR_REVISIONS`**

---

## Executive Verdict & Summary

Stage S10-B (`d443`) executes **impeccable custody, purity, determinism, statistical rigor, and dev-grid reproducibility** (`11/11` pre-fresh cryptographic lock intact, `0` bare `assert`s, `0` forbidden imports/AST/text hits in `d443_body.py`, `0` runtime `pickle`/banned calls under live `sys.setprofile`, `0.000e+00` statistical discrepancy across all 10 contrasts, `0` duplicate secondaries, bit-exact `python3 == python3 -O == results_d443.json` on fresh seeds `44311` and `44320`, bit-exact dev-grid `selection_sha256` reproduction, and exact FD gradcheck `cos = 1.000000000` for both reciprocal EP and reverse-mode BPTT).

Moreover, **three of the four primary rungs (`TH-1`, `TH-2`, `TH-3`) survive ruthless live counterfactual probing**:
- **`TH-1` (`TEMPORAL-1/2`):** Genuine shared `64`-D Ear delayed credit with endogenous salience gating (zero oracle flag). Even after pushing `TrueEMA` past its truncated dev-grid boundary (`rho = 0.999, eta <= 110`) to the un-decayed uniform average `(rho = 1.0, eta = 900.0)` across all `20` fresh seeds, `CommitSlot_Elig_EP` (`0.9943`) still decisively beats `TrueEMA(1.0, 900.0)` (`0.6642`, `+0.3301`, `20/20` wins, `p = 1.91e-06`), and survives noisy-gate stress down to `~2σ` norm separation.
- **`TH-2` (`TEMPORAL-3`):** Genuinely endogenous 2-hop commit-slot XOR (`w1 = g*(1-occ), w2 = g*occ`, zero oracle slot timing). Even extending `TrueEMA_2Hop` to `rho_s = rho_e = 1.0, eta = 3000`, `TrueEMA_2Hop` caps at `0.5680` vs `TwoHop_CommitSlot_Elig = 0.9141` (`0.9509` on all 20 fresh seeds), and `TwoHop_CommitSlot_Elig` holds `0.8931` under `3.93σ` noisy salience.
- **`TH-3` (`HOMEOSTAT-2`):** Strictly zero-occupancy/zero-regime `select_homeo_point(R, nov)`, genuine circular `phaseCoherence` + local drive residual, true `2x3` factorial `M = 64 -> 256` zero-retuning transfer (verified all the way to `M = 1024, occ = 0.75` with `1.00` selector accuracy!), and a 108-point dense static `(T, h_bar)` sweep confirms an insurmountable 3-way tradeoff ceiling (`<= 0.5405` global static, `<= 0.5532` per-seed oracle static vs `Endogenous_C4 = 0.9896`).

However, live counterfactual ablations uncovered **two Blockers (`B1`, `B2`)** invalidating **`TH-4` (`HOMEOSTAT-3`)** and the claimed cross-organ **live `SO(64)` wire integration**:
1. **`B1` (Decorative `SO(64)` Wire):** Across all 4 rungs, `GivensHouseholderSO64Wire` is **100% causally disconnected**. In `TH-4`, `z_work = body.wire.transport(z_work)` is write-only dead state never consumed by any trial, cue, memory key, oscillator, or score — zeroing `Q_in = 0` or replacing `Q_in = I` produces **literal `0.000000` delta** on utility, retention, and joint score. In `TH-1`, `z_in_state = ... body.wire.transport_in(...)` (`d443_probes.py:319`) is likewise write-only dead state; `TH-2` and `TH-3` never call `body.wire` at all.
2. **`B2` (Scripted / Non-Causal `TH-4` Retention Protection & Non-Falsifiable Gate 7/8 Components):** In `_run_th4_arm` (`d443_probes.py:1132-1196`):
   - `AbruptReset_NoHomeostat_Null` runs the **exact same** smooth-damped `select_homeo_point` controller during trials (`util = 0.9911`) and collapses Day-1 retention (`0.2469`) solely via a hardcoded `if arm == "AbruptReset_NoHomeostat_Null":` loop overwriting `12/16` Day-1 keys, making Empirical Gate 7's `abrupt_ret <= 0.48` check **construction-guaranteed (`4/16 = 0.25`)** (violating `d442 Opus M6` gate honesty).
   - Truly removing `smooth_damped_hbar_step` (`instant_undamped_hbar`) or `apply_answer_homeostasis_cap` (`no_answer_homeo_cap`, which is already a literal no-op since `max_col_norm_seen == 1.000000 < 1.05` across all `20 x 5` runs, and `max_hbar_seen <= 0.84 < 0.96`) yields **literal `0.000000` delta** on every `TH-4` metric!
   - Live Day-2 writes use the **oracle phase label** `if regime == "Hot_Exploration":` (`line 1167`) to copy random unit vectors into unused slots, never evaluate Day-2 recall, and exert **literal `0.000000` interference** on Day-1 retention (`Endogenous == AlwaysCold == AlwaysCrit` bit-for-bit across all 20 seeds; unchanged at `0.981250` even with `48` extra free-slot writes!).
   - `AlwaysHot_DevTuned`'s Day-1 retention drop (`0.2922`, driving Secondary `S6` and Gate 8's `hot_ret < endo_ret - 0.15`) is injected by an external scripted `else:` noise loop keyed on oracle `regime != "Hot_Exploration"`, not by oscillator plasticity; and oscillator `(amp, theta)` resets fresh on every trial (`line 1130`) rather than carrying state across phase transitions.

Because `TH-1`, `TH-2`, and `TH-3` plus all custody/purity/inference infrastructure are genuinely strong while `TH-4` and the `SO(64)` wire integration fail live causality and gate-honesty tests, the appropriate verdict is **`MAJOR_REVISIONS`**.

---

## 1. Custody, Lock, Purity, Determinism, Statistics & Dev Grid Verification

Every item in Section 1 passed cleanly with zero discrepancies:

| Audit Check | Independent Observation | Status |
|---|---|---|
| Git cleanliness before/after | `git status --porcelain --ignored` empty before and after | **PASS** |
| Commit 1 lock (`eeb38de0b`) fresh files | `0` fresh files in `git ls-tree -r --name-only eeb38de0b` (`12` locked/code/dev files only) | **PASS** |
| Commit 2 diff (`eeb38de0b..21a2a7cd8`) | Strictly `4` fresh files (`REPORT.md`, `audit_extract.json`, `results_d443.json`, `artifacts/py_pyo_parity.json`) | **PASS** |
| `run_d443.py --verify-lock` | `verified: true`, `11/11`, `selection_sha256_verified: true`, `lock_sha256: 56f2572af9479ec7...` | **PASS** |
| AST + raw text across all `6` `.py` files | `0` bare `assert`s; `0` forbidden imports; in `d443_body.py`: `0` forbidden AST (`argmax..solve`, `eigh`/`svd`/`qr`), `0` raw `"argmax"`, `0` raw `"linalg"` | **PASS** |
| Live `sys.setprofile` on fresh seed `44311` | `unit_checks_passed: true`, `0` `pickle`/`_pickle` runtime calls, `0` banned runtime calls/modules | **PASS** |
| Independent `2^20` DP Wilcoxon + Holm (`m=4`) + BH (`m=6`) + `t_{0.975,19}` 95% CIs | Max discrepancy vs `audit_extract.json` across all `10` contrasts: **`0.000e+00`**; `0` duplicate contrast vectors | **PASS** |
| Bit-exact `python3 == python3 -O == results_d443.json` | Seed `44311` (`run_uc=True`): `1bf19385193fa64b` (`ALL_3_EQUAL=True`); Seed `44320` (`run_uc=False`): `40ab57320bfdfd36` (`ALL_3_EQUAL=True`) | **PASS** |
| Locked dev grid reproduction (`workers=4`, `73.502s`) | Repro `selection_sha256 = 51e7c24efb0cc8ec482ef83ed04050ae56f02bfa7ce000087daedb9b478f4172` (`EXACT_MATCH=True`, `SELECTED_DICT_EXACT=True`) | **PASS** |

---

## 2. Live Adversarial Counterfactual Probes

### 2.1 `TH-1` & `TH-2` (`TEMPORAL-1/2/3`)

#### Independent FD Gradcheck & Reverse-Mode BPTT Audit (`d443_body.py`)
Sampled `64` random coordinates of `W_ear` (`eps = 1e-6`, fresh seed `44311`):
- **Unit equilibrium regime (`n_steps = 110`, `nudge_steps = 110`, `beta = 1e-3`):**
  - `EP_cos = 1.000000000` (`rel_err = 5.00e-08`) | `BPTT_cos = 1.000000000` (`rel_err = 1.37e-10`)
- **Actual training regime (`n_steps = 18`, `nudge_steps = 12`, `beta = 0.08`):**
  - `EP_cos = 0.999972356` (`rel_err = 7.05e-02`) | `BPTT_cos = 1.000000000` (`rel_err = 1.56e-10`)
- **Short exact regime (`n_steps = 18`, `nudge_steps = 18`, `beta = 1e-3`):**
  - `EP_cos = 0.999999973` (`rel_err = 4.57e-04`) | `BPTT_cos = 1.000000000` (`rel_err = 1.20e-10`)

Verdict on EP/BPTT physics: **100% genuine** reciprocal Equilibrium Propagation and genuine exact reverse-mode BPTT through the discrete Euler settling tape.

#### Episode Flow & Endogenous Gating Verification
- `TH-1` (`d443_probes.py:225-397`): All pre-distractors (`8`), commit cue (`t = t_cue = 8`), and post-distractors (`L in {8, 16, 32}`) share the exact same `64`-D `W_ear`. Action `a_decision` is sampled at `t = t_cue`, while scalar consequence `r_L in {+1, -1}` arrives ONLY at `t = T_ep - 1` (`L` ticks after action). `CommitSlot_Elig_EP` uses ONLY `g_t = sigmoid(16 * (||x_t|| - 1.24))` with zero oracle `write_gate` flag.
- `TH-2` (`d443_probes.py:528-729`): Endogenous slot-1 vs slot-2 routing uses `w1_t = g_t * (1 - occ_t)` and `w2_t = g_t * occ_t` where `occ_t = sigmoid(18 * (||slot_1|| - 0.40))`. Zero oracle slot-1/slot-2 or timing flags in `TwoHop_CommitSlot_Elig`.

#### Boundary Probe on `TrueEMA` (`TH-1`) & `TrueEMA_2Hop` (`TH-2`)
- **`TH-1` (`TrueEMA` locked winner `rho = 0.999, eta = 32.0` hit upper `rho` grid boundary):**
  - 8-fresh-seed sweep over `rho in {0.999, 0.9995, 0.9999, 1.0}` × `eta in {32, 110, 300, 900, 2500}` peaked at un-decayed uniform average **`(rho = 1.0, eta = 900.0)`** (`0.6736` vs locked `0.5701` on first 8 seeds; declines at `eta = 2500 -> 0.6194`).
  - Full **`n = 20` fresh-seed verification (`44311..44330`):**
    - `TrueEMA_DevGridWinner (rho=0.999, eta=32.0)`: **`0.6103`**
    - `TrueEMA_OracleBoundary (rho=1.0, eta=900.0)`: **`0.6642`** (`+0.0539` gain over locked grid -> **Major `M1`**)
    - `CommitSlot_Elig_EP`: **`0.9943`** vs `TrueEMA(1.0, 900.0)`: **`mean_diff = +0.3301`, `20/20` wins, `p = 1.907e-06`** (finding fully survives!).
- **`TH-2` (`TrueEMA_2Hop` locked winner `rho_s = 0.99, rho_e = 0.96, eta = 200.0` hit upper `rho_s` grid boundary):**
  - 8-fresh-seed sweep over `rho_s in {0.99, 0.999, 1.0}` × `rho_e in {0.96, 0.99, 1.0}` × `eta in {200, 800, 3000}`:
    - Best extended `TrueEMA_2Hop` `(rho_s=0.999, rho_e=0.96, eta=800.0)`: **`0.5680`** (at `(1.0, 1.0, 800.0)`: `0.5609`) vs `TwoHop_CommitSlot_Elig = 0.9141` (`0.9509` on all 20 fresh seeds). Gap completely robust!
- **`TH-2` `R_bind_so8` Non-Abelian Causality Ablation (`8` fresh seeds):**
  - Baseline `TwoHop_CommitSlot_Elig`: **`0.9141`**
  - Ablation `R_bind_so8 = I_8`: **`0.9156`** (indistinguishable -> **Major `M2`**).
- **`TH-2` Noisy-Gate Stress Probe (`3.93σ` SNR matching `S1`, `10` fresh seeds):**
  - `TwoHop_CommitSlot_Elig`: **`0.8931`** (`w1 P=0.899, R=0.924; w2 P=0.890, R=0.824`) vs `TrueEMA_2Hop`: **`0.5600`**.

#### `TH-1` Salience SNR Degradation Curve (`L = 32`, `dist ~ N(0.86, 0.15)`, `6` Fresh Seeds)

| `cue_norm_mean` | Norm Separation | `CommitSlot` Acc | Gate `P / R / F1` | `TrueEMA` Acc |
|---:|---:|---:|---:|---:|
| `1.56` | `4.67σ` | `0.9236` | `0.823 / 0.988 / 0.898` | `0.5958` |
| `1.45` (`S1`) | `3.93σ` | `0.9944` | `0.792 / 0.927 / 0.854` | `0.4056` |
| `1.30` | `2.93σ` | `0.8639` | `0.726 / 0.630 / 0.674` | `0.4986` |
| `1.15` | `1.93σ` | `0.6542` | `0.575 / 0.260 / 0.357` | `0.4972` |
| `1.00` | `0.93σ` | `0.4111` | `0.247 / 0.068 / 0.106` | `0.3833` |
| `0.86` | `0.00σ` | `0.2514` | `0.013 / 0.003 / 0.005` | `0.4444` |

`CommitSlot` beats `TrueEMA` down to `~2σ` separation and cleanly degrades to chance (`0.2514`) at `0σ` (Minor `m1`).

---

### 2.2 `TH-3` & `TH-4` (`HOMEOSTAT-2/3`)

#### `TH-3` Occupancy Decoupling, Scale Extrapolation (`M = 64..1024`), & Dense Static Sweep
- `inspect.signature(select_homeo_point)` = `(R: float, nov: float, selector_params: dict[str, Any])` — strictly zero occupancy and zero regime inputs.
- Observables `(R_probe, nov_probe)` arise from genuine circular `phaseCoherence` on the polar quintic Stuart-Landau + Kuramoto SDE plus unit-normalized local softmax drive residual.
- **Live scale extrapolation (seed `44311`, `16` trials/cell, zero retuning of `R_thresh=0.5617, nov_thresh=0.2480`):**
  - `M = 64` (`occ=0.25/0.75`): `Cold (Ri=0.99, Rp=0.98, nov=0.012) | Crit (Ri=0.13, Rp=0.16, nov=0.014) | Hot (Ri=0.12, Rp=0.15, nov=0.520/0.414)` -> **`acc = 1.00`**
  - `M = 256` (`occ=0.25/0.75`): `Hot nov = 0.395 / 0.335` -> **`acc = 1.00`**
  - `M = 512` (`occ=0.25/0.75`): `Hot nov = 0.354 / 0.315` -> **`acc = 1.00`**
  - `M = 1024` (`occ=0.25/0.75`, `n_occ = 768`): `Hot nov = 0.330 / 0.294` -> **`acc = 1.00`** (note monotonic downward drift of `nov_hot` toward `0.248` as `n_occ/d` grows -> Minor `m3`).
- **Dense `108`-point static `(T, h_bar)` sweep (`T in [0.00..1.00]` × `h_bar in [0.16..0.96]`, `M=64 & M=256`, `6` fresh seeds):**
  - Best global static: `(T = 0.30, h_bar = 0.84)` -> **`joint = 0.5405`** (`Cold=0.000, Crit=0.670, Hot=0.951`).
  - Oracle per-seed best static mean: **`0.5532`** (vs `Endogenous_C4_Selector = 0.9896`). The 3-way static impossibility on `TH-3` is rock-solid!

#### `TH-4` Dense Static Sweep & Causality Ablations (Where `B1` and `B2` Emerged)
- **Dense static `(T, h_bar)` sweep on `TH-4` (including `T in [0.24..0.349]` omitted from `th4_subgrids` right below `th4_hot_plastic_T_thresh = 0.35`):**
  - Across `80` points (`8` fresh seeds), `T = 0.349, h_bar = 0.84` scores `joint = 0.7005` (`util = 0.4167, ret = 0.9844`) — below `AlwaysCold (0.02, 0.48)` (`0.7487` on 8 seeds, `0.7477` on all 20) because `TH-4`'s schedule is `50%` Cold.
  - Fine 1D sweep at `T = 0.02, h_bar in [0.40..0.68]` (`10` fresh seeds) found a slightly stronger static point at **`(T = 0.02, h_bar = 0.44)`**: `joint = 0.7693` (`util = 0.5573, ret = 0.9812`, `+0.0224` above locked `AlwaysCold = 0.7469`), still far below `Endogenous` (`0.9885`, margin `+0.219`). Thus, `TH-4`'s **multiphase utility** advantage (`0.9911` vs `<=0.5573`) is real (inherited from `TH-3`).
- **Live `TH-4` Causality Ablations (`10` fresh seeds `44311..44320`):**

| `TH-4` Counterfactual Ablation | Multiphase Utility | Final Day-1 Retention | Joint Life Score | Delta vs Baseline |
|---|---:|---:|---:|---:|
| `baseline` (locked `Endogenous_Multiphase_Switching`) | `0.995833` | `0.981250` | `0.988542` | `0.000000` |
| `wire_frozen_zero` (`wire.q_in = 0`, `z_work = 0`, no `wire.step()`) | `0.995833` | `0.981250` | `0.988542` | **`0.000000`** |
| `wire_identity` (`wire.q_in = I_48`) | `0.995833` | `0.981250` | `0.988542` | **`0.000000`** |
| `instant_undamped_hbar` (remove `smooth_damped_hbar_step`) | `0.995833` | `0.981250` | `0.988542` | **`0.000000`** |
| `no_answer_homeo_cap` (remove `apply_answer_homeostasis_cap`) | `0.995833` | `0.981250` | `0.988542` | **`0.000000`** |

- **Additional `TH-4` Forensic Facts (all `20` fresh seeds `results_d443.json`):**
  - `Endogenous_Multiphase_Switching` (`12` live Day-2 writes), `AlwaysCold_DevTuned` (`0` writes), and `AlwaysCritical_DevTuned` (`0` writes) have **bit-for-bit identical `final_day1_retention` across all 20 fresh seeds** (`max diff = 0.000000`, mean `0.985938`).
  - Live Day-2 write stress probe (`10` fresh seeds): Day-1 retention with `0`, `12`, and **`48`** random free-slot Day-2 writes is identically **`0.981250` / `0.981250` / `0.981250`** (`0.000000` interference!).
  - Across all `20` fresh seeds × `5` arms: `max_col_norm_seen` is strictly **`min = 1.000000, max = 1.000000`** (`< kappa = 1.05`, so `apply_answer_homeostasis_cap` never activates once!), and `max_hbar_seen` is **`<= 0.8400`** (`< 0.96`, so `apply_satcap_hbar` never clips once!).

---

## 3. Gate Honesty Audit (`d442 Opus M6` Check)

- **Empirical Gates `1..6` (`TH-1`, `TH-2`, `TH-3`):** All **6/6** are genuinely falsifiable empirical tests.
- **Empirical Gate 7 (`th4_live_multiphase_utility_retention_and_abrupt_null`: `util>=0.85 & ret>=0.80 & abrupt_ret<=0.48`):** **COMPROMISED (`B2`).** While `util >= 0.85` is falsifiable, `abrupt_ret <= 0.48` is construction-guaranteed because `d443_probes.py:1168-1175` explicitly branches on `if arm == "AbruptReset_NoHomeostat_Null":` and overwrites `12/16` Day-1 keys, fixing `abrupt_ret ≈ 4/16 = 0.25`; meanwhile `ret >= 0.80` receives zero write stress (`== AlwaysCold` with `0` writes).
- **Empirical Gate 8 (`th4_endogenous_beats_all_3_static_phases_and_hot_erodes`: `min_margin>+0.10 & hot_ret<endo_ret-0.15`):** **PARTIALLY SCRIPTED (`B2`).** `min_margin > +0.10` is genuinely falsifiable (via multiphase utility), but `hot_ret < endo_ret - 0.15` (and Secondary `S6`) is manufactured by an external scripted `else:` random noise injection (`d443_probes.py:1185-1192`, keyed on oracle `regime != "Hot_Exploration"`), not by oscillator plasticity.
- **Unit Checks `1..12`:** Properly segregated from `empirical_gates` and technically clean, though `so64_wire_givens_householder_orth_det_and_i_outer_inv` and `answer_homeostasis_and_satcap_bounds_invariant` log telemetry (`n_wire_steps = 8`, `max_col = 1.0`, `max_hbar = 0.84`) from mechanisms that are causally inert / non-binding in `TH-4`.

---

## 4. Detailed Findings Ledger (`2B / 2M / 4m`)

### Blockers (`2B`)
- **`B1` — `SO(64)` Wire Is 100% Causally Decorative Across All 4 Rungs (`d443_probes.py:319, 1096-1122`):**
  - `z_work` in `TH-4` and `z_in_state` in `TH-1` are write-only dead variables; `TH-2` and `TH-3` never invoke `body.wire`. Ablating `wire.q_in = 0` or `wire.q_in = I` produces literal `0.000000` change in every reported metric.
  - **Required fix:** Couple `body.wire.transport` causally into working-memory/key representation and readout so live `Q(t)` transport is physically required by the task (and verify via an ablation where freezing `Q = I` or mismatching `Q` causally drops performance while `I_outer` remains invariant).
- **`B2` — `TH-4` Retention Protection, `AbruptReset_NoHomeostat_Null`, `AlwaysHot` Erosion (`S6`), and Gates 7–8 Are Scripted / Non-Causal (`d443_probes.py:1130-1196`):**
  - `AbruptReset_NoHomeostat_Null` runs the same damped selector during trials and collapses solely via an explicit arm-name Day-1 overwrite branch (invalidating Gate 7 falsifiability). Removing `smooth_damped_hbar_step` or `apply_answer_homeostasis_cap` produces `0.000000` delta. Live Day-2 writes use oracle `if regime == "Hot_Exploration":`, omit Day-2 recall evaluation, and exert `0.000000` Day-1 interference (`Endogenous == AlwaysCold == AlwaysCrit` across all 20 seeds, and unchanged even at 48 writes). `AlwaysHot` erosion (`S6` / Gate 8) is a scripted external noise loop keyed on oracle `regime != "Hot_Exploration"`. Oscillator state `(amp, theta)` resets on every trial instead of evolving continuously across phases.
  - **Required fix:** Implement a single uniform, regime-blind, arm-name-blind local plastic key-update law driven strictly by oscillator activity (`amp`, `T_live`, `h_bar`) with continuous cross-phase `(amp, theta)` state, active Day-2 recall scoring alongside Day-1 retention, and genuinely binding `AnswerHomeostasis` / `ContHbarOsc_SatCap` damping (verified by live ablations showing non-zero degradation when damping or norm capping is removed).

### Majors (`2M`)
- **`M1` — Truncated Dev Hyperparameter Grids (`TH-1` `TrueEMA` Boundary Hit & `TH-4` Omitted Static Band):**
  - `TH-1` `TrueEMA_DevGridWinner` hit the upper boundary `rho = 0.999` with `eta <= 110.0` (`0.6103`); extending to `(rho = 1.0, eta = 900.0)` raises `TrueEMA` by `+0.0539` to `0.6642` on all 20 fresh seeds (`CommitSlot = 0.9943` still wins `20/20`, `+0.3301`). In `TH-4`, `th4_subgrids` omitted `T in (0.14, 0.45)` and fine `h_bar` around `0.44` (where `(0.02, 0.44)` scores `0.7693` vs locked `0.7469` on 10 fresh seeds). Expand `th1_ema_rhos` to include `1.0`, `th1_ema_etas` up to `2500.0`, and search a unified 2D `(T, h_bar)` static grid in `TH-4`.
- **`M2` — `TH-2` "Non-Abelian" `SO(8)` Binding Not Causally Tested (`d443_body.py:584-592`, `d443_probes.py:528-572`):**
  - Setting `R_bind_so8 = I_8` yields `0.9156` vs baseline `0.9141` (8 fresh seeds) because `u1 (x) u2` is already bilinear and XOR on disjoint `{A, B}` × `{X, Y}` sets never tests order-swapping. Either test genuine order-sensitive non-commutative composition (`f(A, B) != f(B, A)` over a shared alphabet) or rescope `TH-2` explicitly to *2-hop bilinear XOR compositional delayed credit*.

### Minors (`4m`)
- **`m1` — `TH-1` Endogenous Salience Gate Scope Boundary:** Explicitly state the `>= ~2σ` norm-salience precondition (standard `TH-1` is `6.6σ`, `S1` is `3.93σ`, `TH-2` is `7.09σ`; at `0σ` equal norms, `CommitSlot` collapses to `0.2514` chance below `TrueEMA`'s `0.4444`).
- **`m2` — `TH-3` Unpaired RNG Streams Between `Endogenous_C4` and `OracleRegime_UpperBound` (`d443_probes.py:936, 953`):** Distinct RNG stream IDs (`350+...` vs `390+...`) allow `Endogenous_C4` (`0.9896`) to exceed its oracle ceiling (`0.9885`, ratio `1.0011`). Use Common Random Numbers (CRN) on matched trials.
- **`m3` — `TH-3` `nov_hot` Finite-Dimension Drift (`O(n_occ / d)`) & `R_init` Inheritance:** Document that `nov_hot` drops from `0.520` (`M=64, occ=0.25`) to `0.294` (`M=1024, occ=0.75`) toward `nov_thresh = 0.248`, and note transparently that `Cold` vs `{Crit, Hot}` `R_probe` separation (`0.98` vs `0.15/0.07`) reflects maintaining pre-existing phase lock (`R_init = 0.99`) vs desynchronized rest (`R_init = 0.12/0.06`).
- **`m4` — Minor Docstring/Symmetry Cleanups:** Fix `TH-2` `r_18` label vs `17`-tick/`8`-tick lag from `Cue_1`/`Cue_2` (`T_ep = 22`), fix `TH-4` line 1101 comment (`4 writes = 8` vs actual `6 writes = 12`), and apply `apply_answer_homeostasis_cap` symmetrically to `W_ear` in `TH-2` as in `TH-1`.
