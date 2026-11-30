# Independent Adversarial Audit: `claude-fable-5-2` Round 1 (`d424_coherence_capital_strategies`)

- **Model:** `claude-fable-5-2` (`--tools "" --permission-mode plan --output-format json`)
- **Zero-Truncation Bundle:** `443,666` bytes (`10,034` lines across all 10 files: `REPORT.md`, `PREREG_LOCK.json`, `audit_extract.json`, and all 7 locked `.py` files including `__init__.py`)
- **Duration:** `1072.25s`
- **Total Cost (USD):** `$7.796294`
- **Token Usage:** `{"cache_creation": {"ephemeral_1h_input_tokens": 227029, "ephemeral_5m_input_tokens": 0}, "cache_creation_input_tokens": 227029, "cache_read_input_tokens": 36271, "fallback_credit": null, "inference_geo": "global", "input_tokens": 2, "iterations": [{"cache_creation": {"ephemeral_1h_input_tokens": 227029, "ephemeral_5m_input_tokens": 0}, "cache_creation_input_tokens": 227029, "cache_read_input_tokens": 36271, "input_tokens": 2, "output_tokens": 103914, "type": "message"}], "output_tokens": 103914, "output_tokens_details": {"thinking_tokens": 97838}, "server_tool_use": {"web_fetch_requests": 0, "web_search_requests": 0}, "service_tier": "standard", "speed": "standard"}`
- **Raw JSON Receipt:** `/Users/parzival/.gemini/antigravity/brain/dd0aceef-5284-4719-b3b6-f9bce135a51d/scratch/d424_fable_audit.json`

---

## Verbatim Review Output

# Stage 7 (`d424`) adversarial audit

**Verdict: `MAJOR_ISSUES` on attribution and control fairness; the statistical record itself is clean.** The 3/6 tally, every p-value I could recompute, the Holm and BH adjustments, and the "PARTIAL / FAIL" label are correct and honestly reported. The problems are in what the results are claimed to show:

- **CC7-2** (the largest confirmed effect) is not single-factor.
- **The thermodynamic ledger** cannot fail.
- **S4, S5 and S6** use controls that lose by construction.
- **CC7-6** is the only confirmed rung I would call a clean single-factor result.

**What I could check.** I worked only from the pasted bundle, with no file or shell access in this session. I did not recompute any SHA-256, rerun anything, or see `results_dev.json`, `results_d424.json` or the Lean files. All arithmetic below was redone by hand from the per-seed table.

## 1. Preregistration, provenance, statistics

**Recomputed and matching:**

- **Means and rank sums:** all six primary means match. W− is 61 (CC7-1), 109 (CC7-3), 72 (CC7-4), 4 (CC7-5) and 11 (CC7-6, n=16).
- **Exact numerators enumerated by hand:** CC7-2 `2/2^20`, CC7-5 `14/2^20`, CC7-6 `110/2^16`, S4 `414/2^17`, and the unit check `74/512`.
- **Checked against tables only:** for CC7-1, CC7-3 and CC7-4 I confirmed the rank sums and that the reported p-values agree with tables and the normal approximation, not the exact numerators.
- **Multiplicity:** Holm (×6, ×5, ×4, ×3, ×2, ×1 with running max) and all six BH q-values are right.
- **Other tests:** the sign tests are right, and the two t-intervals I spot-checked (CC7-1, CC7-6) match.
- **CC7-6 robustness:** it survives Pratt zero handling (p = 84/65536 = 0.0013) and dropping the four speed-only wins (p = 0.0024).
- **CC7-1:** the t-interval and permutation test are nominally under 0.05 (p = 0.047), but its Holm threshold is 0.0167. NOT_CONFIRMED holds under every listed test; do not switch tests after the fact.

**Provenance caveats:**

- **Self-attested chain.** The lock and extract hashes agree 10/10, but both come from the same pipeline. There is no external timestamp, `fresh_files_present_at_lock` only checks four filenames, and nothing prevents delete, re-lock and re-run.
- **Tight timeline.** The lock is at 00:18:29Z and the parity receipt at 00:27:32Z. That leaves 9m03s for the 20-seed cohort plus two extra single-seed runs. It is plausible but should be checked against `duration_s`.
- **Seed re-range is undisclosed.** REPORT.md never mentions the move from `42411..42430`. The key question is which files held those constants. If any was an earlier d424 run, this is a second confirmatory attempt.
- **Scanner blind spots.** It misses `range(42400, 42500)`-style literals, non-JSON text files and unparseable JSON, and it records its scan root only in a file I did not see.
- **Dev artifact is not bound to code.** `results_dev.json` is hashed but carries no code hash, so nothing proves the locked code produced it.

## 2. Hygiene of engine and world

**No GPS leak found.** The engine imports only constants and helpers from the world. `step()` reads eight observation fields, `observe_consequence()` reads `outcome_shock`, and all maps live in a subjective frame anchored at the birth pose. There is no pickle, bare `assert`, ML library, or queue/heap search in the pasted sources.

**The claims are narrower than worded:**

- **The semantic check is lexical.** The regex uses word boundaries on six words, so "corners", "pad-entry", "baffle" and `fixed_chiral_wall` all pass.
- **The engine carries task-shaped heuristics:**
  - The chiral modes are hand-coded wall-followers with a stand-off target.
  - There is an explicit "side ray open while adjacent rays blocked, so turn in" pivot rule.
  - The capital gain is gated on boundary-density thresholds (0.22 / 0.18) that the comments tie to the two CC7-4 arenas.
- **"Zero AI/ML, zero neural networks" is true only of libraries.**
  - Equilibrium propagation on a 64-unit network, scored against a von Mises action density and multiplied by reward, is policy-gradient learning.
  - Sherman–Morrison is recursive least squares.
  - The log-ψ planner is soft value iteration on a grid.
- **Sensor priors and side channels.**
  - The landmark orientation channel carries the true heading phase, so it is a compass near landmarks.
  - Landmark codes are unique anonymous beacons.
  - The engine hardcodes the world's landmark envelope (0.115) and scent range (0.28).
  - The harness signals episode boundaries via `begin_new_life` and map resets via `reset_spatial_map`.
  - `regime_sig` is a noisy one-hot of the hidden lock state.
- **"Zero dead code" is false.** `_FIXED_SM_LM_PROJ` and `alpha_cur` are unused, and several world entity kinds never appear.

## 3. The five pillars

**Pillar 1 (shared-pool `W_seq`).** The Lagrange price formula and sphere retraction are correct. However, a tangential projection followed by renormalisation points in the same direction as plain additive-plus-renormalise with a rescaled step, so the "Lagrange competition" adds nothing over the flat control's Frobenius clip. The real differences are a 0.35–4.5× efficiency multiplier on learning rate and a 0.25%-per-tick drag. I reproduced the flat arm's unit-test output `[4.5792, 2.0078]` from learning rate 1.0725 alone, so that test demonstrates a 4.5× rate difference. `wseq_pruning_events = 30,878` mostly counts drag ticks.

**Pillar 2 (arbitration).** The reference gradient (0.03) is far below any decaying field's log-gradient (at least 0.167 per cell). The "SNR" therefore saturates and acts as a presence gate: the habit is switched off wherever any value field exists.

**Pillar 3 (information gain and ledger).**
- The Sherman–Morrison update and determinant-lemma telescoping are exact, and the 3.8e-12 check is a valid implementation check. It is an algebraic identity, not evidence for anything empirical.
- `I_t = log(1+q)` is twice the Gaussian mutual information.
- `S` has no forgetting and persists across lives.
- **The ledger is vacuous:**
  - Work and ΣI are both non-negative and monotone.
  - The three terms have incommensurable units.
  - The scale is a free constant: the code uses 0.001 and its own comment says 0.01.
  - `ΔC` is the last tick's plan energy, not a tracked change.
  - After restart, work resets while ΣI carries over.
  - ΣI averages about 79 per organism against about 2 for work, so the gate reduces to "ΣI ≥ 0.001·ΔC", and the minimum margin is +27.4.

**Pillar 4 (chiral ring and modes).**
- `cpg_drive` saturates at 1.0 for any current above 0.5, and the observed minimum is 0.82. The ring's only live output is therefore a roughly ±30% scale on the curiosity source, which a log-gradient mostly cancels.
- `I_chiral > 0` is guaranteed by the initial winding, not learned.
- Reward does not enter the mode-capital gain at all, despite the docstring.
- Median chiral capital after the dense maze is 0.043, near the 0.020 floor and down from 0.353 at initialisation.

**Pillar 5 (EP budget, resonator, restart).**
- The ±β gradient check is the one genuinely non-vacuous numerical check, and it passes.
- The shared pool is global renormalisation.
- The resonator works (4.05 floors against 6.00), though a maximum of 5 floors with at most 4 true regimes means at least one spurious floor in some seeds.
- The restart is symmetric across arms with the same restart seed, so d423 N3 is resolved as described.
- The byte round-trip, hermiticity and zero trigger reward are exact by construction.

## 4. Control fairness

| Contrast | What the flag actually changes | Assessment |
|---|---|---|
| CC7-1 | Consolidation rule, efficiency multiplier, drag | Cap-matched, not gain-matched; three mechanisms |
| **CC7-2** (confirmed) | Habit routing **and** direct scent steering | Not single-factor (C1) |
| CC7-3 | Exposure rate, fatigue rate, novelty stamps, curiosity boost, novelty damping | "Matched budget" is impossible (see below) |
| CC7-4 | Mode mixture, plus a frontal side-step the symmetric arm lacks | Two mechanisms |
| **CC7-5** (confirmed) | Pooling scope of the norm budget only | Clean flag; total cap matched, but per-bank ceiling is ¼ and the control cannot unlearn |
| **CC7-6** (confirmed) | Effective portal conductance only | Clean lesion; restart, floor capacity and seeds identical |
| S1 | — | Path length is not conditional on capture; a stalled life scores as "short" |
| S2 | — | Same lives as CC7-2; inherits C1 |
| S3 | — | Null |
| S4 | — | Control designed to fail |
| S5 | — | Control pinned by arithmetic |
| S6 | — | Control exactly 0.000 in 20/20 |

**CC7-2 in detail.** In `step()`, the block that blends positive scent into the steering direction and raises `alpha_mb` to `s_scent` sits only in the `snr_free_energy` branch. The control has no direct scent steering. `open_side_doorway_with_closer_goal` sets the side goal's scent range to 0.33, commented "reaching threshold". At the corridor centreline beside the door, that gives a scent of 0.164–0.187. This is above the intact-only blend threshold (0.14) and below the shared mapping threshold (0.22); at the default range it would be 0.098. The control therefore fails to perceive the door, not because of habit. The 60/60 against 8/60 side-door captures are consistent with this.

**CC7-3.** The control's exposure rate equals the intact arm's only when exp(−I_t/0.25) = 0.5, and its fatigue rate only when the same quantity is 1/3. Both cannot hold. From the reported totals, mean I_t is roughly 0.1, so the intact arm likely ran about 30% hotter on both.

**CC7-5.** The effect is real, but it reads as "a shared norm pool beats per-bank clips when learning only happens on non-zero outcomes". Zero-reward decoys give the isolated arm no way to shrink an obsolete bank, which is why its S5 ratio sits at exactly 5/12 (0.4164 ± 0.0014). The regime is also tuned to bind (cap 0.06, learning rate 44, 16 substeps).

**S4.** The fixed-wall arm steers 72% along any sensed wall, and the arena's own comment says the start is chosen so it "locks onto the perimeter". Goals are more than 0.5 from the walls. Its median score is 0.

**S6.** The flag bundles six mechanisms: low-pass, coherence gate, carve dwell, switch hysteresis, prototype refinement and a latched pose trace. The raw arm carves all six floors on noise and never scores.

**Why three rungs missed.** The common cause is that four dev seeds cannot validate anything: the smallest two-sided exact p at n=4 is 0.125, and the same seeds were used to tune. Stale docstrings show the environments were retuned during development (σ 0.72/0.30 became 0.58/0.25, 25 walls became 20, the 14-cell loop became 8).

- **CC7-1:** possibly real but underpowered. The standardised effect is about 0.47, which gives roughly 30% power here and would need about 60 seeds. Outcomes are bimodal: six large wins against a tight cluster of seven losses near −2. The efficiency multiplier also down-weights the inefficient discovery life and up-weights fast repetitions of the old loop.
- **CC7-3:** a true null (11/9, discovery 30 ticks slower). Novelty is only sensed within 0.30 of a landmark, so it cannot pull toward unvisited rooms. High novelty slows exposure, which rewards lingering rather than coverage. Both arms already find about 2.6 of 3 goals.
- **CC7-4:** the chiral gain gate is rarely met in two-cell-high tiers, so capital collapses and the arms converge. By my reading of the score structure, goal counts split 5 seeds to 4, with a small speed edge in 9 of the 11 equal-goal seeds. The control is near ceiling (median 5.34).

## 5. Numbered issues and read-only diagnostics

**Critical (changes what can be claimed)**

- **C1** — CC7-2 is confounded by intact-only scent steering plus a scent range tuned into the 0.14–0.22 window. Attribution to habit arbitration is unsupported.
- **C2** — The thermodynamic ledger is vacuous and its scale disagrees with its own comment. The "≥ 0 verified" claim has no evidential content.
- **C3** — S4, S5 and S6 are not valid support (designed-to-fail, pinned, and floor controls). S1's metric is ambiguous and S2 duplicates CC7-2. None can rescue an unconfirmed primary.

**Notes**

- **N1** — CC7-5: per-bank ceiling is ¼, the control has no unlearning path, and the binding regime is tuned.
- **N2** — The CC7-1, CC7-3 and CC7-4 flags toggle bundles; "gain-matched" and "matched-budget" are false or unverified.
- **N3** — The BudgetRule projection is equivalent to additive-plus-renormalise; unit test 5 measures a rate multiplier.
- **N4** — The chiral ring is causally near-inert, and the modes are hand-coded wall-followers.
- **N5** — "Zero AI/ML / semantic words / dead code" hold only lexically.
- **N6** — Provenance is self-attested: seed re-range undisclosed, scanner blind spots, dev artifact unbound.
- **N7** — Three rungs change organism constants. CC7-1 uses `wave_kappa0` 0.65 and `grad_eps_log` 1e-3, which shortens the planner's range so habit matters. This is not one organism.
- **N8** — Several headline "invariants" are exact by construction.
- **N9** — Stale docstrings and hardcoded report prose. "Zero controls at the 0.0000 floor" is true of the six primary controls but not S6.
- **N10** — `I_t` is twice the standard convention and self-extinguishes without forgetting.

**Observations**

- **O1** — All three confirmations are within-architecture lesions, not external baselines.
- **O2** — The efficiency metric's `max(0.04, energy)` creates a 16.25 ceiling.
- **O3** — Library versions are not enforced at run time.

**Diagnostics from existing files (no reruns)**

1. Check `duration_s` and `workers` against the 9m03s window; check file birth times and git history for the lock.
2. Grep for `42411..42430` to identify the overlapping files and their dates.
3. Back out `ΔC = (W + ΣI − margin)/0.001` per arm; report the margin at 0.01 and the scale at which it would bind.
4. Compare intact against the symmetric arm's `open_score` (already computed). This is the real test of S4.
5. Read `final_bank_caps_sq`: is the toxin bank drained in the shared arm?
6. CC7-6: read `disc_goals` and goal counts per arm, and explain the four exact ties.
7. CC7-1: condition path length on capture, and stratify by maze handedness recomputed from the seed.
8. Place the four dev contrasts inside the fresh distribution.

**Diagnostics needing a new exploratory harness**

Use a separate directory with `NUMBA_CACHE_DIR` redirected. Never run `--dev` or `generate_report.py`, which overwrite locked artifacts.

9. **Decisive for C1:** run both CC7-2 arms with `w_seq_capital_mode="off"`. If the gap persists, it is not about habit.
10. Rerun CC7-2 with the side-goal scent range changed after opening to 0.28 and to about 0.40.
11. Log the `info_gain_It` that `step()` returns, to measure realised exposure and fatigue multipliers.
12. Log mean whisker contact in the labyrinth: what fraction of ticks exceed 0.22?
13. Run the resonator with `regime_resonator_alpha=1.0` to separate the low-pass from the rest of the bundle.

Label all of these exploratory in `REPORT_ADDENDUM.md`; none changes the 3/6 outcome.

Nothing was modified. This session has no file-writing or plan-approval tools, so the audit is delivered inline rather than as a plan file.
