# Adversarial re-audit: Track 1 v2.1 (`directed_seq_v2_1`)

**This is a static audit of the pasted packet only.** I ran nothing and opened no files. This session has no file or shell tools, so I couldn't write a plan file either.

Not audited:
- `body.py`, `pacemaker.py`, `keys.py` and `substrate.py`;
- the Step A and Step B scripts and `step_b_dev_tune.json`.

In the pasted JSON, every per-seed `conditions` block and Test 1's `leaky_ep_metrics` are empty (`{}`). So I could check per-seed claims only against the summary min, max and mean.

## Verdict: **PASS-WITH-REPAIRS** (fresh-seed scratch study; not yet promotable to Foundation)

The central repair is real:
- `bell_hold` is False on every call path.
- Traces decay in physical time.
- Sequence learning survives on 10 held-out seeds, with the collision seeds kept in the headline averages.

The four MUST-FIX items below are about what the report claims, not about the code's arithmetic. Each needs text changes plus at most one small run.

## First, an erratum to my v2 audit (it changes how M1 reads)

**My 13.6-tu and 28.7-tu intervals were wrong.** Register A stays lit through its own recall and EP± windows, so a physical trace recharges during them. The real quiet intervals are:
- 3.1 tu for A→B (B's gap plus race);
- 18.2 tu for the A→C skip and for P→B.

The report's Step A note is correct, and the learned weights confirm the corrected accounting:
- At γ_s = 0.075: e^(−0.075·18.2) = 0.255, so pre_s = 0.205 and the steady state is W_ctx ≈ 0.205/(0.205+0.08) = 0.72. The observed value is **0.70**.
- At γ_s = 0.14 (Step A): e^(−0.14·18.2) = 0.078 gives weak but nonzero W_ctx. The observed value is 0.19.

**Corrected bands** (trace norm ≈ 0.99, fast floor 0.12, slow floor 0.05):
- Fast: 0.99·e^(−3.1γ) > 0.12 and 0.99·e^(−18.2γ) < 0.12 give **γ_f ∈ (0.116, 0.68)/tu**, not (0.070, 0.147).
- Slow: P→B learning needs **γ_s < ln 20 / 18.2 ≈ 0.165**, not 0.097.

**What this means for γ_f = 0.13:**
- It is admissible, but it sits about 12% above the skip-learning cliff.
- At 0.12 the skip margin is only 0.0085.
- At 0.11 the A→C pre-trace becomes positive (0.134 > 0.12).
- Step B's sweep {0.12, 0.13, 0.14} never crossed either edge of the band. The "flat plateau" is a narrow strip pressed against the lower wall.

My v2 prediction for Test 3 was also wrong. I said it would fall to `ctx_off` (≈ 63%). It went to 0%, because W_seq ≡ 0.

## Answers to your four questions

1. **M1: no freeze remains, but the physical clock is not fully continuous.**
   - The only trace gate is `# 0d if not bell_hold`.
   - Every `run_window` call passes `cfg.bell_hold`, which is False. That includes `run_gap`, the carving re-race, `ep_measure` and `free_roll`, and `main()` asserts it.
   - However, three protocol resets and one time skip remain, and the report doesn't disclose them (N4).
   - Unfreezing also opened two new channels (S1, S2).
2. **M2–M5.**
   - M2 is fixed and fully instrumented.
   - M3 is now honestly scoped in §5.
   - M4 gives a valid upper bound, but the metric can't tell the arms apart (S5).
   - M5 is fixed in substance, but the band ratios are cut off at the sweep edges (S6).
3. **Fresh seeds: isolated and complete, with three problems.**
   - RNG streams are disjoint from dev, no seed was dropped, and n = 10 in every summary.
   - The statistics code is correct.
   - Problems:
     - "Preregistered" is self-attested (N2).
     - Multiple comparisons are not controlled (S7).
     - `scalar_real` is a phase-corrupting control, not a scalar-coupling control (N3).
   - `sym_edge` and `sym_both` are valid controls. `nofat` was run only at the treatment's drive (S9).
4. **New problems.** I found no new code bug that moves a headline number. Overclaims did creep in, and one of them is my own wrong band (N1).

## MUST-FIX

**N1. Retract the band citations.**
- Remove "γ_f = 0.13 ∈ Opus's derived band (0.070, 0.147)" and "γ_s < 0.097". The report's own Step A interval accounting invalidates them.
- Cite the corrected bands instead.
- State that γ_f sits about 12% above the skip cliff and that Step B never probed the cliff.

**N2. "Preregistered" is not evidenced.**
- The SHA-256 digests are computed inside the same `--suite both` run that wrote the fresh results. They prove which code ran. They don't prove the code was frozen before seeds 201–210 were first seen.
- No primary endpoint, horizon, α or test family was declared.
- Fix, either way:
  - Produce evidence dated before the fresh run: a commit, a prereg file older than `results.json`, or a digest log written beforehand.
  - Or relabel as "held-out seeds, frozen code (self-attested)."
- Either way, declare primary endpoints before the next held-out run.

**N3. The complex-vs-scalar headline is a readout effect, not a sequencing effect.**

At the register level, scalar matches directed:

| Metric | directed | scalar |
|---|---:|---:|
| Test 2 `reg_exact_12tu` | 0.62 | 0.62 |
| Test 2 `reg_prefix4` | 0.92 | 0.93 |
| Test 4 `reg_ge_2rev` | 0.90 | 0.88 |
| Test 2 mouth exact | 0.81 | 0.41 |
| Test 4 mouth ≥ 2 rev | 0.90 | 0.43 |

The whole gap is in the mouth readout.

**Why, from `# 2b`:**
- The scalar branch adds `w·z_i[u]` into unit u of register j. That copies register i's two-unit relative phase into register j.
- The rank-1 complex block instead injects into register j's own stored pattern ŵ_j.
- The coherence score ignores global phase, so relative phase is exactly what the mouth reads.

**Fix:**
- State this in the Executive Summary.
- Either measure "destructive phase interference" or drop the phrase.
- Drop "never catches … at any mouth gain". The scalar arm's `joint_7.5` is still rising at the top of the sweep (0 → .26 → .34 → .44).

**N4. Complete the M1 accounting.** "bell_hold = False everywhere (… free-roll)" is true, but the clock still breaks in four places:
- **`run_iti` jumps 55 tu analytically.**
  - It multiplies `fast_vec`, `slow_bell` and `fatigue` by e^(−γ·55) instead of simulating them.
  - The body is not simulated during the jump, and the pacemaker is teleported to 0.05.
  - The ITI is load-bearing:
    - Without it, Test 2 learns a D→A edge. Suppressing that needs 0.99·e^(−0.13·(ITI+3.9)) < 0.12, i.e. ITI ≳ 12 tu.
    - At Step A's 35 tu, the slow bell leaks across episodes: e^(−0.075·38.9) = 0.054, which is above the 0.05 floor.
- **`free_roll` resets state.** It calls `clear_bells_and_fatigue()`, which zeroes the traces, the context bells and fatigue before every rollout.
- **The pacemaker is paused while traces run.** In the carving re-race and the ITI gap, `pm_active=False` stops the pacemaker but the traces keep decaying. The clocks are now decoupled in the opposite direction from v2.
- **Inherited protocol reset.** The per-item `clear_depth` gap forcibly resets oscillator state.

Disclose all four in the M1 row. Also simulate one full ITI (5,500 steps) and confirm that no register ignites spontaneously, since the analytic decay assumes none does.

## SHOULD-FIX

1. **Unfreezing created a target→trace channel.**
   - The fast trace's time constant is about 1/(3·pa) ≲ 0.1 tu.
   - So at B's tune, f̂_A is A's state at the end of EP−, which was nudged away from the target with mouth reciprocity on.
   - The STDP rule reads no labels, but its presynaptic phase is shaped by the EP target. This mostly changes push magnitude via ⟨f̂_A, z_A⟩, because ŵ_B is set during the label-free tune window.
   - I'm withdrawing my v2 "STDP is label-free — VERIFIED CLEAN" to a qualified status. Report the cosine between f̂_A at its tune end and at B's tune.
2. **`run_gap` never clears the mouth.**
   - `offset` covers only the sensory units (`[:width]`) and the hidden units (`[first_hidden:]`).
   - With traces now live during recall, a mouth still holding the previous word (if `EXCITABILITY_IO` lets it persist) can re-light the previous register through `hidden_from_mouth=1`. That would refresh its trace.
   - This is a candidate cause of the unexplained small edges:
     - skips: 0.029 (seed 201) and 0.030 (seed 209);
     - reverse edges: 0.028 (seed 208), 0.030 (seed 210), 0.007 (seed 203) and 0.004 (seed 209).
   - Fix: clear the mouth in the gap, or log register powers during recall.
3. **W_ctx is a second directional mechanism, not only a branch selector.**
   - P's learned context row is empty, so the backward push A→P clips to `ctx_min` = 0.45. The forward push to B clips to `ctx_max` = 1.45.
   - That is a 3.2× forward bias at the hub, and it explains why `sym_seq_only_edge` keeps 96.3% hub exit.
   - Reword §4.3 to say so, and note that the clip bounds are hand-set.
4. **The leaky gate doesn't "degrade smoothly" end to end.**
   - The clone-EP error is linear in ε (0.22% → 1.11%).
   - But on seed 208, `leaky_0.01` gives an end-to-end ΔC of 0.073. That is about 50× the median and about half the broken-gate mean.
   - That points to a discrete divergence, probably a winner or carving flip. Diagnose it.
   - Separately, the gate turns fatigue charging on or off (`g_roll > 0`); it doesn't scale it. Say so wherever the report says the gate controls fatigue charging.
5. **M4: the peak metric can't tell the arms apart.**
   - `post_release_peak_unit_amp` is identical to within about 1e-9 across directed, scalar, zero and sym_norm in Tests 2 and 4.
   - So the maximum is reached before the gate opens, while the arms are still identical.
   - It remains a valid upper bound for the W_seq phase, but the substrate's quintic sets it (about 1.7, against a rail of 6).
   - Report the maximum over steps where `g_roll > 0`, and the overshoot at each hop.
6. **M5: the bands are cut off at the sweep edges.**
   - No-fatigue tops out at the grid edge (28) and with-fatigue `reg_p4` at 54, so both ratios are lower bounds.
   - "No-fatigue slightly wider" is therefore not established.
   - `band_range` also never checks that the passing scales are contiguous.
7. **Statistics.**
   - Report the sign test next to Wilcoxon. For scalar at 12 tu the result is 7/1/2 with sign p = 0.18; the report quotes only Wilcoxon p = 0.023.
   - The one collision tie caps the attainable p at 0.0039.
     - Holm over Test 2's 14 paired tests needs 0.05/14 = 0.0036, so **nothing survives**.
     - Within one horizon (7 tests) everything survives, as it does for Test 3 (8 tests) and Test 4 (5 tests).
     - Pre-declare test families, or raise n.
   - t-intervals on bimodal per-seed rates exceed 1 (e.g. 1.126). Use a bootstrap or exact seed counts.
   - Replace the `_T_CRIT_95` fallback of 1.96 for missing degrees of freedom.
   - "Exact Student-t" should read "t-based".
8. **Tuning favors the treatment arm.**
   - `seq_scale` and the fatigue and context parameters were tuned for the directed arm.
   - Sweep `seq_scale` for `scalar_real` (its mean hop push is 2.82 vs 3.25) and for the sym arms.
   - Add a phase-preserving scalar control.
9. **`directed_ctx_nofat` was run only at seq_scale 26, where removing fatigue produces domino hops.**
   - Add a run at matched effective drive (≈ 26 × 0.30 ≈ 8), plus a small sweep.
10. **Collisions.**
    - Tests 1 and 2 share cues (`make_cues_and_actions(seed)`), so seed 204 is one collision event, not "1/10 per task" twice.
    - A rough Rayleigh estimate gives P(overlap > 0.5) ≈ e^(−16·0.25) ≈ 2% per cue pair.
      - That is about 10%, 17% and 5% per seed for 4, 5 and 3 cues, which fits the fresh rate.
      - It also makes dev's 0/15 about 20% luck.
    - Seed 208 went through the `rerace_match_retry` branch. That branch never checks that the new winner equals `best_used` and never marks it in use, so the two cues merge by design.
    - Either enforce a minimum cue separation in the prereg or fix `accept_bar`/width upstream. Report results conditional on distinct homes as a secondary analysis.
11. **"Held" really means "no further lit transition".**
    - `stalled_a` and `D_held_to_12tu` only test `len(seq) == k`, so a register that goes dark still counts as held.
    - Measure power above threshold before claiming it "matches the Kramers lifetime".
12. **Unsupported attribution of low-push hops.** "10.1% low-push hops ≈ thermal escape after completion" (dev: 5.1%) needs a breakdown by hop position.
13. **Exact common random numbers.**
    - Conditions reuse the mutated `org` without restoring its state. The carryover is visible at about 1e-10 in `init_clamped_peak_unit_amp`.
    - It's harmless here, but use `clone()` per condition.
14. **Packet completeness.**
    - Include the Step A and Step B scripts, configs and hashes, and the unstripped per-seed records.
    - Without them, three claims can't be checked: seed 207's "100% reverse", "6.39 tu on 9 seeds", and the per-seed leaky metrics.

**Language to fix:**
- "Self-sustained bounded cyclic **limit cycle**":
  - There is no attractor evidence: no return map, no perturbation test, and nothing beyond gate closure at about 5.98 rad, which some rollouts reach (6.12).
  - Say "sustained forward hopping within one ≈ 16.5-tu gated window" instead.
- "**Homeostatic exhaustion**":
  - Release rises with a_m, so the mechanism is activity-dependent release facilitation, i.e. a dwell timer.
  - The module docstring still describes "inhibitory-transmitter depression", but `fat_inh` = 0.
- Also tone down "genuinely gates" and "fully consistent with Kramers".

## VERIFIED CLEAN

- **M1 trace path:** `bell_hold` is False on every call path, and §0d is the only trace gate.
- **M2:**
  - In the kernel, `pm_active=False` forces `g_roll = 0`.
  - `step_max_gate` is recorded every step.
  - Every `present_cue` window, including the carving gap and re-race, feeds `max_gate_seen`.
  - The logged maximum is 0.0 for each test's main organism, dev and fresh, Tests 1–4.
  - Fresh Test 1 logged 29 re-races (9×3 + 1×2), all unused-search.
- **Step A** reproduces the negative prediction, and its interval physics is correct.
- **Fresh isolation:** none of the stream offsets for seeds 201–210 collide with 101–105. For example, the cue streams are 50201–10 / 50701–10 / 50901–10 vs 50101–05 / 50601–05 / 50801–05.
- **Noise matching:** body `rng` and `pm_rng` are matched per condition. The one-way mouth is confirmed: `directed` and `gain1` share register metrics.
- **No dropped seeds:** n = 10 in every summary, and the collision seeds are inside every headline mean.
- **Statistics code:**
  - ddof = 1 and t₀.₉₇₅,₉ = 2.262157 are correct.
  - The exact sign test is right. Hand checks: 7/2 → 0.1797, 9/0 → 0.0039, 10/0 → 0.00195.
  - The Wilcoxon enumeration is exact, with zeros dropped and average ranks.
- **No learning during evaluation:** plasticity is 0, C is only written back when `key_plasticity > 0`, and overrides are copies.
- **Controls are built correctly:**
  - `sym_edge` preserves the forward blocks exactly.
  - The `sym_both_*` arms symmetrize W_ctx correctly.
  - `nofat` sets rel ≡ 1.
- **Rail-hit counting** is correct.
- **M5:** the ">9×" claim is retired and both arms are compared on the same criteria.
- **§5 limitations are honest**, including the fact that no-fatigue is wider on `reg_p4`.
- **Generalization holds on distinct-home seeds:**

| Test | Fresh (distinct-home seeds) | Dev |
|---|---:|---:|
| T2 at 7.5 tu | 88.9% | 94% |
| T2 at 12 tu | 68.9% | 74% |
| T3 | 89.4% | 90% |
| T4 | 100% | 98% |

## Numbers vs JSON

Every value in the Executive Summary, §3.2 and the §4.1–4.4 tables matches the JSON, with two exceptions:
- Test 4 `shuffled` post-release peak: the report says 1.689, the JSON says **1.693**.
- Table 4.1's recall column is headed σ = 0.25 / 0.55, but the broken-gate row fills it with gated-eval and broken-eval values.

Several per-seed claims could only be back-solved from the summary mean and min: 88.9%, 68.9%, 89.4%, 13.87 hops and 183/190. All are consistent. The claims in S14 can't be checked at all.

## Next sharpest falsifiers

1. **Continuous clock.**
   - Remove the per-cue `set_pacemaker_phase(0.05)`, simulate the ITI, and drop the free-roll reset, so one pacemaker and one body run through all of training.
   - Prediction: the gate opens during some encode/EP windows unless the schedule is phase-locked.
   - This decides whether "pacemaker-gated non-interference" is physics or scheduling.
2. **Phase-preserving scalar.**
   - Set push_j = s·W_r[j,i]·rel_i·‖z_i‖·ŵ_j.
   - Prediction: it matches `directed_complex` on both register and mouth metrics. That would mean the "complex 2×2" content reduces to storing the postsynaptic pattern.
3. **The γ_f cliff.**
   - On new seeds, run γ_f ∈ {0.10, 0.11} and {0.3, 0.5}.
   - Prediction: A→C skip blocks larger than 0.1 appear at γ_f ≤ 0.11, and forward learning survives at 0.5.
   - If the skips don't appear, my corrected accounting is wrong.

## Open before Foundation integration

- **Audits:** the imported substrate modules and the Step A/B scripts.
- **Reproduction:** an independent rerun from the frozen hashes, with a bitwise `results.json` comparison.
- **New seeds:** fix N1–N4, then run on seeds 301 and up (n ≥ 20) with endpoints declared in advance.
- **Physics:** the continuous-clock run, and collision handling fixed upstream.
- **Scale and continual learning, all untested:**
  - anything beyond 16×16 with 3–5 items;
  - overlapping sequences;
  - continual overwrite with no episode boundaries (D→A would then be learned);
  - K = 32 Stage 2.
- **How to file it:** enter the result as empirical, protocol-scaffolded, n = 10. There is no Lean statement; only the ε = 0 implementation invariant is formalizable as it stands.
- **THREAD protocol:** if this track has a row in `LIVING_MIND_THREAD.md`, it needs this verdict. I couldn't check or edit that file here.