# Review: the pacemaker test (DESIGN 11.256 as amended), its tools, and the pacemaker's code

Reviewer, independent, before anything runs. Read-only everywhere; writes only this file, `review_scratch/` and
`/Users/parzival/workspace/foundation-scratch/d1256_review_test/`. No organism window was run, no driver except
`run_1256.sh run-e26a50dc3 check`, no git write, no process killed, `d1244` not read, `d1256`/`d1255` not created.

## Verdict

1. Not as it stands. One control does not do its job: P-C3 cannot see a wrongly held window, which is the one fault
   P-C2 cannot see. Nothing else I found blocks a launch.
2. Fix MUST-1 first (about 15 lines in `pm_report.py` and `judge_1256.py`, recorded as a second amendment of P-C3). Then the test can launch.
3. I recommend doing the SHOULD FIX items in the same commit, S1 to S6 especially. Each is a few lines and closes a
   way to lose a restart or print a wrong HOLDS.

The clock itself is sound. So is its wiring for every path this configuration takes, including the Gate, which
does receive the `pacemaker` key. Details below.

## MUST FIX

**MUST-1. P-C3 cannot catch a wrongly held window, and no one reads S_twin's held line before the batch starts.**
- *Where.* `judge_1256.py` `pc3` (lines 111-142); `pm_report.py` `COUNTERS` (line 34); `run_1256.sh` lines 201-204.
- *What.* The identity "gap windows timed = cycles + cut + open" follows from the pacemaker's own bookkeeping
  whenever every `begin()` is followed by a gap request. No held count enters it. So a window that is held when it
  should have been timed leaves the identity true. The noise-off length check covers only windows that were timed.
  The S_twin line prints `held` beside a regex-filtered list of filing counters, with no arithmetic. The driver
  starts the 14-hour batch from the same file, so no one reads that line first.
- *Why.* 11.256 keeps that line "so that a wrongly held window can be seen". 11.236 named the counts that would show
  it: "cycles and cuts together equal to the items heard … held windows equal to the further windows the search
  ran". Neither is tested.
- *Smallest fix.* The identities below are exact for this configuration (physical selection, `familiarity` "race",
  `gap_every_competition`, `tuning` "hebbian", `evidence` "physical", beat off, `failure_write` "directional"). The
  pickle holds the training only. I derived them by reading every call that runs a window (list under "Verified by
  reading"). Require them in P-C3 on S_twin, S_pm, S32_pm and KS_pm, and print them on every PM run in `lines`:
  - (a) begins = cycles + cut + open = `org._trials` = the trace's training presentations;
  - (b) cut = 0 (the probes close every cycle with the idle learning windows);
  - (c) held.gap = held.race, and held.recall = held.learn = 0;
  - (d) searches − trials ≤ held.race ≤ searches − trials + novelty_races + resets. The upper end is the expected
    value; it falls short only if the substrate was full at a novelty race;
  - (e) held.tune = tune_runs + cycle_idle_tunes − trials.

  Add `resets` to `pm_report.py`'s `COUNTERS`. It is 0 under familiarity "race", but (d) uses it.

  I read these counters from the bridge's exact-cycle pickles (no pacemaker; nothing run). They exist and predict
  that S_twin's 4-back smoke has about 20 held gaps, 20 held races and 4 held tunes (KS_exact: 23, 23, 8). So the
  held path is exercised in the smokes, and the check has something to bite on.

## SHOULD FIX

**S1. The Gate never runs before the batch, and a failed Gate is never re-run.**
- *Where.* `run_1256.sh` `gate()` (86-95), stage 2 (172-204), the final check (222).
- *What.* P-C4 covers three things: the 32-back probe with checkpoint copies and nulls (S32_pm); the traced K-world
  probe and `race_k32.py` (KS_pm); and `pm_report.py` on both kinds of pickle. No short run goes through `gate.py`
  with a pacemaker. That leaves untested `observe` (respond + `learn_toward` outside `learn_from_reward`, the only
  place a cycle can be cut in this test), the 2,000-step delay, kill-and-restart, the side copy, the chain hop, and
  the controls' tag-1 and tag-2 organisms.

  By reading, and by building the Gate's organism statically, nothing there asks out of order. But if the Gate did
  crash, `run_experiments.py` would stop its pool and leave the unfinished seeds unrun. The driver logs "the Gate done rc 1" and carries on
  for about 13 hours, then stops at the end. On a restart, `gate()` sees a non-empty `gate_p_score.txt` (the score
  loop writes it even after a crash) and skips the Gate. Inherited from `run_1235.sh`.
- *Smallest extra short run.* In stage 2, counted as 2 workers:
  ```
  run_experiments.py --config-json "$CJP" --configs PM64 --parts life,controls --seeds 101 --per-cue 4 --eval-reps 2 --workers 2 --out "$SM/gate_smoke"
  ```
  Require the two result files and a zero exit from `--score`. No rung is read.
- *Also.* Make `gate()` skip only when all eight life and controls files exist. Stop launching if the Gate returns
  non-zero.

**S2. A restart tells the operator to delete a complete 13-hour run when only its passive report is missing.**
- *Where.* `run_1256.sh` 207 (`complete` includes `.pm.json`), 175, 190, 220.
- *Fix.* If the json, law, trace and pkl files exist but `.pm.json` does not, run `pmrep` again instead of stopping.
  Do the same for the short runs and the K = 32 runs (a skipped run never re-runs `pmrep` today).

**S3. Nothing pins the code this review read.**
- *Where.* `run_1256.sh` P-C1c (129-137).
- *What.* The new snapshot does not exist yet. Nothing checks that its `pacemaker.py` and `organism.py` are the
  reviewed bytes:
  - `pacemaker.py`: sha256 c4450fb5664b0cb04b697fa239434c26b6b31ec1ffb7d4ac1454ac8dc501207a
  - `organism.py`: sha256 be3a1de4a9383432a1b7549ca72e3e5c70074ba4513a8a45273233092f66698c

  Both equal run-e26a50dc3 and the working tree today. Nor is the Gate's own code checked, and the Gate has no twin
  in this test.
- *Fix.* `cmp` the snapshot's `pacemaker.py` and `organism.py` against run-e26a50dc3's. `cmp` `gate.py`,
  `run_experiments.py`, `worlds.py`, `d385_fcx_claims/decision_d385.json` and `d381_xpsr_claims/run_d381.sh`
  against run-48957fc51's. All are equal today.

**S4. The judge checks three keys of each run's configuration, not the arm.**
- *Where.* `judge_1256.py` `records` (99) and `controls` (274-286).
- *What.* I ran the judge non-dry on my own stand-ins (the bridge's files with the pacemaker keys written in). Each
  of these still printed "THE TEST HOLDS":
  - a PM32 run with `write_keys` "none" added;
  - a Gate life whose config has `nudge` 2.0;
  - a PM32 run on the wrong noise path.
- *Fix.*
  - Each PM32 run's `extra` must equal the matching BE32 run's `extra` plus `pacemaker` 64, and its `noise_tag` must
    equal t (absent means 0) in both the JSON and the law file.
  - Each PM_K32 run's `extra` must equal BE_K32's plus `pacemaker` 64.
  - Each Gate life's `config` must equal the bridge's life config plus `pacemaker` 64.

  I computed these equalities on today's strings and they hold: PM64's Gate config equals each of the bridge's four
  life configs plus `pacemaker`, and EXACT equals the BE32 and BE_K32 `extra`.

**S5. H-BOUND reads whatever checkpoints a law file happens to hold.**
- *Where.* `judge_1256.py` 354-360 and `needed()`.
- *What.* On my stand-in where one PM32 law file lacks checkpoint 24, the judge prints "H-BOUND: HOLDS" and "THE
  TEST HOLDS". Only then does it crash in the described block (KeyError 24, exit 1, no `judge_lines.json`). The
  bridge's judge has the same gap.
- *Fix.* Require every PM32 and BE32 law file to hold exactly checkpoints [24, 48, 96, 160, 256]. Otherwise print
  "not complete" and exit with status 1.

**S6. Two drivers can start side by side.**
- *Where.* `run_1256.sh` 115-123.
- *What.* 11.255's driver also waits for "11.244 done", and 11.255 says whichever is ready runs first. `mine` = 0 at
  one instant does not rule out another driver that is starting or paused between stages (static checks, `wait`,
  passive comparisons). Two drivers polling `mine() < 8` can reach nine workers.
- *Fix.* Refuse a real start while any other `run_1[0-9][0-9][0-9].sh` or `run_128.sh` process is alive (pgrep -f,
  excluding `$$`).

**S7. The holding sentence says more than the lines test (preregistration wording, for the amendment).**
- "learns 32 back … as it does on the exact cycle": the lines test one-sided non-inferiority of six-run means within
  0.08, 0.03 and 0.03 at 96, 160 and 256. Nothing is tested at 24 or 48, and nothing per seed.
- "with its windows timed by a noisy physical clock": what the clock times is the six windows of each
  presentation's cycle. The computer, with the clock stopped, still times the further windows (held), the time
  between presentations, the Gate's 2,000-step delay, and kill-and-restart (the clock's state is kept while the
  substrate's is redrawn). 11.256's "what the pacemaker does not do yet" omits the delay and the restart.
- *Fix.* Say "within 11.233's tolerances of the exact cycle" and "the six windows of each presentation's cycle".
  Report the held share per run (it is already printed by window).

**S8. The fallback is not tight (preregistration, for the amendment).**
- It does not say whether PM128 repeats the whole battery or only the six 32-back runs.
- The tools hard-code 64: P-C0's asserts, `records(…, 64, …)`, and `pc3`'s `units == 64`. So PM128 has no driver or
  judge.
- The judge prints FALLBACK only if VALID, H-BOUND, P-GATE, P-K32 and PHYSICS all hold. The text says "while every
  control holds".
- The outcome is not mapped for the case where PM128 restores P-LEARN but fails P-GATE or P-K32.
- *Fix.* One paragraph that settles these four points, and a units parameter (64 or 128) checked in P-C0,
  `records` and `pc3`.

## NOTES

- **N1. P-LEARN's chance figures do not reproduce from the bridge's six exact runs** (`review_scratch/spread.py`).
  - The standard deviation of the difference of two six-run means, from the six themselves, is 0.042 at 96, 0.0057
    at 160 and 0.0018 at 256. 11.256 states 0.037, 0.009 and 0.015.
  - A miss with nothing changed is about 1 in 37 at 96 (11.256 says 1 in 65). At 256 it is about 1 in 10^65: the
    tolerance is about 17 sd wide. So the 256 line is loose against the exact arm's own spread (0.987 to 0.995): a
    loss of 0.02 at 256 would pass.
  - With the as-built ten's spread the figures are 1 in 14 at 96 and 1 in 144 at 256.
  - The chance of triggering the fallback with nothing changed is about 3%.
- **N2. Dead parameters in the driver.**
  - `probe`'s CERT argument is always 0.
  - `EVAL_ONE` exports `D1256_EVAL_ONE`, which nothing reads. The rung's wrapper sets EVAL_PER_COMBO = 1 itself,
    which is what S32_pm needs.
  - The comment at line 50 still describes the certificate.
- **N3. P-C3 is not applied to KS_pm in `smoke`, though its report is written and required.** Adding it is cheap.
- **N4. The short-run restart check (line 173) asks only for json and pkl.** A missing law or trace file then
  surfaces as "P-C1 does not hold (… not the ladder's code)". Use the rung driver's four-file check.
- **N5. Evaluation in place draws the pacemaker's stream.** The Gate's life and every probe's final evaluation run
  on the organism itself, so they draw the pacemaker's own stream, unlike the body's noise, which evaluations take
  from a passed `rng`. Checkpoint copies replay exactly the noise the training organism draws next (computed).
  Neither disturbs training's timing or noise. Worth one sentence in the entry.
- **N6. The pacemaker ignores the organism's `temperature` key** (its noise is always at scale 1). No configuration
  here sets that key.
- **N7. The race's read varies in length too, not only learning.** The recorded end runs 109 to 387 steps at
  N = 64 (27 to 96 records; computed), and the race's winner is read from its recorded end. P-LEARN measures the
  combined effect.
- **N8. The Gate score file is not tied to PM64.** P-GATE's regex counts any "R[1-5]: 1/1 seeds pass" in
  `gate_p_score.txt`, and the controls files are checked by neither the driver nor `needed()`. The driver writes the
  file correctly, so this is only belt and braces.
- **N9. A leftover `.json.tmp` is counted as a finished life** by `grep -c "PM64_R64_W64_life_10[1-4].json"`
  (inherited from the bridge's driver). A crashed job would still fail the judge's `needed()`.
- **N10. The P-C3 identity fails only on an untimed cycle.** My pointer fuzz confirms the builder's doubt B: the
  identity fails only when a cycle is cut or left open at position 0, and no path in this test produces that.
- **N11. The described block's formula takes radius 1.** The real radius is r0 = 1.00008 (noise off), a negligible
  difference.

## What I verified, and how

### By reading

- **The clock as a state machine** (`pacemaker.py`):
  - `begin()` counts a cut only if the pointer is below 6. It then resets the phase reference to 0 without touching
    the units. After a completed cycle it keeps the carried overshoot.
  - `window()` holds (returns None, counts it, phase and pointer unchanged) any window absent from the rest of the
    cycle. It raises if an earlier window of the cycle was skipped. It times the window otherwise. It subtracts 2π
    and counts the cycle at the sixth window.
  - Floors lengthen a window that the noise ended early and count it. A threshold already passed gives the floor.
  - MAX_TURNS raises if a threshold is not reached within 14,000 steps.
- **The noise** is N(0, 2 TEMP DT) per part per unit. This is the substrate's own convention (`body.py` 152-153,
  `dynamics.py` 1424) at temperature scale 1. It comes from its own Generator [seed, 507, tag], distinct from the
  organism's streams: [seed, 101], [seed, 202, tag], [seed, 505, tag], [seed, 506, tag]. It also differs from the
  probes' streams ([seed, 326], [seed, 1326], [seed, 2326, i, j], [seed, 3326]) and the Gate's ([seed, 7…],
  [424242, …], [seed, 303, …], [seed, 404]). The `noise_tag` paths and the Gate's tags 0, 1, 2 give distinct
  pacemaker streams. Nothing couples the clock to the substrate, so running it ahead is equivalent to running it
  alongside.
- **The wiring**: the full diff of `organism.py` between the bridge's snapshot and today. It is only the pacemaker
  plumbing; every other package file is identical. Where each window asks:
  - gap: 3786;
  - race: 3671;
  - tune: 3699 (`_tune`), 3733 (`_idle_tune`);
  - recall: 2767 via `_window_clock`, read at 3835;
  - learn: 4005 via `_window_clock`, 3766 (`_idle_learn`).

  With no pacemaker, every changed line yields the old integers, so P-C1's twins test exactly this plumbing.
- **The order of requests on every path this configuration takes:**
  - Training (`learn_from_reward`): begin; gap, race (timed); novelty compete (gap and race held); `_tune` or
    `_idle_tune` (timed); recall (timed). Then the recruit or split searches after the outcome (gap, race, tune
    held). Then learn, learn (timed, from `learn_toward`'s single equilibrium-propagation measurement or from
    `_idle_learn`).
  - Evaluation (`learn=False`): gap, race, idle tune, recall, idle learn twice. Always a complete cycle.
  - The Gate's `observe`: as training up to the recall. Then learn, learn if the write runs; otherwise the next
    `begin()` cuts.
  - The refile search does not occur (`evidence` "physical").
  - Every first competition of a search passes `first=True`, and `gap_every_competition` is on.
  - No extra window can come before the item's own.

  So no path asks out of order, and none holds a window that should be timed.
- **Paths that never ask the clock** are all switched off in this configuration:
  - `read_on_register` (only `v15_adapter` calls it);
  - `_reafferent_cut`'s replay window (`failure_write` is "directional");
  - `_routed_beat` (beat is off in both the probes' CORE and the Gate's config).

  The only substrate time run without the clock is the Gate's `delay()` (2,000 steps). `read_cert` is never invoked
  (`PROBE_CERT` is unset, and no `probe` call sets it). `replay.py` is used only for `load` and `digest`.
- **The Gate receives the key**: `run_job` → `gate.run_part` → `part_life` / `part_controls` → `make_organism` →
  `Organism(**config)`. No class in the package customises pickling or copying, so `gate.restart` and the side copy
  keep the pacemaker.
- **Copies**: `run_probe.fresh_copy` and the K-world probe deep-copy the organism. The pickle is written after
  training and before the run's own evaluation. The checkpoint evaluations run on copies. The run's final evaluation
  runs on the organism after the pickle.
- **P-C1, P-C2, P-C2b** as implemented: `same_run.py` compares the digest (C, state, in_use, presentations, filing
  stats, elapsed, bank, key trace), every trace array, and the law file with timings stripped.
  - P-C2 sees any difference in the length of a timed window during roughly 480 training and 5,760 evaluation
    cycles.
  - It cannot see: a wrongly held window (MUST-1); the noise path; checkpoint copies; the K-world and the Gate with a
    pacemaker; the pacemaker's own counts.
- **The driver** derives from the bridge's: same worker count, cap, launch order and stop lines.
  - Every path it names exists in run-4d4a32cce, run-48957fc51 and run-e26a50dc3.
  - The study folders it uses (d388_vocab, d369_history, d378_long, d326_context_scale, d1213_law, d1215_k32,
    d1215_homeostasis, d1233_keylever, d1225_replay) are identical in the bridge snapshot, e26 and the working tree,
    and so are the Gate's config sources.
- **The judge** against 11.256 as amended: no certificate clause, and "open" means a pointer between 1 and 5.

### By computation (the pacemaker alone, or files only; scripts and outputs in `review_scratch/`)

- **Noise off (twin exactness)**:
  - N = 64: 200,000 cycles, none with a wrong length. The carried phase drifts −3.0e-12 steps per cycle, so it would
    reach half a step after about 1.7e11 cycles. The mean radius stays at r0 to 12 digits.
  - N = 128: 20,000 cycles, none wrong.
  - With ω = turn/DT instead, the error is 0.19 steps after 100 cycles. This confirms 11.236's choice.
- **Chunking**: 512 against 7 noise rows per draw gives identical lengths, units and phase over 400 noisy cycles.
- **Copies**: a deepcopy run for 300 cycles leaves the original's later sequence equal to an untouched twin's. The
  copy's sequence equals the original's. A pickle round trip continues identically.
- **Pointer fuzz**: 3,000 random request sequences against an independent model of the pointer gave 0 mismatches
  in held, timed or raise, or in the counts.
- **Noise on, N = 64, 12,000 cycles**:
  - Means are within 0.33% of the as-built lengths.
  - Coefficients of variation sit 1.3% to 2.5% above the formula.
  - 1.98% of learning runs start recording before step 495, and 0.025% before step 440. The shortest stretch is 419
    steps.
  - No window was floored.

  This reproduces 11.236.
- **Extreme noise (40 times)**: floors are hit and counted, then MAX_TURNS raises. A stalled clock (ω = 0) also
  raises. A cut resets the phase and leaves the units untouched. A window asked before any cycle, or after a
  completed one, is held.
- **The Gate, built statically from the driver's own `--config-json` string** through `run_experiments`' parsing
  and `gate.make_organism`:
  - tags 0, 1 and 2 each carry a noisy 64-unit pacemaker on streams [101, 507, tag];
  - the result name is `PM64_R64_W64_life_101.json`;
  - `gate.restart`, a pickled side copy and a deepcopy all keep the pacemaker's next race length.
- **Configurations**: PM64's Gate config equals each of the bridge's four recorded life configs plus `pacemaker`.
  EXACT equals the BE32 and BE_K32 `extra`.
- **Driver check mode** on run-e26a50dc3: P-C1c and P-C0 hold. Nothing was written: no `d1256` or `d1255`, no new
  file in the snapshot.
- **The judge**:
  - `lines --dry` on the builder's three stand-ins reproduces the builder's outputs, and the reference reproduces.
  - My non-dry stand-ins: the base case gives THE TEST HOLDS. A column above 2 makes H-BOUND fail (correct). The twin
    key in a PM run makes the control fail (correct). The missing checkpoint, the changed key in the run and in the
    Gate, and the wrong path all still give HOLDS (S4, S5).
  - `smoke` on the builder's stand-in fails only where the stand-in is wrong.
- **Cost**: about 5 ms per noisy cycle. A 32-back run has about 325,000 cycles counting the checkpoint copies, so
  the clock costs about 27 minutes, roughly 3.6% of 12.6 hours. This is consistent with the expected 1.02 to 1.10
  times the exact arm's hours.

### Cannot be verified without dynamics

- The twin on a running organism (P-C2's first test).
- That no path asks out of order in real traffic. This is reading only, and the Gate has no smoke (S1).
- The held-window identities of MUST-1 in real traffic.
- `pm_report.py` and `judge_1256.py smoke` on real S32_pm and KS_pm files.
- What clock noise does to learning, which is the test itself.
- Hours.
- Whether `ORGANISM_NOISE_THREAD`'s claimed bit-identity holds with window lengths that vary. It is not needed by
  any control, since the twin has fixed lengths.

## What I did not check

- Lean.
- `check_pacemaker.py` re-run in full. My own checks above stand in for it.
- The internals of `dynamics.py` beyond the noise and recording formulas.
- `filing.py`'s rules.
- The Gate's scoring criteria.
- `judge_c6k.py`'s decision file.
- 11.255's driver.
- Anything in `d1244`.
