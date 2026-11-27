# Audit of Wave 6 Track 6B (`d410_working_context_freeroll`, W_seq v2.4)

## Verdict: PASS-WITH-REPAIRS

- **Statistics:** I recomputed every test I could from the §5 table by hand, and each matches the report exactly.
- **Code:** I found no defect that changes a result.
- **Repairs:** All but one are reporting or scope fixes. They can be made in `generate_report.py` and the prose without touching the frozen code or rerunning the fresh seeds.
- **One blocking check:** confirm the fresh seeds were never touched during development (R1). If they were, the freshness claim fails.

What I could not see: the d405 code, `body.py`, `pacemaker.py`, the dev scripts and the results JSONs. Points marked *(inferred)* are my reconstruction from config step counts, not logged numbers.

---

## 1. Preregistration, lock and provenance

**Verified from the pasted files:**
- **Timing:** the lock comes 1.03 s before the fresh start. The runtime of 1375.2 s equals finish minus start.
- **Code hashes:** identical across `PREREG_LOCK.json`, `AUDIT_MANIFEST.json` and `REPORT.md`.
- **Modules and git:** `HEAD` matches the lock, and all 12 module hashes are equal at lock time, run time and in the live subprocess.
- **Guards:** the AST check confirms 0 bare `assert`s. `_require` raises `RuntimeError`, so the checks still run under `python3 -O`.
- **Determinism:** the seed-341 comparison is a dict equality on JSON floats, which round-trip exactly, so the bit-exact claim is sound.

**Gaps:**
1. **The lock is self-attested.** At session start the whole `d410_working_context_freeroll/` directory was untracked in git (`?? ./`). That the lock existed before the run rests only on file timestamps.
2. **The seed-freshness scan has three blind spots:**
   - It explicitly skips d410 itself, so the seeds used by `dev_proto_w1234.py` and `dev_diag_w12.py` were never checked.
   - Its name filter (`wseq`, `directed_seq`, `d394`, `d399`, `d405`) misses d406–d409 and `d411_delayed_temporal_credit`. d411 is also untracked and sounds like it belongs to the same line of studies.
   - It only reads keys named exactly `seed` or `seeds`.
3. **The git-status check lists 8 core files but not the two `__init__.py` files.** Those are hashed, but never compared against `HEAD`.
4. **Numba cache:** the determinism reruns share `.numba_cache`. Numba invalidates its cache by source modification time and size, not content. The risk is low; one rerun with an empty cache directory would close it.
5. **The footer says the generator output is "byte-identical under `python3` and `python3 -O`."** Nothing records this; the manifest only shows `generator_optimize_flag = 0`.

---

## 2. Physics and code

### W1 and W2 (the working-context bank)

**Verified:**
- **Label-free bank:** the bank equation (`0g`) matches the docstring. It reads only `power_above`, its own `wc`, and the homeostat variable `v` (through `v_down_clear`). There are no cue labels, distractor flags, pacemaker phase or episode index.
- **Clearing works as designed:** the clearing rate 0.033 exceeds the threshold `wc_well·(1−θ)²/4 = 0.0225`. My integration under full DOWN state gives about 57 tu to fall from 1 to θ and about 80 tu to fall below 0.02. That fits the training-ITI maximum of 0.0189 and the `wc` at release of 0.794 at Δ = 50.
- **The arms are matched:** same seed, same structure and noise RNG, same evaluation RNG offsets (95000, 95500, 96000+Δ), `refrac_mode = 6`, same `ctx_*`. Only `wc_mode` differs. That also changes what trains `W_ctx` (`wc` instead of `slow_bell`), which is part of the mechanism being tested.
- **The ablation is clean:**
  - Both arms clone the same trained organism and reuse the same RNG streams.
  - `self.wc[:] = 0.0` is applied at `post_s // 2`, and everything else is left alone.
- **The exit counts are consistent:** 77.5% hub exit means 186 exits. The per-seed acc-given-exit fractions force the exit count for each seed, and the only allocation that sums to 186 gives seed 343 six exits and seeds 341 and 347 twelve. That reproduces "6–12/12" exactly.

**Issues:**
- **(a) The passive comparator is weak by design.** It is d405's default `slow_bell` with `slow_decay = 0.075`, a time constant of about 13.3 tu. The delays of 25–50 tu are 2–4 time constants, and passive acc-given-exit is 53.7%, which is chance. W1 shows the latch beats d405's leaky trace, not passive carry in general. There is no decay-matched passive arm.
- **(b) Shielding is by order, not content.** The write gate is `max(0, 1 − 2.2·W_other)`, so whatever lights up first after the ITI owns the slot. A distractor arriving before the commit cue would capture it. The report only mentions the mid-trial switch case (P → Q).
- **(c) The latch horizon is finite.** `wc` below 1 at Δ = 50 (0.794) can only come from the `v_down_clear` term. So the homeostat's DOWN state starts inside the trial before the probe at 50 tu. The silent-50 `wc` at release is computed but not reported. Nothing beyond 50 tu was tested.
- **(d) W2 rules out less than the prose implies.**
  - **`slow_bell` has no pathway to behavior in `wc_mode = 1`:** both `ctx_mod` and `W_ctx` plasticity read `wc` instead. Listing it as "untouched" overstates what was ruled out.
  - **The reset reopens the slot:** the committed slot's `wc` at release is 0.045, so the context is not re-latched. Instead the next lit register (X2 or probe A, whose `W_ctx` columns were never trained) takes the slot.
  - **Result:** both B and C sit near the `ctx_mod` floor, and acc-given-exit falls to chance (42.8%, against 50%).
  - **Wording:** this is still a causal result. But the right word is "shows", not "proves", and the effect is erasure plus capture by a non-context register.
- **(e) Pre-commit `wc` on test trials is never reported.** `delayed_distractor_probe` returns `iti_max_wc_after`, but `_run_condition` drops it. The table's "Max ITI `wc`" column comes from training ITIs. A stale latch would cause errors on the alternating P/Q trials, so the intact arm's 98% acc-given-exit bounds how often that happens, but it is not measured. This also bears on whether an ablated trial (which ends with A or X2 latched) contaminates the next one.
- **(f) The W2 table row copies values from the intact arm.** Its "Distinct", "X1,X2 Capture 100.0%" and "Max ITI `wc`" columns come from `s_act` (the intact arm), not from the ablation trials. The ablation's capture rate exists per seed in `distractor_delay_mid_ablation.distractor_capture_rate`.

### W3 (the flux-gated homeostat)

**Verified:**
- **The flux is computed correctly:**
  - Φ is computed before the EMA update, with α = dt/τ = 0.02.
  - The discharge term is `−g·max(0, Φ−Φ₀)·(1−v_down)·u`.
  - It reads only hidden register powers.
- **The last-lit time is honest:** it is the last lit sample (`(idx+1)·10` steps in the ITI, `lit_idx[-1]·dt` in rollouts), so a brief dip cannot cut it short.
- **M5 and M6 share every parameter** except the mode.

**Issues:**
- **(a) The UP-state gate is a ramp, not a switch.** `v_down = clamp(v, 0, 1)`, not `(v − 0.5)/0.5`. So the flux term is still at 50% at v = 0.5, while inhibition and `wc` clearing begin at v > 0.5. The term only vanishes at v ≥ 1; the DOWN fixed point is v* ≈ 1.08 by my calculation. This is harmless in practice (T2 does quench), but "vanishes in the DOWN state" is wrong for v between 0.5 and 1.
- **(b) The T4 horizon is right-censored.** An 8000-step rollout can show at most 80.00 tu of last-lit time, and 19 of 20 seeds sit exactly at 80.0. M6's real horizon is at least 80 tu and unmeasured. The confidence interval [49.24, 51.37] is on a capped variable. "~80 tu" should be "lit to the end of the 80-tu window".
- **(c) The discharge comes in bursts, not continuously.** Mean T4 rollout flux is 1.79, below the 2.0 threshold, so discharge happens in bursts at hops (peak 4.52).
- **(d) The flux separation is confounded with the pacemaker gate** *(inferred)*.
  - **T2:** a 4-cue episode ends about 62–66 tu into the 200-tu cycle. Adding M6's ITI last-lit of 37.9 tu puts the quench at about 100–104 tu, right when the gate opens (about 101 tu).
  - **W1 training:** episodes end about 47–51 tu in, and the quench comes before the gate opens.
  - **So:** the stalls in training ITIs are mostly closed-gate stalls, while T4 rollouts are entirely gate-open.
  - **Indirect evidence for gate-open quenching:** in W1 evaluation, B or C stalls at about 111 tu with the gate open. `wc` can only fall below θ through `v_down_clear`, and the alternating trials would fail if it did not. So 98% acc-given-exit implies M6 did quench those stalls. This is never logged directly.
- **(e) Tests 4 and 5 (against C3b) measure clearing inherited from d405, not the flux term.**
  - M5 also has D→A = 0 on 20/20 seeds.
  - M6 and M5 have identical J12 on all 20 seeds, because the 12-tu J12 window ends before the roughly 29-tu homeostat timer fires.
  - "Preserving" is the right word. "`refrac_mode = 6` cleared D→A" should credit the d405 homeostat.
- **(f) Seed 352 is not disclosed.** M6 (and C3b) J12 is 0/10 there even though D→A = 0. The counts `n_t2_distinct_homes` and `n_t4_distinct_homes` are computed but never reported. A home collision is likely, but I can't verify it.
- **(g) Seed 349's early quench time is not reported.** By arithmetic, the early rollout's last-lit time lies between 35.8 and 60 tu.

### W4 (invariants)

**Verified:**
- EP-time inhibition is 0 across every training EP (`carving_stats` takes the max over all `present_cue` EP calls).
- The gate is 0 in every encode window.
- The EP gradient relative error is 0.
- The coupling-difference (e2e |ΔC|) and Hermiticity bounds are met.

**Issues:**
- **(a) The EP gradient check is weaker than it sounds.**
  - It is one snapshot per arm, taken right after a cue, when `u` has already been discharged. That is the easiest case.
  - The real evidence is the zero EP-time inhibition across all training EPs.
  - The `wc` half of the check passes by construction: `wc` couples only through gate-open `ctx_mod`, and the gate is closed during EP.
- **(b) W1's e2e |ΔC| = 0.0 exactly is consistent with the sequence couplings never acting during W1 training ITIs** *(inferred)*.
  - The body is already DOWN before the gate opens.
  - With nothing lit, fatigue stays below 0.42, so the release gate skips every source and the sequence push is zero.
  - The trained organism and its zero-coupling twin therefore stay bit-identical.
  - The W1 check passes trivially; the small nonzero T2 and T4 values are the informative ones. This is not a defect, but deserves one sentence.
- **(c) The invariant totals cover less than claimed.**
  - **Rail hits:** these are only counted in readout-rollout windows. The totals also leave out the 8 delay-sweep conditions and the silent ablation, whose per-seed `rail_hits_hidden` values exist in `results_fresh.json`.
  - **Teleports:** the total leaves out the silent, sweep and ablation clones. None of those can teleport by code path, but the sum should include them.
  - **Home-probe clones:** these do teleport (`continuous_clock = False`), by design.
- **(d) T4 Hermiticity was never measured**, but the claim states `max_hermiticity_error = 0.0` without that qualification.

---

## 3. Statistics recomputed by hand from §5

| Test | Recomputed | Report |
|---|---|---|
| W1 distractor | 116/240 vs 209/240 → +0.3875, SD 0.16058, CI [0.3123, 0.4627], 19/1/0 (tie on 342) | ✓ |
| W1 silent 50 | 67/160 vs 132/160 → +0.40625, SD 0.19816, 19/1/0 (tie on 347) | ✓ |
| W2 distractor joint | 209/240 vs 75/240 → +0.55833, SD 0.15788, 20/0/0 | ✓ |
| W2 ablated acc given exit | mean 42.765% | ✓ (intact side not in the table) |
| W3 T4 last-lit | M5 29.24 from rounded values, M6 79.56, M6 SD 1.977 | ✓ |
| W3 register hops | 24.66 → 72.00, +47.34 | ✓ |
| W3 D→A | C3b mean 0.5112, SD 0.1241, 0/0/20 | ✓ |
| W3 J12 | 10/200 vs 143/200 → +0.665, SD 0.2110, 19/1/0 (tie on 352) | ✓ |

All per-arm SDs also match: 13.13, 12.82, 14.27, 20.79, 16.42, 20.59 and 8.89%.

**P-values:**
- In every test, every non-tied seed moves the same way. So the exact Wilcoxon and sign tests both equal 2/2^m: 3.815e-6 for m = 19 and 1.907e-6 for m = 20.
- Because they coincide, the two tests are not independent support for each other.

**Holm adjustments:**
- W1: 5.72e-6, 7.63e-6, 7.63e-6.
- W2: 5.72e-6 for all three.
- W3: 9.54e-6 for all five.

All match. Even a plain Bonferroni correction across all 11 tests stays below 4.2e-5.

**Not recomputable from §5:** 4 of the 11 tests (sweep 30/50, W2 acc-given-exit intact side, W2 silent, W3 mouth hops). I checked these only against the extract; for example, 0.825 − 0.45625 = 0.36875.

**Minor:**
- The "brute-force 2^m" check is a subset-sum count built on the same integer ranks as the DP, so it is only modestly independent.
- Because all diffs have the same sign, the check never exercises the tie or rank logic.

---

## 4. Prose and hardcoded numbers

The generator comments "zero hardcoded numbers!", but the claim block has many literal strings:
- "`P` and `B`", "`41.7% vs 41.7%`", "`19/20`", "`1/5`", "`99/100 (99.0%)`"
- "`100.0%` distractor capture", "`12/12`", "`p ≤ 1.0e-5`", "`AMP_MAX = 6.0`", "`~80 tu`"
- "`rRoll = 0.0`", "`0.00 pp on 20/20`", "(80-tu; seed `349`)", the per-row `0 | 0` cells in §4
- "byte-identical under `-O`", "`pm_units = 64`", "exact `d405` defaults"

Every one I could check agrees with the data, with one exception:

- **"with `0` losses on any test" contradicts the D→A result, reported as `0/0/20`** (in that test's own W/T/L notation, all 20 seeds are "losses").

Unverifiable here:
- "P and B collided": the report prints only `homes[0]`.
- "exact d405 defaults".
- `AMP_MAX` and `pm_units`.

Overclaims:
- "proves"
- "~80 tu"
- "continuously discharging"
- "confirm the exact physical separation"
- "0 phase teleports across all arms"
- "0 hidden rail hits"
- unqualified Hermiticity
- "beats passive carry"

---

## 5. Required repairs

1. **R1 (blocking): check seed freshness.**
   - Grep `dev_proto_w1234.py`, `dev_diag_w12.py` and any d410 dev output for seeds 341–360.
   - Widen the prior-seed scan to every `studies/*` directory (d406–d409, d411), with file times before 2026-11-27T09:04Z.
   - Report the result.
2. **R2:** Replace "0 losses on any test" with "0 seeds opposite to the preregistered direction".
3. **R3:** Describe the W3 horizon as right-censored at 80 tu, lit to the end of the window in 99/100 rollouts. Give seed 349's early-quench time.
4. **R4: rewrite the W3 mechanism.** Say:
   - the discharge is burst-driven (mean 1.79 against a 2.0 threshold);
   - the `(1−v)` gate is a ramp;
   - the stall/hop split is confounded with gate state, with gate-open quenching supported only indirectly;
   - D→A = 0 and J12 are inherited from M5 (tests 4–5 measure preservation).
5. **R5: fix the W2 table row.** Compute capture from the ablation records, and label "Distinct" and "Max ITI `wc` (training ITIs)" as shared with the intact arm.
6. **R6: correct the invariant coverage.**
   - Recompute rail-hit and teleport totals from per-seed records, including the sweep and silent ablation.
   - State that rail hits cover readout rollouts only.
   - Mark the home-probe clones as phase-set by design.
   - Qualify Hermiticity as measured for W1 and T2 only.
7. **R7:** Report `n_t2_distinct_homes` and `n_t4_distinct_homes` for each W3 arm. Disclose seed 352 with its root cause.
8. **R8:** Derive every hardcoded string from data (verify P and B from `homes`), or drop it. Either record the `-O` generator run or remove that phrase.
9. **R9: scope W1.**
   - The comparator is d405's default `slow_bell` (time constant about 13.3 tu).
   - Shielding is order-based; a distractor before the commit cue is untested.
   - The horizon is finite (0.794 at 50 tu).
   - Add the silent-50 `wc` at release.
10. **R10: scope W2.** Change "proves" to "shows". Remove `slow_bell` from the list of ruled-out carriers. Describe the ablated arm as erasure followed by capture by a non-context register, at chance.
11. **R11:** Add columns to §5 so all 11 tests can be recomputed: sweep 30/50, intact acc-given-exit, W2 silent, W3 mouth hops.
12. **R12:** Check "exact d405 `ctx_*` and homeostat defaults" against `seq_organism_v2_3.py` and the d405 lock, or drop "exact".

**Recommended, not blocking:**
- Commit the study directory now.
- Rerun seed 341 with an empty numba cache.
- Add the two `__init__.py` files to the git-status check.

**Diagnostics for the next rung:**
- Log pre-commit `wc` on test trials.
- Test whether M6 quenches a stalled terminal state with the gate open.
- Add a decay-matched passive arm.
- Present a distractor before the commit cue.
- Test delays longer than 50 tu and rollouts longer than 80 tu.
- Swap M5 and M6 on the same trained organism.

---

## 6. Promotable claim block (revised; brackets mark items pending repair)

> **`d410_working_context_freeroll` (W_seq v2.4).** Continuous-time coupled-oscillator simulation on the 200-tu continuous pacemaker. Fresh seeds 341–360 (n = 20), disjoint from the 55 seeds in 23 prior W_seq JSON files [scan scope after R1]. Frozen code `03e94977…`/`6eeea3a6…`; self-attested local lock `98eb9e2c…` (2026-11-27T09:04:02Z, uncommitted). 11 preregistered directional paired tests in 3 Holm families (W1–W3), plus deterministic invariants (W4).
>
> All 11 tests are Holm-significant on exact Wilcoxon and exact sign tests (largest Holm-adjusted p = 9.5e-6). In every test, every non-tied seed moved in the preregistered direction (one tied seed in each of 4 tests, none opposed). The two tests therefore coincide at p = 2^(1−m) and are not independent corroboration.
>
> **W1: the bistable latch beats d405's default passive `slow_bell` (time constant about 13.3 tu).** The arms are matched; only `wc_mode` differs.
> - Distractor plus 25 tu: 87.08% vs 48.33% (+38.75 pp, CI [+31.23, +46.27], 19/1/0, Holm p = 7.6e-6). Accuracy given hub exit: 98.2% vs 53.7% (passive is at chance).
> - Silent 50 tu: 82.50% vs 41.88% (+40.62 pp, 19/1/0, Holm p = 7.6e-6).
> - Delay sweep (X1 + Δ = 5, 15, 30, 50 tu): passive 75.0 → 58.1 → 49.4 → 43.1%; latch 83.1 → 86.9 → 81.9 → 85.6% (30/50 mean +37.50 pp, 20/0/0, Holm p = 5.7e-6).
> - Latched `wc` at release is 0.998, 1.000, 1.000 and 0.794. Homeostat DOWN-state clearing has begun by 50 tu, so the latch horizon is finite and longer delays are untested.
> - Shielding is order-based: distractors after commit are excluded. Distractors before commit, and switching commits inside a trial, are untested.
>
> **W2: resetting `wc` mid-delay removes the effect.** Same trained organism, identical RNG streams; only `wc` is zeroed at the delay midpoint.
> - Distractor plus delay: 87.08% → 31.25% (+55.83 pp, 20/0/0, Holm p = 5.7e-6).
> - Hub exit: 94.6% → 77.5% (6–12 of 12 exits per seed).
> - Accuracy given exit: 98.17% → 42.76% (+55.40 pp, 20/0/0, Holm p = 5.7e-6), at chance.
> - Silent 50 tu: 82.50% → 45.62% (+36.88 pp, 19/1/0, Holm p = 5.7e-6).
> - Behavior depends causally on `wc` during the delay. Leftover fast-register, fatigue, homeostat and sequence/context coupling state do not carry the context (`slow_bell` has no pathway in this mode).
> - After the reset, the open slot is captured by a non-context register.
>
> **W3: the flux-gated homeostat (mode 6) vs d405's static timer (mode 5) on T4 80-tu free-roll.**
> - Last-lit time: 29.25 ± 0.59 → 79.56 ± 1.98 tu (+50.31, 20/0/0, Holm p = 9.5e-6). Mode 6 is lit to the end of the 80-tu window in 99/100 rollouts (right-censored; seed 349 had one early quench at [x] tu).
> - Coherent register hops: 24.66 → 72.00. Mouth hops: 24.60 → 72.71 (Holm p = 9.5e-6).
> - Discharge comes in bursts at hops (mean flux 1.79 against a 2.0 threshold).
> - On T2 live ITIs, mode 6 keeps d405's clearing. D→A = 0 exactly on 20/20 seeds (as with mode 5), vs 0.5113 for C3b (Holm p = 9.5e-6). J12 is 71.50% vs 5.00% (+66.50 pp, 19/1/0, Holm p = 9.5e-6). Modes 6 and 5 give identical J12 on 20/20 seeds.
> - Seed 352 has J12 = 0% with D→A = 0 [cause after R7].
> - In this protocol, training-ITI stalls fall mostly in the closed-gate half and T4 rollouts are entirely gate-open. Quenching of gate-open stalls is supported only indirectly.
>
> **W4: invariants on 20/20 seeds.**
> - EP-time homeostat inhibition is 0.0 and the encode/EP gate is 0.0 in every window (W1 active arm; W3 mode 6, T2 and T4).
> - The EP gradient matched bit-for-bit between active and frozen homeostat (plus `wc`) twins, on one end-of-training snapshot per arm. The `wc` half holds by construction.
> - Coupling difference against the zero-coupling twin: 0.0 (W1), 8.1e-10 (T2), 1.1e-8 (T4).
> - Hermiticity error is 0.0 for W1 and T2 (T4 not measured).
> - 0 phase teleports in training and evaluation trajectories (home-probe clones are phase-set by design).
> - 0 hidden rail hits in readout rollouts [coverage after R6].
>
> **Scope.**
> - The lock is self-attested.
> - The sensory energy signal is label-free but stimulus-driven.
> - Trials are phase-locked to the pacemaker.
> - Coupling gains are switched per window.
