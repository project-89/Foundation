# Preregistration: Stage 2 — Resonant Amoeba & 3D Brain Observatory (`d414_resonant_amoeba_observatory`)

- **Study ID**: `d414_resonant_amoeba_observatory`
- **Schema Version**: `d414_stage2_prereg_v1`
- **Branch / Base Commit**: `feat/living-mind-frontier` (`HEAD f8587763d` at Stage 2 start)
- **Philosophy**: **Zero AI, Zero Neural Networks, Zero Fake Animations.** All mechanisms are continuous-time coupled-oscillator coherence physics and natural non-abelian manifold geometry.

---

## 1. Unified Coupled-Oscillator Substrate (Frozen Parameters)

One shared Python engine (`d414_amoeba_engine.py`, `d414_world.py`) drives both the headless Stage 2 confirmatory experiment and the live interactive 3D observatory:

- **Oscillator Bank (`N_TOTAL = 144`)**:
  - `0..15`: Sensory Stuart-Landau layer (`width = 16`, `EXCITABILITY_IO = 1.0`, `CLAMP = 6.0`).
  - `16..31`: Motor/mouth Stuart-Landau layer (`width = 16`, `K = 4` simplex-equidistant action phase codes in $\{-\pi/2, +\pi/2\}^{4\times 16}$, pairwise chordal distance `16.0`, orthogonal complex projection `_ACTION_BASIS_C.conj() @ m_state` -> continuous 360° `_mouth_continuous_dir`).
  - `32..63`: Hidden bistable Stuart-Landau registers (`16` registers $\times$ `2` units, `EXCITABILITY_HIDDEN = -0.2`, `CUBIC_HIDDEN = 1.0`, `QUINTIC_HIDDEN = 1.0`, `LIT_THRESHOLD = 0.553352`, `lateral_strength = 0.06`, 4 directional quadrature banks with push-pull phase anchors `psi_m = (m % 4) * pi / 2`, `base_amp = 1.10`).
  - `64..79`: Manifold Lie-transport oscillators (`D_T2 = 16`), reflecting the live $E_{\text{plan}}$ state in `Sp2_ch2` (`2 x 8`) or `SO4_ch4` (`4 x 4`) over Gray-code 4x4 spatial cosets.
  - `80..143`: Pacemaker cluster (`64` oscillators, `pm_mu = 25.0`, `pm_coupling = 5.0`, `pm_half_cycle_steps = 100`), producing physical release gate `g_roll(t)` within ~10–12 ticks and cycling every ~20 ticks.
- **Intrinsics & Plasticity**:
  - `DT = 0.01`, `TEMP = 0.05`, `substeps_per_tick = 10` (`0.10 tu` per macro tick).
  - Zero-`-8`-gap sensory-onset pulse (`onset_mode = 1`, `onset_ema_tau = 0.30`, `onset_edge_thresh = 0.45`, `onset_charge = 20.0`, `onset_decay = 4.5`, `onset_inh_thresh = 0.15`, `onset_strength = 22.0`).
  - Flux-gated FHN global homeostat (`refrac_mode = 6`, `refrac_thresh = 0.58`, `refrac_off_thresh = 0.15`, `refrac_tau_v = 0.05`).
  - Bistable working-context latch (`wc_mode = 1`) and branch-commit latch (`bc_mode = 1`, with rest-phase clearing `-0.35 * (1 - g_roll) * bm`) driving continuous ODE bond eligibility (`elig_mode = 1`, `elig_tau = 38.0`).
  - Centered two-phase Boltzmann Equilibrium Propagation (`ep_nudge = 0.12`, `t_act = 0.50`, `ep_steps = 80`) preceded by `SG4` settle-until-quiet (`ep_settle_gap_steps = 50`, `ep_settle_cue_steps = 220`, `ep_settle_max_extra_steps = 250` while `r_onset > 0.5 * onset_inh_thresh` or `refrac_v > 0.45`) with `C2` (`eff_seq_scale = 0.0`) and `C4` (`c4_active = False`) hard-off during `C1` EP windows.
  - Action-conditioned forward Successor Representation (`M_SR[4, 32, 32]`, `w_R[32]`, `gamma_sr = 0.95`, `alpha_sr_m = 0.22`, `alpha_sr_r = 0.22`) for single-credit transition updates and instant policy revaluation on polarity flips (coupled with `body_C` sensory-hidden phasor coherence + `e_ctx` updates to `W_ctx` and `W_ctx @ wc` `ctx_mod` gating on `h_from_s`/`m_from_h` strictly outside `C1` EP, plus `0.22 * mouth_probs + 0.12 * C4_res` readout coupling in `readout_binary_action`).
  - Shared-frame (`V == U`) Lie-group transport (`world_group = "E_minus"`, `Sp2_ch2` matched vs `SO4_ch4` wrong, `lie_adapt_sweeps = 180`) + continuous bidirectional energy-resonance planner (`E_plan`, `plan_horizon = 3`, `plan_n_rep = 4`, `plan_n_steps = 400`, `plan_n_polish = 40`, `plan_substeps_per_tick = 260`, `plan_lam_goal = 2.0`, `act_commit_ticks = 4`, parity-matched Gray-code horizon `d_eff in {1, 2, 3}`).
  - Slow clock `C4` structural filament adaptation (`c4_tau = 15.0`, `c4_alpha_grow = 1.20`, `c4_gamma_decay = 0.15`, `c4_gamma_prune = 0.80`, `c4_s_target = 0.25`, `c4_birth_thresh = 0.08`, `c4_prune_thresh = 0.04`, `c4_max_edges = 240`).
- **Metabolic Viability Budget (Matched Across Engine & World)**:
  - `think_wait_cost = 0.0025` per tick while `mode == "think"`.
  - `act_thrust_cost = 0.0120` per tick while `mode == "act"`.
  - `nutrient_gain = 0.28`, `goal_gain = 0.40`, `toxin_penalty = -0.35`.

---

## 2. Seed Partition & Disjointness Lock

- **Dev Calibration Seeds (`n = 5`)**: `DEV_SEEDS = [14101, 14102, 14103, 14104, 14105]`.
- **Fresh Confirmatory Seeds (`n = 20`)**: `FRESH_SEEDS = [3001, 3002, ..., 3020]` — **NEVER executed prior to locking `PREREG_LOCK.json`**.
- **Disjointness Audit (`check_seed_disjointness.py`)**: Verified `0` collisions across `4,366` JSON files and `708` Python files in `experiments/lm_core/organism/`, `0` AST/regex/JSON leaks of `FRESH_SEEDS` in `run_d414_dev.py` and `artifacts/dev_results.json`, and `0` bare `ast.Assert` nodes across all package `.py` files.

---

## 3. Preregistered Rung Definitions, Causal Nulls & Primary Contrasts

| Rung | Task Formulation | Intact Arm | Matched-Budget Causal Nulls | Primary Contrast(s) & Verdict Rule |
|---|---|---|---|---|
| `WORLD-1` | 16 episodes, `T=12` ticks/ep action intervention at `t=0` (`LM-WORLD-ACTION-LOOP`) | `W1_ClosedLoop` | `W1_ActionPerm` ($\pi(a_0) = (a_0+1)\bmod 4$), `W1_OpenLoopReplay` (zero thrust) | `R1_W1`: `min_seed_bundle_diff >= 0.05` on **20/20** fresh seeds AND Holm `p < 0.05` (`+`). |
| `WORLD-2` | 12 closed-loop foraging episodes, `T=80` ticks, mid-episode `move_goal` at `t=24` | `W2_ClosedLoop` | `W2_ScriptedPolicy` (exact matched `act_schedule`), `W2_ObsReplay` (yoked open-loop stream, matched `act_schedule`) | `R2_W2_vs_Scripted` & `R3_W2_vs_ObsReplay`: BOTH Holm `p < 0.05` (`+`). |
| `THOUGHT-3` | 24 non-abelian `E_-` multi-step queries (`d in {2,3,4}`, `8`/depth) + non-linguistic audit | `T3_Intact_Eplan` (`Sp2_ch2`, `bwd_on=True`) | `T3_bwdOFF`, `T3_goalOFF`, `T3_WrongManifold` (`SO4_ch4`), `T3_SinglePath` | `R4_T3_vs_bwdOFF` & `R5_T3_vs_WrongManifold`: BOTH Holm `p < 0.05` (`+`) AND `language_channel_count == 0` on 20/20 seeds. |
| `AGENCY-1` | 16 timing-cost episodes, `T=48` ticks, noisy corridor + toxic barrier (`Think=0.0025` vs `Act=0.0120`), autonomous sensory-coherence streak gating | `A1_PhysicsGated` | `A1_RandomGate` (rate-matched Bernoulli `p_act`, identical engine motor thrust), `A1_AlwaysAct`, `A1_AlwaysWait` | `R6_A1_vs_RandomGate`: Holm `p < 0.05` (`+`) AND positive mean diff vs `AlwaysAct` & `AlwaysWait`. |
| `AGENCY-2` | 24-episode continual stream (`4` settle ticks/ep) across 4 distinct polarity/rule regimes with partial-overlap noisy cues (`channels 0..5` shifted by $\pi$, `6..15` seed-perturbed, $\sigma = 0.18$), strict budget `B_upd=10`, update cost `0.020`, single-consolidation scalar-reward `step()` + `C4` + EP | `A2_NoveltyGated` (pre-storage novelty $\nu_t > 0.20$) | `A2_AlwaysLearn` (budget exhausted ep 0..9), `A2_FixedReplay` (fixed even cadence, matched `B_upd=10`) | `R7_A2_vs_AlwaysLearn` & `R8_A2_vs_FixedReplay`: BOTH Holm `p < 0.05` (`+`). |
| `AGENCY-3` | 12 autonomous closed-loop episodes, `T=56` ticks, symmetric dish geometry + mid-episode `flip_entity` at `t=20` + full distractor sensory occlusion (`t=21..23`) | `A3_AutonomousClosedLoop` | `A3_OpenLoop` (pre-flip script), `A3_ObsReplay` (un-revalued open-loop replay, `elig=0`), plus secondary `A3_WCZero` & `A3_EligZero` | `R9_A3_vs_OpenLoop` & `R10_A3_vs_ObsReplay`: BOTH Holm `p < 0.05` (`+`) AND positive mean diff vs `WCZero` & `EligZero`. |

---

## 4. Statistical Inference & Deterministic Invariant Gates

- **Unit of analysis**: `n = 20` independent fresh confirmatory seeds (`3001..3020`).
- **Primary test**: Exact two-sided DP Wilcoxon signed-rank test (`round(abs(nz), 12)`, `|d| <= 1e-12` dropped).
- **Family-wise multiplicity control**: Holm-Bonferroni at $\alpha = 0.05$ across the `m = 10` primary contrasts (`R1_W1`..`R10_A3`).
- **Secondary tests**: Exact two-sided binomial sign test, exact `2^20` sign-flip mean-difference permutation test, Student-$t$ 95% CI (`df=19`), deterministic percentile bootstrap 95% CI (`B=20000`, seed `20261127`), and Leave-One-Seed-Out (LOO) robustness.
- **Deterministic Invariant Gates (20/20 seeds required)**:
  - `zero_bare_asserts == 0` across all `.py` files.
  - `py_vs_pyo_bit_exact == True` (`python3` vs `python3 -O`).
  - `max_refrac_inh_during_ep == 0.0`, `max_onset_pulse_during_ep == 0.0`, `max_gate_during_ep == 0.0`, `max_c4_delta_during_ep == 0.0`.
  - `max_ep_grad_rel_err <= 1e-12` and `max_hermiticity_error <= 1e-12`.
  - `thought3_language_channel_count == 0`.

---

## 5. Frozen Dev Calibration Summary (`DEV_SEEDS`, `n = 5`)

- `C1` EP invariants (both at rest and after 30-tick abrupt $\pi$-radian sensory switches): `all_seeds_ok = True` (`max_refrac_inh_during_ep = 0.0`, `max_onset_pulse_during_ep = 0.0`, `max_gate_during_ep = 0.0`, `max_c4_delta_during_ep = 0.0`, `max_ep_grad_rel_err = 0.0`, `max_hermiticity_error = 0.0`).
- `python3 == python3 -O` parity on seed `14101`: `bit_exact = True` (`sha256 = 6da03a63a267d346865426416703301602456aebc987cf9fb1ee69190e5e65ae`).
- All 10 primary contrasts achieved **5/5** directional wins (`wilcoxon_p = 0.0625`, theoretical minimum for `n = 5`), with all secondary diagnostics passing (`agency1_mean_vs_always_act = +0.607013`, `agency1_mean_vs_always_wait = +0.237287`, `agency3_mean_vs_wc_zero = +0.208683`, `agency3_mean_vs_elig_zero = +0.186625`, `agency2_nondegenerate_nulls = True`, `agency2_r7_sd_positive = True`):
  - `R1_W1`: mean `1.296321` (min `1.084605 >= 0.05`)
  - `R2_W2_vs_Scripted`: mean `+0.221892`
  - `R3_W2_vs_ObsReplay`: mean `+0.246883`
  - `R4_T3_vs_bwdOFF`: mean `+0.358333`
  - `R5_T3_vs_WrongManifold`: mean `+0.350000`
  - `R6_A1_vs_RandomGate`: mean `+0.151312`
  - `R7_A2_vs_AlwaysLearn`: mean `+1.508000` (`sd = 0.339588`)
  - `R8_A2_vs_FixedReplay`: mean `+1.408000` (`sd = 0.228736`)
  - `R9_A3_vs_OpenLoop`: mean `+0.473742`
  - `R10_A3_vs_ObsReplay`: mean `+0.232417`

---

## 6. Lock Immutability Rule

`PREREG_LOCK.json` hashes all locked M1 code files, `PREREGISTRATION.md`, `artifacts/dev_results.json`, and `artifacts/seed_disjointness.json` prior to any fresh execution (`fresh_files_present_at_lock == []`). Subsequent runners (`run_d414.py`) MUST verify these locked hashes on startup and MUST refuse to overwrite `PREREG_LOCK.json`.
