# Independent `claude-opus-5-5` Adversarial Audit Report — Stage 2 (`d414_resonant_amoeba_observatory`)

## Audit Execution Telemetry
- **Prompt File:** `reviews/opus55_audit_prompt.txt` (`446263` bytes `< 460,000` bytes)
- **Raw Output File:** `reviews/opus55_audit_raw.json`
- **Invocation Count:** `1`
- **Model:** `claude-opus-5-5`
- **Session ID:** `2ef32f9b-6f0e-4f07-8543-4b767905dcb8`
- **is_error:** `False` (`subtype=success`, `terminal_reason=completed`)
- **num_turns:** `1`
- **Output Tokens (Total):** `90467` (Visible text tokens: `8348`, Thinking tokens: `82119`)
- **Input / Cache Tokens:** `input_tokens=2`, `cache_creation_input_tokens=239209`, `cache_read_input_tokens=3474`
- **Total Cost (USD):** `$3.7237148`
- **Duration (ms):** `846148` (API: `845569`)
- **Verdict:** `VERDICT: REVISIONS REQUIRED`

---

# Independent adversarial audit: Stage 2 `d414_resonant_amoeba_observatory`

**Scope.** I audited only the verbatim packet in your message. I read and changed no files. Several referenced items weren't in the packet, so findings that depend on them are marked unverifiable:
- `check_seed_disjointness.py` and `run_d414_dev.py`
- `tests_e2e/` and its execution results
- `web/css/` and `web/vendor/`
- the screenshots
- the full per-seed blocks of `confirmatory_results.json`

**Summary.** There are no CRITICAL findings. The numbers are internally consistent, the statistics code is correct, and the preregistered rules are implemented as written. But 8 MAJOR findings undermine either how the confirmed results should be read or whether the observatory meets its acceptance criteria. Revisions are required.

**What holds**
- **One shared engine.** `AmoebaObservatorySession.step` runs the same loop (observe, step, act, observe consequence) as the WORLD-2 intact arm, and the adapter wraps the same classes.
- **Statistics are correct.**
  - The exact Wilcoxon and Holm step-down are implemented correctly.
  - I recomputed the Holm adjusted p-values: `1.91e-6×10 = 1.91e-5`, R10 `5.72e-6×4 = 2.288e-5`, R8 `1.526e-5×3 = 4.578e-5`, R6 `2.67e-5×2 = 5.34e-5`.
  - The sign tests check out: `19/1 → 4.005e-5`, `17/3 → 2.577e-3`, `18/2 → 4.0245e-4`, `18/1/1 → 7.629e-5`.
  - The R1 t-interval `[1.3080, 2.2188]` checks out.
  - The AGENCY-2 means `3.799 / 2.895 / 2.645` and distinct-value counts `3 / 4` match the per-seed values.
  - The REPORT §6.2 per-seed numbers match the JSON. Losing seeds are disclosed.
- **No AI and no neural networks.** No such imports exist; `scipy` is used only for the t quantile.
- **No goal-vector shortcut to movement.** `_compute_act_thrust` ignores `goal_vec`.

---

## CRITICAL
None.

---

## MAJOR

**MAJ-1: AGENCY-3's R9 null doesn't match the action budget**
- **Evidence:**
  - In `eval_agency_3._run_episode`, the `open_loop` arm sets `dec["mode"] = "act"` unconditionally for every tick `t >= 20`.
  - Pre-flip "think" ticks had zero `thrust_vec`; the code replaces them with `org.current_motor_thrust(...)`.
  - So the null acts on all 36 ticks after the flip. That costs `36 × 0.0120 = 0.432`, versus `0.090` if those ticks were spent thinking.
  - The arms are identical before t=20 (same clone seed, same world), so all of R9 arises after the flip, where this cost gap sits.
  - The cost gap alone could explain up to 0.342 of R9's `+0.460844`. At the roughly 24% act rate the organism shows in AGENCY-1, it's about 0.26.
  - Act counts for AGENCY-3 aren't logged, so the gap can't be bounded from the artifacts.
- **Mismatch with the preregistration:** it calls this column "Matched-Budget Causal Nulls" and this arm a "pre-flip script". The locked code is neither.
- **Fix:**
  - Disclose this in the REPORT.
  - Report act counts per arm and a cost-adjusted R9.
  - A corrected null needs a preregistered amendment run on new fresh seeds. Don't re-run 3001–3020 with a changed null.

**MAJ-2: AGENCY-3 revaluation is announced by the world and carried out by a hand-written rule**
- **The world tells the organism about the flip.** `PetriDishWorld.observe()` sends `polarity_flipped=True`, `flipped_phasor`, and `flipped_reward=-0.35`. `step()` passes these to `revalue_on_polarity_flip`.
- **What that function does:**
  - **(a)** It makes 10 updates to the reward weights `w_r` toward the reward value it was handed.
  - **(b)** It rewrites rows of the context weights `W_ctx` based on what the designer knows each register bank means: `W_ctx[0:4]` is goal, `[4:8]` is nutrient, `[8+q]` is toxin. The rule uses fixed gains `4.5 / 3.2 / 0.6`, an offset of `0.65`, and thresholds `coh_nut >= 0.35`, `coh_goal_nut > 0.92`, `coh_goal > 0.15`, `coh_tox > 0.35`.
  - **(c)** It emits a flash with a fixed intensity of `0.90`.
- **Effect on the contrasts:**
  - `A3_ObsReplay` forces `polarity_flipped=False`, so R10 partly measures whether the organism received the flip signal.
  - `WCZero` and `EligZero` mostly measure switching off step (b); both skip it via explicit flag checks.
- **Disclosure:** REPORT §7.1 doesn't mention this signal channel. "Autonomous Closed-Loop Consequence Revaluation" and "strictly from … coupled-oscillator resonance" both overstate what happens.
- **Fix:**
  - Disclose this and rename the mechanism to "signaled revaluation".
  - Any autonomy claim needs a preregistered arm where the flip can only be detected through sensory bearings and outcomes.

**MAJ-3: The WORLD-1 primary test can't fail**
- **The statistic is never negative.** `R1_W1` is the minimum over episodes of `np.linalg.norm(...)` values. A Wilcoxon test of 20 non-negative values against zero always returns the floor `2/2^20 = 1.91e-06` whenever all values are positive.
- **The divergence is forced.** The arms differ only by a harness-forced thrust at t=0:
  - intact uses `GENERATOR_DIRS[a0]`;
  - the permuted arm uses `GENERATOR_DIRS[(a0+1)%4]`;
  - the open arm uses zero thrust.
  World kinematics guarantee the observations diverge for any agent.
- **The one real gate is easy.** The only substantive criterion is `>= 0.05`, and the observed minimum is `0.833725`, 16.7× above it.
- **Fix:** reframe WORLD-1 in the REPORT as an integration/sanity check and remove the inferential language around `p = 1.91e-06` / Holm `1.91e-05`.

**MAJ-4: The live "Swap Manifold" button partly triggers a scripted world penalty**
- **The world deflects any agent.** In `PetriDishWorld.apply_action`, when `cfg.manifold_mode == "wrong"`, the world rotates every Act thrust by `delta_hol = 0.55 + 0.12*curv`. This doesn't depend on the organism's state, so any agent would be deflected by at least 0.55 rad.
- **The geometry is mostly decorative in matched mode.** There `delta_hol = 0`: the gauge field has no effect on motion, only on `_holonomy_phase` (sensory channels 12–15).
- **The swap changes the world too.** `apply_command("set_manifold_mode")` changes the organism's transport, which is a genuine effect. It also changes the world's generators and curvature grid, mixing up world geometry with the organism's internal model.
- **The inspection report credits the wrong thing.** Scenario 7 attributes the trajectory change to "Lie transport mismatch".
- **Fix:**
  - Keep world geometry fixed during the swap.
  - Remove the flag-keyed deflection, or make it depend on the organism's actual transport error.
  - Disclose this in the UI and REPORT.
- **Scope:** THOUGHT-3 is unaffected.

**MAJ-5: Clock-driven animations violate the "zero fake animations" criterion**
- **What's clock-driven.** These are keyed to `performance.now()` and keep running while paused:
  - `petri_view.js`:
    - `_drawGoal`: `1+0.14*sin(nowSec*3.4)` and `rotate(nowSec*0.9)`
    - `_drawNutrient`: `sin(nowSec*2.8)`
    - `_drawToxin`: `rotate(-nowSec*0.55)`
    - `_drawDistractor`: rings driven by `(nowSec*1.4)%1`
    - the feeler bead: `(nowSec*1.9)%1`
    - the amoeba nucleus: `1+0.08*sin(nowSec*4)`
  - `brain3d.js`:
    - the constellation ring: `0.55+0.25*sin(nowSec*4.5)` and `rotation.y = nowSec*0.7`
    - the rotating starfield
    - a constant base filament flow of `0.35`, applied regardless of torque
- **What it contradicts:**
  - the acceptance criterion;
  - your creative note ("every visual driven 100% by the real … physics");
  - the header comment in `petri_view.js`.
- **Fix:** drive these from physics fields (pacemaker phase, `g_roll`, `telemetry.t`, onset `r`), or freeze them when paused, or remove them.

**MAJ-6: The browser inspection doesn't show smoothness and describes behavior the code can't produce**
- **(a) The frame-rate figures count callbacks, not redraws.** "rAF FPS 37.59 / 60.70 Hz" measures animation-frame callbacks, not actual redraws:
  - `PetriView.render` returns early unless 180 ms have passed, on any GPU setup, so the dish repaints at most about 5.6 Hz.
  - The inspection used SwiftShader (software GL, `isSoftwareGL`), where `Brain3D` repaints at most about 3.6 Hz when idle, at pixel ratio 0.3, without the bloom composer, alternating frames with the dish.
  - `_applyFrame` also waits at least 95 ms between frames.
  - The production GPU path with bloom was never inspected.
- **(b) The animation-delta metric can't detect frozen physics.** The "frame-to-frame animation delta" would be satisfied by the MAJ-5 clock animations alone.
- **(c) Scenario 5 can't happen.** It says "feelers visibly route around the newly dropped distractor and adjacent toxin". `_decode_feelers` depends only on `_x_plan`, which comes from `U_start`, `U_goal`, and `M_gens`. No entity positions enter the planner, and the distractor reaches the organism only as `_distractor_pulse`, a non-spatial signal on channels 12–15.
- **Fix:**
  - Re-inspect on a GPU path, or disclose that the software path was used.
  - Measure actual paint rate, and compare paused physics against running physics.
  - Remove unsupported claims.

**MAJ-7: The C4 "coupling filaments" aren't couplings, and 16 of the 144 "oscillators" are constructed**
- **C4 doesn't feed back into the dynamics.** `_c4_g` never enters `_amoeba_substeps_nb`, `body_C`, or `W_seq_c`. Its only effect on behavior is a 0.12-weighted `c4_res` bias in `readout_binary_action`, used only in AGENCY-2.
- **The topology never changes.** All 240 candidate edges start active, because `clip(0.15+0.5|C|, 0.09, 0.45)` is always at least the birth threshold of 0.08. So new edges can never be born, and the inspection shows 240/240 edges in every scenario.
- **Nodes 64–79 are a display formula.** They are `x1 + 1j*(0.5*(x1-x0) + 0.35*roll(x1))`: a phasor built from the planner state, not an integrated oscillator.
- **Their filaments' shimmer is only the canned flow.** For the 64 role-4 edges that touch these nodes, the coupling term is `g·e^{i(φi−φj)}`, so `torque = Im(conj(z_i)·c̃·z_j)` is exactly zero. Their visible shimmer is just the constant 0.35 flow.
- **Fix:** either feed C4 back into the body couplings (outside the C1 EP windows), or relabel honestly in the REPORT and UI ("slow affinity monitor", "planner readout nodes"), state that 128 oscillators are actually integrated, and disclose that the filament topology is static.

**MAJ-8: The server can write and read arbitrary file paths, and accepts cross-origin requests**
- **Arbitrary writes.** `/api/replay/record` with `{"action":"start","path":…}` calls `TrajectoryRecorder.start`, which runs `mkdir(parents=True)` and then appends frames to that path on every live tick.
- **Arbitrary reads.** `/api/replay/load` and the WebSocket `load_replay` command accept any `path`.
- **Cross-origin exposure:**
  - `_parse_json_body` ignores Content-Type, so a cross-origin `text/plain` POST passes without a CORS preflight.
  - `/ws` doesn't check Origin.
  - Nothing checks the Host header, which leaves the server open to DNS rebinding.
- **Impact.** Whether a webpage can exploit this depends on the browser's local-network protections. Either way, the server can write outside the study directory, which contradicts R6.
- **Fix:**
  - Restrict paths to `…/d414_resonant_amoeba_observatory/recordings/`.
  - Require `application/json`.
  - Validate Origin and Host.

---

## MINOR

**MIN-1: The C1 gates cover only test probes, several are true by construction, and some labels are wrong**
- **Coverage.**
  - Each seed aggregates only `audit_c1_ep_invariance` (at rest, and after the 30-tick π switch) plus `c1_org`'s own steps.
  - EP windows during the actual tasks record into clones' `c1_audit`, which are discarded.
  - The headline "20/20 seeds" overstates this.
- **Silent fallback.** `_settle_sg4_quiet` proceeds to EP when it hits the 250-step cap, even if the system isn't quiet yet.
- **True by construction:**
  - `max_c4_delta_during_ep` is a literal `0.0`.
  - `max_gate_during_ep` is `eff_seq_scale`, which is hard-set to 0 during EP.
  - Hermiticity error is zero because the code always applies `0.5*(C + Cᴴ)`.
- **Wrong labels:**
  - REPORT §4 describes "`g_roll`/`bc` during EP"; `g_roll` isn't zeroed during EP.
  - It describes `max_ep_grad_rel_err` as an "EP gradient check". It actually checks that the active and frozen homeostat give equal results.
- **Missing flag and unverifiable rows:**
  - The preregistration's `c4_active=False` flag doesn't exist in the code.
  - The per-seed `c1_ok` field is `null` in the packet, so the "PASS" rows in REPORT §6.1 can't be checked.
- **What's real:** the refractory and onset inhibition measurements, and `rel_err = 0.0`, are genuine measurements.

**MIN-2: The THOUGHT-3 language gate is empty.** `verify_non_linguistic_invariant` checks one `PetriDishWorld.observe()` dictionary that no planner arm uses, and it returns a literal 0 (or raises).

**MIN-3: "Zero Elig (τ_e=0)" removes much more than eligibility.**
- `elig_zero` also:
  - forces `ctx_mod=1` and `cmod=1`, which disables context gating;
  - zeroes the EP gradients;
  - skips the `body_C` credit updates and flip consolidation.
- Telemetry reports `elig_norm` and `wc_norm` as a literal 0 whenever the flags are set.
- `A3_ObsReplay` stacks three removals at once: yoked observations, `elig_zero`, and no `observe_consequence`.

**MIN-4: The "Successor Representation" label is inaccurate, and the AGENCY-2 learner is a hand-coded table write**
- **Not a successor representation.** The update target is `z_prev + γ·z_cur` without the bootstrap term (`γ·M z_cur`), which makes it a one-step predictive map.
- **AGENCY-2's learner is hand-coded.** `apply_gated_outcome`:
  - scales `M_sr` by 0.85;
  - raises `w_r` to a floor of 0.28;
  - writes the target with `+= 0.90·outer(±z − Mz, z)`.
- **Mismatched features.** The flip update trains on `_encode_entity_phasor` features, whose channel layout differs from what the organism observes:
  - channels 4..7: polarity·(1.2−dist) versus nutrient bearing;
  - channels 8..11: ∓π/2 versus toxin bearing.

**MIN-5: The "strictly coupled-oscillator resonance" framing is overstated.** Much of the control logic is ordinary hand-written code. None of it is AI, and your substrate notes allow a digital controller, but the REPORT should say so. Examples:
- The Think→Act gate (`phys_ready`) is a Python moving-average check: cosine ≥ 0.945 for 3 ticks.
- During sensory occlusion there's an override: `max(wc)·1.15 ≥ 0.70`.
- `_effective_plan_horizon` uses Manhattan distance on the Gray-code grid.
- `_lie_spatial_dir` decodes planner state onto the grid.
- The bank wiring in `_init_directional_resonance` mirrors `_compute_sensory_phasor` exactly, so navigation is a hand-wired taxis reflex.

**MIN-6: Process controls around the confirmatory run are weak.** I can't rule out repeated fresh runs from the artifacts alone; commit history would settle it.
- `run_d414.py`, which holds the verdict and secondary-diagnostic logic, wasn't covered by the pre-fresh lock.
- `--out` silently overwrites `confirmatory_results.json`, so earlier results would be lost on a rerun.
- The parity payload isn't cross-checked against `per_seed[3001]` from the pooled run.
- Parity with n=1 skips the summary and Holm code paths entirely.

**MIN-7: The world's holonomy bookkeeping is inconsistent.**
- Parity is updated from the generator of the declared `action_id`, not from the cell boundary the amoeba actually crossed.
- `goal_sector_id` drops the parity bit, while `sector_id` keeps it.

**MIN-8: Server robustness.**
- `_sim_loop` contains `except Exception: pass`, which hides engine errors.
- The `TrajectoryRecorder` constructor truncates an existing `--record` file with `write_text("")`, a data-loss risk under R6.
- Cached sessions are loaded with `pickle.loads`.
- `_pristine_amoebas` grows without bound.

**MIN-9: The inspection driver was deleted.** The report says "Temporary CDP driver directory was removed". That conflicts with R6's "keep all experiment files", and the inspection numbers can no longer be reproduced.

**MIN-10: The frontend's "100% decoupled" claim is overstated.**
- Some d414 specifics are hardcoded:
  - the Gray-code 4×4 grid labels in `_ensureStaticBg`;
  - the d414 constellation palette;
  - `isPm` sizing;
  - the fixed falsifier deck and `GOAL_WAYPOINTS`.
- The generic `nodes[]` / `edges[]` path itself is fine.

---

## OBSERVATIONS

**OBS-1: WORLD-2 is the cleanest contrast.**
- The act schedule is matched exactly.
- The scripted policy is a rotating sweep.
- ObsReplay feeds the organism a stream from a world with a different seed.
- Its effect reflects bearing-following: the observation delivers the goal bearing as a phase.

**OBS-2: THOUGHT-3 notes.**
- **Sound design:**
  - Queries are identical across arms.
  - The wrong-manifold null is principled: E₋'s faithful representation is quaternionic, so 4-dimensional real SO(4) channels can't carry it.
- **Gaps:**
  - There's no manipulation check (accuracy on one-hop Cayley-table steps after adaptation, per system).
  - It uses `_nb_resonance_plan_batch` rather than the embodied `step()` path.
  - `bwdOFF` keeps the terminal goal pull, so the REPORT's "omits backward goal coupling" is imprecise.

**OBS-3: AGENCY-1.** RandomGate is fair: same thrust function, paired noise. But the Bernoulli act counts aren't exactly matched, and act counts aren't logged.

**OBS-4: AGENCY-2.**
- AlwaysLearn scores exactly 3.02 on 17 of 20 seeds.
- The "non-degenerate nulls" criterion (distinct pairs > 1) is weak.
- The novelty gate is effectively triggered by errors, and it saves update cost.
- The REPORT's explanation for losing seeds 3002, 3013, and 3018 was offered after the fact and isn't verified.

**OBS-5: Seed hygiene.** The derived task seeds for fresh and dev don't collide. Without `check_seed_disjointness.py`, I can't confirm its matching rules. Zero hits for 3001–3020 across 4,366 JSON files is plausible only if the scanner looks at seed keys rather than any integer.

**OBS-6: Telemetry semantics.**
- "Plan Success" measures alignment with the Euclidean `goal_vec` when the plan latches, not whether the goal is reached.
- "Energy" isn't a Lyapunov function of the dynamics.
- The rollout intensity has a floor of 0.475 in think mode, so it flashes on every switch from act back to think.

**OBS-7: Small REPORT omissions.**
- `all_directional_ok: false` isn't mentioned.
- The secondary W/T/L and p-values aren't in the packet.

**OBS-8: Things I couldn't verify from the packet:**
- The E2E suite: the packet has only the static self-check, not results from actually running the 143 specs.
- Whether anything was written outside the study directory (Chrome profiles, temp files).
- Whether thread use stayed within 3 workers.
- That there was no `git push`.

**OBS-9: No mechanism-necessity tests.** Nothing ablates EP, onset, FHN, the pacemaker, or C4 individually. Replay supports the generic schema, but no real headless trajectory exists to replay; the sample comes from the live adapter.

---

## Path to clean signoff
- **Documentation only:**
  - MAJ-2 (disclose and rename);
  - MAJ-3 (reframe WORLD-1);
  - MAJ-6(c) (remove the feeler claim);
  - MAJ-7 (relabel);
  - the MIN labeling items.
- **Observatory code (not locked):** MAJ-4, MAJ-5, MAJ-8, and a new inspection for MAJ-6.
- **MAJ-1:** keep the confirmatory result as it ran. Disclose the confound and add a cost-adjusted secondary analysis. Any corrected null goes on new fresh seeds under an amendment.

## Audit metadata
- 1 agent (this session, no subagents), model `claude-opus-5-5`.
- I can't see my own output/thinking token counts or USD cost from inside the session; take them from the CLI JSON envelope (`usage`, `total_cost_usd`).

VERDICT: REVISIONS REQUIRED
