# Stage 2 (`d414_resonant_amoeba_observatory`): Unified Resonant Amoeba & Non-Abelian Coherence-Physics Confirmatory Report

> ## Preregistered Outcome — **CONFIRMED (`6/6` Rungs CONFIRMED; `10/10` Preregistered Contrasts Meet Locked Criteria; `overall_pass = True`, `all_directional_ok = False`)**
> **`d414_resonant_amoeba_observatory` (Stage 2).** Unified coherence-physics organism (`N_TOTAL = 144` nodes: `128` ODE-integrated oscillators at `DT = 0.01` + `16` constructed `E_plan` planner readout nodes, zero AI/NN libraries; see §7.1 for `180`-sweep EP Lie-basis initialization, deterministic analytical/digital gates, and `physTime`-keyed decorative observatory indicators) combining **(i)** `d411_v4` centered two-phase Boltzmann Equilibrium Propagation (`C1` EP-exclusion invariants + `SG4` settle-until-quiet) and action-conditioned one-step predictive map (`M_SR[4, 32, 32]`, `w_R[32]`), **(ii)** `d412` shared-frame (`V == U`) non-abelian Lie-group transport (`Sp(2)` vs `SO(4)`) and continuous bidirectional energy-resonance projective planning (`E_plan`) generating live feeler trajectories during `Think/Wait` pauses, **(iii)** `d413` zero-`-8`-gap sensory-onset pulse (`onset_mode = 1`), flux-gated FitzHugh-Nagumo homeostat (`refrac_mode = 6`), bistable Landau-Ginzburg working-context latch (`wc_mode = 1`), internal branch-commit latch (`bc_mode = 1`), continuous-time ODE eligibility (`elig_mode = 1`, `tau_e = 38.0`), and 64-oscillator pacemaker `g_roll`, and **(iv)** slow-clock `C4` affinity monitor (`240/240` static candidate topology over `~120`-tick horizons; see §7.1(3)) — embedded in a continuous 2D non-abelian petri-dish world (`PetriDishWorld`) with real metabolic viability costs (`Think/Wait = 0.0025` vs `Act = 0.0120` per tick) and deterministic analytical/digital controller gates (detailed in §7.1).
>
> - **Per-Rung Confirmatory Outcomes (`n = 20` Fresh Disjoint Seeds `3001–3020`):**
>   - **`WORLD-1` (Integration / Sanity Gate — Action-Observation Divergence):** **`CONFIRMED (Sanity Gate)`** (Substantive preregistered gate `min_seed_bundle_diff >= 0.05` passed on `20/20` seeds: observed min `0.833725`, `16.7x` above threshold; mean `+1.763422`, `W/T/L = 20/0/0`. *Scope note (`MAJ-3`):* `R1_W1` is non-negative by construction as a minimum of `L2` observation norms under forced `t = 0` thrusts, so its Wilcoxon `p = 1.91e-06` / Holm `1.91e-05` reflect the two-sided test floor on 20 strictly positive values rather than an inferential null rejection.)
>   - **`WORLD-2` (Closed-Loop Foraging Viability at Matched Action Budget):** **`CONFIRMED`** (`R2_W2_vs_Scripted = +0.302671`, `19/0/1`, Holm `adj_p = 1.91e-05`; `R3_W2_vs_ObsReplay = +0.274865`, `20/0/0`, Holm `adj_p = 1.91e-05`).
>   - **`THOUGHT-3` (Non-Abelian `E_-` Counterfactual Branches & Zero Language Channels):** **`CONFIRMED`** (`R4_T3_vs_bwdOFF = +0.308333`, `20/0/0`, Holm `adj_p = 1.91e-05`; `R5_T3_vs_WrongManifold = +0.306250`, `20/0/0`, Holm `adj_p = 1.91e-05`; `language_channel_count == 0` on `20/20` seeds).
>   - **`AGENCY-1` (Feature/Resonance-Gated `Think/Wait` vs `Act` Timing Gate at Matched Rate):** **`CONFIRMED`** (`R6_A1_vs_RandomGate = +0.087659`, `18/0/2`, Holm `adj_p = 5.34e-05`; secondary `vs AlwaysAct = +0.545900`, `20/0/0`, `p = 1.91e-06`; `vs AlwaysWait = +0.156487`, `20/0/0`, `p = 1.91e-06`; `A1_PhysicsGated` coherence streak uses `sensory_phasor_features` rather than oscillator state — see §7.1(4)).
>   - **`AGENCY-2` (Bounded-Resource Novelty-Gated Continual Revaluation Across 4 Regimes):** **`CONFIRMED`** (`R7_A2_vs_AlwaysLearn = +0.904000`, `17/0/3`, Holm `adj_p = 0.0005703`; `R8_A2_vs_FixedReplay = +1.154000`, `18/1/1`, Holm `adj_p = 4.578e-05`; non-degenerate nulls and positive variance verified).
>   - **`AGENCY-3` (Forced-`act`/Timing & Multi-Factor `flip_entity` + Sensory Occlusion Contrasts):** **`CONFIRMED (Locked Rule Met; No Isolated Revaluation Contrast — see §3.3.1 & §7.1(2))`** (`R9_A3_vs_OpenLoop = +0.460844`, `20/0/0`, Holm `adj_p = 1.91e-05`; `R10_A3_vs_ObsReplay = +0.193485`, `19/0/1`, Holm `adj_p = 2.288e-05`; secondary `vs WCZero = +0.191050`, `20/0/0`, `p = 1.91e-06`; `vs EligZero = +0.182350`, `20/0/0`, `p = 1.91e-06`. *Post-hoc audit (`R2-MAJ-1`):* `A3_OpenLoop` and `schedule_matched_posthoc` receive live `w.observe()` with `polarity_flipped=True`, run `revalue_on_polarity_flip` and `observe_consequence` on every tick, and fall back to `org.current_motor_thrust(obs_step)` on `27.650000 / 36.0` (`76.8%`) and `9.658333 / 12.9375` (`74.7%`) post-flip `act` slots respectively; `R9_cost_adjusted = +0.241750` (`20/0/0`, `p = 1.91e-06`) and `R9_schedule_matched_posthoc = +0.114917` (`20/0/0`, `p = 1.91e-06`) do not isolate revaluation alone, and `R10` removes 4 factors simultaneously.)
> - **Cryptographic Lock, Seed Disjointness & Determinism:** Pre-fresh lock `PREREG_LOCK.json` (`locked_at_utc = 2026-11-28T05:07:05Z`, SHA-256 `55f6d16a4b1e4c066d9cb19f0175cf1ab343f330dc83b86a8c0ac5c7eeda5510`, `fresh_files_present_at_lock = []`) remains 9/9 byte-exact with all locked M1 files and dev artifacts. `check_seed_disjointness.py` verified `0` collisions across `4,366` external JSON files and `708` external Python files (`clean = True`). Fresh confirmatory execution finished in `513.2168s` (`2026-11-28T06:00:45Z`) on `workers = 2` with `OMP/OPENBLAS/MKL/NUMBA/VECLIB = 1`. Rest/switch `C1` EP-exclusion invariants and zero bare `assert`s (`ast_count_bare_asserts = 0`) hold on `20/20` fresh seeds; `python3` vs `python3 -O` (`py == pyO`) parity was empirically verified on `seed 3001` (`artifacts/py_pyo_parity.json`, `py_sha256 == pyo_sha256 = ddb1ff7edae0ee1953a9072391067c5b578ab753b56fa7f518ab8849ed6d8f85`, `py_exit = pyO_exit = 0`, plus E2E seeds `24101–24110`) and is structurally guaranteed on `20/20` fresh seeds (`0` bare `assert`s, `0` `__debug__` branches — see §4 scope deviation note).

---

## 1. Unified Substrate, Constructed Readout Nodes, & Non-Abelian Petri-Dish World

One identical physics engine (`d414_amoeba_engine.py`, `d414_world.py`) drives both this headless Stage 2 confirmatory study and the live interactive 3D observatory (`D414ObservatoryAdapter`):

- **Node Bank (`N_TOTAL = 144` nodes: `128` ODE-integrated oscillators at `DT = 0.01`, `TEMP = 0.05`, `10` Euler substeps / macro tick + `16` planner readout nodes):**
  - `0..15` (`N_SENSORY = 16`, integrated): Sensory Stuart-Landau layer (`EXCITABILITY_IO = 1.0`, `CLAMP = 6.0`).
  - `16..31` (`N_MOTOR = 16`, integrated): Motor/mouth Stuart-Landau layer with `K = 4` simplex-equidistant action phase codes in $\{-\pi/2, +\pi/2\}^{4 \times 16}$ projected via `_ACTION_BASIS_C.conj() @ m_state` to continuous 360° pseudopod thrust (`GENERATOR_DIRS`).
  - `32..63` (`N_HIDDEN = 32`, integrated): `16` bistable hidden registers $\times$ `2` units (`EXCITABILITY_HIDDEN = -0.2`, `CUBIC_HIDDEN = 1.0`, `QUINTIC_HIDDEN = 1.0`, `LIT_THRESHOLD = 0.553352`, `LATERAL_STRENGTH = 0.06`, `4` quadrature banks).
  - `64..79` (`D_T2 = 16`, **constructed planner readout nodes**): Non-ODE phasors `x1 + 1j * (0.5 * (x1 - x0) + 0.35 * roll(x1))` computed directly from the live `E_plan` state in `Sp2_ch2` (`2 × 8`, matched to extraspecial $E_-$) or `SO4_ch4` (`4 × 4`, wrong-manifold geometry for $E_-$) over Gray-code $4 \times 4$ spatial cosets.
  - `80..143` (`PM_UNITS = 64`, integrated): Pacemaker cluster producing physical release gate $g_{\text{roll}}(t)$.
- **Coherence-Physics Mechanisms & Analytical/Digital Control Rules:**
  - **Sensory-Onset Pulse & Flux-Gated FHN Homeostat (`d413`):** `onset_mode = 1` (`onset_ema_tau = 0.30`, `onset_edge_thresh = 0.45`, `onset_charge = 20.0`, `onset_decay = 4.5`, `onset_inh_thresh = 0.15`, `onset_strength = 22.0`); `refrac_mode = 6` (`refrac_thresh = 0.58`, `refrac_off_thresh = 0.15`, `refrac_tau_v = 0.05`).
  - **Working-Context & Branch-Commit Latches + Continuous Eligibility (`d413`):** Bistable `wc_mode = 1` and `bc_mode = 1` driving leaky ODE bond eligibility `elig_mode = 1` (`tau_e = 38.0`), gated out during `C1` EP windows.
  - **Centered EP & Action-Conditioned One-Step Predictive Map (`d411_v4`):** `SG4` pre-EP settle-until-quiet + centered $\pm \beta$ Equilibrium Propagation (`ep_nudge = 0.12`, `t_act = 0.50`, `ep_steps = 80`) paired with a one-step predictive map (`M_SR[4, 32, 32]`, `w_R[32]`, $\gamma_{\text{sr}} = 0.95$, $\alpha_{\text{sr},m} = 0.22$, $\alpha_{\text{sr},r} = 0.22$; target `z_prev + gamma_sr * z_cur` without a multi-step TD bootstrap term) and explicit `revalue_on_polarity_flip` / `apply_gated_outcome` update rules for policy-level revaluation upon nutrient$\leftrightarrow$toxin polarity reversals.
  - **Shared-Frame Lie Transport & Bidirectional Projective Planner (`d412`):** `Sp2_ch2` (`V == U`) transport (pre-adapted prior to task episodes via `180` sweeps of equilibrium propagation `adapt_step` with a softmax cross-entropy readout over the `1,024`-pair 1-hop Cayley table, using zero neural-network libraries; `o6`) + annealed mean-field bidirectional $E_{\text{plan}}$ planner (`plan_horizon = 3`, `plan_n_rep = 4`, `plan_n_steps = 400`, `plan_n_polish = 40`, `plan_lam_goal = 2.0`, `act_commit_ticks = 4`) generating feeler trajectories during `Think/Wait` pauses prior to pseudopod `Act` latching.
  - **Slow-Clock `C4` Affinity Monitor:** `c4_tau = 15.0`, `c4_alpha_grow = 1.20`, `c4_gamma_decay = 0.15`, `c4_gamma_prune = 0.80`, `c4_birth_thresh = 0.08`, `c4_prune_thresh = 0.04`, `c4_max_edges = 240` (hard-off during `C1` EP). Under default configuration, `_init_c4_weights` initializes all `240/240` edges in `[0.09, 0.45] >= 0.08`, so topology stays `240/240` over `~120`-tick task/live horizons (`m3`). Note that the 64 inter-register edges (`cid = 1, 3`) have `c_term = 0` (cross-register `body_C` masked out) and anchor phases $\Delta\psi = \pm\pi/2$ ($\cos \approx 0$); if their affinity stays near zero over long runs, a weight starting at `0.15` decays to the `0.04` prune threshold in $\approx \ln(3.75)/0.001 \approx 1,320$ ticks ($\approx 110\text{ s}$ at `12 Hz`). `_c4_g` tracks inter-node affinity without feeding back into `_amoeba_substeps_nb`, `body_C`, or `W_seq_c` (its sole behavioral effect is a `0.12`-weighted `c4_res` bias in `readout_binary_action`, used only in `AGENCY-2`), and role-4 edges touching planner readout nodes `64..79` have `torque == 0.0` identically.
- **Continuous Petri-Dish Metabolic Viability Budget (`d414_world.py`):**
  - `think_wait_cost = 0.0025` per tick (`mode == "think"`), `act_thrust_cost = 0.0120` per tick (`mode == "act"`), `nutrient_gain = +0.28`, `goal_gain = +0.40`, `toxin_penalty = -0.35`, initial viability `1.0`, dish radius `0.96`.
  - **Live Observatory Manifold Isolation (`MAJ-4`, `o1`, `o2`):** In the live interactive observatory (`D414ObservatoryAdapter`), `PetriDishWorld.cfg.manifold_mode` remains fixed at `"matched"` at all times so `Swap Manifold` isolates the organism's internal `Sp(2)` vs `SO(4)` Lie transport without triggering `PetriDishWorld.apply_action`'s scripted `delta_hol = 0.55 + 0.12 * curv` world rotation; `telemetry["holonomy_mismatch_rad"]` reports the Fisher-Rao distance ($2\arccos(\text{Bhattacharyya coefficient})$) between one-step decoded `Sp(2)` vs `SO(4)` probability distributions (forced `0.0` in `matched` mode), and `telemetry["coherence"]` reports the composite metric `0.55 * max(mouth_probs) + 0.45 * min(1.0, pm_r)` (see §7.1(7)).

---

## 2. Preregistered Primary Contrasts (`m = 10`, $\alpha = 0.05$, `n = 20` Fresh Seeds `3001–3020`)

All summary statistics below are computed directly from `artifacts/confirmatory_results.json` using the locked `d414_tasks.py` nonparametric pipeline (`exact_wilcoxon_signed_rank_p` with `1e-12` tie rounding and zero-difference exclusion, step-down Holm-Bonferroni across `m = 10` primary contrasts, exact two-sided binomial sign test, exact $2^{20} = 1,048,576$ sign-flip mean-difference permutation test, Student-$t$ 95% CI with `df = 19`, deterministic percentile bootstrap 95% CI with `B = 20,000` at seed `20261127`, and Leave-One-Seed-Out robustness).

> **Important Statistical Framing Notes:**
> 1. **`WORLD-1` (`R1_W1`) is a Deterministic Integration / Sanity Gate (`MAJ-3`), not an inferential hypothesis test:** `R1_W1` is non-negative by construction (`min` of Euclidean observation norms across forced `t = 0` thrust differences), so any 20 strictly positive values deterministically yield the two-sided Wilcoxon floor `2/2^20 = 1.91e-06` (`Holm = 1.91e-05`). Its substantive gate is the preregistered threshold `min_seed_bundle_diff >= 0.05` (observed `0.833725`).
> 2. **`all_directional_ok = False` (`OBS-7`):** In `confirmatory_results.json`, `all_directional_ok` requires `wins == 20` on all 10 contrasts and is `False` because 5 contrasts had 1–3 non-winning seeds (`R2`: `19/0/1`; `R6`: `18/0/2`; `R7`: `17/0/3`; `R8`: `18/1/1`; `R10`: `19/0/1`), while `direction_matched == True` and `loo_all_same_direction == True` hold on `10/10` contrasts.
> 3. **`AGENCY-3` (`R9_A3_vs_OpenLoop`, `R10_A3_vs_ObsReplay`) Confound & Multi-Factor Scope (`R2-MAJ-1`):** `A3_OpenLoop` receives live `w.observe()` (`polarity_flipped=True`), runs `revalue_on_polarity_flip` and `observe_consequence` on every tick, and falls back to `org.current_motor_thrust(obs_step)` on `27.650000 / 36.0` (`76.8%`) post-flip slots (see §3.3.1), so `R9` is primarily a forced-`act`/timing contrast rather than a revaluation test; `R10` removes 4 mechanisms simultaneously; and **no single `AGENCY-3` contrast isolates revaluation alone** (see §7.1(2)).

| Contrast ID | Rung | Mean Diff ± SD | Student-$t$ 95% CI | Bootstrap 95% CI | Median `[Min, Max]` | `W/T/L` | Exact DP Wilc `p` | Holm `adj_p` (Rank / Thresh) | Sign `p` | $2^{20}$ Perm `p` | LOO Mean `[Min, Max]` | Status |
|---|---|---:|---|---|---|---:|---:|---:|---:|---:|---|:---:|
| `R1_W1` *(integration gate; non-negative by construction)* | `WORLD-1` | `+1.763422 ± 0.973035` | `[+1.308028, +2.218817]` | `[+1.423807, +2.232438]` | `+1.680304` `[+0.833725, +5.456102]` | `20/0/0` | *(floor `1.91e-06`)* | *(floor `1.91e-05`, `1/0.00500`)* | *(floor `1.91e-06`)* | *(floor `1.91e-06`)* | `[+1.569071, +1.812354]` | **GATE PASS (`>=0.05`)** |
| `R2_W2_vs_Scripted` | `WORLD-2` | `+0.302671 ± 0.130295` | `[+0.241691, +0.363651]` | `[+0.246683, +0.356783]` | `+0.317000` `[-0.005667, +0.565250]` | `19/0/1` | `3.81e-06` | `1.91e-05` (`6 / 0.01000`) | `4.005e-05` | `3.81e-06` | `[+0.288851, +0.318899]` | **SIG (+)** |
| `R3_W2_vs_ObsReplay` | `WORLD-2` | `+0.274865 ± 0.111989` | `[+0.222452, +0.327277]` | `[+0.228302, +0.323983]` | `+0.283208` `[+0.049833, +0.577042]` | `20/0/0` | `1.91e-06` | `1.91e-05` (`2 / 0.00556`) | `1.91e-06` | `1.91e-06` | `[+0.258961, +0.286708]` | **SIG (+)** |
| `R4_T3_vs_bwdOFF` | `THOUGHT-3` | `+0.308333 ± 0.065394` | `[+0.277728, +0.338938]` | `[+0.279167, +0.335417]` | `+0.333333` `[+0.208333, +0.416667]` | `20/0/0` | `1.91e-06` | `1.91e-05` (`3 / 0.00625`) | `1.91e-06` | `1.91e-06` | `[+0.302632, +0.313596]` | **SIG (+)** |
| `R5_T3_vs_WrongManifold` | `THOUGHT-3` | `+0.306250 ± 0.096801` | `[+0.260946, +0.351554]` | `[+0.264583, +0.347917]` | `+0.291667` `[+0.166667, +0.500000]` | `20/0/0` | `1.91e-06` | `1.91e-05` (`4 / 0.00714`) | `1.91e-06` | `1.91e-06` | `[+0.296053, +0.313596]` | **SIG (+)** |
| `R6_A1_vs_RandomGate` | `AGENCY-1` | `+0.087659 ± 0.071241` | `[+0.054318, +0.121001]` | `[+0.058459, +0.119214]` | `+0.067828` `[-0.035563, +0.241750]` | `18/0/2` | `2.67e-05` | `5.34e-05` (`9 / 0.02500`) | `0.00040245` | `1.907e-05` | `[+0.079549, +0.094145]` | **SIG (+)** |
| `R7_A2_vs_AlwaysLearn` | `AGENCY-2` | `+0.904000 ± 0.896134` | `[+0.484596, +1.323404]` | `[+0.501000, +1.255000]` | `+1.500000` `[-1.500000, +2.020000]` | `17/0/3` | `0.0005703` | `0.0005703` (`10 / 0.05000`) | `0.00257683` | `0.00058556` | `[+0.845263, +1.030526]` | **SIG (+)** |
| `R8_A2_vs_FixedReplay` | `AGENCY-2` | `+1.154000 ± 0.708151` | `[+0.822575, +1.485425]` | `[+0.832000, +1.452000]` | `+1.020000` `[-0.500000, +2.000000]` | `18/1/1` | `1.526e-05` | `4.578e-05` (`8 / 0.01667`) | `7.629e-05` | `1.526e-05` | `[+1.109474, +1.241053]` | **SIG (+)** |
| `R9_A3_vs_OpenLoop` *(forced-act/timing confounded; 76.8% live fallback, see §3.3.1)* | `AGENCY-3` | `+0.460844 ± 0.080399` | `[+0.423216, +0.498472]` | `[+0.427095, +0.495092]` | `+0.458250` `[+0.316333, +0.621500]` | `20/0/0` | `1.91e-06` | `1.91e-05` (`5 / 0.00833`) | `1.91e-06` | `1.91e-06` | `[+0.452388, +0.468450]` | **SIG (+, confounded)** |
| `R10_A3_vs_ObsReplay` *(4-factor null: yoked obs + flip=False + elig=0 + no cons)* | `AGENCY-3` | `+0.193485 ± 0.104303` | `[+0.144670, +0.242301]` | `[+0.148101, +0.236813]` | `+0.198979` `[-0.035292, +0.333083]` | `19/0/1` | `5.72e-06` | `2.288e-05` (`7 / 0.01250`) | `4.005e-05` | `5.72e-06` | `[+0.186138, +0.205526]` | **SIG (+, 4-factor null)** |

Across `R2..R10`, all 9 behavioral/planning contrasts achieve `100%` LOO directional stability (`loo_all_same_direction == True`) and reject the null under Holm-Bonferroni (`max holm_adj_p = 0.0005703 << 0.05`), exact binomial sign test (`max sign_p = 0.00257683`), and exact $2^{20}$ sign-flip permutation (`max perm_p = 0.00058556`), subject to the `R2-MAJ-1`/`m3`–`m6` mechanism-scope disclosures below.

### 2.1 Per-Rung Compound Preregistered Verdict Rules (`PREREG_LOCK.json`)

| Rung | Preregistered Compound Rule (`PREREG_LOCK.json`) | Measured Fresh Verification (`n = 20`) | Verdict / Interpretation |
|---|---|---|---|
| `WORLD-1` | `min_seed_bundle_diff >= 0.05` on `20/20` seeds AND `R1_W1` Holm `p < 0.05 (+)` | Min across 20 seeds = `0.833725 >= 0.05` (`20/20`); `R1_W1` floor Holm `1.91e-05` | **CONFIRMED (Integration / Sanity Gate)** |
| `WORLD-2` | BOTH `R2_W2_vs_Scripted` AND `R3_W2_vs_ObsReplay` Holm `p < 0.05 (+)` | `R2` Holm `p = 1.91e-05`; `R3` Holm `p = 1.91e-05` | **CONFIRMED** |
| `THOUGHT-3` | BOTH `R4_T3_vs_bwdOFF` AND `R5_T3_vs_WrongManifold` Holm `p < 0.05 (+)` AND `language_channel_count == 0` on `20/20` | `R4` Holm `p = 1.91e-05`; `R5` Holm `p = 1.91e-05`; `max_language_channel_count = 0` | **CONFIRMED** |
| `AGENCY-1` | `R6_A1_vs_RandomGate` Holm `p < 0.05 (+)` AND positive mean diff vs `AlwaysAct` & `AlwaysWait` | `R6` Holm `p = 5.34e-05`; `vs AlwaysAct = +0.545900`; `vs AlwaysWait = +0.156487` | **CONFIRMED** |
| `AGENCY-2` | BOTH `R7_A2_vs_AlwaysLearn` AND `R8_A2_vs_FixedReplay` Holm `p < 0.05 (+)` (plus non-degenerate nulls) | `R7` Holm `p = 0.0005703`; `R8` Holm `p = 4.578e-05`; `distinct_null_pairs = 7`, `sd > 0` | **CONFIRMED** |
| `AGENCY-3` | BOTH `R9_A3_vs_OpenLoop` AND `R10_A3_vs_ObsReplay` Holm `p < 0.05 (+)` AND positive mean diff vs `WCZero` & `EligZero` | `R9` Holm `p = 1.91e-05`; `R10` Holm `p = 2.288e-05`; `vs WCZero = +0.191050`; `vs EligZero = +0.182350` *(see §3.3.1 & §7.1(2))* | **CONFIRMED (Locked Rule Met; No Isolated Revaluation Contrast)** |

---

## 3. Rung-by-Rung Arm Breakdown & Secondary Diagnostics (`3001–3020`, `n = 20`)

### 3.1 `WORLD-1` (Integration Gate) & `WORLD-2`: Physical Action-Observation Loop & Closed-Loop Foraging

- **`WORLD-1` (16 episodes/seed, `T = 12` ticks, forced `t = 0` thrust `GENERATOR_DIRS[a0]` vs `(a0+1)%4` vs `[0,0]`):**
  - `mean_perm_diff` ($\pi(a_0) = (a_0+1) \bmod 4$): `18.467423 ± 2.292149` (range `[13.408433, 23.421936]`).
  - `mean_open_diff` (zero thrust open-loop): `15.695234 ± 3.319693` (range `[10.355173, 21.684647]`).
  - `min_seed_bundle_diff` ($\min(\Delta_{\text{perm}}, \Delta_{\text{open}})$ across 16 episodes): `1.763422 ± 0.973035` (minimum across all 20 seeds = `0.833725 >= 0.05`).
  - `mean_bundle_diff`: `34.162657 ± 5.310794`.
- **`WORLD-2` (12 episodes/seed, `T = 80` ticks, mid-episode `move_goal` at `t = 24`, exact matched `act_schedule`):**
  - `W2_ClosedLoop` (`intact_viability`): `0.854485 ± 0.118550` (min `0.626792`, max `1.123833`; `mean_act_ticks = 22.287500 ± 0.704764`).
  - `W2_ScriptedPolicy` (`scripted_viability`, rotating sweep with exact matched `act_schedule`): `0.551815 ± 0.082586` (`R2_W2_vs_Scripted = +0.302671`, `19/0/1`, seed `3006` `-0.005667`).
  - `W2_ObsReplay` (`obs_replay_viability`, decoupled stream from a different world seed + exact matched `act_schedule`): `0.579621 ± 0.054570` (`R3_W2_vs_ObsReplay = +0.274865`, `20/0/0`).

### 3.2 `THOUGHT-3`: Non-Abelian `E_-` Counterfactual Planning & Zero Language Channels

Evaluated on `24` non-abelian $E_-$ queries per seed ($d \in \{2, 3, 4\}$, $8$ queries/depth) via `_nb_resonance_plan_batch` with integer group-element indices (`verify_non_linguistic_invariant` audited on `PetriDishWorld(seed).observe()`). Note that `T3_bwdOFF` disables intermediate backward coupling ($t < d$) while retaining the terminal goal pull ($\lambda_{\text{goal}} U_{\text{goal}}$ at $t = d$).

| Arm (`THOUGHT-3`, `n = 20`) | Accuracy (`Mean ± SD`) | Range `[Min, Max]` | Intact minus Arm (`Mean ± SD`) | `W/T/L` | Exact DP Wilc `p` |
|---|---:|---|---:|---:|---:|
| `T3_Intact_Eplan` (`Sp2_ch2`, `bwd_on=True`) | `0.981250 ± 0.034399` | `[0.875000, 1.000000]` | — | — | — |
| `T3_bwdOFF` (`bwd_on=False`, terminal goal pull retained) | `0.672917 ± 0.067963` | `[0.583333, 0.791667]` | `+0.308333 ± 0.065394` (`R4`) | `20/0/0` | `1.91e-06` |
| `T3_WrongManifold` (`SO4_ch4`) | `0.675000 ± 0.092283` | `[0.500000, 0.833333]` | `+0.306250 ± 0.096801` (`R5`) | `20/0/0` | `1.91e-06` |
| `T3_SinglePath` (1-hop greedy, no branching) | `0.281250 ± 0.120060` | `[0.041667, 0.500000]` | `+0.700000 ± 0.106100` | `20/0/0` | `1.91e-06` |
| `T3_goalOFF` ($\lambda_{\text{goal}} = 0$) | `0.095833 ± 0.050762` | `[0.000000, 0.166667]` | `+0.885417 ± 0.067423` | `20/0/0` | `1.91e-06` |

All `20/20` seeds verified `ablation_class = "nonlanguage"` and `language_channel_count = 0` identically.

### 3.3 `AGENCY-1`, `AGENCY-2`, & `AGENCY-3`: Timing, Bounded Continual Revaluation, & Multi-Factor Flip Contrasts

| Rung & Arm (`n = 20`) | Metric (`Mean ± SD`) | Range `[Min, Max]` | Intact minus Arm (`Mean ± SD`) | `W/T/L` | Exact DP Wilc `p` |
|---|---|---:|---|---:|---:|
| `AGENCY-1`: `A1_PhysicsGated` *(feature coherence streak + `E_plan`/onset gates; `act_rate = 0.2359 ± 0.0069`)* | `1.036488 ± 0.059695` | `[0.960063, 1.189156]` | — | — | — |
| `AGENCY-1`: `A1_RandomGate` (rate-matched Bernoulli) | `0.948828 ± 0.048049` | `[0.867719, 1.042969]` | `+0.087659 ± 0.071241` (`R6`) | `18/0/2` | `2.67e-05` |
| `AGENCY-1`: `A1_AlwaysWait` (0% act) | `0.880000 ± 0.000000` | `[0.880000, 0.880000]` | `+0.156487 ± 0.059695` | `20/0/0` | `1.91e-06` |
| `AGENCY-1`: `A1_AlwaysAct` (100% act) | `0.490587 ± 0.062669` | `[0.363250, 0.607000]` | `+0.545900 ± 0.089631` | `20/0/0` | `1.91e-06` |
| `AGENCY-2`: `A2_NoveltyGated` (viability / post-shift acc) | `3.799000 ± 0.832105` / `0.696429` | `[1.5200, 4.5400]` | — | — | — |
| `AGENCY-2`: `A2_AlwaysLearn` (budget `B=10` exhausted early) | `2.895000 ± 0.358175` / `0.567857` | `[1.5200, 3.0200]` | `+0.904000 ± 0.896134` (`R7`) | `17/0/3` | `0.0005703` |
| `AGENCY-2`: `A2_FixedReplay` (fixed cadence, matched `B=10`) | `2.645000 ± 0.425348` / `0.628571` | `[1.5200, 3.0200]` | `+1.154000 ± 0.708151` (`R8`) | `18/1/1` | `1.526e-05` |
| `AGENCY-3`: `A3_SignaledClosedLoop` (`intact` closed-loop arm) | `0.839121 ± 0.038921` | `[0.776500, 0.915625]` | — | — | — |
| `AGENCY-3`: `A3_ObsReplay` (yoked obs, `polarity_flipped=False`, `elig_zero`, no `observe_consequence`) | `0.645635 ± 0.075816` | `[0.522417, 0.815250]` | `+0.193485 ± 0.104303` (`R10`) | `19/0/1` | `5.72e-06` |
| `AGENCY-3`: `A3_WCZero` (`wc=0` intervention; 10-step `w_r` flip update & `M_sr`/`w_r` learning remain active) | `0.648071 ± 0.065761` | `[0.507542, 0.753833]` | `+0.191050 ± 0.080097` | `20/0/0` | `1.91e-06` |
| `AGENCY-3`: `A3_EligZero` (`elig_zero` intervention; 10-step `w_r` flip update & `M_sr`/`w_r` learning remain active; see §7.1(6)) | `0.656771 ± 0.058880` | `[0.505167, 0.775417]` | `+0.182350 ± 0.070413` | `20/0/0` | `1.91e-06` |
| `AGENCY-3`: `A3_OpenLoop` (forced `act` on all `36` post-flip ticks; live `w.observe()` with `polarity_flipped=True`; `27.65` fallback live motor ticks vs `8.35` scripted pre-flip ticks) | `0.378277 ± 0.067459` | `[0.246667, 0.494333]` | `+0.460844 ± 0.080399` (`R9`) | `20/0/0` | `1.91e-06` |

- **`AGENCY-2` Post-Shift Accuracy & Non-Degeneracy Audit (`o10`):** The per-seed post-shift accuracies (`novelty_post_shift_acc = 0.696429 ± 0.095199`, `always_post_shift_acc = 0.567857 ± 0.015972`, `fixed_post_shift_acc = 0.628571 ± 0.037368`) are stored in `confirmatory_results.json["per_seed"][i]["AGENCY-2"]`. Applying `d414_tasks.summarize_paired_diffs` to those `per_seed` fields in a secondary post-hoc calculation (not stored in `confirmatory_results.json["summary"]`) yields `novelty_post_shift_acc` outperforming `always_post_shift_acc` (diff `+0.128571`, `17/1/2`, Wilcoxon `p = 0.00011063`) and `fixed_post_shift_acc` (diff `+0.067857`, `13/5/2`, Wilcoxon `p = 0.00177002`). Null distinct-value counts across `20` seeds: `always_learn_distinct_count = 3`, `fixed_replay_distinct_count = 4`, `null_pair_distinct_count = 7` (`agency2_nondegenerate_nulls = True`, `agency2_r7_sd_positive = True`; `A2_AlwaysLearn` scores `3.02` on `17/20` seeds). Note that the explanation for the `3` losing seeds (`3002`, `3013`, `3018`) in §5 is a post-hoc observation rather than a preregistered hypothesis test.

#### 3.3.1 Post-Hoc `AGENCY-3` Action-Budget, Fallback-Tick, & Cost-Adjusted Audit (`R2-MAJ-1` — Non-Preregistered Secondary Diagnostic)

In locked `d414_tasks.py:616-655`, `eval_agency_3`'s `open_loop` arm is **not** running an isolated pre-flip script:
1. For `t >= t_flip (20)`, `open_loop` still observes the live `w.observe()` with `polarity_flipped=True`, so its organism executes `revalue_on_polarity_flip` on `t = 20` and receives `observe_consequence` on every tick.
2. `open_loop` unconditionally forces `dec["mode"] = "act"` on all `36` post-flip ticks (`36 * 0.0120 = 0.4320` post-flip `act` cost), incurring an extra `+0.219094` total metabolic cost per episode vs `intact` (`12.9375` post-flip `act` ticks + `23.0625` `think` ticks at `0.0025`/tick).
3. `pre_flip_dirs` stores all `20` pre-flip `thrust_vec` values, of which an average of `15.695833` are pre-flip `think` ticks with `[0.0, 0.0]` thrust (`mean_pre_flip_act_ticks = 4.304167`). Whenever `pre_flip_dirs[(t - t_flip) % 20]` has norm `< 1e-6`, `open_loop` falls back to `org.current_motor_thrust(obs_step)` — i.e., **the live, revalued organism's own motor output**. Across `20` seeds (`240` episodes), `27.650000` of `36.0` post-flip ticks (`76.8%`) use this live revalued fallback, while only `8.350000` (`23.2%`) use non-zero pre-flip `thrust_vec` values.
4. `schedule_matched_posthoc` shares the exact same observation/revaluation loop (`w.observe()` with `polarity_flipped=True`, `observe_consequence`) and fallback rule on `intact`'s `act` schedule: `9.658333` of `12.937500` post-flip `act` ticks (`74.7%`) fall back to `org.current_motor_thrust(obs_step)`, while only `3.279167` (`25.3%`) use non-zero pre-flip `thrust_vec` values.

To quantify both the metabolic cost gap and the exact fallback-vs-scripted tick breakdown without mutating locked M1 code or re-running `3001–3020` with a modified null, `posthoc_agency3_audit.py` replays `eval_agency_3` identically on `FRESH_SEEDS = 3001..3020` (verifying `max_confirmatory_viability_abs_diff = 0.0 <= 1e-12` across all 20 seeds and 5 preregistered arms, `py == pyO` byte-identical) and logs all counts in `artifacts/posthoc_agency3_audit.json`:

| `AGENCY-3` Arm (`n = 20`, 12 eps/seed, `t_ep = 56`, `t_flip = 20`) | Pre-Flip `act` Ticks | Post-Flip `act` Ticks | Post-Flip Fallback Ticks | Post-Flip Scripted Ticks | Mean `think_cost` | Mean `act_cost` | Mean Total Cost | `0`-Viab Eps (of 240) | Raw Viability (`Mean ± SD`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `intact` (`A3_SignaledClosedLoop`) | `4.304167` | `12.937500` | `0.000000` | `0.000000` | `0.096896` | `0.206900` | `0.303796` | `0` | `0.839121 ± 0.038921` |
| `open_loop` (preregistered `A3_OpenLoop`) | `4.304167` | `36.000000` | `27.650000` | `8.350000` | `0.039240` | `0.483650` | `0.522890` | `1` | `0.378277 ± 0.067459` |
| `obs_replay` (`A3_ObsReplay`) | `4.304167` | `16.883333` | `0.000000` | `0.000000` | `0.087031` | `0.254250` | `0.341281` | `0` | `0.645635 ± 0.075816` |
| `wc_zero` (`A3_WCZero`) | `4.304167` | `10.504167` | `0.000000` | `0.000000` | `0.102979` | `0.177700` | `0.280679` | `0` | `0.648071 ± 0.065761` |
| `elig_zero` (`A3_EligZero`) | `4.304167` | `10.487500` | `0.000000` | `0.000000` | `0.103021` | `0.177500` | `0.280521` | `0` | `0.656771 ± 0.058880` |
| `schedule_matched_posthoc` *(non-preregistered auxiliary arm)* | `4.304167` | `12.937500` | `9.658333` | `3.279167` | `0.096896` | `0.206900` | `0.303796` | `0` | `0.724204 ± 0.048333` |

- **Post-Hoc Cost-Equalized R9 (`R9_cost_adjusted = v_intact - (v_open_loop + (cost_open_loop - cost_intact))`):** Mean `+0.241750 ± 0.077116`, Student-$t$ 95% CI `[+0.205659, +0.277841]`, Bootstrap 95% CI `[+0.209500, +0.274833]`, Median `+0.240833` `[+0.104167, +0.396667]`, `W/T/L = 20/0/0`, Exact DP Wilcoxon `p = 1.91e-06` (LOO `[+0.233596, +0.248991]`). *Conservative floor note (`o3`):* one `open_loop` episode (seed `3006`) reached the `0.0` viability floor while metabolic `act` costs continued accruing in `cost_open_loop`, making `cost_gap` slightly larger than the unfloored viability loss and leaning `R9_cost_adjusted` slightly conservative.
- **Post-Hoc Schedule-Matched Replay (`R9_schedule_matched_posthoc = v_intact - v_schedule_matched_posthoc`):** Matches `intact`'s `dec["mode"]` tick-by-tick post-flip (`max_schedule_matched_cost_diff = 0.0`): Mean `+0.114917 ± 0.046091`, Student-$t$ 95% CI `[+0.093345, +0.136488]`, Bootstrap 95% CI `[+0.095958, +0.135042]`, Median `+0.099167` `[+0.046667, +0.215833]`, `W/T/L = 20/0/0`, Exact DP Wilcoxon `p = 1.91e-06` (LOO `[+0.109605, +0.118509]`). This isolates two effects combined: replacing the minority (`3.279167`) non-zero pre-flip moves (`pre_flip_dirs[slot]`) and imposing `intact`'s mode schedule (while leaving the live revalued organism's `current_motor_thrust` on `9.658333` fallback ticks).
- **Interpretation & Scope Boundary (`R2-MAJ-1`):** `R9` is primarily a forced-`act`/timing contrast and provides no evidence for revaluation; `R9_schedule_matched_posthoc` isolates replacing the minority non-zero pre-flip moves + imposing `intact`'s schedule; `WCZero` and `EligZero` still run the 10-step `w_r` flip update; `R10` (`A3_ObsReplay`) removes 4 things at once; and therefore **no single `AGENCY-3` contrast isolates revaluation alone**. Isolating a pure signal-off null (real observations without `polarity_flipped`) or a pure pre-flip-script null requires a future preregistered run on new disjoint seeds (never re-running `3001–3020` with a modified null).

---

## 4. Deterministic Invariant Gates & `python3 == python3 -O` Parity

| Deterministic Gate (`PREREG_LOCK.json`) | Criterion | Observed Fresh Confirmatory (`n = 20`) | Status & Scope |
|---|---|---|---|
| Zero bare `assert`s (`ast.Assert`) across package `.py` files | `0` | `0` (`ast_count_bare_asserts = 0`) | **PASS** |
| `C1` EP exclusion: `max_refrac_inh_during_ep` (rest + 30-tick $\pi$ switch) | `0.0` | `0.0` (`20/20` seeds) | **PASS** *(genuine measurement)* |
| `C1` EP exclusion: `max_onset_pulse_during_ep` (rest + 30-tick $\pi$ switch) | `0.0` | `0.0` (`20/20` seeds) | **PASS** *(genuine measurement)* |
| `C1` EP exclusion: `max_gate_during_ep` (`C2` `eff_seq_scale` during EP) | `0.0` | `0.0` (`20/20` seeds) | **PASS** *(hard-set `0.0` during EP; `g_roll` continues stepping)* |
| `C1` EP exclusion: `max_c4_delta_during_ep` (`C4` adaptation during EP) | `0.0` | `0.0` (`20/20` seeds) | **PASS** *(literal `0.0` by construction)* |
| Active vs. frozen homeostat invariance: `max_ep_grad_rel_err` | `<= 1e-12` | `0.0` (`20/20` seeds) | **PASS** *(checks active vs frozen homeostat equality, not finite-diff EP)* |
| Manifold hermiticity / skew error: `max_hermiticity_error` | `<= 1e-12` | `0.0` (`20/20` seeds) | **PASS** *(enforced via `0.5*(C + C^H)`)* |
| `THOUGHT-3` non-linguistic invariant: `language_channel_count` | `0` | `0` (`20/20` seeds) | **PASS** *(audits `PetriDishWorld(seed).observe()`; see §7.1)* |
| `python3` (`optimize=0`) vs `python3 -O` (`optimize=1`) parity (`m6`) | `identical == True` (preregistered `20/20` wording) | Empirically verified on `seed 3001` (`sha256 = ddb1ff7edae0ee1953a9072391067c5b578ab753b56fa7f518ab8849ed6d8f85`) + E2E `24101–24110`; structural `20/20` guarantee (`0` bare `assert`s, `0` `__debug__`) | **PASS (Scope Deviation vs PREREG §4)** *(empirical `n=1` + E2E `10` seeds vs `PREREGISTRATION.md §4`'s `20/20` wording; see §7.1(7))* |

---

## 5. Dev Calibration (`14101–14105`, `n = 5`) vs Fresh Confirmatory (`3001–3020`, `n = 20`)

| Contrast / Metric | Dev Mean (`n = 5`, `14101–14105`) | Dev `W/T/L` | Fresh Mean (`n = 20`, `3001–3020`) | Fresh `W/T/L` | Fresh Holm `adj_p` |
|---|---:|---:|---:|---:|---:|
| `R1_W1` (`min_seed_bundle_diff`, sanity gate) | `1.296321` (min `1.084605`) | `5/0/0` | `1.763422` (min `0.833725`) | `20/0/0` | *(floor `1.91e-05`)* |
| `R2_W2_vs_Scripted` | `+0.221892` | `5/0/0` | `+0.302671` | `19/0/1` | `1.91e-05` |
| `R3_W2_vs_ObsReplay` | `+0.246883` | `5/0/0` | `+0.274865` | `20/0/0` | `1.91e-05` |
| `R4_T3_vs_bwdOFF` | `+0.358333` | `5/0/0` | `+0.308333` | `20/0/0` | `1.91e-05` |
| `R5_T3_vs_WrongManifold` | `+0.350000` | `5/0/0` | `+0.306250` | `20/0/0` | `1.91e-05` |
| `R6_A1_vs_RandomGate` | `+0.151312` | `5/0/0` | `+0.087659` | `18/0/2` | `5.34e-05` |
| `R7_A2_vs_AlwaysLearn` | `+1.508000` | `5/0/0` | `+0.904000` | `17/0/3` | `0.0005703` |
| `R8_A2_vs_FixedReplay` | `+1.408000` | `5/0/0` | `+1.154000` | `18/1/1` | `4.578e-05` |
| `R9_A3_vs_OpenLoop` *(see §3.3.1)* | `+0.473742` | `5/0/0` | `+0.460844` | `20/0/0` | `1.91e-05` |
| `R10_A3_vs_ObsReplay` | `+0.232417` | `5/0/0` | `+0.193485` | `19/0/1` | `2.288e-05` |

Fresh confirmatory effects closely tracked dev calibration across `WORLD-1..2`, `THOUGHT-3`, and `AGENCY-3`, while `AGENCY-1` and `AGENCY-2` showed natural finite-sample shrinkage on the larger `n = 20` cohort (`R6` `+0.151 -> +0.088`; `R7` `+1.508 -> +0.904`, including `3` losing seeds `3002, 3013, 3018` against `AlwaysLearn`).

---

## 6. Complete Per-Seed Confirmatory Breakdown (`3001–3020`, `n = 20` Fresh Seeds)

### 6.1 Per-Seed Arm Outcomes & `C1` Rest/Switch Gate (`c1_invariants.ep_invariant_ok`)

| Seed | `W1` `min_diff` | `W2` (`Int / Scr / Rep`) | `T3` (`Int / bwdOFF / WrongMan`) | `A1` (`Gated / RandGate`) | `A2` (`Nov / Always / Fixed`) | `A3` (`Int / Open / Rep / WC0 / Elig0`) | `C1` |
|---:|---:|---|---|---|---|---|---:|
| `3001` | `1.9780` | `0.8039` / `0.5659` / `0.6077` | `1.0000` / `0.5833` / `0.7917` | `0.9758` / `0.9439` | `3.5200` / `3.0200` / `3.0200` | `0.7895` / `0.4110` / `0.6832` / `0.6100` / `0.5863` | `PASS` |
| `3002` | `1.4963` | `0.8092` / `0.4051` / `0.6045` | `1.0000` / `0.6667` / `0.7083` | `1.0513` / `0.9952` | `2.5600` / `3.0200` / `1.5200` | `0.8175` / `0.3425` / `0.6722` / `0.5953` / `0.5984` | `PASS` |
| `3003` | `0.8898` | `0.8435` / `0.5217` / `0.5893` | `1.0000` / `0.6250` / `0.5833` | `0.9601` / `0.8965` | `4.0200` / `3.0200` / `3.0200` | `0.7962` / `0.4798` / `0.7621` / `0.6308` / `0.6308` | `PASS` |
| `3004` | `2.2071` | `0.7594` / `0.4835` / `0.4810` | `1.0000` / `0.7500` / `0.7917` | `1.0089` / `0.9449` | `4.5200` / `3.0200` / `2.5200` | `0.7868` / `0.3908` / `0.6465` / `0.7460` / `0.7754` | `PASS` |
| `3005` | `0.8337` | `0.9790` / `0.4789` / `0.5783` | `1.0000` / `0.6667` / `0.6250` | `1.0353` / `1.0009` | `4.5200` / `3.0200` / `3.0200` | `0.8555` / `0.3310` / `0.5224` / `0.7139` / `0.6806` | `PASS` |
| `3006` | `1.3042` | `0.6410` / `0.6467` / `0.5467` | `1.0000` / `0.6667` / `0.7083` | `0.9897` / `0.9158` | `3.5200` / `3.0200` / `2.5200` | `0.8088` / `0.3827` / `0.6855` / `0.7538` / `0.6890` | `PASS` |
| `3007` | `2.0656` | `0.8403` / `0.5468` / `0.5891` | `1.0000` / `0.6250` / `0.6250` | `1.0755` / `0.9038` | `4.0200` / `2.5200` / `2.0200` | `0.8618` / `0.4258` / `0.6482` / `0.6397` / `0.6699` | `PASS` |
| `3008` | `1.6765` | `0.9448` / `0.4745` / `0.6182` | `1.0000` / `0.5833` / `0.5000` | `1.0074` / `1.0430` | `4.5200` / `3.0200` / `2.5200` | `0.8626` / `0.3383` / `0.6948` / `0.7460` / `0.7445` | `PASS` |
| `3009` | `2.1290` | `0.8107` / `0.4985` / `0.5730` | `1.0000` / `0.6667` / `0.5833` | `1.0645` / `1.0136` | `3.5200` / `3.0200` / `3.0200` | `0.7765` / `0.3060` / `0.6955` / `0.6746` / `0.6453` | `PASS` |
| `3010` | `5.4561` | `1.0323` / `0.6785` / `0.6427` | `0.9583` / `0.6250` / `0.6667` | `0.9715` / `0.9441` | `4.5200` / `3.0200` / `3.0200` | `0.8579` / `0.3512` / `0.5562` / `0.7010` / `0.7336` | `PASS` |
| `3011` | `1.1096` | `1.1238` / `0.5586` / `0.5468` | `0.9167` / `0.5833` / `0.7500` | `1.0768` / `0.8677` | `4.5400` / `3.0200` / `3.0200` | `0.8345` / `0.3562` / `0.7156` / `0.7094` / `0.6777` | `PASS` |
| `3012` | `1.2356` | `0.6268` / `0.4470` / `0.5770` | `1.0000` / `0.7500` / `0.8333` | `0.9758` / `0.9880` | `3.5400` / `1.5200` / `3.0200` | `0.8733` / `0.4943` / `0.6293` / `0.6042` / `0.6675` | `PASS` |
| `3013` | `1.7136` | `0.8943` / `0.5599` / `0.6897` | `1.0000` / `0.7083` / `0.5417` | `1.0247` / `0.9561` | `2.5200` / `3.0200` / `2.5200` | `0.7800` / `0.4370` / `0.8153` / `0.6020` / `0.6703` | `PASS` |
| `3014` | `1.6841` | `0.7836` / `0.4445` / `0.5919` | `1.0000` / `0.7917` / `0.6667` | `1.0295` / `0.9111` | `4.5200` / `3.0200` / `2.5200` | `0.8353` / `0.3893` / `0.6484` / `0.5727` / `0.6435` | `PASS` |
| `3015` | `2.1361` | `0.8136` / `0.6585` / `0.5060` | `0.9583` / `0.5833` / `0.5833` | `1.1892` / `0.9474` | `4.0200` / `2.5200` / `3.0200` | `0.8682` / `0.4725` / `0.6571` / `0.6814` / `0.6465` | `PASS` |
| `3016` | `1.9940` | `0.8991` / `0.6441` / `0.6110` | `1.0000` / `0.7500` / `0.7500` | `1.1475` / `1.0217` | `4.5200` / `3.0200` / `2.5200` | `0.8480` / `0.2700` / `0.5609` / `0.5075` / `0.5052` | `PASS` |
| `3017` | `1.6965` | `0.9069` / `0.6758` / `0.5950` | `1.0000` / `0.7500` / `0.7917` | `1.0205` / `0.9535` | `3.5200` / `3.0200` / `2.5200` | `0.8682` / `0.2467` / `0.5593` / `0.5919` / `0.6260` | `PASS` |
| `3018` | `0.8911` | `0.7672` / `0.6180` / `0.4463` | `0.9583` / `0.7500` / `0.6667` | `1.0196` / `0.8965` | `1.5200` / `3.0200` / `2.0200` | `0.8804` / `0.4418` / `0.5952` / `0.6419` / `0.6750` | `PASS` |
| `3019` | `1.3135` | `0.8975` / `0.5496` / `0.5904` | `0.9583` / `0.7083` / `0.7083` | `1.1051` / `0.9283` | `4.5200` / `3.0200` / `3.0200` | `0.8658` / `0.3352` / `0.5344` / `0.6108` / `0.6123` | `PASS` |
| `3020` | `1.4580` | `0.9127` / `0.5801` / `0.6076` | `0.8750` / `0.6250` / `0.6250` | `1.0012` / `0.9047` | `3.5200` / `3.0200` / `2.5200` | `0.9156` / `0.3633` / `0.6305` / `0.6284` / `0.6578` | `PASS` |

### 6.2 Per-Seed Primary Contrasts (`R1_W1`..`R10_A3`)

| Seed | `R1_W1` | `R2_W2_Scr` | `R3_W2_Rep` | `R4_T3_bwd` | `R5_T3_Wrg` | `R6_A1_Rnd` | `R7_A2_Alw` | `R8_A2_Fix` | `R9_A3_Opn` | `R10_A3_Rep` |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `3001` | `+1.9780` | `+0.2380` | `+0.1962` | `+0.4167` | `+0.2083` | `+0.0319` | `+0.5000` | `+0.5000` | `+0.3785` | `+0.1063` |
| `3002` | `+1.4963` | `+0.4041` | `+0.2047` | `+0.3333` | `+0.2917` | `+0.0561` | `-0.4600` | `+1.0400` | `+0.4750` | `+0.1454` |
| `3003` | `+0.8898` | `+0.3218` | `+0.2542` | `+0.3750` | `+0.4167` | `+0.0636` | `+1.0000` | `+1.0000` | `+0.3163` | `+0.0340` |
| `3004` | `+2.2071` | `+0.2759` | `+0.2784` | `+0.2500` | `+0.2083` | `+0.0639` | `+1.5000` | `+2.0000` | `+0.3960` | `+0.1403` |
| `3005` | `+0.8337` | `+0.5002` | `+0.4007` | `+0.3333` | `+0.3750` | `+0.0344` | `+1.5000` | `+1.5000` | `+0.5245` | `+0.3331` |
| `3006` | `+1.3042` | `-0.0057` | `+0.0943` | `+0.3333` | `+0.2917` | `+0.0738` | `+0.5000` | `+1.0000` | `+0.4262` | `+0.1233` |
| `3007` | `+2.0656` | `+0.2935` | `+0.2512` | `+0.3750` | `+0.3750` | `+0.1717` | `+1.5000` | `+2.0000` | `+0.4360` | `+0.2136` |
| `3008` | `+1.6765` | `+0.4703` | `+0.3266` | `+0.4167` | `+0.5000` | `-0.0356` | `+1.5000` | `+2.0000` | `+0.5243` | `+0.1678` |
| `3009` | `+2.1290` | `+0.3122` | `+0.2377` | `+0.3333` | `+0.4167` | `+0.0509` | `+0.5000` | `+0.5000` | `+0.4705` | `+0.0810` |
| `3010` | `+5.4561` | `+0.3538` | `+0.3896` | `+0.3333` | `+0.2917` | `+0.0274` | `+1.5000` | `+1.5000` | `+0.5067` | `+0.3017` |
| `3011` | `+1.1096` | `+0.5652` | `+0.5770` | `+0.3333` | `+0.1667` | `+0.2091` | `+1.5200` | `+1.5200` | `+0.4783` | `+0.1190` |
| `3012` | `+1.2356` | `+0.1798` | `+0.0498` | `+0.2500` | `+0.1667` | `-0.0122` | `+2.0200` | `+0.5200` | `+0.3790` | `+0.2440` |
| `3013` | `+1.7136` | `+0.3343` | `+0.2045` | `+0.2917` | `+0.4583` | `+0.0687` | `-0.5000` | `+0.0000` | `+0.3430` | `-0.0353` |
| `3014` | `+1.6841` | `+0.3391` | `+0.1917` | `+0.2083` | `+0.3333` | `+0.1185` | `+1.5000` | `+2.0000` | `+0.4460` | `+0.1869` |
| `3015` | `+2.1361` | `+0.1551` | `+0.3077` | `+0.3750` | `+0.3750` | `+0.2417` | `+1.5000` | `+1.0000` | `+0.3957` | `+0.2110` |
| `3016` | `+1.9940` | `+0.2550` | `+0.2880` | `+0.2500` | `+0.2500` | `+0.1259` | `+1.5000` | `+2.0000` | `+0.5780` | `+0.2871` |
| `3017` | `+1.6965` | `+0.2311` | `+0.3120` | `+0.2500` | `+0.2083` | `+0.0670` | `+0.5000` | `+1.0000` | `+0.6215` | `+0.3088` |
| `3018` | `+0.8911` | `+0.1492` | `+0.3208` | `+0.2083` | `+0.2917` | `+0.1232` | `-1.5000` | `-0.5000` | `+0.4386` | `+0.2852` |
| `3019` | `+1.3135` | `+0.3479` | `+0.3071` | `+0.2500` | `+0.2500` | `+0.1768` | `+1.5000` | `+1.5000` | `+0.5306` | `+0.3314` |
| `3020` | `+1.4580` | `+0.3326` | `+0.3051` | `+0.2500` | `+0.2500` | `+0.0965` | `+0.5000` | `+1.0000` | `+0.5523` | `+0.2851` |

---

## 7. Honest Scope Disclosures & Complete SHA-256 Provenance Manifest

### 7.1 Explicit Physical, Algorithmic, & Evaluation Scope Disclosures

1. **Continuous-Time Coupled-Oscillator Substrate vs. Physical Analog Hardware (`o6`, `OBS-9`):**
   - All `128` integrated oscillators (`DT = 0.01`), `16` constructed `E_plan` planner readout nodes (`64..79`), and plasticity channels run deterministically in Python/NumPy/Numba on a classical host CPU rather than physical analog hardware.
   - `SharedFrameLieTransportSystem` (`Sp2_ch2`, `SO4_ch4`) initializes its Lie embeddings prior to task episodes via `180` sweeps of equilibrium propagation (`adapt_step`) with a softmax cross-entropy readout over the `1,024`-pair 1-hop Cayley table (`o6`). Zero neural-network libraries are used, and no neural-network training occurs during task evaluation.
   - **Un-Ablated Sub-Mechanisms (`OBS-9`):** Individual sub-mechanisms inherited from Stage 1 `d413` — `onset_mode=1` sensory-onset pulse, `refrac_mode=6` flux-gated FHN homeostat, `bc_mode=1` branch-commit latch, `g_roll` pacemaker gate, `C2` directed overlay (`W_seq_c`), and `C4` slow-clock affinity monitor — were **not individually ablated** in `d414`; they were evaluated only as part of the unified organism.
2. **`AGENCY-3` Contrasts, Live Fallback in `A3_OpenLoop`, & No Isolated Revaluation Arm (`R2-MAJ-1`):**
   - `PetriDishWorld.observe()` explicitly transmits `polarity_flipped=True`, `flipped_phasor`, and `flipped_reward=-0.35` on `flip_entity`, and `UnifiedResonantAmoeba.step()` invokes the hand-coded `revalue_on_polarity_flip` rule (10 `w_r` updates toward `flipped_reward`, bank-indexed `W_ctx` updates `[0:4]`/`[4:8]`/`[8+q]` with fixed gains `4.5/3.2/0.6`, offset `0.65`, thresholds `0.35/0.92/0.15`, and fixed `0.90` flash).
   - **`A3_OpenLoop` and `schedule_matched_posthoc` are NOT isolated pre-flip scripts:** Both receive the real `w.observe()` with `polarity_flipped=True`, execute `revalue_on_polarity_flip` on `t = 20`, and call `observe_consequence` on every tick. Because `pre_flip_dirs[slot]` is `[0.0, 0.0]` on pre-flip `think` ticks (`15.695833 / 20`), both arms fall back to `org.current_motor_thrust(obs_step)` (the live revalued organism) on `27.650000 / 36.0` (`76.8%`) post-flip ticks in `open_loop` (`8.350000` scripted pre-flip moves) and `9.658333 / 12.937500` (`74.7%`) post-flip `act` ticks in `schedule_matched_posthoc` (`3.279167` scripted pre-flip moves). Thus `R9` is primarily a forced-`act` / timing contrast, and `R9_schedule_matched_posthoc` isolates replacing the minority (`3.279167`) non-zero pre-flip moves plus imposing `intact`'s schedule.
   - `A3_WCZero` and `A3_EligZero` both still execute the 10-step `w_r` update inside `revalue_on_polarity_flip` (and `M_sr`/`w_r` updates in `_update_sr_and_credit`).
   - `R10` (`A3_ObsReplay`) removes **four things at once**: yoked open-loop `obs`, `polarity_flipped=False` (`last_outcome=0.0`), `elig_zero`, and omitting `observe_consequence`.
   - Consequently, **no single `AGENCY-3` contrast isolates consequence revaluation alone**. Isolating a pure signal-off null (real observations without `polarity_flipped`) or a pure pre-flip-script null requires a future preregistered amendment on new disjoint seeds.
3. **`C4` Slow-Clock Affinity Monitor & `~120`-Tick Horizon Topology Scope (`MAJ-7`, `m3`):** Under default config, `_init_c4_weights` initializes all `240/240` candidate edges in `[0.09, 0.45] >= c4_birth_thresh (0.08)`, so topology stays `240/240` across the `~120`-tick task/live horizons tested (`m3`). However, the `64` inter-register edges (`cid = 1, 3`) have `c_term = 0` (cross-register `body_C` is masked out) and anchor phases a quarter-cycle apart ($\Delta\psi = \pm\pi/2$, so $\cos \approx 0$); if their affinity stays near zero over sustained runs, a weight starting at `0.15` decays to the `0.04` prune threshold in $\approx \ln(3.75)/0.001 \approx 1,320$ ticks ($\approx 110\text{ s}$ at `12 Hz`). `_c4_g` does not feed back into `_amoeba_substeps_nb`, `body_C`, or `W_seq_c`; its only behavioral effect is a `0.12`-weighted `c4_res` bias in `readout_binary_action` (used only in `AGENCY-2`). Nodes `64..79` are constructed `E_plan` readout phasors rather than ODE-integrated oscillators, and role-4 edges touching `64..79` have `torque == 0.0` identically.
4. **Complete Analytical/Digital Control Rules & `AGENCY-1` Qualification (`MIN-5`, `m5`):** Several behavioral gates are deterministic analytical/digital rules rather than pure oscillator dynamics:
   - **`AGENCY-1` `"Physics-Gated"` coherence streak (`m5`):** `A1_PhysicsGated`'s `Think->Act` transition requires `_coh_streak >= 3`, computed from raw observation features `sensory_phasor_features(self._last_obs_phasor)` EMA cosine (`>= 0.945`) rather than internal oscillator state (with an occlusion override `max(wc) * 1.15 >= 0.70`), gated alongside `onset_state[1] <= 0.15`, `max_onset_inh == 0.0`, and `plan_ready`.
   - **Planner & motor digital rules (`m5`):** `plan_ready` latches when `_plan_step >= plan_n_steps + plan_n_polish` (`440`) or `_plan_step >= plan_n_steps // 2` (`200`) with `min_sharp >= plan_latch_sharpness` (`0.58`); committed action selection uses `argmax(log(alpha) + 0.35 * sr_bonus + 0.25 * mouth_probs)`; `_compute_act_thrust` mixes `0.78 * mouth_u + 0.22 * lie_u`; `_effective_plan_horizon` uses Gray-code Manhattan distance; `_lie_spatial_dir` decodes onto Gray-code neighbors; and `_init_directional_resonance` mirrors `_compute_sensory_phasor` bank geometry.
   - **`AGENCY-2` novelty gate (`m5`):** `eval_agency_2` gates consolidation in the task harness via `|reward - pred_r| > 0.20` (with episodes `0..1` forced `True`); the organism's internal `self._last_novelty` is never used.
5. **Predictive Map & `AGENCY-2` Consolidation Scope (`MIN-4`):** `M_sr` updates toward `z_prev + gamma_sr * z_cur` without a `gamma_sr * M_sr @ z_cur` bootstrap term, making it a one-step predictive transition map rather than a multi-step TD Successor Representation. `AGENCY-2`'s `apply_gated_outcome` scales `M_sr *= 0.85`, raises `w_r` toward `0.28`, and applies `+= 0.90 * outer(±z - Mz, z)`, while `_encode_entity_phasor` channels `4..11` differ from `_compute_sensory_phasor`.
6. **Exact `elig_zero` & `C1` Scope (`MIN-1`, `MIN-3`, `m4`):**
   - `elig_zero` (`Zero Elig & Credit (tau_e=0)`): **disables** `e_ctx`/`elig_ep` (and sets telemetry `elig_norm = 0.0`), EP contrast calls (`ep_measure_contrast` skipped in `apply_gated_outcome`, `revalue_on_polarity_flip`, and `step`), `body_C`/`W_ctx` updates in `_update_sr_and_credit`, `W_ctx` flip consolidation, and `ctx_mod`/`cmod` in `_amoeba_substeps_nb` section 1b (`m_from_h`/`h_from_s`) and `_hidden_anchor_drive`'s `W_ctx` term. However, `elig_zero` **preserves**: (i) all `10` `w_r` updates in `revalue_on_polarity_flip` (executed before checking `elig_zero`), (ii) `M_sr` and `w_r` learning in `_update_sr_and_credit`, (iii) the `C2` `W_ctx·wc` gating path in `_amoeba_substeps_nb` section 2b (`if eff_seq_scale > 0.0 and ctx_gain > 0.0`) whenever `W_ctx` has been learned, and (iv) the `1 + 0.65 * wc` occlusion boost in `_hidden_anchor_drive` (unless `wc_zero` is also active). Similarly `wc_zero` sets telemetry `wc_norm = 0.0`. `A3_ObsReplay` stacks yoked observations + `polarity_flipped=False` + `elig_zero` + omitting `observe_consequence`.
   - `c1_invariants` aggregates `audit_c1_ep_invariance` at rest and after the 30-tick $\pi$-switch (`c1_org`), not task-arm clone audits (`c1_audit` on ephemeral clones is not aggregated). `_settle_sg4_quiet` proceeds at the 250-step cap even if not fully settled; `max_c4_delta_during_ep` is `0.0` by construction; `max_gate_during_ep` monitors `C2` `eff_seq_scale` (not `g_roll`); `max_ep_grad_rel_err` verifies active-vs-frozen homeostat invariance; `max_hermiticity_error` is zeroed by `0.5*(C + C^H)`; and `PREREGISTRATION.md`'s mentioned `c4_active=False` flag is not a config field.
7. **Task-Harness, Telemetry, Parity Scope, & Runner Provenance (`MIN-2`, `MIN-6`, `MIN-7`, `m6`, `m7`, `o1`, `o2`):**
   - `THOUGHT-3`: `verify_non_linguistic_invariant` checks `PetriDishWorld(seed).observe()`, whereas `eval_thought_3` invokes `_nb_resonance_plan_batch` directly with integer group-element indices (`T3_bwdOFF` keeps terminal `lam_goal * U_goal` pull).
   - `PetriDishWorld`: `_holonomy_parity` updates from declared `action_id` rather than crossed grid boundary, and `goal_sector_id()` omits the parity bit (`0..15`) while `current_sector_id()` includes it (`0..31`).
   - Telemetry semantics (`OBS-6`, `o1`, `o2`): `Coherence` is `0.55 * max(mouth_probs) + 0.45 * min(1.0, pm_r)` (a composite motor-pacemaker metric with an effective baseline floor around `~0.59` when pacemaker amplitude is saturated, not field-wide Kuramoto phase coherence; `o1`); `Holonomy` (`holonomy_mismatch_rad`) is the Fisher-Rao distance ($2\arccos(\text{Bhattacharyya coefficient})$) between one-step decoded `Sp(2)` vs `SO(4)` probability distributions (forced `0.0` in `matched` mode, not path-dependent loop holonomy; `o2`); `plan_success_rate` measures cosine alignment (`> 0.25`) between `_lie_spatial_dir` and `goal_vec` at latch (not goal capture); `energy` (`0.5*|z|^2 - Re(z^H C z) + E_plan`) is a diagnostic proxy rather than a Lyapunov function; and `rollout` intensity has a `0.3` base offset in `think` mode.
   - Process controls & provenance (`MIN-6`, `m6`, `m7`): `run_d414.py` is outside `PREREG_LOCK.json`. The original M2 `run_d414.py` that produced `confirmatory_results.json` had SHA-256 `353add4ce057c245380d58734d1fe4ab84999b8827047d0d5ba12df961d80a0e` (recorded inside `confirmatory_results.json["code_sha256"]["run_d414.py"]`); during Phase 4 remediation, `run_d414.py` was hardened in place to `49dc3d18f054ef044e2b91d00c7ffbd643e5999ea8c747036a0515d38e35d5d0` (adding `--allow-overwrite-confirmatory` `rc = 2` guard and `pooled_vs_parity_seed0_exact`) before git commit, so the pre-Phase-4 M2 copy is unrecoverable as a separate file on disk while `confirmatory_results.json` itself remains preserved untouched and all aggregate statistics are independently reproducible from `per_seed`. `python3` vs `python3 -O` (`py == pyO`) parity was empirically verified on `seed 3001` (`artifacts/py_pyo_parity.json`) plus `10` E2E seeds (`24101–24110`), while `20/20` fresh confirmatory parity rests on the structural guarantee of `0` bare `assert`s and `0` `__debug__` branches (a scope deviation from `PREREGISTRATION.md §4`'s `20/20 seeds required` wording; `m6`).
   - Live observatory (`MAJ-4`, `MIN-10`): `D414ObservatoryAdapter` keeps `PetriDishWorld.cfg.manifold_mode == "matched"` at all times so `Swap Manifold` isolates organism `Sp(2)↔SO(4)` transport, and the frontend renders generic `nodes[]`/`edges[]`/`world`/`telemetry` frames while retaining `d414`-specific overlays (`GRAY_CODES` 4×4 grid when `world` is present, region/constellation palettes, pacemaker sizing, and the 6 causal falsifiers).
8. **Seed Freshness Scope:** `check_seed_disjointness.py` scanned `4,366` external JSON files and `708` external Python files across `experiments/lm_core/organism/` (`0` overlaps with `DEV_SEEDS` or `FRESH_SEEDS`) and verified zero `FRESH_SEEDS` references in `run_d414_dev.py` and `artifacts/dev_results.json`.

### 7.2 Complete SHA-256 Provenance Manifest

| Artifact | Lock / Role Status | SHA-256 Digest |
|---|---|---|
| `__init__.py` | Locked M1 (`PREREG_LOCK.json`, exact match) | `5e510b0d56bdc443c96dfdfe9fe0ef8d87ad47fe1702fe265ad5a7d4d3df8ff9` |
| `d414_amoeba_engine.py` | Locked M1 (`PREREG_LOCK.json`, exact match) | `2d9cbf1e20a8f3290c71b9e46b4f75727c481ca29fce9ec3849c0c5ea527d26f` |
| `d414_world.py` | Locked M1 (`PREREG_LOCK.json`, exact match) | `f8c94a6b40ac9b4bd75ba13a6dc150e8ae5b96f607522d7efbc3b2bfcd0b9602` |
| `d414_tasks.py` | Locked M1 (`PREREG_LOCK.json`, exact match) | `c3f638144d6c643004af5debaa28c091dadedb9bbe749637dcfcc51a2002a3ec` |
| `check_seed_disjointness.py` | Locked M1 (`PREREG_LOCK.json`, exact match) | `6089b1ef4c113d7a0b2d8ddd7722f9fc1d3efbfcf368d16ee78424851368d681` |
| `run_d414_dev.py` | Locked M1 (`PREREG_LOCK.json`, exact match) | `1caeef653796a17552f307d44f3a48f34bde6525bc9ce931d93edb2483415402` |
| `PREREGISTRATION.md` | Locked M1 (`PREREG_LOCK.json`, exact match) | `e56c0d8b75effba5f9cacc4cbe02783f9df1ce1603d6ec1dc5d9c01ebf452aa0` |
| `artifacts/dev_results.json` | Locked M1 dev artifact (`PREREG_LOCK.json`, exact match) | `9f30a8dbc73bcb789ad39a83522e684e013d02e79bc7da6ef239589bab90b85f` |
| `artifacts/seed_disjointness.json` | Locked M1 disjointness artifact (`PREREG_LOCK.json`, exact match) | `032b66ef9af68c331295115a687f4493b45c86e621405837d2b647e160b68663` |
| `PREREG_LOCK.json` | Immutable M1 lock manifest (`locked_at_utc = 2026-11-28T05:07:05Z`) | `55f6d16a4b1e4c066d9cb19f0175cf1ab343f330dc83b86a8c0ac5c7eeda5510` |
| `artifacts/confirmatory_results.json` | M2 Confirmatory Results (`3001–3020`, `n = 20`, `513.2168s`, immutable) | `ea6e19b83bd923e954d56e515b545c77d80aeeb4e1ae7b80014f6936dfcc02c0` |
| `artifacts/py_pyo_parity.json` | M2 `python3` vs `python3 -O` Parity Receipt (`seed = 3001`, immutable) | `10898c64945816ec34209e75eae8c80313dd04100486dabeed87242c889ece9f` |
| `run_d414.py` *(original M2 runner, unrecoverable on disk after Phase 4 edit)* | Historical M2 digest recorded in `confirmatory_results.json["code_sha256"]` (`m7`) | `353add4ce057c245380d58734d1fe4ab84999b8827047d0d5ba12df961d80a0e` |
| `run_d414.py` | Phase 4 Hardened Confirmatory Runner (`MIN-6` overwrite guard + seed0 parity check) | `49dc3d18f054ef044e2b91d00c7ffbd643e5999ea8c747036a0515d38e35d5d0` |
| `posthoc_agency3_audit.py` | Phase 4 Run 2 Post-Hoc `AGENCY-3` Budget & Fallback-Tick Audit (`R2-MAJ-1`, `0` bare `assert`s) | `9ecf9832f658c96a2f979ddc63abb59cbacd992cc78aea8244bb929bc8224c67` |
| `artifacts/posthoc_agency3_audit.json` | Phase 4 Run 2 Post-Hoc `AGENCY-3` Budget, Fallback-Tick & Cost-Adjusted R9 Receipt (`3001–3020`) | `85bdaa106231213b7051ce70bbdce0137a500caed0900349653e1b2b8998310a` |
