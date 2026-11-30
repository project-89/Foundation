# Independent Adversarial Audit: `claude-fable-5-2` Round 1 (`d426_stage7b_directional_chiral_obs`)

- **Model:** `claude-fable-5-2` (`--tools "" --permission-mode plan --output-format json`)
- **Zero-Truncation Bundle:** `455,057` bytes (`10,276` lines across all `10` files: `REPORT.md`, `PREREG_LOCK.json`, `audit_extract.json`, and all 7 locked `.py` files including `__init__.py`)
- **Duration:** `938.06s`
- **Total Cost (USD):** `$7.451494`
- **Token Usage:** `{"cache_creation": {"ephemeral_1h_input_tokens": 235969, "ephemeral_5m_input_tokens": 0}, "cache_creation_input_tokens": 235969, "cache_read_input_tokens": 36271, "fallback_credit": null, "inference_geo": "global", "input_tokens": 2, "iterations": [{"cache_creation": {"ephemeral_1h_input_tokens": 235969, "ephemeral_5m_input_tokens": 0}, "cache_creation_input_tokens": 235969, "cache_read_input_tokens": 36271, "input_tokens": 2, "output_tokens": 91718, "type": "message"}], "output_tokens": 91718, "output_tokens_details": {"thinking_tokens": 86018}, "server_tool_use": {"web_fetch_requests": 0, "web_search_requests": 0}, "service_tier": "standard", "speed": "standard"}`
- **Raw JSON Receipt:** `/Users/parzival/.gemini/antigravity/brain/dd0aceef-5284-4719-b3b6-f9bce135a51d/scratch/d426_fable_audit.json`

---

## Verbatim Review Output

# Stage 7B audit (`d426_stage7b_directional_chiral_obs`)

**Verdict: MAJOR_ISSUES — on attribution and claims, not on arithmetic.** The statistics recompute cleanly and `PARTIAL / FAIL (4/6 CONFIRMED)` is an honest verdict. But only one of the four confirmed rungs (S7B-6) isolates a single factor, and several hygiene claims do not hold as written.

- **(a) Confirmed rungs (S7B-1, -2, -5, -6):** the between-arm differences are real and survive Holm. S7B-6 is clean. S7B-1, -2 and -5 confirm a bundle of changes, and S7B-1/-2 only inside a regime that handicaps the planner.
- **(b) Non-confirmed rungs (S7B-3, -4):** honest, underpowered nulls. In both, the control keeps a competent substitute mechanism and the organ under test barely acts.
- **(c) Stage 7C:** see the last section.

Nothing was executed. This session had no file or shell tools, so every number is recomputed by hand from the pasted bundle and code findings come from reading, not running. I cite functions and quoted expressions rather than line numbers, because the paste carries none I can count reliably. For the same reason no plan file was written; the audit changes nothing in the repo. I could not check the SHA-256 digests, tick and substep counts, bootstrap CIs, the Lean correspondences, or the d424 critique texts (none are in the bundle).

## 1. Statistics and provenance

| Rung | Mean (recomputed) | Rank statistic | Exact count | Reported p |
|---|---|---|---|---|
| S7B-1 | 5.336826 ✓ | W− = 3 (seed 42626 only) | 5 subsets, 10/2²⁰ ✓ | 9.5367e-06 |
| S7B-2 | 9.861626 ✓ | W− = 0 | 2/2²⁰ ✓ | 1.9073e-06 |
| S7B-3 | 0.572040 ✓ | W+ = 107 of 190, n = 19 | not recounted; normal approx. 0.64 | 0.6507 |
| S7B-4 | 0.224341 ✓ | W+ = 119.5 of 210 (tie pair ±0.008864) | not recounted; normal approx. 0.60 | 0.6022 |
| S7B-5 | 4.918345 ✓ | W− = 23 (ranks 9, 14) | 634 subsets, 1268/2²⁰ ✓ | 0.001209 |
| S7B-6 | 2.812975 ✓ | W− = 9 (ranks 4, 5; tie at 6.5) | 31 subsets, 62/2²⁰ ✓ | 5.9128e-05 |

Also verified:
- **Holm:** all six adjusted p-values and the step-down stop at rank 5.
- **BH:** all six q-values.
- **Other tests:** all six Student-t CIs, the sign tests, the S7B-1 permutation p (8/2²⁰), and the S1, S5 and S6 numerators.
- **Leave-one-out:** S7B-4's positive mean rests on seed 42628 alone; dropping it gives −0.054892.

Caveats on the inference:
- **S4 is fragile.** It clears BH at q = 0.0462 only because the family includes S1, S2 and S6, which restate confirmed primaries. Among the three distinct secondaries (S3, S4, S5), S4 would get q = 0.0577.
- **S2 and S6 are degenerate.** S2 is exactly 1.0 on all 20 seeds. S6 compares against an arm that scored 0.000 ± 0.000 with 6.00 floors on every seed, so it equals the intact score.
- **n = 20 is 20 noise realisations of one maze per rung.** Each preset is a fixed layout with only mirror, rotation, order and texture randomisation. The dev seeds tuned on the same layouts.
- **Provenance is self-attested.** The lock has no external anchor (no git commit or trusted timestamp). The parity receipt is stamped 5 min 52 s after the lock, so the whole 20-seed run plus two probes must fit in that window. That is plausible but should be checked against `duration_s` in `results_d426.json`.
- **Report prose is hardcoded.** `generate_report.py` prints "closing every d424 failure and … critique" and "zero dead code" regardless of outcome. It also says "16 arrays", but `_persisted_arrays_dict` holds 17.

## 2. Engine and world hygiene

Holds by reading:
- `observe()` returns no raw x or y, and `sanitize_consequence` passes only `outcome_shock` and `starved`.
- No bare `assert`, no pickle, no ML library imports, no queue or heap search.

Does not hold, or is weaker than stated:
- **Dead code exists.** `I_field` is initialised, decayed, stamped every tick and serialised, but never read. `_nb_assemble_fields_d426` builds the curiosity source from `exposure` only. The four `sm_info_*` hyperparameters therefore do nothing, and the "spatial ∇ₓ I_t field" does not exist; the only live directional channel is the 8-ray probe.
- **Smaller dead items:** `sm_update_and_info_gain` returns `(info_t, info_t)`; `_last_alpha_hab` is never read; the `m` argument of `_probe_directional_sm_gradient` is unused; `c_modes[3]` never enters the motor blend.
- **The 214,832 zero-GPS checks are a key whitelist.** They pass by construction on a fixed dict literal and cannot detect informational content.
- **Landmarks are unique-ID beacons.** `landmarks[0:16]` gives range to an identified landmark. `landmarks[16:32]` carries `exp(i(hd − grain_ang))`, which is the true world heading up to a per-landmark constant. Every start cell has a landmark, and that is how the organism relocalises after respawn.
- **Harness oracles:** `begin_new_life()` signals every respawn. In S7B-4, `reset_spatial_map=(g_idx == 0)` tells the organism to wipe its map at the dense-to-open transfer.
- **Sensor priors in the engine:**
  - `r_scent=0.28` with an inverse falloff model. S7B-5 entities use `scent_range_override=0.35`, which is not in the lock's `per_rung_overrides` or the report.
  - `d_env = 0.115·sqrt(−2 ln amp)` inverts the world's landmark envelope.
  - Spatial constants (0.115, 0.138, 0.095) are matched to the 0.23 cell width.
  - A front-blocked escape reflex pushes toward `argmax(w_dists)`.
- **The semantic check is a lexical blacklist of eight words.** The engine implements wall following as "boundary glide" and uses "aperture", "barrier", "hub" and "shortcut" in comments.
- **"Zero ML" is true of libraries only.** The `body_C` update is reward times an eligibility trace of ∇ log p(executed action), which is REINFORCE computed by equilibrium propagation. The screened-Poisson relaxation is a soft shortest-path planner on a lattice.

## 3. Attribution by rung

| Rung | What differs between arms | Single factor? |
|---|---|---|
| S7B-1 | Efficiency-scaled step (`eff_mult` 0.35–5.5), sphere projection, `self_amp=0.55` feedback, 12 substeps, versus additive plus clip | No |
| S7B-2 | SNR gate, Hill gate and total value weight, removed together | No |
| S7B-3 | One blend line in `step()` | Yes, but the organ is rarely engaged |
| S7B-4 | Glide branch, thrust gain, curiosity gain, ring initial state | No |
| S7B-5 | Pooled versus partitioned budget; control also has no extinction path and a 4× lower per-bank cap | Partly |
| S7B-6 | `_build_effective_gamma` only | Yes |

**S7B-1.** The four differences are bundled, so efficiency weighting is not isolated.
- **Task design:** `relocate_goal_to_shortcut` moves the only goal, so the old route earns nothing. This tests extinction of an unrewarded habit, not selection between two rewarded routes of different efficiency.
- **Runtime rule versus theorem:** the gain passed at runtime is the eligibility trace, not `e_b·C_b`. The logistic-ODE unit check validates the integrator on an input the organism never supplies.
- **Regime:** `wave_kappa0=0.65` with `grad_eps_log=1e-3` cuts the planner's horizon to roughly two maze cells by my estimate; the default regime covers the arena. The effect in the default regime is untested.

**S7B-2.** The d424 C1 pipeline confound is closed. The mode is read only after `if s_hab <= 0.0`, so the 0.0 difference with `W_seq` off is structural. The Hill attribution is not established.
- **Compound control:** the control drops `(1 − w_psi)`, `(1 − g_nov)` and the value-weight normalisation at once, and `snr_habit_suppressions` counts both gates together.
- **Deterministic outcome:** side-door rate is 1.000 versus 0.000 with SD 0, and the differences are bimodal by door index (9 seeds near 7.3, 11 near 11.9).
- **Beacon at the goal:** the side goal sits exactly on a landmark, so a newly visible beacon marks the reward site.

**S7B-3 (not confirmed).** The matched budget is fair as a function: same exposure rate, same source code. The null has four likely causes:
1. **Gating.** The blend runs only when `not in_wall_contact`. A corridor-centre whisker reads 0.115 − 0.010 = 0.105, below the 0.138 gate, so the organ is off in every one-cell passage. There is no engagement counter.
2. **Cancellation.** The readout is a vector sum of `(I_k − mean)·dir_k`, so equally novel doors on opposite sides of the hub cancel.
3. **No forgetting.** `S_sm` never decays, so a room once entered stays "known" even though the hidden goal may now be there.
4. **Floor and variance.** Captures are 27/60 versus 21/60, with all-or-nothing seeds. At d ≈ 0.18 this needs about 240 seeds for 80% power.

The "isotropic" arm also still uses the ray probe inside `g_nov`.

**S7B-4 (not confirmed), and why S4 passed.**
- **Control differences:** the control has `cpg_drive = 0.85` and `pm_curiosity_mod = 1.0`. The intact arm has drive 0.84–0.90 and curiosity gain up to 1.25.
- **Control bypasses the ring:** it takes `exp_ego = cur_ego` by string branch, not by zero circulation.
- **Ring is a near-constant gain:** `i_chiral` stays in [0.807, 1.092]. Its sign is never used; handedness comes from the `s0 >= s1` alignment heuristic. By my reading the circulation is carried by the wound initial state, not by non-reciprocity.
- **Why no dense-maze effect:** both arms share a map-based planner on cut bonds, motor jitter and the escape reflex, so the head-on stall the theorem addresses never occurs. The labyrinth is close to a single serpentine path.
- **Why S4 passed:** S4 compares against a deliberately poor control. `fixed_boundary_glide` hugs walls at weight 0.78 and pushes 65% straight ahead when out of contact.
- **The relevant comparison is untested:** intact versus symmetric in the open arena is +0.43 on average, with no test reported.
- **Capital did not release:** it moved 0.877 to 0.862 because updates need wall contact. Release happens through `if not in_wall_contact`, not through the budget rule.

**S7B-5.** `W_seq` is off in both arms, which is symmetric. The reallocation readout supports the mechanism (0.842 versus 0.417; decoys 20 versus 95).
- **Control has no extinction:** its ratio is exactly (1/2 + 1/3)/2 = 0.416667 with SD 0, so all three banks sit pinned at cap on every seed.
- **Lower headroom:** its per-bank cap is B/4.
- **Toxin readout is uninformative:** 0 versus 0.

**Thermo ledger (C2): not closed.**
- **Algebra:** `C_0` is never set, so margin = W/T_act + (1 − I_φ)·ΣI − I_φ·ln K, which is at least W/T_act − ln 6.
- **Tautology:** with one floor it cannot be negative. With six floors it is non-negative after about 160 act ticks.
- **Probe:** the −1.7918 result is exactly −ln 6 at a hand-set state.
- **Units:** dividing viability by the policy temperature is an arbitrary exchange rate.
- **Evaluation:** it is computed only at end of arm.
- **Construct validity:** the α = 1.0 arm, which scores zero, has the maximum ln K term.

**S7B-6.** This is a clean isolation of portal coupling under noise (order rate 0.80 versus 0.383), not of the resonator. The R3 "0.0" is a lossless byte copy, so it shows fidelity but not behavioural equivalence.

## 4. Remaining critiques and Stage 7C

Remaining critiques, most important first:
1. S7B-1, -2, -4 and -5 are multi-factor; the "single-factor" label is wrong for them.
2. S7B-1/-2 depend on a planner-handicapping regime and S7B-5 on a scarce-capital regime; no default-regime runs exist.
3. "Zero dead code" is false (`I_field` and the items above).
4. No manipulation checks: blend engagement, Hill versus SNR suppression, capital release.
5. The chiral ring's sign is unused and its magnitude is near-constant.
6. The ledger is non-binding.
7. S4's BH pass depends on family padding; S2 and S6 are degenerate.
8. One maze per rung.
9. Beacons carry range and absolute heading; the harness supplies reset oracles.
10. Undeclared S7B-5 scent override; hardcoded report prose; "16 arrays".
11. C3 and CC7-1/-3/-4 cannot be adjudicated without the d424 text.

Recommendations for 7C:
- **S7C-1:** run a 2×2 of {sphere pool, additive clip} × {efficiency step on, off}, with `self_amp` as a third switch. Keep the goal fixed and open a shortcut to it so both routes are rewarded. Repeat in the default regime.
- **S7C-2:** run a 2×2 of {SNR gate} × {Hill gate} at constant total value weight. Move the landmark off the goal and report first-encounter capture separately.
- **S7C-3:**
  - Delete or wire in `I_field` and add an engagement counter.
  - Replace the vector-sum readout with a peak-ray readout.
  - Add forgetting (`S ← λS + zzᵀ`) so novelty regrows with staleness.
  - Widen corridors beyond 0.35 or let the blend act in contact.
  - Turn `W_seq` off and analyse censored time-to-goal.
- **S7C-4:**
  - Match thrust and curiosity gain across arms and route the control through the same branch with Ω forced to zero.
  - Let the sign of Ω set handedness.
  - Ablate the escape reflex in both arms.
  - Use a task where boundary following is necessary (no map, or islands).
  - Preregister intact versus symmetric equivalence in the open arena and a capital-drop threshold.
- **S7C-5:** add a headroom-matched control and a passive-decay control, and sweep `capital_budget_sq` from 0.03 to 0.64.
- **S7C-6:** sweep α over 0.18, 0.35, 0.6 and 1.0.
- **Ledger:** evaluate per tick, and use the α = 1.0 arm as a negative control that should violate it.
- **Protocol:**
  - Generate distinct maze topologies per seed.
  - Commit the lock hash externally before the fresh run.
  - Ship `results_d426.json` with the bundle.
  - Make the report prose verdict-conditional.
