**Result:** the five preregistered contrasts reproduce exactly from the per-seed ledger, and nothing in `observe()` or `step()` leaks position, goal, wall or label information. What they support is narrower than their names: EG2 does not isolate drift, EG3 does not implicate the bells, and EG4's lesion removes more than the bells. Several "exact / zero" lines in REPORT.md are overstated or miscounted.

Nothing was executed: this session has no shell or file tools (so no plan file either), and everything below comes from reading the bundle and recomputing by hand. I did not check the SHA-256 digests, the commit order of `e0f4ae882`, or `results_d420.json` beyond the extract.

## 1. Zero-GPS / zero-oracle integrity

Holds by inspection:
- `observe()` returns only the 11 whitelisted keys; `x`, `y` never enter, and `heading` enters only as body-frame bearings and the grain phase below.
- `step()` reads `ego_odom`, `whiskers`, `whisker_range`, `scents`, `landmarks`, `viability`, `cued_sig` and nothing else.
- The core files import only stdlib, numpy, numba and scipy; there is no queue, heap, parent pointer or search structure.
- `body_C[motor, hidden]` and `W_bell_arm` start at exact zero.

Exceptions and caveats:
- **EG4 harness writes the pose.** `eval_eg4_history_tmaze` sets `org.z_hd = 1` and `org.z_grid = ones(4)` before each of the 24 trials. Each trial builds a fresh world with no start jitter, so this is the exact true start pose. It is the same for every arm, so the contrast is unbiased, but the T-maze organism never localizes across trials.
- **Oriented landmark channel is a noise-free compass.** The phase of `landmarks[8:16]` is `heading − grain_ang`, which is absolute heading within about 0.25 of any landmark. All exteroception is noise-free; only odometry is noisy.
- **The `cons` dict is outside the whitelist.** It carries `captured_kind` (a label string) and true `step_disp`. The organism reads only `outcome_shock`. The 139,823 checks are schema checks on `obs`.
- **Lookup table.** None is supplied, but `C_grid_lm` is functionally one. With 8 orthonormal patterns in C^8, `C @ u_k` returns the stored grid phases and the six Stuart-Landau substeps overwrite the pose with them. `M_bank` is a coordinate-indexed grid. The learning rule is a delta rule, not Oja.
- **Innate calibration.** The dead-zone uses the world's landmark kernel width (0.13), and `_update_colony_maps` inverts the world's scent falloff (0.34).
- **"Zero neural networks"** holds only as "no ML libraries, no backprop". `W_bell_arm` is a linear softmax readout and `body_C` is an EP-trained energy network.

## 2. Physics and mathematics

- **Collision.** `_ray_capsule_hit` finds the first entry into each wall capsule exactly for a centre starting outside. The primary move, the slide and the toxin knock-back are all swept, and the 0.96 stop keeps the centre outside. I found no tunnelling path. The verifier tests only the start-to-end chord of each move, not the two legs.
- **Tick count is inflated.** 147,023 = 139,823 + 7,200. The 7,200 is S_dyn phase 1 (180 ticks) carried inside both deep-copied phase-2 worlds: 20 × 2 × 180. Unique verified ticks are 143,423. The same carry-over inflates the 6,130,419 Lyapunov total.
- **Bessel.** The small-κ limit, power series and 9.7.1 factors are correct. At κ = 26 the 16th term is about 1.4e-16, so 15 terms suffice. The asymptotic branch never runs in the experiment (max κ = 11.01).
- **Body EP.** The nudge is the correct von Mises log-likelihood gradient, the force field is a gradient field, and the contrast estimator is right for Hermitian C. The error ratios are 3.999 and 4.000, so O(β²) holds.
  - The gradcheck uses tol 1e-13, 2600 steps, momentum 0.72 on one seed; the runtime uses 1e-8, 1200, 0.76 and has no convergence gate.
  - The action is the mode plus 0.022 rad jitter, not a sample, so the update is effectively reward-modulated Hebbian.
  - The body units have negative excitability and no frequency term; nothing oscillates.
- **Arm EP.** The free phase is a linear map, so `(u⁺ − u⁻)/2β = (onehot(a) − p)/T`. The update is REINFORCE on a linear softmax.
- **Bells.** The update equations match the stated recurrences. Bands 0 (τ = 3) and 5 (τ = 729) are never read by anything.
- **Invariant checks are partly vacuous.** In `verify_bells_and_context_invariants`, the StrikeDepression check simulates its own recurrence, CenteredReading divides two literals (0.95/0.15), and ContextGain multiplies config constants. None of the three calls organism code. Only bell transport and row norm exercise the implementation.
- **Zero-bleed.** In the unit test the far side is uniform, so far corners contribute zero gradient whether or not `conn` gates them; the test passes with `conn ≡ 1`. At runtime bonds floor at `g_min = 1e-6` and partial cuts are common, so bleed is small, not 0.00.
- **Field.** It is the screened Poisson (modified Helmholtz) equation relaxed by diffusion; there is no wave. It is discounted policy evaluation for an unbiased random walk, not the linearly-solvable-MDP optimal desirability. Descent is guaranteed per substep (dt ≤ 1.6/(8D + κmax) < 2/λmax, also with the non-negativity clamp), but only per tick with frozen coefficients.

## 3. Statistics

| Rung | Recomputed | Holm p | What it supports |
|---|---|---|---|
| EG1a | W− = 17, 414/2^20, p = 3.95e-4 | 3.95e-4 | Memory across lives helps (17/3, the weakest rung) |
| EG1b | W− = 0, 2/2^20 | 9.54e-6 | Valence learning is necessary |
| EG2 | W− = 3, 10/2^20 | 2.86e-5 | Landmark coupling is necessary across respawns |
| EG3 | n = 19, W− = 6, 28/2^19 | 1.07e-4 | A second sheet prevents interference |
| EG4 | W− = 0, 2/2^20 | 9.54e-6 | Cue-to-arm mapping learned above chance |

- **Other statistics.** Means, sign tests, the EG1a t-interval and all 11 BH q-values match. I did not recompute the secondary Wilcoxon counts, the bootstrap, or the sign-flip permutation p-values.
- **Idle floor.** A motionless agent scores 0 on every primary and passes none:
  - EG1a: loses to Wiped on 20/20.
  - EG1b: mean −0.10 against EP_Off (8 wins, 9 losses, 3 ties).
  - EG2: never beats DeadReckon.
  - EG3: 4 wins, 8 ties, 8 losses against SingleSheet.
  - EG4: 0/20 against BellsZero.
  
  Two controls sit at the idle floor (EP_Off mean 0.10, SingleSheet median 0.0).
- **Rotations are a no-op.** `_seed_rotations` rotates world and start pose together, so in the birth frame every wall sits at `R(−h_local)(p − s)` regardless of `rot`. The maze is axis-aligned to the atlas lattice on every seed in EG2/EG3/EG4/S_dyn and at exactly 45° in EG1. For EG2–EG4, fresh seeds vary noise, textures, bank permutation and cue order, not geometry.
- **Timeline.** Lock to parity receipt is 159 s for the cohort plus two probe runs. That is tight but plausible by my estimate; `duration_s` would confirm.

## 4. Confounds and overclaims

- **EG2 does not isolate drift.** Respawn teleports the agent to the start, and `begin_new_life` does not reset pose. The DeadReckon arm therefore begins trials 2–4 with an arena-scale pose error it can never correct, at any noise level, including zero.
  - Its mean pose error (1.241) equals the start-to-goal distance (1.245). Drift at σ_gyro = 0.058 per tick would also be large, so the two are not separable from this run.
  - S4 inherits the same confound.
- **EG3 does not implicate the bells.**
  - The control changes sheet count; at M = 1 the gain code is skipped. No arm has two sheets without bells.
  - Room identity is sensed directly from a room-unique landmark 0.28 from the start.
  - S6 is null, and S7 is 19 exact ties.
  - `direct_override` can switch sheets regardless of gains.
  - In at least one seed the intact arm never switched sheets.
- **EG4 lesion is a bundle.** `zero_bells_and_wc_now` holds the whole feature vector at zero for the rest of the trial. The choice is then a coin flip, and `W_bell_arm` never learns (0.478, same as EP_Off at 0.488). Intact at 0.744 is above chance, but bells are not separated from the `z_wc` latch, which holds the cue directly.
- **Untested bell components.** Strike depression shows no effect anywhere (S7, S10). ContextGain is never ablated.
- **EG1 scope.** Only 5 of 24 interior walls remain. The start heading (π/4) points exactly at the goal and the default thrust is forward, which raises the Wiped arm's floor. The intact arm's zero toxin hits may reflect the diagonal route.

FINAL VERDICT: PASS_WITH_NOTES

The pass covers the five contrasts as coded. I would not record EG2 as a drift result, or EG3 as a bells result, until notes 1–3 are addressed.

BLOCKING: None. No finding overturns a preregistered contrast or gate.

NON-BLOCKING:
1. EG2: narrow the claim to "landmark anchoring is necessary to reuse the map across respawns". Alternatively, add a matched control on new seeds, labelled exploratory: a dead-reckon arm given the pose reset EG4 gets, or a zero-noise arm.
2. EG3: rename as a two-sheet atlas result, or add a two-sheet arm with `enable_slow_bells=False`.
3. EG4: add bells-only and latch-only lesions, and disclose the per-trial pose reset.
4. Seed rotation is unobservable to the organism; drop "eliminating grid-axis bias" and state that EG2–EG4 geometry is fixed.
5. Three of five "Lean invariant" checks and the zero-bleed test do not test the implementation; the runtime bond floor is 1e-6.
6. Correct the totals: 143,423 unique ticks; the Lyapunov substep count is also inflated.
7. Naming: screened Poisson, not wave or Helmholtz; overdamped units, not oscillators; arm "EP" is REINFORCE; `C_grid_lm` is a learned associative table trained by a delta rule.
8. Strike depression, ContextGain, and bands 0 and 5 have no demonstrated role.
9. EG1 is a mostly open arena with the start heading aimed at the goal.
10. Hygiene:
    - Sanitize `cons` before it reaches the organism.
    - Gate EP convergence.
    - `slam_phase_deadzone` and `hunger` are dead.
    - Docstrings disagree with code (3 vs 4 braids; 0.55/1.45 vs 0.65/1.35).
    - Derived seeds collide: `seed*10+31 == (seed+3)*10+1`.
    - `_ray_circle_rim_hit` blocks all directions at the rim (unreachable here).
    - The report prints `9.540e-06` for 9.537e-06.
    - `zero_gps_obs_all_ok` is only `count > 0`.