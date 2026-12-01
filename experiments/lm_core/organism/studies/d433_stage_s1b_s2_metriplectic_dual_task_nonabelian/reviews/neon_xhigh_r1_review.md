# Adversarial Forensic Referee Audit — Stage S1B + Stage S2 (`d433_stage_s1b_s2_metriplectic_dual_task_nonabelian`)

**Referee:** `gemini-4-neon-xhigh` (fresh, clean, read-only, live-probing adversarial audit)  
**Target Worktree:** `/Users/parzival/workspace/oneirocom/project89/wt-d433-stage-s1b-s2` (`exp/d433-stage-s1b-s2`)  
**Commits Audited:** Pre-fresh lock `9de7208a8` → Sealed fresh commit `12916d848`  
**Findings Summary:** **1 Blocking (`B1`), 5 Major (`M1–M5`), 6 Minor (`m1–m6`)**  
**Overall Verdict:** **`VERDICT: MAJOR_ISSUES`**

---

## Executive Summary

`d433` is a substantially cleaner, more disciplined, and far more transparent study than `d431`/`d432`. Every cryptographic lock (`29/29`), purity invariant (`0` `scipy`/ML/autograd/`pickle`, `0` bare `assert`s, `0` explicit or disguised `argmax` in `d433_body.py`), bit-exact `python3 == python3 -O` receipt, isolated `Probe E` empty-cache detachment, and all **`20/20`** primary+secondary confirmatory contrast calculations independently verify with **zero discrepancies**. Moreover, `d433` genuinely closes `d432 B1` on `Probe B` under fair oracle comparison, genuinely rescues Tight `M = 64` via `FixedBgHbar` (`+7.79 pp`, `19/0/1`), genuinely eliminates `d432 M1`'s `Probe A` inflation, genuinely routes `Probe C` through live zero-`argmax` `C0/C1` oscillators with zero hidden Python stack (verified live by `body.K` permutation), and transparently discloses `Probe D`'s 7th sequential WT-2 look, `88.7%–94.1%` frozen-`zero_nn` share, and honest `D12` null (`p = 0.6022`).

**However, ruthless live counter-probing uncovered 1 Blocking design confound and 5 Major scientific/methodological defects that preclude `PASS`:**

1. **`B1` (Blocking — `S2-4` & `D10` Wave 16-A Adaptive Settling Is `93–96%` Confounded by Single-Winner Drive Magnitude `h_1`, Not Spectral Gap `Δ`):** Changing sphere noise from `sigma_e = 0.20` (`Easy_HighGap`) to `sigma_h = 0.80` (`Hard_LowGap`) attenuates the winning cosine `h_1` from `0.9782 -> 0.7392`, slashing the single-oscillator linear growth rate `g_1 = mu + 14 h_1^2` from `13.50 -> 7.86`. Live deconfounding proves that a **ZERO-rival** control matched to the exact same `h_1 = 0.7282` (`59%` wider spectral gap `0.3493` vs `0.2200`) settles in **`14.80` ticks vs `14.99` ticks** (**`96.2%`** of the entire `+5.06`-tick difference!). On an orthonormal bank at fixed `h_1 = 0.73`, adding the rival (`h_2: 0.05 -> 0.52`) adds only **`+0.31` ticks** (`14.07 -> 14.38`) vs **`+4.29` ticks** from lowering `h_1` (`9.78 -> 14.07`, **`93.3%`** confound), and `Low_h1_NO_RIVAL` reproduces **`D10`'s exact 8-tick collapse (`0.725` Top-1, `27.5%` zero-lit!) with ZERO rival** simply because an isolated slow oscillator has not yet crossed `theta_lit = 0.25` by tick 8. A constant-`h_1 = 0.65` sweep proves a genuine, smaller monotonic gap effect (`16.53 -> 19.74` ticks across `Δ = 0.60 -> 0.02`) *does* exist in `d433_body.py`, so the body ODE is real — but Primary Holm `S2-4` and `D10` fail to isolate spectral gap `Δ`.
2. **`M1` (Major — `S2-1` `Probe C` Misstated Token Trigger & Undisclosed External Pre-Parsed Harness Control):** `REPORT.md` §2 (L29) states `commit_broadcast` on `Probe C` is *"triggered purely by observed syntactic tokens (`who`, `verb_k`)"* and labels `MetriplecticGaugeWire` pure `PHYSICS`. In code (`d433_probes.py:500-554`), `_run_metriplectic_nested` **never even receives or inspects `"who"` (`rel_open_id`) or `"end"` (`rel_close_id`)**; a hardcoded recursive Python loop unpacks pre-parsed `(ent, op1, op2, verb)` tuples and `filler_spans` to explicitly invoke `load_entity`/`transport_token`/`push_outer`/`bind_clause`/`pop_outer`, mutating external non-ODE Python buffers (`z_work`, `u_depth`) and dispatching via a discrete token-ID dictionary `op_matrices[tid]`.
3. **`M2` (Major — `S2-1` `Probe C` Exact-Family Specification Circularity & `"Multi-Hop"` Terminology Overstatement):** Ground-truth `world_ops` are sampled from the **exact hardcoded 32-DOF `SU(2)^{10}_tiled (+) SO(2)^2` coordinate block structure** fitted by `fit_su2_block_procrustes_32dof`. Live testing on generic Haar `SO(64)` world operators crashes `S2`'s 32-DOF `SU(2)` to `1-hop cos = 0.2070` (worse than unrotated Abelian `0.2367` and rotated Abelian `0.3638`) and **`0.000` joint accuracy** across `L = 2, 4, 8` (while unconstrained `SO(64)` Procrustes in the same body gets `1.000 / 1.000 / 1.000`). Furthermore, `Probe C` applies only **2** operators per clause (`R_b R_a x_e`) inside depth-`L` center-embedding (not `L`-hop chains, and `wire.R_super` is unused in `Probe C`).
4. **`M3` (Major — `S2-1` `D2`/`D3` Repeats `d432 B1`'s Oracle-Write-Gate Asymmetry Inside `Probe C`):** `Probe C`'s metric (`joint_comp_acc`) omits `Q_in` filler recall, yet `Unfactored_SingleSlot_NonAbelian` is forced to overwrite its 24-slot bank with all `30–70` fillers (`0.1656 / 0.1406`). Giving `Unfactored_M24` the exact same `commit_broadcast` as a write gate (`gate_write_only=True`, matching `Probe B`) immediately raises it to **`1.000 / 1.000 / 1.000`** across `L = 2, 4, 8` (beating `S2_Factored`'s `0.9719` at `L = 8`).
5. **`M4` (Major — `S2-3` `Probe A` Severe `-5.91 pp` Regression vs `S0_NoCC_90` & Dead `s23_h_bar_max = 0.96` Caused by `FixedBgHbar`):** `S2_SymMetric_LiveC0` (`0.2520`) loses significantly to `S0_NoCC_90` (`0.3111`, **`-5.91 pp`, `4/1/15, p = 4.20e-4`**), drops `-4.86 pp` from `d432` (`0.3006`), and its primary 95% t-CI vs `S0_AsymCC_90` crosses zero (`[-0.0114, +0.0530]`, `15/0/5`, `p = 0.0107`). Live diagnosis proves `FixedBgHbar`'s `if np.any(lit_phase1)` guard leaves `h_bar` frozen at `0.800` during one-shot OOV insertion until *after* catastrophic false merges destroy high-frequency OOVs (e.g., seed `43330` `'bintulu'`, `84/236 = 35.6%` of queries: `53 -> 0` hits, driving a `-0.2258` single-seed crash!). Across all 20 seeds, `max_h_bar_seen <= 0.8765` (`0/20` seeds reach even default `0.92`), rendering the advertised `s23_h_bar_max = 0.96` dead/unreachable.
6. **`M5` (Major — `S2-2` `Probe B` Persistent External Oracle `commit_broadcast` Dependency & Collapse Under Endogenous Gating / High FP):** While `S2-2` fairly beats oracle-gated single-bank baselines at `FP = 0%–25%`, live sweeps show `Joint` drops below `0.50` by `FP = 35%` (`0.4844`) and `FP = 50%` (`0.4453`), and purely endogenous unsupervised frequency/rarity gating collapses to `0.3281–0.4844` (below `UnfacM24_NoGate` `0.5188`).

---

## 1. Cryptographic Lock, Purity, Sanity Gates & Arithmetic Audit

All forensic integrity checks were run read-only via `/tmp/d433_neon_r1_probes/probe1_lock_purity_stats.py` and `probe6_audit_report_and_gates.py` (with `git status --short` confirmed clean before and after):

| Check | Result | Exact Evidence |
|---|---|---|
| Git HEAD & clean tree | **PASS** | `git rev-parse --short HEAD` = `12916d848`; `git status --short` empty |
| Additive diff `9de7208a8..12916d848` | **PASS** | Strictly `6` added fresh files (`REPORT.md`, `results_d433.json`, `audit_extract.json`, `stage_s2_baseline_ledger.json`, `artifacts/probe_e_isolated_fresh.json`, `artifacts/py_pyo_parity.json`); `9de7208a8` contained only the `12` locked code/dev files |
| `PREREG_LOCK.json` digests | **PASS (`29/29`)** | `0` mismatches across `7` d433 scripts, `9` external modules/references, `9` frozen datasets, `4` dev artifacts; `fresh_files_present_at_lock = []`, `test_parsed_at_load = False`, `wt2_test_sequential_look_count = 7` |
| AST purity across `15` executed `.py` files | **PASS** | `0` bare `ast.Assert`, `0` banned imports (`scipy/torch/jax/sklearn/mlx/autograd/optax/flax/pickle/dill/marshal/shelve/heapq/networkx`) |
| Explicit & disguised `argmax` in `d433_body.py` | **PASS (`0` hits)** | All `42` `max/min/where/nonzero` occurrences individually inspected: strictly scalar clamps, residual power bounds, lit masks, and unit-test diffs; **zero** index-selection routing |
| Live subprocess `sys.modules` + `sys.setprofile` | **PASS** | Ran `d433_data`, `d433_body`, `d433_probes`, `run_d433`, `verify_all_stage_s2_body_invariants()`, and `eval_s26_probe_e_detached_only(43301)`: `0` banned modules loaded, `0` `pickle` added beyond bare `numpy`, `0` banned/`pickle` runtime calls traced, `_FROZEN_EAR_MOUTH_CACHE == {}` |
| Independent 20-contrast recomputation | **PASS (`0/20` discrepancies)** | Recomputed all `6` primary Holm + `14` secondary Directional-BH contrasts directly from raw `per_seed` arm values in `results_d433.json` (exact `2^20` DP Wilcoxon, Student-t `t_{0.975,19}=2.093024054408263`, Holm, BH-FDR, W/T/L): **0/20 mismatches** |
| `27` Sanity Gates (`26/27 PASS`, `1 FAIL`) | **26/27 (1 Minor fail)** | Exact 1-to-1 match with `PREREG_LOCK.json`; `0` dead-code counters. See **`m1`** (failed gate root cause) and **`m2`** (mask-guaranteed drift gates + missing `Probe C` anti-bypass gate) |

---

## 2. Detailed Forensic Audit by Rung

### 2.1 `S2-1` (`Probe C`: Multi-Hop Non-Abelian `SU(2)/SO(D)` `L = 2, 4, 8`: `0.9896` vs `0.0000`)

**What Holds Up Under Live Attack:**
- **Zero hidden Python list/stack & genuine `C0/C1` routing:** `MetriplecticGaugeWire` encodes nesting depth via a cyclic 4D block-shift isometry `R_push in SO(64)` (`16` orthonormal depth keys `u_0..u_15`) stored into and recalled from `I_outer` (`M_outer = 16`) strictly via live zero-`argmax` `C0/C1` oscillators.
- **Live zero-bypass verification (`probe2_fast.py` & `probe2a_s21.py`, 3 fresh seeds `43311, 43313, 43315`):**
  - Permuting `body.K` before `query_recall` collapses `S2_Metriplectic_NonAbelian` from **`1.000 / 1.000 / 0.867–0.958`** to **`0.000 / 0.000 / 0.000`** across `L = 2, 4, 8`.
  - Permuting `body.K` before `pop_outer` collapses it to **`0.000–0.083 / 0.000–0.133 / 0.000`**.
  - Scoring **ALL intermediate nesting levels** (`lv = 0..L-1`, not just `lv = 0` and `lv = L-1`) matches `S2_both` identically (`1.000 / 1.000 / 0.958` on `24` pairs/depth).
  - Verb pairwise cosines are cleanly separated (`max cos = 0.5434`, `max |cos(verb, u_depth)| = 0.3065`), and train vs test entities (`200` vs `>250`) are strictly disjoint.
- **`DOFMatched_Commuting_Abelian` is NOT handicapped by weak fitting or basis misalignment:** Giving Abelian **noiseless** (`sigma = 0`) training data AND an **oracle rotated basis `Q_rot`** (extracted from the exact real invariant 2D planes of `world_ops[0]`) increased 1-hop test cosine from `0.6792 -> 0.7355`, yet its `AB vs BA` joint accuracy remained **identically `0.000` across `L = 2, 4, 8`** (`1-side ≈ 0.500`), confirming the algebraic impossibility theorem for any commuting group (`AB = BA`).

**Live Counter-Probe Table (`probe2a_s21.py` & `probe2_fast.py`):**

| World Ops Mode | Depth `L` | 1-Hop Cos (`SU2_32` / `AbRotQ` / `FullSO64`) | `S2_both` (`ALL_Lv`) | `K_mut_rec` / `K_mut_pop` | `NoLatInh` (`γ=0`) | `Unfac_OWG` (`M=24`) | `Ab0` / `AbRotQ` | `FullSO64` |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| `su2_tiled` (`24` pairs, `task-66`) | `L = 2` | `1.0000 / 0.7344 / —` | `1.000 (1.000)` | `0.000 / 0.083` | `0.667` | **`1.000`** | `0.000 / 0.000` | `—` |
| `su2_tiled` (`24` pairs, `task-66`) | `L = 4` | `1.0000 / 0.7344 / —` | `1.000 (1.000)` | `0.000 / 0.000` | `0.000` | **`1.000`** | `0.000 / 0.000` | `—` |
| `su2_tiled` (`24` pairs, `task-66`) | `L = 8` | `1.0000 / 0.7344 / —` | `0.958 (0.958)` | `0.000 / 0.000` | `0.792` | **`1.000`** | `0.000 / 0.000` | `—` |
| `haar_so64` (`10` pairs, `task-87`) | `L = 2` | **`0.2070`** `/ 0.3638 / 0.9997` | **`0.000`** `(0.000)` | `0.000 / 0.000` | `0.000` | `0.000` | `0.000 / 0.000` | **`1.000`** |
| `haar_so64` (`10` pairs, `task-87`) | `L = 4` | **`0.2070`** `/ 0.3638 / 0.9997` | **`0.000`** `(0.000)` | `0.000 / 0.000` | `0.000` | `0.000` | `0.000 / 0.000` | **`1.000`** |
| `haar_so64` (`10` pairs, `task-87`) | `L = 8` | **`0.2070`** `/ 0.3638 / 0.9997` | **`0.000`** `(0.000)` | `0.000 / 0.000` | `0.000` | `0.000` | `0.000 / 0.000` | **`1.000`** |

**Findings on `S2-1`:**
- **[MAJOR `M1`] Misstated Syntactic Trigger & External Pre-Parsed Harness Control:** `REPORT.md` §2 (L29) explicitly claims *"on `Probe C` (`S2-1`), `commit_broadcast` is triggered purely by observed syntactic tokens (`who`, `verb_k`)"*, and labels `MetriplecticGaugeWire` pure `PHYSICS`. In reality, `_run_metriplectic_nested` (`d433_probes.py:500-554`) **never references `rel_open_id` (`"who"`) or `rel_close_id` (`"end"`)** (those are only inserted into `_run_s1_no_gauge`). The Python harness parses structured `clauses` and `filler_spans` externally, directly calls `load_entity`, `transport_token`, `push_outer`, `present_and_learn(filler)`, `bind_clause`, and `pop_outer`, overwrites external non-ODE state buffers (`wire.z_work`, `wire.u_depth`), and dispatches operators via discrete token-ID dictionary lookup (`op_matrices[tid]`). Because `DOFMatched_Commuting_Abelian` receives the exact same harness loop, the `NonAbelian > Abelian` differential is fair, but §2's claim and `LEDGER.md` table are inaccurate.
- **[MAJOR `M2`] Exact-Family Specification Circularity & `"Multi-Hop"` Terminology Overstatement:** `world_ops` in `d433_probes.py:450-454` are generated from the **exact hardcoded 32-DOF `SU(2)^{10}_tiled (+) SO(2)^2` coordinate block partition** fitted by `fit_su2_block_procrustes_32dof`. As shown above, switching `world_ops` to generic Haar `SO(64)` operators crashes `S2`'s 32-DOF `SU(2)` to `1-hop cos = 0.2070` (worse than unrotated Abelian `0.2367` and rotated Abelian `0.3638`) and **`0.000` joint accuracy** across all depths — while full `SO(64)` Procrustes in the same body gets `1.000 / 1.000 / 1.000`. Additionally, `Probe C` applies only **2** operators (`R_b R_a x_e`) per nested clause (not an `L`-hop sequential chain `R_{t_L}...R_{t_1} x`; our separate true-chain check gets `cos = 0.999962` at 16 hops on `su2_tiled`), and `wire.R_super` is never used inside `Probe C`.
- **[MAJOR `M3`] `D2`/`D3` Repeats `d432 B1`'s Oracle-Write-Gate Asymmetry Inside `Probe C`:** `Probe C`'s scored metric (`joint_comp_acc`) excludes `Q_in` filler recall, yet `Unfactored_SingleSlot_NonAbelian` (`M = 24, M_outer = 0`) ignores `commit_broadcast` and writes all `30–70` fillers (`0.1656` at `L = 4`, `0.1406` at `L = 8`). Passing the exact same `commit_broadcast` as a write gate (`Unfac_OWG`, mirroring `Probe B`) immediately raises `Unfactored_M24` to **`1.000 / 1.000 / 1.000`** across `L = 2, 4, 8` (beating `S2_Factored`'s `0.9719` at `L = 8`!). Thus `D2`/`D3` only prove `I_outer (+) Q_in` is necessary when **simultaneous `Q_in` filler retention** is required — which `Probe C` reports as a side column (`0.866 / 0.574 / 0.475`) but does not score in `joint_comp_acc`.
- **[MINOR `m2`] Missing `Probe C` Zero-Bypass Gate:** `Probe C` has no `body.K`-mutation gate among the `27` sanity gates (verified live above). Notably, `gamma_inh = 0.0` (`NoLatInh`) still scores `0.667 / 0.000 / 0.792–0.867` because `u_0..u_7` are strictly orthogonal, allowing linear weighted superposition to survive at `L = 2` and `L = 8`.
- **Root Cause of `L = 8` `0.9719` (`9/320` misses across 7/20 seeds):** Live inspection (`seed 43315, pi=2, 12`) shows `outer_used = 14/16, zl = 1, ml = 0` — the exact same finite-horizon spare-recruitment `zero_lit` tail miss (`m1`) occurs on the final `bind_clause(v_0)` when only `1–2` random spares remain in `M_outer = 16` (`inner_joint = 1.0000`, `outer_joint = 0.9719`).

---

### 2.2 `S2-2` (`Probe B`: Fair Dual-Task `Fact + Q_in` Separation: `0.6875` vs `0.5000`)

**What Holds Up Under Live Attack:**
- `d432 B1` is cleanly closed under fair oracle comparison: `s2_factored_12_12`, `s0b_m12_oracle_write_gate`, `s1_unfac_m24_oracle_write_gate`, and `hebbian_oracle_write_gate` all receive the identical `commit_broadcast` (`[1.0]*4` facts, `[0.0]*L` distractors).
- Exact `0.0` `I_outer` filler drift across all 128 distractor steps verified across all 20 seeds.
- On Lag-128 Dual-Task Joint (`0.5 * Fact + 0.5 * Q_in`), `s2_factored_12_12` (`0.6875`) beats every single-bank comparator (`s1_unfac_m24_oracle_write_gate = 0.5000`, `s1_unfac_m24_no_gate = 0.5188`, `hebbian_oracle_write_gate = 0.4953`, all `20/0/0`).

**Live FP Sweep & Endogenous Unsupervised Gating Counter-Probe (`task-66`, 4 fresh seeds = 64 Lag-128 trials):**

| `commit_broadcast` Policy | Fact Top-1 | `Q_in` 48-Way Top-1 | Dual-Task Joint | Mean `OutWr` |
|---|---:|---:|---:|---:|
| Clean Oracle (`FP = 0%`) | `1.0000` | `0.3594` | **`0.6797`** | `4.00` |
| Noisy Oracle (`FP = 10%`) | `0.9062` | `0.3125` | `0.6094` | `14.78` |
| Noisy Oracle (`FP = 20%`) | `0.7969` | `0.4531` | `0.6250` | `26.22` |
| Noisy Oracle (`FP = 25%`) | `0.7188` | `0.4219` | `0.5703` | `32.41` |
| Noisy Oracle (`FP = 35%`) | `0.5938` | `0.3750` | **`0.4844`** | `44.50` |
| Noisy Oracle (`FP = 50%`) | `0.5312` | `0.3594` | **`0.4453`** | `59.84` |
| Endogenous Rarity (`log_uni < p20`, no oracle) | `0.3281` | `0.3281` | **`0.3281`** | `0.00` |
| Endogenous Frequency Rank (`w >= 5000`, no oracle) | `0.6094` | `0.3594` | **`0.4844`** | `14.23` |

**Findings on `S2-2`:**
- **[MAJOR `M5`] Persistent External Oracle `commit_broadcast` Dependency:** `S2_Factored_12_12` still relies on an external task-oracle `commit_broadcast` with `FP <= 25%` (`Fact` degrades monotonically `1.000 -> 0.719` at `FP = 25%` and collapses below `0.50` Joint by `FP = 35%`). Without an external oracle, endogenous frequency/rarity gating collapses to `0.3281–0.4844`, losing to `S1_UnfacM24_NoGate` (`0.5188`).
- **[MINOR `m1`] Exact Root Cause of the 1 Failed Sanity Gate (`probe_b_initial_encoding_zero_lit_exact_zero = 0.002083`):** Live reproduction pinned all `3 / 19,200` (`0.0156%`) failures across all 20 seeds:
  - `seed=43319, lag=128, ti=5, s0b_m12_owg` & `s0b_m12_ng`, `fact_idx=1`: `max_h_sp = 0.0996`, `max_p_after = 0.2470` (`< 0.25` by `0.0030`!)
  - `seed=43321, lag=16, ti=0, s2_factored_12_12`, `fact_idx=3`: `max_h_sp = 0.0967`, `max_p_after = 0.2449` (`< 0.25` by `0.0051`!)
  Raising `spare_recruit_mu` from `0.65` (`d432`) to `0.75` (`d433`) nearly eliminated the tail miss, leaving `0.0156%` where random birth keys had low max cosine `~0.097` and stopped `0.003–0.005` shy of `theta_lit = 0.25` at `n_steps = 90`.
- **[MINOR `m5`] Unbounded Hebbian Accumulation Limits Lag-128 `Q_in` to `0.3750`:** Because `Q_in` (`M_fast = 12`) accumulates `T_val += pr * y` with zero decay across 127 distractors, the final distractor `(last_w0 -> last_w1)` is heavily diluted inside saturated slots (`0.3750` vs `S1_UnfacM24_NoGate` `0.5281`; at `L = 16`, `UnfacM24_NoGate = 0.9969` beats `S2_Factored_12_12 = 0.9703`).

---

### 2.3 `S2-3` (`Probe A`: Honest `strict_vs_anchors` OOV `38,494`-Way Retrieval: `0.2520` vs `0.2312`)

**Live Diagnosis (`probe3`, `probe4`, `probe5`, `probe6`):**
- `S2_SymMetric_LiveC0` (`0.252043`) beats `S0_AsymCC_90` (`0.231240`) by only `+0.020803 ± 0.068717` (`15/0/5`, exact Wilcoxon `p = 0.010689`, **95% Student-t CI `[-0.011357, +0.052963]` crossing zero** — barely clearing Holm at rank 6 with multiplier `1`), while dropping **`-4.86 pp` below `d432` (`0.3006`)** and **LOSING significantly to `S0_NoCC_90` (`0.311098`) by `-5.91 pp` (`4/1/15, exact Wilcoxon p = 4.20e-4`)**!
- **Exact Live Root Cause (`FixedBgHbar` Blindness During One-Shot OOV Insertion):**
  - In `d433_body.py:858-862`, `FixedBgHbar` updates `h_bar` ONLY `if np.any(lit_phase1) and np.any(bg_mask)`. During `Probe A`'s one-shot insertion of 64 unique OOV words into a dense cone (`bank_pr = 3.53`), `h_bar` stays **frozen at `0.800`** until *after* a false familiarity merge occurs, and then creeps slowly (`alpha = 0.15`), reaching only `mean max_h_bar_seen = 0.8386` across all 20 seeds (`min = 0.8000, max = 0.8765`; **`0/20` seeds reach default `0.92`, let alone `s23_h_bar_max = 0.96`**!).
  - **Smoking-Gun Outlier (`seed = 43330`, `S2_3 diff = -0.2258`):** On seed `43330`, `'bintulu'` accounts for **`84/236 (35.6%)`** of all evaluation queries. At `oi = 20`, `h_bar` was still stuck at `0.800`, causing `'bintulu'` to false-merge into an earlier OOV register (`h_bar` only rose to `0.824` *after* merging `'bintulu'`). That single false merge collapsed `'bintulu'` from **`53/84` hits (`S0_NoCC_90`) to `0/84` hits (`S2`)**, explaining the entire `-0.2258` crash!
  - **Live Ablation (`5` fresh seeds `43311–43315`):**

| `Probe A` Variant (`5` fresh seeds) | Honest `strict_vs_anchors` MRR | Active Regs (`/ 64`) | Final `h_bar` |
|---|---:|---:|---:|
| `d433_fixed_bg_hbar` (sealed `S2`) | `0.256955` | `62.4` | `0.8346` |
| `d432_sealed_dyn_hbar` | `0.277577` (`+2.06 pp`) | `64.0` | `0.8986` |
| `d433_static_hbar_094` / `096` | **`0.299453`** (`+4.25 pp`) | `64.0` | `0.94 / 0.96` |
| `s0_nocc_90` (`d431` `mean+1.5*std` recall) | **`0.313105`** (`+5.62 pp`) | `63.8` | `—` |

- **[MAJOR `M4`]:** `FixedBgHbar` creates an unresolved structural trade-off: it rescues Tight `M = 64` (`+7.79 pp`) at the direct cost of a `-5.91 pp` (`p = 4.20e-4`) regression vs `S0_NoCC_90` on `Probe A` (`-4.25 pp` from false OOV merges due to `lit_phase1`-gated `h_bar` under-raising + `-1.36 pp` from `h^2` single-pass recall vs `mean + 1.5*std`), rendering the explicitly registered `s23_h_bar_max = 0.96` completely unreachable (`0/20` seeds hit even `0.92`). Note also dev-to-fresh shrinkage (`dev +0.0746 [4/0/0]` -> `fresh +0.0208 [15/0/5]`).

---

### 2.4 `S2-4` (Wave 16-A Adaptive `loheRHS` Settling Time + Tight `M = 64` Rescue)

- **[BLOCKING `B1`] Primary Holm `S2-4` (`+5.11` ticks) & Secondary `D10` (`+24.0 pp` at 8 Ticks) Are `93–96%` Confounded by Single-Winner Drive Magnitude `h_1`:**
  - The adaptive stopping rule in `d433_body.py:758-775` is cleanly zero-`argmax` (pure global scalar order parameters `n_lit == 1`, `lit_power_sum >= 1.0`, `dom_frac >= 0.98`, `k_hold = 4`).
  - **HOWEVER**, in `d433_probes.py:1436-1465`, `Easy_HighGap` uses `sigma_e = 0.20, mix = 0.0`, whereas `Hard_LowGap` uses `sigma_h = 0.80, mix = 0.28`. In `query_recall` (`d433_body.py:970-973`), linear drive rate is `g_1 = mu_recall + g_recall * (h_1^2 - mean(h^2))`. Lowering `h_1` from `0.9782` to `0.7392` slashes `g_1` from **`13.50` to `7.86`** — nearly halving single-oscillator exponential growth rate regardless of any rival!
  - **Live Deconfounding Decomposition (`5` fresh seeds = `640` queries/regime, `probe3`):**

| Regime (`640` queries each) | Mean Ticks | `h_1` (Winner) | `h_2` (Rival) | Gap `Δ = h_1 - h_2` | Winner Rate `g_1` | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| `easy_d433` (`σ=0.20, mix=0.00`) | `9.93` | `0.9782` | `0.4469` | `0.5313` | `13.50` | `0.9844` |
| `hard_d433` (`σ=0.80, mix=0.28`) | `14.99` | `0.7392` | `0.5192` | `0.2200` | `7.86` | `0.9437` |
| `norival_same_noise080` (`σ=0.80, mix=0.00`) | **`13.45`** | `0.7717` | `0.3868` | `0.3849` | `8.59` | `0.9812` |
| `rival_only_noise020` (`σ=0.20, mix=0.28`) | **`10.75`** | `0.9412` | `0.6587` | `0.2826` | `12.44` | `0.9750` |
| **`matched_h1_norival` (ZERO rival, same `h_1`!)** | **`14.80`** | `0.7282` | `0.3789` | **`0.3493`** | `7.72` | `0.9797` |

  - **Live Orthonormal Constant-`h_1` & `D10` 8-Tick Truncation Proof (`200` trials/condition, `probe4`):**

| Orthonormal Control Condition | `h_1` | `h_2` | Gap `Δ` | Adapt Ticks | Adapt Top-1 | `Trunc-8` Top-1 (`1-lit / 0-lit`) |
|---|---:|---:|---:|---:|---:|---:|
| `Easy_high_h1` | `0.98` | `0.05` | `0.93` | `9.78` | `1.000` | `1.000` (`1.000 / 0.000`) |
| **`Low_h1_NO_RIVAL` (ZERO rival!)** | **`0.73`** | **`0.05`** | **`0.68`** | **`14.07`** | `1.000` | **`0.725`** (`0.725 / 0.275`) |
| **`Low_h1_WITH_RIVAL`** | **`0.73`** | **`0.52`** | **`0.21`** | **`14.38`** (`+0.31`) | `1.000` | **`0.755`** (`0.760 / 0.240`) |
| `High_h1_WITH_RIVAL` | `0.94` | `0.30` | `0.64` | `10.23` | `1.000` | `0.990` (`0.990 / 0.010`) |

  - **Constant-`h_1` Monotonic Gap Sweep (`probe3`, `100` trials/point on orthonormal `64`-register bank):**
    - Fixed `h_1 = 0.80`: `Δ = 0.60 -> 12.40` ticks, `0.40 -> 12.55`, `0.25 -> 13.03` (Top-1 `1.000`).
    - Fixed `h_1 = 0.65`: `Δ = 0.60 -> 16.53`, `0.40 -> 16.85`, `0.25 -> 17.34`, `0.15 -> 17.77` (`0.990`), `0.10 -> 18.11` (`0.910`), `0.05 -> 18.73` (`0.800`), `0.02 -> 19.74` (`0.550`).
  - **Scientific Diagnosis:** The underlying ODE *does* exhibit a genuine, strictly monotonic spectral-gap settling effect (`+3.21` ticks across a `30×` gap drop at constant `h_1 = 0.65`, `+0.31` ticks at `h_1 = 0.73, Δ = 0.68 -> 0.21`), **but Primary Holm `S2-4` (`+5.11` ticks) is `93.3%–96.2%` confounded by winner drive attenuation `h_1`, and `D10`'s 8-tick drop (`0.7137`) is almost entirely single-oscillator zero-lit under-growth (`0.725` Top-1, `27.5%` zero-lit with ZERO rival!), invalidating the causal `Θ(1/Δ)` attribution of `S2-4` and `D10`.**
- **[MINOR `m3`] Tight `M = 64` Rescue Attribution (`D8`/`D9`):** `D8` (`+7.79 pp` vs `d432`, `19/0/1`, `p = 5.72e-6`) and `D9` (`+33.44 pp` vs `S0`, `20/0/0`) are genuine, major successes (`starved rares = 0.15` vs `4.75 / 26.30`). Across all 20 seeds, `s2_fixed_bg_hbar_sym` (`0.977344`) vs `s2_fixed_bg_hbar_unw` (`0.973633`) is `+0.003711 ± 0.010487` (`8/10/2, p = 0.1465`, NS), proving `>95%` of the Tight `M = 64` rescue is due to `FixedBgHbar`, not `W = G^{-1/2}`.

---

### 2.5 `S2-5` (`Probe D`: WikiText-2 `20` Chunks) & `S2-6` (`Probe E`: Detached Core) & `LEDGER.md` Audit

- **`S2-5` (`Probe D`):**
  - Strictly `valid`-only calibration verified (`test_parsed_at_load = False` during dev/lock); 7th sequential look on frozen WT-2 `test` transparently disclosed.
  - De-bundled shares honestly disclosed: frozen `zero_nn` accounts for **`88.7%`** (`2-scale`) and **`94.1%`** (`Uni+BiCache`) of total NLL lift over symbolic caches, while live `S2` oscillators contribute a real, reproducible **`5.9%–11.3%`** (`+0.00175` to `+0.00270` NLL, `20/0/0`).
  - **Live Counter-Probe (`S0_80_70_NoCC` unwhitened & whitened on 4 fresh chunks `43311–43314`, `probe3`):** Both `S2_NoGauge` and `S2_Gauge` genuinely beat `S0_NoCC_Unw` and `S0_NoCC_Sym` on **`4/4` chunks** (`chunk 0–3` means: `NoOsc 5.271417`, `S0_AsymCC 5.269193`, `S0_NoCC_Unw 5.269128`, `S0_NoCC_Sym 5.269039`, `S2_NoGauge 5.268738`, `S2_Gauge 5.268781`), driven by `FixedBgHbar`'s higher firing rate (`~27.8%` vs `~21%` of queried tokens).
  - **[MINOR `m4`]:** Secondary `D12` confirms Stage `S2`'s local gauge cue (`alpha_u = 0.95`) provides **no statistically significant NLL lift** on real WT-2 (`+0.000031, 11/0/9, p = 0.6022`), `<unk>` NLL significantly worsens (`-0.000303, 1/1/18, p = 7.63e-6`), and `All Top-1` is flat/slightly negative (`-0.000028, 0/15/5, p = 0.0625`).
- **`S2-6` (`Probe E` Detached & Core `45°` Stress):**
  - **Bulletproof.** Isolated fresh-subprocess detachment confirmed `_FROZEN_EAR_MOUTH_CACHE == {}`, exact `0.0` `R3` diff, 1-bit SHA-256 tamper rejected, `Set A − Set B = -0.1156` (`0/1/19`) and `Core 45° − Oracle = -0.0118` (`1/2/17`) both transparently reported.
- **`LEDGER.md` Audit (`REPORT.md` §2):**
  - `REPORT.md` §2 honestly refuses an unqualified `0 COMPUTED` badge and accurately qualifies `FixedBgHbar`, the bank-full drive-law branch, `commit_broadcast`, and offline `eigh`/Procrustes.
  - **[MINOR `m6`] Remaining Omissions in §2:** Aside from `M1` (`MetriplecticGaugeWire` discrete token-ID dict dispatch, external non-ODE `z_work`/`u_depth` buffers, and pre-parsed `Probe C` harness), §2 also omits: (i) the discrete per-register maturity threshold `in_use_mask = (||T_key|| > 0.20)` used to hard-clamp excitability to `-12.0` (`d433_body.py:584, 846, 869, 974`), (ii) the discrete two-phase Python trial branch `if not np.any(lit):` (`d433_body.py:865`), and (iii) unused `wire.R_super` state during `Probe C`.

---

## 3. Complete Issue Registry & Minimum Fixes Required

| ID | Severity | Rung | Summary & Concrete Fix Required |
|---|---|---|---|
| **`B1`** | **Blocking** | `S2-4` / `D10` | `Hard_LowGap` vs `Easy_HighGap` (`+5.11` ticks) and `D10` (`8`-tick truncation) are **`93–96%` confounded by winner drive magnitude `h_1`** (`sigma_e=0.20` vs `sigma_h=0.80`). **Fix:** Match winner drive `h_1` strictly across Easy vs Hard regimes (hold `h_1` constant on `S^{D-1}` and vary only rival cosine `h_2 = h_1 - Δ` across a multi-point `Δ` sweep, plus test truncation at constant `h_1`). |
| **`M1`** | **Major** | `S2-1` | `REPORT.md` §2 L29 falsely claims `Probe C` `commit_broadcast` is triggered purely by observed `"who"`/`"verb_k"` tokens; `_run_metriplectic_nested` uses a pre-parsed recursive Python harness loop + external `z_work`/`u_depth` buffers + discrete `op_matrices[tid]` dict. **Fix:** Process a flat token stream without tuple unpacking (or transparently document the external parser and reclassify `MetriplecticGaugeWire` orchestration in `LEDGER.md` §2). |
| **`M2`** | **Major** | `S2-1` | Exact-family circularity (`world_ops` drawn from hardcoded `SU(2)^{10}_tiled` block structure -> `0.000` on generic Haar `SO(64)` world ops vs `1.000` for full `SO(64)` Procrustes); also 2-op nested clauses mislabeled `"Multi-Hop"`. **Fix:** Test out-of-family/basis-rotated `SO(D)` operators (or qualify claim strictly as fixed-32-DOF group-theoretic expressivity) and rename to `"Depth-L Nested 2-Op Non-Abelian Composition"` (or evaluate true `L`-hop chains). |
| **`M3`** | **Major** | `S2-1` (`D2/D3`) | `Unfactored_SingleSlot_NonAbelian` is forbidden from write-gating on `commit_broadcast` while `Q_in` isn't scored in `joint_comp_acc`; with write-gating (`Unfac_OWG`), it scores `1.000 / 1.000 / 1.000` across `L = 2, 4, 8`. **Fix:** Either include `Q_in` filler recall in `Probe C`'s joint metric (dual-task) or compare against `Unfac_OWG` fairly. |
| **`M4`** | **Major** | `S2-3` | `FixedBgHbar`'s `if np.any(lit_phase1)` guard leaves `h_bar` stuck near `0.80` during one-shot OOV insertion, causing catastrophic false merges (seed `43330` `'bintulu'` `53 -> 0` hits), a `-5.91 pp` (`p = 4.20e-4`) loss to `S0_NoCC_90`, a zero-crossing 95% t-CI, and unreachable `s23_h_bar_max = 0.96`. **Fix:** Decouple background crowding estimation from `lit_phase1` (e.g., passive bank crowding `C_bank` / `PR` floor without self-matching spike) so Tight `M = 64` and `Probe A` don't trade off. |
| **`M5`** | **Major** | `S2-2` | `S2_Factored_12_12` still requires an external low-FP (`<= 25%`) oracle `commit_broadcast` and collapses (`0.328–0.484`) under endogenous unsupervised gating or `FP >= 35%`. **Fix:** Scope `S2-2` strictly to externally-broadcasted salience gating or develop an endogenous surprise/novelty oscillator broadcast. |
| **`m1`** | **Minor** | `S2-2`/`S2-1` | `probe_b_initial_encoding_zero_lit_exact_zero` failed (`0.002083`, `3/19200` facts reaching `p = 0.245–0.247 < 0.25`) and `Probe C L = 8` lost `9/320` pairs for the same spare-recruitment tail reason. **Fix:** Raise `spare_recruit_mu` slightly (`0.85–0.90`). |
| **`m2`** | **Minor** | Gates | Add a `body.K`-mutation anti-bypass gate for `Probe C` and note that `outer_slot_filler_drift == 0.0` gates are mask-enforced invariants. |
| **`m3`** | **Minor** | `S2-4` Part B | Attribute Tight `M = 64` rescue transparently (`>95%` from `FixedBgHbar`; `W = G^{-1/2}` adds non-significant `+0.37 pp`, `p = 0.1465`). |
| **`m4`** | **Minor** | `S2-5` | Note honest null for Stage `S2` local gauge transport on real WT-2 (`D12 p = 0.6022`), 7th sequential look, `<unk>` NLL loss (`1/1/18`), and flat Top-1. |
| **`m5`** | **Minor** | `S2-2` | Note `Q_in` unbounded Hebbian accumulation limits Lag-128 `Q_in` to `0.3750` (`< UnfacM24_NoGate` `0.5281`). |
| **`m6`** | **Minor** | `LEDGER.md` | Add discrete `in_use_mask` (`||T_key|| > 0.20`) clamp, `if not np.any(lit):` branch, and unused `wire.R_super` in `Probe C` to §2. |

---

**Exact Count:** `1 Blocking, 5 Major, 6 Minor`  
**VERDICT: MAJOR_ISSUES**
