# Stage 5A Audit Addendum, Mechanistic Dissection & Claim-Calibration Disclosure (`REPORT_ADDENDUM.md`)

> **Provenance & Immutability Notice:** All `7` locked code files (`__init__.py`, `d420_world.py`, `d420_engine.py`, `d420_tasks.py`, `check_seed_disjointness.py`, `run_d420.py`, `generate_report.py`), `2` locked dev artifacts (`artifacts/results_dev.json`, `artifacts/seed_disjointness.json`), and `PREREG_LOCK.json` (`bb2b5296045473ca96aca93188cc964b64f741ce51f22fee733669a88d2614dc`) were **git-committed BEFORE any fresh seed (`42011..42030`) executed** in commit `e0f4ae882fc28b2f8f34c168efd30647e8b8e2ee` and remain **100% bit-exact untouched (`9/9` verified)**. All fresh confirmatory outputs (`results_d420.json`, `REPORT.md`) remain unmodified.

This addendum transparently addresses every non-blocking finding from the independent Round 1 **`claude-fable-5-2`** adversarial audit (`reviews/fable_r1_review.md`; zero-truncation `305.4 KB` bundle, `--tools ""`, `106,626` output tokens including `102,346` thinking tokens, `$6.8891`, **`FINAL VERDICT: PASS_WITH_NOTES`**, **`0` Blocking Findings**) and reports read-only exploratory mechanistic dissections (`reviews/run_fable_r1_diagnostics.py`, `reviews/fable_r1_diagnostics.json`).

---

## 1. Read-Only Mechanistic Dissections (`reviews/fable_r1_diagnostics.json`, Exploratory on `42011..42030`)

To resolve Fable 5.2's Notes 1–3 empirically without altering any locked files, we ran matched read-only ablation dissections across all 20 fresh seeds (explicitly labelled **exploratory post-audit diagnostics**, not confirmatory primaries):

### 1.1 `EG2` Dissection — Respawn Re-Localization vs. Pure In-Trial Odometry Drift (Fable Note 1)
- **What Fable 5.2 caught:** In locked `EG2`, `begin_new_life` does not reset pose after respawn teleportation, so `DeadReckon` starts Trials 2–4 with an arena-scale offset (`mean pose err = 1.241` vs start-to-goal `1.245`) regardless of odometry noise.
- **Empirical Dissection (`Intact_HermitianSLAM` vs. counterfactual `DeadReckon_PoseReset` given an exact birth-frame oracle pose reset on every respawn):**
  - `Intact` (zero pose reset, noisy odometry): mean score `3.1593`, goals `2.70`, mean pose RMS error **`0.1528`**.
  - `DeadReckon_Orig` (locked control, no pose reset): mean score `0.7251`.
  - `DeadReckon_PoseReset` (given free exact start-pose reset on every respawn, same noisy odometry): mean score `2.5369`, goals `2.15`, mean pose RMS error **`0.2337`**.
  - `DeadReckon_ZeroNoise_PoseReset` (`sigma = 1e-9` + free pose reset): mean score `3.5811`.
  - **Pure in-trial drift comparison (`Intact − DeadReckon_PoseReset`):** Pose RMS error is significantly reduced by **`+0.0810 ± 0.0770`** (`15/0/5`, exact Wilcoxon **`p = 0.000851`**); retrieval score trends higher **`+0.6224 ± 1.3660`** (`12/0/8`, `p = 0.0973`, NS).
- **Calibrated Claim for `EG2`:** Locked `EG2` (`+2.4342`, `19/0/1`, Holm `p = 2.86e-5`) establishes that **zero-GPS Hermitian landmark coupling (`C_grid_lm`, `C_hd_lm`) is necessary to re-localize and reuse the subjective map across respawns**, with exploratory evidence of significant pure in-trial drift pose-error suppression (`p = 0.000851`) even against a pose-reset dead-reckoner.

### 1.2 `EG3` Dissection — Two-Sheet Atlas Separation vs. Slow Bells (Fable Note 2)
- **What Fable 5.2 caught:** Locked `EG3` contrasted `n_sheets = 2, enable_slow_bells = True` against `n_sheets = 1, enable_slow_bells = False`, while Room A and Room B contain unique landmarks `0.28` from Start (and `S6`/`S7` were null).
- **Empirical Dissection (adding `TwoSheet_NoSlowBells`: `n_sheets = 2, enable_slow_bells = False`):**
  - `Intact` (`M = 2`, slow bells ON): mean Room-A Return score **`2.2494`**.
  - `TwoSheet_NoSlowBells` (`M = 2`, slow bells OFF): mean Room-A Return score **`2.1744`**.
  - `SingleSheet` (`M = 1`, slow bells OFF): mean Room-A Return score **`0.3372`**.
  - `TwoSheet_NoSlowBells − SingleSheet`: **`+1.8372 ± 1.2232`** (`18/1/1`, exact Wilcoxon **`p = 2.67e-5`**).
  - `Intact − TwoSheet_NoSlowBells`: **`+0.0750 ± 0.8865`** (`5/8/7`, `p = 0.9565`, **NULL**).
- **Calibrated Claim for `EG3`:** Locked `EG3` (`+1.9122`, `17/1/2`, Holm `p = 0.000107`) establishes **interference-free Two-Sheet Multi-Room Atlas separation (`Room A -> Room B -> Room A`)** via local landmark recognition, **NOT** slow-bell room persistence.

### 1.3 `EG4` Dissection — 6-Band Dual-Row Phase Bells vs. Bistable `z_wc` Latch (Fable Note 3)
- **What Fable 5.2 caught:** Locked `EG4`'s lesion (`zero_bells_and_wc_now`) zeroed both the `6 x 2` phase bells and the `z_wc` latch simultaneously, and `eval_eg4_history_tmaze` reset `z_hd = 1, z_grid = ones(4)` at each trial start (shared across all arms; T-maze isolates cue retention + rule learning/reversal rather than cross-trial pose localization).
- **Empirical Dissection (separating `BellsOnly_NoLatch` [`z_wc = 0` every tick] vs. `LatchOnly_NoBells` [`bell_still = bell_phase = 0` every tick]):**
  - `Intact` (Bells + Latch): balanced accuracy **`0.7438`**.
  - **`BellsOnly_NoLatch` (ONLY 6-Band Phase Bells):** balanced accuracy **`0.7125`** — beats `BothZero` (`0.4781`) by **`+0.2344 ± 0.1944`** (**`18/0/2`**, exact Wilcoxon **`p = 6.68e-5`**)!
  - **`LatchOnly_NoBells` (ONLY `z_wc` Latch):** balanced accuracy **`0.4594`** (chance; vs `BothZero`: `-0.0187`, `8/3/9`, `p = 0.831`; `Intact − LatchOnly = +0.2844`, **`20/0/0`, `p = 1.91e-6`**)!
  - `Intact − BellsOnly`: `+0.0312 ± 0.1004` (`6/10/4`, `p = 0.191`, NS).
- **Calibrated Claim for `EG4`:** Combined with `S8` (`vs EP_Off = +0.2562`, `19/1/0`) and `S9` (`vs NoCentering = +0.2406`, `20/0/0`), **`EG4` cleanly demonstrates that centered Dual-Row Phase Bells (bands `1..4`) + tabula-rasa online arm-rule learning carry virtually all of the acquisition and reversal memory across corridor distractors** (`0.7125` bells-only vs `0.4594` latch-only), while disclosing the per-trial start-pose reset cleanly.

---

## 2. Exact Calibration, Counting, Naming & Hygiene Disclosures (Fable Notes 4–10)

1. **Seed Rotation & Geometry Scope (Note 4 & Note 9):** Because `_seed_rotations` rotates both maze walls and start heading together, the organism's birth-frame coordinates are invariant to `rot` (`EG2–EG4` vary noise, landmark textures, bank permutation, and cue order rather than grid alignment; `EG1` has 5 interior walls remaining from the 4×4 braided maze with start heading `pi/4` toward the goal, which also lifts the `Wiped` baseline floor). Retract `"eliminating grid-axis bias"` from `d420_tasks.py`'s docstring.
2. **Non-Vacuous Implementation Verification & Cut-Wall Bleed (Note 5):** In locked `verify_bells_and_context_invariants`, three sub-checks evaluated analytical formulas rather than calling organism methods, and the far side of the zero-bleed unit test was uniform. Direct non-vacuous checks in `reviews/run_fable_r1_diagnostics.py` confirm on the actual organism implementation:
   - Live `_update_phase_bells_and_wc` Strike Depression settles frequent channel `dep_res = 0.0230` vs rare channel `dep_res = 0.3501` (`15.2x` louder for rare cues).
   - Non-uniform steep far-side gradient (`grad_open = 4.7725`) attenuates to exact `[0.0, 0.0]` at `gx = 0.0` and to **`1.83e-7`** (`2.6e7x` attenuation) at runtime bond floor `g_min = 1e-6` (so runtime bleed is `O(1e-7)`, not literal `0.00`).
3. **Exact Unique Tick & Substep Totals (Note 6):** `REPORT.md` sums `147,023` ticks across worlds; `7,200` ticks (`20 x 2 x 180`) come from `S_dyn` Phase 1 carried inside deep-copied Phase 2 worlds, so exact unique verified ticks are **`143,423`** (all with `0` wall crossings; the swept 2-pass collision prevents tunneling across primary move, slide, and toxin knock-back, while the verifier checks the net start-to-end chord per tick). The same carry-over inflates the `6,130,419` Lyapunov substep sum. Also note Holm `p = 9.537e-06` printed rounded to `9.540e-06` in `REPORT.md`.
4. **Exact Mathematical & Physical Naming (Note 7 & Note 8):**
   - The `44 x 44` spatial field `psi` relaxes the **screened Poisson (modified Helmholtz) equation** via projected diffusion (discounted policy evaluation for an unbiased random walk on the conductance grid; no phase-interfering wave).
   - The `64`-unit `body_C` EP network has negative excitability and no frequency term (overdamped relaxation fixed point, energy-based local network — zero ML/NN libraries, zero backprop), and because motor action uses the mode plus `0.022 rad` jitter, the `body_C` update is effectively reward-modulated Hebbian/EP while linear-softmax `W_bell_arm` centered `±β` contrast reduces analytically to REINFORCE on a linear softmax (`(onehot(a) - p)/T`).
   - `C_grid_lm` / `C_hd_lm` operate functionally as a learned complex associative matrix trained by a delta rule over 8 orthonormal landmark vectors in `C^8` (no coordinate/ID lookup table in `obs`; oriented landmark channel `landmarks[8:16]` acts as a noise-free local compass within `r_lm`, while odometry carries Gaussian noise).
   - Bands `0` (`tau = 3`) and `5` (`tau = 729`) are maintained by the 6-band transport recurrence and displayed in telemetry, while active readout uses bands `1..4`. Strike Depression (`S7`, `S10`) and `ContextGain` did not isolate independent positive effects in Stage 5A and are targeted explicitly for causal testing in Stage 5B (`d421`).
5. **Hygiene Items Logged for Stage 5B (`d421`, Note 10):** Sanitize `cons` before passing to `observe_consequence` (strip `captured_kind`/`step_disp`), gate production EP convergence explicitly, remove dead fields (`slam_phase_deadzone`, `hunger`), align docstrings (`4` braids, `[0.65, 1.35]`), use non-colliding derived seeds (`seed * 100 + task_id`), guard `_ray_circle_rim_hit` at exact rim, and assert `obs_ok_all` rather than `count > 0`.

---

## 3. Stage 5A Observatory Verification (`artifacts/observatory_verification.json`)

The non-locked Stage 5A Darkfield SLAM & Phase Bells Observatory (`d420_observatory.py`, `d420_server.py`, `web/`, default port `18421`) passed all verification checks:
- `120 / 120` frames in `artifacts/d420_slam_bells_replay.jsonl` valid against read-only `d414` `normalize_frame_record`.
- All 7 Fable 5.2 server security controls verified (`413` oversized body, `1e999` rejected `400` with zero poisoning, `"type"` hijack blocked, bad Host `403`, malformed Origin HTTP `403` / WS `1008`, binary WS frame rejected without `KeyError`, 64-wall cap, non-loopback `--host` rejected).
- Headless Chrome CDP (1440×900): `0` console errors, `0` WebGL errors, `0` horizontal/vertical overflow (`artifacts/d420_observatory_foraging.png`, `artifacts/d420_observatory_headmap.png`).
