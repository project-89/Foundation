# Independent `claude-opus-5-5` Adversarial Audit Report — Run 2 (Post-Remediation, Stage 2 `d414_resonant_amoeba_observatory`)

## Audit Execution Telemetry
- **Prompt File:** `reviews/opus55_audit_prompt_run2.txt` (`454497` bytes `< 460,000` bytes)
- **Raw Output File:** `reviews/opus55_audit_raw_run2.json`
- **Invocation Count:** `1`
- **Model:** `claude-opus-5-5`
- **Session ID:** `0bacbae8-a76f-4a29-9443-5677ec155901`
- **is_error:** `False` (`subtype=success`, `terminal_reason=completed`)
- **num_turns:** `1`
- **Output Tokens (Total):** `92625` (Visible text tokens: `7019`, Thinking tokens: `85606`)
- **Input / Cache Tokens:** `input_tokens=2`, `cache_creation_input_tokens=254019`, `cache_read_input_tokens=3474`
- **Total Cost (USD):** `$3.8853548`
- **Duration (ms):** `857787` (API: `857250`)
- **Verdict:** `VERDICT: REVISIONS REQUIRED`

---

# Run 2 re-audit: d414_resonant_amoeba_observatory

I audited only the packet you supplied. I did not run any code or recompute any hashes. The SHA-256 values are taken as given, and the per-seed numbers I re-checked against them all agree. Some sources were not in the packet, so I could not audit them: `tests_e2e/*`, the body of `reviews/run_browser_inspection.py`, the CSS, the PNGs, and the full `per_seed` JSON. Token counts and USD cost are not visible to me and have to come from the CLI JSON envelope.

**Bottom line:** the confirmatory numbers hold. The verdict still fails, on one remaining MAJOR finding: the report misdescribes the AGENCY-3 "open-loop" null and over-states what that rung tests.

## Checks I re-derived myself

| Check | Result |
|---|---|
| `R2` mean from per-seed rows | `+0.30267` ✓ |
| `R2` Wilcoxon (the one loss is the smallest absolute value, W−=1) | 4/2²⁰ = `3.81e-06` ✓; sign test 42/2²⁰ = `4.005e-05` ✓ |
| `R6` Wilcoxon (losses at ranks 1 and 5, W−=6, 14 subsets) | 28/2²⁰ = `2.67e-05` ✓ |
| `R8` (seed 3013's `4.44e-16` dropped, n=19; three-way tie at 0.5) | 8/2¹⁹ = `1.526e-05` ✓; sign `7.629e-05` ✓ |
| `R10` (W−=2) | 6/2²⁰ = `5.72e-06` ✓ |
| Holm step-down chain across R1–R10 | All adjusted p-values reproduce ✓ |
| AGENCY-2 means (`3.799 / 2.895 / 2.645`) | ✓; `AlwaysLearn` = 3.02 on 17/20 seeds ✓ |
| AGENCY-3 costs | 40.304167×0.012 = `0.48365`; 15.695833×0.0025 = `0.03924`; gap `0.219094`; `R9_cost_adjusted` = 0.460844 − 0.219094 = `0.241750` ✓ |
| C4 edge table | 16+48+48+64+64 = 240 = `c4_max_edges`. Every starting weight is ≥0.09, above the 0.08 birth threshold. Role-4 torque = Im(aᵢaⱼg) ≡ 0 ✓ |
| Node counts | 64 body + 64 pacemaker = 128 ODE oscillators ✓ |
| WORLD-1 test floor | 2/2²⁰, times 10 for Holm; 0.833725/0.05 = 16.7× ✓ |
| Post-hoc replay is faithful | `base_org` differs from the confirmatory one only in the `c1_audit` dict, which does not feed the dynamics. This agrees with the reported `max_confirmatory_viability_abs_diff = 0.0` ✓ |

## Status of every Run 1 finding

| ID | Status | Evidence |
|---|---|---|
| MAJ-1 | **PARTIALLY RESOLVED** | The cost-gap disclosure and `R9_cost_adjusted` are correct and lean conservative (one open-loop episode hit the 0 floor). The schedule-matched arm is misdescribed, and the open-loop null's actual nature is not disclosed. See **R2-MAJ-1**. |
| MAJ-2 | RESOLVED | §7.1(2) matches the code exactly: 10 `w_r` updates, `W_ctx` banks `[0:4]/[4:8]/[8+q]`, gains 4.5/3.2/0.6, offset 0.65, thresholds 0.35/0.92/0.15, flash 0.90. The arm was renamed. The over-reaching scope sentence is folded into R2-MAJ-1. |
| MAJ-3 | RESOLVED | WORLD-1 is now framed as a sanity gate, and its test floor is disclosed. |
| MAJ-4 | RESOLVED | `_step_once`, the `set_manifold_mode` and reset paths, and `__init__` all pin `world.cfg.manifold_mode="matched"`. The organism's mode is passed in through `obs`. `holonomy_mismatch_rad` is 2·acos(Bhattacharyya coefficient), i.e. a Fisher–Rao distance. The crimson ring is drawn from `isWrongInternal`. This now matches the headless semantics. |
| MAJ-5 | RESOLVED (as scoped) | There are no `nowSec` or `performance.now` calls in `petri_view.js` or `brain3d.js`; `Date.now` is used only for the software-GL frame throttle. All motion is gated on physics time (`dtPhys`). The remaining decorative motion is listed as **m1**. |
| MAJ-6 | RESOLVED | FPS now comes from `paintCount`, SwiftShader is disclosed, both delta gates are in place, and the Scenario 5 claim is corrected. Precision problems are listed as **m9**. |
| MAJ-7 | RESOLVED | `REPORT.md`, the panel header and the tooltips are relabelled. Leftover UI labels and an unscoped claim are listed as **m2** and **m3**. |
| MAJ-8 | RESOLVED | Recordings are confined by `resolve_recording_path`, non-JSON bodies get 415, bad Host/Origin get 403 over HTTP, and the WebSocket closes with 1008. Operational leftovers are **m12** and **o8**. |
| MIN-1 | RESOLVED | `c1_ep_invariant_ok` is true on 20/20 seeds; the probe scope is disclosed. |
| MIN-2 | RESOLVED | |
| MIN-3 | **PARTIALLY RESOLVED** | The `elig_zero` scope statement is inaccurate. See **m4**. |
| MIN-4 | RESOLVED | The predictive-map target `z_prev + γ·z_cur` is verified and the map is correctly called one-step. |
| MIN-5 | **PARTIALLY RESOLVED** | The list of digital gates is incomplete. See **m5**. |
| MIN-6 | **PARTIALLY RESOLVED** | The overwrite guard (`rc=2`) and `pooled_vs_parity_seed0_exact` are present. The 20/20 wording and the runner's provenance are still wrong. See **m6** and **m7**. |
| MIN-7 | RESOLVED | |
| MIN-8 | RESOLVED | `_LOGGER.exception`, a pickle-free `npz`/JSON cache, an LRU of 8, and an append-only recorder file are all present. Related fallbacks are **m10**. |
| MIN-9 | RESOLVED | The file exists. Its source was not in the packet, and the reviewer's line-258 `relative_to` edge case is not fixed. |
| MIN-10 | RESOLVED | |
| OBS-1 | RESOLVED | All three WORLD-2 arms share `act_schedule`, so their metabolic costs are identical. |
| OBS-2 | RESOLVED | |
| OBS-3 | RESOLVED | The random gate matches the act rate only in expectation (Bernoulli), not exactly. |
| OBS-4 | RESOLVED | |
| OBS-5 | RESOLVED | The source is embedded. Defects in the checker itself are **m8**. |
| OBS-6 | RESOLVED | The "Coherence" metric is a new issue, **o1**. |
| OBS-7 | RESOLVED | |
| OBS-8 | RESOLVED | Evidence is attested; the tests cannot be re-run from the packet. |
| OBS-9 | **PARTIALLY RESOLVED** | The replay scope is disclosed. There is no statement that the onset pulse, FHN homeostat, `bc` latch, pacemaker gate, C2 and C4 were never individually ablated. |

## Remaining and new findings

### CRITICAL
None.

### MAJOR

**R2-MAJ-1 — The AGENCY-3 "open-loop" null is misdescribed, and no AGENCY-3 contrast isolates revaluation.**

The packet supports this directly in `posthoc_agency3_audit.py` and in the locked `eval_agency_3` (`d414_tasks.py`).

1. **The open-loop organism is not running a script.** At t=20, `A3_OpenLoop` observes the real `w.observe()` with `polarity_flipped=True`. Its organism therefore runs `revalue_on_polarity_flip` and receives `observe_consequence` on every tick.
2. **Most of its moves come from that revalued organism.** `pre_flip_dirs` stores all 20 pre-flip `thrust_vec` values. On average about 15.70 of those 20 are think ticks with `[0,0]` thrust (pre-flip act ticks average `4.304167`). On those slots the arm falls back to `org.current_motor_thrust(obs_step)`, which is the revalued organism's live motor output. That covers roughly 78% of post-flip ticks. The exact count is not logged.
3. **`schedule_matched_posthoc` has the same fallback.** REPORT §3.3.1 says it uses "pre-flip thrust on act ticks". That is false for roughly 78% of its approximately 12.94 post-flip act ticks.

What this means for interpretation:
- R9 is mainly a forced-act and timing contrast. It provides no evidence for revaluation.
- `R9_schedule_matched_posthoc = +0.115` measures two things: replacing a minority of moves with pre-flip directions, and imposing intact's schedule.
- R10's null removes four things at once: it replays observations from a different trajectory (the open-loop arm's), turns the flip signal off, applies `elig_zero`, and drops `observe_consequence`.
- `WCZero` and `EligZero` both still perform the 10-step `w_r` flip update, so they do not remove the flip-time revaluation of `w_r`.
- As a result, §7.1(2)'s "Thus AGENCY-3 tests signaled consequence revaluation" is not supported by any single arm. The labels "pre-flip thrust" in the §2 and §3.3 tables are also wrong.

The rung still passes its locked rule. The defect is in how the report interprets it.

**To fix:**
- Correct §2, §3.3, §3.3.1 and §7.1(2) as described above.
- Disclose that the open-loop organism receives the flip signal and is revalued.
- Optionally add fallback-tick counters to the post-hoc script and re-run it. Its outputs are deterministic, so the viabilities will not change.
- A clean "signal-off, real observations" null or a pure pre-flip-script null would need a new preregistration run on new seeds.

### MINOR

- **m1 (left over from MAJ-5): decorative motion is clocked by simulation time, not driven by oscillator state.** In `petri_view.js`: goal ring `rotate(physTime*0.9)` and pulse `physTime*3.4`, nutrient pulse `physTime*2.8`, toxin `-physTime*0.55`, distractor ripple `physTime*1.4`, feeler bead `physTime*1.9`, dash offset. In `brain3d.js`: starfield `physTime*0.015`, constellation ring `sin(physTime*4.5)`, `physTime*0.7` and `sin(physTime*0.5)`. These freeze correctly when paused, but they are not physics, and `browser_inspection.md` presents them as satisfying "zero fake animations". Either bind them to `pmPhase` or other real values, or disclose them as decorative.
- **m2 (left over from MAJ-7): two UI labels still count readout nodes as oscillators.** The visible HUD reads "Oscillators 144" and the qualification is only in a tooltip. The 3D region label reads "manifold (16)" because `get_brain_snapshot` sets `"module":"manifold"` for the constructed readout nodes. The adapter could remap this without touching locked files.
- **m3: the C4 "static 240/240 topology, never prunes" claim (§1, §7.1(3)) is not scoped.** There are 64 inter-register edges (cid 1 and 3). They have `c_term = 0` because cross-register `body_C` is masked out, and their anchor phases are a quarter-cycle apart (Δψ = ±π/2, so cos ≈ 0). If their affinity stays near zero, a weight starting at 0.15 decays to 0.04 in about ln(3.75)/0.001 ≈ 1,320 ticks, roughly 110 s of live running. The evidence only covers horizons of about 120 ticks. Either scope the claim to that or measure a long live run.
- **m4 (MIN-3): the `elig_zero` scope statement is inaccurate.**
  - `revalue_on_polarity_flip` applies its 10 `w_r` updates before it checks `elig_zero`.
  - The `M_sr`/`w_r` learning in `_update_sr_and_credit` continues.
  - In `_amoeba_substeps_nb`, the C2 `ctx_mod` path (`if eff_seq_scale > 0`) still uses `W_ctx·wc`, which matters live once `W_ctx` has been learned.
  - The occlusion boost `cmod *= 1+0.65·wc` remains.
  - The tooltip "disables context gating… flip consolidation" therefore over-states what the switch does.
- **m5 (MIN-5): the list of digital gates is incomplete.**
  - The AGENCY-2 novelty gate is a task-harness rule in `eval_agency_2` (`|reward−pred_r| > 0.20`, with episodes 0–1 forced). The organism's own `_last_novelty` is never used.
  - Also missing: the action-selection argmax (log α + 0.35·sr_bonus + 0.25·mouth), the `plan_ready` thresholds, and the 0.78/0.22 thrust mix.
  - The A1 coherence streak is computed from raw observation features (`sensory_phasor_features(self._last_obs_phasor)`), not from oscillator state, yet the arm is still named "Physics-Gated" without qualification.
- **m6 (MIN-6): the python3 vs python3 -O parity claim over-reaches.** Parity was checked on one seed, while PREREGISTRATION §4 says "Deterministic Invariant Gates (20/20 seeds required)". The REPORT header puts parity "on seed 3001" inside a sentence ending "hold on 20/20 fresh seeds". Fix the wording and add a deviation note. The structural argument is valid: there are 0 asserts and no `__debug__`, and the plain-python run completed. Alternatively, run 20-seed parity to a new output path.
- **m7: the runner that produced the confirmatory results is not recorded or preserved.** `confirmatory_results.json` records `run_d414.py` = `353add4c…`. The current file is `49dc3d18…`, and §7.2 omits `353add4c`. The study directory is untracked in git (`?? ./`), so the pre-Phase-4 runner cannot be recovered from version control. Record the hash, and either preserve a copy or state that it is unrecoverable, given the no-deletion requirement (R6). The aggregate statistics can still be recomputed from `per_seed`, and I did so above.
- **m8: `check_seed_disjointness.py` claims more than it checks.**
  - JSON is scanned only under `studies/`, but the REPORT and the preregistration say "across `experiments/lm_core/organism/`".
  - Seeds are only matched under the keys in `SEED_KEYS`.
  - Matching on literal integers in the source misses range endpoints, e.g. `range(3000, 3030)` would never be flagged.
  - `except Exception: continue` silently skips files that fail to parse, after `n_json`/`n_py` have already been incremented, so the "scanned" totals include files that were never read.
- **m9: precision problems in `browser_inspection.md`.**
  - The reviewer confirmed the mobile PNGs are 500 px wide (macOS minimum window width), but the report says 480 throughout.
  - The live delta gate is described as a "0.6 s wait", yet t advanced +1.80 sim-time units, which is 18 ticks or about 1.5 s at 11.88 Hz. That 1.80 is also reported in "s" although t is in simulation units.
  - The desktop inner viewport was 1600×873, not 1600×960.
- **m10: silent fallbacks in the replay and export paths.**
  - `_default_telemetry` fills in `ep_invariant_ok=True` and `viability=1.0` for frames that lack them, so the UI shows "C1 EP OK" and "Viability 1.000" for values nobody measured.
  - `/api/replay/export` silently returns a newly generated 40-step sample when the recorder is empty, and truncates to the last 600 frames.
  - `normalize_frame_record` makes up memory/onset pulses from a bare `flash` value.
- **m11: the Gray-code grid labels on the dish are wrong.** `_ensureStaticBg` labels row r (counting from the top) with `GRAY_CODES[r]`. But `pos_to_coset` maps the top row (y > 0.5) to iy=3, Gray code "10". The labels are vertically mirrored and written as gy:gx, while the coset id is computed as gx·4+gy.
- **m12: some requests cost unbounded CPU and disk.** A `reset{seed}` or `load_replay{sample,seed}` with an arbitrary seed runs the full Lie adaptation (180 sweeps × 2) and writes `.numba_cache/session_init_*` files that are never evicted. That work runs on default executor threads, with no limit tied to the ≤3-worker cap. `GET /api/replay/export?sample=1` can be triggered from another site, because a no-cors GET carries no Origin header.

### OBSERVATION

- **o1:** The "Coherence" telemetry value is 0.55·max(mouth_probs) + 0.45·min(1, pm_r). It is a composite whose floor is about 0.59, not a field-wide phase coherence, and this is not disclosed.
- **o2:** The value labelled "Holonomy" is a Fisher–Rao distance between one-step decoded distributions, not a holonomy around a loop. It is forced to 0 in matched mode.
- **o3:** `R9_cost_adjusted` leans conservative because of the viability floor: one open-loop episode hit 0, and costs kept accruing while it sat there. Worth stating.
- **o4:** The lock and its timestamps are self-attested, with no version-control anchor. A local commit (no push) would fix this.
- **o5:** Visuals were checked on software GL only (pixel ratio 0.3, no bloom). The hardware bloom path was only inspected in code.
- **o6:** The Lie embeddings are trained with equilibrium propagation and a softmax cross-entropy readout (180 sweeps). "Zero neural networks" is true at the library level, but the "discovering rather than training" framing should mention this.
- **o7:** Nothing measures how often the FHN, onset or `bc` mechanisms actually engage during task episodes.
- **o8:** The Origin check ignores the port, so other localhost origins can drive the WebSocket. `--host` accepts any address and there is no authentication.
- **o9:** A plain click within 0.082 of a nutrient or toxin flips it, which contradicts the on-screen hint "Click: Goal · Shift+Click: Flip".
- **o10:** The AGENCY-2 post-shift accuracy p-values (`0.00011063` and `0.00177002`) do not appear in `confirmatory_results.json`, and the script that produced them is not recorded.

## What CLEAN SIGNOFF needs

Correcting the report text for R2-MAJ-1, as listed under "To fix" above, needs no new preregistration. The MINOR items are recommended but do not block signoff.

**Audit metadata:** one agent, `claude-opus-5-5`, no tools, static review of the packet. Output/thinking token counts and USD cost are not visible to me; take them from the CLI JSON envelope.

VERDICT: REVISIONS REQUIRED
