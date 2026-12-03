# Stage S10 (`d441_learning_temporal_homeostat_integration`) — Independent Cold-Start Live-Probing Adversarial Referee Review (`Neon xhigh`, Round 1)

- **Target Worktree (Strictly Read-Only Audited):** `/Users/parzival/workspace/oneirocom/project89/wt-d441-learning-temporal-homeostat`
- **Branch / Commits:** `exp/d441-learning-temporal-homeostat` | Commit 1 lock `76e4180d2` | Commit 2 sealed fresh `n = 20` `90fe4b0f9`
- **Audit Mode:** Cold-start full source audit + independent live Python probes (`PYTHONDONTWRITEBYTECODE=1`, single-threaded BLAS/OpenMP) — `git status --porcelain --ignored` verified 100% clean post-audit.
- **VERDICT:** **`REJECT`** *(for Stage S10 confirmatory credit as sealed)*
- **Issue Counts:** **`3B / 5M / 5m`** (`3` Blockers, `5` Majors, `5` Minors)

---

## Executive Adjudication Summary

Stage S10 (`d441`) represents a **dramatic engineering and methodological leap** over rejected Stage S9 (`d440`): cryptographic custody (`16/16` lock), body purity (literal `0` `argmax`/`sort`/`svd` in `d441_body.py`), exact `2^20` DP Wilcoxon/Holm/BH-FDR arithmetic (`0.000e+00` discrepancy), and bit-exact `python3 == python3 -O` parity are all **100% verified**. Even better, **four of the six rungs (`LTH-1`, `LTH-2` [bounded-memory + Haar `SO(64)` vault + hollow `j != i` physics], `LTH-4` [endogenous homeostat vs. true static ceiling], and `LTH-6` [EP-legal mouth + non-tautological `S12` halting]) exhibit genuine, physically real signals that survive adversarial counterfactual stress-testing.**

**However, Stage S10 (`d441`) CANNOT be approved for confirmatory credit as sealed** due to **3 verified Blockers (`B1–B3`)** and **5 Majors (`M1–M5`)**:
1. **`B1` (`LTH-3` Refuted):** `PassiveCarry` hardcoded a fixed `lth3_distractor_mix = 0.30` decoupled from `rho_passive`, artificially capping retention at `<= 0.9578/tick` even at `rho = 1.00`. Under a standard un-gated convex EMA `s_{t+1} = unit_vec(0.97 s_t + 0.03 x_t)` (applied identically at all ticks `t = 0..L`, zero write-gate, zero `I_outer` subspace), `TrueEMA(0.97)` **outperforms** `CommitSlot_SymForwardElig` across all `n = 20` fresh seeds (**`0.9533` vs. `0.9444`**, `CommitSlot - TrueEMA = -0.0089`, `7/2/11`, `p = 0.4746`) because `LTH-3` resets `s = 0` immediately before `t = 0` with zero pre-cue distractors.
2. **`B2` (`LTH-5` Refuted):** Contrary to the docstring claim (`d441_probes.py:1506`), both `StayAwake_EqualBudget_M72` (`Day 1 = 0.0063`) and `WriteThroughArchive_EqualBudget_NoSleep` (`Day 1 = 0.0000`) evict ~100% of Day 1; on non-evicted Days 2–3, `WriteThroughArchive` (`0.6937`) **beats** `Sleep_Replay` (`0.6667`, `12/2/6`). Worse, `Sleep` excludes Day 4 from its recall bank while forcing Day 4 distractors onto `StayAwake_M72`: restoring 4-day bank parity drops `Sleep` to `0.5299`, where an equal-budget (`M = 72`), zero-sleep, zero-archive **Pure-C0 Online Running-Average Awake** competitor (`thresh = 0.30`, zero `argmax`) scores **`0.6167`**, **beating `Sleep_with_Day4` by `+0.0868` (`18/0/2`, `p = 3.43e-5` across `n = 20`)**! Even against cold-only `Sleep_orig` (`0.6646`), Days 1–3 `OnlineAwake_Argmax(th=0.50)` statistically ties Sleep (`0.6556`, `+0.0090`, `8/5/7`, `p = 0.3789`).
3. **`B3` (`LTH-2` Gate 13 Failure & Supercritical Mutant Bug):** The sealed fresh run itself returned **`Overall Verdict: FAIL`** (`25/26` gates) due to Seed `44119` Trial 0 (`d440_self_inclusive_mutant` lit `1/12`, `a0 = 0.5117`, `p = 0.2619 >= theta_lit = 0.25`). Live probing proved this is not merely a tight threshold: because `mu_recall = 0.60 > theta_lit = 0.25`, the self-inclusive mutant's ODE `da/dt = a(0.60 - a^2)` has a **strictly supercritical fixed point `a* = sqrt(0.60) = 0.7746` (`p* = 0.60 > 0.25`)** — it only appeared dark at `n_steps = 90` via finite-time truncation (`a0 = 0.3363` at `sigma = 0`), lights up `100%` deterministically by `n_steps = 110`, and leaks `0.60%` (`6/1000` MC) at `n_steps = 90, sigma = 0.008`.

Because the 3 Blockers have clean, surgical experimental cures and 4/6 rungs already demonstrate authentic physics, Stage S10 (`d441`) should be archived as **immutable diagnostic evidence** and superseded by a clean, freshly re-locked revision (`d441b` / S10b).

---

## 1. Custody, Lock, AST Purity, Exact Stats & Parity Verification

All hygiene, provenance, and numerical integrity checks **PASSED 100%**:

| Check | Method | Verified Result | Status |
|---|---|---|---|
| **Pre-Fresh Lock** | `run_d441.py --verify-lock` | `verified: true`, **`16/16`**, `lock_sha256 = 18659a74f155e5610f2b0ec35c5898e6d864b59da7f02196637f6657582082f7` | **PASS** |
| **Commit Custody** | `git diff --stat 76e4180d2..90fe4b0f9` | Strictly 4 fresh output files added (`REPORT.md`, `audit_extract.json`, `results_d441.json`, `artifacts/py_pyo_parity.json`); `0` edits to locked code/dev files | **PASS** |
| **AST Purity (12 files)** | Independent AST scan (`d441/*.py` + 5 `external` `foldcore_archive` files) | `0` bare `assert`s; `0` `scipy`/ML/autograd/`pickle`/`_pickle` imports or references | **PASS** |
| **Body Purity (`d441_body.py`)** | Independent AST + identifier audit | Literal **`0`** `argmax`, `argmin`, `argsort`, `argpartition`, `partition`, `sort`, `sorted`, `svd`, `max(..., key=)`, `max(<gen>)`; all 17 `max`/`maximum` calls are pure scalar/elementwise reductions (`has_key=False, has_gen=False`) | **PASS** |
| **Exact Stats (`results_d441.json`)** | Independent `2^20` DP Wilcoxon + Holm + BH-FDR from `per_seed` | `max_p_err = 0.000e+00`, `max_adj_err = 0.000e+00`, `max_mean_err = 0.000e+00` across all 6 primary & 12 secondary contrasts | **PASS** |
| **`python3 == python3 -O` Parity** | Independent fresh run on Seed `44111` | All 4 hashes match identically: `02757174c4b786e5079065ca91c941cc323b3b3078f7d7b998c154ed6ad0a5bf` (`live py3 == live py3 -O == results_d441.json[0] == artifacts/py_pyo_parity.json`) | **PASS** |
| **Read-Only Worktree Hygiene** | `git status --porcelain --ignored` | Empty output (zero modified, untracked, or ignored files) | **PASS** |

---

## 2. Detailed Per-Rung Adversarial Audit & Live Probe Evidence

### `LTH-1` (`LEARNING-1/2` — Centered Finite-T EP & Global Invariant #2) — **GENUINE SIGNAL (`M5` scoping)**

**What passed live probing:**
- **Exact FD Gradcheck (`beta = 0.02`, Seed `44111`):** Overall `cos(EP_centered, FD_exact) = 1.00000000`, relative L2 error **`1.589e-04`**, max settle residual `1.544e-08`. Every single parameter block matched exact finite differences to `~1.5e-4`:
  - `K_fast`: `cos = 1.00000000`, `rel_L2 = 1.665e-04`
  - `W_ear`: `cos = 1.00000000`, `rel_L2 = 1.521e-04`
  - `J_mouth`: `cos = 1.00000000`, `rel_L2 = 1.832e-04`
  - `b_h`: `cos = 1.00000000`, `rel_L2 = 1.521e-04`
  - `b_y`: `cos = 1.00000000`, `rel_L2 = 1.581e-04`
- **Fairness vs. Tuned `Uncentered_OneSided_EP` (Genuine Finite-T `NudgeNoise` Trade-Off):**
  Because `Uncentered_OneSided_EP` has zero artificial perturbation knobs, we tuned its `beta` and `eta` on 5 fresh seeds (`44111..44115`) and verified the best competitor across all `n = 20` fresh seeds:
  - `HardOff_Centered (beta=0.50, eta=0.48)` (`n=5`): `0.8750`
  - `Uncentered (beta=0.50, eta=0.48) [orig]` (`n=5`): `0.7992`
  - `Uncentered (beta=0.30, eta=0.48) [best tuned]` (`n=5`): `0.8233` (`beta=0.20`: `0.8217`; `beta=0.10`: `0.7825`; `beta=0.30, eta=0.35`: `0.7817`)
  - **Full `n = 20` paired verification (`HardOff` vs. `Tuned Uncentered beta=0.30`):** `0.8698` vs. `0.8290`, **`diff = +0.0408`, W/T/L = `17/1/2`, exact Wilcoxon `p = 2.289e-05`!** Centered EP genuinely dominates the finite-T bias–variance Pareto frontier of one-sided EP!

**Finding `M5` [MAJOR] — Extreme `HomeostatDrift` Magnitude (`0.48`) & Stationary vs. Advancing `OverlayOn`:**
- In `d441_body.py:686-688`, `HomeostatDrift_Mutation` sets `ep_alpha_h_live = saved_alpha_h + drift_rate * (mean(h_pos^2) + 0.25)` between `+beta` and `-beta`. While the `1/beta` gradient bias blow-up (`~9.98x` for `err(0.01)/err(0.10)`) is genuinely exact down to tiny `drift = 0.02` (`9.91x`), the benchmark uses `lth1_homeostat_drift = 0.48` (~35% single-step confinement jump!), causing catastrophic divergence (`test_acc = 0.1644`, `MSE = 12.51`). At smaller realistic drift (`0.05`, `0.10`) on 5 fresh seeds, training accuracy at `beta = 0.50` is **`0.8825` (`dr=0.05`)** and **`0.8700` (`dr=0.10`)** — no degradation at `beta = 0.50` despite the exact `1/beta` asymptotic law!
- In `OverlayOn_Mutation` (`d441_body.py:669-690`), the `1/beta` blow-up (`9.91x`) specifically requires `overlay_phase_advance = 1` (the skew phase rotating between `+beta` and `-beta`). A stationary skew overlay (`overlay_phase_advance = 0`) yields `1.00x` (`10.6%` constant non-reciprocal bias, `cos = 0.9938`) and still hurts training accuracy (`0.8300` vs. `0.8750` on 5 fresh seeds, `-4.5 pp`), while smaller `eps = 0.25, pa=1` reaches `0.8717`. Because `Uncentered` was the strongest flawed arm (`0.8106`), `LTH-1`'s primary contrast is NOT inflated by `HomeostatDrift`'s extreme `0.48` choice, so this is a **Major (`M5`)** scoping issue rather than a Blocker.

---

### `LTH-2` (`LEARNING-3` + `d440 B1` & `Neon M1` Cures) — **1 BLOCKER (`B3`) + 1 MAJOR (`M2`), WITH VERIFIED VAULT & HOLLOW PHYSICS**

**What passed live probing cleanly:**
- **Haar `Q in SO(64)` Mind-to-Mind Product-Bundle Vault (`d440 Neon M1` Cure) — 100% VERIFIED:**
  Fresh independent probe (`10` pages × `4` rows, random Haar `Q` in `SO(64)`): `det(Q) = 1.000000000000`, `||Q^T Q - I||_F = 6.111e-15`, `||Q - I||_F = 11.402`, `max ||v_B - Q v_A|| = 2.342e-15`, symbolic fiber exactness **`10/10` (`100%`)**, and 1-bit `PLTPBV01` tamper rejection = `True`.
- **Hollow (`j != i`) Lateral Inhibition Physics (`d441_body.py:1234-1242`) — GENUINE:**
  The `if n_act >= 2: (sum_act - h_drive) / (n_act - 1) else: 0` formula is mathematically the exact hollow mean (avoiding `0/0` on the empty sum for `n_act = 1`), not a target-returning shortcut. Live probing across `n_act in {1, 2, 4, 8, 16}` (noisy query `sigma = 0.25`) confirms smooth recruitment (`a0 = 3.710, 3.703, 3.642, 3.681, 3.706`, `cos = 1.0000` throughout).

**Finding `B3` [BLOCKER] — Failed Pre-Registered Gate 13 (`25/26`, `Overall Verdict: FAIL`) & Asymptotically Supercritical `d440` Mutant:**
- On Seed `44119`, Trial 0 (`d441_probes.py:748-763`), `d440_self_inclusive_mutant` reached `a0 = 0.5117` (`p = 0.2619 >= theta_lit = 0.25`, `n_lit = 1`), producing `mutant_rate = 0.0833` and failing Gate 13 (`mutant == 0.0` exact).
- **Exact root cause proved live:** With `mu_recall = 0.60`, `g_recall = 14.0`, and `h_drive = 1.0` at `n_act = 1`, the self-inclusive mutant cancels `g_recall` leaving `lin_drive = mu_recall = +0.60 > theta_lit = 0.25`. Its Stuart-Landau ODE `da/dt = a(0.60 - a^2)` has a **supercritical equilibrium `a* = sqrt(0.60) = 0.7746` (`p* = 0.60 > 0.25`)**!
- Deterministic (`sigma = 0`) sweep of `n_steps`:
  - `n_steps = 60 (T=3.0)`: `a0 = 0.1486`, `n_lit = 0`
  - `n_steps = 90 (T=4.5)` *(default)*: `a0 = 0.3363`, `p = 0.1131`, `n_lit = 0` *(truncated mid-growth!)*
  - `n_steps = 110 (T=5.5)`: **`a0 = 0.5127`, `p = 0.2629`, `n_lit = 1` (100% deterministic recruitment!)**
  - `n_steps = 200 (T=10.0)`: `a0 = 0.7727`, `p = 0.5970`, `n_lit = 1`
- Monte Carlo (`1000` trials at default `n_steps = 90, sigma = 0.008`): **`6/1000` (`0.60%`)** stochastic tail crossings (`max a0 = 0.5297`), giving `E[hits] = 1.44` over `20 × 12 = 240` trials. Setting `mu_recall < theta_lit` (e.g., `mu_recall = 0.15 < 0.25`, matching a sub-threshold resting linear drive where self-inhibition genuinely kills the fixed point `p* = 0.15 < 0.25` for *all* `T -> inf`) cures this cleanly.

**Finding `M2` [MAJOR] — `LTH-2` Asymmetric `K_fast`/`J_mouth`/`b_h`/`b_y` Freeze (`47%` of Margin) & Small Replay Buffer (`pool = 12`):**
- `Protected_Segregated_EP` freezes `K_fast, J_mouth, b_h, b_y` during Stages B & C (`d441_probes.py:697-700`, updating ONLY projected `W_ear`), whereas `ReplayOnly_Unprotected` and `Unprotected_Naive_EP` update all 5 parameter blocks.
- Live counterfactuals (`n = 5` and full `n = 20` fresh seeds):

| Arm (`LTH-2`) | Seeds | Stage A | Stage B | Stage C | Harmonic Mean | Paired vs. `Protected` |
|---|---:|---:|---:|---:|---:|---|
| `Protected_Segregated_EP` (`freezeKJB=True`) [orig] | `n=20` | `0.7608` | `0.7163` | `0.7142` | **`0.7362`** | — |
| `Protected_EP` (`freezeKJB=False`, same updated params) | `n=5` | `0.3967` | `0.7267` | `0.7300` | **`0.5100`** | **`-0.2454`** (loses to `ReplayOnly` `0.6008`!) |
| `ReplayOnly (pool=12, 50%, std)` [orig] | `n=20` | `0.5721` | `0.5408` | `0.6608` | **`0.5839`** | `+0.1523` (`20/0/0`, `p=1.91e-6`) |
| `ReplayOnly (pool=12, 50%, freezeKJB=True)` | `n=20` | — | — | — | **`0.6554`** | **`+0.0808` (`20/0/0`, `p=1.91e-6`)** |
| `ReplayOnly (pool=96 FULL, 50%, std, matched steps)` | `n=20` | — | — | — | **`0.7273`** | `+0.0089` (`11/0/9`, `p=0.277` null) |
| `ReplayOnly (pool=96 FULL, 50%, freezeKJB, matched)` | `n=20` | — | — | — | **`0.7462`** | **`-0.0100` (`5/0/15`, `p=0.044` reversal!)** |
| `ReplayOnly (pool=96 FULL, full_new+2x_rep, 24ep)` | `n=5` | `0.7933` | `0.8000` | `0.7850` | **`0.7927`** | `-0.0373` vs. `0.7554` |

- **Takeaway:** At matched storage budget (`12` basis vectors vs. `12` replay exemplars) and matched `freezeKJB`, `Protected_Segregated_EP` genuinely wins **`20/0/0` (`+0.0808`, `p = 1.91e-6`)** without storing raw data or replaying old samples. However, the asymmetric freeze inflated the headline gap by `47%`, `RegularizedProtectedInnovation` does NOT protect `K/J/b`, and full-archive replay ties/beats it at matched gradient steps.

---

### `LTH-3` (`TEMPORAL-1/2/3` — Write-Gated `I_outer (+) Q_in` Commit Slot) — **BLOCKER (`B1`) + MAJOR (`M4`)**

**What passed live probing:**
- Strictly forward zero-BPTT credit with zero label leaks in `CommitSlot_SymForwardElig` (confirmed by code inspection of `:911-963, :1034-1099`); exact `0.0` `I_outer` distractor drift with active `||Q_in - I||_F = 4.477`; genuine mid-delay `I_outer` ablation collapse (`ctx := 0` at `t = L/2`, min drop `0.6375`, mean `0.7448`).

**Finding `B1` [BLOCKER] — Un-Gated Convex `TrueEMA(rho = 0.97)` Outperforms `CommitSlot_SymForwardElig` (`n = 20`):**
- In `d441_probes.py:916,985,1050,1119`, `PassiveCarry` updates via `s_pass = unit_vec(rho_passive * s_pass + 0.30 * distractor)` with `lth3_distractor_mix = 0.30` hardcoded independent of `rho_passive`. Because `s_pass` and `d_t` are nearly orthogonal in `R^16`, each tick multiplies the signal by `rho / sqrt(rho^2 + 0.09) <= 0.9578`, capping accuracy even at `rho = 1.00`:

| Comparator (`LTH-3`) | Seeds | `L = 16` | `L = 32` | `2-Hop` | Combined | Paired vs. `CommitSlot` |
|---|---:|---:|---:|---:|---:|---|
| `CommitSlot_SymForwardElig` [orig] | `n=20` | `0.9929` | `0.9917` | `0.8488` | **`0.9444`** | — |
| `PassiveCarry fixed-mix=0.30, rho=0.97` [orig] | `n=5` | `0.7967` | `0.4383` | `0.7933` | `0.6761` | — |
| `PassiveCarry fixed-mix=0.30, rho=0.99` | `n=5` | `0.8150` | `0.4467` | `0.7983` | `0.6867` | — |
| `PassiveCarry fixed-mix=0.30, rho=0.999 / 1.00` | `n=5` | `0.8233` | `0.4617` | `0.7933` | `0.6928` | — |
| **`TrueEMA(rho=0.97, mix=1-rho, pre=0)`** | **`n=20`** | **`0.9908`** | **`0.9963`** | **`0.8729`** | **`0.9533`** | **`-0.0089` (`7/2/11`, `p = 0.4746`)** |
| `TrueEMA(rho=0.97, mix=1-rho, pre_distractors=8)` | `n=5` | `0.2683` | `0.2683` | `0.8300` | **`0.4556`** | *(Collapses! Cure verified!)* |

- Because `LTH-3` resets `s = 0` immediately before `t = 0` (`pre_distractors = 0`), a strictly un-gated convex EMA `s_{t+1} = unit_vec(0.97 s_t + 0.03 x_t)` writes `c_obs` at `100%` fidelity at `t = 0` (`unit_vec(0 + 0.03 c_obs) = c_obs`) and preserves it with `~0.9995^32 = 0.985` cosine across `L = 32` ticks — **outperforming `CommitSlot_SymForwardElig` (`0.9533` vs. `0.9444`) with zero write-gate and zero `I_outer` subspace!** Adding `pre_distractors = 8` before `c_obs` collapses `TrueEMA(0.97)` to `0.4556`, pinpointing the exact missing experimental control required to validate a write-gated commit slot.

**Finding `M4` [MAJOR] — Harness-External Policy Weights, Unexercised 1-Hop Trace Decay, & Hardcoded `AntisymXY` Null:**
- `W`, `W1`, `W2` live as local matrices in `d441_probes.py:889,1026-1027` rather than reciprocal coupled oscillators in `LivingMindS10Body`.
- In 1-hop delayed episodes (`:956-962`), `accumulate_regime_forward_trace` is called once at `t = L` and flushed immediately (`e_L == g_sym`), so temporal trace decay `gamma_elig` is only exercised in 2-hop `TEMPORAL-3`.
- `AntisymXY_GlobalBroadcast_Null` hardcodes chance accuracies `0.25, 0.25, 0.25, 0.0625` (`:1207-1215`) rather than simulating episodes, and `:1136-1149` checks `0.5 * (E + E.T)` on an exact skew-symmetric matrix `sin(theta_i - theta_j)` (algebraic `0.0` identity).

---

### `LTH-4` (`HOMEOSTAT-1/2/3` — Endogenous Multiphase Selector) — **GENUINE SIGNAL (`M1`, `m2`, `m3`)**

**What passed live probing cleanly:**
- **Strictly Endogenous Observables (Zero Input-Norm / Regime-Tag Shortcut):** Verified in `d441_body.py:1092-1176`: `select_multiphase_operating_point` uses ONLY unit-normalized dot-product `familiarity_margin = max(h_act) - mean(h_act)` and bank occupancy `bg_pressure = n_in_use_fast / M_fast`.
- **Survives Removing Exact-Orthogonal `U_nov` Subspace:** Even when `Hot_Exploration` queries are raw random unit vectors in `R^64` (without projecting out `U_nov`), `fam_m` stays in `[0.1947, 0.4084]` at `M = 256` and `Endogenous_Multiphase_Homeostat` STILL achieves **`0.9722`** on `Hot_Exploration`!
- **Active `SO(64)` Wire in `HOMEOSTAT-3`:** `MetriplecticGaugeWireS10` is genuinely non-identity (`min ||R - I||_F = 4.391`), non-Abelian (`||[R_0, R_1]||_F > 1.0`), and actively called inside `step_distractor_transport_c2` during the switching cycle (`outer_drift = 0.0`, `recall_loss = 0.0000`).

**Finding `M1` [MAJOR] — `BestStatic_DevGridSearch` (`0.6667`) Missed the True Static Optimum (`0.7699` Dev / `0.8019` Fresh) & `Cold`/`Critical` Do Not Overlap:**
- `d441_probes.py:191-194` claims `(T=0.005, h_bar=0.84, mu=0.85)` was the *"exact winner of exhaustive 168-point 3D grid search on dev M=64!"*, yielding `0.6667` (`Cold=1.000, Crit=1.000, Hot=0.000`).
- Live 3D static search immediately discovered **`(T=0.60, h_bar=0.15, mu=0.35)`**, which scores **`0.7699` on dev `M = 64`** and **`0.8019` out-of-sample on fresh `M = 256` (`n = 20`)**:

| Arm (`LTH-4`, Fresh `M = 256`, `n = 20`) | `Cold_Recall` | `Critical_Retention` | `Hot_Exploration` | Combined `M=256` |
|---|---:|---:|---:|---:|
| `d441 BestStatic (0.005, 0.84, 0.85)` [orig] | `1.0000` | `1.0000` | `0.0000` | **`0.6667`** |
| **`TrueStatic (0.60, 0.15, 0.35)` [live probe]** | **`0.9854`** | **`0.4813`** | **`0.9389`** | **`0.8019`** (`+0.1352`!) |
| `Endogenous_Multiphase_Homeostat` | `1.0000` | `0.9958` | `0.9951` | **`0.9970`** |

- **Two key conclusions:**
  1. Even against this `+13.52 pp` stronger `TrueStatic` (`0.8019`), **`Endogenous_Multiphase_Homeostat` (`0.9970`) STILL wins `20/0/0` by `+0.1951` (`p = 1.91e-6`)**, confirming a genuine fundamental static trade-off ceiling (`~0.80–0.83`).
  2. However, because `(0.005, 0.84, 0.85)` achieves **`1.0000` on BOTH `Cold_Recall` (`cos ~ 0.865`) and `Critical_Retention` (`cos ~ 0.984` ID vs. `0.80` near-OOD)** simultaneously, **`Cold` and `Critical` do NOT overlap in cosine space**! Secondary `S8` (`+0.4958`) only reflects suboptimal `AlwaysCold` (`h_bar=0.72`) and `AlwaysCritical` (`h_bar=0.885`), not a true 3-way impossibility. To test genuine 3-way switching (`Cold` vs. `Critical` via `rho_occ`), `Cold_Recall` noise must be raised so its target cosine (`< 0.80`) genuinely overlaps `Critical_Retention`'s near-OOD distractors (`0.80`).
- **Minors `m2` & `m3`:** `coherence_R` is computed in `sense_endogenous_observables` (`d441_body.py:1119`) but never used by `select_multiphase_operating_point`; and `HOMEOSTAT-3` (`d441_probes.py:1438-1455`) manually assigns `(live_T_noise, live_h_bar, live_mu)` instead of driving transitions endogenously, while `wire.live_om_a` is never mutated anywhere in `d441_body.py`.

---

### `LTH-5` (`ARCHIVE-2/3` Equal-Capacity Sleep Replay — Direct Audit vs. `d440 B3`) — **BLOCKER (`B2`) + MINORS (`m1`, `m4`)**

**What improved cleanly over `d440 B3`:**
- Strictly equal total capacity (`M_total = 72`), noisy non-exact keys (`max_test_to_raw_cos = 0.9300 < 0.98`), and non-vacuous active `SO(64)` wire (`||R-I||_F = 4.391`, `0.0` drift across 6 arrays over 3 nights). Against *raw non-averaging* `StayAwake_ZeroEvict_M72` (Days 1–3 only, 0 evictions), `Sleep` genuinely improves recall (`0.6646` vs. `0.6076`, `+0.0569`, `18/1/1`, `+0.102` value cosine).

**Finding `B2` [BLOCKER] — Day-1 Eviction, Non-Evicted Days 2–3 Inversion, Asymmetric Day-4 Exclusion, & Refutation by Pure-C0 Online Running-Average Awake (`n = 20`):**

| Arm (`LTH-5`, Fresh `n = 20`, `M_total = 72`) | Days 1–3 Acc | Day 1 Acc | Days 2–3 Acc | Mean Val Cos | Slots Used |
|---|---:|---:|---:|---:|---:|
| `Sleep_Replay (orth=4)` [orig, **cold-only, Day 4 excluded**] | **`0.6646`** | `0.6604` | `0.6667` | `0.5410` | `26.2` |
| `Sleep_Replay (orth=0, NO Gram orth)` | `0.6625` | `0.6771` | `0.6552` | `0.5392` | `26.2` |
| **`Sleep_with_Day4_in_bank`** *(matched 4-day eval bank)* | **`0.5299`** | — | — | `0.4288` | `50.2` |
| `StayAwake_M72 (4d FIFO)` [orig, Day 4 included] | `0.3986` | **`0.0063`** | `0.5948` | `0.2832` | `72.0` |
| `WriteThrough_M48 (Days 1–3 FIFO)` [orig] | `0.4625` | **`0.0000`** | **`0.6937`** | `0.3319` | `72.0` (`48` cold) |
| `StayAwake_M72_ZeroEvict` (Days 1–3 only, 0 evictions) | `0.6076` | `0.6167` | `0.6031` | `0.4390` | `72.0` |
| **`OnlineAwake_PureC0_M72 (th=0.30, all 4 days)`** *(0 sleep, 0 archive, 0 argmax!)* | **`0.6167`** | `0.6354` | `0.6073` | **`0.5059`** | `44.0` |
| `OnlineAwake_Argmax_M72 (th=0.45, all 4 days)` | `0.6035` | — | — | `0.4916` | `44.9` |
| **`OnlineAwake_Argmax_M72 (th=0.50, Days 1–3 bank)`** | **`0.6556`** | — | — | `0.5255` | `52.6` |

Key `n = 20` paired exact Wilcoxon tests:
1. **Non-evicted Days 2–3 inversion:** `Sleep(d23) - WriteThrough(d23) = -0.0271` (`6/2/12`) — **`100%+` of `Sleep`'s `+0.2021` headline win over `WriteThroughArchive` comes from Day-1 FIFO eviction (`0.0000` vs. `0.6604`)**, not superior recall of retained concepts!
2. **Matched 4-day bank reversal against Pure-C0 Online Running-Average Awake:** `Sleep_with_Day4 (0.5299) - OnlineAwake_PureC0(th=0.30, all4d) (0.6167)` = **`-0.0868`, W/T/L = `2/0/18`, exact Wilcoxon `p = 3.433e-05`!** An online awake body with ZERO sleep, ZERO archive, and ZERO `argmax` (applying the exact same `C0` joint-KV resonance update online!) **decisively beats Sleep** when both arms are evaluated on the full 4-day memory bank!
3. **Cold-only Days 1–3 parity:** Even keeping `Sleep`'s asymmetric exclusion of Day 4, `OnlineAwake_Argmax(th=0.50, d1-3)` statistically ties `Sleep_orig` (`0.6556` vs. `0.6646`, `diff = +0.0090`, `8/5/7`, `p = 0.3789`). And when the artificial within-day orthogonal Haar key generation (`R_day`, `d441_probes.py:1529-1532`) is replaced with uniform 10D manifold keys (5 fresh seeds), `OnlineAwake_PureC0(th=0.50, d1-3)` (`0.6250`) beats `Sleep_orig` (`0.6000`).
- **Minors `m1` & `m4`:** `d441_probes.py:1506` falsely states `"ZERO evictions even on StayAwake & WriteThroughArchive"` (contradicting `:196-198` and actual 100% Day-1 eviction); `sleep_orth_steps = 4` Gram orthogonalization added only `+0.0021` (`0.6646` vs. `0.6625`).

---

### `LTH-6` (`MOUTH-1/3` + Non-Tautological `S12` Difficulty Halting) — **GENUINE SIGNAL (`M3`, `m5`)**

**What passed live probing cleanly:**
- **Exact Mouth FD Gradcheck (`beta = 0.02`, Seed `44111`):** `cos(EP_mouth, FD_mouth) = 1.00000000`, relative L2 error **`1.897e-04`**, sign mutation `-1.000000`.
- **Online EP-Legal Mouth Adaptation:** `Online_EP_Adapted_Mouth` (`0.9544`) decisively beats `Frozen_Mouth_NoLearning` (`0.3282`), `PhaseShuffle_Null` (`0.4267`), and `SignMutation_Null` (`0.4324`) while maintaining all 3 physical bounds (`g = 0.36 <= g* = 0.40825`, `max ||J[:,k]|| = 0.8500 <= 0.85`, `max g_loop = 0.2649 < 0.95`).
- **Non-Tautological `S12` Difficulty Halting (`d440 B5` Cure) — 100% VERIFIED:** Strictly fixed `c_min = 0.80` and strictly independent RNG streams (`1000+qi` Easy, `2000+qi` Hard, `3000+qi` Fixed-Early-Cutoff) across identical 16-memory banks. Across all `n = 20` fresh seeds: `t_easy in [40.04, 40.92]`, `t_hard in [57.12, 59.79]`, `min(t_hard - t_easy) = +16.50` ticks, `hard_acc = 1.0000` on every seed vs. fixed-early cutoff `[0.7500, 1.0000]` (mean `0.8938`, `+10.6 pp` genuine accuracy gain from adaptive halting).

**Finding `M3` [MAJOR] — `Unbounded_NoCap_Mouth` (`S11`) Bundles an Abrupt `7.4x` `g_mouth` Step-Change (`0.36 -> 2.65`); Removing `AnswerHomeostasis` Caps Alone Beats `Online_Legal`:**
- Live ablations (5 fresh seeds `44111..44115`):
  - `Online_Legal (g=0.36, caps=T, wd=T) [orig]`: `d1=0.9650, d2=0.9550, d3=0.9700, mean=0.9633`, `col=0.85, g_loop=0.21`
  - **`NoCap_LegalG (g=0.36, caps=F, wd=F)`**: **`d1=0.9733, d2=0.9850, d3=0.9917, mean=0.9833`**, `col=1.33, g_loop=0.32` *(+2.0 pp ABOVE legal!)*
  - **`IllegalG=0.60 (caps=F, wd=F)`**: **`mean=0.9972`**, `col=0.85, g_loop=0.28`
  - **`IllegalG=1.00 (caps=F, wd=F)`**: **`mean=0.9906`**, `col=0.62, g_loop=0.43`
  - `IllegalG=1.50 (caps=F, wd=F)`: `d1=0.9950, d2=0.1833, d3=0.1850, mean=0.4544`, `col=6.37, g_loop=924.58` *(true `FillerLoop` runaway!)*
  - `IllegalG=2.65_TrainFromD1`: `mean=0.1617`, `g_loop=296.35`
  - `Unbounded_orig (d1=0.36 -> d23=2.65)`: `d1=0.6550, d2=0.2667, d3=0.1967, mean=0.3728`, `g_loop=14381.88`
- **Takeaway:** The `FillerLoop` runaway instability is physically real once `g_loop` crosses `1.0` (`g >= 1.50`), so `S11` tests `FillerLoop` instability, NOT `AnswerHomeostasis` cap necessity at `g = 0.36` — and switching `g_mouth` mid-stream after Domain 1 artificially sabotaged Domain 1 accuracy (`0.965 -> 0.655`).
- **Minor `m5`:** Labeling the metric `Continual3DomainAcc` is imprecise: each domain is evaluated sequentially right after training on it (online adaptation), not retained after later domains.

---

## 3. Complete Issue Register (`3B / 5M / 5m`)

| ID | Severity | Rung | Summary & Remediation for Clean S10b (`d441b`) Re-Lock |
|---|---|---|---|
| **`B1`** | **Blocker** | `LTH-3` | Un-gated convex `TrueEMA(rho=0.97)` beats `CommitSlot` (`0.9533` vs. `0.9444`, `p=0.475`) because `PassiveCarry` hardcoded `mix=0.30` and `pre_distractors=0`. **Fix:** Include pre-cue distractors (e.g., `8–16` ticks) or multi-context overwrites AND include true convex EMA `(rho, 1-rho)` in the passive sweep. |
| **`B2`** | **Blocker** | `LTH-5` | `StayAwake`/`WriteThrough` evict 100% of Day 1; `WriteThrough` beats `Sleep` on Days 2–3 (`0.6937` vs. `0.6667`); asymmetric Day-4 bank exclusion inflates `Sleep` by `+13.5 pp`; Pure-C0 Online Running-Average Awake beats matched 4-day `Sleep` (`0.6167` vs. `0.5299`, `18/0/2`, `p=3.43e-5`). **Fix:** Evaluate all arms on the identical full 4-day bank, remove within-day Haar orthogonality, include `OnlineAwake_PureC0` in the primary comparator max, and design a genuine cross-day global-geometry task where offline multi-day consolidation (e.g., cross-day Gram orthogonalization or interleaving) provably beats 1-pass greedy online updates. |
| **`B3`** | **Blocker** | `LTH-2` | Sealed run failed mandatory Gate 13 (`25/26`, `Overall Verdict: FAIL`) on Seed `44119` (`mutant = 1/12`) because `mu_recall = 0.60 > theta_lit = 0.25` makes the self-inclusive mutant asymptotically supercritical (`a* = 0.775`, `100%` lit at `n_steps >= 110`). **Fix:** Set `mu_recall < theta_lit` (e.g. `0.15 < 0.25`) so the self-inclusive mutant fixed point is genuinely sub-threshold for all `T -> inf`. |
| **`M1`** | **Major** | `LTH-4` | `BestStatic_DevGridSearch` (`0.6667`) missed `TrueStatic (0.60, 0.15, 0.35)` (`0.7699` dev / `0.8019` fresh, though `Endogenous` still wins `20/0/0`, `+0.1951`); `Cold` and `Critical` do not overlap (`BestStatic` gets `1.000` on both). **Fix:** Expand dev grid to include intermediate `T`, and increase `Cold_Recall` noise so `Cold` & `Critical` genuinely conflict and require `rho_occ` switching. |
| **`M2`** | **Major** | `LTH-2` | Asymmetric `freezeKJB` in `Protected_Segregated_EP` accounts for `47%` of headline margin (`Protected` without `freezeKJB` drops to `0.5100 < ReplayOnly 0.6008`), and full-pool `ReplayOnly(pool=96)` ties/beats `Protected` (`0.7273`/`0.7462`). **Fix:** Give `ReplayOnly` symmetric `freezeKJB` (where `Protected` still wins `20/0/0`, `+0.0808` at equal memory `pool=12`) and explicitly scope the claim to bounded-memory zero-replay protection of `W_ear`. |
| **`M3`** | **Major** | `LTH-6` | `Unbounded_NoCap_Mouth` (`S11`) switches `g_mouth` `0.36 -> 2.65` mid-stream; `NoCap_LegalG (g=0.36)` actually beats `Online_Legal` (`0.9833` vs. `0.9633`). **Fix:** Train `Unbounded` from Domain 1 and separate `NoCap_LegalG` vs. `FillerLoopViolation (g >= 1.50)` explicitly. |
| **`M4`** | **Major** | `LTH-3` | Policy weights `W, W1, W2` sit outside `LivingMindS10Body`; 1-hop episodes never decay `regime_elig_traces`; `AntisymXY` null accuracies are hardcoded constants. **Fix:** Move readout dynamics into `LivingMindS10Body` and simulate `AntisymXY` episodes live. |
| **`M5`** | **Major** | `LTH-1` | `HomeostatDrift` uses an extreme `+35%` single-step jump (`0.48`), while mild drift (`0.05–0.10`) doesn't degrade `beta=0.50` training accuracy; stationary `OverlayOn (pa=0)` does not exhibit `1/beta` blow-up (`1.00x`), only advancing phase (`pa=1`) does. **Fix:** Document stationary vs. phase-advancing `OverlayOn` explicitly and test `HomeostatDrift` at smaller `beta` where realistic drift (`0.05–0.10`) dominates training. |
| **`m1`** | **Minor** | `LTH-5` | Stale docstring `d441_probes.py:1506` claims `"ZERO evictions even on StayAwake & WriteThroughArchive"`, contradicting `:196-198` and execution. |
| **`m2`** | **Minor** | `LTH-4` | Dead observable `coherence_R` computed in `sense_endogenous_observables` (`d441_body.py:1119`) is never used in `select_multiphase_operating_point`. |
| **`m3`** | **Minor** | `LTH-4` | `HOMEOSTAT-3` switching cycle manually assigns `(live_T_noise, live_h_bar, live_mu)` rather than switching endogenously, and `wire.live_om_a` is structurally immutable. |
| **`m4`** | **Minor** | `LTH-5` | `sleep_orth_steps = 4` Gram orthogonalization contributes negligible gain (`+0.0021`), and within-day Haar orthogonality (`R_day`) favors within-day clustering. |
| **`m5`** | **Minor** | `LTH-6` | Contrast name `Continual3DomainAcc` describes sequential online domain-shift adaptation, not retention of prior domains. |
