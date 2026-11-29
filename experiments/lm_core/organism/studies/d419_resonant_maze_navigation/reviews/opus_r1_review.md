# Stage 4B (`d419_resonant_maze_navigation`): Adversarial Audit

**Basis.** I audited only the bundle and executed nothing. Several items are not in the bundle and are unverified: `results_d419.json` (the raw per-arm records), `results_dev.json`, the `web/` JavaScript, the d414 `normalize_frame_record`, the bootstrap CIs, the sign-flip permutation p-values and the Lyapunov substep total.

**Bottom line.** The code, the statistics and the lock are sound. The causal designs for MZ3 and MZ4 are clean. Three of the five primary contrasts (MZ1, MZ2a, MZ2b) would also be "CONFIRMED" by an agent that never moves. The navigation evidence for those three rungs comes from the secondary contrasts, not the primaries. `REPORT.md` also contains several false mechanism statements.

---

## 1. Graph search, ML libraries, bare asserts: PASS (with one framing note)

- **Imports.** The core files import only `numpy`, `numba.njit` and `scipy.stats.t`. `scipy.special.i0e`/`i1e` are used only inside the verification routine.
- **No search structures.** There are no queues, open/closed sets, parent pointers, heaps, `deque` or `csgraph` anywhere.
- **No bare asserts.** Every guard goes through `_require` (which raises `ValueError`), so behaviour is the same under `-O`.
- **The AST audit is lexical.** It would not catch a hand-written BFS with neutral names. Reading the code line by line, no such search exists.
- **[Major] The ψ field is a global planner.** `_nb_relax_wave_field` is gradient (Jacobi-type) iteration of the system (D·L_g + diag κ)ψ = S on the 24×24 grid graph, where the edge weights are the learned conductances.
  - −log ψ is a soft (log-sum-exp) graph distance. It is the sum-product analogue of Bellman–Ford relaxation, and Bellman–Ford is on your own forbidden list.
  - Each tick runs 40–80 substeps, which spreads information across the whole grid every tick.
  - This is the classical harmonic-potential / navigation-function family of planners.
  - "Zero graph search" is true of the code. "Purely local physics, not planning" is not true of the computation.

## 2. No wall blueprint or reward label reaches the organism: PASS

- **`observe()`** returns `ablation_class, manifold_mode, step, pos, vel, heading, whiskers, whisker_dists, whisker_range, sensory_banks, goal_pos, arm_beacons, cue_phasor, distractor_pulse, nutrient_local, toxin_local, viability, last_outcome, starved`.
  - No wall coordinates, wall IDs or preset name.
  - `world.walls` is read only by `_update_whiskers` (ray casts that return distances) and by `get_dish_snapshot` (UI only).
- **`ResonantMazeOrganism.step()`** reads only obs fields, its own state and the fixed sensor geometry `WHISKER_DIRS`.
  - `observe_consequence` reads only `cons["reward"]`.
  - `cons` also carries `captured_kind` and `wall_contact`. Both are unused; drop them or schema-check `cons`.
- **Birth state.** `gx, gy = np.ones(...)`, and `reset_for_new_trial` refills them with 1.0. ✓
- **T-maze reward label is hidden.**
  - `_active_goal_pos` returns `None` and chemical sensing is off.
  - Entities are never exposed.
  - The `arm_beacons` order is fixed regardless of the cue.
  - The world's jitter RNG draws do not depend on the cued arm.
  - `last_outcome` is nonzero only after a capture, which ends the trial. ✓

**Notes on this section:**
- **[minor] `verify_zero_oracle_obs` checks the schema, not information flow.** It filters key names on a static schema, once per task (`goal_pos` passes because "goal" is not a forbidden token). Code inspection, not this check, is what rules out leaks.
- **[Major] The distractor is anti-informative.** `distractor_pulse` always points to the opposite arm of the cue. It ends at step 10, before the WC-zero trigger, so it is not a leak. But it explains why Passive_NoLatch scores 20/120 = 0.167, below chance: a latch dominated by the most recent input follows the distractor. S10 (Intact − Passive = 0.833) is therefore inflated relative to a random-distractor design.
- **[Major] The cue→arm mapping is hard-wired.** Cue channel k → `wc_arms[k]` → source weight on `arm_beacons[k]`. The organism holds one bit; it never learns the association. This is a "cued delayed choice with a pre-wired mapping", not delayed-match-to-sample in the animal sense.

## 3. Wave-field mathematics

| Item | Verdict |
|---|---|
| E[ψ] | ✓ ∂E/∂ψ_u = DΣg(ψ_u−ψ_v) + κψ_u − S_u = −rhs_u. This is exact gradient flow, and E is strictly convex because κ ≥ 0.065. |
| Gershgorin/CFL bound | ✓ λ_max ≤ 2DΣg + κ ≤ 8D + κ_max (g ≤ 1 is enforced by the regrowth clamp, the multiplicative cut and the init). dt = 1.6/L < 2/L gives strict descent. The `nv<0→0` clamp is a projection, and projected gradient descent with step < 2/L still descends. **So "0 violations in 3,152,280 substeps" is a theorem, not a finding** (an implementation check). |
| Discrete Maximum Principle | ✓ for the steady state. A is an irreducible nonsingular M-matrix (κ > 0, g ≥ 1e-6), so ψ* > 0 with no local maximum except at sources. **[Major] The docstring's "zero interior local minima" is false.** ψ* is sub-harmonic away from sources, so minima are allowed, and they occur exactly at dead-end pockets. The guarantee also does not cover what the controller follows: Φ = log ψ − β·h − 2.2·toxin can have spurious maxima, and ψ is a non-converged transient (Act is allowed at rel_res ≤ 0.095 and forced after two Think ticks). |
| Positivity of the explicit step | [minor] Positivity needs dt(DΣg+κ_u) ≤ 1. With dt = 1.6/(8+κ_max) this fails once κ_max > 8/3, and toxins reach κ ≈ 4.15. The clamp can then fire, producing log(1e-300) ≈ −690 spikes. Descent is unaffected. |
| `_nb_bond_weighted_grad` | **[Major] "Zero look-through" is overclaimed.** Each corner's own stencil is gated (g > 0.02 ✓). But: (a) the 0.02 floor in `bw` lets cut-off corners contribute up to about 6% of the blend; (b) for a diagonal corner the code multiplies `gx[min(ii,ci),cj]·gy[ci,min(jj,cj)]`. Those are the two bonds touching the anchor, not a path to (ii, jj). At L-shaped wall junctions or wall ends, a walled-off diagonal corner gets full weight (up to its bilinear weight, ≤ 0.25). The effect is small and shared by all arms. |
| Regrowth vs cut | ✓ On the same ray they do not overlap: the clear capsule ends at dk−0.095 (radius 0.044) and the cut disk sits at dk+0.020 (radius 0.068). That is 0.115 between centres against a combined reach of 0.112, a 0.003 margin. Cross-ray overlap near wall tips creates a cut/regrow equilibrium; this is benign. |
| Feelers, φ, R=φψ | Display only. Control uses a one-point gradient. φ never enters control, yet REPORT §7.2 lists it as navigating. φ also accounts for about a third of the Lyapunov substep count. |

## 4. Bessel series and centred ±β EP: PASS

**Bessel (A&S 9.7.1):**
- The term ratio is a_k/a_{k−1} = ((2k−1)² − 4ν²)/(8zk). For ν=1 this gives I₁ ~ e^z/√(2πz)·(1 − 3/(8z) − 15/(128z²) …). The code's `(sq−4)·inv_8k/m` sign is correct ✓.
- The prefactor cancels in the ratio, and log I₀ = κ − ½log(2πκ) + log p₀ ✓.
- The small-κ branch is correct, and the power-series branch has all-positive terms (no cancellation) ✓.
- My own estimate of the 13-term truncation at κ = 18.01 is |t₁₃| ≈ e^−27.8 ≈ 9e-13, consistent with the reported log error of 5.29e-13.
- **[minor]** The engine docstrings claim "< 1e-13 for all κ". The log-I₀ error is 5.3e-13 (only the ratio error, 6.0e-14, meets 1e-13). REPORT's "κ ∈ [0,100]" means 13 sample points, not a sweep.

**EP derivation (redone independently):**
- ∇_z̄ log p = (1/T)[target − r_over_k·z̄/T], which matches `scale_mean` ✓.
- The chain rule to each z_o is conj(c_o)·g, which is exactly the code's `acc_r/acc_i` ✓. The force sign corresponds to F = E + βℓ ✓.
- With E_coup = −½zᴴCz and the Hermitian pair (a ± ib): −∂E/∂a = Re(z_i z̄_j) and −∂E/∂b = Im(z_i z̄_j). So `g_EP` real/imag is the centred EP estimate with factor 1 ✓.

**Gradcheck table is self-consistent:**
- The L2-error ratios recompute to 3.9965 and 3.9991.
- The implied ‖FD‖ = l2/rel = 0.5275 is identical across all three rows.
- cos ≈ 1 − rel²/2 reproduces 0.999999863, 0.999999991 and 0.999999999.

**Notes on this section:**
- **[minor]** `max_ep_relax_res_all = 1.000e-06` equals the tolerance at three significant figures, so it cannot be told apart from non-convergence. Report how many relaxations hit `max_steps`.
- **[minor]** The Hermiticity error is exactly 0 by construction (the 0.5(U+Uᴴ) symmetrisation and the real-scalar rescale), so that gate cannot fail.
- **[Major] EP's effect on behaviour is untested and probably near zero.**
  - `target_dir` is the executed, jittered direction, so the directional part of the gradient comes only from the 0.028-rad jitter.
  - The radial part (|z̄|) is erased because thrust is normalised to unit length.
  - No contrast ablates EP.

## 5. Causal validity of the five contrasts

| Rung | Valid intervention? | Finding |
|---|---|---|
| MZ1 | Yes | **The baseline is degenerate.** Reactive is greedy beacon-following and is provably trapped by a cup facing away from the goal. It ends with terminal V = 0 and SD 0 in 20/20 seeds (1.0/0.012 → starves at about tick 84). Its gain also differs (1.50 vs 1.65), and it can never use the 4.8× cheaper Think tick. |
| MZ2a | Yes | Reactive gives −1.152 = 96 × 0.012 in all 20 seeds. It is stuck at the first baffle from tick 1 and never senses a nutrient or toxin. |
| MZ2b | Yes (a proper ablation) | FrozenMap falls into the same trap: −1.1545 = 1 Think + 96 Act, 0 goals, SD 0. **MZ2b = MZ2a + 0.0025 in every seed (I checked all 20).** The five-rung family therefore has four distinct outcomes. |
| MZ3 | Yes; the strongest design (a bit-exact twin fork that deep-copies the organism, world and RNG) | A path of 0.40 vs 2.81 per capture shows the shortcut really is used. "Insight" is overstated: the gap lies within whisker range of the post-Phase-1 position, so it is sensed, not inferred. "StaticMap" is a mislabel (cutting continues). Phase 1 runs with starvation off, which REPORT does not say. |
| MZ4 | Yes | Trajectories are identical up to the trigger. After the WC zero, 60/120 trials are correct, exactly chance, so the memory is carried causally by `wc`. The permanent clamp plus a target jitter redrawn every tick adds roughly 0.17 net-V of dithering per 6 trials (from the per-seed fit: ~0.76 per wrong trial, intercept ~0.17). `n_wc_zeroed` is not reported; it should be 120/120. |

### The main finding: a null agent passes three of five rungs

Think costs 0.0025 per tick, and any organism may choose Think on every tick. An agent that never moves would score:

- **MZ1:** terminal V = 1.0 − 180 × 0.0025 = 0.55 > 0 in 20/20 seeds → **CONFIRMED**, p = 1.9e-6.
- **MZ2a/b:** net V = −0.90 against −1.152 / −1.1545 → 20/0/0 → **CONFIRMED**, with a smaller p than the real organism (15/0/5). **9 of the 20 Intact MZ2 runs score below this motionless agent.**
- **MZ3** (−0.5 vs +1.09) and **MZ4** (−1.65 vs −1.59) correctly fail a null agent.

So MZ1, MZ2a and MZ2b do not test navigation. The navigation evidence for those tasks is S1 (captures 20/20 vs 0/20) and S3 (goals 3.95 vs 0). Both are robust, and an idle agent would fail both.

### Other metric artifacts

- **[Major] MZ2 net V collapses for starved runs.** "Unclamped net viability" for any starved run comes out near −V₀ no matter how many goals were taken. The five MZ2a "losses" are Intact runs that captured 1–3 goals and then died on a toxin overshoot.
- **[Major] Ties counted as wins/losses.** Some wins and losses (+0.0005, +0.001, −0.001; for MZ2b +0.0015, +0.003, +0.0035) are smaller than one Act tick's cost. With a 0.012 equivalence band, both MZ2a and MZ2b become 13/3/4 (still significant).
- **[Major] S2 "steps saved" is a censoring artifact.** It is 180 minus Intact's steps, and 180 is the sentinel value `first_capture_step = max_steps` for an agent that starved at about step 84. REPORT §4.1's "180.0 (timeout)" is false for Reactive.
- **[Major] MZ3/MZ4 "net viability" is not viability.** It is cumulative reward minus cost; actual viability is capped at 1.5.
- **Vacuous invariants presented as runtime evidence.** None of these can fail as written:
  - the Lyapunov count (a theorem);
  - the Hermiticity error (by construction);
  - `think_and_act_both_active` (step 1 forces Think, and the streak cap forces Act);
  - `zero_oracle_obs_ok` (a static schema check);
  - Python `-O` parity (there are no asserts to strip).

  The checks that could genuinely fail are the Bessel check, the EP gradcheck, the DP Wilcoxon unit check and the pooled-vs-single-seed determinism check.

## 6. Arithmetic: every number I could recompute matches

| Quantity | Recomputed | Status |
|---|---|---|
| MZ1 mean / SD / median / t-CI / LOO | 1.00125 / 0.167652 / 1.03775 / [0.922787, 1.079713] / [0.989711, 1.015447] | ✓ |
| MZ2a mean / SD / W/T/L / LOO | 0.591225 / 0.701767 / 15/0/5 / [0.521184, 0.640342] | ✓ |
| MZ2b | 0.593725 = MZ2a + 0.0025; same SD; 16/0/4 | ✓ |
| MZ3 mean / SD / median / LOO | 9.10215 / 1.703563 / 9.44325 / [9.017132, 9.338316] | ✓ |
| MZ4 mean / SD / LOO | 2.400675 / 0.602240 / [2.318342, 2.478184] | ✓ |
| Exact Wilcoxon, MZ1 / MZ3 / MZ4 | 2/2²⁰ (the floor at n = 20) | ✓ |
| Exact Wilcoxon, MZ2a | W⁻ = 31.5 (tie at ranks 2–3). Subsets of {1..20} with sum ≤ 31: 2375 − 162 = 2213 (distinct-part partitions). Tie adjustment adds 77 (partitions of 29 into distinct parts from {1, 4, …, 20} = 41 + 36). That gives 2290 one-sided → **4580** two-sided. | ✓ |
| Exact Wilcoxon, MZ2b | W⁻ = 29, no ties: 1739 − 86 = 1653 → **3306** | ✓ |
| Sign tests | 2·21700/2²⁰ = 0.041389; 2·6196/2²⁰ = 0.011818 | ✓ |
| Holm (m = 5) | 9.537e-6 for three rungs; 0.0063057 for MZ2b and MZ2a (MZ2a raised by the monotonicity step) | ✓ all rejected |
| BH (secondaries) | 2.119e-6 for nine contrasts; 0.31626 for S5 | ✓ |
| Aggregates | MZ2 goals 3.95 / 4.00; MZ3 goals 30.6 / 6.05; MZ4 WC0 60/120, Passive 20/120; Think 220.1, Act 555.2 (median 605) | ✓ |

**[minor] Display inconsistencies.**
- The same exact p (2/2²⁰) is printed as 1.907e-06 (Wilcoxon) and as 1.910e-06 (sign and permutation, which were rounded to 8 decimals first).
- Holm prints 9.540e-06 against an exact 9.537e-06; BH prints 2.120e-06 against 2.119e-06.
- The Lyapunov substep total is inflated: Phase-1 counters are deep-copied into both MZ3 arms, and φ contributes about a third.

## 7. Provenance and observatory security

**Provenance**
- ✓ All seven code hashes and the `seed_disjointness.json` hash in `PREREG_LOCK.json` match the live-disk checksums. The lock's own SHA matches what REPORT cites. The `results_dev.json` hash is self-reported only (it is not in the disk checksum list).
- ✓ The dev seeds (41901–41903) and the 20 fresh seeds (41911–41930) do not overlap.
- ✓ The `python3` vs `python3 -O` runs are identical, and the pooled seed-41911 result exactly matches the single-seed rerun.
- **[Major] The lock's timing is self-attested only.**
  - The study directory is untracked in git (`??`), and nothing external anchors the lock before the fresh run.
  - The pipeline is deterministic, so a lock written after iterating on fresh seeds would look identical.
  - Call it a "locked protocol" until the lock hash is committed or published before a rerun.
- **[minor] The timing is tight.** Lock at 01:38:49 to the parity receipt at 01:39:48 is 59 s. That window has to cover a second disjointness scan of about 20k files, a cohort of roughly 38k ticks on two workers, and two serial single-seed subprocess runs. Confirm with `duration_s` in `results_d419.json`.
- **[minor] Fresh seed 41911 is the hard-coded default** in the observatory, server, replay generator and gradcheck. Neither the fresh-file scan nor the disjointness scan (which skips its own package) checks these files. This is a name collision only: confirmatory episodes use derived seeds and per-seed rotations, so nothing was previewed. Use a dev seed as the default anyway.
- **[minor] `overall_pass` is written before the parity check.** If parity failed, the results file would still say `true` (the process itself would still exit with an error).

**Server.** No blocking issues for a localhost development tool.
- ✓ Binds to loopback by default.
  - The Host allowlist stops DNS rebinding.
  - The Origin allowlist stops cross-site WebSocket and POST requests, and `null` Origins are rejected.
  - JSON Content-Type plus no CORS means no simple-form CSRF.
  - NaN/Infinity literals are rejected, `StaticFiles` is path-safe, and each client send has a timeout.
- **[minor] `/api/replay/load`** reads the whole body before its 8 MiB check, so a local client could exhaust memory.
- **[minor] The WebSocket handler catches only `ValueError` and `RecursionError`.**
  - `{"n":[1]}` raises `TypeError`, and `"n":1e999` parses to inf and raises `OverflowError` on `int()`.
  - Either one drops that connection. Locks are released properly, so the server does not deadlock.
- **[minor] Weak boundaries.**
  - Any localhost port is accepted as an Origin.
  - `--host 0.0.0.0` would make the Host check meaningless.
  - `step` runs up to 16 organism ticks synchronously on the event loop.
  - Replay frames are rebroadcast without validation, and XSS safety depends on the web UI, which is not in the bundle.
- **[minor] Gaps in `verify_observatory.py`.**
  - It launches Chrome with `--no-sandbox`.
  - It tests only the Host 403; the Origin rejection, the 413 path and NaN rejection are untested.
  - Screenshots are not checked for blank canvases.
  - It uses a random free port, yet REPORT says 18419.

## 8. REPORT.md: claim calibration

**Must be corrected before REPORT.md is cited (these are false or contradicted by the code):**
1. **§7.2: "the 144-oscillator body integrates sensory, wave-readout, working-context, and motor phases."**
   - The 16 "manifold" units and the 64 pacemakers are display-only; `body_C` is 64×64.
   - Motor–hidden coupling starts at 0. Sensory and WC inputs therefore cannot reach the motors until EP writes some coupling, which never happens in MZ1 or MZ4.
   - The motor command is the hand-built sum 1.65·∇Φ̂ + 0.58·whisker + toxin + nutrient terms. It passes through damped units that never oscillate (no ω term, negative excitability) and act as a low-pass identity map.
2. **§7.2 credits fatigue with detour navigation.** S5 is null (12/8, p = 0.32; goals 3.95 vs 4.00). It also lists φ, which is display-only.
3. **§2.2 #1 says `observe()` exposes "only" a list** that leaves out the global goal beacon (`goal_pos` plus the bank-0 goal signal), `viability` and `last_outcome`. This contradicts §7.1.
4. **§4.1 Reactive "180 (timeout)" and S2 "121.45 steps saved"** are sentinel artifacts.
5. **"Tolman shortcut insight"** should read "map update after the opening is sensed".
6. **Engine docstrings:** "zero interior local minima", "zero look-through" and "< 1e-13" are all inaccurate (see §§3–4).

**Misleading names to relabel in any paper:**

| Name used in the code or REPORT | What it actually is |
|---|---|
| Standing wave / diffraction / resonance | Diffusion relaxing to a static screened-Poisson field |
| Place-oscillator lattice | A scalar conductance grid |
| Anti-Hebbian depression | A cut triggered geometrically by whisker contact |
| FHN | A leaky occupancy trace |
| Sp(2)↔SO(4) | A fixed 28° skew-and-scale of a 2-vector |
| Exact O(β²) | An empirical ratio of about 4 |
| `plan_success_rate` | A cosine alignment |
| `ep_invariant_ok` | Actually tests the wave Lyapunov count |

**Generator hygiene.**
- `generate_report.py` says "never hardcoded!" but hard-codes "20/20 fresh seeds across all 4 tasks", the NoRegrowth `0.00` cell, "port 18419" and all of §7.
- Absolute `/Users/parzival/...` paths are embedded in REPORT and the artifacts; strip them before publishing.

**What REPORT gets right:** it reports the NoFatigue result as non-significant, marks the exploratory arms, and discloses the GPS-like position and goal-beacon inputs in §7.

---

## Overall verdict: **PASS_WITH_NOTES**

**Blocking findings: none.**
- No wall blueprint or reward label reaches the organism.
- There is no graph-search or ML code and there are no bare asserts.
- The Bessel series, the EP derivation and the CFL/Lyapunov bound are correct.
- Every statistic I could recompute matches, including both non-trivial exact Wilcoxon counts (4580 and 3306).
- The lock hashes match the disk, so the five rungs are validly CONFIRMED as specified.

**Major non-blocking notes** (fix before the result is cited externally; a headline of "5/5 CONFIRMED" must not be read as five independent navigation confirmations):
- **M1. Null-agent pass.** MZ1, MZ2a and MZ2b would be confirmed by a motionless agent. Their baselines are deterministic and provably trapped, and the Reactive arm is barred from the cheap Think tick. The navigation evidence there is S1 and S3.
- **M2. Redundant rungs.** MZ2b equals MZ2a + 0.0025 in every seed.
- **M3. Metric artifacts.** Starved-run net V collapses to about −V₀, S2 is censored, and "net viability" is mislabelled.
- **M4. REPORT mechanism overclaims.** Items 1–6 in §8.
- **M5. Framing.** "Zero graph search / local physics" versus what is computationally a diffusion navigation function.
- **M6. Unanchored lock.** The lock's timing is self-attested only.
- **M7. Untested components.** Vacuous invariants are presented as evidence, and EP's effect on behaviour is untested.
- **M8. MZ4 design.** The distractor is anti-informative, and the cue→arm mapping is hard-wired.

**Minor notes:** the gradient leakage and diagonal-gating bug, transient positivity under toxins, the Bessel docstring, `max_ep_relax_res` sitting at the tolerance, the p-value rounding display, double-counted counters, `n_wc_zeroed` and `n_resolved` not reported, the server exception and body-size hardening, the verification gaps, and the hard-coded REPORT strings and absolute paths.

**What the data supports:**
- Using a conductance map learned only from whisker contacts, a screened-Poisson navigation field lets the agent detour around unmapped barriers that trap greedy beacon-following (S1 20/20, S3 20/0/0).
- In a bit-exact twin fork, it exploits a newly opened gap once it senses it (MZ3, S6, S7).
- With a hand-wired bistable one-bit latch, it makes 120/120 correct cued T-maze choices, against 60/120 (chance) after the latch is erased mid-corridor (MZ4, S8).

**Cheap fixes for the next pre-registration:**
- Add a motionless agent and a wall-follower as floors for every primary contrast.
- Use goals and survival time as the MZ1/MZ2 primaries.
- Add an EP-off arm.
- Report `n_wc_zeroed` and `n_resolved`.
- Commit the lock before the fresh run.