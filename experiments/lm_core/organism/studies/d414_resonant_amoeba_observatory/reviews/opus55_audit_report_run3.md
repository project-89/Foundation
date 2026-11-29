# Independent `claude-opus-5-5` Adversarial Audit Report — Run 3 (Post-Run-2-Remediation, Stage 2 `d414_resonant_amoeba_observatory`)

## Audit Execution Telemetry
- **Prompt File:** `reviews/opus55_audit_prompt_run3.txt` (`451136` bytes `< 460,000` bytes)
- **Raw Output File:** `reviews/opus55_audit_raw_run3.json`
- **Invocation Count:** `1`
- **Model:** `claude-opus-5-5`
- **Session ID:** `734c8ec0-2513-461d-9b82-14249747a560`
- **is_error:** `False` (`subtype=success`, `terminal_reason=completed`)
- **num_turns:** `1`
- **Output Tokens (Total):** `56618` (Visible text tokens: `6475`, Thinking tokens: `50143`)
- **Input / Cache Tokens:** `input_tokens=2`, `cache_creation_input_tokens=255408`, `cache_read_input_tokens=3474`
- **Total Cost (USD):** `$3.1763268`
- **Duration (ms):** `518329` (API: `517806`)
- **Verdict:** `VERDICT: CLEAN SIGNOFF`

---

# Run 3 Re-Audit: `d414_resonant_amoeba_observatory`

**How this was checked.** This was a static re-audit of the embedded bundle only. I ran no code.
- I compared `posthoc_agency3_audit.py` against the locked `d414_tasks.eval_agency_3`, line by line.
- I recomputed a sample of the reported numbers:
  - R7, R8 and R9 means from the per-seed rows.
  - The full Holm step-down ladder.
  - The exact Wilcoxon p for R2, R6 and R10, and the sign p for R6.
  - Every cost and tick identity in §3.3.1.
- I checked each disclosure against the locked engine, world and tasks code and the trimmed web sources.
- Some claims rest only on files that were not embedded: posthoc per-seed rows, E2E outputs, screenshots, non-compacted line numbers, and the SHA-256s of unembedded files. For those I relied on the team's evidence (§5).

---

## 1. `R2-MAJ-1` — **RESOLVED**

- **The new audit script reproduces the locked arms exactly.** The `open_loop` branch in `posthoc_agency3_audit.py::_run_episode` is identical to locked `eval_agency_3` except for two counter increments. The fallback is the same: `org.current_motor_thrust(obs_step)` when the stored slot has norm `< 1e-6`.
- **Adding the extra arm cannot disturb the others.** `schedule_matched_posthoc` is purely additive. Every arm starts from its own `base_org.clone(seed*5000+ep)`, which deep-copies and reseeds. This is confirmed empirically:
  - `max_confirmatory_viability_abs_diff = 0.0` across 20 seeds × 5 preregistered arms.
  - The posthoc `R9_raw` summary matches the confirmatory `R9_A3_vs_OpenLoop` summary field for field (mean, sd, both CIs, LOO, p-values).
- **The tick counts add up.**
  - `27.65 + 8.35 = 36.0`, and `9.658333 + 3.279167 = 12.9375`.
  - `_compute_act_thrust` always returns a unit vector and think ticks return `[0,0]`. So the non-zero pre-flip slots equal the pre-flip act ticks (`4.304167`), giving `20 − 4.304167 = 15.695833` zero slots.
  - `8.35 ≈ 4.30` (first pass through 20 slots) `+ ~4.05` (slots 0–15 on the second pass). Consistent.
- **The costs add up.**
  - `open_loop`: `40.304167 × 0.012 = 0.48365`, and `15.695833 × 0.0025 = 0.03924`.
  - `intact`: `17.241667 × 0.012 = 0.2069`, and `38.758333 × 0.0025 = 0.096896`.
  - Gap: `0.52289 − 0.303796 = 0.219094`.
  - `R9_cost_adjusted = 0.460844 − 0.219094 = 0.241750`.
  - `R9_schedule_matched = 0.839121 − 0.724204 = 0.114917`.
  - The `obs_replay`, `wc_zero` and `elig_zero` cost rows also reconcile.
- **The REPORT wording is now accurate.**
  - The header, §2 note 3, the §3.3 table, §3.3.1 and §7.1(2) now say that `open_loop` and `schedule_matched_posthoc` receive live `polarity_flipped=True`, run `revalue_on_polarity_flip` and `observe_consequence`, and use the live fallback 76.8% / 74.7% of the time.
  - The `R10` four-factor description matches the code: yoked obs, `polarity_flipped=False` / `last_outcome=0.0`, `elig_zero`, and no `observe_consequence`.
  - `WCZero` and `EligZero` keep the 10 `w_r` updates, which run before the `elig_zero` check.
  - No residual "pre-flip thrust" or "tests signaled consequence revaluation" wording remains.
  - The verdict is labelled "Locked Rule Met; No Isolated Revaluation Contrast".
- **The floor note (`o3`) points the right way.** Viability floored at 0 while `act_cost_total` keeps accruing. That makes `R9_cost_adjusted` an underestimate, i.e. conservative.

---

## 2. Run 2 MINOR items

| ID | Status | Verification |
|---|---|---|
| `m1` | **PARTIALLY RESOLVED** | `browser_inspection.md`'s list of `physTime`-keyed indicators matches the code exactly. In `petri_view.js`: goal `×0.9` / `×3.4`, nutrient `×2.8`, toxin `−×0.55`, distractor `×1.4`, feeler bead `×1.9`, dash offset `−physTime·w·0.04`. In `brain3d.js`: stars `×0.015`, ring `sin(×4.5)`, `×0.7`, `sin(×0.5)`. `performance.now`/`nowSec` gets 0 hits in both files. But the REPORT header sends readers to "§7.1 for … `physTime`-keyed decorative observatory indicators", and §7.1 has no such item → **R3-m2**. |
| `m2` | **RESOLVED** | `Nodes (128 ODE + 16 Readout) 144` is present. The `brain3d.js` label maps `manifold` → `MANIFOLD READOUT (16)`. The 128 figure checks out: 16 + 16 + 32 + 64 pacemaker units are all integrated in `_amoeba_substeps_nb`. |
| `m3` | **RESOLVED** | Edge table recounted: 16 + 48 + 48 + 64 + 64 = 240, all initialised in [0.09, 0.45] ≥ 0.08. Cross-register `body_C` is masked, so c_mag = 0 and the weight starts at 0.15. With `rate = 0.1/15`, decay is −0.001·g per tick, giving `ln(3.75)/0.001 ≈ 1,322` ticks (≈110 s at 12 Hz). This is correctly worded as an upper bound under near-zero affinity. |
| `m4` | **RESOLVED** | Every disabled pathway (e_ctx/elig_ep clamp, three EP call sites, `_update_sr_and_credit` body_C/W_ctx, flip consolidation, 1b `ctx_mod`, `cmod`) and every preserved pathway (10 `w_r` updates, M_sr/w_r learning, 2b `W_ctx·wc` gating, `1+0.65·wc`) matches the code. The tooltip matches. |
| `m5` | **PARTIALLY RESOLVED** | The inventory is otherwise correct. But it states `plan_latch_sharpness (0.58)`, while the locked `AmoebaConfig.plan_latch_sharpness = 0.82` (0.58 is `refrac_thresh`) → **R3-m1**. |
| `m6` | **RESOLVED** | The scope deviation is disclosed in the header, the §4 table and §7.1(7). See **R3-o4** on the phrase "structurally guaranteed". |
| `m7` | **RESOLVED** | `353add4ce057…` matches `confirmatory_results.json["code_sha256"]["run_d414.py"]`. That the pre-Phase-4 runner cannot be recovered is consistent with the study directory being untracked. |
| `m8` | **UNCHANGED** | Accepted deferral: `check_seed_disjointness.py` is under `PREREG_LOCK`. Note that its JSON scan covers `organism/studies/` only, while §7.1(8) says "across `experiments/lm_core/organism/`". |
| `m9` | **RESOLVED** | 500 px minimum width, `1600x873` inner viewport, `500x1282` captures and dimensionless `t_sim` (0.10/tick = 10 × `DT`) are all documented. |
| `m10` | **UNCHANGED** | Accepted deferral (replay fallbacks, e.g. synthesised `pulses` and Fibonacci positions in `normalize_frame_record`). These do not affect the confirmatory science. |
| `m11` | **RESOLVED** | `${GRAY_CODES[c]}:${GRAY_CODES[3−r]}` is gx:gy with row 0 at the top (iy = 3). This matches `pos_to_coset` (`gx*4+gy`) and `_toPx` (y up). Note `coset_to_grid_gray` applies the 2-bit Gray code a second time; that is an involution, so it correctly recovers raw (ix, iy). |
| `m12` | **UNCHANGED** | Accepted deferral (localhost assumptions). |

## 3. OBS-9 and o1–o10

| ID | Status | Verification |
|---|---|---|
| `OBS-9` | **RESOLVED** | §7.1(1) lists all six sub-mechanisms that were never individually ablated. |
| `o1` | **RESOLVED** | The formula matches `_compute_coherence`. The floor checks out: `r0 ≈ 5.005` → `pm_r ≈ 1.001` → `0.55·0.25 + 0.45 = 0.5875`. |
| `o2` | **RESOLVED** | `2·acos(BC)` is correct. Small imprecision: the value is an `α_plan[best_r,0]`-weighted mean over the 4 generators (R3-o6). |
| `o3` | **RESOLVED** | Direction is correct. The attribution to seed 3006 cannot be verified from the embedded summary (`total_zero_viability_episodes = 1` only). |
| `o4` | **UNCHANGED** | Accepted deferral. |
| `o5` | **UNCHANGED** | Accepted deferral. |
| `o6` | **RESOLVED** | `adapt_step` is centered ±β EP with a Boltzmann nudge plus softmax-CE `gV`, run over the full 32×32 = 1,024-pair table for 180 sweeps, applied to both `Sp2` and `SO4` (a matched control). |
| `o7` | **UNCHANGED** | Accepted deferral. |
| `o8` | **UNCHANGED** | Accepted deferral. |
| `o9` | **RESOLVED** | The hint matches the click handler (thresholds 0.082 / shift 0.19). |
| `o10` | **RESOLVED** | Provenance is stated and the label is secondary/post-hoc. The diffs check: `0.696429 − 0.567857 = 0.128571` and `− 0.628571 = 0.067857`. The p-values need `per_seed` AGENCY-2 fields that were not embedded; the team auditor reports reproducing them. |

---

## 4. Remaining and new findings

**CRITICAL:** none.
**MAJOR:** none.

**MINOR**
- **R3-m1 — Wrong constant in REPORT §7.1(4).**
  - The REPORT says `min_sharp >= plan_latch_sharpness (0.58)`; the locked value is `0.82`.
  - Effect: with `plan_substeps_per_tick = 260`, the planner latches on tick 1 only if sharpness ≥ 0.82, and otherwise on tick 2 (step 440).
  - Fix: change the number to 0.82.
- **R3-m2 — Dangling cross-reference in the REPORT header.**
  - The header promises a §7.1 entry on `physTime`-keyed decorative indicators, but none exists. The full inventory is only in `reviews/browser_inspection.md`.
  - Fix: add §7.1(9), or point the header at the browser report.
- **R3-m3 — WORLD-2 yoke worlds alias other fresh seeds' episode worlds (new; locked code, so disclosure only).**
  - `eval_world_2` builds `w_yoke = PetriDishWorld(seed*200 + ep + 999)`, which equals `PetriDishWorld((seed+5)*200 + (ep−1))`.
  - For s ∈ 3001…3015 and ep ∈ 1…11, that is 165 of 240 yoke streams. Each shares its initial layout with seed s+5's intact, scripted and replay worlds.
  - This weakens the "n = 20 independent seeds" stimulus-independence assumption (PREREG §4).
  - Dev seeds are unaffected (no s+5 partner among 14101–14105).
  - Impact on conclusions is negligible: the yoked amoeba sits still and thinks, and all 20 R3 differences are positive (min +0.0498). A shared layout cannot produce a 20/0/0 sign pattern.
  - Fix: disclose in §3.1 and §7.1; future runs should use `SeedSequence` spawn keys for yoke worlds.

**OBSERVATIONS (non-blocking)**
- **R3-o1 — Changes outside d414 in the working tree (outside the bundle; from the session's git status).**
  - The tree shows uncommitted edits to `Foundation.lean` and `generated/registry.yaml`, six new `Foundation/Rung0_Substrate/*.lean` files (e.g. `NonAbelianWorldViability.lean`, `BidirectionalPlanningLandscape.lean`, `SpinorPolarityDoubleCover.lean`), and a sibling `d415_active_questioning_curiosity/`.
  - The guardrail evidence does not cover them, and I can't tell who made them; another agent is known to work in this repo.
  - Confirm they were not produced by the d414 workflow. If any were, that breaks the R6 rule that all changes stay inside the d414 directory and should be escalated to **MAJOR**.
- **R3-o2 — 3D node motion is described too strongly.**
  - `browser_inspection.md` says 3D node positions are "driven directly by oscillator … state".
  - In fact they come from a client-side damped spring simulation: `kAnchor = 8.5`, `exp(−5.8·dt)`, and a pull of `0.65·w·max(0, cos Δφ)`. It is anchored to the static `_build_3d_positions` layout and stepped by `dtPhys`.
  - It is driven by physics and stops when paused, but it is derived, not direct. Reword.
- **R3-o3 — The `WCZero` inventory is less complete than `elig_zero`'s.**
  - `wc_zero` also removes the engine's digital occlusion-streak override (`max(wc)·1.15 ≥ 0.70`) and C4 `cid=1` `ctx_term`.
  - It preserves the EP contrast + `body_C` update in `revalue_on_polarity_flip` and the commit-time `elig_ep`.
- **R3-o4 — "Structurally guaranteed" 20/20 parity overstates the case.**
  - The AST scan covers package files only, not numpy, scipy or numba.
  - Better evidence exists: the posthoc script ran py == pyO byte-identical and matched confirmatory AGENCY-3 viabilities on 20/20 seeds. That is real 20-seed empirical parity for AGENCY-3. Cite it.
- **R3-o5 — Live-delta timing doesn't match the stated window.**
  - 15 ticks (desktop) and 13 (mobile) at 12 fps and speed 1.0 implies about 1.1–1.25 s elapsed, not the stated "0.6 s wall wait" (expected ≈ 7 ticks). Document the true measurement window.
- **R3-o6 — Small inventory imprecisions.**
  - The committed-action formula is written `0.35·sr_bonus`, but `sr_bonus` already contains the 0.35 and the centering.
  - `phys_ready` also requires `not no_target_rem`.
  - Holonomy is an α-weighted mean over the 4 generators.
  - A shift-click beyond r = 0.19 falls back to `move_goal`.
- **R3-o7 — d414-specific labels in a generic frontend.**
  - The HUD label `(128 ODE + 16 Readout)` is hard-coded, which breaks the generic-schema intent for d415+.
  - The `Coherence` sparkline has no composite-formula tooltip.
- **R3-o8 — The §7.2 manifest omits the observatory code.** `observatory_adapter.py`, `server.py`, `web/*`, `tests_e2e/` and `run_browser_inspection.py` have no hashes, although they are deliverables under R3–R5.
- **R3-o9 — §5 wording.** The dev→fresh drop (R6 −42%, R7 −40%) looks more like dev-calibration selection (winner's curse) than "natural finite-sample shrinkage".
- **R3-o10 — Bookkeeping and naming.**
  - The REPORT uses `A3_SignaledClosedLoop` while PREREG says `A3_AutonomousClosedLoop`; add a one-line mapping.
  - The disjointness re-scan now reports 4,374 JSON / 716 `.py` files (clean), against 4,366 / 708 when locked; note this.
  - The guardrail CPU accounting doesn't count headless Chrome/SwiftShader rasteriser threads.
  - `confirmatory_match_ok: True` is a literal. It is acceptable only because the preceding `_require` raises on any mismatch.

## 5. Not verifiable from this bundle (taken from team evidence)

- Which seed holds the zero-viability episode (`o3`).
- The `o10` p-values.
- E2E 143/143 and seeds `24101–24110` parity.
- Screenshot content.
- File SHA-256s for `run_d414.py` (`49dc3d18…`), `posthoc_agency3_audit.py` and the posthoc JSON. The JSON hash agrees with the reviewer's re-run hash.
- Line numbers cited against non-compacted sources.

None of these change the conclusions.

**Summary:**
- `R2-MAJ-1`: resolved.
- `m1`, `m5`: partially resolved (MINOR wording/number fixes R3-m2 and R3-m1).
- `m8`, `m10`, `m12`, `o4`, `o5`, `o7`, `o8`: unchanged, accepted deferrals.
- All other items: resolved.
- New: three MINOR (including the locked-code seed aliasing, R3-m3) and ten OBSERVATIONS.
- No unresolved CRITICAL or MAJOR findings. The one condition is R3-o1: if any of the outside-d414 files came from the d414 workflow, it becomes a MAJOR guardrail breach and this verdict no longer holds.

VERDICT: CLEAN SIGNOFF
