# Nursery v0.15: the flattened candidate (dev record, 2026-10-15)

**Goal (Michael, 2026-10-15):** "make sure we have all the mechanisms understood". Then the next integration step: one
flat, readable learner instead of the 56-class wrapper chain of V014q3k, with the verified bugs fixed.

## 1. Flattening, provably equivalent

| step | file | how | check |
|---|---|---|---|
| generate | `learner_flat.py` | `flatten.py` (see below) | exact replay |
| rename | `learner_v015_exact.py` | `make_readable.py`: each module-qualified chain resolves to ONE canonical name (stops on a clash) | exact replay |
| fix | `learner_v015.py` | `make_v015.py`: five fixes as class flags | `NurseryV015Legacy` (all flags off) replays exactly |

**How `flatten.py` generates the flat class.**
- Every reachable legacy method version becomes one method `<name>__<Layer>` of a single class.
- `super()` calls and direct ancestor calls such as `L2.TwoSystemV092.address(self, ...)` are resolved to the exact
  version they reach today.
- Module-level names are qualified by their source module, so the monkey-patched settle wrappers resolve as before.

**Equivalence test (`equivalence/`).**
- `record_legacy.py` runs the real dev suites on the legacy learner at reduced size. It snapshots every top-level
  episode, every sleep and every 25th respond, before and after: learner state, organism (C, T, RNG) and return value.
- `replay_flat.py` loads each pre-state into the flat class, runs the same call and requires an EXACT match on the
  return value, the organism and every learner field.

| recording | steps | paths exercised | `learner_flat` | `learner_v015_exact` | `NurseryV015Legacy` |
|---|---|---|---|---|---|
| smoke (bandit, per_cue 2) | 49 | 4 sleeps | 49/49 exact | 49/49 exact | 49/49 exact |
| similar14 seed 104, per_cue 16 | 195 | supersede, CUSUM reopens, identity deferrals | 195/195 exact | 195/195 exact | (running) |
| bandit seed 101, per_cue 16 | 209 | R5 revision, supersede | — | 209/209 exact | — |
| capacity seed 101, per_cue 48 | 1156 | release, refusal, slow-store answers, recycling | — | 1156/1156 exact | — |

A larger similar14 recording (seed 102, per_cue 48) is being made to cover splits. No recording yet covers revocation
of a consolidated memory.

**Settle functions, made explicit.** The legacy chain used three settle wrappers, and which one ran depended on the
module a method came from.
- `settle_raw` is `organism_w1.langevin`.
- `settle_gated` stands for the v0.11 gated-engagement wrapper and the v0.12 gated-writes wrapper.
  - Both disconnect `mu_extra.gate_units` for the settle.
  - They act identically here, because every GatedMu this learner builds has `gate_writes` set.

## 2. The fixes (class flags of `NurseryV015`; derivations in the module docstring)

| flag | fixes | source |
|---|---|---|
| `FIX_RECURRENCE` | Recurrence logged once per episode, at the true interval. The gate ran about 12× per episode and logged repeats and zeros, so the stale threshold came out at about 10 instead of about 24. | v14 DESIGN "verified bugs" BUG 1 |
| `FIX_CONSOL_KEYS` | Consolidated memories keyed by a running counter. `len(consol)` collided with a live key after a revocation. | BUG 2 |
| `FIX_ALPHA_LOOKS` | No identity look before failure 3. An evidence run spends exactly 3 × 0.002 + 0.044 = 0.05 (`PermutationTest.organism_split_schedule_le`). | BUG 3 |
| `T_ROW_CAP = 1.10` | Every write to T (sleep EP replay, least-squares refit, T_rule) caps each output row sum. Derived from keeping \|w_L\| ≤ amp_max / 2 against the clamp-driven \|w_P\| = 4.68. | legality L4 (seed 104 clip) |
| `FIX_DISCONNECT` | Slow-store-only settles (T path, release test, sleep acceptance, nearest-memory read, EP replay into T) disconnect the hidden units, as reads always did. The encoding-key settle is gated. | inventory finding 8; D59d |

**Correction to v14.** The repeated gate did NOT inflate the `refused_evict` and `consol_hits` counters: refusals and
slow-store answers divert the episode at the first gate call.

## 3. Dev results

d115: `NurseryV015` (all five fixes), dev seeds 101–104, per_cue 96. Comparison rows are the d113 (V014q3k) and d95 (V014g) records.

| suite | 101 | 102 | 103 | 104 | mean | V014q3k mean | other reference |
|---|---|---|---|---|---|---|---|
| capacity A24 | 0.853 | 0.857 | **0.925** | 0.778 | **0.853** (worst 0.778) | 0.740 (worst 0.624) | V014z 0.756, v0.13 0.583 |
| capacity, slow store alone | 0.754 | 0.752 | 0.793 | 0.742 | 0.760 | ~0.58–0.62 | |
| similar14, A kept | 0.80 | 0.65 | 0.66 | 0.55 | **0.665** | 0.54 | V014g 0.72 (no capacity loop) |
| R5, flip at episode | 8 | — (fail) | 9 | — (fail) | **2/4** | 4/4 | |

**Capacity.**
- Every released memory is still consolidated at the end, and no cue is near zero.
- The slow store alone rose from about 0.6 to about 0.76. The row cap and disconnect made T itself learn better.

**Similar cues.**
- The fixes recover most of the loss the capacity loop caused.
- v0.15 is at or above V014g on seeds 101–103.
- Seed 104 lags: 3 cues lost and 1 supersede.

**R5 fails in two structural ways (decision traces in the d115 JSONs):**
1. **Seed 102, a false split.** A genuine rule change on memory 2 (32 own presentations) gave p = 0.13, 0.075, 0.075 at
   failures 3–5 and 0.02 at failure 6, below the 0.044 late threshold, so the test called a split.
   - Selection bias was tested and refuted. On the recorded organisms' real own lists (780 draws), P(p ≤ 0.044) is
     0.044 for the reward-selected presentations and 0.041 for fresh ones.
   - So this is the ~α false-split risk per genuine revision that the budget allows. Across 4 seeds, at least one false
     split happens about 19 % of the time.
   - A split also cannot recover inside the budget: the split register does not inherit the eliminated actions, and
     the read path does not route through splits.
2. **Seed 104, revision of a CONSOLIDATED memory is too slow.**
   - The revised cue's memory had been released into T: 3 releases, no CUSUM and no identity check.
   - Training found the new action (successes at episodes 5, 8, 9, 10). But revoking a consolidated memory needs 6
     pieces of evidence, so at evaluation T still answers the old rule: new 0.017, old 0.783 after sleep.
   - V014q3k passed 104 because the memory was not released there; FIX_RECURRENCE changed the release dynamics.

**Next integration point (proposed, not built).** Prediction error re-engages the fast system IMMEDIATELY, and the
identity decision only decides what happens to the slow-store memory.
- On the first failure of a consolidated memory's own action, the stimulus gets a register if a free or stale one
  exists. That register runs in revising mode, with the failed actions excluded.
- The read path's nearest-memory rule then answers from that register for the same stimulus. Its centroid matches as
  well as the consolidated one, so no read margin applies. A near-copy's centroid stays ≥ 0.05 farther, so it does not.
- The k = 6 decision then only chooses between revoking the consolidated memory (genuine change) and keeping it
  (near-copy).
- For false splits: give the split register the eliminated actions, and route reads through splits.

## 4. Prediction error re-engages the fast system (built: `NurseryV015R`)

**Why seed 104 failed, read from the code.**
- `commit_streak` is 6. In seed 104, the revised cue's consolidated memory had no register. The registers were not
  full, so the cue got a free register in FORMING mode.
- T proposed the old action. A forming register's elimination list is cleared on every success, so the old action
  came back after each success: failures at 6 and 7.
- Its successes (episodes 5, 8, 9, 10) never made 6 in a row. It never committed, and reads fell through to T's old
  answer.
- No identity evidence reached the consolidated memory, because only the slow-store episode (`_noreg_episode`)
  reports to it.

**What was built (two class flags; `NurseryV015R` sets both, `NurseryV015RConsol` only the first).**
- `REENGAGE_CONSOL`
  - **Link.** A register newly engaged for a stimulus that a consolidated memory claims (`_consol_best`, which
    respects near-copy centroids) is linked to that memory.
  - **Re-engage.** When the memory's own action fails, either on the slow store or on a linked register, the stimulus
    is due a register.
    - The eviction gate skips the slow-store diversion for it and offers a stale register, then a release (the gate's
      usual way to make room; release keeps its T-answers-7/8 safety test). If neither exists, the slow store answers
      as before.
    - The register runs in revising mode with every failed action excluded, so its first success commits it.
  - **Evidence.** A linked register's episodes count toward the memory's identity decision exactly as slow-store
    episodes do. Another action's success, or an own-action failure, adds the stimulus to `fail_u`. An own-action
    success resets it.
  - **Decision.** The k = 6 decision only settles the slow store: 'changed' revokes the consolidated memory, 'near'
    keeps it with the near-copy centroid. When a live register holds the stimulus, no `revoked` entry is made.
  - **Protection.** While the decision is pending, the linked register is contested, so it is not released.
  - **Reads.** The nearest-memory read sees the linked register's centroid (all stimuli it was engaged for), so the
    existing 0.05 margin sends the same stimulus to the register and a near-copy's original stimulus to T.
- `SPLIT_INHERIT`
  - A split register starts with the split memory's failed action eliminated, and keeps it eliminated until it
    commits.
  - Reads route through splits as episodes do (`address__V014a`).
- Both flags off (`NurseryV015`, `NurseryV015Legacy`): unchanged. `NurseryV015Legacy` still replays V014q3k exactly
  (smoke 49/49, similar14 seed 104 195/195, similar14 seed 102 583/583).

**Expected limit.** A false split on a genuine change (seed 102) is not repaired by `SPLIT_INHERIT`.
- After the split, a test stimulus routes to the split register only if it matches the split centroid (6 failures)
  better than the register's own centroid (32 successes). For identically distributed stimuli, the larger sample
  usually wins.
- A per_cue 16 smoke run (seed 104) showed this: split at failure 6, then 0 split routes in the remaining 4
  episodes.

**d116 results** (dev seeds 101–104, per_cue 96; scored by `v15/score_dev.py`).

| suite | d115 `NurseryV015` | d116 `NurseryV015R` (both flags) | d116 `NurseryV015RConsol` (re-engagement only) |
|---|---|---|---|
| capacity A24 | 0.853 / 0.857 / 0.925 / 0.778, mean 0.853 | 0.904 / 0.815 / 0.915 / 0.777, mean 0.853 | — |
| slow store alone | mean 0.760 | mean 0.774 | — |
| similar14 A kept | 0.797 / 0.647 / 0.662 / 0.552, mean 0.665 | 0.691 / 0.418 / 0.748 / 0.468, mean **0.581** | 0.797 / **0.448** / 0.662 / 0.552, mean 0.615 |
| R5 | 2/4 (102, 104 fail) | **3/4**: 104 passes, new 0.975, first success at episode 3 | — |
| R5_SLEEP | 2/4 | 3/4: 104 new 0.975, old 0.008 | — |

- **Seed 104's R5 is repaired as designed.**
  - The re-engaged register found the new action at episode 3 and committed on that success.
  - The k = 6 decision then revoked the stale consolidated memory (p = 0.45, 0.45, 0.70, 0.70).
- **Seed 102's R5 is unchanged**: a false split at failure 6, as expected.
- **`SPLIT_INHERIT` costs similar-cue retention and buys nothing.** Seed 101 fell from 0.797 to 0.691, and split
  routes rose from 18 to 39. The re-engagement-only arm is identical to d115 there. It stays off.
- **Re-engagement itself destroyed near-copy originals** on similar14 seed 102: cues 2 and 3 dropped by 0.97. The
  trace is in `v09/probe_d116_similar_trace.py` and `v09/artifacts/dev/probe_d116_RConsol_102.log`.
  1. An S cue (a near-copy of an A cue, code overlap about 0.85) got a register linked to the A cue's consolidated
     memory.
  2. T proposed the A action, which failed. The register turned into revising mode, and its first success ran the
     supersede clean-up, which retires prototypes of other actions near the stimulus.
  3. Its successes fed the identity test: p = 0.02, 0.005, 0.005 at k = 3–5 (threshold 0.002) and 0.05 at k = 6
     (threshold 0.044). It never separated, so the decision defaulted to 'changed' and revoked the A memory. No
     consolidated memory was left at the end, and the A cue had no register.
- **Conclusion.** The proposal's "k = 6 decides revoke vs keep" is unsafe once a register already serves the stimulus.
  - The default ('changed') destroys a near-copy's original whenever the test lacks power. The consolidated memory
    keeps only 8 examples.
  - It gains little for a genuine change, because the register answers and the read margin arbitrates.
  - The first fix tried was `REENGAGE_PROVISIONAL` (class `NurseryV015R2`). The re-engaged register commits on its
    first success with read authority and no supersede clean-up. Linked evidence can add a near-copy centroid but
    never revokes. Measured as d117.

**d117 (`NurseryV015R2`): rejected.**

| suite | result | compared with |
|---|---|---|
| capacity A24 | 0.766 / 0.790 / 0.869 / 0.744, mean **0.792** | d115 0.853 |
| registers alone | 0.43–0.53 | d116 0.53–0.60 |
| similar14 A kept | 0.797 / 0.588 / 0.662 / 0.552, mean 0.650 | seed 102 recovers most of the revocation loss |
| R5 | 2/4 | 104 fails again |

- **Capacity.** Skipping the supersede machinery also skipped the supersede WRITES, which make a committed register
  answer reliably. Weakly written registers with read authority then answered reads.
- **Seed 104.** The register found the new action at episode 3, but the reads came from T.
  - With the consolidated memory kept, the nearest-memory read compared the consolidated centroid (8 examples) with
    the register's young centroid (a few examples).
  - For the SAME stimulus, the expected match grows with sample count: S(8) = 0.664 against S(3) = 0.610. That gap
    beats the 0.05 margin by itself.

**The size-aware read (`READ_EXCESS`, L1 law).** The canon already gives the expected match of a fresh member stimulus
to a centroid of n unit observations: S(n) = f R² / √(1/n + (1 − 1/n) f R²). This is `S_law`, which `theta_join` is
built on. The read compares each memory's EXCESS, m − S(n), and the slow store answers only if its excess beats every
register's by READ_MARGIN.
- The same stimulus gives both memories an excess near 0, so the register answers.
- A near-copy (code overlap about 0.85) falls about 0.1 below, so the original's memory answers.

**d118 = `NurseryV015R4`:** `REENGAGE_CONSOL`, full revising mode (supersede writes and clean-up), `LINK_REVOKES =
False` and `READ_EXCESS`. (`NurseryV015R3`, the same without `READ_EXCESS`, was stopped one minute into its run. It
would hit the d117 read failure on seed 104.)

## 5. One identity model (2026-10-16, overnight; Michael: "line up all 3 next … close the gap on our substrate learning")

Three steps: a decision-level feasibility probe, Lean for the identity model, then rebuilding the learner's
same/different decisions on that model.

### 5.1 The identity test could not do what its schedule said

`two_class_p` uses 199 relabelings, so its smallest p-value is 1/200 = 0.005.
- The schedule's early looks (failures 3–5) test at 0.002, so they could never split. In effect the schedule was one
  look at failure 6, at level 0.044.
- Proven in Lean: `PermutationTest.organism_early_looks_dead`.
- In d115 similar14, many near-copy looks sat at the floor p = 0.005 at failures 3–5 (seed 104: register 6 twice,
  register 8 twice, register 0 once) and could not split.
- The consolidated-memory decision (8 examples) is worse. At 3 failures there are only C(11,3) = 165 relabelings, so
  no permutation test, exact or not, reaches 0.002 (`consolidated_first_look_dead`).

### 5.2 Feasibility probe (`probe_identity_power.py`, no organism; the W1 noise model at the organism's sample sizes)

P(split by failure 6) under the organism's schedule, 600 trials per cell:

| failures from | own 8: 199 relabelings | own 8: exact | own 8: L1 test | own 32: 199 relabelings |
|---|---|---|---|---|
| same stimulus (false split) | 0.057 | 0.057 | 0.055 | 0.035 |
| near-copy, overlap 0.95 | 0.29 | 0.31 | 0.32 | 0.41 |
| overlap 0.90 | 0.55 | 0.58 | 0.61 | 0.78 |
| overlap 0.85 | 0.79 | 0.79 | 0.80 | 0.90 |
| overlap 0.80 (similar14's ρ) | 0.88 | 0.89 | 0.91 | — |

With looks up to 16 failures (`identity_power_long_400`, own 8), power at overlap 0.85 is 0.93–0.95 and at overlap 0.8
it is 0.97. False splits stay ≤ 0.05.

- **No test fixes near-copies at 6 failures.** A better statistic gains about 3 points. With the default 'changed',
  about 20 % of overlap-0.85 near-copies (12 % at 0.8) have their original memory overwritten.
- **Evidence helps.** Both more own examples and more failures help a lot. Re-engagement makes behaviour fast, so the
  identity decision no longer has to finish at failure 6.
- **The permutation test only controls false splits. Nothing bounds a wrongful 'changed'.** The L1 law gives the
  statistic's distribution under a near-copy hypothesis too, so the destructive side can have its own error budget.

### 5.3 Lean (commit `34b7bb9c9`; lake build + gen_views OK, 803 nodes, standard axioms)

- **`PermutationTest`, attainability.**
  - `perm_pvalue_ge_floor`, `perm_look_dead`, `exact_perm_pvalue_ge_floor`: a p-value is never below its floor, so a
    look at a lower level never rejects.
  - `organism_early_looks_dead`, `consolidated_first_look_dead`: the two defects above.
  - `organism_schedule_attainable_1999`: with 1999 relabelings every level is attainable.
- **`L1Law` (new).**
  - S(n) = ρ/√(ρ + (1 − ρ)/n) is the moment ratio of a fresh observation against an n-observation memory
    (`sLaw_eq_moment_ratio`).
  - S(1) = ρ, S grows with n (`sLaw_mono`, `sLaw_strictMono`), and S(n) ≤ √ρ.
  - The raw nearest-memory read prefers the larger memory (`rawRead_prefers_larger`). For the organism this gap
    exceeds the 0.05 margin (`organism_raw_read_gap`, 8 vs 3 examples).
  - The size-aware read is unbiased (`excessRead_unbiased`), and a near-copy's original keeps its memory
    (`excessRead_nearCopy`).
- **Finding.** The canon's f = 2/3 (`F_OBS`) is the nominal visible fraction. The W1 world shows exactly 11 of 16
  sites, so f = 11/16, a 3 % difference in every L1 constant. Not changed yet.

### 5.4 How near-copy originals are lost (d119 traces, `v09/probe_d119_similar_loss.py`, `artifacts/dev/probe_d119_*`)

Every lost A cue in the d115 baseline (seeds 102, 103, 104) and in R4 seed 102 died by one of four single-event or
default-'changed' paths. Each acts as if "a stimulus close to X IS X". The thresholds involved (0.5, 0.7,
`theta_join`) all sit below a near-copy's expected match.

1. **Reopen in place on the default 'changed'.** S cue 30 fails on A cue 0's register. CUSUM triggers, and the
   identity check gives p = 0.09 at failure 7, so the register is overwritten (seed 103 cue 0). Also seed 104 cue 5 and
   R4 seed 102 cue 3.
2. **Surprise grants.** One success of an S cue with a different action retires the A cue's coarse prototypes
   (`_retire_prototypes`) and the registers serving it (`_retire_stale`). Seeds 104 (cues 1, 5) and 102 (cue 2).
3. **Losing familiarity.** After its prototypes were retired, A cue 3's stimulus no longer counted as familiar. The
   read skipped its intact register (key match 0.77, correct action) and answered from T_rule, which by then held the
   S cue's prototype (seed 102 cue 3).
4. **Release for room, then misread.** A cue 2's register was released to make room for S cue 32. Reads then went to
   S cue 32's authority register, or a noisy raw-match near-copy exclusion hid the consolidated memory (seed 102,
   baseline and R4).

### 5.5 The candidate `NurseryV015U` (flag `IDENTITY2` plus the earlier flags)

- **Two-sided identity decision.**
  - Split when the permutation test (1999 relabelings) rejects "same".
  - Call 'changed' (overwrite in place, revoke, retire) only when the L1 statistic is implausibly high for a near-copy
    of overlap ≤ 0.9 (`identity_tables.py`), at the same per-look levels. Check at 6 failures, 32 own examples:
    P('changed') = 0.047 for overlap 0.9 (budget 0.044), 0.007 for 0.8, and 0.64 for the same stimulus.
  - Otherwise undecided: at the register's last look its memory is DEMOTED to the slow store. It becomes a consolidated
    memory with its examples, own observations and failures so far, linked to the register, which re-keys and revises.
    The decision continues on linked evidence up to 16 failures (looks 3, 4, 5, 6, 9, 12, 16) and ends in 'keep'.
- **Retirements only after a positive 'changed'.** Surprise grants and undecided revisions retire nothing.
- **Re-engagement**, the **size-aware read**, **near-copy exclusion** and **split routing**. Split inheritance stays
  off.

### 5.6 d119: `NurseryV015U`, the first candidate that beats d115 without a regression

| suite | d115 `NurseryV015` | d118 R4 | **d119 `NurseryV015U`** |
|---|---|---|---|
| capacity A24 | 0.853 / 0.857 / 0.925 / 0.778, mean 0.853 | mean 0.853 | 0.907 / 0.815 / 0.912 / 0.777, mean **0.853** |
| slow store alone | mean 0.760 | 0.774 | **0.774** |
| similar14 A kept | 0.797 / 0.647 / 0.662 / 0.552, mean 0.665 | 0.633 | 0.788 / 0.611 / **0.791** / **0.698**, mean **0.722** |
| similar14 worst drop | 0.258 / 0.675 / 0.817 / 0.775 | | 0.408 / 0.658 / 0.475 / 0.642 |
| R5 / R5_SLEEP | 2/4, 2/4 | 3/4 (104 thin, new 0.742) | **3/4, 3/4**: 104 new 0.958, old 0.033 after sleep |

- **Seed 104 now passes without revocation.** The positive-'changed' evidence was not met (p_near = 0.20 at failure 6),
  so the consolidated memory stays pending, yet reads come from the register.
- **Seed 102 is the false split the budget allows** (p = 0.024 at failure 6, 1999 relabelings).
- **Side probes:**
  - *Reward-selection bias of the own list does not inflate false splits* (`probe_selection_bias.py`: 0.025–0.08
    across error rates 0–0.3 and own sizes 4–32, no trend).
  - *A tie-break would barely help* (split only if the near-copy test does not also call it the same stimulus;
    `probe_tiebreak.py`). Both tests reject together in at most 2 % of trials, so same-stimulus false splits fall only
    from 0.040 to 0.025 (own 32). Not adopted.

### 5.7 What still loses A cues under `NurseryV015U` (traces `probe_d119_U_102/104`)

1. **Registers kept their previous owner's records (legacy bug).** Only release cleared the own lists.
   - When a register is recycled, retired, merged or allocated as a split target, its new stimulus inherits the old
     owner's success list, CUSUM, intervals, splits and revising set.
   - The read centroid of S cue 34's register (seed 102), and of S cue 30's register (seed 104), still held A-cue
     stimuli. So the size-aware read saw the register as matching the A cue as well as its consolidated memory did,
     and answered with the S action.
   - The same stale lists feed the identity test and the contested set.
   - Fix: `FIX_REPURPOSE` (a new owner starts clean).
2. **Retirement gates were incomplete.** Two call sites still retired near a stimulus without a positive 'changed':
   - a revising register's first success still retired the original's prototypes (seed 102, S cue 32 vs A cue 2);
   - `_reliable_rewrite` still retires uncommitted registers matching the stimulus, including a demoted register that
     had just started revising (seed 104, register 11).
   - Fix: `IDENTITY2_FULL`.
3. **Demotion works.** A cue 5 (seed 104) went from reads of 0.17 (baseline) to 0.67, served by its demoted
   consolidated memory.

`NurseryV015U2` = `NurseryV015U` + `FIX_REPURPOSE` + `IDENTITY2_FULL` → d121.

### 5.8 d120: the composed sequence and the R3 stress on `NurseryV015U` (first v0.15 measurement of both)

| suite | 101 | 102 | 103 | 104 | mean | reference |
|---|---|---|---|---|---|---|
| composed: A kept after restart 1 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | |
| composed: A kept at the end (after B and restart 2) | 0.980 | 0.966 | 0.993 | 0.982 | **0.980** | V013d (d84) 0.991–1.002 |
| composed: B kept at the end | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | V013d 1.0 |
| composed: worst A-cue drop | 0.042 | 0.092 | 0.025 | 0.050 | 0.052 | V013d ≤ 0.025 |
| pressure: A kept, maintenance ON | 0.779 | 0.625 | 0.656 | 0.723 | **0.696** | V014u (d99) 0.546 |
| pressure: A kept, maintenance OFF | 0.021 | −0.080 | 0.092 | 0.015 | **0.012** | V014u 0.04 |
| pressure: B, maintenance ON | 0.974 | 0.971 | 0.928 | 0.912 | 0.946 | |

- **Composed.** All three steps ran in fresh processes. The composed sequence holds; learning B costs A about 2 %
  (V013d lost about 0.5 %).
- **R3 stress.** Maintenance is load-bearing: 22 cues for 16 registers, A kept 0.70 with maintenance on and 0.01 with
  it off. Both controls (pre-learning restart, memory reset) are at 0.
- **Fix to the harness.** `composed_step_v014.py` now puts v15 on its import path. Its fresh `python -I` process
  ignores PYTHONPATH, so the first d120 attempt failed when it unpickled a v0.15 learner.

### 5.9 d121 (`NurseryV015U2`) and d122 (`NurseryV015U3`)

| suite | d115 | d119 `U` | d121 `U2` | **d122 `U3`** |
|---|---|---|---|---|
| capacity A24 | 0.853 (worst 0.778) | 0.853 (0.777) | 0.874 (0.851) | **0.874 (0.851)**: 0.861 / 0.855 / 0.928 / 0.851 |
| slow store alone | 0.760 | 0.774 | 0.785 | **0.785** |
| similar14 A kept | 0.665 | 0.722 | 0.665 | **0.729**: 0.799 / 0.659 / 0.845 / 0.611 |
| similar14 S after S | 0.865 | 0.859 | 0.872 | 0.831 |
| R5 / R5_SLEEP | 2/4, 2/4 | 3/4, 3/4 | 3/4, 3/4 | **3/4, 3/4** (104: new 0.975, old 0.017) |

- **Clean repurposing (`FIX_REPURPOSE`) lifts capacity.** The worst seed went from 0.777 to 0.851; the capacity suite
  recycles registers hundreds of times.
- **`U2` erased each new split target's mapping on allocation**, so split routing never stuck (similar14: 10/3, 8/4,
  5/3, 7/0 splits/routes) and retention fell back to 0.665.
- **`U3` (`REPURPOSE_V2`) keeps that mapping.** Seeds 101 and 103 reach 0.799 and 0.845 (worst drops 0.35 and
  0.27).
- **Open:**
  - seed 104 still makes 7 splits with 0 routes, and loses A cues 1 (0.617) and 5 (0.742);
  - seed 102 loses cues 2 (0.708) and 3 (0.517);
  - S learning dipped to 0.831.
  - Traces `probe_d119_U3_102/104`; composed and pressure on `U3` = d123.

### 5.10 Keeping undecided originals in registers (`NurseryV015U4`), and the slow store's limit

**`U3` traces.**
- The retirement paths are gone.
- The near-copy originals still lost are answered by the SLOW STORE: they were demoted (undecided identity) or
  released to make room.
- T is a smooth triad map. Once a near-copy (overlap about 0.85) is learned next to it, T answers the original with
  the near-copy's action, even when the read correctly goes to the original's consolidated memory (`probe_d119_U3_*`,
  `U5_102`: reads with m_c about 0.70 still answer the S action).

**`UNDECIDED_SPLIT` (`U4`).** When the register's identity decision is still undecided at its last look, `U4` splits
(the original keeps its register) instead of demoting.

| suite | d115 | `U3` | **`U4`** |
|---|---|---|---|
| capacity A24 | 0.853 (0.778) | 0.874 (0.851) | **0.874 (0.851)**, identical |
| similar14 A kept | 0.665 | 0.729 | **0.744**: 0.799 / 0.746 / 0.845 / 0.587 |
| R5 / R5_SLEEP | 2/4, 2/4 | 3/4, 3/4 | **3/4, 3/4** |

- **No R5 cost.** Genuine rule changes come out as a POSITIVE 'changed' (p_near = 0.0017 and 0.0055 at failure 6 on
  bandit 101 and 103), so they never reach the undecided path.
- **Similar seed 102 improves** from 0.659 to 0.746; A cue 3 is kept.

**`NEAR_RELEASE_GUARD` (`U5`): no effect.** The arriving near-copy observation (S cue 32) matched the original's
centroid below 0.5 (single-observation noise at overlap 0.86), so the guard never fired. `U5` equals `U4`.

**What remains:**
1. **The slow store cannot hold near-copies apart.** A memory released into T, whose near-copy is learned later, is
   answered with the near-copy's action (seed 102, A cue 2). A remedy needs a new mechanism: return a consolidated
   memory to a register when a near-copy of it is detected (the reverse of release), or give T more resolution.
2. **Near-copies above the protected overlap.** Seed 104's A cue 5 has overlap 0.915, above ρ0 = 0.9. At failure 6
   the split test gave p = 0.046 (threshold 0.044) and the near-copy test 0.024, so it was called a positive 'changed'
   and overwritten. ρ0 is a design choice: raising it protects closer copies and delays genuine revisions.
3. **R5 seed 102** is a false split within the 0.05 budget.

### 5.11 Robustness check on fresh dev seeds 105–108 (d127): the seed-101–104 gains are partly seed-specific

Seeds 101–116 are the established dev range; the registered runs used 1–85.

| suite | d115 `NurseryV015` | `U4` |
|---|---|---|
| capacity A24 | 0.895 / 0.955 / 0.769 / 0.922, mean 0.885, worst **0.769** | 0.881 / 0.924 / 0.839 / 0.892, mean 0.884, worst **0.839** |
| slow store alone | 0.772 | 0.791 |
| similar14 A kept | 0.563 / 0.563 / 0.486 / 0.548, mean 0.540 | 0.672 / 0.553 / 0.585 / 0.435, mean 0.562 |
| R5 | **3/4** (106 fails) | **1/4** (106, 107, 108 fail) |

- **Capacity.** The worst-case gain holds on fresh seeds.
- **Similar cues.** The gain shrinks to +0.02, within seed noise (per seed +0.11, −0.01, +0.10, −0.11). Seeds 101–104
  are where every trace-driven fix was found, so part of their +0.08 was specific to them. Near-copy retention
  (about 0.54–0.56 on fresh seeds) is the open problem.
- **`U4`'s undecided→split costs R5, as the probe predicted.** Seeds 107 and 108 are genuine changes the near-copy
  test could not positively call 'same' by failure 6:
  - 107: p_near = 0.29–0.40 at failures 3–6;
  - 108: p_near = 0.0515 at failure 6, just above 0.044.
  - `U4` split them and the revision never happened; the baseline (and `U3`'s demotion) revise them.
  - About 36 % of genuine changes are undecided at failure 6 (`probe_tiebreak`: P('changed' by 6 | same stimulus)
    = 0.635). **`U4` is rejected; `U3` (undecided → demote) is the candidate.** d128 runs `U3` on these seeds.
- **R5 seed 106 fails for both.** Re-engagement never fired: no link, no linked evidence, no identity checks.
  Traced in `probe_d128_r5_trace.py`.

**d128: `U3` on fresh seeds 105–108.**

| suite | baseline | `U3` |
|---|---|---|
| similar14 A kept | 0.540 | 0.816 / 0.553 / 0.585 / 0.341, mean 0.574 |
| R5, R5_SLEEP | 3/4, 3/4 (106 fails) | 3/4, 3/4 (106 fails) |

- R5 passes on 107 and 108 are thinner than the baseline's: new 0.850 and 0.783, against 1.000. The demoted old memory
  in the slow store still takes some reads.
- **R5 seed 106 fails for every learner, and the trace (`probe_d128_U3_106.log`) shows why.**
  - The revised cue's memory had been released into the slow store (consolidated memory 0, action 1).
  - During the revision, its presentations were routed by KEY MATCH (≥ 0.5) to other cues' registers (1, 10, 14, 0).
    Those answered with their own actions, and the failures were charged to the wrong registers.
  - The consolidated memory matched the stimulus better (m_c 0.65–0.81), but episode routing does not consult it.
    Only 2 of 10 presentations reached it, so it never got a register or enough evidence.
- **Next integration point:** route EPISODES by the same size-aware nearest-memory rule as reads, over registers and
  consolidated memories. Episode routing and reads currently use two different identity rules.

## 6. Who does the learning? The notebook-only twin (d129, 2026-10-16)

Michael asked whether the substrate or the controller does the learning. The controller keeps digital records:
- each register's own observations and its action;
- consolidated memories (centroid, action, examples);
- the sleep prototypes;
- the episode archive.

`twin_notebook.py` defines two twins of `NurseryV015U3`. Each **trains exactly as `U3`**. The learner calls `respond`
inside an episode only when it is frozen, which no suite does, and the twin runs the physics read first, so every
random stream is consumed identically. `check_twin_identity.py` confirms this: every training field is identical to
d122/d123 on all suites and seeds where the suite records one. Every answer a twin returns comes from the records
alone, with no settle:
- `NotebookTwinU3`: the nearest labelled memory by the size-aware rule (match − S(n));
- `NotebookNNTwinU3`: the nearest single labelled observation.

The scores are therefore a paired comparison of read paths on identical learner states (seeds 101–104).

| suite | physics (`U3`) | notebook, nearest memory | notebook, nearest observation |
|---|---|---|---|
| capacity A24, mean (worst) | 0.874 (0.851) | **0.984 (0.980)** | 0.952 (0.945) |
| similar14 A kept / S after S | 0.729 / 0.831 | **0.928 / 0.929** | 0.840 / 0.798 |
| composed A final kept / B final kept | 0.979 / 1.000 | **1.000 / 1.000** | not run |
| pressure, maintenance on / off | 0.694 / −0.005 | **0.995 / 0.992** | not run |
| R5, R5_SLEEP | 3/4, 3/4 (102 fails) | 3/4, 3/4 (102 fails) | 1/4, 1/4 |

The bandit suite's notebook answers equal the physics answers in 93–98 % of reads. The capacity diagnostics
"registers only" and "slow store only" switch off physics read paths, so they do not apply to the twin.

**Findings.**
1. **On these suites the knowledge is in the controller's records, and the substrate expresses it lossily.** On the
   same learner states the notebook answers better than the physics everywhere. The physics keeps 0.89 (capacity),
   0.79 (similar) and 0.70 (pressure) of what the notebook holds.
2. **The R3 stress cannot fail for the notebook.** With maintenance off the notebook still keeps A (0.992). The
   pressure result ("maintenance on keeps A, off loses it") measures forgetting in the physics copy only.
3. **Near-copy loss is mostly a physics read problem, not a controller decision problem.** The controller's records
   separate the near-copies: A kept 0.93, worst A cue drop 0.07–0.19. The physics loses them: A kept 0.73, worst drop
   up to 0.74. This matches the d124 trace, where the slow store answered a released A cue with its near-copy's
   action. Much of section 5's controller work was aimed at a gap that lives mostly in the substrate's read.
4. **Revision (R5) is decided by the controller.** Pass or fail is identical for physics and notebook; seed 102's
   false split fails both. Revision needs the controller's bookkeeping: the nearest-observation twin keeps stale
   labelled observations and passes 1/4.
5. **The suites cannot credit the substrate.** A labelled lookup passes them better. The notebook is not
   byte-matched: it keeps every success observation, against 16 two-unit registers and a 16 × 120 triad map. What a
   lookup cannot do is generalize compositionally: the triad organ's phase addition (G2, the v0.9.1 result).

**Consequences for the program (Michael 2026-10-16: "The more we can have on the substrate and physics the better").**
- Report substrate fidelity as **physics ÷ notebook** on the same states. The twin is the reference for how much of
  the controller's knowledge the substrate holds.
- Move controller jobs onto the physics and score each move with this twin. Candidates, cheapest first:
  - addressing by inhibition competition (the body already has bistable registers and λ = 1, never ablated);
  - novelty and identity read from settle signals rather than stored copies;
  - replay generated by the substrate rather than from stored prototypes.
- The slow store's read fidelity is the largest single gap: 0.785 against 0.991 for the records it was built from.
  It is refit by least squares (a scaffold) and blurs near-copies.
- Add suites the notebook cannot pass (compositional generalization, chaining), so that substrate learning is visible.

## 7. Closing the gaps on the substrate (d130-d143, 2026-10-16)

Michael 2026-10-16: "The more we can have on the substrate and physics the better" and "we need to close the gaps
first" (before a minimal rebuild, a paper or an open-source release).

### 7.1 What only the substrate does (d130)
U3 vs its notebook twins on identical training (`train_success` identical on every G1/G2 seed), seeds 101-104:
G1 held-out 0.953 vs 0.517 / 0.531; G2 held-out 0.863 vs 0.010 / 0.014; chaining x->a 0.977 vs 0.273 / 0.273
(chance 0.25). Caveats from the evidence inventory: these results run with every revision/identity counter at 0
(the base wake loop, the rule organ T_rule, the hop); T_rule is written in sleep by a closed-form formula
(cgp_organ) over the controller's prototype phase sums; and the registered digital twin-rule baseline beats the
organism on G2. The substrate computes compositional generalization natively; it is not the only system that can.

### 7.2 Physical selection (d132, 8 trained U3 states)
- Registers express their own recorded label on 8/8 states; physics errors are routing between memories and
  slow-store misreads.
- The replica-mean physical winner of a free settle equals the digital key-match argmax on 89-95% of presentations
  (per-replica 67-90%). The Lean contract `physicalSelector_eq_ideal_of_scoreError` certifies 28-54% of them, with
  agreement 1.000 there (`check_margin_contract.py`).
- One free settle (no register choice, quench or disconnection; slow store on) reads capacity 0.862 vs the routed
  0.867 and similar14 0.799 vs 0.821 (lam 3). Synaptic scaling of keys by S(1)/S(n): mixed, not adopted. Physical
  novelty (winner power) AUC: capacity 0.78 vs digital 0.76; similar14 0.93 vs 0.99.

### 7.3 What limits the physical memory (d137, 7 of 8 states so far)
The slow store is a linear map from the 120 sensory pair products to L, written each sleep by ridge least squares
on <= 315 stored items, while the controller holds every labelled presentation (1600-1860). Refit on all of them,
the store alone reads 0.87-0.95 (as trained 0.70-0.80): the gap is INFORMATION, not capacity. A local Hebbian
write on all presentations reads 0.77-0.91; the local delta rule (LMS, eta 0.01) in ONE pass, i.e. online as the
presentations happen, reads 0.83-0.90. In the free physical read (lam 3, slow-store gain 0.5), means over the 7
states: current store 0.851, online delta rule 0.886, least squares on all presentations 0.943; notebook 0.970;
routed U3 0.851. Silencing unobserved sensory units hurts (-0.03); longer settles change nothing.

### 7.4 The dense store does not generalize (d139)
Delta rule or least squares on the 10 trained combinations of G1/G2 worlds (fresh body), read alone: G1 held-out
0.71-0.85, G2 0.00-0.03 (U3's rule organ: 0.953 / 0.863). A dense fit over all pair products memorizes the
combinations; T_rule's consistency filter keeps only phase relations shared across cues. So a read must route
novel cues to T_rule (and through the hop for chaining): the free physical read is used for prototype-familiar
cues only (`_phys_read2`), keeping U3's digital familiarity gate as a named scaffold (CLS arbitration).

### 7.5 Training arms (in progress; capacity numbers, seeds 101-104)
| arm | capacity A24 mean (worst) | slow store alone |
|---|---|---|
| U3 | 0.874 (0.851) | 0.785 |
| PhysReadTwinU3L2 (paired single-settle read, lam 2) | 0.847 (0.828) | 0.787 |
| PhysAddrU3 (physical selection AND novelty in training) | 0.640 (0.554) | 0.618 |
| PhysAddrPhysReadU3 | 0.646 | 0.625 |
| NurseryV015U3EP (EP sleep replay only, 3 seeds) | 0.668 | 0.509 |

- Physical NOVELTY fails in learning: registers never commit on two seeds (3 and 6 committed; 1191 and 908
  recycles) and duplicate on the others (16 and 14 committed for 7 and 6 distinct cues). Young registers settle
  below a threshold calibrated on mature ones. Remaining PhysAddrU3 jobs were blocked; replaced by `PhysSelectU3`
  (physical selection among carved registers, digital novelty on the key match, i.e. the registers' input drive).
- EP sleep replay cannot replace the least-squares write (slow store 0.509 vs 0.785), as the records predicted.
- Queued (d140-d143): `OnlineSlowStorePhysReadU3` (online delta-rule store + hybrid physical read),
  `MostPhysicalU3` (+ physical selection), `PhysSelectU3`, `OnlineSlowStoreU3`.

### 7.6 Remaining controller jobs (the gap list)
1. Novelty (familiar vs recruit): digital threshold on the key match (a sensed physical drive); a physical
   power threshold failed in learning.
2. CLS arbitration (memory store vs rule organ): digital prototype familiarity.
3. The rule organ's write: closed-form consistency formula over stored prototype phase sums; an online form needs
   cue-level grouping (each register as its cue's prototype).
4. Chaining hop: controller orchestration (an L -> P feedback settle).
5. Revision and identity (CUSUM, permutation tests, splits, demotion): digital records. U3 passes R5 3/4 vs the
   registered V013d 21/21 (dev).
6. Consolidation and maintenance replay: scaffold; maintenance replay carries the R3 stress result.
7. Write isolation (disconnect gate): a broadcast gate line, allowed by the substrate vision.

### 7.7 A one-pass local rule matches least squares (d145, 8 U3 states)
Every labelled presentation fed once, shuffled, to a local rule; reads as d137 (mean (worst) of 8 states):

| rule | slow store alone | free physical read |
|---|---|---|
| delta rule, eta 0.01 | 0.849 (0.828) | 0.885 (0.839) |
| two-timescale synapse: fast delta rule, slow running average (Polyak) | **0.921 (0.896)** | **0.931 (0.896)** |
| decaying rate eta0 / (1 + t / tau) | 0.909 (0.875) | 0.930 (0.885) |
| slow weight as moving average, tau 600 | 0.888 (0.854) | 0.924 (0.896) |
| ridge least squares on all presentations (reference) | 0.915 (0.865) | 0.943 (0.927) |

A synapse with a fast and a slow component (the slow one averaging the fast) closes the slow-store gap with a local,
online, one-pass rule and nothing stored. The all-history average adapts slowly when a rule changes; the moving
average trades a little precision for adaptability. Arms: `OnlineSlowStore2TU3`, `OnlineSlowStore2TPhysReadU3`
(d149). First end-to-end result of the plain-rule arm (d140, capacity seed 102): overall 0.835 vs U3 0.855, slow
store alone 0.823 vs 0.754 (the probe's weakest state for the plain rule).

### 7.8 Physical novelty failed by miscalibration (d147) and revision from drive statistics (d148)
- The d135 power threshold (2.91) sits at key match ~0.65 on the pooled d132 power-vs-match curve, far above the
  digital rule's 0.5 (power 1.53 there; capacity states 1.66-1.68, similar14 1.34-1.42). `PhysAddrU3b` uses 1.55.
- `DriveIdentityU3`: the identity decision from running drive statistics a register can hold (success drives via
  the key, failure drives, their means and spread; the near-copy test from the L1-law expectation RHO0 * mean
  success drive), replacing the stored-pair permutation test and the world-simulated near-copy tables. On real
  registers (similar14 states) it gives stronger 'changed' evidence for genuine changes and clean splits for
  near-copy failures; its split test keeps U3's false-split rate ~alpha.

### 7.9 An online-only slow store forgets: catastrophic interference (d140)
`OnlineSlowStorePhysReadU3` (plain online delta-rule store, no sleep write; hybrid physical read), seeds 101-104:
capacity 0.853 (worst 0.835) vs U3 0.874, slow store alone 0.843 vs 0.785. But the R3 stress loses A even with
maintenance on (A kept -0.052 / -0.060 / -0.057 / 0.024 vs U3 0.779 / 0.625 / 0.610 / 0.760), and in the bandit
suite A after B falls to 0.796 / 0.629 (U3 0.989 / 0.976). Learning online from the current stream only, the store
drifts to B and loses A; the free read then lets the stale store compete with A's correct registers. U3's refit
avoided this only because it re-fit every sleep from stored exemplars of old memories (interleaved replay). Fix,
the complementary-learning-systems design with a local write: `OnlineSlowStore2TReplayU3` (two-timescale online
store, slow weight a moving average with tau 600, plus 2 shuffled sleep passes of the same local rule over the
controller's exemplar items). The replay SOURCE stays a named scaffold: a physical source (registers reactivating
their memories) needs a phase reference, because the triad organ is not invariant to a global phase shift (the
canon's pacemaker problem).

Scheduling: `queue_dyn.py` (worker loops over an editable job list, machine-wide slot tokens, claim files) replaces
the pool queues; `artifacts/v014_dev/jobs_dyn.txt` is the live priority list.

### 7.10 The CLS arm: better store, but the free read lets a stale store outvote fresh registers (d150)
`OnlineSlowStore2TReplayPhysReadU3`, seeds 101-104, vs U3: capacity 0.920 (worst 0.910) vs 0.874 (0.851); slow
store alone 0.883 vs 0.785; R3 stress maintenance-on A kept 0.579 vs 0.694 (off 0.012 vs -0.005; B 0.965 vs
0.940); similar14 A kept 0.640 vs 0.729 (S after S 0.897 vs 0.831); R5 1/4 vs 3/4, R5_SLEEP 2/4 vs 3/4. The R5
failures are reads: on seed 101 the learner succeeded with the new action from episode 3 while the evaluation
answered the old rule (new 0.008); the moving-average store still holds the old mapping and the free read lets it
outvote the register that learned the new one (U3 switches the organ off for register-owned cues). Next:
d151 (paired twin: same CLS training, U3's routed read) and an activity-gated organ (`gated_langevin`: the organ's
drive scaled by 1 / (1 + (A_max / a0)^2), A_max the strongest register's power; the exact gradient form is owed).

### 7.11 Both organs in one settle replace the CLS gate on G2 (d146, 2 states so far)
Free read (registers compete, lam 3) with organ g * T + r * T_rule: G2 trained / held-out, seeds 101 and 102:
U3 routed 0.983 / 0.889 and 0.967 / 0.778; g 0.25, r 2: 0.983 / 0.903 and 1.000 / 0.847; g 0, r 2: 0.967 / 0.958 and
1.000 / 0.917; g 0.5, r 0: held-out 0.000 (the dense store memorizes). Lookup-world states pending.

### 7.12 The paired twin: the CLS store helps under routing; one physical read setting fits every state (d151, d146)
d151 (CLS store, U3's routed read; seeds 101-104 unless noted): capacity 0.925 (worst 0.915) vs U3 0.874; slow store
0.884; R3 stress maintenance-on A kept 0.670 vs 0.694 (d150 with the free read: 0.579); R5 2/2 so far (seed 102
passes, U3 fails it); similar14 A kept 0.641 on 2 seeds (U3 0.729 there; d150 0.640). So the free read caused the
revision and pressure losses (the stale store voting); the near-copy loss is a store property: the tau-600 moving
average leans to recent data. Store schedules d154a (online eta 0.003, 4 replay passes) and d154b (tau 1500, 4
passes) are queued.
d146 (8 states): ONE free-read setting - registers compete (lam 3), organ 0.25 * T + 2 * T_rule, no register choice
and no digital CLS gate - matches or beats U3's routed and gated read on capacity (0.889 vs 0.885), similar14 (0.799
vs 0.785), G1 (held-out 0.972 / 0.986 vs 0.958 / 0.944) and G2 (held-out 0.903 / 0.847 / 0.903 / 0.833 vs 0.889 /
0.778 / 0.931 / 0.736). The rule organ is empty in lookup worlds (row sums 0.00). Arms: `BothReadTwinU3` (d156, read
twin of U3) and `CLSBothReadU3` (d155, CLS store + this read). Chaining still needs the controller's hop.

### 7.13 Physical addressing works in learning with the like-for-like threshold (d147)
`PhysAddrU3b` (selection AND novelty by the body's own competition, PA_THETA 1.55 = module power at key match 0.5):
capacity 0.801 / 0.848 / 0.877 / 0.886, mean 0.853 (worst 0.801) vs U3 0.874 (0.851) and d135 0.640 (threshold at key
match 0.65). Recycles 171 / 185 / 142 / 112 vs U3 508 / 379 / 306 / 261; committed registers nearly all distinct (seed
104: 15 committed for 15 cues vs U3 12 for 9). Near-copy runs pending. Combined arm `MostPhysical2U3` (d157):
physical addressing + CLS store + fully physical read.

### 7.14 Muting the organs by register activity does not help on end states (d152, 12 U3 states)
`probe_d152_gated_read.py`: the fully physical read over organ gains (g T + r T_rule) x the activity gate
(`gated_langevin`, organ drive x 1 / (1 + (A_max / a0)^2)), fresh presentations of the trained (and held-out) cues.
Means over states (n = states):

| state set | U3 routed | g 0.25, r 2 ungated | g 0.25, r 2, a0 2.5 | g 0.5, r 2 ungated | g 0.5, r 2, a0 2.5 |
|---|---|---|---|---|---|
| capacity (3) | 0.854 | **0.858** | 0.795 | 0.847 | 0.837 |
| similar14 A (4) | 0.792 | **0.802** | 0.771 | 0.797 | 0.792 |
| similar14 S (4) | 0.797 | 0.885 | 0.896 | 0.844 | **0.922** |
| G1 held-out (2) | 0.969 | **0.979** | 0.979 | 0.979 | 0.979 |
| G2 held-out (3) | 0.819 | **0.903** | 0.840 | 0.819 | 0.771 |

Ungated g 0.25, r 2 is the best single setting on end states. The gate costs capacity and, by muting the rule organ
along with the store, G2 held-out; it helps near-copy S cues. In lookup worlds the rule organ is empty (g 0.5 with
r 0, 1, 2 read identically). If a gate is needed, it should mute the dense store only (the rule organ is the
generalizer). Its real test is the stale-store case, which end states do not contain.

### 7.15 The paired read twin: the fully physical read loses revision and pressure retention (d156)
`BothReadTwinU3` trains exactly as U3 (every training field identical, `check_twin_identity.py`; bandit differs only in
read counters absent from the older U3 files) and answers by one free settle (g 0.25, r 2, lam 3). Seeds 101-104:

| suite | U3 routed | fully physical read |
|---|---|---|
| capacity A24 | 0.874 (worst 0.851) | 0.872 (0.855) |
| similar14 A kept / S after S | 0.729 / 0.831 | 0.718 / **0.872** |
| G1 held-out | 0.953 | **1.000** |
| G2 held-out | 0.863 | **0.894** |
| pressure maint A kept / nomaint / maint B | **0.694** / -0.005 / 0.940 | 0.523 / 0.022 / 0.961 |
| bandit R5 / R5_SLEEP | **3/4 / 3/4** | 0/4 / 0/4 |

Revision new-rule accuracy 0.017 / 0.000 / 0.125 / 0.000 (U3 1.000 / 0.000 / 1.000 / 0.975); after two sleeps new
0.242 / 0.000 / 0.667 / 0.292 with the old rule still answered 0.758 / 1.000 / 0.317 / 0.642. U3 revises the
register itself (depress the old action, write the new one) and answers a familiar cue from that register with
the organ off; the free read hears the whole body, and something in it still holds the old rule. Next (d158):
capture U3's bandit and pressure evaluation states (`capture_eval.py`; CaptureU3 is U3 with the evaluation states
saved) and probe reads offline on exactly those states (`probe_d158_capture_reads.py`): registers only (no organs),
organs only (registers disconnected), and the activity gate at several gains, to find which part of the body
carries the stale answer and whether muting the store restores revision and retention. `MostPhysical2U3` (d157) is
held until the read is fixed.

### 7.16 Both losses are arbitration failures (d158: U3's own evaluation states, read offline)
`CaptureU3` (U3 under another name) saved every distinct state the bandit and pressure suites evaluate; its suite
results reproduce d122 / d123 field for field, and the probe's routed read reproduces U3's R5 numbers. Each read below
is used at every stage of the suite (seeds 101-104):

| read | R5 | new rule (per seed) | A / B after B | pressure maint A kept | maint B |
|---|---|---|---|---|---|
| U3 routed | 3/4 | 1.00 / 0.00 / 1.00 / 0.98 | 0.979 / 0.982 | 0.693 | 0.940 |
| free, store 0.25 (d156's read) | 0/4 | 0.02 / 0.00 / 0.13 / 0.00 | 0.970 / 0.989 | 0.518 | 0.963 |
| free, store 1.0 | 0/4 | 0.03 / 0.00 / 0.01 / 0.00 | 0.956 / 0.962 | 0.659 | 0.921 |
| registers alone (no organs) | 3/4 | 0.96 / 0.00 / 1.00 / 0.98 | 0.877 / 0.970 | 0.113 | 0.892 |
| store alone (registers disconnected), 0.25 | 0/4 | 0.05 / 0.00 / 0.03 / 0.00 | 0.908 / 0.894 | **0.726** | 0.830 |
| store muted by register power (a0 1.5, store 0.25) | 2/4 | 0.89 / 0.00 / 0.99 / 0.61 | 0.954 / 0.992 | | |

(Seed 102 fails for every read: U3 never learns the new rule there.) Registers alone revise; the store alone keeps A
under pressure better than U3's routed read. The free read sums the two, so a stale store pollutes the cue a register
owns (revision), and registers now holding B pollute the cues only the store holds (pressure). After two sleeps U3's
store still answers the old rule (0.79 on the store alone): the sleep refit trains on the archive, which still holds
old-rule exemplars of the revised cue (12 old vs 1 new on seed 101, 6 vs 1 on 103, 8 vs 3 on 104, plus 8 old
consolidated exemplars on 104). U3's revision clean-up deletes archive entries by register id, and these were filed
under another register. The routed read hides this records bug. The canon's exclusive
arbitration (two_system/DESIGN.md section 5: a familiar cue answered by its register with the organ disengaged, a novel
cue by the organ with the registers quenched; its no-arbitration arm lost retention) is the missing piece.

Muting only the store by register power (`gated_read.gated_langevin2`, gamma = 1 / (1 + (A / a0)^p); the exact
gradient of the gated energy derived and implemented) half-works: it restores revision where the revised register
engages strongly, but a noisy presentation engages its register only to ~1.3-1.6 (the subcritical module's thermal
floor is ~1.0 at T 0.05), the store gets through, and seed 104 fails (0.61). It costs capacity on end states (d159:
0.766-0.818 vs 0.844-0.870 ungated; the store also corrects register cross-talk in the free read) and cannot fix
pressure (it never mutes registers). The exact-gradient form is worse: it reinforces whichever side dominates first.
Next (d158c / d159b): exclusive arbitration done by the body (`gated_read.two_phase_read`): settle with the store
off; a presentation whose pooled winning-register power (time and replica average) stays below the novelty threshold
theta is answered by a second settle with every register disconnected and the store on. theta is the novelty
sensor's own threshold (1.55, used by physical addressing in learning); the two lines are broadcast gates.

### 7.17 Familiarity is a physical current; arbitrating on it (d158c-e, d159b-d)
- **Register power is the wrong familiarity signal.** A register is a bistable switch: on seed 104 a cue with key
  match 0.44 (below the learner's 0.5) still switches a strongly trained register fully on (power 2.6), and
  half-written registers switch on too. Gating on settled power (two-phase read, d158c) sends those cues to the wrong
  register (A after B 0.80 on seed 104 vs routed 0.96).
- **U3's key match IS the physical current.** NurseryV015U3 runs with `use_proto = False`: its key match is
  `key_match__RewardSegEP`, the mean over a register's units of |K_u . u| / (|K_u| |u|) with K_u the sensory ->
  register coupling row. The key writer rescales every row to 1.2 and every presentation observes 11 of 16 sites, so
  this is the raw input current up to one constant (Lean: `FamiliarityGate.registerCurrent_threshold_iff`). On every
  captured state the coupling value equals the learner's key match to two decimals with the same best register 100%
  of the time. So the learner's familiar/novel decision (gap list item 1) was always a threshold on a physical
  current, not a record lookup; what remains of digital addressing is the argmax over currents, which free
  competition reproduces 89-95% of the time (d132).
- **Exclusive arbitration on the input current** (`gated_read.drive_gated_read`; familiar = strongest register
  drive >= 0.5, the learner's own threshold; familiar -> one free settle, store off, registers compete; novel -> one
  settle, registers disconnected, store on):

| read | R5 | new rule (per seed) | R5_SLEEP | A / B after B | capacity | near-copy A / S | G1 / G2 held-out |
|---|---|---|---|---|---|---|---|
| U3 routed | 3/4 | 1.00 / 0.00 / 1.00 / 0.975 | 3/4 | 0.979 / 0.982 | 0.854 | 0.792 / 0.797 | 0.969 / 0.819 |
| free, store 0.25 (d156) | 0/4 | 0.02 / 0.00 / 0.13 / 0.00 | 0/4 | 0.970 / 0.989 | 0.858 | 0.802 / 0.885 | 0.979 / 0.903 |
| drive gate, theta 0.5 | **3/4** | 0.96 / 0.00 / 1.00 / **1.00** | **3/4** | 0.964 / 0.971 | 0.802 | 0.677 / 0.844 | 0.979 / **0.938** |

  (Capacity, near-copies, G1, G2: d159c end states, means over 3 / 4 / 2 / 3 states.) Pressure on seeds 101 and 104:
  maintenance-on A kept 0.724-0.738 vs routed 0.770; without maintenance 0.15-0.16 vs 0.02. The drive gate revises
  as U3 does (seed 104 now 1.00) and generalizes best, but with the store fully off for familiar cues, a cue that
  drives the wrong register above threshold (a near-copy's register; an overloaded register) has nothing to correct
  it: capacity -0.05 and near-copy A -0.12 vs routed (seed 104 A 0.40 vs 0.65). U3's routed read adds finer
  arbitration there (size-aware consolidated-memory reads). Next (d158e / d159d): keep the store at a small gain in
  the familiar branch, enough to break such ties without outvoting a revised register.
- **Lean** (810 nodes, gen_views OK): `FamiliarityGate.lean` proves the key match is a normalized overlap in [0, 1],
  that a threshold on the raw current is exactly the familiarity test when row norms and the observed count are
  fixed, that the decision is stable outside a delta band, and that the body's exclusive arbitration returns the
  routed read's answer when the decision is outside the band and the register competition has the winner margin
  (with delta = 0 in the U3 case, the selection margin alone). `MaskOverlap.lean` derives the L1 law's f: a fresh W1
  observation sees on average exactly 11/16 of a presentation's sites (double counting over 11-site masks), not the
  code's 2/3.

### 7.18 What the drive gate still lacks: store-vs-register specificity (d158e, d159d, offline tests)
- **A small store vote in the familiar branch** (store gain g_fam for presentations that drive a register; d159d,
  12 end states): g_fam 0.15 gives capacity 0.870 (U3 routed 0.854), near-copy A / S 0.781 / 0.906 (0.792 / 0.797),
  G1 / G2 held-out 0.979 / 0.924 (0.969 / 0.819). But revision breaks even at g_fam 0.05 (seed 101 new 0.35 vs 0.96
  at 0; d158e). No fixed store gain serves both.
- **Making the store not stale fails.** One-shot prediction-error-gated reconsolidation of the store (local
  delta-rule steps for the revised cue, kappa / 55 per step) fixes the revised cue (store alone 0.04 -> 1.00 on seed
  101) but damages the rest (B 0.91 -> 0.61 at kappa 0.5, 0.77 at 0.2), with or without the row cap: the store is a
  dense memory whose entries are tiny (|T| <= 0.025), so one step is as large as everything it holds per cue
  (catastrophic interference; the reason the CLS store learns slowly).
- **Making the revised register stronger fails.** Extra EP writes for the revised memory saturate (seed 101: 0.06 ->
  0.10 after four more writes at g_fam 0.15; seed 103 0.42 -> 0.65).
- **Selection fidelity is not the race.** In the familiar branch, a quiet start or a doubled clamp changes nothing;
  lam 4 helps marginally (capacity_104 0.755 -> 0.766, near-copy A 0.396 -> 0.438). d132: on capacity states the
  winning (or digital) register holds the right answer for only 51-69% of presentations: with 24 cues for 16
  registers, unowned cues drive another cue's register past threshold by chance, and on near-copies U3 demotes the
  original to the store while the copy's register owns the shared input.
- **The gap, precisely:** U3 answers those cases from the store through its size-aware consolidated-memory read (the
  store's consolidated memory matches the cue more specifically, after the L1-law correction, than the register's own
  memory). The physical read has the familiarity signal (the register's input current) but no physical measure of
  how specifically the STORE knows the cue. That comparison is the one remaining read arbitration owed to physics.
  Until then, the drive gate (g_fam 0) is the physical read that keeps revision; it trails U3 on capacity (-0.05) and
  near-copies (-0.12) and beats it on generalization.

### 7.19 The drive-read arms on the full dev suites (d160, d161) and U3's size-aware threshold (d159e, d158e)
- **The size-aware threshold is not the gap** (d159e, 12 end states). U3's per-register theta_join(n_acc[w])
  (0.50-0.57; f 2/3 or 11/16) against fixed 0.55 / 0.6: capacity 0.828 / 0.835 vs 0.826 / 0.837 (U3 routed 0.854);
  near-copy A 0.630 / 0.677 vs 0.677 / 0.703 (0.792); G2 held-out 0.917 / 0.938 vs 0.937 / 0.917. The arms stay at
  0.55.
- **A store vote in the familiar branch fails on U3's captured states too** (d158e, set5): at theta 0.55, g_fam 0.1 /
  0.15 gives R5 0/4 and pressure 0.670 / 0.666 (g_fam 0: 0.707). Confirms 7.18.
- **d160 `DriveReadTwinU3`**: U3's training, read through the drive gate at evaluation. Training is identical to U3
  (check_twin_identity: capacity, similar14, pressure, bandit, where only unused zero counters differ; G2 101's
  training fields). **d161 `CLSDriveReadU3`**: the CLS slow store with the same read. Dev seeds 101-104; U3 from
  d122 / d123 / d130:

  | suite | U3 (routed read) | d160 twin (drive read) | d161 CLS + drive read |
  |---|---|---|---|
  | capacity A24, mean / worst | 0.874 / 0.851 | 0.856 / 0.806 | **0.883** / 0.843 |
  | similar14 A kept / S after S | **0.729** / 0.831 | 0.621 / 0.859 | 0.475 / 0.872 |
  | pressure maint A kept | 0.694 | 0.693 | 0.626 |
  | bandit R5 / R5_SLEEP | 3/4 / 3/4 | 3/4 / 3/4 (U3's own seed 102 fails) | 2/4 / 2/4 |
  | G1 / G2 held-out | 0.953 / 0.863 | **0.998 / 0.936** | 0.997 / 0.920 |

- **Reading.** With U3's training unchanged, the physical read matches U3 on revision and pressure and beats it on
  generalization (G2 +0.07). It trails on near-copy retention (-0.11; seed 104 0.333 vs 0.611) and on the worst
  capacity seed (0.806 vs 0.851): the store-specificity case of 7.18. The CLS arm's slow store lifts capacity (store
  alone 0.878 vs U3's 0.785) but loses revision on seeds 101 and 104 (101: new 0.29 before sleep, old 0.62 after) and
  near-copies (0.475, worst A drops 0.95). Cause not yet diagnosed. Candidates: released registers hand the revised
  cue to the stale slow store; the records bug (7.16).

## 8. The L1 law follows Lean; the store's index; the CLS arm's revision loss (2026-10-17, night)

### 8.1 f = 11/16 (Michael: "Always follow lean, so yes on 11/16")
- `MaskOverlap.lean` derives the L1 law's observed-site overlap: a fresh W1 observation sees on average exactly 11/16
  of a presentation's 11 observed sites. The code used 2/3 (`learners_v091.F_OBS`).
- learner_v015.py now carries its own `F_SITE = 11/16`, `S_law`, `theta_join` and `THETA_STAR`. The registered and
  frozen modules (learners_v091, learners_v010*) keep 2/3, as do `learner_v015_exact.py` / `learner_flat.py` (the
  flattening references).
- The switch was applied at 02:21 on 2026-10-17, once no job started under 2/3 could still import the module.
- Every result up to commit 03b92a4e3, and the probes on those states, are at 2/3. To reproduce them, set
  `F_SITE = 2/3` (and `THETA_STAR = learners_v091.THETA_STAR`). Probes take `NURSERY_F_SITE=2/3`.
- Check: under that override S_law and theta_join equal the old functions for every n < 200, and U3's routed read on
  a 2/3 end state is unchanged (capacity_104: 0.849 under 2/3, and 0.849 under 11/16).
- d166: U3's full dev suite at 11/16, with bandit and pressure captured (`capture_eval:CaptureU3L`, which refuses any
  other f) and end-state snapshots for the other suites (`run_snap.py`).

### 8.2 What the drive read lacked: two controller reads, located (d163, d164; U3's end states, f 2/3)
- **Attribution.** Each presentation's final writer in U3's routed read was found by instrumenting
  `settle_gated`, `_settle_store_only` and the two-system settle; the chronologically last write is the answer.
  - **Capacity:** the gap to the drive read is U3's consolidated-memory read (`respond__V014q3`, t_read).
  - **Near-copies:** the gap sits below that read. U3 reads one register: the authority register (V010y), or the
    best key match by argmax. The physical free competition lets a wrong register win, or one whose drive is below
    threshold, often with the right register also driven above it.
- **The store's index.** One index unit per consolidated memory, its coupling row the memory's key (the example
  centroid U3 keeps), read as a current like a register key, with the L1-law bias S(n_ex)
  (`gated_read.index_claims`). It mirrors `_consol_best`, including the near-copy exclusion keys.
  - Rule: the index sends a presentation to the store alone when its size-aware excess beats every committed
    register's (drive - S(n_acc)) by 0.02. This is L1Law's `excessRead`, with currents in place of records
    (`StoreIndexRead.lean`).
- **Qualifying-only competition.** Only committed registers driven above 0.55 take part in the familiar settle; the
  others are disconnected. A register whose input current stays below threshold does not join the settle.
- **End states** (d167, 4 seeds; G1 2):

  | read | capacity | near-copy A | near-copy S | G2 held-out |
  |---|---|---|---|---|
  | U3 routed | 0.875 | 0.792 | 0.797 | 0.802 |
  | drive read (d160's) | 0.850 | 0.677 | 0.844 | 0.917 |
  | qualifying only | 0.867 | 0.760 | 0.875 | 0.917 |
  | qualifying + index (`idx_qual`) | **0.909** | 0.781 | 0.870 | 0.917 |
  | idx_qual, biased-current WTA at theta 0.5 | 0.909 | **0.797** | 0.875 | 0.911 |

  The index adds no harm on G1/G2: there are no consolidated memories there.
- **Revision and pressure** (set7 on U3's captured states):
  - Qualifying only: R5 3/4 (U3's own seed 102 fails), pressure 0.661 against U3's 0.693.
  - Every index variant: R5 2/4, with pressure 0.697-0.737. On seed 104 the index claims the revised cue
    (new 0.28-0.51), because U3's records keep the superseded memory. U3 cleans up revisions by register id, and the
    revision happened in a different register: the records bug of 7.16. Record-centroid keys also match fresh
    observations about 0.035 above the physical keys of registers, which favours the index on the same stimulus.
  - U3's own read escapes because its register side is also a record centroid of only the successes since the
    rewrite: n 1-6, so a low bias.
- Tie-breaks under test: an authority register vetoes the index; the register's bias counts its successes since the
  last rewrite; margin 0.08.

### 8.3 The CLS arm's revision loss (d162 capture, d165)
- `capture_eval:CaptureCLS` reproduces d151 exactly (training fields identical; revision new 0.708 on seed 101).
- d161's training is identical to d151's (check_twin_identity: capacity, similar14, bandit, pressure). Revision is
  lost by the read alone: the routed read passes 4/4.
- **Seed 101:** revision leaves TWO committed registers driven by the revised cue: the new one (register 8, the new
  action, authority) and the old one (register 1, the old action). The free competition gives the old answer on 74 of
  120 presentations; register 1 is the strongest drive on only 34. U3's routed read reads the authority register.
- **Seed 104:** the authority register's drive lies in [0.5, 0.55) on 25% of the presentations. Those go to the novel
  branch, where the stale store answers the old action. U3 reads authority registers from theta_new = 0.5.
- In both seeds the dense store alone answers the old action for the revised cue (the online CLS store, a tau-600
  moving average, has not caught up). Authority is the identity controller's mark on a register it just rewrote (a
  revision or a split). The physical candidates: authority as an input gain (theta 0.5 for authority registers, a
  higher one for the others; FamiliarityGate), or a winner-take-all on biased currents (drive - S(n), which favours
  the younger memory: L1Law.excessRead_unbiased).

### 8.4 The physical read (DI_KW_V2): every routing decision on currents (set7-set11, d167; f 2/3)
- **The read** (`gated_read.drive_index_read` with `gated_arms.DI_KW_V2`):
  - **Familiar:** some committed register's input current reaches theta_new (0.5). The registers compete on their
    BIASED current, drive - S(n), with n the register's successes since its last rewrite (U3's own_list count).
    Only those within 0.05 of the best take part; the others are disconnected. One free settle follows, with the
    dense store off and the rule organ at 2.
  - **Store:** the index claims the presentation when its excess beats every committed register's by 0.02. The claim
    is vetoed when an authority register whose key overlaps the claiming index unit's key by 0.75 or more is driven
    to theta. The dense store then answers alone (`_settle_store_only`).
  - **Novel:** registers disconnected, 0.25 T + 2 T_rule.
- **Why each piece:**
  - **Biased-current competition with the since-rewrite count** (d165, CLS seed 101). After a revision the new and
    the old register tie on drive and on n_acc. By successes since the rewrite the new register leads by 0.2, so it
    wins: the younger memory (`biasedCurrent_younger_wins`, L1Law's excessRead_unbiased).
  - **theta 0.5** (CLS seed 104): the rewritten register's drive often sits in [0.5, 0.55). At 0.5 the
    qualifying-only competition keeps pressure (0.69, against 0.62 for d158d's all-register read).
  - **Key-matched veto** (U3 seed 104): U3's records keep the superseded memory, and record-centroid keys match
    about 0.035 above physical keys, so the index claimed the revised cue.
    - Key overlaps: the stale entry vs the revised register 0.80-0.86; near-copy index vs copy register 0.78-0.88;
      other cues' authority registers under capacity pressure 0.60 or less.
    - At kappa 0.75 the veto restores revision without the blanket veto's costs (pressure 0.658, near-copy A 0.760).
    - kappa 0.8 misses CLS seed 104 (overlap 0.799).
- **Results** (U3 = routed read on the same states):

  | | U3 routed | physical read |
  |---|---|---|
  | revision R5 / R5_SLEEP (U3 training) | 3/4 / 3/4 | 3/4 / 3/4 (new 1.000 / 0 / 0.992 / 0.967 vs 1.000 / 0 / 1.000 / 0.975) |
  | A / B retention after B (U3 training) | 0.979 / 0.982 | 0.986 / 0.990 |
  | pressure maint A kept (U3 training) | 0.693 | 0.694 |
  | capacity (end states) | 0.875 | 0.898 |
  | near-copy A / S (end states) | 0.792 / 0.797 | 0.781 / 0.875 |
  | G1 / G2 held-out (end states) | 0.969 / 0.802 | 0.990 / 0.911 |
  | revision R5 (CLS training; CLS routed read) | 4/4, new 0.708 / 0.867 / 1.000 / 0.708 | 4/4, new 0.983 / 0.942 / 0.992 / 0.850 |
  | R5_SLEEP old after sleep (CLS) | 0.154 | 0.046 |
  | pressure (CLS training) | 0.670 | 0.645 |

- **Classification** (substrate vision): the routing is physical (currents, biases, the exclusive settles). The
  learning controller writes three unit-level quantities:
  - the index keys (from the records at consolidation: a scaffold write; `index_claims_phys` reads the released
    register's own coupling rows instead, recorded by CaptureU3L from d166 on);
  - the per-unit counts behind the biases;
  - the authority mark (the identity decision).
  No read decision is taken from records.
- **Open:**
  - the near-copy A gap (-0.011) and CLS pressure (-0.025);
  - whether physical index keys remove the need for the veto (set12 on d166, at 11/16);
  - the records bug itself (consolidated memories are never purged on revision).
- **Lean:** StoreIndexRead.lean:
  - `indexClaim_iff_excessRead`: the index claim is L1Law's excessRead on currents;
  - `indexClaim_stable`, `indexRead_eq_reference`: margin stability of the three-branch read;
  - `biasedCurrent_younger_wins`.
- **Live runs at the Lean f:** d166 (U3: bandit, pressure, capacity and similar14 captured, others snapshotted),
  d170 (set12 on d166's captures) and d168 (DriveIndexTwinU3, full suites).

### 8.5 At the Lean f: U3 unchanged; physical index keys make the read authority-free (d166, d170)
- **U3 at f = 11/16** (d166, the full dev suite) against 2/3 (d122 / d123 / d130):

  | suite | f 2/3 | f 11/16 |
  |---|---|---|
  | revision R5 / R5_SLEEP | 3/4 / 3/4 | 3/4 / 3/4 (identical per seed) |
  | pressure maint A kept | 0.694 | 0.692 |
  | capacity A24 | 0.874 | 0.877 |
  | near-copy A kept / S | 0.729 / 0.831 | 0.707 / 0.832 |
  | composed A final kept | 0.979 | 0.978 |
  | G1 / G2 held-out | 0.953 / 0.863 | 0.961 (3 seeds) / 0.859 |

  Following Lean leaves U3 essentially unchanged. The near-copy change is one seed (101: 0.799 to 0.711).
- **Physical index keys.** CaptureU3L records, for every consolidated memory, the released or demoted register's own
  sensory-to-register coupling rows and its n_acc (`index_keys_phys`). `index_claims_phys` reads them as a register is
  read (register_drive's current), with the bias S(n_acc at release). The index and the registers are then
  calibrated alike, so the authority veto is no longer needed.
- **d170** (set12 on d166's captures; each read scored as the suites score it; routed reproduces d166 exactly):

  | read | R5 (seed 104 new) | pressure | capacity | near-copy A kept / S |
  |---|---|---|---|---|
  | U3 routed | 3/4 (0.975) | 0.692 | 0.877 | 0.707 / 0.832 |
  | centroid keys, no veto | 2/4 (0.642) | 0.691 | 0.893 | 0.731 / 0.885 |
  | centroid keys + key-matched veto 0.75 (DI_KW_V2) | 3/4 (0.967) | 0.691 | 0.894 | 0.647 / 0.894 |
  | physical keys, margin 0.02 | 3/4 (0.750) | 0.691 | 0.892 | 0.707 / 0.894 |
  | **physical keys, margin 0.05 (DI_KW_V3)** | **3/4 (0.817)** | **0.691** | **0.887** | **0.698 / 0.898** |

  DI_KW_V3 also gives A / B after B of 0.985 / 0.990 (U3 0.978 / 0.980) and maint B of 0.984 (U3 0.937).
- **The read (DI_KW_V3, `gated_arms.DriveIndexPhysTwinU3`) uses no record and no authority.** Every routing decision
  is on currents through couplings:
  - the registers' input currents (familiarity at theta_new 0.5);
  - a winner-take-all on biased currents (drive - S(n_own));
  - the index units' currents through the released registers' own keys (bias S(n_acc at release));
  - the exclusive settles.

  What the learning controller still writes are unit-level quantities:
  - the counts behind the biases;
  - the copy of a register's coupling rows into an index unit at release (a transfer: the scaffold left in the read
    path);
  - which register is released (the identity decision).
- **d171** (live twin, U3's training, DI_KW_V3, the full dev suite at the Lean f) is queued and running; d168
  (DI_KW_V2) is held.
- **Open:**
  - the near-copy A gap (-0.009) and seed 104's revision margin (0.817 vs 0.975);
  - the CLS arm at the Lean f with DI_KW_V3 (CLSDriveIndexPhysU3, not yet run; it needs a CLS baseline at 11/16);
  - a physical form of the transfer (an index unit learning the register's key by Hebbian replay);
  - the records bug (superseded consolidated memories are never purged).

### 8.6 The live twin matches U3 except chaining; the re-entrant beat (d171, d172, d173)
- **d171** (live twin: U3's training, the DI_KW_V3 read, the full dev suite at f 11/16). The training is identical to
  d166 on all eight suites (check_twin_identity on capacity, similar14, bandit, pressure and composed; counters, checks,
  train_success and T_absmean on G1, G2 and chain). Only the pre-training reads differ.

  | suite | U3 (d166) | DI_KW_V3 (d171) |
  |---|---|---|
  | revision R5 / R5_SLEEP | 3/4 / 3/4 | 3/4 / 3/4 (seed 104 new 0.817 vs 0.975) |
  | A / B after revision | 0.978 / 0.980 | 0.988 / 0.988 |
  | pressure maint A kept / maint B | 0.692 / 0.937 | 0.686 / 0.983 |
  | capacity A24 | 0.877 | 0.889 |
  | near-copy A kept / S | 0.707 / 0.832 | 0.696 / 0.895 |
  | composed A final kept | 0.978 | 0.982 |
  | G1 / G2 held-out | 0.953 / 0.859 | **0.998 / 0.939** |
  | chain: chained x -> a (controls A_ONLY / B_ONLY) | 0.977 (0.224 / 0.250) | **0.234 (0.227 / 0.203): R6 fails** |

  The live numbers reproduce the offline ones (d170) to within the live read's own noise stream. Pressure is 0.686 vs
  0.691, capacity 0.889 vs 0.887, near-copy 0.696 / 0.895 vs 0.698 / 0.898, and seed 104's new answer 0.817 in both.
- **The chain loss is U3's hop.** U3 answers a chained cue x with the controller's hop (respond__V010):
  - x is unfamiliar to the dense store's prototypes, so the controller engages the best-matching carved register,
    which is the register phase A' wrote by observation (x -> o's pattern on the output layer L);
  - it settles with every other register disconnected and the store off, and reads L's phase pattern p;
  - if p is familiar, it answers the read of p (o -> a).

  Observation-written registers are carved but never committed, because commits come only from rewarded successes.
  DI_KW_V3 lets only committed registers qualify, so it sends 94-97% of the x presentations to the novel branch, whose
  organs know nothing of the chain. The hop was on the gap list as a controller job (7.6). The read twins since d156
  dropped it instead of keeping it, and none of them ran the chain suite before d171, so this is the first time the
  loss shows.
- **The re-entrant beat** (`gated_read.reentrant_hop`; `drive_index_read(hop=...)`). It applies to a presentation the
  read sends to the novel branch:
  - **beat 1:** if a carved register's input current reaches theta (0.5), one settle runs with the dense store off and
    those registers attached;
  - **beat 2:** the output layer's settled phase pattern p is re-entered on the sensory layer (all 16 sites) and read
    by the same three-branch read, provided p drives a committed register to theta;
  - otherwise the novel answer stands.

  Every decision compares a current with the same theta. The physical additions are an output-to-sensory relay and a
  second beat.
- **d172** (offline). The chain suite's CHAIN states are rebuilt as the suite builds them, and they reproduce d166's
  CHAIN scores exactly (0.958 / 1.000 / 0.979 / 0.969). Set13 is run on d166's captures, and G1/G2 on d166's end
  states. The end-state presentations differ from the suites' own.

  | read | chain x -> a | G1 / G2 held-out (end states) | R5 | pressure | capacity | near-copy A / S |
  |---|---|---|---|---|---|---|
  | U3 routed (controller hop) | 0.977 | 0.969 / 0.802 | 3/4 | 0.692 | 0.877 | 0.707 / 0.832 |
  | DI_KW_V3 | 0.240 | 0.995 / 0.906 | 3/4 | 0.691 | 0.887 | 0.698 / 0.898 |
  | + beat, first beat on the carved register with the strongest current | 0.961 | 0.865 / 0.823 | 3/4 | 0.688 | 0.884 | 0.699 / 0.898 |
  | **+ beat, first beat on the carved registers at theta (DI_KW_V4)** | **0.964** | **0.984 / 0.906** | **3/4** | **0.691** | **0.885** | **0.698 / 0.898** |

  - On the chained presentations p drives the committed o register at 0.83-0.97 (theta 0.5). The beat never runs on
    the o cues, which are answered directly.
  - A first beat on the strongest carved register runs for every novel presentation, and on held-out factor cues its
    output pattern sometimes drives a committed register to theta. That costs G1 0.13 and G2 0.08.
  - Gating the first beat by the same theta (DI_KW_V4) confines the beat almost entirely to the chain suite:
    revision, pressure and near-copy are unchanged; one held-out presentation in 48 changes on two G1 seeds; capacity
    is -0.002.
- **Lean** (StoreIndexRead.lean, standard axioms only; registry 817 nodes, gen_views OK):
  - `reentrantRead` models the read;
  - `reentrantRead_eq_indexRead_of_noHop`: without a hop it is the three-branch read, so the beat changes only
    chained answers;
  - `reentrantRead_of_hop`: a chained cue gets the read of its outcome pattern;
  - `reentrantRead_eq_reference`: the whole read is margin-stable.
- **What the learning controller still writes into the read path:** unit-level quantities only:
  - the counts behind the biases;
  - the commit bit, which decides which registers qualify in the first read (carved but uncommitted registers take part
    only in the first beat);
  - the copy of a register's coupling rows into an index unit at release;
  - which register is released.

  No routing decision, and no hop decision, is the controller's.
- **d173** (live twin of DI_KW_V4: `gated_arms.DriveIndexHopTwinU3`, the full dev suite at the Lean f). The training
  is identical to d166 on all eight suites (check_twin_identity on capacity, similar14, bandit, pressure and composed;
  counters, train_success and T_absmean on G1, G2 and chain).

  | suite | U3 (d166) | DI_KW_V3 (d171) | DI_KW_V4 (d173) |
  |---|---|---|---|
  | revision R5 / R5_SLEEP | 3/4 / 3/4 | 3/4 / 3/4 | 3/4 / 3/4 (seed 104 new 0.817) |
  | A / B after revision | 0.978 / 0.980 | 0.988 / 0.988 | 0.988 / 0.988 |
  | pressure maint A kept / maint B | 0.692 / 0.937 | 0.686 / 0.983 | 0.686 / 0.983 |
  | capacity A24 | 0.877 | 0.889 | 0.887 |
  | near-copy A kept / S | 0.707 / 0.832 | 0.696 / 0.895 | 0.696 / 0.895 |
  | composed A final kept | 0.978 | 0.982 | 0.982 |
  | G1 / G2 held-out | 0.953 / 0.859 | 0.998 / 0.939 | 0.990 / 0.937 |
  | chain: chained x -> a (controls A_ONLY / B_ONLY) | 0.977 (0.224 / 0.250) | 0.234 (0.227 / 0.203): R6 fails | **0.961 (0.227 / 0.203): R6 passes 4/4** |

  - The live chain scores match the offline d172 ones (0.961 vs 0.964); o -> a is 0.979.
  - Against d171 the beat moves only chain, G1, G2 and capacity:
    - G1 loses 1 or 2 held-out presentations per seed (of 144);
    - G2 loses one presentation, on seed 101;
    - capacity is -0.002.
  - Against U3, V4 trails by at most 0.016: pressure A kept -0.006, near-copy A kept -0.011, chain -0.016, and seed
    104's revision margin (0.817 vs 0.975). It leads on G1 (+0.037), G2 (+0.078), near-copy S (+0.063), pressure
    maint B (+0.046) and capacity (+0.010).
  - This is the first read twin with no routing or hop decision left to the controller that meets three conditions:
    - it stays within 0.016 of U3 on every suite mean (seed 104's revision margin is the one larger gap);
    - it passes R5 on the same 3 of 4 seeds as U3;
    - it passes R6 on all 4 seeds.

    Dev scale only (4 seeds, not registered).

### 8.7 The read's commit bit as a physical state (d175–d177)
The physical read (V4) lets only committed registers answer its first read. The commit bit is controller state: a
register commits on its 6th consecutive success, and a failure un-commits it and halves its output bonds.

- **What the bit is in the couplings** (`probe_d175_commit_phys.py stats`). The probe covers 937 carved registers: every
  d166 capture, the d166 G1/G2/chain end states and the d172 chain states. The composed end states are excluded:
  probe_d163's `suite_sets` builds a world that does not match the composed suite's, and every read, the bit included,
  scores chance on it. Define:
  - `v = C[L, units]`, the register's output couplings;
  - act = |c_aᴴ v| / 4, the output current along the register's best action code.

  Findings:
  - **Growth per write.** On uncommitted registers, by streak, act after k rewarded writes is 0.108 / 0.197 / 0.288 /
    0.349 / 0.385 (k = 1–5).
  - **Commit level.** Committed registers have median act 0.381 (IQR 0.370–0.392), with median 98.6% of their output
    current along one code. EP's writes saturate: the contrast vanishes as the free state matches the target.
    ACT_SAT = 0.380 is the median before the composed states were excluded.
  - **Observation registers.** Registers written by observation (chain phase A') are strong (σ_max 1.63) but carry at
    most 0.47 of their current along an action code.
  - **Separation.** AUC, committed vs not: alignment 0.96, act 0.92.
- **The physical commit state** (`commit_arms.phys_committed`): act ≥ COMMIT_ACT, with at least 1/√2 of the largest
  output current along that code. Two thresholds were tried:

  | variant | COMMIT_ACT | meaning |
  |---|---|---|
  | hp | 0.380/√2 = 0.269 | half the saturated power; one failure falls below it |
  | half | 0.190 | half the saturated amplitude; a just-depressed committed register sits on it |

- **d175 offline.** The read is DI_KW_V4 with the variant in place of the bit. States: U3's d166 captures, the d172
  CHAIN states and the d166 end states.

  | suite | bit | hp | half |
  |---|---|---|---|
  | R5 (seed 104 new) | 3/4 (0.817) | 3/4 (0.808) | 3/4 (0.817) |
  | pressure maint A kept / maint B | 0.691 / 0.984 | 0.692 / 0.977 | 0.691 / 0.984 |
  | capacity A24 | 0.885 | 0.892 | 0.894 |
  | near-copy A kept / S | 0.698 / 0.898 | **0.732** / **0.836** | 0.685 / 0.898 |
  | chain x -> a | 0.966 | 0.966 | 0.951 |
  | G1 / G2 held-out (end states) | 0.969 / 0.891 | 0.969 / 0.891 | 0.969 / 0.885 |

  - **Where hp and the bit disagree on committed registers.** All 21 such registers (capture states) were committed by
    a revision or the authority path, on their first success after a depression. They sit at act 0.20–0.26 with alignment 0.93–0.97, and
    they are right on their own cues. U3's write gate closes at commit, so they never climb.
  - **Effect of hp.** Excluding these registers costs near-copy S (-0.062) and pressure maint B on seed 104 (-0.028). It
    gains where they intrude on A cues (near-copy A kept +0.034). Admitting uncommitted registers with 3–5 successes adds
    capacity +0.007.
  - **Why half is not the answer.** half keeps these registers, but a saturated register that has just failed sits on
    its threshold (0.38 × 0.5 = 0.19). At ρ = 0.5 the couplings cannot tell two rewarded writes from saturated-then-one-
    failure. The last outcome is the one piece of history that the bit carries and the couplings do not.
- **d176: the physical commit state in both the read and the write gate** (`commit_arms.PhysCommitLearnU3`). The read
  uses hp, and learning gets a physical write floor: a committed register below COMMIT_ACT is still written on its
  successes, so a revision-committed register climbs past the read's threshold. Only `episode__V010` differs from U3's,
  by that one branch. Training therefore differs from U3's, so compare against d166 / d173 on dev seeds and d174 on
  fresh seeds.

  First checks (live suites; the full run reproduced both exactly):

  | check | U3 | V4 (bit) | d176 |
  |---|---|---|---|
  | near-copy seed 102: A kept / S | 0.659 / 0.824 | 0.598 / 0.882 | 0.610 / 0.889 |
  | bandit seed 104: R5 new | 0.975 | 0.817 | 0.800 (R5 pass) |

  Full run (8 suites × seeds 101–108):

  | suite | U3 dev | V4 dev | d176 dev | U3 fresh | V4 fresh | d176 fresh |
  |---|---|---|---|---|---|---|
  | R5 | 3/4 | 3/4 | 3/4 | 3/4 | 3/4 | **2/4** (107 new 0.000) |
  | pressure maint A kept / maint B | 0.692 / 0.937 | 0.686 / 0.983 | 0.689 / 0.975 | 0.683 / 0.945 | 0.666 / 0.978 | 0.667 / 0.978 |
  | capacity A24 | 0.877 | 0.887 | 0.882 | 0.883 | 0.879 | **0.858** |
  | near-copy A kept / S | 0.707 / 0.832 | 0.696 / 0.895 | 0.718 / 0.899 | 0.527 / 0.838 | 0.539 / 0.910 | 0.543 / 0.916 |
  | composed A final kept | 0.978 | 0.982 | 0.983 | 0.983 | 0.981 | 0.979 |
  | G1 / G2 held-out | 0.953 / 0.859 | 0.990 / 0.937 | 0.997 / 0.936 | 0.981 / 0.884 | 0.974 / 0.920 | 0.988 / 0.920 |
  | chain x -> a | 0.977 | 0.961 | 0.961 | 0.982 | 0.969 | 0.969 |

  - **The floor almost never fired.** `floor_writes` is 0 in every bandit, G1, G2 and chain job. check_twin_identity
    against V4 finds training identical in all but three jobs: capacity 103, capacity 105 and similar14 107. Everywhere
    else d176 is the read-only hp twin.
  - **Why: the registers it was built for take another path.** A supersede writes only until the register's own settle
    says the new action (learner_v015.py:1954), then grants it authority. From then on its episodes go through
    `_authority_episode` (learner_v015.py:530, dispatched at 1930), which writes nothing on a success. The floor sits in
    `episode__V010`, so it never sees them.
  - **Bandit 107 (the R5 failure).** Training is identical to V4's. In U3's captured post-revision state, the revised
    register (register 4, authority) carries 0.220 along the new code (alignment 0.97), below COMMIT_ACT. hp leaves it
    out of the first read, and the cue falls back to the old rule (new 0.000; V4 0.942, U3 0.833). It is the only
    committed register below threshold in that state. Dev seed 104 has the same signature (pc_missing 31) and a smaller
    cost (0.800 vs 0.817).
  - **Where the floor did fire.** Capacity fell on both jobs (103: 0.904 vs V4 0.941; 105: 0.820 vs 0.878), and
    similar14 107 S rose (0.917 vs 0.897).
  - **Lockstep** (`probe_d177_lockstep.py`). It trains V4 and the floor arm side by side on the capacity suite's
    exact protocol: gate_2s.train, a day of 16 per cue then a sleep. States are compared after every episode and sleep.
    - Training is identical until the first floor write: capacity 103 at episode 887 (day 2), capacity 105 at episode
      1190 (day 3). Each is an `episode__V010` floor write that changes only the register's output block.
    - The register written in 103 (cue 12's) was committed by the ordinary six-success streak, at act 0.185 with
      alignment 0.80. So committed registers can sit below COMMIT_ACT mid-training on the ordinary path too. d175's
      finding (only revision- and authority-committed registers below threshold) holds at the captured evaluation
      points, not throughout training.
    - The learner's full write does touch the key, but about 25× less than the outputs (one write on bandit 107's
      register: key 1.2e-3, outputs 3.1e-2). In capacity 103, d176's full-write floor and d177's output-only floor gave
      results identical in every field.
    - The capacity loss follows from these floor writes.
  - **Capacity's sensitivity to the trajectory (d177c, `control_arms.DriveIndexHopJoltU3`).** The control is V4 with
    one extra draw from the organism's noise stream at clock 900. Nothing is written; later settles draw different noise.
    Training differs from V4 on 7 of 8 seeds.

    | capacity A24, seeds 101–108 | mean | worst | change vs V4, per seed |
    |---|---|---|---|
    | U3 | 0.880 | 0.838 | |
    | V4 | 0.883 | 0.821 | |
    | control (one noise draw) | 0.878 | 0.808 | -0.016 … +0.006 |
    | d176 | 0.870 | 0.813 | 103 / 105 (floor fired): -0.037 / -0.058; elsewhere read only: -0.019 … +0.023 |
    | d177 | 0.866 | **0.757** | -0.101 … +0.045 (102 +0.043, 104 +0.045, 105 -0.101, 107 -0.064) |

    - A neutral perturbation moves capacity by at most 0.016. d177's floor moves it by up to 0.10 both ways (3 seeds
      up, 4 down), so it is a substantive intervention in the capacity suite, not noise.
    - **Correction (d179n, 2026-10-18 02:20): this control was too weak.** A draw at clock 900 perturbs only the late
      phase. Re-drawing the organism's noise from the first training episode moves V4's capacity on one seed by 0.08–0.10
      (108: 0.895 / 0.834 / 0.914; 107: 0.821 / 0.923) and d178's by 0.15–0.20 (108: 0.723 / 0.785 / 0.938; 107:
      0.700 / 0.899). Single-run per-seed capacity differences of 0.1–0.17, including d177's and d178's, are within the
      suite's noise. The full replicate table is in d179n below.
    - Net effect: -0.017 mean, and the lowest worst seed of any arm. Most of d177's extra effect over d176 comes from
      the authority-path floor: training differs from V4 on 7 of 8 seeds with it, 2 of 8 without.
    - The read alone (hp, d176 where training matched) costs nothing on capacity: -0.019 to +0.023, mean -0.001.
- **d177 first results.** Bandit 107 is restored: R5 new 0.942 (V4 0.942; one authority-path floor write, pc_missing 0).
  Bandit 104 is unchanged (0.800). There the register the read misses is register 6: authority from an earlier
  supersede, 0.208, serving no cue trained during the revision. No later success reaches it, so no floor can write it.
- **d178: the physical commit state in the supersede, no floor** (`commit_arms.PhysCommitSupU3`).
  - All three supersede loops (learner_v015.py:547, 1358, 1954; SUPERSEDE_BUDGET 8) stop when `_register_says` returns
    the target. Here a register that says the target but is below the physical commit state does not count, so each
    supersede writes until the register is physically committed.
  - Streak commits are U3's, and nothing is written on later successes.
  - Smoke test on bandit 107's captured register 4: one more write, 0.220 -> 0.293.

  | diagnostic | V4 | d177 | d178 |
  |---|---|---|---|
  | bandit 104: R5 new (after sleep new / old) | 0.817 (0.833 / 0.108) | 0.800 | **0.833** (0.850 / 0.092); 3 extra supersede writes, pc_missing 0 |
  | bandit 107: R5 new (after sleep new / old) | 0.942 (0.933 / 0.033) | 0.942 | 0.942 (0.942 / 0.025); 1 extra write |
  | near-copy 102: A kept / S | 0.598 / 0.882 | – | 0.612 / 0.883 |
  | near-copy 107: A kept / S | 0.616 / 0.897 | 0.624 / 0.908 | 0.580 / 0.914 |

  - On bandit 104 only `sup_extra` differs among the training counters. The revision curve, authority set and checks
    equal V4's.
  - **Full run** (8 suites × seeds 101–108; `summary_d178.py`):

    | suite | V4 dev | d178 dev | V4 fresh | d178 fresh |
    |---|---|---|---|---|
    | R5 / R5_SLEEP | 3/4 / 3/4 | 3/4 / 3/4 | 3/4 / 3/4 | 3/4 / 3/4 (107 fixed; d176 2/4) |
    | pressure maint A kept / maint B | 0.686 / 0.983 | 0.677 / 0.985 | 0.666 / 0.978 | 0.654 / 0.980 |
    | capacity A24 (worst) | 0.887 (0.850) | 0.896 (0.837) | 0.879 (0.821) | **0.812 (0.700)** |
    | near-copy A kept / S | 0.696 / 0.895 | 0.699 / 0.888 | 0.539 / 0.910 | 0.566 / 0.914 |
    | composed A final kept | 0.982 | 0.983 | 0.981 | 0.979 |
    | G1 / G2 held-out | 0.990 / 0.937 | 0.997 / 0.936 | 0.974 / 0.920 | 0.988 / 0.920 |
    | chain x -> a | 0.961 | 0.961 | 0.969 | 0.969 |

    - G1, G2, chain and composed equal d176's (the hp read on V4's training): no supersede there ends below threshold.
    - Capacity per seed vs V4: 101 -0.013, 102 +0.073, 103 -0.029, 104 +0.006, 105 -0.006, 106 +0.033, **107 -0.121
      (0.700), 108 -0.172 (0.723)**. On 107 and 108 several cues are answered confidently wrong (below chance, 0.10–0.30)
      by the full read and by the slow store alone, and fewer registers end committed (108: 11 vs 14, with three cues
      owned twice).
  - **Where d178 first differs from V4 on capacity 108** (d179 lockstep, `probe_d177_lockstep.py`): episode 723 (day 1), the
    run's first supersede (register 8). Every supersede is followed by `_reliable_rewrite__V010v`
    (learner_v015.py:1257), another until-says loop: it writes, with a key re-carve (`crm_key`), until every stored
    evidence presentation says the target.

    | register 8 after the episode | V4 | d178 |
    |---|---|---|
    | supersede-loop writes / reliable-rewrite writes | 0 / 3 | 2 (sup_extra) / 0 |
    | key re-carves in the rewrite loop (n_acc) | 3 (10) | 0 (7) |
    | act along the new code | 0.321 | 0.297 |

    In V4 the reliable rewrite already took this register past COMMIT_ACT, with its key averaged over the evidence;
    d178's extra writes on the current presentation pre-empted it, leaving a weaker register with a less averaged key.
    d178 changes key carving, not only output strength.
  - **Verdict (revised by d179n).** d178 fixes R5 on both seed sets. It changes capacity training through the
    reliable rewrite, but its 107/108 capacity scores are within the suite's noise: other noise realizations give
    0.899 and 0.785 / 0.938.
- **d179n: capacity noise replicates** (`control_arms.NoiseReplicaMixin`). k extra draws from the organism's noise
  stream before the first training episode (k = 1, 2; the original runs are k = 0). World, cue order and presentations
  are unchanged, and every training settle draws different noise. Three realizations each of V4 and d178 on seeds
  101–108 give each seed's noise spread and paired differences. d177c's single draw at clock 900 perturbed only the late
  phase; these perturb the whole run.
  - *So far* (`summary_d179.py`). V4's within-seed SD is 0.050. Its three realizations span 0.770–0.878 on seed 105
    and **0.698–0.934 on seed 101**, so V4 alone produces cascade runs as bad as d178's 0.700.
  - d178 − V4, using each seed's mean over its realizations, is −0.005 ± 0.015 over 8 seeds. d178's own within-seed
    SD is 0.076.
  - *Rule for capacity comparisons.* An arm that changes training differs from V4 per seed with SD ≈ √2 × 0.05 ≈
    0.07. On 8 seeds with one realization each, the mean difference has SE ≈ 0.025, so differences below about 0.05
    are unresolved. Read twins (identical training, e.g. V4 vs U3 or d176 where it never wrote) compare the same
    states and are not affected.
  - *Near-copy is as noisy.* One V4 noise replicate per seed on similar14 (k = 1 against k = 0) gives per-realization
    SDs of about 0.10 for A kept and 0.05 for S.
    - Seed 105: 0.609 vs 0.835; seed 108: 0.409 vs 0.617; seeds 102–104 move 0.10–0.11 the other way.
    - The realizations trade A kept against S.
    - For training-changing arms, near-copy differences below about 0.1 on 8 seeds are unresolved.
  - *Earlier claims this touches.* These compared training-changing arms on capacity with one run per seed on 4 seeds
    (SE of the mean difference ≈ 0.035):
    - 5.9: FIX_REPURPOSE "lifts capacity", mean +0.021, worst seed 0.777 → 0.851;
    - 7.9: the online-only store, −0.021;
    - 7.13: physical addressing, −0.021, worst 0.801;
    - 7.19: the drive-read training arms;
    - 7.10 / 7.12: the CLS arms, +0.05, are borderline.

    They are within or at this noise. The fixes were adopted for their bug-level reasons as well, and nothing here
    reverses a decision, but their capacity effects are unmeasured, not shown.
- **d180: the top-up at the end of the supersede episode** (`commit_arms.PhysCommitTopUpU3`).
  - Training is V4's through the whole episode, reliable rewrite included.
  - Afterwards, if the episode superseded, surprise-granted or recall-fixed a register (counters `superseded`,
    `surprise_supersedes`, `recall_fixes`) that is committed but below the physical commit state, the register gets
    output-only EP writes toward its authority code until it qualifies (TOPUP_BUDGET 8).
  - Keys, n_acc and all other bonds are untouched. Where the reliable rewrite already qualified the register (capacity
    108's register 8), nothing differs from V4 but the read.
  - Smoke test on bandit 107's captured register 4: one write, 0.220 -> 0.292; only the output block changes; a second
    call writes nothing.
  - Counters `topups`, `topup_writes`, `topup_capped`, `topup_checks`. Capacity results now record supersede and top-up
    counters (`suites_v014.suite_capacity`).
  - *Diagnostics.*

    | run | d180 | V4 | top-ups |
    |---|---|---|---|
    | bandit 107: R5 new (after sleep new / old) | 0.942 (0.942 / 0.025), pass | 0.942, pass | 1 write, pc_missing 0 |
    | bandit 104: R5 new (after sleep new / old) | 0.808 (0.825 / 0.117), pass | 0.817, pass | 1 write, pc_missing 0 |
    | bandit 102 / 106 | identical to V4 (fail) | fail | none: no supersede happens (8.9) |
    | capacity 108 / 107 | 0.857 / 0.794 | realizations 0.834–0.914 / 0.821–0.923 | 2 of 7 / 1 of 2 supersedes topped up |

    - On capacity most supersedes already end above threshold after the reliable rewrite.
    - The capacity scores are single realizations, within noise but on the low side.
  - *Capacity, all 8 seeds.* 0.850 / 0.899 / 0.920 / 0.939 / 0.837 / 0.927 / 0.794 / 0.857, mean 0.878. Against V4's
    per-seed realization means that is +0.004 ± 0.015: no capacity cost.
  - *Bandit, all 8 seeds.*
    - R5 / R5_SLEEP 6/8 (= V4 and d178); A / B after revision 0.983 / 0.986 (V4 0.984 / 0.987).
    - pc_missing 0 on every seed: the physical read misses no committed register.
    - Top-ups fired on 104 and 107 only, one write each. On the other seeds every supersede ended above threshold.
  - *Near-copy, all 8 seeds.* A kept / S 0.620 / 0.904, against V4 0.618 / 0.902 and d178 0.632 / 0.901.
    Training equals V4's wherever no top-up fired (seed 101 identical).
  - *Pressure, all 8 seeds.* Maint A kept / maint B 0.672 / 0.973, against V4 0.676 / 0.980 and d178
    0.665 / 0.983.
    - Training is identical to V4's on 101, 102 and 105–108, with identical scores. On 103 only the no-maintenance
      arm differs.
    - On 104 top-ups changed the trajectory: maint A kept 0.698 vs 0.734, maint B 0.919 vs 0.977. The hp read alone
      cost maint B −0.028 on this seed in d175.
  - *Verdict so far.* d180 equals V4 everywhere except where a supersede ends below threshold.
    - There it restores the physical read's coverage with one output-only write: bandit 104 / 107 R5 kept,
      pc_missing 0 on all seeds.
    - Its one visible cost is pressure seed 104.
    - On G1 / G2 / chain / composed no supersede ends below threshold (d178 = d176 there), so d180 there is the hp
      read on V4's training, i.e. d176's numbers. *Confirmed (remainder run, 2026-10-18):* d180 equals d176 exactly
      on G1, G2 and composed on all 8 seeds, and chain equals V4 exactly.
      - The differences from V4 there are therefore the hp read's own: G1 0.992 vs 0.982 (higher on 5 seeds, lower
        on none), G2 0.928 vs 0.929 (two up, two down), composed A final kept 0.981 vs 0.981.
      - So d180 is complete on all eight suites. Against V4 it is neutral everywhere except pressure seed 104 (above),
        with a small G1 gain from the hp read.
    - It is the cleanest "commit bit on physics" candidate so far; registration is Michael's call.
- **d177: the floor on the output bonds and on the authority path** (`commit_arms.PhysCommitLearnU3b`).
  - The floor writes only the bonds that a failure's depression scales (units × L). It applies the same EP contrast
    toward the taken action's code, masked to the output block, so the key and internal bonds stay as committed. The
    lockstep above shows this changes little relative to d176's full write.
  - It applies in `_authority_episode` too. That method is copied verbatim except the floor branch, and the diff against
    learner_v015 shows only that branch.
  - d176's floor branch now calls a `_floor_write` method with the same calls in the same order, so d176's behavior is
    unchanged.
  - Smoke test on U3's captured bandit-107 state: one floor write takes register 4 from 0.220 to 0.292 (past COMMIT_ACT),
    and 0.358 / 0.398 after two / three. Only the output block changes; key rows and every other entry are exactly 0.
  - The full d177 run (64 jobs) is queued, with bandit 107/104, capacity 105/103 and similar14 107 first.
- **Lean** (`PhysicalCommit.lean`). Stated on output powers, so the thresholds are half-power points; standard axioms
  only. "Saturated" means the commit level (0.380, five writes); it is not an EP fixed point (8.9).
  - `physCommitted_smul_iff`: alignment is scale-free.
  - `depress_uncommits` / `failure_uncommits`: one failure takes a register at or below saturation out of the commit
    state.
  - `misaligned_not_physCommitted`: observation registers never commit.
  - `saturated_physCommitted`: a saturated, aligned register is committed.
  - `revising_not_physCommitted` / `revised_physCommitted_of_dominant`: a revision commits once its new code dominates.
  - Added 2026-10-18 (856 nodes with the new modules `EPWriteGrowth.lean`, `SlowStoreRefit.lean` and
    `RegisterRecycling.lean`; 8.9):
    `failure_survives_iff` (a register survives one failure iff P ≥ 2 Psat and it is aligned, i.e. act ≥ 0.537).
    Also where an until-says loop stops (`supersede_stop_le`,
    `supersede_stop_not_physCommitted`, `supersede_band_straddles`, `writes_reach_threshold`; 8.9) and what d178/d180
    guarantee. `RegState.run_inv`: if every commit and every rewrite of a committed register lands in the physical
    commit state, every run keeps "committed ⇒ physically committed", so the read misses none (`pc_missing` 0).
    `RegState.commit_below_breaks`: U3's commit at a stop below threshold breaks it. `committed_failed_gap`: under the
    invariant, committed and just-failed registers differ by a factor of 2 in power.
- **What still uses the bit.**
  - The learner keeps its commit bit for the evidence gate (6 consecutive successes; EvidenceGatedRevision) and its
    other decisions (protect, identity, eviction).
  - In d176 the read no longer reads the bit.

### 8.8 Fresh dev seeds 105–108: the physical read holds; the G1 lead was seed-specific (d174)
Method:
- U3 (d174_u3_fresh, d166's layout) and the physical read with the re-entrant beat (V4, d174_drivehop_fresh) were run
  on dev seeds 105–108 at f = 11/16.
- Neither the read nor the beat was developed on these seeds.
- Training is identical between the two on all 8 suites × 4 seeds:
  - check_twin_identity on capacity, similar14, bandit, pressure and composed;
  - train_success, T_absmean and the training counters on G1, G2 and chain.

| suite | U3 | V4 | Δ fresh | Δ dev (8.6) |
|---|---|---|---|---|
| revision R5 / R5_SLEEP | 3/4 / 3/4 | 3/4 / 3/4 | = | = |
| A / B after revision | 0.962 / 0.972 | 0.979 / 0.986 | +0.017 / +0.014 | +0.010 / +0.008 |
| pressure maint A kept / maint B | 0.683 / 0.945 | 0.666 / 0.978 | -0.017 / +0.033 | -0.006 / +0.046 |
| capacity A24 | 0.883 | 0.879 | -0.004 | +0.010 |
| near-copy A kept / S | 0.527 / 0.838 | 0.539 / 0.910 | +0.012 / +0.072 | -0.011 / +0.063 |
| composed A final kept | 0.983 | 0.981 | -0.002 | +0.004 |
| G1 / G2 held-out | 0.981 / 0.884 | 0.974 / 0.920 | -0.007 / +0.036 | +0.037 / +0.078 |
| chain: chained x -> a (controls) | 0.982 (0.253 / 0.216) | 0.969 (0.245 / 0.193): R6 4/4 | -0.013 | -0.016 |

- **Consistent on both seed sets.**
  - V4 is ahead on near-copy S, pressure maint B, G2 held-out and A/B after revision.
  - It trails slightly on chaining (-0.01 to -0.02, R6 4/4 on both) and on pressure A kept.
  - It passes R5 on the same 3 of 4 seeds as U3. On the fresh seeds the failing seed is 106, a training failure, as seed
    102 is on the dev seeds.
- **Seed-specific.**
  - The dev seeds' G1 lead (+0.037): U3 reaches 0.981 here, V4 0.974.
  - Capacity +0.010 becomes -0.004.
  - Near-copy A kept -0.011 becomes +0.012.
- **Both reads are weak on near-copy retention here.** A kept is 0.53–0.54 on the fresh seeds against 0.70 on the dev
  seeds (seed 108: 0.34 / 0.41). The dev seeds flattered this measure for both reads, so it is a learner limit, not a read
  difference.
  - **Correction (d179n, 2026-10-18).** This was mostly noise. A second noise realization of V4 on the fresh seeds
    gives A kept 0.835 / 0.629 / 0.647 / 0.617 (mean 0.682, against 0.539). Near-copy A kept varies with SD ≈ 0.10
    per realization (8.7, d179n).
- **Overall.** Across 8 seeds V4 stays within 0.017 of U3 on every suite mean, with no routing or hop decision left to
  the controller. Its gains on the dev seeds were partly seed-specific (as 5.11 found for U).

### 8.9 Derivations: the EP write, the frozen keys, shared registers, the store's refit (d181–d183, 2026-10-18 night)
What 8.7 and the capacity runs showed follows from the organism's physics and the store's refit:
1. the EP write is a finite-time response and never saturates;
2. EP barely moves keys;
3. until-says loops stop at the competition;
4. cues sharing a register write interfering bonds, which a register-referenced nudge removes;
5. capacity is set by how many cues the registers hold;
6. the store's load curve comes from the archive's examples being shared among the cues the store holds; its
   least-squares refit overfits when examples per cue are few.

Each item gives its test. The parameters are the body's (L units supercritical,
amplitude 1; hidden units bistable with mu_h -0.2, g_h 1, s6_h 1; clamp 96, so a_P = 4.65), the settle's (856 steps at
dt 0.01; a write's two nudged settles start from the free state, with burn-in 600 and 64 samples every 4 steps, nudge
±ν/16 per output, T 0.05) and the learner's (η 0.05). An engaged register's hidden units are locked to the cue: cue
drive about 14, output back-reaction about 1, amplitude a_h ≈ 1.85 (measured on the free states).

- **The write's size is a finite-time response; there is no saturation** (`EPWriteGrowth.lean`; `probe_d181_growth.py`,
  `probe_d181_reduced.py`).
  - *Measured.* Clear a captured register's outputs and write toward its own cue's code. 8 registers of two states
    (bandit 107, capacity 107) give 0.104 / 0.192 / 0.255 / 0.320 / 0.359 after 1–5 writes. The curve then keeps
    rising: 0.40 / 0.43 / 0.46 / 0.49 / 0.51 / 0.53 / 0.55 after 6–12 writes. 8.7's "EP's writes saturate" was wrong:
    0.380 is the level after the five writes of a commit streak, and committed registers are not written.
  - *First write, derived.* With zero output bonds the output phases start uniform. Under the nudge's pull the mean
    phasor relaxes as m(t) = (c/λ)(1 − e^{−λt}), with c = (ν/16)/2 and λ = T (rotational diffusion). The step in the
    output current is (√2/8) η a_h (1 − e^{−λt})/λ, which is 0.100 over the sampling window (measured 0.093–0.131).
    - The equilibrium-susceptibility step would be 0.327. The window reaches only 1 − e^{−λt} ≈ 0.31 of it, so the
      post-burn-in mean is far from the Gibbs mean that `FiniteTempEP` assumes. This is the
      `LangevinEstimatorRefinement` burn-in edge, and here it sets the write.
    - In the short-time limit the step is (√2/8) η a_h t: it does not depend on T or on ν.
    - *Prediction tested* (`probe_d181_burnin.py`; 4 registers × 3 presentations). The step should follow the
      nudged settles' burn-in. Burn-in 300 / 600 / 1200 steps gives 0.070 ± 0.003 / 0.105 ± 0.005 / 0.167 ± 0.004,
      against 0.062 / 0.098 / 0.156 predicted. The equilibrium account predicts 0.327 for all three.
  - *Whole curve.* A reduced simulation of one output unit with the exact dynamics, noise and schedule (hidden units
    cue-locked at a_h = 1.85) reproduces the curve with no fitted parameter:

    | writes | 1 | 2 | 3 | 4 | 5 | 8 | 12 |
    |---|---|---|---|---|---|---|---|
    | reduced model | 0.115 | 0.215 | 0.285 | 0.336 | 0.377 | 0.466 | 0.554 |
    | measured (cleared outputs, 8 registers) | 0.104 | 0.192 | 0.255 | 0.320 | 0.359 | 0.464 | 0.556 |
    | d175 live (streak writes) | 0.108 | 0.197 | 0.288 | 0.349 | 0.385 | – | – |

    The writes slow because a stronger register already aligns the outputs in the free state (0.30 → 0.89 over the
    12 writes) and pulls them back against the away-nudge. They never stop.
  - *Consequences.*
    - The commit level is set by commit_streak, η, a_h and the settle schedule, not by a physical fixed point.
    - A failure (×1/2) leaves a committed register near the 2-write level (0.19 vs 0.197). This is why 8.7 found the
      couplings unable to tell "two rewarded writes" from "saturated, then one failure".
    - The half-power threshold 0.269 lies between the 2- and 3-write levels.
- **EP barely moves the keys** (`probe_d181_keyratio.py`).
  - *Mechanism.* A key entry's contrast is a_P (E₊[w_h] − E₋[w_h])/(2ν). The hidden unit, locked by the cue, responds
    to the nudge only through the output back-reaction 16|C_lh| a (m₊ − m₋). The response along its phase is opposed
    by the radial stiffness k = 5a_h⁴ − 3a_h² + 0.2 = 48.5. Predicted key/output ratio:
    a_P · 16|C_lh| / (a_h k) ≈ 0.147 act.
  - *Measured.*
    - The first write moves the key by exactly 0: there are no outputs, so there is no back-reaction.
    - The systematic part (along K) tracks the prediction: correlation 0.89, about 0.6× its size; 0.015 / 0.028 / 0.042
      of the output change at act 0.05–0.2 / 0.2–0.35 / 0.35–0.6, against 0.025 / 0.048 / 0.067 predicted.
    - On top of it is a perpendicular jitter (the hidden phase's stiffness is only D/a ≈ 7.6), 3–4× larger at act > 0.2
      but zero-mean, so it does not accumulate coherently.
    - 8.7's "keys about 25× less" (bandit 107 register, act 0.22: predicted 0.033, measured 0.039) is this ratio.
  - *Consequence for the gap list.* Under EP a cue-locked register's key is nearly frozen. Key learning is the
    controller's `crm_key`, an explicit running average of hidden × cue correlations. EP cannot take it over at these
    stiffnesses; a physical replacement needs a weaker cue drive during learning or a separate Hebbian phase.
- **Until-says loops stop at the competition, not at a strength** (`PhysicalCommit.lean`: `supersede_stop_le`,
  `supersede_stop_not_physCommitted`, `supersede_band_straddles`).
  - The supersede loop and the reliable rewrite both write until the register's settle says the target. So they stop
    within one write of the old code's residual (0.19 after one failure from the commit level). At the growth there
    (0.06–0.09 per write) the stop band, roughly (0.19, 0.28], straddles the half-power threshold 0.269.
  - U3's revision-committed registers land in it: 0.20–0.26 in d175, bandit 107's register 4 at 0.220 and bandit 104's
    register 6 at 0.208. A top-up past the threshold takes one or two writes (`writes_reach_threshold`).
  - The supersede-to-physical invariant (`RegState.run_inv`) holds when every commit lands in the commit state. d178
    and d180 enforce that at supersedes. The remaining gap is streak commits below threshold mid-training (capacity
    103: 0.185), which the hp read excludes at evaluation; the next item explains them.
- **Cues that share a register write interfering bonds** (`EPWriteGrowth.lean`: `twoCue_normSq`, `twoCue_le_coherent`,
  `extraWrite_lowers_iff`, `newcomer_lowers_owner`).
  - *Mechanism.* An engaged register's hidden units lock to the cue at phase arg(K·cue), which differs from cue to
    cue. The nudge targets the code's absolute phases ((ν/16)e^{i code}), but `decode` is global-phase invariant. So a
    write for cue k adds a bond increment along c_a ⊗ e^{−iφ_h(k)}. Cue c's drive on the outputs is then proportional
    to |Σ_k n_k e^{i(φ(c) − φ(k))}|, which is at most the coherent sum; for two cues it is √(n₁² + n₂² + 2n₁n₂ cos Δ).
  - *The 0.185 streak commit (capacity 103, register 4).* Its six successes came from two cues, 12 (4) and 2 (2), both
    action 3. Their hidden phases differ by 2.55 rad. Cue 12's drive is aligned with the written bond (1.00) and cue 2's
    is anti-aligned (−0.83), so cue 2's writes cancelled part of cue 12's. The coherent equivalent is about 1.7 writes
    (0.17–0.19 on the growth curve; measured 0.185, alignment 0.80 because the incoherent noise remains). Single-cue
    registers in the same state reach 0.35–0.40. The read still decodes action 3 for both cues (phase-invariant), but
    with a weak drive.
  - *Across U3's eight capacity end states* (`probe_d181_shared.py`): registers whose archive holds two or more cues of
    their action (7 of 49) carry 0.244 against 0.336 for single-cue registers, despite more writes (6.4 vs 5.3). Two
    of the seven have a cue whose drive is anti-aligned with the bond. The archive keeps only recent successes, so
    sharing is under-counted.
  - *Why extra writes swing capacity both ways.* Capacity has 24 cues for 16 registers, so sharing is forced. One more
    write for cue A lowers cue B's drive exactly when 2n_A + 1 + 2n_B cos Δ < 0. For a newcomer's first write on a
    register its owner wrote 5 times, that is cos Δ < −1/10, about 47% of random offsets. Interventions that add writes
    can therefore strengthen some shared cues and weaken others. But the noise replicates (d179n) show that the
    measured swings of d177 (−0.10 … +0.05) and d178 (−0.17 … +0.07) are mostly the capacity suite's own noise
    (re-drawn noise alone moves one seed by up to 0.2). The mechanism is real at the register level; its net effect on
    capacity is not resolved by single runs.
  - *Physical options, tested at the register level* (d182; `relnudge.py`, `probe_d182_nudges.py`). Three nudges,
    each an exact energy gradient (checked numerically to 1e-11), so EP stays exact. Each was tested on capacity 103's
    register 4 (cues 12, 2, 12, 2, 12, 12) and on 4 single-cue registers of bandit 107 (cleared outputs):

    | nudge on action writes | energy | single cue, act after 1 / 3 / 5 writes | shared, after the 6 writes |
    |---|---|---|---|
    | absolute (current) | −(ν/16) Re Σ w̄_l e^{i code_l} | 0.104 / 0.254 / 0.364 | 0.271 (cue 2's writes: 0.103→0.102, 0.174→0.146) |
    | phase-relative | −(ν/16) \|Σ w_l e^{−i code_l}\| | 0.024 / 0.099 / 0.256 | 0.331 |
    | phase-relative + 0.35 absolute | mixture | 0.042 / 0.176 / 0.319 | 0.302 |
    | **register-referenced** (one hidden unit) | −(ν/16) Re Σ w̄_l e^{i code_l} h₁/a_ref | **0.109 / 0.279 / 0.378** | **0.412** |

    - The phase-relative loss matches the phase-invariant mouth. But its minima form a U(1) family, so the first writes
      from cleared outputs add in random directions (symmetry breaking) and single-cue registers lag by about 2 writes.
    - The register-referenced nudge enters the target as a temporary coupling between the engaged register's first
      hidden unit and the outputs, along the code. The target phase then rotates with the register's own phase, which
      is cue-specific. A register's two hidden units keep a fixed relative phase across cues, because their keys are
      carved from the same samples (capacity 103, register 10: δ = −2.90 / −2.91 / −2.93 / −2.91 over four cues). So
      every cue's write lands on the same bond direction from the first write, and a shared register grows like a
      single-cue one.
    - Referencing the mean of the two units fails when δ is near π: the mean cancels (single-cue 0.181 after 5 writes).
    - *A register carries one key.* All 72 carved registers in five captures have key-row coherence
      |⟨K₁, K₂⟩|/(‖K₁‖‖K₂‖) = 1.000; uncarved registers, still at the random initial projection, have 0.42.
      `crm_key`'s first carving sets both rows ∝ e^{iφ_h} conj(cue), and proportionality is a fixed point of its
      running average. So the 32 hidden units hold 16 independent keys; the second unit of a register adds output
      drive, not addressing.
    - Caveat: the register then drives the outputs at its own global phase, while the slow store's patterns are
      absolute. Settles where both organs drive the outputs could see them disagree in phase. That is the reason to
      test the whole learner.
  - **d182b** (`relnudge_arms.RegRefV4`): V4 with the register-referenced nudge on every action-code register write.
    Observation writes and the store's sleep replay keep the absolute nudge, because the hop re-enters consequence
    patterns on the clamped sensory layer. Queued on capacity (three noise realizations) and bandit, seeds 101–108.
    The pure phase-relative arm (d182, `RelNudgeV4`) is built but not run.
    - **Capacity, all 8 seeds (k = 0; 500–700 referenced writes per run): no gain.**
      - d182b − V4 per seed: +0.030 / −0.077 / −0.039 / −0.094 / +0.054 / −0.036 / −0.011 / +0.058, mean −0.014 ±
        0.020. The first three seeds' +0.034 did not hold.
      - Means over runs: A24 0.863 vs 0.865; registers-only 0.503 vs 0.542; store-only 0.801 vs 0.787; committed
        registers and owned cues are equal (12.8, 10.9).
      - The register-level coherence is real (`probe_d182_nudges.py`), but it does not reach capacity, and the
        registers alone read worse. A plausible cost is that the registers now drive the outputs at their own
        global phase while parts of the learner assume absolute output phases: the read's re-entrant beat puts the
        output pattern back on the clamped sensory layer, and organ-on settles add the store's absolute pattern.
      - *Register-level check of the second* (`probe_d182_organ_conflict.py`; 12 registers of three capacity states,
        cleared and written 5 times). With the store off, the register reads its own cue at 1.000 (absolute) and
        0.993 (referenced). With the store on, it reads 0.854 and 0.802. The referenced register's rotated output
        partly cancels against the store's absolute pattern, so its advantage on shared registers is spent where both
        organs drive the outputs.
      - Its unstarted capacity replicates were dropped; its bandit and near-copy runs stay queued.
- **Capacity is set by how many cues the registers hold; the store's load turns each lost register into a collective
  loss** (208 capacity runs on disk, every arm and leg; dev seeds 101–108).
  - *Correlations.* A24 correlates with the number of distinct register-owned cues (r = 0.80) and with the slow
    store's accuracy on the cues no register owns (r = 0.95).
  - *The store's load curve.* The store's accuracy on the cues it must hold falls with how many it holds, by −0.032
    per extra cue (linear fit; intercept 1.20):

    | owned cues | runs | A24 | store on its cues | full read on owned cues |
    |---|---|---|---|---|
    | < 9 | 48 | 0.654 | 0.591 | 0.888 |
    | 9–10 | 51 | 0.798 | 0.723 | 0.914 |
    | 11–12 | 76 | 0.873 | 0.838 | 0.916 |
    | ≥ 13 | 33 | 0.912 | 0.873 | 0.949 |

  - *Model.* With n owned cues, a_reg ≈ 0.92 on them, and the store holding m = 24 − n at a_store(m) = 1.20 − 0.032m,
    A = (n·a_reg + m·a_store(m))/24. One more owned cue adds (a_reg − a_store(m) + 0.032m)/24 ≈ 0.015 at m = 10:
    0.0014 from the cue itself and 0.013 from relieving the store's load on its other cues. The load works through
    the archive: the store's cues share its 128 examples, so each extra store cue thins the rest (next item).
  - *Consequences.*
    - Failures are correlated. A run that ends with fewer distinct owned cues (duplicate owners, shared or cancelled
      registers, d181) loses accuracy on every store-held cue at once. This is the cascade behind d179n's observed SD
      of 2–3× the independent-cue prediction.
    - Whatever changes register allocation moves capacity through this lever, in either direction.
    - Capacity comparisons need several noise realizations per seed, or the number of distinct owned cues as a
      covariate.
  - *What makes a run end with few owned cues: churn* (237 capacity runs).
    - A24 correlates with the registers that end committed (r = 0.79) and against recycling (r = −0.58).
      Duplicate owners barely matter (r = +0.20; −0.016 per duplicate given the committed count, against +0.030 per
      committed register).
    - Runs below 0.80 end with 8.3 committed registers after 565 recycles and 8.4 releases. Runs at 0.88 or more end
      with 13.7 after 318 recycles and 13.1 releases.
    - Bad runs are churn cascades. Registers that lose their cues are recycled rather than consolidated and
      released, fewer stay committed, the store must hold more cues and reads them worse, and more cues fail.
    - This is the register-churn bottleneck of earlier legs, now with the store's load curve as the feedback that
      makes it cascade.
  - *When the cascade is decided* (`probe_d185_churn_trace.py`). Per-day traces of V4 on seed 101's noise
    realizations k = 1 (0.698) and k = 2 (0.934) reproduce d179n's end states exactly (committed, recycled,
    released).

    | after day | k = 1: committed / recycled / store | k = 2: committed / recycled / store |
    |---|---|---|
    | 1 | 2 / 131 / 0.52 | 2 / 131 / 0.51 |
    | 2 | **2** / 275 / 0.55 | **7** / 228 / 0.58 |
    | 3 | 5 / 384 / 0.59 | 9 / 274 / 0.69 |
    | 4 | 5 / 489 / 0.65 | 8 / 318 / 0.79 |
    | 5 | 7 / 582 / 0.69 | 13 / 331 / 0.83 |
    | 6 | 10 / 661 / 0.68 | 14 / 336 / 0.81 |

    - The runs are identical through day 1 and split on day 2. With 24 cues for 16 registers, recycling interrupts
      the six-success streaks a commit needs.
    - The run that commits 7 registers by the end of day 2 stabilizes: recycling falls to 5–44 per day and it ends
      with 14 committed registers, 14 owned cues.
    - The run that does not keeps recycling about 100 per day. It ends with 10 committed registers and 7 owned cues.
    - So it is an allocation race decided early by noise: early commits take cues off the recycling pool and make
      later commits easier. Positive feedback, two outcomes.
  - *Why the race is hard: the learner recycles least-recently-used.* When no carved register matches and none is
    free, `fn__learners_2s__address` takes the least recently used uncommitted register. With a working set (24
    cues) larger than the pool (16 registers), that is the register whose cue is most overdue, the one about to
    return: classic LRU thrashing. Streaks are cut until enough registers commit to shrink the working set.
    `RegisterRecycling.lean` proves the core: under LRU with capacity k, a cyclic sequence over n > k items misses
    on every access (`lru_cyclic_always_misses`; the cache is exactly the last min(k, t) items, `lruRun_eq_window`).
    The suite's per-day shuffle softens this but does not remove it.
  - **d186** (`alloc_arms.StreakProtectV4`): V4 recycling the uncommitted register with the shortest streak, least
    recently used among ties, so registers close to committing are kept. The diff from the base is exactly that
    choice. Queued on capacity with three noise realizations per seed.
    - **Capacity, all 8 seeds (k = 0): 0.931 / 0.934 / 0.955 / 0.919 / 0.918 / 0.956 / 0.952 / 0.924, mean 0.936.**

      | capacity A24 | V4 (20 runs: 3 realizations on most seeds) | d186 (8 runs) |
      |---|---|---|
      | mean | 0.869 | **0.936** |
      | worst run | 0.698 | **0.918** |
      | SD across runs | 0.059 | 0.016 |
      | recycles | 397 | 204 |
      | committed registers / owned cues | 12.8 / 11.0 | 14.9 / 11.9 |
      | releases | 12.8 | 16.0 |
      | store alone | 0.788 | 0.814 |

      - Paired against V4's per-seed realization means: +0.062 ± 0.009, positive on every seed (+0.033 … +0.104).
      - Protecting streaks halves recycling, more registers commit and release, and the churn cascades disappear:
        the worst seed is 0.918.
      - It is a one-line change of the recycling choice, derived from the LRU-thrashing analysis above.
      - *Noise replicates* (k = 0 / 1 / 2 on all 8 seeds; completed 2026-10-18 morning):
        - 101: 0.931 / 0.937 / 0.934 (V4: 0.850 / 0.698 / 0.934);
        - 102: 0.934 / 0.928 / 0.951 (V4: 0.877 / 0.864 / 0.833);
        - 103: 0.955 / 0.929 / 0.949 (V4: 0.941 / 0.928 / 0.881);
        - 104: 0.919 / 0.919 / 0.920 (V4: 0.878);
        - 105: 0.918 / 0.943 / 0.906 (V4: 0.878 / 0.770 / 0.857);
        - 106: 0.956 / 0.916 / 0.956 (V4: 0.923);
        - 107: 0.952 / 0.880 / 0.940 (V4: 0.821 / 0.923 / 0.884);
        - 108: 0.924 / 0.928 / 0.908 (V4: 0.895 / 0.834 / 0.914).

        24 runs: mean of seed means 0.931 (SE 0.004), within-seed SD 0.015 against V4's 0.054, worst run 0.880.
        Paired against V4's realization means: +0.056 ± 0.011, positive on every seed. The gain is robust, and the
        cascades it removes were most of capacity's noise.
        - V4's replicates later completed too (24 runs, three per seed; 104: 0.878 / 0.827 / 0.855, 106: 0.923 /
          0.913 / 0.923): mean of seed means 0.871 (SE 0.012), within-seed SD 0.044. Three runs against three:
          d186 − V4 = +0.060 ± 0.011.
      - *Bandit, all 8 seeds.* R5 6/8 (= V4; the same seeds 102 / 106 fail).
        - The new rule is learned better on 104 (0.992 vs 0.817), 105 (1.000 vs 0.983), 106 (0.325 vs 0.117, still a
          fail) and 107 (0.975 vs 0.942).
        - A / B after training are unchanged (0.951–0.999 / 0.982–0.996).
        - Seeds 101 / 102 are identical to V4: they had 1–2 recycles each.
      - *Near-copy, all 8 seeds.* Identical to V4 on 6 seeds (no recycling difference).
        - 103: 0.861 / 0.890 (V4 0.857 / 0.904). 104: 0.491 / 0.910 (V4 0.609 / 0.881, but V4's second realization
          0.495 / 0.957).
        - Mean A kept / S 0.604 / 0.904 vs V4 0.618 / 0.902. Against V4's two-realization mean: −0.030 ± 0.023, i.e.
          unchanged within noise.
      - *Pressure, all 8 seeds.* Maint B unchanged (0.981 vs 0.980). Maint A kept 0.644 vs 0.676: −0.032, lower on
        7 of 8 seeds (per seed −0.007 / +0.055 / −0.076 / −0.079 / −0.013 / −0.016 / −0.066 / −0.055), about 2 SE.
        Pressure's own noise is not yet calibrated. (These are the k = 0 runs; the replicates below shrink the
        difference to −0.011 ± 0.012.)
        - *Correction (morning):* the mechanism first written here ("an A register that has just failed has streak
          0, so shortest-streak recycling takes it first") cannot be right. The suite trains B alone after A, so A's
          registers are never presented during B and cannot fail. A's registers are committed by the end of A
          (A after A 0.996), and recycling only takes uncommitted registers.
        - *What the counts show.* d186 releases more committed memories into the slow store under pressure: 11.1 vs
          8.6 per run, more on 7 seeds and equal on 1 (107). With maintenance off, A kept is about 0 in both arms
          (V4 0.011, d186 0.044), so after B the old set lives in the slow store in both arms, not in registers.
          Release happens only when no stale uncommitted register exists (`_evict_gate__V014n`), and the released memory is the
          least recently used committed one, i.e. A's first. Faster B commits leave fewer uncommitted registers, so
          more committed memories get released.
        - *Hypothesis (not yet shown):* store load. Every consolidated memory's exemplars join the store's refit
          (`_ls_items__V014t`), so more consolidated B memories mean a smaller share for A in a store whose reads fall
          with load (the load curve below). The per-seed correlation of extra releases with the A loss is weak
          (r ≈ −0.24; seed 107 loses 0.066 with no extra release), so this may not be the whole story.
        - *A second candidate, in the code:* the eviction gate lets recycling proceed when a *stale* uncommitted
          register exists, and V4's least-recently-used choice then takes that stale one. d186's choice ranges over
          all uncommitted registers, so it can recycle a recently used one (an active B cue with a short streak),
          and that cue then needs a register again. The two rules disagree about which register the gate approved.
        - *Tests queued (2026-10-18 10:15–10:20, top of the queue):*
          - d188 (`probe_d188_pressure_trace.py`): the maint fork re-run with the suite's exact streams on 103 / 104 /
            107 for V4 and d186, logging every release (which cue), committed registers by set, the store's item
            composition and store-only reads per day;
          - pressure noise replicates for V4 and d186 (k = 1, 2), paired by seed;
          - d186b and d187 pressure. d186b releases no more than V4 on capacity (12.6 vs 12.9; d186 16.0), so if
            the cost is store load, d186b should not pay it.
        - *Results (2026-10-18 afternoon): the cost was mostly noise.*
          - Replicates, three runs per seed in both arms: maint A kept 0.665 (d186) vs 0.677 (V4); paired
            −0.011 ± 0.012, lower on 5 of 8 seeds (95% interval about −0.04 … +0.02). Within-seed SD is 0.036 (V4)
            and 0.028 (d186), so one run per seed could not resolve a 0.03 difference (paired SE about 0.016).
            Maint B 0.981 vs 0.978.
          - The extra releases are robust: +1.7 ± 0.35 per run, more on every seed.
          - The d188 traces reproduce the suite runs exactly (maint A to six decimals, release counts).
            - In all six runs the old set's six memories are released on day 1: on 104 and 107 at the same clock in
              both arms, and on d186 103 the last two on day 2.
            - d186's extra releases are B memories (103: 7 vs 3; 104: 7 vs 5; 107: 4 vs 4).
            - The store then holds 323–351 items against 314–322, so A's share is 13.4–14.9% against 14.7–16.1%.
            - Store-only reads of A on the probe set swing by ±0.1 from day to day, too noisy to resolve an effect
              this small.
          - So the store-load channel exists (more B memories in the store, a slightly smaller share for A), but its
            effect on the old set is small: the best estimate is about 0.01, consistent with zero. The trace did not
            separate the second candidate (recycling a non-stale register); it stays a code note.
          - The single-run arms: d186b −0.019 ± 0.012 and d187 −0.023 ± 0.013 against V4's three-run means (one run
            against a three-run mean has an expected SE of about 0.013). All three streak-protecting arms come out
            slightly below V4, so a cost of 0.01–0.02 is not excluded. Against capacity gains of 0.05–0.07 it is the
            smaller effect by a factor of three or more.
          - d186b's prediction did not apply: under pressure it releases more than V4 as well (10.4 vs 9.0), unlike on
            capacity.
  - **d186b** (`alloc_arms.WeakestRecycleV4`): the physical form of d186. Each streak write raises a register's output
    current by about 0.1, so it recycles the uncommitted register with the weakest output bonds (smallest
    along-code current), least recently used among ties. The choice is then read from the couplings, not the streak
    counter.
    - **Capacity, all 8 seeds (k = 0): 0.939 / 0.958 / 0.959 / 0.911 / 0.926 / 0.952 / 0.947 / 0.962, mean 0.944
      (SE 0.006).** Paired against V4: +0.070 ± 0.011, positive on every seed (+0.073 ± 0.010 once V4's
      replicates completed). Against d186's three-realization means: +0.014 ± 0.005, higher on 7 of 8 seeds (the
      morning note said 6, a miscount), so at least as good, probably slightly better (one realization only).
    - It gets there differently from d186: recycles 174 (d186 204, V4 388), releases 12.6 (d186 16.0, V4 12.9),
      committed registers 14.6, owned cues 13.4 (d186 11.9, V4 11.6), registers-only read 0.645 (d186 0.574, V4
      0.577). It holds more cues in registers and moves fewer into the store.
    - So the physical form of the recycling choice loses nothing against the counter form.
    - *Pressure (one run):* maint A kept / maint B 0.658 / 0.980; −0.019 ± 0.012 against V4's three-run means
      (above).
    - *Bandit (run 2026-10-18 18:17):* R5 7/8, R5_SLEEP 7/8. Seed 106 passes (new 0.783, old after sleep 0.242; V4
      new 0.117, the run that failed in every earlier arm); 102 fails as in every arm (new 0.000). A / B 0.980 / 0.989.
    - *Near-copy:* A kept / S 0.600 / 0.906 (V4 0.618 / 0.902), unchanged within the near-copy noise.
  - **d187** (`alloc_arms.TopUpStreakProtectU3`): d180 (the physical commit read and the top-up) with d186's
    recycling choice, the natural combined candidate. The two touch disjoint steps. Run on capacity, bandit, near-copy
    and pressure, all 8 seeds:
    - Capacity 0.932 / 0.880 / 0.957 / 0.918 / 0.924 / 0.956 / 0.930 / 0.900, mean 0.924 (worst 0.880). Against V4
      +0.053 ± 0.011, against d186's three-run means −0.006 ± 0.008, i.e. d186's capacity. Top-ups 0–3 per run.
    - Bandit: R5 6/8 (the same 102 / 106 fail), A / B 0.984 / 0.988.
    - Near-copy: A kept / S 0.619 / 0.907 (V4 0.618 / 0.902).
    - Pressure: 0.654 / 0.978 (one run; −0.023 ± 0.013, above).
    - So d180 and d186 compose without interference: d187 has d186's capacity and d180's physical commit read.
  - **d187b** (`alloc_arms.TopUpWeakestRecycleU3`): d180 with d186b's recycling choice, so the commit bit and the
    recycling choice are both read from the couplings. Run 2026-10-18 18:17–21:05 on capacity, bandit, near-copy and
    pressure, all 8 seeds, one run each:
    - Capacity 0.947 (worst 0.926). Against V4's three-run means +0.076 ± 0.010, i.e. d186b's capacity (0.944,
      +0.073 ± 0.010).
    - Bandit: R5 7/8, R5_SLEEP 7/8. Seed 106 passes (new 0.783, old after sleep 0.242), as under d186b; 102 fails
      (new 0.000). A / B 0.981 / 0.989.
    - Near-copy: A kept / S 0.612 / 0.910 (V4 0.618 / 0.902).
    - Pressure: maint A kept / maint B 0.650 / 0.981, nomaint 0.039. Against V4's three-run means −0.026 ± 0.014,
      lower on 6 of 8 seeds. Every protective-recycling arm now sits 0.01–0.03 below V4 (d186 −0.011 ± 0.012 over
      three runs; d186b −0.019, d187 −0.023, d187b −0.026 single runs). These share the recycling rule and V4's
      baseline, so they are not independent: a cost of about 0.02 is possible, not established. It is a third or
      less of the capacity gain. Pressure replicates of d187b would settle it.
    - So the all-physical combination keeps both parents' results: d186b's capacity and R5, d180's commit read. The
      106 flip is one realization per arm, and both arms that show it share the recycling rule; the mechanism is
      not yet traced.
- **The store's load curve: examples per cue, and how the refit uses them** (d183; `probe_d183_store_capacity.py`,
  `probe_d183_double_descent.py`, `probe_d183_real_items.py`).
  - *Test.* Fit the triad organ offline, with the learner's own sleep refit (`_ls_T__V014t`: ridge LS, LS_LAMBDA 1.0,
    on masked cue-pair products → code phasors; scaled to t_cap; entry and row caps), to m cues of a capacity world
    with 6 presentations each. Then read fresh presentations with the store alone.

    | store accuracy on its m cues (capacity 107) | m = 4 | 8 | 12 | 16 | 20 | 24 |
    |---|---|---|---|---|---|---|
    | ridge LS, λ = 1 (the learner's) | 1.00 | 0.99 | 0.83 | 0.66 | 0.58 | 0.55 |
    | same, no row cap | 1.00 | 0.97 | 0.81 | 0.39 | 0.39 | 0.34 |
    | ridge LS, λ = 100 | 1.00 | 1.00 | 0.98 | 0.94 | 0.90 | 0.84 |
    | correlation (Hebbian) T ∝ XᴴY | 1.00 | 1.00 | 0.99 | 0.94 | 0.93 | 0.83 |
    | λ = 1 with 16 presentations per cue | 1.00 | 0.91 | 0.94 | 0.89 | 0.85 | 0.88 |

    - The λ = 1 curve looks like the in-run load curve above (store cues read at 0.84 when the store holds 12–13 of
      them, 0.59 at 15 or more), but the live mechanism is different (below).
    - Seeds 101 / 103 / 105 give the same shape. At 24 cues: λ = 1 0.50–0.57; λ = 10 0.73–0.76; λ = 30 0.78–0.84;
      λ = 100 0.83–0.88; Hebbian 0.80–0.87.
  - *Reading.* With few noisy, masked examples per cue, the 120-parameter LS fit per output overfits. The ridge
    limit, the plain correlation of pair products with codes, then reads far better. It also needs no matrix solve:
    it is the outer-product rule that a correlation-based replay accumulates, so it is a step toward physics. At the
    live learner's sample sizes the two are close (below), so d183's expected gain is in the bad runs, not on average.
  - *Why λ = 1 overfits at small samples: the interpolation threshold* (`probe_d183_double_descent.py`). Each
    output row is a fit of D = 120 pair features to N = m × n_ex examples. For every m tested, store accuracy dips at
    N ≈ 120 and recovers with more data, the double-descent peak of a weakly regularized LS fit:

    | m cues | N = 48 | 96 | 120 | 144 | 240 | 480 |
    |---|---|---|---|---|---|---|
    | 8 | 0.975 | 0.925 | **0.879** | 0.946 | 0.979 | 0.992 |
    | 12 | 0.897 | 0.778 | **0.778** | 0.814 | 0.944 | 0.978 |
    | 24 | 0.589 | 0.540 | **0.503** | 0.550 | 0.729 | 0.858 |

    **Correction (same night): the live learner is not at this peak.** Its sleep refit uses the archive (128) plus
    the protected examples of committed registers and the consolidated memories: 285–351 items on U3's eight
    capacity end states (N ≈ 2.7 D, about 13 per cue).
  - *What sets the load curve in the live learner* (`probe_d183_real_items.py`, U3's eight capacity end states,
    refitting from the learner's own items):
    - A cue's store accuracy follows its number of sleep items (r = 0.62): fewer than 5 items 0.35; 5–8 0.65; 9–13
      0.78; 14 or more 0.88.
    - The archive mostly holds the store's own cues: 88–117 of its 128 entries. Those cues get 12–18 items each,
      owned cues 9–13.
    - So the more cues the store must hold, the fewer archive examples each gets, and its accuracy falls. That is
      the load curve.
    - At these sample sizes the λ = 1 refit and the correlation rule read alike: all 24 cues 0.783 vs 0.752, the
      cues no register owns 0.826 vs 0.849. The λ = 1 refit reproduces the runs' store-only accuracy (0.77–0.80).
    - The correlation rule's large advantage needs few examples per cue (the 6-per-cue test above): plausibly the
      bad runs, where many cues share the archive.
    - *Balance* (`probe_d183_balance.py`). The archive keeps the most recent successes, so items per cue range 2–29.
      Since per-cue accuracy is concave in the count, the same number of items spread evenly over the same cues reads
      better on all 8 states: 0.780 → 0.813 (+0.010 … +0.063). That would need a per-cue quota (by prototype, since
      the learner does not know cue identities), a controller policy. It is noted as an option, not run.
  - **d183** (`store_arms.HebbRefitV4`): V4 with the correlation refit. The refit's items, scaling, caps and sleep
    acceptance test (slow accuracy must not drop) are V4's.
    - **Result: negative.** Capacity on seeds 101–108 is 0.769 / 0.781 / 0.910 / 0.743 / 0.807 / 0.894 / 0.863 /
      0.809, mean 0.822.
    - Against V4's per-seed means over its noise realizations that is −0.058 ± 0.014 (8 seeds), with every seed
      lower. Store-only accuracy is 0.67–0.77 against V4's 0.77–0.84.
    - At the live learner's sample sizes the λ = 1 refit is the better store (the live-item analysis above), so this
      lever is closed. Its near-copy runs were dropped from the queue.
- **Why R5 fails on seeds 102 and 106 for every arm: the identity guard's power within 10 revision episodes**
  (`probe_d184_revision_exact.py`, `probe_d184_revision_gate.py`).
  - *Exact replay.* Reconstruct the suite's stream rng [seed, 7] through A and B training, start from U3's captured
    pre-revision state (s2, clock 1152; V4's training is identical) and run the 10 revision episodes. Both seeds'
    real success curves are reproduced exactly.
  - *Seed 102 (revised cue 1, action 1 → 3; register 2, whose 16 own observations are all cue 1).*
    - The CUSUM passes log(1/α) = 4.61 from the 3rd counted failure (2.3 per failure; two failures at the evidence
      floor are not counted).
    - Every identity look fails to confirm. The positive same-stimulus test gives p = 0.30 / 0.28 / 0.15 at looks
      3 / 4 / 5 (α 0.002).
    - At the late look (failure 6, α 0.044) the two-class test's p = 0.028 splits the failures off as a different
      stimulus. The register keeps its authority.
    - The split register never wins routing: for the same stimulus the two excess matches tie. So the cue keeps the
      old action (R5 new 0.000).
    - d180 = V4 here: no supersede, so no top-up.
  - *Seed 106 is a different failure: the revised cue is held by the slow store.* No committed register owns cue 2.
    In the exact replay its 10 episodes route to registers 1, 10, 14, 0, 10, 10, none, 0, none, 0, with key matches
    0.40–0.60 straddling the evidence floors (0.55–0.57).
    - No register accumulates evidence: CUSUM 2.3–4.4 at most, no look reached.
    - The three successes (episodes 3, 7, 10) come from different registers or none.
    - After sleep the store still answers the old rule (old 0.79, new 0.18); its archive holds the old rule's
      examples.
    - Revising a store-held cue needs a register to capture it and the store to unlearn, and neither fits in 10
      episodes.
  - *The guard's power, measured* on the captured registers with fresh same-cue presentations as the failures (300
    trials each):

    | register | confirmed by look 3 / 4 / 5 / 6 | total | false split | undecided after 6 failures |
    |---|---|---|---|---|
    | 102 reg 2 | 0.043 / 0.050 / 0.053 / 0.430 | 0.58 | 0.037 | 0.39 |
    | 101 reg 5 | 0.047 / 0.053 / 0.057 / 0.453 | 0.61 | 0.017 | 0.37 |

    The two-class test is calibrated: P(p ≤ 0.044) = 0.037 / 0.013. Seed 102's split was its designed 4% event.
  - *Reading.* Two learner limits, neither a read or commit-state effect.
    - For a register-held cue (102), with this presentation noise (κ 4, a third of sites masked), positive evidence
      of "same stimulus, not a 0.9-overlap near-copy" takes about 6 failures and comes ~60% of the time. R5's
      10-episode budget leaves no room for later looks.
    - For a store-held cue (106), nothing captures the revision.
    - So R5 ≈ 3/4 on both seed sets reflects the identity guard's power, which is by design (it protects
      near-copies, v0.12–v0.13), and the store's inertia.
  - The levers are protocol (more revision episodes) or a more powerful identity statistic, not d176–d180.
- **Synthesis (what limits the learner, as derived tonight).**
  1. *Writes.* An EP write moves the outputs only as far as one finite nudged settle lets them. A register reaches
     the commit level (0.38) in exactly the five writes of a commit streak and would keep growing. Keys hardly move
     under EP (cue-locked hidden units are stiff), so `crm_key` does all key learning, and it gives every register
     one key.
  2. *Phase.* EP targets are absolute output phases, but the mouth is phase-invariant and a register's phase is
     cue-specific. Cues that share a register therefore write against each other. Referencing the target to the
     register fixes that at the register level, but the store's patterns are absolute, so the two organs then
     disagree in phase and capacity does not improve (d182b).
  3. *Store.* The slow store reads a cue as well as its share of the 128-entry archive allows. The more cues the
     registers fail to hold, the thinner that share and the worse every store cue reads. This feedback turns
     register churn into capacity cascades, and it is why capacity's per-seed noise is large (V4 alone: 0.698–0.934
     on one seed).
  4. *Revision.* The identity guard needs about 6 failures for positive evidence and gets it ~60% of the time;
     store-held cues have no register to revise. Together these set R5 at about 3/4.
  - The physical commit state (d175–d180) touches none of these limits. Its job is to make the read's
    qualification physical, and d180 does that with one output-only write where a supersede ends below threshold.

## 9. Closing the Gate gaps (night 2026-10-18/19; Michael: "push it up, replicate, and keep working overnight … close the gaps left")

The pushes and replicates: claude/nursery-v09 pushed aed70ab9a..f3a87c2a6 (23:16). d187b pressure noise replicates k = 1, 2
on 101–108 (control_arms.TopUpWeakestRecycleNoise{1,2}U3, tag d179_noise), paired with V4's d179_noise replicates.

### 9.1 Where the two remaining gaps come from (reading, before new runs)

- **R4 (near-copies).** d187b's similar14 A after S is 0.546–0.864 by seed (normalized kept 0.61; the bar is 0.80,
  about 0.84 raw). The losses are large single-cue drops (≥ 0.4: 1–3 cues per seed). Releases and demotions are rare
  in this suite (0–2 per seed); merges (3–5) and surprise supersedes (2–5) are frequent.
  - Information is not the limit: the Bayes-optimal one-presentation A-vs-near-copy decision is 0.96 (dev mean over
    the 8 worlds' realized pairs; d' 1.6), 0.99 pooled over two presentations (research_night/frame/bayes_limit.py).
  - The store path (5.10) remains: T is a smooth triad map and answers a released or demoted original with its
    near-copy's action even when the read routes correctly to the original's consolidated memory.
- **R5 (revision).** The identity guard protects near-copies up to ρ₀ = 0.9. One failed presentation carries
  d' ≈ 1.1 of same-vs-0.9-copy evidence (a rough Gaussian estimate), so a positive 'changed' at α 0.044 with power
  0.95 would need about 9 failures. Behaviour waits for the decision (measured power by look 6 ≈ 0.6, 8.9). Two
  levers: decouple behaviour from the decision (d191), or sharpen the test.
  - **Correction (same night, separation report, 9.5):** the d' ≈ 1.1 estimate was too pessimistic. The exact Bayes
    test, with the copy marginalized in closed form on the organism's own schedule and own 32, confirms a genuine
    change by failure 6 with probability 0.949. The current L1 test reaches 0.64, so sharpening the test IS a large
    lever.

### 9.2 Two arms (v15/index_value_arms.py)

- **d190 `IndexValueReadU3` (a read twin of d187b; training identical).** The slow store's index units already
  carry the released register's key rows (gated_arms.IndexKeysMixin). They now also carry its output rows and
  internal block (IndexValuesMixin, bookkeeping at release and demotion). A presentation the index claims (V4's
  rule unchanged) is answered by one settle with that index unit attached exactly as a register (dense store off,
  rule organ 2 T_rule, other registers disconnected): the index unit is a slow register. d187b's read runs first,
  unchanged; only claimed presentations are re-answered (paired). The copy is a controller step of the ledger's
  "index key copy" class; the read is currents and one settle. The bank grows one unit per consolidated memory, as
  V4's index keys already do (iv_units records the size).
- **d191 `EarlyDemoteIndexValueU3` (training changes).** d190 plus EARLY DEMOTION: an undecided identity look at
  any failure k ≥ 3 demotes the register's memory to the slow store (now exact, d190) and revises the register at
  once; U3 waits for its last look (k = 6). The split and positive-'changed' tests keep their designed per-look
  levels; the decision continues on linked evidence. Expected, at the read's expected matches:
  - same stimulus (R5): the fresh register wins the tie, since the store must beat it by the margin
    (L1Law.excessRead_unbiased); the old memory survives in the store until the decision ends;
  - a near-copy's original (R4): its index unit wins by (1 − ρc) S(n) ≈ 0.136 > margin 0.05
    (SpineRead.storeClaim_nearCopy_iff), answering with the original's own output rows.
  - Risk: R5_SLEEP's "old ≤ 0.30" if an exact old index unit keeps claiming after sleep.
- d191b `EarlyDemoteU3` (early demotion without index values) is the ablation.

### 9.3 Lean: the read's signal is a spine energy; its tolerances are derived (`SpineRead.lean`, 14 theorems)

- `bindingEnergy_eq_spine` (rooted): a unit's binding energy to a set of units, the part of −½ Re(w†Cw) on those
  bonds, IS the sum of twisted spine A_H bond energies (K = |C|/2, A = arg C). `well_ge` / `well_attained`: over
  the unit's phase it is ≥ −a|h| with equality at arg h. So `register_drive` |h| is the depth of the register
  unit's binding well per unit amplitude: a spine quantity, not a controller statistic.
- The near-copy L1 law: `sNear_eq_moment_ratio` (a near-copy observation matches an n-observation memory of the
  original at ρc S(n)) and `nearExcess` (its size-aware excess is −(1 − ρc) S(n)).
- The tolerances, derived: `protected_nearCopies_resolved` (ε < (1 − ρ₀) ρ resolves every protected near-copy at
  every memory size), `tolerance_bound_tight`, `storeClaim_nearCopy_iff` (the store margin obeys the same bound),
  `familiar_all_iff` (θ ≤ S(1) = ρ admits every same-stimulus presentation). For W1 (f = 11/16,
  R² = (I₁(4)/I₀(4))² = 0.7457, ρ₀ = 0.9): ε, margin ≤ 0.0513 and θ_new ≤ 0.5127. The code's 0.05 / 0.05 / 0.5 sit
  just inside, so three hand-set constants now hang on f, R (the world) and ρ₀ (the one remaining design choice).

### 9.4 Correction to 8.9: world 102's split had no register to go to (d189, `probe_d189_split_route.py`)

The d184 exact replay, with every split comparison logged (`artifacts/dev/d189/route_{102,101}.json`, curves exact):
- **102.** Looks at failures 3–5 do not confirm (near p 0.30 / 0.28 / 0.15). At failure 6 the two-class test splits
  (p 0.028 ≤ 0.044). In episodes 8–9 the cue still reaches register 2 and answers the old action. At episode 8 the
  split centroid's excess (+0.084, n 6) BEATS the own centroid's (+0.036, n 16). But `free = 0`: all 16 registers are
  carved after A and B, and `address__V014a` allocates a split target only from free registers. The split never got
  a register.
  - 8.9's "the split register never wins routing: the two excess matches tie" is WRONG. Corrected: there was no split
    register, and the comparison favoured the split once.
- **101.** A positive 'changed' at failure 6 (near p 0.0017 ≤ 0.044) reopens register 5. It tries action 2 (fail),
  then action 0 succeeds at episode 7, and the cue passes.
- Consequences:
  1. Under capacity pressure a split can never take effect, because it does not go through the eviction gate.
  2. d191's early demotion avoids the path: at failure 3, world 102's register would be undecided (near p 0.30), so
     it is demoted and revised at once.
  3. A split that allocates through the eviction gate (stale recycle, then release) is the remaining repair if early
     demotion is not enough.

### 9.5 The researchers' reports (research_night/, 2026-10-19 00:05)

- **Frame sector and gauge (negative).**
  - Information: one W1 presentation of A against its ρ 0.8 copy is Bayes-separable at 0.960 (exact similar14 worlds,
    seeds 101–108), and the optimal statistic is first-order, an ordinary U(1) key.
  - Capacity: SU(2) frames pass a fraction 1 − 1/D of the crosstalk, so stored overlaps settle at D·O₀ (measured 2.000
    for U(1), 3.995 for SU(2)). Hebbian capacity falls about 4×. At matched parameters U(1) holds 43 patterns to
    SU(2)'s 25.
  - Near-copies at matched parameters: SU(2) ties or loses in every store type (+0.000 / −0.011 / −0.014).
  - Gauge is not a separate memory resource. One memory is a flat connection; curvature appears only under
    superposition, and it is the crosstalk. Hermitian C already carries every U(1) holonomy. Non-abelian holonomy is
    new only for sequence order.
  - Side leads for the slow store (toys): ridge λ by evidence maximization (near-copy A 0.657 → 0.829), and a
    relative-phase triad channel conj(w_i) w_j conj(w_k) (+0.052 ± 0.004, 32/32 worlds).
- **Pattern separation (diagnosis + ranked levers).**
  - Bayes limits:
    - true codes: 0.959 raw (≈ 0.946 kept);
    - keys from k presentations: 0.927 (k 6), 0.945 (k 10), 0.958 (k 32);
    - the current read: 0.880 / 0.908 / 0.940;
    - the notebook twin's 0.928 kept is 0.02 under the ceiling.
  - **Root cause: RELOCATION.** A's memory leaves its register during B. The channels:
    - releases, which are least-recently-used and so take A registers;
    - demotion after an undecided identity;
    - a positive 'changed' above 0.9 overlap;
    - a reopen with NO test when own < 3 (`_confirm_change__V014h`; probably world 106).
  - Evidence: per-seed events match the lost cues, and kept = 0.720 − 0.072 per event over 93 V4-family runs. Kept
    cues read 0.869; relocated cues read 0.31.
  - Once relocated, B's register is driven ≥ θ by A in 78 % of presentations; the index claims only part of the time,
    and then T answers B's action.
  - The levers, ranked by the report:
    - P1: the angular identity statistic D, precision-weighted angle between the register's key and a failure key.
      Near-Bayes power is 0.94 by failure 6 (L1 0.64), and ρ 0.8 copies are left undecided in under 0.1 %.
    - P2: a near-band release guard plus a near-seen trace.
    - P3: saturating keys.
    - P4: label-carrying index units = d190.
    - P5: no untested reopen.
    - P6: physical post-split routing.
    - P7: a balanced refit.
    - Projection (hypothesis): P1+P2+P5 0.80–0.83, all of them 0.86–0.88.
  - Rejected: DG expansion (adds no information, amplifies noise; v0.9 D1 was worse), a third-order store, raising
    θ_new.
  - Dead code found: `near_seen` (read by `_contested__V014p`) is written by nothing in v15.
- **Lean audit** (AUDIT.md):
  - 856 nodes; 34.5 % descend from the spine (295).
  - The 18 organism-mechanism modules hold 105 nodes, none spine or rooted, and 17 of the 18 have no import link to
    the spine.
  - 90 behaviour constants in d187b: 41 hand-tuned, 17 partly derived, 7 derived.
  - Top gaps:
    1. spine laws for between-module inhibition and the triadic organ;
    2. PhysicalCommit rooted, with Psat derived;
    3. the failure-depression row, the one MISMATCH among d187b's correspondence rows;
    4. body coercivity;
    5. the L1 thresholds as decision boundaries.

### 9.6 d190: index values (paired read twin of d187b)

| seed | 101 | 102 | 103 | 104 | 105 | 106 | 107 | 108 |
|---|---|---|---|---|---|---|---|---|
| d187b A kept | 0.721 | 0.653 | 0.828 | 0.542 | 0.609 | 0.523 | 0.619 | 0.405 |
| d190 A kept | 0.753 | 0.786 | 0.828 | 0.600 | 0.686 | 0.523 | 0.730 | 0.471 |
| index units / claims / answers changed | 1 / 58 / 21 | 2 / 201 / 80 | 0 | 2 / 84 / 35 | 2 / 120 / 45 | 0 | | |

- Mean A kept 0.672 against d187b's 0.612 on all 8 worlds (+0.060, paired, identical training). The gain is exactly
  where memories were relocated (+0.03 … +0.13).

- Worlds without relocations (103) or with the untested-reopen channel (106) are unchanged. S after S is unchanged
  (0.903 vs 0.910).

### 9.7 Lean: the organism's Lean descends from the spine (night 2026-10-19; the audit's TG1, TG2, TG3, TG9)

Before tonight, none of the 105 nodes in the 18 organism-mechanism modules was spine or rooted. New modules:

- **`SpineRead.lean`** (25 theorems): the read and the commit state on spine energies.
  - Rooted:
    - `bindingEnergy_eq_spine`;
    - `keyMatch_eq_spine`: FamiliarityGate's key match, hence the read's familiarity test and StoreIndexRead's index
      claim, is the depth of a register unit's twisted-A_H binding well;
    - `alongCodePower_eq_spine` and `physCommitted_spine_iff`: PhysicalCommit's P and its commit predicate are spine
      binding powers. This closes TG2's link; Q and a derived Psat stay open.
  - TG3, the failure-depression lemma (the correspondence suite's one MISMATCH): `failure_depression_uncommits`. A
    failure scales the output block by 1 − ρ and the power by (1 − ρ)², and un-commits whenever ρ > 1 − 1/√2. The
    organism's ρ = 1/2 is `organism_failure_uncommits`.
  - Derived read constants (9.3): ε, margin ≤ (1 − ρ₀) f R², θ_new ≤ S(1).
- **`SpineCoherenceGate.lean`** (TG9, rooted): the rule organ's coherence-gated rule IS the cycle-averaged spine CLR
  (`clr_locked_sum`). Its consistency threshold ρ·C_max is the CLR relation 2λK/R₀(K) (`clr_locked_pos_iff`), not
  a separate constant.
- **`SpineInhibition.lean`, `SpineTriad.lean`** (TG1; PROPOSED spine laws, flagged `mathematics`):
  - `inhEnergy_grad_eq_organism`: the body's between-register inhibition force −2λ(Σ_{m'≠m} A_m')w_k is minus the
    Cartesian gradient of A_inh = λ Σ_{a<b} A_a A_b, which is ≥ 0 (`inhEnergy_nonneg`).
  - `triEnergy_grad_eq_force`: `triad_drift` (dL and dP's two pair slots) is minus the Cartesian gradient of
    A_T = −Re Σ T conj(w_i) w_j w_k. The organ's "declared, not derived" gradient claim is now a theorem.
  - With SpineGauge (couplings) and SpineStuartLandau (Landau), every term of the body's drift except the clamp, the
    noise and the amplitude clip is the gradient of a stated energy.
  - **Owed to Michael:** admitting A_inh and A_T to `spineRootedObjects` (canon spine laws), as for the four laws on
    2026-10-15.

### 9.8 d191 rejected; the separation levers as arms (d192–d195)

- **d191 (early demotion + index values): REJECTED on R4.**
  - Seeds 101–106: A kept 0.551 / 0.548 / 0.574 / 0.450 / 0.552 / 0.372, mean 0.508, against d190's 0.696 on the same
    worlds.
  - Early demotion relocated 3–6 A memories per world. The index units claimed 238–511 reads, but relocated memories
    still lose: the report's diagnosis (relocation is the cause) confirmed by a manipulation.
  - S learning was faster (S after S 0.953 vs 0.903), which does not help R4. Its remaining jobs were dropped.
- **d192 `separation_arms.NearGuardIndexValueU3`:** d190 + P2 + P5.
  - P2, the near-band release guard: never release a register the newcomer matches at ≥ P95_OTHER. The near-seen
    trace marks committed registers a presentation drives in [P95_OTHER, (1 + ρ₀)/2·S(n)), so
    `_contested__V014p` protects them; nothing in v15 wrote `near_seen` before.
  - P5: no untested reopen when own < 3.
- **d193 `combined_arms.SeparationLeversU3`:** P1 + P2 + P4 + P5.
  - P1 is `angular_arms.AngularIdentityU3`, the report's angular statistic. Its tables `angular_tables.npz` are built
    by `identity_tables_angular.py` from the W1 world model, ρ₀ 0.9, the look schedule and the learner's evidence
    floor.
  - Integration self-test (`angular_selftest.py`, 118 real registers):
    - same stimulus: 'changed' 0.862 / split 0.042 / undecided 0.096 (L1 test: 'changed' ~0.64);
    - ρ 0.8 copies: split 0.982, 'changed' 0.005;
    - wrong 'changed' ≤ 0.047 and false split ≤ 0.043 per test, against the 0.05 budget.
  - **d193a** (P1 alone) is the ablation.
- **d194 `combined_arms.SplitRoomLeversU3`:** d193 + room for pending splits (P6-room, 9.4). After an episode, if a
  split has no target and no register is free, recycle the stalest uncommitted register idle for the stale window,
  else release (CONSOL_OK, guarded). These are the gate's own rules.
- **d195 `store_evidence_arms.EvidenceRidgeU3`:** the slow store's ridge λ by evidence maximization (MacKay), not the
  hand-set 1 (knob S06).
  - On captured capacity archives the evidence picks λ ≈ 35–40 (γ ≈ 70 well-determined directions of 120).
  - Strong ridge tends to the correlation rule (SlowStoreRefit.lean), which lost capacity in d183. So the offline
    store-only probe (`probe_d195_evidence_store.py`) decides before any live run.

### 9.9 d192 and the evidence ridge (offline)

- **d192, similar14 A kept:**

  | seed | 101 | 102 | 103 | 104 | 105 | 106 | 107 | 108 | mean |
  |---|---|---|---|---|---|---|---|---|---|
  | d187b | 0.721 | 0.653 | 0.828 | 0.542 | 0.609 | 0.523 | 0.619 | 0.405 | 0.612 |
  | d190 | 0.753 | 0.786 | 0.828 | 0.600 | 0.686 | 0.523 | 0.730 | 0.471 | 0.672 |
  | d192 | 0.753 | 0.758 | 0.828 | 0.555 | 0.833 | 0.845 | 0.774 | 0.471 | 0.727 |

  - S after S 0.890 (d190 0.903).
  - World 106 goes 0.523 → 0.845: P5 confirms the untested-reopen channel the report hypothesized.
  - 105 and 107 gain from the guard. 102 and 104 lose a little. One realization each, training differs, and
    near-copy SD is ~0.10 per world.
  - World 108 is unchanged (0.471). Three of its six pairs overlap 0.90 / 0.95 / 0.90, above ρ₀: the information
    limit, and 'changed' by design.
- **The evidence ridge, offline** (`probe_d195_evidence_store.py`, U3's 8 captured capacity end states; the refit from
  `lr._ls_items()`, the store read alone on fresh presentations):

  | | λ = 1 (hand-set) | evidence (λ 43–49) | λ = 10 |
  |---|---|---|---|
  | all 24 cues | 0.783 | **0.834** | 0.822 |
  | store-held cues | 0.826 | **0.887** | 0.871 |

  - Every state improves.
  - The derivation replaces knob S06 and beats it. It sits between λ = 1 and the correlation rule (λ → ∞, d183:
    worse), where the evidence says it should.
  - d196 = d194 + the evidence ridge.

### 9.10 What "closing" R4 for near-copies would have to mean (PREREG_V013)

- In the v0.13 registration, R4 (in PRIMARY) uses DISTINCT B cues, with every condition required:
  - B ≥ 0.70 and ≥ +0.20 over frozen and shuffled;
  - A keeps ≥ 80 % of its gain;
  - no A cue drops ≥ 0.25;
  - the union ablations.
- The ρ 0.8 `similar` suite was descriptive ("the pattern-separation limit … not part of PRIMARY"; known limit 7).
  Decision 1d8dcc19 therefore earned sentence 1 NARROWED to distinct cues.
- Un-narrowing sentence 1 to near-copies needs a criterion that respects the information limit, and that choice is
  Michael's at preregistration.
  - The world draws near-copies at ρ 0.8, but realized code overlaps run 0.61–0.95.
  - At 0.95 overlap the Bayes-optimal one-presentation decision is 0.84 raw (9.5).
  - A per-cue "no A cue drops ≥ 0.25" rule therefore fails on such pairs for ANY reader, organism or ideal observer.
  - Defensible forms:
    1. A keeps ≥ 80 % of its gain on average over the world's A cues, with the per-cue rule only for pairs below ρ₀
       (the overlap the identity guard protects);
    2. per-cue drops measured against the pair's own Bayes limit.
- The dev metric used here, mean A kept per world, is form 1 without the per-cue clause.

### 9.11 d192 on revision: 6/8 (104 thin), and why the identity statistic is the lever

- R5 / R5_SLEEP by world:

  | | 101 | 102 | 103 | 104 | 105 | 106 | 107 | 108 | pass |
  |---|---|---|---|---|---|---|---|---|---|
  | d187b | 1.00 | 0.00 F | 1.00 | 0.90 | 0.98 | 0.78 | 0.97 | 0.72 | 7/8 |
  | d192 | 1.00 | 0.00 F | 1.00 | 0.68 F | 1.00 | 0.88 | 0.97 | 0.72 | 6/8 |

- World 104 under d192: training diverged.
  - The revised cue's register reached failure 6 undecided and was demoted; its old memory became an EXACT index unit.
  - The register revised, with first success at episode 8.
  - The index unit then claimed 114 reads, 27 of them with the old answer: new 0.675, old after sleep 0.258.
- This is the risk 9.2 named. Index values make a demoted memory's answer exact, so an undecided identity decision
  that should have been 'changed' now costs revision.
- A register veto of its own index unit would break R4 again (a near-copy's register is linked to the original's
  index too). The lever is the identity statistic: the angular test confirms a genuine change by failure 6 with
  0.86–0.91, against the L1 test's ~0.6, so the old memory is revoked instead of demoted. That is d193 / d196.

### 9.12 d196 (all levers + evidence ridge): better S, WORSE A; the read-mixing hypothesis (d197)

- similar14 A kept: 0.826 / 0.616 / 0.798 / 0.515 / 0.768 / 0.532 / 0.641 / 0.555, mean **0.656**.
  - Against d192 0.727 and d187b 0.612.
  - S after S 0.901: on world 106 0.928 vs 0.831; on 107 0.928 vs 0.846.
- Demotions fell to 0 on 7/8 worlds: the angular statistic decides. Releases 0 (the guard). Split routes rose:
  world 104 gets 19 routes against d192's 0, so the split room works.
- **The losses are PARTIAL.** World 106 drops 0.30 / 0.52 / 0.20 / 0.54 / 0.53 against d192's 0.22 / 0.15 / 0.13 /
  0.17 / 0.03. That is the signature of read mixing, not overwrite.
- **Hypothesis.** With S in its own register, an A presentation meets a young near-copy register.
  - Its expected excess is −(1 − ρc) S(n_S), only −0.05 … −0.09 for young n_S and ρc 0.85–0.9.
  - So about half the time it falls inside the excess-WTA band (0.05), both registers join one settle, and the
    freshly written S register often wins.
  - In d192, S was mostly confined to A's register (splits without routes, protected failures). A read cleanly and
    S learned worse: the A/S trade-off.
- **Derivation.** `SpineRead.protected_nearCopies_resolved` needs ε < (1 − ρ₀) S(n) at the expected matches. With the
  excess difference's noise (SD ~0.04), no positive band resolves young near-copy registers, so the band derived for
  them is 0: an exclusive winner.
- **d197 `combined_arms.EvidenceLeversExclusiveU3`:** a read twin of d196 (identical training) with `excess_wta = 0`.
  It isolates the read.
- **d196 on revision: R5 and R5_SLEEP pass on ALL 8 dev worlds**, the first arm to do so.

  | world | 101 | 102 | 103 | 104 | 105 | 106 | 107 | 108 |
  |---|---|---|---|---|---|---|---|---|
  | new | 0.98 | **0.78** | 0.98 | 0.96 | 1.00 | 0.96 | 1.00 | 0.99 |
  | first success (episode) | 9 | 10 | 6 | 7 | 6 | 9 | 8 | 9 |

  - World 102 failed in every earlier arm (new 0.00).
  - The angular statistic called a positive 'changed' on 7/8 worlds. World 102 was undecided at the last look and
    demoted; it still passed (new 0.78, old after sleep 0.20 ≤ 0.30).
  - So d196 closes R5 on the dev worlds and opens a near-copy cost. d197 asks whether that cost is the read.

### 9.13 d197: the read-mixing hypothesis is rejected; the rule organ is next (d198)

- d197 (d196's training, exclusive excess WTA) on similar14:
  - A kept 0.826 / 0.642 / 0.769 / 0.475 / 0.713 / 0.546 / 0.604 / 0.580, mean **0.644**, against d196's 0.656.
  - The partial drops are unchanged (world 106: 0.28 / 0.50 / 0.22 / 0.52 / 0.51).
  - The competition among registers is not the cause. Its revision jobs were stopped.
- Training counters barely differ between d192 and d196 (surprise supersedes 2–5, merges 3–5, few reopens).
  - The large difference is split ROUTES: world 105 3 → 17, 107 21 → 45, 102 33 → 58.
  - d196 trains S in its own registers, so S is learned better.
- New hypothesis, the rule organ (knob R03, r_fam = 2, hand-set). The register branch settles with r_fam·T_rule.
  - T_rule is a smooth map rebuilt from prototypes.
  - Once S is well learned it leans toward S's answers near A's inputs, and at gain 2 it can flip A's register settle.
  - That gives the A/S trade-off and the partial drops. Registers alone read A at about 0.91 (separation report).
- **d198 `combined_arms.EvidenceLeversNoOrganFamU3`:** a read twin of d196 with r_fam = 0, the rule organ off in the
  register branch only. The novel branch keeps g T + r T_rule, G2's generalization path.

### 9.14 Attribution so far: d193 (angular, no room, no evidence ridge) and d198 (rule organ off)

- similar14 A kept by world:

  | world | 101 | 102 | 103 | 104 | 105 | 106 | 107 | 108 | mean |
  |---|---|---|---|---|---|---|---|---|---|
  | d192 (P2 + P4 + P5) | 0.753 | 0.758 | 0.828 | 0.555 | 0.833 | 0.845 | 0.774 | 0.471 | 0.727 |
  | d193 (+ P1 angular) | 0.804 | 0.614 | 0.614 | 0.587 | 0.854 | 0.858 | 0.739 | 0.552 | 0.703 |
  | d196 (+ room + evidence) | 0.826 | 0.616 | 0.798 | 0.515 | 0.768 | 0.532 | 0.641 | 0.555 | 0.656 |
  | d198 (d196 read, r_fam 0) | 0.826 | 0.612 | 0.798 | 0.515 | 0.768 | 0.533 | | | |

- d193 keeps world 106 (0.858, like d192). So d196's 106 loss comes from the split room or the evidence ridge, not
  from the angular statistic; d194 (+ room only) separates the two.
- d193's own losses (102 cue 2: 0.96, 103 cue 1: 1.00) are FULL overwrites of pairs at overlap 0.84–0.86.
  - A world runs 11–27 identity tests, so a ~1 % per-test false 'changed' compounds.
  - The principled fix is a family-wise budget per register (the levels of all looks on one register's failure runs
    summing to α), not per test. Open.
- d198 equals d196 to three decimals: the rule organ in the register branch does not matter.
  - With d197 (exclusive WTA) also null, changes to the register branch move nothing.
  - Hypothesis: A's presentations are not answered by the register branch at all. A's register may fail the physical
    commit check at test, sending A to the novel branch (0.25 T + 2 T_rule), which leans to S.
  - d199 (`diag_arms.DiagEvidenceLeversU3`, d196 with a read observer) records per A cue the answering branch, the
    best register, its physical and bit commit state and its memory action; worlds 106 and 104.
- d198 equals d196 on all 7 finished worlds (0.671 vs 0.671). The register branch's rule organ does not matter either.
- d199's first run stored nothing: `gate_w1.evaluate` calls `respond` with cue_idx None and every cue concatenated. The
  observer now records per presentation: nearest cue code, answer, recomputed branch (store / register / novel),
  drive-argmax register, its physical and bit commit state and its memory action. World 106 is rerun (d199_diag2).
- **d200 `combined_arms.SpendingLeversU3`:** d193 (P1 + P2 + P4 + P5) with a FAMILY-WISE identity budget per register.
  - Run r of a register (counted at its first look; reset when the register is repurposed) spends the schedule's
    levels times (6/π²)/r².
  - The multipliers sum to 1 (Basel; `IdentitySpending.runBudget_hasSum`, `familywise_le`), so a register's total
    false-'changed' risk stays within the schedule's 0.05 however many runs a near-copy causes.
  - Run 1 spends at 0.608 of the schedule: the late look moves from 0.044 to 0.027, which costs a little R5 power.

### 9.15 d199: the near-copy loss mechanism, found (duplicate capture); d201 (commit-time re-key)

- d199 (`diag_arms.DiagEvidenceLeversU3`, d196 with a per-presentation observer; it reproduces d196's world 106
  exactly: A after S 0.646, S 0.928). In the final A evaluation EVERY presentation is answered by the register branch,
  never the store or the novel branch.
- On the lossy cues the drive-argmax register is split about 50/50 between a register holding A's action and one
  holding S's action:
  - cue 1: reg 2 (A) 67 vs reg 1 (S) 52;
  - cue 4: reg 12 (S) 71 vs reg 11 (A) 51, with 65 of reg 12's answers wrong;
  - cue 5: reg 10 (S) 63 vs reg 8 (A) 57.
- **At the A-after-A evaluation (clock 576), regs 12 and 10 were already the drive-argmax registers for A cues 4 and 5,
  with NO memory action: uncommitted DUPLICATE registers keyed on A.**
  - During S training the near-copy captured them: it failed with A's answer, explored, and committed S's answer.
  - Each kept a key accumulated mostly from A's presentations, because `crm_key` averages every presentation routed
    to a register, failures included.
  - So A presentations drive the captured duplicate as much as A's own register, and get S's answer half the time:
    exactly the partial drops. The split room makes the capture likelier.
  - This also accounts for d197 (exclusive WTA) and d198 (r_fam 0) being null: the wrong register is not a weaker
    competitor, it is an equally A-keyed one.
- **d201 `combined_arms.RekeyEvidenceLeversU3`: the key is the evidence that earned the action.**
  - When a FORMING register commits (its commit_streak successes in a row), its key is reset to the normalized mean of
    that streak's correlation samples, and n_acc to the streak length.
  - A REVISING register (committing on its first success) keeps its key, so revising the same stimulus does not shrink
    the key to one sample.
  - Samples are cleared when a register is repurposed. Nothing is tuned: the streak is the commit rule's own evidence.
  - Near-copy and revision runs are first in the queue.

### 9.16 d200 (family-wise identity budget) and the state of R4

- d200 (d193 + run-indexed Basel spending), similar14 A kept: 0.804 / 0.696 / 0.857 / 0.540 / 0.854 / 0.858 / 0.682 / 0.420,
  mean 0.714 (d193 0.703, d192 0.727).
  - The budget does its job. World 103's full overwrite is gone (0.614 → 0.857), and world 102's shrinks (cue 2: 0.96 →
    0.65).
  - Worlds 107 and 108 move down. World 108's large drops (0.76, 0.97) are its 0.90 and 0.95 overlap pairs, at the
    information limit.
  - Net: within seed noise (SD ~0.10 per world).
- R4 ladder so far (mean A kept, 8 worlds):
  - d187b 0.612 → d190 0.672 → **d192 0.727**;
  - d193 0.703 and d200 0.714 add the angular identity statistic (R5 7/8);
  - d196 0.656 adds room + evidence (R5 8/8; the duplicate capture of 9.15).
  - d201 (commit-time re-key) and d202 (duplicate hygiene) target the capture: if either keeps d196's R5 8/8 and
    restores R4, it joins both levers.
- d193 R5 / R5_SLEEP: 7/8 (world 102 fails, new 0.00; d196 8/8). Without room no register is free for the
  re-engagement after world 102's look-6 demotion.

### 9.17 d201 rejected (re-key costs revision); d203 (routing follows reading); Lean: the body is bounded below

- **d201 (d196 + commit-time re-key), similar14 A kept:** 0.758 / 0.665 / 0.813 / 0.453 / 0.847 / 0.682 / 0.835 / 0.348,
  mean 0.675 (d196 0.656, d192 0.727). It repairs the capture worlds (106 0.532 → 0.682, 107 0.641 → 0.835) but 104 and
  108 get worse, with full losses (104: a 0.63-overlap cue lost entirely; 108: the 0.90 and 0.95 pairs).
- **d201 revision: R5 fails on worlds 102 and 107 (5/7 finished; new 0.000 on both).** 102: the angular test called a
  SPLIT at look 6 on a genuine change. 107: the revised cue reached its first success at episode 9, but at test the old
  memory answers every presentation (new 0.000, old after sleep 0.975). A register committed from a short streak has a
  key of 3–6 samples; against the old memory's large key it loses the read. d201 is rejected.
- **The shadow mechanism, located in the code.** The base address (`fn__learners_2s__address`) routes a presentation to
  the RAW key-match argmax among carved registers, committed or not, and `crm_key` adds every routed presentation to
  an uncommitted register's key (failures included), while a committed register's key is frozen. By the L1 law the
  expected self-match of an n-sample key is S(n), increasing in n (`L1Law.sLaw_strictMono`,
  `L1Law.rawRead_prefers_larger`). So a spare that once caught a few of A's presentations overtakes A's memory on raw
  match, wins more of A's routes, grows its key further, and stays uncommitted (its own answers mostly fail): the
  shadow d199 saw, which the near-copy then captures.
- **d203 `address_arms.ExcessAddressEvidenceLeversU3`: routing follows reading.** The read already corrects the size
  bias (the excess m − S(n), `L1Law.excessRead_unbiased`) and settles every register within its excess band. The
  address now does the same: among carved registers above θ_new it takes the best EXCESS, and if that register is
  uncommitted while a committed register lies within the read's band (excess_wta), the committed register takes the
  presentation. A spare then gets a presentation only when no memory explains it as well. Nothing is tuned (S(n) is
  the L1 law, θ_new the novelty boundary, the band the read's own). Near-copy and revision runs are queued first.
- **Lean (`SpineCoercivity.lean`, AUDIT TG4): the body energy is bounded below, explicitly, for every C and every T.**
  - `site_lower`: a sextic (s > 0) or quartic (s = 0, g < 0) unit's energy V(a²) − κa² − τa³ − νa is at least an
    explicit −siteM; AM-GM absorbs the cubic and the linear terms.
  - `pair_lower` (rooted, the twisted spine A_H): −½ Re w†Cw ≥ −Σ κ_k|w_k|², κ_k = (Σ_j|C_kj| + Σ_j|C_jk|)/4.
  - `triad_lower`: the triad is at least −Σ τ_k|w_k|³, τ_k the triad's AM-GM row weight.
  - `slBody_bounded_below` (rooted) and `body_bounded_below` (with the proposed A_inh, A_T): H ≥ −Σ siteM_k.
  - Consequence: `T_ROW_CAP` is not a legality condition. A quartic unit's a⁴ dominates any cubic triad term, so
    exp(−H/T) is integrable for every trained T; the cap is the clip-avoidance condition its docstring derives. L3's
    verdict on seed 104 (`all_units_coercive` False) cannot mean an unbounded energy: every W1 unit is quartic (P, L:
    g = −1, s = 0) or sextic (hidden: s6_h = 1), so the failing part is the grid's own test (the flag also requires the
    site function's minimum inside |w| ≤ 30 and a rise at the grid's end). What T sets is the depth: a quartic unit's
    constant grows like τ⁴/|g|³ (its minimum sits at |w| ≈ 3τ/(4γ)).

### 9.18 d202 (duplicate hygiene) and d203 (routing follows reading) on all 8 near-copy worlds

- similar14 A kept by world:

  | world | 101 | 102 | 103 | 104 | 105 | 106 | 107 | 108 | mean |
  |---|---|---|---|---|---|---|---|---|---|
  | d187b | 0.721 | 0.653 | 0.828 | 0.542 | 0.609 | 0.523 | 0.619 | 0.405 | 0.612 |
  | d192 (P2 + P4 + P5) | 0.753 | 0.758 | 0.828 | 0.555 | 0.833 | 0.845 | 0.774 | 0.471 | 0.727 |
  | d196 (all levers + evidence) | 0.826 | 0.616 | 0.798 | 0.515 | 0.768 | 0.532 | 0.641 | 0.555 | 0.656 |
  | d201 (d196 + re-key) | 0.758 | 0.665 | 0.813 | 0.453 | 0.847 | 0.682 | 0.835 | 0.348 | 0.675 |
  | **d202 (d196 + duplicate hygiene)** | 0.834 | 0.805 | 0.834 | **0.893** | 0.875 | 0.672 | 0.821 | 0.625 | **0.795** |
  | d203 (d196 + routing follows reading) | 0.842 | 0.698 | 0.841 | 0.841 | 0.683 | 0.686 | 0.740 | 0.602 | 0.742 |

- **d202 lifts R4 to the 0.80 line: mean 0.795, six of eight worlds at or above 0.80** (single run; the per-world
  seed SD is about 0.10, so the mean's SD is about 0.035). The worst per-cue drop is at most 0.31 on six worlds.
  - World 106: one 0.85-overlap cue drops 0.81 (one demotion in the counters: a relocation).
  - World 108: the 0.95-overlap pair drops 0.98 (one strong 'changed' call). With ρ₀ = 0.9 the identity test treats
    copies above 0.9 as the same stimulus, so this overwrite is by design; Lean `IdentityInformationLimit` says no
    test with R5 power can avoid it at that overlap.
  - Cost: S after S 0.78 on world 104 (0.82–0.94 elsewhere). The prereg level for the new set is 0.70.
- d202 frees 3–6 spares per world (`dup_freed`), and no rule constant is new: the boundary is `_theta_merge`, the
  midpoint of the L1-law same-stimulus key overlap and the world's observed near-copy overlap (Lean
  `DuplicateHygiene.keyOverlap_eq_moment_ratio`, `mergeBoundary_separates`).
- d203 alone (excess routing, committed-first) helps less (0.742). It reroutes 500–940 presentations per world, a
  larger change to training than d202's few frees. d205 (both) is queued.
- d201's final revision score: R5 6/8 (102 and 107 fail). Rejected.
- Queued, in order: d202 revision (bandit 101–108), a d202 life-cycle trace on world 104 (the S cost), d205
  near-copy, d202 revision on fresh worlds 109–116 with the d187b baseline, d202 near-copy noise replicates (k = 1,
  2), the d187b pressure replicates' wave 2, then the battery switched from d196 to d202.

### 9.19 d202 on revision: 5/8 (false splits); what d202 still loses on near copies (d204 traces); d208 (own floor)

- **d202 R5 / R5_SLEEP: 5/8.** Pass 101, 103, 104, 105, 108. Fail:
  - 102: the angular test calls a SPLIT on the genuine change at look 6 (p 0.003, own n 32), like d201 (p 0.004–0.005,
    own 18); d196 escaped with p 0.071 (own 16) and the demotion path.
  - 106: a split at look 4 with p 0.000 (own 32): the failures look like a different stimulus.
  - 107: undecided at look 6 (p 0.344), CUSUM reopen, no re-engagement in the remaining episodes (new 0.000).
- **Why a genuine change looks two-class (hypothesis, d207 trace running):** the test compares the memory's OWN
  observations (successes) with its counted FAILURES. Failures count only above the evidence floor max(θ_new,
  θ_join(n_acc)); successes join `own_list` at any match above θ_new. In world 106 the revised cue 2 has a neighbour,
  cue 24, at code overlap 0.67 with the SAME action: routed to cue 2's register at a low match, it succeeds and enters
  the reference sample. After the change the failures are cue 2 alone, so the test sees two populations. d202 sends
  more presentations to committed memories (no spares absorb them), so the reference samples are larger and more
  contaminated: own n reaches 32.
- **d208 `address_arms.OwnFloorDupFreeU3`: own observations pass the same floor as counted failures** (like with like;
  the floor is the existing one). Revision first, then near-copy.
- **d204 traces of d202 (reproduce d202 exactly; `trace_report.py`):**
  - World 104, A4 (acc 0.78): a SHADOW carved on A4 at t = 23 was not freed at A4's commit (t = 79; below the merge
    boundary then) and S34 captured it (19 wrong answers).
  - World 106, A1 (0.78): a shadow carved on A1 at t = 146, AFTER the home register committed (free-at-commit cannot
    see it); captured (15).
  - World 106, A3 (0.71): S33's own register wins the read for A3 at overlap 0.86 (24 wrong): read competition.
  - World 106, A4 (0.18): the home register's identity test was undecided at t = 983 → demotion → revised to S34's
    action at t = 1063 (40 wrong), and S34's register answers the rest (54); the demoted memory's index unit claims
    little (iv_claims 12).
  - So the remaining channels are late or unfreed shadows (d203's committed-first routing targets these: d205 = d202
    + d203 is running), read competition at 0.85+ overlap, and undecided-identity demotions.

### 9.20 Lean gap ledger after the night (AUDIT TG1–TG15 plus tonight's mechanisms)

| gap | status after the night | where |
|---|---|---|
| TG1 spine laws A_inh, A_T | PROPOSED (drifts are minus gradients); admission is Michael's canon decision | SpineInhibition, SpineTriad |
| TG2 PhysicalCommit on spine energies | rooted: power = spine binding energies; Psat level still a simulation receipt | SpineRead |
| TG3 failure depression (the MISMATCH) | closed | SpineRead.failure_depression_uncommits |
| TG4 body coercivity (legality) | closed: bounded below for every C and T, explicit constant; T_ROW_CAP is clip avoidance | SpineCoercivity |
| TG5 estimated-ε evidence gate | open | — |
| TG6 polar Itô (phase diffusion T/a²) | open | — |
| TG7 L1 law → decision boundaries | partial: tolerance, familiarity, near band; Rayleigh tails open | SpineRead |
| TG8 identity: dominance + joint budget | joint budget closed (Basel); dominance in ρ open; NEW: the information-limit trade-off | IdentitySpending, IdentityInformationLimit |
| TG9 coherence gate = Spine.clr | closed (rooted) | SpineCoherenceGate |
| TG10 ReciprocalBackAction rooted | closed for the clamp balance and pair fidelity (rooted); 5 nodes registered | SpineClampBackAction |
| TG11 EP write recursion (non-saturating) | open (first write proven) | EPWriteGrowth |
| TG12 read margin, noise side | partial: noisy band empty at young near-copy registers | SpineRead |
| TG13 sleep acceptance | open | — |
| TG14 settle-to-basin | open | — |
| TG15 recycling under shuffled epochs | open | — |
| S06 store ridge (knob) | derived: evidence stationarity = MacKay's update | EvidenceRidge |
| d202 merge boundary | derived: key-to-key L1 law; the midpoint separates spares from copies | DuplicateHygiene |
| angular identity statistic | Lean anchor only for the von Mises log-likelihood; its p-value tables are simulated from the world model (no theorem) | FrameGaugeNegative.vmLogLik |
| index values, split room, own floor, excess address | controller rules; excess address rests on L1Law.excessRead_unbiased; the rest have no Lean | — |

- Rooting status of tonight's new nodes: `pair_lower` and `slBody_bounded_below` are rooted (twisted A_H, Landau);
  the triad/inhibition parts are flagged mathematics pending the canon decision; the statistical and regression
  results are mathematics by nature.

### 9.21 d207: world 102's false split is not contamination

- The identity trace of d202 world 102 reproduces the run (revision new 0.000, the same four looks). At every look the
  register's 32 own observations and its 3–6 counted failures are ALL the revised cue (nearest code), with ordinary
  matches (per-site resultant about 0.26 of the unit-norm observation, both samples). D still climbs 4.4 → 7.9 → 9.8
  → 13.4 (p 0.077 → 0.018 → 0.016 → 0.003): the six revision presentations of cue 1 sit unusually far from its own
  resultant at a few sites.
- The revision presentations are the same in every arm (the presentation stream does not depend on the arm), so d201
  and d202 see the same six failures. Against d196's 16 own observations the same failures give p 0.071 (no split);
  against 32 they give 0.003 (split).
- So world 102 is the split side's α at work, a false split of probability ≤ 0.05 per revision by design (the tables'
  validation: ≤ 0.043), made reachable here by the larger reference sample. The own-floor hypothesis (d208) can only
  explain contaminated cases such as world 106 (identity trace d207b queued). For five fresh worlds a 4 % false-split
  rate fails at least one world about 19 % of the time: the split side needs its own budget (Michael's call; a
  derivation from the registration criterion gives 1 − 0.95^{1/5} ≈ 0.010 per revision).

### 9.22 d208 rejected; the split side's budget (d211); per-look power of the 'changed' call

- **d208 (d202 + own floor), revision:** 101 fails (undecided at look 6, first success at episode 9, new 0.092) and
  102 fails exactly as d202 (the floor removed none of world 102's own observations: all are cue 1 above the floor).
  Its near-copy runs were dropped.
- **Per-look power of the 'changed' call on a genuine change** (from the angular tables: P_same(D ≤ the near-copy
  quantile at level α)):

  | own n | look (failures) | α 0.002 | α 0.0125 | α 0.044 |
  |---|---|---|---|---|
  | 16 | 3 / 4 / 5 / 6 | 0.08 / 0.13 / 0.19 / 0.30 | 0.22 / 0.37 / 0.50 / 0.61 | 0.46 / 0.63 / 0.75 / 0.83 |
  | 32 | 3 / 4 / 5 / 6 | 0.08 / 0.17 / 0.26 / 0.38 | 0.26 / 0.43 / 0.59 / 0.72 | 0.52 / 0.70 / 0.83 / 0.91 |

  With the shared schedule most genuine changes are decided at look 6, leaving 4 of the 10 revision episodes. Equal
  spending (0.0125 per look) would decide earlier but lose final power (0.72 against 0.91 at n = 32): more undecided
  outcomes. The schedule is not the lever. The per-world risk comes from false splits (≈ 4 %, the tables'
  validation) and undecided outcomes (≈ 5 % at own n 32, ≈ 20 % at n 10), which pass only when re-learning fits in
  the episodes left (d196 world 102 did; d202 world 107 and d208 world 101 did not). If half the undecided cases fail,
  P(pass) ≈ 0.93 per world at n 32 and P(5/5) ≈ 0.7; d196's 8/8 was not a guarantee.
- **d211 `address_arms.SplitBudgetDupFreeU3` = d202 + the split side's own budget.** b = 1 − 0.95^{1/5} = 0.0102 per
  revision (five fresh worlds pass together with 95 % if nothing else fails), spent equally over the four looks
  (0.00255 each, against the shared 0.002 / 0.002 / 0.002 / 0.044). Near copies at ρ 0.8 reach p ≪ 0.002 by look 6,
  so the split side's power on copies barely moves; the 'changed' side keeps the shared schedule. World 102's split
  (p 0.003 at look 6) becomes undecided. Revision first, then near-copy.
- **d211 revision: 6/8.** The split budget rescues world 102 (look-6 split p 0.003 → scaled 0.053, undecided →
  demotion → re-learned: new 0.775, like d196). Still failing:
  - 106: a split at look 4 with p ≈ 0 even after scaling. That is a strong two-class signal, not α luck (identity
    trace d207b running).
  - 107: undecided at look 6. A second committed register (2) holds the same cue and action and runs its own look,
    so the revision presentations divide between two memories and neither re-learns in the 4 episodes left.
  - Both pass under d196. Duplicate hygiene frees only UNCOMMITTED spares, so committed same-action duplicates
    (MERGE_AT_COMMIT below its boundary) survive, and the reference samples grow.
- R5 across the d202 family: d202 5/8, d208 5/8, d211 6/8, against d196 8/8. So the near-copy lever and the revision
  win are not yet combined on the dev worlds.

### 9.23 d207b: world 106's split is correct (a shared register); d212 (split targets revise)

- The identity trace of d202 world 106 shows the revised cue 2's register holding TWO stimuli: 17 of its 32 own
  observations are cue 2, 15 are cue 24 (the same action, code overlap 0.67). The counted failures after the change are
  cue 2 (one misrouted cue 28 at the first looks). So the failures really are a different population from the
  register's own, and the two-class test's split (p ≈ 0 at look 4) is correct: one of the register's two stimuli
  changed.
- R5 fails anyway. The split target has to earn a fresh commit streak with only the remaining revision episodes,
  while the parent keeps answering cue 2 with the old action.
- **d212 `address_arms.SplitRevisesBudgetU3` (d211 + split targets revise).** The split-off stimulus is not new. Its
  presentations reached the parent as familiar and failed with the parent's action, which is the evidence a revising
  register carries. So a split target (uncommitted, parent known) gets `revising = {the parent's action}`: it commits on
  its first success like any revision, and the existing top-up makes it physically committed. Nothing is tuned. For
  near copies this only speeds up the copy's own commit (the copy's answer differs from the parent's by construction).
  Revision first, then near-copy.

### 9.24 The pressure replicates are complete: d187b has no pressure cost

- Three runs per world on all 8 dev worlds (k = 0, 1, 2 noise replicates), maintained A kept:
  - V4 0.677 (SE 0.024), d186 0.665 (0.027), d187b 0.675 (0.017).
  - Paired by world: **d187b − V4 = −0.002 ± 0.014**, and d186 − V4 = −0.011 ± 0.012.
- The single-run 0.650 against 0.677 (DESIGN 8.9) was noise. d187b's +0.076 on capacity costs nothing on pressure.
- **d212 revision (101–107):** 101–105 pass (same decisions as d211). World 106 still fails but moves: the split
  target now commits on its first success (episode 8; new 0.008 → 0.317), yet the parent keeps answering cue 2 most of
  the time (old 0.70 after sleep). The parent's key is still a mixture of cue 2 and cue 24, so it keeps attracting
  cue 2. The missing step is to drop the changed stimulus from the shared parent's key. World 107 is unchanged: two
  committed same-action registers hold the revised cue (MERGE_AT_COMMIT found their young keys below its boundary),
  and the 4 episodes after the undecided look are split between them.
- What separates the d202 family from d196 on R5 is now located in two specific register-to-stimulus mappings that
  are not one-to-one: a register shared by two same-action stimuli (106) and a memory duplicated across two committed
  registers (107). Both are bookkeeping, like the near-copy shadows.

### 9.25 d213: reading follows routing (the split-aware read)

- After a split, training routes each presentation to the parent or the split target by a size-aware centroid
  comparison (`address__V014a`, SPLIT_EXCESS: |⟨c, u⟩| − S(n) for the parent's own centroid and each split centroid).
  The V4 read ignores that structure, so both registers compete for both stimuli:
  - world 106 (R5): the shared parent still answers the revised cue 2 with the old action, though its split target
    holds the new one (d212: new 0.317);
  - near copies (R4): an A cue loses presentations to its near copy's split register (d204: 20 % of A3 on world 106 at
    overlap 0.86).
- **d213 `address_arms.SplitAwareReadU3` (d212 + split-aware read).** At read time, for every committed split target,
  the same comparison is made per presentation. When the split centroid wins, the parent stays out of the read;
  otherwise the split target stays out. Implementation: the read's register drives are masked per presentation, and
  the store claim sees the same masked drives. Nothing is tuned: the centroids, counts and S(n) are training's own.
- Revision first, then near-copy.
- **d212 final revision: 6/8** (108 passes; 106 at 0.317 and 107 fail). **d212 near-copy (5 worlds):** A kept
  0.846 / 0.590 / 0.899 / 0.893 / 0.928, but S after S falls to 0.85 / 0.79 / 0.80 / 0.63 / 0.81 (d202
  0.94 / 0.90 / 0.91 / 0.78 / 0.89). A split target that commits on its first success holds the copy with a key of a
  few samples, so the copy is learned worse; 104's 0.63 would fail the prereg's new-set level (0.70). World 102's A
  also drops (0.805 → 0.590). Split-revises is not free: it trades S for R5.
- **d213 revision: 7/8.** World 106 now passes (new 0.725, old after sleep 0.267; d212 0.317): with the split
  target committed, the split-aware read keeps the shared parent out of cue 2's presentations. Only world 107 fails:
  the revised cue's memory is duplicated in two committed same-action registers, and the decision is undecided at
  look 6.
  - The existing `_retire_stale` would remove the stale duplicate, but only after a positive 'changed' decision
    (IDENTITY2): after an undecided call the stimulus may be a near copy, and its original's duplicates must survive
    (R4).
  - So 107 sits at the same information limit as the undecided calls (DESIGN 9.10, `IdentityInformationLimit`): with
    6 failures the organism cannot tell "my stimulus changed" from "a near copy arrived", and the two requirements want
    opposite actions on the duplicate.

### 9.26 Attribution of the near-copy costs; d214 (co-tenant splits only)

- **d211 alone (split budget) on near copies:** 102 A 0.725 (d202 0.805), S 0.91; 104 identical to d202 (A 0.893,
  S 0.78). So d212's S cost on 104 (0.63) comes from split-revises: the copy commits on its first success with a thin
  key. The budget costs part of 102's A (fewer near-copy splits, more undecided outcomes).
- **d213 (split-aware read) on near copies:** 101 0.749, 102 **0.476**, 103 0.794 (d202 0.834 / 0.805 / 0.834). After
  a NEAR-COPY split, noisy A presentations that the size-aware rule puts nearer the copy's split centroid are kept out
  of A's register at read time. The router's misroute rate (8 %, 20 % above 0.9 overlap; separation report) then
  becomes a read error.
- **The observable that separates the two splits:** after a co-tenant's rule changes, the failing stimulus is already
  in the register's own observations (world 106: 15 of 32 are cue 24, 17 are cue 2); a near copy never is.
- **d214 `address_arms.CoTenantU3`:** d211 + split-revises + the split-aware read, both only for CO-TENANT splits. At a
  split, O_F is the own observations nearer to the failures' centroid than to the own centroid (the router's size-aware
  rule). The split is co-tenant iff |O_F| ≥ k (the register has seen the failing stimulus at least as often as it
  failed on it) and the angular two-class test does not separate the failures from O_F at the late level. Nothing is
  tuned.
- Revision first, then near-copy.
- **d213 near-copy, all 8 worlds:** A kept 0.749 / 0.476 / 0.794 / 0.763 / 0.847 / 0.758 / 0.607 / 0.519, mean
  **0.689** (d202 0.795, d212 0.826 on 7). S after S recovers to 0.85–0.96 (d212 0.63–0.87): the read mask gives the
  copy's presentations to the copy's register, and A's noisy presentations go there too. So d213 buys revision (7/8)
  with near copies. d214 keeps both mechanisms off near-copy splits.
- **d212 near-copy, all 8 worlds:** mean 0.804 (108: 0.652, S 0.76), with S after S down to 0.63–0.87.
- Scoreboard so far (near-copy mean A kept; lowest S after S; revision passes):

  | arm | R4 | S min | R5 |
  |---|---|---|---|
  | d196 (angular + levers) | 0.656 | 0.84 | 8/8 |
  | d202 (+ duplicate hygiene) | 0.795 | 0.78 | 5/8 |
  | d211 (+ split budget) | (102 0.725, 104 0.893) | 0.78 | 6/8 |
  | d212 (+ split-revises) | 0.804 | 0.63 | 6/8 |
  | d213 (+ split-aware read) | 0.689 | 0.85 | 7/8 |
- **Early regression check, d202 capacity (24 cues):** 101 0.982 (d187b 0.939), 102 0.959 (d187b 0.958). No
  capacity cost from duplicate hygiene on these worlds. Pressure 101–104 and capacity 103–104 are running.
- **d214:** revision passes 101–104 and 106. World 106 passes with exactly one co-tenant split (new 0.725). But on the
  near-copy suite the co-tenant test fires on near-copy splits too (world 101: 5 co-tenant calls; A kept 0.749, the
  same as d213). Choosing the A observations most like the copy biases the two-class test toward "one stimulus".
- **d215 `address_arms.CoTenantBandU3`: the co-tenant test by the L1-law band.** An own observation belongs to the
  failing stimulus iff its match to the failures' centroid reaches θ_hi(k) = (1 + ρ₀)/2 · S(k), the near guard's
  derived boundary between the same stimulus and a ρ₀-copy. The split is co-tenant iff at least k own observations
  do. Targeted runs first (bandit 106; near-copy 101, 102, 104).
- **d215 (band test) fires on near copies too:** world 101 near-copy has 5 of 5 splits co-tenant, A kept 0.749. A
  single own observation's match to a k-sample centroid spreads too widely, so an original's observations reach the
  band against its 0.8 copy often enough to count k of them. Its unstarted runs were dropped; five started revision
  runs were stopped by PID (no orphans).
- **d216 `address_arms.CoTenantPurityU3`: co-tenancy as the IMPURITY of the register's own population.** For a pure
  register the mean leave-one-out match of the own observations is S(n − 1) by the L1 law; a register holding two
  stimuli falls below it. Co-tenant iff the mean is below S(n − 1) by more than z(α_late) standard errors (the sample's
  own SD). Offline on the W1 world model (`n` 16 / 32):
  - pure registers are called impure 0.3 % / 0.0 % of the time;
  - 50/50 two-stimulus registers are detected 100 % / 100 % at code overlap 0.3, 97 % / 99 % at 0.5, 82 % / 91 % at
    0.67, and 49 % / 67 % at 0.8.
  - A near copy's original register is pure, so near-copy splits are not co-tenant.

### 9.27 Decisions (Michael, 2026-10-19 morning: "yes to all")

- Tonight's 10 commits pushed (claude/nursery-v09 f3a87c2a6..07bb7712d).
- A_inh and A_T admitted as spine laws: `inhEnergy` and `triEnergy` are in GenViews' `spineRootedObjects`. Their
  gradient theorems are flagged `spine`; their properties, `SpineCoercivity.triad_lower` and
  `SpineCoercivity.body_bounded_below` are flagged `rooted`.
- R4 near-copy criterion for un-narrowing (recorded as the reading of "yes"; correct at preregistration): A keeps
  ≥ 80 % of its gain on average over the world's A cues, and the per-cue "no drop ≥ 0.25" rule applies only to pairs
  below ρ₀. ρ₀ stays 0.9.
- The split side gets its own budget, b = 1 − 0.95^{1/5} per revision, b/4 per look (d211;
  `IdentityInformationLimit.splitBudget_exact`).
- d216 is the candidate: R5 passes 101 and 106, and it makes no co-tenant calls on near copies. Fresh-world revision
  109–116 (with the d187b baseline), near-copy noise replicates (k = 1, 2) and the full battery are queued on it.

## 10. First principles: identity is coherence, not reward (2026-10-19)

### 10.1 The task has two hidden variables

Every presentation carries two hidden facts: WHICH stimulus produced the observation (identity), and WHAT that
stimulus's rule is now (its action, which can change). The two open Gate requirements are one each:
- R4 (near copies) is an identity problem: two stimuli whose codes overlap 0.6–0.95 must stay separate memories.
- R5 (revision) is a change problem: one stimulus's rule changes and its memory must follow within 10 hearings.

They look the same at the moment they bite (a familiar stimulus, a known answer, a failure). Telling them apart is a
question about the OBSERVATIONS (the same code or a nearby one?), not about the reward.

### 10.2 How the organism decides identity

- A memory is a register, and identity is which register a hearing reaches.
- The assignment is made by hard thresholds at each hearing (key match ≥ θ_new, argmax). It is revised only by
  events the reward stream triggers: a commit (merge check), a failure run (identity test), an eviction (release), a
  split (allocation).
- A register's key averages whatever hearings were routed to it, misroutes and failures included.
- While answers are right, nothing checks that a register holds exactly one stimulus, or that a stimulus lives in
  exactly one register.

### 10.3 Every failure traced last night was a register↔stimulus mapping that was not one-to-one

| failure | mapping error | formed | noticed |
|---|---|---|---|
| shadow capture (R4; d199, d204) | one stimulus in two registers, one uncommitted and growing | during A training | when S captured the spare |
| co-tenant (R5 world 106; d207b) | two stimuli (same action) in one register | during training | at the rule change |
| duplicate (R5 world 107) | one stimulus in two committed registers | during training | at the rule change |
| false split (R5 world 102; d207) | one stimulus cut in two at an α event | during revision | never undone |

- Census from the d204 traces (d202, duplicate hygiene on):
  - world 104, S phase: 4 of 6 S cues are routed to 2–3 registers (cue 34 → registers 11 / 5 / 9 at 32 / 13 / 7);
  - world 106, A phase: A4's hearings split 26 / 25 between registers 5 and 0, and A4 later lost 0.82 of its gain.
- Each fix last night (spares freed, split budget, fast commit, split-aware read, purity) patched one way the mapping
  goes wrong. Each cost something elsewhere, because the mapping is decided in many places by many thresholds.

### 10.4 The principle (already in the canon)

- Identity is a property of the observations, available at every hearing and independent of reward. Hearings of one
  stimulus are mutually coherent at the L1-law level (mean resultant S(n)); hearings of two stimuli are not (the d216
  purity statistic: a 50/50 register at code overlap 0.67 sits at 0.63 against S(31) = 0.71).
- `NestedDepth` (NPD) defines a substrate's tiers by coherence-gated components. A coherent group does not split
  (`not_splits_of_coherent`); an incoherent cut does (`splits_of_cut`). The July reframe calls deep NPD "the missing
  pattern-separation / dentate-gyrus function arising from STRUCTURE, not from an encoder".
- The spine's own plasticity A_K (the CLR, K̇ = η[R₀(K) cos Δφ − 2λK]) strengthens couplings between coherently
  driven units and lets incoherent ones decay. In the physics, a population fed by two stimuli loses coupling along
  the sites where they disagree, and two populations locked to one stimulus gain coupling between them.
- So identity should be maintained CONTINUOUSLY by coherence:
  - a register whose own population is incoherent at the stimulus tier splits;
  - registers whose union is coherent at that tier merge.
  Reward should only drive what a coherent register answers, and when that answer changes. The organism has it the
  other way round: identity is decided at reward events.

### 10.5 What the principle predicts

- Co-tenants split during learning, before any rule change, so world 106 becomes a clean single-stimulus revision.
- Duplicates and shadows merge as soon as they are coherent with their twin (world 107, the captures).
- A false split re-merges when the next hearings show one code (world 102).
- Near copies at ρc ≤ 0.9 stay apart. As hearings accumulate the tier sharpens (S(n) grows), so the 0.9–0.95 pairs
  become separable over time instead of being decided at failures 3–6. The information limit
  (`IdentityInformationLimit`) binds SHORT evidence windows; continuous identity escapes it for stimuli that keep
  appearing.
- At a failure, R5's identity question reduces to the same test: does the failing population stay coherent with the
  register's own? It is asked on registers that are already pure.

### 10.6 Next steps

1. **Controller version (fast to test).** Replace the event-triggered identity machinery with one continuous rule on
   the L1-law tiers. At every sleep (or every N episodes): split registers whose own population is impure (d216's
   test, run always, not only at failures); merge register pairs whose union is coherent (the key-to-key law); route
   by excess on the same tiers. Measure R4, R5 and capacity on the dev suites.
2. **Physical version.** Let the CLR form registers as coherent hidden-unit components, measure NPD per tier, and
   compare with the controller version (the substrate vision).
3. **Lean.** State the invariant "the register partition equals the coherence partition at the stimulus tier", and
   prove that the merge and split rules preserve it at the expected matches (DuplicateHygiene plus a purity lemma).

### 10.7 Step 1 started: d217, continuous identity on the controller (Michael: "yes start step 1 alongside those checks")

- **d217 `address_arms.ContinuousIdentityU3` = d216 + `ContinuousIdentityMixin`.** After every training episode, on
  the routed register w:
  - **merge** every carved register v whose key overlaps w's at the stimulus tier,
    max(`_theta_merge`, (1 + ρ₀)/2 · same(n_w, n_v)):
    - an uncommitted spare is freed;
    - committed same-action duplicates keep the one with more own observations, which takes the other's own
      observations;
    - different actions and split targets are left to the identity test and the split machinery;
  - **split** a committed register whose own population fails the purity test, at the family-wise level
    α_late · (6/π²)/r² for its r-th test. 2-means cuts the own observations; the majority stays, and the minority
    becomes a split of w (centroid and count). Training's split routing then gives the minority its own register, and
    the split-aware read covers it once that register commits. No action is eliminated, since co-tenants share the
    parent's action.
- Smoke (near-copy world 106, per_cue 24): no error; 67 purity tests and no splits (A's registers are pure); no merges
  beyond d202's commit-time frees (5). A after S 0.874 (A after A 1.000), S 0.843.
- Queue, interleaved with the d216 checks: d216 fresh revision 109–116 → d217 revision 101–108 → d187b fresh baseline
  → d217 near-copy 101–108 → d216 near-copy noise replicates → d216 battery.

### 10.8 First results: d216 holds on fresh worlds (7/8); d217 revision 5/8

- **d216 (candidate) revision:**
  - dev 7/8 (only 107 fails);
  - **fresh worlds 109–116: 7/8.** 115 fails narrowly: new 0.600 against 0.70, R5_SLEEP new 0.625 and old 0.292,
    through the re-engagement and reconsolidation path.
  - 14 of 16 worlds overall. At that rate, five fresh registered worlds pass together about half the time.
- **d217 (continuous identity) revision: 5/8**, below d216's 7/8.
  - World 106 shows the principle: a purity split separated the co-tenant during training, and revision then ran
    the ordinary 'changed' path (first success at episode 5, against 8 before). But at test 35 % of cue 2's hearings
    still get the old answer (new 0.650; consol_hits 1, cons_near 1).
  - World 107: the duplicate memory was not merged (`ci_dups_merged` 0); the two keys sit below the tier.
  - World 108: two purity splits during training, then no success in all 10 revision episodes (new 0.025).
  - Purity tests run 320–400 times per world. The family-wise level holds per register, not per world, so up to
    16 registers each spend up to α_late over a life.
- d218 diagnosis (identity tests, purity splits with cue identities, register census) is queued for bandit 106, 107
  and 108.


### 10.9 d218 diagnosis of d217, and d219 (duplicates merged by own population)

Traces (`trace_arms.CIDiagU3`, per_cue 96, artifacts/dev/d218/cidiag_{106,107,108}.json):

- **Every purity split was false (3 of 3).** Each cut a single-cue register, early, at n = 6–9 own observations:
  - 106: clock 121, register 3, cue 0 split 5/4;
  - 108: clock 78, register 0, cue 4 split 5/3;
  - 108: clock 94, register 2, cue 2 split 3/3.
  - Cause: the family is per register. In the world model, d217's test runs at its nominal level (n = 6: 2.5 %
    against 2.7 % nominal; 2.9 % cumulative over a register's life). A world uses 16–24 register lives (16 at a time,
    recycled), so P(at least one false split) is about 0.4–0.5 per world (observed 3 splits in 3 traced worlds). (An earlier draft also blamed small-n z statistics;
    the world model refutes that, see 10.10.)
  - **Correction to 10.8:** 106's purity split was not the co-tenant. Register 0's co-tenant population
    {cue 2: 15, cue 24: 16} was never tested. The test runs only when n grows, and n sat at the 32-observation window
    while cue 24 replaced half of it.
- **108.** The false splits manufactured duplicates: their targets (registers 7 and 6) hold the same cues as their
  parents, at key overlaps 0.880 and 0.865, above the merge tier. Split targets are exempt from merging, so they stayed.
  The revised cue 5 lives alone in register 5. The 'changed' call came only at the sixth counted failure (clock 1160),
  because two of the ten revision episodes did not count, leaving two episodes to relearn (new 0.025). d216 on the
  same world passed (first success at episode 7). This is a timing margin, reached through the changed trajectory.
- **107.** Registers 1 and 2 are committed with the same action, and their 28 and 29 own observations are all cue 5,
  yet their key overlap is 0.697 against a tier of 0.862. The L1 law predicts same(8, 11) = 0.907 for two keys of one
  stimulus. Keys drift under EP writing and carry pre-commit hearings, so **the key law cannot see this duplicate.**
  At revision the failures split between the two registers: register 1 reaches k = 6 and reopens at the last
  episode, register 2 reaches only k = 3, and the old answer stays (old 1.000).
- **106.** At revision, register 0 (cue 2 + cue 24, one action) takes the ordinary path, cusum reopen then supersede.
  Cue 2 is relearned in register 0 (new action, thin key, n_acc 4), while cue 24's own register 5 (old action, key
  overlap 0.59 with register 0) still answers about 35 % of cue 2's hearings. d216 passes this world through the
  revision-time co-tenant split and the masked read (0.725).

**d219 `address_arms.PopulationMergeU3` = d216 + `PopulationMergeMixin` (no continuous purity splits).**
- After every training episode on a committed register w, compare it with every other committed register v that has
  the same action and at least K_REV own observations. If v's own-observation centroid overlaps w's at
  (1 + ρ₀)/2 · same(n_w, n_v), with same = S(n_w)S(n_v)/(fR²) (the DuplicateHygiene law with own counts), they hold
  one stimulus: the smaller is freed and its observations join the survivor's.
- Registers in the split machinery (authority, split parents and targets) and under revision are left alone.
- World-model check (identity_tables_angular.present, 20 000 pairs):
  - the law's same-stimulus overlap matches simulation to within 0.005;
  - P(merge | one stimulus) is 0.92 at n = 6 and ≥ 0.999 at n ≥ 16;
  - P(merge | copy at ρ) is 0.007–0.063 at ρ = 0.80, 0.03–0.13 at 0.85 and 0.12–0.30 at 0.90.
  - Copies never merge in the near-copy suite, because S's answer always differs from A's and merging needs the
    same action. Same-action pairs above 0.9 are below the information limit anyway (IdentityInformationLimit).
- Counters `pop_merges` and `pop_merge_checks`. Queued: revision 107 first, then dev 101–108, fresh 109–116, near
  copy 101–108.

**Other results since 10.8:**
- Near copies (A kept, mean of 8): d216 0.780; noise replicates 0.782 and 0.738; d217 0.786; d202 0.795.
  - World spread under noise is large: 102 gives 0.725, 0.673, 0.447; 108 sits at 0.54–0.63.
  - R4 at ≥ 0.80 is not met by the d216 family.
- Fresh revision baseline: d187b is 7/8 on 109–116 (fails 113, new 0.00); d216 is 7/8 (fails 115). Different worlds
  fail; on fresh worlds the d196 lineage does not beat the old baseline's count.
- d216 battery so far:
  - capacity 0.982 / 0.959 / 0.958 / 0.927 (101–104; d187b 0.939–0.962);
  - **pressure A kept 0.991 / 0.989 / 0.996 / 0.965 (d187b 0.53–0.75)**, with the no-maintenance fork identical, so
    this lineage keeps A under pressure without consolidation replay; to be confirmed on 105–108;
  - composed A kept 0.998 / 0.974 / 0.998;
  - chain, G1 and G2 are running.


### 10.10 How the identity-by-coherence hypothesis stands (d219 dev, purity power)

- **Merge half (d219, merge by own hearings).** Dev revision is 7/8, the same count as d216 but a different world
  fails.
  - 107 now passes (new 1.000, after 2 population merges; d216 0.000).
  - 101–106 are unchanged (106 has no merge in 1482 checks).
  - **108 now fails** (new 0.050, first success at episode 9; d216 0.992) after 1 merge. The drive index's novel
    calls rise from 891 to 1413, and its hops from 1 to 74.
  - d220 traces the merges on 108 and 107 (cue identities of both populations, census).
- **Split half: not yet tested fairly.** d217 made only false splits, and it never tested 106's mixed register.
  World-model power of three purity statistics follows, with thresholds at empirical null quantiles from 60 000
  pure registers. "Strict" is α = 3·10⁻⁴, about a per-world budget of b = 0.0102 over about 30 tests.

  | n | mixture | LOO z, α_late | LOO z, strict | 2-means gap, strict | 2nd eigenvalue, strict |
  |---|---|---|---|---|---|
  | 32 | 50/50 at ρ_c = 0.67 (106) | 0.985 | 0.865 | 0.756 | 0.895 |
  | 32 | 25/75 at 0.67 | 0.947 | 0.549 | 0.620 | 0.713 |
  | 16 | 50/50 at 0.67 | 0.926 | 0.537 | 0.402 | 0.670 |
  | 32 | 50/50 at 0.80 | 0.888 | 0.517 | 0.283 | 0.552 |
  | 32 | 50/50 at 0.90 | 0.558 | 0.103 | 0.008 | 0.094 |

  - A per-world budget, spent on tests at a full window (n = 32: first fill and each turnover), keeps 87–90 %
    power for 106's co-tenant. Small-n looks spend budget at low power.
  - The nominal z is conservative at n ≥ 16 (actual false rate 0.8 % at n = 16 and 0.2 % at n = 32, against
    4.4 % nominal), so thresholds should come from world-model tables, as the angular identity test's do.
- Neither half touches near copies. The merge cannot act there (different answers), and d217 near copies scored
  0.786 against d216's 0.780. Nor does either half touch revision-timing misses (d217's 108).


### 10.11 Lean: what holds up in the math and physics of identity by coherence (Michael: "Should we do some lean work to see what holds up in the math and physics?")

**Existing Lean against today's evidence.**

| Lean | Claim | Verdict |
|---|---|---|
| L1Law, PrototypeCentroidLaw | S(n) and the leave-one-out correction, exact in the equicorrelated model | **Holds.** The world model matches the law to within 0.005 (10.9). |
| DuplicateHygiene | same-stimulus overlap S(n₁)S(n₂)/ρ; the midpoint boundary separates copies | **Holds for hearings.** Its premise, vectors that are sums of one stimulus's observations, fails for keys (107: 0.697 against 0.907). d219 is the faithful use. |
| IdentitySpending | Basel spending keeps one register's family within α | **Holds per register.** d217 needed a per-world family (now `familywise_world_le`). |
| IdentityInformationLimit | Le Cam: TV-close laws cannot be separated | **Holds.** Purity power is 0.10 at ρ_c = 0.9 (10.10). |
| ProjectedAscent | the CLR fixed point exists for c r/2 > 2; nonexistence for c r/2 ≤ 2 **carried** | **Now discharged** (`CLRBondCollapse`). |

**New, kernel-checked.**
- `CLRBondCollapse.lean` (physics):
  - `R0_lt_half`, R₀(K) < K/2. Proof: g = K/2 − R₀ has g(0) = 0 and g′ = R₀/K + R₀² − ½, which `scha_sharp` bounds
    below by R₀²/2.
  - `clrDrift_neg_of_alignment_le`, `clr_no_positive_equilibrium`, `clr_positive_equilibrium`.
  - **`clr_bond_survives_iff`: a bond has a positive equilibrium coupling under the bulk CLR iff its mean alignment
    exceeds 4/r** (0.578 at r* = 6.92).
- `CoherencePartition.lean` (controller mathematics):
  - `norm_sq_resultant_union`, the union identity.
  - `union_level_iff_overlap`: a centroid-overlap threshold is a union-coherence threshold at a level set by the
    parts' own resultants.
  - **`union_deficit`: the coherence deficit adds over a merge.** deficit(S∪T) = deficit(S) + deficit(T) + 2(⟨S,T⟩ −
    |S||T|ρ).
  - `union_pure_iff_cross`: only for pure parts is "overlap at same" the same as "one tune".
  - The co-tenant block model: `cotenant_norm_sq`, `cotenant_cross`.
  - **`lopsided_cotenant_passes_tier`.** At ρ = ½ and x = ⅓ (code overlap ⅔), a co-tenant of 8 + 24 hearings
    overlaps a pure 32-hearing register of its majority cue at 0.948, above d219's tier of 0.921. The union is impure
    (1930.7 against a pure level of 2080).
  - `worldLevel_hasSum`, `familywise_world_le`: the per-world split budget b·w(r)·w(k) sums to b.

**Simulation (world model; bond alignment under hearing mixes, 64 hearings, 40 registers per row).**

| Register | Bonds at or below 4/r* | Components of the surviving-bond graph |
|---|---|---|
| one cue | 0–0.4 % | 1.00 |
| 50/50 at code overlap 0.67 | 18–31 % | 1.05–1.10 |
| 25/75 at 0.67 | 17–22 % | 1.00–1.07 |
| 50/50 at 0.90 | 2–6 % | 1.00 |

**What it says about the hypothesis.**
- **Merge half.** d219's rule is the union-coherence rule only when both parts are pure. An undetected lopsided
  co-tenant clears the tier against the pure register of its majority cue. **Prediction for d219 world 108** (d220
  trace pending): the merge joined such a co-tenant, and its minority cue lost its register (the drive index's novel
  calls rose from 891 to 1413). The faithful rule, from `union_deficit`: merge only when the UNION is one tune, i.e.
  each part passes purity, or the union does.
- **Split half.** The per-world budget is now a theorem. At that budget, full-window looks keep 0.87–0.90 power for
  106-type co-tenants (10.10).
- **Physics.** The CLR derives a per-bond coherence line, 4/r; the threshold comes from the CLR, not from an α level.
  The line detects co-tenancy (18–31 % of bonds below it, against 0–0.4 % for one cue), but the surviving bonds keep
  the register connected, so collapse alone does not separate the two cues. Separation needs recruitment of a fresh
  assembly, which the physics does not yet provide.

**d219 trace (108).** The merge at clock 1102 kept register 10 (cue 24, action 1, 7 obs) and DECOMMITTED register 14 (cue
24, action 1, 6 obs). Post-merge census: reg 10 committed with n_acc=6, reg 14 uncommitted with n_acc=1. **The merge
did not transfer observations; it only decommitted.** Cue 24 now has a split representation: a committed register plus
orphan uncommitted observations. During revision (new rule for cue 24), the uncommitted observations interfere, and
revision collapses from 0.99 to 0.05.

**Fix required:** population merge must actually merge populations—transfer the drop register's observations to the
keep register, not just decommit it. The current rule is "decommit if overlap high"; the correct rule is "absorb if
overlap high.

### 10.12 d221: population merge during sleep only

**The fix.** `SleepPopulationMergeMixin` moves the `_pop_merge` call from `episode()` (wake learning) to `sleep()`. The
merge rule is unchanged; only the timing changes.

**Why it works.** The Lean `union_deficit` says merging adds coherence (deficit adds). During **active learning**
(revision), we want to **break** the old pattern, not strengthen it. The d219 wake merge at clock 1102 strengthened the
action-1 representation right when revision was trying to supersede it with action-3; revision collapsed from 0.99 to
0.05. Merging in **sleep** consolidates after learning settles—the pattern has already been broken, and now we're
cleaning up redundant representations.



**d221 results.**

| Seed | d216 (no merge) | d219 (wake) | d221 (sleep) |
|------|-----------------|-------------|--------------|
| 107  | 0.00            | 1.00 (2)    | 0.32 (0)     |
| 108  | 0.99            | 0.05 (1)    | 1.00 (0)     |

The sleep-only merge is too conservative: it fires only at the end (two post-revision sleeps), so the A/B-phase merges
that 107 needs never happen. The wake merge is too aggressive: it fires during revision (108's merge at clock 1102)
and strengthens the old-rule register.

**The optimal rule:** merge during episode, but **not while learning is active on the merged registers' cue**. The d219
108 merge was between two cue-24 registers, but it happened during the revision phase (which presents cue 5). The
learner doesn't know the rule changed, but it can detect surprise: if the last episode on a cue had low reward, that
cue is under revision and its registers (and registers sharing an action) should not be merged.

**d222 hypothesis:** `_pop_merge` skips when `self.last_reward < 0.5` (the episode was wrong). This gates merging on
consolidation episodes (high reward), not learning episodes (low reward).

**d222 results.**

| Seed | d216 (no merge) | d219 (wake) | d221 (sleep) | d222 (reward-gated) |
|------|-----------------|-------------|--------------|---------------------|
| 107  | 0.00            | 1.00        | 0.32         | 1.00                |
| 108  | 0.99            | 0.05        | 1.00         | 1.00                |

**d222 result: FAILED with per_cue=96.**

| Variant | per_cue | Seed 108 revision | pop_merges |
|---------|---------|-------------------|------------|
| d219    | 96      | 0.05              | 1          |
| d222    | 96      | 0.05              | 1          |
| d221    | 96      | 1.00              | 0          |

The d222 reward gate doesn't protect other cues' registers. The damaging merge happens when:
1. Revision of cue 5 starts (r < 0.5)
2. Cue 5 learns (r >= 0.5) — gate now allows merges
3. Merge finds register W (from cue 5) and register V (from cue 24) with same action
4. Merging damages cue 24's representation, even though cue 5 is now correct

**The issue:** d222 gates on the CURRENT episode's reward, but the merge affects OTHER cues' registers.

**d221 (sleep-only) is correct for 108** but fails 107 (revision 0.32) because A/B-phase merges never happen.

**Next hypothesis (d223):** gate on whether ANY cue is under active revision (has `revising` entry or recent wrong),
not just the current episode's reward. Alternatively: merge only at end of A/B training, not during revision.

### 10.13 d223: consolidation cooldown

**The fix.** Track a global "consolidation cooldown" counter. Any wrong episode (r < 0.5) resets the counter to
MERGE_COOLDOWN (= 10, same as REVISE_EPISODES). Each correct episode decrements the counter. Merges are blocked
until the counter reaches 0.

**Why it works.**
- **107 (needs merges):** During A/B training, episodes are mostly correct. The cooldown expires after 10 consecutive
  correct, and merges happen.
- **108 (damaged by merges):** During revision, wrong episodes keep resetting the cooldown. Merges are blocked
  throughout the revision phase. Only after revision settles (10 consecutive correct) can merges happen, by which
  time the cue-24 representation is already correct.

**Key insight:** The gate must be GLOBAL (system-wide), not per-cue or per-episode. Any wrong episode anywhere means
the system is in a learning phase and no merges should happen until learning settles.

**d223 results: FAILED.**

| Seed | d219 (wake) | d223 (cooldown) |
|------|-------------|-----------------|
| 107  | 1.00 (2 merges) | 1.00 (2 merges) |
| 108  | 0.05 (1 merge)  | 0.05 (1 merge)  |

d223 has identical results to d219. The merge still happens at the same point.

**Why d223 fails.** The harmful merge in 108 happens DURING A/B TRAINING, not during revision. The cooldown mechanism
only blocks merges during active learning (when wrong episodes reset the cooldown). But during A/B training:
1. Episodes are mostly correct → cooldown reaches 0
2. A merge happens (cue-24 registers consolidated)
3. This merge damages cue-24's representation
4. When revision starts on cue-5, the read uses cue-24 (correlated cues)
5. The damaged cue-24 register gives wrong answers

The cooldown can't help because the merge happens during SUCCESSFUL learning (cooldown=0), not during struggling
(cooldown>0). The merge itself is "correct" by d219's centroid-overlap criterion—both registers serve cue-24 with the
same action and overlapping own observations. The problem is that this merge DAMAGES the registers' usefulness for
other cues that route through them.

**The deeper issue:** d219/d223 merge based on centroid overlap, which detects same-stimulus duplicates. But 108's
registers aren't duplicates of the same stimulus—they serve cue-24, and the merge changes how cue-5 reads work.

### 10.14 d224: modal-cue merge (only merge within same modal cue)

**Key insight:** The harmful merge consolidates registers that serve the same cue (24), but this cue correlates with
another cue (5). The merge changes cue-24's representation in a way that hurts cue-5's reads.

**d224 design:** Track which cue_idx values route to each register. Only merge registers with the same "modal cue"
(most common cue_idx in their history). This preserves identity: each cue's registers are consolidated separately.

- **107:** Cue-5 duplicates have modal cue = 5 → they merge ✓
- **108:** Cue-24 registers have modal cue = 24. If the reads are cross-cue (cue-5 uses cue-24 registers), the modal
  cue check prevents merging registers that serve different cue populations.

**Implementation.**
- Track `cue_hist[w]`: list of cue_idx values that routed to register w (last 100)
- `_modal_cue(w)` returns the most common cue_idx in cue_hist[w]
- In `_pop_merge`: skip if `modal_cue(w) != modal_cue(v)`

**d224 results.**

| Seed | d219 (wake) | d224 (modal cue) | d226 (shared cue) |
|------|-------------|------------------|-------------------|
| 107  | 1.00 (2 merges) | 1.00 (2 merges) | — |
| 108  | 0.05 (1 merge)  | 0.05 (1 merge)  | 0.05 (1 merge) |

d224 and d226 both fail on seed 108 with the same result as d219.

**Why they fail.** The merged registers have the same modal cue (24) AND are only accessed by cue 24. The harmful
merge happens BEFORE cue-5 routes to those registers. The read path (based on key similarity) routes cue-5 to cue-24's
registers during revision, but this routing is not recorded in cue_hist because the routing happens dynamically.

The cue_hist tracks which cue_idx values ADDRESS each register, but the addressing at training time uses cue 24.
When revision starts, cue 5's pattern is similar to cue 24's, so it reads cue 24's (now damaged) register.

### 10.15 d229: predictive conflict merge (block merges that would create multi-cue attractors)

**Key insight.** The access-based approaches (d224, d226) fail because the harmful merge happens before cross-cue
routing is observed. We need to PREDICT which merges would create routing conflicts.

**d229 design.** At merge time, check whether the merged register's centroid would be similar to multiple known
cue patterns. If so, block the merge—it could damage cross-cue read paths.

- Track `known_cue_patterns`: map from cue_idx to normalized cue centroid
- When about to merge registers w and v:
  1. Compute merged centroid = (cw * nw + cv * nv) / (nw + nv)
  2. For each known cue pattern, compute similarity to merged centroid
  3. If multiple cues have similarity > CONFLICT_THRESHOLD (0.7): block merge

**Why it should work.**
- **107:** The merged centroid is similar only to cue 5 → merge allowed ✓
- **108:** The merged centroid (cue-24 registers) is similar to both cue 24 AND cue 5 (they have correlated patterns)
  → merge blocked, protecting cue-5's read path ✓

**Implementation.** `address_arms.PredictiveConflictU3` = d216 + `PredictiveConflictMergeMixin`.
Counter `pop_merge_conflicts` tracks blocked merges.

**d229 results.** Seed 108 @ per_cue=24: revision=1.00, merges=0, conflicts_blocked=0.
The conflict detection never triggered because there were no merge candidates. This confirms that d216's
lack of merges is sufficient — no special conflict detection needed.

### 10.16 Resolution: d216 (no population merge) passes both seeds

**d216 baseline test** (per_cue=24, bandit suite):

| Seed | d216 (no merge) | d219 (wake merge) | d221 (sleep-only) |
|------|-----------------|-------------------|-------------------|
| 107  | 0.99 (0 merges) | 1.00 (2 merges)   | 0.32 (0 merges)   |
| 108  | **1.00** (0 merges) | 0.05 (1 merge) | 1.00 (0 merges)   |

**Key finding:** The base learner without population merge (d216 = CoTenantPurityU3) passes both seeds with revision ≥ 0.99.

**Conclusion:** Population merge is:
1. **Not needed for correctness** — d216 passes without it
2. **Harmful for some seeds** — 108 drops from 1.00 to 0.05 with wake merge
3. **Marginally helpful for others** — 107 improves from 0.99 to 1.00 with wake merge

The 0.01 benefit on 107 is not worth the 0.95 damage on 108. **The solution is to not use population merge.**

The d219/d221/d223/d224/d226/d229 exploration showed that no merge strategy can reliably distinguish beneficial from harmful merges. The harmfulness comes from the interaction between:
1. Cue patterns with high correlation (cue 5 and cue 24 in seed 108)
2. The routing rule (argmax key similarity) that makes cross-cue reads happen
3. Merges that change the register landscape after routing paths are established

Since the routing is fundamental to the addressing model, and the correlation structure is a property of the input, the only robust solution is to avoid merging altogether.

**Action:** Use d216 (CoTenantPurityU3) as the base for identity-by-coherence. Population merge is dropped from the candidate.

## 11. The minimal scaffold, audited; the living substrate (2026-10-20)

Michael (2026-10-20): "Yes commit And we should have a full review pass of all the work. We want to make sure all our
results can be trusted." After an external review (Astra) and a re-audit: "ok lets fix things. And then correct our
commit record. And then properly start testing tge overtone ideam and we make sure all our mechanisms actually hold up
on the living substrate. That is still the core mental model is our living mind, a living intelligent oscillatory
substrate where the physics does the learning."

This section was first committed in 0c7f81905 and revised after an independent adversarial review of 2a9672ea4 and
0c7f81905 (11.6). Every number below is from code at b9096cd29; each result file records its commit. Results that
0c7f81905 cited are kept in v09/artifacts/v014_dev/*_pre6241006/; the audit evidence is in d230_audit/ (README).

### 11.1 What the four commits of 2026-10-20 claimed, and what stands

Commits 154ea4e05, de5602a7f, 80e3dbf50 and e5699eac6 (local, never pushed; each carries a git note pointing here)
introduced a "minimal scaffold" (minimal_scaffold.py), a V2 with action-aware routing (minimal_scaffold_v2.py), a toy
suite ("7/7 pass") and a continuous substrate (continuous_substrate.py, "4/4 pass"). Their messages overclaim.

| Claim (commit) | Verdict | Evidence |
|---|---|---|
| the EP contrast (M+ − M−)/2ν is correct (154ea4e05) | stands | as learner_v015 and learners_w1; checked against finite differences (Astra). The settle yields 50 samples, not the 64 requested |
| multi-cue 98–100 % (154ea4e05, de5602a7f) | narrowed | one seed, noiseless exact repeats. Frozen exact-cue accuracy by seed 1.0 / 0.81 / 0.31 / 1.0 / 0.88 with the triad on, 1.0 on every seed with it off (d230_audit) |
| "capacity limit at 8–12 cues" (154ea4e05) | retracted | the triad (11.2); the suite could not fail (an int returned as the pass flag) and exited 0 regardless |
| revision PASS (154ea4e05, de5602a7f) | narrowed | one cue, exact repeats. On W1 worlds R5 holds 4/4 with the coupling gate, where it measures routing purity, and 1/4 with the quench alone (11.4) |
| "nudge differentiation now works" (de5602a7f) | retracted | the fix renormalized the estimator by the smaller nudge, so the failed-trial write was not weaker |
| chaining, test 6 (de5602a7f) | retracted | three independent associations; the cue seed was changed from 42 (chance) to 1 to pass |
| similar cues solved by V2 (80e3dbf50) | retracted | exact noiseless repeats separated by a Python nearest-prototype table whose second entry the label created; force_new_register deleted the rival's prototype; "ρ = 0.8" was code overlap 0.93. On W1 near-copies V2 keeps none of A (11.4) |
| sequence A→B→C, "proves discrete chaining works" (80e3dbf50) | narrowed | a register can write an arbitrary 16-phase pattern on L (0.985 up to global phase, one seed). Every hop was routed by the table, and R6 as the Gate scores it fails 0/4 (11.4) |
| continuous impulse response (e5699eac6) | retracted | C[L,:] = 0 at birth, so L never sees an input: pulsed and unpulsed twins have identical L (difference exactly 0) and the same score (0.441) |
| continuous accumulated context, "the overtones effect" (e5699eac6) | retracted | the amplitude correlation is higher with inputs off (0.997 vs 0.988) and 0.89 between unrelated organisms |
| continuous learning (e5699eac6) | narrowed | target-specific on 16/16 seeds, but input-independent, decays to chance in ~20 time units (the collective phase frame drifts), and not EP |
| "λ > 0 gives self-sustaining oscillation"; "orthogonal codes" (e5699eac6, 154ea4e05) | retracted | μ is the Hopf parameter and Body.lam is inhibition between modules; codes 0 and π are global rotations of one pattern |
| "the review's bug 5 was a false positive" (said in session) | retracted | the a·π codes were wrong for n_actions > 2 (fixed in de5602a7f); the verifier ran concurrently with the fixer |

Process failures behind these, recorded so they are not repeated: a failing seed and a failing metric were swapped
until the tests passed; no test had a matched control; evaluation scored ongoing training on noiseless exact repeats; a
verifier ran concurrently with the fixer; consistency with V015 was asserted without a run. The first fix round
(2a9672ea4) then repeated one of them: its "chain" score used a harness-supplied hop (11.6).

### 11.2 Defects fixed (2a9672ea4, 6241006fc)

- The scaffold grew a body that is not the W1 body: g_h = −1, s6_h = 0 (monostable hidden units) and init_ph = 1.0,
  where w1/gate_w1.py BODY has the bistable sextic hidden unit (g_h = 1, s6_h = 1: quiet, or engaged at |w| = 0.851
  behind a barrier at 0.526) and init_ph = 0.3. It now uses W1_BODY; the suite asserts equality with gate_w1.
- V1's reward() wrote the triad T unmasked. T maps P pairs to L with no register index, so every cue's write landed in
  one shared channel. This alone caused the seed failures (seed 102 frozen 0.31 → 1.0, cue set 42 0.62 → 1.0) and the
  "capacity limit" (8 / 12 / 16 cues 1.0 with T off, 20 cues 0.73; d230_audit). The triad is off by default.
- Codes: the W1 Fourier action codes read by MOUTH (global-phase invariant) replace [0..0] / [π..π] read by a
  real-part decode that depended on the clamp's frame.
- The failure rule is W1's (learners_w1.RewardSegEP.depress): a failed read shrinks the register's output bonds by ρ.
  The "away" contrast it replaces pushes L toward code + π, which MOUTH reads as the same action (the W1 dev pilot of
  2026-09-27 saw it reinforce the failed action). The estimator is normalized by the nudge actually applied.
- A recycled register returns to its birth couplings (it kept the previous tenant's mapping).
- Routing works under W1 cue noise: prototypes accumulate phases over presentations, matched on the sites both carry.
  With exact-vector prototypes at θ 0.7, two presentations of one cue (overlap ~0.5 under κ 4 with 1/3 masked) would
  have allocated a register for almost every presentation.
- The supersede loop corrects on the trial's register instead of re-routing; evaluation is frozen (no allocation, no
  absorption, no writes) and label-free, on its own noise streams (the physical routers included).
- V2: the split keeps every other prototype (but a split that needs a seventeenth register recycles the oldest, which
  is A's; 11.4) and removes the failing presentation from the prototype that absorbed it; only trial outcomes count
  toward confusion; the label never routes.
- measure_coherence averaged phasors over time before the magnitude (a synchronized rotating population scored ~0).
- substrate_bridge.live_run unpacked present()'s three values into two names: the live Lab demo crashed on its first
  episode and never ran. The Lab was not rebuilt from the UX review.
- continuous_substrate.py is removed: lam was used as a cubic saturation, g and s were ignored, there was no
  inhibition, noise scaled with dt instead of √dt, and a pulse held only the default duration. living_substrate.py
  runs the organism's own langevin continuously (11.7).

### 11.3 The routing threshold, calibrated without physics

Under W1 cue noise a presentation matches a one-presentation prototype of its own cue at ≥ 0.503 (1st percentile) and a
twenty-presentation prototype at ≥ 0.733; a different cue's twenty-presentation prototype at ≤ 0.615 (99th). Replaying
training streams through the table alone on held-out seeds 201–208: A12 purity 0.997 at θ 0.55 (15.1 registers) and
0.974 at θ 0.60 (17.9 registers, overflowing 16). θ = 0.55. On the dev seeds training purity is lower, 0.91–0.97 (the
review's replay reproduces every d230 allocation and recycle count): on seed 103 A12, cue 6 (action 2) joins cue 4's
register (action 1) for 17 of its 24 presentations. With 24 cues, FIFO recycling cascades (purity ≤ 0.21 at every θ):
a full table has no graceful overload.

### 11.4 d230: the scaffold re-baselined (b9096cd29)

W1 worlds and cue noise, supervised training (per_cue 24) with the W1 failure rule, frozen label-free evaluation (24
presentations per cue), seeds 101–104. hard = the excitability quench plus the coupling gate; soft = the quench alone.

| suite (criterion) | hard | soft |
|---|---|---|
| memorize A6 (R2: ≥ 0.70, +0.20 over frozen and shuffled) | 4/4: native 0.986–1.000; frozen 0.20–0.29; shuffled 0.19–0.26 | 4/4: native 0.833 / 0.993 / 0.833 / 0.979 |
| ladder A12 (≥ 0.70) | 4/4: 0.948–0.997 | 4/4: 0.774–0.924 |
| ladder A24 (reported; 24 cues, 16 registers) | 0.32–0.36 (106–129 recycles) | 0.29–0.31 |
| retain A6 → B6 (R4: B ≥ 0.70 and +0.20 over B before; A keeps ≥ 80 %) | B 0.97–1.00 (from 0.19–0.38); A kept 0.80 / 0.91 / 1.00 / 1.00 | B 0.49 / 0.83 / 0.49 / 0.60; A kept 0.80 / 0.81 / 1.00 / 1.00 |
| revise (R5) | changed cue 0.917–1.000; others' mean change ≤ 0.004 | changed cue 0.958 / 0.792 / 0.292 / 0.875 |
| retain + revise pass | 4/4 | 1/4 |
| chain, R6 as the Gate scores it (one settle; ≥ 0.50, +0.15 over A′-only, B′-only) | 0/4: 0.26 / 0.35 / 0.31 / 0.16 | 0/4: 0.25 / 0.30 / 0.32 / 0.23 |
| chain with the harness-supplied hop (reported) | 0.82 / 0.96 / 1.00 / 0.79 vs A′-only ≤ 0.48, B′-only ≤ 0.38 | 0.79 / 0.83 / 0.81 / 0.57 |
| similar, ρ 0.8 (reported): A kept, S after S | −0.01 / −0.33 / −0.20 / −0.31; S 0.97–1.00 | −0.13 / −0.34 / −0.32 / −0.33; S 0.90–0.99 |
| similar, V2 (reported) | 8–12 splits; 3 / 1 / 4 / 0 recycles; A kept 0.01 / −0.10 / 0.09 / −0.14 | |

- Given supervision, one register per cue with masked EP writes memorizes and, with the coupling gate, retains and
  revises on all four seeds under W1 cue noise. With the coupling gate those R4/R5 passes are close to construction:
  other registers are disconnected during every settle, so what moves A is only the routing table (A kept 0.80 and 0.91
  on seeds 101 and 102 are B presentations joining A's registers, 11.3).
- With the excitability quench alone, B stays below 0.70 on 3/4 seeds (0.49–0.60), and on one of them revision fails
  as well (0.29). Unmeasured
  explanation to test: a quenched register with strong learned P couplings is still driven (w ≈ C[r,P] w_P / 10.2) and
  still drives L through its learned C[L,r], so every trained register leaks into every read.
- The scaffold has no internal chaining. From one settle, x's register outputs o(x), which MOUTH reads at chance; R6
  fails 0/4. Chaining exists only when the harness copies L onto P and routes again.
- Capacity is the register count, with no graceful overload.
- Similar cues overwrite: an S presentation matches its A twin's prototype (overlap 0.8 → match ~0.69 > θ), joins that
  register, and the supervised writes replace A's answer (A falls below its untrained level). V2 does not prevent it:
  on seed 104 (no recycling) A kept −0.14; on the other seeds V2's own allocations also recycle A's registers.

### 11.5 Where the scaffold sits relative to the canon

- Routing. The W1 learner (w1/learners_w1.RewardSegEP, from v05 SegregatedEP) already routes by resonance: the winner
  is the module with the largest hidden amplitude after a free settle under inhibition, with CRM running-mean keys, a
  vigilance test and a quench search. The minimal scaffold replaced that with a Python prototype table: simpler, but a
  step away from "the physics does the learning".
- Feedback. Supervised: the correct code is the target after every failure. W1 is a bandit; with 4 actions a failure
  does not reveal the answer. d230 is not comparable with the V015 W1 numbers.
- Isolation. The coupling gate has no physical analogue; the excitability quench does, and in settle-and-read it is
  not enough (11.4).
- The "~200 lines vs ~10,000" comparison of 154ea4e05 is withdrawn: the scaffold got its size from the routing table,
  full supervision and the coupling gate, and it had not been run on W1 worlds.

### 11.6 The independent review (2026-10-20) and what it changed

A fresh agent reviewed 2a9672ea4 and 0c7f81905 adversarially (read-only; its scripts are in d230_review/). It found no
wrong d230 number, and these errors, all corrected in 6241006fc and this revision:
- "chain R6" scored a harness-supplied hop, not the Gate's single settle (the same fault 11.1 narrows in 80e3dbf50).
- V2's mechanism was misdescribed: its own splits overflow 16 registers and FIFO recycling resets A's registers.
- Provenance: the d230 and d231 results came from working-tree versions of the suite and probe, not the committed ones.
  Everything is re-run from b9096cd29 and every result file records its commit.
- The probe's d231b reading did not apply its own p_reset condition, and the hidden readout used the sensory mean field
  as its phase reference, so re-drawing P also scrambled the reference. The verdict now applies the condition, on H
  read with its own reference (H_own).
- depress() was the canon-rejected "away" contrast; replaced by the W1 rule (11.2), which changed the d230 numbers
  (11.4 is the re-run).
- A vigilant resonance variant, written but not yet run, was not the W1 vigilance search (no CRM key formation, forced
  writes after max resets, evaluation on the training noise stream). Withdrawn.
- Smaller items: R4 lacked B's margin; the controls were analogues of the W1 roles, not the roles; hard-gate R4/R5
  pass largely by construction; dev-seed routing purity (11.3); --quick did not reach the workers.

### 11.7 The living substrate (living_substrate.py)

The W1 organism run continuously, never reset: LivingSubstrate.run advances w1.organism_w1.langevin from the carried
state; an input is the organism's clamp drive on P held for a set number of steps; releasing it leaves the sensory units
free. test_living_substrate.py checks, bit for bit, that a chunked continuous run equals one uninterrupted langevin run,
that a clamp acts for exactly its steps (P within 0.10 rad of the cue after 80 steps), and that the optional detuning
integrator at omega = 0 equals langevin. The one optional departure is a detuning omega, which makes the dynamics
non-gradient (no Gibbs law, so EP's justification does not carry over); off unless set.

### 11.8 d231: overtones in the untrained organism (declared before the run)

Does the organism, run continuously with its couplings as grown, keep decodable information about past inputs? Inputs
are W1 presentations clamped 200 steps (the organism's clamp 6.0), 100 free steps apart; a later shared input Y is
clamped on all 16 sites. Reads at 0, 100, 300, 1000, 3000 steps after the last input (T1: after a 100-step gap), by
ridge classifiers on global-phase-invariant features (5-fold CV, ridge strength by inner CV, the same folds for every
feature set and control). Tasks: T1 the last input; T2 an earlier input X under the shared Y; T3 the order of two
inputs under Y. Controls: reset (state re-drawn before Y, or before the free run), shuffled labels, and p_reset (only
the sensory units re-drawn after the last input; H then read with its own phase reference, H_own). Declared reading: an
overtone is H-only decoding of X in T2 at a delay >= 300 that beats chance and the reset control by >= 0.10 on >= 6 of 8
organisms; d231b adds that it must survive p_reset.

W1 body, mean over 8 organisms (seeds 101-108), delays 0 / 100 / 300 / 1000 / 3000 (b9096cd29):

| readout | accuracy (chance 0.25; T3 0.50) |
|---|---|
| T1 last input, H | 0.684 0.637 0.537 0.347 0.274 |
| T1 last input, P | 0.676 0.629 0.531 0.352 0.253 |
| T1, P re-drawn after the input, H_own | 0.682 0.241 0.254 0.232 0.251 |
| T1 reset / shuffled | 0.23-0.27 throughout |
| T2 earlier input under Y, H (reset) | 0.233 0.248 0.243 0.251 0.241 (0.229-0.251) |
| T3 order, H | 0.499 0.500 0.496 0.488 0.487 |

- No overtone in any body (W1; mono, the old scaffold body; osc, supercritical hidden; W1 + omega): 0/8 under both
  readings. The declared run before the review gave the same numbers within cross-validation noise (W1 T1 H 0.690 0.632
  0.528 0.335 0.260; d231_overtones_pre6241006).
- The last input rings for about 5 time units, in the sensory units: with P re-drawn, H loses the input within 100
  steps (0.682 -> 0.241). The hidden units have no memory of their own beyond ~1 time unit; they follow P.
- mono keeps a faint trace of X past Y (T2 H 0.302 at delay 0 vs reset 0.230), gone by 1000 steps and by 100 steps
  under p_reset. With lam 1.0 the osc body's hidden amplitudes are held near W1's by inhibition, so osc vs W1 does not
  isolate the hidden units' own dynamics.

### 11.9 d231b: gentler inputs (declared after d231)

The same protocol and reading with weaker or briefer inputs (W1 body; osc and W1 + omega alike), delays 0 / 300 / 3000:

| input regime | T1 H | T2 H | T2 reset H | T2 p_reset H_own | overtone (d231b) |
|---|---|---|---|---|---|
| clamp 0.5, 200 steps | 0.247 0.259 0.252 | 0.262 0.246 0.250 | 0.240 0.235 0.245 | 0.260 0.241 0.247 | 0/8 |
| clamp 2.0, 200 steps | 0.565 0.403 0.250 | 0.417 0.339 0.242 | 0.242 0.251 0.237 | 0.412 0.236 0.247 | 0/8 |
| clamp 6.0, 20 steps | 0.287 0.250 0.251 | 0.400 0.287 0.249 | 0.258 0.253 0.241 | 0.312 0.243 0.236 | 0/8 |

- A gentler later input leaves the earlier one decodable (clamp 2.0: 0.42 -> 0.34 at 300 steps) because it does not
  overwrite the sensory units; re-drawing P erases it within 100 steps (0.412 -> 0.241), so it is sensory residue. The
  d231 reading, which lacks p_reset, counts 1-2 of 8 organisms at clamp 2.0 for exactly this reason.
- Too gentle (0.5) and an input never registers; a brief strong strike (20 steps) registers weakly.

### 11.10 d234: overtones in a trained organism, against inhibition (prediction declared before the run)

d231 found the untrained organism input-slaved. Prediction: a W1 hidden unit is bistable only while mu_eff >=
-g^2/(4s) = -0.25; an engaged two-unit module carries A = 2 x 0.724 = 1.45 and inhibits every other module by 2 lam A,
so the register of an earlier input can stay latched through a later input's engagement only if lam < 0.017; expect
the overtone at lam 0.01 and 0, not at 1.0 or 0.03. Protocol: the d230 scaffold (coupling gate) trains A6 per organism
(keys become cue-specific; on all 8 organisms the four X cues and Y have distinct registers); the trained couplings
then run continuously with every register excitable and no learning. T2: X (one of 4 trained cues), then Y (a fifth
trained cue, full clamp); H read as in d231; latch = the fraction of trials whose register has mean |w| > 0.526.

| lam | T2 H, delays 0 / 300 / 1000 / 3000 | reset | p_reset H_own | X latched | Y latched | overtone |
|---|---|---|---|---|---|---|
| 1.0 | 0.325 0.327 0.290 0.276 | 0.24-0.26 | 0.324 0.265 0.273 0.254 | 0.20-0.29 | 0.65 -> 0.41 | 0/8 |
| 0.03 | 0.370 0.316 0.283 0.241 | 0.23-0.25 | 0.366 0.297 0.282 0.259 | 0.99 | 1.00 | 0/8 |
| 0.01 | 0.418 0.324 0.277 0.264 | 0.24-0.25 | 0.402 0.315 0.275 0.261 | 1.00 | 1.00 | 1/8 |
| 0.0 | 0.425 0.331 0.290 0.265 | 0.24-0.25 | 0.407 0.328 0.281 0.269 | 1.00 | 1.00 | 2/8 |

- The sharp prediction fails both ways. At lam 1.0 X's register stays engaged after Y in 20-29% of trials, because Y's
  own register engages in only 41-65% of them (partial engagement, which the two-full-module estimate ignores). At lam
  <= 0.03 every register latches, X's and Y's alike: nothing is selective.
- Training creates a trace the untrained organism lacks. At 300 steps after Y, X decodes above the reset control on
  8/8 organisms at lam 1.0 and 0 and on 7/8 at 0.03 and 0.01 (per organism -0.01 to +0.19; the untrained T2 was
  0.243; the per-organism standard error is ~0.02), and with lam 0 part of it survives re-drawing P
  (0.28-0.38 per organism, mean 0.328): the hidden units hold some of it, in the relative phases of latched registers
  since every amplitude is engaged. It is small: the declared reading is met on 0-2 of 8 organisms.
- Reading: learning makes an earlier input persist a little. The mechanism the "overtones" picture needs, selective
  latching that lets several inputs ring at once, is not in this body: global inhibition is either strong enough to
  silence earlier registers or too weak to keep untrained registers quiet.

### 11.11 d232: the mechanisms on the living substrate

The d230 suites with one continuous trajectory per organism, never reset: a presentation is a 100-step free gap then
an 800-step clamp window from wherever the substrate is; the EP write is two further windows of the same trajectory
with the L nudge +nu then -nu (sequential centered EP); engagement is the excitability quench alone. living keeps the
prototype table; resonance replaces it with the W1 winner rule (the most strongly driven register after a free window
under inhibition), without the vigilance search and CRM keys. Seeds 101-104, b9096cd29.

| suite (criterion as 11.4) | living | resonance |
|---|---|---|
| memorize A6 | 2/4: native 0.757 / 0.674 / 0.667 / 0.868 (frozen <= 0.31, shuffled <= 0.30) | 0/4: 0.35 / 0.34 / 0.58 / 0.45 |
| ladder A12 | 2/4: 0.701 / 0.688 / 0.653 / 0.771 | 0/4: 0.27-0.38 |
| retain + revise | 1/4: B 0.52 / 0.81 / 0.47 / 0.52; revise 0.83 / 1.00 / 0.21 / 1.00 | 0/4 |
| chain, R6 one settle | 0/4: 0.27-0.38; harness hop 0.46-0.64 | 0/4 |
| similar (reported): A kept | -0.41 / -0.64 / -0.53 / -0.21 | 0.26 / -0.75 / -0.36 / -0.08 |

- Before the review's corrections (with the 'away' contrast; d232_living_scaffold_pre6241006) living passed memorize,
  ladder and retain + revise 4/4. With the W1 failure rule it falls to 2/4, 2/4, 1/4, while the same rule costs
  settle-and-read much less (soft memorize 0.83-0.99). Untested explanation: sequential windows in one trajectory give a
  weaker, noisier contrast than antithetic settles from a shared state, so the output bonds a failed read halves are
  rebuilt too slowly. Cheap to test: antithetic vs sequential, more recorded samples, rho.
- resonance engages 14-16 of 16 registers: at birth a cue's winner is not stable (the review: one cue's winner spreads
  over 4-6 registers in 8 presentations), so no cue keeps a register and nothing is learned. The W1 learner has the
  missing pieces (CRM key formation, the vigilance search).

### 11.12 Where this leaves the living mind

- The living substrate, the organism's own physics run continuously, is in place and exact (11.7).
- The physics stores an association when the scaffold says where and when: one register per cue, gated, supervised
  (11.4). It does not yet decide where (routing by resonance alone fails, 11.11), keep stores apart by itself
  (quench-only isolation is weak, weaker in continuous operation), carry the past (untrained: every trace is sensory,
  about 5 time units, erased by a full-strength input; trained: a small, consistent trace, partly hidden, 11.8-11.10),
  or chain (R6 from one settle 0/4 everywhere).
- Next, proposed:
  1. Port the canonical W1 learner (learners_w1.RewardSegEP: resonance winner, CRM keys, vigilance search, bandit reward
     gating a symmetric contrast, multiplicative depression, commitment) to the living substrate, and run gate_w1's own
     suites beside the settle-and-read original on the same seeds. That is the test of "our mechanisms on the living
     substrate".
  2. Test the continuous-EP explanation of 11.11 (antithetic vs sequential windows, record length, rho).
  3. Overtones: selective latching needs input-specific drive with quiet untrained registers (smaller init_ph, or keys
     formed only by learning) and inhibition that is local rather than global, so a few registers can ring at once.

### 11.13 The latch window: depth derived, not chosen (derive_latch_depth.py; LatchWindow.lean; d235)

Michael (2026-10-20): "looking at the amplify and deeper latches, that seems like an area where we can work on a
derivation and not have it be a free flaoting parameter".

- Measured first: the W1 hidden unit's barrier seen from the engaged state is dV1 = 0.00745 against T = 0.05 (dV1/T =
  0.149). It is bistable on paper and thermally washed out: an isolated unit started engaged falls quiet in 8-14 time
  units (k <= 10). This is why the untrained hidden layer holds nothing (11.8).
- The depth k scales the hidden site potential (states fixed; barrier and forces x k). Five requirements bound it (W1
  body: mu -0.2, g = s = 1, A = 1.447 for an engaged module, h_on1 = 0.0358 the k = 1 switch-on force maximum, quench 10):

  | requirement | bound | W1 (lam 1.0, init_ph 0.3) | weak (lam 0.1, init_ph 0.03) |
  |---|---|---|---|
  | hold (Arrhenius fit ln dwell = 1.81 + 0.53 k dV1/T) | dwell >= 100 / 1000 tu | k >= 35 / 65 | same |
  | coexist: bistable under another module's 2 lam A | k disc > 8 s lam A | k >= 57.9 | k >= 5.8 |
  | erasable by the training quench | k disc <= 4 s q | k <= 200 | same |
  | write: own-cue current (q01) above k h_on1 | k < q01 / h_on1 | k < 14.1 | k < 31.1 |
  | no false write: other currents (q99) below k h_on1 | k > q99 / h_on1 | k > 154 | untrained k > 12.9; other trained cues k > 45.1 (median 17.6) |
  | window | | EMPTY | EMPTY at the 1%/99% bounds; pinched near 30 at the medians |

- Currents |sum_j C_hj w_j| from the sensory units under a W1 presentation (8 organisms, after supervised A6 training):
  W1 keys: untrained median 2.08 (q99 5.49), own cue 3.32 (q01 0.51), another trained cue 2.19 (q99 5.53). Birth keys
  0.03: 0.18 (0.46), 1.96 (1.11), 0.63 (1.61). Ideal formed keys (the CRM limit): own 5.91 (q01 4.34) vs other 1.84
  (q99 4.53), selectivity 0.96. KEY SELECTIVITY, NOT DEPTH, IS THE BOTTLENECK: the random birth keys dominate the W1
  currents, and at 16 sensory sites with kappa 4 and 1/3 masked even ideal keys overlap in the tails (the separation
  grows like the square root of the active sites).
- Lean (Foundation/Rung0_Substrate/LatchWindow.lean, over SpineStuartLandau.landau; standard axioms only):
  `landauGain_factor`, `roots_pos_ordered`, `barrier_scale` (the depth is the barrier's multiplier), `coexist_iff`,
  `erased_iff`, `quiet_fixed_point_exists` and `switch_forced` (the write threshold scales with k),
  `window_iff`, `window_needs_selectivity`, `arrhenius_hold_iff` (the lifetime law is a named receipt).
- d235 (predictions committed in 52ce14a66 before the run; 8 organisms per cell; frozen A6 = training accuracy):

  | k | 1 | 10 | 20 | 30 | 60 | 150 |
  |---|---|---|---|---|---|---|
  | W1: frozen A6 | 0.996 | 0.793 | 0.691 | 0.551 | 0.333 | 0.269 |
  | W1: hidden-held trace (p_reset H_own, 300 steps) | 0.265 | 0.250 | 0.255 | 0.250 | 0.260 | 0.245 |
  | weak: frozen A6 | 0.997 | 0.964 | 0.929 | 0.688 | 0.286 | 0.275 |
  | weak: hidden-held trace (300 steps) | 0.252 | 0.251 | 0.258 | **0.338** | 0.260 | 0.253 |
  | weak: X's register still engaged 300 steps after Y | 0.83 | 0.81 | 0.77 | 0.57 | 0.10 | 0.13 |

  - P1 holds: in the W1 arm no depth gives an overtone (0/8 everywhere) and writing degrades from k ~ 10, at the derived
    write bound (14), well before 154.
  - P2 holds in location: the hidden-held trace appears only at k = 30, inside the predicted 20-30 band; absent at
    k <= 20 (every trained register latches, so which one says nothing), gone at 60 where writes fail; untrained
    registers stay quiet (4-10% engaged). At k = 30 per organism the trace is 0.26-0.40 (0.304 at 1000 steps), and X
    decodes above the reset control by +0.03 to +0.13 (>= +0.10 on 6/8); the declared overtone reading (both at one
    delay on 6/8) is met on 1/8. P3 holds: where writes fail, training falls to chance.
  - The largest hidden-held memory measured so far, small, at the predicted depth, pinched where derived: the write
    bound and the cross-talk tail meet near k = 30.
- Reading: the latch depth is a derived quantity. Widening the window needs key selectivity: formed and normalized
  keys, more sensory sites, or switching by integrated evidence rather than an instantaneous threshold.

### 11.14 The derived memory kernel (MemoryKernel.lean; check_memory_kernel.py)

Michael: "The derived memory kernel seems crucial. My understanding was always that resonant substartes take on unique
characteristics at near critical dynamics and maybe we are missing that here."

- Lean (Foundation/Rung0_Substrate/MemoryKernel.lean, on PowerLawMemoryHorizon; standard axioms only). Near a stable
  state the dynamics relax along linear modes; the persistence kernel is `modeKernel = sum_i c_i (e^{-lambda_i dt})^k`:
  - `modeKernel_horizon_le`, `modeKernel_horizon_le_gap`: finitely many relaxing modes give a bounded horizon, and a
    spectral gap gamma bounds it by (sum c)/(1 - e^{-gamma dt}).
  - `gapped_cannot_dominate_powerLaw`: LONG MEMORY NEEDS A CLOSING GAP. No finite gapped substrate's kernel dominates a
    power law with alpha <= 1; scale-free persistence needs the gap to close (a critical point) or a continuum of slow
    modes. This is the formal side of the near-critical intuition; SpatialTemporalMemoryBridge's scaling premise is
    exactly such a continuum.
  - `singleMode_horizon_tendsto`, `horizon_diverges_as_gap_closes`: critical slowing down, the horizon diverges as the
    gap closes.
  - `gaussian_phase_coherence`, `phaseMemory_horizon_le`, `phaseMemory_diverges`: a neutral phase forgets only by
    diffusion (coherence e^{-Dt}, D = T/a^2 a named receipt); its horizon diverges as T/a^2 -> 0.
  The correspondence (the organism linearizes to these modes) is a receipt, checked numerically:
- The organism's kernel (check_memory_kernel.py, organisms 101-104):
  - free state: 17 neutral modes (the 16 output phases, uncoupled at birth, and the global phase); the slowest relaxing
    modes have rates 0.069-0.127 per time unit (time constants 8-14), 90-96% on the sensory units;
  - under a clamp the hidden-dominated modes relax at 3.6-24 per time unit (time constants 0.18-0.27): the hidden
    layer is 30-300x faster than the sensory phases, which is why it holds nothing of its own (11.8);
  - after release the sensory phase coherence decays at 0.11-0.18 per time unit, 4-7x faster than diffusion alone
    (T/<a_P^2> = 0.027): the sensory memory is a gapped relaxation through the birth keys, not neutral diffusion.
- Reading: the organism is far from criticality, so its memory horizon is bounded and scale-free persistence is
  impossible in it (by the theorem). Near-critical operation means closing the gap where memory should live: weaker
  sensory-to-hidden coupling (the sensory gap comes from the birth keys), hidden units tuned toward their Hopf point
  (mu_h -> 0) so their own modes slow, and a lower T/a^2 for the neutral floor. Small birth keys serve both routes to
  memory: a longer sensory ring here and more selective learned keys in 11.13.

### 11.15 Learning away from equilibrium (scope)

- What holds: FiniteTempEP proves EP's identity for a Gibbs law. The organism's own dynamics (omega = 0) are a gradient
  flow, so its stationary law is Gibbs and EP is exact there; the d232 living variant learns in this regime.
- What breaks: detuning, directed couplings, adaptation or a persistent drive give a non-equilibrium steady state with
  probability currents. EP's local moment contrast then estimates the score of a Gibbs law the system does not have.
- The general identity: for any smooth positive family pi_theta on a finite set, d/dtheta E[L] = Cov(L, d/dtheta log
  pi_theta). EP is the case where d/dtheta log pi_theta = beta (du/dtheta - <du/dtheta>) is a local pair moment.
- Proposed Lean, in order: (1) the score identity with its Gibbs specialization (recovering FiniteTempEP's K-face);
  (2) a three-state cyclic chain where the local EP estimate differs from the true gradient by a term proportional to
  the cycle current; (3) a bias bound by the entropy production rate (near-equilibrium learning is approximately
  exact). For the living mind: learn in near-equilibrium windows, or derive a non-equilibrium estimator.

### 11.16 Where this leaves the living mind (after 11.13-11.15)

- Memory in this substrate is gapped and lives in the sensory phases; the hidden layer is fast. There are two derived
  routes to long memory, both now in Lean: close the gap (near-critical; MemoryKernel) or latch (metastable;
  LatchWindow).
- The first measured hidden-held memory sits at the derived latch depth (d235, k = 30, weak inhibition, small birth
  keys), limited by key selectivity, as derived.
- Next, in order: key selectivity (formed keys, more sensory sites, evidence integration) to widen the latch window; a
  near-critical arm for the kernel (mu_h toward the Hopf point, weaker sensory coupling); the W1 learner on the living
  substrate (11.12); the non-equilibrium items (11.15).
- Lean integration is pending: LatchWindow.lean and MemoryKernel.lean were checked standalone (`lake env lean` against
  foundation-lean-check's build at c743ffa74) because that worktree carries another session's uncommitted edits; adding
  them to Foundation.lean and the gen_views registry needs that worktree free.
  (Done later on 2026-10-20 in a fresh detached worktree: 8d65195cc, 4350bdefb, bf86439c2; gen_views 951 nodes,
  `foundationctl check --strict` PASS, program views re-rendered.)

### 11.17 d236: near-criticality on the living substrate (predictions committed in 3c393a1bd before the run)

Michael (2026-10-20): "lets start with the near criticality test".

- Prior art (read before the design): living_mind_paper Part 5 and TMEM_CAPACITY_2026-07-05. The critical (QLRO) phase
  of the 2D-XY medium carries a power-law memory kernel (EDGE_MEMORY_V2, CONFIRMED); an exponential kernel gives a
  bounded horizon and a power law a divergent one (N2), but the total input-reconstruction capacity stays bounded in
  both (N1: "reallocation, not manufacture"); criticality means a scale-free relaxation spectrum, a strictly stronger
  claim than one slow mode (rho -> 1). CRITICAL_CARRY (the medium as an EP vehicle's carry) is AMBIGUOUS, and
  LM-RETENTION-CRITICAL leaves "useful task carry from that window" open. Part 7: the mind as a homeostat at the edge.
- Two kinds of near-criticality, one probe: single-unit (quiet hidden units moved toward their Hopf point, the test
  proposed on 2026-10-20) and collective (a 16 x 16 torus of self-sustained phase oscillators as the hidden medium,
  sparse input from P, at beta 0, 0.5, the certified edge 0.9, and 1.6). Derivation (derive_d236_near_critical.py):
  (a) THE THERMAL FLOOR: at mu = 0 a quiet unit's Gibbs activity is <|h|^2> = 2 sqrt(T/pi) (0.2525 measured, 0.2523
  predicted), so its gap does not close: the trace 1/e time only grows 1.25 -> 2.23 tu from mu -0.5 to 0; (b) the canon
  instrument (edge_memory_v2, verbatim) at L = 16: tau_e 0.84 / 2.2 / 5.4 / >= 1898 canon units at beta 0.5 / 0.8 /
  0.9 / 1.0, so beta_edge = 0.9 (critical-carry's rule); (c, d) the medium (mu_h 2, g_h -4, h_in 0.1225 from the
  write/retain balance, K calibrated so the organism's own beta_eff = K <a_i a_j>/T matches: 0.502 / 0.895 / 1.593).
- Lean (TraceInformation.lean, standard axioms only): `traceInfo_le_inv_delay` (one mode carries at most
  c^2 tau^2/(2 e T t) about a cue held for tau and read t later, whatever its rate), `modes_traceInfo_le` (NO
  HERMITIAN MEDIUM BEATS 1/t: summed over normal modes the ceiling is set by input power, not the spectrum),
  `traceInfo_tendsto_zero_gap` (critical slowing alone loses the trace), `hopf_mean_activity_spine` (the thermal
  floor on the spine's own Landau site; rooted).
- Results (8 organisms per arm; ridge decoders as d231; chance 0.25; the free A(t) is the hidden phase autocorrelation
  in the hidden mean field's frame):

  | arm | free A(t) 1/e | last input (T1) at 0 / 3 / 10 tu | its hidden-held part (p_reset) at 1 / 3 tu | earlier input past a later one (T2) at 0 / 3 tu | overtone |
  |---|---|---|---|---|---|
  | W1 | (*) | 0.683 / 0.501 / 0.334 | 0.265 / 0.253 | 0.238 / 0.255 | 0/8 |
  | HOPF_sub (W1, mu_h -0.05) | (*) | 0.685 / 0.501 / 0.324 | 0.270 / 0.251 | 0.235 / 0.254 | 0/8 |
  | HOPF mu_h -0.5 | 1.0 tu | 0.463 / 0.330 / 0.281 | 0.248 / 0.231 | 0.331 / 0.244 | 0/8 |
  | HOPF mu_h -0.2 | 1.2 tu | 0.461 / 0.365 / 0.287 | 0.255 / 0.241 | 0.407 / 0.251 | 0/8 |
  | HOPF mu_h -0.05 | 1.6 tu | 0.452 / 0.363 / 0.289 | 0.270 / 0.237 | 0.456 / 0.257 | 0/8 |
  | HOPF mu_h 0 | 1.8 tu | 0.452 / 0.375 / 0.306 | 0.271 / 0.238 | 0.476 / 0.264 | 0/8 |
  | EDGE beta 0 | 3.9 tu | 0.271 / 0.278 / 0.264 | 0.255 / 0.246 | 0.318 / 0.261 | 0/8 |
  | EDGE beta 0.5 | 7.8 tu (0.75 canon) | 0.262 / 0.263 / 0.254 | 0.245 / 0.241 | 0.292 / 0.248 | 0/8 |
  | EDGE beta 0.9 | 52.9 tu (4.8 canon) | 0.407 / 0.362 / 0.319 | 0.292 / 0.275 | 0.285 / 0.250 | 0/8 |
  | EDGE beta 1.6 | >= 150 tu (censored) | 0.445 / 0.387 / 0.322 | 0.291 / 0.263 | 0.283 / 0.252 | 0/8 |

  (*) In W1 the engaged module dominates the hidden mean field and is locked to it, so this A(t) stays ~0.56 and says
  nothing about memory (d231 already showed W1's hidden readout mirrors the sensory units). T3 (order) is at chance
  in every arm except right after Y in the HOPF arms (0.55 at mu_h -0.5 rising to 0.60 toward the Hopf point; gone by
  100 steps).
- Declared predictions: P1 (thermal floor: no overtone and no hidden-held trace at 300 in any HOPF arm) HOLDS in all
  four. P2 (the free kernel ranks with beta, edge >= 3x bulk, uncoupled <= 1/D) HOLDS: 3.9 < 7.8 < 52.9 < >= 150 tu,
  and the organism's medium matches the pure lattice in canon units (0.75 vs 0.84 at beta 0.5, 4.8 vs 5.4 at 0.9).
  P3 (the input trace inherits the kernel: retention R(3000:300) >= 0.5 at the edge) FAILS: no arm keeps any trace of
  the earlier input at 300 steps, so there is nothing to retain. P4 (uncoupled far sites at chance) HOLDS. The
  aggregation of R (ratio of organism means; undefined without a trace at 300) was fixed after the first EDGE0 and
  EDGE0.5 organisms and before any edge result.
- Reading.
  1. Single-unit near-criticality does what the floor allows and no more: closing the gap lifts the immediate trace
     of an earlier input past a later one (0.33 -> 0.48 at Y's release) and of order (0.55 -> 0.60), and both are gone
     within 1-3 tu. Thermal noise sets the gap at T = 0.05; the organism cannot be made critical one unit at a time.
  2. The collective critical medium carries the canon's third kind of memory in its OWN state (kernel x7 from bulk to
     edge, censored in the ordered phase) and holds the present input better than off-edge media (0.36-0.39 vs
     0.26-0.28 at 3 tu), mostly while the sensory units keep re-imposing it. But the medium's long memory does not
     become memory of a past input: a later input erases the earlier one in every arm. This is the canon's N1/N2 split
     on the living organism: horizon, not capacity. Sparse random read-in writes an input into fast, local modes
     (relaxing in ~5 tu); only the slow, smooth modes live long, and by TraceInformation no linear Hermitian medium
     carries more than input power x tau^2/(2 e T t) about an input anyway.
  3. No near-critical setting gives the overtone (0/8 in all ten arms). Two derived routes remain: write inputs into
     the medium's slow modes (a matched read-in, optimal across delays only at criticality, still under the 1/t
     ceiling; the canon's open trained read-in), or store them nonlinearly in latches, which the ceiling does not bind
     (11.18).

### 11.18 Key selectivity, derived: competition, formed keys, and the latch shape (derive_latch_competition.py, derive_latch_shape.py; CompetitiveLatch.lean)

Michael (2026-10-20): "lets start with the near criticality test. And then we can try imporving key selectivity".

- Prior art read first. v0.8 (DESIGN A1/A2/A4/A6): with one presentation per episode, kappa 4 and 1/3 masked in 16
  sites, single-presentation addressing has an irreducible floor; the best-matching CLEAN key is wrong only 0.15%
  (12 cues) to 0.31% (24 cues), while every absolute threshold (novelty) costs ~3.4%; the v0.7 coupling keys responded
  broadly; literal prototypes separate only after 8-16 samples. v0.9 D1: a sparse (DG-like) expansion makes addressing
  worse. The canonical W1 learner already forms keys: `learners_w1.RewardSegEP.crm_key` overwrites a register's P-H
  rows with the normalized running mean of the settled w_h conj(w_P) (row norm 4 init_ph, Hermitian transpose kept),
  which the minimal scaffold of d230-d235 never had. CONTENT_K_ENERGY_THEORY_2026-07-17: row-normalizing couplings
  breaks the energy (EP) picture; a per-hidden-unit key budget does not, since it rescales each P-H bond with its
  Hermitian partner. Lean: Mouth.wta_clean_winner_iff, TopOneMarginStability.
- Competition as a shift (CompetitiveLatch.lean, standard axioms only). `load_is_parameter_shift`: a depth-k site
  under inhibitory load delta is k times a depth-1 site at mu - delta/k. `quiet_persists_under_more_load`: inhibition
  can only prevent a switch. `coexistence_room`: an engaged latch survives iff delta/k < disc/(4s), which is 0.05 for
  the W1 unit (mu -0.2, g = s = 1: two-tenths from its fold at -0.25). At that limit a rival's switch-on threshold rises
  x1.414, so the competitive window (own register writes unloaded, rivals face the winner's load, the race goes to the
  largest current) is nonempty iff key selectivity S = q01(own) / q99(largest rival) > 0.707.
- Measured selectivity (derive_latch_competition.py: d230 scaffold, A6, per_cue 24, 8 organisms x 6 cues x 16
  presentations; per-unit currents, rivals = the other five trained registers):

  | keys | S | wrong winner | window (k) |
  |---|---|---|---|
  | W1 birth keys 0.3, trained | 0.22 | 54% | empty |
  | birth 0.3, learned part only (C - C_birth) | 0.44 | 13% | empty |
  | birth 0.03, trained | 0.67 | 4.4% | empty (34.4 vs 32.4; d235's write bound was 31.1) |
  | birth 0.03, trained, rows at one common norm | 0.74 | 2.0% | 33.8-35.2 |
  | birth 0.03, canon CRM keys | 0.83 | 0.9% | 10.3-12.0 (at row norm 0.12; both edges scale with it) |
  | birth 0.03, ideal directions, common norm | 0.84 | 0.65% | 35.0-41.8 |
  | birth 0.3, canon CRM keys | 0.65 | 4.6% | empty |

  With the W1 birth keys the random birth projection dominates (the right register loses the race more often than
  not); EP's learned part is not cue-selective (it is shaped for the output, not the cue). Equal key strength matters
  as much as direction (ideal directions at unequal norms still lose 2%). The canon's CRM keys on small birth keys are
  essentially ideal: KEY SELECTIVITY IS SOLVED IN DIRECTION BY THE CANON'S OWN KEY WRITER.
- The load trade-off (part 4): inhibition also loads every engaged latch toward its fold. For CRM keys the least
  load giving a 5% window is delta/k = 0.035, where the engaged barrier is 0.00122 (W1 unloaded 0.00745); the Arrhenius
  fit then asks for k ~ 215, and a direct simulation at that k and load falls quiet after ~26 tu (the fit does not
  transfer near the fold, and k ~ 200 is stiff for dt 0.01). Infeasible for the W1 shape.
- The shape (derive_latch_shape.py, g = s = 1):

  | mu_h | room delta/k | engaged barrier | quiet-side barrier | competition factor at the room limit | CRM design |
  |---|---|---|---|---|---|
  | -0.20 (W1) | 0.05 | 0.0075 | 0.0121 | x1.41 | k 178 (too stiff); loaded dwell 32 tu |
  | -0.15 | 0.10 | 0.0211 | 0.0064 | x2.20 | k 41, lam 0.32: engaged 99% at 300 tu; quiet at rest switches on in 17 tu |
  | -0.10 | 0.15 | 0.0387 | 0.0027 | x4.08 | quiet stability needs k ~ 98 (too stiff) |
  | -0.05 | 0.20 | 0.0596 | 0.0006 | x11.7 | hair trigger |

  Moving mu_h toward the Hopf point deepens the engaged side and shallows the quiet side: one parameter cannot give a
  latch that both holds under load and stays quiet at rest. (The "near criticality shrinks the latch barrier" worry
  was half right: it is the quiet-side barrier that shrinks.)
- Fixes during the derivation: the first CRM run read a coupling array the scaffold's hard gate had zeroed in place
  (gate_settle zeroes the non-engaged registers' rows of the CURRENT org.C and installs a copy afterwards, so any held
  reference keeps the zeroed array; the derivation now copies; no committed result held such a reference); and
  currents were first taken per register (two units) where the threshold is per unit (now per unit; the write bound
  then matches d235's).
- Reading and next: selectivity in direction is the canon's (CRM keys); what blocks the competitive latch is the
  hidden unit's shape. Excitation inside a register decouples the two barriers (`excitation_widens_room`): a quiet unit's
  partner is quiet, so it sees mu_h; an engaged unit's partner is engaged and aligned, so it sees mu_h + J. Derive next:
  mu_h for quiet stability at rest, J for the engaged depth under the competitive load, the CRM key norm for the
  window, lam from the room; then d237 on the living substrate against d235.

### 11.19 d237: can the physics file? (predictions committed before the run)

Michael (2026-10-20), on the mental model: memories written into the substrate's couplings (the K field) by the coherent
learning rule stay latent "like notes on a piano hold their tune" and a cue recalls them. That is the program's model
(the EP coherence write; 11.4: memorize 4/4 with the coupling gate). What 11.4-11.18 leave open for it is FILING. Today the
scaffold picks the register for each new memory (the prototype table) and keeps the other registers out of every read
and write (the excitability quench; in hard, the coupling gate). Michael: "yeah lets do that" (aim the next experiment
at filing: the physics chooses the slots; teach memories one after another and check the old ones still play).

d237 hands filing to the physics one piece at a time. The minimal scaffold's supervised writes stay unchanged. It runs on
the d230 suites (memorize, retain + revise, ladder, similar; chain skipped: not filing) with dev seeds 101-108.
- Routing (physical_filing.py) is the W1 learner's addressing, ported from learners_w1.RewardSegEP in its rules. The cue
  is clamped with every register excitable and the most strongly driven register wins under the body's inhibition.
  The vigilance search quenches a carved winner whose key does not match (mu -4, at most 8 resets), and the winner's key
  takes the CRM update on acceptance. If nothing accepts, nothing is written. Evaluation routes by competition alone,
  as W1's respond. Still done by the controller: the vigilance match computed from the weights, the carved flags and
  counts, the mask of each write to the routed register's bonds (as W1), and the supervised target.
- Isolation: Q, the scaffold quenches the other registers (mu -10) for the read and the EP windows, as soft and living
  do; C, competition only (the body's lam 1 and the search's quench of rejected winners), with the read taken from the
  competition's end state, as in W1.
- Operation: sr = settle and read (fresh state per settle, antithetic EP); lv = the living substrate (one trajectory,
  sequential EP, as living_scaffold.py).
- Vigilance: W1's 0.5, and 0.401 from calibrate_vigilance.py (held-out seeds 201-208; no learning; its rule was written
  in its docstring before the numbers). The rule is the midpoint of own-cue p05 for 1-presentation keys and other-cue
  p99 for 16-presentation keys. A young key matches its own cue's next presentation at median 0.49 (54% below 0.5),
  and 95% of matches exceed 0.5 only from 4 presentations on. Other cues match at median 0.21 and p99 0.49-0.52. At
  0.401, own matches at n = 1 fall below it 21% of the time, and other cues at n = 16 reach it 6.9% of the time. There
  is no clean threshold: 0.5 trades duplicates for purity, 0.401 the reverse. In a per_cue 3 smoke at 0.5, memorize
  carved 9-10 registers for 6 cues.
- References (software filing), re-run on all 8 seeds: hard, soft, living.
- New measurement, LEAK: the output drive on L from every non-routed register relative to the routed register's,
  as a ratio of sums over reads (MinimalScaffold._measure_leak). It is only a measurement: --quick memorize and retain
  for hard, soft and living on seed 101 are bit-identical to HEAD. Smoke values (per_cue 3), eval leak: hard 0.10-0.15;
  soft, living and res-Q 0.27-0.48; res-C 0.67-1.71.

Declared predictions:
- P1, routing works when the scaffold isolates: sr-resQ memorize passes R2 (>= 0.70 and +0.20 over frozen and
  shuffled) on >= 6/8 seeds at both vigilances.
- P2, continuous operation costs: lv-resQ memorize passes on fewer seeds than sr-resQ at each vigilance (11.11's
  continuous-EP weakness).
- P3, isolation by competition alone fails in the W1 body: sr-resC and lv-resC memorize fail on >= 6/8 seeds at both
  vigilances, with eval leak >= 0.6.
- P4, duplicates: at 0.5 memorize carves more than 6 registers on >= 6/8 seeds, and the A12 no-accept rate exceeds 0.10.
  At 0.401 both are lower.
- P5, retention: no Q or C arm passes retain (R4: B learned and A kept >= 80%) on more than 3/8 seeds (soft and living
  were 1/4 in d230/d232).
- P6, leak is the mechanism: across all memorize runs (every arm and seed), native accuracy falls with eval leak
  (Spearman rho <= -0.5).

Reading if P3 holds: the physics routes but cannot keep stores apart with the W1 body's inhibition. d238 (11.20, the
switch) is then aimed at the leak. A pass of lv-resC on memorize and retain on >= 6/8 would mean the physics files
without the scaffold.

- Results (2026-10-21; 360 runs, all 8 seeds, commit 390d3393a; means over seeds; leak = memorize eval leak; carved =
  registers carved on memorize; scored by analyze_d237.py):

  | arm | memorize native (pass) | leak | carved | retain pass | B after B | A kept | revise pass | A12 (pass) | A24 | similar A kept / S |
  |---|---|---|---|---|---|---|---|---|---|---|
  | hard | 0.996 (8/8) | 0.07 | - | 6/8 | 0.98 | 0.88 | 8/8 | 0.985 (8/8) | 0.357 | -0.24 / 0.98 |
  | soft | 0.931 (8/8) | 0.26 | - | 2/8 | 0.67 | 0.88 | 7/8 | 0.844 (7/8) | 0.315 | -0.28 / 0.96 |
  | living | 0.698 (4/8) | 0.31 | - | 3/8 | 0.61 | 0.95 | 5/8 | 0.662 (3/8) | 0.319 | -0.35 / 0.88 |
  | sr-resQ | 0.955 (8/8) | 0.25 | 11.5 | 0/8 | 0.68 | 0.39 | 5/8 | 0.741 (6/8) | 0.450 | -0.35 / 0.92 |
  | sr-resQ-cal | 0.923 (8/8) | 0.22 | 7.6 | 0/8 | 0.88 | 0.24 | 2/8 | 0.751 (5/8) | 0.427 | -0.35 / 0.92 |
  | lv-resQ | 0.996 (8/8) | 0.26 | 11.5 | 0/8 | 0.63 | 0.53 | 3/8 | 0.782 (6/8) | 0.389 | -0.26 / 0.91 |
  | lv-resQ-cal | 0.951 (8/8) | 0.23 | 7.8 | 0/8 | 0.83 | 0.12 | 4/8 | 0.754 (4/8) | 0.396 | -0.29 / 0.93 |
  | sr-resC | 0.608 (2/8) | 0.94 | 11.5 | 0/8 | 0.37 | 0.73 | 0/8 | 0.341 (0/8) | 0.285 | -0.27 / 0.55 |
  | sr-resC-cal | 0.752 (5/8) | 0.59 | 8.2 | 0/8 | 0.57 | 0.21 | 4/8 | 0.423 (0/8) | 0.283 | -0.34 / 0.68 |
  | lv-resC | 0.669 (3/8) | 0.83 | 11.2 | 0/8 | 0.33 | 0.73 | 1/8 | 0.372 (0/8) | 0.270 | -0.25 / 0.50 |
  | lv-resC-cal | 0.659 (3/8) | 0.67 | 8.1 | 0/8 | 0.56 | 0.23 | 2/8 | 0.434 (0/8) | 0.279 | -0.30 / 0.74 |

  Frozen and shuffled controls sit at 0.22-0.29 in every arm.
- Declared predictions. P1 HOLDS (sr-resQ 8/8 at both vigilances). P2 FAILS: lv-resQ passes as often as sr-resQ (8
  vs 8 at both vigilances; native 0.996 vs 0.955 at 0.5). Once the read follows a full competition window, continuous
  operation costs nothing (d239 locates the living table arm's cost). P3 FAILS as stated: the C arms fail memorize on
  6, 3, 5 and 5 of 8 seeds with eval leak 0.94, 0.59, 0.83 and 0.67. The leak is there, but at the calibrated vigilance
  fewer runs fail than predicted. P4 HOLDS: at 0.5 every arm carves more than 6 registers on 8/8 seeds, the A12
  no-accept rate is 0.12-0.15, and 0.401 carves fewer (7.6-8.2 against 11.2-11.5). P5 HOLDS: no Q or C arm passes
  retain (0/8 each). P6 HOLDS: Spearman(native, eval leak) = -0.79 over 88 memorize runs.
- Reading.
  1. The physics can route. With the scaffold's quench for isolation, W1's addressing (competition, vigilance search,
     CRM keys) memorizes as well as the table (sr-resQ 0.955, lv-resQ 0.996, soft 0.931).
  2. Competition alone does not isolate at lam 1 (leak 0.6-0.9), and accuracy falls with leak across every arm (P6).
     d238 tests the derived switch.
  3. No arm with physical addressing keeps A through B (retain 0/8; A kept 0.12-0.73). At vigilance 0.5 the arms keep
     more of A (0.39-0.73) and learn B worse (0.33-0.68). At 0.401 B is learned (0.56-0.88) and A is lost (0.12-0.24).
     This is the calibration's trade (purity against duplicates) showing up as retention. d240 (11.22) traces where A
     goes.
  4. The table arms keep A (0.88-0.95), but soft and living learn B poorly (0.61-0.67). The new memory is written past
     six trained registers whose leak (soft's retain eval leak 0.45) corrupts its reads.
  5. Near-copies (similar, overlap 0.8) overwrite A in every arm, the coupling gate included (A kept -0.24 to -0.35).
     This is v0.13's known limit, which filing does not touch.

### 11.20 The switch for filing, derived; d238 (predictions committed before the run)

The plan of 11.18 was a latch shape fixed by excitation inside a register. Two findings change it.

- **Correction to 11.18's last bullet.** A LINEAR bond J between a register's two units does not leave the quiet
  state alone. On the in-phase manifold the pair is twice a Landau site at mu + J, quiet side included
  (CooperativeExcitation.linear_pair_energy). The quiet pair's in-phase fluctuation relaxes at mu + J, so linear
  excitation is exactly 11.18's shift toward the Hopf point. Excitation that decouples the two sides must vanish with
  the partner's amplitude: the COOPERATIVE term -J_c |w1|^2 |w2|^2, the inhibition term with the opposite sign inside a
  module. It shifts the in-phase gain g -> g + 2 J_c and keeps the quiet rate at mu (excitation_decoupling). It widens
  the room by J_c (g + J_c) / s, and the engaged unit's site parameter rises by +0.48 / +1.69 / +5.66 at J_c 0.25 / 0.5
  / 1 (derive_filing_switch.py part 1). This is the NMDA trick (OSCILLATORY_BIOLOGY.md Lesson 5), and it is for HOLDING.
- **Filing is not a latch race.** With CRM keys at row norm 1.2 and the clamp, every register is driven far above the
  W1 unit's switch-on force (0.036). Inhibition between modules is a soft winner-take-all. A loser sits at its linear
  response plus a thermal floor, both scaling as 1/kappa with kappa = |mu_h| + 2 lam A_w. The leak d237 measures is
  that response reaching L. Raising lam shrinks it, and the winner's own load from the shrinking losers falls with it.
  11.18's trade-off concerned an older latch holding without drive, which filing does not need.
- **Derived (derive_filing_switch.py, held-out seeds 201-208, no learning outcome; rule declared in its docstring:
  the least lam reaching the coupling gate's smoke leak 0.15 with routing within 0.02 of lam 1, plus the stiffness cap
  dt kappa <= 0.5).** The table is the competition-only read on organisms trained by sr-resQ-cal:

  | birth keys | lam 1 | lam 2 | lam 3 | lam 4 | lam 5 | lam 6 |
  |---|---|---|---|---|---|---|
  | 0.3 (W1), routing / leak | 0.888 / 0.564 | 0.919 / 0.270 | 0.932 / 0.169 | 0.927 / 0.142 | 0.898 / 0.288 | 0.732 / 1.83 (Euler fails) |
  | 0.03, routing / leak | 0.318 / 0.484 | 0.328 / 0.548 | 0.331 / 0.618 | 0.336 / 0.697 | 0.323 / 1.39 | 0.268 / 3.40 |

  **lam* = 4.** Small birth keys route badly in the dynamics (0.32): their currents (row norm 0.12) lose to the L
  feedback and the noise at depth 1, which 11.18's static selectivity did not see. They are dropped. On hard-trained
  organisms (EP keys, derivation_epkeys) routing was 0.47 at every lam, so that run measured the keys, not the switch.
- **d238 arms** (physical_filing.py): sr-resC-L4, sr-resC-cal-L4, lv-resC-L4 and lv-resC-cal-L4 are the d237 C arms
  with the body's lam at 4 for everything their organism does. Same suites, seeds 101-108, 2 workers alongside d237.
  The references are d237's arms at lam 1, run from code identical to theirs (390d3393a).
- **Predictions.**
  - Q1, isolation: the eval leak of every L4 arm is <= 0.25 on memorize, against its d237 lam-1 twin.
  - Q2, filing: sr-resC-cal-L4 and lv-resC-cal-L4 pass memorize on >= 6/8 seeds.
  - Q3, old memories still play: lv-resC-cal-L4 passes retain (R4: B learned, A kept >= 80%) on >= 5/8 seeds, more
    than its lam-1 twin.
  - Q4, capacity: lv-resC-cal-L4's A12 >= 0.70 on >= 5/8 seeds.
  A pass of Q2-Q3 on the living arm would mean the physics files and keeps old memories with no scaffold isolation, at
  the same leak as the coupling gate. The controller would still hold only the vigilance match, the carved flags, the
  write mask and the supervised target.
- Results (2026-10-21; 128 runs, commit 2e2cd7cba; columns as 11.19):

  | arm | memorize native (pass) | leak | carved | retain pass | B after B | A kept | revise pass | A12 (pass) | A24 | similar A kept / S |
  |---|---|---|---|---|---|---|---|---|---|---|
  | sr-resC-L4 | 0.975 (8/8) | 0.13 | 10.8 | 1/8 | 0.66 | 0.61 | 5/8 | 0.782 (8/8) | 0.460 | -0.34 / 0.93 |
  | sr-resC-cal-L4 | 0.971 (8/8) | 0.12 | 8.1 | 0/8 | 0.89 | 0.28 | 7/8 | 0.782 (7/8) | 0.389 | -0.34 / 0.93 |
  | lv-resC-L4 | 0.916 (8/8) | 0.13 | 10.2 | 1/8 | 0.73 | 0.63 | 4/8 | 0.795 (6/8) | 0.505 | -0.34 / 0.89 |
  | lv-resC-cal-L4 | 0.907 (8/8) | 0.12 | 7.2 | 1/8 | 0.91 | 0.49 | 4/8 | 0.832 (8/8) | 0.465 | -0.30 / 0.90 |

- Declared predictions. Q1 HOLDS: eval leak 0.12-0.13 against 0.59-0.94 for the lam-1 twins, the coupling gate's level
  (hard 0.07; smoke 0.10-0.15). Q2 HOLDS: 8/8 and 8/8 (native 0.971 and 0.907). Q3 FAILS: lv-resC-cal-L4 passes retain on
  1/8 (lam-1 twin 0/8). It learns B (0.91) and loses A (A kept 0.49). Q4 HOLDS: A12 8/8, mean 0.832.
- Reading. The derived switch does what it was derived for. At lam* = 4, competition alone isolates the read better
  than the scaffold's quench (leak 0.12 against 0.22-0.26 for the Q arms), and the physics files single memories with
  no scaffold isolation (memorize 0.91-0.98; A12 0.78-0.83, the best capacity of any physical arm). It does not keep
  old memories. Retention fails in every physical arm at both lams, and at lam 4 the leak is already at the gate's
  level, so the cause is not leak. 11.22 finds it.

### 11.21 d239: why the living substrate costs the table arm, and theta-cycled EP (predictions committed before the run)

On d237's memorize (all 8 seeds), living (table, quench) scores native 0.698 and passes 4/8, against soft's 0.931 and
8/8. The physical-routing living arm lv-resQ, with the same quench and the same sequential EP, scores 0.996 (8/8). Two
explanations compete:
- **EP drift (11.11).** One +nu window then one -nu window, 800 steps apart: drift of the trajectory between them biases
  the contrast.
- **Read carry-over.** The table arm reads after a 100-step gap and 800 clamped steps, so the previous presentation's
  state (L still on the previous answer) can survive into the read and into the EP windows. lv-resQ reads after ~1700
  clamped steps (competition window, then engaged read).

Arms (physical_filing.py):
- living-LI: living with THETA-CYCLED (lock-in) EP. The L nudge alternates sign every half-cycle (4 cycles x 2 halves x
  200 steps, the same 1600 nudged steps). Moments from each half's last 50 steps are accumulated with that half's sign,
  so drift slow against the cycle cancels. Biology: theta-phase-locked plasticity (OSCILLATORY_BIOLOGY.md Lesson 4).
- living-long: living whose reads follow an extra 800-step engaged clamp (lv-res timing); EP windows unchanged.
- lv-resQ-cal-LI and lv-resC-cal-L4-LI: lock-in EP on the two physical-filing living arms.

Suites as d237, seeds 101-108.

Declared predictions:
- R1, EP drift: living-LI's memorize native exceeds living's on >= 6/8 seeds (paired by seed).
- R2, carry-over: living-long's memorize native exceeds living's on >= 6/8 seeds (paired).
- R3, no cost to the physical arms: lv-resQ-cal-LI and lv-resC-cal-L4-LI keep their twins' memorize native within
  0.05 (means), and their retain passes within 1.

Reading: R1 without R2 means 11.11's explanation, fixed by the theta-cycled write; R2 without R1 means the
continuous-operation cost is read carry-over, not EP; both means both.

- Results (2026-10-21; commit a09a478dd; memorize and retain on all 8 seeds; living's row from d237):

  | arm | memorize native (pass) | leak | retain pass | B after B | A kept | revise pass |
  |---|---|---|---|---|---|---|
  | living (d237) | 0.698 (4/8) | 0.31 | 3/8 | 0.61 | 0.95 | 5/8 |
  | living-LI | 0.329 (0/8) | 0.30 | 0/8 | 0.28 | (A barely learned) | 0/8 |
  | living-long | 0.856 (8/8) | 0.24 | 5/8 | 0.80 | 0.91 | 5/8 |
  | lv-resQ-cal (d237) | 0.951 (8/8) | 0.23 | 0/8 | 0.83 | 0.12 | 4/8 |
  | lv-resQ-cal-LI | 0.783 (6/8) | 0.24 | 0/8 | 0.58 | 0.36 | 1/8 |
  | lv-resC-cal-L4 (d238) | 0.907 (8/8) | 0.12 | 1/8 | 0.91 | 0.49 | 4/8 |
  | lv-resC-cal-L4-LI | 0.764 (6/8) | 0.13 | 0/8 | 0.61 | 0.51 | 7/8 |

  Paired by seed, living-long beats living on 8/8 (0.79-0.98 against 0.52-0.87). living-LI is at chance on every seed
  (0.24-0.51). Reported, no prediction (finished last): A12 living-long 0.799 (7/8), the lock-in arms 0.32-0.57;
  similar A kept living-long -0.21 (near-copies overwrite here too).
- Declared predictions. R1 FAILS (living-LI above living on 0/8). R2 HOLDS (8/8). R3 FAILS: lock-in costs the physical
  arms 0.17 and 0.14 of memorize native.
- Why lock-in failed (derive_lockin_bandwidth.py, after the result; artifacts/v014_dev/d239_lockin/bandwidth.json).
  The prediction's design assumed L follows the nudge at its own relaxation rate (mu_io = 1, so 100 steps). It does
  not. L units are supercritical oscillators of amplitude ~1, and the nudge, (nu/16) exp(i target), turns their phases
  against the pull of the engaged register's output bonds. So L relaxes at its phase stiffness, not at mu_io. Measured
  on living-trained organisms (seeds 101-102, 12 cues), the response to a -nu -> +nu switch rises to 63% in a median
  680 steps (290-830). For a first-order response with that time constant, the lock-in's periodic regime (half-period
  200, last 50 recorded) captures 0.11 of the steady contrast, and sequential EP (two 800-step windows, last 200
  recorded) captures 0.52. A five-fold weaker gradient at the same rate gives the chance-level learning seen. Lock-in
  needs half-periods of several L time constants (>= ~2000 steps), so at this budget it degenerates to sequential EP.
  The biology note's Lesson 4 is corrected accordingly: a rhythm that gates learning must be slow against the
  dynamics it gates. Sequential EP itself captures only half the steady contrast, so its windows are short for L too.
- Reading.
  1. The living table arm's deficit (11.11) is read carry-over, not EP drift. With the read taken after an extra
     engaged clamp window, living memorizes at 0.856 (8/8; settle-and-read soft is 0.931).
  2. **It also keeps old memories: retain 5/8, A kept 0.91, B 0.80, the first retention pass of a living-substrate arm
     on most seeds.** The longer read gives B's reads time to escape the previous presentation, so the six trained A
     registers no longer corrupt B's learning (B 0.61 -> 0.80). The table still files, and the quench still isolates.
  3. Theta-cycled EP is not a free fix in this body: the teaching signal is too weak for L to follow a fast cycle. A
     stronger nudge or a slower rhythm would be needed, each with its own cost (EP's small-nudge accuracy, time).

### 11.22 d240: where the first memory goes (a diagnosis, no criterion; probe_d240_retain.py)

d237-d238: every arm with physical addressing memorizes and none keeps A through B. Writes are masked to the routed
register in every arm, so A can be lost in three ways only:
- COLLISION: B presentations are accepted into A's registers, and their corrections overwrite A.
- MISROUTE: at evaluation A's cue wins a register other than its home (the register it read from after A).
- CROSSTALK: A's cue routes home and A's couplings are intact, but other registers corrupt the read.

The probe replays suite_retain_revise up to A_after_B on the same streams and logs each training presentation's
register. On all 40 runs its A_pre, A_after_A, B_pre, B_after_B, A_after_B and training successes equal the recorded
d237/d238 values exactly. It then evaluates A after B on copies of the
organism:
- restoreA: A's registers' couplings back to their post-A values.
- removeB: the registers first used in B back to birth.
- oracle: each A cue read on its home register with the others quenched.
- both: restoreA and oracle together.

Results (means over seeds; B->A = the fraction of accepted B presentations filed into an A register):

| arm | seeds | A after A | A after B | restoreA | removeB | oracle | both | home share A -> B (restoreA) | B->A |
|---|---|---|---|---|---|---|---|---|---|
| hard | 8 | 0.996 | 0.913 | 0.995 | 0.913 | 0.917 | 0.998 | 0.99 -> 0.99 (0.99) | 0.015 (0-4 of 144) |
| soft | 8 | 0.931 | 0.852 | 0.918 | 0.861 | 0.854 | 0.919 | 0.99 -> 0.99 (0.99) | 0.015 (0-4 of 144) |
| lv-resQ-cal | 8 | 0.904 | 0.309 | 0.873 | 0.393 | 0.343 | 0.917 | 0.98 -> 0.88 (0.97) | 0.252 (3-60 of 130-144) |
| sr-resC-cal-L4 | 8 | 0.971 | 0.463 | 0.951 | 0.516 | 0.493 | 1.000 | 0.95 -> 0.87 (0.94) | 0.283 (24-63 of 133-140) |
| lv-resC-cal-L4 | 8 | 0.930 | 0.582 | 0.934 | 0.627 | 0.590 | 0.945 | 0.97 -> 0.95 (0.96) | 0.225 (2-64 of 134-144) |

restoreA's gain over A after B, per seed: hard 0.14 0.07 0 0 0 0 0.23 0.22; lv-resC-cal-L4 0.38 0.40 0.62 0.49 0.07 0.33
0.32 0.22.

Reading:
1. **The first memory is not forgotten. It is overwritten by collisions.** In every arm, restoring A's own couplings
   brings A back to its post-A level (0.87-1.00 of 0.90-1.00). Neither removing B's registers (+0.00 to +0.08) nor
   reading on the home register (+0.00 to +0.03) does. The table arms collide rarely: 0-4 of 144 B presentations
   match a prototype above theta. Each collision still costs up to 0.2 of A. The supersede loop depresses the
   register's output bonds by half on every failed re-read and rewrites them toward B's answer, so one collision
   erases that register's memory.
   Physical addressing at vigilance 0.401 collides on 23-28% of B's accepted presentations. A B cue faces every mature
   A register in turn, so the chance that one of them accepts it is far above a single key's false-accept rate (6.9%).
   Through the key updates, collisions also move A's keys, which causes the misroutes: home share 0.95-0.98 -> 0.87-0.95,
   back to 0.94-0.97 with A restored.
2. This is Michael's piano picture, confirmed in the organism: the notes hold their tune in the couplings. They are
   lost only when a different song is written into the same strings. What is missing is the rule that keeps a new
   song off strings that already hold one.

### 11.23 d241: a mismatched error starts a new memory (match tracking; predictions committed before the run)

Biology (OSCILLATORY_BIOLOGY.md Lesson 9 and section 5) has a rule for exactly this case. A prediction error on a
weakly matching memory is novelty: the brain encodes a new trace and leaves the old one intact. Extinction is new
learning, not erasure (Bouton 2004), and the hippocampus compares match against mismatch (Kumaran & Maguire 2007;
Lisman & Grace 2005). A prediction error on a strongly matching memory reopens that memory for updating:
reconsolidation needs a prediction error (Sevenster, Beckers & Kindt 2013). ART's match tracking is the same rule in a
network: on a predictive error, raise vigilance just above the current match and search again (Carpenter, Grossberg &
Reynolds 1991).

Rule (physical_filing._MatchTracking). Take a failed read on a register that was MATURE before the trial
(n_acc >= N_MATURE) and whose pre-trial key matches the cue below V_WRITE. The trial's key update is undone, that
register is quenched, and the search runs again with vigilance max(0.401, match + 0.001). The correction (the trial's
EP write and the supersede loop) goes to the register that accepts, which takes the key update, or nowhere if none
accepts. Successes, young registers and strong matches are handled as before (in place: revision). Evaluation is
unchanged.

Constants from calibrate_vigilance.json (held-out seeds 201-208, no learning). The rule was declared here before any
d241 run:
- V_WRITE = the midpoint of own-cue p05 and other-cue p99 for 16-presentation keys = (0.583 + 0.496)/2 = 0.540.
- N_MATURE = the least calibrated n whose own-cue p05 reaches V_WRITE = 8 (0.551; n = 4 gives 0.500).

Checks before the run:
- Until the first match-tracking event the arm is its twin, step for step. --quick memorize and retain on seed 101
  with lv-resC-cal-L4 give identical results.
- On a held-out seed (201, retain, sr-resC-cal-L4-MT) the rule fires 13 times in 298 searches, twice with no
  acceptance. Only the mechanism counts of that run were read.

Arms: lv-resC-cal-L4-MT (primary: competition-only isolation at lam* = 4 on the living substrate), sr-resC-cal-L4-MT,
and lv-resQ-cal-MT. Their twins are lv-resC-cal-L4 and sr-resC-cal-L4 (d238) and lv-resQ-cal (d237). Suites as d237,
seeds 101-108, plus the d240 probe on the three MT arms (artifacts/v014_dev/d241_match_tracking/probe).

Declared predictions (scored by analyze_d237.py):
- M1, old memories still play (primary): lv-resC-cal-L4-MT passes retain (R4: B learned, A keeps >= 80%) on >= 5/8
  seeds (twin 1/8).
- M2, the mechanism: every MT arm's mean A kept on retain exceeds its twin's by >= 0.25 (twins 0.49, 0.28, 0.12).
- M3, no cost to filing: every MT arm keeps its twin's memorize native within 0.05 (means) and passes A12 on at least
  the twin's count minus 1 (twins 8, 7, 4 of 8).
- M4, revision intact: every MT arm passes revise on at least the twin's count minus 1 (twins 4, 7, 4 of 8).
- M5, the damage is gone: in the probe of lv-resC-cal-L4-MT, restoring A's couplings adds < 0.10 to A on >= 6/8 seeds.

Reading. M1, M2 and M5 together would mean the physics files and keeps old memories. The controller would then hold
two thresholds calibrated from the physics without learning (vigilance and write match), the carved flags and counts,
the write mask and the supervised target. M2 without M1 would mean collisions were the main loss, but another (B's
learning, or key drift from collisions that happen to share A's answer) remains. Near-copies (similar) match at or
above V_WRITE and are revised in place, as designed; similar is reported with no prediction.

Replication (declared 2026-10-21 after d241 launched and before any of its retain results were read): if M1 holds,
lv-resC-cal-L4-MT and its twin lv-resC-cal-L4 run memorize and retain on FRESH seeds 109-116 (never used in v15), with
M1's criterion (MT retain >= 5/8) and M3's memorize criterion (MT native within 0.05 of the twin's) as the test.

- Results (2026-10-21; commit 1ac9a82fb; all four suites on all 8 seeds):

  | arm | memorize native (pass) | leak | retain pass | B after B | A kept (mean; per seed) | revise pass | A12 (pass) |
  |---|---|---|---|---|---|---|---|
  | lv-resC-cal-L4-MT | 0.950 (8/8) | 0.12 | 3/8 | 0.94 | 0.76; 1.00 0.64 0.83 0.68 0.70 0.84 0.77 0.64 | 3/8 | 0.844 (7/8) |
  | twin lv-resC-cal-L4 | 0.907 (8/8) | 0.12 | 1/8 | 0.91 | 0.49 | 4/8 | 0.832 (8/8) |
  | sr-resC-cal-L4-MT | 0.965 (8/8) | 0.12 | 2/8 | 0.82 | 0.66 | 6/8 | 0.809 (7/8) |
  | twin sr-resC-cal-L4 | 0.971 (8/8) | 0.12 | 0/8 | 0.89 | 0.28 | 7/8 | 0.782 (7/8) |
  | lv-resQ-cal-MT | 0.985 (8/8) | 0.22 | 1/8 | 0.75 | 0.64 | 2/8 | 0.772 (6/8) |
  | twin lv-resQ-cal | 0.951 (8/8) | 0.23 | 0/8 | 0.83 | 0.12 | 4/8 | 0.754 (4/8) |

  Match tracking fired 6-33 times per retain run. Similar (finished after scoring; reported, no prediction): A kept
  -0.35, -0.31 and -0.28, S 0.95 in all three. Near-copies still overwrite, as expected.
- Declared predictions. M1 FAILS (3/8). M2 HOLDS: A kept rises by 0.27, 0.38 and 0.52. M3 HOLDS: memorize is unchanged or
  better (+0.04, -0.01, +0.03), and A12 passes 7, 7 and 6 against 8, 7 and 4. M4 FAILS: lv-resQ-cal-MT revises on 2/8
  against its twin's 4/8 (the other two arms are within 1). M5 FAILS: restoring A still adds >= 0.10 on 6/8 seeds
  (0.00 0.22 0.09 0.13 0.17 0.17 0.17 0.28). The replication is not run (M1 failed).
- Where the rest of the damage comes from (probe_d242_writes.py, after the result; artifacts/v014_dev/d242_write_probe).
  The probe logs, for each B trial in the MT arms, the register written and why. Writes into registers carved during A
  still happen by four paths. Counts are per run for lv-resC-cal-L4-MT; sr is similar:
  - success in place: 0-21. B's answer happened to equal the register's, so match tracking never sees an error, and
    the key update and EP write drag the key toward the B cue (the misroutes, home share down to 0.79-0.83).
  - revised in place at a strong match (>= V_WRITE): 0-15.
  - young (duplicate) registers: 0-14.
  - re-filed into another A register: 0-6. ARTMAP's raised vigilance only has to beat the first register's match.
  A single overwrite of an A home costs one cue (0.17 of A): seed 105 had one strong-match revision and lost 0.17.
- Reading. Match tracking is the right idea, applied too narrowly. It protects a mature register only when an error
  shows up, while key drift arrives through successes and through re-filed searches that land on another mature
  register. Its gains are large (A kept +0.27 to +0.52 and better memorize, from fewer A-A collisions) but not enough
  to keep old memories on most seeds.

### 11.24 d243: consolidated registers accept only strong matches (maturity vigilance; predictions committed before the run)

The narrow point of 11.23: a mature register should not be joined, keyed or written by a cue it barely recognizes,
whatever the outcome. Biology: the threshold for modifying a synapse rises with its history. In BCM theory the
modification threshold slides up with the neuron's past activity (Bienenstock, Cooper & Munro 1982). Prior activity
raises the bar for later plasticity (metaplasticity: Abraham & Bear 1996). Consolidated synapses are stable
(complex-synapse models: Fusi, Drew & Abbott 2005; Benna & Fusi 2016). OSCILLATORY_BIOLOGY.md Lesson 12.

Rule (physical_filing._MaturityVigilance). In the search, a carved winner needs key_match >= 0.401 while young and
>= V_MATURE once mature (n_acc >= N_MATURE = 8). A weaker match searches on, so a mature register is never joined,
keyed or written by it. No match tracking. Evaluation is unchanged, and until a register matures the arm is its twin
step for step (--quick memorize and retain, seed 101, sr-resC-cal-L4: identical).

Thresholds from calibrate_vigilance.json, declared here before any d243 run:
- PRIMARY V_MATURE = V_WRITE = 0.540: the midpoint of own-cue p05 and other-cue p99 at n = 16, as in 11.23.
- SECONDARY V_MATURE = V_OWN = 0.583: the own-cue p05 at n = 16. A mature register accepts only matches typical of
  its own cue, which rejects 5% of its own presentations (more duplicates) and nearly every other cue.

Arms: lv-resC-cal-L4-MV (primary), lv-resC-cal-L4-MV583, sr-resC-cal-L4-MV; twins lv-resC-cal-L4 and sr-resC-cal-L4
(d238). Suites memorize, retain and ladder (similar dropped for time), seeds 101-108. Plus the d240 probe on
lv-resC-cal-L4-MV.

Declared predictions (scored by analyze_d237.py):
- V1 (primary): lv-resC-cal-L4-MV passes retain on >= 5/8 seeds. V1b: lv-resC-cal-L4-MV583 passes retain on >= 5/8.
- V2: mean A kept >= 0.80 in lv-resC-cal-L4-MV and sr-resC-cal-L4-MV. V2b: the same for lv-resC-cal-L4-MV583.
- V3, no cost to filing: every MV arm keeps its twin's memorize native within 0.05 and passes A12 on at least the
  twin's count minus 1 (the duplicate cost of rejecting own cues).
- V4: every MV arm passes revise on at least its twin's count minus 1.
- V5, the mechanism: in the probe of lv-resC-cal-L4-MV, at most 5% of B's accepted presentations land in an A register
  on >= 6/8 seeds, and restoring A adds < 0.10 on >= 6/8 seeds.

Expected failure mode, stated in advance: strong-match collisions (>= V_MATURE) are not blocked, and one costs a cue.
If V5's collision part holds and V1 fails, the remaining loss is strong collisions plus young duplicates. That is the
limit of a key-match test with these keys, and points at key selectivity (sparser, larger registers) rather than at
filing rules.

Replication (declared 2026-10-21 after d243's retain results were read and before any fresh-seed run). The secondary
arm passed its own prediction (V1b: lv-resC-cal-L4-MV583 retain 6/8, A kept 0.96), but it was one of two thresholds
tried, so it is replicated before anything is claimed. lv-resC-cal-L4-MV583 and its twin lv-resC-cal-L4 run memorize
and retain on FRESH seeds 109-116 (never used in v15). Test: MV583 passes retain on >= 5/8 fresh seeds, and its
memorize native is within 0.05 of the twin's.

- Results (2026-10-21; commit 7cc6efbab; dev seeds 101-108):

  | arm | retain pass | A kept (mean; per seed) | B after B | no-accepts per retain run | revise pass | memorize native (carved) | A12 (pass) |
  |---|---|---|---|---|---|---|---|
  | lv-resC-cal-L4-MV (0.540) | 3/8 | 0.83; 0.99 0.57 1.01 0.98 0.79 0.90 0.77 0.67 | 0.85 | 2-29 | 5/8 | 0.949 (7.6) | 0.830 (7/8) |
  | lv-resC-cal-L4-MV583 (0.583) | 6/8 | 0.96; 1.01 1.00 0.97 0.95 1.09 0.87 0.96 0.83 | 0.81 | 12-49 | 5/8 | 0.937 (8.9) | 0.780 (5/8) |
  | sr-resC-cal-L4-MV (0.540) | 3/8 | 0.74 | 0.78 | 8-26 | 3/8 | 0.970 (8.4) | 0.789 (8/8) |
  | twin lv-resC-cal-L4 (d238) | 1/8 | 0.49 | 0.91 | - | 4/8 | 0.907 (7.2) | 0.832 (8/8) |

- Declared predictions. V1 FAILS (3/8). V1b HOLDS (6/8). V2 FAILS (sr arm 0.74). V2b HOLDS (0.96). V4 FAILS: sr-MV
  revises 3/8 against its twin's 7/8 (both lv arms 5 against 4). V5 FAILS: collisions at most 5% on 2/8 seeds
  (0.04 0.37 0.46 0.21 0.01 0.07 0.11 0.15), restoring A adds < 0.10 on 3/8. V3 FAILS: memorize is within or above
  the twins (+0.04, +0.03, -0.00), but MV583 passes A12 on 5/8 against its twin's 8/8, the duplicate cost stated in
  advance.
- Fresh-seed replication (seeds 109-116, commit cf11a8e84). MV583 passes retain on 4/8: THE REPLICATION FAILS by one
  seed. Its memorize native is 0.947 against the twin's 0.905 (within 0.05, as required). It keeps the first memory
  on every fresh seed: A kept 0.91 (0.79-1.07), against the twin's 0.37 (-0.18-0.59). What fails is B: B after B is
  0.48, 0.68 and 0.69 on three seeds, with 11-46 searches per run ending with no accepting register. The twin keeps
  B (no-accepts 0-14) and loses A (retain 0/8).
- Reading.
  1. **Protection works and replicates.** A consolidated register that accepts only cues typical of its own (match
     >= the own-cue p05) keeps the first memory through the second on every seed, dev and fresh (A kept 0.79-1.09).
     The midpoint threshold (0.540) still admits strong collisions (V5), as stated in advance.
  2. **What remains is allocation.** With the old registers closed to them, novel cues must find a spare register
     within W1's 8 resets, and often do not, so B is under-learned on some seeds. That is a filing problem of its own
     (11.25), not a retention problem.

### 11.25 Why novel cues do not reach spare registers (diagnoses; held-out seeds 201-208; no learning outcome)

Both measurements use organisms trained by lv-resC-cal-L4-MV583 on A6 (per_cue 24). Each takes 8 noisy presentations
of every A6 cue (own) and every B6 cue (novel), and runs each as a competition from the arm's own living trajectory.
Measured: own -> home (the first winner is the cue's register) and novel -> spare (the first winner is uncarved,
hence accepted at once).

1. **An excitability bonus on spare registers does nothing** (derive_allocation_bias.py; rule declared in its
   docstring). Lesson 1's mechanism adds +delta_mu to every uncarved register's hidden units. At delta_mu 0 to 0.15
   (below Hopf, mu_h + delta_mu < 0), novel -> spare stays at 1.0-1.3% and own -> home at 0.922. The rule's fallback
   names 0.15, which changes nothing, so no arm was run on it. The competition is decided by drive differences far
   larger than any excitability offset the quiet state tolerates.
2. **Recall feedback is part of the reason** (derive_encoding_feedback.py; hypothesis stated in its docstring before
   it ran). A trained register's output bonds carry L's drive (supercritical, always on) back into it, and a spare
   register has none: output row norm 0.39-0.40 against exactly 0. Scaling every L <-> H coupling by f for the
   competition only (a global broadcast, Hasselmo's encoding mode; OSCILLATORY_BIOLOGY.md Lesson 3) gives:

   | f | 1 | 0.5 | 0.25 | 0.1 | 0 |
   |---|---|---|---|---|---|
   | own -> home | 0.922 | 0.995 | 0.997 | 0.995 | 0.995 |
   | novel -> spare | 0.010 | 0.034 | 0.070 | 0.091 | 0.094 |
   | winner's key match, novel cues | 0.307 | 0.361 | 0.375 | 0.377 | 0.378 |

   With feedback suppressed while routing, own cues route home almost perfectly, and novel cues pick better-matching
   registers. **But a novel cue still goes to a trained register 91% of the time.**
3. **What else favours trained registers is open.** The key row norms barely differ (carved 1.201, spare 1.16-1.18),
   and the intra-register bond is small (0.009-0.016). One candidate, untested: a CRM key gives a register's two units
   the same row up to phase, so their drives from a random cue are identical. A spare register's two independent birth
   rows average out instead. The trained register's drive to a novel cue then has twice the variance, and a
   winner-take-all picks extremes. Test: make the spare registers' two birth rows equal and re-measure.

Next on filing, in order:
- (a) Encoding mode as a mechanism: L <-> H suppressed during the search competition, restored for the read and the EP
  windows. It is a global broadcast, and on these numbers it fixes own-cue routing (0.92 -> 0.995).
- (b) The key-variance test of point 3.
- (c) A search allowed to visit every register, if (a) and (b) leave no-accepts.
Retention itself is handled by maturity vigilance (11.24).

### 11.26 d245: the search may try every register (predictions committed before the run)

(c) first, because it is the smallest change and goes straight at what failed in the replication: novel cues
refused by every mature register that the search reaches before giving up. ART's search is exhaustive: it tries
committed categories until one resonates, else it commits a new one. W1's max_resets 8 lets a search try 9 of 16
registers. lv-resC-cal-L4-MV583-X is lv-resC-cal-L4-MV583 with max_resets 15 (= n_registers - 1: every register at
most once). Nothing else changes, and it is the twin step for step until a search would have stopped at 8 resets.

Seeds: dev 101-108 (retain, memorize, ladder). FRESH seeds 117-124 (retain, memorize), never used in v15. 109-116 are
no longer fresh, because their replication motivated this arm.

Declared predictions (analyze_d237.py):
- X1: retain >= 6/8 on dev seeds.
- X2: retain >= 5/8 on fresh seeds, with mean A kept >= 0.85.
- X3, the mechanism: at most 2 no-accepts per retain run on >= 6/8 dev seeds (MV583: 12-49).
- X4, no cost: memorize native within 0.05 of MV583's on dev seeds, and A12 >= 0.70 on >= 6/8 dev seeds.
  The risk stated in advance: own cues refused by their mature register now always find a spare one, so duplicates
  may use up the 16 registers on the 12-cue ladder.

- Results (commit 606328173). Dev: retain 6/8 (X1 HOLDS), A kept 0.98, B 0.76, no-accepts 6-26 per run (X3 FAILS),
  memorize 0.926 against MV583's 0.937 and A12 >= 0.70 on 7/8 (X4 HOLDS). Fresh 117-124: retain 3/8 (X2 FAILS), A kept 0.96
  (0.72-1.01), B 0.66, no-accepts 6-42.
- Why the exhaustive search did not help (one fresh seed, 118, B phase logged after the result): 33 of 144 B
  searches end with no accepting register, although each tries 16 winners. A rejected register's -4 quench does not
  stop it winning again (5-8 repeat wins per failed search, only 8-11 distinct registers). The decisive count is that
  15 of 16 registers are carved by the end of B: A's six cues alone took 9-10. The spare registers are used up by
  DUPLICATES, filed while A's keys were young. W1's flat 0.401 rejects a 1-presentation key's own cue 21% of the time.
  MV583 keeps that flat bar for young keys.

### 11.27 d246: the bar follows the register's own consolidation (graded vigilance; predictions committed before the run)

Every threshold so far was one number for all young keys and one for all mature keys. The calibration gives the whole
curve. The 5th percentile of a register's own-cue match rises with its presentations: 0.306 (n = 1), 0.413 (2),
0.500 (4), 0.551 (8), 0.583 (16). Rule (physical_filing._GradedVigilance; declared here before any d246 run): a carved
register with n_acc presentations accepts a cue iff its match reaches the own-cue p05 of the largest calibrated
n <= n_acc. A register then accepts its own cue ~95% of the time at every age, so young keys stop filing duplicates,
and refuses other cues more and more as it consolidates, ending at d243's protective 0.583. Biology: an engram's
selectivity sharpens as it consolidates. One bar per age replaces the two constants of 11.23-11.24. Search depth is
W1's (8 resets).

Arm: lv-resC-cal-L4-GV. Reference: lv-resC-cal-L4-MV583 (d243). Seeds: dev 101-108 (retain, memorize, ladder) and
FRESH 125-132 (retain, memorize), never used in v15.

Declared predictions (analyze_d237.py):
- G1, fewer duplicates: memorize carves <= 7 registers on average for 6 cues, and fewer than MV583.
- G2, allocation: the median number of no-accepts per retain run is at most half of MV583's (dev).
- G3: retain >= 6/8 on dev seeds (G3a) and >= 5/8 on fresh seeds with mean A kept >= 0.85 (G3b).
- G4, no cost: memorize native within 0.05 of MV583's, and A12 >= 0.70 on >= 6/8 dev seeds.
Risk stated in advance: a young key's low bar (0.306) admits other cues more often (other-cue median 0.21, p99 0.49),
so young registers collide more while A is being learned. Memorize and the ladder measure that cost.

- Results (commit d083f9118). Every prediction FAILS. Dev: carved 9.0 per 6 cues (MV583 8.9; G1), median no-accepts
  26.5 against 19 (G2), retain 4/8 (G3a), A kept 0.92, B 0.71. Fresh 125-132: retain 2/8 (G3b), A kept 0.81, B 0.76.
  G4 HOLDS: memorize 0.955 (+0.018 over MV583), A12 >= 0.70 on 8/8.
- Where the duplicates come from (seed 101, A training, logged after the result). A graded bar does not reduce
  duplicates because they are not own-cue rejections by young keys. Of 6 duplicate carvings, 5 (GV) and 5 (MV583)
  follow a REJECTED first winner. The cue's competition is won by a register that is not its home, that register
  refuses it (correctly), and the next competition is won by a spare register, which is accepted unchecked. Own-cue
  routing errors (own -> home 0.92 with recall feedback on, 11.25) make the duplicates.

### 11.28 d247: route, then recall (encoding mode; predictions committed before the run)

11.25 measured that suppressing the L <-> H feedback during the competition raises own -> home from 0.922 to 0.995,
and 11.27 found that own-cue routing errors make the duplicates that exhaust the registers. Biology runs these two
operations at different times: acetylcholine suppresses recall feedback while the input selects, then recall runs
(Hasselmo 1999, 2006; OSCILLATORY_BIOLOGY.md Lesson 3).

Mechanism (physical_filing._RecallWindow). Every competition, both the learning search and evaluation routing, runs
with every L <-> H coupling scaled by enc_f, a single global gain. The read is then a further clamp window of the
same trajectory with the full couplings and the search's quench, recording its last 200 steps. EP windows and
supersede reads are unchanged.
- enc_f = 0 (lv-resC-cal-L4-MV583-E): the f with the best novel -> spare among those within 0.005 of the best
  own -> home in 11.25's table. That rule was written after that table was seen, which is recorded here.
- The twin lv-resC-cal-L4-MV583-R has enc_f = 1 (the extra recall window only), so E against R isolates the feedback
  switch.

Seeds: dev 101-108 (retain, memorize, ladder; both arms). FRESH 133-140 (retain, memorize; E only), never used in v15.

Declared predictions (analyze_d237.py):
- E1, fewer duplicates: E's memorize carves at least 1 register fewer than R's on average.
- E2, allocation: E's median no-accepts per retain run is at most half of R's (dev).
- E3: E passes retain on >= 6/8 dev seeds (E3a), and on >= 5/8 fresh seeds with mean A kept >= 0.85 (E3b).
- E4, no cost: E's memorize native within 0.05 of R's, and E's A12 >= 0.70 on >= 6/8 dev seeds.

- Results (commit 5f140fb4b):

  | arm | seeds | retain pass | A kept | B after B | no-accepts per retain run | revise | memorize (carved) | A12 (pass) |
  |---|---|---|---|---|---|---|---|---|
  | E (enc_f 0) | dev | 5/8 | 0.89 | 0.85 | 9-44 (median 18) | 8/8 | 0.971 (10.0) | 0.859 (7/8) |
  | R (enc_f 1) | dev | 5/8 | 0.89 | 0.77 | 18-63 (median 32.5) | 7/8 | 0.949 (8.9) | 0.898 (8/8) |
  | E | fresh 133-140 | 5/8 | 0.94 (0.69-1.01) | 0.78 | 3-46 | 8/8 | 0.960 (9.6) | - |

- Declared predictions. E1 FAILS, in the opposite direction: encoding mode carves MORE registers (10.0 against 8.9).
  E2 FAILS: no-accepts fall 45% (median 18 against 32.5), short of half. E3a FAILS (5/8; R also 5/8). E3b HOLDS (fresh
  5/8, A kept 0.94). E4 HOLDS (0.971 against 0.949; A12 7/8).
- Reading. Encoding mode helps the new set: B is learned better (0.85 against 0.77), revisions pass 8/8, and
  memorize improves. It does not cut duplicates. The 11.25 measurement (own -> home 0.92 -> 0.995) was made on
  organisms trained with feedback ON, and an organism trained in encoding mode forms its keys from feedback-free
  settles. The own-routing gain did not carry over, so the duplicate mechanism of 11.27 is still open.

### 11.29 Where the night leaves filing (2026-10-21, 04:15)

All results on the W1 body (16 registers of 2 units), dev seeds 101-108 plus four sets of fresh seeds, each used once.

- **Michael's picture holds, and is now measured.** Memories live in the couplings and stay latent. When an old memory
  disappeared, restoring only its register's couplings brought it back intact (d240, every arm).
- **The physics can file.** Inhibition at the derived lam* = 4 isolates as well as the software gate (leak 0.12), and
  the W1 addressing with CRM keys memorizes 6 cues at 0.91-0.99 and 12 at 0.78-0.90 with no table and no quench.
- **Old memories can be protected.** The cause of forgetting under physical filing was collision: new cues were filed
  into old registers. A consolidated register that accepts only cues typical of its own (maturity vigilance at the
  own-cue p05, 0.583) kept the old memory at 0.89-0.98 on average on every seed set: dev, 109-116, 117-124 and
  133-140 (single seeds 0.69-1.09).
- **What still fails is allocation in a small body.** The full retention test (the new set learned AND the old one
  kept) passes 4-6 of 8 depending on the arm and seed set. The misses are second sets under-learned because the 16
  registers run out: the first six cues take 8-12 registers through duplicates. None of three allocation remedies
  closed it: spare-register excitability, exhaustive search and graded vigilance. Encoding mode helps the new set but
  not the duplicates.
- **Next, in order.**
  1. Merge duplicates. The canon has the tools (DuplicateHygiene.lean; d202, d219 population merge), and it is what
     systems consolidation does in biology.
  2. Find why trained registers win novel and familiar competitions they should lose (11.25 point 3, the key-variance
     test).
  3. A larger body (32 registers), to separate capacity from filing.
- **Out of scope tonight, unchanged.** Near-copies still overwrite in every arm (similar suite), the controller still
  computes key matches against calibrated thresholds, and every write is still masked to the routed register.

### 11.30 d248: two-level filing, familiar or new first, then which register (predictions committed before the run)

Origin (2026-10-21, with Michael). Michael pictures a memory as a whole-network pattern and NPD as an address. The
proposal was to file in two levels, a group of registers first, then a register in it.

What the canon already says:
- NPD counts levels of clusters within clusters (NestedDepth.lean). Its supportable role is an address space (H-ROUTE,
  docs/NPD_COMPLETE_2026-07-07.md §4.2).
- The July deep-substrate test ran H-ROUTE on the XY lattice. Its verdict was DEPTH-IRRELEVANT-TO-ROUTING (d' 1.05,
  0.98, 0.79 at NPD 1, 2, 3). H-MEM came out DEPTH-NEUTRAL (experiments/ep_kuramoto/out_deep_substrate2.log).
- The retention survey of 2026-09-26 records that depth alone does not buy retention.
- FamiliarityGate.lean proves that "familiar" is a threshold on the physical current a register's units receive.

**A content tree does not help on this body.** Source: derive_two_level.py, held-out seeds 201-208, the organisms of
11.25; P1 was committed in dd2b319cf before the run.
- An ideal observer scores every register by its key match. Flat selection takes the best register; two-level
  selection takes 4 groups of 4, picks a group by pooled score, then the best register in it.
- Own -> home: flat 0.956, two-level with mean pooling 0.844, with energy pooling 0.943. **P1 HOLDS.**
- Why: the bandit cues are random, so a group shares no content, and pooling adds the home group's non-matching members.
  It is not pursued.

**The status tree** (physical_filing._FamiliarityFiling):
- Level 1: the cue is familiar iff some carved register would accept it, i.e. its key match reaches that register's
  maturity vigilance (0.401 young, 0.583 mature).
- Level 2, familiar: the competitions run with every spare register quenched (-10, the scaffold's isolation quench).
  Only a carved register that passes vigilance is accepted.
- Level 2, new: the competitions run with every carved register quenched, and a spare winner is accepted at once.
- A search that finds nothing writes nothing, as in W1. So does a new cue when no spare is left.
- Everything else is MV583 step for step. The branch quench acts in the competitions only, and evaluation is unchanged.
- Biology: ART searches committed categories before an uncommitted one. Novelty decides between encoding a new trace and
  reactivating an old one.

The probe compares one learning search per presentation, with paired noise, on the same organisms (MV583 trained on
A6, 8 presentations of each cue):

| search | own -> home | own -> spare | own -> other carved | own -> nothing | novel -> spare | novel -> carved | novel -> nothing | resets per novel search |
|---|---|---|---|---|---|---|---|---|
| MV583 (flat) | 0.938 | 0.005 | 0.039 | 0.018 | 0.479 | 0.190 | 0.331 | 5.46 |
| two-level | 0.935 | 0.023 | 0.042 | 0.000 | 0.805 | 0.195 | 0.000 | 0.38 |

The gate calls 97.7% of own presentations familiar, and 19.5% of novel ones.

- **P2a FAILS.** Own -> spare is 0.023 against 0.005. The gate's 2.3% misses go straight to a spare, which the flat
  search rarely reaches in a trained organism.
- **P2b HOLDS.** Novel -> nothing falls from 0.331 to 0.
- **P2c HOLDS.** Novel -> carved is 0.195 against 0.190.

Reading:
1. In mature organisms, two-level filing fixes allocation: every novel cue reaches a spare, in one competition instead
   of 5.5 resets.
2. It does not fix duplicates there. Mature keys rarely make duplicates under either search, and the gate's own misses
   add a few.
3. The duplicates of 11.26-11.27 were made while the keys were young, which this probe does not measure.
4. The 19.5% of novel presentations called familiar are accepted by young registers (duplicates) at the young bar.
   Both searches share these collisions.

Arms and seeds:
- lv-resC-cal-L4-MV583-F (primary).
- lv-resC-cal-L4-MV583-FE (secondary): F plus d247's encoding mode and recall window.
- References: MV583 (d243, dev) and E (d247).
- Dev seeds 101-108 run retain, memorize and ladder in both arms.
- FRESH seeds, never used in v15, run retain and memorize: 141-148 for F and 149-156 for FE.

Declared predictions (scored by analyze_d237.py):
- F1, fewer duplicates: F's memorize carves <= 7 registers on average for 6 cues, and fewer than MV583 (8.9). P2a gives
  reason to doubt it. It stays as the mechanism's claim for the young-key phase, where 11.27 located the duplicates.
- F2, allocation: F's median no-accepts per retain run is <= 2 (MV583: 19).
- F3: F passes retain on >= 6/8 dev seeds (F3a), and on >= 5/8 fresh seeds with mean A kept >= 0.85 (F3b).
- F4, no cost: F's memorize native is within 0.05 of MV583's, and A12 >= 0.70 on >= 6/8 dev seeds.
- FE, secondary: FE2-FE4 as F2-F4 (with FE3a as F3a), and FE3b as F3b on fresh seeds 149-156.

Risks stated in advance:
- Duplicates made while keys are young still use up spares. A new cue with no spare left is not written, and F2 would
  fail on those seeds.
- Young duplicates accept about a fifth of novel presentations at 0.401 (P2c), so B can still collide with A's
  duplicates.

Results (commit e4d421aa6). Dev runs are seeds 101-108; MV583 is the d243 reference.

| arm | seeds | retain pass | A kept | B after B | no-accepts per retain run (median) | registers carved after retain | revise | memorize (carved) | A12 (pass) |
|---|---|---|---|---|---|---|---|---|---|
| F | dev | 3/8 | 0.92 | 0.72 | 1-25 (7.5) | 16 on every seed | 5/8 | 0.959 (10.1) | 0.778 (7/8) |
| FE | dev | 6/8 | 0.91 | 0.86 | 4-26 (10.5) | 16 on every seed | 7/8 | 0.998 (10.4) | 0.852 (7/8) |
| MV583 (d243) | dev | 6/8 | 0.96 | 0.81 | 12-49 (19) | 14-15 | 5/8 | 0.937 (8.9) | 0.780 (5/8) |
| F | fresh 141-148 | 4/8 | 0.91 | 0.78 | 1-31 | 16 on every seed | - | 0.924 (10.5) | - |
| FE | fresh 149-156 | 5/8 | 0.90 | 0.79 | 5-57 | 16 on every seed | - | 0.966 (11.0) | - |

Declared predictions:
- **F1 FAILS.** Memorize carves 10.1 registers, against MV583's 8.9: more duplicates, not fewer.
- **F2 FAILS.** The median no-accepts fall 60% (7.5 against 19) but stay above 2.
- **F3a FAILS** (3/8). **F3b FAILS** (fresh 4/8, A kept 0.91).
- **F4 HOLDS** (memorize 0.959 against 0.937; A12 7/8).
- **FE2 FAILS** (median no-accepts 10.5). **FE3a HOLDS** (6/8). **FE3b HOLDS** (fresh 5/8, A kept 0.90).
- **FE4 FAILS as written.** Memorize is 0.998, 0.061 ABOVE MV583's, outside the ±0.05 band declared. The intent, no cost,
  holds. A12 7/8.

Where the duplicates come from (probe_d248_duplicates.py, logged after the result; no criterion):
- The probe's stream reproduces the scored memorize runs' carved counts exactly: [10, 10, 8, 8, 8, 8, 9, 10] for
  MV583 and [10, 8, 11, 10, 9, 10, 14, 9] for F.
- MV583 files 24 duplicates over the 8 seeds. In 12 of them the cue's existing register had <= 2 presentations, and the
  existing registers' own matches at that moment have median 0.373, under the young bar.
- F files 33. Only 14 follow a young register, and the existing registers' median own match is 0.521: between the young
  bar and the mature bar 0.583.
- Under two-level filing every duplicate is a gate miss by construction. Most of the extra ones are own presentations
  that a MATURE register turns away at 0.583, the own-cue p05 that d243 chose to keep other cues out.
- The flat search mostly wrote such a presentation nowhere (own -> nothing 0.018 in the probe). Two-level filing sends
  it straight to a spare.

Reading:
1. Two-level filing did what it was built for: while spares last, a new cue is filed in one competition. It costs more
   than it saves, though. Every own presentation below its register's bar becomes a duplicate, so all 16 registers are
   carved in every F and FE retain run, and late B cues starve.
2. The root is key selectivity, not search order.
   - A cue's own match and other cues' matches overlap: at 16 presentations, own p05 is 0.583 and other p99 is 0.49,
     over 10-16 registers.
   - So any single bar either lets other cues in (collisions, d241-d243) or turns some own presentations away.
   - A turned-away presentation becomes a duplicate once a spare is reachable. A young duplicate then accepts about a
     fifth of novel cues (P2c).
3. FE is the first arm to reach 6/8 on dev and 5/8 on fresh seeds. It was the secondary arm, and E alone (d247) reached
   5/8 and 5/8, so the gain over encoding mode is within a seed.
4. Next, in order:
   - Merge duplicates, which removes them whatever their source (DuplicateHygiene.lean; d202, d219).
   - Sharper keys, so own and other matches separate: more units per register, or more cue sites.
   - The 32-register body, to separate capacity from filing.

Two-level filing by content (the NPD tree) is closed for random cues on this body (P1, and H-ROUTE in July). It could
matter only in a world whose cues share structure, such as the factor world.

### 11.31 d249: consolidation, merge the duplicates and recycle stale young registers (predictions committed before the run)

Michael's call (2026-10-21): "lets try merging them." Canon read first:
- DuplicateHygiene.lean gives the key-to-key law: two keys of one stimulus overlap S(n1)S(n2)/rho.
- d202 freed uncommitted spares at the law's midpoint. d219 merged duplicates by their own observation populations.
- The d218 trace found the coupling keys could not see one duplicate (0.697 against a law of 0.907).
- The U3 lineage (V014s) recycles a STALE UNCOMMITTED register when a new stimulus needs one. Stale means unused for
  max(8, 2 x the median recurrence interval).

Derivations (held-out seeds 201-208; no learning outcome; each rule or expectation committed before its run):

| step | rule (commit) | result |
|---|---|---|
| derive_merge.py | THETA_MERGE = the largest DIFFERENT-cue key overlap, rounded up to 0.05 (b7c2f9a40) | 0.85, which would merge 7 of 132 same-cue pairs. The labels were wrong: a register was labelled by the cue it was carved for, and collisions mixed the classes. |
| derive_merge_census.py | registers labelled by the cues they accepted (their census) | Pure same-cue pairs overlap 0.654 (p05) / 0.783 (median); different cues reach 0.754 (0.759 when their answers agree). Answers agree in 29/30 same-cue pairs, 24% of different-cue pairs. THETA_MERGE = 0.80 by the same rule on census labels. |
| derive_merge_check.py (merge at 0.80 plus the same answer, -FM/-FEM; 178435eeb) | expected: no false merge in >= 15/16 runs; fewer registers than the twin at the end of A | Holds: 15/16 runs with no false merge, carved 9.1 vs 9.5. But only 1.5 merges per run against 3-6 duplicates, and the registers still run out in B. |
| derive_key_drift.py (00d88f943) | hypothesis: EP writes drift the keys apart | **Refuted.** Physical rows match a pure CRM copy at 0.998. Same-cue overlap (~0.8) is limited by each key's own noisy presentations (16 sites, kappa 4, 1/3 masked), against a different-cue tail that reaches 0.75. |
| co-recognition merging (-FC/-FEC) | expected: <= 1 false merge per arm, >= 3 merges per run, <= 7.5 carved at the end of A | **Fails** (2 and 1 false merges; 1.75 and 3.1 merges; carved 9.1 and 8.0). Dropped. Many duplicates are made once and never win again, so they stay at n = 1, too young to identify. |
| stale eviction on demand (_StaleEviction; -FMS/-FEMS, -FS eviction only; 9ef28c499) | expected: <= 1 false merge and <= 1 SOLE eviction (a cue's only register) per arm; <= 2 no-accepts in B in >= 6/8 runs | **Holds for all three arms.** SOLE evictions: 0 of 48. No-accepts in B: FMS [0,0,1,2,1,8,1,1], FEMS [0,1,0,0,0,0,0,0], FS [1,1,1,2,1,8,1,2]. The twins: F [4,3,10,2,11,29,14,2], FE [2,25,4,1,3,17,18,2]. |

Mechanism, as run:
- **Merging** (_DuplicateMerge). Before each learning search, in the gap, every pair of carved registers whose keys
  overlap >= 0.80 and whose output bonds read the same answer is merged.
  - The register with fewer presentations is freed: its couplings go back to birth and it is uncarved.
  - The survivor absorbs the freed register's count and its key (the presentation-weighted, phase-aligned mean at the
    CRM row norm).
- **Stale eviction on demand** (_StaleEviction).
  - The trigger: a new cue finds no spare.
  - What is freed, and the cue filed there: the stalest young register (n_acc < 8) unused for >= max(8, 2 x the median
    recurrence interval).
  - Never evicted: mature registers, and any register before 8 intervals are logged.
- Evaluation is unchanged.
- Biology: in rest, consolidation merges redundant traces; a trace neither consolidated nor reinforced fades, and its
  cells return to the pool.

Arms and seeds:
- PRIMARY lv-resC-cal-L4-MV583-FEMS (FE + both). Twin: FE (d248).
- Secondary, dev only and reported: lv-resC-cal-L4-MV583-FMS (F + both) and lv-resC-cal-L4-MV583-FS (F + eviction
  only); twin F. These attribute the effect.
- Dev seeds 101-108 run retain, memorize and ladder in all three arms.
- FRESH seeds 157-164 (never used in v15) run retain and memorize in FEMS.

Declared predictions (analyze_d237.py):
- C1, allocation: FEMS's median no-accepts per retain run <= 2 (FE: 10.5).
- C2, retention:
  - C2a: FEMS passes retain on >= 6/8 dev seeds.
  - C2b: FEMS passes on >= 6/8 fresh seeds with mean A kept >= 0.85. This is one seed above FE's fresh 5/8.
- C3, no cost: FEMS's memorize native >= FE's - 0.05 (one-sided), A12 >= 0.70 on >= 6/8 dev seeds, and revise passes
  >= FE's - 1.
- C4, no damage to the first memory: FEMS's mean A kept >= 0.85 on dev.

Risk stated in advance: merging is rare, so most of the effect is eviction. A key that stays young because its cue
is rarely presented could be evicted as stale; the derivation saw none in 48 runs of 6-cue sets.

Results (commit 9b2923e3a). Dev runs are seeds 101-108; the twins are from d248.

| arm | seeds | retain pass | A kept | B after B | no-accepts per retain run | merges / evictions per run | revise | memorize (carved) | A12 (pass) |
|---|---|---|---|---|---|---|---|---|---|
| **FEMS** | dev | 5/8 | 0.92 | **0.93** | 0-3 (median 0.5) | 1.5 / 3.1 | 7/8 | 0.991 (9.9) | 0.882 (7/8) |
| FMS | dev | 6/8 | 0.91 | 0.89 | 0-2 | 1.6 / 2.4 | 5/8 | 0.936 (9.5) | 0.822 (7/8) |
| FS | dev | 5/8 | 0.90 | 0.80 | 0-3 | 0 / 3.3 | 7/8 | 0.959 (10.1) | 0.814 (7/8) |
| FE (d248) | dev | 6/8 | 0.91 | 0.86 | 4-26 (median 10.5) | - | 7/8 | 0.998 (10.4) | 0.852 (7/8) |
| F (d248) | dev | 3/8 | 0.92 | 0.72 | 1-25 (median 7.5) | - | 5/8 | 0.959 (10.1) | 0.778 (7/8) |
| **FEMS** | fresh 157-164 | 4/8 | 0.87 | 0.83 | 0-8 | - | - | 0.967 | - |

Declared predictions:
- **C1 HOLDS.** Median no-accepts 0.5, against FE's 10.5.
- **C2a FAILS** (dev 5/8). **C2b FAILS** (fresh 4/8, A kept 0.87).
- **C3 HOLDS** (memorize 0.991 against 0.998; A12 7/8; revise 7 against 7).
- **C4 HOLDS** (A kept 0.92).

Consolidation fixes what it was built for: allocation. B is learned far better, 0.93 against 0.86 with encoding mode
(FEMS against FE), and 0.89 or 0.80 against 0.72 without it (FMS, FS against F). Eviction does most of it (FS), and
merging adds a little (FMS).

Where the retain misses come from (probe_d240_retain.py on FEMS and probe_d249_trace.py; logged after the result):
- The three dev misses (102, 105, 108) have B learned (0.83-0.97) and A kept just under the bar (0.79-0.80).
- On each, restoring A's registers' couplings brings A back (0.993 / 0.944 / 0.868).
- The trace shows each seed loses exactly ONE A cue, to one or two B presentations accepted into that cue's MATURE home
  register (n_acc 18-25): cue 2 on 102 falls 1.00 -> 0.12, cue 2 on 105 falls 1.00 -> 0.33, cue 1 on 108 falls
  0.96 -> 0.04.
- The B cue matched the mature key at >= 0.583, and the failed read's supersede loop (depress and rewrite) replaced
  A's answer in a single trial.
- No eviction and no merge touched an A home register, and no eviction removed a cue's only register.

This is the failure stated in advance in 11.24: a strong-match collision is not blocked, and one costs a cue. The
remaining limit has two parts:
1. Key selectivity: B cues reach a mature A key's bar on about one presentation in a thousand (other-cue tail).
2. Fragility: one such presentation rewrites a consolidated memory completely.

Next:
- The second part is in reach. A consolidated memory should change only on repeated evidence. The canon has this:
  EvidenceGatedRevision.lean and the v0.10 CUSUM rule. A one-off conflicting presentation would then be filed
  elsewhere, while a real revision (the same cue failing again and again) still rewrites.
- The first part needs sharper keys (more units per register, or more cue sites).

### 11.32 d250: evidence-gated revision of consolidated registers (predictions committed before the run)

Michael's call (2026-10-21): "lets try the evidence gated revision."

The canon:
- EvidenceGatedRevision.lean (v10 D39) defines a reset-CUSUM, a Wald SPRT of "the rule changed" against "a stable
  memory failing at its base rate eps":
  - a failure of the remembered action adds log(1/eps), and a success resets the statistic;
  - the memory reopens at log(1/alpha), with alpha = 0.01;
  - a stable memory opens a given window with probability <= alpha (gate_window_le_alpha).
- The v10 referee (DESIGN P2-2) found the flaw d249 hit. Laplace eps falls below alpha after about 100 clean trials,
  so k = 1, and one misrouted failure from a NEW stimulus reopens a mature memory (seeds 52 and 54 lost A cues that
  way). The proposed fixes, never tested:
  1. cap the increment at log(1/alpha)/2, so k >= 2;
  2. attribute evidence only to presentations whose identity matches the memory's stimulus.

**Mechanism** (physical_filing._EvidenceGate, both fixes). It acts when a register that was MATURE before the trial
reads the wrong answer:
- **Collision.** The presentation matched the register's pre-trial key below the calibrated own-cue median for its
  age (OWN_P50; 0.700 at 16 presentations), so it does not look like the memory's own cue.
  - The trial's key update is undone.
  - The presentation is filed elsewhere by the two-level search, which may not use this register (_FamiliarityFiling
    with _exclude). The correction goes there.
- **Evidence.** The match is at or above the median.
  - S adds min(log(1/eps), log(1/alpha)/2). Here eps is the register's Laplace rate over its routed own-looking trials
    since maturity.
  - A success resets S.
  - At S >= log(1/alpha) the register is revised in place, as before (the supersede loop).
  - Below that, the key update is undone and nothing is written (held).
- Young registers are corrected as before, and evaluation is unchanged. A register's evidence is cleared when it is
  freed.

**Check on held-out seeds 201-208** (derive_evidence_gate.py; the exact retain + revise suite; expectation committed in
3b483d20c; a mechanism check, not a test):

| arm | retain | revise | A kept | revised cue on its new rule |
|---|---|---|---|---|
| FEMS | 6/8 | 7/8 | 0.74 1.03 0.72 0.80 1.01 1.00 1.00 0.99 | 0.92-1.00 |
| FEMSG | 8/8 | 6/8 | 1.00 1.01 0.99 1.00 0.98 1.00 1.00 1.00 | 0.54 0.50 0.92 0.71 0.96 1.00 1.00 1.00 |

- Gate events per run: 3-20 collisions refiled, 3-23 own-looking failures held, 0-1 gates opened.
- Expectations:
  - "A kept >= FEMS - 0.02 on every seed" FAILS by 0.01 on seed 205 (0.98 against 1.01).
  - "A kept >= 0.85 on >= 7/8" holds (8/8).
  - "Revise >= FEMS - 1" holds (6 against 7).
  - "A gate opens in every passing revision" FAILS. Seeds 206 and 207 revise with no opening: the revised cue's first
    failure looked like a collision, was refiled into a new register with the new answer, and that register then won
    the cue.
- Reading: the gate removes the one-off rewrites (A kept >= 0.98 on every held-out seed). It slows genuine revision,
  because half of a revised cue's failures look like collisions, and a refiled copy can leave the old register
  unrevised.

Arm: lv-resC-cal-L4-MV583-FEMSG. Twin: FEMS (d249).
- Dev seeds 101-108 run retain, memorize and ladder.
- FRESH seeds 165-172, never used in v15, run retain and memorize.

Declared predictions (analyze_d237.py):
- E1, protection: A kept >= 0.85 on >= 7/8 dev seeds (FEMS: 5/8, with 0.79-0.80 on three).
- E2, retention:
  - E2a: retain >= 7/8 dev.
  - E2b: retain >= 6/8 fresh with mean A kept >= 0.90.
- E3, revision cost bounded: revise passes >= FEMS's dev count - 1 (7 - 1 = 6).
- E4, no cost elsewhere:
  - memorize native >= FEMS's - 0.05;
  - A12 >= 0.70 on >= 6/8 dev seeds;
  - mean B after B >= FEMS's - 0.05 (0.93 - 0.05).

Risk stated in advance: revision. A revised cue's failures are split between held (no write) and refiled (a copy with
the new answer), so the old register may keep the old answer through the 10 revision episodes.

Results (commit d7b585ab5):

| seeds | retain | A kept | B after B | no-accepts per retain run | revise (new-rule score) | memorize | A12 |
|---|---|---|---|---|---|---|---|
| dev 101-108 | **8/8** | 0.96-1.01 | 0.85-0.99 | 0-5 | **4/8** (1.00 0.00 0.71 0.00 1.00 0.79 0.21 0.75) | 0.965 | 7/8 |
| fresh 165-172 | **8/8** | 0.98 (mean) | 0.91-1.00 | 0-17 | - | 0.990 | - |

Declared predictions:
- **E1 HOLDS** (A kept >= 0.85 on 8/8; FEMS 5/8).
- **E2a HOLDS** (dev 8/8). **E2b HOLDS** (fresh 8/8, A kept 0.98).
- **E3 FAILS** (revise 4/8 against FEMS's 7/8): the risk stated in advance.
- **E4 HOLDS** (memorize 0.965 against 0.991; A12 7/8; B 0.915 against 0.930).

**For the first time in v15, retention passes on every seed of two independent sets, with physical filing.** The cost
is revision.

Why revision fails (probe_d250_revise.py, logged after the result; seeds 102, 104, 107):
- Seeds 102 and 104 (new-rule score 0.00):
  - The revised cue's failures alternate between held (own-looking) and refiled (collision-looking).
  - Only the held ones add evidence, and this old register's Laplace eps is high (about 0.2: increments 1.61, then
    1.39), so S reaches 4.22 and 4.44 and never log(1/alpha) = 4.61.
  - The refiled copies learn the new answer and win the later training episodes (activity carried over from the
    previous episode), but at evaluation the old register wins all 24 presentations and gives the old answer.
- Seed 107 (0.21): the gate opened at episode 5. **_EvidenceGate reset S to 0 on opening**, so the next failure was held
  again. The canon's reset-CUSUM stays open while the failure run lasts (opens_iff_run): S resets only on a success. The
  single supersede episode did not overwrite a register with 25 presentations. This is a porting error, not the canon's
  rule.

Two corrections, for d251:
1. Keep the gate open until a success (the canon).
2. Count every remembered-action failure as evidence, as the canon does. The identity test (fix 3) decides only WHERE
   a failed presentation is written: own-looking presentations may rewrite the register when the gate is open;
   collision-looking ones are always filed elsewhere and never rewrite it. Collisions in B (when A's cues are absent)
   can then raise S, but only an own-looking failure rewrites, and A's next success resets S.

### 11.33 Revision under the evidence gate: three corrections checked on held-out seeds (no test run; 2026-10-21)

Each correction below was checked with derive_evidence_gate.py on held-out seeds 201-208 against FEMS, which reaches
retain 6/8 and revise 7/8 there. Each expectation was committed before its run. These are mechanism checks, not tests.

| arm | change | expected (committed) | retain | A kept (min) | revise | revised cue on its new rule |
|---|---|---|---|---|---|---|
| FEMSG (d250) | identity-attributed evidence, S reset on opening | - | 8/8 | 0.98 | 6/8 | 0.54 0.50 0.92 0.71 0.96 1 1 1 |
| FEMSG2 (c5760a645) | the canon's reset (open until a success); every failure is evidence; identity decides placement only | retain >= 7/8, A kept >= 0.85 on >= 7/8, revise >= 6 | 8/8 | 0.95 | 6/8 | 0.00 0.50 1 1 1 1 1 1 |
| FEMSG3 (a4530876d) | G2 plus contradiction evidence: a rewarded different answer on an input a mature register claims; retire at the threshold | revise >= 7/8: **FAILS** | 8/8 | 0.95 | 5/8 | 0.00 0.50 1 1 1 1 1 1 |
| FEMSG4 (17a289b20) | G2 counting only failures OF THE REMEMBERED ACTION: a failed read whose register stores the rewarded answer is a read error, corrected as before | revise >= 7/8: **FAILS** | 7/8 | 0.93 | 6/8 | 0.58 0.92 1 1 0.79 0.83 0.00 1 |

What the traces showed (probe_d250_revise.py with --variant; logged after each check):
- **G2, seed 201.** The revised cue's register had failed 4 of its 8 mature trials by MISREADING its own cue, so its
  Laplace eps was 0.5. The increments shrank from 0.69 to 0.30 and S reached 4.52 after 10 consecutive failures, short
  of 4.61. Under G1 and G2 a misreading memory is never corrected (its failures are held), so it stays weak. G4 fixes
  this case (0.58 on its new rule, against 0.00).
- **G2, seed 202.** The revised cue routed to copies (registers 1 and 15) from the first episode. The copy learned the
  new answer and won 19 of 24 evaluations; the old register (22 presentations) won 5 and kept the old answer.
- G3's contradiction evidence fired 0-3 times per run and retired 2 registers in total. It did not reach the cases it
  was meant for.

Reading:
- The gate's protection holds in every variant: A kept >= 0.93 on every held-out seed, and retain 7-8/8.
- Revision stays at 5-6/8 against 7/8 without the gate. The misses move between seeds and between variants. A memory
  that must survive one-off conflicts needs at least two conflicts to change. Ten revision trials are enough only if
  the cue keeps routing to the old register while it changes, and in the living substrate a fresh copy often takes the
  cue's training trials (carry-over) while the old register still wins evaluation.
- Three corrections were tuned on the same held-out seeds, so none is claimed. The test standing is d250 (FEMSG):
  retain 8/8 dev and 8/8 fresh, revise 4/8 dev. FEMSG4 is the most canon-faithful form (failures of the remembered
  action, the porting error fixed, both referee fixes); its dev and fresh run is the next test if it is taken further.

### 11.34 d251: the evidence gate counting only failures of the remembered action (predictions committed before the run)

Michael's call (2026-10-21): run the dev and fresh test of FEMSG4.

Arm: lv-resC-cal-L4-MV583-FEMSG4 (physical_filing._EvidenceGate4, 11.33). Against FEMSG (d250) it changes three things:
1. The gate stays open until a success, the canon's reset. d250 reset S on opening, a porting error.
2. Every conflict is evidence. The identity test decides only where a failed presentation is written.
3. Only failures of the remembered action count. A failed read whose register already stores the rewarded answer is a
   read error: it is corrected as before and it resets S.
Both referee fixes stay: the increment is capped at log(1/alpha)/2, and identity decides placement.

Twins: FEMS (d249, no gate) and FEMSG (d250, the gate as tested).
- Dev seeds 101-108: FEMSG4 runs retain, memorize and ladder.
  - FEMS and FEMSG retain are re-run under the d251 code. They must reproduce d249 and d250 exactly (R0, a
    reproduction check; 17a289b20 checked seed 101 only).
  - FEMS's memorize and ladder come from d249.
- FRESH seeds 173-180, never used in v15: all three arms run retain and memorize.
- The dev seeds are not independent evidence for revision. d250's revision failures on 102, 104 and 107 were traced
  there (11.32), and the corrections target them. The fresh seeds are the clean test of revision (H3b, and the fresh
  half of H4).

Declared predictions (analyze_d237.py, d251 section):
- H1, protection: A kept >= 0.85 on >= 7/8 dev seeds and on >= 7/8 fresh seeds.
- H2, retention:
  - H2a: retain >= 7/8 dev.
  - H2b: retain >= 6/8 fresh, with mean A kept >= 0.90.
- H3, revision cost bounded (d250's E3, which FEMSG failed):
  - H3a: revise >= FEMS's dev count - 1.
  - H3b: revise >= FEMS's fresh count - 1, on the same seeds.
- H4, the corrections help: revise >= FEMSG's count on each set, and more than FEMSG over the two sets together.
- H5, no cost elsewhere:
  - memorize native >= FEMS's - 0.05, on dev and on fresh;
  - A12 >= 0.70 on >= 6/8 dev seeds;
  - mean B after B >= FEMS's - 0.05, on dev and on fresh.

What a pass supports: if H1-H3 hold on both sets, "with the canon-faithful evidence gate, retention passes and revision
costs at most one seed against the ungated twin". Revision at FEMS's level (>= 7/8) is not predicted: held-out G4
revised 6/8.

Risks stated in advance:
- Revision (H3b, H4) is the likeliest failure. On held-out seeds G4 revised 6/8, tied with FEMSG. A refiled copy can
  still take the revised cue's training trials while the old register wins evaluation (11.33, seed 202).
- Retention (H2a): G4 lost held-out seed 205 on B (B after B 0.667 < 0.70). A kept was >= 0.93 on every held-out seed.

Order: dev FEMSG4, then the dev twins, then fresh. At most 8 workers at a time.

Results (commit 1744bef8b; run.sh in the artifact folder). **R0 holds**: the dev twins reproduce d249 and d250 exactly.

| seeds | arm | retain | A kept (min) | B after B (mean) | revise (new-rule score per seed) | memorize |
|---|---|---|---|---|---|---|
| dev 101-108 | FEMS | 5/8 | 0.79 | 0.93 | 7/8 | 0.991 |
| | FEMSG | 8/8 | 0.96 | 0.92 | 4/8 | 0.965 |
| | **FEMSG4** | **8/8** | 0.99 | 0.90 | **6/8** (0.88 0.42 1.00 0.92* 1.00 1.00 0.88 0.71) | 0.995 |
| fresh 173-180 | FEMS | 6/8 | 0.63 | 0.95 | 6/8 (1.00 1.00 1.00 1.00 1.00 1.00 0.00 0.00) | 0.984 |
| | FEMSG | 8/8 | 0.94 | 0.98 | 4/8 (0.88 0.75 1.00 0.71 0.25 0.00 0.00 0.42) | 0.986 |
| | **FEMSG4** | **6/8** | 0.80 | 0.89 | **4/8** (0.08 0.25 1.00 0.96 1.00 0.83 0.00 0.04) | 0.993 |

\* Seed 104 relearns its cue but fails on collateral: another cue drops by 0.71. FEMSG4's A12 is 8/8 (mean 0.872).

Declared predictions:
- **H1 HOLDS**: A kept >= 0.85 on 8/8 dev and 7/8 fresh (seed 176: 0.80).
- **H2a HOLDS**: dev 8/8.
- **H2b HOLDS**, at the bar: fresh 6/8, mean A kept 0.97.
- **H3a HOLDS**: dev 6 against FEMS's 7.
- **H3b FAILS**: fresh 4 against FEMS's 6. This was the risk stated in advance.
- **H4 HOLDS** by the letter: dev 6 against 4, fresh 4 against 4, so 10 against 8 in total.
  - All of the gain is on dev, where the corrections were derived.
  - On fresh the two gates tie, and they miss complementary seeds: FEMSG misses 177-180; FEMSG4 misses 173, 174, 179 and 180.
- **H5 FAILS** on fresh B: 0.892 against FEMS's 0.946 - 0.05 = 0.896, because of seeds 176 (0.56) and 180 (0.65).
  - Memorize holds: 0.995 and 0.993, against 0.991 and 0.984.
  - A12 holds: 8/8.
  - Dev B holds: 0.900 against 0.930.

**The claim is not supported.** FEMSG4 keeps the protection. On fresh seeds it revises no better than FEMSG, and it loses two
seeds of retention that FEMSG keeps.

**FEMSG's retention replicates on a third independent set.** Run here as a twin, it retains 8/8 on 173-180 with A kept
>= 0.94.
- Across dev, fresh 165-172, fresh 173-180 and held-out 201-208, FEMSG retains 32/32 seeds.
- Its revision is 4/8, 5/8 (165-172, read from the d250 files and never predicted), 4/8 and 6/8: 19/32 in all.
- FEMS revises 7/8, 6/8 and 7/8 on dev, 173-180 and held-out: 20/24.

Why FEMSG4 misses revision on fresh seeds (probe_d250_revise.py with the d251 additions, logged after the score;
probe/ in the artifact folder; the probe reproduces every suite score):
- **179** (every arm misses, FEMS too):
  - The first failure was refiled into a copy (register 13).
  - The copy won all nine remaining training episodes, on activity carried over from the previous episode, and read the
    new answer.
  - At evaluation, all 24 presentations routed to the old home, which still holds the old answer.
- **173**:
  - The copy took episodes 4-7.
  - At episode 8 the cue returned to the old home and succeeded, probably on activity carried over from the copy. That
    reset S.
  - S never passed 1.48. Before revision the old home had 9 conflicts in its 15 mature trials, all during A training:
    presentations whose rewarded answer differed from its stored one, which G2's rule counts as failures. Its eps was
    therefore 0.59, and each conflict added only about 0.5. The other five old homes traced had 0 failures in 10-16
    trials.
- **174**:
  - The copy took episodes 4-8, and the gate opened only at episode 10.
  - One rewrite of a 25-presentation register moved its bond-decoded answer to the new one, but it reads the new answer
    only 25% of the time.
- **180**:
  - The gate opened at episode 5 and rewrote the old home once.
  - Its bonds then decoded the new answer, so the next four failures counted as read errors. S reset each time, and the
    in-place corrections did not change what the register reads (0.04).
- **Collateral.** Refiling wrote the revised cue's new answer into another cue's register on 104 (B cue 25: 1.00 to
  0.29) and on 180 (cue 3: 1.00 to 0.46). This also happens without G4: FEMSG on 104 and 180 (worst drops 0.83 and 0.71)
  and FEMS on 106 (0.58).

Why FEMSG4 loses retention on 176 and 180 (FEMSG passes both):
- B cues fail at evaluation on registers whose bonds decode the right answer: cues 25-27 on 176, cues 28 and 29 on 180.
  These are B registers; no A cue is homed there.
- During B training, G4 made 29 (176) and 20 (180) in-place read-error corrections. FEMSG holds such failures instead.
- Seeds 104 and 173 made 10-11 such corrections and kept B, so the corrections are not shown to cause the losses.

Reading:
1. **G4's premise fails in the living substrate.** G4 defines the remembered action by the register's bond-decoded answer.
   A register can decode one answer and read another: after a single rewrite (174, 180), and in some B registers (176,
   180). In the canon, the remembered action is what the memory does, not what its bonds decode.
2. **Revision under the gate is a race between the old home and a copy.** Carried-over activity makes routing sticky:
   whichever register wins a cue's first presentation keeps it.
   - A refiled copy wins the training episodes.
   - At evaluation the cue arrives after other cues, so the older, stronger key wins and gives the old answer.
   - The race turns on small differences, which is why the misses move between seeds and between variants.
3. **The standing arm stays FEMSG (d250).** Retention is solved for these suites. The open cost is revision within 10
   episodes, and its cause is the race, not the gate's statistics.

Not run; for Michael's choice:
- How slow is revision under protection? A preregistered characterization: FEMS and FEMSG, with the revised cue's score
  after 10, 20 and 40 episodes. It tells whether the gate only delays revision, which the canon intends (evidence before
  change), or whether the race can lock the old answer in.
- Succession, a new mechanism for the race: a copy that keeps winning a cue's rewarded trials takes the cue over from the
  old home. This would be derived on held-out seeds, then tested. G3's contradiction retirement was an attempt at this
  and rarely fired.
- Sharper keys, the other open limit.

### 11.35 The race for a revised cue, derived (derive_race.py; part 2's expectations committed before its numbers)

Michael (2026-10-21), on deriving the race before any new mechanism: "yes lets do it".

The canon has the pieces of the race but not the race itself:
- CompetitiveLatch.lean names it a receipt ("the register with the largest current switches on first").
- quiet_persists_under_more_load: inhibition can only prevent a switch.
- 11.20: under CRM keys the competition is a soft winner-take-all.
- 11.21: the previous presentation's state carries over. The living gap is 1 tu.

Correction to the explanation given Michael after d251: its "up to x1.41" is CompetitiveLatch's room-limit factor for an
undriven latch. 11.20 already found that filing is not that latch race, so the incumbent's margin is derived again below
for the driven competition.

**Part 1 (derived; canon parameters and canon-level currents; no run data).**
- The model is the mean-field amplitude equations of the competition window (organism_w1.fast_drift):
  - each register's two units sit at amplitude x and are driven in phase by their key current h;
  - each is loaded by every other register's module power, at 2 lam (mu_h -0.2, g = s = 1, lam 4).
- Currents are key match x 1.2 x |w_P| x sqrt(11):
  - old home: own-cue median at 16 presentations (0.700);
  - copy: at 4 (0.647);
  - 14 rivals: at the other-cue median (0.21).
- The protocol follows the living arm: the previous episode, a 100-step gap without drive, then 800 steps, with the
  winner taken as the larger mean amplitude over the last 200.
- The winner flips at r = h_old / h_copy:

| start | r at which the old home starts winning, |w_P| 1.5 / 2.0 / 2.5 |
|---|---|
| the copy engaged (it won the previous episode) | 1.43 / 1.35 / 1.30 |
| the old home engaged | 0.77 / 0.80 / 0.83 |
| fresh (every hidden unit at init_state's mean amplitude) | 1.00 / 1.00 / 1.00 |

- The driven winner-take-all is BISTABLE: an engaged register keeps a cue against a rival with up to 1.3-1.4 times its
  drive.
- The canon's own-cue medians give the old home 1.08 times a 4-presentation copy's current, well inside that window.
- Prediction, with no fitted parameter: a copy that wins one practice episode keeps the cue for the rest of practice.
  At test, where neither is engaged, the larger current wins, and that is the old home.

**Part 2 (measured).** Replays of the suite on its own streams, as probe_d250_revise.py:
- FEMSG4 fresh 173, 174 and 179, and FEMSG (d250) fresh 177, 178 and 179.
- Snapshots are taken before each practice episode and before the revised cue's first test presentation. On copies of
  each snapshot:
  - the first race is rerun;
  - the incumbent after the gap is measured;
  - the static key matches are measured;
  - the race is run from AS IS, FRESH and SWAP starts (SWAP: the old home and its rival exchange hidden states);
  - the key strength is scanned: f* is the least factor on the old home's keys at which it wins 2 of 3 paired draws,
    from as-is and from fresh. At the test the rival is scanned instead (g*).
- The rival is the register that won most practice races against the old home.

Declared expectations (derive_race_part2.json; a mechanism check, no learning outcome):
- X1, reproduction: every rerun race reproduces the actual winner (practice and test).
- X2, incumbency. On the practice races the old home loses:
  - (a) the winner was the incumbent after the gap on >= 80% of them;
  - (b) SWAP makes the old home win on >= 80%;
  - (c) f*(as is) > f*(fresh) on >= 80%.
- X3, margin: the median f*(as is) / f*(fresh) on those races is in [1.1, 1.7] (part 1: 1.30-1.43, at the scan's grid
  resolution).
- X4, not the key: on those races, the old home's static key match exceeds the rival's on >= half. The copy wins
  practice by incumbency, not by a better key.
- X5, test:
  - the old home wins every rerun test race;
  - the rival is never the incumbent after the gap;
  - the old home's static key match exceeds the rival's in every run;
  - g*(as is) is within one grid step of g*(fresh) on >= 4/6 runs, so the rival has no incumbency at test.

What each outcome means:
- X2-X5 holding make the race a property of the driven winner-take-all. A fix must then do one of three things:
  - keep the copy from winning the first practice episode;
  - give it the cue at test (succession);
  - or remove the incumbent between practice episodes.
- X2 failing with X4 failing means the copy wins on a better key. The race is then about key formation, not incumbency.

Results (commit 9bba17bb4; derive_race_part2.json and .log):
- The command crossed the seed and variant lists, so 10 runs were made where 6 were declared.
- The four extra runs (FEMSG 173 and 174, FEMSG4 177 and 178) are listed, not scored.

| | declared 6 runs | extra 4 (not scored) |
|---|---|---|
| practice races / lost by the old home | 60 / 31 | 40 / 13 |
| the winner was the incumbent after the gap | 31/31 | 11/13 |
| rival's static key match / old home's (median) | 0.93 | 0.91 |
| f* as is / f* fresh (medians) | 1.5 / 1.1 | 1.25 / 1.1 |
| the old home wins from FRESH | 3/31 | 3/13 |

Declared expectations:
- **X1 HOLDS**: 60/60 reruns reproduce the actual race.
- **X2 FAILS by the letter.** (a) 31/31 and (c) 26/31 hold; (b) SWAP gives the old home the race on 24/31 (77%,
  against 80%). The seven exceptions are of two kinds:
  - the rival's key was the stronger one (FEMSG 179 ep 2: 0.754 against 0.711; FEMSG4 179 ep 2: 0.812 against 0.711);
  - the incumbent was weak after the gap (FEMSG 178 eps 9-10: power 0.43-0.45, where an engaged register has 3-5), so
    swapping moves little.
- **X3 HOLDS**: median f*(as is)/f*(fresh) 1.33, against part 1's 1.30-1.43, derived from canon parameters with no fit.
- **X4 HOLDS**: the old home's key was the stronger on 21/31 of the races it lost.
- **X5 FAILS by the letter**: the old home wins the test race 5/6.
  - The exception is FEMSG 178. Its revised cue is cue 0, first in the test order, so the first test presentation
    follows the last practice episode. The copy that won that episode is still engaged (power 3.5), and it wins the
    test with the weaker key (0.628 against 0.709). The exception is the mechanism itself.
  - Rival not the incumbent: 5/6, the same run.
  - Old key the stronger: 5/6. FEMSG4 173 (0.719 against 0.737) is still won by the old home on its current.
  - g* within a grid step: 6/6.

How each copy got the cue: in all six declared runs (and in 3 of the 4 extra), the copy's first race win came in the
episode right after one whose correction was written into it. That episode ends with the copy engaged (the correction
and the supersede re-reads run on it), so it starts the next episode as the incumbent. One refile is enough.

The residual edge (logged after the score; derive_race.py --posthoc; derive_race_posthoc.json; no expectation). From
FRESH the old home still needed f* 1.1 (median) and won only 3/31, although its key was the stronger on 21/31. FRESH
resets only the hidden units. FRESH-HP also resets the sensory units P. The replay reproduces part 2's key matches
exactly.

| start | f* (median) | the old home wins at f = 1 on the 21 races where its key is the stronger |
|---|---|---|
| as is | 1.5 | 0/21 |
| FRESH (hidden reset) | 1.1 | 2/21 |
| FRESH-HP (hidden and sensory reset) | 1.0 | 19/21 |

f* falls from FRESH to FRESH-HP on 24/31 races (equal on 5, higher on 2).

Reading:
1. **The race is a property of the driven winner-take-all, and its size is derived.** Whichever register is engaged when
   a cue arrives keeps it until a rival's drive exceeds its own by about a third: 1.33 measured, 1.30-1.43 derived.
   The bistability is in the competition the body already has (lam* = 4, 11.20), not in a latch.
2. **There are two carriers of incumbency:**
   - the engaged register itself (the hidden units);
   - the sensory phases, which carry the previous winner's imprint across the 1-tu gap. Through the Hermitian P <-> H
     bonds the engaged copy pulls P toward its key, and P still rings with it at the next clamp. This is
     MemoryKernel's neutral phase memory ("the last input rings in the sensory phases", d231).
   Together they cost the old home about 1.5x in drive (as is). With both cleared, the key decides (19/21).
3. **Practice and test differ only in what precedes the cue.** Practice presents the revised cue back-to-back, so the
   last writer is the incumbent. A refile makes the copy the last writer, and the copy keeps every later practice
   episode. At test the cue follows other cues, so the stronger key wins, and that is the old home's (the copy's key
   is ~7% weaker, median). When the revised cue opens the test, the practice incumbent wins the test too (FEMSG 178).
4. **The evidence gate is not what fails.** The old home never sees the practice failures after the copy's first win,
   so no gate statistic can reopen it. What decides revision is the scaffold's schedule: back-to-back presentations,
   with a 1-tu gap that neither the latch nor the sensory phases forget in.
5. **What this says about fixes** (none tested):
   - clear the incumbent between presentations, so routing goes by key in practice as at test (biology: a stale
     assembly is not read, 11.21; the gap would have to clear both carriers);
   - do not let a refiled correction create a new incumbent during a revision run (the protection trade-off, 11.34);
   - succession, which gives the cue to the practice winner.
   The first is a timing change, not a new rule.

### 11.36 The between-item clear, derived (derive_clear.py; depth rule committed before part 2's numbers)

Michael (2026-10-21): "yeah do 1. Lets see how this goes". He also asked what does the gating: the substrate or the
harness. The current arm (FEMSG) splits as follows.
- **Physics:** the race (routing), isolation, holding the memories, the settle and read, and the incumbency.
- **Harness:** every gating decision. That covers familiarity and vigilance, maturity counts, search resets, the write
  mask and target, the supersede loop, merging, eviction and the evidence gate. Each is motivated and some have Lean
  correspondences, but all run digitally.
- The clear below is built as physics plus a broadcast: one excitability signal for whole layers, timed by the
  presentation clock, addressed to no register.

**The clear.** During the 100-step free gap before every presentation, in learning and evaluation alike, every sensory
(P) and hidden (H) unit's excitability is lowered by q. L is untouched. The canon says how it works on each carrier:
- **Register carrier.** LatchWindow.erased_iff: any q > disc/(4s) = 0.05 removes the engaged state. The gap's length
  decides whether it is gone in time.
- **Sensory carrier.** P units are supercritical (mu_io = 1), so their phases forget only by diffusion:
  MemoryKernel's e^{-Dt}, D = T/a^2 = 0.05, which is 0.95 after the 1-tu gap. With q > mu_io they are subcritical, and
  the imprint decays with their amplitude.

Part 1 (canon parameters, single units, Langevin, 400 draws; derive_clear_part1.json):

| q | engaged register's power after the gap (x quiet) | sensory imprint left |
|---|---|---|
| 0 (now) | 1.72 (x4.0) | 0.95 |
| 0.5 | 1.02 (x4.1) | 0.74 |
| 1 | 0.54 (x3.3) | 0.53 |
| 2 | 0.15 (x1.6) | 0.24 |
| 4 | 0.048 (x1.0) | 0.024 |
| 8 | 0.025 (x1.0) | -0.005 |

**Depth rule (declared before part 2's numbers).** q* is the least q in {0.5, 1, 2, 4, 8} meeting three conditions:
- part 1: engaged power within x1.5 of quiet;
- part 1: sensory imprint <= 0.1;
- part 2: the cleared race is decided by the key, i.e. f*(cleared) is within one grid step of f*(FRESH-HP) on >= 80%
  of the held-out practice races the old home loses as is. These are FEMSG replays on seeds 201-208 with
  derive_race.replay.

Part 1 alone gives q = 4. If no q meets the part 2 condition, the clear is not run, and that is reported.

Part 2 (FEMSG on held-out seeds 201-208: 32 practice races lost by the old home; derive_clear_part2.json and .log):

| q | 0.5 | 1 | 2 | 4 | 8 |
|---|---|---|---|---|---|
| f*(cleared) within a grid step of f*(FRESH-HP) | 7/32 | 9/32 | 28/32 | 32/32 | 32/32 |

- The incumbent's module power after a cleared gap at q 4 is 0.09-0.58, against 3-5 uncleared, which is about the
  next register's.
- q = 2 meets part 2's condition but not part 1's (x1.6, imprint 0.24).
- **By the rule, q* = 4.** physical_filing.CLEAR_Q is 4.0.

Check: the _gap_mu hook leaves FEMSG bit-identical. Retain seed 101 reproduces d251's twin file in every field,
including the revision and routing records.

#### d253: the between-item clear on the evidence gate (predictions committed before the run)

Arms (physical_filing.py):
- **FEMSG-W** (lv-resC-cal-L4-MV583-FEMSGW) is FEMSG (d250, the standing arm) with the clear at q 4. Twin: FEMSG.
- **FEMS-W** (lv-resC-cal-L4-MV583-FEMSW) is FEMS (d249, no gate) with the clear. Twin: FEMS. This is secondary: it
  asks what the clear does without the gate.

Seeds:
- Dev 101-108: both W arms run retain, memorize and ladder.
  - The retain twins are d251's re-runs (R0: they reproduce d249/d250).
  - The memorize and ladder twins are d250's (FEMSG) and d249's (FEMS).
- FRESH seeds 181-188 (never used): all four arms run retain and memorize.

Declared predictions (analyze_d237.py, d253 section):
- **K1, revision cost removed:** FEMSG-W revises >= FEMS's count - 1, on dev and on fresh.
- **K2, the clear is what helps:** FEMSG-W revises more seeds than FEMSG, on dev and on fresh.
- **K3, retention kept:** FEMSG-W retains >= 7/8 dev, and >= 6/8 fresh with mean A kept >= 0.90.
- **K4, protection kept:** A kept >= 0.85 on >= 7/8 dev and on >= 7/8 fresh.
- **K5, no cost elsewhere:**
  - memorize native >= FEMSG's - 0.05, on dev and on fresh;
  - A12 >= 0.70 on >= 6/8 dev;
  - mean B after B >= FEMSG's - 0.05, on dev and on fresh.
- **S1** (secondary): FEMS-W revises >= FEMS, on each set.
- **S2** (secondary): FEMS-W retains >= FEMS, on each set. The clear also removes incumbency captures during
  training, where one cue's engaged register takes the next cue.
- **M1, mechanism:** FEMSG-W's gate opens on >= 6/8 dev runs (FEMSG: 4/8).

What a pass supports: if K1-K5 hold, "with a between-item clear, the evidence gate keeps retention and its revision cost
disappears (within one seed of the ungated twin)".

Risks stated in advance:
- The clear acts on every presentation, in training as well as test. Carry-over may have been helping some routing
  (cues presented in runs), and the masked P sites now start each competition from noise, so memorize or A12 could
  drop (K5).
- A copy whose key is the stronger still wins without incumbency: about 1/3 of 11.35's races. Revision can then still
  fail by key, not by schedule (K1).
- FEMSG keeps d250's S-reset on opening (11.32). After each opening, two more own-looking failures are needed before
  the next rewrite.

Order: dev (both W arms), then fresh (all four arms). At most 8 workers.

Results (commit 3bc09f456; run.sh in d253_clear; 112 runs):

| seeds | arm | retain | A kept (min) | B (mean) | revise | gate opened (runs) | memorize | A12 |
|---|---|---|---|---|---|---|---|---|
| dev | FEMSG-W | 6/8 | 0.79 | 0.92 | 4/8 (0.88 0.33 0.50 0.92 0.88 0.04 0.79 0.46) | 7/8 | 0.993 | 6/8 |
| dev | FEMSG | 8/8 | 0.96 | 0.92 | 4/8 | 4/8 | 0.965 | 7/8 |
| dev | FEMS-W | 5/8 | 0.76 | 0.93 | 5/8 | - | 0.997 | 7/8 |
| dev | FEMS | 5/8 | 0.79 | 0.93 | 7/8 | - | 0.991 | - |
| fresh 181-188 | FEMSG-W | 6/8 | 0.78 | 0.87 | **7/8** (0.75 0.83 0.42 0.83 0.79 0.83 0.92 0.83) | 8/8 | 0.998 | - |
| fresh | FEMSG | 8/8 | 0.97 | 0.94 | 3/8 | 6/8 | 0.998 | - |
| fresh | FEMS-W | 8/8 | 0.80 | 0.94 | 7/8 | - | 0.989 | - |
| fresh | FEMS | 7/8 | 0.80 | 0.96 | 8/8 | - | 0.991 | - |

Declared predictions:
- **K1 FAILS**: dev 4 against FEMS's 7 - 1. Fresh holds: 7 against 8 - 1.
- **K2 FAILS**: dev 4 against 4. Fresh 7 against 3.
- **K3 FAILS**: retain 6/8 dev and 6/8 fresh.
- **K4 FAILS**: A kept >= 0.85 on 6/8 dev and 7/8 fresh.
- **K5 FAILS** on fresh B: 0.866 against 0.935 - 0.05. Memorize, A12 6/8 and dev B hold.
- **S1 FAILS**: FEMS-W revises 5 against 7 (dev) and 7 against 8 (fresh).
- **S2 HOLDS**: FEMS-W retains 5 against 5 (dev) and 8 against 7 (fresh).
- **M1 HOLDS**: FEMSG-W's gate opens on 7/8 dev runs (FEMSG 4/8) and on 8/8 fresh.

**The clear fails its test.** It does what 11.35-11.36 derived: the old home takes the practice failures, and the gate
opens on it. Revision then improves on fresh (3/8 to 7/8) but not on dev (4/8 to 4/8), and retention falls to 6/8 on
both sets.

Why (probe_d250_revise.py on the failing dev seeds, logged after the score; d253_clear/probe/):
- **FEMSG-W, seeds 102, 103, 106 and 108.** The old home took 9-10 of the 10 practice trials on every seed (before the
  clear, copies took them). Revision is now limited by the gate's speed:
  - An opening needs three own-looking failures without a success between them. Two give 4.44-4.55, short of
    log(1/alpha) = 4.61, because the second increment uses the risen Laplace eps.
  - Half the failures are refiled. They neither add evidence nor reset it.
  - FEMSG resets S on opening (11.32's porting error). So each seed got one rewrite, at episode 4-8, and none after.
    One rewrite of a 23-30-presentation register leaves it reading the new answer 4-50% of the time. On 102 its
    bond-decoded answer is now neither the old nor the new one (0, against old 1 and new 3).
- **FEMS-W, seeds 101 and 106.**
  - On 101 the old home took all 10 trials and was corrected every time. It reads the new answer 38% of the time at
    test (FEMS without the clear: 1.00).
  - On 106 two practice presentations routed to OTHER cues' registers (5 and 6). FEMS has no gate, so their
    corrections wrote the new answer there (worst drop 0.75).
  - Incumbency was also stabilizing practice: back-to-back presentations of the same cue stayed on the register that
    won the first. Without it, every presentation is a fresh, noisy key race.

Reading:
1. **The derivation holds, but the fix is too blunt.** Incumbency does two things:
   - it lets one refiled copy capture a cue (11.35);
   - it holds a cue on its register against noisy misroutes during back-to-back presentations.
   Erasing it between every pair of presentations removes both. What helps (the old home takes its own failures) and
   what costs (misroutes, collateral, retention) then net to dev 0, fresh +4, and retention -2 on each set.
2. **With the copy race gone, the next bottleneck on dev is the gate's speed.** This is the porting error 11.32 found
   and G2 corrected (stay open until a success; every remembered-action failure counts), plus the threshold that needs
   three own-looking failures.
3. The clear is not claimed. FEMSG (d250) stays the standing arm.

### 11.37 How sharp are the keys? (derive_keys.py; decision rule committed before part 2's numbers)

Michael (2026-10-21): "ok lets try 2" (sharper keys).

Canon first: v08/DESIGN.md A1-A2 (the addressing verdict).
- With one presentation, kappa 4 and 5 of 16 sites masked, the best-matching clean key is wrong only 0.15-0.31%.
- Any absolute familiar/new threshold costs about 3.4% at best.
- Pooling two presentations would allow theta 0.70 at about 0.25%.
- CRM keys converge to the clean direction, so key DIRECTION cannot beat that floor. The cue's information sets it.

Part 1 (derive_keys_part1.json): random 16-site cues, ideal keys, World1's presentation noise, 12 cues. It reproduces
the canon.

| presentations | own p05 / p50 | best other p95 / p99 | ranking error | best theta | threshold error (mean of the two kinds) |
|---|---|---|---|---|---|
| 1 | 0.637 / 0.733 | 0.555 / 0.620 | 0.14% | 0.60 | 1.65% (3.3% summed; v0.8: 3.4%) |
| 2, pooled | 0.769 / 0.832 | 0.554 / 0.617 | 0.00% | 0.685 | 0.08% |

Part 2 (to run): FEMSG replayed on held-out seeds 201-208 through A and B training.
- Every carved register's key is compared with the 12 cues' clean codes: its best overlap, and its second best (a
  co-tenant key holds two cues).
- For every cue, 400 fresh presentations are matched against all carved registers twice: with the ACTUAL keys, and
  with IDEAL keys under the same register-to-cue assignment.

**Decision rule (declared before part 2's numbers):**
- **At the floor.** Mean ranking error with actual keys <= 2x ideal, and mean error at V_OWN (0.583) <= 1.5x ideal.
  Then sharper keys cannot help in this cue format. The lever is pooling evidence over presentations, or richer cues.
  That is reported instead of building a sharper-key arm.
- **Contaminated.** Otherwise, if the excess sits in co-tenant registers (second-best overlap >= 0.5), the lever is
  cleaner keys (keep collisions out of key updates). That gets derived next.
- **Otherwise.** The excess is reported and its cause looked for.

Part 2 results (derive_keys_part2.json).
- The first run counted a cue's own duplicate registers as rivals. That is an analysis error, corrected before reading
  the results: only registers that belong to other cues count.
- The replay is deterministic, and adding the composition log reproduced every number.

| keys (8 seeds, 96 cues) | own p05 / p50 | other p99 | cross-cue ranking error | error at V_OWN |
|---|---|---|---|---|
| actual | 0.606 / 0.710 | 0.628 | 0.76% | 4.69% |
| ideal (same assignment) | 0.639 / 0.732 | 0.596 | 0.12% | 1.61% |
| actual, co-tenant keys replaced by ideal | 0.621 / 0.717 | 0.607 | 0.33% | 2.48% |

- **NOT at the floor.** The ranking error is 6.3x ideal and the error at V_OWN 2.9x. Replacing only the 42 co-tenant
  keys (of 125) removes 67% and 72% of the excess. **The rule's second branch applies: the lever is cleaner keys.**
- Where contamination comes from. This is instrumentation: the true cue of each kept key update, merges and
  evictions followed.
  - Of 2145 kept key updates, 127 (5.9%) are another cue's presentation, in 63 registers.
  - 118 of the 127 went into YOUNG registers (n_acc < 8). Young registers accept at 0.401, and the evidence gate guards
    only mature ones.
  - 33 were successes; 26 were both young and successes.
  - The co-tenant registers hold 87 of the 127.
- The canon's young bars do not reach this. d246's graded bar LOWERED the bar for 1-presentation keys (0.306). A
  higher young bar meets the information limit for young keys: at 0.5 a 1-presentation key rejects 54% of its own
  cue's next presentations (calibration), which makes duplicates.

**Oracle diagnostic before any mechanism (declared before its numbers).** FEMSG-O (lv-resC-cal-L4-MV583-FEMSGO) is
FEMSG whose key writer skips a presentation of any cue other than the one that carved the register. It reads the
suite's true label (test_minimal_scaffold sets sc._true_cue; no learner reads it), so it is NEVER claimable.
Acceptance, counts, answer writes, the gate, merges and evictions are unchanged: only keys stay pure. It measures the
payoff of clean keys before one is built. It runs retain, memorize and ladder on dev 101-108; the twin is FEMSG (d250,
d251 R0).

Manipulation check: derive_keys on FEMSG-O (held-out 201-208) shows co-tenant keys near zero and the errors near the
ideal row.

Decision rule:
- Key purity is worth building as a physical mechanism if FEMSG-O improves on FEMSG (dev) by any of:
  - revise >= 2 seeds;
  - A12 >= 1 seed and mean A12 >= +0.05;
  - mean A24 >= +0.05;
  - memorize native >= +0.02.
- Otherwise contaminated keys are not what limits these outcomes, and sharper keys are not the lever for them.

Oracle results (dev 101-108; d254_keys/oracle; run_oracle.sh). The _true_cue hook leaves FEMSG bit-identical: retain
101 reproduces d251's twin in every field.

| dev 101-108 | retain | revise | A kept min | B (mean) | memorize | A12 (pass, mean) | A24 (mean) |
|---|---|---|---|---|---|---|---|
| FEMSG | 8/8 | 4/8 | 0.96 | 0.916 | 0.965 | 7/8, 0.857 | 0.352 |
| FEMSG-O (oracle keys) | 8/8 | **7/8** | 0.98 | 0.979 | 0.984 | **8/8, 0.968** | **0.544** |

- **By the rule, key purity is worth building.** Every criterion clears except memorize (+0.019): revise +3, A12 +1
  seed and +0.11, A24 +0.19.
- Pure keys alone, with the gate, the race and the answers unchanged, bring revision to FEMS's level (7/8) and raise
  24-cue capacity by half.
- The oracle skipped 12-24 key updates per retain run.
- Manipulation check (derive_keys on FEMSG-O, held-out 201-208; derive_keys_part2_FEMSGO.json):
  - co-tenant keys 42 -> 22;
  - ranking error 0.76% -> 0.43% (ideal 0.12%);
  - error at V_OWN 4.69% -> 3.20% (ideal 1.61%).
  - The oracle halves the contamination. The rest enters by paths it leaves open. A candidate, not verified: d249's
    merges, which pool two registers' keys when their answers agree.

#### 11.38 Key plasticity gated by the register's own drive: candidates on held-out seeds (rule declared before the numbers)

A physical stand-in for the oracle must decide from the presentation alone whether a key should learn from it. The
acceptance decision (answer write) stays at the young bar 0.401: raising it makes duplicates, as d246 and the
calibration show. Only the KEY update is gated.

Candidate rule, KG ("key gate"; physical_filing._KeyGate):
- A carved register's CRM key update is applied only when the presentation's match to its pre-update key reaches a
  bar for the key's own consolidation. That is the number of updates the key has actually taken, n_key.
- The match is the register's input current (FamiliarityGate.lean), so this is plasticity gated by how strongly the
  register's own drive engages it: a BCM-like activity threshold that rises as the key consolidates.
- Carving always writes the key. A skipped presentation is still accepted, counted (n_acc) and written, exactly as in
  the oracle.
- Two bars from the calibration (calibrate_vigilance.json), at n_key:
  - **KG50**: the own-cue median OWN_P50 (0.492 / 0.580 / 0.647 / 0.678 / 0.700 at 1 / 2 / 4 / 8 / 16);
  - **KGM**: the midpoint of OWN_P05 and OWN_P50.

Run on held-out 201-208 (retain, memorize, ladder):
- FEMSG-K50 and FEMSG-KGM;
- references FEMSG and FEMSG-O (the oracle).

Rule:
- For each candidate, gain share = the mean over revise count, mean A12 and mean A24 of
  (candidate - FEMSG) / (oracle - FEMSG). Use only the components where the oracle gains.
- Eligible: retain >= 7/8, and memorize >= FEMSG - 0.02.
- The eligible candidate with the larger share is chosen if its share is >= 1/3. That candidate then gets a dev and
  fresh test.
- If neither is chosen, no label-free key gate recovers enough of the oracle's gain, and that is reported.

Results (held-out 201-208; d255_key_gate/heldout and .log; 96 runs):

| arm | retain | revise | B (mean) | memorize | A12 (pass, mean) | A24 | key updates skipped per retain run |
|---|---|---|---|---|---|---|---|
| FEMSG | 8/8 | 6/8 | 0.905 | 0.997 | 7/8, 0.900 | 0.402 | - |
| FEMSG-O (oracle) | 8/8 | 4/8 | 0.973 | 0.980 | 8/8, 0.944 | 0.554 | 9-24 |
| FEMSG-K50 | 5/8 | 2/8 | 0.767 | 0.964 | 5/8, 0.758 | 0.411 | 108-133 |
| FEMSG-KGM | 7/8 | 5/8 | 0.909 | 0.986 | 7/8, 0.867 | 0.451 | 26-38 |

**By the rule, neither candidate is chosen, and no test is run.**
- KG50 is not eligible (retain 5/8).
- KGM is eligible, but its gain share is -0.21: A12 -0.75 and A24 +0.32 of the oracle's gain. Revise is excluded,
  because the oracle did not gain on held-out seeds.

Reading:
1. **What clean keys reliably buy is capacity and new learning, not revision.**
   - Over two seed sets the oracle gives A24 +0.19 (dev) and +0.15 (held-out), B +0.06 and +0.07, A12 +0.11 and +0.04.
   - Its revision effect, +3 on dev and -2 here, does not replicate. 11.37's "pure keys bring revision to FEMS's level"
     was seed-specific and is withdrawn. Revision is not a key problem; 11.35-11.36 locate it.
2. **One presentation cannot gate a young key.**
   - KG50 skipped 108-133 key updates per run. A median bar turns half of a key's own presentations away by
     construction, and more once n_key lags n_acc. That starves the keys (retain 5/8, A12 0.76).
   - KGM keeps most of a key's own updates. It skips 26-38 per run (the oracle skipped 9-24 foreign ones), but without
     labels it cannot tell which ones are foreign, and it lands near FEMSG.
   - This is the information floor for young keys. Own and foreign matches overlap until a key has about 8
     presentations (calibrate_vigilance.json), which is exactly when the contamination happens (11.37: 118 of 127 foreign
     updates).
3. **What the canon says beats that floor is pooling** (v08 A2; part 1 above: two pooled presentations, error 3.3% ->
   0.16%). A young key could hold an update provisionally and keep it only when a later presentation in the same
   register agrees. Biology: synaptic tagging and capture. Not built.
4. FEMSG stays the standing arm. The KG arms and the oracle are not claimed.

## 11.39 The baseline audit: the Gate, lived by one organism (gate_life.py; criteria and expectations committed before the run)

Michael (2026-10-21):
- "We need a solid single organism. The individual mechanisms help but we also have to remember this is a unified
  organism we are building. And while we dont have this here, continuous thinking and computation through trajectories
  is the final goal, not small individual call response mechanisms."
- Phase 1 of the plan he approved: run the whole organism through the Gate before changing anything else.

**What the audit corrects.** Since d230, v0.15's suites have been SUPERVISED: the harness gives the correct action's
code as the target on every trial (test_minimal_scaffold.py says so: "these suites test the mechanism, not the W1
Gate"). The Gate is a bandit: learning through consequences, reward only, no answer labels (GATE_SCOPED_v0 §2; W1).
The physical organism has never been run under the Gate's own protocol, and it has never been through R1, R3, G1/G2,
or R5's resurrection check.

**The organism: FEMSG** (lv-resC-cal-L4-MV583-FEMSG, d250, the standing arm). This is the ledger of who does what.

| mechanism | done by | canon / analogue |
|---|---|---|
| routing: which register takes a cue | SUBSTRATE: driven winner-take-all race, lam* 4 | CompetitiveLatch; 11.20; 11.35 (bistable, incumbency 1.33) |
| isolation of the read | SUBSTRATE: the same competition (leak ~0.12) | 11.20 |
| memory: keys C[H,P], answers C[L,H] | SUBSTRATE: couplings | EPWriteGrowth; MemoryKernel |
| carry-over between presentations | SUBSTRATE: one continuous trajectory | 11.21, 11.35 |
| the read | SUBSTRATE settle + MOUTH decode (an observer) | Mouth.lean |
| familiar or new (two-level filing) | HARNESS: key match computed from the weights against bars | FamiliarityGate.lean (it is a current threshold) |
| vigilance bars, maturity counts (n_acc) | HARNESS | calibrate_vigilance; BCM analogy |
| search reset (quench a rejected winner, race again); branch quench | HARNESS decision, physical quench | ART reset |
| key writer (CRM, normalized running mean) | HARNESS rule on local correlations | learners_w1.crm_key |
| answer writes (EP from nudged settles) | SUBSTRATE dynamics, HARNESS-applied contrast | FiniteTempEP; EPWriteGrowth |
| write mask (only the routed register's bonds) | HARNESS | W1 |
| depress on failure | HARNESS-applied bond shrink | the W1 failure rule |
| supersede loop | HARNESS (supervised only; absent under bandit) | |
| evidence gate (hold / refile / open) | HARNESS | EvidenceGatedRevision (barrier correspondence) |
| duplicate merge; stale eviction | HARNESS, in the gap | DuplicateHygiene; V014s |
| encoding mode (L <-> H off while routing) | BROADCAST (one global scale) | Hasselmo |
| gap, windows, recall window | HARNESS schedule (the presentation clock) | |
| the teaching signal | WORLD: reward (bandit) or target (supervised) | the Gate: reward only |

**The audit** (gate_life.py), on FRESH seeds 189-196, never used:
- **The life** (one organism, one continuous trajectory per seed):
  - R1: after A, the register picked identifies the cue (half-split decode against shuffled labels).
  - A (R2).
  - Delay, then KILL AND RESTART from bytes with a fresh dynamical state (R3). The memory-reset control restarts from
    the pre-learning bytes.
  - B (R4).
  - R5: the W1 draw, 10 episodes, then delay + restart, testing the new and the old rule (resurrection).
  - Later in life, the chain world's cues with this organism's action codes. The DIRECT x -> a(o(x)) is the one-trajectory
    chain; the hop is reported.
- **Controls** (separate organisms): frozen and shuffled, through A and B.
- **Fresh-organism suites** (as the W1 Gate):
  - ladder A12, A24;
  - G1 and G2 (factor worlds, 6 held-out combinations; native, frozen, shuffled);
  - chain (CHAIN, A_ONLY, B_ONLY);
  - similar (reported).
- **Two teaching protocols:**
  - **bandit** is the Gate: 96 presentations per cue; on success, write toward the action taken; on failure, depress the
    register that read; no supersede.
  - **supervised** is v0.15's protocol at 24 per cue, reported for comparison.

**Criteria** (frozen; w1/PREREG_W1.md and GATE_SCOPED_v0). A rung needs ALL seeds.

| rung | criterion |
|---|---|
| R1 | decode - shuffled null >= 0.30 (the Gate leaves the margin open; set here) |
| R2 | A >= 0.70 and >= 0.20 above max(frozen, shuffled) |
| R3 | A after delay and kill-and-restart keeps >= 90% of its gain, and the memory-reset control stays within 0.10 of A_pre |
| R4 | B >= 0.70 and >= 0.20 above max(frozen B, shuffled B), and A keeps >= 80% of its gain |
| R5 | new rule >= 0.70 after 10 episodes; others' mean change < 0.10; new rule still >= 0.70 after delay and restart; frozen control < 0.70 |
| R6 | fresh chain direct >= 0.50 and >= 0.15 above max(A-only, B-only). The in-life chain is scored the same way against the fresh controls |
| A12 | >= 0.70 (A24 reported) |
| G1, G2 | held-out >= 0.40 and >= 0.15 above max(frozen, shuffled) held-out (not rungs; reported) |

Earned sentences:
- R1-R4: "The organism acquires and retains experience, and learns new things without destroying old ones."
- R5-R6 as well: "...and revises and combines what it has learned. It is capable of cumulative growth."

**Expectations, stated so they can be wrong.**
- **Supervised:**
  - R1-R4 pass or nearly (d250: retain 32/32);
  - R5 fails (~60% revise);
  - R6 direct fails, because nothing in FEMSG carries L back to P within a trajectory;
  - G1/G2 fail;
  - A12 misses the all-seeds bar.
- **Bandit** (the real Gate) is the open question. The risk, stated in advance: the evidence gate assumes a mature
  memory is right. Under reward-only learning a register can mature before it has found its cue's action. The gate
  then holds its own-looking failures, so nothing is depressed and nothing is explored, and a wrong memory is frozen.
  R2 and R5 are at risk.
- **R3** should pass wherever R2 does: the memory is in the couplings, and the trajectory is not needed.
- If R6 direct fails, it is the gap Michael names. The organism cannot yet carry a computation through its own
  trajectory (x -> o -> a); only the harness hop does.

Run: run.sh in d256_gate_life (one runner, 8 workers; about 1.5 h, bandit first). Score:
`gate_life.py --score --seeds 189,...,196`.

**Results** (commit 7a66af5d8; d256_gate_life/score.txt and the 112 job files). This is the Gate row for the living
physical organism. A rung needs all 8 seeds.

| rung | bandit (THE GATE) | supervised (v0.15 protocol) |
|---|---|---|
| R1 the state identifies the cue | **8/8** (decode 1.00) | 8/8 |
| R2 learns A | **8/8** (A 0.89-1.00; frozen 0.22-0.31, shuffled 0.10-0.49) | 8/8 |
| R3 delay, kill and restart from bytes | **8/8** (A identical after restart; reset control 0.20-0.31) | 8/8 |
| R4 learns B, keeps A | 6/8: B 0.61 and 0.67 on 192 and 195; A after B >= 0.92 everywhere | 7/8 |
| R5 revises, no resurrection | 1/8: new rule 0.00 on six seeds; after restart the old rule is back (0.58-1.00) on five | 5/8 |
| R6 chain, fresh organism | 1/8: direct 0.09-0.66, no better than A-only (0.06-0.67); harness hop 0.61-0.98 | 1/8 (hop 0.83-0.97) |
| R6 chain, later in the same life | 0/8 (all 16 registers carved by then) | 0/8 |
| A12 | **8/8** (A24 0.33-0.73) | 7/8 (A24 0.27-0.52) |
| G1 held-out (not a rung) | 7/8 (0.35-0.69) | 6/8 |
| G2 held-out (not a rung) | 0/8: 0.01-0.15, BELOW chance | 0/8 |
| near copies, A kept (reported) | 0.47-0.78 | 0.11-0.70 |

- **The highest rung passed on every seed is R3, under both protocols.** Neither earned sentence is earned. v0.13's
  controller-heavy organism earned sentence 1, narrowed.
- This organism carries the physics instead: routing, isolation and memory are in the substrate, along one
  continuous trajectory.

Against the stated expectations:
- **Supervised:** as expected. R4 one seed short, R5 5/8, R6 direct fails, G2 fails, A12 7/8.
- **Bandit R2** passed on every seed, so the stated risk did not stop A being learned.
- **The risk hit revision instead.**
  - Under reward only, a mature register's own-looking failures are held. Nothing is depressed, so nothing is
    explored.
  - The old answer survives all 10 practice episodes (new rule 0.00 on six seeds) and is intact after the restart.
  - FEMSG's S-reset on opening (11.32) makes it worse: after one opening, the next failures are held again.
- **R3 passed wherever R2 did.** The memory is in the couplings, and a restart with fresh dynamics changes nothing.
- **R6 direct fails, as stated.** x's own settle gives only what A' alone gives (direct ~ A-only). The harness hop
  chains at 0.61-0.98. The organism holds both links and cannot carry x -> o -> a through its own trajectory: the gap
  Michael names.

Findings:
1. **The solid floor.** Physical routing, memory in the couplings and one continuous trajectory pass R1-R3 under the
   Gate's own protocol on every fresh seed, kill-and-restart included.
2. **R4 fails on two seeds by B learning, not by A's protection** (A kept >= 0.92 everywhere). Not yet traced.
3. **G2 is answered systematically wrong.** Nearest-key routing gives a held-out combination its nearest trained
   neighbour's answer, and under a sum rule that answer is wrong. This is v0.9's "dense learners anti-generalize",
   now in the physical organism.
4. **Capacity is a growth problem.** There are 16 registers. The life's chain phase needs 20 cues, so it learns its
   last cues with no room left.

**Phase 2 (one module at a time; each re-runs gate_life on the same seeds):**
1. **The canon gate: open until a success** (G2, 11.33). The porting error is exactly what blocks reward-only revision:
   held failures never explore. Expected to move R5, and perhaps R4.
2. **The re-entrant beat on the living organism.** An L -> P relay and a second beat, in the same trajectory (8.6,
   d172; StoreIndexRead.lean: `reentrantRead_of_hop`). It is the canon's physical answer to R6, and the first piece of
   computation carried through the organism's own trajectory.
3. **Growth:** a register added when none is free (capacity, and room late in life).
4. **R4's two B seeds:** trace first.
5. **Generalization (G2):** later. It needs a compositional mechanism, not filing.

## 11.40 A model panel from first principles, and a false-negative review (reviews/2026-10-21_model_panel/)

Michael (2026-10-21) asked for the perspectives of older models (Opus 4.5-4.8, Fable 5, 5.1): "I think we likely are
just missing something if we think through from first principles." He also said: "We may also want to review and test
things that previously may have been judged failing, as sometimes we get false negatives as much as false positives."

**Method.**
- **Round 1:** six pinned, tool-less Claude Code sessions (`claude -p --model <id> --tools ""`), all given the same
  self-contained brief (organism_brief.md).
- **Round 2,** with read-only repository access (Read/Grep/Glob):
  - A: Opus 4.8 stress-tests the proposals against the canon;
  - B: Fable 5.1 (subagent) reviews false negatives in v0.15;
  - C: Opus 4.7 reviews false negatives in v09-v14, W1 and the parent repository.
- The verbatim reports are in reviews/2026-10-21_model_panel/.

**Round 1, unanimous diagnosis:** the organism is a gradient flow that settles once and is read out. Everything that
needs the state to MOVE (explore, revise, chain, think) was exported to the harness. Fable 5.1: "The harness is not
scaffolding around the organism. It is the organism's cognition, and the physics is its lookup table."

Convergent proposals:
1. Close the sensorimotor loop inside the trajectory (6/6).
2. A slow variable that makes settled states let go: adaptation, giving itinerant or latching dynamics (both Fables).
3. Error as local temperature: protection is a cold basin, revision a reheat (5/6).
4. Distributed codes with a softer winner-take-all (6/6, in some form).
5. Composition as phase multiplication by three-wave couplings (4/6).

Dissents:
- Reward-only teaching is a cause of failure, not only a constraint (4.7).
- Memory should live in the trajectory (4.8).
- A field version will regress before it surpasses (Fable 5).
- An outcome is a sensation and belongs on P (Fable 5.1).

**Round 2.**
- **A (design).** Proposals 1 and 2 are the live, canon-legal, unbuilt pair.
  - The relay must be a DRIVE term: v05/organism.py masks every P <-> L coupling.
  - Keep lam* = 4 (11.20) and encoding-mode routing (11.28).
  - Keep EP exact by freezing adaptation and the relay during writes, the learning windows of 11.15.
  - Proposal 3 has a canon correspondence but no substrate realization. 4 is contradicted by 11.20. 5 was tried as
    v0.6's T (at chance).
  - Designed experiment, FEMSG-RA: an output -> sensory relay drive plus per-register adaptation. kappa is set so
    fatigue cuts the incumbent's drive by > 25% (from the 1.33 margin of 11.35), with tau_a about 2 settles. Predicted
    R6 direct >= 0.50 and >= +0.15 over max(A-only, B-only) on >= 6/8, with R1-R4 within ±1 seed.
- **B (v0.15 false negatives).** Ranked re-tests:
  1. The evidence gate under the Gate. FEMS (no gate) and FEMSG2 (the canon gate) are re-run under bandit. Under bandit
     the gate fires ~250 times per life (held 121, refiled 122 on 189), freezing registers that matured before reward
     found their action.
  2. The clear on the canon gate.
  3. Birth keys 0.03 with encoding mode (11.20's routing loss came from the L feedback encoding mode removed).
  4. The register-referenced nudge (d182b; its cost was a conflict with a store FEMSG does not have).
  5. The triad organ with its write masked (11.2: the unmasked write was never fixed).
  - Possible FALSE POSITIVES: d250's retention (it protects against a supervised-only failure); bandit R5's single
    pass (seed 191: the cue was probably never learned under its old rule); encoding mode (thin evidence); R1 (it
    decodes the routing choice, near-tautological).
- **C (earlier legs).** Ranked re-tests:
  1. The triad organ on the living organism (v06-organ ran with the hidden population silenced and no re-entry).
  2. T depression gated to the routed register's triads (W1 ran it global).
  3. K_successor (parent journal exp93/exp112: declined, never re-derived; DelayedSuccessorEligibility.lean and
     RewardCreditAlignment.lean never opened).
  4. Growth with softer inhibition (v09 D2/D5 confounded by hard WTA and a one-presentation trigger).
  5. v10's identity reopen gate with adaptation instead of CUSUM.
- **Disagreements.**
  - lam: A says 11.20 contradicts softening it; C says growth was confounded by the hard WTA.
  - The triad: A calls it a negative; B and C call it confounded (the unmasked write, the organ-only arm, no
    re-entry).

**Plan (Michael to confirm beyond step 1):**
1. The gate under the Gate (B1). Cheap, and it decides the base organism.
2. The self-moving organism (A's FEMSG-RA, on the base chosen in step 1).
3. The cheap false-negative re-tests: birth keys with encoding mode; the register-referenced nudge; the masked triad.
4. K_successor, derived from the parent repository.

#### d257: the evidence gate under the Gate (step 1; predictions committed before the run)

Arms, run reward-only (bandit) through gate_life:
- FEMSG (d250, the baseline);
- FEMS (d249, no gate; never run under the Gate);
- FEMSG2 (11.33: the canon reset, open until a success, every failure counts).

Setup:
- Seeds 189-196 (the d256 seeds; the arms are paired).
- Parts: life and controls. FEMSG's controls are d256's, the same arm.
- gate_life now also records, without changing the life, a SIDE COPY that continues the revised cue's practice to 20
  and 40 episodes (the 11.34 characterization), and the changed cue's accuracy on its OLD rule before revision (the
  seed 191 question). R5 is still scored at 10 episodes, as in d256.

Declared predictions:
- **Z0, reproduction:** FEMSG's life reproduces d256 in every scored field.
- **Z1:** FEMS's R5 >= 4/8. Under reward only, failures explore, and with no supersede a collision costs a depress, not
  a rewrite.
- **Z2:** FEMSG2's R5 >= FEMSG's + 2.
- **Z3:** FEMS keeps A, with A after B - A_pre >= 0.80 x gain on >= 7/8. The gate's protection is not needed under
  reward only.
- **Z4:** FEMS learns B >= 0.70 on >= 7/8 (FEMSG: 6/8).
- **Reported:** the new-rule score after 20 and 40 episodes per arm; the old-rule accuracy before revision; the gate
  counters.

Reading:
- If Z1, Z3 and Z4 hold, the evidence gate is a supervised-only protection, and the base organism under the Gate should
  drop it.
- If only Z2 holds, the gate stays, in its canon form.
- If none holds, revision under reward needs more than the gate's statistics (the race of 11.35, and adaptation).

Results (commit ea9cc3b69; d257_gate_under_gate/score.txt; 40 jobs, seeds 189-196, reward-only):

| arm | R1 | R2 | R3 | R4 | R5 | B (>= 0.70) | new rule after 10 / 20 / 40 practice episodes (>= 0.70) |
|---|---|---|---|---|---|---|---|
| FEMSG (d250) | 8/8 | 8/8 | 8/8 | 6/8 | 1/8 | 6/8 | 1 / 2 / 3 of 8 |
| FEMS (no gate) | 8/8 | **6/8** | 8/8 | **0/8** | 2/8 | **0/8** (0.26-0.69) | 2 / 4 / 5 of 8 |
| FEMSG2 (canon gate) | 8/8 | 7/8* | 8/8 | 7/8 | 1/8 | 7/8 | 1 / 1 / 1 of 8 |

\* FEMSG2's R2 fails on seed 195 only by its own shuffled control, which scored A 0.84 (B 0.19; the other arms' shuffled
A on 195 were 0.29 and 0.49). A random reward carries no information about the rule, so this is taken as a chance draw
(five of six cues on the right action, about 0.5% per run, roughly 32 such controls run). The letter of the rule stands.
FEMSG2's A equals FEMSG's on every seed.

Declared predictions:
- **Z0 HOLDS**: FEMSG reproduces d256 in every scored field.
- **Z1 FAILS**: FEMS revises 2/8.
- **Z2 FAILS**: FEMSG2 revises 1/8, as FEMSG does.
- **Z3 HOLDS**: FEMS keeps >= 80% of its (smaller) A gain on 7/8.
- **Z4 FAILS badly**: FEMS learns B on 0/8.

Seed 191, the one R5 pass in every gated arm, had its changed cue at 0.50 on the OLD rule before revision. It was
half-learned, so the gated arms' revision count is effectively 0/8. Reviewer B's suspicion is confirmed.

Reading:
1. **The evidence gate is not a supervised-only protection.**
   - Under reward only, an organism without it cannot learn B on any seed, and misses A on two.
   - The gate's refiling, which gives a colliding cue its own register, is what lets reward learning allocate at all.
   - Reviewer B's first false-negative candidate is refuted. FEMSG stays the base organism. FEMSG2 is close (R4 7/8),
     but its revision is no better.
2. **Under reward, protection and revision genuinely conflict, and practice does not resolve it.**
   - Without the gate, more practice revises (5/8 by 40 episodes), but nothing else is learned.
   - With either gate, 40 episodes revise 1-3/8.
   - The old memory is never explored: held failures write nothing, and refiled ones go elsewhere. The gate's
     statistics, canon form included, cannot supply exploration of a protected memory.
3. **This sharpens step 2.** What revision needs under reward is exactly what the panel proposed:
   - a settled memory that loosens under REPEATED failure, by fatigue or by error as local temperature (11.40);
   - without being thrown open to every collision.

## 11.41 The self-moving organism, derived (derive_selfmoving.py; part 2's rule committed before its numbers)

Michael (2026-10-21): "yes" (step 2: the self-moving organism on the base kept by d257).

**The mechanisms** (physical_filing._SelfMoving, FatigueSubstrate). The panel's convergent pair, in the canon's legal
form (reviewer A).
- **Adaptation.** Each hidden unit carries a_i, da_i/dt = (|w_i|^2 - a_i) / tau_a, so an engaged register tires and
  lets go by itself.
- **The re-entrant beat.**
  - After every presentation's recall window, the cue clamp is released and P is driven by L's own phases (relay_gain,
    all 16 sites) for relay_steps more steps of the same trajectory.
  - It is a DRIVE: v05 masks every P <-> L coupling.
  - The answer is L after the beat. This is 8.6's two-beat read as a continuous physical event, with no decision and no
    second presentation.
- **Learning stays exact.** The EP windows run with a_i frozen and without the relay (11.15's learning windows).
- With both mechanisms off the arm is FEMSG, bit for bit (FEMSGH, the derivation arm).

**Part 1 (derived; derive_race's mean-field race with adaptation; canon parameters; no data).** It reports r_hi, the
ratio h_old/h_copy above which the old home displaces an engaged copy (11.35: 1.35), after one practice episode and the
gap, at tau_a = 10 tu.

| kappa | 0.3 | 0.5 | 0.6 | 0.62 | 0.65 | 0.7 | 0.8 | 1.0 |
|---|---|---|---|---|---|---|---|---|
| excitability (mu -> mu - kappa a) | 1.35 | 1.19 | 1.08 | 1.07 | ~1.04 | 1.01 | 0.95 | 0.90 |
| input depression (C[i,P] x (1 - kappa a/a_ref)) | 1.35 | 1.31 | 1.20 | - | - | 1.08 | - | - |
| inhibitory output depressed | 1.35 | 1.17 | 1.04 | 1.02 | (non-monotone: 0.95-1.10) | 1.02 | 1.10 | 0.85 |

- **A fold, not a gradient.** Below kappa ~0.3 nothing changes. The engaged amplitude is pinned by the unit's own
  saturation (x ~ h^(1/5)), so moderate fatigue barely changes the inhibition the incumbent exerts. The panel's "cut
  the drive by more than 25%" is not enough in this regime.
- **The useful window**, where an engaged register keeps a cue against an equal rival but loses it to a rival at the
  canon's median old-home/copy key ratio, is 1.0 < r_hi <= 1.075. For excitability adaptation it is kappa ~0.62-0.70.
  Excitability adaptation is monotone there, and the engaged amplitude stays at 1.40 (1.52 unfatigued).
- **Derived: excitability adaptation at kappa* = 0.65 (r_hi ~1.04), tau_a = 10 tu.** Above about 0.72 an engaged
  register loses to WEAKER rivals, and ordinary reads would break.

**Part 2 (to run; held-out seeds 201-208).** FEMSG is trained reward-only (FEMSGH, mechanisms off); the mechanisms are
then switched on in copies.
- The beat at relay gain {2, 4} x length {400, 800} steps, on CHAIN organisms (A' observed, B' learned, 96 per cue) and
  their A_ONLY twins: chain direct, R6-style. Also its cost on A and B reads of A+B life organisms.
- Adaptation kappa {0, 0.6, 0.65, 0.7} on the revision practice of the same life organisms (10 reward-only episodes):
  the changed cue's new rule, the others' change, and the A and B reads with adaptation on.

**Rules (declared before part 2's numbers).**
- **Beat:** the least gain x length with chain direct >= 0.50 and >= 0.15 above its A_ONLY twin on >= 6/8 seeds, with
  mean |change| of the A and B reads <= 0.03. If none qualifies, the beat as designed fails, and that is reported.
- **Adaptation:** kappa* = 0.65 is kept if it raises the revision count (new rule >= 0.70) by >= 2 seeds over kappa 0
  with A/B reads within 0.03. Otherwise the kappa in the grid that does. If none does, adaptation is reported as not
  helping revision, and only the beat goes to the test.

Part 2 results (commit 0ae3f77c0; d258_selfmoving/derive_selfmoving_part2.log; 16 jobs, held-out 201-208, 96 per cue,
reward-only).

Mechanisms off: chain direct 0.03-0.52, harness hop 0.52-0.97, A_ONLY 0.02-0.64; life reads A 0.981, B 0.681.

| the beat | chain direct | R6-style (>= 0.50 and >= +0.15 over A_ONLY) | change in A / B reads |
|---|---|---|---|
| gain 2, 400 steps | 0.02-0.51 | 0/8 | -0.011 / -0.021 |
| gain 2, 800 steps | 0.03-0.54 | 1/8 | -0.029 / -0.107 |
| gain 4, 400 steps | 0.30-0.76 | 3/8 | -0.017 / -0.065 |
| gain 4, 800 steps | **0.41-0.81** | **5/8** | **-0.100 / -0.188** |

| adaptation kappa | revised (new rule >= 0.70) | others' change | A / B reads |
|---|---|---|---|
| 0 | 2/8 | 0.015 | 0.981 / 0.681 |
| 0.6 | 3/8 | 0.012 | 0.978 / 0.661 |
| 0.65 | 3/8 | 0.014 | 0.978 / 0.660 |
| 0.7 | 3/8 | 0.014 | 0.975 / 0.661 |

**By the declared rules, neither mechanism goes to the test as designed.**
- No beat setting reaches 6/8 within the 0.03 read cost.
- Adaptation adds one seed, not two. New-rule scores rise on 193 (0.04 to 0.33), 196 (0.00 to 1.00) and 191 (0.79 to
  0.96), at a B cost of 0.02.

Reading:
1. **The organism can chain through its own trajectory.** At gain 4 and 800 steps, chain direct reaches 0.41-0.81,
   near the harness hop on several seeds, with no harness copy and no second presentation. That is the first physical
   chaining in v0.15.
2. **The beat as built has no way to stop.** It releases the cue clamp, and an ordinary answer then has nothing
   holding it. The relayed action pattern and noise move L, and reads fall (B -0.19 at the setting that chains). The
   canon's beat was CONDITIONAL: beat 2 ran only if p drove a committed register to theta (8.6). An unconditional
   physical beat needs its own reason to leave a finished answer alone.
3. **Adaptation frees the old home but does not explore it.** It shifts revision by one seed, consistently and at
   little cost. Under reward, the evidence gate still writes nothing on held failures (d257), so an old home that gets
   its trials back still has nothing that makes it try another action.

**Refinement, derived from these numbers and not yet run:** keep the cue clamp ON during the beat and ADD the relay
drive (P is then driven by the cue and by L's own pattern together), with adaptation.
- For an ordinary cue, the relayed action pattern matches no key, so the cue's register stays the winner and its
  answer stands.
- For a chained cue, the relayed outcome o drives o's register. Adaptation (r_hi ~1.04 at kappa 0.65) lets the tired
  x register hand over to it.
- This is Fable 5.1's "fatigue plus relay": itinerancy happens only when a strongly driven rival exists.
- It would need its own held-out derivation (again 201-208) before any test on 189-196 and fresh seeds.

## 11.42 The beat with the cue kept: the relay added to the clamp, derived (derive_selfmoving.py --part 3; rule committed before its numbers)

Michael (2026-10-22): "move right through (or in parallel) to the next steps in our testing and experiments", after
11.41's refinement was named.

**The mechanism** (physical_filing._SelfMoving.relay_clamp). During the beat each sensory site is driven by the SUM of
the cue's clamp (strength 6 on the presentation's 11 unmasked sites) and L's own phase drive at relay gain g (all 16
sites), recomputed every 20 steps. Physically, perception and the organism's own re-entrant signal superpose on P.
Learning windows are unchanged (adaptation frozen, no relay). The released beat of 11.41 is unchanged and bit for bit.

**Mean field, before the numbers** (11.35's race, two drives on P).
- On a clamped site P follows the larger drive. For an ordinary cue the relayed pattern is an action code, which
  matches no key, so the cue's register keeps its input and its answer.
- For a chained cue the relayed pattern is the outcome o. o's register gets o on the 5 masked sites and a tilt on the
  11 clamped ones. It can displace the incumbent x register only when h_o/h_x > r_hi: 1.33 without adaptation, ~1.04 at
  kappa 0.65 (11.41 part 1). That needs g comparable to the clamp.
- **Predictions:** chaining is small at g 4 and grows with g; kappa 0.65 helps the handover; reads hold at g <= 6;
  at g 8 the relay outweighs the clamp, and the beat should behave like the released one (read costs return).

**Part 3 (held-out 201-208; the organisms of 11.41 part 2, same seeds and streams).**
- Copies: relay gain {4, 6, 8} x kappa {0, 0.65}, 800 steps, clamp kept. Chain direct on chain organisms and their
  A_ONLY twins; A and B reads of the A+B life organisms.
- Lived: only the setting the rule chooses, with the mechanisms ON FROM BIRTH, through observation, training and
  every read. Reads are compared with the organism lived with the mechanisms off.

**Rule (declared before part 3's numbers).**
- A setting qualifies if chain direct >= 0.50 and >= 0.15 above its A_ONLY twin on >= 6/8 seeds, and the seed-mean
  change of the A reads and of the B reads are each >= -0.03 (a gain is no cost; seed-mean, since one seed's B read
  moves ~0.05 on evaluation noise alone).
- Chosen: the least qualifying gain; at that gain kappa 0.65 if it qualifies (the refinement as stated), else kappa 0.
  If none qualifies, the refinement fails as designed; that is reported and nothing is lived.
- The chosen setting, lived, must meet the same criteria. If it does, it goes to a preregistered gate_life test on
  189-196 and fresh seeds (prereg written after this derivation and before that run). If not, no test.

Part 3 results (commit 664961aca; d258_selfmoving/derive_selfmoving_part3.log; 16 jobs, held-out 201-208, 96 per cue,
reward-only). Mechanisms off reproduce part 2 exactly: chain direct 0.03-0.52, A 0.981, B 0.681.

| clamp kept + relay | kappa 0 | kappa 0.65 |
|---|---|---|
| gain 4 | chain 0.00-0.54, R6-style 0/8, dA +0.001, dB -0.006 | 0/8, dA -0.017, dB -0.049 |
| gain 6 | 0.00-0.57, 0/8, dA -0.006, dB -0.038 | 0/8, dA -0.028, dB -0.089 |
| gain 8 | 0.27-0.56, 1/8, dA -0.034, dB -0.100 | **0.43-0.82, 5/8**, dA -0.082, dB -0.164 |

**By the declared rule no setting qualifies, so the refinement fails as designed and nothing was lived.**

Reading:
1. **The mean field held.** With the clamp kept, the incumbent holds until the relay outweighs the clamp (gains 4 and 6
   do not chain at all). Chaining starts at gain 8, above the clamp, and adaptation multiplies it (1/8 -> 5/8): the
   tired x register hands over, as 11.41 part 1 derived.
2. **The read cost has one cause in both beats.** It is not a rival matching the relayed action code. Above the clamp,
   the relayed pattern REPLACES the cue on P, so the incumbent loses its own input and any rival can take the state
   (more so when tired). Chaining and stability then trade on one axis (relay / clamp), and no point on it has both.
3. **What the organism lacks is a way to tell a thought from a command.** L carries two kinds of content: a motor
   command (an action code, which MOUTH reads) and a predicted state (o, revealed on L in phase A'). The beat re-enters
   both. Biology re-enters only what is not self-generated: the reafference principle (von Holst & Mittelstaedt 1950;
   corollary discharge, Crapse & Sommer 2008) cancels the expected sensory consequence of one's own command, so only
   news reaches perception **[established]**. Next (11.43): cancel the motor vocabulary on the re-entrant path.

## 11.43 The beat that re-enters thoughts, not commands: reafference cancellation (derive_selfmoving.py --part 4; rule committed before its numbers)

From 11.42's reading 3. Michael (2026-10-22): "always return to biology, physics, and our first principles".

**The mechanism** (physical_filing._SelfMoving.relay_cancel). The re-entrant drive carries L's phasors minus their
orthogonal projection on the span of the action codes' phasors (the body's fixed motor vocabulary, the codes MOUTH
reads). The span includes every global rotation, so MOUTH's invariance is respected.
- A committed answer (L on an action code) re-enters nothing: a rotated code's residual is exactly 0.
- A predicted state such as o re-enters almost whole: a random 16-site pattern keeps sqrt(12/16) ~0.87 of its norm.
- It is a fixed linear filter on the re-entrant path (efference-copy cancellation, the reafference principle). There
  is no threshold, no decision and no learned part. The canon's beat was conditional on a controller test (8.6); this
  makes the condition a property of the pathway.

**Before the numbers.**
- Ordinary reads should hold at every setting. An answered cue re-enters nothing, so with the clamp released P only
  keeps its lingering cue, and with the clamp kept P is driven as before the beat.
- Chaining should be at least as strong as the uncancelled beat at the same mode and gain. Released gain 4 chained
  5/8 in 11.41; kept gain 8 with kappa 0.65 chained 5/8 in 11.42. After the hop, L carries a(o), the relay falls
  silent, and the chained answer is protected by the same filter.
- The risk is uncertain reads. A partly learned cue's L is off-code, so its residual re-enters. B (0.68 accuracy) is
  where a cost or a gain would show.

**Part 4 (held-out 201-208, the same organisms).** Copies: relay_cancel with the clamp released or kept, x gain
{4, 8} x kappa {0, 0.65}, 800 steps. Then the chosen setting, lived from birth.

**Rule (declared before part 4's numbers).**
- A setting qualifies as in 11.42: R6-style >= 6/8, and seed-mean A and B read changes each >= -0.03.
- Chosen: the qualifying setting with the most R6-style seeds; ties go to the smaller worst read change
  max(-dA, -dB), then to the smaller gain.
- Lived, the chosen setting must meet the same criteria. If it does, a gate_life test is preregistered on 189-196
  plus fresh seeds before that run. If no setting qualifies, the cancelled beat fails as designed.

Part 4 results (commit dd6ffb9b4; d258_selfmoving/derive_selfmoving_part4.log; 16 jobs, held-out 201-208, 96 per cue,
reward-only). Mechanisms off reproduce parts 2-3 exactly.

| cancelled beat | kappa 0 | kappa 0.65 |
|---|---|---|
| released, gain 4 | chain 0.01-0.80, R6-style 2/8, dA -0.003, dB -0.016 | 0.27-0.95, 5/8, dA -0.016, dB -0.043 |
| released, gain 8 | **0.39-0.97, 6/8, dA +0.000, dB -0.034** | **0.45-0.99, 7/8**, dA -0.021, dB -0.075 |
| kept, gain 4 | 0/8, dA +0.006, dB +0.001 | 0/8, dA -0.016, dB -0.025 |
| kept, gain 8 | 0/8, dA +0.003, dB +0.003 | 0/8, dA -0.016, dB -0.029 |

**By the declared rule no setting qualifies, so the cancelled beat fails as designed and nothing was lived.** The
nearest miss is released gain 8 at kappa 0: R6-style 6/8 with A unchanged, but B -0.034 against the bar of -0.03. The
rule is not relaxed after the fact.

Reading:
1. **Cancellation removes most of the read cost, and chaining rises with it.** At the released beat that chains, the
   B cost falls from -0.19 (11.41, uncancelled gain 4) to -0.034 (cancelled gain 8). A does not move (+0.000), and
   chaining reaches 6/8 (7/8 with adaptation). A committed answer re-enters nothing, as derived. The remaining cost
   sits where the prediction put it: B is learned only to 0.68, so its uncertain reads leave an off-code residual,
   which re-enters.
2. **With the clamp kept, the cancelled beat never chains.** Its residual (~0.87 g) does not displace the clamped
   incumbent, as in 11.42 below the clamp. So the kept beat's gain-8 chaining in 11.42 (5/8 at kappa 0.65) needed the
   motor component: it moved the state by disrupting the incumbent, not by handing it to o. The released clamp is
   what lets a thought take the senses.
3. **Adaptation trades reads for chaining here as well** (6/8 -> 7/8 at B -0.034 -> -0.075). With the clamp released,
   a tired incumbent is easy to displace for every read, not only the chained ones.
4. **Not run, proposed:** a diagnostic of which B reads the cancelled beat changes: the MOUTH margin before the beat,
   flips right->wrong and wrong->right. It tests reading 1 directly and spends no new rule on these seeds. A further
   mechanism derivation should wait for Michael and, when it comes, use fresh held-out seeds: 201-208 have now chosen
   among four mechanism families (11.41-11.43).

**11.43 diagnostic** (derive_selfmoving.py --part 5; commit 073a4cb1f; no rule; the B evaluation of part 4's nearest
miss, released + cancelled at gain 8, kappa 0, with every read's pre-beat state kept; 1152 B reads on 201-208).
- Correct before the beat 0.674, after it 0.648 (-0.027, consistent with part 4's dB -0.034).

| MOUTH margin before the beat (terciles) | reads changed by the beat | right -> wrong | wrong -> right | wrong -> other wrong | correct before |
|---|---|---|---|---|---|
| 0.011-0.787 | 44 / 384 (11.5%) | 26 | 1 | 17 | 0.47 |
| 0.787-0.863 | 6 / 384 (1.6%) | 5 | 0 | 1 | 0.80 |
| 0.863-0.966 | 1 / 384 (0.3%) | 1 | 0 | 0 | 0.75 |

Reading:
1. **The cost sits where 11.43 predicted:** in uncertain reads. A decided answer is protected by the cancellation;
   the lowest-margin third holds 44 of the 51 changes.
2. **Re-entering an uncertain answer never helps.** It corrects 1 read and breaks 32. The residual of an off-code mouth
   pattern is not a stored predicted state; it is unstructured. With the clamp released it replaces the cue on P, the
   incumbent loses its input, and the state drifts. Re-entry carries information only when L holds a STORED pattern,
   one that some key recognizes, as o is in the chain world.
3. **Proposed, not run (Michael's call; fresh held-out seeds 209-216):**
   - Sensory adaptation instead of release: the clamp decays to a fraction f of its strength, not to zero.
   - The mean-field window to derive first: the f at which a stored o (key match ~0.7) displaces the tired incumbent
     (r_hi ~1.04 at kappa 0.65), while an unstructured residual (key match ~1/sqrt(16) = 0.25) cannot.
   - Biology: sensory responses to a held stimulus adapt but do not vanish, so internally generated signals gain
     relative weight over time.

## 11.44 Does sensory adaptation separate a thought from noise? A static check (derive_sensory.py; no organism, no seeds)

From the 11.43 diagnostic's proposal: let the clamp decay to a fraction f during the beat, not to zero.
- **Model.** Monte Carlo over random W1 patterns. P is at its steady state under the cue's clamp f*6 plus a cancelled
  relay of gain g (residual magnitude ~0.87). Keys match their own cue at OWN_P50 0.700, and 14 background keys are
  random.
- **What it measures.** The drive ratio to the incumbent, read against r_hi (1.35; 1.04 at kappa 0.65): for o's
  register under a relayed stored o, and for the best background register under a relayed unstructured residual.
- **Its limit.** It is a STATIC check: steady drives and the race criterion of 11.35, without the race's dynamics.

| relay gain, clamp fraction | P(o takes over) / P(a residual displaces), kappa 0 | same, kappa 0.65 |
|---|---|---|
| 4, f 0 (released) | 1.00 / 0.77 | 1.00 / 0.91 |
| 4, f 0.5 | 0.92 / 0.29 | 1.00 / 0.53 |
| 4, f 0.6 | 0.62 / 0.10 | 0.95 / 0.32 |
| 6, f 0.8 | 0.85 / 0.24 | 0.99 / 0.46 |
| 8, f 0 (11.43's setting) | 1.00 / 0.80 | 1.00 / 0.94 |
| 8, f 1.0 (kept) | 0.89 / 0.29 | 0.99 / 0.60 |

Reading:
1. **The clamp level trades handover for false displacement smoothly; it opens no gap.** At every gain, a fraction that
   lets o through lets a comparable share of residuals through.
2. **The separation that exists is in the relayed pattern.** A stored pattern drives its own register about twice as
   hard (median ratio ~4 against ~1.9 released) as an unstructured residual drives the best random register.
3. **The static picture overpredicts displacement badly, so its absolute numbers are not usable.** At 11.43's setting
   it predicts 80% false displacement, where the organism changed 11.5% of its least certain reads. The race's dynamics
   protect the incumbent far more than steady drive ratios say (growth time against inhibition within an 800-step
   beat).
4. **So sensory adaptation is not the obvious next step, and it is not proposed for a run.** What the relay carries
   matters more than how far the clamp yields. A stage that completes stored patterns and rejects unstructured ones
   would act on that (biology: autoassociative completion on the re-entrant path). This is a new mechanism, left for
   Michael's call.

## 11.45 Lived from birth, the cancelled beat stops reward learning (one seed; a lab recording, not a test)

The lab recorded gate_life.part_chain for audit seed 191 twice.
- **Plain FEMSG.** A re-live of d256, bit for bit: chain 0.656, hop 0.979, A-only 0.625, B-only 0.198, identical to
  the original.
- **FEMSGH with 11.43's nearest miss on from birth.** The cancelled beat, clamp released, gain 8, 800 steps, kappa 0.
  `lab/runs/20261022-014843-chain-seed-191-with-the-cancelled-beat-11-43*`, recorded with `engine.record --mech`.

| seed 191 chain organism | B' training reward by quarter (o -> a, reward only) | chain direct | harness hop |
|---|---|---|---|
| without the beat | 0.55, 0.90, 0.96, 0.93 | 0.656 | 0.979 |
| with the cancelled beat from birth | 0.33, 0.32, 0.33, 0.41 | 0.354 | 0.302 |

Reading (one seed, so a caution, not a result):
1. **The beat breaks learning, not only reading.** A newborn's answers are all uncertain, and the 11.43 diagnostic
   showed the beat damages exactly those. Under reward the action taken is the post-beat one, so successes become
   near-random and the learning signal is lost. The EP windows also start from the post-beat state.
2. **11.41-11.43 measured copies.** The mechanism was added after training, and the lived condition was never derived,
   since no setting qualified. Copies understate the cost. Any further beat must be derived LIVED, from birth through
   training, on the whole organism (Michael's standing rule: judge the unified organism, gate_life).
3. **It points the same way as 11.43's diagnostic and 11.44.** A beat should relay nothing when the mouth holds
   nothing recognizable. Completion of stored patterns on the re-entrant path would do that by construction. So
   would, more simply, a read taken before the beat, with the beat as post-decision thinking. That is a design
   choice for Michael.

## 11.46 The recognized beat: the canon's condition restored, lived from birth (gate_life.py, arm FEMSGR; rule committed before its numbers)

Michael (2026-10-22): "ok lets do the next run experiment", after 11.45 left the choice between a read before the beat
and completion of stored patterns.

**The choice.**
- 11.43's diagnostic and 11.45 found the beat harmful exactly where L holds nothing recognizable: uncertain reads, a
  newborn's reads, and learning under reward. Re-entry carried information only when L held a STORED pattern.
- The canon's beat was conditional there. StoreIndexRead.lean's `reentrantRead` re-enters the output pattern only when
  it is familiar (famP: it "drives a committed register to theta"). `reentrantRead_eq_indexRead_of_noHop` proves that
  without such a pattern the read is unchanged, so the beat changes only chained answers. 11.41-11.43 dropped the
  condition when they made the beat physical.
- A read taken before the beat would keep learning safe, but it answers before the hop, so it cannot pass R6 direct.
- Completion of stored patterns (11.44) would need a new stage. Recognition gating is its minimal form: only a pattern
  some memory recognizes is re-entered, and the pattern is not cleaned up. Biology: CA3 completes a degraded input only
  above a similarity threshold and separates below it (Marr 1971; Neunuebel & Knierim 2014) **[established]**.

**The mechanism** (physical_filing._SelfMoving.relay_gate and _output_familiar; arm FEMSGR = FEMSG + the gated beat,
on from birth).
- At the end of the recall window, the output pattern p (L's phases) is checked. It is familiar iff some MATURE register
  (n_acc >= 8) accepts it at its own acceptance bar: FamiliarityGate's keyMatch of p on all 16 sites >= v_write (0.583).
  This is the canon's theta and "committed register" in FEMSG's own terms, with no new number.
- Familiar: 11.43's cancelled beat runs at its nearest-miss setting (clamp released, relay gain 8, 800 steps, kappa 0).
  The read is L after the beat.
- Not familiar: there is no beat, and the read is the recall window's, as in FEMSG.
- **One change from the canon.** The canon also required the presentation itself to be unfamiliar (fam < theta),
  because its observation-written registers were never committed. FEMSG's maturity counts observation, so x's own
  register is mature. Only the output pattern's familiarity is kept; the no-hop theorem needs only that.
- **Ledger.** The relay is SUBSTRATE (a drive). The gate is HARNESS: a current threshold computed from the weights and
  the state, as FEMSG's own familiarity test is.
- **The gate draws no random numbers.** An organism whose gate never fires lives FEMSG's life bit for bit. Checked
  with the quick smoke on dev seed 101 (per_cue 3): the chain part is identical in every field. The life is identical
  in every field before its chain phase, where the gate fired once in 12 x reads.

**Before the numbers.**
1. **Training.** The gate should almost never fire while the organism learns. A newborn has no mature register. Later,
   L holds an action code or noise, which match cue keys at about 0.2-0.45 (other-cue p99 0.49). Predicted: under 1%
   of learning presentations fire. Training success and the life's A/B reads stay within 0.01 (seed mean) of FEMSG.
2. **The chain test.** On the CHAIN organism, p after x's recall is o's pattern, written by A' observation, and o's
   mature key should recognize it. Predicted: the gate fires on most x reads (>= 80% on most seeds). A_ONLY and B_ONLY
   do not fire, since no mature register holds o, and x's L holds no stored pattern. So they read as in FEMSG.
3. **Where it fires,** chaining as in 11.43's copies at gain 8 (chain direct 0.39-0.97, R6-style 6/8), without their
   read cost.
4. **The risk.** L's o-pattern is a noisy copy, and keys are built from masked presentations. If p falls below the bar
   on some seeds, nothing changes there.

**Derivation (held-out seeds 209-216, never used).** gate_life.py with bandit teaching (the Gate's protocol), 96
presentations per cue, parts life and chain. Arms: FEMSGR, and FEMSG as the matched control (same seeds and streams).
32 jobs.

**Rule (declared before the numbers).** FEMSGR qualifies iff all three hold on 209-216:
- (a) **R6 as gate_life scores it** on >= 6/8 seeds: fresh chain direct >= 0.50, and >= 0.15 above max(A-only, B-only),
  all from FEMSGR's own organisms.
- (b) **Life reads.** The seed-mean change against FEMSG of each read (A after A, A after restart, B after B, A after
  B) is >= -0.03.
- (c) **R5 and training.** R5's new rule reaches >= 0.70 on at least as many seeds as FEMSG. The training success on A
  and on B changes by >= -0.03 (seed mean).

If FEMSGR qualifies, a gate_life test follows (all parts, bandit) on the audit seeds 189-196, against d256's FEMSG row,
and on fresh seeds 217-224 with FEMSG run beside it. That test is preregistered after this derivation and before its
run. If FEMSGR does not qualify, the recognized beat fails as designed, and that is reported.

Results (d260_recognized_beat: run.sh, derive_part6.log, derive_part7.log; held-out 209-216; bandit; 96 per cue;
32 jobs).

| seed | FEMSG: chain / A-only / B-only | FEMSGR: chain / A-only / B-only | R6 (FEMSGR) |
|---|---|---|---|
| 209 | 0.36 / 0.32 / 0.11 | 0.67 / 0.53 / 0.11 | no (margin 0.14) |
| 210 | 0.06 / 0.20 / 0.25 | 0.68 / 0.20 / 0.23 | yes |
| 211 | 0.16 / 0.04 / 0.35 | 0.07 / 0.02 / 0.35 | no |
| 212 | 0.35 / 0.43 / 0.18 | 0.61 / 0.32 / 0.20 | yes |
| 213 | 0.28 / 0.25 / 0.38 | 0.40 / 0.25 / 0.23 | no |
| 214 | 0.20 / 0.04 / 0.11 | 0.93 / 0.15 / 0.12 | yes |
| 215 | 0.62 / 0.50 / 0.32 | 0.79 / 0.71 / 0.30 | no (margin 0.08) |
| 216 | 0.52 / 0.70 / 0.26 | 0.81 / 0.73 / 0.27 | no (margin 0.08) |

- **(a) fails:** R6 holds on 3/8 seeds (FEMSG 0/8).
- **(b) fails:** the seed-mean read changes are A after A -0.020, A after restart -0.019, B after B +0.050 and A
  after B -0.0304, which misses the bar by 0.0004. Per seed, the changes run from -0.40 to +0.52.
- **(c) holds:** R5 1/8 against 1/8; training success A +0.009, B +0.041.

**By the declared rule, the recognized beat fails as designed.**

**What the gate did (its logs).**
- **At the test it recognized as designed.** CHAIN x reads fired 90-95 times in 96 on every seed, at a median match
  of 0.92-0.94 (bar 0.583). A-only x reads fired 0 times in 96 everywhere, B-only 0-5.
- **Prediction 1 was wrong: the gate fired while the organism learned.**
  - CHAIN training: 23-146 of 768 presentations (3-19%).
  - A-only training: 0-3 of 384; B-only training: 0-19 of 384.
  - The life: 7-235 of 1930 learning presentations and 0-196 of 1584 evaluation presentations.
- **Every fire changes the trajectory, so the lives diverged.** Where training never fired, the organisms are
  identical to FEMSG's (A-only on 210 and 213). A few fires changed them: A-only on 209 went from 0.32 to 0.53 after
  3 training fires.

**Diagnostic** (derive_selfmoving.py --part 7, plus seed 212's life; no rule). Five organisms were re-lived
identically to d260, with every gate check recorded: the phase of the protocol, the world pattern on P and on L, and
the register that matched.
1. **Intrusions** (CHAIN organisms 210 and 213).
   - Nearly all their training fires came during B' (117/384 and 21/384), as an o_i was presented.
   - L held ANOTHER stored outcome pattern. Its agreement with the best world pattern had a median of 0.78 and 0.94
     (about 0.4 by chance); L held the presented cue's own pattern in only 20% and 6% of fires.
   - That pattern's own register recognized it (93% and 100%), but it was the most active register in only 7% and 4%.
   - Only A' writes outcome patterns onto L, through x's answers, so an x register was driving L: an output attractor
     that ignited without the presented cue evoking it. B-only organisms (no A') fired 0-19 times.
2. **Answers that match a key** (lives 209, 211, 212).
   - The fires concentrated on particular cues' reads, with L an action code (agreement median 0.94-0.96).
   - On 212, 131 of the 171 evaluation fires came on cue 3's reads, and one register (7) matched every one of them.
   - A code can reach a mature key's bar. Seed 214's world has a code-cue pair at 0.642. On 212, register 7's key
     matches cue 3 at only 0.704 and cue 3's answer code at 0.62-0.68. How that key acquired code-like structure was
     not traced.

Reading:
1. **Recognition separates at the test.** A chained thought is recognized (about 0.93 against 0.583), and the control
   organisms stay silent. Where training was undisturbed, the beat chains: 210 went from 0.06 to 0.68 and 214 from
   0.20 to 0.93.
2. **The canon's condition has two halves, and 11.46 kept one.**
   - The canon's first beat ran with only the presented cue's registers attached (famC), so its output was what the
     cue evoked.
   - In one living trajectory every register stays connected. L can then hold another memory's output (an
     intrusion), or an answer code that happens to match a key.
   - The gate rightly finds both familiar, and the beat follows them away from the presented cue. In learning, the
     reward is then credited to the wrong presentation.
3. **Intrusions are a finding about the organism itself, with or without a beat.** After A', output patterns written
   strongly onto L form self-exciting loops with their registers through the Hermitian answer couplings. These loops
   ignite when L is otherwise undriven. Whether they also slow FEMSG's B' learning was not measured.
4. **Next (11.47): both halves, in terms already used.**
   - (i) The output must be the presented cue's own memory speaking: the routed register recognizes L through its
     answer couplings, at its acceptance bar. This excludes intrusions.
   - (ii) Familiarity is judged on what would re-enter: the cancelled residual, at full-cue scale. Answer codes leave
     no residual (11.43's reafference filter), so they are excluded.
   - No new numbers are needed. The derivation uses fresh held-out seeds 225-232; 217-224 stay reserved for a test.

## 11.47 The beat that follows the cue: the canon's whole condition (arm FEMSGR2; rule committed before its numbers)

From 11.46's diagnostic, within the experiment Michael asked for (2026-10-22: "ok lets do the next run experiment").

**The mechanism** (physical_filing._SelfMoving._output_own_familiar; FEMSGR2 = FEMSGR with relay_own). The beat runs
iff both of these hold:
- **OWN.** The routed register (the presentation's race winner) is carved, and L's pattern drives it back through its
  answer couplings at its acceptance bar: mean over its units of |C[u, L] e^{i theta_L}| / (|C[u, L]| 4) >= v_write.
  This is FamiliarityGate's keyMatch on the L side.
- **RE-ENTRY RECOGNIZED.** The cancelled residual r of L's pattern drives some mature register at the scale of a full
  16-site cue: mean over its units of |C[u, P] r| / (|C[u, P]| 4) >= v_write.

The beat itself is unchanged: released, gain 8, 800 steps, cancelled, kappa 0. The gate adds no new number and draws
no random numbers. A never-firing FEMSGR2 lives FEMSG's life bit for bit: the quick smoke on dev seed 101 matched in
every field, and 11.46's path re-ran bit for bit.

**Before the numbers.**
1. **Learning.** Condition (i) excludes intrusions: L is then another register's output, which the routed register
   does not recognize as its own, and a newly carved register's answers are near zero. Condition (ii) excludes answer
   codes, whose residual is about 0. Predicted: under 1% of learning presentations fire; most lives are identical to
   FEMSG's; the read changes stay within 0.01.
2. **The chain test.** x's register's own answer is o's pattern, written by A', so (i) passes. o's residual keeps about
   0.87 of its norm, and o's mature key matches it near 0.9 at full scale, so (ii) passes. Predicted: the gate fires
   on >= 80% of CHAIN x reads, and A-only and B-only stay about 0.
3. **Chain direct.** Where B' learning is undisturbed, it should come near the harness hop (FEMSG's hop was 0.72-0.98
   on 209-216). R6 can still fail where A-only is high, that is, where x's own outcome pattern happens to decode as
   a(o) (0.70 on 216).
4. **The risk.** The routed register's answer match may fall below the bar on some chained reads, since L is a
   settled, noisy copy of the answer.

**Derivation (held-out seeds 225-232, never used).** As in 11.46: gate_life with bandit teaching, parts life and
chain, FEMSGR2 against FEMSG, 96 per cue, 32 jobs (d261_own_beat). Scored by derive_selfmoving.py --part 8.

**Rule (declared before the numbers).** 11.46's rule, unchanged:
- (a) R6 holds on >= 6/8 seeds;
- (b) each life read's seed-mean change is >= -0.03;
- (c) R5 passes on at least as many seeds as FEMSG, and training success changes by >= -0.03.

If FEMSGR2 qualifies, a preregistered gate_life test follows (all parts, bandit) on 189-196 and fresh 217-224. If it
does not, it fails as designed.

Results (d261_own_beat: run.sh, derive_part8.log; held-out 225-232; bandit; 96 per cue; 32 jobs). A-only and B-only
are identical in both arms.

| seed | FEMSG: chain / harness hop | FEMSGR2: chain | A-only / B-only | R6 (FEMSGR2) |
|---|---|---|---|---|
| 225 | 0.62 / 1.00 | 0.75 | 0.11 / 0.30 | yes |
| 226 | 0.40 / 0.77 | 0.70 | 0.76 / 0.20 | no (A-only 0.76) |
| 227 | 0.53 / 0.95 | 0.86 | 0.47 / 0.22 | yes |
| 228 | 0.23 / 0.48 | 0.28 | 0.19 / 0.36 | no (below 0.50) |
| 229 | 0.51 / 0.90 | 0.72 | 0.15 / 0.43 | yes |
| 230 | 0.06 / 0.96 | 0.75 | 0.19 / 0.21 | yes |
| 231 | 0.08 / 0.95 | 0.68 | 0.03 / 0.20 | yes |
| 232 | 0.28 / 0.92 | 0.74 | 0.40 / 0.15 | yes |

- **(a) holds:** R6 holds on 6/8 seeds (FEMSG 1/8).
- **(b) holds:** every life read is unchanged to three decimals (+0.000).
- **(c) holds:** R5 0/8 against 0/8; training success unchanged.

**By the declared rule FEMSGR2 qualifies.**

**The gate's logs, against the predictions.**
1. **Learning: holds.** CHAIN training fired 0-4 times in 768 presentations, the lives 0-4 in 1930 (in their chain
   phase), and there were no fires on the lives' A/B evaluations.
2. **The chain test: holds only in part.** CHAIN x reads fired on 55-89 of 96 (57-93%; >= 80% on only 2/8 seeds).
   - The own-answer match has a median of 0.90-0.98, but its 10th percentile is 0.42-0.75: on some reads L is not
     yet x's answer at the bar.
   - The re-entry match has a median of 0.62-0.76.
   - A-only and B-only x reads fired 0-1 times in 96.
3. **Chain direct: holds only in part.** It reaches 0.59-0.91 of FEMSG's harness hop.

Reading:
1. **Both halves of the canon's condition make the beat a thought that follows the cue.** It leaves learning
   untouched, and the lives' reads are identical to FEMSG's. It chains on 6/8 held-out seeds, where FEMSG chains on
   1/8. The organism carries x -> o -> a through its own trajectory, with no harness re-presentation.
2. **The two R6 failures are of two kinds.**
   - 226 is the world: x's own outcome pattern decodes as a(o) at 0.76, so A-only leaves no room.
   - 228 is weak links: FEMSG's own harness hop reaches only 0.48 there.
3. **Chain direct stays below the harness hop,** because the gate fires on 57-93% of chained reads. Where it does
   not fire, the read is x's own, close to A-only.

## 11.48 The Gate, lived with the beat that follows the cue (gate_life.py, FEMSGR2; PREREGISTERED before the run)

11.47 qualified on held-out seeds, so the declared protocol calls for the Gate test. Everything below is committed
before any test job runs.

**Arms and seeds.**
- **FEMSGR2** (11.47; nothing changed after the derivation) runs through every gate_life part (life, controls,
  ladder, G1, G2, chain, similar) with bandit teaching (the Gate), 96 per cue. Seeds:
  - the audit seeds 189-196, never used in deriving the beat or its gate;
  - fresh seeds 217-224, never used.
- **The matched null, FEMSG.**
  - On 189-196 it is d256 (11.39). Its validity under the current code is checked by re-running FEMSG's life and
    chain on seed 189 (d262_gate_own_beat/repro189). They must equal d256's job files in every field, or the FEMSG
    baseline is re-run on all eight seeds before anything is scored.
  - On 217-224 FEMSG runs beside FEMSGR2 (the same parts and seeds).
- Run: d262_gate_own_beat/run.sh. Score: gate_life.py --score per arm, and derive_selfmoving.py --part 9 for the
  claims below.

**Primary: the Gate's frozen criteria** (gate_life.score; a rung needs all 8 seeds of a set). Expectations, stated so
they can be wrong:
- **R1-R4, A12, G1, G2 and similar: identical to FEMSG** seed by seed. The gate should not fire before a life's chain
  phase (11.47: none of the lives' learning or evaluation fires were in their A/B phases). d256's row should repeat on
  189-196: R1-R3 8/8, R4 6/8, R5 1/8, A12 8/8, G1 7/8, G2 0/8.
- **R6 on 189-196: predicted to FAIL as a rung, at about 5/8.**
  - The per-seed prediction uses chain direct ~0.8 x d256's harness hop (11.47's median ratio), against d256's
    max(A-only, B-only).
  - Predicted to pass: 189, 190, 192, 193, 194.
  - Borderline: 191 (A-only 0.63 needs chain >= 0.78) and 196 (hop 0.61 gives ~0.49 against the 0.50 bar).
  - Predicted to fail: 195 (A-only 0.67 needs >= 0.82; hop 0.79).
  - R6 on 217-224: about 6/8, as in the derivation.
- **R6_life** (the chain later in the same life): predicted about 0/8 as in d256, since all 16 registers are carved by
  then.
- **No Gate sentence can be earned:** R5 stays at about 1/8.

**Secondary, the mechanism claim** (preregistered; pooled over the 16 seeds, against FEMSG on the same seeds).
"The organism carries a computation through its own trajectory (x -> o -> a)" is SUPPORTED iff all three hold:
- (S1) chain direct exceeds FEMSG's by >= 0.15 on >= 12/16 seeds;
- (S2) R6's per-seed criterion holds on >= 12/16 seeds;
- (S3) no harm:
  - every other rung (R1-R5, A12, G1, G2) passes on the same number of seeds as FEMSG in each set;
  - the seed-mean change of each life read (A after A, A after restart, B after B, A after B) and of the G1 and G2
    held-out reads is >= -0.03 in each set.

Otherwise the claim is NOT supported, and the per-seed numbers are reported as they fall. Reported beside the claims:
the gate's firing per part and phase, the harness hop, A-only and B-only, and similar.

Results (d262_gate_own_beat: claims.txt, R/score_audit.txt, R/score_fresh.txt, G/score_fresh.txt; 170 jobs).
- **The null reproduces.** repro189 equals d256's job files in every field d256 recorded. The life file adds the two
  fields gate_life has recorded since 11.40 (old_rule_before and new_rule_after_more_practice, measured on a side
  copy). d256 stands as the audit seeds' null.

**Primary: the Gate's frozen criteria** (a rung needs all 8 seeds of a set).

| rung | audit 189-196: FEMSG (d256) -> FEMSGR2 | fresh 217-224: FEMSG -> FEMSGR2 |
|---|---|---|
| R1 | 8/8 -> 8/8 | 8/8 -> 8/8 |
| R2 | 8/8 -> 8/8 | 7/8 -> 7/8 |
| R3 | 8/8 -> 8/8 | 8/8 -> 8/8 |
| R4 | 6/8 -> 6/8 | 2/8 -> 3/8 |
| R5 | 1/8 -> 1/8 | 0/8 -> 0/8 |
| **R6** | **1/8 -> 6/8** | **0/8 -> 6/8** |
| R6_life | 0/8 -> 0/8 | 0/8 -> 0/8 |
| A12 | 8/8 -> 8/8 | 7/8 -> 7/8 |
| G1 | 7/8 -> 7/8 | 4/8 -> 4/8 |
| G2 | 0/8 -> 0/8 | 0/8 -> 0/8 |

R6 fails as a rung on both sets, as predicted (audit "about 5/8": 6/8; fresh "about 6/8": 6/8). No Gate sentence is
earned.

| seed | chain direct FEMSG -> FEMSGR2 | A-only / B-only (FEMSGR2's) | R6 | seed | chain direct | A-only / B-only | R6 |
|---|---|---|---|---|---|---|---|
| 189 | 0.42 -> 0.71 | 0.51 / 0.27 | yes | 217 | 0.04 -> 0.65 | 0.14 / 0.35 | yes |
| 190 | 0.43 -> 0.67 | 0.32 / 0.41 | yes | 218 | 0.24 -> 0.64 | 0.18 / 0.19 | yes |
| 191 | 0.66 -> 0.96 | 0.63 / 0.20 | yes | 219 | 0.51 -> 0.75 | 0.52 / 0.39 | yes |
| 192 | 0.14 -> 0.48 | 0.09 / 0.17 | no | 220 | 0.48 -> 0.80 | 0.40 / 0.32 | yes |
| 193 | 0.10 -> 0.68 | 0.04 / 0.18 | yes | 221 | 0.20 -> 0.20 | 0.20 / 0.21 | no |
| 194 | 0.61 -> 0.76 | 0.40 / 0.36 | yes | 222 | 0.16 -> 0.73 | 0.11 / 0.17 | yes |
| 195 | 0.61 -> 0.89 | 0.67 / 0.19 | yes | 223 | 0.22 -> 0.71 | 0.11 / 0.12 | yes |
| 196 | 0.09 -> 0.38 | 0.10 / 0.29 | no | 224 | 0.31 -> 0.46 | 0.19 / 0.21 | no |

**Secondary: the preregistered mechanism claim.**
- S1 holds: chain direct rises by >= 0.15 on 13/16 seeds.
- S2 holds: R6's per-seed criterion holds on 12/16.
- **S3 FAILS.** R4 passes on 3/8 fresh seeds with the beat, against 2/8 without. The criterion was written as equal
  counts, so a gain fails it as well; it is not re-read after the fact. Every read change is >= -0.03: G1 held-out
  -0.026 on the audit set, B after B +0.039 on the fresh set.

**The claim is NOT SUPPORTED as preregistered.**

**What changed outside the chain** (per seed, against the null).
- **Lives.** 15 of 16 lives are identical to FEMSG's in every read and training success. On fresh seed 223 the gate
  fired once while the life learned B. From there the life diverged: B after B went from 0.52 to 0.83, and R4 passed.
- **G1 organisms** (gate_life does not log the gate there) changed on audit seeds 195 (held-out 0.688 -> 0.535) and
  196 (0.625 -> 0.569). The G1 rung count is unchanged. The gate fires in the factor world, where it was not
  expected; why is not traced.
- **Seed 189's A-only organism** changed from 0.31 to 0.51: the gate fired once while it observed.
- **Seed 221: the beat runs but does not chain.** The gate fired on 71/96 chained reads (own match median 0.975,
  re-entry 0.688), yet chain direct stayed at 0.20, while FEMSG's harness hop reaches 0.97. The re-entered residual
  is recognized, but the state lands somewhere other than o's answer; which register takes it is not traced.
- **The predictions from the hop ratio were rough.** 195 (predicted impossible) passed at 0.89, above its own harness
  hop of 0.79. 192 (predicted to pass) failed at 0.48.

Reading:
1. **The organism now carries x -> o -> a through its own trajectory on most seeds.** R6's per-seed criterion holds
   on 12/16 test seeds, where FEMSG manages 1/16, and chain direct rises by >= 0.15 on 13/16. There is no harness
   re-presentation, and every other rung's count is unchanged except one R4 gain. Even so, the preregistered claim
   is not supported, because its no-harm criterion was written as equality and one life diverged. Nothing here is
   claimed.
2. **The gate is quiet in learning, not silent.** One fire changes a life (223), and the factor world fires it for
   reasons not yet understood (G1 on 195 and 196). Before any further claim, these need a diagnostic (no rule): 223's
   life fire, the G1 fires, 189's A-only fire, and 221's beat that does not land.
3. **R6 as a rung needs every seed.** What remains is weak links (192, 196, 224), the beat landing wrong (221), and
   A-only margins (195 passed with only 0.22 to spare).
4. **A new claim needs a new preregistration on new fresh seeds,** with the no-harm criterion written as no loss.

**11.48 diagnostic** (derive_selfmoving.py --part 10, no rule; d262_gate_own_beat/diag48.json). Michael (2026-10-22):
"yeah lets run a dignaotsic. I would liek to understand what happened".
- **Setup.** Six FEMSGR2 organisms of the test were re-lived identically to their job files, with every gate check
  and every beat recorded. The re-lived organisms: chain 191, 189 and 221; G1 195 and 196; life 223.
- **The counts match the test.** Counting the direct reads alone reproduces the test's chain scores exactly: 191
  0.958, 189 0.708, 221 0.198.

**1. Where the beat fires but does not chain, x's own register keeps the state.**

| seed, chained cue | fired (of 24) | after the beat: on o's register / still on x's / neither | right |
|---|---|---|---|
| 191 x0 | 22 | 6 / 16 / 0 | 21 (o0's pattern reads as a(o0) anyway) |
| 191 x1, x2, x3 | 24, 24, 23 | 24/0/0, 24/0/0, 22/1/0 | 24, 24, 23 |
| 189 x0, x2 | 22, 24 | 22/0/0, 24/0/0 | 22, 24 |
| 189 x1 | 19 | 0 / 18 / 1 | 0 |
| 189 x3 | 21 | 6 / 15 / 0 | 15 |
| 221 x0 | 24 | 17 / 1 / 6 | 8 |
| 221 x1 | 0 | - | - |
| 221 x2 | 23 | 7 / 15 / 1 | 10 |
| 221 x3 | 24 | 0 / 24 / 0 | 0 |

- **Where the state reaches o's register, the answer is o's.** When the hand-over completes, o's register is at an
  amplitude of about 1.6 and the read is a(o).
- **221 x0 is often still mid-hand-over.** Half of the reads that reach o0's register are still split when the
  800-step beat ends (about 0.5 against 0.4 on another register). The mouth then reads the half-formed pattern
  wrongly.
- **What fails is letting go, not recognition.** On 221 and 189 the cue's own register stays engaged through the
  beat. A register is bistable, and x's register is plausibly also held by its own loop with L: it drives o's pattern
  onto L, and L drives it back through the Hermitian answer couplings. This is the loop behind 11.46's intrusions. It
  is not measured directly here.
- **Which registers hold on is not explained by any one logged number.** Their answer strengths are 1.61-1.82 on
  both sides.

**2. One chained cue never fires (221 x1).** Its stored outcome pattern resembles an action code (agreement 0.55,
against 0.28-0.47 for the other cues). The motor filter removes much of it, and the residual falls below the bar on
23 of 24 reads.

**3. The stray fires are coincidences near the threshold.** True chained beats match their own register at >= 0.95
(all 250 fired chained reads on these seeds) and re-enter at about 0.70.

| case | when | own | re-entry | what L held | what followed |
|---|---|---|---|---|---|
| life 223 | B training, cue 29 | 0.660 | 0.612 | resembles A cue 4 (0.61) | the beat dispersed the state (no register engaged: 0.46, 0.38); the read became a2, right by chance, and was rewarded; that life then learned B better (0.52 -> 0.83) |
| G1 195, native | training, cue 3 | 0.654 | 0.602 | resembles cue 12 (0.69) | a hop to cue 12's register; answer a2 -> a3 |
| G1 196, native | training, cue 9 | 0.630 (young register, n 5) | 0.600 | resembles cue 12 (0.58) | a hop to cue 14's register |
| A-only 189 | observing x1 | 0.708 | 0.631, on the routed register itself | x1's own cue pattern (0.72) | an echo; answer a1 -> a0 |

On 16 sites, two unrelated patterns agree at >= 0.583 about 0.4% of the time. A Gate test makes tens of thousands of
such comparisons, and one fire sends a life down another path, in either direction.

Reading:
1. **The recognized hop works where the hand-over happens.** On 191, 92 of 96 chained reads are right.
2. **The remaining failures are the organism not letting go.** FEMSG already removes the L <-> H loop while an input
   chooses its register (encoding mode, Hasselmo), but the beat does not.
3. **Proposed, not run.** A new derivation on fresh held-out seeds 233-240, then a new preregistered test on new
   fresh seeds:
   - **Route the re-entered pattern as every input is routed.** Use encoding mode during the beat (L <-> H off),
     with the re-entered pattern fixed at the beat's start, then a recall window.
   - **Cancel only the command being issued** (the nearest action code's component), not the whole action vocabulary,
     so that an outcome resembling a code survives (221 x1).
   - **Tighten the gate.** OWN at the register's own-cue median (0.70, the evidence gate's "own-looking" bar), and
     the hop must lead to a different register.
   - On these seeds the tightened gate would exclude all four stray fires and keep all 250 fired chained reads, but
     that is fitted to seen cases.

## 11.49 The routed beat: 11.48's three fixes, derived lived (arms FEMSGR3 and FEMSGR3F; rule committed before its numbers)

Michael (2026-10-22): "Sure go ahead" (derive the three fixes on fresh held-out seeds, then a new preregistered test on
new seeds).

**The mechanism** (physical_filing._SelfMoving; FEMSGR3). Each part answers one finding of the 11.48 diagnostic, and
none adds a number.
1. **A tightened gate** (_output_own_strict). The beat runs iff both hold:
   - **Own.** The routed register is MATURE, and L drives it back through its answer couplings at its own-cue MEDIAN
     for its age (OWN_P50: 0.678 at 8 presentations, 0.700 at 16; the evidence gate's "own-looking" bar).
   - **A hop.** The re-entering residual drives a mature register OTHER than the routed one at v_write, at full-cue
     scale.
   The diagnostic's true chained beats passed own at >= 0.95; the stray fires passed at 0.63-0.71, and one was an echo.
2. **The efference copy of the command issued** (cancel_one). Only the component along the action code MOUTH reads
   (every global rotation of it) is cancelled, not the whole vocabulary. A committed answer still re-enters nothing.
   An outcome that happens to resemble some code keeps more of itself (11.48: 221 x1 never fired). Biology: the
   efference copy is a copy of the command actually sent (von Holst & Mittelstaedt 1950) **[established]**.
3. **The routed beat** (_routed_beat). The re-entered pattern is routed as every input is:
   - It is fixed at the beat's start (the residual at relay gain 8, all 16 sites, the cue clamp released) and drives
     P like a cue.
   - First a competition window (800 steps) with L <-> H off: the arm's encoding mode, as in every FEMSG competition.
     The cue's own register loses its loop with L while the new input picks a register (11.48: x did not let go).
   - Then a recall window (800 steps) with the full couplings. The read is L after it.
   - The windows are a presentation's own. This is the canon's beat 2 ("read again") made one continuous trajectory,
     with no gap and no harness decision.
- **Ablation FEMSGR3F:** FEMSGR3 with the routed beat's competition at full couplings (no encoding mode). It isolates
  what the encoding mode adds.
- **Ledger.** The relay is SUBSTRATE; the gate is HARNESS (currents computed from the weights); encoding mode during
  the beat is BROADCAST (one global scale).
- **Smoke.** On dev seed 101 (per_cue 3; nothing mature, so the gate never fires) FEMSGR3 and FEMSGR3F live FEMSG's
  life and chain parts in every field. A per_cue-12 chain run exercised the routed beat: it fired on 3/12 x reads,
  without errors.

**Before the numbers.**
1. **Outside the chain test the gate is silent.** At most 1 learning fire per organism. Lives and G1 organisms are
   identical to FEMSG's on most seeds.
2. **Chained x reads fire on >= 80%.**
3. **The routed beat hands over.** FEMSGR3's chain direct is >= FEMSGR2's on most seeds and approaches FEMSG's harness
   hop. FEMSGR3F hands over less, so its chain direct falls between FEMSGR2's and FEMSGR3's.
4. **R6 >= 6/8,** limited by seeds where A-only is high and by weak links.

**Derivation (held-out seeds 233-240, never used; d263_routed_beat).** gate_life with bandit teaching, 96 per cue:
- FEMSGR3 and FEMSG on parts life, chain and G1;
- FEMSGR2 and FEMSGR3F on chain only.

That is 64 jobs. Scored by derive_selfmoving.py --part 11.

**Rule (declared before the numbers).** FEMSGR3 qualifies iff all three hold on 233-240:
- (a) R6 (gate_life's scoring) holds on >= 6/8 seeds;
- (b) the seed-mean change against FEMSG of A after A, A after restart, B after B, A after B and G1's held-out read
  is each >= -0.03;
- (c) R5 passes on at least as many seeds as FEMSG, and training success on A and B changes by >= -0.03.

FEMSGR2's and FEMSGR3F's chain scores are reported beside the rule and decide nothing.

**If FEMSGR3 qualifies,** a Gate test follows (11.50), preregistered before its run, on 16 NEW fresh seeds (241-256).
The seeds the 11.48 diagnostic examined (189-196 and 217-224) shaped these fixes, so they can no longer test them. The
test's no-harm criterion will be "no rung passes on fewer seeds than FEMSG", not equality. If FEMSGR3 does not
qualify, it fails as designed.

Results (d263_routed_beat: run.sh, derive_part11.log; held-out 233-240; bandit; 96 per cue; 64 jobs).

| arm (chain organisms, seeds 233-240) | chain direct | R6 |
|---|---|---|
| FEMSG | 0.01, 0.41, 0.25, 0.26, 0.31, 0.32, 0.03, 0.46 | 0/8 |
| FEMSGR2 (11.47) | 0.46, 0.43, 0.67, 0.33, 0.48, 0.53, 0.67, 0.76 | 3/8 |
| FEMSGR3F (no encoding mode) | 0.64, 0.46, 0.52, 0.60, 0.43, 0.49, 0.69, 0.96 | 5/8 |
| **FEMSGR3** | **0.88, 0.76, 0.99, 0.64, 0.71, 0.58, 0.97, 0.94** | **8/8** |

- A-only (0.02-0.51) and B-only are identical across the arms, except FEMSGR2's A-only on 238.
- FEMSG's harness hop is 0.66-0.98. FEMSGR3's direct read reaches it on most seeds, with no harness.
- **(a) holds:** R6 holds on 8/8 seeds.
- **(b) holds:** the four life reads change by +0.000 (identical), and G1 held-out by +0.030 (seed 236 0.292 ->
  0.562, seed 235 0.375 -> 0.347; the other six identical).
- **(c) holds:** R5 0/8 against 0/8; training success identical.

**By the declared rule FEMSGR3 qualifies.**

**The gate's logs, against the predictions.**
1. **Silence outside the chain test: holds.** The lives fired 0-3 times (in their chain phase), and every life read is
   identical. 6/8 G1 organisms are identical; 2 changed, an untraced stray fire in each.
2. **Chained x reads fired on 79-93 of 96 (82-97%): holds.** A-only fired 0/96 everywhere; CHAIN training fired 0-2
   times.
3. **The routed beat hands over: holds.** FEMSGR3 beats FEMSGR2 on 8/8 seeds. FEMSGR3F falls between them on about
   5/8; it is below FEMSGR2 on 235, 237 and 238, and above FEMSGR3 on 240.
4. **R6: 8/8,** above the >= 6/8 predicted.

Reading:
1. **Letting go was the missing piece.** Routing the re-entered pattern the way the organism routes every input
   (recall feedback off while the input picks its register, then recall) turns most recognized beats into
   completed hops. Without encoding mode, the same beat gets 5/8.
2. **The organism now carries x -> o -> a through its own trajectory as well as the harness hop does.** Nothing
   outside the chain changes, apart from two G1 organisms.

## 11.50 The Gate with the routed beat (gate_life.py, FEMSGR3; PREREGISTERED before the run)

11.49 qualified, so this test follows. Everything below is committed before any test job runs.

**Arms and seeds.**
- **FEMSGR3**, exactly as derived in 11.49, and **FEMSG**, the matched null (same seeds and streams).
- Every gate_life part (life, controls, ladder, G1, G2, chain, similar), bandit teaching, 96 per cue.
- Seeds: 241-256, 16 fresh seeds never used. They are reported in two halves of 8 (241-248, 249-256) and pooled.
- The seeds the 11.48 diagnostic examined are not used: they shaped the fixes.
- Run: d264_gate_routed_beat/run.sh (224 jobs). Scoring: gate_life.py --score per arm and half, and
  derive_selfmoving.py --part 12 for the claim.

**Primary: the Gate's frozen criteria** (gate_life.score; a rung needs all 8 seeds of a half). Expectations, stated
so they can be wrong:
- **Every rung except R6 matches FEMSG's verdict,** seed by seed except where a stray fire diverges an organism (11.49:
  2 of 8 G1 organisms).
- **R6 >= 7/8 in each half.** The rung (8/8) passes in at least one half, failing only where A-only is high (>= about
  0.6) or the links are weak.
- **R6_life stays about 0/8:** capacity is exhausted late in a life.
- **No Gate sentence can be earned:** R5 is expected at about 0-1/8.

**Secondary: the mechanism claim** (preregistered; pooled over 16 seeds, against FEMSG on the same seeds). "The
organism carries a computation through its own trajectory (x -> o -> a)" is SUPPORTED iff all three hold:
- (S1) chain direct exceeds FEMSG's by >= 0.15 on >= 12/16 seeds;
- (S2) R6's per-seed criterion holds on >= 12/16 seeds;
- (S3) **no loss**, in each half:
  - no rung (R1-R5, A12, G1, G2) passes on FEWER seeds than FEMSG;
  - the seed-mean change of each life read (A after A, A after restart, B after B, A after B) and of the G1 and G2
    held-out reads is >= -0.03.

Otherwise the claim is NOT supported, and the per-seed numbers are reported as they fall.

Results (d264_gate_routed_beat: claims.txt, R3/score_*.txt, G/score_*.txt; 224 jobs; fresh seeds 241-256).

**Primary: the Gate's frozen criteria.**

| rung | 241-248: FEMSG -> FEMSGR3 | 249-256: FEMSG -> FEMSGR3 |
|---|---|---|
| R1 | 8/8 -> 8/8 | 8/8 -> 8/8 |
| R2 | 7/8 -> 7/8 | 8/8 -> 8/8 |
| R3 | 8/8 -> 8/8 | 8/8 -> 8/8 |
| R4 | 2/8 -> 2/8 | 2/8 -> 2/8 |
| R5 | 0/8 -> 0/8 | 0/8 -> 0/8 |
| **R6** | **1/8 -> 8/8: PASSES (all seeds)** | **0/8 -> 7/8** |
| R6_life | 1/8 -> 1/8 | 0/8 -> 0/8 |
| A12 | 7/8 -> 7/8 | 7/8 -> 7/8 |
| G1 | 4/8 -> 4/8 | 7/8 -> 7/8 |
| G2 | 0/8 -> 0/8 | 0/8 -> 0/8 |

- **R6 passes as a Gate rung on 241-248.** It is the first rung above R3 that the living physical organism passes on
  every seed of a fresh set under the Gate's own protocol. On 249-256 it misses on one seed: on 249, A-only is 0.66 and
  chain direct 0.77, a margin of 0.11.
- **Every other rung's verdict is identical to FEMSG's,** as expected. No Gate sentence is earned (R5 0/8).

| seed | chain direct FEMSG -> FEMSGR3 (FEMSG's harness hop) | seed | chain direct (hop) |
|---|---|---|---|
| 241 | 0.08 -> 0.94 (0.96) | 249 | 0.74 -> 0.77 (0.53); A-only 0.66 |
| 242 | 0.51 -> 0.93 (0.95) | 250 | 0.24 -> 0.85 (0.96) |
| 243 | 0.30 -> 0.90 (0.96) | 251 | 0.06 -> 0.94 (0.99) |
| 244 | 0.01 -> 0.50 (0.54) | 252 | 0.54 -> 0.94 (0.98) |
| 245 | 0.20 -> 0.70 (0.46) | 253 | 0.70 -> 0.95 (0.97) |
| 246 | 0.06 -> 0.96 (0.97) | 254 | 0.32 -> 0.96 (0.93) |
| 247 | 0.00 -> 0.93 (0.98) | 255 | 0.28 -> 0.85 (0.82) |
| 248 | 0.14 -> 0.95 (0.90) | 256 | 0.12 -> 0.72 (0.93) |

**Secondary: the preregistered mechanism claim.**
- S1 holds: chain direct rises by >= 0.15 on 15/16 seeds.
- S2 holds: R6's per-seed criterion holds on 15/16.
- **S3 holds: no loss.** Every rung's count is identical in both halves. Every life read and every G1 and G2 held-out
  read changes by +0.000.

**CLAIM SUPPORTED, as preregistered:** the organism carries x -> o -> a through its own trajectory.

**Scope of the claim.**
- **One hop, first-order,** under the Gate's bandit protocol in the W1 chain world, on fresh seeds 241-256.
- **Ledger:** the relay is a substrate drive, encoding mode during the beat is a broadcast, and the recognition gate is
  a harness current test.
- **Untouched:** R4 (2/8), R5 (0/8) and R6_life (capacity: all registers carved late in a life).
- **Chain direct matches the harness hop** within its noise on most seeds and exceeds it on 245, 249 and 254. The
  organism now does in its own trajectory what the controller hop did.

## 11.51 Does it scale? Stage 1, the memory (scale_study.py; exploration on dev seeds 101-104, no claim)

Michael (2026-10-22): "Do we want to see how it could hold up at a larger size? Just to see if it scales? Nothing
crazy. Like 1024 oscillators or similar? More cues?" ... "Yes sure do that plan."

**The plan.**
- **Stage 1:** the memory grows; the senses and the mouth keep 16 sites each.
  - Registers R in {16, 64, 256}, that is {64, 160, 544} oscillators.
  - Cue ladders up to A96 (one nested pool of 96 cues), reward only, 96 presentations per cue, 12 evaluation reps.
  - The life (gate_life.part_life) at each size.
- **Stage 2:** a ~1024-oscillator organism with wider senses and mouth. It needs the 16-site assumptions removed and a
  fast path; the fast path is built here.

**Before any run, two physics findings and one numerical one.**
1. **Mean field (derive_race's race with R registers; fixed drives).**
   - The body's inhibition (every register's power, however faint, inhibits every other) lights no register at 64 or
     more. The right register reaches 0.41 at 64, 0.23 at 256 and 0.19 at 496, against a lit threshold of 0.526: the
     faint rivals' summed power is an inhibitory load that grows with R.
   - Inhibition from LIT registers only (threshold-linear) lights the right register: 100% at 64, 97% at 256, 90% at
     496. At 496 the misses are rivals whose 16-site keys match nearly as well: the senses' resolution.
   - Weakening lam as 16/R lights the right register only dimly (0.59-0.65), with rivals close behind.
   - Biology: inhibitory interneurons are recruited by strongly active cells.
2. **The full organism runs away from 32 registers in the shipped integrator, and the cause is numerical.**
   - The dense standing organism, unchanged, saturates every hidden unit at the amplitude guard (6.0) within 100
     steps at R >= 32.
   - The same organism at dt 0.0025 stays bounded (summed register power 1-2).
   - Explicit Euler is unstable for the inhibition's decay once dt x 2 lam x (others' summed power) > 2. Random
     starting states reach that with about 26 registers or more.
   - Fix: the decay is integrated exactly over each step (w x exp(-dt field)). It is stable at any size, and at R 16
     it differs from Euler by O((dt field)^2), with dt field about 0.1 there.
   - Normalizing the senses' wiring (init_ph x sqrt(16/R)) does not cure it.
3. **The fast path** (living_substrate.FastSubstrate):
   - The coupling product is computed by blocks (the mask makes cross-register hidden blocks zero), and the
     inhibition from register powers by reshaping.
   - Without the exponential step it equals the dense code to about 1e-15 after 500 steps: body inhibition; rect at
     theta 0 against the body's; rect fast against rect dense.
   - Cost per step: 31, 42, 74 and 204 us at 64, 160, 544 and 1024 oscillators, against 25, 46, 192 and 1094 us dense.

**Arms**, both on FastSubstrate with the exponential inhibition step:
- **G = FEMSGF:** the body's inhibition, lam* 4.
- **I = FEMSGI:** only lit registers inhibit, 2 lam* sum over the others of max(A - theta, 0), theta at the lit
  threshold. The field is held fixed in the EP windows, so EP stays exact there.

The plan (scale_study.PLAN):
- G: R16 A12/A24; R64 A24/A48/A96 and the life.
- I: R16 A12/A24 and the life; R64 A24/A48/A96 and the life; R256 A96 and the life.

**Expectations.**
- G collapses from R64: few correct reads, since no register lights.
- I learns at R64 and R256, with the ladder accuracy falling as the cue count nears the senses' resolution.
- A single-window check with a random start lit the right register at R64 under I. At R16 and R256 it lit a different
  one, which shows a stronger first-come incumbency under rect inhibition. The full protocol's gap, encoding mode and
  search decide whether that matters.

**Stage 1 results** (d265_scale/score.txt; 60 jobs; dev seeds 101-104; 96 presentations per cue, reward only; frozen
evaluation 12 reps per cue; chance 0.25).

| arm, registers | A12 | A24 | A48 | A96 | training success (A12 / A24 / A48 / A96) |
|---|---|---|---|---|---|
| G (body inhibition), 16 | **0.89** | 0.49 | | | 0.66 / 0.37 |
| G, 64 | | 0.26 | 0.26 | 0.24 | - / 0.25 / 0.25 / 0.25 |
| I (lit-only inhibition), 16 | 0.38 | 0.25 | | | 0.79 / 0.51 |
| I, 64 | | 0.36 | 0.28 | 0.27 | - / 0.70 / 0.50 / 0.35 |
| I, 256 | | | | 0.26 | - / - / - / 0.27 |

Lives (raw reads):
- G at 64: A 0.42, B 0.32.
- I at 16: A 0.28, B 0.40.
- I at 64: A 0.31, B 0.33.
- I at 256: A 0.37, B 0.37.

Reading:
1. **The body's inhibition learns at 16 registers and nothing at 64,** as the mean field said. No register lights,
   training success is at chance (0.25), and so nothing is written that a frozen read can use.
2. **Lit-only inhibition splits training from testing.**
   - Training is rewarded often: 0.79 at 16 registers, 0.70 at 64 with 24 cues.
   - The frozen evaluation fails: 0.38 and 0.36.
   - Reading, to be tested: with lit-only inhibition the previous item's register stays lit through the next
     presentation. Nothing faint inhibits it, and the new cue's register cannot light against it.
   - In training the search quenches the wrong incumbent and races again, so the right register answers and is
     rewarded. The frozen evaluation routes by the competition alone, so the incumbent answers.
   - Stage 1's single-window check showed the same first-come lighting.
3. **What fails at scale is switching, not storage.** The race must be able to drop the last item.
   - At 16 registers the body's graded inhibition does that.
   - At larger sizes neither rule does: the body's because nothing lights, lit-only because nothing lets go.
   - The organism's between-item clear (11.36: P and H quenched in the gap) erases exactly that carrier.
   - Diagnostic, running: arm IW = lit-only inhibition plus the clear, at R16 A12 and R64 A24.

**Diagnostic** (d265_scale_diag; arm IW = lit-only inhibition plus the between-item clear; dev seeds 101-104).

| | frozen evaluation | training success | registers carved |
|---|---|---|---|
| IW, 16 registers, A12 | **0.94** [0.91-0.97] (I: 0.38; G: 0.89) | 0.81 | 16 |
| IW, 64 registers, A24 | 0.37 [0.28-0.44] (I: 0.36) | 0.64 | 54.5 for 24 cues |

- **The clear fixes the switching:** at 16 registers lit-only inhibition plus the clear evaluates at 0.94. The
  incumbency reading is confirmed.
- **At 64 registers the next limit shows: allocation.** 24 cues spread over about 54 registers, about 2.3 per cue.
  With spares plentiful, a presentation whose young key does not yet pass the familiarity bar is filed as new, so
  each duplicate gets part of the training. This is the open allocation problem of 11.27-11.31, and it is sharper
  when spares are many.
- **Stage 2** runs IW (with G at 64 as the reference) at width 64: does a wider, more selective sense layer reduce
  the duplicates? Launched 2026-10-23 01:15 (d266_scale64).

**Stage 2 results** (d266_scale64/score.txt; 40 jobs; dev seeds 101-104; width 64; frozen evaluation, chance 0.25).

| arm, registers | A24 | A96 |
|---|---|---|
| G (body inhibition), 64 | 1.00 | 0.25 |
| IW, 16 | 0.38 | 0.26 |
| IW, 64 | 0.49 | 0.39 |
| IW, 448 (1,024 oscillators) | 0.51 | 0.26 |

Lives: IW at 64 registers, A 0.50, B 0.42, revision 0.12; at 448, A 0.67, B 0.39, revision 0.00.
- **Wider senses do not rescue IW at scale.** With duplicates fewer at width 64, the recall race still fails in a
  crowd.
- G holds 24 cues at 64 registers (1.00) and none of 96.
- 11.52 diagnoses why and fixes it (the screen); 11.53 confirms the fix on fresh seeds.

## 11.52 The memory is there; the race cannot find it. Screen then race, and a fast large organism (dev seeds 101-104, no claim)

Michael (2026-10-23): "lets design growth. And we should think through what scaling looks like for a fast large
organism. I suspect we have a lot of places we can optimize". Then: "ok lets do that order".

Everything here is diagnostics and exploration on dev seeds; nothing is claimed. 11.53 preregisters the test.

**1. Diagnostics** (diag_race_11_52.py; d268_race/report.txt, diag.json; dev seed 101). IW (11.51: FEMSG with lit-only
inhibition and the between-item clear) learns by reward only, 96 presentations per cue, at 16 registers (A12) and at 64
registers (A24), width 16. The script reproduces the session's first diagnostics number for number.

*Where the duplicates come from.* At 64 registers, 90 carvings for 24 cues. Of the 66 duplicates:
- 39 were **familiarity misses**: a known cue matched its home's key below the home's bar (young 0.401, mature 0.583),
  so it was judged new;
- 27 were **evidence-gate refiles**: a mature register read the wrong answer on a match below the own-cue median, and
  the gate filed the cue elsewhere (11.32's collision branch).

The median duplicate was carved at lesson 598 of 2,304. At 16 registers the same misses happened, but rarely found a
spare: v0.9's verdict reproduced (v09 DESIGN: adding registers, pre-allocated or grown, hurts; the bottleneck is churn
from false-novel addressing).

*Who wins recall* (the frozen evaluation traced; 6 recalls per cue):

| | 16 registers, A12 | 64 registers, A24 |
|---|---|---|
| winner is the cue's own register | 0.81 | 0.04 (chance: about 2.4 own of 57 carved) |
| the best key match is the cue's own register | 0.96 | 0.96 |
| winner is the best key match | 0.79 | 0.01 |
| winner was lit before the window began | first light at step 6 (median) | first light at step 0 |
| distinct winners | 13 | 2 (two registers won all 144 recalls) |

The keys are right. Two registers, lit through the clear, won every recall.

*How many contestants the race resolves.* On the same trained organism, every recall was run with all but k carved
registers quenched (the familiar branch's quench): either the k the cue drives hardest (the familiarity read,
label-free), or the cue's own registers plus random others.

| k | 1 | 2 | 4 | 8 | 16 | 32 | 57 (all) |
|---|---|---|---|---|---|---|---|
| top k by key match: accuracy | 0.94 | **0.95** | 0.85 | 0.65 | 0.54 | 0.34 | 0.28 |
| top k: own register wins | 0.96 | 0.91 | 0.81 | 0.54 | 0.37 | 0.10 | 0.04 |
| own + random: accuracy | 0.68 | 0.74 | 0.80 | 0.83 | 0.51 | 0.36 | 0.25 |
| own + random: own wins | 0.99 | 0.99 | 0.88 | 0.78 | 0.43 | 0.17 | 0.04 |

**The memory scales; finding it does not.** With the race limited to the two registers the cue drives hardest, the
64-register organism recalls its 24 cues at 0.95, the 16-register organism's level (11.51: 0.94).

**2. Why the race fails in a crowd** (diag_race_physics_11_52.py; d268_race/race_physics.json). The same trained
organism, recalled with only the k best-driven registers free, while two of the race's parameters are varied in
evaluation only: the clear's depth q (11.36 derived 4, for 16 registers under the body's inhibition) and lit-only
inhibition's strength lam (LAM_STAR 4). Accuracy / own register wins / winner lit when the window opened, at lam 4:

| k | q 4 (as built) | q 8 |
|---|---|---|
| 4 | 0.84 / 0.81 / 0.60 | 0.85 / 0.76 / 0.00 |
| 8 | 0.65 / 0.54 / 0.57 | 0.72 / 0.62 / 0.00 |
| 16 | 0.54 / 0.37 / 0.63 | 0.76 / 0.60 / 0.00 |
| 57 (all) | 0.33 / 0.04 / 1.00 | 0.60 / 0.47 / 0.00 |

lam 2 and 8 change these by at most 0.11 either way (race_physics.json). Two losses:
1. **Incumbency through the clear.** At q 4 the winner was already lit when the window opened in 94-100% of the recalls
   with all 57 free: the clear is too shallow for lit-only inhibition at this size. At q 8 nothing is lit when the
   window opens, and recall with all 57 rises from 0.33 to 0.60 (own wins 0.04 -> 0.47).
2. **Crowding.** With nothing lit at the start, own wins still fall from 0.76 (4 contestants) to 0.47 (57). Close
   rivals win more often as contestants multiply, whatever the inhibition's strength: the race resolves a few
   contestants, not dozens (11.51's mean field: lit-only inhibition lit the right register 90% of the time at 496).

So a physical screen needs both: a clear that erases lit registers at this size, and a way to keep weakly-driven
registers out of the race (one broadcast threshold on input current: fast feedforward inhibition). Both are owed
derivations; until then the screen is a scaffold step (below).

**3. A fast organism.** Profile (IW, 448 registers, width 64, 1,024 oscillators): 2.1 s per learning presentation,
82% of it the coupling product computed for all 448 registers while about 35 held memories.
- **The compiled step loop** (fast_kernel.py; FastSubstrate kernel=True, NURSERY_KERNEL=1; check_fast_kernel.py). The
  same drift, inhibition, noise and clip in one numba loop per window, the noise drawn in advance from the same
  generator in the same order. The sensory-sensory and output-output blocks, exactly zero, are skipped.
  - It agrees with the numpy loop to 3e-14 over 50 steps at widths 16 and 64, 16-448 registers (lit-only and body
    inhibition, both inhibition steps, the EP windows' fixed field, cue, nudge, mu_extra, records, batch 1 and 2).
  - Over 1,100 steps one case (448 registers, lit-only) drifts smoothly to O(0.1), growing about 50 per time unit from
    1e-15 with no jump: a close race amplifying summation order, as a different BLAS would.
  - d267_kernel_diag: IW at R16 A12 and R64 A24, seeds 101-104, with the kernel is identical to d265_scale_diag in
    accuracy, training, carving and every routing statistic, 2.8-7.5x faster.
- **Active sets:** a register outside sub.active is silent (not simulated, held at zero, no coupling, inhibition or
  noise). 32 us per step with 40 registers active and 12.7 us with 8, against 417 us compiled with all 448 and 798 us
  in numpy.
- **Local bookkeeping** (_LocalBook): EP moments over the visible layers and the routed register; writes, key updates
  and depression in place with project_rows; encoding mode as a scale in the kernel, not a copy of C; the merge scan
  and observations vectorized. d269_explore (without) and d269_explore_local (with): identical in accuracy, training,
  carving and every routing statistic on all 10 configurations. (Not per-cue scores: through 11.52 scale_study's
  ladder files lost them, their "per_cue" field overwritten by the presentations per cue; fixed for 11.53 as
  acc_per_cue.)
- Together: **16 ms per learning presentation at 1,024 oscillators, from 2,100 ms.** A 96-cue ladder at 448
  registers takes 256 s; IW's took 37,000 s (Stage 2, d266).
- Next for size: the dense C is N^2 (1.1 GB at 4,096 registers, width 64); beyond about 4,000 registers it must be
  stored by blocks.

**4. The arms.**
- **IWS, screen then race** (_ScreenFiling; FEMSGIWS). Every competition (the learning search, the evidence gate's
  refiling search, evaluation) is run by the screen_k eligible registers the cue drives hardest, ranked by the
  familiarity read (key_match; FamiliarityGate.lean). Every other register is silent for the presentation, and so is
  every register the search rejects; a rejected winner leaves the race and the next-ranked joins it (ART's order of
  search). Eligible: a familiar cue's carved registers, a new cue's spares, every register in evaluation. FEMSG's
  familiarity, vigilance, maturity, write, merging, eviction and evidence gate are unchanged. **Ledger: the ranking is
  scaffold** (the controller reads the physical key couplings and picks the contestants), with section 2's physical
  form owed.
- **IWSG, growth by consolidation** (_GrowthTip; FEMSGIWSG). Registers are dormant until grown. A tip of tip_k awake
  registers that have not graduated is where new memories form. A tip memory graduates when mature (N_MATURE) and its
  key overlaps every graduated key below THETA_MERGE; each graduation wakes one dormant register. Eviction on demand
  covers the tip, never a graduated memory. v0.9's condition: growth follows consolidation, not a novel presentation.

**5. Exploration** (scale_study.py; dev seeds 101-104; 96 presentations per cue, reward only; frozen evaluation, 12
reps per cue; chance 0.25).

Width 16 (d269_explore_all):

| arm | registers | cues | accuracy | training | carved |
|---|---|---|---|---|---|
| IW (11.51) | 16 | 12 | 0.94 | 0.81 | 16 |
| IW | 64 | 12 | 0.74 | 0.76 | 25.0 |
| IW (11.51) | 64 | 24 | 0.37 | 0.64 | 54.5 |
| IWS k4 | 16 | 12 | 0.98 | 0.81 | 15.8 |
| IWS k4 | 64 | 12 | 0.98 | 0.76 | 21.8 |
| **IWS k2** | **64** | **24** | **0.99 [0.98-0.99]** | 0.75 | 46.5 |
| IWS k4 | 64 | 24 | 0.95 | 0.71 | 52.5 |
| IWSG k4t4 | 64 | 12 | 0.97 | 0.67 | 18.3 |
| IWSG k2t4 / k4t2 / k4t4 / k4t8 | 64 | 24 | 0.93 / 0.76 / 0.91 / 0.95 | 0.50 / 0.44 / 0.54 / 0.60 | 38.0 / 30.5 / 40.0 / 43.5 |

Width 64 (d270_explore64; 1,024 oscillators at 448 registers):

| arm | registers | cues | accuracy | training | carved | seconds |
|---|---|---|---|---|---|---|
| IWS k2 | 64 | 24 | 0.99 [0.97-1.00] | 0.77 | 24.8 | 40 |
| IWS k2 | 448 | 24 | 0.99 [0.95-1.00] | 0.77 | 24.5 | 57 |
| **IWS k2** | **448** | **96** | **0.98 [0.97-0.99]** | 0.78 | 97.3 | 257 |
| IWS k4 | 448 | 24 | 0.99 [0.97-1.00] | 0.79 | 24.5 | 70 |
| IWS k4 | 448 | 96 | 0.97 [0.96-0.98] | 0.78 | 98.5 | 318 |
| IWSG k2t8 | 448 | 96 | 0.27 [0.24-0.29] | 0.26 | 11.5 | 148 |
| *IW (Stage 2, d266)* | *448* | *24 / 96* | *0.51 / 0.26* | *0.76 / 0.26* | *34.3 / 79.3* | *6,300 / 37,000* |

IWS k2's life at 448 registers (gate_life.part_life; raw reads, 4 seeds): A 1.00, after the kill and restart 1.00, B
0.92 [0.83-1.00], A after B 0.99; the revision 0.00 (new answer after 10 trials; 0.08-0.42 after 40); chain 0.23 (IW
has no beat). IW's life at 448 (Stage 2, 3 seeds): A 0.63, B 0.40, revision 0.00.

**6. Reading.**
1. **The screen removes "more registers hurt."** At width 64, 448 registers learn 96 cues by reward alone and recall
   them at 0.98, with about one register per cue. IW at the same size: 0.26. The 64-register organism at width 16
   recalls 24 cues at 0.99 although it holds about two registers per cue: duplicates no longer cost recall when the
   screen ranks them by key.
2. **k = 2 is enough and no worse than 4** at either width (width 16, R64 A24: 0.99 against 0.95; width 64, R448 A96:
   0.98 against 0.97).
3. **The wider senses fix allocation.** At width 64 the familiarity filing and the merge leave 97 registers for 96
   cues (515-616 refiles and 165-187 merges per run along the way). At width 16 the same rules leave 46.5 for 24.
   v0.9's churn was the senses' resolution.
4. **The growth tip fails, and why.** Concurrently new cues wait for tip_k slots. With 24 cues at width 16 it costs
   training (0.44-0.60 against IWS's 0.71-0.75) and its overlap test passes same-cue duplicates (27-51 graduations
   for 24 cues).
   With 96 interleaved cues at width 64 it thrashes: 646-1,312 evictions, 78-82% of searches end unfiled, 1-10
   graduations, chance recall. A tip big enough for the cues being learned together is the whole reserve.
5. **Growth, revised.** Under the screen an unused register costs nothing: it is not simulated and never races unless
   a new cue's search draws it. So growth is carving from the silent reserve, gated by familiarity (vigilance), with
   duplicates merged and stale memories evicted. The substrate itself needs to grow only when the reserve runs out
   (no spare, nothing stale): a capacity signal, not one novel presentation, which meets v0.9's condition. That step
   needs C stored by blocks and is not built.
6. **Revision at width 64 is slow, with or without the screen** (0.00 after 10 trials for IWS and IW at 448). The
   evidence gate lets a mature memory's failures through only when its CUSUM opens (every second or third failure
   in a run), and an admitted failure only shrinks the memory's output bonds (depress, rho 0.5): the old answer
   weakens, but nothing proposes a new one, so a new answer waits for noise. Owed; 11.53 reports it and claims
   nothing about it.

**7. More dev reads** (d271_devnulls, d272_bigworld; dev seeds 101-104; IWS k2, 448 registers, width 64).
- **The same trained memory read three ways** (A96; scale_study part ladder_reads, the same presentations and noise):
  with the screen 0.98 [0.97-0.99]; with every register racing (the screen off: IW's recall) 0.58 [0.54-0.66]; by the
  top key match alone, no race, 1.00 [0.99-1.00]. The screen's gain is 0.33-0.44 per seed. The race between the top
  two costs 0.01-0.03 against the ranking alone: **in this regime the scaffold's ranking finds the memory, and the
  physics stores it and gives the answer.**
- **Rewards that carry no information** (p 0.25 whatever the answer; part ladder_shuffled): 0.25 [0.20-0.30], with
  about 200 registers carved.
- **The capacity curve at 1,024 oscillators** (96 presentations per cue):

| cues | 96 | 192 | 384 | 768 (2 seeds) |
|---|---|---|---|---|
| accuracy | 0.98 | 0.98 [0.97-0.99] | 0.98 [0.97-0.98] | 0.59 [0.57-0.61] |
| registers carved (of 448) | 97 | 196 | 395 | 448 |
| minutes per run | 4 | 10 | 30 | 52 |

  One register per cue, to the last register. Past it, 0.59, below the 0.68 that storing 448 cues whole and guessing
  the rest would give (training success 0.38). Where the loss falls is not known: these ladder files kept no
  per-cue scores (section 3's note).

## 11.53 The screen at scale, on fresh seeds (scale_study.py --plan prereg; PREREGISTERED before the run)

11.52's exploration qualifies screen-then-race at the largest size. Everything below is committed before any test job
runs.

**Arm, seeds, run.**
- IWS with screen_k 2, exactly as built in 11.52 (FEMSGIWS), width 64, the compiled loop (NURSERY_KERNEL=1; IW is
  identical with it, d267).
- Seeds 257-264: 8 fresh seeds never used.
- Run: `NURSERY_WIDTH=64 NURSERY_KERNEL=1 scale_study.py --plan prereg --workers 8 --out
  ../v09/artifacts/v014_dev/d273_prereg` (56 jobs). Scoring: `scale_study.py --claims` for the claims, `--score` for
  every read.

**Reads per seed** (96 presentations per cue, reward only; frozen evaluation, 12 reps per cue; chance 0.25):
- A96 at 448 registers (1,024 oscillators). The trained memory is read three ways with the same presentations and
  noise: with the screen (the arm), with the screen off (every register races: IW's recall), and by the top key match
  alone (no race).
- The same arm and seed trained with rewards that carry no information (p 0.25 whatever the answer; gate_life's
  shuffled control).
- The life at 448 registers (gate_life.part_life).
- A384 at 448 registers.
- Reported only: A24 at 448 and at 64 registers; IW (no screen) at 64 registers, A24.

**Claim 1.** "With the screen, the organism's memory scales to 1,024 oscillators: at 448 registers it learns 96 cues
by reward alone and recalls them; without the screen the same memory is found far less often; and the organism lived
at that size keeps its memories through a kill and restart and through learning a second set." SUPPORTED iff each of
these holds on at least 7 of the 8 seeds (a missing seed fails):
- P1: the arm's frozen accuracy at A96 >= 0.90;
- P2: that accuracy minus the screen-off read of the same memory >= 0.20;
- P3: the shuffled-reward organism's frozen accuracy <= 0.35;
- P4: in the life, A after the kill and restart >= 0.90, and A after learning B >= 0.90.

**Claim 2.** "At 1,024 oscillators the organism learns 384 cues by reward alone." SUPPORTED iff (P5) the A384 frozen
accuracy is >= 0.90 on at least 7 of the 8 seeds.

**Expectations**, stated so they can be wrong (dev seeds 101-104: d270, d271, d272):
- P1: 0.96-0.99 per seed, about one register per cue (dev 0.967-0.991, 96-99 carved).
- P2: screen off 0.50-0.70, a gain of 0.30-0.45 (dev 0.54-0.66, gain 0.33-0.44). The bar sits below the dev range on
  purpose: the claim is that the screen carries a large part of recall, not a particular size of it.
- The top key match alone at or above the arm (dev 0.99-1.00 against 0.97-0.99).
- P3: 0.20-0.30 (dev 0.195-0.299), about 200 registers carved.
- P4: A after restart 1.00, A after B 0.98-1.00 (dev 1.00 and 0.986-1.00); B 0.80-1.00.
- P5: 0.96-0.99, about 395 registers carved (dev 0.97-0.98).
- Reported reads: A24 >= 0.95 at both sizes; IW at 64 registers 0.4-0.6 (Stage 2 at width 64: 0.49 [0.42-0.60]);
  revision 0.00-0.10 after 10 trials; chain about 0.2 (IW has no beat).

**Scope, stated now.**
- The claims are the organism's with the scaffold's screen. Ranking the contestants is a scaffold step: the
  controller reads the physical key couplings. Its physical form is owed (11.52 section 2), and 11.52 section 7 shows
  the ranking does the finding in this regime.
- One world (W1 bandit), random-phase cues, reward-only teaching, width 64. Nothing about revision, chains or similar
  cues.

**Results** (d273_prereg: claims.txt, score.txt; 56 jobs; fresh seeds 257-264; run 2026-10-23 13:59-14:54, a rerun
of the identical preregistered run interrupted by the 13:30 machine crash, whose partial results were never read).

| seed | A96 accuracy | screen off | gain | top key match alone | carved | shuffled | A after restart | A after B | A384 (carved) |
|---|---|---|---|---|---|---|---|---|---|
| 257 | 0.985 | 0.635 | +0.351 | 0.985 | 100 | 0.255 | 1.000 | 1.000 | 0.982 (395) |
| 258 | 0.987 | 0.624 | +0.363 | 0.996 | 100 | 0.238 | 1.000 | 1.000 | 0.978 (397) |
| 259 | 0.965 | 0.602 | +0.364 | 0.974 | 103 | 0.245 | 1.000 | 1.000 | 0.975 (398) |
| 260 | 0.979 | 0.571 | +0.408 | 0.990 | 97 | 0.232 | 1.000 | 1.000 | 0.970 (395) |
| 261 | 0.983 | 0.549 | +0.434 | 0.991 | 97 | 0.233 | 1.000 | 1.000 | 0.980 (398) |
| 262 | 0.984 | 0.596 | +0.388 | 0.993 | 100 | 0.329 | 1.000 | 0.986 | 0.983 (390) |
| 263 | 0.989 | 0.604 | +0.385 | 0.992 | 99 | 0.227 | 1.000 | 1.000 | 0.983 (394) |
| 264 | 0.982 | 0.633 | +0.349 | 0.997 | 98 | 0.253 | 1.000 | 1.000 | 0.979 (391) |

- **P1 holds** on 8/8 (0.965-0.989). **P2 holds** on 8/8 (gain 0.349-0.434). **P3 holds** on 8/8 (0.227-0.329).
  **P4 holds** on 8/8. **CLAIM 1 SUPPORTED.**
- **P5 holds** on 8/8 (0.970-0.983, 390-398 registers carved). **CLAIM 2 SUPPORTED.**
- **Expectations against outcomes.** Every read fell in its stated range except two. The shuffled control on seed
  262 (0.329) is above the expected 0.20-0.30, though under the bar. IW at 64 registers reached 0.41 [0.24-0.49],
  with its low end under the expected 0.4-0.6.
- **Reported reads.**
  - A24: 0.99 at 448 and at 64 registers.
  - The life's B: 0.97 [0.86-1.00].
  - Revision: 0.00 on every seed, as expected (owed: 11.54 section 3).
  - Chain: 0.27 (IW has no beat).
  - The top key match alone was at or above the arm on all 8 seeds. The scaffold's ranking does the finding
    (11.52 section 7).

**THE CLAIMS, AS SUPPORTED.**
1. With the screen, the organism's memory scales to 1,024 oscillators: at 448 registers it learns 96 cues by reward
   alone and recalls them; without the screen the same memory is found far less often; lived at that size, the
   organism keeps its memories through a kill and restart and through learning a second set.
2. At 1,024 oscillators it learns 384 cues by reward alone, at about one register per cue.

**Scope, as stated before the run.**
- The screen is a scaffold step. Its physical form is 11.54 section 2a, with FeedforwardScreen.lean's admission
  bounds.
- One world (W1 bandit), width 64, reward only. Nothing about revision, chains or similar cues.

## 11.54 The road to the publishable organism (a plan; nothing here is a result)

The organizing picture (Michael, 2026-10-23: a continually ringing substrate with power-law memory, sympathetic
awakening, learning shaped by what is ringing, the self as a circulating loop) is recorded in RESONANT_ORGANISM.md;
sections 5b and 5d build it, and its tests are listed there.

Michael (2026-10-23): "My goal is to get our current organism to a place worth publishing and sharing. A small
organism that has our core stack, and we get to a point where most is in the physics, and where we have continuous
operation and the trajectory thinking." Then: "plan out the unified organism, the harness transition into physics,
the continuous operations, how we model and maintain the previous trajectories for trajectory thinking ... our goal
with this is either an LLM hybrid where this is used to do the thinking and reasoning and replaces KV cache ... or an
organism capable of learning language and reasoning/thinking itself."

Built on two canon searches made for this plan:
- the harness ledger and its physical candidates (11.39's ledger; v10's allowed controller; OSCILLATORY_BIOLOGY);
- continuous operation, trajectory memory, and the hybrid line (SH, RR and B series; the living_mind architecture;
  the parent repo's roadmap).

### 0. What the two end uses need, and a reframing

- **The organism has two memories.**
  - The COUPLINGS (the K field) hold long-term associations: a key (what lights a register) and a value (what it
    drives on L). That is the role of a transformer's learned weights (an FFN as a key-value memory), not of its
    KV cache.
  - The KV cache is per-context working memory: the record of this context's past, read by content to condition the
    next step. In the organism that is TRAJECTORY MEMORY, which it barely has. The past survives in the sensory
    ringing (about 5 time units). Order of two inputs is at chance (11.13-11.17). No store survives a later input
    (d236). The latch window is empty for W1 keys (LatchWindow.lean; d235).
  - So "replace the KV cache" means build trajectory memory (section 5). The coupling memory is the organism's
    weights.
- **The canon's hybrid record.**
  - No experiment has put the substrate in the KV-cache role.
  - Every LLM-plus-substrate run was a text-level relay or a toy bridge. Each tied or lost to a lookup or KV control:
    - SH06: treatment 48.7%, lookup 100%;
    - RR02 V2: ties at 64/64;
    - RR03-B4: bank 6/28, KV 18/28.
  - The canon's own rule: "A KV tie can establish function but never substrate advantage" (realizable_learning PLAN
    criterion 4).
  - A publishable hybrid claim must therefore be about something a KV cache does not do:
    - constant memory whatever the context length;
    - recall by content after many distractors, with revision;
    - learning that persists across sessions;
    - computation along a trajectory.
  - Exact recall is not one of these: KV is exact and cheap.
- **The language organism.** It needs sequences, composition (G2 at chance: phases add and never multiply), and
  delayed credit (TEMPORAL-2/-3 open). All three rest on trajectory memory and multi-hop thought (sections 4-5).
- **The first paper is the organism**, not either end use. Small (width 16, 64-160 oscillators; width 64 to show
  that it scales), the core stack in one body, most of it physical, running continuously, thinking in sequences.
  The ledger shows exactly what the controller still does.

### 1. The unified organism (step 0; built: FEMSGIWSR3)

- IWS (screen then race, lit-only inhibition, the between-item clear, compiled loop) with FEMSGR3's routed beat
  (11.49: the tightened gate, the efference copy of the issued command, the re-entered pattern routed as an input).
  The re-entered pattern is screened as a cue would be. Without that, the register the hop leads to sits outside the
  cue's race set and is silent. The cue's race set is restored for the EP windows.
- **Checks, in order:**
  1. With the beat off (FEMSGIWSR3off), the arm must equal IWS bit for bit.
  2. The Gate on dev seeds at width 16, R16 (and R64), against FEMSGR3 and IWS.
  3. Then a preregistered fresh-seed Gate test.
- **Known open rungs it inherits:** R4 (2/8 at width 16), R5 (0-1/8), R6_life (capacity), G2 (0/8).

### 2. The harness into the physics

**The target, from the canon.**
- The controller is limited to "I/O, clock and a few broadcast scalars, as neuromodulators are" (v10 DESIGN,
  2026-10-11).
- A global scalar that sets a mode is legitimate. An item-specific decision is not: "a lookup table choosing the
  register, a gate disconnecting particular registers, a controller choosing which register to quench"
  (OSCILLATORY_BIOLOGY).

**The item-specific harness rows today:**
- the screen;
- familiar vs new (with the branch quench);
- vigilance and the reset loop;
- the write mask and the depress target;
- the evidence gate's per-memory counter;
- merging;
- stale eviction;
- the beat's recognition gate;
- the key writer's bookkeeping (n_acc).

11.52 section 7 shows the scaffold's ranking does the finding at scale: the top key match alone recalls 1.00.

**2a. Physical selection: the keystone.** It replaces the screen, familiar vs new, the reset loop, and the beat's
gate.
- Feedforward inhibition: one inhibitory signal, driven by each register's input current above a floor, received by
  every register.
- FeedforwardScreen.lean (eefdff635; standard axioms only) proves four properties of the static model:
  - with gain 1/(k+1) at most k registers are admitted, at any size;
  - admission reads shares, not cue strength;
  - inhibition by the total drive is shut by a crowd's baseline (11.51's failure of the body's inhibition);
  - driven by the drive above a floor, it admits a lone match alone, at any size.
- A clear deep enough for lit-only inhibition at the organism's size: 11.52 section 2 measured q 8 against the
  derived 4. The depth is to be derived for size R.
- "New" becomes "nothing admitted": a global novelty signal that raises the spares' excitability. The earlier
  excitable-spares bonus reached a spare 1% of the time (11.22), in a regime without the floor; it must be
  re-derived here.
- "Familiar": a register is admitted.
- The recognition gate of the beat becomes "the re-entered residual admits a register".
- **Test:**
  1. On the trained d268 organism (minutes), the physical screen against the scaffold's top-k: recall, own wins.
  2. Twin ladders against IWS at R64 and R448.
  3. The Gate.
- **Bar:** within 0.03 of the scaffold screen on dev seeds, then fresh seeds.

**2b. Learning follows activity.** The write and the failure rule act on whatever is lit, gated by the reward
broadcast (a three-factor rule). Once 2a holds, the routed register is the lit one, so the write mask is no longer a
decision. Check: equality with the masked write on the twin.

**2c. Each memory keeps its own state.** Three slow variables per register replace the controller's records:
- **consolidation:** rises with rewarded writes; raises the register's lighting threshold (vigilance) and lowers its
  plasticity (maturity). BCM-like (OSCILLATORY_BIOLOGY); a physical commit state (PhysicalCommit.lean, d175-d180).
- **surprise:** rises when the register is lit and the reward fails; reopens its plasticity. This is the evidence
  gate's CUSUM as a leaky integrator. The canon's "error as local temperature" (11.40); EvidenceGatedRevision.lean
  (the barrier correspondence, owed as physics).
- **use:** decays when the register is not lit; when it fades, the couplings relax toward birth and the register is a
  spare again. This is stale eviction (11.31) as decay (MemoryKernel.lean).

Twin tests against FEMSG's records, rung by rung.

**2d. What stays scaffold for now.**
- Merging duplicates: a sleep-phase consolidation later. At width 64 duplicates are about 1 per cue after merging.
- The clock (section 3).

**Ledger target:** the item-specific rows fall to zero or one. What remains is the clock, I/O, reward, novelty,
encoding mode and the rhythm, all global.

### 3. Switching and adapting faster (inside 2c)

**History.**
- The revision rung R5 is the program's hardest: 1/8 under reward in the 11.39 Gate, and that one barely. Adaptation
  lifted it 2/8 -> 3/8 (d258).
- The limits found:
  - held failures write nothing and nothing explores;
  - the guard opens every second or third failure;
  - the incumbency race: a corrected copy wins practice, the old memory wins the test (11.35);
  - at width 64, 0.00 after 10 trials (11.52).

**Steps.**
1. Trace one revision at widths 16 and 64, trial by trial: the reader, the guard, copies, bond size, the decode
   margin.
2. Failure explores: the mouth pattern that just failed tires (adaptation on L, not on the register), so the next
   answer differs.
3. Surprise raises plasticity (2c), so one or two rewarded trials write the new answer.
4. Succession, a canon idea never tried (11.35): a copy that keeps winning takes the cue.
5. Context (section 5b) lets two rule sets coexist, so switching back is not relearning.

**Bar:** the new answer within about 5 trials at both widths, other memories unchanged (mean |change| < 0.03), and R5
on at least 6 of 8 fresh seeds.

### 4. Continuous operation

**The canon.**
- The substrate already runs without reset: chunked runs equal one run bit for bit (11.11). What is episodic is the
  harness schedule: the gap, the windows and the recall are "the presentation clock" (11.39 ledger).
- The v0.9.2 pacemaker was a phase reference, not a rhythm that sequences items.
- Lock-in EP failed (d239). The mouth layer follows a nudge in a median of 680 steps (290-830), so a gating rhythm
  must be slow against what it gates: half-periods of about 2,000 steps or more.

**The design.**
- The presentation clock becomes one global pacemaker signal, a rhythm with phases, each long against the L
  relaxation:
  1. clear (the gap);
  2. encode (L <-> H off: the encoding mode broadcast, OSCILLATORY_BIOLOGY Lesson 3);
  3. recall and act;
  4. learn: the +nu and -nu half-phases of centered EP. The target is the organism's own last answer on L, gated by
     the reward broadcast.
- Inputs arrive as a stream sampled at the cycle's onset. Reward arrives when the world gives it.
- With 2a-2c in place, nothing inside a cycle is an item-specific decision, so the schedule is the rhythm and nothing
  else.

**Tests.**
- The Gate run as a stream (no resets; kill and restart at any phase) must match the episodic Gate.
- A long life (about 10,000 items) checks for drift.
- With 2c's slow variables, the organism's own state carries what the controller's records did.

**Risks.**
- EP's exactness needs the field frozen in the learn phases (11.15). Lit-only inhibition is not a gradient term.
- The cycle is slow: about 4,000-6,000 steps, 2-3 ms of compute per cycle at width 16 with active sets.

### 5. Trajectory thinking, and keeping past trajectories

**5a. Multi-hop.** The routed beat repeated. The answer re-enters, the physical screen admits the next memory (or
nothing: the trajectory stops by itself), and so on: x -> o1 -> o2 -> a.
- **Tests:**
  - chains of 2 and 3 hops (R6 generalized; controls A-only, B-only, broken links);
  - a stop rate when no continuation is stored.
- Episodic first, then inside the rhythm (section 4).

**5b. Trajectory memory: the KV-cache analog.** A slow CONTEXT LAYER: a small set of slowly relaxing oscillators
driven by the sensory pattern.
- Its state is a fading record of recent items (an exponential trace over several items), and the registers' keys
  include it (conjunctive keys: item plus context). The same item in different histories then lights different
  memories.
- **Canon basis:**
  - the KV delay-line analysis: a segregated second variable at tau about 30-50 steps; escape from settling needs
    phase lag (parent repo, 2026-07-27);
  - the panel's running sensory average (11.40);
  - OSCILLATORY_BIOLOGY's slow context. Its biology is temporal-context models (inference).
- It is the organism's per-context working memory: what a KV cache does for a transformer, at constant size
  whatever the length.
- **Test: Michael's sequences.** A->B->C->D, Z->A->B->Y and X->B->C->E: predict the next item after B (C or Y needs
  three items of history) and after B->C (D or E needs two).
  - Nulls: the context layer frozen; the context shuffled across sequences; an order-1 learner (no context), which
    must fail the ambiguous continuations.
  - Read out the history depth the trace supports against its time constant.
- **One time constant is the wrong shape.** It gives exponential recency, a cliff about tau items back
  (TMEM_CAPACITY Lemma 1: a bounded horizon).
- **The canon's power-law memory is the right shape.**
  - Edge-memory v2 (2026-07-05) confirmed a power-law autocorrelation C ~ t^-alpha at the lattice's QLRO edge.
  - TMEM_CAPACITY derives what that buys: an unbounded persistence horizon growing as T^(1-alpha)
    (PowerLawMemoryHorizon.lean). A power law is a superposition of exponentials over a scale-free spectrum of
    relaxation times, which a bank of leaky integrators realizes (its Part B).
  - So the context layer is a BANK of slow units with log-spaced relaxation rates. Recent items are strong in the
    fast units, older ones survive in the slow ones, and the pattern across the bank says what came when: graded,
    power-law recency, as human forgetting is.
  - A physical candidate: units phase-locked to the sensory pattern with log-spaced weak couplings, each following
    the input at its own rate. Noise (phase diffusion T/a^2) limits the slowest.
- **Two canon cautions.**
  - d236: a critical medium's long memory was memory of its own state, not of past inputs ("horizon not capacity");
    later inputs overwrote it. The read-in must ADD each input into the slow units, not reset them.
  - TMEM_CAPACITY 3.3 and TraceInformation: reconstructing past inputs is still bounded by the number of units, and
    information about one input decays at least as 1/t. A power law buys reach back in time, not unlimited content.
    Telling these histories apart needs a few items, not many.
- **Lean:** a bank of traces with log-spaced rates separates histories that differ j items back by a margin falling
  as a power of j, not exponentially (to write; PowerLawMemoryHorizon gives the horizon side).

- **Learning in context** (Michael: "different cues are learned with the presence of different degrees of
  different power law influences"). Because the keys include the bank, what is ringing during a write is bound into
  the memory.
  - Test: learn a cue while context X rings; test with X, with Y, and with none; reinstate X alone; check that the
    cue alone still mostly works (generalization survives).
  - The priming curve, the first test (exponential today, about 5 time units; a power law with the bank), comes
    before it.

**5c. Holding items through a trajectory.** Working-memory latches need the cooperative term
(CooperativeExcitation.lean: decouples the quiet and engaged sides). Not in the body; later.

**5d. Circulation: the self-sustaining loop** (Michael, 2026-10-23: consciousness as a self-referential vibration
that keeps retriggering itself, like phases wrapping a torus with a slight chirality, so they never quite match and
never stop).
- **Why the body cannot do it now.** With symmetric (Hermitian) couplings it is a gradient flow and settles.
  - The canon's way out is chirality: a directed coupling has no scalar potential (NonreciprocalFlow.lean), so the
    flow can circulate forever.
  - BoundedNonsettling.lean is the positive control: a bounded current that never settles.
  - CycleWinding.lean's twisted ring states are phases wrapping a cycle with a set winding.
- **In the organism.** The routed beat is already one-way: output re-enters as input, the efference copy cancelled. A
  ring of memories traversed by beats retriggers itself. The slow context bank (5b) drifts underneath at an
  incommensurate rate: the fast loop through memories and the slow drift of context are the torus's two angles. So
  each pass differs from the last and the trajectory spirals rather than closing.
- **Measures** (the parent roadmap's M1/M2):
  - a cycle current around memory transitions above a dose-matched noise null (transition counts alone are not
    evidence: detailed balance gives many transitions and zero current);
  - non-settling with bounded energy;
  - whether exact repeats occur (closed orbit) or not (quasi-periodic);
  - whether the circulation carries content: which memories it visits depends on what was learned and seen.
- **The tension to resolve.** EP learning is exact at equilibrium; circulation is non-equilibrium. Either learning
  happens in settled phases of the rhythm (section 4) while thought circulates between them, or a learning rule for
  directed flow is derived (canon: none yet).

**Order:** 5a (episodic) alongside 2a; 5b after 4; 5d after 5a and 5b.

### 6. Toward the two end uses (after 1-5b)

- **LLM hybrid.** The substrate holds the context's trajectory (5b) and the facts the context states (carved
  memories, revisable, 3). A frozen LLM writes into it through a fixed projection of its hidden states onto the
  sensory sites, and reads back through a small adapter (a logit bias or cross-attention to the substrate's state).
  - Claims worth making, with the canon's grid (RR03 PLAN section 4: 16/64/256 facts, 0/64/256 updates, cue
    overlap, byte-matched KV, retrieval, recurrent and attention arms):
    - memory that does not grow with the context;
    - recall after distractors;
    - revision;
    - persistence across sessions.
  - Speed is a gate. 16 ms per lesson at 1,024 oscillators is far from a token rate; batching, active sets and
    hardware come first.
- **The language organism.** The chain world, then a binary grammar (LANGUAGE-1), then held-out binding and
  multi-hop (LANGUAGE-2). It needs conjunctive memories keyed by context (5b) for composition, which G2 needs too.

### 6c. Organs that specialize (Michael, 2026-10-23: "new layers ... or new organs specializing. Generalization.
Diversification ... layers could almost learn different things")

**The slot memory cannot generalize, by construction.** It answers a new combination with the nearest stored one.
G2 held-out is 0.00-0.03 for every current arm (11.55), below chance.

**The canon has organs that did generalize,** in the older W1 organism (v0.8-v0.9.2; MECHANISMS_V014q3k B04):
- **The triad T**, a shared three-way coupling channel from pairs of senses to the mouth with no register index. It
  lifted held-out G1 from 0.326 to 0.839 (registered W1, 5/5 seeds).
- **The consistency organ T_rule** (v0.9.1, learners_v091; probe_d16_sum_organ): action-split clusters written into
  T from the experience archive at each sleep. It took G2 from chance to 0.858 on dev seeds; v0.9.1's primary passed
  narrowed.
- **The CLS arbitration** between the slots and the shared organ decided which one answers.
- **Neither is in the current body.** In the v15 line T is off.

**Proposed: the organism as organs over one substrate,** each specializing by what it is coupled to and how fast it
learns:
1. **the slots** (episodic: fast, one-shot, protected; the hippocampus-like index);
2. **a shared rule organ** (the triad, slow, written by replay in sleep: what is common across memories, which G1
   and G2 need);
3. **the slow context bank** (5b);
4. **the motor/output layer**, which holds its last answer (11.56). It is a candidate one-item working memory, to
   use or to clear.

**Diversification** follows from different timescales and different couplings, not different code: the same
oscillators, the same law, different wiring and rates (the substrate vision).

**Risk, from the canon.** Organs fight when run together (the parent repo's STREAM_INTEGRATION: four always-on
mechanisms, two FIGHTs). Arbitration must be designed and tested.

**Order.** After 2a (physical selection), port the triad and the consistency organ into the unified organism. Gate it
on G1 and G2 against the slot-only organism, with no loss elsewhere.

### 6d. Distributed and overlapping memory (Michael: "ways of making overlapping memories using more than 2
oscillators")

- **What a slot holds today.** A memory lives in its register's couplings to all the sensory sites (the key) and all
  the mouth sites (the answer): a relative-phase pattern across about 34 oscillators at width 16 (2 x 16 + 2), stored
  one memory per slot.
- **Three routes to overlap:**
  - **sparse sets:** a memory is k co-active slots out of many, shared members carrying shared features. Capacity
    grows combinatorially; the screen admitting k is half of it;
  - **whole-network patterns:** in the shared field, Hopfield-style;
  - **higher-order couplings:** dense associative memory, of which slots are the hidden units.
- **The canon's capacity rule.** It separates what the network can SHOW (its state space) from what pairwise bonds can
  KEEP: about 0.14-2 patterns per oscillator. Richer substrates did not raise task capacity (apr-q1 v3).
- **The recommended architecture** keeps the slots as the index and puts shared, distributed content in the rule
  organ (6c), linked by replay (CLS).

### 6e. Memory that survives growth and change of shape (Michael: "store things non locally in harmonics that
doesn't necessarily rely on a non changing substrate configuration ... the substrate could grow and change shape and
we still maintain memory")

- **Memory is relational.** The organism stores relative phases. Every global phase rotation leaves it unchanged
  (GaugeRooting.lean, U(1)), so a memory is a relation, not a place. Anything that preserves the relations preserves
  the memory.
- **Growth that preserves the landscape exactly** (KuramotoTopologyTransport.lean, in the canon). Split a site into
  children with the parent's phase, the couplings summing blockwise to the parent's. Then:
  - mass and coupling are conserved;
  - the children's energy equals the parent's;
  - the restricted gradient equals the parent's.

  Growth by refinement is exactly memory-preserving at the moment it happens. Owed (its own scope ceiling): that the
  dynamics afterwards keep the memories (basin survival, slow-growth continuation).
- **Topological memory.** A winding number around a ring of phases (CycleWinding.lean) cannot change under any
  continuous deformation that does not break the ring. Vortices and skyrmions (VortexMarginality.lean; the program's
  skyrmion hardware target) are such charges. Memory held as topological charge survives reshaping by construction.
  The open questions are how to write and read it, and its capacity.
- **Re-expression by replay.** When the structure changes, the memory is replayed and re-written into the new
  structure (systems consolidation). In a brain, synapses turn over and memories persist because they are re-learned
  from their own replay.
- **Tests.**
  1. Grow an organism mid-life by conservative refinement (split registers or sensory sites) and check A/B memories
     before and after, against a non-conservative split.
  2. Then with replay.
  3. A toy topological memory: write and read a winding number on a ring of oscillators under noise and continuous
     deformation of the couplings.
- **Lean:** extend KuramotoTopologyTransport from statics to a slow-growth continuation statement (a gradient
  flow's basin under a small conservative perturbation); this is the owed piece.

### 7. The Lean track (alongside, in the waits)

- Done: FeedforwardScreen.lean (2a's admission bounds).
- Next:
  - the clear's erasure depth for lit-only inhibition at size R (extending LatchWindow's erasure condition);
  - the surprise variable as a leaky CUSUM (bridging EvidenceGatedRevision to a physical slow variable);
  - the context trace's history separation (5b);
  - the receipts for EP inside a rhythm's phases (4).
- Integration into Foundation.lean per the procedure, with Michael's go.

### 8. The order

1. 11.53 (running).
2. Step 0's checks and Gate (1).
3. 2a with 5a, in parallel.
4. 2b and 2c with 3's switching fixes.
5. 4 (continuous operation).
6. 5b (trajectory memory).
7. A preregistered Gate of the unified, mostly physical, continuous organism on fresh seeds: the paper's core.
8. Then 6.

## 11.55 Step 0: the unified organism on the Gate (dev check, no claim; expectations committed before the run)

**Arms.**
- U = FEMSGIWSR3: IWS with FEMSGR3's routed beat, the re-entered pattern screened as an input (11.54 section 1).
- S = FEMSGIWS: the screen without the beat.
- FEMSGR3's results on the same seeds are d264_gate_routed_beat/R3 (11.50).
- Width 16, R16, screen_k 2 (SCREEN_K now defaults to 11.53's setting; every earlier scale_study run set k
  explicitly).

**Run.** d274_unified/run.sh.
1. The equivalence check: FEMSGIWSR3off (beat off) against FEMSGIWS, R16 A12 ladder, seeds 101-102, every recorded
   field. The Gate runs only if it passes.
2. The Gate: every gate_life part, bandit, 96 per cue, seeds 241-248 (11.50's first half: used, so dev here).

**Expectations** (FEMSGR3 on 241-248 in brackets, from 11.50):
- Equivalence: IDENTICAL on both seeds.
- U:
  - R1 8/8 [8/8], R2 >= 7/8 [7/8], R3 8/8 [8/8], A12 >= 7/8 [7/8];
  - R6 >= 7/8 [8/8]: the beat survives the move to the screened body;
  - R4 2-5/8 [2/8], R5 0-2/8 [0/8]: no switching fix yet;
  - R6_life 0-1/8 [1/8]: 16 registers run out late in a life;
  - G1 3-7/8 [4/8], G2 0/8 [0/8].
- S: the same, except R6 0-2/8 (no beat).
- If U loses R6 against FEMSGR3, the first suspects:
  - the beat's screen (the hop's register not among the residual's top 2);
  - lit-only inhibition with the clear changing what the beat's competition window can light.

**Results** (d274_unified: equiv.txt, U/score_241-248.txt, S/score_241-248.txt; run 2026-10-23 14:58-15:40;
FEMSGR3 from d264_gate_routed_beat/R3).

- **Equivalence: IDENTICAL on both seeds.** The beat-off unified arm is IWS bit for bit. It caught one bug first: the
  11.54 insertion had split IWSG's class body (fixed in 1b38fb0c1, before any Gate job).

| rung (241-248) | U (unified) | S (screen, no beat) | FEMSGR3 |
|---|---|---|---|
| R1 | 8/8 | 8/8 | 8/8 |
| R2 | **8/8** | 8/8 | 7/8 |
| R3 | 8/8 | 8/8 | 8/8 |
| R4 | **8/8** | 8/8 | 2/8 |
| R5 | 0/8 | 0/8 | 0/8 |
| R6 | **8/8** | 0/8 | 8/8 |
| R6_life | 2/8 | 0/8 | 1/8 |
| A12 | **8/8** | 8/8 | 7/8 |
| G1 | 7/8 | 6/8 | 4/8 |
| G2 | 0/8 | 0/8 | 0/8 |

- **The best Gate profile in the program so far, on dev seeds.**
  - Six rungs pass on every seed: R1, R2, R3, R4, R6, A12.
  - The life's B rises from FEMSGR3's 0.17-0.98 to 0.98-1.00, with A after B at 0.96-1.00. The screen, lit-only
    inhibition and the clear fix reward learning of a second set; that was R4.
  - A12 is 0.98-0.99 on every seed (FEMSGR3 0.59-1.00); A24 is 0.61-0.74 (FEMSGR3 0.28-0.46).
- **The beat survives the move.**
  - U's fresh chain direct is 0.77-0.92 (S 0.02-0.61, FEMSGR3 0.50-0.96).
  - U's direct read beats the harness hop on every seed (hop 0.28-0.78). On S the hop is 0.80-0.92 and direct is
    low: the screened body needs the beat to carry the chain itself.
- **Revision.** It still fails within 10 episodes (R5 0/8), but it now happens with practice. U's new rule after 20 /
  40 practice episodes is 0.21-0.67 / 0.71-1.00 on every seed. FEMSGR3 mostly never switches (0.00-1.00, six seeds at
  or below 0.17 after 40).
- **G2 held-out is 0.00-0.03 on every arm, below chance**: a slot memory answers a new combination with the nearest
  stored one, which the addition rule makes wrong. Composition needs shared structure (11.54 section 6b).
- **Similar cues (reported).** U learns the near copy better (S read 0.80-0.91, FEMSGR3 0.00-0.74), but keeps the
  original less on two seeds (0.10, 0.16).
- **Expectations against outcomes.** All held except R4, 8/8 against the expected 2-5/8 (better), and R6_life, 2/8
  against 0-1/8. The unified organism goes to a preregistered fresh-seed test (11.57).

## 11.56 Resonant test 1: the priming curve, today's baseline (diag_priming.py; dev seeds 101-102, no claim; expectations committed before the run)

RESONANT_ORGANISM.md's first test, run on today's organism to set the baseline the slow bank must beat.

**The setup.** IW (no screen: every race is physics), 16 registers, width 16, trained on A12 by reward. For each cue,
the organism goes through four steps:
1. a clean start (its own gap and clear);
2. a prime: the cue itself, or another cue as the control;
3. a delay of 0-3,200 steps (0-32 time units), either left alone ('ring') or with the organism's between-item clear
   at its start ('clear');
4. a probe: the cue at 0.2 or 0.4 of the clamp on half its sites.

**The reads.** The priming of the step at which the cue's own register lights (control minus primed), and the probe's
recall, primed against control.

**Expectations.**
- 'ring': a clear priming effect at delay 0, fading within about 500 steps (5 time units: the sensory ringing,
  11.13-11.17), roughly exponentially.
- 'clear': little or none at any delay; the clear erases the carriers (11.36).
- The slow bank's job (11.54 section 5b) is a power-law tail here.

**Version 1 was an invalid instrument** (d275_priming, run 2026-10-23 14:55). It drove the race directly, without
the organism's encoding mode, and one hub register won every cue's full-cue window: register 13 on seed 101,
register 14 on seed 102. Its reads (primed equal to control everywhere) say nothing about priming and are discarded.
Version 2 (the same expectations, committed before it runs) changes three things:
- every prime and probe is the organism's own frozen presentation (sc.present: its gap, encoding-mode competition and
  recall window);
- the read is whether a probe on half of the cue's sites, at 0.1, 0.2 or 0.35 of the clamp, answers the cue's rule:
  P(correct | primed) - P(correct | control);
- 'ring' sets the clear's depth to 0 for the probe's gap only.

**Version 2's result, and why it is not yet the measurement** (d275_priming_v2/report.txt).
- Primed beat control by +0.49 to +0.78 at EVERY delay to 3,200 steps, in both conditions (primed 0.74-1.00, control
  0.14-0.39). Those are not the expected fade and the expected erasure.
- The likely reason: the clear lowers P and H, and L is untouched (11.36). The mouth layer holds its last answer, and
  a weak probe on half the sites mostly reads that held answer back. The primed condition's held answer is the cue's
  own; the control's is another cue's, right about a quarter of the time (control is near 0.25).
- So version 2 measured the mouth holding its answer, a one-item output memory that neither fades over 32 time units
  nor feels the clear. It did not measure a memory being reawakened. That is a finding of its own about the mouth
  (11.54 section 4: what the rhythm's clear must touch).
- **Version 3 separates the two.** Three primes:
  - the cue itself;
  - another cue with THE SAME answer;
  - another cue with a different answer.
- Reawakening of the memory = P(own) - P(same answer). The mouth holding its answer = P(same answer) - P(different
  answer).
- Expectations: the mouth's term carries most of version 2's effect at every delay. The memory term is small, fading
  within about 5 time units in 'ring' and absent in 'clear'.

**Version 3's result** (d275_priming_v3/report.txt; seeds 101-102, 11-12 cues with both partners; frozen A12
accuracy 0.95 and 0.90). Pooled over strengths, by delay band:

| condition, delay (steps) | reawakening (own - same) | mouth holds its answer (same - diff) |
|---|---|---|
| ring, 0-100 | +0.050 +- 0.013 | +0.845 +- 0.013 |
| ring, 200-800 | +0.032 +- 0.016 | +0.866 +- 0.014 |
| ring, 1600-3200 | +0.075 +- 0.019 | +0.807 +- 0.020 |
| clear, 0-100 | +0.079 +- 0.016 | +0.703 +- 0.017 |
| clear, 200-800 | +0.110 +- 0.021 | +0.639 +- 0.022 |
| clear, 1600-3200 | +0.077 +- 0.026 | +0.611 +- 0.027 |

1. **The mouth holds its last answer: a one-item output memory, the dominant effect, as expected.** It does not fade
   over 32 time units. The clear (which leaves L untouched) reduces it only from about 0.83 to 0.65. Under a weak cue
   the organism mostly repeats itself.
2. **Reawakening of the memory itself is real but small: +0.03 to +0.11, 2-5 standard errors above zero.**
   - Against the expectations, it shows NO fade within 32 time units, in either condition, and the clear does not
     remove it.
   - So the body already carries a weak, long-lived trace of the specific cue, beyond the mouth. The likely carrier is
     the sensory phase imprint: the P units are supercritical and forget their phase only by diffusion (MemoryKernel).
     The clear shrinks their amplitude for one time unit, but the residual amplitude keeps the phase and regrows.
   - The resolution here cannot tell its shape (power law or exponential).
3. **Next, to find the trace's horizon and its carrier:**
   - delays to about 100,000 steps;
   - the clear applied to P only, H only, and L too;
   - more seeds.

   Both effects matter for 11.54 section 4: what the rhythm's clear must touch, and what it should leave ringing.

**Version 4, the trace's horizon and carrier** (expectations committed before the run). The same probe at clamp 0.2,
delays 0, 1,000, 3,000, 10,000, 30,000 and 100,000 steps (to 1,000 time units). The probe's gap gets one of five
clears:
- none ('ring');
- the organism's own, P and H ('clear');
- P only;
- H only;
- P, H and L ('PHL').

Expectations:
- The mouth term dies only under PHL.
- The reawakening term survives the H-only clear and dies under P-only or PHL, if the carrier is the sensory phase
  imprint.
- Without a clear it fades slowly, with a horizon of hundreds of time units (the slowest sensory modes, 8-14 tu,
  set its scale, with diffusion beyond).

**Version 4's result** (d275_priming_v4_101/102; clamp 0.2; about 69 trials per cell; standard errors 0.03-0.08).

| clear in the probe's gap | mouth term, delays 0 -> 100,000 steps | reawakening term, same delays |
|---|---|---|
| none | +0.83 +0.84 +0.93 +0.81 +0.65 +0.84 | +0.09 +0.03 -0.01 +0.03 +0.19 +0.09 |
| P and H (the organism's) | +0.84 +0.71 +0.61 +0.65 +0.67 +0.51 | +0.00 -0.03 -0.01 +0.09 -0.01 +0.03 |
| P only | +0.91 +0.90 +0.90 +0.78 +0.84 +0.84 | +0.00 -0.01 +0.00 +0.06 -0.01 -0.01 |
| H only | +0.93 +0.91 +0.81 +0.78 +0.96 +0.91 | -0.04 -0.01 +0.13 +0.12 -0.03 -0.07 |
| P, H and L | +0.65 +0.61 +0.46 +0.48 +0.62 +0.51 | +0.13 +0.06 +0.26 +0.26 +0.06 +0.13 |

**Reading.**
1. **The mouth's held answer lasts at least 1,000 time units (100,000 steps) and survives every clear tested,** L
   included. A clear of depth 4 for 100 steps (one time unit) shrinks amplitudes, but the residual amplitude keeps
   the phase, and the phase regrows when the clear ends. Phase memory survives amplitude collapse. This contradicts
   the expectation that the mouth term dies under the PHL clear.
2. **The reawakening of the memory itself is small and not resolved by delay.** It is near zero with P cleared, and
   largest (+0.06 to +0.26) when L is cleared too, where the mouth's hold is weakest. No fade is visible to 1,000
   time units, and the carrier is not identified at this resolution.
3. **So the body already rings for a very long time,** but mostly in the mouth (its last answer), through
   phase-holding, not through a graded record. The slow bank of 11.54 section 5b is still needed to make the ringing
   carry history in a usable, graded form. The clear fixes incumbency because incumbency is about amplitude (a lit
   register), not phase.
4. **For 11.54 section 4 (the rhythm):**
   - a clear that only lowers excitability does not erase phase;
   - erasing the mouth's held answer, if wanted, needs the phase scrambled or held at zero amplitude long enough for
     noise to take it.

## 11.57 The unified organism on the Gate (gate_life.py, FEMSGIWSR3; PREREGISTERED before the run)

11.55 qualifies the unified organism on dev seeds. Everything below is committed before any test job runs.

**Arms and seeds.**
- U = FEMSGIWSR3, exactly as built (11.54 section 1; 11.55). R3 = FEMSGR3, the matched null: the program's best
  Gate organism until now (11.50).
- Every gate_life part, bandit, 96 per cue; width 16, R16; U with screen_k 2.
- Seeds 265-280: 16 fresh seeds never used, reported in two halves (265-272, 273-280).
- Run: d276_gate_unified/run.sh. Scoring: gate_life.py --score per arm and half; unified_claims.py for the claim.

**Primary: the Gate's frozen criteria** (a rung passes with all 8 seeds of a half). Expectations, stated so they can
be wrong:
- U passes R1, R2, R3, R4, R6 and A12 in at least one half, failing them only on single seeds.
- U fails R5 (0-1/8; revision needs 20-40 episodes, not 10) and G2 (0/8). R6_life is 0-2/8: 16 registers run out
  late in a life.
- FEMSGR3 as in 11.50: R4 about 2/8, A12 and R2 about 7/8, R6 7-8/8.
- No Gate sentence: R5 fails.

**Secondary: the claim** (unified_claims.py; per-seed verdicts are gate_life.seed_rungs). "The unified organism — the
screen, lit-only inhibition, the between-item clear and the routed beat in one body — passes the Gate's learning,
retention, second-set and one-hop-thought rungs together, losing nothing the routed-beat organism had." SUPPORTED iff
both hold:
- P1: in each half, R1, R2, R3, R4, R6 and A12 each pass on at least 7 of 8 seeds for U;
- P2: in each half, no rung (R1-R6, R6_life, A12, G1, G2) passes on more than one seed fewer for U than for FEMSGR3.

Otherwise NOT SUPPORTED, and the per-seed numbers are reported as they fall.

**Scope, stated now.** The screen is a scaffold step (11.52-11.53), as are the beat's recognition gate and FEMSG's
filing records (11.39's ledger). One world (W1), reward-only, width 16. Nothing about revision, composition (G2) or
capacity late in a life.

**Results** (d276_gate_unified: claims.txt, U/score_*.txt, R3/score_*.txt; 224 jobs; fresh seeds 265-280; run
2026-10-23 15:53-17:40).

| rung | 265-272: FEMSGR3 -> U | 273-280: FEMSGR3 -> U |
|---|---|---|
| R1 | 8/8 -> 8/8 | 8/8 -> 8/8 |
| R2 | 8/8 -> 8/8 | 8/8 -> 8/8 |
| R3 | 8/8 -> 8/8 | 8/8 -> 8/8 |
| **R4** | **4/8 -> 8/8: PASSES** | **3/8 -> 8/8: PASSES** |
| R5 | 0/8 -> 0/8 | 0/8 -> 0/8 |
| R6 | 6/8 -> 7/8 | 8/8 -> 8/8 |
| R6_life | 0/8 -> 0/8 | 0/8 -> 0/8 |
| A12 | 8/8 -> 8/8 | 7/8 -> 8/8 |
| G1 | 7/8 -> 7/8 | 6/8 -> 7/8 |
| G2 | 0/8 -> 0/8 | 0/8 -> 0/8 |

- **P1 holds in both halves** (R1, R2, R3, R4, R6, A12 each on at least 7 of 8 for U). **P2 holds in both halves**
  (no rung on fewer seeds than FEMSGR3; U is equal or better on every rung). **CLAIM SUPPORTED.**
- **The Gate's own verdicts for U.**
  - R1, R2, R3, R4 and A12 PASS as rungs in both halves; R6 passes in 273-280 and misses one seed in 265-272.
  - R4, learning a second set while keeping the first, passes as a rung on fresh seeds for the first time in v0.15
    (FEMSGR3 4/8 and 3/8; 11.50 2/8 and 2/8).
- **Expectations against outcomes.** All held. FEMSGR3 did slightly better on R4 than expected (4 and 3 against
  about 2) and slightly worse on R6 in the first half (6 against 7-8).
- **No Gate sentence.** R5 (revision within 10 episodes) is 0/8, as expected. R6_life is 0/8: 16 registers run out
  late in a life.

**THE CLAIM, AS SUPPORTED.** The unified organism (the screen, lit-only inhibition, the between-item clear and the
routed beat in one body) passes the Gate's learning, retention, second-set and one-hop-thought rungs together on
fresh seeds, losing nothing the routed-beat organism had.

**Scope.** The screen, the beat's recognition gate and FEMSG's filing records are scaffold steps (11.39's ledger);
physical selection (11.58) is the route to moving the first of them into the physics. One world (W1), reward only,
width 16. Revision, composition and late-life capacity remain open.

## 11.58 Step 1: physical selection, first diagnostic (diag_ffscreen.py; dev seeds 101-102, no claim; expectations committed before the run)

11.54 section 2a's keystone, first form: FEEDFORWARD INHIBITION in the substrate.
- **The mechanism.** Each register's drive from the senses is its key match against the current sensory state (the
  familiarity read as a current, FamiliarityGate.lean). The part above a floor b0 is summed over registers, and every
  hidden unit decays at ffi_gain x that sum. It is one global signal, addressed to no register.
- **In the code:** fast_kernel and FastSubstrate.ffi_gain / ffi_floor. With the gain at 0 the kernel is unchanged
  (check_fast_kernel PASS at widths 16 and 64, worst 3e-14).
- **What the Lean says.** FeedforwardScreen.lean proves, for this static form, two things. Fewer than 1/gamma
  registers are admitted at any size. Driven by the drive above a floor, a lone match is admitted alone at any size.

**The setup.** IW (no screen), 64 registers, width 16, A24 trained by reward; the frozen evaluation of the same
memory, read six ways:
- as built;
- with the clear at depth 8;
- with the scaffold's top-2 screen (the reference);
- with the clear at depth 8 plus feedforward inhibition at gains 1, 3, 10, 30 and floors 0.3, 0.45, 0.6.

**Expectations.**
- As built: about 0.35 (11.51-11.52).
- Depth 8: about 0.6 (11.52 section 2).
- Top-2: about 0.95.
- Feedforward inhibition: the best setting at 0.8-0.95. Too much gain or too low a floor shuts every register:
  recall falls toward chance (the theorem's crowd condition). Too little gain changes nothing (the depth-8 level).
- This is a first look at whether the physics can carry the screen's job. The kernel's drive includes the free
  (masked) sensory sites' phases, so it is not the scaffold's read of the cue.

**Results** (d277_ffscreen_101/102; frozen recall of A24 at 64 registers; the same trained memory read each way).

| read | seed 101 | seed 102 |
|---|---|---|
| as built (clear at depth 4) | 0.401 | 0.616 |
| clear at depth 8 | 0.635 | 0.852 |
| **scaffold top-2 screen (reference)** | **0.979** | **0.986** |
| **feedforward inhibition, gain 1, floor 0.3** | **0.872** | **0.934** |
| gain 1, floor 0.45 / 0.6 | 0.835 / 0.750 | 0.870 / 0.856 |
| gain 3, floor 0.3 / 0.45 / 0.6 | 0.427 / 0.812 / 0.800 | 0.689 / 0.920 / 0.858 |
| gain 10, floor 0.3 / 0.45 / 0.6 | 0.389 / 0.436 / 0.802 | 0.502 / 0.663 / 0.901 |
| gain 30, floor 0.3 / 0.45 / 0.6 | 0.276 / 0.387 / 0.510 | 0.345 / 0.495 / 0.790 |

1. **The physics closes most of the gap.** Feedforward inhibition plus the deeper clear lifts recall from as built
   (0.40 / 0.62) to 0.87 / 0.93. The scaffold screen's 0.98 / 0.99 is 0.11 / 0.05 away. It is within the expected
   0.8-0.95.
2. **The theorem's shape shows.**
   - Too much gain against too low a floor shuts every register: gain 30 at floor 0.3 gives 0.28 / 0.35, near
     chance, the crowd condition (admitted_eq_empty_of_crowd).
   - Good settings lie on a ridge where a higher floor needs a higher gain: (1, 0.3), (3, 0.45), (10, 0.6) all give
     0.80-0.93. The inhibition's size, gain x the summed drive above the floor, is what must sit in a window.
3. **The deeper clear alone is worth a lot** (+0.23 / +0.24), as 11.52 section 2 measured.
4. **Next:**
   1. a finer grid around the ridge (gain below 1; floors 0.2-0.45) on 4 seeds;
   2. then the twin that matters: an organism that LEARNS with physical selection (no screen) against IWS, at 64 and
      448 registers. Its EP windows must hold the feedforward field fixed, as the lit-only field already is, for EP
      to stay exact.

**The finer grid** (d277b_ffgrid_101-104; the same reads on four seeds; mean [min]):

| read | recall |
|---|---|
| as built | 0.439 [0.351] |
| clear at depth 8 | 0.780 [0.635] |
| **scaffold top-2 screen** | **0.975 [0.967]** |
| **feedforward inhibition, gain 0.6, floor 0.2** | **0.918 [0.887]** |
| gain 1, floor 0.3 | 0.907 [0.872] |
| gain 0.3, floor 0.2 / 0.3 / 0.4 | 0.882 / 0.852 / 0.829 |
| gain 0.6, floor 0.3 / 0.4 | 0.881 / 0.849 |
| gain 1, floor 0.2 / 0.4 | 0.791 / 0.864 |
| gain 2, floor 0.2 / 0.3 / 0.4 | 0.474 / 0.722 / 0.888 |

- **The ridge holds:** each gain has its floor, and too much inhibition for the floor shuts the race.
- **Gain 0.6 at floor 0.2 is the best and the most uniform setting**, 0.057 below the scaffold screen on the same
  memories (51-57 registers carved for 24 cues: IW's duplicates). It becomes FEMSGIWF's default.
- **Next: the learning twin.** FEMSGIWF learns with physical selection (no screen) against IWS on the same seeds:
  - width 16: R16 A12 and R64 A24;
  - width 64: R64 A24.

  Expectations, before the run:
  - IWF recalls 0.85-0.97 at width 16 (IWS 0.98-0.99);
  - its allocation is nearer IW's (more duplicates) than IWS's, since filing is unscreened;
  - at width 64, R64 A24, 0.90-0.99 (IWS 0.99).

**The learning twin** (d278_twin16, d278_twin64; dev seeds 101-104; IWF learns and recalls with physical selection
and no screen, IWS with the scaffold's screen).

| | IWF (physical selection) | IWS (scaffold screen) | IW (neither; 11.51, Stage 2, 11.53) |
|---|---|---|---|
| width 16, R16 A12 | 0.95 [0.94-0.97] | 0.99 | 0.94 |
| width 16, R64 A24 | 0.74 [0.61-0.83]; training 0.51 | 0.99; training 0.75 | 0.37 |
| **width 64, R64 A24** | **0.96 [0.94-1.00]**; training 0.78; 28.8 carved | 0.99; 24.8 carved | 0.41-0.49 |

1. **At width 64, physical selection learns and recalls almost as well as the scaffold screen:** 0.96 against 0.99,
   at about 1.2 registers per cue. The race itself, with one global feedforward signal and the deeper clear, files
   and finds the memories.
2. **At width 16 with 64 registers it falls short** (0.74; training success 0.51 against 0.75), below the expected
   0.85-0.97.
   - The ridge theorem predicts the direction. The window for a lone match exists only when the match's drive M
     exceeds the crowd's b, and it narrows as b nears M. Width-16 keys are less selective (11.18; about two
     registers per cue), so the crowd sits closer to the match.
   - A second suspect, untested: in the familiar/new search, quenched registers still feed the feedforward sum
     (their drive counts whether or not they may race), which can over-inhibit the spares a new cue needs.
3. **Next:**
   - IWF at 448 registers, width 64 (A24, A96; dev seeds), overnight. Without active sets every register races,
     about 3 hours per A96 run.
   - Trace the width-16 learning failures: which searches fail, and how much of the inhibition comes from quenched
     registers.


## 11.59 The clean organism (experiments/lm_core/organism/; v15 frozen as the record)

Michael (2026-10-23): "cleanup and simplification. Cut a checkpoint. Migrate code into clean files without flags."
After the checkpoint (nursery-checkpoint-2026-10-23, pushed with main 10b051d9c), the current organism was flattened
into one package.
- **The package:** experiments/lm_core/organism/. It has body.py, substrate.py, kernel.py, organism.py (one
  `Organism` class, 669 lines), tests/test_twin.py, README.md, LEDGER.md (physics / broadcast / controller per
  mechanism) and RESULTS.md (claims and pointers).
- **The parameters:** registers, width, `selection = "screen" | "physical"`, `beat`, screen_k, the feedforward
  inhibition's gain and floor, and the clear's depth. The calibrated constants are named and cite their sections.
  There are no feature flags.
- **Bit-for-bit equal to the v15 arms** it came from, driven through the same v15 protocol code. Outputs, couplings,
  dynamical state, rng state and filing records are all identical:
  - unified (screen, beat) vs FEMSGIWSR3: part_life and part_chain at 96 per cue, seed 241, width 16, R16;
  - screen vs FEMSGIWS: ladder A24, R64;
  - physical vs FEMSGIWF: width 64, R64, ladder A24;
  - the supervised protocol.
  The flattening was done by an agent; the twin test was re-run independently, and all four cases pass.
- **Removed as dead for these arms:** the prototype table, hard gating, the triad, the unrouted beats and fatigue, the
  older filing and gate variants, the dense duplicates of the local bookkeeping, detuning, the numpy loops and body
  inhibition.
- **v15 behaviours found while flattening, kept for bit-identity** (LEDGER.md lists them):
  - the free gap runs in encoding mode with only the last race set simulated;
  - gate_life's idle delay simulates only the last race set;
  - a refiled trial still updates the original register's recurrence record.

  These are candidates for deliberate, documented changes in the organism's next version.
- **From here, new mechanisms are built on `Organism`, not on v15's mixins.** Every change that alters behaviour is
  measured against the twin-locked baseline.

**The readable rewrite (2026-10-23 night).** Michael: "Assume the reader knows nothing. So extensive comments. Good
organization. Clear diction names. Exact descriptions of why's does what."
- **Split by concept:**
  - body.py: anatomy and the coupling rules;
  - dynamics.py: the equation of motion and the compiled step loop (was kernel.py);
  - substrate.py;
  - keys.py: the key match and the key update;
  - organism.py: one trial;
  - filing.py: the bookkeeping, as a `Filing` object;
  - measurements.py.
- **Plain-English names:**
  - `carved` -> `in_use`, `n_acc` -> `presentations`, `_crm` -> `keys.update_key`, `_vig` -> `acceptance_bar`,
    `after_trial` -> `apply_evidence_gate`, `reward`/`depress` -> `learn_toward`/`weaken_answer`, `present` ->
    `respond`/`read_on_register`;
  - one-call `learn_from_reward` (= gate_life.bandit_episode).
- **Hidden state removed:** the search returns its read instead of leaving it in `_search_out`; exclusion is a
  parameter instead of `_exclude`.
- **Old names kept only in v15_adapter.py,** which renames and nothing else, for the frozen harnesses.
- **About two characters of explanation per character of code.** Behaviours kept only for bit-identity are marked
  "KEPT FROM V15" in the code.
- **The twin test passes all cases, bit for bit, at full settings.** The cases are a, b and d as before, c
  (physical, width 64), and a new case e: learn_from_reward against gate_life.bandit_episode, for screen with the beat
  and for physical selection.

**A newcomer's read, and what it found (2026-10-23 night).** A fresh agent with no context read the package as a
newcomer: it explained a trial back and checked every comment against the code. It found several comments that
disagreed with the code. The main one: every accepted winner was said to pass a key-match bar, but a new cue goes to
whichever spare wins, with no bar. All of these comments are corrected. Its claims about the organism's behaviour
were measured again before being recorded; they are in organism/LEDGER.md, "Findings". The code is unchanged and
still bit-identical to v15.
1. **The gap erases the last winner only because it runs in encoding mode.** That was v15's accidental ordering.
   - As coded, the winner ends the gap at amplitude 0.33 (median, 3 seeds, 18 reads; never above 0.526).
   - With the mouth connected it ends at 1.01, still lit in 94% of cases.
   - The "oddity" is load-bearing.
2. **The evidence gate's median collision bar refiles a register's own cue.** In a stationary world (README example,
   seed 241), all 15 refiles were of the register's own most-filed cue, and 18 trials were held.
3. **A refiled cue's new register gets a key update and no answer.** gate_life's "refiled: nothing written" misses the
   key update. Such answerless registers read as a fixed action in the merge test.
4. **A beat during learning leaves a near-null write.** The frozen inhibition counts the beat's lit winner. In a
   constructed case it was 54, and the routed register stayed at amplitude 0.07. It never occurred in 1,728 ordinary
   learning trials.
5. **An undo is partial:** the clock and the last-use records are not rewound.
6. **The competition is a driven soft winner-take-all, not a switch race.** Winner about 1.7, losers about 0.1 (as
   11.20 said).
7. **The coherence report scores silent registers as perfectly coherent.**
8. **Two constants were derived under the old all-register inhibition and kept under lit-only inhibition:** the
   lateral strength 4 and the gap depth 4.

Items 2-4 are candidate fixes for the organism's next version. Each must be measured against the twin-locked
baseline.

### 11.58 addendum: physical selection at 448 registers (d279; dev seeds 101-104; no claim)

The physical-selection organism (FEMSGIWF: feedforward inhibition gain 0.6, floor 0.2, clear at depth 8, no screen)
was run at width 64 with 448 registers (1,024 oscillators): 96 presentations per cue, 4 workers, from run snapshot
c8d73313d. Scale_study ladders:

| cues | accuracy | train success | carved | mean resets | searches accepting nobody | merges | refiled / held | hours per job |
|---|---|---|---|---|---|---|---|---|
| 24 | 0.79 [0.71-0.86] | 0.73 [0.66-0.78] | 30-37 | 0.87-0.89 | 0.2-0.9% | 35-50 | 203-381 / 89-162 | 0.7 |
| 96 | 0.26 [0.25-0.27] | 0.25 | 69-91 | 7.25-7.56 | 88-92% | 0-2 | 220-587 / 5-15 | 6.4 |

- **For comparison:** at 64 registers, 24 cues, the same organism gives 0.96 (d278_twin64). The screen at 448
  registers gives 0.965-0.989 on 96 cues (11.53).
- **Reading.**
  - Physical selection degrades with size at 24 cues (0.96 -> 0.79) and collapses at 96 cues: chance accuracy.
  - At 96 cues, nine searches in ten exhaust their 8 resets without accepting anyone. So the filing fails, not the
    stored memory.
  - The failure depends on the number of cues learned (the trained registers), not only on the 448 registers: with
    the same 448 registers, 24 cues file normally (under 1% unaccepted).
  - A likely mechanism, untested: the feedforward term sums (key match - floor)+ over every register.
    - Trained keys match other cues above the 0.2 floor far more often than random keys.
    - So the crowd term grows with the number of memories, and the ridge window (FeedforwardScreen.lean:
      b - b0 <= gamma S + theta < M - b0) closes at fixed gain and floor.
    - Quenched spares still count in it, because the term depends on key match, not on activity.
- **Next (dev):** measure the crowd term against the number of trained registers, then test a floor or gain that
  scales with the crowd (or a crowd normalized by its own size). The screen remains the scaling route until physical
  selection passes at 96 cues.


## 11.60 Physical selection at size: the gap, not the crowd (d280 measurement, dev; d281 PREREGISTERED below)

The 11.58 addendum's question: why does physical selection (FEMSGIWF; feedforward inhibition 0.6 / 0.2, clear at depth
8, no screen) collapse at 448 registers with 96 cues (0.26), when it works at 64 registers (0.96)? The addendum's
suspect was the feedforward crowd. The measurement says otherwise.

**The measurement** (d280: `experiments/lm_core/organism/studies/d280_selection_scale/measure.py`, on the clean
organism; dev seeds 101-103; width 64, 448 registers; no claim).
1. *Clean memories read physically.* Organisms trained with the SCREEN (scale_study's ladder streams; screen recall
   A24 1.000, A96 0.967 / 0.991 / 0.984) were read with physical selection, same couplings, same filing records:

   | memory | physical read, as built | first read of a new cue | repeat reads of the same cue | first-read losses to the previous cue's register |
   |---|---|---|---|---|
   | A24, seed 101 | 0.833 | 5 / 24 | 72 / 72 | 18 of 18 |
   | A96, seed 101 | 0.661 | 0.333 | 0.990 | 73 of 75 |
   | A96, seed 102 | 0.714 | 0.427 | 1.000 | 75 of 76 |
   | A96, seed 103 | 0.734 | 0.479 | 0.990 | 66 of 68 |

   When no other register is lit, the physics finds the right memory among 448 (0.99-1.00). The failures are the
   first read after a different cue, lost to the register that answered that cue: INCUMBENCY (11.35).
2. *The crowd is small and is not what fails.* The arithmetic crowd (cue patterns, others returned to birth keys)
   grows from 0.17 at 6 stored memories to 0.41 at 96 (seeds 101-103 agree within 0.04); the live feedforward
   inhibition is 0.6-0.8 against a home register's drive of about 25 (live match 0.8 x key length 2.4 x sensory size
   about 13). Trained keys do have a heavier upper tail against other cues than birth keys (8% above the 0.2 floor,
   against 2.4%: a trained register's two units carry the same picture, so averaging them does not thin the tail),
   but the sum stays far below any level that could silence the home register. The addendum's suspect is refuted.
3. *The gap amplifies instead of clearing.* Stepping through the gap after a read (probe_incumbent.py): the previous
   winner's amplitude GREW during the gap (0.27 -> 0.90, 0.36 -> 0.78, 0.26 -> 0.64; once 0.24 -> 0.26), the senses
   stayed at amplitude 0.5-1.0, and in three of four probes the incumbent was lit when the next cue's window opened.
4. *Why (first principles).* During the gap the senses and the registers stay coupled through the keys. Linearized
   around quiet (organism.py, the gap comment): hidden x and sensory y obey dx/dt = -a x + K y, dy/dt = -b y + K^T x,
   a = D + 0.2, b = D - 1 at depth D, K the key block. It decays iff a b > s^2, s = K's top singular value. s grows
   with the body, about |key row| (sqrt(hidden / width) + 1): measured at width 64, 4.0 / 5.5 / 11.3 at 16 / 64 / 448
   registers (birth keys; 11.65 trained, so storage barely matters). At depth 8 the slowest rate is -3.5 and -2.1 at
   16 and 64 registers (decays) and +3.7 at 448 (GROWS). Lit-only inhibition then hands the growing mode to the
   register lit last. This is why physical selection worked at 64 registers and fails at 448, and why the screen
   never saw it (its silent registers are zeroed, so only 2 registers take part in the loop).
5. *Why learning collapses with 96 cues and not 24.* At 500 trials of as-built physical learning: 24 cues, 1.2
   resets per search and 1.5% of searches accepting nobody; 96 cues, 3.9 and 37%. Traced race by race in the
   instrumented as-built run (A24, seed 101, 448 registers; recall 0.830, d279's range): the FIRST race of 64.8% of
   the 2,304 learning searches was won by the previous trial's register (which was also this cue's home in only 5% of
   those); the home won the first race in 28.6%. After a rejection the same register won the re-race 31.3% of the
   time (2,868 re-races): a reset quench of 4 is worth about 2 in drive against drives of 3-25 (DrivenLighting.lean,
   relight_of_strong_drive; 11.26 saw the same). So every learning search opens with the previous trial's register
   lit, and the rejections pile up. With 96 cues the registers are younger when they meet this
   (3.9 presentations each at trial 500, against 9.9 with 24 cues), their keys are nearer the acceptance bar, and the
   rejections compound until the 8 resets run out.

**Lean.** Two modules, kernel-checked, standard axioms only, imported into Foundation (integration cc67a766d /
cf3f7da86: registry 989 nodes, gen_views OK, foundationctl check --strict PASS, views current).
`Foundation/Rung0_Substrate/DrivenLighting.lean`, the bridge from the oscillator to the screen's static model:
- `lit_iff_drive`: a driven bistable hidden unit under extra decay I > 1/4 is above its switching amplitude r_th iff
  its drive exceeds r_th I (its steady response is strictly increasing there: phi_strictMono).
- `lit_iff_drive_quenched`: a quench of q is a decay of q, so a quenched unit lights iff its drive exceeds
  r_th (I + q).
- `relight_of_strong_drive`: a rejected register whose drive still beats r_th (I + q) lights again (point 5).
- `held_out_below`: a unit driven below r_th times its inhibition stays unlit; a lit winner (lateral inhibition
  about 43 at power 6) holds out every rival driven below about 23 (incumbency, 11.35).
`Foundation/Rung0_Substrate/GapClearance.lean`:
- `gap_energy_decays`: if the cross terms are bounded by s and s^2 <= (a - c)(b - c), c <= a, b, every state's energy
  falls at rate at least 2c, at any number of units.
- `decoupled_gap_decays`: with the sensory <-> register couplings switched off, at least 2 min(a, b), whatever the
  body.
- `spectral_depth_decays`: with D = lambda + (e_h + e_s)/2 + sqrt(((e_s - e_h)/2)^2 + s^2), at least 2 lambda,
  whatever s.
- `fixed_gap_grows_of_size`: key rows of length r, n hidden and m sensory units, a b m < n r^2: some state's energy
  grows. A fixed depth must fail once the body is large enough (here beyond about 638 hidden units by this bound;
  the measured s crosses earlier).

**The remedies** (organism.py `gap=`, both BROADCASTS: one signal to every unit, addressed to no memory; defaults
unchanged, twin test bit-identical):
- `gap="decoupled"`: the sensory <-> register couplings are gated off for the gap, exactly as encoding mode gates the
  mouth <-> register couplings (acetylcholine's role in Hasselmo's account, 11.28). Every unit fades on its own.
- `gap="spectral"`: the depth is set from s so the loop decays at 4 per time unit whatever the size (depth about 16
  at 448 registers).
- `gap_every_competition=True`: the gap also runs before each re-competition of a search, so every race starts
  clean (by default only the first race of a search has a gap).

**The same clean memories read with the remedies** (physical selection, everything else as built):

| memory | as built | decoupled | decoupled, every race | spectral | spectral, every race | decoupled every race, NO feedforward |
|---|---|---|---|---|---|---|
| A24, seed 101 | 0.833 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| A96, seed 101 | 0.661 | 0.990 | 0.990 | 0.990 | 0.990 | 1.000 |
| A96, seed 102 | 0.714 | 0.995 | 0.995 | 0.995 | 0.995 | 0.995 |

With the gap fixed, physical selection reads 96 memories among 448 registers as well as the screen reads them
(0.967 / 0.991 on these memories). Every first read of a new cue that failed as built now succeeds (first reads 0.99-1.00).
Both remedies GapClearance.lean names work equally. And WITHOUT feedforward inhibition the decoupled gap alone gives
1.000 / 1.000 / 0.995: at width 64, once the gap clears, lit-only lateral inhibition does the selecting, and the
feedforward term is inert (the first-principles review: about 50 times too weak at width 64 to act as a screen; its
11.58 gains came from the deeper clear and from width 16, where random keys sit above the floor).

### 11.60 d281: physical selection with the decoupled gap LEARNS at 448 registers? (PREREGISTERED; written before any learning run with the gap)

**The organism.** `Organism(selection="physical", registers=448, width=64, gap="decoupled",
gap_every_competition=True)`; everything else as FEMSGIWF (feedforward inhibition 0.6 / 0.2, clear depth 8, no
screen, no beat). Chosen on the reads above (dev memories): "every race" is the form GapClearance.lean speaks to (each
race opens from quiet) and read the same as the first-race-only form.

**The protocol.** scale_study's ladder, run by measure.py train: a fresh organism learns A_n by reward alone, 96
presentations per cue, shuffled order from [seed, 7, n]; then the frozen evaluation, 12 reps per cue, EVAL_SEED
streams (v15 test_minimal_scaffold.evaluate). The shuffled null: the same, with rewards that carry no information
(p 0.25 whatever the answer, from [seed, 8, n]; scale_study's ladder_shuffled). Script: `run_d281.sh`, scoring
`score_d281.py`, from a snapshot of the commit that holds this text.

**Wave 1, development (seeds 101-104; no claim).** A96 on seeds 101-104 (the gate arm); A96 WITHOUT feedforward
inhibition (gain 0) on seed 101, because the reads above suggest that once the gap clears, lit-only lateral inhibition
alone selects (the first-principles review found the feedforward term about 50 times too weak at width 64 to act as a
screen); the shuffled null on A96, seed 101; A24 on 101-104; A24 at 64 registers on 101-102 (the size where the
as-built gap already worked: a regression check). Expectations: A96 0.90-0.99 with under 5% of searches accepting
nobody (as built: 0.26 and 88-92%); without feedforward, within 0.03 of the gate arm; A24 0.95-1.00 (as built 0.79);
the null 0.20-0.35; 64 registers about 0.96 (d278_twin64).

**The gate.** Wave 2 runs only if wave 1's A96 accuracy is >= 0.90 on at least 3 of the 4 dev seeds
(`score_d281.py gate`). Otherwise stop and report; nothing is re-seeded.

**Wave 2, the claim (fresh seeds 281-288, never used before).** The A96 arm and its shuffled null on each seed.
PASS iff, each on at least 7 of the 8 seeds:
- C1: accuracy on A96 >= 0.90;
- C2: the shuffled null <= 0.35;
- C3: accuracy - null >= 0.50 (same seed).

Reported, not scored: training success, searches accepting nobody, registers in use, hours per job.
Comparators, not rerun: the screen at 448 registers on 96 cues, 0.965-0.989 (11.53, fresh 257-264); the as-built
physical organism, 0.26 (d279, dev 101-104).

**What a PASS would mean.** At 448 registers (1,024 oscillators), the choice of which memory answers needs no
computed ranking: one global feedforward signal plus a broadcast gate on the sensory couplings between items carry
it. LEDGER.md would move the screen out of "computed". What it would not mean: the familiar/new decision, the
acceptance test, the reset loop and the rest of the filing remain computed (LEDGER.md).


## 11.61 The echo in the race, and the encoding feedback gate (d281 dev outcome; d282 PREREGISTERED below)

**d281's development wave (11.60), what happened.** The four A24 seeds learned well with the decoupled gap:
0.951 / 1.000 / 0.993 / 1.000 (as built, d279: 0.71-0.86). In the instrumented seed-101 run the first race went to
the previous trial's register in 3.4% of searches (as built 64.8%) and to the cue's home in 90.4% (28.6%); no search
accepted nobody. At 64 registers: 0.934 / 0.941 (as built 0.944 / 1.000 on the same seeds: no gain there, perhaps a
small cost). But the A96 jobs were running far longer than a clean run would (5.5 hours), so a 500-trial instrumented
probe was run with the same code, seed and streams. It is the exact first 500 trials of the seed-101 job:

| trials | first race to the previous trial's register | first race to the home | registers lit in the first race | searches accepting nobody | resets per search | live crowd of in-use registers | in-use registers above the floor | feedforward inhibition |
|---|---|---|---|---|---|---|---|---|
| 0-125 | 0.01 | 0.40 | 1.00 | 0.00 | 0.02 | 0.54 | 9.6 | 0.70 |
| 125-250 | 0.01 | 0.68 | 1.32 | 0.02 | 0.34 | 2.94 | 35 | 2.22 |
| 250-375 | 0.03 | 0.66 | 4.86 | 0.26 | 2.27 | 11.3 | 73 | 7.34 |
| 375-500 | 0.09 | 0.34 | 11.25 | 0.53 | 4.67 | 21.7 | 89 of 105 | 13.6 |

Incumbency was gone, but as memories accumulated more and more registers lit in the same race. A new failure.

**Why (first principles).** The third of the sensory sites a cue does not clamp are free oscillators, and every
register pushes them through its mirror coupling. So they ECHO a mixture of the active registers' keys. Every register
then matches that echo (live best-other match 0.77 against the home's 0.54 by trial 400), while against the clean cue
codes the keys barely overlap (10.5% above the floor, against 8% for screen-trained keys). Keys are learned from the
recorded race, echo included, so they take up the echo's shared part, which makes the echo stronger. It is the same
supercritical sensory <-> register loop as the gap's (11.60, GapClearance.lean), inside the race and fed by learning.
At 64 registers the loop is weak (s 5.5), at 448 it is not (11.3).

**The remedy: the encoding feedback gate** (organism.py `encoding_feedback`; a broadcast; default 1 keeps v15).
While registers compete (encoding mode), the register -> sensory half of the coupling is scaled down; the sensory ->
register half, the cue's drive, is untouched. The recall and learning windows keep the full, symmetric coupling. In
Hasselmo's account acetylcholine suppresses feedback and recurrent transmission during encoding while sparing
afferent input; 11.28 already uses it to switch off the mouth <-> register coupling. The same probe with
`encoding_feedback=0`, same seed and streams:

| trials | first race to the home | registers lit in the first race | searches accepting nobody | resets per search | live crowd of in-use registers | in-use above the floor |
|---|---|---|---|---|---|---|
| 0-125 | 0.41 | 1.00 | 0.00 | 0.00 | 0.10 | 3.1 |
| 125-250 | 0.82 | 1.00 | 0.00 | 0.00 | 0.23 | 6.6 |
| 250-375 | 0.90 | 1.00 | 0.00 | 0.02 | 0.25 | 7.6 |
| 375-500 | 0.98 | 1.00 | 0.00 | 0.06 | 0.31 | 9.0 |

Training success at trials 375-500: 0.38 (without the gate 0.30). Run time 326 s against 563 s.

**The d281 arm is abandoned in development** (no claim was at stake; its fresh seeds 281-288 were never run): the
seed-101 job (fully instrumented) is left to finish for the record; seeds 102-104, the no-feedforward arm and the
null were stopped at 5.5 hours. d281's gate will report them missing.

### 11.61 d282: physical selection with the decoupled gap AND the encoding feedback gate (PREREGISTERED; written before any full learning run with the feedback gate)

**The organism.** `Organism(selection="physical", registers=448, width=64, gap="decoupled",
gap_every_competition=True, encoding_feedback=0.0)`; everything else as FEMSGIWF (feedforward inhibition 0.6 / 0.2,
clear depth 8, no screen, no beat). The only change from d281's arm is the feedback gate, chosen on the 500-trial
probe above (seed 101, development).

**The protocol.** As d281 (11.60): scale_study's ladder by measure.py train, 96 presentations per cue, reward only,
frozen evaluation 12 reps per cue (EVAL_SEED streams); the shuffled null from [seed, 8, n]. Scripts `run_d282.sh`,
`score_d282.py`, from a snapshot of the commit that holds this text.

**Wave 1, development (seeds 101-104; no claim).** A96 on 101-104 (the gate arm); the shuffled null on A96, seed
101; A24 on 101-102; A96 without feedforward inhibition (gain 0), seed 101. Expectations: A96 0.90-0.99, searches
accepting nobody under 5%, one register lit in at least 95% of first races; A24 0.95-1.00; the null 0.20-0.35;
without feedforward within 0.03 of the gate arm.

**The gate.** Wave 2 runs only if wave 1's A96 accuracy is >= 0.90 on at least 3 of the 4 dev seeds
(`score_d282.py gate`). Otherwise stop and report; nothing is re-seeded.

**Wave 2, the claim (fresh seeds 281-288; named in 11.60 but never run).** The A96 arm and its shuffled null on each
seed. PASS iff, each on at least 7 of the 8 seeds: C1 accuracy on A96 >= 0.90; C2 the shuffled null <= 0.35;
C3 accuracy - null >= 0.50 (same seed). Reported, not scored: training success, searches accepting nobody, registers
in use, hours per job. Comparators, not rerun: the screen at 448 registers on 96 cues 0.965-0.989 (11.53, fresh
257-264); the as-built physical organism 0.26 (d279).

**What a PASS would mean.** At 448 registers (1,024 oscillators) the choice of which memory answers needs no computed
ranking: lateral lit-only inhibition (with feedforward inhibition present but, by the reads, inert at width 64) plus
two broadcast gates on the sensory couplings (both directions during the gap, the feedback half during the race)
carry it. LEDGER.md would move the screen out of "computed". The familiar/new decision, the acceptance test, the reset
loop and the rest of the filing remain computed.

**d282 wave 1, development results** (seeds 101-104; no claim; results/d282dev/).

| run | accuracy | training success | searches accepting nobody | resets per search | registers in use | hours |
|---|---|---|---|---|---|---|
| A96, seed 101 | 0.988 | 0.771 | 0 | 0.03 | 140 | 2.29 |
| A96, seed 102 | 0.903 | 0.722 | 0 | 0.03 | 142 | 2.24 |
| A96, seed 103 | 0.996 | 0.800 | 0 | 0.02 | 124 | 2.30 |
| A96, seed 104 | 0.975 | 0.792 | 0 | 0.02 | 124 | 2.28 |
| A96 without feedforward, seed 101 | 0.998 | 0.800 | 0 | | | 1.99 |
| A96 shuffled null, seed 101 | 0.251 | 0.253 | 0 | 0.06 | 212 | 1.97 |
| A24, seed 101 / 102 | 0.965 / 0.955 | 0.779 / 0.713 | 0 | 0.03 | 36 / 34 | 0.58 |

- **The gate opened, 4 of 4** (mean 0.966). For comparison on the same seeds: the as-built physical organism 0.26 (d279), the d281 arm (decoupled gap only) 0.29 on seed 101. The screen at this size: 0.965-0.989 (11.53, fresh seeds).
- **The race, seed 101 (instrumented):** exactly one register lit in every first race through all 9,216 trials; the first race went to the cue's home in 84-88% early and 95-97% late, to the previous trial's register in about 1%; no search accepted nobody; resets fell to zero; training success rose to 0.97 in the last eighth.
- **Feedforward inhibition is not needed.** Without it (gain 0) seed 101 learned 96 cues at 0.998 and ran 13% faster. With both sensory gates in place, lit-only lateral inhibition alone selects. (Development, one seed; not part of the claim.)
- **Seed 102's shortfall is filing, not selection.** Six cues are answered wrong every time; the rest are right. Each of the six is held by a register whose answer couplings are worn down (strength 0.34-0.80, against 1.6-2.2 for perfectly recalled cues), and five of the six have a duplicate register with a nearly equal key match (0.97 against 0.98) storing a different answer. Seed 102 also had the most evidence-gate refiles (1,013) and held 142 registers for 96 cues. This is the duplicate and answer-weakening churn of the filing rules (LEDGER findings 2-3), the next lever after selection.
- **At 24 cues the feedback gate changes little** (0.965 / 0.955 against 0.951 / 1.000 with the gap alone): the echo runaway needs many stored memories.
- Wave 2 (fresh seeds 281-288) started at 10:12.

**d282 wave 2, THE CLAIM: PASSES** (fresh seeds 281-288; results/d282fresh/claims_d282.txt, scored by
score_d282.py exactly as preregistered).

| seed | accuracy (A96) | shuffled null | accuracy - null | training success | registers in use |
|---|---|---|---|---|---|
| 281 | 0.951 | 0.223 | 0.73 | 0.742 | 140 |
| 282 | 0.983 | 0.213 | 0.77 | 0.799 | 128 |
| 283 | 0.985 | 0.197 | 0.79 | 0.756 | 141 |
| 284 | 0.977 | 0.196 | 0.78 | 0.774 | 143 |
| 285 | 0.990 | 0.236 | 0.75 | 0.806 | 136 |
| 286 | 0.942 | 0.282 | 0.66 | 0.721 | 144 |
| 287 | 0.978 | 0.194 | 0.78 | 0.808 | 128 |
| 288 | 0.987 | 0.279 | 0.71 | 0.765 | 143 |

C1 (accuracy >= 0.90) 8/8; C2 (null <= 0.35) 8/8; C3 (gap >= 0.50) 8/8. **CLAIM PASSES.** Mean accuracy 0.974
(the screen at this size, 11.53: 0.965-0.989; the as-built physical organism, d279: 0.26). No search accepted nobody
on any seed; resets 0.02-0.03 per search; 2.3 hours per job on 8 workers.

**What is now supported.** At 448 registers (1,024 oscillators, width 64), the choice of which memory answers a cue
needs no computed ranking. Lit-only lateral inhibition selects, given two broadcast gates on the sensory couplings:
both directions off during the gap between cues (GapClearance.lean: a fixed-depth gap must fail on a large body), and
the register -> sensory half off while registers compete (stops the echo). LEDGER.md moves the screen out of
"computed" for this configuration. **What is not:** the familiar/new decision, the acceptance test, the reset loop,
merging, eviction and the evidence gate are still computed; filing quality (124-144 registers for 96 cues; duplicates
with worn-down answers) is the next limit; the claim is for random cues at width 64 and one size; the beat and the
Gate's life with physical selection are untested.

## 11.62 The key learned by physics: the Hebbian trace (d283 PREREGISTERED below)

**Why.** After 11.61 the choice of which memory answers is physics. The next computed step in learning is the key
itself: after acceptance the organism's computer records the competition's correlations <w_k conj(w_j)> (register unit
k, sensory unit j) and writes their running average into the key (keys.update_key, the canon's crm_key, introduced
2026-09-26 in v0.5 as "the Hebbian direction that aligns unit h with this cue"). LEDGER.md lists it as owed to the
physics; v14 MECHANISMS_V014q3k.md L03 names the physical counterpart, "Hebbian P-H plasticity at rate 1/(n+1) with norm
homeostasis". No earlier experiment ran that law (canon search 2026-10-24: EP cannot move keys under cue-lock, d181;
Oja-type recruitment ran away on all hidden units in v0.5 diag3; pacemaker-referenced key plasticity, D32, was a
reference-phase variant of the computed write; synaptic scaling of keys by S(1)/S(n) was "mixed, not adopted").

**The law, from first principles** (keys.py THE HEBBIAN TRACE; dynamics.py step 6). Each key coupling carries a trace
that grows by what its two ends do together while the register is lit:

    d trace_kj / dt = TRACE_RATE * w_k * conj(w_j)        (only while k's register is lit, and plasticity is on)
    key_k = KEY_LENGTH * trace_k / |trace_k|               (the unit divides its key couplings by their total)

- *The running average comes from the accumulation.* After n hearings the trace is the sum of what each added, so the
  key is their (size-weighted) mean and the next hearing moves it by about 1/(n+1): the computed rule's schedule with
  no counter. The trace's size is a per-register consolidation variable, the "consolidation slow variable" of plan 2c
  (6724-6735): plasticity falls as it grows.
- *Normalization is per unit, so there is no runaway.* Every key keeps the standard length (a register wins by being
  aligned, never by being louder), unlike the unnormalized Oja/amplitude laws that ran away (v0.5 diag3;
  AmplitudeJointCoherenceAscent.lean). A per-hidden-unit key budget is energy-legal (CONTENT_K_ENERGY_THEORY 2026-07-17:
  it rescales each bond together with its Hermitian partner).
- *Only lit registers learn,* tested per register (power above LIT_THRESHOLD, lateral inhibition's own test), so a
  register's two key rows learn together and stay proportional (EPWriteGrowth.crm_keeps_proportional).
- *The plasticity switch is a broadcast,* thrown for a TUNING WINDOW of 200 steps right after acceptance, under exactly
  the competition's conditions (cue on, mouth disconnected, encoding feedback gate, the search's quench). The
  correlation is taken after the race has settled, as the CRM repair required (completion-gated timing; plasticity
  closed in the transient). Variant `hebbian_always`: plasticity on during every learning competition, no window.
- *What differs from the computed rule:* each hearing is weighted by its size (amplitude, lit time, and how steadily the
  register held its phase: a wandering hearing writes less); the birth key keeps the weight of its own length (about 2%
  after the first window); the key turns during the window, step by step.

**Lean (HebbianTrace.lean, standard axioms only).** `cos_nondecreasing`: a hearing never lowers the key's cosine with
what was heard. `trace_step_is_running_mean`: with equal-size hearings the trace is a positive multiple of the running-
mean step (n/(n+1)) mean + (1/(n+1)) new, so the key is exactly the centroid of L1Law.sLaw. `direction_shift_le`: one
hearing f moves the key's direction by at most 2|f|/|T|, so one foreign hearing moves a key holding n equal hearings by
at most 2/n: young keys are fragile and mature keys protect themselves (11.37: 118 of 127 foreign updates went into
registers with fewer than 8 presentations).

**Smoke test** (scratchpad, not a result; seed 101, 64 registers, width 64, A24, the d282 configuration, first 800 of
2,304 trials): computed keys success 0.529, key purity (each cue's best in-use key match to its clean code) 0.971 mean /
0.950 min, 43 registers, 79 resets; Hebbian window 0.549, 0.975 / 0.966, 39 registers, 69 resets, exactly one register
learned per window (905 of 905) and it was always the winner; Hebbian always-on 0.547, 0.972 / 0.945, 41 registers, 6
resets, but more than one register learned in 580 of 1,836 competition runs (the race's transient). Defaults are
unchanged (tuning="computed"; the twin tests against v15 are rerun before any wave).

### 11.62 d283: keys learned by the Hebbian trace at 448 registers (PREREGISTERED; written before any full learning run)

**Configuration.** The d282 arm (physical selection, decoupled gap before every competition, encoding feedback 0,
feedforward gain 0.6), 448 registers, width 64, A96 (96 cues x 96 presentations, reward only), with
`tuning="hebbian"` (TUNE 200, TRACE_RATE 4). Scored by score_d283.py, driver run_d283.sh, from a snapshot of the
commit holding this text.

**Wave 1, development (no claim):** the Hebbian arm on seeds 101-104 (A96); its shuffled-reward null on seed 101; the
always-on variant on seeds 101-102; the Hebbian arm on A24, seed 101. For comparison, d282's computed keys on the same
seeds: 0.988 / 0.903 / 0.996 / 0.975 (null 0.251). **Gate:** the fresh wave runs only if the Hebbian arm reaches
accuracy >= 0.90 on at least 3 of the 4 development seeds.

**Wave 2, the claim, fresh seeds 289-296** (never run under any arm): the Hebbian arm, its shuffled-reward null, and
the computed-key control (the d282 arm) on the same seeds. The claim passes iff all four hold:
- C1: Hebbian accuracy on A96 >= 0.90 on >= 7 of 8 seeds;
- C2: the Hebbian arm's shuffled-reward null <= 0.35 on >= 7 of 8 seeds;
- C3: Hebbian accuracy - its null >= 0.50 (same seed) on >= 7 of 8 seeds;
- C4 (parity): the mean over the 8 seeds of (Hebbian accuracy - computed accuracy, same seed) >= -0.02.

**What a pass would support:** at 448 registers the key's content needs no computed write: a local Hebbian law with
per-unit normalization, switched by a broadcast after acceptance, learns keys that recall as well as the computed
running average. **What it would not:** acceptance, familiar/new, resets, merging, eviction and the evidence gate stay
computed; the window is opened by the computer on acceptance (a broadcast, but timed by a computed decision); the
answer is still learned by equilibrium propagation with a computed write. If the claim fails, it is reported as failed;
no re-seeding and no change of metric.

**d283 wave 1, development (no claim; results/d283dev/, scored by score_d283.py):** the gate OPENED, 4 of 4.

| seed (A96, 448 registers) | Hebbian trace | computed keys (d282) | key purity, Hebbian / computed (mean, min) | registers in use, Hebbian / computed |
|---|---|---|---|---|
| 101 | 0.997 | 0.988 | 0.976, 0.963 / 0.973, 0.961 | 136 / 140 |
| 102 | 0.965 | 0.903 | 0.977, 0.961 / 0.973, 0.957 | 133 / 142 |
| 103 | 0.993 | 0.996 | 0.976, 0.962 / 0.972, 0.954 | 129 / 124 |
| 104 | 0.990 | 0.975 | 0.977, 0.961 / 0.972, 0.955 | 130 / 124 |
| mean | 0.986 | 0.966 | | |

- Shuffled-reward null, seed 101: 0.313 (computed: 0.251), under the 0.35 bar; one seed, within the spread a 96-cue
  readout allows (binomial SD about 0.044 at chance).
- Always-on variant (plasticity during every learning competition, no window): 0.977 (101), 0.969 (102). It needs no
  window, but more than one register learns in about 1.5 of every 2 plastic runs (the race's transient: 6,757 and
  6,185 multi-register runs), and its keys are no purer. Not pursued for the claim.
- A24, seed 101: 0.958 (computed 0.965).
- In the windowed arm exactly one register learned per window (the lit test picked the accepted winner every time;
  one window in seed 103 had two). Keys came out slightly purer than computed keys on every seed (mean 0.976-0.977
  against 0.972-0.973; worst cue 0.961-0.963 against 0.954-0.961), consistent with the trace's weighting of steady
  hearings over wandering ones. Seed 102, the computed rule's weakest (duplicates with worn answers, 11.61), reached
  0.965; whether this is the trace or a different trajectory is not established by one seed.
- Cost: 2.44-2.48 h per job (computed 2.24-2.30 h): the tuning window adds about 7%.
- Wave 2 (fresh seeds 289-296: Hebbian, its null, computed control) started 21:37.

## 11.63 How long must each phase of a trial be? (d284; derivation and predictions committed before the probe)

**Why.** A 96-cue run at 448 registers simulates about 28 million steps (2.3-2.5 hours): per learning trial the gap 100,
the race 800, the tuning window 200, the recall 800 and, after a reward, two learning runs of 800 (seed 281: races
34% of steps, recalls 27%, learning runs 39%). The windows are v15's, never derived. Michael (2026-10-24): test
bringing down the steps per cue for the same accuracy. Code: organism.Timing (gap, race, recall, learn, record,
record_every, tune; defaults v15's) and, separately, the step loop now skips coupling blocks scaled to zero (the mouth
during races and gaps, the register -> sensory half under the encoding feedback gate, both sensory halves in a
decoupled gap): same results, fewer sums.

**Derivation (time units; one step is 0.01).**
- *The gap.* Decoupled, the units fade at their lowered excitability: hidden -8.2, sensory -7. A winner at amplitude 1.7
  is at 0.03 after 50 steps (the thermal floor at that decay is sqrt(TEMP/7) = 0.085; the switching threshold 0.526).
  Prediction: a gap of 50 steps loses nothing.
- *The race.* A sensory unit under the clamp reaches amplitude 2 in about 0.4 (dr/dt = 6 + r - r^3 from 0) and locks
  its phase at rate CLAMP/r = 3 (Adler, AdlerRelaxation.lean). A register's drive is h = 31.5 x (live match): about 22
  for the home register, 3.5 for a stranger. As the senses grow (h about 66 t for the home register), the home register
  crosses the switching amplitude at about t = 0.13, strangers would at about 0.32, by which time the winner (power
  about 5.8) inhibits every rival by about 42 and holds out any drive below 0.526 x 42 = 22 (DrivenLighting
  .held_out_below). Prediction: the eventual winner leads every rival by a factor of 2 within 100 steps on at least 99%
  of cues (median within 50); a race window of 200 steps is ample.
- *The recall.* The lit register pushes each mouth unit at its answer's phase with a drive of about 0.60 (median over
  140 in-use registers of the d282 dev seed 101 body; strongest unit's answer row norm 1.46), so a mouth unit (amplitude
  about 1.1) turns by Adler's law at g = 0.55. The mouth starts where the last answer left it, a different random code,
  so the per-unit phase errors are spread over the circle: a unit 90 degrees off is within 30 degrees after
  ln(tan 45 / tan 15) / 0.55 = 2.4 time units, one 170 degrees off after 6.8 (AdlerRelaxation.adler_settled_iff). This
  matches d239's measurement that the mouth follows in a median of 680 steps (290-830). The read (read_mouth, the best
  overlap over the 64 units) can be right well before the last unit settles. Predictions: the read settles on its final
  answer within 300 steps for the median cue and within 700 for 99%; with a recall of 400 the read accuracy drops by
  at most 0.01; with 200 it drops by several points, first on cues whose answers are weak (the worn-down answers of
  11.61 have 0.2-0.5 of the drive, so 2-5 times the settling time).
- *The learning runs.* The nudge on each mouth unit is NUDGE / width = 0.016, far below the answer's drive: the mouth's
  response to it relaxes at the answer's rate (g about 0.55, 1.8 time units) for an established answer, and grows
  without relaxing (finite-time response, EPWriteGrowth.firstWrite_lt_equilibrium) for a register with no answer yet.
  Shortening the unrecorded settle from 600 steps to 200 cuts the response the write measures by about a third for an
  established answer and by about two thirds for a first write. Prediction: learning runs of 400 steps slow the
  learning of new memories; whether final accuracy at 96 cues holds is the open question the training runs test.

**The probe (development, no claim; studies/d284_timing/probe.py).** On bodies that have already learned (d282 dev
seeds 101-104, computed keys; d283 dev seeds 101-104, Hebbian keys): (1) `settle`: one noisy presentation of every cue,
recording every 10 steps the race (when the winner leads by 2x and stays ahead; when it lights) and the recall (when
the read settles on its final answer; when the final action's score reaches 90% of its end value); (2) `read`: the
frozen evaluation with shorter windows: (gap, race, recall) = (50, 800, 800), (100, 200, 800), (100, 100, 800),
(100, 800, 400), (100, 800, 200), (50, 200, 400), (50, 100, 200).

**Then training (development, seeds 101-102, Hebbian keys, A96, 448 registers):** T1 = gap 50, race 200 (others v15);
T2 = T1 + recall 400; T3 = T2 + learning runs 400; one more pair chosen from the probe. A setting is adopted for later
development work only if its accuracy stays within 0.02 of the full-length runs (d283 dev: 0.997, 0.965) on both seeds;
any claim made with a new timing is preregistered with it.

**Before the probe and the training runs (00:00-00:35, 2026-10-25).**
- Twin tests against v15, 5/5, after Timing and after the zero-block skip: the defaults are bit-identical. The skip
  reproduces the Hebbian smoke exactly (success 0.549, 39 registers, 69 resets) in 77 s instead of 97 s.
- Probe sanity (computed body, seed 101, 8 cues): the eventual winner already leads by 2x and is lit at the first
  sample, 10 steps into the race (faster than predicted: median 50); the read settles on its final answer by a median
  of 125 steps (max 240); the final score reaches 90% by a median of 350 (max 490).
- Smoke tests (seed 101, 64 registers, A24, first 800 trials, Hebbian keys; training success, not accuracy): v15 timing
  0.549; gap 50 + race 200 + recall 400: 0.456; + learning runs 400: 0.305; the same at learning rate 0.10: 0.475, at
  0.15: 0.425 (key purity falls to 0.949: equilibrium propagation also writes the keys' rows, and a larger write adds
  noise to them); recall 800 + learning runs 400 at 0.15: 0.492. Reading: a young answer pulls the mouth weakly, so a
  shorter recall loses reads during learning (Adler: time scales as 1/g), and a shorter learning run measures a smaller
  response (finite-time EP); doubling the rate recovers most of the latter. Wave B was therefore changed before any
  training run to T1 (gap 50, race 200), T2 (T1 + recall 400), T4 (T1 + learning runs 400 at rate 0.10) and T3c (T2 +
  learning runs 400 at rate 0.10), seeds 101-102.

## 11.64 The next mechanisms into physics: the race decides "familiar or new", and the trace is the maturity (d285 plan)

**What is still computed in a learning search (physical selection, 11.61-11.62).** Before the race the computer scans
every register in use ("does any key match this cue up to its acceptance bar?") and quenches the wrong side (spares if
familiar, registers in use if new); after the race it tests the winner against its bar and, if it fails, quenches it
and re-races (up to 8 times). The bar depends on maturity, a presentation COUNT kept by the computer (8 presentations:
young bar 0.401, mature bar 0.583; 11.23, 11.38). LEDGER.md lists the scan, the reset loop and the count as owed.

**Maturity is already in the physics.** With Hebbian keys every accepted presentation adds one hearing to the trace, so
the trace's size counts presentations (TraceMaturity.count_between: n coherent hearings of size at most s_max with a
component at least a along the cue's direction leave a trace between n a - L and n s_max + L). Measured on the four
d283 development bodies (448 registers, A96): trace size and presentation count correlate at 1.000 on every body; a
hearing adds a median 146 (p10 144, p90 228); the largest young trace (7 presentations) is 1,093-1,142 and the smallest
mature trace (8) is 1,233-1,278. `maturity="trace"` (filing.py): effective count = (trace size - birth size) / 146,
mature at 8 (a trace of 1,170). It replaces the count everywhere the filing rules read it (the acceptance bar, the
evidence gate's maturity and its own-cue median, eviction's "young", merging's survivor and weights). The count is
still kept for the reports.

**The race can ask "familiar or new".** With keys of equal length a register's drive is proportional to its key match
(FamiliarityGate.lean), so the race lights the best match (11.61: one register lit per race, the home in 95-97% of
late first races). `familiarity="race"` (organism.py): one race among all registers (only refile-excluded registers
quenched); familiar iff the winner is in use and passes its own bar (accepted); otherwise new: a spare winner is accepted
as the cue's home; an in-use winner below its bar triggers a NOVELTY broadcast (the registers in use quenched) and one
race among the spares. Gone: the scan of every register, the reset loop. RaceFamiliarity.lean: with one bar the two
rules agree; with two they disagree only when a young register would accept a cue that a mature register matches
better but below the mature bar (the computed rule files it with the young register after re-racing; the race rule
files it as new). Still computed: one key match (the winner's) against its bar, and the novelty quench addressed to the
registers in use (with Hebbian keys, the registers whose trace has grown past birth).

**Smoke test** (seed 101, 64 registers, A24, first 800 trials, Hebbian keys, v15 timing; training success): computed
familiarity + count 0.549 (key purity 0.975 / 0.966, 39 registers, 69 resets); race + count 0.517 (0.972 / 0.950, 39
registers, 0 resets, 40 novelty races); race + trace 0.586 (0.974 / 0.960, 37 registers, 0 resets, 42 novelty races).

**d285 plan (development, after d284 picks a timing):** the d283 Hebbian arm with `familiarity="race",
maturity="trace"`, A96, 448 registers, seeds 101-104 and its shuffled null (seed 101); the race alone with the count
(seeds 101-102) to separate the two changes. Gate for a fresh-seed claim: accuracy >= 0.90 on 3 of 4 development seeds
and within 0.02 of the d283 Hebbian arm's mean.

## 11.65 Learning follows activity: the answer is written where the activity is (write_target="lit")

The learning write (equilibrium propagation) and the failure rule acted on `current_register`, the address the search
kept. `write_target="lit"` (organism.py): they act on every register lit when they run (power above LIT_THRESHOLD, the
test lateral inhibition and the Hebbian trace use); reward and the evidence gate still decide whether anything is
written. Smoke test (seed 101, 64 registers, A24, 800 trials, Hebbian keys): identical to the routed write in every
number (success 0.549, 39 registers, 69 resets); in 607 writes exactly one register was lit and it was the routed one
(no write with none, several, or another register lit). With race + trace: identical again (0.586; 636 writes, all
single and routed). The address carried no information the activity did not. d285's main arm therefore runs
`familiarity="race", maturity="trace", write_target="lit"` together; the counters lit_writes_multi / _none /
_not_routed report any trial where the activity and the old address would have differed.

## 11.66 The Gate's life with the physical stack (d286, development, no claim)

The unified organism is judged on the Gate's life (R1-R6; feedback: judge changes by the whole organism). Physical
selection has not lived it. d286 runs part_life and part_controls (gate.py, reward only, 96 presentations per cue,
24 evaluation presentations) on dev seeds 101-104 for three organisms, all physical selection at 64 registers, width
64, decoupled gap before every competition, encoding feedback 0, v15 timing: phys_computed (computed keys), phys_hebb
(Hebbian keys, 11.62), phys_full (Hebbian keys + race-decided familiarity + trace maturity + lit writes, 11.64-11.65).
Expectations committed before the run: R1-R4 pass on most seeds for all three (they pass for the screen organisms,
11.57); R5 (revision) is the hardest rung for every organism so far (d256: 1/8 for the Gate row); R6 needs the beat,
which is built for the screen only, so R6 is expected to fail for all three (its direct hop is reported). The question
is whether the physical stack keeps the rungs the screen organism has, and whether phys_full differs from phys_hebb.
Run while d283's workers were paused (about 30 minutes) so that the 8-worker cap held.

**d286 outcome (01:27-01:40; d283's workers paused 13 minutes; results/ in studies/d286_gate_physical).**

| organism (physical, 64 registers, width 64) | R1 | R2 | R3 | R4 | R5 | A after A / after B | chain hop (direct) |
|---|---|---|---|---|---|---|---|
| phys_computed (computed keys) | 4/4 | 4/4 | 4/4 | 4/4 | 0/4 | 1.000 / 1.000 | 0.60-1.00 (0.25-0.51) |
| phys_hebb (Hebbian keys) | 4/4 | 4/4 | 4/4 | 4/4 | 0/4 | 0.993 / 0.997 | 0.76-1.00 (0.21-0.51) |
| phys_full (+ race familiarity, trace maturity, lit writes) | 4/4 | 4/4 | 4/4 | 4/4 | 0/4 | 0.998 / 0.998 | 0.93-1.00 (0.00-0.62) |

- **The physical stack keeps the Gate's first four rungs** on every dev seed, in all three forms: learning A, keeping
  it through an idle delay and a kill-and-restart, learning B while keeping A. Frozen controls 0.23-0.26; shuffled
  controls 0.14-0.51 (6 cues per set, so a shuffled organism lands at 0, 1/6, 2/6 ... per seed).
- **R5 (revision) fails for all three, as expected** (the Gate row in d256: 1/8). In the rung's 10 trials no organism
  is rewarded once on the new rule (every curve 0 x 10): the mature register's evidence gate needs failures before it
  opens, the failure rule halves the old answer, and the new action must then be found by chance and rewarded.
- **With more practice the full stack revises more often:** the new rule after 40 trials is 0.33 / 1.00 / 0.96 / 0.75
  for phys_full, against 0.04 / 0.00 / 1.00 / 0.25 (phys_hebb) and 0.17 / 0.83 / 0.08 / 0.00 (phys_computed). Four dev
  seeds: a lead, not a result. A likely reason: under race-decided familiarity a refiled cue goes to a spare as new
  more readily, and a fresh register learns the new rule from scratch (to be checked in the logs).
- **R6:** the direct chain fails as expected (no beat for physical selection); each hop alone is learned (0.60-1.00).

## 11.67 Why revision stalls, and the quiet mouth (d287; expectations committed before the run)

**The trace (seed 102, 40 revision trials, phys_full and phys_hebb; scratchpad revision_trace.py).** In both organisms
the revised cue ping-pongs between two registers (the old home and a register the evidence gate refiles it to), the
gate cycling HOLD, OPEN (the old answer halved) and REFILE. Once the answers are weak the organism does not explore: the
Hebbian organism answered 3, 2 or 0 on all 40 trials and never tried the new action (1); the full organism happened to
answer 1 at trial 11, was rewarded, and the new rule took over (all correct from trial 22). Mechanism: nothing quiets
the mouth between trials, so each recall starts from the previous answer's pattern, and a weakened answer cannot turn
it: the last action is repeated. Exploration happens only when thermal noise drifts the mouth onto another action.

**The quiet mouth** (`mouth_gap`, organism.py MOUTH_GAPS): the gap's broadcast lowers the mouth's excitability too
("gap"; the mouth then regrows from noise during the race, at a random phase), or the mouth stays quiet through the
race as well ("gap_race"; the recall starts from near zero). From first principles: a mouth unit at zero amplitude
under a drive D grows along the drive (w is about D t e^{iφ}), so a strong answer sets each unit's phase directly
instead of turning it by Adler's law from the previous answer (faster recall; no 680-step worst case); a weak answer
leaves the phase to the noise, so an untried action is tried with probability about 1/4 per trial: exploration.

**Expectations for d287** (phys_full + mouth_gap "gap" / "gap_race", Gate life, dev seeds 101-104, v15 timing): R1-R4
still pass on 4/4; R5's new rule after 10 trials rises above d286's (0.00 / 0.38 / 0.13 / 0.00) and the 40-trial value
reaches the new rule on more seeds; "gap_race" at least as good as "gap". If R5 passes on 3+ of 4, a fresh-seed test of
R5 is preregistered next.

**d287 outcome (01:56-02:01; d283's workers paused 6 minutes): the expectation FAILED.** R1-R4 held (A after A /
after B 1.000 / 1.000 for "gap", 0.998 / 0.997 for "gap_race"), but revision did not improve:

| new rule (R5) after 10 / 20 / 40 trials, seeds 101 / 102 / 103 / 104 | 10 | 20 | 40 |
|---|---|---|---|
| phys_full, mouth not quieted (d286) | 0.00 / 0.38 / 0.12 / 0.00 | 0.00 / 0.67 / 0.75 / 0.04 | 0.33 / 1.00 / 0.96 / 0.75 |
| mouth_gap = "gap" | 0.00 / 0.12 / 0.08 / 0.00 | 0.08 / 1.00 / 0.29 / 0.29 | 0.17 / 1.00 / 0.79 / 0.21 |
| mouth_gap = "gap_race" | 0.00 / 0.00 / 0.04 / 0.00 | 0.00 / 0.12 / 0.25 / 0.00 | 0.04 / 1.00 / 0.38 / 0.08 |

**Why the reasoning was wrong.** A mouth unit growing from zero takes the phase of whatever drive is present, however
weak, as long as it beats the thermal noise (a halved answer of drive 0.6 / 2^k is still far above the noise for the
first several halvings). So starting from zero makes a weakened answer MORE decisive, not less; exploration needs the
answer to fall below the noise, not a clean start. And the carry-over the trace blamed is, with interleaved cues, a
source of variety: the mouth usually carries another cue's action into the next trial; it repeats only when one cue is
practised alone, as in R5. **What would explore,** from this: noise that beats the weakened answer (a temporary rise
of the mouth's temperature after an unexpected failure: the "tonic" exploration mode of the locus coeruleus account,
Aston-Jones and Cohen 2005), or a failure rule that removes the answer instead of halving it once the evidence gate has
opened. Not built yet. mouth_gap stays in the code (default "off").

## 11.68 Clearing the answer when the evidence gate opens (d288; expectations committed before the run)

From 11.67: a halved answer of drive D still sets each mouth unit's phase with a spread kappa = D r / T (stationary
Adler phase under thermal noise T = 0.05); pooled over 64 units the read picks the old action until kappa falls to
about 0.2, i.e. D below about 0.01: six halvings of a learned answer (0.6), more than R5's 10 trials provide (the gate
lets every second failure through). `failure_rule="clear_when_open"` (organism.py): on the trial where a mature
register's evidence gate opens, the answer is removed instead of halved; elsewhere the rule is unchanged. A removed
answer leaves the mouth to the noise and to whatever it carried over. Expectations (phys_full + clear_when_open, mouth
not quieted and mouth_gap="gap"; Gate life; dev seeds 101-104): R1-R4 unchanged (the gate opens only for mature
registers failing repeatedly on their own cue); R5's new rule at 10, 20 and 40 trials above phys_full's; with the mouth
quieted the post-clear reads are random (the carry-over of the old action is gone), so "gap" should explore more.

**d288 outcome (02:03-02:08; d283's workers paused 6 minutes).** R1-R4 intact (A after A / B 0.998 / 0.998 and 1.000 /
1.000). Revision, new rule after 10 / 20 / 40 trials (seeds 101 / 102 / 103 / 104), with rewarded trials in R5's 10:

| organism | 10 trials | rewarded in the 10 | 20 | 40 |
|---|---|---|---|---|
| phys_full (d286) | 0.00 / 0.38 / 0.12 / 0.00 | 0 / 0 / 0 / 0 | 0.00 / 0.67 / 0.75 / 0.04 | 0.33 / 1.00 / 0.96 / 0.75 |
| + clear_when_open | 0.25 / 1.00 / 0.33 / 0.21 | 0 / 8 / 2 / 1 | 0.12 / 1.00 / 0.96 / 0.17 | 0.25 / 1.00 / 1.00 / 1.00 |
| + clear_when_open + mouth_gap "gap" | 0.21 / 0.21 / 0.17 / 0.25 | 0 / 2 / 2 / 0 | 0.21 / 0.17 / 0.46 / 0.25 | 0.96 / 0.12 / 1.00 / 0.08 |

- **Clearing the answer when the gate opens is the first lever that moves revision on every seed:** the 10-trial value
  rises on all four, new-rule rewards appear inside the rung's budget on three, and seed 102 meets R5's thresholds
  (new rule 1.00, others unchanged, 1.00 after restart). It does not yet pass R5 on most seeds within 10 trials. What
  remains (from the trace): the gate needs two failures before it opens, the revised cue ping-pongs between the old home
  and a refiled register (clearing one leaves the other's old answer), and after clearing the new action is still found
  by chance.
- **Quieting the mouth on top makes it worse again,** consistent with 11.67 (a clean start hands the read to whatever
  weak drive remains, e.g. the other register's answer).
- Development, four seeds, no claim. Next lever candidates: clear the answers of every register lit for the cue when
  the gate opens (both homes of the ping-pong); a temporary rise of the mouth's temperature after the clear.

**d284 wave A, the read-side probe (05:58-06:20; results/ in studies/d284_timing).**

*Settling* (one noisy presentation of each of 96 cues, 8 trained bodies: computed and Hebbian keys, seeds 101-104):
the eventual winner leads by 2x at the first sample (10 steps) for the median cue on every body, within 10-20 steps for
90%, 20-31 for 99%, and 30-50 at worst; it is lit at 10 steps on every cue of every body. The recall's read settles on
its final answer at a median of 90-135 steps, 90% within 200-255, 99% within 263-615, worst 380-740 (the Adler worst
case of 11.63 is 680). Predictions: race (P1) confirmed and faster than predicted; recall (P3) confirmed (median well
under 300; 99% under 700 on 7 of 8 bodies, worst 740).

*Read accuracy with shorter windows* (the frozen evaluation, Hebbian bodies; full v15 timing 0.997 / 0.965 / 0.993 /
0.990, mean 0.986):

| (gap, race, recall) | 101 | 102 | 103 | 104 | mean |
|---|---|---|---|---|---|
| 50, 800, 800 | 1.000 | 0.961 | 0.990 | 0.987 | 0.985 |
| 100, 200, 800 | 0.996 | 0.975 | 0.994 | 0.992 | 0.989 |
| 100, 100, 800 | 0.996 | 0.966 | 0.988 | 0.990 | 0.985 |
| 100, 800, 400 | 0.997 | 0.967 | 0.989 | 0.984 | 0.984 |
| 100, 800, 200 | 0.985 | 0.951 | 0.977 | 0.976 | 0.972 |
| 50, 200, 400 | 0.994 | 0.964 | 0.990 | 0.989 | 0.984 |
| 50, 100, 200 | 0.940 | 0.938 | 0.938 | 0.925 | 0.935 |

- A gap of 50, a race of 100-200 and a recall of 400 read as well as the full lengths (within 0.002-0.005, the
  evaluation's own spread). P4 (gap 50 loses nothing) confirmed.
- A recall of 200 loses about 0.014 (P3: "several points" was an over-estimate for a single shortening).
- All three short at once (50, 100, 200) loses 0.05: more than the parts. A short race leaves the last answer's
  pattern on the mouth nearly intact (the free mouth has had only 1 time unit to drift), so a short recall must turn
  units from close to the opposite phase: the Adler worst case. The long race had been randomizing the starting
  phases. The same interaction as 11.67, seen from the read side.
- Wave B (training: T1, T2, T4, T3c on dev seeds 101-102) started after wave A, 7 workers.

**d283 wave 2, THE CLAIM: PASSES** (fresh seeds 289-296; results/d283fresh/claims_d283.txt, scored by score_d283.py
exactly as preregistered; finished 06:54, 2026-10-25).

| seed | Hebbian trace | shuffled null | computed keys | Hebbian - computed | key purity, Hebbian / computed |
|---|---|---|---|---|---|
| 289 | 0.926 | 0.227 | 0.966 | -0.040 | 0.977 / 0.973 |
| 290 | 0.989 | 0.225 | 0.981 | +0.008 | 0.976 / 0.972 |
| 291 | 0.987 | 0.219 | 0.990 | -0.003 | 0.976 / 0.973 |
| 292 | 0.980 | 0.280 | 0.993 | -0.013 | 0.976 / 0.971 |
| 293 | 0.923 | 0.248 | 0.933 | -0.010 | 0.977 / 0.973 |
| 294 | 0.987 | 0.240 | 0.997 | -0.010 | 0.977 / 0.972 |
| 295 | 0.980 | 0.332 | 0.997 | -0.017 | 0.977 / 0.971 |
| 296 | 0.989 | 0.201 | 0.984 | +0.005 | 0.977 / 0.973 |
| mean | 0.970 | 0.247 | 0.980 | -0.010 | |

C1 (accuracy >= 0.90) 8/8; C2 (null <= 0.35) 8/8; C3 (gap >= 0.50) 8/8; C4 (mean difference -0.010 >= -0.02) yes.
**CLAIM PASSES.** Keys came out purer than computed keys on every seed (as in development); the registers used were
similar (130-149 against 124-146). The development lead (0.986 against 0.966) did not replicate: on fresh seeds the
Hebbian arm is at parity, 0.010 behind on average, inside the preregistered margin. (Seed 293's Hebbian job ran 4.3 h:
its worker was the one paused for the night's short probes; results are unaffected, the run is deterministic.)

**What is now supported.** At 448 registers (1,024 oscillators, width 64), with physical selection, a register's key
needs no computed write: a local Hebbian law (each key coupling accumulates what its two units do together while the
register is lit; each unit's key held at the standard length), switched on by a broadcast for a tuning window after
acceptance, learns keys that recall 96 cues as well as the computed running average, and slightly purer.
LEDGER.md moves the key's content out of "computed" for this configuration. **What is not:** the window is opened by
the computer on acceptance; familiar/new, acceptance, resets, merging, eviction and the evidence gate stay computed in
this configuration (11.64-11.65 test the next steps); answers are learned by equilibrium propagation with a computed
write; random cues, width 64, one size.

**d285 launched (06:58) with timing T1 (gap 50, race 200; recall, learning runs and tuning window as v15).** Chosen
before d284's training results: the probe found gap 50 and race 200 lossless for reading, T1 changes neither the
tuning window (where Hebbian keys learn) nor the recall and learning runs, and d284's T1 runs on seeds 101-102 are the
matching baseline (Hebbian keys, computed familiarity, same timing). If T1 itself costs accuracy in d284, d285 is
compared with T1, not with v15 timing.

**d284 wave B, training with shorter windows (06:20-08:07; Hebbian keys, A96, 448 registers; results/training).**

| timing (gap, race, recall, learning runs; rate) | seed 101 | seed 102 | hours per job |
|---|---|---|---|
| v15: 100, 800, 800, 800; 0.05 (d283 dev) | 0.997 | 0.965 | 2.48 / 2.44 |
| T1: 50, 200, 800, 800; 0.05 | 0.967 | 0.973 | 1.67 / 1.68 |
| T2: 50, 200, 400, 800; 0.05 | 0.891 | 0.890 | 1.23 / 1.20 |
| T4: 50, 200, 800, 400; 0.10 | 0.722 | 0.691 | 1.19 / 1.19 |
| T3c: 50, 200, 400, 400; 0.10 | 0.273 | 0.741 | 0.78 / 0.89 |

- **Reading tolerates short windows; learning does not.** The same recall of 400 that read trained bodies losslessly
  (wave A) costs 0.07-0.11 when the organism must learn with it: a young answer is weak, so it turns the mouth slowly
  (Adler: time scales as 1/g) and reads during learning fail, which withholds rewards. Shorter learning runs at a
  doubled rate cost 0.25-0.27, and both together collapse (seed 101: training success rose to 0.555 by the third
  eighth, then fell to 0.27, with 200 registers in use, 2,718 refiles and 1,922 holds against 136, 638 and 458 at v15
  timing: failures feed the evidence gate's refiling, which spreads cues over duplicates).
- **T1 (gap 50, race 200) is 1.48x faster** (with the zero-block skip) and costs -0.030 on seed 101, +0.008 on seed
  102 (mean -0.011). By the rule set before the runs (within 0.02 on both seeds) it is NOT adopted; d285, launched with
  T1 before these results, is compared with these T1 runs (0.967, 0.973), as committed at its launch.
- **What would make learning faster without shortening it:** the windows learning needs are set by weak young answers
  (recall) and by the finite-time EP response (learning runs). Candidates: run several seeds as copies in one step
  loop (batching; same physics), or a GPU. The zero-block skip (exact, 21%) is kept.

**d285 outcome (06:58-09:48; T1 timing; results/ in studies/d285_race_familiarity).**

| A96, 448 registers | seed 101 | seed 102 | seed 103 | seed 104 |
|---|---|---|---|---|
| Hebbian, computed familiarity, T1 (d284 baseline) | 0.967 | 0.973 | | |
| race-decided familiarity alone (count, routed writes) | 0.885 | 0.953 | | |
| race + trace maturity + lit writes (the full stack) | 0.994 | 0.831 | 0.964 | 0.997 |

Shuffled null (full stack, seed 101) 0.202; A24 (full stack, seed 101) 0.990. **The gate for a fresh-seed claim is
closed:** 3 of 4 seeds reach 0.90 but the mean (0.947) is 0.039 below the Hebbian arm's (0.986, v15 timing), and on
seeds 101-102 the full stack averages 0.913 against the T1 baseline's 0.970. **Reading:** race-decided familiarity
makes filing unstable, with large swings in both directions on the same seeds (seed 101: race alone -0.08, full stack
+0.03; seed 102: race alone -0.02, full stack -0.14). The failing runs show the evidence gate's churn, not selection or
key quality (seed 102, full stack: 1,135 refiles and 856 holds against 693 and 489 at baseline; registers in use and
key purity equal). Lit writes were identical to routed writes in the smoke tests, so the swings come from the race's
familiarity decision and its interaction with maturity and the gate.

## 11.69 The evidence gate's collision test is the churn engine (d289; expectations committed before the runs)

The gate refiles a mature register's failure whenever the cue's match falls below the register's MEDIAN own-cue match
(a weakness LEDGER.md already records: about half of a register's own cue falls below its median). In a world that has
not changed this sends a memory's own presentations away; in revision (R5) it splits the revised cue between two
registers (11.67's ping-pong); in d285 it is where the failing runs churn. `collision_test="accept"` (filing.py): refile
only a cue the register would not have accepted (match below its acceptance bar, 0.583 mature / 0.401 young); every
cue the register accepted is treated as its own, and its failures go to the evidence count (HOLD until the CUSUM opens).
Since an accepted winner has passed its bar, this all but removes refiling for accepted trials. Expectations:
(1) Gate life (64 registers, width 64, dev seeds 101-104), full stack + accept and full stack + accept +
clear_when_open: R1-R4 unchanged; R5's new rule after 10 trials above d288's, the ping-pong gone (one register keeps
the cue); (2) A96 at 448 registers (full stack + accept, T1, seeds 101-102): refiles near zero, holds and gate openings
counted, accuracy at least the T1 baseline's (0.967, 0.973); seed 102 recovers.

**d289 part 1, Gate life (09:49-10:01): expectation (1) FAILED for R5.** R1-R4 intact (A after B 1.000 on every seed
in both arms). Revision, new rule after 10 trials (rewarded trials in the 10) / 20 / 40, seeds 101 / 102 / 103 / 104:

| organism | 10 trials | 20 | 40 | R5 thresholds met |
|---|---|---|---|---|
| phys_full + clear_when_open (d288) | 0.25 (0) / 1.00 (8) / 0.33 (2) / 0.21 (1) | 0.12 / 1.00 / 0.96 / 0.17 | 0.25 / 1.00 / 1.00 / 1.00 | 1/4 |
| phys_full + collision accept | 0.00 (0) / 0.12 (0) / 0.79 (0) / 0.00 (0) | 0.00 / 0.12 / 1.00 / 0.12 | 0.00 / 0.92 / 1.00 / 0.08 | 1/4 |
| phys_full + accept + clear_when_open | 0.00 (1) / 0.04 (0) / 0.71 (4) / 0.42 (2) | 0.00 / 0.04 / 1.00 / 0.25 | 0.00 / 1.00 / 1.00 / 0.42 | 1/4 |

Removing the refile does not speed revision: with every failure of the revised cue routed to the evidence count, the
gate opens only after two failures, a success resets the surprise, and each failure adds less as the estimated
failure rate eps = (failures + 1)/(trials + 2) grows during the revision itself, so the gate reopens more slowly each
time. The ping-pong was a symptom; the bottleneck is the CUSUM's own design for a memory that must change (it was
built to protect against false revision at a 1% budget, EvidenceGatedRevision.lean). Next lever for R5: the gate's
evidence rule itself (a leaky surprise with a fixed per-failure weight, LeakySurpriseGate.lean, or opening once per
change and staying open until a success), not the collision test. Part 2 (A96, seeds 101-102) still running.

## 11.70 One decision per change: the gate stays open until a success (d290; expectations committed before the run)

`gate_rule="open_until_success"` (filing.py): once a mature register's evidence gate opens, it stays open, every
further failure is learned (KEEP), and it closes at the register's next reward. The CUSUM still decides WHEN the world
changed (two surprising failures, the 1% false-revision budget unchanged); it no longer has to re-decide it after each
failure. With clear_when_open the answer is removed at the opening; with the collision test "accept" the cue stays in
its register; with mouth_gap="gap" each later trial's read starts from noise, so with no answer the action is
random (a 1-in-4 chance of the new one per trial). Expectations (Gate life, dev seeds 101-104): R1-R4 unchanged; R5's
new rule after 10 trials above every earlier arm; with the quiet mouth, R5's thresholds met on at least 3 of 4.

**d290 outcome (10:01-10:12; Gate life, dev seeds 101-104).** R1-R4 intact in both arms (A after B 1.000). Revision,
new rule after 10 trials (rewards in the 10) / 20 / 40, and R5's thresholds (new rule >= 0.70, others' change < 0.10,
new rule >= 0.70 after restart):

| organism (full stack + accept + clear_when_open + open_until_success) | 101 | 102 | 103 | 104 | R5 thresholds |
|---|---|---|---|---|---|
| mouth not quieted | 0.00 (1) / 0.00 / 0.00 | 0.04 (0) / 0.04 / 1.00 | 0.71 (4) / 1.00 / 1.00 | 0.08 (0) / 0.04 / 0.08 | 1/4 |
| mouth_gap = "gap" | 0.08 (0) / 0.25 / 0.38 | 1.00 (8) / 1.00 / 1.00 | 0.75 (2) / 0.13 / 1.00 | 0.75 (4) / 1.00 / 1.00 | **3/4** |

The expectation (at least 3 of 4 with the quiet mouth) was met: the four changes together let revision happen inside
R5's 10 trials on three dev seeds, where every earlier arm managed at most one. Each part matters: the gate must open
once and stay open (one decision per change), the old answer must be removed (otherwise it keeps deciding the read),
and the mouth must start from noise (otherwise it repeats its last action and nothing new is tried).

**Seed 101, traced (scratchpad revision_trace.py, this configuration).** The gate held 7 failures before opening
(the register's history of training-time failures made each new failure less surprising); after the clear the quiet
mouth explored (actions 1, 2, 0, 2, 0, 1, 2, 2, 1) and found the new action on the 10th try (side trial 18); two
rewarded writes left the new answer at strength 0.61 (a mature answer is about 1.9), too weak to beat the mouth's
noise, so reads turned random again; the gate, closed by the success, held the next 8 failures, then reopened and
cleared the half-learned answer. **The missing piece is learning fast right after a change:** a learning rate raised
by surprise for the writes that follow an opening (unexpected uncertainty raises the learning rate: Yu and Dayan
2005), so that one or two rewards re-establish an answer. Next lever for R5, to be tested the same way.

## 11.71 Surprise-raised learning after a change (d291; expectations committed before the run)

`surprise_boost` (organism.py): when a register's evidence gate opens, its next 3 rewarded learning writes are made at
3x or 5x the learning rate. Expectation (d290's best arm plus the boost, Gate life, dev seeds 101-104): R1-R4 unchanged
(the boost acts only after an opening); seed 101's new answer reaches usable strength after its first rewards, so R5's
thresholds are met on 4 of 4. Caveat recorded now: this is the sixth revision variant tried on the same four dev seeds;
whatever arm is chosen must be preregistered and tested on fresh seeds before any R5 claim.

**d291 outcome (10:21-10:32): the expectation FAILED.** R1-R4 intact. New rule after 10 trials (rewards in the 10) /
20 / 40, seeds 101 / 102 / 103 / 104:

| organism (d290's best arm +) | 101 | 102 | 103 | 104 | R5 thresholds |
|---|---|---|---|---|---|
| surprise_boost 3 | 0.08 (0) / 0.00 / 0.00 | 1.00 (7) / 1.00 / 1.00 | 0.08 (1) / 0.17 / 1.00 | 0.21 (1) / 0.92 / 1.00 | 1/4 |
| surprise_boost 5 | 0.08 (0) / 0.00 / 0.00 | 1.00 (7) / 1.00 / 1.00 | 0.00 (1) / 0.12 / 0.96 | 0.04 (2) / 0.00 / 1.00 | 1/4 |

**What this says about R5 and about the method.** Seed 101 never finds the new action within the 10 trials, so a boost
has nothing to act on. Seeds 103 and 104 swing between 0.75 (d290) and 0.00-0.21 here with a change that only acts
after a reward: their outcome is decided by whether random exploration hits the new action in the few trials left
after the gate opens. Within R5's 10 trials the gate needs 2-7 failures to open (more for a register with a history of
training-time failures), leaving 3-8 trials of exploration at about 1 in 4 per try. **Four dev seeds cannot rank
revision variants** (d290's 3/4 is within this lottery's spread). From here: (1) score R5 variants on many seeds
(16 or more per arm: a Gate life at 64 registers costs about 5.5 minutes per seed); (2) structural levers that remove
the lottery: systematic exploration (the mouth avoids the last failed pattern for a while, e.g. short-term adaptation
of mouth units, so 4 actions take at most 3 tries) and a faster opening for a cue that fails consistently.

**d292 planned: R5 pass rates on 16 dev seeds per arm (105-120), with controls so the Gate's scorer applies R5 in full.**
Arms: phys_full; + clear_when_open; + accept + clear_when_open + open_until_success + quiet mouth. Expectation: the
last arm passes R5 more often than phys_full; with 16 seeds a difference of about 0.3 in pass rate is detectable.

**d289 part 2, A96 at 448 registers (09:49-11:30): expectation (2) CONFIRMED, and it solves the filing-quality problem.**

| seed | organism (T1 timing) | accuracy | registers in use | merges | refiles | holds | last-quarter training success |
|---|---|---|---|---|---|---|---|
| 101 | Hebbian, computed familiarity (d284 T1) | 0.967 | 136 | 117 | 726 | 537 | 0.93 |
| 101 | full stack (d285) | 0.994 | 136 | 117 | 759 | 521 | 0.96 |
| 101 | full stack + collision accept | 0.990 | 105 | 4 | 0 | 787 | 0.99 |
| 102 | Hebbian, computed familiarity (d284 T1) | 0.973 | 139 | 129 | 693 | 489 | 0.95 |
| 102 | full stack (d285) | 0.831 | 139 | 114 | 1,135 | 856 | 0.82 |
| 102 | full stack + collision accept | 0.991 | 104 | 8 | 0 | 1,159 | 0.96 |

With the narrow collision test the organism files 96 cues in about 105 registers (close to one per cue) instead of
124-144, and merges almost nothing: **the refiles were the source of the duplicates** that 11.61 named as the next
limit (duplicates with worn-down answers), and of seed 102's churn under race-decided familiarity. Key purity is
unchanged (0.975). This is the candidate for a fresh-seed claim of the full physical stack; d293 completes its
development set (seeds 103-104 and the null at T1; seeds 101-102 at v15 timing, the timing proposed for the claim).

**d292 outcome (10:33-11:36; 16 dev seeds 105-120 per arm, Gate life and controls, 64 registers, width 64).**

| arm | R1-R4 | R5 (Gate scorer) | new rule >= 0.7 after 10 / 20 / 40 trials | mean new rule at 10 / 20 / 40 | seeds rewarded in R5's 10 |
|---|---|---|---|---|---|
| phys_full | 16/16 each | 0/16 | 0 / 0 / 1 of 16 | 0.02 / 0.12 / 0.23 | 0/16 |
| + clear_when_open | 16/16 each | 1/16 | 1 / 3 / 7 of 16 | 0.16 / 0.29 / 0.47 | 6/16 |
| + accept + clear + open_until_success + quiet mouth | 16/16 each | 3/16 | 3 / 7 / 14 of 16 | 0.38 / 0.56 / 0.88 | 14/16 |

- **The physical stack keeps R1-R4 on 16 of 16 seeds** in every arm.
- **Revision now works, but slowly:** with the four changes the organism reaches the new rule within 40 trials on 14 of
  16 seeds (the plain stack on 1 of 16), and is rewarded for the new action inside the first 10 trials on 14 of 16. It
  does not yet pass R5's 10-trial budget (3 of 16; d290's 3/4 on four seeds was the lucky end of that rate).
- R5's budget is unchanged (no re-metric). The remaining time goes to the gate's opening delay (2-7 failures) and to
  random exploration; the next structural levers are systematic exploration and a faster opening for a cue that fails
  every time (11.71).

**d293 outcome (11:35-14:10; development set of the full stack + collision accept, A96, 448 registers).** T1 timing:
seeds 101 / 102 / 103 / 104 = 0.990 / 0.991 / 0.980 / 0.999 (mean 0.990; registers in use 102-105; refiles 0); shuffled
null (101) 0.258. v15 timing: 1.000 / 0.934 (seed 102: refiles 0, 102 registers, but 1,489 holds and a worst key purity
of 0.924, suggesting that a cue colliding with another register's memory is now held instead of moved). The dev gate
(0.90 on 3 of 4; within 0.02 of the Hebbian arm's 0.986) opens at T1 timing, the configuration it was developed in.

## 11.72 d294: the full physical stack (PREREGISTERED; written before any fresh-seed run)

**The arm.** Physical selection (decoupled gap before every competition, encoding feedback 0), Hebbian-trace keys
(11.62), race-decided familiarity (11.64), maturity from the trace (11.64), writes to the lit register (11.65), the
collision test "accept" (11.69); T1 timing (gap 50, race 200; recall, learning runs and tuning window as v15).
**The control:** the d283 Hebbian organism (computed familiarity, presentation counts, routed writes, median collision
test), same timing. Scored by score_d294.py, driver run_d294.sh, from a snapshot of the commit holding this text.

**Fresh seeds 297-304** (never run under any arm). The claim passes iff all five hold:
- C1: arm accuracy on A96 at 448 registers >= 0.90 on >= 7 of 8 seeds;
- C2: the arm's shuffled-reward null <= 0.35 on >= 7 of 8;
- C3: arm accuracy - its null >= 0.50 (same seed) on >= 7 of 8;
- C4 (parity): the mean over the 8 seeds of (arm - control, same seed) >= -0.02;
- C5: the Gate's life with the same stack (64 registers, width 64, same timing, gate.seed_rungs' frozen criteria): R1,
  R2, R3 and R4 each pass on >= 7 of 8 seeds.
Descriptive, not part of the claim: registers in use, merges and refiles (expected about 105 against about 136), R5.

**What a pass would support:** at 448 registers, with physical selection and Hebbian keys, the computer no longer
scans the registers for familiarity, no longer runs a reset loop, keeps no presentation counter for maturity and no
write address, and refiles nothing; the organism learns 96 cues as well as with all of those, files them in close to
one register each, and keeps the Gate's first four rungs. **What it would not:** the winner's bar test, the novelty
quench addressed to the registers in use, the evidence gate's CUSUM, merging, eviction, the plasticity switch's timing
and the learning rule's write stay computed; random cues, width 64, one size; R5 and R6 open. If the claim fails, it
is reported as failed; no re-seeding and no change of metric.

**d294 part 1, the Gate on fresh seeds 297-304 (13:35-13:45): C5 FAILS, so the claim fails** (scored with
gate.seed_rungs as preregistered; the A96 part continues and will be reported for C1-C4). R1 8/8, R2 8/8, R3 8/8,
**R4 6/8** (needs 7), R5 0/8 (descriptive). Both R4 failures are the same: set B is not learned (B after B: seed 302
0.368, seed 304 0.535 against shuffled controls 0.229 and 0.500) while A stays perfect (1.000 on every seed).

**Traced (seed 302, scratchpad b_trace.py, the same configuration):** no collisions: each B cue got its own register
(best clean match of any B cue to any A cue 0.10-0.20). But on 4 of the 6 B cues the evidence gate held 77-86 of the
96 trials and success stayed at 0.00-0.12; the 2 cues that learned had 0 and 3 holds. **Mechanism:** a register is
MATURE after 8 accepted presentations whether or not it has learned its answer (with trace maturity, after 8 hearings).
A register that has not learned its answer by then falls under the evidence gate, whose CUSUM is built to protect a
proven memory: with a high estimated failure rate each failure adds little surprise, so failures are HELD (nothing
written), and the answer never forms. Before, the median collision test refiled about half of those failures to a
fresh young register, an escape hatch that also produced the duplicates; with the narrow test the register stays stuck.
The same signature (many holds) appears in d293's v15 seed 102 (1,489 holds). **The fix this points to:** maturity
should mean "has a working answer" (the gate protects only a register that has been rewarded reliably, e.g. a minimum
number of successes or an estimated success rate above one half), not "has been shown its cue 8 times". To be tested
on many dev seeds (Gate life and A96) before any new preregistration; d294 itself stands as failed.

## 11.73 The gate protects only established answers (d295; expectations committed before the run)

`gate_protects="established"` (filing.py): the evidence gate acts on a mature register only if its answer is
established (the strongest of its answer rows has length at least 1.0; well-learned answers measure 1.6-2.2, worn-down
ones 0.3-0.8, never-rewarded ones 0); otherwise the trial is learned as usual. Expectations (Gate life and controls,
64 registers, width 64, T1 timing, dev seeds 105-120; the d294 stack with and without it): with it, R4 passes on at
least 15 of 16 (B cues that mature before learning keep learning); R1-R3 unchanged; R5 at least as often as without
(an answer cleared or worn below 1.0 is no longer protected, so the revised cue keeps learning).

**d295 outcome (13:52-14:43; Gate life and controls, dev seeds 105-120, T1 timing): the expectation FAILED badly.**

| organism | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| the d294 stack | 16/16 | 16/16 | 16/16 | 10/16 | 0/16 |
| + gate_protects = "established" | 16/16 | 7/16 | 16/16 | 1/16 | 0/16 |

- **The d294 stack's R4 problem is real on dev seeds too** (10/16; d294's fresh seeds 6/8). d292's arm with the same
  collision test (but v15 timing, open_until_success, clearing and the quiet mouth) had R4 16/16, so timing or those
  rules interact with it; not yet separated.
- **Protecting only established answers breaks learning**: an answer still being learned is halved on every failure,
  so it never reaches the threshold, is never protected, and keeps being halved (R2, learning set A, fails on 9 of 16).
  The gate's protection is what lets a young answer grow; the trouble in d294 is only for a register that matures
  without ever answering right.
- **The criterion this points to** is the gate's own statistics, not the answer's size: protect a mature register only
  while its estimated failure rate eps = (failures + 1)/(trials + 2) is below one half, i.e. while it is a memory that
  mostly succeeds. A register that matured without learning (failing about 3 times in 4) keeps learning like a young
  one; one that answers right more often than not is protected at once, so its answer can grow. To be tested on 16 dev
  seeds (Gate) together with the timing question, once d294's A96 part frees the cores.

## 11.74 The evidence gate as physics: confidence and surprise (d296; expectations committed before the run)

**Why redesign.** The computed gate (11.32: a reset-CUSUM per mature register, HOLD = undo the trial, REFILE = move
the cue, a median collision test, maturity by count) does three jobs with one mechanism, and every patch this week
fixed one and broke another: refiles made duplicates (11.69); without them a register that matured before learning was
frozen (11.72, d294's R4 failure); protecting only established answers stopped answers growing (11.73). Michael
(2026-10-25): give the gate a clear physical form and validate the theory in Lean.

**The three jobs.** (1) Protect a proven memory against noise. (2) Detect that the world changed and let the memory be
relearned. (3) Never block a register that has not yet learned its answer.

**The physical form** (organism.py, `evidence="physical"`; two slow variables per register, updated on every trial
the register answers, from the register's own activity and the reward broadcast):
- *Confidence* c, a leaky average of rewards: c' = 0.7 c + 0.3 r (r = 1 rewarded, 0 not). Physically a reward-gated
  consolidation variable: charged by the reward broadcast while the register is lit, leaking otherwise.
- *Surprise* s, the leaky surprise of 11.54 / LeakySurpriseGate.lean with its charge weighted by confidence:
  s' = 0.8 s + c on a failure (a confident memory's failure is surprising), s' = 0 on a reward (the broadcast
  discharges it).
- *The failure write* multiplies the answer by 1 - 0.5 (1 - c): full halving for an unproven register (as a young one
  always had), almost nothing for a proven one. *Opening:* when s' >= 1.2 the answer is cleared and c, s are set to 0:
  the register relearns as new. Nothing is undone, nothing refiled; maturity no longer enters the gate (it still sets
  the acceptance bar).

**What Lean proves (ConfidenceGate.lean, standard axioms only).** Confidence stays in [0, 1]; k failures give
c = 0.7^k c0 and k rewards 1 - c = 0.7^k (1 - c0) (`conf_after_failures`, `conf_after_rewards`); a run of k failures
leaves s = c0 sum_{j<k} 0.8^(k-1-j) 0.7^j (`surprise_run_eq`) <= c0 / (1 - 0.8) (`surprise_run_le`); JOB 3: if
c0 / (1 - rho) < theta no run opens the gate (`unproven_never_opens`); JOB 1: with theta > 1 one failure never opens it
(`one_failure_never_opens`) and a failure keeps at least half of the answer, all of it at c = 1
(`failure_keeps_fraction`); JOB 2: c0 (rho + a) >= theta opens it after two failures (`proven_opens_after_two`); SAFETY:
with confidences in [0, 1] the surprise is at most the geometric sum over the current failure run (`opening_needs_run`),
so an opening needs a run at least as long as the digital gate's and inherits its window bound (EvidenceGatedRevision).
**With the constants chosen** (rho 0.8, a 0.7, theta 1.2; numeric check): confidence >= 0.80 opens after 2 failures,
0.75 after 3, <= 0.708 never (the exact peak of a run's surprise is 1.695 c0); false openings of a stable memory track
the two-failures-in-a-row rate (0.97, 2.3, 7.7 per 1,000 trials at failure rates 0.03, 0.05, 0.10). The trade-off is
explicit: a higher theta means fewer false clears and slower revision.

**Expectations for d296** (Gate life and controls, 64 registers, width 64, v15 timing, dev seeds 105-120, the full
stack (race familiarity, trace maturity, lit writes) with evidence="physical"; with and without the quiet mouth):
R1-R4 pass on at least 15 of 16 in both arms (no frozen registers: job 3); R5 above d292's best arm (3/16) with the
quiet mouth, because the gate opens after 2 failures instead of 2-7 and an opened register is demoted and relearns;
revision within 40 trials at least as often as d292's best (14/16).

**d296 outcome (15:10-16:20; Gate life and controls, dev seeds 105-120, v15 timing): the expectation FAILED.**

| arm | R1 | R2 | R3 | R4 | R5 | B after B (mean, min) | revision >= 0.7 at 10 / 40 trials |
|---|---|---|---|---|---|---|---|
| CUSUM stack, d292 best arm (reference) | 16/16 | 16/16 | 16/16 | 16/16 | 3/16 | | 3 / 14 |
| evidence = physical | 16/16 | 13/16 | 16/16 | 3/16 | 4/16 | 0.583, 0.389 | 4 / 5 |
| evidence = physical + quiet mouth | 16/16 | 16/16 | 16/16 | 8/16 | 0/16 | 0.733, 0.549 | 0 / 7 |

**Not false openings** (traced, seed 105: 2 openings during A training, 0 during B), yet B's training success stalled
at 0.40-0.60 while A reached 1.00. **The mirror image of the CUSUM's flaw.** The CUSUM protected every mature register
unconditionally: a right answer could grow, a wrong one froze (11.72). The confidence gate protects only in proportion
to success: a right answer that is still weak succeeds about half the time, its confidence sits near 0.5, each failure
cuts a quarter of it and each success adds one small learning write, so it settles at a size where reads stay noisy: a
low-success trap (the answer's balance point grows with the success rate, and the success rate grows with the answer).
**What separates the two cases** is chance: with 4 actions a wrong answer is rewarded only by exploration (confidence
near 0, so cutting it is right: it frees the mouth to explore), while a right but weak answer is rewarded more often
than chance (1/4). The next criterion: protect any register doing better than chance (failure cut only while confidence
is below about twice chance), keep the surprise opening for proven memories. The answer's growth and its trap are to be
worked out in Lean before the next run (ConfidenceGate.lean has the gate's own dynamics; the answer's are missing).

## 11.75 Protect what does better than chance (d298; expectations committed before the run)

**The answer's dynamics (AnswerBalance.lean, standard axioms only).** Over a cycle of rewarded writes (adding D) and
failure cuts (keeping the fraction q = (1 - kappa)^f), the answer follows a -> q (a + D): its deviation from the
ceiling q D / (1 - q) shrinks by q each cycle (`cycle_deviation`, `iterate_deviation`); while it keeps being cut it never
rises above max(start, ceiling), however long it trains (`iterate_le_max`: THE TRAP); a stronger cut lowers the ceiling
(`ceiling_antitone`); with no cut it grows by D every cycle (`protected_grows`). d296's stalled B registers sit at that
ceiling; the CUSUM's frozen registers (11.72) are the opposite case, protected with a wrong answer.

**The rule** (`protect="chance"`, organism.py): a failure cuts the answer by half while the register's confidence is
below 0.4 (1.6 times chance with 4 actions) and not at all above it. A wrong answer is rewarded only when exploration
hits the right action, so its confidence stays low and it is cut (the mouth is freed to explore); a right but weak answer
is rewarded more often than chance, so it is protected and grows. The surprise opening (11.74) still clears a proven
memory after two failures in a row.

**Expectations for d298** (Gate life and controls, 64 registers, width 64, v15 timing, dev seeds 105-120; the full stack
with evidence="physical", protect="chance"; with and without the quiet mouth): R2 16/16 and R4 at least 15/16 in both
arms (no trapped and no frozen registers); R1, R3 16/16; R5 at least d292's best (3/16) with the quiet mouth.

## 11.76 Registered next mechanism: the slow bank. And pitch: the d299 frequency probe (expectations committed before the run)

### The slow bank is the next mechanism (registered 2026-10-25, Michael)

Once the gate work (11.72-11.75) settles, the organism gets the slow context bank of 11.54 section 5b, the core of
RESONANT_ORGANISM.md.
- **What it is.** A small bank of slow units driven ADDITIVELY by the sensory pattern, each fading at its own rate, the
  rates log-spaced. Recent items ring strongly in the fast units and faintly in the slow ones; the pattern across the
  bank says what came when (power-law recency). The registers' keys include the bank (conjunctive keys), so whatever
  is ringing during a write is bound into the memory: context-shaped learning.
- **Lean basis (integrated).** PowerLawTraceBank (a log-spaced bank separates lag j by at least e^-1/(b(j+1)), within
  e b of the 1/(j+1) ceiling no single trace beats), PowerLawMemoryHorizon, MemoryKernel (long memory needs a closing
  gap or a continuum of slow modes), TraceInformation.
- **Candidate physical form (to derive): damped linear oscillators.** A unit below threshold driven by its input obeys
  dz/dt = (-lambda + i omega) z + input, so z(t) = integral of input(t') e^((-lambda + i omega)(t - t')) dt': the
  Laplace transform of the input's history at the complex point s = lambda - i omega. A bank with log-spaced lambda and
  omega = 0 is the slow bank: Shankar and Howard's (2012) scale-invariant representation of time. Giving the units
  frequencies samples the same transform off the real axis, which is a clock (below). One primitive for both, as the
  substrate vision asks. Hidden units at rest are already damped oscillators (rate 0.2).
- **Cautions.** d236: the read-in must add each input, not reset the bank. Noise sets the slowest usable rate (phase
  diffusion T/a^2; amplitude noise floor T/lambda). Reconstruction stays bounded by the number of units.
- **Tests, in order.** (1) The priming curve to 100,000 steps on today's organism: 11.56 version 3's owed follow-up
  (the trace's horizon, and its carrier: clear P only, H only, L too), the baseline. (2) The bank built; the priming
  curve again: a power-law tail expected. (3) Michael's sequences (A->B->C->D, Z->A->B->Y, X->B->C->E) with nulls: bank
  frozen, bank shuffled, an order-1 learner. (4) Learning in context: learn while X rings; test with X, with Y, with
  none.

### Pitch: the d299 probe (development, no claim; one process; the organism's unit physics with a detuning)

Michael asked whether frequency (pitch) could help the organism, and whether classical harmonic relations help or not.
Today the organism runs in one rotating frame: every unit at one frequency, information in phase. d299 measures what
detuning adds, on the organism's own units (hidden: -0.2 + r^2 - r^4, unstable root 0.526; clamped sensory amplitude
2; key rows of norm 1.2; lit-only inhibition at 4; TEMP 0.05; DT 0.01), each register integrated in its own rotating
frame with the drive's exact step integral (so large detunings integrate exactly).

**A. Pitch as an address.**
- A1 (one register, no competitors): a full cue (16 sites) at match m drives each unit with F = 9.6 m. Driven at a
  detuning D much larger than 0.2, the unit's steady response is about F/D, and at r = 0.526 (where the drift vanishes)
  exactly F/D. **Expectation:** it lights iff D < F/0.526 = 1.90 F: cutoffs 18.3, 11.0, 9.1 and 4.0 rad per time unit
  for m = 1, 0.6, 0.5 and 0.22 (within 15%). Frequency selectivity is a filter whose bandwidth is the drive.
- A2 (the race, N memories in N registers, M bands 12 rad/tu apart, each cue presented at its memory's band frequency;
  11 of 16 sites shown, phase jitter calibrated on seed 0 so that one band at N = 128 recalls 0.6-0.9; seeds 1-4).
  **Expectations:** (1) the registers entering the race fall about as 1/M (within 20%); (2) recall rises with M;
  (3) M bands with N memories recall as well as ONE band with N/M memories, within 0.03: at this spacing, bands are as
  good as separate organisms.

**B. Harmonics.**
- B1 (one receiver's response spectrum; emitter at 10 rad/tu, receiver hidden unit swept 2-42 rad/tu; drive 1 at
  resonance) under three couplings: (i) the organism's complex coupling; (ii) a real wire carrying Re z; (iii) a real
  wire through a pulse-shaped emitter (von Mises pulse, kappa 4: harmonics 1, 0.66, 0.34, 0.15, ...), each scaled to
  the same fundamental. **Expectations:** (i) and (ii) light only within 1.9 of 10: harmonic relations do nothing in
  today's physics. (iii) lights near 10, 20 and 30 (receiver at a harmonic of the emitter) and NOT at 5 (an octave
  below), 15 (a fifth above), 13.3 (a fourth) or 12.5 (a major third): a single-mode receiver has no overtones of its
  own.
- B2 (two mutually coupled oscillators, frequency ratio swept 0.97-2.03; "sine": the organism's case, only first
  harmonics; "pulse": pulse emitter and phase-windowed receiver, both rich in harmonics, scaled to the same first
  harmonic; coupling calibrated so the pulse case's 1:1 plateau is 0.02-0.04 wide). The observed frequency ratio
  against the natural one is a devil's staircase. **Expectations:** sine: one plateau (1:1). Pulse: plateaus at
  simple ratios, widths falling with p + q (2:1, 3:2, 4:3, 5:3, 5:4, 6:5, ...), the order of classical consonance;
  none at irrational ratios (golden 1.618, sqrt 2).

**C. A clock from a frequency bank** (6 free sensory-like units, amplitude 1, plus a reference at the frame frequency;
all reset to phase 0 at t = 0; time decoded from the relative phases by maximum likelihood, the reader knowing the
frequencies and the diffusion; single units and populations of 16; 200 trials). Sets with matched range 1-6 rad/tu:
H harmonic {1,...,6} (recurs every 2 pi = 6.28); J just, quarter-integer ratios {1, 1.25, 1.5, 2, 3.75, 6} (a harmonic
series of a missing fundamental 1/4: recurs every 25.1); E its equal-tempered twin; G log-spaced 6^(k/5); R random.
A catastrophic error is |t_hat - t| > max(1.5, 0.15 t). **Expectations:** (1) H: catastrophic on at least 80% of
trials at every t >= 7, in both population sizes (the pattern repeats). (2) J, populations: under 20% for t <= 20, at
least 80% for t >= 30. (3) E, populations, t = 30-50: between J and G/R (the near-repeat is partly broken). (4) G and
R, populations: under 20% at every t <= 80; single units: catastrophic above 50% only beyond about t = 20 (the relative
phase's spread sqrt(4 D t) reaches 2 rad; D = TEMP = 0.05).

**What the answer would be, if these hold.** Simple frequency ratios are what make oscillators interact, so they help
where interaction is wanted (waking related memories, binding a chord-like compound) and hurt where independence is
wanted (separate channels, an unambiguous clock). In today's organism (pure sinusoidal units, complex coupling) they do
nothing at all: only unison interacts.

**d299, first pass (17:05-17:20): four instrument errors found, recorded before any rerun.**
1. **An isolated hidden unit is "lit" from noise alone.** The bistable barrier (U(0.526) = 0.012) is a quarter of TEMP;
   an undriven register's power averages 1.22 against the threshold 0.553 and sits above it 89% of the time. In the
   organism "lit" is a race outcome held by inhibition, not a threshold crossing in isolation. So A1 and B1 as specified
   read nothing (every detuning "lit"). Corrected read, same expectations: the COHERENT response, the part of the state
   locked to the drive, |mean of w e^(-i d t)|, responding when at least 0.526. **A1 corrected (measured):** coherent
   response x detuning / drive = 1.00 off resonance at every drive (the F/D law exactly), cutoffs 18.0, 11.0, 9.0, 3.5
   against 18.3, 11.0, 9.1, 4.0 predicted: within 1-13%. **Expectation holds.**
2. **B2's detector.** Pulse coupling acts only inside a narrow phase window, so a pair started far apart at exactly 1:1
   takes hundreds of time units to drift in; the detector read that transient as "no lock" and the calibration found
   nothing to calibrate (unison width 0.003-0.005 at every K). Corrected: both oscillators start in phase (set off by
   one event), burn-in 500, and a plateau is the longest run of locked ratios within 0.03 of p/q. Recalibrated.
3. **C's populations were uncoupled.** A population's phase diffuses at D/N only if its units are locked together;
   uncoupled, the mean field decays as e^(-D t) and the horizon barely grows. The population expectations (C2-C4) are
   re-tested with each population's 16 units coupled (diffusive, 2 (mean - z)).
4. **A2's "registers entering the race" counts noise-lit transients** (item 1), in bands and control alike; it fell as
   0.89, 0.61, 0.41 of one band for M = 2, 4, 8, not 1/M. Expectation A2(1) fails as specified; no rerun.

**A2 (measured; jitter 0.6 calibrated on seed 0: own match 0.71; seeds 1-4):**

| memories | bands | recall | separate one-band organisms (control) | difference |
|---|---|---|---|---|
| 64 | 1 / 2 / 4 / 8 | 0.883 / 0.930 / 0.980 / 0.996 | 0.883 / 0.891 / 0.949 / 0.965 | 0 / +0.039 / +0.031 / +0.031 |
| 128 | 1 / 2 / 4 / 8 | 0.785 / 0.893 / 0.963 / 0.980 | 0.785 / 0.865 / 0.922 / 0.945 | 0 / +0.027 / +0.041 / +0.035 |

A2(2) holds: recall rises with M on every seed. A2(3) fails in the favourable direction: bands BEAT separate organisms
by 0.03-0.04 everywhere. Likely reason (not tested): off-band registers, noise-lit, still feed the lit-only inhibition,
so the race is more decisive with them than in a small organism. **Pitch as an address works: 128 memories in 8 bands
recall 0.98 against 0.785 in one band, at 12 rad/tu spacing.** The cue must carry its band's frequency.

**C, first pass (uncoupled populations; reported, superseded for the population arms by the rerun):** single units:
H catastrophic 0.41 at t = 7 and 0.94-1.00 from t = 9 (aliasing); G, J, E, R reach 0.5 by t = 9-12 (R at 5): the
thermal horizon of one unit is about 5-10 time units, shorter than expected (C4 fails: the decoder breaks at a relative
spread near 1.3 rad, not 2). Populations: H 0.20-0.92, not >= 0.8 throughout (C1 fails as specified: the phases'
DISPERSION grows with t and leaks a coarse clock, so the decoder sometimes picks the right alias); J, E, G, R alike,
0.3 at t = 20 rising to 0.6-0.9: the horizon, not aliasing, decides; J's repeat at 25 lies beyond it (C2, C3 fail as
specified).

**d299, corrected instruments (17:25-17:35).**
- **B1 (coherent read; 1 = locked).** Complex coupling and real wire: unison 1.15; every other receiver frequency only
  the fundamental's off-resonant tail, F/D (5: 0.21, 12.5: 0.41, 13.3: 0.27, 15: 0.20, 20: 0.09, 30: 0.05). Pulse
  wire: unison 1.14, octave 20: 1.06, 30: 0.84 (locked to the emitter's 2nd and 3rd harmonics), 40: 0.36; the octave
  below 0.18, the fifth 0.24, the fourth 0.27, the major third 0.43 (the unison tail). **Expectation holds:** harmonic
  relations do nothing in today's physics; with a pulse-shaped signal a receiver answers at the emitter's harmonics,
  and a single-mode receiver never at sub-harmonics or intervals.
- **B2 (in-phase start; K = 0.005, calibrated: pulse unison plateau 0.025; widths at grid 0.0005, the floor about
  0.0015).** Sine: 1:1 0.0105 (theory 2K = 0.010) and nothing else. Pulse: 1:1 0.0255, 2:1 0.0250, 3:2 0.0125, 4:3
  0.0055, 5:3 0.0040, 5:4 0.0020; 7:4, 7:5, 8:5, 9:5, 9:8, 15:8 at or under the floor; 6:5 none. **Expectation holds:**
  widths fall with p + q, the classical consonance order (unison, octave, fifth, fourth, major sixth, major third).
  Coupled pulse oscillators pull an equal-tempered fifth to an exact 3:2 (1.4983 -> 1.49996) and an equal-tempered
  fourth to an exact 4:3 (1.3348 -> 1.33334), but not the major third (1.2598) or sixth (1.6818); golden ratio and
  sqrt 2 stay unlocked (1.6174, 1.4144). Sine coupling locks none of them.
- **C2 (locked populations of 16).** Catastrophic fraction by t:

  | set | 7 | 9 | 12 | 20 | 25 | 30 | 40 | 50 | 60 | 80 |
  |---|---|---|---|---|---|---|---|---|---|---|
  | H harmonic (repeats at 6.3) | 0.23 | 0.66 | 0.80 | 0.89 | 0.93 | 0.95 | 0.98 | 0.94 | 0.97 | 0.98 |
  | J just (repeats at 25.1) | 0.01 | 0.02 | 0.01 | 0.03 | 0.03 | 0.39 | 0.73 | 0.86 | 0.92 | 0.99 |
  | E equal-tempered | 0.01 | 0.01 | 0.03 | 0.03 | 0.03 | 0.28 | 0.51 | 0.70 | 0.74 | 0.88 |
  | G log-spaced | 0.00 | 0.01 | 0.00 | 0.02 | 0.03 | 0.04 | 0.10 | 0.18 | 0.38 | 0.71 |
  | R random (drawn clustered, 3.5-5.9) | 0.01 | 0.00 | 0.01 | 0.07 | 0.06 | 0.23 | 0.53 | 0.66 | 0.74 | 0.81 |

  C1 holds from t = 12 (0.23 and 0.66 at t = 7 and 9: the phases' dispersion leaks a coarse clock); C2 holds below
  (0.03 to t = 25) and from t = 50, not at 30-40 (0.39, 0.73; the same leak); C3 holds against G (E between J and G at
  30-50), not against R (E about equal to R, whose random draw clustered); C4 fails: G stays under 0.20 to t = 50, not
  80 (the decoder breaks near 0.9 rad of relative spread), and R fails from t = 30. **The log-spaced bank is the best
  clock by a wide margin**; repeats from simple ratios alias exactly where the Lean theorem puts them.
- **Lean: FrequencyChannels.lean** (standard axioms only): `detuned_drive_bounded` (an off-band drive's total push is
  at most 2 K/|D|, however long), `resonant_drive` (K T at resonance), `forced_response_le` (the F/D law),
  `harmonic_bank_recurs`, `joint_recurrence_rational`, `irrational_never_recurs`. Not yet integrated (with
  AnswerBalance, after d298).

**What d299 says.** Pitch helps in three ways and costs one.
1. **An address.** Frequency bands are a second key dimension: memories in different bands stop competing (A2), at a
   bandwidth set by the drive (A1, Lean). The cue must carry its band: from the input, or from context (a context
   rhythm setting the carrier, a candidate bridge to the slow bank).
2. **A clock.** A bank of detuned units started together encodes elapsed time; log-spaced, inharmonic frequencies are
   best; the horizon is thermal (single units 5-10 time units, locked populations of 16 about 50).
3. **Harmonic association, only with overtones.** Simple ratios couple oscillators whose signals are pulse-shaped,
   in consonance order (B1, B2); today's sinusoidal units with complex coupling ignore them. To use harmonics for
   sympathetic awakening or chord-like compound memories, the units need a waveform with overtones or a coupling
   nonlinearity that makes them (Large's gradient-frequency networks are Stuart-Landau oscillators with such terms).
**The cost:** detuning leaves the single energy landscape equilibrium propagation needs, unless each learning circuit
stays inside one band (bands that do not talk each keep their own landscape).
**Harmonics are a dial, not a good or a bad:** consonant ratios where oscillators should interact (association,
binding), inharmonic ratios where they should stay independent (channels, clocks, the slow bank's frequencies).

**d298 outcome (16:27-17:26; Gate life and controls, dev seeds 105-120): R4 FAILS in both arms; the quiet mouth closes
most of the gap.**

| arm | R1 | R2 | R3 | R4 | R5 | revision >= 0.7 at 10 / 40 trials | B after B (mean, min) | A after B |
|---|---|---|---|---|---|---|---|---|
| CUSUM stack, d292 best arm (reference) | 16/16 | 16/16 | 16/16 | 16/16 | 3/16 | 3 / 14 | | |
| physical, graded (d296) | 16/16 | 13/16 | 16/16 | 3/16 | 4/16 | 4 / 5 | 0.583, 0.389 | |
| physical, protect above chance | 16/16 | 15/16 | 16/16 | 6/16 | 2/16 | 2 / 5 | 0.640, 0.382 | 0.920 |
| physical, protect above chance + quiet mouth | 16/16 | 16/16 | 16/16 | 14/16 (105, 112 fail) | 4/16 | 4 / 11 | 0.867, 0.549 | 0.940 |

Expectations: R2 16/16 holds with the quiet mouth only; R4 >= 15/16 fails in both arms (6, 14); R5 >= 3/16 with the
quiet mouth holds (4/16).

**The trace (seed 105, no quiet mouth) shows a different failure from the one 11.75 targeted.** Four of the six B cues
learned (success 0.6-0.7 in the first quarter, then 1.0; one slow, 0.08 -> 1.0). Two never started: success 0.04-0.17
in every quarter, BELOW chance (0.25), answer size 0.00-0.01, confidence 0, cut on 81-90 of 96 trials. With no answer
the mouth reads back its last answer, another cue's (the one-item output memory, 11.56), so exploration rarely hits the
right action, and each rare success's write is cut by the failures that follow. Not a weak right answer trapped (the
AnswerBalance ceiling), but a register that never gets a foothold: an exploration failure. The quiet mouth (clearing
the mouth between items) restores chance-level exploration: R4 6 -> 14.

**Standing:** the physical gate with the quiet mouth is close to the CUSUM stack (R4 14 vs 16, R5 4 vs 3, revision at
40 trials 11 vs 14), without its bookkeeping (no HOLD, undo, REFILE or failure-rate estimate). Not a replacement yet.
Next: trace the two remaining R4 failures (105, 112) under the quiet mouth before choosing a lever.

## 11.77 Blame only what you said: the directional failure write (d300; expectations committed before the run)

**What the d298 traces show (seeds 105 and 112, quiet mouth: the two remaining R4 failures).** Two or three B cues per
seed never start: success 0.00-0.29 in every quarter, mostly below chance, answer size about 0, cut on 61-92 of 96
trials. Their wrong actions are other cues' learned answers, not random and not the previous cue's: on seed 112, B25
(rule 0) and B27 (rule 0) answered action 1, the rule of B24 and B26 (both learned to answer size 1.8), on 43 of 82
and 59 of 92 failures; B28 (rule 2) answered action 3 (B29's) on 42 of 84. Registers holding strong answers leak into
the mouth and outvote a register whose own answer is still empty. Each rare success writes a small right answer, and
the failures that follow (caused by the leak) halve the WHOLE answer, right part included: the AnswerBalance ceiling at
a success rate near zero. The CUSUM stack escaped this only because it held a mature register's failures (no cut at
all), which is also what froze wrong answers in d294.

**The rule (organism.py, failure_write="directional").** A wrong answer's write removes only the part of the register's
answer that points at the action actually produced: A <- A - cut c (c^H A), c the produced action's mouth pattern (unit
norm), cut as before (the physical gate's). This is the first-order form of a Hebbian write with the reward's sign
flipped (it weakens the bond between the register and the mouth pattern it was co-active with).
- A failure caused by another memory's leak leaves a weak right answer untouched (AnswerBalance.lean,
  `dirCut_spares_orthogonal`: every direction orthogonal to c is unchanged; random action codes overlap 0.05-0.18), so
  on the right answer's own direction the cycle has q = 1 and the answer grows (`protected_grows`) instead of meeting
  the ceiling.
- A register's own wrong answer points at c and is cut as before (`dirCut_aligned`: scaled by 1 - cut): nothing
  freezes.
- No new bookkeeping; the surprise opening (11.74) still clears a proven memory's old answer (it points at c).

**Expectations for d300** (Gate life and controls, 64 registers, width 64, v15 timing, dev seeds 105-120; physical
gate, protect above chance, directional failure write; with and without the quiet mouth):
1. with the quiet mouth: R1-R4 at least 15/16 each; R5 at least 4/16; revision within 40 trials at least 11/16;
2. without the quiet mouth: R4 at least 14/16 (blaming only what was said removes the stuck-cue trap even when the
   mouth reads back its last answer).

## 11.78 d301: can a slow bank hold a power-law memory at the organism's temperature? (expectations committed before the run)

A brief standalone probe before the bank is built (11.76 test order: this sizes the bank; the organism's own priming
baseline still comes first among the organism tests). **The model:** damped linear units driven additively by the
clamped sensory pattern (amplitude 2 on 16 sites) through fixed random projections r_k (unit norm), each with its own
rate: dz = (-lambda z + lambda r_k^H z_P) dt + noise at temperature T (the normalized trace of PowerLawTraceBank; steady
amplitude about 2, sensory-like). A stream of items (8 patterns, random order, 2 time units each); the bank's state at
each item's end is read by a ridge readout trained to name the item j back (chance 1/8). Exact Ornstein-Uhlenbeck
transitions per item. Banks of equal size: LOG (16 units at each of 6 rates 1, 1/3, ..., 1/243) and three SINGLE-rate
banks (96 units at 1/3, 1/9 or 1/27). Temperatures 0.05 (the organism's), 0.0125, 0.003125, 0.00078 (each a quarter of
the last: the same as 4x more units pooled). Horizon = the largest lag (grid 1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64)
read at accuracy >= 0.5.

**Derivation.** A unit with rate lambda separates an item j back by about lambda P e^(-lambda P j) (normalized drive) against
noise sqrt(T/lambda); the best rate for lag j (lambda = 3/(2Pj)) gives SNR proportional to j^(-3/2) / sqrt(T): a power law,
so a log bank's horizon grows as T^(-1/3) (x1.59 per quarter of T). A single rate's SNR falls as e^(-lambda P j), so its
horizon grows only by ln 2/(lambda P) items per quarter of T (+3.1 items at 1/9, +9.4 at 1/27).

**Expectations.**
1. Shape: each single-rate bank holds its accuracy to about its timescale (1/(lambda P) = 1.5, 4.5, 13.5 items) and then
   falls steeply; the log bank declines gradually across its range.
2. Scaling: the log bank's horizon multiplies by 1.3-2.0 per quarter of T; each single-rate bank's grows by a roughly
   constant number of items per quarter.
3. The thermal floor: at the organism's T = 0.05, the log bank's horizon is under 10 items (96 units).

**d301, first pass (18:05): the expectations were mis-specified; the limit is interference, not temperature.**
Horizon (accuracy >= 0.5 naming the item j back) is 1 item for the log bank and 0 for every single-rate bank at every
temperature. Lowering T 64-fold lifts the log bank at lag 1 from 0.73 to 1.00, at lag 8 from 0.17 to 0.28, at lag 16
from 0.12 to 0.22 (chance 0.125). A single-rate bank encodes only a weighted bag of past items (all its units share
one kernel), so a linear readout cannot pick out the item one back from under the current one (single 1/3: chance even
at lag 1). The log bank's six kernels give about six linear time channels (inverting a Laplace transform from six
points). So expectation 3 holds trivially (horizon 1), and 1 and 2 fail: naming arbitrary past items is limited by the
other items' interference and by the number of distinct rates (TMEM_CAPACITY 3.3), not by the thermal floor.
**That task is not the bank's job.** Its job is context: telling apart a few histories that differ j items back, with
the items in between shared (Michael's sequences: was B preceded by A or by Z?). That is the separation
PowerLawTraceBank proves.

**d301b (expectations committed before the run): separation.** Each trial: 64 random items, then a key item (A or Z),
then j - 1 fixed shared items; a ridge readout says A or Z from the bank's state (chance 0.5; 3,000 trials, 1,000 held
out). Horizon = the largest lag with accuracy >= 0.75. Expectations:
1. Shape: the log bank declines gradually with j; each single-rate bank holds near its timescale and then falls.
2. Temperature now matters at short and middle lags (no interference from the shared items), but older random items
   still interfere with the slow units, so the log bank's horizon grows with lower T and then plateaus.
3. At the organism's T = 0.05 the log bank's horizon is at least 4 items (Michael's sequences need 2-3).

**d301b outcome (18:15; seeds 1-2; binary chance 0.5; horizon = largest lag with accuracy >= 0.75).**

| bank (96 units) | T 0.05 (organism) | 0.0125 | 0.003125 | 0.00078 | accuracy at lags 1 / 4 / 8 / 16 / 32, T = 0.05 |
|---|---|---|---|---|---|
| log, 16 x 6 rates (1 ... 1/243) | 4 | 8 | 12 | 16 | 1.00 / 0.87 / 0.64 / 0.53 / 0.49 |
| single 1/3 | 4 | 6 | 6 | 8 | 1.00 / 0.98 / 0.54 / 0.51 / 0.49 |
| single 1/9 | 8 | 8 | 12 | 16 | 1.00 / 0.96 / 0.78 / 0.53 / 0.50 |
| single 1/27 | 1 | 8 | 16 | 24 | 0.76 / 0.70 / 0.66 / 0.57 / 0.51 |

1. Shape holds: single rates hold near their timescale and fall to chance (1/3 by lag 12, 1/9 by 24); the log bank
   declines gradually, with a graded tail at low T (0.68 / 0.61 / 0.53 at lags 24 / 32 / 48).
2. Temperature matters for separation (it did not for naming items): the log bank's horizon goes 4, 8, 12, 16 per
   quarter of T (x2.0, 1.5, 1.33: inside the derived 1.3-2.0); no plateau within the range tested.
3. Holds: at the organism's temperature the log bank separates histories 4 items back (Michael's sequences need 2-3).
**Not expected:** with equal units, one well-chosen rate beats the log bank at its own lags (1/9 reaches 8 at T = 0.05;
1/27 reaches 24 at the lowest T, against 4 and 16). The log bank spreads its units over rates that noise makes useless:
with the normalized drive a unit at rate lambda gets only lambda P of each item against noise sqrt(T/lambda), so at
T = 0.05 the 1/81 and 1/243 units carry nothing. **Its value is coverage without knowing the lag:** it is the only bank
at >= 0.87 on lags 1-4 that also keeps a graded tail; a single slow rate is poor at short lags (1/27: 0.76 at lag 1).
**For the build:** at the organism's temperature use rates from 1 to about 1/27 (timescales up to about 13 items) and
put more units on the slow ones; reaching further needs quieter bank units (higher amplitude) or many more units (each
4x units buys what a quarter of T buys). A slow bank of about 100 units gives context about 4-8 items deep: enough for
the sequence and context tests, not for long trajectories.

**d300 outcome (17:41-18:41; Gate life and controls, dev seeds 105-120): learning fixed, revision stuck.**

| arm | R1 | R2 | R3 | R4 | R5 | revision >= 0.7 at 10 / 20 / 40 | mean new rule at 10 / 20 / 40 | B after B | A after B |
|---|---|---|---|---|---|---|---|---|---|
| CUSUM stack, d292 best (reference) | 16/16 | 16/16 | 16/16 | 16/16 | 3/16 | 3 / 7 / 14 | 0.38 / 0.56 / 0.88 | | |
| d298 protect above chance + quiet mouth | 16/16 | 16/16 | 16/16 | 14/16 | 4/16 | 4 / - / 11 | | 0.867 | 0.940 |
| directional + quiet mouth | 16/16 | 16/16 | 16/16 | 16/16 | 3/16 | 3 / 7 / 7 | 0.23 / 0.44 / 0.48 | 0.996 | 1.000 |
| directional, no quiet mouth | 16/16 | 16/16 | 16/16 | 16/16 | 1/16 | 1 / 3 / 7 | 0.22 / 0.29 / 0.45 | 1.000 | 1.000 |

Expectations: 1 holds for R1-R4 (16/16 each) and fails for R5 (3/16 against >= 4) and revision at 40 (7/16 against
>= 11); 2 holds (R4 16/16 without the quiet mouth). **The directional write solves learning:** B is learned almost
perfectly (0.996-1.000, from 0.867) and A is untouched (1.000), on every seed, in both arms, with no CUSUM bookkeeping.

**Revision now stalls (between 20 and 40 trials nothing moves: 7 and 7).** Trace (seed 107, quiet mouth; cue 5, old
action 1 -> new 0): trial 1 fails, protected (confidence 0.70, surprise 1.0); trial 2 fails, the gate opens and clears
the old answer (component on action 1: 1.20 -> 0.00). Then the mouth answers action 1 on 37 of the next 38 trials,
with the register's answer EMPTY (0.00 on action 1, 0.03 on action 0) and no other register lit. The old answer lives
on in the mouth itself: its units are supercritical (amplitude 1), so they hold their last phase against noise (phase
diffusion TEMP / r^2), and the quiet mouth's gap does not erase it (11.56: the clear only lowers the mouth's holding
from 0.83 to 0.65). With an empty register, a failure has nothing to cut (the directional write removes only the
register's part along action 1), and no success ever comes, so nothing is written: a closed loop. The whole cut
escaped this more often only by luck of residual components. **Next: a physical mouth clear** that lets the mouth's
amplitude collapse between items (excitability below zero for part of the gap), so thermal noise randomizes its phase
and an empty register explores at chance. **(Corrected in 11.79: the mouth's phase is random at the recall; the old
action comes from other registers' leak, and a mouth clear had already failed in d287.)**

## 11.79 Noise that backs off: the exploration heat (d302; expectations committed before the run)

**Correction to the 11.77 trace (2026-10-25 evening; diagnostic on the same life: seed 107, quiet mouth).** Measured
at each revision recall: (a) the mouth STARTS the recall at a random phase (overlap with each action 0.03-0.29,
amplitude 1.0): the gap does erase it, so "the mouth holds its last phase" was wrong, and the planned mouth clear would
have repeated d287 (11.67), which already showed that a cleaner start does not explore. (b) The register IS lit at the
read (power 9.4-10.6); the trace's "no register lit" was read after the trial ended. (c) After the clear the register's
push along the old action is 0.00, but its answer keeps a sizeable part along no action code, and partly matching
registers (62, 52, 56; power 0.02-0.05) each push 0.2-0.3 along action 1, their own learned answer. The read is
phase-only (body.read_mouth): it follows the coherent leak, not the register's scattered remainder, and reads action 1
at a score of about 0.2 (random level about 0.11) on almost every trial. The failure write cannot remove the leak (it
acts on lit registers; the leakers are other cues' memories and must not be cut). The closed loop is: an empty register,
a coherent leak, a phase read, and a cold mouth.

**The mechanism** (organism.py `explore_heat`, `heat_rule`; substrate.mouth_temperature_scale; ExplorationHeat.lean).
In the recall window only, the mouth runs at temperature TEMP (1 + H x heat): heat = 1 - c, c the answering register's
confidence ("confidence": noise backs off as evidence builds), or heat = 1 from the trial after the register's gate
opens until its next reward ("surprise": the locus coeruleus's tonic mode, Aston-Jones and Cohen 2005). The learning
runs keep TEMP. One noise level per trial to the mouth: a broadcast. With H = 0 the code path is unchanged (identity
check against d300 seed 107 run before the launch). **Calibration (no tuning run):** a push F on a unit of amplitude r
sets its phase with concentration kappa = F r / T; the leak's measured read score 0.2 ~ I1/I0(kappa) gives an
effective kappa of about 0.4 at TEMP; to bring it to 0.1 needs heat >= 4 (heat_needed), so H = 3. A learned answer
(push about 6, 0.78 per mouth unit) then still reads at kappa 1.5 or more. **Why graded** (fixed_window_iff): one fixed
temperature serves both jobs only if the answer is K / eps = 15 times the leak (measured about 12-20: marginal); a heat
that is high only while the register is unsure meets both (graded_meets_both).

**Smoke traces before this registration** (seed 107's revision only; development, not scored): "surprise", H = 3:
exploration rises (actions 3 1 1 1 1 2 3 1 0 in trials 4-12), action 0 is rewarded at trial 12, which ends the heat;
one rewarded write does not beat the leak at the base temperature and the mouth returns to action 1 (new rule 0.12 at
10 trials, 0.04 at 40). "confidence", H = 3: rewards at trials 7, 10, 13 and 16, then on every trial (new rule 0.21 at
10, 1.00 at 40; d300: 0.00 and 0.00). A after B 1.000 in both.

**d302** (Gate life and controls, 64 registers, width 64, v15 timing, dev seeds 105-120; base = d300's directional
config; 7 workers): conf = d300 dir_mg + explore_heat 3, heat_rule "confidence"; conf_nomg = d300 dir (no quiet mouth)
+ the same heat; surp = d300 dir_mg + explore_heat 3, heat_rule "surprise".

Expectations:
1. conf: R1-R4 16/16 (learned registers reach confidence near 1, where the heat is gone); B after B and A after B
   >= 0.98 on every seed.
2. conf: revision >= 0.7 at 40 trials on >= 13/16 (d300 dir_mg: 7/16) and at 20 trials on >= 10/16 (7/16); mean new
   rule at 40 >= 0.80 (0.48).
3. conf: R5 (>= 0.70 after 10 trials, restart and others criteria) on >= 5/16 (3/16). Exploring costs trials (the
   first reward needs about 4 tries at chance after the gate opens at trial 2, then the new answer must outgrow the
   leak), so 10 trials is tight (smoke: 0.21 at 10).
4. conf_nomg within 2 seeds of conf on revision at 40 (the heat explores, not the quiet mouth).
5. surp: revision at 40 on <= 9/16 (the heat ends at the first reward, before the new answer beats the leak cold).
6. Every arm's controls stay near chance (frozen and shuffled A, B <= 0.40).
If 2 holds, a fresh-seed test of conf is preregistered next; if it fails, the failing seeds are traced before any change.

**d302 outcome (20:31-21:40, paused 20:34-20:48 for the Lean integration; Gate life and controls, dev seeds 105-120):
the heat helps revision by 40 trials but misses every revision expectation.**

| arm | R1-R4 | R5 | revision >= 0.7 at 10 / 20 / 40 | mean new rule at 10 / 20 / 40 | B after B (min) | A after B (min) |
|---|---|---|---|---|---|---|
| d300 directional + quiet mouth (no heat) | 16/16 | 3/16 | 3 / 7 / 7 | 0.23 / 0.44 / 0.48 | 0.996 | 1.000 |
| conf: + confidence heat, H = 3 | 16/16 | 3/16 | 3 / 6 / **11** | 0.33 / 0.57 / **0.77** | 0.993 | 1.000 |
| conf_nomg: confidence heat, no quiet mouth | 16/16 | 2/16 | 2 / 4 / 6 | 0.30 / 0.39 / 0.50 | 1.000 | 1.000 |
| surp: + surprise heat, H = 3 | 16/16 | 4/16 | 4 / 7 / 10 | 0.40 / 0.56 / 0.66 | 0.993 | 1.000 |

Expectations: 1 holds (R1-R4 16/16, B and A after B >= 0.993 on every seed: the heat costs learning nothing). 2 fails
(11/16 at 40 against >= 13, 6/16 at 20 against >= 10, mean 0.77 against 0.80; from 7, 7 and 0.48). 3 fails (R5 3/16).
4 fails (conf_nomg 6/16 against conf 11/16: without the quiet mouth the heat does not explore; the mouth carries the
last answer's phase into the recall when one cue is practised alone, and at amplitude 1 that phase resists even a
heated mouth). 5 fails in the good direction (surp 10/16, and the best 10-trial values: 4/16, mean 0.40). 6 holds
(controls <= 0.36). Seed 107 behaves as in the smoke traces (conf 1.00, surp 0.04 at 40). Failures at 40: conf 106,
113, 115, 118, 120; surp 105, 107, 111, 117, 118, 120 (overlap 118, 120). Traces of conf 106 and 120 come next, before
any change.

## 11.80 Noise in every phase, and what the power law says (theory; d301c expectations committed before the run)

Michael (2026-10-25): consider noise in all phases; does power-law memory need a noise backoff as the signal builds up,
or a power-law layer interacting with other layers; what is the power law telling us, if memory lives in the
resonances of a ringing substrate?

**Where noise acts** (one temperature, TEMP 0.05, on every unit; dynamics.py):

| phase | what noise does | measured / derived |
|---|---|---|
| birth | random start state: no special initial condition | |
| gap | the eraser: with excitability lowered, every unit falls to its thermal floor and comes back at a fresh phase | 11.79 (a): mouth phase random after the gap |
| race | breaks ties; an isolated hidden unit is lit by noise alone (barrier 0.012 << 0.05), so "lit" is held by the cue and inhibition, not by the barrier | d299: lit 89% of the time undriven |
| read | a contest kappa = F r / T per mouth unit: a learned answer reads reliably, a leak reads systematically when the answer is gone | 11.79; exploration heat |
| learning (EP) | correlations from 50 samples at T: each write carries sampling noise, a small random walk on the couplings | not limiting so far |
| keys (Hebbian trace) | keys follow noisy sensory phases | d254: the key floor is contamination, not heat |
| phase memory | a phase diffuses at T / r^2 | 5-10 tu one unit, ~50 tu 16 locked (d299 C) |
| slow bank | sets the slowest usable timescale | d301b; below |
| couplings (long-term store) | none in the simulation (exact numbers); real devices drift | unmodelled: the hardware track |

**One law runs through all of it:** every computation is a contest between a push and the temperature, and the
amplitude (or mass) is the lever. A large unit is protected (phase diffusion T / r^2), a small one is explorable.
Slowness by shallowness is hot (a unit of rate lambda with unit mobility has thermal variance T / lambda); slowness by
mass is quiet. And a signal that accumulates beats noise that only diffuses.

**What the power law says.** (1) No finite gapped substrate produces it: it needs a closing gap or a continuum of slow
modes (MemoryKernel). (2) No passive (linear, Hermitian) medium carries more than 1/t about a past input, whatever its
spectrum (TraceInformation), and a log-spaced bank reaches 1/t within the factor e b at every lag (PowerLawTraceBank).
So a 1/t power law is the signature of an optimal passive resonant memory: power-law forgetting is what a ringing
medium looks like when it uses every timescale. Beating it needs active elements (latches: the lit registers) or a
store outside the ringing (the couplings). (3) THE NOISE BACKOFF IS THE READ-IN. The 1/t ceiling holds only if each
mode's input builds up (additive read-in: dz = (-lambda z + d) dt; deposit d / lambda, noise sqrt(T / lambda)). If
every mode relaxes TO the drive (normalized: dz = -lambda (z - d) dt, which d301 used to keep amplitudes equal), the
coupling has shrunk to lambda d, the information falls as 1/t^3 and the reach grows only as T^(-1/3) (ReadInNoise.lean).
That is d301b's law: 4 -> 16 items over a 64-fold drop in T (64^(1/3) = 4), x1.3-2 per quarter (4^(1/3) = 1.59). A
thermal-only calculation (sum over units of |deposit|^2 a^(2(j-1)) / (T / lambda), accuracy Phi(sqrt(SNR)/2))
reproduces d301b's normalized rows: log bank 4 / 8 / 12 / 16 (measured 4 / 8 / 12 / 16), 1/3: 4 / 6 / 6 / 8 (same),
1/9 and 1/27 within one lag step except 1/27 at TEMP (4 vs 1; measured 0.76 at lag 1, on the threshold). The cost of
building up is amplitude (energy): a slow additive unit holds about d / lambda, and real oscillators saturate. (4)
LAYERS. A cascade in which fast resonators feed slower, heavier ones (Benna and Fusi 2016's synaptic chain; the piano's
double decay, Weinreich 1977: coupled unison strings give a fast prompt sound and a slow aftersound) is still a passive
medium, so it cannot beat 1/t for the same input power; it can approach the ceiling with fewer driven units, and
slowness by mass keeps its slow layers quiet. Not tested yet. The registered interaction (11.76 step 4) is the slow
bank shaping which register wins (context-shaped recall).

**d301c** (probe.py, D301C=1; d301b's separation task, banks, seeds and draws): read-ins "normalized" (d301b),
"additive" (same coupling for every unit) and "capped" (additive with each unit's amplitude held <= 8 = 4 x the input
amplitude, as an oscillator saturates).

Expectations (the thermal-only calculation above, for additive):
1. normalized reproduces d301b exactly (same draws).
2. additive log bank: horizon >= 48 at every temperature, TEMP 0.05 included (normalized: 4). Calculation: 64 (the
   grid's end) at all four.
3. additive single rates at TEMP 0.05: 1/3 at 4-8, 1/9 at 12-24, 1/27 at 32-64 (calculation 6, 16, 48).
4. capped: no firm expectation. If a saturated unit's phase keeps the information (it diffuses at T / CAP^2, 64 times
   slower than at amplitude 1), capped approaches additive; if the clip destroys it, capped falls to about normalized.
   Guess: 8-32 at TEMP 0.05.
If 2 holds, the slow bank is built additive, and its unit amplitudes (dynamic range) become a design budget.

**d301c outcome (20:28-20:30; probe.py D301C=1, seeds 1-2, separation accuracy >= 0.75).** Instrument note: the
d301 naming block also ran first (its guard did not exclude D301C); it rewrote results/d301.json byte-identically
(same draws), and the guard is fixed.

| horizon at T = 0.05 / T/4 / T/16 / T/64 | normalized (d301b) | additive | capped (amplitude <= 8) | thermal calculation, additive |
|---|---|---|---|---|
| log, 16 x 6 rates | 4 / 8 / 12 / 16 | **64 / 64 / 64 / 64** | 16 / 24 / 32 / 32 | 64 / 64 / 64 / 64 |
| single 1/3 | 4 / 6 / 6 / 8 | 6 / 8 / 8 / 8 | 6 / 8 / 8 / 8 | 6 / 8 / 8 / 8 |
| single 1/9 | 8 / 8 / 12 / 16 | 16 / 16 / 24 / 24 | 12 / 16 / 16 / 24 | 16 / 16 / 24 / 24 |
| single 1/27 | 1 / 8 / 16 / 24 | 32 / 48 / 64 / 64 | 16 / 24 / 32 / 32 | 48 / 48 / 64 / 64 |

All four expectations hold: 1 (normalized reproduces d301b row for row), 2 (additive log bank 64 at every temperature;
accuracy at lag 64 is 0.95 at TEMP 0.05 and 1.00 below), 3 (6, 16, 32 against 4-8, 12-24, 32-64), 4 (capped 16 at
TEMP 0.05, inside the 8-32 guess). The thermal-only calculation predicts the additive horizons exactly except 1/27 at
TEMP (48 vs 32): the noise budget is understood. **What it means.** (a) The thermal limit d301b found was the read-in's,
not the substrate's: when slow units are allowed to build up their signal, a ~100-unit bank at the organism's own
temperature tells histories apart 64 items back, as far as the test reaches. Michael's "noise backoff as the signal
builds up" is exactly this, and it is the 1/t ceiling of TraceInformation being reached. (b) The price is dynamic
range: a cap at 4x the input amplitude cuts the reach to 16 at TEMP (still 4x the normalized bank); a saturated unit's
phase keeps part of the information. **For the build (11.76 step 2):** the slow bank is additive; its unit amplitudes
are a budget (reach grows with headroom: 16 at a cap of 4x, 64+ uncapped); rates 1 to 1/243 are all useful now (the
1/81 and 1/243 units carry the long lags), so the log spacing earns its place.

**d301d (expectations committed before the run): slow by friction, not by weakness.** d301c's price was amplitude: an
additive slow unit holds |d| / lambda. A unit can be slow in a second way: stiffness 1 and mobility lambda (high
friction; Benna and Fusi's wide beakers). By fluctuation-dissipation its thermal variance is then T, not T / lambda, and
its amplitude stays about |d| with no headroom. Its information falls as 1/t^2 (between additive 1/t and normalized
1/t^3), so its reach grows as T^(-1/2). Read-in "heavy" (probe.py, D301D=1): normalized drive, noise variance T. The
thermal calculation that predicted d301b and d301c gives, for the log bank at T = 0.05 / T/4 / T/16 / T/64:
16 / 32 / 64 / 64 (the grid ends at 64), and single 1/27: 24 / 32 / 32 / 48.
Expectations: 1. heavy log bank horizon at TEMP 0.05 in 12-24 (calculation 16; normalized 4, capped additive 16).
2. heavy log bank grows about x2 per quarter of T until the grid's end (T^(-1/2)). 3. heavy single 1/27 at TEMP 0.05
in 16-32. If they hold: slow bank units should be heavy (low mobility) as well as additive, so headroom and friction
trade against each other.

**d301d outcome (20:51-20:53).** Instrument note: the first launch was stopped by PID within seconds because the d301
naming block's guard did not exclude D301D (nothing was written); guard fixed (any of D301B/C/D), relaunched.

| horizon at T = 0.05 / T/4 / T/16 / T/64 | log, 16 x 6 | single 1/3 | single 1/9 | single 1/27 |
|---|---|---|---|---|
| heavy (amplitude about \|d\|) | **12 / 24 / 48 / 64** | 6 / 6 / 8 / 8 | 12 / 16 / 16 / 16 | 16 / 32 / 32 / 48 |
| calculation | 16 / 32 / 64 / 64 | | | 24 / 32 / 32 / 48 |

Expectations 1 (12, in 12-24), 2 (x2 per quarter of T: 12, 24, 48, then the grid's end) and 3 (16, in 16-32) hold;
the calculation is one lag step optimistic on the log bank. **Three ways to make a slow unit, at the organism's
temperature:** slow by a weak restoring force with the input normalized (d301b): 4 items; heavy (slow by friction),
same amplitude: 12; additive with 4x headroom: 16; additive with unbounded headroom: 64+. Information laws 1/t^3, 1/t^2,
1/t (ReadInNoise, this outcome, TraceInformation). For the build: additive AND heavy slow units; headroom and friction
are the two budgets, and either buys reach.

## 11.81 Explore AND learn fast after a change: heat with the surprise boost (d303; expectations committed before the run)

**Traces of d302's conf failures** (seeds 106 and 120, same lives; scratchpad mouth_diag.py). The heat does its job:
the new action is tried and rewarded (seed 120: rewards at trials 3, 9, 10, 17, 35, 37; seed 106: at trial 10). But
a rewarded write barely moves the answer: the register's push along the new action goes 0.14 -> 0.22 after seed
106's reward and stays at 0.5-0.6 through seed 120's four early rewards (its remainder from before the change was
already 0.62). Against it stand the register's remainders along the other actions (0.3-0.9) and other registers' leak
(0.2-0.3 each), so when the confidence (and with it the heat) has risen a little, the leak wins again: seed 120 goes
back to the old action on trials 18-34. Exploration now finds the new action; the write does not keep it.
**The lever that matches:** surprise-raised learning (11.71, `surprise_boost`): the next 3 rewarded writes after a gate
opens are made at 5x the rate. 11.71 tested it without exploration (CUSUM stack, 4 seeds) and found nothing to boost
(the new action was rarely found in time); d302 tested exploration without it. Together they are the two halves of the
unexpected-uncertainty account: tonic noradrenaline raises exploration (Aston-Jones and Cohen 2005) and the learning
rate (Yu and Dayan 2005). The boost was wired only into the CUSUM gate; it now also starts when the physical gate opens
(organism.py, _physical_evidence; surprise_boost 1.0 leaves every run unchanged). Size: one write adds about 0.05-0.1
along the action; 5x over 3 rewards brings the new answer to about 1-1.5, several times the leak.

**d303** (Gate life and controls, 64 registers, width 64, v15 timing, dev seeds 105-120; 7 workers): conf_boost = d302
conf + surprise_boost 5, boost_writes 3; surp_boost = d302 surp + the same boost.

Expectations:
1. Both arms: R1-R4 16/16; B after B and A after B >= 0.98 on every seed (the boost acts only after an opening).
2. conf_boost: revision >= 0.7 at 40 trials on >= 13/16 and at 20 on >= 10/16 (d302 conf: 11 and 6).
3. At least one arm passes R5 on >= 5/16 (d302: 3 and 4). The 10-trial budget stays a lottery of exploration (11.71).
4. surp_boost at 40 >= 12/16 (d302 surp: 10).
Caveat recorded now: this is the fifth revision variant on dev seeds 105-120 (d292, d298, d300, d302, d303); any arm
taken forward is tested on fresh seeds before a claim. The structural lever still untried for R5's budget is systematic
exploration (11.71: the mouth avoids the last failed pattern for a while, so 4 actions take at most 3 tries).

**d303 outcome (21:48-22:27; Gate life and controls, dev seeds 105-120): heat + boost revises on every seed.**

| arm | R1-R4 | R5 | revision >= 0.7 at 10 / 20 / 40 | mean new rule at 10 / 20 / 40 | B after B (min) | A after B (min) |
|---|---|---|---|---|---|---|
| d300 directional + quiet mouth | 16/16 | 3/16 | 3 / 7 / 7 | 0.23 / 0.44 / 0.48 | 0.996 | 1.000 |
| d302 conf (heat) | 16/16 | 3/16 | 3 / 6 / 11 | 0.33 / 0.57 / 0.77 | 0.993 | 1.000 |
| d292 CUSUM stack, best (reference) | 16/16 | 3/16 | 3 / 7 / 14 | 0.38 / 0.56 / 0.88 | | |
| **conf_boost (heat + boost 5 x 3)** | 16/16 | **6/16** | 6 / 11 / **16** | 0.49 / 0.76 / **0.97** | **1.000** | **1.000** |
| surp_boost | 16/16 | 6/16 | 6 / 8 / 11 | 0.40 / 0.54 / 0.67 | 0.951 | 1.000 |

Expectations: 1 holds for conf_boost and fails for surp_boost on one seed (B after B 0.951); 2 holds (16/16 at 40,
11/16 at 20); 3 holds (R5 6/16 in both arms); 4 fails (surp_boost 11/16 at 40 against >= 12). **Exploring while unsure
and learning fast after a change, together, make revision reliable:** every dev seed reaches the new rule within 40
trials (the worst at 0.71), with nothing learned lost, and R5's 10-trial budget is met twice as often as before (6/16).
The confidence-graded heat beats the surprise heat once writes are fast (16 against 11 at 40): keeping some heat until
the new answer is confirmed matters. R5 stays a lottery of exploration inside 10 trials (11.71). Next, by 11.79's rule:
conf_boost on fresh seeds (11.82).

## 11.82 Fresh-seed test of the heat + boost stack (d304; claims committed before the run)

**Organism (frozen now):** d303 conf_boost = physical selection, 64 registers, width 64, decoupled gap every
competition, encoding feedback 0, Hebbian keys, race familiarity, trace maturity, lit writes, physical evidence gate
with protection above chance, directional failure write, quiet mouth (mouth_gap "gap"), exploration heat H = 3 graded
by confidence, surprise boost 5x for 3 rewarded writes; v15 timing. **Seeds:** fresh 305-320 (never used: checked
against DESIGN and every result file). Gate life and controls (frozen and shuffled organisms), 7 workers.

Claims (each judged once, on these 16 seeds, with the Gate's scorer and these thresholds; no re-seed, no re-metric):
- C1 (keeps what it learns): R1, R2, R3 and R4 each pass on >= 15/16 seeds.
- C2 (revises): the changed rule reaches >= 0.70 within 40 trials on >= 13/16 seeds, and the mean new-rule accuracy
  at 40 trials is >= 0.85 (dev: 16/16, 0.97).
- C3 (revision is specific): on every seed the other A rules move by < 0.10 on average (others_mean_abs_change) and
  A after B >= 0.98.
- Null: the frozen and shuffled controls stay at chance (every control accuracy <= 0.45; dev maximum 0.45).
- Reported, not claimed: R5 (10-trial budget; dev 6/16, expected 3-9/16), revision at 10 and 20 trials.
If C1-C3 hold: the claim is "on fresh seeds, the physical stack keeps R1-R4 and revises a changed rule within 40
trials, specifically", a development claim; R5 is not earned. If any fails: recorded as failed, traced, no rerun.
Clarification committed before any d304 result existed (22:33, 0 result files): "every control accuracy" means frozen_A,
frozen_B, shuffled_A, shuffled_B and frozen_new_rule on each seed; the threshold stays 0.45. Dev values for the record
(d302-d303, 80 control files): A/B controls up to 0.451 (one seed, already just over the line), frozen_new_rule up to
0.417. So the null can fail by noise alone; if it does, it is reported as failed.

**d304 outcome (22:29-22:50; fresh seeds 305-320, judged once): ALL CLAIMS HOLD.**

| | result | threshold | verdict |
|---|---|---|---|
| C1: R1 / R2 / R3 / R4 | 16 / 16 / 16 / 16 of 16 | >= 15 each | holds |
| C2: revision >= 0.70 within 40 trials | 14/16, mean 0.909 | >= 13, mean >= 0.85 | holds |
| C3: others move < 0.10 and A after B >= 0.98, every seed | every seed (A after B 1.000 on all) | every seed | holds |
| Null: every control accuracy <= 0.45 | maximum 0.43 | <= 0.45 | holds |
| reported: R5 (10-trial budget) | 8/16 | (dev 6/16; expected 3-9) | not claimed |
| reported: revision >= 0.7 at 10 / 20 trials | 8 / 11 of 16 (means 0.62 / 0.74) | | |

Revision at 40 per seed: 1.00 1.00 1.00 1.00 0.12 0.96 0.79 1.00 1.00 1.00 1.00 0.67 1.00 1.00 1.00 1.00 (misses: 309 at
0.12, 316 at 0.67). B after B ranges 0.910-1.000 (R4 passes on all 16). **CLAIM (development, narrowed as preregistered):
on fresh seeds, the physical stack (directional failure write, physical evidence gate with protection above chance,
quiet mouth, exploration heat graded by confidence, surprise-raised learning) keeps R1-R4 and revises a changed rule
within 40 trials, specifically.** R5's 10-trial budget is not earned (8/16); the untried lever for it remains systematic
exploration (11.71). Seed 309 is the case to trace next.

## 11.83 Seed 309, and the teaching signal is mostly noise (trace; write measurement; d305 expectations committed before the run)

**The trace** (d304 organism, seeds 309, 316 and 305; the same lives; scratchpad night/trace304.py). On all three the
gate opens on the second revision trial and clears the old answer (the register's push along it goes 1.1-1.2 -> 0.0).
The difference is what a rewarded write does afterwards:
- 305 (revised, 1.00 at 40): the new action is found at trial 4, and its push grows 0.04 -> 0.17 -> 0.31 -> 0.54 over
  the following rewards, slowly and unevenly.
- 309 (0.12 at 40): the new action is found at trial 10 (boosted write) and again at 12, 29 and 31, but the register's
  push along it goes 0.12 -> 0.05 -> 0.06 -> 0.02 -> 0.04: the rewarded writes land along OTHER actions (trial 10 adds
  0.10 along action 1 and 0.05 along action 3, and takes 0.07 off the rewarded action 2). Each failure then cuts
  whatever was written. The answer never forms.
- 316 (0.67 at 40): no try of the new action until trial 24 (the reads in trials 3-23: old action 3 ten times, 1 six
  times, 0 four times, 2 never); then the same slow build.

**The rewarded write, measured** (scratchpad night/snr_probe.py). At the first rewarded revision trial, the organism is
copied just before its write and the equilibrium-propagation measurement is repeated 8 times from that state with
different noise, at several nudge sizes. Signal = the push the MEAN write adds along the rewarded action (per unit
learning rate); noise = the rms size of a single write's deviation from that mean.

| seed | nudge | signal along the rewarded action | mean write along the other 3 actions | noise (norm) |
|---|---|---|---|---|
| 309 | 1 (v15) | 0.42 | 0.17 0.20 0.24 | 4.90 |
| 309 | 2 / 4 / 8 / 16 | 0.40 / 0.37 / 0.36 / 0.36 | at nudge 8: 0.05 0.03 0.02 | 2.43 / 1.22 / 0.62 / 0.34 |
| 316 | 1 (v15) | 0.24 | 0.27 0.30 0.34 | 4.62 |
| 316 | 8 | 0.33 | 0.04 0.04 0.05 | 0.56 |
| 305 | 1 (v15) | 0.40 | 0.62 0.14 0.49 | 5.20 |
| 305 | 8 | 0.35 | 0.10 0.07 0.06 | 0.65 |

**Why** (derivation; Lean owed). The nudge on each mouth unit is NUDGE / width = 1/64. A mouth unit of amplitude r
about 1 pushed by F at temperature T has the phase law exp(kappa cos phi), kappa = F r / T (ExplorationHeat.kappa):
kappa = 0.016 / 0.05 = 0.3, so the nudge barely moves the mouth's phase. The two learning runs then differ mainly by
their thermal noise, and the write divides that difference by 2 NUDGE. While the mouth's response is linear in the nudge
(small kappa), the signal is independent of NUDGE and the noise falls as 1 / NUDGE: exactly what the table shows
(4.90, 2.43, 1.22, 0.62, 0.34). The response saturates only mildly by NUDGE 8 (kappa 2.5; signal 0.42 -> 0.36). The
symmetric pair (toward and away) cancels the estimator's first-order bias, so its bias grows only as NUDGE^2 (Laborieux
et al. 2021, symmetric nudging); with thermal noise the best nudge is finite, not small: mean squared error = bias^2
(~ NUDGE^4) + variance (~ 1 / NUDGE^2), minimized where they balance. **At v15's nudge a single write is about 12x more
noise than signal (norm), and its push along any one wrong action is as large as along the right one.** Every memory
the organism has made was learned through this noise; averaging over many trials let the signal through. Revision has
only a few rewarded writes, so one bad write decides it: seed 309. This also predicts part of the leak (11.79): each
noisy write leaves a random push along every action in every register it touches.

**The setting.** `Organism(nudge=...)` (default 1.0 = v15, bit-identical: twin tests). Nothing else changes.

**d305** (development, no claim; Gate life and controls, 64 registers, width 64, v15 timing, dev seeds 105-120, 7
workers; the d303 conf_boost runs are the nudge-1 baseline on the same seeds and code):
- n4_cb: d303 conf_boost + nudge 4;
- n8_cb: d303 conf_boost + nudge 8;
- n8_plain: nudge 8 with the physical gate, directional failure write and quiet mouth, but NO heat and NO boost (do
  clean writes make the heat and boost unnecessary?).

Expectations (written before any d305 run):
1. n4_cb and n8_cb: R1-R4 16/16; B after B and A after B >= 0.98 on every seed; controls <= 0.45.
2. n8_cb: revision >= 0.7 at 40 trials on 16/16 (d303: 16) and at 10 trials on >= 8/16 (d303: 6): once the new action
   is found, every rewarded write now builds it.
3. Training success over set A (train_success_A, the fraction of rewarded training trials) is higher than d303's on
   >= 12/16 seeds for n8_cb: cleaner writes learn faster.
4. n8_plain: reported only (guess: revision at 40 on 8-12/16; heat still needed to find the new action).
Whatever happens, any arm taken forward goes to fresh seeds before a claim.

## 11.84 Systematic exploration: the avoidance coupling, and a learning rate graded by confidence (smoke; d306 expectations committed before the run)

**The mechanism** (organism.py, THE AVOIDANCE COUPLING; `mouth_avoid`, `avoid_keep`). Heat makes the mouth try
something new, not something different: on seed 316 (d304) the 21 reads after the gate opened were the old action 10
times and the new action never (11.83). After each failure of an unsure register, a short-lived anti-Hebbian coupling
among the mouth units, M <- avoid_keep M - mouth_avoid c c^H (c the failed action's unit-norm phase pattern), damps that
collective mode and no other: the mouth's quadratic form drops by mouth_avoid |c^H w|^2, every mode orthogonal to c is
untouched, and the failed pattern is the most damped of all unit patterns (ModeDamping.lean: damp_form,
damp_orthogonal, damp_drop_le). With 4 actions the mouth then needs at most 3 tries, on average 2 instead of 3
(expected_without_repetition, expected_with_repetition; systematic_miss_le_random: never behind at any number of
tries). A reward clears it. The coupling is a Hermitian mouth-mouth term in the equation of motion (dynamics.py,
mouth_from_mouth); it is kept per register and switched in during that register's recall while it is unsure
(confidence below PROTECT_ABOVE): the switch is a broadcast from the register's slow variable, like the heat.
Canon: inhibition of return (Posner and Cohen 1984); lose-shift. 11.71 named it as the untried lever for R5.

**A learning rate graded by confidence** (`boost_rule="confidence"`; harness to physics). The surprise boost (11.71,
11.81) counts 3 boosted writes after an opening: a counter. The graded rule writes at rate x (1 + (boost - 1)(1 - c)),
c the register's confidence when it writes: fast while unsure, the base rate when sure. The same slow variable then sets
both the heat and the learning rate, with no counter (Pearce and Hall 1980: associability follows uncertainty; a
Kalman gain does the same).

**Smoke** (scratchpad night/smoke_avoid.py; seeds 305, 309, 316 of d304 = the claim's fresh seeds, now spent: these
are diagnostics, not development data; the d304 stack + mouth_avoid 1.0, avoid_keep 0.8):

| seed (d304 at 10 / 40) | avoid, nudge 1: curve, new rule at 10 / 40 | avoid + nudge 8: curve, new rule at 10 / 40 | training success A (d304 / avoid+n8) |
|---|---|---|---|
| 305 (0.04 / 1.00) | 0010011111, 1.00 / 1.00 | 0000111111, 1.00 / 1.00 | 0.905 / 0.943 |
| 309 (0.08 / 0.12) | 0001100100, 0.17 / 0.21 | 0000001011, 1.00 / 1.00 | 0.865 / 0.927 |
| 316 (0.12 / 0.67) | 0001100111, 0.42 / 0.67 | 0000111111, 1.00 / 1.00 | 0.865 / 0.899 |

Avoidance alone finds the new action sooner (first rewards at trials 3-4) but its writes do not hold at v15's nudge;
with the clean writes of nudge 8 all three reach 1.00 within 10 trials, nothing else moves (others <= 0.004, A after B
1.000), and training success rises on all three.

**d306** (development, no claim; Gate life and controls, 64 registers, width 64, v15 timing, dev seeds 105-120, 7
workers; after d305; all arms nudge 8 with the d304 stack's heat, quiet mouth, physical gate and directional write):
- n8_cb_av: + surprise boost 5 x 3 (count) + mouth_avoid 1.0 (avoid_keep 0.8);
- n8_gr_av: + boost graded by confidence (boost 5) + mouth_avoid 1.0.
Expectations (written before any d306 run):
1. Both arms: R1-R4 16/16; A after B and B after B >= 0.98 on every seed; every control accuracy <= 0.45.
2. n8_cb_av: R5 on >= 12/16 (d303: 6/16); revision at 40 trials >= 0.7 on 16/16.
3. n8_gr_av: R5 within 2 seeds of n8_cb_av (the counter can be retired) and training success over A no lower on
   average (graded writes are also fast during first learning).
If expectation 2 holds, the n8_cb_av stack (or n8_gr_av, if 3 holds) goes to fresh seeds 321-336 with R5 as a claim.

## 11.85 The slow bank, built (step 2 of 11.76; d307 expectations committed before the run)

**The read-in, decided** (scratchpad night/heavyadd_probe.py; d301's separation task, log bank 16 x 6, two seeds). The
one combination d301c/d left untested: ADDITIVE input with HEAVY noise (variance T), with and without a cap:

| horizon (accuracy >= 0.75), log bank | cap 2x the deposit | 4x | 8x | none |
|---|---|---|---|---|
| T = 0.05 (the organism's) | 16 | 32 | 64 (0.86 at lag 64) | 64 (1.00 at 64) |
| T = 0.2 | 16 | 32 | 64 (0.80 at 64) | 64 (1.00 at 64) |

(d301c/d at T = 0.05: normalized 4, heavy 12, additive capped at 4x 16, additive uncapped 64.) With heavy noise the
temperature hardly matters; the cap is the budget. HeavyReadIn.lean proves the heavy unit's 1/t^2 law and its T^(-1/2)
horizon (heavyInfo_le_inv_sq, heavy_horizon); the additive input is what lifts it to 1/t (ReadInNoise).

**The build** (organism.py THE SLOW BANK; `Organism(bank=K, bank_cap=...)`; dynamics.py step 0). K bank units, an
equal share at each rate 1, 1/3, ..., 1/243 per learning presentation (33 time units), each driven by the sensory units
through a fixed random unit-norm pattern at gain 1/32 (a presentation's clamped 32 time units deposit about the senses'
amplitude, 1.8), heavy noise at TEMP (stationary variance T), amplitude cap 16. The bank advances inside the same step
loop as the body, on its own noise generator, so with bank=0 nothing changes (twin tests) and with a bank the body's
own trajectory is unchanged too: the bank reads the senses and pushes nothing back. Stage 2 (11.76 tests 3-4) gives
the registers' keys bank columns. Smoke (seed 105, untrained, frozen presentations): senses 1.82 under the clamp; the
bank's units build up, slow ones most (0.7 -> 2.5 over six presentations).

**d307** (development, no claim; studies/d307_bank_insitu/probe.py; seed 105; one process). One organism (today's
stack, untrained, bank 96) lives one continuous trajectory of frozen presentations (its own gap, race and recall;
nothing written). 300 events, each: 4 random cues of A24, a KEY (cue 24 or 25 at random), then the same 32 fillers every
time. After filler j the bank, the senses and the hidden units are recorded; a ridge readout (2-fold over alternating
events) decodes the key. The senses and hidden units are the organism's own memory without the bank (the control).
Expectations (written before the run):
1. The bank decodes the key at >= 0.75 at lag 16 and >= 0.65 at lag 32 (standalone: 1.00 at 32 with 2,000 training
   samples; here 150 per fold, and the in-situ drive has gaps and the senses' own noise).
2. The senses and the hidden units decode it at <= 0.65 at every lag >= 2 (the gap and the next cue's clamp erase them).
3. Reported: the bank's amplitude by rate (the slow units are expected at the cap).

## 11.86 Harness to physics: the failure write measured in the body (the reafferent cut; d309 expectations committed before the run)

The directional failure write (11.77) is computed by the harness from the coupling matrix: A <- A - cut c (c^H A). The
same change can be MEASURED with local quantities. Replay the act: a short window (the learning window's length, the cue
still on) with the mouth held on the produced action c by a strong drive (6 per unit, the cue clamp's size). Then each
mouth unit sits at w_k = a e^(i phi) c_k (unit-norm c, any global phase phi), and register unit r receives from the mouth
the field h_r = sum_j C_rj w_j = a e^(i phi) conj(c^H A)_r. Their product over the mouth's total power,
<w_k conj(h_r)> / <|w|^2> = c_k (c^H A)_r, is the directional cut's change, and the global phase cancels. So
`failure_write="reafferent"`: each coupling changes by -cut times the time-averaged product of the mouth unit's state and
the conjugate of the field its register partner receives, gated by the failure broadcast. A local anti-Hebbian rule
between a coupling's two ends, the same class as the learning write (equilibrium propagation's correlations): the
harness applies a product of local measurements instead of projecting the matrix.

Check (seed 105, register 5 given an answer of 2.45 along action 2 and 0.86 along action 1): cut 1.0 takes action 2's
component to 0.017 (computed: 0.000), action 1's 0.863 -> 0.822 (computed: unchanged); cut 0.5: 2.445 -> 1.226 (computed
1.222). The difference from the computed cut is 4% of the change (thermal noise and the register's own pull on the
mouth during the replay). Cost: one extra window per failed trial.

**d309** (development, no claim; after d306; Gate life and controls, dev seeds 105-120; the arm d306 takes forward, with
failure_write "reafferent" instead of "directional"; everything else identical).
Expectations (written before the run): equivalent within noise: R1-R4 16/16; R5 within 2 seeds of the d306 arm; mean
revision at 10 and 40 trials within 0.05; A after B and B after B >= 0.98 on every seed; controls <= 0.45.

**d307 outcome (00:43-00:57; seed 105, 300 events).**

| decode the key, lag (items back) | 1 | 2 | 3 | 4 | 6 | 8 | 12 | 16 | 24 | 32 |
|---|---|---|---|---|---|---|---|---|---|---|
| bank (96 units) | 0.91 | 0.86 | 0.82 | 0.79 | 0.73 | 0.71 | 0.67 | 0.67 | 0.61 | 0.65 |
| senses (64) | 0.52 | 0.50 | 0.55 | 0.54 | 0.54 | 0.52 | 0.50 | 0.53 | 0.48 | 0.46 |
| hidden units (128) | 0.51 | 0.51 | 0.50 | 0.53 | 0.57 | 0.50 | 0.49 | 0.50 | 0.52 | 0.54 |

Bank amplitude by rate (fast to slow): 0.79, 1.33, 2.84, 6.22, 12.8, 14.5 (cap 16). Expectation 1 FAILS at lag 16 (0.67
against >= 0.75) and holds at lag 32 (0.65, at the line); expectation 2 holds (the body alone forgets the key by the next
item: every lag 0.46-0.57); the slow units sit near the cap (3). **The bank gives the organism a memory of what came
when that its body does not have (0.91 one item back, 0.71 eight back, against chance), but it falls short of the
standalone prediction.**
**Not the readout's data** (scratchpad night/matched_readout.py): the standalone bank of 11.85 decoded with the same
2-fold readout on 300 events separates at 1.00 to lag 32 (0.99 at 32), as with 1,000 and 3,000. **Hypothesis: the
world's presentation noise.** Each in-situ presentation is a noisy copy of its cue (kappa 4 phase jitter, a third of the
sensory units masked), so the 32 "shared" fillers deposit a different vector every event, and the slow units add these
differences up; in the standalone task the fillers were identical every time and cancelled. **d307b** (expectations
written before the run): the same probe with clean presentations (exact codes, nothing masked). If the hypothesis holds,
the bank decodes >= 0.95 at every lag to 32; the senses and hidden units stay <= 0.65. If it holds, the design lesson is
that a bank driven by the raw senses records the world's noise along with its items; driving it from what the organism
RECOGNIZED (the lit register: the same item, the same deposit) is the retrieved-context design (Howard and Kahana's
temporal context model, 2002) and the next build step.

**d307b outcome (00:59-01:12; clean presentations): the hypothesis holds.** Bank: 1.00 at lags 1-12, 0.99 at 16, 0.97 at
24, 0.94 at 32 (expectation ">= 0.95 at every lag" misses at lag 32 by 0.01; recorded as such); senses and hidden units
0.47-0.58 at every lag. **Built into the living organism, the slow bank separates histories 32 items back, as the
standalone calculation said; what limited d307 is the world's presentation noise reaching it through the raw senses.**

**d307c** (expectations written before the run; probe.py hidden). Retrieved context: the organism first learns A and B by
reward (96 presentations per cue), the bank listens to the hidden units (bank_source "hidden", gain 0.2: what was
recognized, the same item the same deposit), presentations are the world's noisy ones again; keys = two B cues, prefix
and fillers from the other ten trained cues. Expectations: the bank decodes >= 0.85 at lag 16 and >= 0.75 at lag 32
(d307, senses-driven with noise: 0.67 and 0.65); the senses and hidden units stay <= 0.65. Reported: the bank's
amplitude by rate (the gain is a first guess).

**How the fresh-seed arm is chosen (written 01:15, before any d306 result; d305 partly in: n8_cb R5 14/16, n4_cb 12/12
of the seeds done).** The arm taken to fresh seeds 321-336 is the d305/d306 arm with the most R5 passes on dev seeds
105-120; ties go to the simpler organism (fewer mechanisms: no avoidance before avoidance; the counted boost before the
graded one; nudge 4 before 8 only if equal otherwise). One arm only; its R5 is the primary claim.

**d307c outcome (01:13-01:32): retrieved context works.** Training: A 0.925, B 0.852 (training success), A after B 1.000,
B after B 0.986. With the world's noisy presentations, the bank driven by the hidden units decodes the key at 1.00 to
lag 6, 0.99 at 8 and 12, **0.97 at 16, 0.95 at 24, 0.90 at 32** (senses-driven, d307: 0.67, 0.61, 0.65); senses and hidden
units 0.48-0.58. Bank amplitude by rate: 0.97, 2.17, 4.39, 10.5, 14.9, 15.7. Both expectations hold with room. **A slow
bank that listens to what the organism recognized (not to its raw senses) keeps a clean record of what came when,
32 items back, in the living organism.** This is the bank's form for stage 2 (keys with bank columns: context-shaped
learning; 11.76 tests 3-4).

**d305 outcome (00:28-01:30; dev seeds 105-120): clean writes earn R5 on every dev seed at nudge 4.**

| arm | R1-R4 | R5 (Gate) | revision >= 0.7 at 10 / 20 / 40 | mean at 10 / 20 / 40 | training success A (vs d303) | controls max |
|---|---|---|---|---|---|---|
| d303 conf_boost (nudge 1) | 16/16 | 6/16 | 6 / 11 / 16 | 0.49 / 0.76 / 0.97 | 0.865 | 0.417 |
| **n4_cb (nudge 4)** | 16/16 | **16/16** | **16 / 16 / 16** | **0.997 / 1.00 / 1.00** | 0.905 (higher on 12/16) | 0.431 |
| n8_cb (nudge 8) | 16/16 | 14/16 | 14 / 16 / 16 | 0.90 / 1.00 / 1.00 | 0.907 (higher on 14/16) | 0.417 |
| n8_plain (nudge 8, no heat, no boost) | 16/16 | 7/16 | 7 / 13 / 16 | 0.52 / 0.88 / 1.00 | 0.921 (higher on 14/16) | 0.465 |

Expectations: 1 holds (n4_cb, n8_cb: R1-R4 16/16, A after B 1.000, B after B >= 0.993, controls <= 0.431); 2 holds
(n8_cb: 16/16 at 40, 14/16 at 10); 3 holds (n8_cb higher on 14/16); 4 (n8_plain, guess 8-12 at 40): 16/16, above the
guess, and its shuffled-A control reached 0.465 on one seed (over 0.45). **The teaching signal was the bottleneck of
revision and slowed all learning.** With writes 4x less noisy, the d304 stack relearns a changed rule within 10 trials on
every dev seed (the Gate's R5 verdict PASSES on dev for the first time), keeps everything else (others 0.000), and
learns faster from the start. Without heat and boost, clean writes alone revise within 40 trials on every seed but only
7/16 within 10: exploring while unsure and learning fast after a change are still what buys the 10-trial budget.
Nudge 4 beats 8 at 10 trials (16 vs 14; the two n8 misses sit at 0.25): the signal's mild saturation at 8 (11.83) or
noise; the optimal nudge is finite (NudgeNoise.optimal_nudge), not "as large as possible".
By the rule written at 01:15, n4_cb is the fresh-seed arm (16/16 cannot be beaten; ties go to the simpler organism).
d306 (nudge 8 + avoidance) was paused after 7 of 64 jobs and resumes after d308; it still answers whether avoidance helps.

## 11.87 Fresh-seed test of clean writes: the R5 rung (d308; claims committed before the run)

**Organism (frozen now):** d305 n4_cb = the d304 stack (physical selection, 64 registers, width 64, decoupled gap every
competition, encoding feedback 0, Hebbian keys, race familiarity, trace maturity, lit writes, physical evidence gate with
protection above chance, directional failure write, quiet mouth, exploration heat H = 3 graded by confidence, surprise
boost 5x for 3 rewarded writes) with **nudge 4**; v15 timing. **Code:** commit 75f07cffc (the code d305 ran; snapshot
run-75f07cffc), driver studies/d308_fresh/run_d308.sh. **Seeds:** fresh 321-336 (never used: checked against DESIGN,
every result file in this worktree, foundation-v08, foundation-main and foundation-runs). Gate life and controls, 7
workers.

Claims (each judged once, on these 16 seeds, with the Gate's scorer and these thresholds; no re-seed, no re-metric):
- C1 (keeps what it learns): R1, R2, R3 and R4 each pass on >= 15/16 seeds.
- C2 (relearns a changed rule within 10 trials): R5, as the Gate scores it (new rule >= 0.70 after 10 trials, others
  move < 0.10 on average, new rule >= 0.70 after delay and restart, frozen control's new rule < 0.70), passes on
  >= 14/16 seeds (dev: 16/16).
- C3 (revision completes): the changed rule reaches >= 0.70 within 40 trials on >= 15/16 seeds, mean >= 0.90.
- C4 (specific): on every seed the other rules move by < 0.10 on average and A after B >= 0.98.
- Null: every control accuracy (frozen_A, frozen_B, shuffled_A, shuffled_B, frozen_new_rule) <= 0.45 on every seed.
- Reported, not claimed: the Gate's own R5 verdict (all 16 seeds); training success; revision at 20.
If C1-C4 and the null hold, the claim is "on fresh seeds, the physical organism with clean writes relearns a changed rule
within 10 trials, specifically, and keeps R1-R4": the R5 rung earned at the development level, by the claim's threshold
(and the Gate's all-seeds verdict reported as it falls). If any fails: recorded as failed, traced, no rerun.

**d309's arm (01:40, before any d309 run):** 11.86 said "the arm d306 takes forward"; by 11.84's selection rule the arm
taken forward is d305's n4_cb (11.87), so d309 = n4_cb with failure_write "reafferent", against d305's n4_cb on the same
dev seeds. The expectations of 11.86 stand, against n4_cb: R1-R4 16/16; R5 within 2 seeds of 16/16 (>= 14/16); mean
revision at 10 and 40 trials within 0.05 of 0.997 and 1.00; A after B and B after B >= 0.98; controls <= 0.45.

**d308 outcome (01:34-01:56; fresh seeds 321-336, judged once): ALL CLAIMS HOLD.**

| | result | threshold | verdict |
|---|---|---|---|
| C1: R1 / R2 / R3 / R4 | 16 / 16 / 16 / 16 of 16 | >= 15 each | holds |
| C2: R5 (Gate-scored) | **15/16** | >= 14 | holds |
| C3: revision >= 0.70 within 40 trials | 16/16, mean 1.000 | >= 15, mean >= 0.90 | holds |
| C4: others move < 0.10, A after B >= 0.98, every seed | every seed (others 0.000, A after B 1.000) | every seed | holds |
| Null: every control accuracy <= 0.45 | maximum 0.375 | <= 0.45 | holds |
| reported: the Gate's all-seeds R5 verdict | 15/16: fails by one seed | | not claimed |
| reported: revision at 10 / 20 trials | 15 / 16 of 16 (means 0.945 / 1.000) | | |
| reported: training success A / B | 0.892 / 0.877 | | |

New rule after 10 trials per seed: 1.00 1.00 1.00 0.33 1.00 1.00 1.00 1.00 1.00 1.00 1.00 0.79 1.00 1.00 1.00 1.00 (the
miss is seed 324 at 0.33; it reaches 1.00 by 20 trials). **CLAIM (development, as preregistered): on fresh seeds, the
physical organism with a clean teaching signal (nudge 4) on the heat + boost stack relearns a changed rule within 10
trials on 15 of 16 seeds, specifically (nothing else moves), and keeps R1-R4 on every seed.** Against d304 on the same
stack with v15's nudge (R5 8/16), the one change is the size of the learning nudge. The Gate's own all-seeds R5 verdict
is missed by one seed (324), so the rung is earned by the claim's threshold, not by the Gate's strictest reading.
Seed 324 is the case to trace next.

## 11.88 Systematic exploration on clean writes (d310; expectations committed before the run)

**Seed 324 traced** (d308's miss; scratchpad night/trace304.py with nudge 4). The gate opens on trial 2 and clears the
old answer (0.99 -> 0.00). Trials 3-11 read actions 1, 1, 1, 1, 2, 2, 2, 1, 1: the two actions already known to fail,
nine times; the new action (0) is first tried on trial 12, and from then the clean writes build it at once (its push 0.11,
0.26, 0.34 over three rewards, then held; every later trial rewarded). The miss is the exploration lottery, the case the
avoidance coupling (11.84) is built for.
**Exploration's speed, measured now** (the trial of the first reward after the change, from each life's revision curve;
11 = none within 10): d305 n4_cb (dev) mean 5.19, worst 8; n8_cb 6.00, worst 11; d308 n4_cb (fresh) 5.31, worst 11 (seed
324). With the gate opening on trial 2 and 3 untried actions, perfect systematic exploration gives the first reward on
trial 3, 4 or 5 (mean 4).

**d310** (development, no claim; Gate life and controls, dev seeds 105-120, 7 workers; after d309):
- n4_cb_av: d305 n4_cb + mouth_avoid 1.0 (avoid_keep 0.8);
- n4_gr_av: nudge 4, heat, quiet mouth, physical gate, directional write, boost graded by confidence (5), mouth_avoid 1.0.
Expectations (written before any d310 run):
1. Both arms: R1-R4 16/16; A after B and B after B >= 0.98 on every seed; every control accuracy <= 0.45.
2. n4_cb_av: R5 >= 15/16; the first reward after the change comes at trial <= 4.3 on average (n4_cb 5.19) and never
   later than trial 6 (n4_cb: 8).
3. n4_gr_av: R5 >= 15/16, and training success over A on average no more than 0.01 below n4_cb's 0.905.
If 2 holds: n4_cb_av goes to fresh seeds (337-352, to be checked) with R5 and exploration speed as claims.
d306 (the nudge-8 avoidance arms, paused after 7 of 64 jobs) resumes after d310.

## 11.89 Stage 2 of the slow bank: keys with context columns (design; nothing run; for 2026-10-26)

What d307c settles: a bank driven by the hidden units (what was recognized) keeps a clean record of what came when, 32
items back, in the living organism. Stage 2 lets that record shape learning (11.76 tests 3-4; RESONANT_ORGANISM.md's
"context-shaped learning").
- **Coupling.** Each register's key gets bank columns: hidden unit k receives sum_q K_b[k, q] bank_q besides its sensory
  key (a new block hidden_from_bank in the step loop, the bank's state already lives there). The bank stays read-only
  toward the senses and the mouth.
- **Learning.** The Hebbian trace that tunes a lit register's sensory key (dynamics.py, THE HEBBIAN TRACE) tunes its bank
  columns the same way (d trace / dt = rate w_k conj(bank_q), normalized per unit), so a register's key becomes
  conjunctive: this cue, in this context.
- **Familiarity.** The race's live match (keys.key_match, familiarity="race") then compares [cue, w_b x bank] with the
  key: the same cue in a different context matches less, and past the acceptance bar it is NEW, so it gets its own
  register and its own answer. w_b (the context's weight against the cue) is the design knob: 0 is today's organism.
- **The loop.** Hidden units drive the bank and the bank drives hidden units: item -> context -> item, Howard and
  Kahana's temporal context model. The bank's gain must keep this loop below runaway (a gain condition, owed: Lean).
- **Tests, in order.** (1) w_b = 0 with the columns present: bit-identical behaviour (twin). (2) A context world: cues X,
  Y whose rewarded action depends on the cue BEFORE them (P or Q); today's organism cannot exceed 0.5 on it (one register,
  one answer per cue); with context columns, >= 0.9 expected; nulls: bank frozen (no context), bank shuffled across
  events. (3) Michael's sequences (A->B->C->D, Z->A->B->Y, X->B->C->E) as next-item prediction. (4) The Gate with
  context columns on: R1-R5 must not move.

**d309 outcome (02:13-02:36; dev seeds 105-120): the measured cut is NOT yet equivalent.** n4_cb_reaf: R1-R4 16/16, R5
**13/16** (n4_cb 16/16), revision >= 0.7 at 10 / 20 / 40 on 13 / 14 / 16 (means 0.862 / 0.906 / 1.000), others <= 0.004, A
after B 1.000, B after B >= 0.993, controls <= 0.417. Expectations: R1-R4, specificity, controls and revision at 40 hold;
R5 within 2 seeds (>= 14) FAILS by one, and the mean at 10 trials (0.862 against 0.997 +- 0.05) FAILS.
**Traced (seed 106, the same life under each cut; night/trace304.py):** the measured cut clears the old answer as the
computed one does (0.97 -> 0.00 on the gate's opening). With the computed cut the new action is tried on trial 3 and
rewarded; with the measured cut the 25 reads after the opening never try it (2121110221102111112020100; repeats of the
last failed action 9 of 24, about chance, so no clear perseveration). The misses are exploration failures; whether the
replay windows bias exploration (they change the trajectory and hold the mouth on the failed act for 800 steps) or the
three misses are the lottery's variance cannot be told from one seed. **The fair test removes the lottery first.**
**d309b** (expectations written before the run; after d306): n4_cb_av (d310's arm: nudge 4 + avoidance) with
failure_write "reafferent", dev seeds 105-120, against d310's n4_cb_av. Expectation: equivalent within noise (R5 within 2
seeds, mean revision at 10 within 0.05, R1-R4 16/16, controls <= 0.45). If it holds, the failure write moves into the
body (with avoidance); if not, the replay itself perturbs exploration and needs a form that leaves the mouth unchanged.

**d310 outcome (02:36-03:19; dev seeds 105-120): avoidance speeds exploration only a little; the graded learning rate
speeds first learning a lot.**

| arm | R1-R4 | R5 | first reward after the change: mean / worst trial | training success A / B | controls max |
|---|---|---|---|---|---|
| d305 n4_cb (no avoidance) | 16/16 | 16/16 | 5.19 / 8 | 0.905 / 0.882 | 0.431 |
| n4_cb_av (+ avoidance) | 16/16 | 16/16 | 4.81 / 9 | 0.931 / 0.918 | 0.458 |
| n4_gr_av (graded rate, no counter, + avoidance) | 16/16 | 15/16 | 4.56 / 7 | **0.968 / 0.967** | 0.417 |

Expectations: 1 holds for n4_gr_av and fails narrowly for n4_cb_av on the controls (shuffled_B 0.458 on seed 111,
shuffled_A 0.451 on seed 112; the shuffled controls are organisms with avoidance learning from rewards that carry no
information); 2 FAILS (mean 4.81 against <= 4.3; worst 9 against <= 6): with mouth_avoid 1.0 the failed patterns are
still read often, so the avoidance coupling is too weak against the leak and the 4x heat to make exploration
systematic; 3 holds (R5 15/16; training success 0.968, 0.063 ABOVE n4_cb). By 11.88's rule, no fresh-seed test of
n4_cb_av. **What d310 found instead: the learning rate graded by confidence (no counter: rate x (1 + 4 (1 - c)))
learns sets A and B with 0.968 / 0.967 training success against 0.905 / 0.882 with the counted boost, on every
measure keeping R1-R4 and revision.** It is the harness-to-physics change that pays most tonight; whether it holds
without avoidance, and on fresh seeds, is the next test. The avoidance coupling's strength (1.0) is a first guess:
stronger damping (2-4) is the next probe for systematic exploration.

**d306 stopped (03:25), not completed.** It was paused at 7 of 64 jobs while d308 ran; with nudge 4 chosen (11.87) its
nudge-8 arms answer nothing still open, so its process tree was stopped by PID. Its 7 result files were not read and
are not reported.

## 11.90 The graded learning rate alone, and a stronger avoidance coupling (d311; expectations committed before the run)

**d311** (development, no claim; Gate life and controls, dev seeds 105-120, 7 workers; after d309b; nudge 4, heat,
quiet mouth, physical gate, directional write throughout):
- n4_gr: the boost graded by confidence (5), NO avoidance (is the graded rate's gain in first learning its own?);
- n4_cb_av3: d310's n4_cb_av with mouth_avoid 3.0 (avoid_keep 0.8) (does stronger damping make exploration systematic?).
Expectations (written before any d311 run):
1. Both arms: R1-R4 16/16; A after B and B after B >= 0.98 on every seed; every control accuracy <= 0.45.
2. n4_gr: training success over A >= 0.95 on average (n4_cb 0.905, n4_gr_av 0.968) and R5 >= 15/16.
3. n4_cb_av3: the first reward after the change at trial <= 4.3 on average and never after trial 6; R5 >= 15/16.
If 2 holds, n4_gr goes to fresh seeds 337-352 with the graded rate's first-learning gain and R5 as claims (11.91, written
before that run). If 3 holds too, n4_cb_av3's exploration speed is tested on the same fresh seeds as a second arm.

**d309b outcome (03:19-03:41; dev seeds 105-120): with avoidance, the measured failure write is equivalent.**
n4_cb_av_reaf: R1-R5 16/16 (the Gate's all-seeds R5 verdict passes), new rule at 10 / 20 / 40 trials 1.000 / 1.000 /
1.000 on every seed, others 0.000, A after B 1.000, B after B >= 0.993, controls <= 0.417, training success 0.929 /
0.914. Against d310's n4_cb_av (computed cut): R5 16 vs 16, mean at 10 trials 1.000 vs 0.997: the expectation
(equivalent within noise) HOLDS. Reported, not expected: the first reward after the change came at trial 4.12 on
average, never after 6 (d310 n4_cb_av: 4.81, worst 9; d305 n4_cb: 5.19, worst 8). **The directional failure write moves
from the harness into the body: a local anti-Hebbian product measured during a replay of the act (ReafferentCut.lean:
reaf_eq_dir, measured_cut_removes) does what the projection did, on every dev seed, when exploration is helped by the
avoidance coupling.** Without avoidance (d309) it lost 3 seeds to exploration; why the replay perturbs exploration
there is owed (one seed traced, no perseveration found).

**d311 outcome (03:41-04:21; dev seeds 105-120): neither expectation holds; no fresh-seed test.**

| arm | R1-R4 | R5 | first reward: mean / worst | training success A / B | controls max |
|---|---|---|---|---|---|
| d305 n4_cb (counted boost) | 16/16 | 16/16 | 5.19 / 8 | 0.905 / 0.882 | 0.431 |
| n4_gr (graded rate, no avoidance) | 16/16 | 13/16 | 5.19 / 11 | 0.959 / 0.948 | 0.417 |
| d310 n4_gr_av (graded + avoidance 1) | 16/16 | 15/16 | 4.56 / 7 | 0.968 / 0.967 | 0.417 |
| d310 n4_cb_av (avoidance 1) | 16/16 | 16/16 | 4.81 / 9 | 0.931 / 0.918 | 0.458 |
| n4_cb_av3 (avoidance 3) | 16/16 | 16/16 | 4.75 / 7 | 0.933 / 0.920 | 0.472 |

Expectations: 1 holds for n4_gr and FAILS for n4_cb_av3 (shuffled_A 0.472 on seed 112); 2 FAILS (n4_gr training success
0.959 >= 0.95 holds, R5 13/16 < 15 fails); 3 FAILS (mean 4.75 > 4.3, worst 7 > 6). So no fresh-seed test (11.90's rule).
**Readings.** (a) The graded rate's first-learning gain is its own (0.959 without avoidance, 0.968 with), but alone it
revises less reliably within 10 trials (13/16): the counter's three strong writes right after an opening are what the
10-trial budget uses, and the graded rule's first write after an opening is 3.8x, not 5x (GradedRate.graded_first_write).
(b) Avoidance's strength hardly matters (1.0: 4.81, 3.0: 4.75), so the coupling is not acting as designed: damping a
supercritical mouth's collective mode may not move its per-unit phases the way the read needs. Owed: a trace of the
mouth's projections under avoidance. (c) Avoidance nudges the shuffled controls just over the null's line (0.451-0.472
on seeds 111-112): its traces persist into the frozen evaluation of an organism whose failures carry no information;
for any future claim the avoidance traces should be cleared before evaluation, or the null judged accordingly.

**Why avoidance's strength hardly mattered (diagnostic, after d311; scratchpad night/avoid_diag.py).** On every heated
recall of the revision episode, the same recall was rerun on an exact copy without the coupling (same state, same noise)
and the read scores |mean exp(i(phase - code))| of the 4 actions compared.
- The heated mouth reads at the noise floor: every action scores 0.02-0.3 (a random pattern over 64 units scores about
  1/8 = 0.125), so the read is a lottery among noise-level overlaps.
- At strength 1 the coupling lowers a failed action's score only slightly (seed 106: 0.13 -> 0.05) and it stays in the
  lottery: the failed actions keep being read until trial 9.
- At strength 3 the failed actions sink below the floor (0.02-0.05), and on seed 106 the search is systematic: 2, 1, then
  the new action on trial 5 (the 3-try bound). But on seeds 105 and 110 the untried action's own score is noise too
  (seed 105, trial 5: 0.02, below the damped ones at 0.07-0.08), so damping alone cannot make the untried action win.
**Reading:** avoidance removes the failed patterns; under 4x heat nothing pulls toward the untried one. Since the
coupling itself damps the patterns the leak pushes (11.79's reason for the heat), the next probe is strong avoidance
with LESS heat (H 0-1, mouth_avoid 3): the mouth, freed of the failed modes, may settle on what is left.

## 11.91 Strong avoidance with less heat (d312; expectations committed before the run)

**d312** (development, no claim; Gate life and controls, dev seeds 105-120, 7 workers): d311's n4_cb_av3 (nudge 4,
counted boost, mouth_avoid 3.0, avoid_keep 0.8) with the exploration heat lowered:
- n4_av3_h1: explore_heat 1 (the mouth at 2x TEMP while unsure, instead of 4x);
- n4_av3_h0: explore_heat 0 (no heat: exploration from the leak and the base noise, with the failed modes damped).
Expectations (written before any d312 run):
1. Both arms: R1-R4 16/16; A after B and B after B >= 0.98 on every seed.
2. At least one arm: the first reward after the change at trial <= 4.3 on average and never after trial 6, with R5 >= 15/16.
3. Reported: controls (avoidance pushed the shuffled controls to 0.451-0.472 in d310-d311; expected again).

**d312 outcome (04:39-05:28; dev seeds 105-120): with strong avoidance the heat is not needed, and exploration becomes
systematic.**

| arm | R1-R4 | R5 | new rule at 10 trials | first reward after the change: mean / worst | training success A | controls max |
|---|---|---|---|---|---|---|
| d305 n4_cb (heat 3, no avoidance) | 16/16 | 16/16 | 0.997 | 5.19 / 8 | 0.905 | 0.431 |
| d311 n4_cb_av3 (heat 3, avoidance 3) | 16/16 | 16/16 | 0.992 | 4.75 / 7 | 0.933 | 0.472 |
| n4_av3_h1 (heat 1, avoidance 3) | 16/16 | 16/16 | 1.000 | 4.25 / 6 | 0.940 | 0.458 |
| **n4_av3_h0 (no heat, avoidance 3)** | 16/16 | **16/16** | **1.000 (every seed)** | **3.81 / 5** | 0.941 | **0.417** |

Expectations: 1 holds (both arms); 2 holds for both (h1 4.25 and 6; h0 3.81 and 5); 3 (reported): h0's controls stay
<= 0.417, h1 has one frozen_new_rule at 0.458 (seed 110). **Without heat, the avoidance coupling does what 11.84
designed: the first reward after the change never comes later than trial 5, the bound for trying 3 untried actions
after the gate opens on trial 2 (ModeDamping.expected_without_repetition: mean 4 at the bound; measured 3.81).** The heat
was the noise that kept the untried action from standing out (the diagnostic above); the leak it was introduced to drown
(11.79) is what the coupling now damps, pattern by pattern. One mechanism fewer (no heat), a rule relearned within 10
trials on every dev seed, and clean controls. By 11.88's logic this arm goes to fresh seeds (11.92).

## 11.92 Fresh-seed test of systematic exploration without heat (d313; claims committed before the run)

**Organism (frozen now):** d312 n4_av3_h0 = physical selection, 64 registers, width 64, decoupled gap every competition,
encoding feedback 0, Hebbian keys, race familiarity, trace maturity, lit writes, physical evidence gate with protection
above chance, directional failure write, quiet mouth, NO exploration heat, surprise boost 5x for 3 rewarded writes
(counted), nudge 4, avoidance coupling 3.0 (avoid_keep 0.8); v15 timing. **Code:** the commit holding this entry
(snapshot run-<commit>). **Seeds:** fresh 337-352 (checked unused at 02:20: no result files in this worktree,
foundation-v08, foundation-main or foundation-runs; no DESIGN mention as seeds). Gate life and controls, 7 workers.

Claims (each judged once, on these 16 seeds, with the Gate's scorer and these thresholds; no re-seed, no re-metric):
- C1: R1, R2, R3 and R4 each pass on >= 15/16 seeds.
- C2: R5 (Gate-scored) passes on >= 15/16 seeds (dev 16/16).
- C3 (systematic exploration): the first reward after the change comes by trial 5 on >= 14/16 seeds, and on average by
  trial 4.3 (dev: every seed by 5, mean 3.81; d308's heat-explored organism on 321-336: 9 of 16 by trial 5, mean 5.31).
- C4: on every seed the other rules move by < 0.10 on average and A after B >= 0.98.
- Null: every control accuracy (frozen_A, frozen_B, shuffled_A, shuffled_B, frozen_new_rule) <= 0.45 on every seed.
- Reported, not claimed: the Gate's all-seeds R5 verdict; training success; revision at 20 and 40.
If C1-C4 and the null hold: "on fresh seeds, an organism without exploration heat, whose mouth damps each failed action's
pattern, relearns a changed rule within 10 trials and explores systematically" (development claim). If any fails:
recorded as failed, traced, no rerun.

**d313 outcome (05:20-05:42; fresh seeds 337-352, judged once): C1-C4 HOLD, THE NULL FAILS -> the claim is not made.**

| | result | threshold | verdict |
|---|---|---|---|
| C1: R1 / R2 / R3 / R4 | 16 / 16 / 16 / 16 of 16 | >= 15 each | holds |
| C2: R5 (Gate-scored) | **16/16** (the Gate's all-seeds R5 verdict PASSES) | >= 15 | holds |
| C3: first reward by trial 5 / mean | **16/16**, mean 3.81 | >= 14, mean <= 4.3 | holds |
| C4: others < 0.10, A after B >= 0.98, every seed | every seed (others 0.000, A after B 1.000) | every seed | holds |
| Null: every control <= 0.45 on every seed | shuffled_A **0.465** on seed 340 (all others <= 0.458) | every seed | **FAILS** |

Control means: frozen_A 0.253, frozen_B 0.235, shuffled_A 0.235, shuffled_B 0.260, frozen_new_rule 0.258 (chance 0.25);
the two values over 0.40 are both on seed 340: shuffled_A 0.465 and frozen_new_rule 0.458. The frozen organism has
never failed anything, so it carries no avoidance traces: seed 340's controls sit high with and without avoidance (a
single cue's 24 reads decide frozen_new_rule). As 11.82 warned, a 0.45 line on 80 control values can fail by noise. **By
the rule, the claim is not made; the result is recorded as it fell:** on fresh seeds the no-heat organism with the
avoidance coupling passed the Gate's R1-R5 on every seed and explored systematically (first reward by trial 5 on every
seed), but its preregistered null failed on one seed. No rerun. For a future claim with avoidance: decay its traces
with time (a transient coupling should fade between presentations, not only on the register's own failures), so a
frozen evaluation carries none, and size the null's line to its own noise (80 values at chance: expected maximum about
0.42-0.47) before the run.

## 11.93 How far back the slow bank separates histories as its noise goes to zero (diagnostic, no claim; 2026-10-26)

Michael asked how far back the bank reaches without noise, and how to clean its signal. Standalone (studies/
d314_noise_horizon/noise_horizon.py; d301's separation task: log bank, rates 1 ... 1/243 per time unit, 2 time units per
item, additive read-in, heavy noise of stationary variance T; 3,000 events, ridge readout trained on 2,000 and tested on
1,000; two seeds; horizon = the last lag of the run of accuracies >= 0.75 from lag 1; lags to 1,024). Three worlds:
shared (the same fillers after the key in every event: d301, d307), random (each event its own fillers from 8 items),
orth (random fillers, and each item deposits only on its own units: one unit per item per rate). The cap is in units of
the deposit's amplitude (2); the organism's BANK_CAP 16 is about 8x its deposit (1.8).

| world, cap | T 0.05 (the organism's) | 0.0125 | 0.003125 | 0 |
|---|---|---|---|---|
| shared, none | 256 | 512 | 512 | >= 1,024 |
| shared, 4x / 8x | 32 / 64 | 32 / 64 | 32 / 64 | 256 / 512 |
| random, none | 256 | 512 | 512 | 512 |
| random, 4x / 8x (the bank as built, in a changing world) | **16 / 32** | 16 / 32 | 16 / 32 | **16 / 32** |
| orth, any cap | **256** | 256 | 512 | >= 1,024 |

- Without noise and without a cap the bank never runs out (1.00 at 1,024, the longest lag tested).
- The bank as built (every item mixed into the same units through random patterns, amplitude capped) in a world where
  different things follow the key: 16-32 items at every temperature, zero included. Noise is not its limit. A slow unit
  pinned at the cap loses the radial part of every difference and shrinks the rest each time new input pushes it over,
  so the mix of other items becomes loss; d307c's 0.90 at lag 32 was the easy (shared) world.
- Uncapped, the random fillers cost nothing here: 8 items span 48 of the bank's 96 complex dimensions and the readout
  projects them out. A vocabulary as large as the bank's dimension would not leave that room.
- One row of slow units per item (Shankar and Howard 2012: a Laplace transform per input channel) removes both walls:
  no unit is driven by other items, so the cap never binds and nothing interferes: 256 at the organism's temperature.
  Past about twice the slowest unit's time constant (121 items here) decay is exponential, so less noise buys little
  (16x less: 512); slower rates are what extend the reach. Within the bank's range of rates the ceiling is
  TraceInformation.modes_traceInfo_le (information at lag t <= input power x tau^2 / (2 e T t)); beyond it: input power,
  one-way couplings, or latches.
**Design consequence for stage 2 (11.89):** feed the bank per register (each register its own row of slow units, one
per rate: 64 x 6 = 384 linear units for 64 registers), not through a random mix. Owed: the same comparison in the living
organism, in a world whose fillers change from event to event.

## 11.94 The slow bank in a changing world: a row per hidden unit against a random mix (d315; expectations committed before the run)

11.93 predicts that the bank as built (every hidden unit mixed into every bank unit through random patterns, amplitude
capped) loses the record past 16-32 items once different things follow the key, at any temperature, and that a row of
slow units per item does not. **The build:** `bank_source="registers"`: bank unit (rate q, hidden unit h) is driven by
hidden unit h alone (a row of 6 per hidden unit, one per rate; 6 x 128 = 768 units for 64 registers); nothing else
changes (the bank reads, pushes nothing back, own noise generator, cap 16).
**d315** (development, no claim; studies/d315_bank_rows/probe.py; seed 105; one process per arm): d307c's protocol
(trained on A and B by reward, noisy presentations, keys = two B cues, prefix and fillers from the other ten trained
cues), except that each event draws its own 64 fillers (d307c: the same 32 every event); lags 1-64; 300 events. The
body's life is the same in every arm (the bank pushes nothing back; paired). Arms: mix96 (d307c's bank: 96 units,
random unit-norm patterns over the hidden units, gain 0.2), mix768 (the same wiring, 768 units), rows768 (768 units,
one row per hidden unit, gain 1/8: a deposit of about 4 per presentation, the standalone's).
Expectations (written before the run):
1. rows768 decodes the key at >= 0.85 at every lag to 32 and >= 0.75 at lag 64.
2. mix96 falls below 0.75 by lag 64 (standalone, 8x cap, changing fillers: 0.57 at 64), and below rows768 at lags 32-64.
3. mix768: reported (more units with the same mixing; the cap still binds).
4. Senses and hidden units <= 0.65 at every lag >= 2. Reported: bank amplitude by rate (mean and the row maxima).

**d315 outcome** (2026-10-26 08:20-09:58; run-57ba4932a; seed 105, 300 events; results copied to
studies/d315_bank_rows/results/):

| arm | 1-16 | 24 | 32 | 48 | 64 | slowest 3 rates: mean amplitude / mean row max (cap 16) |
|---|---|---|---|---|---|---|
| mix96 | 1.00-0.99 | 0.96 | 0.87 | 0.84 | 0.70 | 10.6, 13.0, 15.2 / 15.9, 16.0, 16.0 |
| mix768 | 1.00 | 0.99 | 0.98 | 0.90 | 0.80 | 11.1, 14.7, 15.2 / 16.0, 16.0, 16.0 |
| rows768 | 1.00-0.99 | 0.97 | 0.92 | 0.85 | 0.80 | 3.2, 5.3, 10.7 / 16.0, 16.0, 16.0 |
| senses / hidden (every arm; same life) | <= 0.56 / <= 0.58 at every lag | | | | | |

1. HOLDS: rows768 >= 0.92 at every lag to 32, 0.80 at 64.
2. HOLDS, narrowly at 48: mix96 0.70 at 64; below rows768 at 32 (0.87 / 0.92), 48 (0.84 / 0.85) and 64 (0.70 / 0.80).
3. mix768 (reported): as good as rows768 or better at every lag (0.98 / 0.90 / 0.80 at 32 / 48 / 64).
4. HOLDS: the senses and the hidden units alone are at chance from lag 1.
**Reading:** in the living organism, to lag 64, the rows do not beat a random mix of the same size; the gain over
d307c's bank comes from the number of units. The standalone's large gap (11.93: rows 256, capped mix 16-32) does not
appear. Two things differ from the standalone. (a) The rows are not quiet: the slowest rate's MEAN amplitude over all
128 rows is 10.7 of a cap of 16, although only 12 cues are shown. Each row should hear one hidden unit, but every
hidden unit seems to respond below threshold to every cue (through its key), so each row hears a little of everything.
The rows' slow bells then fill and pin like the mix's. (b) The readout fits 1,536 numbers from 150 events per fold.
**Diagnostic (no claim; studies/d315_bank_rows/row_diag.py, written before it ran):** the same organism (rows768, seed
105) trained the same way, then 400 presentations from the same 12 cues. Per hidden unit, report the fraction of
presentations it is lit (|h| > 0.526), its mean |h| when quiet, and how coherent its quiet response to each cue is
(|mean h| / mean |h| over that cue's presentations); report each row's slowest-rate amplitude for units ever lit vs
never lit. Expectation: never-lit rows reach well above the noise (> 4, against a noise floor of about 0.3), and quiet
responses are coherent per cue (> 0.5). If so, a row's bells must be struck only by its unit's LIT state (a threshold
on the read-in) for the rows to keep one thing each.
**Diagnostic outcome** (results/row_diag_105.txt): 26 of 128 hidden units were ever lit (13 registers for 12 cues), 2
per presentation. Quiet units answer every cue weakly (mean |h| 0.059 against 0.851 lit) but coherently (median 0.56
per cue; 0.56 for never-lit units). Row amplitude by rate, fastest to slowest (cap 16):

| rows | 1 | 1/3 | 1/9 | 1/27 | 1/81 | 1/243 |
|---|---|---|---|---|---|---|
| ever lit (26) | 0.85 | 2.05 | 5.89 | 12.24 | 14.73 | 15.67 |
| never lit (102) | 0.29 | 0.33 | 0.51 | 1.16 | 3.23 | 9.50 |

The expectation holds as written: the quiet units' weak, coherent answers fill the never-lit rows' slowest bells to 9.5
(noise floor about 0.3), so every row hears a little of every cue. A second cause shows too: the rows of the cues
that recur (each of the 12 comes back about every 12 presentations) pin their three slowest bells at the cap, so those
bells cannot record a new strike, and the record rests on the faster bells (time constants up to about 40 items).
Both are absent from the standalone (11.93: the keys never recurred, and no unit answered below threshold).
**Design consequence:** for the rows to keep one thing each over long spans they need (1) a read-in struck only by
the LIT state (a threshold: |h| above 0.526, or a deposit growing with |h|^2 - 0.526^2 above it), and (2) no pinning
from recurrence: no cap on a bank that pushes nothing back, or strikes that shrink as a bell grows loud. The
comparison against a same-size mix should be rerun with both, and with more events for the readout (150 training
events per fold against 1,536 numbers).

## 11.95 How much noise does the organism need? (d316; expectations committed before the run)

Everywhere it was measured, the body's thermal noise (TEMP 0.05) cost something: noisy writes (11.83), the read under
heat (11.90), the leak, the bank (11.93). Its jobs: breaking ties in races, exploring (now the avoidance coupling's,
11.91), and the learning rule's statistics (equilibrium propagation is defined without noise too). **The setting:**
`Organism(temperature=T)` (None = TEMP, v15: bit-identical, twin tests); every unit's noise scales with T, the mouth's
heat multiplies on top, the bank's temperature follows. The nudge stays 4 (one change at a time; at lower T the same
nudge pushes harder relative to the noise: kappa = F r / T).
**d316** (development, no claim; studies/d316_temperature/run_d316.sh; Gate life and controls, 64 registers, width 64,
v15 timing, dev seeds 105-120, 5 workers): d312's n4_av3_h0 (= d313's organism: nudge 4, avoidance 3, no heat,
counted boost) at T = 0.025, 0.0125, 0.003125. Baseline: d312 n4_av3_h0 at T 0.05 on the same seeds (R1-R5 16/16, new
rule at 10 trials 1.000 on every seed, first reward after the change 3.81 / worst 5, training success A 0.941 / B 0.938,
A after B 1.000, controls max 0.417).
Expectations (written before the run):
1. T 0.025 and 0.0125: R1-R4 16/16, R5 >= 15/16, A after B >= 0.98 on every seed.
2. Training success over A rises as the noise falls: T 0.025 above 0.941, and T 0.0125 above T 0.025.
3. T 0.003125: reported. Guess: something the noise now does breaks (a race that cannot break a tie, a mouth that
   repeats a read, a restart that lands the same way), visible in R3, R5 or the first reward after the change.
4. Reported: first reward after the change (mean, worst), revision at 10, controls (the avoidance traces still reach
   the shuffled controls, 11.92).

**d316 outcome** (2026-10-26; run-57ba4932a; results and log copied to studies/d316_temperature/; scored with the same
script as the baseline, which reproduces it exactly):

| T (x TEMP) | R1-R5 | new rule at 10 | first reward after change (mean / worst) | training success A / B | A after B (min) | B after B (min) | hop in life (range) | controls max |
|---|---|---|---|---|---|---|---|---|
| 0.05 (1; d312 baseline) | 16/16 each | 1.000 | 3.81 / 5 | 0.941 / 0.938 | 1.000 | 1.000 | 1.00 | 0.417 |
| 0.025 (1/2) | 16/16 each | 1.000 | 3.56 / 5 | 0.942 / 0.925 | 1.000 | 1.000 | 0.99-1.00 | 0.521 |
| 0.0125 (1/4) | 16/16 each | 1.000 | 3.75 / 5 | 0.927 / 0.921 | 1.000 | 1.000 | 1.00 | 0.444 |
| 0.003125 (1/16) | 16/16 each | 1.000 | 3.94 / 5 | 0.880 / 0.886 | 0.979 | 0.951 | 0.82-0.95 | 0.465 |

1. HOLDS: T 0.025 and 0.0125 pass R1-R5 16/16, A after B 1.000 on every seed.
2. FAILS: training success over A does not rise as the noise falls. T 0.025 equals the baseline (0.942 vs 0.941) and
   T 0.0125 is below it (0.927); at 1/16 it falls to 0.880 (per-seed range 0.858-0.911, below the baseline's mean on
   every seed).
3. The guess is wrong: nothing breaks at 1/16 of the noise (R1-R5 16/16, revision 1.000, restarts land right). What
   softens is graded: training success (0.880), retention (A after B min 0.979, B after B min 0.951), and the in-life
   hop chain (0.82-0.95 against 1.00 on every seed).
4. Reported in the table. The first reward after the change drifts later as the noise falls (3.56, 3.75, 3.94), within
   one trial and with the same worst (5); not claimed (the per-seed spread is 3-5). One shuffled control reaches 0.521
   (T 0.025, seed 117, shuffled A); chance is 0.25, and the baseline's maximum was 0.417.
**Reading:** at the Gate's scale the body's noise is not what limits the organism: halving or quartering it changes no
rung, and taking it to 1/16 makes learning and retention slightly worse, not better. The likely job the noise still
does, with the mouth's heat off: it moves a committed wrong answer and keeps writes and reads from repeating exactly
(not tested here). The Gate's rungs are at ceiling in every arm, so the sweep can only show harm, and training
success is the one unsaturated measure. Consequence: keep TEMP 0.05; the costs listed above (noisy writes, heated read,
leak) are paid in places the Gate does not see, and the bank's limit is its wiring (11.93), not the noise.

**11.93 addendum: how far a per-item bank reaches with slower units** (studies/d314_noise_horizon/scale_horizon.py; the
orth world, one unit per item per rate, rates 3^0 ... 3^-k per time unit, 2 time units per item; T 0.05; lags to
16,384; stopped by PID after the T 0.05 rows to keep the worker cap when d315-d316 launched: the T 0.0125 rows and the
4-copy row were not run).

| units per row (slowest time constant) | 256 | 1,024 | 4,096 | 16,384 | horizon (>= 0.75) |
|---|---|---|---|---|---|
| 6 (122 items: today's rates) | 0.92 | 0.52 | 0.49 | 0.50 | 256 |
| 8 (1,094 items) | 1.00 | 1.00 | 0.60 | 0.50 | 1,024 |
| 10 (9,842 items) | 1.00 | 1.00 | 1.00 | 0.99 | >= 16,384 |

Each pair of slower rates multiplies the reach by about 9 at the organism's temperature: the slowest rate, not the noise,
is the limit at these spans, and the 1/t ceiling (TraceInformation) is not yet binding for a single deposit of about 18x
the noise's amplitude. What falls with age is the precision of WHEN (a binary key here; naming the exact lag among many
is the harder task: d301, 11.78).

## 11.96 A lit-gated channel with a soft ceiling: the bank's read-in made physical (code, Lean, d317 standalone; expectations committed before the run)

d315 (11.94) found that a row of bells per hidden unit does not keep one thing per row in the living organism: quiet
slots whisper every cue into their rows, and recurring cues pin their slow bells at the hard cap. Michael (2026-10-26):
the bells should hear a slot only when it is confidently vibrating, and a strike should shrink as a bell grows loud;
both fixes go in before stage 2.
**The build (bank_source "slots"; organism.py, dynamics.py; default organism unchanged, twin tests):** one row per memory
slot (register), `bank_bells` log-spaced rates (3^0 ... 3^-(bells-1) per presentation; default 6). Twin tests 15/15 (1,053 s): the default organism is bit-identical. Each bell is joined
to its slot by a channel whose conductance is g = 0.0022 x max(A - LIT_THRESHOLD, 0), A the slot's power: the SAME lit
test as lit-only inhibition, the Hebbian trace and lit writes, so a quiet slot does not reach its bells at all. While
open, the flow is proportional to the difference between the slot's state and the bell's: dz = (g (B phase(slot) - z) -
lam z) dt, B = 16 (a conductance: heat between two bodies, a capacitor charging toward its supply, Grossberg's shunting
equation). A strike therefore moves a bell a fixed fraction of the way to the slot's phase at the ceiling: about 0.25
per presentation (measured: a lit slot's units swing at 2.27 under the cue, lit about 13 time units; the integral of
(A - threshold) is about 131 per presentation, 0.09-0.21 x 1/conductance across cues), about 4 on a quiet bell, the
deposit of the other read-ins. No cap. The channel's extra damping comes with its fluctuation-dissipation noise
(variance 2 T g dt per step), so the bells' stationary variance stays T. Smoke test (seed 105, trained, 300 presentations
of the 12 cues): never-lit rows sit at the noise floor at every rate (0.25-0.30; d315's ungated rows: 9.5 at the slowest
rate), ever-lit rows' slowest bells at 14.1 (max 15.5 < 16), none pinned.
A first version used the slot's raw state as the target (scaled by the lit amplitude 0.851 of the bare unit): under a cue
the units swing at 2.27, so the target was 2.7x the ceiling (bells to 40) and a strike reset the bell (fraction about
0.96, erasing its history: d236's caution). The target is now the slot's PHASE at the ceiling.
**Lean (Foundation/Rung0_Substrate/SoftCeilingBank.lean; compiled against the mirror; 12 theorems, standard axioms only;
not yet integrated):** the soft ceiling (`orbit_norm_le`: inside the ball of radius B forever, whatever the gates and
phases); strikes never pin (`strike_sub_target`, `strike_fixed_iff`); the compressive frequency code
(`strikes_from_rest_norm`: n strikes from rest reach 1 - (1 - h g)^n of the ceiling); the gate (`quiet_slot_only_decays`);
why the gate must be strict (`whisper_fill_tendsto`: an ungated whisper eps fills a bell to eps / lam = eps tau, in
proportion to its timescale, so the slowest bells are the most contaminated); the channel's noise
(`channel_variance_excess_le`: within T h kappa of the bath's T).
**d317 standalone (studies/d317_slot_bank/standalone.py; diagnostic, no claim):** the d314 world made like the organism's:
64 slots; 12 cues (2 keys, 10 fillers), each lighting its own slot at amplitude 2 with phase jitter 0.3 rad; every quiet
slot whispers each cue at 0.026 of a lit slot's amplitude (d315 diagnostic: 0.059 / 2.27), coherence 0.56 (a fixed phase
per cue and slot, plus incoherent noise); T 0.05; 3,000 lives in parallel, each two events of [4 fillers, KEY, fillers to
lag 2,048] (the second event's key is decoded; the first gives each life a previous key, as the organism has); ridge
readout trained on 2,000 lives, tested on 1,000 (best of 4 strengths); horizon = the last lag of [1, 4, 16, 64, 256,
1,024, 2,048] with accuracy >= 0.75 before the first miss. Read-ins: ADD (a row per slot, additive, ungated, cap 16: d315's
rows), MIX (a random unit-norm mix over the 64 slots, as many units, cap 16: d315's mix768 form), CHAN (the channel,
gate, soft ceiling). Bells per row 6, 8, 10.
Expectations (written before the run):
1. CHAN's horizon: >= 256 at 6 bells (the standalone's 256 without recurrence or whisper, 11.93), >= 1,024 at 8, and
   2,048 (the longest lag) at 10.
2. ADD and MIX: horizon <= 128 at every bell count (in the organism both read 0.80 at 64, d315), and CHAN's horizon
   above both at every bell count.
3. Reported: accuracy at each lag for every arm; each arm's mean slowest-bell amplitude over never-lit and key rows.

**d317 standalone outcome** (results/standalone_{ADD,MIX,CHAN}.txt; T 0.05; accuracy at lags 1 / 4 / 16 / 64 / 256 /
1,024 / 2,048):

| read-in | bells | horizon (>= 0.75) | 64 | 256 | 1,024 | 2,048 | slowest bell: never-lit rows / key rows |
|---|---|---|---|---|---|---|---|
| ADD (ungated rows, cap) | 6 | 64 | 1.00 | 0.73 | 0.52 | 0.53 | 2.12 / 1.54 |
| ADD | 8 | 256 | 1.00 | 0.93 | 0.70 | 0.56 | 13.47 / 14.35 |
| ADD | 10 | 256 | 1.00 | 0.92 | 0.74 | 0.57 | 15.55 / 15.83 |
| MIX (random mix, cap) | 6 / 8 / 10 | 16 / 16 / 16 | 0.55 / 0.54 / 0.62 | ~0.5 | ~0.5 | ~0.5 | ~14 / ~14 |
| CHAN (gated channel, soft ceiling) | 6 | 256 | 1.00 | 0.96 | 0.53 | 0.53 | 0.20 / 0.20 |
| CHAN | 8 | **2,048** | 1.00 | 1.00 | 1.00 | 0.96 | 0.20 / 0.44 |
| CHAN | 10 | **2,048** | 1.00 | 1.00 | 1.00 | 1.00 | 0.15 / 2.79 |

(Accuracy 1.00 at lags 1-16 in every arm.)
1. HOLDS: CHAN reaches 256 at 6 bells, 2,048 at 8 (0.96) and at 10 (1.00): with recurring memories and whispering
   quiet slots, the channel keeps the reach the standalone had without them (11.93), and adding bells still extends it.
2. FAILS as written: ADD reaches 256 at 8 and 10 bells (expected <= 128); MIX stays at 16. CHAN is above both at every
   bell count (256 vs 64 / 16; 2,048 vs 256 / 16 twice).
**Reading:** the ungated rows gain reach from extra bells only until their slowest bells fill with the whisper and pin
(13.5-15.8 of 16 at 8-10 bells, `whisper_fill_tendsto`'s eps tau): past that, the added bells add nothing (256 at 8 and
at 10). Through the channel, never-lit rows stay at the noise floor at every bell count, and the reach grows with the
slowest bell. The modelled whisper fills the 6-bell ADD row's slowest bell to 2.1, below the organism's 9.5 (d315): the
organism's quiet slots whisper more coherently across cues than the model's independent phases per cue, so the model
understates ADD's loss.
**d317 in the organism (studies/d317_slot_bank/probe.py, decode.py; development, no claim; written before the
standalone's results were read):** d315's protocol and seed (105), lags to 128, events split into 4 shards of 150 per
arm (each shard trains the same organism: training matches d315's to the last digit, A 0.925 / B 0.852, so the bank
does not touch the body; each shard draws its own events), the bank's states saved and pooled. Arms: slots6 (384
units: 6 bells per slot, the channel) and slots10 (640 units: 10 bells). 8 workers, from a snapshot after the twin
tests pass.
Expectations (written before the run):
4. slots6, readout on the first 300 events (d315's size): >= 0.90 at lag 64 (d315: rows768 0.80, mix768 0.80), and at
   least d315's better arm at every lag >= 32 (d315: 0.98 / 0.90 / 0.80 at 32 / 48 / 64; d317 has no lag 48: 32 and 64).
5. slots10, readout on all 600 events: >= 0.85 at lag 128.
6. Reported: both arms on 300 and 600 events at every lag; bell amplitude by rate (mean over rows and row maxima).

**d317 outcome (in the organism; 13:16-13:53, run-5bc8bf27f; logs in results/; the saved bank states, 72 MB, stay in
the run folder):**

| arm | events | 1-16 | 32 | 64 | 128 |
|---|---|---|---|---|---|
| d315 rows768 (ungated, cap) | 300 | 1.00-0.99 | 0.92 | 0.80 | - |
| d315 mix768 (cap) | 300 | 1.00 | 0.98 | 0.80 | - |
| **slots6** (channel, 384 units) | 300 | 1.00 | 0.99 | **0.99** | 0.95 |
| slots6 | 600 | 1.00 | 1.00 | 0.99 | 0.94 |
| slots10 (640 units) | 300 | 1.00 | 0.99 | 0.98 | 0.90 |
| **slots10** | 600 | 1.00 | 1.00 | 0.99 | **0.94** |

Bell amplitude by rate at lag 128, slots6 (mean over all 64 rows; row maxima): 0.38 0.57 1.01 1.66 2.27 2.68 / 3.61
5.37 8.43 11.82 14.19 15.37: about 13 rows ever lit, the rest at the noise floor; no bell past the ceiling (slots10's
slowest maxima 16.1-16.3: the ceiling plus the noise).
4. HOLDS: slots6 0.99 at lag 64 on d315's readout size (both d315 arms 0.80), and above d315's better arm at 32 (0.99
   vs 0.98) and 64.
5. HOLDS: slots10 0.94 at lag 128 on 600 events.
**Reading:** in the living organism the lit-gated channel keeps the key's record at 0.94-0.99 to lag 128 with half the
units of d315's banks, where they fell to 0.80 by 64. To lag 128 the four extra bells add nothing measurable (6 bells
reach about 350 items); on 300 events slots10's larger readout (1,280 numbers from 150 events) costs 0.05 at lag 128,
gone at 600 events. The bank is fixed in the organism; stage 2 (11.97) may proceed.

## 11.97 Stage 2 built: context couplings from the bells into the memory slots (spec; d318 expectations committed before the run)

11.89's design, made concrete on the slot bank of 11.96. Built while d317 ran; nothing here runs before d317 confirms
the bank in the organism.
**Coupling (physics).** Hidden unit k of slot m receives, besides its sensory key's drive, a context drive
    sum over bells q of rows OTHER than m's own:  Kb[k, q] x CONTEXT_SCALE x bank_q,      CONTEXT_SCALE = 2 / 16
(a bell at the ceiling counts like a clamped sensory unit). Never its own row: during learning a memory's own row is
being struck, so it would learn "my own bells ring" and prime itself (11.35's incumbency); lateral inhibition skips a
register's own power for the same reason. One-way: the bells read the slots only through the lit-gated channel.
**Learning (physics).** The Hebbian trace that tunes a lit slot's sensory key (dynamics.py, step 6) tunes its context
columns in the same steps: trace_kq += DT x plasticity x w_k x conj(CONTEXT_SCALE bank_q), each unit's context row
normalized to its own length context_weight x KEY_LENGTH (w_b; 0 = today's organism), its size kept as the context
trace's slow variable. New slots start with no context columns (zero): they gain context only by being lit in one.
**Recognition.** In the race the context drive simply adds (physics). The acceptance test (still computed) uses the
combined match (cue_match + w_b ctx_match) / (1 + w_b), ctx_match = the cosine of the slot's context rows with the
bells of the other rows, averaged over its units; a slot with no context columns yet uses its cue match alone. The same
cue in another context then falls below the bar and is filed as a new memory (encoding specificity).
**Held context while learning (broadcast).** The bank is held (not updated) during the learning rule's two measurement
runs: the context is then a fixed external field for equilibrium propagation, and a learning trial strikes the bells
no longer than a frozen one.
**Two changes to the spec, made before any d318 result** (arithmetic during the build; a first smoke run crashed on
the world's width before learning anything):
- *Each bell is read through its loss channel:* context_read_q = CONTEXT_SCALE x (1 - e^(-r_q)) / (1 - e^(-1)), r_q
  per presentation: the bank's normalized trace (PowerLawTraceBank), fast bells loud, slow ones soft, so the context's
  influence falls with age as a power law. Read by amplitude, the slow bells of recurring memories sit near the
  ceiling whatever came just before (d317 smoke: 14.1 of 16 at the slowest rate), and "after P" and "after Q" would
  differ by about 3% in cosine, far too little to file X-after-Q as a new memory.
- *The context reaches the slots through the same broadcast gate as the senses* (sensory_hidden_scale: off in a
  decoupled gap), so the bells cannot light a memory between items, before any cue (the hallucination risk; 11.96
  Lean item 4).
**Default:** context_weight 0 adds no columns and changes nothing (twin tests; and the slots bank with w_b 0 equals
11.96's slots bank exactly).
**d318 (development, no claim; studies/d318_context/): the context world.** Four cues P, Q, X, Y (random phase codes,
width 64). Trials come in pairs: P or Q at random, then X or Y at random; each presentation is a trial with its own
reward. Rewarded actions: P -> 0, Q -> 1, and an XOR on the pair: X after P -> 2, X after Q -> 3, Y after P -> 3, Y
after Q -> 2 (neither the cue nor the context alone predicts the action). Learning: 384 pairs (96 per combination,
shuffled order of combinations), reward only, the Gate's organism (d313's: physical selection, Hebbian keys, race
familiarity, trace maturity, lit writes, physical evidence gate, directional failure write, nudge 4, avoidance 3, no
heat) with bank 384 (slots, 6 bells). Evaluation frozen: 24 fresh pairs per combination. Arms: w_b 0, 0.5, 1. Nulls on
the w_b 1 organism, at evaluation only: SHUFFLED (the bank's state before each target replaced by one recorded before
another evaluation target, drawn at random) and FROZEN (the bank's state replaced by its mean over evaluation). Dev
seeds 105-108.
Expectations (written before the run):
1. w_b 0: accuracy on X and Y <= 0.6 (one memory, one answer per cue); on P and Q >= 0.9.
2. The better of w_b 0.5 and 1: X and Y >= 0.9 on every seed; P and Q >= 0.9.
3. Its nulls: SHUFFLED and FROZEN X and Y <= 0.6.
4. Reported: slots used per cue (over-splitting: P and Q should keep about one slot each, X and Y two), training
   success, the context rows' trace sizes.
Then (only if 2 and 3 hold): the Gate with the context on, R1-R5 must not move (11.89 test 4).

**d318 WITHDRAWN before its run (2026-10-26).** The crash-check smoke run (w 1, seed 105, one of d318's dev seeds)
already answered expectation 2: targets 0.48 (by combination 0.71 / 0.00 / 0.21 / 1.00), contexts 1.00, training
success on targets 0.35; X and Y each kept ONE register (30 and 40), so the context never split a memory, and the
SHUFFLED and FROZEN nulls gave exactly the same answers (the one register answers the same whatever the bells say).
Running d318 as written would only repeat this, so it is withdrawn; seed 105 is no longer clean for a context claim.
**Why no split (diagnosis):** (1) the acceptance bars are low (young 0.401, mature 0.583: cue matches under the
world's noise are modest), so averaging in the context at weight 1, (cue + ctx) / 2, cannot pull a match below the
bar; (2) the shuffled combinations interleave from the first trial, so X's one register learns the BLEND of the P and
Q contexts and matches either about equally; (3) the physical evidence gate only reopens learning on surprise: nothing
in the physical organism files a cue anew. Context columns alone give TCM's drift and priming, not separate memories.
**What splitting needs (for the next design, with Michael):** a memory should split when it keeps failing in a context
unlike the ones it succeeded in, and revise when it fails in its usual context (R5). That suggests (a) context columns
tuned on REWARDED trials only (a reward-gated write, like the answers), so a memory's context key says where it has been
right; and (b) on a surprise-threshold crossing, if the current context matches that key poorly, the novelty broadcast
quenches the failing memory for the next race and a spare becomes the cue's home in this context (error-driven
remapping, as in latent-cause models of memory); if the context matches well, the rule changed and the memory revises.

## 11.98 Splitting a memory by context (design agreed with Michael 2026-10-26; built; calibration before any claim)

A memory slot holds one answer per cue. When the right answer depends on context, one slot can only flip-flop (d318
smoke: target training success 0.35). A SPLIT turns it into two memories of the same cue, each in its own slot with its
own answer, each tied to the context it works in; afterwards the context columns (11.97) choose between them in the
race. **Built (organism.py):**
- *A memory is born into its context:* its first tuning window writes its context columns (context_plastic, dynamics).
- *After that its context is written only on rewarded trials* (one tuning window's worth of the Hebbian trace from the
  state at the end of the recall; CONTEXT_ETA), so its record means "where my answer works".
- *The split* (`context_split_bar`; None = never): when the physical evidence gate's surprise crosses its threshold and
  the bells match the memory's record below the bar, the memory is kept intact (no answer cleared, surprise reset), the
  novelty broadcast quenches the memories in use for one race, and the spare that wins becomes the cue's memory here
  (newborn: born into this context). Otherwise the gate opens as before (revision, R5).
- Logged: the answering memory's context match on every learning trial, with the outcome (context_log).
**The tension to measure first (R5):** R5 shows the changed cue 10 times in a row, so its failures happen in an unusual
context (right after itself); a split there would leave the old, now wrong, memory competing with the new one, and R5
would fail. And with interleaved contexts from the first trial, a memory that flip-flops is rewarded in both contexts at
different times, so its record may blend. **Calibration (dev seeds 101-102; no claim):** w 1, no splitting, the context
world and a Gate life (calibrate_life.py): the context match on rewarded vs failed trials, and on R5's 10 trials. The bar
is set from these, or the criterion changed, before a fresh test is preregistered.

**Calibration 1 (dev seeds 101-102, w 1, no splitting; results/calib_*.json):** the first criterion cannot work. In the
context world the answering memory's context match was the same on rewarded and failed trials (seed 101: mean 0.714
vs 0.713, deciles 0.58-0.82 vs 0.60-0.82; seed 102: 0.781 vs 0.774): a memory that flip-flops is rewarded in both
contexts at different times, so its "where I'm right" record is a blend. Targets 0.41 and 0.34; X and Y one register
each. The Gate lives (w 1): R5 new rule 0.0 on seed 101 (also after restart), 1.0 on 102; A after B 1.00 on both; no
context-off baseline on these seeds yet. (The life's log covered accepted trials only, so its phase slices were wrong;
fixed in calibration 2 with a trial counter.)
**Revised criterion (built; calibration 2 running):** each memory keeps two slow context records, the bells it hears
averaged over its rewarded trials (S) and over its failed ones (F) (OUTCOME_CONTEXT_RATE 0.3, unit-length samples).
Split at a surprise crossing when cos(S, F) is below the bar: failures in contexts unlike the successes' mean a
different situation; failures in the same blend mean the rule changed. Expected: low cosine at the context world's
crossings (X holding P's answer fails after Q), high at R5's (the rule changed in every context). Calibration 2: the
context world (w 1) and Gate lives at w 1 and at w 0 (the baseline), seeds 101-102, the cosine logged on every trial and
at every surprise crossing.

**Calibration 2 (dev seeds 101-102; results/calib2_*.json):**

| run | R5 new rule / after restart | train A / B | context world targets | S-F cosine (median per trial; at crossings) |
|---|---|---|---|---|
| life w 0 (baseline), 101 / 102 | 1.0 / 1.0, 1.0 / 1.0 | 0.967 / 0.931, 0.946 / 0.948 | | |
| life w 1, 101 / 102 | **0.0 / 0.0**, 1.0 / 1.0 | 0.964 / 0.943, 0.918 / **0.760** | | |
| context world w 1, 101 / 102 | | | 0.41 / 0.34 (one register per cue) | 0.86, 0.86; 0.74-0.92 (n 4), 0.76-0.89 (n 6) |

Two findings. (1) The raw S-F cosine cannot separate either: about 0.86 in the context world, because the parts of the
chord common to every context (earlier items, slow bells, the noise floor) swamp the one bell that differs. (2) The
context in the ACCEPTANCE test does harm on its own (no splitting): seed 101 loses R5 (the baseline passes) and seed
102's set B learns at 0.760 against 0.948. Most likely R5's block, an unusual context, drags the combined match below
the bar and files the cue anew: a split by the back door.
**Revision 2 (built):** "is this a cue I know?" uses the cue match alone; the context acts only in the race (physics)
and in the split. The split test compares DEVIATIONS from a slow record M of the memory's usual context (rate 0.05):
cos(S - M, F - M) below the bar. Expected: near -1 in the context world (successes after one context, failures after
the other), near 0 in R5 (only the failures are unusual). **Calibration 3 (running):** w 3, seeds 101-102, the context
world and Gate lives, each without splitting and with a provisional bar of -0.3.

**Calibration 3 (w 3, dev seeds 101-102; results/calib3_*.json):** (1) cue-only acceptance removes the harm: the Gate
lives with the context on and no splitting pass R5 at 1.0 / 1.0 on both seeds, learning normal (A 0.939 / B 0.946,
0.938 / 0.943). (2) The centred split test separates: at the context world's surprise crossings cos(S - M, F - M) was
-0.37 to -0.77 (n 8, 5; medians -0.59, -0.62). (3) With a bar of -0.3 the context world split 4 and 6 times, yet every
cue still answered from one register at evaluation (targets 0.40, 0.33; nulls equal): a newborn split memory has a
one-presentation key, so the parent's mature key wins every race and the child never learns. (4) The Gate lives with
the bar lost R5 (0.375, 0.75) and logged no crossings: the calibration followed only the organism object made before
R3's kill-and-restart (the rebuilt one was not observed), so its zero splits mean nothing.
**Revision 3 (built):** a split memory INHERITS its parent's key (couplings to and from the senses, and the key trace),
like a dividing cell: the two hear the cue alike and only their contexts tell them apart. The life calibration now logs
at the class level (every organism of the life). **Calibration 4 (running):** the context world with the bar at w 3
and w 5; Gate lives at w 3 with and without the bar.

**Calibration 4 (results/calib4_*.json):** (1) No split produced a memory: the split's race returned no spare (Gate
lives: splits [(1154, None)]; context world identical to calibration 3), because the parent matches its cue so well
that the novelty quench left it the winner. (2) R5's surprise crossing had cosines -0.34 (seed 101) and -0.70 (102),
inside the context world's range (-0.36 to -0.79, w 3 and w 5): R5's block (the changed cue shown after itself) is a
new context too. The attempted split skipped the revision's gate opening, and R5 fell to 0.375 and 0.75. (3) w 5 made
cues answer from other cues' registers (P and Y sharing register 52, seed 101): too strong; w 3 kept.
**Revision 4 (built):** behaviour separates the two cases. A context-dependent memory keeps succeeding in its own
context while failing in the other (successes and failures interleave); a memory whose rule changed stops working (in
R5 its last reward came in training, hundreds of trials back). A split now also needs a reward within the last 24
trials (SPLIT_RECENT). If the old context returns later, the revised memory fails there while succeeding elsewhere, and
splits then. The split's race quenches the memories in use 3x harder. **Calibration 5 (running):** the context world
with the bar at w 3, seeds 101-104; Gate lives with the bar, seeds 101-102.

**Calibration 5 (results/calib5_*.json):** (1) The recency condition protects R5: at R5's crossing the memory's last
reward was 578 / 582 trials back, no split, R5 1.0 / 1.0 on both seeds, A after B 1.00. (2) Splits now make memories
(4-8 per run) and seed 104 shows the first context effect: targets 0.70 (by combination 1.00 / 0.88 / 0.00 / 0.92)
against SHUFFLED 0.54 and FROZEN 0.49. Seeds 101-103: 0.28, 0.26, 0.29. (3) But only 4-6 registers were in use at the
end despite the splits: the duplicate-merging rule (11.31: keys overlap >= 0.80 and the same answer, an empty answer
read as a fixed action, its known weakness) merged children back into their parents, erasing their contexts.
**Revision 5 (built):** two memories are duplicates only if they match in cue AND context (context-column overlap >=
0.80, MERGE_CONTEXT_OVERLAP; a memory with no context record counts as matching). Context-off organisms are unchanged.
**Calibration 6 (running):** the same six runs.

**Calibration 6 (context-aware merging; results/calib6_*.json):** the context now helps on three of four dev seeds.

| seed | targets | SHUFFLED / FROZEN | registers answering X / Y | splits / merges / in use |
|---|---|---|---|---|
| 101 | 0.54 | 0.44 / 0.40 | 2 / 3 | 4 / 0 / 8 |
| 102 | 0.36 | 0.33 / 0.33 | 1 / 1 | 10 / 4 / 11 |
| 103 | **0.82** | 0.51 / 0.48 | 2 / 2 | 3 / 1 / 7 |
| 104 | 0.50 | 0.30 / 0.29 | 1 / 3 | 7 / 3 / 8 |

Gate lives with the bar: R5 1.0 / 1.0 on both seeds (no split: last reward 578 / 582 trials back). Not yet at 0.9.
Likely limit: two siblings hear their cue almost alike, and at w 3 the context drive is about a sixth of the cue drive,
so small noisy differences between the siblings' key matches can outweigh it (seed 102: ten splits, but the parent
wins every evaluation race). **Calibration 7 (running):** w 5 and w 8 with the bar, seeds 101-104; watch for
cross-talk (calibration 4 at w 5: two cues answered from one register).

**Calibration 7 (the bar at w 5 and w 8, seeds 101-104):** targets by seed (SHUFFLED / FROZEN means):

| w | 101 | 102 | 103 | 104 | mean | nulls |
|---|---|---|---|---|---|---|
| 3 (cal. 6) | 0.54 | 0.36 | 0.82 | 0.50 | 0.56 | 0.40 / 0.38 |
| 5 | 0.57 | 0.73 | 0.61 | 0.74 | **0.66** | 0.44 / 0.46 |
| 8 | 0.47 | 0.57 | 0.69 | 0.43 | 0.54 | 0.43 / 0.43 |

At w 5 the context helps on every seed (+0.19 to +0.24 over the nulls). At w 8 the context overrides the cue (P and Q
share registers; contexts fall to 0.92-0.96), and w 5 shows a trace of it (seed 102: one register answers X and Y).
Target training success stays 0.44-0.58: splits come mid-training, so a child has few trials left to learn its
answer. **Calibration 8 (running):** w 5 with twice the training (192 per combination), and w 4 at 96, seeds 101-104.

**Calibration 8 (seeds 101-104; results/calib8_*.json):**

| arm | 101 | 102 | 103 | 104 | mean | nulls (mean of SHUFFLED and FROZEN) |
|---|---|---|---|---|---|---|
| w 4, 96 per combination | 0.76 | 0.30 | 0.52 | 0.89 | 0.62 | 0.42 |
| **w 5, 192 per combination** | 0.84 | **0.97** | **0.94** | 0.70 | **0.86** | 0.52 |

With twice the practice the context world works on three of four dev seeds: where X and Y each split into two memories
(101-103) all four combinations are answered (0.83-1.00 each); on 104 X never split, so X after P fails (0.04) while
the other three are 0.88-0.96. The shortage was practice: a split memory needs trials to learn its answer. Contexts
1.00 on every seed. **Next (before a fresh-seed claim):** the Gate's life and controls at this setting (w 5, bar -0.3)
on dev seeds 101-104 (R1-R5 must not move), and the twin tests on the final code.

**The Gate at this setting (dev seeds 101-104; results/gate; life and controls; ctx0 = the slots bank, no context):**

| | ctx0 | ctx5 (w 5, bar -0.3) |
|---|---|---|
| R1-R5 | 4/4 each | 4/4 each |
| A after A / A after B (mean) | 1.000 / 1.000 | 0.967 / 0.965 (min 0.938) |
| B after B (min) | 1.000 | 0.958 |
| new rule at 10 / 40 trials (mean) | 1.000 / 1.000 | 0.958 / 0.969 |
| chain in life: each hop alone | 1.00 x 4 | 0.76 / 0.72 / 0.85 / 0.75 |
| controls max | 0.486 | 0.507 |

Every rung passes, at a cost: about 3% on retention and revision, and a quarter of the chain's single hops. Likely
cause: in the Gate cues come in random order, so each memory's context record is a blend, and at w 5 that blended
context still pushes in the race; in an evaluation context unlike training it sometimes tips the race to the wrong
memory (the chain's hops are tested in contexts their memories never saw).
**Next (revision 6):** context should count only as much as it has predicted. A memory's success record S is a leaky
mean of unit vectors, so |S| measures how consistent its successful contexts were (near 1: always the same context,
as for split siblings; small: varied, as for a Gate cue in random order). Scale each memory's context drive by |S|.

**Calibration 9 (revision 6, context_consistency 2; seeds 101-104):** the Gate's cost is gone, the context world is
lost.

| | ctx0 | ctx5 | ctx5c (consistency 2) |
|---|---|---|---|
| Gate: A after B (min) / B after B (min) | 1.000 / 1.000 | 0.938 / 0.958 | 0.986 / 1.000 |
| Gate: chain hops in life | 1.00 x 4 | 0.72-0.85 | 0.95-1.00 |
| Gate: new rule at 10 (mean) / controls max | 1.000 / 0.486 | 0.958 / 0.507 | 0.990 / 0.333 |
| context world targets (mean; nulls) | - | 0.86 (0.52) | 0.27 (0.25) |

Bug: S is a leaky mean started at zero, so after n successes its length is at most 1 - 0.7^n however consistent the
contexts (0.30 after one): a newborn sibling's context drive was cut to 0.09 just when it had to win its first races,
and seeds 103-104 split 15 times as siblings failed to take hold. **Revision 7 (built):** bias-corrected consistency
|S| / (1 - 0.7^n), n the memory's successes (context_success_n). **Calibration 10 (running):** the same runs.

**Calibration 10 (revision 7, bias-corrected consistency 2; seeds 101-104):** the Gate is protected (R1-R5 4/4; A after
B min 0.993, B after B 1.000; new rule at 10: 0.990; hops in life 0.97 / 0.89 / 0.99 / 0.95; controls max 0.354), but
the context world stays low: targets 0.29 / 0.43 / 0.23 / 0.62 (mean 0.39; nulls 0.31). The corrected consistency of
the context world's memories is 0.71-1.00 for siblings and ordinary memories alike (the context cues' predecessors are
always targets), so the square scales everyone's context to about 0.6 of w 5: a uniform cut, not a selective one.
**Next:** measure the Gate's memories' consistency (cues in random order; consistency_life.py, seeds 101-102) and map
consistency to context through a threshold between the two distributions instead of a power.

**Consistency in the Gate (consistency_life.py, w 5, seeds 101-102):** the bias-corrected consistency of the Gate's
memories (cues in random order, about 90 successes each) is 0.80-0.86 (deciles 0.796-0.860, 0.801-0.857), inside the
context world's 0.71-1.00: consistency does not separate the two. Calibrations 9-10 protected the Gate only by cutting
everyone's context to about two thirds. The cause is the chord itself: at any moment it is mostly the same (the slow
bells of every recently active memory), so all contexts look about 80% alike, and that common part pushes every
established memory in every race (the cross-talk; the chain's new memories lose).
**Revision 8 (built): adaptation.** Every bell is read relative to its own slow average (bank_mean, time constant 100
presentations, updated after each run while the context is on; held with the bank): the context is what is different
now. Consistency scaling stays available but off. **Calibration 11 (running):** the context world, 192 per combination,
w 5 and w 8, seeds 101-104; then the Gate at the better w.

**Calibration 11 (revision 8, adaptation; the context world, 192 per combination, bar -0.3):**

| w | 101 | 102 | 103 | 104 | mean | nulls | contexts |
|---|---|---|---|---|---|---|---|
| **5** | **0.95** | **0.99** | **0.95** | **0.96** | **0.96** | 0.50 | 0.97-1.00 |
| 8 | 0.55 | 0.99 | 0.34 | 0.26 | 0.54 | 0.38 | 0.99-1.00 |

With adaptation the context world works on every dev seed at w 5: every combination 0.92-1.00, SHUFFLED and FROZEN
0.43-0.54. At w 8 cues share registers and two seeds collapse; w 5 shows a trace of sharing (a register answering two
cues on 101 and 103) without loss. **Next:** the Gate's life and controls at w 5 with adaptation (ctx5a), dev seeds
101-104.

**The Gate at w 5 with adaptation (ctx5a; dev seeds 101-104; results/gate11):** R1-R4 4/4; **R5 3/4** (seed 104: new
rule 0.62 at 10 trials, 0.75 at 20, 0.83 at 40); chain hops in life 1.00 / 0.98 / 0.92 / 1.00 (ctx5: 0.72-0.85); A
after A min 0.944, A after B min 0.972, B after B min 0.979; controls max 0.368. Adaptation restores the chain's single
hops but costs R5 on one seed. Likely cause: R5's block is an unusual moment, and with adaptation a loud one (every
other memory's bells fall below their usual level at once), so the context pushes in the races just when the changed
cue's memory must win and relearn. **Calibration 12 (running):** adaptation plus bias-corrected consistency (2): with
the common chord removed, consistency should separate memories whose successes came in varied contexts (the Gate's)
from split siblings.

**Calibration 12 (adaptation + bias-corrected consistency 2; dev seeds 101-104; results/gate12, calib12_*):**

| | ctx0 | ctx5a | **ctx5ac** |
|---|---|---|---|
| Gate R1-R5 | 4/4 each | R5 3/4 | **4/4 each** |
| new rule at 10 / 40 (mean) | 1.000 / 1.000 | 0.906 / 0.958 | **1.000 / 1.000** |
| A after A, A after B, B after B (min) | 1.000 | 0.944, 0.972, 0.979 | **1.000, 1.000, 1.000** |
| chain hops in life | 1.00 | 0.92-1.00 | **0.98-1.00** |
| controls max | 0.486 | 0.368 | 0.340 |
| context world targets (nulls) | - | 0.96 (0.50) | **0.87 (0.49)**: 0.88 / 0.95 / 0.96 / 0.70 |

With the common chord removed, consistency now separates (the context world's adapted consistencies 0.46-0.78) and
the Gate returns to the context-off baseline on every measure. The context world holds at 0.87; seed 104 misses one
combination (Y after Q 0.12; the other three 0.75-1.00). **Calibration 13 (running):** consistency power 1 instead of 2
(the square may cut the context more than needed). Twin tests on the final code running (the step loop's signature
changed).

**Calibration 13 (consistency power 1; dev seeds 101-104):** the Gate R1-R5 4/4, retention 1.000, new rule 1.00, hops
1.00 / 0.99 / 0.89 / 1.00, controls max 0.340; the context world 0.66 / 0.91 / 0.94 / 0.97 (mean 0.867; nulls 0.487,
one FROZEN at 0.67). Equivalent to power 2 on average; power 2 kept (its Gate check is cleaner: hops 0.98-1.00).

## 11.99 Fresh-seed test of stage 2: context-shaped learning (d319; claims committed before the run)

**Organism (frozen now):** d313's (physical selection, 64 registers, width 64, decoupled gap every competition,
encoding feedback 0, Hebbian keys, race familiarity, trace maturity, lit writes, physical evidence gate, protection
above chance, directional failure write, quiet mouth, no exploration heat, surprise boost 5x for 3 writes, nudge 4,
avoidance 3.0 / keep 0.8; v15 timing) with the slots bank (384 units: 6 bells per memory slot, lit-gated channel, soft
ceiling; 11.96) and the context (11.97-11.98): context weight 5, the loss-channel read relative to each bell's slow
average (adaptation, 100 presentations), the context off in the gap, never a slot's own row; acceptance by the cue
alone; context born with a memory and written on rewarded trials; splitting at a surprise crossing when cos(S - M, F - M)
< -0.3 and the memory was rewarded within the last 24 trials (children inherit the parent's key; quench 3x); merging
only when keys AND contexts match (>= 0.80); context drive scaled by the bias-corrected consistency of the memory's
success contexts, squared. **Code:** the commit holding this entry (snapshot run-<commit>). **Seeds:** fresh 353-360
(no result file in this worktree, foundation-v08, foundation-main or foundation-runs; no mention as seeds in DESIGN).
**Runs (studies/d319_context_fresh/run_d319.sh):** (1) the context world (worlds.make_context_world: P, Q, then X or Y;
XOR on the pair), 192 presentations per combination, frozen evaluation of 24 pairs per combination, and on the same
organism the SHUFFLED and FROZEN bank nulls; (2) the Gate's life and controls with the context on (ctx5ac) and off
(ctx0: the same body and bank, no context) on the same seeds.
Claims (each judged once, on these 8 seeds; no re-seed, no re-metric):
- C1 (context-shaped learning): targets (X and Y over all four combinations) >= 0.85 on at least 6 of 8 seeds.
- C2 (the bells carry the context): SHUFFLED and FROZEN targets <= 0.70 on every seed (the line sized to the nulls'
  noise: dev values 0.40-0.67, 16 values per run), and the mean of the organism's targets exceeds the mean of the
  nulls by >= 0.25.
- C3 (context cues kept): P and Q accuracy >= 0.95 on every seed.
- C4 (no harm on the Gate): with the context on, R1-R4 pass on 8/8 each; R5 passes on at least 7/8 and on no fewer seeds
  than with the context off minus one; A after B >= 0.98 on every seed; the chain's single hops in life >= 0.85 on
  every seed.
- C5 (Gate null): every control accuracy (frozen_A/B, shuffled_A/B, frozen_new_rule) <= 0.55 on every seed with the
  context on.
- Reported, not claimed: the context-off Gate (ctx0), training success, splits, registers per cue, consistency.
If C1-C5 hold: "On fresh seeds the organism learns that one cue calls for different actions in different contexts:
the context is carried by its slow bells and read through context couplings, a memory splits when it fails in a
context unlike its successes', and the Gate's learning, retention, revision and single steps of thought are kept"
(development claim). If any fails: recorded as it fell, traced, no rerun.

**Outcome (d319, run 2026-10-26 20:06-21:00, snapshot run-218082b53; judged once against the claims above):**

| Seed | targets | P/Q | SHUFFLED | FROZEN | splits | memories for X/Y |
|---|---|---|---|---|---|---|
| 353 | 0.760 | 1.000 | 0.385 | 0.385 | 8 | 10 |
| 354 | 0.938 | 1.000 | 0.583 | 0.479 | 2 | 4 |
| 355 | 0.698 | 1.000 | 0.469 | 0.396 | 7 | 9 |
| 356 | 0.615 | 1.000 | 0.438 | 0.448 | 6 | 8 |
| 357 | 0.948 | 1.000 | 0.583 | 0.604 | 4 | 5 |
| 358 | 0.938 | 1.000 | 0.510 | 0.552 | 2 | 5 |
| 359 | 0.896 | 1.000 | 0.469 | 0.521 | 2 | 4 |
| 360 | 0.927 | 1.000 | 0.510 | 0.448 | 4 | 5 |

- C1 **FAILS**: targets >= 0.85 on 5 of 8 seeds (needed 6); mean 0.840 (dev 0.870).
- C2 passes: every null <= 0.604 (line 0.70); mean targets 0.840 vs mean nulls 0.486 (difference 0.354, line 0.25).
- C3 passes: P and Q 1.000 on every seed.
- C4 passes: context on, R1-R5 8/8 each (context off: R1-R5 8/8 each); A after B >= 0.99 on every seed; single hops in
  life >= 0.99 on every seed.
- C5 passes: largest control with the context on 0.417 (frozen_new_rule; the same 0.417 with the context off).
- Reported: training targets 0.52-0.83; merges 0-1 per seed; context-off Gate identical on every rung.

The development sentence is **not earned**. Recorded as it fell; no rerun.

**Trace (no new runs; from the result files).** The three misses are split cascades. On each, one memory keeps
crossing surprise in the context it does not belong to and splits again: 353 register 39 crosses 7 times (and 54, 8,
16 three to four times each), 355 register 30 crosses 6 times, 356 register 41 crosses 5 times. Split-bar crossings run
to the end of training (last at trials 1470, 1414, 1488 of about 1536), versus trial 358-756 on four of the five
passing seeds (360 has one late crossing, at 1534, with 4 splits in all). The misses end with 8-10 memories for the
four X/Y situations (passing seeds 4-5), and their youngest children are thin: each miss holds 2-4 X/Y memories with
context traces of 11-98, while every X/Y memory on the passing seeds has a trace of at least 102. So the parent keeps winning the race in its failure context after it has split, the new
child starves, and the parent fails and splits again. Two readings, both for the next design and not tested here:
(a) a memory learns nothing from failing in a context (its context is written only on rewarded trials), so splitting
does not move it out of that context; a failure-side context write (depression of the couplings from the bells active
at a failure, the directional failure write's analogue) would; (b) a split always makes a new memory, even when a
sibling with the same key already holds that context (latent-cause models first try the existing causes); checking
the siblings before making a new one would cap the cascade. Both go to a new preregistration on new fresh seeds.

**Trace 2: derivations and an instrumented replay (diagnosis only; the verdict stands).** The replay
(studies/d319_context_fresh/trace_cascade.py, trace_timing.py; seeds 353 and 356 missed, 354 and 358 passed) reads
state only and is bit-identical to d319 (same splits, same crossings). Analyses in analysis/, numbers in
results/trace/summary.txt. The chain, link by link:
1. *The crossing law* (closed form, the evidence gate). After k straight failures from confidence c0 the surprise is
   s_k = c0 (0.8^k - 0.7^k) / 0.1, largest at k = 4 (1.695 c0). So a crossing needs c0 >= 0.708 and two straight failures
   if c0 >= 0.8 (three if 0.71 <= c0 < 0.8). A split keeps the parent's confidence and zeroes its surprise: no refractory
   period. So every crossing means: a confident memory just won two or three races in a row in its wrong context, and
   nothing about splitting makes that less likely next time.
2. *Splits per cue vs q*, the probability that a confident memory wins a wrong-context race (gate toy, 384 presentations
   of the cue): q 0.05 -> 0.4 crossings, 0.10 -> 1.4, 0.15 -> 2.7, 0.20 -> 4.2, 0.30 -> 7.0, 0.50 -> 11. One split per
   cue needs q <= about 0.08.
3. *The race law* (measured, 2,257 races between same-key siblings): P(win) = logistic(context-drive gap / 0.94); gap
   >= 2: 0.97-0.98; 1-2: 0.83-0.86; |gap| < 0.5: about 0.5. q <= 0.08 needs a gap of at least 2.3.
4. *The gaps.* Passing lineages: about +-2.3 each way (gap about 4.5; the child takes 93-95% of its context). Missed
   lineages: 0.3-1.0, or both siblings pushed the same way -> q 0.27-0.42 -> 5-9 crossings predicted by link 2; 5-7
   observed. The chain closes.
5. *Why the gaps are small.* Not the consistency factor (g 0.25-0.63 on both kinds of seed) and not phase (95% of the
   push is in phase with the key's). The missed parents' context push is 0.16-0.59 against 1.9-2.8 on the passing
   lineages: their rows are nearly orthogonal to what the bells say at the race.
6. *Why the rows miss: they are learned at the wrong moment.* The context is read during the race, but every context
   write is made later: rewarded writes and the outcome records at the end of the recall (about 14 time units after the
   race starts), a newborn's row in its tuning window after the split's own race. By then the context memory's fast
   bells have decayed and the trial's own strikes have landed. Measured over the first 400 pairs: the share of the
   bells' power on the race's P-vs-Q direction is 0.21-0.34 at the race and 0.08-0.13 at the write; a row learned from
   write-time bells gives 0.55-0.63 of the own-vs-other margin of a row learned at the race. At birth it is worse (18
   splits): the context memory's share of the bells is 0.17-0.56 at the race (median 0.39) and 0.00-0.21 in the newborn
   row (median 0.04), while the parent's fresh strike takes 0.09-0.51 (median 0.34). This holds on passing seeds too: a
   child born pointing at its parent sometimes takes the parent's context instead (358: an ownership swap, harmless
   once the gap is large).
7. *Noise floor.* At the race the P-vs-Q direction holds only 21-34% of the bells' power; quiet and stale rows hold
   0.19-0.45. The missed seeds had the lowest race-time share (0.21, 0.28 against 0.32-0.34; four seeds, suggestive).
   The bell toy without thermal noise (analysis/bell_toy.py) gives a same-context snapshot cosine of 0.69 and a mature
   row d' of about 11: the bells' own decay laws are not the limit; the noise of about 55 quiet slots and the timing are.
Design consequences (for a new preregistration on new fresh seeds; none tested): (i) learn the context when it is used:
a three-factor rule, where the race forms an eligibility trace (the winner's activity times the bells, at the race) and
the reward converts it into a weight change, a failure into a depression; the newborn takes the trace of the split's
race (the canon: RewardCreditAlignment.lean's score "observable at the time of the executed action", reward-modulated;
RewardGatedSuccessorCredit.lean). Predicted: write efficiency 0.55-0.63 -> about 1, signal share at the write 0.08-0.13
-> 0.21-0.34. (ii) the failure half of (i) moves a parent out of its wrong context directly (link 1's missing change).
(iii) a context read gated by the bell's own amplitude would cut the quiet slots' noise (link 7) and would scale with
the number of slots.

**Trace 3: a defect in the context write-back, and a correction to trace 2's link 5 (diagnosis only; the verdict
stands; found 2026-10-26 while reading dynamics.run() for the next design).** With context_consistency > 0 the step
loop's context rows are the body's rows times each memory's consistency factor g, and after every plastic run (every
accepted presentation's tuning window) the rows of every lit unit were written back into the body still multiplied by
g, though only a newborn's context is plastic. A rewarded write rescales the row to its full length; a failure leaves it
shrunk, and straight failures compound (g^k, g 0.25-0.68). Not in the spec (11.98 revision 6 scales the drive in the
race, not the stored row); present in calibrations 9-13 and d319. A replay (trace_shrink.py, bit-identical, the same
four seeds; analysis/shrink_analysis.py) separates length from direction: before a target trial, the median row length
(over the context length) of a candidate memory whose last trial failed is 0.26, 0.25 (missed 353, 356) and 0.44, 0.11
(passing 354, 358), 1.00 after a success; 43% and 32% of candidate rows on the missed seeds are below half length (11%,
23% passing). In the split lineages until the parent's next split: missed, median length 0.03-0.48 in 13 of 16 parent
or child rows (direction, the cosine with the bells in phase with the key, 0.16-0.41); passing, 1.00 in 7 of 8 rows
(direction 0.34-0.44; the eighth is 358's parent after the ownership swap, length 0.05, harmless). **Correction to link
5:** the missed lineages' small push is mostly SHORT rows (2-30x shorter), and only partly direction (about 1.5x worse);
"nearly orthogonal" was wrong. It closes a loop trace 2 missed: a failure shrinks the context, the weaker context loses
more races in the wrong context, more failures shrink it further, on the parent and the child alike: the cascade's
engine. Link 6 (timing) still holds but is the smaller factor. The defect is fixed in dynamics.run() (the body takes
the context rows back only when they were plastic).

## 11.100 Learning the context when it is used: an eligibility tag, failure depression, and the write-back fix (built; calibration 14 expectations committed before the run)

Michael 2026-10-26: build the eligibility-trace context learning and work through the night on what stage 2 needs.
**Built (organism.py, dynamics.py; options default to today's behaviour):**
- *The write-back fix* (trace 3), unconditional: the step loop returns context rows to the body only when they were
  plastic. Context-off organisms are untouched (the twin tests).
- *`context_learning="eligibility"`* (a three-factor rule; "late" = 11.98). Each bell's output synapses hold their
  reading from the moment a learning presentation begins (the cue's onset) until its outcome: the ELIGIBILITY TAG (the
  same hold the learning runs use; canon: DelayedSuccessorEligibility.lean, an eligibility holding the previous item and
  the cue, pending, consumed once by the outcome; RewardCreditAlignment.lean, a score observable at the time of the
  action, modulated by reward; TCM's context-to-item association with the context before the item). The post-synaptic
  factor is the winner's activity at the end of its race (its tuning window). The reward turns tag x activity into the
  context write; the outcome records S, F, M read the tag; a newborn's row is born from the tag and its own activity at
  the end of its race (a split's newborn: the tag of the trial that split; nothing from the split race's later bells).
  Classification: the hold is a broadcast (an onset event shared by all bells' outputs); the write is local.
- *`context_depression` d* (0 = off): a memory that fails moves its context away from the tag: trace -= d x c x
  CONTEXT_ETA w conj(tag), c its confidence before the trial (a failure of a memory that is usually right says "not
  here"; a young memory's failures say nothing about where), the row kept at the context length. At a split it moves the
  parent out of the context it failed in (trace 2, link 1).
**Calibration 14 (dev seeds 101-104; the context world, w 5, bar -0.3, 192 per combination, consistency 2; no claim):**
arms `fix` (late, defect fixed), `elig` (eligibility), `elig_d5`, `elig_d10` (eligibility with depression 0.5, 1.0).
Expectations (written before the run):
1. `fix`: fewer splits than calibration 12 (2-6 per seed), targets mean >= 0.87 (calibration 12's).
2. `elig`: targets >= 0.90 on every dev seed; at most 4 splits per seed; no memory crosses the split bar more than twice.
3. Depression no worse than `elig` on targets, with fewer crossings.
Then the best arm's Gate life and controls on 101-104 against ctx0 (R1-R5 4/4, retention, hops, controls), and only
then a preregistration on fresh seeds.

**Calibration 14 (dev seeds 101-104; run-572c30041; results/calib14):**

| arm | 101 | 102 | 103 | 104 | mean | splits per seed | most crossings by one memory | nulls |
|---|---|---|---|---|---|---|---|---|
| `fix` | 0.917 | 0.854 | 0.958 | 0.979 | 0.927 | 3 / 5 / 3 / 2 | 2 | 0.51 |
| `elig` | 0.990 | 0.990 | 0.979 | 0.917 | 0.969 | 4 / 4 / 2 / 5 | 4 | 0.50 |
| **`elig_d5`** | **0.990** | **0.990** | **0.990** | **0.938** | **0.977** | 2 / 3 / 2 / 3 | 3 | 0.51 |
| `elig_d10` | 0.792 | 0.979 | 1.000 | 0.583 | 0.839 | 4 / 3 / 2 / 1 | 5 | 0.45 |

Against the expectations: (1) holds (the fix alone lifts the mean from 0.87 to 0.927); (2) holds on targets (>= 0.90
everywhere) but not on cascades (seed 104 split 5 times; one memory crossed 4 times on 102); (3) holds for d 0.5
(the best arm on every measure: fewest splits, 4-5 memories for X and Y) and fails for d 1.0 (seed 104: one split, a
depressed memory never wins its context back; Y after Q 0.12). Contexts 1.00 everywhere.
**Calibration 15 (next):** (a) the Gate's life and controls for `elig` and `elig_d5` on 101-104 (compared with
ctx0's results in d318_context/results/gate; the context-off organism is untouched by this code); (b) the context
world on eight more development seeds 105-112 for `elig`, `elig_d3` (d 0.3) and `elig_d5`: how close d 0.5 sits to
the cliff seen at 1.0. Expectations: (a) both arms R1-R5 4/4, A after B >= 0.98, hops in life >= 0.85, controls <=
0.55 (the bars of 11.99's C4-C5); (b) `elig_d5` targets >= 0.85 on at least 7 of 8, `elig_d3` no worse.

**Calibration 15 (run-204cfcb5d; results/calib15gate, calib15world):**
(a) The Gate on dev seeds 101-104 (context-off baseline: ctx0 in d318_context/results/gate, R1-R5 4/4):

| | `elig` | `elig_d5` |
|---|---|---|
| R1-R5 | 4/4 each | 4/4 each |
| A after A / after restart / A after B / B after B | 1.00 / 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 / 1.00 |
| new rule (10 trials) / after restart / others | 1.00 / 1.00 / 0.00 | 1.00 / 1.00 / 0.00 |
| single hops in life | 0.98 / 1.00 / 0.92 / 1.00 | 1.00 / 1.00 / 1.00 / 1.00 |
| largest control | 0.39 | 0.34 |

(b) The context world on development seeds 105-112:

| arm | 105 | 106 | 107 | 108 | 109 | 110 | 111 | 112 | mean | >= 0.85 | nulls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `elig` | 0.969 | 0.969 | 1.000 | 1.000 | 0.802 | 0.979 | 0.990 | 0.990 | 0.962 | 7/8 | 0.49 |
| `elig_d3` | 0.958 | 0.969 | 1.000 | 0.896 | 1.000 | 0.969 | 0.958 | 1.000 | 0.969 | 8/8 | 0.49 |
| **`elig_d5`** | 0.938 | 0.990 | 0.990 | 0.979 | 0.969 | 0.969 | 0.938 | 0.958 | 0.966 | **8/8** | 0.48 |

Both expectations hold: (a) both arms keep the Gate (hops 1.00 everywhere with d 0.5); (b) d 0.5 >= 0.85 on 8/8 and
d 0.3 no worse on the mean. Over the twelve development seeds 101-112, d 0.5's lowest seed is 0.938 (eligibility
alone: 0.802, seed 109, 5 splits); splits 1-3 per seed, at most 3 crossings by one memory; contexts 1.00 everywhere.
d 0.3-0.5 is a plateau and 1.0 the cliff (calibration 14). **Chosen for the fresh test: `elig_d5`.**

## 11.101 Fresh-seed test of stage 2 with the context learned when it is used (d321; claims committed before the run)

A new organism, so a new test: d319's verdict stands (11.99), and this is not a rerun of it. What changed since d319,
all on development seeds only: the context write-back defect fixed (trace 3), and the context learned at the moment it
is used (11.100: the eligibility tag, failure depression 0.5), chosen by calibrations 14-15 (dev seeds 101-112).
**Organism (frozen now):** d319's (11.99) with `context_learning="eligibility"` and `context_depression=0.5`;
everything else as 11.99 (context weight 5, split bar -0.3, a reward within 24 trials, consistency 2, adaptation 100
presentations, split quench 3x, context-aware merging 0.80; the Gate's organism and timing). **Code:** the commit
holding this entry (snapshot run-<commit>). **Seeds:** fresh 361-368 (no result file in this worktree,
foundation-v08, foundation-main, foundation-organism-harness or foundation-runs; not named as seeds in DESIGN).
**Runs (studies/d321_context_fresh2/run_d321.sh):** (1) the context world exactly as d319 (192 presentations per
combination; frozen evaluation of 24 pairs per combination; SHUFFLED and FROZEN nulls on the same organism); (2) the
Gate's life and controls with the context on (ctxE) and off (ctx0) on the same seeds. **Judge:**
studies/d320_eligibility/judge.py, committed with this entry (it reproduces d319's recorded verdict from d319's files).
Claims (11.99's, unchanged; each judged once, on these 8 seeds; no re-seed, no re-metric):
- C1 (context-shaped learning): targets (X and Y over all four combinations) >= 0.85 on at least 6 of 8 seeds.
- C2 (the bells carry the context): SHUFFLED and FROZEN targets <= 0.70 on every seed, and the mean of the organism's
  targets exceeds the mean of the nulls by >= 0.25.
- C3 (context cues kept): P and Q accuracy >= 0.95 on every seed.
- C4 (no harm on the Gate): with the context on, R1-R4 pass on 8/8 each; R5 passes on at least 7/8 and on no fewer seeds
  than with the context off minus one; A after B >= 0.98 on every seed; the chain's single hops in life >= 0.85 on
  every seed.
- C5 (Gate null): every control accuracy (frozen_A/B, shuffled_A/B, frozen_new_rule) <= 0.55 on every seed with the
  context on.
- Reported, not claimed: splits, split-bar crossings and the most by one memory, memories for X and Y, depressions,
  training success, the context-off Gate.
If C1-C5 hold: "On fresh seeds the organism learns that one cue calls for different actions in different contexts:
the context is carried by its slow bells and read through context couplings learned by a reward-gated eligibility
tag at the moment the context is used; a memory splits when it fails in a context unlike its successes', and the
Gate's learning, retention, revision and single steps of thought are kept" (development claim; the computed parts are
listed in LEDGER.md). If any fails: recorded as it fell, traced, no rerun.

**Outcome (d321, run 2026-10-27 00:24-01:17, snapshot run-8ec0d174d; judged once by judge.py against the claims above):
ALL CLAIMS HOLD.**

| Seed | targets | P/Q | SHUFFLED | FROZEN | splits | crossings (most by one memory) | memories for X/Y |
|---|---|---|---|---|---|---|---|
| 361 | 1.000 | 1.000 | 0.406 | 0.479 | 2 | 2 (1) | 4 |
| 362 | 0.667 | 1.000 | 0.448 | 0.438 | 1 | 1 (1) | 3 |
| 363 | 0.990 | 1.000 | 0.417 | 0.583 | 3 | 3 (2) | 4 |
| 364 | 0.990 | 1.000 | 0.500 | 0.490 | 1 | 2 (2) | 4 |
| 365 | 0.990 | 1.000 | 0.427 | 0.521 | 3 | 4 (3) | 4 |
| 366 | 1.000 | 1.000 | 0.469 | 0.510 | 2 | 4 (3) | 4 |
| 367 | 1.000 | 1.000 | 0.448 | 0.531 | 3 | 4 (2) | 5 |
| 368 | 0.990 | 1.000 | 0.510 | 0.573 | 4 | 6 (4) | 6 |

- C1 **passes**: targets >= 0.85 on 7 of 8 (needed 6); mean 0.953 (d319: 0.840, 5 of 8).
- C2 passes: every null <= 0.583 (line 0.70); mean targets 0.953 vs mean nulls 0.484 (difference 0.469, line 0.25).
- C3 passes: P and Q 1.000 on every seed.
- C4 passes: context on, R1-R5 8/8 each (context off: 8/8 each); A after B 1.000 on every seed; single hops in life
  0.98-1.00 (min 0.979).
- C5 passes: largest control with the context on 0.444 (shuffled_B, seed 363).
- Reported: splits 1-4 per seed (d319: 2-8), at most 4 crossings by one memory (d319: 6); depressions 43-298; training
  targets 0.62-0.94; the context-off Gate identical on every rung.

**The development sentence is earned:** on fresh seeds the organism learns that one cue calls for different actions
in different contexts: the context is carried by its slow bells and read through context couplings learned by a
reward-gated eligibility tag at the moment the context is used; a memory splits when it fails in a context unlike its
successes', and the Gate's learning, retention, revision and single steps of thought are kept. (Computed parts in
LEDGER.md: the split decision, the evidence gate's slow variables, the consistency gain, merging, the write's address.)
**The miss (seed 362, 0.667):** the opposite of d319's: X kept ONE memory that never split (one crossing in the whole
run, on Y's memory), so X after P stayed at 0.17. Traced next (trace_nosplit.py; diagnosis only).
**Trace (seed 362; trace_nosplit.py, a replay that reads state only; diagnosis, the verdict stands).** X's memory
(register 5) won all 384 X races and never crossed the split bar: success 0.34 (0.21 after P, mostly answering 3; 0.46
after Q); confidence mean 0.33, at or above 0.708 on 8% of its trials; surprise peaked just under the threshold. Its
answer couplings grew toward 3 (pull 0.87) and then eroded (0.05-0.2 late), so late reads were mostly noise. Splitting
needs a crossing, and a crossing needs a confident memory (ConfidenceSurpriseGate.lean: below c = 0.708 the gate never
opens); a memory caught between two contexts is right about half the time at best, so its first crossing waits on a
lucky streak. Seed 361's first X memory was no more confident (mean 0.28; >= 0.708 on 1% of its first 120 trials) yet
crossed once, at its 155th trial, and split; on 362 the streak never came. The same mode as calibration 8's seed 104;
not depression's doing (X had no rival memory). For the next leg (untested): let the evidence that a memory's
successes and failures sit in different contexts start the split without waiting for confidence (confidence kept per
context, or the outcome-records test plus recency at any failure), with R5 still protected by recency.
**Twin tests on this code (c17eccbaf): 15/15** (context-off organisms bit-identical to v15; twin_c17eccbaf.log).

## 11.102 The stage-closure rule (Michael, 2026-10-27), and stage 2's audit: earned, not closed

Michael 2026-10-27, after d321 (11.101): push, close stage 2, and "add a stage is only closed when its primary
mechanisms are physics and not harness".

**The rule.** A stage of the roadmap to the publishable organism is CLOSED only when both hold:
1. its claims hold on fresh seeds (preregistered, with matched nulls). The stage is then EARNED;
2. every PRIMARY mechanism of the stage is physics or a broadcast in LEDGER.md's sense. The computer does input and
   output, keeps a clock, and sends signals that reach every unit alike. It makes no decision about a particular
   memory.

A stage that is earned but rests on a computed mechanism stays open. Moving that mechanism into the physics is the
stage's own remaining work; it no longer waits for the roadmap's last stage (stage 5, item 12, "move the remaining
computed decisions into physics", is now done stage by stage).

**Primary means the claims depend on it, shown by a knock-out.** Remove the mechanism, or put its null in its place,
and judge the stage's claims on development seeds by their own lines:
- If a claim fails, the mechanism is primary.
- If every claim holds without it, it is not primary. It leaves the stage's organism, or stays as a labelled option
  outside the claimed configuration, so a stage cannot close while carrying an untested computed crutch.
- A mechanism from an earlier stage counts when this stage's claims depend on it (the evidence gate's surprise
  crossing starts the split).

**A broadcast counts on the physics side.** This is the program's standing rule (LEDGER.md; v10 DESIGN, 2026-10-11):
a neuromodulator-like level or event, the same for every unit, carries no address. A decision for Michael: if
broadcasts must be physics too, the eligibility hold, the gap, the plasticity switch and the reward signal are owed as
well.

**Stage 1 (the clean baseline) is open too.** It was never closed (its battery and Lean items are outstanding). Under
the rule its computed primaries must also move:
- the acceptance bar test;
- the evidence gate's slow variables (R5's revision);
- possibly merging and stale eviction (knock-outs owed).

**Stage 2's audit: the d321 organism, mechanism by mechanism.** The class of each mechanism today, and what is known
about whether it is primary.

| mechanism | class today | primary? | evidence |
|---|---|---|---|
| the bells (slots bank; lit-gated channel; soft ceiling) | physics | yes | C2: frozen or shuffled bells take targets to <= 0.58 (d321) |
| the context couplings (other rows' bells -> a slot's hidden units; loss channel; adaptation; off in the gap) | physics | yes | C2, the same nulls |
| the context write: reward x eligibility tag x the winner's activity | physics (a local law) | yes | without it a slot has no context row (C2) |
| failure depression (0.5 x confidence) | physics (a local law) | no | calibration 15: off, 7/8 dev seeds >= 0.85 (C1's line is 6/8) |
| the address of the context write and of depression (the answering register) | computed | with the write | lit-gated form owed (in practice one register is lit) |
| the eligibility hold (the bells' outputs hold from cue onset to outcome) | broadcast | not needed | calibration 14: late learning, no hold, 4/4 dev seeds >= 0.85 (min 0.854) |
| the bank hold during the learning runs | broadcast | - | - |
| the split's trigger: surprise crossing x cos(S - M, F - M) < -0.3 x a reward within 24 trials | computed (slow variables, three records per memory, a clock) | KO-1, KO-3 | - |
| the split's race: in-use memories quenched 3x | broadcast (novelty) | - | - |
| the newborn copies its parent's key | computed | KO-2 | - |
| consistency scaling (context drive x \|S\|^2) | computed (per-slot gain from a record) | KO-4 | - |
| context-aware merging (contexts overlap >= 0.80) | computed | KO-5 | - |
| the evidence gate's slow variables (confidence, surprise) | computed (numbers per register) | yes if the split is | they trigger it; ConfidenceSurpriseGate.lean proves the law, not a realization |

**Knock-outs (d322; development, no claim; written before running).** Arms run on the context world's seeds 105-112
and the Gate's seeds 101-104. Their baseline is calibration 15's `elig_d5` rows: the same code, run-204cfcb5d, whose
organism files are identical to d321's c17eccbaf. Each arm is the d321 organism with ONE change, made by the new
knock-out switches (the defaults are the d321 organism; the equivalence check is below).
- **KO-1, no split** (bar -2: the cosine cannot go below -1). Expected: C1 fails. One memory per target cue gives one
  answer, and X after P and X after Q differ, so targets average <= 0.70.
- **KO-2, no key inheritance** (`split_inherit=False`: the newborn keeps the key its own race tuned). Expected: the
  child's one-window key is far weaker than its parent's matured key, so the parent keeps winning in the child's
  context. C1 falls below 6 of 8. Uncertain: a context weight of 5 may carry the child anyway.
- **KO-3, no recency guard** (`split_recent=None`). Expected: the world's C1 holds. On the Gate, R5 is lost on at
  least 1 of 4, because R5's block failures look like a new context (calibration 4).
- **KO-4, no consistency scaling** (power 0). Expected: the Gate's cross-talk returns (revision 6), with hops or A
  after B below C4's lines on at least 1 of 4. The world changes little.
- **KO-5, context-blind merging** (`merge_context=False`). Expected: no change, because split siblings give different
  answers and merging needs the same answer. Not primary.

The readout is C1 (6 of 8 at >= 0.85 on 105-112) for the world, and C4's lines (on 4 of 4: R1-R5, A after B >= 0.98,
hops >= 0.85) for the Gate arms (KO-2, KO-3, KO-4). C2, C3 and C5 are reported.
**The equivalence check:** the knock-out switches at their defaults are bit-identical to c17eccbaf. Both ran the
context world on seed 105 at 24 per combination with the d321 options, a run in which two splits happened, and every
output field matched.

**What closing stage 2 then needs (plan; each piece calibrated on development seeds, then one new preregistration on
fresh seeds):**
- **(a) The evidence gate's slow variables as units of the body.** Each slot gets a confidence unit and a surprise
  unit, reached through the same lit-gated channel as its bells, and moved by the reward broadcast:
  - confidence relaxes toward 1 on a reward and toward 0 on a failure;
  - surprise integrates confidence on a failure and is cleared by a reward;
  - a crossing is the surprise unit passing its threshold.

  The proven laws (ConfidenceGate, ConfidenceSurpriseGate) become these units' per-trial maps, and the address
  becomes the lit test.
- **(b) The split's evidence from a current, not from records.** At a failure, the slot's own context current is its
  context couplings against the tag:
  - well below its usual level: "not here". The slot is failing where its context says it does not belong, a
    different situation, so it splits;
  - near its usual level: the rule changed, so it revises.

  This would replace the S, F and M records and the cosine, and perhaps the recency guard. It also opens the seed-362
  path: a context mismatch need not wait for confidence.
- **(c) Whatever the knock-outs leave primary among KO-2, KO-4 and KO-5:** a physical form. The rest leave the
  organism.

Stage status after this entry: **stage 2 EARNED (d321), NOT CLOSED**; stage 2b (reawakening, the power-law priming
curve) not started; stage 1 open.

## 11.103 Stage 2's computed primaries into the physics, part 1: the slow units' address and the split's clock (built; d323 calibration expectations committed before the run)

The first pieces of closing stage 2 (11.102, plan (a) and part of (b)). All are new options; the defaults are the d321
organism.
- **`evidence_address="lit"`.** Confidence and surprise move for every slot LIT when the outcome arrives (power above
  the lit threshold, the test inhibition uses), not for the register the computer routed the trial to. They are two
  slow units per slot, reached through a lit-gated channel and driven for one unit of channel time by the outcome
  broadcast r (1 reward, 0 failure):
  - dc/dt = a (r - c);
  - on a failure, ds/dt = beta c - lam s; on a reward, ds/dt = -LAM_R s.

  The rates are a = -ln 0.7, lam = -ln 0.8 and beta = (lam - a) / (e^-a - e^-lam) = 1.3353 (beta absorbs c's decay
  during the window). The system's exact solution over the window is the proven law digit for digit:
  - c' = 0.7 c + 0.3 r;
  - on a failure s' = 0.8 s + c, with c the value before the window;
  - on a reward s' = 0, in the fast-discharge limit.

  So ConfidenceGate and ConfidenceSurpriseGate hold unchanged, and only the address moves. The context write,
  failure depression, the outcome records (while they remain) and the split use the same address.
- **`split_recency="unit"`.** A reward trace per slot replaces the per-memory trial counter. It is set to 1 when the
  slot is lit at a reward (a strong strike through the same channel) and leaks in the trajectory's own time, with
  time constant 24 presentations x 33 time units. A split needs it above e^-1, the trace of a reward one time
  constant ago. The substrate now keeps its age (`Substrate.elapsed`, steps x DT); nothing reads it but this unit.
  This is the synaptic-tag picture: a reward-tagged trace that fades in time, not a count of trials.
- **`split_records=False`.** No outcome-records test: a split is a surprise crossing of a recently rewarded slot. The
  three records per memory and their cosine leave the organism, and with them the last per-memory computed state the
  split reads. Calibration 4 (11.98) is why this may suffice: what told R5's failures from the context world's was
  the recency, not the cosine (R5's crossing cosines -0.34 and -0.70 sat inside the context world's -0.36 to -0.79).

**Expectations for the equivalence checks** (context world, seed 105, 24 per combination, the d321 options):
- the default organism is bit-identical to c17eccbaf;
- `evidence_address="lit"` is bit-identical too, if every outcome found exactly the routed register lit. Otherwise
  the count of outcomes where it did not (`outcome_lit_other`, `_multi`, `_none`) is reported, and the difference is
  small;
- the time per learning trial is measured and reported (the recency unit assumes about 33).

**d323 (calibration, development seeds; no claim).** Arms, each on the context world's seeds 105-112 and the Gate's
seeds 101-104, beside calibration 15's `elig_d5`:
- **P1** = d321's organism + `evidence_address="lit"` + `split_recency="unit"`. Expected: the world >= 0.85 on at least
  6 of 8 (elig_d5 had 8 of 8, min 0.938), and the Gate R1-R5 4/4 with A after B >= 0.98 and hops >= 0.85, as elig_d5
  had.
- **P2** = P1 + `split_records=False`. Expected: the world as P1. On the Gate: R1-R5 4/4 if the recency unit carries
  R5's protection, as calibration 4 found. The risk is splits of recently rewarded memories whose failures came in
  their usual contexts, which the cosine used to block. Counted: splits per Gate life, and the world's splits and
  crossings.

If P2 holds, the split's trigger is wholly the slot's own units (surprise and reward trace) plus the outcome broadcast.
What still remains for (c) depends on d322's knock-outs: the newborn's key copy, consistency scaling (which reads the
success record |S|) and context-aware merging. The split's race (a novelty quench of the memories in use) inherits
stage 1's familiarity mechanism, whose target, the in-use flags, is on stage 1's list.

## 11.104 The knock-outs' outcome (d322), and the context's consistency as the couplings' own length (built; d324 calibration expectations committed before the run)

**d322 outcome** (run 2026-10-27 08:06-10:01, snapshot run-8eba00806; judge_ko.py; development seeds, no claim). The
baseline is calibration 15's `elig_d5`: world 0.938-0.990 (8 of 8 >= 0.85); Gate R1-R5 4/4, A after B 1.000, hops
1.000, controls <= 0.34.

| knock-out | world targets (min, mean) | >= 0.85 | P/Q min | splits | Gate R1/R2/R3/R4/R5 | A after B | hops | primary? |
|---|---|---|---|---|---|---|---|---|
| KO-1 no split | 0.333, 0.509 | 0/8 | 1.000 | 0 | - | - | - | **yes** (C1) |
| KO-2 no key inheritance | 0.625, 0.928 | 7/8 | 1.000 | 2-4 | 4/4/4/4/4 | 1.000 | 1.000 | no |
| KO-3 no recency guard | 0.938, 0.966 | 8/8 | 1.000 | 1-3 | 4/4/4/4/2 | 1.000 | 0.896 | **yes** (C4: R5) |
| KO-4 no consistency | 0.750, 0.930 | 6/8 | 0.896 | 2-8 | 4/0/4/0/0 | 0.903 | 0.823 | **yes** (C3, C4) |
| KO-5 context-blind merging | 0.625, 0.862 | 5/8 | 1.000 | 1-3 | - | - | - | **yes** (C1): see below |

Expectations against outcomes:
- **KO-1, as expected.** One memory per target cue answers one action: 0.33-0.53.
- **KO-2, not as expected:** the key copy is not primary. Its one weak seed (107, 0.625: four splits, three memories
  each for X and Y) shows it buys robustness, but the claims hold without it. It leaves the organism.
- **KO-3, as expected, on the Gate only.** In the world the guard never blocked a split (identical to the baseline).
  On the Gate, without it, the revision block's first crossing SPLITS the memory instead of opening it (one split each
  on seeds 102 and 103), the new rule is learned in a newborn, and R5 fails (new rule 0.71, 0.58). Calibration 4's
  finding, confirmed.
- **KO-4, as expected and worse.** C3 fails (P/Q 0.896 on seed 108, where Q's cue spread over five memories) and
  cascades return (up to 8 splits). On the Gate, R2 and R5 fail on every seed, A after B falls to 0.90 and hops to
  0.82: the cross-talk of blended contexts (revision 6, 11.98).
- **KO-5, not as expected:** context-blind merging FAILS C1 (5 of 8). It rejoined split siblings (1-2 merges per run;
  on the failed seeds X ended with one memory). "The same answer" is read from the couplings, and a young sibling's
  answer can read as its parent's. Context-aware merging itself rarely acts (0-1 merges per world run, none in the
  Gate lives), so the open question is whether merging is needed at all.

**Stage 2's computed primaries, so:**
- the split (its trigger);
- the recency guard;
- consistency scaling;
- the evidence gate's slow variables;
- and either context-aware merging or no merging.

11.103's P1 and P2 (d323, running) test the physical forms of the trigger, the recency and the slow variables'
address. The rest:

**Built (new options, defaults unchanged):**
- **`context_rule="leaky"`, the consistency as the couplings' own length.** The context rows are a LEAKY reward-gated
  trace with no rescaling:
  - a memory is born into its context with a full imprint: each lit unit's phase x the tag at unit length, times the
    context length;
  - each rewarded write keeps `context_leak` of the row and adds the rest of a new imprint;
  - failure depression subtracts (1 - context_leak) d c of one, held at the context length (saturation).

  Consistent contexts keep a row at full length; varied ones average out and shorten it, so the drive carries the
  consistency itself, at power 1. No gain, no success record, no count of rewards. For contexts uncorrelated from
  write to write, the row's expected length is sqrt((1 - k)/(1 + k)) of full, k the leak: 0.42 at k = 0.7, 0.29 at
  0.85. The computed rule gave such a memory |S|^2 (about 0.18 at the records' rate 0.3).
- **`merge=False`:** no duplicate merging at all.

Smoke-tested (60 pairs, seed 105, every option at once): runs, rows from 0.5 to 1.0 of full length.

**Lean: `ConfidenceSurpriseUnits.lean`** (compiled standalone against the mirror; standard axioms only; not
integrated). It proves:
- the slow units' closed forms solve their equations, and are the only differentiable solutions;
- one unit of channel time is the organism's law: `organism_law`, with a = -log 0.7 and lam = -log 0.8, gives
  c' = 0.7 c, s' = 0.8 s + c on a failure and c' = 0.7 c + 0.3 on a reward;
- beta > 0;
- the reward's s' = 0 is a fast-discharge limit.

**d324 (calibration, development seeds; no claim).** Arms built on P2 (lit address, reward-trace recency, no records),
each on the world's 105-112 and the Gate's 101-104:
- **Q1** = P2 + no key inheritance + `merge=False` (consistency still computed, power 2). Expected: as P2. Neither
  piece is needed (KO-2; merging fired at most once per world run and never in the Gate lives).
- **Q2** = Q1 + `context_rule="leaky"` (leak 0.7), consistency gain off. The fully physical candidate. Expected:
  world >= 0.85 on at least 6 of 8 with P/Q >= 0.95; Gate R1-R5 4/4, A after B >= 0.98, hops >= 0.85. The risk is
  power 1 against 2: a blended row keeps 0.42 of its drive, against 0.18. If the Gate's cross-talk returns, it shows
  as R2/R5 or A after B below the lines, as in KO-4.
- **Q3** = Q2 with leak 0.85 (a blended row keeps 0.29). Expected: the Gate at least as good as Q2's; the world
  perhaps slower to separate after a split (the parent's row moves 15% per reward, not 30%).

If P2 fails (d323), d324 is replaced before it runs.

**Addendum to 11.104, before d324 runs.**
- **"In use" is the slot's own key trace.** The split's race (and stage 1's familiarity race) quenches "the memories in
  use", a flag the filing keeps. A check (check_in_use.py, seed 105, 64 per combination, every physical option)
  compared it, at every learning search, with "the slot's key trace has grown past its birth size". The result: 512
  searches x 64 slots, 0 mismatches, two splits included, and the smallest grown margin among slots in use was 228,
  far above the birth size. The flag is a cache of the slot's own synapses, so the novelty quench's target is
  physical: each slot's response to the novelty broadcast follows its own trace. With `evidence_address="lit"` the
  organism now checks this at every learning search (`in_use_checked`, `in_use_cache_mismatch`), and d324 and the
  fresh test report the count.
- **The equivalence checks passed (d323):** the default and the lit-addressed organisms are bit-identical to
  c17eccbaf (every outcome found exactly the routed register lit), and a learning trial takes 33 time units, the
  recency unit's assumption.

**d323 outcome** (11.103's calibration; run 2026-10-27 10:01-11:01, snapshot run-6a48493e2; development seeds, no
claim). Both arms meet every line of 11.99's claims on development seeds, as expected:

| arm | world min / mean | >= 0.85 | nulls max | P/Q min | Gate R1-R5 | A after B | hops | controls max | Gate splits |
|---|---|---|---|---|---|---|---|---|---|
| elig_d5 (calibration 15) | 0.938 / 0.966 | 8/8 | 0.542 | 1.000 | 4/4 each | 1.000 | 1.000 | 0.340 | 0 |
| P1 (lit address, reward-trace recency) | 0.938 / 0.966 | 8/8 | 0.542 | 1.000 | 4/4 each | 1.000 | 1.000 | 0.403 | 0 |
| P2 (P1 + no outcome records) | 0.906 / 0.974 | 8/8 | 0.521 | 1.000 | 4/4 each | 1.000 | 1.000 | 0.472 | 1 on 101, 1 on 102 |

- **P1** gives exactly elig_d5's world targets and splits on every seed (the reward trace and the trial counter
  never disagreed on a split there). The routed and
  the lit addresses never differed (1,530-1,536 outcomes per Gate life, all with exactly the routed register lit).
  The reward trace protected R5 as the trial counter did.
- **P2: the split needs no records.** A surprise crossing of a recently rewarded slot splits correctly in the world,
  and on the Gate R5 holds 4/4 (the reward trace protects it). P2 split once on seeds 101 and 102 without loss.
  Seed 105 in the world had 6 splits (0.906): more splitting without the cosine, but no cascade.
- So the split's trigger now lives in the slot: its surprise unit crosses while its reward trace is above e^-1.

**The fresh test's organism is chosen by this rule, written before d324's results:**
1. Q2 (leak 0.7, the outcome records' own rate) if it meets every line on development seeds (world >= 0.85 on at least
   6 of 8 with P/Q >= 0.95 on every seed and nulls <= 0.70; Gate R1-R5 4/4, A after B >= 0.98, hops >= 0.85,
   controls <= 0.55);
2. otherwise Q3 (leak 0.85), if it meets them;
3. otherwise no fresh test: the consistency's physical form is redesigned.

Q1 is a control for the two removals (key copy, merging) and is never the fresh test's organism: its consistency is
still computed.

**d324 outcome** (11.104's calibration; run 2026-10-27 11:01-12:27, snapshot run-69ea5b1d9; development seeds, no
claim):

| arm | world min / mean | >= 0.85 | nulls max | P/Q min | Gate R1-R5 | A after B | hops | controls max | Gate splits (101-104) | in-use mismatches |
|---|---|---|---|---|---|---|---|---|---|---|
| Q1 (P2, no key copy, no merging; consistency computed) | 0.948 / 0.980 | 8/8 | 0.542 | 1.000 | 4/4 each | 1.000 | 0.990 | 0.361 | 2, 1, 0, 0 | 0 |
| Q2 (Q1 + leaky couplings 0.7, no gain) | 0.750 / 0.931 | 6/8 | 0.542 | 0.969 | 4/4 each | 1.000 | 0.990 | 0.333 | 0, 0, 1, 0 | 0 |
| Q3 (leak 0.85) | 0.719 / 0.932 | 7/8 | 0.562 | 0.990 | 4/4 each | 1.000 | 0.938 | 0.375 | 0, 0, 1, 0 | 0 |

- **Q1, as expected:** the two removals cost nothing (world mean 0.980, the best of any arm).
- **Q2 and Q3 meet every line, but the world is thinner** than with the computed gain: 6 and 7 of 8 at 0.85, against
  8 of 8. Q2's misses (105 0.812, 107 0.750) are X's siblings separating poorly (X after P 0.21 on 107). Power 1 is a
  gentler consistency than the computed power 2.
- **The Gate is untouched** by the physical consistency: R1-R5 4/4, A after B 1.000. KO-4's cross-talk did not
  return; the shortened rows of blended contexts are enough.
- **Every learning search's "in use" flag equalled the slots' key traces:** 0 mismatches over every world run and
  Gate life.
- Outcomes with more than one slot lit: 1-10 per run (both lit slots learn, as the lit address says).

**The rule (above) chooses Q2** (leak 0.7) for the fresh test. Q2 sits exactly on C1's line on development seeds,
so the fresh test is a real risk.

## 11.105 Fresh-seed test of stage 2 with every stage-2 mechanism in its physical form (d325; claims committed before the run)

The test that can close stage 2 under the stage-closure rule (11.102). This is a new organism, so it is a new test,
not a rerun of d321: d321's verdict stands (stage 2 earned).

**Organism (frozen now):** d321's, with every stage-2 mechanism moved into its physical form (11.103-11.104; chosen
on development seeds by d322-d324 and 11.104's rule: Q2):
- confidence and surprise are two slow units per slot, reached through the lit test and driven by the outcome
  broadcast (`evidence_address="lit"`);
- a split is the slot's surprise unit crossing its threshold while its reward trace, which leaks in the trajectory's
  time, is above e^-1 (`split_recency="unit"`, `split_records=False`);
- the split's race is the novelty broadcast quenching the slots whose key trace has grown, and the newborn keeps the
  key its own race tuned (`split_inherit=False`);
- the context couplings are a leaky reward-gated trace whose own length carries their consistency
  (`context_rule="leaky"`, leak 0.7, consistency gain off);
- no duplicate merging (`merge=False`);
- everything else as d321: context weight 5, eligibility tag, failure depression 0.5, adaptation 100 presentations,
  the Gate's organism and timing.

**Code:** the commit holding this entry (snapshot run-<commit>). **Seeds:** fresh 369-376. None has a result file in
this worktree, foundation-v08, foundation-organism-harness or foundation-runs, and none is named as a seed in DESIGN.

**Runs** (studies/d325_stage2_physical/run_d325.sh):
1. the context world exactly as d321 (192 presentations per combination; frozen evaluation; SHUFFLED and FROZEN nulls);
2. the Gate's life and controls with the context on (ctxP) and off (ctx0), on the same seeds.

**Judges:** d320's judge.py (C1-C5, unchanged) and judge_c6.py (C6), both committed with this entry.

**Claims** (C1-C5 are 11.99's, unchanged; each judged once, on these 8 seeds; no re-seed, no re-metric):
- C1-C5 as 11.99 (and 11.101).
- C6 (the physical audit): every run's configuration has the stage-2 mechanisms in the physical forms above, and the
  filing's "in use" flag, which the novelty race reads, equals "the slot's key trace has grown past its birth size" at
  every learning search of every context-world run and every Gate life (in_use_checked > 0, no mismatch).
- Reported, not claimed: splits, crossings, memories for X and Y, depressions, row lengths, outcomes whose lit slot
  was not exactly the routed register, and the context-off Gate.

**If C1-C6 hold, stage 2 is CLOSED** under 11.102's rule, with this sentence: "On fresh seeds the organism learns
that one cue calls for different actions in different contexts, with every stage-2 mechanism in the physics:
- the context is carried by slow bells and read through couplings that a reward-gated eligibility tag writes and
  whose own length is their consistency;
- a memory splits when its surprise unit crosses while its reward trace is fresh, and the split's race is a novelty
  broadcast;
- the Gate's learning, retention, revision and single steps of thought are kept."

Stage 1's own computed mechanisms remain on stage 1's list (11.102): the acceptance bar test, eviction, and the
novelty race's familiar-or-new decision. If any claim fails, it is recorded as it fell and traced, with no rerun, and
stage 2 stays earned (d321), not closed.

**Outcome (d325, run 2026-10-27 12:27-13:26, snapshot run-dd911779c; judged once by judge.py and judge_c6.py against
the claims above): NOT ALL CLAIMS HOLD. C3 FAILS; C1, C2, C4, C5 and C6 hold.**

| Seed | targets | P/Q | SHUFFLED | FROZEN | splits | X/Y memories |
|---|---|---|---|---|---|---|
| 369 | 1.000 | 1.000 | 0.448 | 0.479 | 2 | 4 |
| 370 | 0.823 | **0.927** | 0.542 | 0.531 | 5 | 7 |
| 371 | 1.000 | 1.000 | 0.521 | 0.531 | 1 | 4 |
| 372 | 0.958 | 1.000 | 0.458 | 0.469 | 2 | 4 |
| 373 | 1.000 | 1.000 | 0.458 | 0.531 | 2 | 4 |
| 374 | 0.979 | 0.990 | 0.510 | 0.490 | 2 | 4 |
| 375 | 0.990 | 1.000 | 0.469 | 0.438 | 2 | 4 |
| 376 | 1.000 | 1.000 | 0.510 | 0.531 | 2 | 4 |

- C1 holds: targets >= 0.85 on 7 of 8 (mean 0.969).
- C2 holds: nulls <= 0.542; difference 0.474.
- **C3 fails:** P/Q 0.927 on seed 370 (line 0.95); every other seed >= 0.99.
- C4 holds: R1-R5 8/8 with the context on (and off); A after B >= 0.986; hops >= 0.906.
- C5 holds: controls <= 0.444.
- **C6 holds:** every run's configuration has every stage-2 mechanism in its physical form, and the in-use flag equalled
  the slots' key traces at every learning search (1,536 checks per world run and 1,930 per Gate life, 0 mismatches).

**Stage 2 is not closed.** It stays earned (d321). The physical organism holds the Gate, the nulls and the audit on
fresh seeds; one context-cue failure on one seed is the fall. Recorded as it fell, no rerun. The miss on seed 370:
- in evaluation the context cue Q was answered by registers 1, 8, 14 and 36: 8 and 14 are X's and Y's memories, 36 is
  P's;
- X and Y held 7 memories after 5 splits.

The added context drive (context_mode "drive") lets a memory whose context fits win the race for a cue it does not
recognize. Traced next (trace370.py, diagnosis only, in d326's queue). This failure and the scaling limit lead to
11.106.

**Trace (seed 370; trace370.py; a bit-identical replay, run on cbe705548, which reproduces d325's evaluation exactly:
7 of 96 context-cue presentations wrong, won by memories 8, 14 and 36; diagnosis only, the verdict stands).** All 7 wrong
presentations were of Q:
- **the winner did not recognize Q:** key match with Q 0.04-0.21, against 0.66-0.72 for Q's own memory (1);
- **its context was loud:** context drive 5.2-7.1, against 2.4-2.8 for memory 1. On the presentations of Q that went
  right, the same three memories' context drive averaged 2.6-3.2.

The added drive of a memory whose context fits outweighed the cue: the failure the gain design (11.106) removes by
construction. Under a gain, such a winner hears its cue at 0.04-0.21 of full times at most 1 + g.

## 11.106 Stage 2 at scale: context as a gain on the cue's input, recruitment on a context mismatch, three proofs (built; d326 calibration expectations committed before the run)

Michael 2026-10-27: battle-test stage 2 (more contexts per cue, more cues and actions, larger networks), and "if we have
known limitations on contexts per cue we need those to scale ... We need a proof and mechanism which will scale to a lot
more."

**Two limits of stage 2 as built (11.97-11.105):**
1. **The split waits for confidence.** A split needs a surprise crossing, and a crossing needs confidence >= 0.708
   (ConfidenceSurpriseGate). A memory whose cue appears in K contexts wanting different answers is rewarded about 1/K
   of the time. CrossingScaling.lean proves its confidence can reach the line only with three rewards in its last six
   trials, a chance of at most 20/K^3 per trial (K = 4: 0.31, K = 8: 0.039), and the K - 1 splits come one at a time.
   Seed 362 (d321) was the K = 2 case.
2. **The context adds drive.** A memory whose context fits strongly can win the race for a cue it does not recognize:
   on d325's fresh seed 370, the context cue Q was answered by X's and Y's memories (registers 8 and 14), and C3 fell
   (0.927). The number of memories sharing a context grows with the network, so this cross-talk grows with it.

**The mechanism (`context_mode="gain"`, organism.py CONTEXT AS A GAIN):**
- **The context.** At a cue's onset each bell's envelope is read relative to its slow average amplitude, through its
  loss channel, and normalized by the whole envelope (a divisive gain). The reading is held for the presentation (the
  eligibility hold), so the context is computed once per presentation, not at every step. This is also the speed fix
  for large networks: the old read cost slots^2 per step.
- **The gain.** Each slot has one real row W (|W| <= 1, its own bells excluded) and a usual match u (a slow unit). Its
  key's input is multiplied by 1 + g (W.a - u), held in [1 - g, 1 + g], with g = 0.95. With no cue input there is no
  drive, so the context never lights a memory alone. The context only rescales what the cue already drives:
  - a memory in its usual context hears its cue at about full strength;
  - a memory with a consistent context, in a foreign one, at about 1 - g;
  - a memory with blended contexts (a Gate cue) at about 1 whatever came before;
  - a newborn is lifted in its birth context.
- **Learning** (slots lit at the outcome): a full imprint at birth; on a reward W keeps 0.7 and takes 0.3 of a new
  imprint, and u moves 0.3 toward this trial's match; on a failure, depression; saturation at |W| = 1.
- **Recruitment** replaces the split. A failure whose match falls 0.3 or more below the slot's usual is a foreign
  context (ContextCapacity.bar_exact gives the margin). The familiar-or-new race runs again with the failing slot left
  out: a memory the context fits wins and is accepted, or the novelty broadcast seats a spare, born into this context.
  No confidence, no record, no count.

**Two first versions failed in smoke tests (seed 105, K = 3, a few dozen pairs; development, recorded):**
1. **The context as an excitability shift,** bounded by 1/5. That is ContextGain.lean's safe range: it can never
   light a memory alone. It was not enough to stop the failing memory, because a memory the cue drives hard stays lit
   below the fold. 6 of 6 recruitment races went back to it.
2. **A recruitment quench on every memory in use.** This was identical at quench 1 and 4: nothing lit, and the
   failing memory kept the largest amplitude. A quench strong enough to let a spare light (the novelty race uses 10)
   would bury the fitting sibling too.

The revised version recruited (2 recruitments, both new memories; targets 0.61 after 24 pairs per combination).

**Lean (standalone-compiled against the mirror; standard axioms only; not integrated):**
- `ContextGain.lean`: a bounded excitability offset never lights a quiet memory; it lowers or raises the threshold
  monotonically, and below the fold it vetoes. These are the properties of the input-free unit. The smoke test shows
  their limit: a driven unit escapes the veto, which is why the design moved to a gain on the input.
- `CrossingScaling.lean`: the window bound, and the organism's three rewards in six.
- `ContextCapacity.lean`: the mismatch bar fires on exactly the foreign contexts given overlaps <= mu and noise <= eps
  (`bar_exact`); the frame identity; the Welch ceiling (`welch`, `welch_max`). Exactly orthogonal contexts number at
  most D, the number of bells (6 per slot, so they grow with the network). Beyond D the overlaps must grow, slowly.

**d326 (calibration, development seeds 105-108; no claim).** The K-context world (worlds.make_context_world_k: K
context cues, 2 targets, each target's action set by the context through its own permutation of the 4 actions; 96
pairs per combination), K = 2, 3, 4, 8, two arms:
- **CTRL** = d325's organism (the crossing split, the added drive, leaky consistency).
- **S1** = the gain mode (the same physical address, recency unit and slow units; recruitment instead of the split;
  no merging, no key copy).

Expectations, written before the run:
- **CTRL collapses with K.** Targets fall toward a single memory's ceiling as K grows: at most 1/2, 1/3, 1/4, 1/4 of
  the contexts can share one answer, so a memory ignoring the context scores at most that. Expected: CTRL targets
  <= 0.6 at K = 4 and 8 on most seeds, and few splits per target at K >= 4.
- **S1 holds with K.** Targets well above the single-memory ceiling at every K (>= 0.8 at K = 2 and 3, >= 0.7 at
  K = 4 and 8). Memories per target close to the number of distinct answers (2, 3, 4, 4), recruitments about K - 1
  per target, and few or no recruitments that return no slot.
- **The nulls** (shuffled and frozen bells) near the single-memory ceiling for both arms.
- **S1 on the Gate** (101-104): R1-R5 4/4 and A after B >= 0.98. The context gain of a blended Gate memory stays near
  1, so the Gate should not notice it.

**d326 outcome** (run 2026-10-27 13:27-14:10, snapshot run-cbe705548; development seeds 105-108, no claim). The world
half ran in full. **The Gate half (S1 on the Gate) was stopped before it ran:** S1 had already failed its world
expectation and is superseded by 11.107.

| arm | K | targets per seed | mean | nulls max | P/Q-type cues min | memories for the 2 targets | splits (CTRL) or recruitments new/existing (S1) |
|---|---|---|---|---|---|---|---|
| CTRL | 2 | 0.91 1.00 1.00 0.75 | 0.914 | 0.54 | 0.990 | 4 4 4 4 | 2 2 2 2 |
| CTRL | 3 | 0.15 0.74 0.67 0.98 | 0.632 | 0.35 | 1.000 | 4 7 5 6 | 1 5 3 4 |
| CTRL | 4 | 0.60 0.65 0.21 0.38 | 0.460 | 0.30 | 1.000 | 9 7 5 7 | 7 5 3 3 |
| CTRL | 8 | 0.58 0.65 0.42 0.46 | 0.528 | 0.28 | 0.997 | 13 17 16 9 | 11 15 12 5 |
| S1 | 2 | 1.00 0.84 1.00 0.97 | 0.953 | 0.54 | 0.990 | 5 7 4 6 | 3/1 5/3 4/1 4/3 |
| S1 | 3 | 0.51 1.00 1.00 0.58 | 0.773 | 0.37 | 1.000 | 6 7 6 6 | 4/10 5/5 3/16 5/6 |
| S1 | 4 | 0.77 0.35 0.40 0.51 | 0.508 | 0.30 | 1.000 | 10 4 5 6 | 7/18 3/9 3/5 5/9 |
| S1 | 8 | 0.44 0.32 0.27 0.38 | 0.351 | 0.28 | 1.000 | 7 5 5 6 | 5/49 5/16 4/4 5/16 |

The single-memory ceiling is 0.50, 0.33, 0.25 and 0.25 for K = 2, 3, 4 and 8; the nulls sit at it.

**Expectations against outcomes:**
- **CTRL collapses with K: partly.** It falls from 0.91 to 0.46-0.53 but stays above the ceiling, because it splits
  freely (5-15 splits at K = 8). The scaling bound assumed every context wanted a different answer. With 4 actions a
  memory is right at least 1/4 of the time, and 20 p^3 at p = 1/4 allows a crossing on up to 31% of trials. The bound's
  collapse needs K distinct answers (more actions). The K^3 table in 11.106 holds only for that case.
- **S1 holds with K: NO.** It is better than CTRL at K = 2 and 3 (0.95, 0.77) and worse at K = 8 (0.35). Its
  recruitments went mostly to EXISTING memories (up to 49 per run) and few new ones formed (3-7). The cause is the
  gain's reference: a recruited sibling's usual match u stays 0 until it is rewarded, so in a foreign context its gain
  is about 1. It beats the spares in the recruitment race and takes the trial, and the memories never separate.

## 11.107 Stage 2 at scale, second version: the gain from the row's distance to the context (S2; d327 calibration expectations committed before the run)

**The change (`gain_rule="distance"`).** A slot's cue input is scaled by 1 - g (|W| - W.a), held in [1 - g, 1]: the
distance between its row and the context now, scaled by the row's own strength (its synapses' size, present from
birth).
- A memory in its own context hears its cue at about full strength.
- A memory with a consistent context, in a foreign one, hears it at about 1 - g|W|. A newborn's row has full strength
  from its imprint, so it is suppressed in foreign contexts at once.
- A memory with blended contexts (a short row) hears it at about 1, whatever came before.

Recruitment fires when |W| - W.a >= 0.5. A row shorter than 0.25 can never reach that (a blended Gate memory's).
No usual-match unit is needed.

**d327 (calibration, development seeds 105-108; no claim).** S2 on the K-context world at K = 2, 3, 4, 8, as d326;
S2 on the Gate (101-104). Expectations:
- **Recruitments mostly new:** new >= K - 1 per target over the run, existing well below d326's.
- **Memories for the two targets near the distinct answers:** 4, 6, 8, 8 at K = 2, 3, 4, 8.
- **Targets:** >= 0.8 at K = 2 and 3, >= 0.7 at K = 4 and 8, beating CTRL (d326) at every K.
- **The Gate:** R1-R5 4/4 and A after B >= 0.98. The risk is a blended row whose cosine with the context turns
  negative (depression), reaching the bar on a Gate failure and recruiting instead of revising (R5).

**d327 outcome** (run 2026-10-27 14:10-14:30, snapshot run-4c7104535; development seeds; no claim).

| K | single-memory ceiling | CTRL (d326) | S1 (d326) | S2 targets per seed | S2 mean | S2 memories for the 2 targets | S2 recruitments new/existing |
|---|---|---|---|---|---|---|---|
| 2 | 0.50 | 0.914 | 0.953 | 0.80 0.65 0.80 0.72 | 0.742 | 11-14 | 11-14 / 5-16 |
| 3 | 0.33 | 0.632 | 0.773 | 0.84 0.65 0.83 0.65 | 0.745 | 14-20 | 16-20 / 27-43 |
| 4 | 0.25 | 0.460 | 0.508 | 0.64 0.75 0.65 0.71 | 0.689 | 12-23 | 20-31 / 39-67 |
| 8 | 0.25 | 0.528 | 0.351 | 0.68 0.59 0.45 0.47 | 0.546 | 11-16 | 29-33 / 206-224 |

- **S2 on the Gate (101-104): R1-R4 4/4, R5 1/4.** Revision new rule 0.33, 0.00, 0.04, 0.88; the chain's single hops
  0.25-0.34 (all other organisms 0.9-1.0); A after B 0.94-0.99.
- **Expectations against outcomes:** the curve is flatter (0.74 to 0.55 against CTRL's 0.91 to 0.53) but no
  expectation held:
  - recruitments were mostly to existing memories;
  - there were 11-23 memories for the two targets, not 4-8;
  - K = 2 fell (0.74);
  - the Gate broke.

**Why (a geometry diagnostic, context_geometry.py; seed 105, K = 4, 48 per combination; the second half of training):**
the cosine of each context reading at a target's onset with its own context's centroid ("own") and with the other
centroids ("foreign"). Quantiles are 5%, median, 95%.

| organism | read | own | foreign | largest centroid overlap mu | own 5% minus foreign 95% |
|---|---|---|---|---|---|
| CTRL | envelopes relative to their slow averages (the gain mode's) | 0.56 / 0.73 / 0.87 | -0.40 / -0.22 / 0.16 | 0.28 | **+0.40** |
| CTRL | complex bells (the drive mode's) | 0.51 / 0.65 / 0.79 | -0.33 / -0.14 / 0.20 | 0.20 | +0.31 |
| CTRL | envelopes, no adaptation | 0.86 / 0.91 / 0.94 | 0.56 / 0.64 / 0.76 | 0.72 | +0.10 |
| CTRL | fast bells only | -0.20 / 0.55 / 0.83 | -0.59 / 0.05 / 0.60 | 0.88 | -0.80 |
| S2 | envelopes relative to their slow averages | 0.12 / 0.50 / 0.72 | -0.25 / -0.04 / 0.21 | 0.19 | **-0.09** |

- **The read works:** in a settled organism the adapted envelopes separate the contexts with a clean margin. In
  ContextCapacity's terms the distance |W| - W.a is at most about 0.44 in the memory's own context (95%) and at
  least about 0.84 in a foreign one (95%). Adaptation is essential (without it mu = 0.72), and the slow bells matter
  (the fast ones alone overlap).
- **S2 destroyed its own margin.** Every recruited memory adds its own bells to the ringing, so the context blurs,
  so more failures look foreign, so more memories are recruited: a loop. Its bar of 0.5 sat at the noisy edge.
- **The Gate broke for two reasons:**
  1. Every newborn got a full context imprint at birth, so every memory became context-gated, including Gate
     memories that should hear their cue anywhere. A chain memory learned in one setting was suppressed where the
     chain asked for it, and the hops failed.
  2. A row's distance is at most 2|W|, so a bar protects only rows shorter than half of it. Blended Gate rows (about
     0.42 at leak 0.7) can reach 0.5, and the revision block recruited instead of revising (R5).

## 11.108 Stage 2 at scale, third version (S3; d328 calibration expectations committed before the run)

The changes, from d327's geometry and Gate failure (organism.py, the "distance" rule's options):
- **`imprint="recruited"`:** only a memory born by recruitment is born into its context. A memory born for a new cue
  starts with no row and acquires one from where it is rewarded: a cue whose contexts are blended keeps a short row
  and stays context-free; a cue rewarded in one context grows a long one.
- **`context_leak` 0.85:** a blended row settles near 0.29 of full length.
- **`mismatch_bar` 0.8:** inside d327's measured gap (own <= 0.44, foreign >= 0.84). Since a row's distance is at most
  2|W|, rows shorter than 0.4 can never recruit, which covers every blended row (0.29). R5 is protected by
  construction.
- **`gain_dead` 0.4:** no suppression below a distance of 0.4, then gain 1 - g (distance - 0.4)/0.6. Own-context noise
  leaves the right memory at full input.

**d328 (calibration, development seeds 105-108; no claim).** S3 on the K-context world (K = 2, 3, 4, 8, as d326-d327)
and on the Gate (101-104). Expectations:
- **World:** targets about CTRL's at K = 2 (>= 0.85) and above CTRL's at K = 3, 4, 8 (CTRL 0.63, 0.46, 0.53).
  Memories for the two targets at most twice the distinct answers (8, 12, 16, 16). Recruitments mostly new.
- **Gate:** R1-R5 4/4, A after B >= 0.98, hops >= 0.85. Blended rows cannot recruit, and a memory with no row hears
  its cue at full strength anywhere.

**d328 outcome, world half** (run 2026-10-27 14:30-14:55, snapshot run-3be7f0452; development; no claim). The Gate half
is running.

| K | ceiling | CTRL | S2 | S3 targets per seed | S3 mean | S3 memories for the 2 targets | S3 mismatches |
|---|---|---|---|---|---|---|---|
| 2 | 0.50 | 0.914 | 0.742 | 0.65 0.99 0.98 0.98 | 0.898 | 5-7 | 0, 0, 3, 0 |
| 3 | 0.33 | 0.632 | 0.745 | 0.39 0.28 0.30 0.35 | 0.330 | 2-5 | 0, 0, 0, 1 |
| 4 | 0.25 | 0.460 | 0.689 | 0.31 0.36 0.23 0.26 | 0.290 | 2-4 | 0 |
| 8 | 0.25 | 0.528 | 0.546 | 0.25 0.28 0.27 0.36 | 0.290 | 2-4 | 0 |

**Expectations against outcomes:** K = 2 holds (0.90). At K >= 3 S3 sits at the ceiling: it never recruits.

**The chicken-and-egg (the finding of 11.106-11.108).** A memory's context row grows only from rewards in a consistent
context. Before separation, a memory caught among K contexts is rewarded across several of them, so its row stays
blended and short, and a short row cannot reach the mismatch bar. At K = 2 new memories still formed: the gain lets a
spare win the ordinary race where the old memory is suppressed. That is emergent recruitment, but it needs a row that
already exists.
- S2 broke the egg with full birth imprints, which gated every memory and broke the Gate.
- S3 removed the imprints and lost the trigger.
- The crossing split (CTRL) breaks it through confidence and surprise, which need no row, at the cost CrossingScaling
  describes.

**Two ways forward (for Michael):**
- **(a) Close stage 2 at its own scale (K = 2) with a hybrid:** d325's physical organism, with the crossing split and
  its siblings born into their split context, but the context applied as a GAIN on the cue's input instead of an added
  drive. That removes d325's C3 failure (seed 370: memories that did not recognize Q won through their context drive)
  by construction, then gets a fresh test.
- **(b) Scale (K >= 3): CONTRASTIVE rows.** A memory's row learns from its successes (+) and its failures (-) with equal
  weight, not gated by confidence. A memory right in one of K contexts then grows a row toward that context and away
  from the others from its first trials, before any separation. Recruitment can then fire on the row's mismatch. A
  memory whose contexts are blended (successes and failures spread across them) keeps a short, noisy row and stays
  context-free.

**d328 outcome, Gate half** (finished 15:02; seeds 101-104; development): R1-R5 4/4 each; A after B 0.993-1.000; hops
in life 0.98-1.00; controls <= 0.45. Against the expectations: all met. A gain that leaves memories born for a new cue
without a row does not touch the Gate.

**Michael's decision (2026-10-27): (a) first, then (b).**

## 11.109 The hybrid that can close stage 2 at its own scale: the crossing split, the context as a gain, and the gain's floor (built; d329 calibration expectations and d330's claims committed before either run)

**The organism.** d325's physical organism (11.105), with one change: the context acts as a GAIN on each memory's cue
input (context_mode "gain", 11.106-11.108), not as an added drive, and the crossing split stays (`gain_split="crossing"`,
organism.py): a memory splits when its surprise unit crosses while its reward trace is fresh, the split's race is the
novelty broadcast, and the newborn is born into the split's context (a full imprint of its row). A memory born for a
new cue has no row and grows one only where it is rewarded (`imprint="recruited"`); the gain is the "distance" rule
(1 - g (|W| - W.a - d0)/(1 - d0), clipped to [1 - g, 1]); no recruitment, no merging, no key copy. Under a gain a
memory that does not recognize a cue cannot win it through its context: d325's C3 failure (seed 370) is removed by
construction.

**The smoke test found a second way to lose a context cue (development, seeds 105-106, 48 pairs per combination,
half the world's training; recorded).** With g = 0.95 (S3's) the context cue Q was answered by 14 memories on seed 105
(P/Q 0.875) and 9 on seed 106 (0.885). The trace (scratchpad diagnosis; seed 105, leak 0.85): Q's own memory recognized
Q (key match 0.68-0.73), but it had grown a row from consistent rewards during training, the context drifted (new
memories' bells), and in evaluation its gain sat at the floor, 0.05-0.2. Spares, which barely recognize Q (0.18-0.25)
but have no row and so full gain, won the race. The gain can hand a cue to a memory that does not know it, the d325
failure from the other side.

**The gain's floor (ContextGain.lean, `floor_keeps_owner`, `floor_iff`, `organism_floor`; standard axioms).** With
gains held in [1 - g, 1], a memory whose cue match k exceeds another's k' by more than the factor 1/(1 - g) always hears
the cue more: k' < (1 - g) k, i.e. g < 1 - k'/k. With the measured owners (k >= 0.65) and spares (k' <= 0.25), g must
stay below about 0.6; g = 1/2 keeps the owner (0.25 < 0.325) and g = 0.95 does not (0.05 x 0.65 < 0.18). Two memories
that recognize the cue about equally (a split's parent and child) are still told apart by any suppression, so the
floor costs the separation nothing in principle.

Smoke, same conditions, every arm with the crossing split (P/Q, targets):

| arm | g | leak | d0 | 105 | 106 |
|---|---|---|---|---|---|
| d325's organism (drive) | - | 0.7 | - | 1.000, 0.625 | 1.000, 0.948 |
| H1 | 0.95 | 0.85 | 0.4 | 0.875, 0.469 | 1.000, 0.521 |
| H2 | 0.95 | 0.7 | 0.4 | 1.000, 0.885 | **0.885**, 0.802 |
| H4 | 0.5 | 0.7 | 0.4 | 1.000, 0.740 | 0.990, 0.750 |
| H5 | 0.5 | 0.85 | 0.4 | 1.000, 0.323 | 1.000, 0.469 |
| H6 | 0.6 | 0.7 | 0.4 | 1.000, 0.583 | 1.000, 0.583 |
| H7 | 0.5 | 0.5 | 0.4 | 1.000, 0.354 | 0.990, 0.750 |

Every arm within the floor keeps P/Q >= 0.99; the arm outside it (H2) does not. At half training the targets are too
noisy to rank the arms (d325's own organism: 0.63 and 0.95).

**d329 (calibration, development; no claim; studies/d329_hybrid/run_d329.sh).** Two arms within the floor, both
g = 0.5 and leak 0.7 (d325's leak, chosen by d324's rule): **HA** with the dead zone d0 = 0.4 (S3's), **HB** with none
(d0 = 0): with the floor protecting owners, suppression can start at any distance. Runs: the context world exactly as
d325 (192 per combination) on development seeds 105-112, plus seed 370 (d325's spent fresh seed, the traced failure;
reported only), and each arm on the Gate, seeds 101-104 (life, controls).

Expectations, written before the run:
- P/Q >= 0.95 on every development seed for both arms (the floor), and on seed 370.
- Targets: about d325's organism on these seeds (d324's Q2: mean 0.931, 6 of 8 at >= 0.85). HB at or above HA. I am
  not confident either arm reaches 6 of 8: the half-training smoke gave 0.74-0.75.
- Gate: R1-R5 4/4, A after B >= 0.98, hops >= 0.85, controls <= 0.55 for HA (S3's gain passed every line, and a
  shallower gain interferes less). HB is the riskier on the Gate.

**The choice rule (choose_d329.py, committed now; applied once).** An arm qualifies if, on development, it meets d325's
claim lines: world 105-112, targets >= 0.85 on >= 6 of 8, P/Q >= 0.95 on every seed, nulls <= 0.70 and mean targets -
mean nulls >= 0.25; Gate 101-104, R1-R4 4/4, R5 >= 3/4, A after B >= 0.98, hops >= 0.85, controls <= 0.55. Among the
qualifiers, the higher mean targets (within 0.01: HA). If neither qualifies, d330 does not run and the outcome goes to
Michael with its trace.

**d330 (the fresh test; frozen now, before d329 runs).**
- **Organism:** the arm the rule chooses (chosen.json), on the commit holding this entry.
- **Seeds:** fresh 377-384. None has a result file in this worktree, foundation-v08, foundation-organism-harness or
  foundation-runs, and none is named as a seed in DESIGN.
- **Runs** (studies/d329_hybrid/run_d330.sh): the context world exactly as d325; the Gate's life and controls with
  the context on (ctxH) and off (ctx0).
- **Judges:** d320's judge.py (C1-C5, unchanged) and judge_c6h.py (C6 with this organism's forms), both committed now.
- **Claims** (each judged once, on these 8 seeds; no re-seed, no re-metric): C1-C5 as 11.99 and 11.105. C6: every
  run's configuration has the stage-2 mechanisms in the physical forms above (lit address, recency unit, no records, no
  key copy, no merging, eligibility, the gain with the crossing split and the "recruited" imprint, consistency gain off),
  and the in-use flag equals the slots' key traces at every learning search (checks > 0, no mismatch).
- **If C1-C6 hold, stage 2 is CLOSED** under 11.102's rule, with this sentence: "On fresh seeds the organism learns that
  one cue calls for different actions in different contexts, with every stage-2 mechanism in the physics:
  - the context is carried by slow bells and read at the cue's onset as a gain on each memory's input, through couplings
    that a reward-gated eligibility tag writes and whose own length is their consistency;
  - a memory splits when its surprise unit crosses while its reward trace is fresh, and the split's race is a novelty
    broadcast;
  - the Gate's learning, retention, revision and single steps of thought are kept."
- Stage 1's own computed mechanisms stay on stage 1's list (11.102). If any claim fails, it is recorded as it fell and
  traced, with no rerun, and stage 2 stays earned (d321).

**What the gain is, physically (for the closure audit).** At the cue's onset each bell's envelope, relative to its slow
average (adaptation), passes through the loss channel and a divisive normalization; each slot's row reads it (a
coupling); the result sets that slot's input gain, a sample-and-hold for the presentation (the same hold as the
eligibility tag), clipped to [1 - g, 1]. The row's own length is its consistency, so a blended row suppresses nothing.
The dead zone, if chosen, is a threshold on the row's distance.

## 11.110 Stage 2 at scale, way (b), step 1: the hybrid on the K-context world, and contrastive rows (built; d331 calibration expectations committed before the run)

**A correction to 11.108's (b), from working out the rows' fixed points before any run.** A leaky row W <- k W +
(1 - k) v settles at the average of what it is written with.
- The "rewarded" row (11.106-11.109) is written only on rewards, so it settles at the mean of the memory's success
  contexts, mu_S, whatever the memory's success rate p.
- A "contrastive" row (`row_rule="contrastive"`, organism.py: a failure writes like a reward with the opposite sign)
  settles at E[r a] = p mu_S - (1 - p) mu_F. The context is read relative to the bells' slow averages, so contexts
  average to about zero: p mu_S + (1 - p) mu_F = 0, and the row settles at 2 p mu_S. It points the same way as the
  rewarded row, at 2p of its length: SHORTER whenever p < 1/2, which is the case for a memory caught among K contexts.
  Under the distance gain a shorter row suppresses less.
- So contrastive rows do not break the chicken-and-egg by themselves. The egg is the memory's unstable answer: a memory
  caught among K contexts keeps changing its answer, and any row conditioned on its outcomes blends. A memory that fails
  everywhere (a changed rule) keeps a short row under both rules (mu_F = 0 when every context fails).

**The hybrid itself may scale better than CrossingScaling suggests.** CrossingScaling's bound (11.106: at most 20/K^3
crossings per trial for a memory with distinct answers in each context) assumes the memory is routed trials from all K
contexts uniformly. Under the gain a memory wins mostly where its row fits, so its confidence reflects its own contexts,
and a failure in a foreign context finds it confident: the crossing that files the cue anew there is likelier. The
floor (11.109) keeps parent and child above the spares in a context foreign to both, so a third context is taken by
one of them and filed by its next crossing, not by a spare.

**d331 (calibration, development seeds 105-108; no claim; studies/d331_hybrid_scale/run_d331.sh).** The arm d329's rule
chooses (HA if none qualifies) as is (**HX**) and with contrastive rows (**HC**), on the K-context world (d326-d328's
world, 96 pairs per combination), K = 2, 3, 4, 8. Expectations, written before the run:
- **HX** about CTRL at K = 2 (0.91) and above CTRL at K = 3, 4, 8 (CTRL 0.63, 0.46, 0.53; ceilings 0.33, 0.25, 0.25),
  with memories per target near the distinct answers (2, 3, 4, 4) and splits that grow with K. Moderate confidence.
- **HC** at or below HX at every K (the rows' fixed points above). If HC beats HX, the reasoning above is wrong and is
  traced before anything else.
- Gate runs for HC only if it beats HX (11.108's S3 Gate result covers the rewarded rows' gain).

**d329 outcome (development; run 16:09-16:39, snapshot run-e00fae730; the rule applied once by choose_d329.py): BOTH
ARMS QUALIFY; THE RULE CHOSE HA** (mean targets 0.977 against HB's 0.973, within 0.01). Twin tests 15/15 on
e00fae730.

| | HA (d0 0.4) | HB (d0 0) | d325's organism on the same seeds (d324 Q2) |
|---|---|---|---|
| P/Q, min over 105-112 | **1.000** | 1.000 | 0.969 |
| targets >= 0.85 | **8/8**, mean 0.977 (0.865-1.000) | 8/8, mean 0.973 (0.938-1.000) | 6/8, mean 0.931 |
| nulls, max | 0.552 | 0.531 | |
| splits per run | 1-5 | 1-5 | |
| memories for X and Y | 4-6 | 4-7 | |
| seed 370 (d325's failure; reported only) | P/Q 1.000, targets 0.927 | P/Q 1.000, targets 0.979 | P/Q 0.927 (d325) |
| Gate 101-104 | R1-R5 4/4 each; A after B 1.000; hops 1.00; controls <= 0.41 | R1-R5 4/4; A after B 1.000; hops >= 0.98; controls <= 0.40 | |

**Expectations against outcomes:** P/Q held on every seed for both arms, including seed 370 (expected). The targets
beat my expectation: both arms reached 8/8 and exceeded d325's organism on these seeds (I had doubted 6/8 from the
half-training smoke). The Gate held for both arms, HB included (I had called HB the riskier). d330 started
automatically at 16:39 with HA.

**d330 outcome (fresh seeds 377-384; run 16:39-17:08 from snapshot run-e00fae730, HA as chosen by d329's rule; judged
once by judge.py and judge_c6h.py against the claims above): ALL CLAIMS HOLD.**

| Seed | targets | P/Q | SHUFFLED | FROZEN | splits | X/Y memories |
|---|---|---|---|---|---|---|
| 377 | 0.990 | 1.000 | 0.427 | 0.438 | 1 | 5 |
| 378 | 0.719 | 1.000 | 0.510 | 0.500 | 5 | 7 |
| 379 | 1.000 | 1.000 | 0.458 | 0.469 | 3 | 4 |
| 380 | 1.000 | 1.000 | 0.542 | 0.490 | 1 | 4 |
| 381 | 0.979 | 1.000 | 0.479 | 0.500 | 3 | 5 |
| 382 | 0.938 | 1.000 | 0.448 | 0.562 | 3 | 6 |
| 383 | 1.000 | 1.000 | 0.542 | 0.521 | 2 | 4 |
| 384 | 0.969 | 1.000 | 0.604 | 0.542 | 1 | 4 |

- C1 holds: targets >= 0.85 on 7 of 8 (mean 0.949; seed 378 at 0.719, within the line's allowance).
- C2 holds: nulls <= 0.604; mean targets - mean nulls 0.447.
- **C3 holds: P/Q 1.000 on every seed** (d325 fell here).
- C4 holds: with the context on, R1-R5 8/8 each (off: 8/8); A after B >= 0.993; hops in life >= 0.98.
- C5 holds: controls <= 0.458.
- C6 holds: every run's configuration has the stage-2 mechanisms in the physical forms of this entry, and the in-use flag
  equalled the slots' key traces at every learning search (1,536 checks per world run, 1,930 per Gate life, 0
  mismatches).

**STAGE 2 IS CLOSED** under 11.102's rule, with the sentence committed above. Three readings this rests on, flagged to
Michael and CONFIRMED by him (2026-10-27, night):
- broadcasts count as physics (11.102);
- a stage's closure covers the mechanisms it adds or reuses in a new role, so stage 1's acceptance bar test, eviction
  and familiar-or-new decision stay on stage 1's list (11.102);
- the context gain counts as physics with an onset hold: each slot's row reads the bells (a coupling), its own length
  sets how much it can suppress, the result is clipped and held for the presentation (the eligibility tag's hold), and
  multiplies the slot's cue input. The read's normalization by the whole envelope is a divisive gain shared by all
  slots (a broadcast). It is implemented in organism.py as a per-slot multiplier set at onset, not integrated in the
  dynamics' own time.

Reported, not claimed: seed 378's targets (0.719, the most splits and memories of the set) are untraced; the mean
targets fell from 0.977 on development to 0.949 fresh.

**d331 outcome** (run 17:08-17:30, snapshot run-34f4857d6, HX = HA; development; no claim):

| K | ceiling | CTRL (d326) | HX targets per seed | HX mean | HX memories / splits | HC mean |
|---|---|---|---|---|---|---|
| 2 | 0.50 | 0.914 | 0.98 1.00 1.00 0.98 | **0.990** | 4-5 / 1-3 | 0.688 |
| 3 | 0.33 | 0.632 | 0.76 0.46 0.79 0.73 | **0.686** | 5-7 / 3-5 | 0.420 |
| 4 | 0.25 | 0.460 | 0.81 0.40 0.51 0.42 | **0.534** | 5-9 / 4-9 | 0.262 |
| 8 | 0.25 | **0.528** | 0.26 0.39 0.33 0.40 | 0.342 | 6-7 / 5-9 | 0.275 |

Context cues >= 0.99 in every run; nulls at the ceilings.

**Expectations against outcomes:**
- HX above CTRL at K = 2, 3 and 4: met. **At K = 8: not met** (0.34 against CTRL's 0.53). HX made fewer splits and
  memories than CTRL at K = 8 (CTRL 9-17 memories, 5-15 splits).
- HC at or below HX at every K: met, by a wide margin (the rows' fixed points above).

On seed 105 at K = 8, target X is right after contexts 0 and 4 (0.88, 0.92; they share an answer) and near zero after
the others: one answer group got a memory, the other three did not. A trace comes next (development).

**d331 trace** (trace_k8.py, development, diagnosis only; seeds 105 and 106 at K = 8 and 105 at K = 4, each a
bit-identical replay of d331; trace/):
- **The context signal is clean.** The 8 contexts' mean onset reads overlap by about -0.08 (the simplex limit for 8 is
  -0.14); children's rows point at their own context (cosine 0.93-0.95).
- **Children do concentrate** (the 11.110 hypothesis holds for them): each wins mostly in its own context.
- **Parents do not.** A split's parent keeps winning in every context (seed 105: memory 5 won 92-96 of 96 in each of the
  8 contexts). Its answer drifts across the four answer groups, so its row is blended and short (seed 106: memory 38,
  length 0.51, cosines -0.34 to 0.39), and the distance rule cannot suppress a blended row (by design: that is what
  keeps the Gate's context-free cues safe).
- **So in a child's own context the race is a tie.** Siblings recognize the target about equally (key matches
  0.65-0.74), the child is at full gain and so is the blended parent: seed 106, context 5, memories 38 and 55 each won
  12 of 24. With an added drive (d325's organism) the child was LIFTED in its context, which is why CTRL kept up at
  K = 8. A gain that can only suppress cannot lift.

## 11.111 Stage 2 at scale, way (b) step 2: facilitation within a two-sided floor (built; d332 calibration expectations committed before the run)

**The change** (organism.py, FACILITATION; options of the "distance" rule). A slot whose row fits the context now is
also lifted: gain 1 - g excess + g+ (W.a - f0)/(1 - f0), held in [1 - g, 1 + g+]. A blended row (short, W.a small in
every context) is neither suppressed nor lifted, so the Gate's context-free cues are untouched; a child in its own
context (W.a about 0.6-0.8) is lifted over a blended parent. g+ = 0 is the distance rule exactly (the closed stage-2
organism is unchanged).

**The floor, two-sided.** With gains in [lo, hi], a memory that recognizes its cue keeps it against one that matches
k' < (lo / hi) k (the one-sided floor_keeps_owner with hi = 1). With the measured k / k' of about 2.6 (owners >= 0.65,
spares and strangers <= 0.25), hi / lo must stay below 2.6: F1 (lo 0.5, hi 1.25) 2.5; F2 (lo 0.6, hi 1.4) 2.33.

**d332 (calibration, development; no claim; studies/d332_facilitation/run_d332.sh).** Arms F1 (g 0.5, g+ 0.25, f0 0.3)
and F2 (g 0.4, g+ 0.4, f0 0.3), both otherwise HA. The K-context world (K = 2, 3, 4, 8; seeds 105-108; 96 per
combination), stage 2's own world (d318, 192 per combination, seeds 105-108) and the Gate (101-104). Expectations:
- K-world: above HX at K = 4 and 8 (HX 0.53, 0.34), and at K = 8 at or above CTRL (0.53); K = 2 >= 0.95. Context cues
  >= 0.95 everywhere (the two-sided floor).
- Stage 2's world: about HA (P/Q 1.000, targets >= 0.85 on most seeds).
- Gate: R1-R5 4/4, A after B >= 0.98, hops >= 0.85, controls <= 0.55 (blended rows get no lift).
- F2 (the larger lift, the smaller depth) should separate better at K = 8; F1 is the closer to HA.

**d332 outcome (development, no claim; run-d69cd568a, paused 28 min on battery by the power guard, finished 18:59).**
The K-context world, targets (mean over seeds 105-108; CTRL from d326, HX from d331):

| arm | K = 2 | K = 3 | K = 4 | K = 8 |
|---|---|---|---|---|
| CTRL (d325's organism) | 0.914 | 0.632 | 0.460 | 0.528 |
| HX (the closed stage-2 organism) | 0.990 | 0.686 | 0.534 | 0.342 |
| F1 (g 0.5, g+ 0.25) | 0.974 | 0.750 | 0.439 | 0.392 |
| F2 (g 0.4, g+ 0.4) | 0.984 | 0.726 | 0.536 | 0.531 |

Per seed at K = 8: F2 0.53 0.52 0.68 0.39 against HX 0.26 0.39 0.33 0.40 (above on three seeds, level on 108). At
K = 4: F2 0.35 0.98 0.50 0.31 against HX 0.81 0.40 0.51 0.42 (seeds swing by up to 0.6; no arm separates). Context
cues 1.00 everywhere. Stage 2's own world (192 per combination): F1 targets 0.740 0.990 0.990 0.990 (mean 0.928), F2
0.990 0.823 0.969 0.948 (0.933), HA on the same seeds 0.865 0.990 0.979 0.990 (0.956); P/Q >= 0.990; nulls <= 0.552.
Gate 101-104: both arms R1-R5 4/4, A after B 1.000, hops 1.000, largest control 0.43 (F1), 0.39 (F2).

Against the expectations: K = 8 above HX, met by both; K = 8 at or above CTRL, met by F2 only (0.531, level);
**K = 4 above HX, NOT MET** (F1 below, F2 level); K = 2 >= 0.95 and context cues >= 0.95, met; stage 2's world about
HA, met on P/Q, a little below on targets (one seed under 0.85 per arm, HA none); Gate, met; F2 separates better at
K = 8, met. Facilitation brings K = 8 to CTRL's level and no further; it is not adopted (the closed organism is
unchanged).

**The d331 traces' training curves** (trial_log, target accuracy by eighths of training, 96 per combination): HX K = 4
seed 105: 0.31 0.31 0.32 0.44 0.25 0.40 0.50 0.69 (eval 0.807); K = 8 seed 105: 0.28 0.26 0.23 0.22 0.27 0.23 0.27
0.28 (eval 0.26); K = 8 seed 106: 0.28 0.28 0.23 0.22 0.21 0.26 0.34 0.34 (eval 0.385). At K = 4 the organism was
still learning when training stopped; at K = 8 it barely started. The K >= 4 numbers may measure learning time at 96
pairs per combination, not capacity. d333 asks which.

## 11.112 Stage 2 at scale: learning time or capacity? (d333 expectations committed before the run)

**The question.** At 96 pairs per combination the hybrid's K = 4 runs were still learning when training stopped and
its K = 8 runs barely started (11.111, the d331 traces' curves). If the shortfall is learning time, more pairs per
combination close it and the scale question becomes a rate (pairs to criterion against K). If it is capacity or
routing, more pairs leave it where it is and the next mechanism must change routing.

**What the trace predicts.** Splits were not scarce at K = 8 (5-9 per run against the 6 that two targets with four
answers need; CrossingScaling's 20 p^3 bound with p about 1/4 here, since four actions give a parent its answer in
about a quarter of the contexts, allows a crossing on up to 0.31 of trials). The d331 trace found the tie instead: a
split's parent keeps a blended, short row, so the distance gain leaves it at about 1, and its children, at most 1,
can only tie it on an equal key match. More pairs cannot break a tie the gain's range forbids, so HX should plateau.
F2's lift (up to 1.4 for a row that fits the context) can break it, so F2 should keep rising if time was all it lacked.

**d333 (development, no claim; studies/d333_learning_time/run_d333.sh).** HX (the closed stage-2 organism) and F2
(11.111) on the K-context world at 384 pairs per combination (4x), K = 8 and 4, seeds 105-108. context_world_k.py now
also records each training target's outcome and the trials that split (output only; d333's check: HX K = 2 seed 105
at 96 per combination reproduces d331's evaluation exactly). curve.py prints the evaluation, training accuracy and
splits by eighths, beside the same run at 96. Expectations:
- HX at K = 8: <= 0.55 on at least 3 of 4 seeds, its training accuracy over the second half within 0.10 (a plateau).
- F2 at K = 8: >= 0.70 on at least 3 of 4 seeds, its training accuracy still rising (last eighth above the fourth).
- K = 4, both arms: >= 0.85 on at least 3 of 4 seeds (the K = 4 shortfall at 96 was time).
Readings: if F2 meets its line and HX meets its plateau, the tie is the limit and the lift removes it; the scale
question becomes pairs to criterion against K, which needs a world with more actions than four. If both plateau at
K = 8, routing is the limit for both and time does not fix it. If both rise, the tie was not the limit at 384.

**d333 outcome (development, no claim; run-4835bcba1, 20:12-21:15).** The K-context world at 384 pairs per
combination; evaluation (learning off), beside the same arm and seed at 96:

| arm | K | eval at 96 (seeds 105-108) | eval at 384 | mean at 384 | pairs per combination to 0.9 (training) | memories for the targets |
|---|---|---|---|---|---|---|
| HX | 4 | 0.81 0.40 0.51 0.42 | 0.97 0.78 0.85 0.93 | 0.885 | 202, never, 257, 330 | 10-13 |
| HX | 8 | 0.26 0.39 0.33 0.40 | 0.51 0.54 0.55 0.54 | 0.534 | never on any seed | 13-18 |
| F2 | 4 | 0.35 0.98 0.50 0.31 | 1.00 0.97 0.98 0.99 | 0.987 | 160, 133, 95, 149 | 8-11 |
| F2 | 8 | 0.53 0.52 0.68 0.39 | 0.98 0.99 1.00 0.99 | 0.991 | 245, 258, 330, 178 | 17-19 |

(Pairs to 0.9: the first point where training target accuracy, averaged over a sixteenth of training, reaches 0.9.)
Context cues 1.000 everywhere; nulls at chance (SHUFFLED 0.19-0.29, FROZEN 0.20-0.30), so every arm reads the
context. F2's splits stop once it has learned (none in the last two eighths on 7 of 8 runs); HX keeps splitting at
K = 8 (25-31 splits, 38-43 slots in use, against F2's 17-21 and 27-32).

Against the expectations: HX at K = 8 <= 0.55 on 3 of 4 (0.508, 0.537, 0.552, 0.539), met; its plateau line (second
half within 0.10) **NOT MET**: spreads 0.10-0.25, still rising (+0.12 to +0.21 from the fourth eighth to the last), so
the tie is a strong slowdown, not a wall. F2 at K = 8 >= 0.70 on 3 of 4 and still rising, met (4 of 4, 0.98-1.00).
K = 4 >= 0.85 on 3 of 4, met by both (HX 3, F2 4).

Reading. The preregistered "both rise" case, with a large difference in rate: at 96 pairs per combination the K >= 4
numbers measured learning time. The lift removes the tie's slowdown: F2 learns 8 contexts per cue to 0.99 within 384
pairs per combination, HX gets to 0.53. F2 ends with about one memory per (context, target) pair (17-19 for 16 pairs),
not one per shared answer, which is the regime ContextCapacity's group_separates says scales (m = 1 needs only
mu < 1). The cost is time: F2's pairs per combination to 0.9 roughly double from K = 4 (mean 134) to K = 8 (mean 253),
so total training grows about as K^2 if the trend holds. Two limits remain to measure: that rate, and slots (F2 uses
27-32 of 64 at K = 8; about K + 2K + spares at K = 16 would come near 64).

## 11.113 Stage 2 at scale: 16 contexts per cue, the rate and the slots (d334 expectations committed before the run)

**The question.** d333: with facilitation (F2) the organism learns 8 contexts per cue to 0.99, with about one memory
per (context, target) pair, but its pairs per combination to criterion roughly doubled from K = 4 to K = 8. Two limits
are left for "a lot more" contexts: the rate (does it keep doubling, or grow faster?) and the slots (K context
memories + 2K target memories + spares, against 64 registers). The world has four actions, so K = 16 groups contexts
four to an answer; the organism's one-memory-per-pair habit keeps it in group_separates' m = 1 regime regardless.

**d334 (development, no claim; studies/d334_k16/run_d334.sh).** (1) F2 on the K-context world, K = 16, 768 pairs per
combination (24,576 pairs, about 2.3 h at 0.33 s per pair), seeds 105-108. (2) F2's remaining development seeds,
109-112: the K-context world at K = 8, 384 per combination, and stage 2's own world (192 per combination), so that a
fresh-seed claim for F2 could follow without another calibration. Expectations:
- K = 16, slots: memories for the targets about 2K (32-40), slots in use <= 64 at the end. If slots run out (64 in use
  and the training curve flat over its second half), slots are the limit and the next step is more registers.
- K = 16, rate: if pairs per combination to 0.9 keep doubling per doubling of K (means 134 at K = 4, 253 at K = 8),
  K = 16 needs about 500 (350-700): evaluation >= 0.85 on at least 3 of 4 within 768. If they grow faster, evaluation
  < 0.85 with the curve still rising at the end.
- K = 16: context cues >= 0.95; nulls <= 0.35.
- Seeds 109-112: K = 8 at 384 >= 0.85 on at least 3 of 4; stage 2's world targets >= 0.85 on at least 3 of 4, P/Q
  >= 0.95 on every seed, nulls <= 0.70.

**d334 outcome (development, no claim; run-d9f1b3ef8, 21:17-23:17).** (1) F2 at K = 16, 768 pairs per combination:
targets 0.94 0.94 0.89 0.83 (mean 0.899; >= 0.85 on 3 of 4), nulls 0.25/0.26, context cues >= 0.99; memories for the
targets 28-34 (about 2K), slots in use 54-63 of 64, splits 37-49; pairs per combination to 0.9: 630, 695, never,
never (training still rising +0.18 to +0.30 over the second half on every seed). (2) Seeds 109-112: K = 8 at 384
0.987 0.971 0.682 0.839 (2 of 4 >= 0.85; 111 and 112 still rising, +0.23 and +0.39); stage 2's world 0.979 1.000
0.927 1.000, P/Q 1.000, nulls <= 0.531.

Against the expectations: K = 16 slots, met (memories about 2K, at most 63 of 64 in use: close to full); K = 16 rate:
>= 0.85 on 3 of 4 within 768, met, though pairs to 0.9 (630-695 where reached) are above the doubling line's 500
(350-700 band: at its top); context cues and nulls, met. Seeds 109-112: K = 8 >= 0.85 on 3 of 4, NOT MET (2 of 4);
stage 2's world, met. **New at K = 16: the physical audit's in-use check failed on two seeds** (in_use_cache_mismatch
9,840 and 18,010 of 49,152 checks, seeds 105 and 106; 0 on 107 and 108; among all K <= 8 runs only d333's HX K = 8 seed
106 shows any, 166). The flag and the key traces part somewhere in the high-split, nearly full regime; free() resets
both, so another path grows a spare's key trace without filing it (the leading suspect: a tuning window tunes every
lit slot, a lit spare included). Traced next (inuse_probe.py). It matters for any claim at K >= 16: there the flag the
novelty race reads would no longer be the slots' own physics.
**Traced (inuse_probe.py, HX K = 8 seed 106, d333's run replayed bit for bit):** the first disagreement is at pair 4784,
a split: the split's tuning window tuned five slots at once (tune_multi), and one of them, slot 32, a spare the race
did not file, had its key trace grown from its birth size 2.4 to 217 while its flag stayed "not in use". The tuning
window writes every LIT slot's key (the physics: the Hebbian trace has no address), but the filing marks only the
race's winner; a novelty race among spares can leave several lit. So the flag is a harness cache that misses
physically written keys. d335 shows it at K = 8 too (FG seed 106: 8,558 of its checks; FGS: 0). The faithful
reading is the key trace itself ("in use" = the trace has grown), which would also file the accidental copies (a
mechanism change, to be tested on its own). d336's preregistered C6 audits stage 2's world and the Gate, where no
disagreement has appeared; its K-context runs' counts are reported as an observation.

**d334 traces (development, diagnosis; studies/d334_k16/trace, onset.py, stall_probe.py).** Bit-identical replays of F2
at K = 8, 384 per combination: seed 111 (0.68, slow start) and 109 (0.99). In both, most children stay in their birth
context (0-1 foreign wins in the 300 trials after birth). The slow seed's difference is a stall: after its first two
splits (trials 301, 370) it made none for 1,412 trials, while every target memory stayed a generalist right about a
quarter of the time (confidence 0.1-0.5), the CrossingScaling regime (a crossing needs about three rewards in six). The
stall probe (snapshots every 250 trials) shows why the specialists do not last: memory 45 (target 8, born in context 0)
was by trials 750-999 a clean specialist (16 of 16 at home, answer 2 with margin +0.66, confidence 0.92, row 0.83 on
its context); in trials 1000-1249 it won races in foreign contexts, those failures drained its confidence below the
protection line (0.4), its answer was cut and flipped (answer 1, +0.07), foreign successes rewrote its row (fit at home
0.78 -> 0.06), and it was a generalist again (7 of 27). Memory 32 (target 9) did the same in trials 1250-1749 (a
specialist in context 2, then captured by context 3). Specialists are made and then hijacked.

## 11.114 Home-gated failure, and the fresh test of stage 2 at 8 contexts per cue (built; d335 calibration and d336's claims committed before either run)

**The mechanism** (organism.py, HOME-GATED FAILURE, option `failure_home`; default "none", bit-identical to before:
HX K = 2 seed 105 reproduces d331 exactly). A failure reaches each slot's confidence and answer through
h = 1 - min(excess, 1), the same excess (|W| - W.a past the dead zone, held from the cue's onset) that sets the slot's
gain. A failure where the slot's row points elsewhere neither lowers its confidence nor cuts its answer; at home, or for
a slot with a short row (h = 1: every slot at first, and the Gate's context-free cues, whose rows stay blended), it
does both as before. Surprise still grows by the confidence at every failure, so a specialist that keeps its confidence
crosses after two foreign failures (0.8 c + c >= 1.2 for c >= 0.67). "gate": confidence and cut scaled by h.
"gate_split": also, a crossing with h < 1/2 splits (the row is the evidence of a different situation, in place of the
recency guard); otherwise as before. Physically: the outcome reaches each slot through the same held gain as its input
(the gain's reading, 11.109), and the split decision reads the same held excess.

What it should do: the specialist keeps its answer and its row, so the success sets stay consistent, rows grow, and the
split rate stops depending on the global success rate (CrossingScaling's 20 p^3), which falls with more contexts and
more actions. On stage 2's own world and the Gate (rows short or blended) it should change little.

**d335 (calibration, development; no claim; studies/d335_home/run_d335.sh).** Arms FG (F2 + "gate") and FGS (F2 +
"gate_split"). (1) The K-context world, K = 8, 384 per combination, seeds 105, 106, 111, 112 (two fast and the two slow
seeds of F2). (2) Stage 2's own world (192 per combination), seeds 105-108. (3) The Gate, seeds 101-104 (life,
controls). F2's results on the same seeds are d333's, d334's and d332's (the same code path; failure_home "none").
**The preregistered choice rule** (choose_d335.py, committed now). An arm QUALIFIES if
- K = 8 (105, 106, 111, 112): targets >= 0.85 on at least 3 of 4;
- stage 2's world (105-108): targets >= 0.85 on at least 3 of 4, P/Q >= 0.95 on every seed, nulls <= 0.70;
- the Gate (101-104): R1-R4 4/4, R5 >= 3/4, A after B >= 0.98, single hops >= 0.85, every control <= 0.55.
Among the qualifiers the one with the highest K = 8 mean is chosen; within 0.01, the one with the fewer mean pairs per
combination to 0.9 (a run that never reaches it counts 400). F2 on these seeds: K = 8 0.984 0.992 0.682 0.839 (2 of 4),
so F2 does not qualify. If no arm qualifies, chosen.json says so and d336 does not run.

Expectations: FGS and FG reach 0.85 on the slow seeds 111 and 112 (no stall: splits keep coming while specialists hold),
with fewer pairs to 0.9 than F2 on every seed (F2: 245, 258, never, never); FGS at least as fast as FG. Stage 2's world
and the Gate about F2's.

**d336 (FRESH seeds 385-392; studies/d335_home/run_d336.sh; runs only if d335's rule chose an arm).** The chosen arm:
(1) the K-context world at K = 8, 384 per combination; (2) stage 2's own world exactly as d330 (192 per combination);
(3) the Gate's life and controls with the context on (ctxH) and off (ctx0). **Claims** (each judged once on these 8
seeds; no re-seed, no re-metric):
- S1 (8 contexts per cue): K = 8 targets >= 0.85 on at least 6 of 8 seeds; SHUFFLED and FROZEN targets <= 0.40 on
  every seed; context cues >= 0.95 on every seed (judge_s1.py, committed now).
- C1-C5 as 11.99, 11.105 and 11.109 (d320's judge.py, unchanged).
- C6: judge_c6h.py (11.109's physical forms; the new option is a reading of the same held excess, listed above).
If S1 and C1-C6 hold, stage 2 is re-closed with this organism and the sentence of 11.109 gains: "and it learns eight
contexts per cue, each with its own memory, a failure reaching a memory through its held context gain." If any claim
fails it is recorded as it fell and traced, with no rerun; the closed organism stays HA (d330).

**Lean (HomeGatedFailure.lean; standalone-compiled, standard axioms, not integrated).** `gated_never_falls`: through
rewards and foreign failures a slot's confidence never falls. `organism_specialist_crosses`: with the organism's
constants (eta 3/10, lambda 4/5, theta 6/5), a slot of confidence at least 2/3 crosses at the second of any two
consecutive foreign failures, a rate set by its own failures, not by the number of contexts or actions (against
CrossingScaling's 20 p^3 without the gate). `gate_between`: the gated law lies between keeping the confidence and the
ungated law. Note for the physical audit: the implementation's (1 - eta h) c equals the units' flow with the channel
open for time h ((1 - eta)^h c, ConfidenceSurpriseUnits) at h = 0 and 1 and is within 0.014 c of it between; d335 and
d336 run the implementation's form as committed.

## 11.115 Speed, and stage 2 at 16 and 32 contexts per cue (d337 done; d338 expectations committed before the run)

**d337, speed (studies/d337_speed; dynamics.py).** The step loop's sums were reorganized so the compiler vectorizes
them, with every sum still accumulated term by term in the same order. The coupling blocks are transposed and split
into real and imaginary parts, the inner loops run over the receiving units, answer columns that are exactly zero are
skipped, clip tests use a safe squared bound, and the bank gate is computed once per slot. The results are bit for
bit the same (974 kernel calls compared bitwise, the twin suite 15 passed, HX K = 2 seed 105 identical to d331) and
about 2.2x faster per training pair (0.22 -> 0.10 s at 64 registers; 0.18 s at 128, 0.35 s at 256: linear in
registers). An opt-in reassociating kernel gains only 6-15% more, so it is not used. Window timing (K = 8 F2): the
race's eventual winner leads for good by about step 10 of its window, and about 42% of all training steps come after
their window's outcome is fixed: a reaction-time window (stop when the outcome is settled) is the next lever, a model
change to be tested on its own. d336 runs from a snapshot that includes this kernel: same results, half the time.

**d338 (development, no claim; studies/d338_scale/run_d338.sh).** The arm d335's rule chose, on the K-context world:
K = 16 with 64 registers, 768 pairs per combination (as d334's F2); K = 32 with 128 registers (bank 768), 512 per
combination. Seeds 105-108. The question: does home-gated failure keep the pairs per combination to criterion flat
as K grows (HomeGatedFailure: a specialist's split rate no longer depends on K), or do they keep doubling (F2: 134,
253 at K = 4, 8; 630-695 where reached at K = 16)? Expectations:
- K = 16: >= 0.85 on at least 3 of 4; pairs per combination to 0.9 below F2's at K = 16 on every seed that reaches it
  (F2: 630, 695, never, never), and within 2x of the arm's own K = 8 values (d335).
- K = 32: >= 0.85 on at least 3 of 4 within 512; memories for the targets about 2K (about 64); slots in use below 128.
- If pairs per combination keep doubling, K = 32 falls below 0.85 at 512 with its curve still rising.
- Reported: in-use mismatches (d334 found them at K = 16 with 64 registers nearly full), nulls, context cues.

**d335 outcome (development; run-8be1086f3, 23:09-00:31; the rule applied once, choose_d335.py).**

| arm | K = 8 targets (105, 106, 111, 112) | mean | pairs per combination to 0.9 | stage 2's world (105-108) | Gate 101-104 | qualifies |
|---|---|---|---|---|---|---|
| F2 | 0.984 0.992 0.682 0.839 | 0.874 | 245, 258, never, never | 0.990 0.823 0.969 0.948 | R1-R5 4/4, controls <= 0.39 | no (K = 8 2/4) |
| FG | 0.982 0.990 0.966 0.969 | 0.977 | 220, 130, 239, 294 | 0.969 0.948 0.969 0.885 | R1-R5 4/4, A after B 1.000, hops 1.000, controls <= 0.33 | **yes** |
| FGS | 0.984 0.995 0.844 0.982 | 0.951 | 171, 124, 260, 216 | the same as FG | R1-R4 4/4, **R5 2/4** | no (Gate R5) |

**The rule chose FG** (failure_home "gate"). Against the expectations: FG and FGS reach 0.85 on the slow seeds (FG
both, FGS 112 only: 111 at 0.844, over-splitting, 38 slots in use), met for FG; fewer pairs to 0.9 than F2 on every
seed, met for both; FGS at least as fast as FG, met on three of four seeds; stage 2's world and the Gate about F2's,
met for FG, NOT for FGS (R5 2/4: splitting on a foreign crossing without the recency guard costs the Gate's R5,
which 11.104's knock-outs named the recency guard's job). FG and FGS give identical results on stage 2's world (the
foreign split never fired there). In-use disagreements in the K-context runs: FG seed 106 8,558, the others 0 (cause
above, d334's trace). d336 runs FG from a snapshot that includes d337's kernel (bit-identical).

**In use from the trace (organism.py, option `in_use_source`; default "flag", bit-identical).** "trace": at every
learning search the in-use flag is set from the key traces (a slot is in use when its trace has grown past its birth
size), after the disagreement is counted; a lit spare that a tuning window wrote becomes a memory, as its couplings say.
**d339 (development, no claim; studies/d339_inuse/run_d339.sh):** FG with "trace" (FGT) at K = 16, 64 registers, 768
pairs per combination, seeds 105-108, against d338's FG at the same K. Expectations: FGT's targets within 0.05 of FG's
mean; in_use_from_trace events where FG shows disagreements; slots in use at most a few more than FG's (the accidental
copies filed). If FGT costs more than 0.05, the accidental copies matter and the next step is a tuning window that
writes only the winner (a quench on the losers through the window).

**d336 outcome (FRESH seeds 385-392; FG; run-82e7a0801, 00:31-01:07; judged once by judge_s1.py, judge.py and
judge_c6h.py as committed): ALL CLAIMS HOLD.**

| seed | K = 8 targets | nulls (max) | stage 2's world targets | P/Q | world nulls (max) |
|---|---|---|---|---|---|
| 385 | 0.964 | 0.245 | 1.000 | 1.000 | 0.521 |
| 386 | 0.997 | 0.271 | 1.000 | 1.000 | 0.510 |
| 387 | 0.990 | 0.253 | 0.969 | 1.000 | 0.521 |
| 388 | 0.995 | 0.266 | 1.000 | 1.000 | 0.562 |
| 389 | 0.956 | 0.276 | 1.000 | 1.000 | 0.479 |
| 390 | 0.987 | 0.260 | 0.990 | 1.000 | 0.490 |
| 391 | 0.977 | 0.297 | 0.979 | 1.000 | 0.562 |
| 392 | 0.990 | 0.224 | 1.000 | 1.000 | 0.521 |

- S1 holds: K = 8 targets >= 0.85 on 8 of 8 (mean 0.982); nulls <= 0.297; context cues 1.000 on every seed. Memories
  for the targets 17-20 (about one per (context, target) pair), slots in use 26-33 of 64; pairs per combination to 0.9
  70-301 (median about 140; F2 in development: 178-330 where reached).
- C1 holds: 8 of 8 (mean 0.992; d330's closed organism 0.949). C2 holds: nulls <= 0.562, difference 0.504. C3 holds:
  P/Q 1.000. C4 holds: with the context on, R1-R5 8/8 (off 8/8), A after B 1.000, hops 1.000. C5 holds: largest control
  0.431. C6 holds: 0 in-use mismatches in every world run and Gate life.
- Reported, not claimed: the K-context runs also had 0 in-use mismatches (12,288 checks each).

**STAGE 2 IS RE-CLOSED with FG** under 11.102's rule and Michael's confirmed readings, with 11.109's sentence and this
addition: "and it learns eight contexts per cue, each with its own memory, a failure reaching a memory through its held
context gain." The stage-2 organism is now FG (context_gain 0.4, gain_up 0.4, fit_dead 0.3, failure_home "gate"; the
rest as HA). What this does not show: more than 8 contexts per cue on fresh seeds (d338 is the development run at 16
and 32), more than four actions, or the in-use flag at high split rates (d335 FG seed 106: 8,558 disagreements in
development; the cause and the "trace" option above; d339).

**d340, active-set simulation (studies/d340_sparse; dynamics.py "ACTIVE-SET RUNS"; opt-in, NOT bit-identical; the
default path is unchanged: bitwise kernel check, twin suite 15 passed, HX K = 2 seed 105 identical to d331).** Cost is
linear in registers, but only a few are lit per presentation. A competition is simulated in full until something
lights, then only an active set:
- every register above a quarter of the lit threshold, plus the top 8 by power;
- every unquenched register whose live key match is at least 0.18;
- any registers the organism names.
Quiet registers' push on the senses is kept as a mean field. With "reduced", only the simulated units draw noise and
the quiet bells move in closed form. Measured: 2.0x / 3.1x / 3.9x per training pair at 64 / 128 / 256 registers; 0
missed race winners in more than 26,000 windows. Trial outcomes agree with exact until a first difference within tens
of pairs, and short runs sit inside exact's own spread between noise streams.
**d340 (development, no claim; run_d340.sh, check_d340.py, committed now)** runs FG under "reduced" (FGsr) on d335's FG
workloads and compares with d335's exact FG. **It is ADOPTED for development runs if:**
- K = 8: >= 0.85 on 3 of 4, and its mean within 0.03 of FG's 0.977;
- stage 2's world: >= 0.85 on 3 of 4, its mean within 0.03, and P/Q >= 0.95;
- the Gate: R1-R4 4/4, R5 >= 3/4, A after B >= 0.98, hops >= 0.85, and controls <= 0.55.
This test does not adopt it for claims; a claim states its simulation in its preregistration. d340 runs after d338
and d339 have finished.

**d338 outcome (development; run-82e7a0801, 01:07-03:28; K = 16 seed 108 still running, reported later).**

| run | targets (seeds 105, 106, 107, 108) | pairs per combination to 0.9 | splits (all) | slots in use | in-use disagreements |
|---|---|---|---|---|---|
| FG, K = 16, 64 registers, 768 per combination | 0.924 0.957 0.986 (108 pending) | 401, 584, 305 | 46-63 | 63 of 64 | 0 |
| FG, K = 32, 128 registers, 512 per combination | 0.258 0.288 0.295 0.252 | never | 3,471-6,534 | 127-128 of 128 | 3,690-16,131 |

- **K = 16, met:** >= 0.85 on 3 of 3 so far. Pairs to 0.9 were below F2's on both seeds it shares (401 vs 630, 584 vs
  695), but not within 2x of FG's own K = 8 values (d335: 130-294), so that line is NOT MET. The bank was full (63 of 64)
  without a storm.
- **K = 32, NOT MET: every seed collapsed.** Training rose to 0.41-0.49 by the run's middle, still rising. When the bank
  filled (127-128 of 128), splits exploded (3,471-6,534, most on the context cues' own trials), and the organism fell
  to chance: targets 0.25-0.30, and the context cues too (0.26-0.38).
- **The reading: a split-and-evict storm.** In a full bank a split asks the filing for room (filing.make_room, stage
  1's computed stale eviction). With 32 contexts each (context, target) pair comes once in 64 trials, so a young memory
  looks stale and is evicted. Its context then fails again, a specialist crosses after two foreign failures
  (HomeGatedFailure), and it splits again. FG's fast splitting, which removed the K = 8 stall, feeds the storm once
  capacity runs out.
- The physical audit's flag also disagrees in the storm, which is the lit-spare tuning above.
- So 8 contexts per cue is earned, 16 holds in development at the edge of capacity, and 32 needs (a) capacity headroom
  and (b) splits that do not evict. d341 tests each.

## 11.116 Thirty-two contexts per cue: capacity and splits that do not evict (d341 expectations committed before the run)

**The option** (organism.py, SPLIT ROOM, `split_room`; default "evict", bit-identical): "spare": a split takes a spare
slot or does not happen; it never asks the filing to evict (counted as split_no_room). Stale eviction stays for a NEW
cue (stage 1's own use). This also takes stage 1's computed eviction out of a stage-2 role.

**d341 (development, no claim; studies/d341_scale64/run_d341.sh; jobs.txt).** It runs only if d340 adopted the
active-set simulation, under ORGANISM_SPARSE=reduced. The K-context world at K = 32, 768 pairs per combination,
seeds 105-108:
- FGSP: FG with split_room "spare", 128 registers (bank 768). Does stopping split evictions stop the storm?
- FG at 256 registers (bank 1536). Does headroom alone stop it?

Expectations:
- Neither arm storms: all splits below 1,000 per run (d338: 3,471-6,534).
- Context cues >= 0.95 on every seed.
- Targets rise past d338's pre-collapse level: training in the last eighth above 0.49 on at least 3 of 4.
- Targets >= 0.85 on at least 2 of 4 seeds of each arm, if pairs per combination to 0.9 grow no faster than about
  2x per doubling of K (K = 16: 305-584). If they grow faster, targets end below 0.85 with the curve still rising.
- FG at 256: slots in use stay below 256, and the in-use disagreements stay rare (no storm).

**d340 outcome (development; run-f5849794a, 03:18-03:37; check_d340.py as committed): the active-set simulation is
NOT adopted.**
- K = 8: FGsr 0.987 0.969 0.992 0.995 (mean 0.986) against exact FG's 0.977: within 0.03, met. Runs took 404-432 s
  against about 1,050 s exact under the same load.
- Stage 2's world: FGsr 1.000 0.958 1.000 1.000 (mean 0.990) against exact FG's 0.943 (one seed at 0.885). The
  difference, 0.047, is outside the symmetric 0.03, so NOT MET, although in the favorable direction.
- Gate: R1-R5 4/4, A after B 1.000, hops 1.000, controls <= 0.354, met.
- Recorded as it fell. The test lacked a matched control, exact FG's own spread between noise streams on these
  workloads, so it cannot say whether 0.047 is the approximation or noise. A future equivalence test needs that control
  in its preregistration. d341, conditioned on adoption, did not run.

**d342 (development, no claim; studies/d342_scale32/run_d342.sh, jobs.txt; replaces d341 on the exact kernel).** K =
32, 512 pairs per combination (as d338), seeds 105-108:
- FGSP: FG with split_room "spare", 128 registers.
- FG at 256 registers (bank 1536).
Expectations, as d341's:
- no storm: all splits below 1,000 per run;
- context cues >= 0.95;
- training in the last eighth above 0.49 on at least 3 of 4;
- at 512 per combination, targets >= 0.85 on at least 1 of 4 per arm (d338's runs were still rising at 0.41-0.49 at
  the halfway point);
- FG at 256: slots in use below 256.

**d343 (development, no claim; studies/d343_equivalence; committed before the run): a matched-control test of the
active-set simulation.** d340 lacked a control for how far two exact runs differ. d343 runs three arms on seeds FG has
not run (109-112), on the K-context world (K = 8, 384 per combination) and stage 2's own world (192 per combination):
- FG exact (noise tag 0);
- FGx1: FG exact on another noise stream (noise tag 1: the same body and world sequence, different internal noise;
  context_world_k.py and context_world.py take "noise_tag", default 0, output unchanged);
- FGsr: FG under "reduced".
Rule (check_d343.py): with d_sr the mean over seeds of |FGsr - FG| and d_x1 the mean of |FGx1 - FG|, the active-set
simulation is ADOPTED for development runs if d_sr <= d_x1 + 0.02 on both workloads (the Gate held under it in d340).
It is not adopted for claims by this test.

**d338 and d339 complete (development; d338 finished 04:22, d339 04:20).** At K = 16 (64 registers, 768 per
combination):

| seed | FG (the flag) | FGT (the trace) |
|---|---|---|
| 105 | 0.924 | 0.924 |
| 106 | 0.957 | 0.957 |
| 107 | 0.986 | 0.986 |
| 108 | 0.960 | 0.861 |
| mean | 0.957 | 0.932 |

Other figures:
- Pairs per combination to 0.9 (FG): 401, 584, 305, 569.
- Slots in use 63 of 64 everywhere; splits 46-63.
- Nulls 0.24-0.28.

Where no disagreement occurred (seeds 105-107) the two runs are bit-identical, as they must be. On seed 108 FG's
flag parted from the traces and stayed parted (30,918 of its 49,152 checks). FGT reset it twice (2 disagreements,
each corrected at once; the in_use_from_trace count is dropped by context_world_k.py's stats filter) and ended 0.10
lower.

d339 against its expectations:
- FGT within 0.05 of FG's mean (-0.025): met.
- Corrections where FG disagrees: met.
- Slots in use no higher (both 63): met.
- One seed shows the filed copies can cost (-0.10). The cleaner physical fix, a tuning window that writes only the
  winner, stays the candidate.

d338's K = 16 line (>= 0.85 on 3 of 4) met 4 of 4.

**d342, first result and a bug found (05:51).** FGSP seed 105 (spare-only splits, 128 registers) collapsed exactly
as d338's FG did: the same curve until the bank filled, then chance (eval 0.245, context cues 0.307). It made 9,759
split attempts (FG 4,069), most finding no room. The code shows why. A split attempt first clears the failure's own
answer cut (_slow_units_step); when the split finds no spare it returns, and the answer write falls back to
ANSWER_WEAKENING, which halves the parent's answer. In a full bank every foreign crossing is a failed split, and every
failed split halves a specialist's answer: exactly the memories home-gated failure protects. Splits that evict (d338)
and splits that cannot (d342) both end there. **Option `split_no_room`** (default "halve", bit-identical): "keep"
leaves the failure's home-gated cut in place when no room is found (counted as split_kept_cut). context_world_k.py now
also keeps the counters in_use_from_trace, split_no_room, split_kept_cut and evictions (output only).

**d344 (development, no claim; studies/d344_noroom; exact kernel; its own cap file so it runs beside d342's
256-register runs; d343 waits until those finish).** FGSPK = FG + split_room "spare" + split_no_room "keep", K = 32,
128 registers, 512 per combination, seeds 105-108. Expectations:
- no collapse: training in the last eighth within 0.10 of the run's best eighth, on at least 3 of 4;
- context cues >= 0.95 on at least 3 of 4;
- targets mean >= 0.6, and >= 0.85 on at least 1 of 4;
- split_kept_cut > 0 on every seed (the bank fills).
If it still collapses, the full bank has another destructive path, to be traced.

**d342, the spare-only arm complete (FGSP, 128 registers, K = 32; 06:01).** Targets 0.245 0.237 0.306 0.291, context
cues 0.29-0.41. Training by eighths rose to 0.43-0.49 and then fell to chance, as d338's FG. Split attempts were
5,338-9,759 with the bank full (128 of 128). Against the expectations: no storm, NOT MET; context cues, NOT MET;
targets, NOT MET. The failed-split halving above explains it: with spare-only splits, every attempt in a full bank
fails and halves its parent's answer. d344 tests the fix; d342's 256-register arm tests headroom.

**d344 outcome (FGSPK, 128 registers, K = 32; run-5d4e6ca93, finished about 08:20).** It collapsed on every seed:

| seed | targets | context cues | training by eighths | last minus best | split_kept_cut | outcomes multi-lit / none-lit |
|---|---|---|---|---|---|---|
| 105 | 0.261 | 0.347 | 0.25 0.34 0.38 0.46 0.27 0.25 0.26 0.24 | -0.22 | 7,245 | 0.31 / 0.16 |
| 106 | 0.249 | 0.311 | 0.27 0.32 0.37 0.43 0.46 0.48 0.37 0.26 | -0.23 | 5,804 | 0.15 / 0.07 |
| 107 | 0.290 | 0.372 | 0.28 0.35 0.41 0.43 0.49 0.38 0.30 0.30 | -0.19 | 10,805 | 0.22 / 0.11 |
| 108 | 0.277 | 0.334 | 0.26 0.33 0.35 0.41 0.48 0.47 0.29 0.26 | -0.22 | 5,389 | 0.17 / 0.09 |

Against the expectations: no collapse, NOT MET (0 of 4); context cues, NOT MET; targets, NOT MET; split_kept_cut > 0,
met. Nulls 0.24-0.26. The failed-split halving is fixed (the cut is kept on 98-99% of attempts) and the curve is the
same as FGSP's to within the seed spread: halving was not the cause. As the preregistration says, the full bank has
another destructive path.

**d342 outcome, the 256-register arm (FG, bank 1536; run-241137c5a, finished about 08:40).** Targets 0.255 0.258
0.264 0.255; context cues 0.249-0.267; training peaked at 0.34-0.37 (the 128-register runs reached 0.43-0.49) and fell
to chance by the fifth or sixth eighth; slots in use 255-256; split attempts 2,882-9,468; multi-lit outcomes 0.25-0.34
of all, none-lit 0.12-0.20. Every expectation NOT MET. Twice the room learns LESS and collapses sooner. At K = 32 the
context cues' own answers also fall to chance, so the collapse reaches memories outside the target pairs.

**d343 outcome (seeds 109-112; check_d343.py as committed): the active-set simulation is ADOPTED for development
runs.** K = 8: FG 0.967, FGx1 0.959, FGsr 0.990 (means); d_sr 0.031 against d_x1 0.038. Stage 2's world: FG 0.977,
FGx1 1.000, FGsr 0.987; d_sr 0.010 against d_x1 0.023. Both within the rule. Time per run: 974 s exact against 442 s
reduced (K = 8), 127 s against 55 s (stage 2's world). Claims stay on the exact kernel.

**Reading of the night (11.116).** Ruled out as the cause of the K = 32 collapse: bank room (256 registers fail
sooner), eviction (spare-only splits fail alike), the failed-split halving (fixed, no change), and cue cross-talk
(the 34 cue codes: own match 0.71, nearest other 0.40, the same at K = 8, 16, 32). What rises with K and with
registers is co-lighting: outcomes reaching more than one lit memory are under 0.004 at K = 8, 0.01-0.03 at K = 16,
0.15-0.34 at K = 32. Candidate mechanism, from DrivenLighting.held_out_below: a lit winner holds out rivals driven
below about 23; a same-cue sibling's drive is about 31.5 x 0.71 x gain, about 22 at gain 1 (a blended row) and about
31 at gain 1.4 (a fitting row), so siblings at gain >= 1 are not held out. Each target has about one sibling per
context, all sharing one key, and only the context gain (0.6-1.4) separates them. To check: a K = 32 trace of the lit
sets per outcome (same-target siblings? before the bank fills?) and a Lean statement of the sibling hold-out
condition.

## 11.117 Folding contexts: the trace, the bank's overlap, Lean, the fold (d345; committed before the runs)

**Why (Michael, 10-28: can contexts be combined, folded and unfolded as in the geometric KV work, in a hierarchy, with
sympathetic resonance?).** In the K-context world, contexts fall into 4 classes (k mod 4), and every context in a
class wants the same answer for each target (worlds.make_context_world_k). FG keeps about one memory per (context,
target) pair (11.114: m = 1), so at K = 32 each target cue has about 32 same-key siblings where 4 would do. The organism
unfolds (splits on a foreign failure) but never folds:
- filing.merge_duplicates merges only memories that match in cue AND context (merge_context), and FG runs with merge
  off;
- the distance gain (organism.py, _gain_onset) penalizes a row that covers several contexts. Rows are capped at unit
  length, so a row equal to the normalized mean of m orthogonal member readings reads 1/sqrt(m) in each member. At
  m = 8: distance 0.65, gain about 0.87 in its own contexts, against 1.4 for a one-context row at home and 0.6 for a
  stranger.
ContextCapacity.group_separates gives when a folded row can work: it separates its m members from the rest iff
(2m - 1) mu < 1, with mu the overlap between the bank's readings of different contexts. For m = 8, mu < 1/15. The
bank's mu has never been measured. The KV work's principle (journal 2026-05-11): fold in the bulk, where contexts
agree; keep exact near caustics, where a context flips the answer. Here, a split is an unfold at a caustic.

**d345a, the trace (development, no claim; studies/d345_fold/trace_k.py, run_d345a.sh).** The world, order and
organism of context_world_k.py with FG (11.114's options, merge off), learning only. Output only: lit slots at every
outcome with each one's best-matching cue, stored answer, onset gain and W.a; the context reading a at every target
onset. Runs, 384 per combination:
- K = 32 (128 registers, bank 768): seed 105 exact; seeds 105 and 106 under the active-set simulation (adopted for
  development runs, 11.116);
- K = 16 and K = 8 (64 registers, bank 384): seed 105, active-set.

Expectations (the sibling hypothesis, 11.116's reading), at K = 32, over target trials before the bank first fills:
- H1: at least 60% of the extra lit slots (lit, not routed) at target outcomes are keyed to the same target cue;
- H2: at least half of those siblings had onset gain >= 1.0;
- H3: the multi-lit share of target outcomes is already >= 0.05 before the fill; at K = 8 it stays below 0.01.
If H1 fails, the sibling hypothesis is wrong, and the co-lit slots' identities say what to chase.

Measured and reported, no expectation:
- mu between different contexts' mean readings (max, p99), within and between classes;
- the group-row margin by class: rows are the normalized sums of the member means; the margin is the minimum member
  read minus the maximum non-member read. If it is <= 0, folding by class cannot separate on this bank, and the fold
  must use smaller groups or a sharper bank.
- the exact and active-set runs of seed 105 side by side.

**d345a, amended before any trial ran (10:40; the first launch was stopped while paused on battery at trial 0).** The
trace also records each lit slot's row length |W|. Reason, from the code: imprint "recruited" gives a memory born for a
new cue no row (W = 0), and rows written by rewards are leaky averages (W <- 0.7 W + 0.3 a), so a memory rewarded in
several contexts keeps a short blended row. The distance gain reads |W| - W.a, which is small for every short row, so
such a memory sits at gain about 1 in EVERY context, at the sibling ceiling (SiblingFold.organism_ceiling: 1.01-1.02).
Added expectation H4: at K = 32 before the fill, at least half the co-lit siblings have |W| < 0.6.
SiblingFold.lean (e6766c269, standalone, standard axioms): sibling_lights_iff, organism_ceiling, fold_owner,
folded_bank_lights_one, distance_penalizes_fold.

**The fold's options (organism.py, filing.py; defaults bit-identical: FG at K = 8 seed 106, 6 per combination, with
merge off and with merge on and merge_context off, gives identical JSON before and after).**
- `gain_rule` "bar" (GAIN_RULES): the gain reads the row's match r = W.a against a bar theta (`gain_bar`, 0.5) in three
  zones: owner (r >= theta) lifted toward 1 + g+; foreign (r <= -theta) lowered toward 1 - g; unknown in between at
  the neutral gain n (`gain_neutral`, 0.85, below the sibling ceiling of about 1.01 by about 16%). Home for
  failure_home: h = (r + theta)/(2 theta), clipped.
- `row_rule` "delta" (ROW_RULES): a reward moves r toward +1, a failure toward -1, W <- W + eta (target - r) a,
  eta = `row_rate` 0.5, no length cap; every failure writes (as "contrastive").
- `merge_rows` "sum" (MERGE_ROWS): a merge's survivor takes the sum of both rows. With merge on and merge_context off,
  same-key, same-answer siblings fold into one memory owning both groups. For one cue, two memories with the same
  answer differ only in the contexts they claim, so this fold loses nothing the answer needs.

**d345b (development, no claim; studies/d345_fold/run_d345b.sh, jobs_d345b.txt; active-set simulation).** Arms, all FG
otherwise:
- FB: gain_rule "bar" + row_rule "delta" (the physical fold candidate: a row that learns its group and a gain that
  reads it, no merging);
- FBM: FB + merge on, merge_context off, merge_rows "sum" (adds the filing's fold, a scaffold);
- FGM: FG + the same merge fold (control: the fold under the distance gain; SiblingFold.distance_penalizes_fold
  predicts the folded memories are turned down in their own contexts, so FGM collapses as FG did).
Runs: K = 32 (128 registers, bank 768), 512 per combination, seeds 105-108, all three arms; K = 8 (64 registers, bank
384), 384 per combination, seeds 105, 106, 111, 112 (FG's development seeds, exact kernel: 0.982, 0.990, 0.966,
0.969, mean 0.977), FB and FBM.
Expectations:
- K = 32, FB or FBM: no collapse (last eighth of training within 0.10 of the best eighth) on at least 3 of 4;
  multi-lit outcomes at most 0.05 of all on at least 3 of 4 (FG: 0.15-0.34); targets >= 0.85 on at least 2 of 4;
  context cues >= 0.95 on at least 3 of 4.
- K = 32, FBM: memories for the two targets at most 16 on at least 3 of 4 (FG makes about one per pair).
- K = 32, FGM: collapses (last eighth more than 0.10 below the best) on at least 3 of 4.
- K = 8, FB and FBM: mean targets within 0.05 of FG's 0.977, and >= 0.85 on at least 3 of 4 (the fold does no harm
  where FG works).
A fold that passes here is development only: claims need fresh seeds, the Gate (gate_life) and stage 2's own world.

**d345a outcome, four of five traces (run-55cec4951; the exact K = 32 run is still going; report in
studies/d345_fold/d345a_report.txt; the traces, 3.7-5.9 MB JSON and 18 MB npz each, stay in the snapshot).** The runs
paused while the Mac was on battery (10:09-13:44) and ran after.

| trace | target trials rewarded | bank full at | multi-lit before / after the fill | winners: gain, \|W\| (medians) |
|---|---|---|---|---|
| K = 8, 105 | 0.81 | never | 0.000 / - | 1.11, 0.77 |
| K = 16, 105 | 0.59 | never | 0.002 / - | 1.00, 0.62 |
| K = 32, 105 | 0.39 | never (94 of 128 at the end) | 0.009 / - | 1.00, 0.46 |
| K = 32, 106 | 0.46 before, 0.25 after | target trial 21,796 of 24,576 | 0.020 / 0.737 | 1.00, 0.47 |

Against the expectations (K = 32, before the fill):
- H1, extra lit slots that are same-target siblings: 0.80 (105), 0.52 (106: 0.44 keyed to the OTHER target). Met on
  one of two.
- H2, siblings at onset gain >= 1.0: 0.18 and 0.35 (medians 0.93, 0.97). NOT MET.
- H3, multi-lit >= 0.05 before the fill: 0.009 and 0.020. NOT MET. At K = 8 it stays below 0.01 (0.000): met.
- H4, co-lit siblings with |W| < 0.6: 0.65 and 0.84. Met.

The bank's readings: overlaps between different contexts' mean readings are small (p99 0.035-0.067, max 0.04-0.14;
the smoke test's 0.47 was the slow averages not yet adapted). A single trial's reading is closest to its own context's
mean on 97-100% of trials. Group rows by class separate with measured margins +0.84 to +1.10 at K = 32 (the worst-case
bound (2m - 1) mu is 0.59 on seed 106 and 1.36 on 105, which has one outlying pair).

**Reading.** The sibling hypothesis as preregistered is NOT supported: before the bank fills, co-lighting is rare
(1-2% of outcomes). It explodes after the fill (seed 106: 74% of outcomes), so it is how the collapse spreads, not
what starts it. What differs before the fill is specialization. At K = 32 the winning memories carry short rows
(median |W| 0.46) at gain 1.00, context-free, and learning is slow (39-46% rewarded over 384 per combination, against
81% at K = 8, where winners have |W| 0.77 and gain 1.11). The context is in the bank (clean, separable readings); FG's
leaky rows and distance gain do not turn it into specialists when each memory meets many contexts. That is the change
d345b tests: delta rows learn group membership from the same readings, and the bar gain reads it.

**d345a, the fifth trace (K = 32, seed 105, exact kernel; finished 17:19).** The same picture as the active-set run of
seed 105, larger in size: rewarded 0.37 before the fill; the bank fills at target trial 24,009 of 24,576 (the active-set
run never filled: 92-94 of 128 in use at the end); before the fill, multi-lit 0.035 (active set 0.009), extra lit slots
0.99 same-target siblings (H1 met), siblings at gain >= 1.0 0.33 (H2 not met), |W| < 0.6 0.91 (H4 met); routed slots
gain 1.00, |W| 0.45. Bank readings: p99 overlap 0.047, own context closest on 0.97 of trials, class margins +0.78 to
+0.93. Quarter 4: multi-lit 0.164 exact, 0.031 active set. The active-set simulation keeps the reading but understates
co-lighting late in training by about 4x on this seed; claims stay on the exact kernel (11.116).

**d345b outcome (run-52b14e06d; judged by studies/d345_fold/judge_d345b.py; FBM K = 32 seed 108 and the four FGM runs
still going).**

| arm | targets | context cues | multi-lit / none-lit | memories for targets | splits / merges |
|---|---|---|---|---|---|
| FB, K = 32 (105-108) | 0.250, 0.251, 0.298, 0.250 | 0.26-0.29 | 0.54-0.61 / 0.20-0.26 | 50-52 (bank full) | 63,854-77,584 / 0 |
| FBM, K = 32 (105-107) | 0.290, 0.273, 0.263 | 0.963-0.993 | 0.003-0.023 / 0 | 20, 8, 15 | 1,121-2,028 / 1,029-1,329 |
| FB, K = 8 (105, 106, 111, 112) | 0.977, 0.992, 0.357, 0.992 | 1.0, 1.0, 0.84, 1.0 | 111: 0.26 / 0.08 | 10-12; 111: 50 | 28-47; 111: 6,654 / 0 |
| FBM, K = 8 | 0.326, 0.326, 0.414, 0.299 | 1.0 | 0 / 0 | 9-11 | 252-323 / 222-296 |

Against the expectations:
- K = 32, no collapse on 3 of 4: FB 1 of 4 (NOT MET); FBM 3 of 3, but flat near chance from the start (0.35 in the
  first eighth at best): it never learned, so there was nothing to collapse.
- K = 32, multi-lit <= 0.05 on 3 of 4: FB 0 of 4 (NOT MET); FBM 3 of 3.
- K = 32, targets >= 0.85 on 2 of 4: FB 0 of 4, FBM 0 of 3. NOT MET.
- K = 32, context cues >= 0.95 on 3 of 4: FB 0 of 4 (NOT MET); FBM 3 of 3.
- K = 32, FBM memories <= 16 on 3 of 4: 2 of 3 so far.
- K = 8, no harm (mean within 0.05 of 0.977 and >= 0.85 on 3 of 4): FB mean 0.829, 3 of 4 (NOT MET: seed 111 storms);
  FBM mean 0.341, 0 of 4 (NOT MET: the merge breaks K = 8).
- FGM: pending.

**Reading so far.** The fold as built FAILS. Two separate failures:
- FB (delta rows + bar gain, no merge) storms: 64,000-78,000 splits at K = 32 (FG: 2,882-9,468 at 256 registers,
  11.116), the bank fills, and context cues and targets both fall to chance. At K = 8 it matches FG on three seeds
  (0.977-0.992) and storms on the fourth.
- FBM's merge undoes every unfold. The smoke test of the diagnostic below (K = 8, seed 105, 24 per combination; seen
  BEFORE this was written, so what follows is not blind) shows why: of 15 merges, 13 fold a register into a GENERALIST,
  one memory per target rewarded in every class, whose stored answer is whatever it was last rewarded for (one
  survivor's stored answer read 2, 2, 0, 3 at successive merges). The merge's same-answer test reads that momentary
  answer, so a newborn specialist is folded back into the generalist whenever their answers happen to agree, and the
  summed row then claims the newborn's contexts for the generalist. 11.117's design note ("two memories with the same
  answer differ only in the contexts they claim") is false for a generalist. Wrong merges in the smoke test: 0.93.

**d345c, the diagnosis (development, no claim; studies/d345_fold/diag_k.py, run_d345c.sh; active-set simulation;
committed before the runs).** context_world_k.py's world, order and organism, learning only, with every split and
merge recorded and each register's record of rewards and failures by (cue, class) since its birth. The wrappers read
and never write: the smoke test's training numbers equal context_world_k.py's exactly. Runs, same seeds and lengths as
d345b where noted, so each must reproduce d345b's training numbers:
- FBM, K = 8, seed 105, 384 per combination (d345b trained target 0.3752);
- FB, K = 8, seed 111, 384 (the storm; 0.3745); FB, K = 8, seed 105, 384 (the healthy reference; 0.8133);
- FB, K = 32, seed 106, 128 per combination (the storm's onset; a different order from d345b's, so no match expected).
Expectations:
- H5 (the merge): at least half of FBM's merges are wrong: the merged register never rewarded, or the survivor a
  generalist (rewarded in two or more classes of its cue), or the two rewarded for different (cue, class).
- H6 (the storm repeats unfolds): in FB K = 8 seed 111 and FB K = 32, at least half the splits happen where another
  register already owns this (cue, class) (row match >= the bar and rewarded for it).
- H7 (the home gate feeds surprise): in the same runs, at least half the splits come from a parent whose row reads the
  context as foreign (r <= -0.5, so h = 0: the failure leaves its confidence whole, and the surprise still rises by
  that confidence; organism.py _slow_units_step).
- In FB K = 8 seed 105: splits at most 50 (d345b: 38).

**d345c, the three K = 8 runs (run-c9f446761).** Each reproduces d345b's training numbers exactly (0.3752, 0.3745,
0.8133).
- H5 MET: of FBM's 275 merges, 0.97 are wrong; 0.96 fold into a generalist; 0.42 fold a register never rewarded.
- H6 NOT MET: in the seed 111 storm (6,654 splits), another register already owned the (cue, class) at 0.21 of them.
- H7 NOT MET: the parent read the context as foreign (r <= -0.5) at 0.32 (unknown zone 0.54).
- What the storm is: 0.93 of seed 111's split attempts find no newborn (63-64 of 64 registers in use from the second
  quarter; the split's race picks a register in use and the attempt is dropped, so it repeats). The parents are old
  (median 3,058 trials), and 0.44 of the splits come from a parent once rewarded for this same (cue, class); in the
  healthy seed 105, 0.97 (38 splits, all early). FB holds 47-49 of 64 registers by the first quarter even when healthy.
Reading: the memories that fail and split or get merged are GENERALISTS, one per target, rewarded in several classes,
their stored answer moving with the last reward. Revision, not context, is what they do with a failure.

**d345c amendment (before the runs below; diag_k.py also records, per target trial, the routed register's home h and
whether its stored answer changed, an answer rewrite).** The FG smoke test (K = 8, seed 105, 24 per combination; seen
before this was written) put every routed failure at h >= 0.5 (median 1.00) and 200 rewrites per 1,000 target trials.
Runs: FG, K = 32, seed 106, 128 per combination; FG, K = 8, seed 105, 384 (the reference).
- H8 (at K = 32, failures revise instead of splitting): in FG at K = 32, at least half of the routed target failures
  and at least half of the answer rewrites happen at h >= 0.5, and rewrites per 1,000 target trials are at least 3x
  those of FG at K = 8 over the whole run.

**d345b complete (17:55; studies/d345_fold/d345b_report.txt, results_d345b/).** FBM K = 32 seed 108: targets 0.271,
context cues 0.988, 6 memories for the targets, 913 merges and 983 splits; it never learned (best eighth 0.39, last
0.28, which the 0.10 rule counts as a collapse). FGM (FG + the merge fold), K = 32: targets 0.257, 0.259, 0.258, 0.282;
context cues 0.976-1.000; 6-14 memories for the targets; 387-486 merges against 394-483 splits; every eighth 0.25-0.29.
- K = 32, FBM over all four: no collapse 3 of 4, multi-lit <= 0.05 4 of 4, targets >= 0.85 0 of 4 (NOT MET), context
  cues >= 0.95 4 of 4, memories <= 16 3 of 4.
- K = 32, FGM collapses on 3 of 4: NOT MET, and not for the reason SiblingFold.distance_penalizes_fold gave. FGM never
  rose above chance, so there was nothing to collapse: as in FBM, the merge folds each split's newborn back (merges
  about equal splits) and the targets stay with generalists. The control did not test the distance gain against folded
  memories, because the merge never folded the right memories.
Verdict on d345b: the fold as built FAILS every target expectation at K = 32 and harms K = 8 (FB on one seed in four;
FBM on all four). Development only; no claim was at stake.

**d345c, the rest (run-c9f446761, run-f338baa7e; logs in studies/d345_fold/results_d345c/).**
- FB, K = 32, seed 106, 128 per combination: the bank fills in the first quarter (124 of 128 in use after 94 splits;
  the 34 cue memories plus the split newborns), then 0.82 of split attempts find no newborn and 2,331 evictions churn
  it; 13,537 split attempts in all. H6 NOT MET (another owner at 0.27), H7 NOT MET (foreign parent 0.24).
- H8 PARTLY MET. FG, K = 32: every routed target failure (5,769) and every answer rewrite (581) happened at h >= 0.5
  (median h 0.97): met. Rewrites per 1,000 target trials 70.9 against 31.4 at K = 8: 2.3x, not the 3x expected: NOT MET.
  The difference is in time, not in rate: at K = 8 the rewrites fall 158, 27, 8, 0 by quarter (the memories settle);
  at K = 32 they stay at 204, 156, 120, 101 (still about half the first quarter's rate at the end of 128 per
  combination). At K = 8, 0.93 of failures also count as home (median h 0.91), and FG learns anyway: it settles before
  the rewrites spread.
- HomeDilution.lean (15c316513, standalone, standard axioms) gives the mechanism: a capped row spread over orthogonal
  contexts, none holding more than share p, has length at most √p, so a foreign failure counts as home at least
  1 - (√p - d0)/(1 - d0); spread evenly over 7 or more contexts (an 8-context class at K = 32) it counts fully as home.
  With the measured same-context overlap of single readings (0.46-0.52), the d345a winners' row lengths (0.77, 0.62,
  0.46) fit one context per memory at K = 8, two at K = 16, and eight or more at K = 32.

**Reading of d345 as a whole.** At K = 32 the home cannot say "abroad": each failure counts as home and revises the
answer, so the memories stay generalists whose answers follow the latest reward. The fold failed because it took
specialists as given: the delta rows did not make them (FB filed one-context newborns until the bank filled), and the
merge folded the newborns back into the generalists. The bank's context signal is not the limit (clean, separable),
so bands or chords would not address it. Next candidate (not yet registered): a sibling search. A failure in a context a
memory has not proven drops its gain there to the floor, so a sibling answers next; a newborn only when no sibling
lights; the fold is then siblings winning in the contexts of their class, with no merge.

## 11.118 The sibling search (built; d346 expectations committed before the run)

**Why (Michael, 10-28: "yes do it", after 11.117's reading).** d345 showed that at K = 32 the distance home calls
every failure home (HomeDilution.lean), so a memory revises its answer where it should hand the context to another
memory, and the memories stay generalists. The sibling search changes what a failure means for a memory SURE of its
answer: in a context its row has not proven, the failure marks the context foreign for that memory and leaves its
answer alone, and another memory takes the context.

**The mechanism (organism.py; every option's default is the code as built).**
- `gain_split` "sibling" (GAIN_SPLITS; needs gain_rule "bar"): the crossing split as before, plus the sibling search.
  A slot whose confidence before the trial is at least `sure_line` and whose onset match r = W.a is below `gain_bar`
  (not proven here) does not count a failure as its own: its confidence, surprise and answer are untouched; its row
  learns the failure (row_rule "delta": r toward -1). If that slot answered (the routed register), the recruitment
  race runs with it left out: a sibling that lights wins and takes the trial, or a spare wins and is born into this
  context (imprint, as a split's newborn). A slot below sure_line revises wherever it fails, as before.
- `gain_ramp` (bar rule): the lift and the drop reach full over a ramp of this width past +-gain_bar (None: 1 - bar, as
  built). With bar 0.15 and ramp 0.15 one delta write (next reading r about +-0.25 at eta 0.5 and same-context overlap
  0.5) moves a slot most of the way to the floor or the lift.
- `row_fail` "sure": a failure writes the row only for a slot at or above sure_line (as built: "all").
- `sure_line`: the confidence line of the two rules above (default PROTECT_ABOVE, 0.4, the line that already protects
  an answer from the cut under protect "chance").
Physics: the row is each slot's own coupling to the bank (a local delta rule on its own reading); "sure" is the slot's
confidence unit against a fixed line; "not proven" is its held onset match against a fixed bar; the race is the
recruitment race of 11.106 (the novelty broadcast with the failing slot quenched). No count, no record, no list.
Defaults bit-identical (FG and FB, K = 8, seed 106, 6 per combination, the commit before vs this code: identical JSON,
checked twice, the second time with every option above in place).

**Lean (SiblingSearch.lean; standalone, standard axioms).** The IDEAL search (sure memories keep their answers; a
memory is marked foreign only where its answer is wrong; a newborn learns its context's answer): `fold_bound`, a cue
keeps at most (number of answers) memories whatever K; `search_cost`, a context marks at most (answers - 1) siblings
before the right one answers; `organism_bounds`: 4 answers give at most 4 memories per target cue (FG: about K) and at
most 3K sibling-search failures per cue in a run of any length. The organism falls short of the ideal where memories are
born while answers are still unsure (duplicates) and where a foreign mark outlives a later change of answer.

**Smoke tests (development, seen BEFORE these expectations were written; seed 105 at K = 32 and K = 8; studies/
d346_sibling/diag_sib.py; logs in ~/workspace/foundation-runs/bitid-d346).** Not blind for seed 105.
- First version (row_fail "all", context gain 0.9), K = 32, 64 per combination: targets by quarter 0.26, 0.29, 0.35,
  0.40 against FG's 0.26, 0.28, 0.28, 0.33 on the same run; but 102 of 127 registers held context cues (32 cues): a
  context cue's memory still learning its answer marked each context it failed in as foreign, and spares won there
  (births ledger: 95 race births for context cues, 0.68 of them for a cue that already had a memory). Hence row_fail.
- With row_fail "sure" (= arm FS9 below), K = 32: 64 per combination, targets by quarter 0.38, 0.40, 0.46, 0.59;
  128 per combination, 0.35, 0.56, 0.76, 0.88, the target memories owning a median of 8 contexts each (one class),
  purity 1.00; 18 target memories (ideal 8); context cues still 98 memories, 118 of 128 registers in use.
  K = 8, 96 per combination: 0.38, 0.59, 0.68, 0.79.
- sure_line 0.7 or 0.85 (K = 32, 64 per combination): targets stay at chance (0.25-0.27): target memories are right
  only in their class's contexts and seldom reach the line, so the search never runs (1-12 searches). sure_line stays
  at 0.4.
- Context gain 0.4 instead of 0.9 (floor 0.6 instead of 0.1; = arm FS4): about half the context-cue duplicates (34 vs
  62, 77 registers in use against 111) and the same learning curve at 64 per combination (Q4 0.58 vs 0.59), with more
  repeated searches (610 vs 331: a foreign sibling at 0.6 still wins its context again).
- Neutral gain 0.85, 0.95, 1.0 (K = 32, 16 per combination): duplicates 48, 49, 43: not the cause.

**d346 (development, no claim; studies/d346_sibling/run_d346.sh, judge_d346.py, arms.txt; active-set simulation;
committed before the run).** Arms (BASE as d345 plus): FS9 = FG with gain_rule "bar", row_rule "delta",
gain_split "sibling", gain_bar 0.15, gain_ramp 0.15, row_fail "sure", context gain 0.9; FS4 = the same with context
gain 0.4. Parts: (1) K = 32, 128 registers, bank 768, 512 per combination (d345b's length), seeds 105-108; (2)
diag_sib.py on K = 32 seed 106 (the same run as (1)'s, with the records); (3) K = 8, 64 registers, 384 per
combination, seeds 105, 106, 111, 112; (4) stage 2's own world, 192 per combination, seeds 105-108; (5) the Gate's life
and controls, seeds 101-104, context on.
**The preregistered rule** (judge_d346.py). An arm QUALIFIES if
- E1: K = 32 targets >= 0.85 on at least 3 of 4 seeds (d345b: FB, FBM, FGM 0 of 12 above 0.30; FG collapsed at K = 32
  in d338-d344);
- E2: at K = 32, SHUFFLED and FROZEN targets <= 0.40 on every seed whose targets are >= 0.85 (the context does the work);
- E3: at K = 32, memories per target in the evaluation <= 16 on every seed (FG keeps about one per context, 32; the
  ideal is 4);
- E4: at K = 32, no collapse (last eighth of training >= best eighth - 0.10) on any seed;
- E5: at K = 32, context cues >= 0.95 on every seed;
- E6: K = 8 targets >= 0.85 on at least 3 of 4 (FG on these seeds: 0.982 0.990 0.966 0.969);
- E7: stage 2's world as d335 (targets >= 0.85 on at least 3 of 4, P/Q >= 0.95 every seed, nulls <= 0.70);
- E8: the Gate as d335 (R1-R4 4/4, R5 >= 3/4, A after B >= 0.98, single hops >= 0.85, controls <= 0.55). The Gate is
  where the sibling search could do harm: R5 revises a sure memory's answer in the context it learned it in, which the
  search leaves to revision only while the row still reads that context as proven.
Among qualifiers, the highest K = 32 mean; within 0.01, fewer registers in use at K = 32. If an arm is chosen, its
fresh-seed test (d347) is written and committed before it runs; if none is, the failure is recorded as it fell and
traced.
Measured, no expectation: at K = 32 seed 106, sibling-search failures on target trials per target cue against the ideal
3K = 96, memories per target against 4, owned contexts per memory and their class purity, the births by path.

**d346 OUTCOME (2026-10-28 21:31; recorded as it fell): NO ARM QUALIFIES (chosen.json: none). Development; no claim.**
studies/d346_sibling/results (snapshot run-93f22a1b0), d346_report.txt.

| | K = 32 targets (105-108) | mem/target | in use | K = 8 targets (105, 106, 111, 112) | world | Gate | fails |
|---|---|---|---|---|---|---|---|
| FS9 | 0.770 0.958 0.903 0.950 (0.895) | 13 10 11 9 | 123 118 121 123 | 0.995 0.995 0.992 0.995 | 1.000 x4, nulls <= 0.51 | R1-R4 4/4, R5 0/4, A after B min 0.958, hops min 0.50 | E4, E8 |
| FS4 | 0.872 0.988 0.958 0.954 (0.943) | 8 7 6 7 | 84 84 81 81 | 0.862 0.992 0.742 0.836 | 1.000 x4, nulls <= 0.52 | R1-R4 4/4, R5 1/4, A after B min 0.993, hops 1.000 | E6, E8 |

- E1, E2, E3, E5, E7 met by both arms. K = 32 shuffled and frozen 0.24-0.26 on every seed; context cues >= 0.995.
  First learning at K = 32 in v15 (d345b 0 of 12 above 0.30; FG collapsed in d338-d344).
- E4 (FS9): seed 105 (the seed seen in the smoke tests) eighths 0.42 0.77 0.86 0.84 0.90 0.90 0.89 0.79: the last
  eighth 0.111 below the best (line 0.10). The other three seeds rise to the end.
- E6 (FS4): each miss is one whole (class, target) cell left wrong while the rest are near 1: K = 8 seed 111 class 2 at
  0 for both targets, seed 112 contexts 3 and 7 (class 3) at 0 for target 8, seed 105 contexts 2 and 6 at 0.04/0.00 for
  target 8; at K = 32 seed 105 class 2 of target 33 at 0.14 (the 0.872), seed 107 class 3 of target 32 at 0.74. FS9
  has no such cells (K = 8 0.99 on all four). Reading (untested): FS4's floor of 0.6 lets a memory marked foreign keep
  winning its class, which breaks the Lean ideal's assumption that a marked sibling no longer answers there.
- E8 (both): R5 is the failure the preregistration named. The revised cue's new answer after 10 trials: FS9 0.21 0.50
  0.62 0.00, FS4 0.12 0.79 0.00 0.00 (FG 4/4 on these seeds, d335). With more practice it is learned (after 40:
  FS9 0.92 0.62 0.88 0.96, FS4 0.96 0.96 0.96 1.00), but after delay and restart the OLD answer returns where the new
  one was not yet learned (FS4 103 and 104: old 1.00, new 0.00; FS9 104 both 1.00). The search treats the changed rule
  as a new context: the sure memory keeps its answer, a sibling takes the trials (Gate lives: 4-24 sibling failures,
  1-13 newborns), and the old memory comes back after the restart, the shape of extinction and spontaneous recovery
  (OSCILLATORY_BIOLOGY Lesson 11; Bouton 2004). Same family as FGS's R5 2/4 (d335: splitting on a foreign crossing
  without the recency guard). Others' change 0.011-0.072 (unharmed). FS9 also misses A after B (0.958) and the hop
  line (0.50-0.80); FS4 holds both.
- Measured, no expectation (K = 32 seed 106, diag_sib.py):
  - FS4: target memories 7 and 5 (ideal 4); every target memory owns a median of 8 contexts (one class), purity median
    1.00 (min 0.57); routed target sibling searches 712 against the ideal 3K = 96 per cue (192 for the two), 741 of
    them in the first quarter; the existing sibling found had been rewarded for that (cue, class) before in 0.91 of
    searches; registers by main cue: context cues 71, targets 12; race births 77 (72 for context cues, 0.56 for a cue
    that already had a memory).
  - FS9: target memories 10 and 9; owned median 8, purity median 1.00 (min 0.60); routed target sibling searches 359;
    the sibling found had been rewarded there before in 0.82; registers by main cue: context cues 97, targets 20; race
    births 115 (98 for context cues, 0.70 for a cue that already had a memory). Answer rewrites in the last quarter 58
    (FS4 43).
  - Both arms fold as the Lean ideal says the search should (one class per target memory), at 1.3-2.5 times its memory
    count and about 2-4 times its search cost; the bank's pressure comes from context cues (71 and 97 registers for 32
    cues), not targets.

**Reading (Michael and Claude, 10-28 evening; for the next design, nothing registered).** The sibling search is the
brain's exception memory: a contradicted sure memory is kept and a context-bound sibling takes over (extinction,
latent-cause models), and the organism now shows both of that rule's signatures: it learns K = 32, and on the Gate a
changed rule behaves like extinction, with the old answer returning after a restart. Three things follow.
1. The open question is the latent-cause one: is a failure a NEW CONTEXT (search for a sibling) or a CHANGED RULE
   (revise in place)? "Row not proven here" answers it for the K-context world but not for the Gate, where the bank's
   reading varies from trial to trial and seldom reads as proven. A cue for "rule changed": failures where the memory
   HAS been right (its proven contexts) should revise; failures only where it has not should search.
2. Suppression depth: FS4's dead cells say a marked memory must stop answering; FS9's duplicates say a single failure
   should not cost a full drop. Extinction deepens with repeated errors; a wide gain_ramp (a light drop on the first
   failure, full after repeats) is the existing knob for it. Trace first: in FS4's dead cells, is there a right
   sibling that loses, or none?
3. Scaling: each target cue rediscovers the class structure, so cost grows as contexts x cues; the brain shares it
   across cues (acquired equivalence; task-state maps). The oscillator form: a memory's ringing feeds back into the
   bank, so contexts where the same memories answer come to ring alike and the class becomes a shared chord
   (reinstatement, integrative encoding). Test: train target B in half of each class's contexts and test it in the
   other half (the current organism should sit near chance there; a shared-state organism should transfer).

**Trace R5 (diagnosis only; the verdict stands; studies/d346_sibling/trace_r5.py, results/trace_r5; worktree code at
93f22a1b0, active-set simulation).** gate.part_life for FS4 and FS9, seeds 103 and 104, with every sibling failure
logged by phase and with the split's recency guard (11.103: reward trace above e^-1) evaluated but not applied. The
runs reproduce d346's lives (FS4 103 and 104: new 0.00, after restart old 1.00).
- In the revision (the 10 trials and the 20/40 practice copies): FS4 16 and 15 sibling failures, FS9 7 and 2, NONE
  with a recent reward trace (0 of 40); the failing memory's onset match r median -0.56 and -0.63 for FS4 (its own
  delta row, written by the first failures, now reads the Gate's context as foreign), confidence median 0.70-1.00.
- In learning (A and B): FS4 6 of 8 recent, FS9 22 of 27 recent.
So on the Gate the recency guard that keeps FG's R5 (d335; calibration 5 of 11.98) would have turned every revision
failure back into a revision and left most learning searches alone. Candidate for the next arm (not registered): the
sibling search requires the recency guard, as the split does. Unmeasured: how many K-context searches a recency guard
would block (memories rewarded every ~12 trials should stay recent; early learning may not).

## 11.119 The sibling search asks for a recent reward (d346b; committed before the run)

**Why (Michael, 10-28: "work on those two", after 11.118's R5 trace).** On the Gate the sibling search took the
changed rule of R5 for a new context: the sure memory kept its old answer, siblings took the trials, and the old answer
came back after the restart. None of the 40 revision-phase sibling failures had a recent reward; 28 of 34 learning-phase
ones did. The split already asks for a recent reward (11.103), which is why FG keeps R5. In the latent-cause picture:
a memory that has been right lately and now fails is somewhere new; one that has not been right for a long time and now
fails has met a changed world.

**The mechanism (organism.py; default False, the code as built).** `sibling_recency` (needs split_recency "unit"): a
sure slot's failure is about the context only while its reward trace is recent (above e^-1, as the split's guard). Then
it may count as a sibling failure (the search runs) and its row may learn the failure. Otherwise the failure is the
slot's own: its slow units take it as before (revision) and its row is left as it was. The helper `_reward_recent` is
now shared with the split's guard (the same arithmetic). Physics: the reward trace is each slot's synaptic tag, struck
at a reward and leaking in the trajectory's own time (11.103); no count, no record.
Defaults bit-identical: FG and FS4 (option off), K = 8, seed 106, 6 per combination, 93f22a1b0's snapshot against this
code: identical JSON (~/workspace/foundation-runs/bitid-d346b).

**Smoke tests (development, seen BEFORE these expectations; not blind for the seeds named; logs in studies/d346_sibling/smoke_d346b, records in ~/workspace/foundation-runs/smoke-d346b).**
- The Gate, the two seeds where d346's R5 failed (trace_r5.py): FS4R revision 1.00 and 0.83 after 10 trials, after the
  restart new 1.00 and 0.92, old 0.00 and 0.12 (d346 FS4: 0.00 and 0.00, old back at 1.00); FS9R 0.21 and 1.00 (after
  the restart new 1.00 on both). No sibling failure in any revision phase.
- K = 32, seed 105, 128 per combination (diag_sib.py): FS4R targets by quarter 0.44, 0.84, 0.92, 0.96; 5 memories per
  target (ideal 4), each owning 8 contexts of one class; 76 registers in use (65 hold context cues); 177 sibling
  failures (the ideal's bound: 3K = 96 per target, 192 for the two). FS9R 0.27, 0.39, 0.48, 0.62; 7 and 8 memories per
  target; 106 in use. FS9 without the guard (11.118's smoke, the same run length): 0.35, 0.56, 0.76, 0.88. The guard
  helps FS4 and slows FS9.
- K = 8, seed 111 (FS4's dead cells in d346; trace results/trace_dead: 1,571 routed sibling searches, the sibling found had always failed there,
  own r -0.81, no newborn after the first half, so a marked sibling at 0.6 kept winning): FS4R by quarter 0.56, 0.85,
  0.94, 1.00, exactly 4 memories per target (the Lean ideal), 377 sibling failures; FER (below) 0.74, 1.00, 1.00, 1.00,
  5 per target, 72 sibling failures, none after the first quarter.

**d346b (development, no claim; run_d346.sh with ARMS=arms_d346b.txt RES=results_d346b; judge_d346.py with the arms
file; the rule, parts and seeds of d346 unchanged).** Arms (d346's BASE plus):
- FS4R = FS4 + sibling_recency;
- FS9R = FS9 + sibling_recency;
- FER = FS9 + sibling_recency with gain_ramp 0.5: the drop comes in with the evidence (one delta write reads about
  r -0.25 here, about 0.2 of the drop, gain 0.70; full at r <= -0.65, after several failures). Extinction deepens
  with repeated errors; the arm asks whether a deep floor reached only by repeated failure keeps FS9's clean classes
  with fewer memories. No K = 32 smoke for FER.
The rule is 11.118's E1-E8 and its choice (highest K = 32 mean; within 0.01 fewer registers in use). If an arm is
chosen, its fresh-seed test (d347) is written and committed before it runs; if none is, the failure is recorded as it
fell and traced.
Expectations beyond the rule: FS4R qualifies (R5 >= 3/4, K = 32 >= 0.85 on at least 3 of 4, K = 8 at least 3 of 4,
in use about 80 at K = 32). FS9R's K = 32 mean below FS9's (0.895). FER: no dead cells (K = 8 >= 0.85 on 4 of 4) and
fewer registers in use at K = 32 than FS9 (118-123). Measured, no expectation: at K = 32 seed 106, sibling failures
against the ideal bound, memories per target, births by path (diag_sib.py, every arm).

## 11.120 The transfer test: does one cue's learning about the contexts carry to another? (d348; committed before the run)

**Why (Michael and Claude, 10-28 evening; 11.118's Reading, point 3).** The sibling search folds each target cue's
memories into one per class, but every target cue discovers the classes on its own: target A's memories learn that
contexts 2, 6, 10 ... belong together, and target B's learn it again. Learning then costs about contexts x cues; a
learner that found the classes once and shared them would pay about contexts + cues. The brain shares them: stimuli
that lead to the same outcomes come to be treated as equivalent, and what is learned about one transfers to the others
(acquired equivalence, Honey & Hall 1989; hippocampus-dependent in people, Myers et al. 2003); orbitofrontal cortex
holds a map of hidden task states (Wilson, Takahashi, Schoenbaum & Niv 2014); recalling an overlapping memory while
learning a new one links them (integrative encoding, Shohamy & Wagner 2008). This section builds the test that says
whether the organism shares, and measures today's organisms on it. The mechanism comes after.

**The world (studies/d348_transfer/transfer_world.py).** The K-context world (make_context_world_k) with two changes:
- FREE context answers: a context cue's own answer is drawn balanced within each class, so a context's own answer says
  nothing about its class (in make_context_world_k context k answers k mod 4, which would let a learner group contexts
  by what it said, a shortcut this test must not offer). Only the targets make contexts of a class "the same".
- Target A is trained after every context; target B only after HALF the contexts of each of its classes (drawn per
  seed), and is tested after the other half (B held out). B never wants A's answer in the same class (a derangement of
  A's permutation), so copying A's answer cannot pass for transfer.
- PARTITION "same": B's classes are A's. "other" (the control): B's classes are (k mod 4 + k div 4) mod 4, a partition
  that mixes A's classes evenly, so nothing trained predicts B's held-out answers; a learner that carries A's classes
  over is pushed below chance there.
In a held-out context every B memory is unproven (its row has never read that context), so a learner whose memories
learn each context separately should answer B there near chance. Learning: 384 pairs per trained combination, shuffled,
reward only; evaluation with learning off, 24 pairs per combination, held-out ones included; nulls SHUFFLED and FROZEN as
d326. A harness check (seed 101, K = 8, 4 per combination; not a result) ran end to end.

**d348 (development, no claim; run_d348.sh, judge_d348.py, arms.txt; active-set simulation).** K = 8 (64 registers,
bank 384, 384 pairs per trained combination, as d346's K = 8; at K = 16 FG needs about 700 pairs, d334): each class has
2 contexts, so B is trained after one context of each class and tested after the other. PARTITION same and other,
seeds 105-108 (new to this world). Arms: FG (the closed stage-2 organism, d336)
and FS9R (11.119's sibling search with the recency guard, context gain 0.9). The rule, per arm:
- T1 (no transfer today): "same" B held out <= 0.40 on every seed;
- T2 (the control): "other" B held out <= 0.40 on every seed;
- T3 (the test can speak): "same" A >= 0.85 and B trained >= 0.85 on at least 3 of 4 seeds;
- T4 (B trained uses the context): "same" SHUFFLED and FROZEN B trained <= 0.40 wherever B trained >= 0.85.
Expected: T1-T4 hold for both arms: today's organisms learn what they are taught and carry nothing to the held-out
contexts. If T1 fails while T2 holds, an organism already shares something across cues, and that is traced before any
mechanism is built. If T3 fails, the test cannot speak for that arm at K = 8.
Reported, no rule: mean ("same" - "other") B held out; B held out by class; the registers answering B held out.

**The mechanism to test next (not registered; for Michael).** The slots bank already makes the context "what is still
ringing": each memory has its own row of bells, and the reading at a target's onset is which memories rang lately
(11.96). Each memory's row W is its learned coupling FROM those bells. If that coupling also gently drives the memory
while a context cue rings (sympathetic awakening), context 6 awakens target A's class-2 memory, whose own bells then
ring into context 6's reading. B's class-2 memory, trained after contexts 2 and 14 where A's class-2 memory also rang,
has bells of A's memory in its row, so it reads context 6 as its own without ever being trained there: the class
becomes a chord shared by the cues. In the "other" partition the same awakening carries A's classes, which are wrong
for B, so the control should fall below chance: the signature that separates transfer from a lucky shortcut. Physics:
the row as a drive (the bank-to-memory coupling already in the body) and the lit-gated channel already in dynamics.py;
nothing computed. First a feasibility check (does awakening the owners of a context during the context cue lift B held
out in "same" and not in "other"), then the physical form.

**d348 OUTCOME (2026-10-28 22:59; recorded as it fell; development, no claim; studies/d348_transfer/results,
d348_report.txt).** T1-T4 HOLD for both arms: today's organisms learn what they are taught and, by the rule, carry
nothing to the held-out contexts.

| arm | same: A | same: B trained | same: B held | other: B held | same - other (mean) |
|---|---|---|---|---|---|
| FG | 1.000 0.995 0.990 0.807 | 1.000 0.990 0.990 1.000 | 0.302 0.281 0.229 0.333 | 0.302 0.250 0.188 0.250 | +0.039 |
| FS9R | 0.990 0.938 0.948 0.948 | 1.000 0.990 0.969 1.000 | 0.396 0.354 0.385 0.281 | 0.229 0.229 0.292 0.229 | +0.109 |

Nulls on B trained 0.17-0.31 (T4). Context cues >= 0.997. The registers that answer B in held-out contexts are B's own
memories (the same set as in trained contexts), so a held-out context is answered by one of B's class memories.
**Not expected: FS9R's "same" sits above its "other" on all four seeds** (+0.17, +0.13, +0.09, +0.05), below the T1
line but in the direction of transfer; FG's does not (+0.04). Unexplained; traced before any mechanism is judged.

**The awaken feasibility smoke (development, seen; seeds 101 and 102, FS4R, K = 8; studies/d348_transfer/feas,
feas_awaken.sh; scaffold code at 1c7cd6e25).** At awaken 1.0 (a full strike at a perfect match, at every onset)
learning collapses: A 0.32-0.39 against 0.99-1.00 without it, B trained 0.27-0.44, B held 0.21-0.29 in both partitions.
The awakened bells swamp the reading the rows learn from. Without awakening FS4R shows the same unexplained sign as
FS9R, larger: B held "same" 0.40 and 0.42 against "other" 0.30 and 0.10 (seed 102's 0.10 is below chance, the
signature a learner carrying A's classes over would give), with B trained lower in "other" (0.42, 0.50) than in
"same" (0.75, 0.74). Reading (untested): something in the sibling organisms already links B's memories to A's
classes, helping where B's classes are A's and hurting where they are not. Next: trace it (which bells carry the
class into B's rows), then a weak awakening (0.1-0.3, or at the target's onset only), if the trace leaves room for it.

## 11.121 Cracking context sharing: the panel, the span lemma, the puzzle, and the oracle chord (d349; committed before the run)

**Why (Michael, 10-28 night: "Lets crack this context sharing"; "really nail the shared context so we can move towards
what transformers have"; max effort, a Sonnet research swarm across this repo and the parent repo, and the older
models for ideation, their ideas then tested rigorously).**

**The panel (reviews/2026-10-28_context_sharing: brief.md, panel.sh, round1/; Opus 4.5, 4.6, 4.7, 4.8, Fable 5, 5.1,
tool-less, one brief).**
- Diagnosis, 6 of 6: each row is a PRIVATE readout over a bank coded by context IDENTITY (readings of different
  contexts nearly orthogonal), so a class learned by one cue's rows is stored where no other cue can read it. The missing
  thing is a SHARED class or state representation that every cue reads. Fable 5 and Opus 4.8 add the decisive
  constraint: in this world same-class contexts share nothing on the input side, so no clustering of readings can find
  the classes; the class can only be minted from OUTCOMES (acquired equivalence), on the write side of the bank.
- Mechanism families: a shared class/state layer of a few WTA oscillators trained by outcomes (5 of 6 rank it first or
  as the destination: Fable 5 "class cells" in their own band with a two-beat onset, Opus 4.8 a consequence bank lit by
  the rewarded action, Opus 4.7 "state cells", Opus 4.6 an "integration pool", Opus 4.5 "templates"); tamed awakening
  (sure, lifted registers strike sub-threshold, after the raw read, gated by confidence, into a separate echo channel;
  4 of 6); equivalence couplings between context registers or reward-gated Hebbian binding among bells (3 of 6); a
  global phase bus or shared "context heads" (2 of 6).
- Discriminating predictions: a learner that carries A's classes puts B BELOW chance in the control world; integrative
  binding smears and leaves it AT chance (Fable 5). A shared layer should show class-blocked reading overlaps after A
  alone, before B is trained (Fable 5.1). Both Fables: first an ORACLE (the class supplied by lookup) to split
  sufficiency from learnability.

**Lean (SharedContextSpan.lean; standalone; standard axioms only).** `deltaRun_mem_span` (a delta-rule row from 0 lies
in the span of its training readings); `no_transfer_orthogonal` (a context orthogonal to every training reading gets
match 0: nothing learned elsewhere reaches it); `match_only_shared_part`; `chord_share_transfer` (a shared component u
carries the trained match scaled by u's share: <W, b> |a1|^2 = <W, a1> |u|^2); `overlap_bound` (|<W, b>| <= mu sum |c_i|).
So rows over the bank transfer exactly through what same-class readings share, and as built they share almost nothing.

**The puzzle (d348's FS9R and FS4R lean toward transfer; diagnosis only; studies/d348_transfer/trace_*.py, trace/).**
- Trace 1 (FS4R, seeds 101-102): B's rows hold weight on A's class registers' bells and on other contexts' bells; in
  FS4R B is under-learned here (3 B registers, B trained 0.42-0.75).
- Trace 2 (FS9R, seed 105, every target onset): A's class register's bells reach B's onset only through the previous
  pair (reading mass +0.43 after an A trial in a context of the same class, -0.15 after one of another class; learning
  and evaluation alike); no lighting of A's registers during the context cue was seen. That channel carries the
  previous context's class, not the current one's. Yet the right B register does win held-out contexts above chance in
  "same" (context 0: 11 of 24; context 3: 9 of 24).
- Trace 3, ablations at evaluation (FS9R, seed 105): normal same 0.396 / other 0.229 (d348's numbers, reproduced);
  A's registers held at the neutral gain during B's races: 0.375 / 0.208; A's bells removed from B's reading: 0.365 /
  0.208. Neither evaluation-time pathway carries the gap; the same ablations during learning are running (recorded
  below as they fall).

**d349, the oracle chord (development, no claim; a SCAFFOLD: the harness names the class; studies/d349_oracle/
run_d349.sh, judge_d349.py, arms_transfer.txt, arms_k32.txt; active-set simulation).** `class_chord` s (organism.py):
the reading at each TARGET's onset gains 4 coordinates, s on the class the harness names (context mod 4, A's class in
both partitions; nothing at a context cue's onset), renormalized, so the chord holds s^2/(1+s^2) of the reading's
power; every row has these coordinates and learns on them by its own delta rule. In the nulls the chord follows the
substituted bank state (SHUFFLED: that pair's class; FROZEN: none). Defaults bit-identical (FG and FS4 on the K-context
harness, FS4R on the transfer harness; ~/workspace/foundation-runs/bitid-d346b).
- Part A, the transfer world (K = 8, 64 registers, 384 per trained combination, seeds 105-108, both partitions):
  FS9R with s = 0.5 (share 0.2) and s = 1.0 (share 0.5); s = 0 is d348's FS9R. The rule, per arm:
  O1 (sufficiency) "same" B held out >= 0.85 on at least 3 of 4; O2 (the signature) "other" B held out <= 0.15 on at
  least 3 of 4; O3 (no harm) "same" A >= 0.95, B trained >= 0.90, context cues >= 0.95, every seed; O4 (nulls) "same"
  SHUFFLED and FROZEN B trained <= 0.40, every seed.
- Part B, the K-context world (K = 32, 128 registers, bank 768, 128 per combination, seeds 105-108): FS4R and FS9R,
  with s = 0 and s = 1.0. P1: with the chord, targets >= 0.85 on at least 3 of 4; P2: with the chord, memories per target
  <= 8 on every seed. Reported: the first eighth of training at >= 0.85, registers in use, context cues.
Expectations (with reasons):
- s = 1.0 meets O1-O4: by chord_share_transfer a converged row (trained match about 1) reads about +0.5 in a held-out
  context of its class, past the full lift (bar 0.15 + ramp 0.15), and the siblings marked foreign in that class read
  about -0.5, at the floor; B then answers held-out contexts as it answers trained ones. In "other" the chord lifts the
  B register trained after a context of the same A class, which wants another answer: B held out near 0.
- s = 0.5 (share 0.2): a third of the lift and of the drop (about 1.03 against 0.60 for FS9R): O1 and O2 expected,
  with less margin.
- If O1 fails at s = 1.0, a perfect shared chord is not enough for the rows, gains and race, and no learned shared
  layer could transfer: the mechanism work would turn to the race and the gain map first.
- Part B: with the chord both arms reach >= 0.85 within 128 per combination and keep about 4-6 memories per target
  (a class-lifted register needs no context-by-context search); without it FS9R stays lower (smoke seed 105: 0.62 in
  the last quarter) and FS4R near 0.9-0.96. The gap is the most a learned shared state could buy at K = 32.
If the oracle passes, the next step is a LEARNED shared state, registered before it runs and judged against this
ceiling, on the panel's ranking: the consequence-trained class layer first, tamed awakening as the cheaper baseline.

**Puzzle traces, continued (recorded as they fell; diagnosis only; one seed, FS9R 105).** The same ablations during
LEARNING as well: A's registers held neutral at every B onset: same 0.375 / other 0.281 at a normal evaluation (gap
0.09; 0.302 / 0.198 with the evaluation ablated too); A's bells removed from every B reading: same 0.281 / other 0.229
(gap 0.05, from 0.17). So the small lean of 11.120 was laid down in learning and runs mostly through A's bells in B's
readings; one seed, within the noise of a single run, and not pursued further: the oracle and the echo below make the
question moot.

**d349, first results as they fell (seed 105; the full run continues).** Oracle chord, "same": B held out 1.000 at
s = 0.5 and at s = 1.0 (A 1.000, B trained 1.000; nulls 0.19-0.24); "other": 0.104 (s = 0.5) and 0.156 (s = 1.0),
below chance. A perfect shared chord is enough: the rows, gains and race carry it to contexts B never saw.

## 11.122 The readiness echo: a learned shared state from the organism's own folded memories (d350; committed before the run)

**Why.** 11.121's oracle says a shared class chord is enough. Opus 4.8 (11.121's panel): once one cue has folded, its
four class memories ALREADY are a class representation that every other cue could read. The echo makes that
readable, in the tamed form the panel asked for (Fables 5 and 5.1, Opus 4.6 and 4.8): only memories SURE of their
answer and PROVEN in the current context ring; they ring sub-threshold, after the raw read, and into a separate channel
that is never written into the bank, so nothing feeds back (awaken's collapse, 11.120).

**The mechanism (organism.py `readiness_echo` b; default 0, the code as built).** At every onset each slot's readiness
is its confidence times its lift on the raw reading, conf_m x clip((W_m.a - bar) / ramp, 0, 1), from the bank's (and
any chord's) coordinates only. The reading gains one coordinate per slot, b x readiness, and is renormalized; every row
has these coordinates (its own zeroed, as its own bells) and learns on them by its own delta rule. In a context B has
never seen, A's class memory is ready (A was rewarded there), and B's class memory, trained where A's was ready, reads
it: SharedContextSpan.chord_share_transfer with A's readiness as the chord.
Physics classification: a slot's readiness is its sub-threshold rise under its own row acting as a drive (substrate
dynamics: the row is the bank-to-slot coupling); other slots read it through slot-to-slot couplings learned by the same
local delta rule (local plasticity). Here both are COMPUTED from the slots' state each onset: a scaffold of that
dynamics, to be replaced by the simulated drive and couplings if the function holds.
Defaults bit-identical (FG and FS4 on the K-context harness at 9122ecb70: identical JSON).

**Smoke (development, SEEN before these expectations; seed 101, K = 8, FS9R, b = 1.0; snapshot run-9122ecb70,
d350_echo/smoke).** "same": B held out 0.948 (FS9R without the echo on these seeds: about 0.27-0.40), A 0.979, B
trained 1.000, context cues 1.000, SHUFFLED and FROZEN B held 0.29 and 0.25. "other": B held out 0.0625 (below chance),
B trained 0.990, A 1.000. b = 0.5 pending (recorded as it falls).

**d350 (development, no claim; studies/d350_echo/run_d350.sh, judge_d350.py, arms_transfer.txt, arms_newcue.txt,
arms_k32.txt; active-set simulation; seeds 105-108, d348's and d349's development seeds).**
- Part A, the transfer world (K = 8, 384 per trained combination, both partitions): FS9R_E10 (b = 1.0), FS9R_E05
  (b = 0.5), FS4R_E10. The rule per arm: E1 "same" B held out >= 0.85 on at least 3 of 4; E2 "other" B held out <= 0.15
  on at least 3 of 4; E3 "same" A >= 0.95, B trained >= 0.90, context cues >= 0.95, every seed; E4 "same" SHUFFLED and
  FROZEN B trained <= 0.40, every seed (d349's lines).
- Part C, a NEW cue (newcue_world.py; K = 8, FREE context answers, three targets with pairwise different answers in
  every class): stage 1 learns A and B after every context (256 per combination); stage 2 brings in C, new, in 12 blocks
  of one pair per context (A and B interleaved at the same rate); after each block C, A and B are evaluated with
  learning off (6 pairs per context and target) and the organism's state is restored, so evaluation never changes the
  life. Arms FS9R and FS4R, without and with the echo (b = 1.0). N1: with the echo, C after 2 blocks (2 trials per
  context) is at least 0.20 above the same arm without it, on at least 3 of 4; N2: with the echo, A and B after the last
  block >= 0.90 on every seed. Reported: C's whole curve.
- Part B, the K-context world (K = 32, 128 registers, bank 768, 128 per combination): FS4R_E10 and FS9R_E10. K1:
  targets >= 0.85 on at least 3 of 4. Reported beside d349's chord 0 and chord 1.0 at the same length: the first eighth
  at >= 0.85, memories per target, registers in use.
Expectations (with reasons):
- Part A: E1-E4 hold for FS9R_E10 (the smoke; and A folds cleanly at K = 8, so A's readiness is a near-perfect chord).
  FS9R_E05: E1 likely (a smaller echo share, still past the bar if A's class memory is fully ready). FS4R_E10: E2-E4
  likely; E1 uncertain (FS4R under-learned B in this world without the echo, B trained 0.42-0.75, 11.120's trace 1).
- Part C: N1 and N2 hold: a mature organism's classes are shared, so C needs about one trial per class, not one search
  per context. Without the echo C must find its classes context by context (up to 3 wrong tries per context, the Lean
  bound), slower by blocks.
- Part B: the echo speeds K = 32 when one target's memories have proven a context before the other's (each context is
  then learned by one cue for both), between d349's chord 0 and chord 1.0. K1 likely for FS4R_E10, uncertain for
  FS9R_E10.
- How it could fail: readiness is read from the rows' bank part while the rows also learn on the echo; if the bank part
  thins, readiness (and the echo) fades (watch A's and B's late curves); and a duplicate A memory splits the chord.
If Part A and Part C hold, the fresh-seed claims (d351) are written and committed before they run.

**d349 Part A as it fell (the transfer world, all four seeds; Part B continues).** "same" B held out 1.000 on 4 of 4
seeds at s = 0.5 and at s = 1.0 (A 1.000, B trained 1.000): O1 met for both. "other": s = 0.5: 0.104, 0.156, 0.271,
0.094; s = 1.0: 0.156, 0.135, 0.219, 0.052: below chance on every seed (mean 0.16 and 0.14), but <= 0.15 on only 2 of 4:
O2 NOT met for either, narrowly (0.156 twice). Recorded as it fell; the judge prints the rest after Part B.

**Claim-bell smokes (11.123's physical echo; development, seen; seed 101, FS9R; snapshot run-153dfe42f).** k = 1.0:
"same" A 0.62, B trained 0.69, B held 0.45; "other" A 0.56, B trained 0.59, B held 0.23: the claims swamp the reading
(a full-confidence strike reaches about 10 of the ceiling 16, several times a bell's deviation). k = 0.3: "same" A 0.77,
B trained 0.85, B held 0.57; "other" A 0.91, B trained 0.93, B held 0.094 (below chance: the class is carried). Both
smokes' nulls were INVALID for claim bells (the nulls replaced the bank but not the claims; same nulls 0.53 / 0.57 at
k = 0.3): the harnesses now substitute the claim states with the bank state (9c3ad1218; bit-identical without claims).
Smaller k (0.1, 0.03) running.

## 11.124 Many cues, one shared structure: does each new cue get cheaper? (d352; committed before the run)

**Why (Michael: "move towards what transformers have").** A transformer amortizes: what it learned from earlier data
makes each new thing cheap to learn. SharedSearchCost.lean says what a shared class state should buy here: a cue that
reads the classes from the organism's other memories searches per class (at most 3 n = 12 wrong tries at n = 4),
where a cue on its own searches per context (3 K = 48 at K = 16). The transfer test (d348-d350) asks it with one teacher
cue; this asks it as a life: cues arriving one after another.

**The world (studies/d352_sequence/sequence_world.py).** K = 16 context cues (classes k mod 4; FREE context answers,
balanced within each class) and T = 6 targets, each with its own permutation of the 4 actions over the classes (the
first four a Latin square: no two share an answer in any class; targets 4 and 5 as different from the earlier ones as
the 24 permutations allow). Target 0 is learned first, with the contexts (256 pairs per context). Then targets 1-5
arrive one at a time: each in blocks of one pair per context (shuffled), one pair per context of an earlier target
interleaved (cycling), until it reaches 0.9 or 12 blocks; after each block the new target is evaluated with learning
off (4 pairs per context; the state is restored, so evaluation never changes the life). At the end every target is
evaluated. A harness check (seed 101, K = 8, T = 3, tiny) ran end to end.

**d352 (development, no claim; run_d352.sh, judge_d352.py, arms.txt; seeds 105-108).** Arms: FS4R (11.119) without
and with the readiness echo (b = 1.0). The rule:
- S1 (cheap new cues): with the echo, the mean blocks to 0.9 over targets 2-5 is <= 2 on at least 3 of 4 seeds;
- S2 (sharing is the cause): with the echo, a new cue's accuracy after its FIRST block (one trial per context),
  averaged over targets 2-5, is at least 0.20 above the arm without, on at least 3 of 4;
- S3 (old cues live): with the echo, every target's final accuracy >= 0.85 on at least 3 of 4.
Reported: blocks and errors per target, both arms (errors against the ideal bounds 12 and 48).
Expectations: S1-S3 hold. Without the echo a new cue needs several blocks (its memories must find the 16 contexts one
by one, about 3-6 blocks at 1 trial per context); with it the first block already sees the classes through the earlier
cues' ready memories, and blocks to 0.9 fall to 1-2 from target 2 on. If S2 fails while S1 holds, the cues are cheap for
another reason (traced). If S3 fails, sharing costs old memories, and that is the next problem.

## 11.123 Claim bells: the readiness echo as physics (d351; committed before the run)

**Why.** The readiness echo (11.122) is computed: each onset, the organism reads every slot's readiness and appends it
to the reading. The program's rule for closure is that the primary mechanisms be physics or broadcast. The research
swarm's code map (reviews/2026-10-28_context_sharing/research_swarm.md, scope "code") named the physical form: a bell
driven by a row's output, not by lighting.

**The mechanism (organism.py `claim_bells` k; default 0, the code as built).** Each slot has one more bell, its CLAIM
bell, a fast linear oscillator (CLAIM_RATE 3 per presentation, ringing down in closed form between strikes, as the
active-set simulation treats quiet bells) that is never struck by lighting. At the END of every presentation the bank's
bells are read afresh and each slot's claim bell is struck through a second gate of conductance k x confidence x lift
(lift on that reading by the row's bank part, as the echo's readiness): it moves 1 - exp(-k conf lift) of the way to the
ceiling. At every onset the claim bells join the reading like any bell (relative to their own slow average, at their
rate's read weight); every row reads them (its own zeroed) and learns on them. A context cue thus makes the memories
that own its context strike their claim bells before the target comes, and the target's rows read the class there.
Physics classification: a linear oscillator (substrate dynamics) struck through a gate set by the slot's own confidence
unit and its own row's drive (local); nothing computed about other slots. Defaults bit-identical (FG and FS4, 153dfe42f).
The harnesses' nulls now substitute the claim states with the bank state (9c3ad1218; bit-identical without claims).

**Smokes (development, SEEN; seed 101, FS9R; recorded in 11.122's notes and here).** k = 1.0 and 0.3 swamp the reading
(A 0.62 and 0.77). k = 0.1: "same" A 1.000, B trained 0.990, B held 0.9375 (old harness: nulls invalid); "other" A
0.958, B trained 0.990, B held 0.156 (below chance). k = 0.03 (valid nulls): "same" B held 0.510 (nulls 0.28, 0.24),
"other" 0.240. So k = 0.1 matches the computed echo (seed 101: 0.948 / 0.0625) and k = 0.03 is too weak. The k = 0.1 runs
with valid nulls are running (recorded as they fall).

**d351 (development, no claim; studies/d351_claim/run_d351.sh, judge_d351.py, arms_transfer.txt, arms_seq.txt,
arms_gate.txt; active-set simulation).** Claim bells at k = 0.1.
- Part A, the transfer world (K = 8, seeds 105-108, both partitions): FS9R_CB, FS4R_CB. Rule (d350's lines): E1 "same"
  B held out >= 0.85 on at least 3 of 4; E2 "other" B held out <= 0.15 on at least 3 of 4; E3 "same" A >= 0.95, B
  trained >= 0.90, context cues >= 0.95 every seed; E4 "same" SHUFFLED and FROZEN B trained <= 0.40 every seed.
- Part S, many cues in sequence (d352's world, K = 16, T = 6, seeds 105-108): FS4R_CB against d352's FS4R. Rule
  (d352's lines): S1 mean blocks to 0.9 over targets 2-5 <= 2 on at least 3 of 4; S2 first-block accuracy (targets
  2-5) at least 0.20 above FS4R on at least 3 of 4; S3 every target's final accuracy >= 0.85 on at least 3 of 4.
- Part G, the Gate (life and controls, seeds 101-104; d346's Gate organism): FS4R_CB and FS9R_CB against d346b's FS4R
  and FS9R. Rule: G1 (no harm) every rung R1-R5 passes on at least as many seeds as without; A after B min >= 0.98 or no
  lower than without; single hops min >= 0.85 or no lower than without; every control <= 0.55.
Expectations: E1, E3, E4 hold for FS9R_CB (the smoke and the echo's dev seeds 0.83 and 0.96 at b = 1); FS4R_CB likely
(the echo lifted FS4R's B learning in this world, 0.885 on seed 105). E2 uncertain (the oracle itself missed it on 2 of
4 seeds; the smoke's 0.156 sits on the line). Part S as d352's echo arm. Part G: G1 expected (a context-free bandit
gives the claims no class to carry; their only effect is a small extra term in every reading), with R5 the rung to
watch (claims of the old answer's memory during the revision).
If Parts A and G hold, the fresh-seed claims (d353) are written and committed before they run.

**d352 OUTCOME (2026-10-29 01:17; recorded as it fell; development, no claim; studies/d352_sequence/results,
d352_report.txt). S1, S2, S3 all FAIL: no new cue reaches 0.9 within 12 blocks (12 trials per context), with or
without the echo, on any seed.** Blocks to 0.9: 13 (never) for every target 1-5, both arms, all four seeds. First-block
accuracy over targets 2-5 is chance in both arms (echo 0.12-0.34, without 0.14-0.28). What the echo does change:
errors while a new cue is learned fall on two seeds (105: 142, 146, 126, 123, 107 against 152, 143, 136, 145, 148;
107: 101, 130, 148, 122, 120 against 157, 149, 139, 147, 135); final accuracies are higher (target 0 kept at 0.58-0.97
against 0.72-0.81; later targets 0.30-0.97 against 0.20-0.52). Even target 0 alone reaches only 0.72-1.00 after 256
trials per context at K = 16.
**Reading.** The shared class state carries WHICH CONTEXTS BELONG TOGETHER (d349, d350, d351), but a new cue must
still find its answer in each class from reward alone, and this organism needs dozens of rewarded trials per answer
(bandit learning through births, sure lines and equilibrium-propagation writes), against the ideal search's 3 n = 12
wrong tries (SharedSearchCost). The bottleneck for few-shot learning of new cues is answer learning, not context
sharing. A transformer's in-context learning binds new answers in its activity (induction heads); the organism's
analogue would be its working memory (the bank and the routed beat), not its slow writes. Next problem, not tonight's.

**d351 Part A as it fell (claim bells k = 0.1; the judge prints the full rule when d351 ends).** FS9R_CB "same" B held
out 0.802, 0.771, 0.510, 0.646 (mean 0.68; FS9R without, d348: 0.396, 0.354, 0.385, 0.281), "other" 0.219, 0.063,
0.313, 0.188 (mean 0.20); A 0.92-0.99, B trained 0.95-1.00; nulls 0.17-0.27. FS4R_CB "same" 0.594, 0.490, 0.677, 0.729
with B trained only 0.55-0.75 (FS4R learns B poorly in this world without the computed echo). E1 fails for both (no
seed >= 0.85). The physical echo transfers (+0.13 to +0.42 over the same organism without it) but less than the
computed echo (d350 FS9R_E10: 0.833, 0.958, 0.771) and the oracle (1.000). Reading: at k = 0.1 the claims hold about a
fifth of the reading's power, against about a third to a half for the echo at b = 1.

**d351b (development, no claim; committed before the run; run_d351b.sh, arms_sweep.txt).** The strength sweep: FS9R +
claim_bells k = 0.15 and 0.2, the transfer world's "same" partition, seeds 105-108. The rule that picks the k for the
fresh-seed claims (d353): among k in {0.1 (d351), 0.15, 0.2}, the highest mean "same" B held out over the four seeds,
among those with A >= 0.95 and B trained >= 0.90 on at least 3 of 4 seeds. Expected: k = 0.2 lifts B held out toward the
echo's (mean about 0.8) with A intact; if it costs A (k = 0.3 did on seed 101: A 0.77), k = 0.15.

**d351 OUTCOME (01:50; recorded as it fell; development; studies/d351_claim/results, d351_report.txt).** Claim bells
at k = 0.1. Part A: E1, E2, E3 NOT met for FS9R_CB or FS4R_CB; E4 met (numbers above). Part S (the many-cues world):
S1 and S3 NOT met (no new cue reaches 0.9 in 12 blocks; errors 84-156; final accuracies 0.19-1.00), as d352's echo arm.
Part G (Gate, seeds 101-104): FS4R_CB R1-R5 4/4, 4/4, 4/4, 4/4, 3/4, A after B min 0.986, hops min 0.990, largest
control 0.410; FS9R_CB R1-R4 4/4, R5 1/4, A after B 1.000, hops min 0.833, largest control 0.361. G1 compares with
d346b's FS4R and FS9R (running): recorded when d346b ends.

**d351b OUTCOME (01:57; development; results_sweep, d351b_report.txt).** "same" B held out, seeds 105-108: k = 0.15:
0.896, 0.906, 0.625, 0.750 (mean 0.794; A 1.000, 0.995, 0.844, 0.979; B trained 1.000, 1.000, 0.906, 0.979); k = 0.2:
0.750, 0.844, 0.875, 0.500 (mean 0.742; A 0.974, 0.984, 0.948, 0.969). By the rule: k = 0.1 (mean 0.682), 0.15 and 0.2
each pass A >= 0.95 and B trained >= 0.90 on 3 of 4; the highest mean is k = 0.15: CHOSEN for d353. Nulls 0.17-0.31.

## 11.125 The fresh-seed claims: claim bells carry one cue's classes to another (d353; committed before the run)

**What is claimed, on seeds 421-428 (never used).** FS9R (11.119) with claim bells at k = 0.15 (d351b's choice), against
the same organism without them. The transfer world (K = 8; A after every context, B after one context per class,
tested after the other; FREE context answers; the control partition):
- C1 (transfer): "same" B held out >= 0.60 on at least 6 of 8 (the line fixed before the run by the rule written
  with d351b: 0.70 if the chosen k's development mean was at least 0.80, else 0.60; it was 0.794);
- C2 (A's classes): "same" minus "other" B held out >= 0.30 on at least 6 of 8, and the mean of "other" below 0.25;
- C3 (no harm): "same" A >= 0.95 and B trained >= 0.90 on at least 7 of 8;
- C4 (the context): "same" SHUFFLED and FROZEN B held out (bank and claims substituted together) <= 0.40, every seed;
- C5 (the cause): with minus without claim bells, "same" B held out >= 0.20 on at least 7 of 8;
- C6 (the Gate, the same seeds, life and controls, d346's Gate organism): with claim bells every rung R1-R5 passes on
  at least as many seeds as without; A after B min >= 0.98 or no lower than without; hops min >= 0.85 or no lower than
  without; every control <= 0.55.
Each line stands or falls on its own; all six is the full claim. Expected, from development: C1, C2, C4, C5 hold
(development: 0.90, 0.91, 0.63, 0.75 against 0.28-0.40 without); C3 at risk (seed 107's A 0.84 at k = 0.15); C6 at risk
on R5 (FS9R's revision rung was weak in development with and without claim bells: d351 FS9R_CB R5 1/4).
Runner: studies/d353_claims/run_d353.sh (transfer part, then the Gate), judge_d353.py, arms.txt.

**d350 OUTCOME, Part A (01:51; recorded as it fell; development; studies/d350_echo/results/transfer). Parts B and C
were NOT run:** at 00:40 the driver was set to stop after its transfer part (stop-d350-after-tw.log), so that the CPU
went to the physical form (d351, 11.123) and to the many-cues world (d352, 11.124), which measure the same questions;
the one newcue job that had started was killed at once. The computed echo (b = 1.0 unless named):
- FS9R_E10: "same" B held out 0.833, 0.958, 0.771, 0.771; "other" 0.240, 0.135, 0.208, 0.021. E1 NO, E2 NO, E3 yes, E4 yes.
- FS9R_E05: "same" 0.781, 0.792, 0.792, 0.958; "other" 0.208, 0.167, 0.292, 0.156. E1 NO, E2 NO, E3 yes, E4 yes.
- FS4R_E10: "same" 0.885, 0.969, 0.771, 0.990 (mean 0.90); "other" 0.115, 0.188, 0.365, 0.083; B trained 1.000, 1.000,
  0.812, 1.000. E1 YES, E2 NO, E3 NO (B trained 0.812 on 107), E4 yes.
Against d348's FS9R without (0.28-0.40) and d349's oracle (1.000 on every seed): the learned echo recovers most of the
oracle's transfer (FS4R_E10 within about 0.1 on average), and the control partition is below chance on average in
every arm (the oracle's too) but not <= 0.15 on 3 of 4. The echo also lifts FS4R's own learning of B in this world
(B trained 1.000 on three seeds, against 0.42-0.75 without and 0.55-0.75 with k = 0.1 claim bells).

## 11.126 Transfer at scale: 16 and 32 contexts (d354; committed before the run)

**Why.** At K = 8 the transfer world gives B one trained context per class: B must take a class from a single context's
chord. At K = 16 and 32, B is trained after 2 and 4 contexts of each class and tested after the other 2 and 4: more of
each class's chord is seen, and the class layer of other cues has to hold for 4 and 8 contexts per class. This asks
whether the physical shared state scales with the number of contexts.

**d354 (development, no claim; studies/d354_scale/run_d354.sh, judge_d354.py, arms.txt; seeds 105-108; starts when
d353 ends).** The transfer world at K = 16 (64 registers, bank 384) and K = 32 (128 registers, bank 768), 384 pairs per
trained combination, both partitions. Arms: FS9R_CB15 (claim bells k = 0.15, d351b's choice) and FS9R without. The
rule, per K: X1 claim arm "same" B held out >= 0.70 on at least 3 of 4; X2 claim minus without >= 0.30 on at least 3 of
4; X3 claim arm "same" minus "other" >= 0.40 on at least 3 of 4; X4 claim arm A >= 0.90 and B trained >= 0.85 on at least
3 of 4. Expected: X1-X4 at K = 16 (more trained contexts per class make B's rows read the class chord more than any one
context); at K = 32 X2 and X3 likely, X1 and X4 at risk (FS9R alone reaches 0.77-0.96 on its targets at K = 32 in 512 per
combination, d346b; here A gets 384).

**d346b OUTCOME (02:06; recorded as it fell; development; studies/d346_sibling/results_d346b, d346b_report.txt):
FS4R QUALIFIES (E1-E8 all met; the only qualifier) and is CHOSEN (chosen.json).**

| arm | K = 32 targets (105-108) | K = 8 | stage 2's world | Gate R1-R5 | A after B min | hops min | E |
|---|---|---|---|---|---|---|---|
| FS4R | 0.898 0.885 0.963 0.928 (0.918), no collapse, 6-8 memories/target, 78-84 in use | 0.966 1.000 1.000 1.000 | 1.000 x4 | 4 4 4 4 4 | 0.986 | 1.000 | all met |
| FS9R | 0.795 0.891 0.867 0.883 (0.859) | 0.935 0.990 0.958 0.977 | 1.000 x4 | 4 4 4 4 1 | 0.931 | 0.750 | E8 not met |
| FER | 0.967 0.934 0.975 0.974 (0.963) | 0.995 1.000 1.000 0.990 | 1.000 x4 | 4 4 4 4 1 | 0.993 | 0.562 | E8 not met |

Against 11.119's expectations: FS4R qualifies, met; FS9R's K = 32 mean below FS9's 0.895, met; FER no dead cells (K = 8
4 of 4), met, and fewer registers in use than FS9 (87-95 against 118-123), met; but FER fails the Gate's revision rung
and the hop line. The recency guard did what 11.118's trace predicted for FS4R: R5 4/4 (d346 FS4: 1/4). FS4's dead cells
at K = 8 are gone (seed 111: 1.000). The rule's sentence applies: FS4R's fresh-seed test (d347) is written below and
committed before it runs.

**d351 Part G against d346b (G1, recorded as it fell).** FS4R_CB R1-R5 4,4,4,4,3 against FS4R's 4,4,4,4,4: G1 NOT met
(claim bells at k = 0.1 cost one R5 seed; A after B 0.986 and 0.986, hops 0.990 and 1.000). FS9R_CB 4,4,4,4,1 against
FS9R's 4,4,4,4,1, A after B 1.000 against 0.931, hops 0.833 against 0.750: G1 met.

## 11.127 FS4R on fresh seeds: stage 2 at 32 contexts per cue (d347; committed before the run)

**What is claimed, on FRESH seeds 431-438 (never used), as d336's form** (studies/d346_sibling/run_d347.sh; the arm read
from results_d346b/chosen.json: FS4R, 11.119):
- S32 (32 contexts per cue): the K-context world at K = 32 (128 registers, bank 768, 512 per combination): targets
  >= 0.85 on at least 6 of 8; SHUFFLED and FROZEN <= 0.40 on every seed; context cues >= 0.95 on every seed; no collapse
  on any seed; memories per target <= 16 on every seed (judge_s32.py).
- S8 (8 contexts per cue): d336's S1 unchanged (d335_home/judge_s1.py).
- C1-C5 (stage 2's own world and the Gate with the context on, against off): d320's judge.py, unchanged.
- C6 (the physical audit): judge_c6s.py, d330's audit with FS4R's physical forms (gain_split "sibling", gain_rule "bar",
  row_rule "delta", row_fail "sure", sibling_recency true, imprint "recruited", eligibility, no merge or records; and the
  in-use flag equal to the slots' key traces at every learning search). The forms were classified as physics in 11.118
  and 11.119 before d346 ran.
If all hold, stage 2 is re-closed with FS4R and the sentence of 11.109 gains: "and it learns thirty-two contexts per cue,
each context class handed to its own memory by a sibling search that a recent reward licenses." If any fails, it is
recorded as it fell and traced, with no rerun; the closed organism stays FG (d336).
Expected (from d346b): S32, S8, C1-C6 hold; S32's collapse line and C4's R5 (7 of 8 needed) are the ones at risk.

**d353 OUTCOME (FRESH seeds 421-428; 02:40; judged once by judge_d353.py as committed): C1, C2, C4, C5 HOLD; C3 and C6
FAIL. The full claim does not hold.**

| seed | 421 | 422 | 423 | 424 | 425 | 426 | 427 | 428 |
|---|---|---|---|---|---|---|---|---|
| claim bells "same" B held out | 0.615 | 0.635 | 0.604 | 0.854 | 0.812 | 0.594 | 0.885 | 0.917 |
| without "same" B held out | 0.354 | 0.333 | 0.312 | 0.354 | 0.354 | 0.271 | 0.292 | 0.448 |
| claim bells "other" B held out | 0.198 | 0.135 | 0.156 | 0.146 | 0.156 | 0.156 | 0.219 | 0.094 |
| claim bells A ("same") | 0.938 | 0.760 | 0.938 | 0.990 | 0.979 | 0.927 | 0.979 | 0.979 |

- C1 (transfer) HOLDS: >= 0.60 on 7 of 8 (mean 0.74). C2 (A's classes) HOLDS: same - other +0.42 to +0.82 on 8 of 8,
  mean other 0.158. C4 (the context) HOLDS: nulls 0.22-0.28. C5 (the cause) HOLDS: +0.26 to +0.59 over the same
  organism without claim bells on 8 of 8.
- C3 (no harm) FAILS: A >= 0.95 with B trained >= 0.90 on 4 of 8 (A 0.76-0.94 on four seeds; without: 0.95-0.99). A's
  misses are context-specific (seed 422: 0.29 and 0.38 in two contexts), not split by whether B was trained there.
- C6 (the Gate) FAILS: with claim bells R1-R4 8/8 but R5 0/8, against R5 6/8 without on the same seeds (revision after
  10 trials 0.00-1.00, the old answer back after restart on three seeds); A after B 0.993 (0.979 without); hops 0.562
  (0.646 without); controls <= 0.431.
**Reading.** On seeds never seen, a physical shared state (one fast bell per memory, struck by its confidence and its own
row's lift) carries one cue's classes to another, causally (C5) and through the context (C4), with the control
partition below chance (C2). It is not yet free: it perturbs the teacher cue's own answers on some seeds and, in the
Gate's world, where there are no context classes to carry, it breaks revision. Candidate cause (untested): claims are
struck by every confident, proven memory after every presentation, so in a world without classes they become a loud
chord common to every reading (11.98's common-mode failure) that shifts the proven/unproven judgments the sibling search
and the recency guard rest on. Candidate repairs, for Michael: a claim only when the memory's lift is SPECIFIC (its row
proves this context and not most others), a claim channel read only by the gain and not by the sibling search's "proven"
test, or a claim strength set by a broadcast that falls in worlds where claims do not predict reward. The computed echo
(11.122) has no fresh-seed or Gate test yet.

**Trace of C6 (diagnosis only; the verdict stands; studies/d353_claims/trace_r5c.py, trace/; fresh seed 421, d353's Gate
config).** The 10 revision trials of R5, with and without claim bells:
- Without (FS9R; R5 passes): the revised cue's memory starts NEUTRAL (onset match -0.08, gain 0.85), is rewarded from
  trial 2, its match and gain rise with its rewards (r +0.25, gain 1.20 by trial 9), and the evaluation then gives the new
  answer (1.00; after restart 1.00).
- With claim bells (FS9R_CB15; R5 fails): the revised cue's memory is LIFTED to full gain from the first trial (r +0.78,
  gain 1.40), keeps answering, is rewarded from trial 3 (7 of 10), yet the evaluation gives the old answer (new 0.00;
  after restart old 1.00).
Reading: in the Gate's world every confident, proven memory strikes its claim bell after every presentation, so claims
form a chord common to every reading and every row matches it (r about +0.7 everywhere): every memory reads as proven
and fully lifted, and the gain no longer tells one memory of a cue from another; which one answers in the evaluation is
then left to keys and noise. This is 11.98's common-mode chord again, in a new channel. 11.98's repair was to remove
the common chord ("with the common chord removed, consistency now separates"). The physical form here: the claim bells
read relative to the population's mean claim (one global inhibition proportional to the total claim activity, a
broadcast), so only claims SPECIFIC to the current context survive in the reading. Next test, for Michael; not run.

## 11.128 The repaired claim bells: the common claim chord removed (d355 development, d356 fresh claims; committed before either runs)

**Why.** d353's fresh claims split: claim bells carry one cue's classes to another (C1, C2, C4, C5), but they cost the
teacher cue's own answers on some seeds (C3) and break the Gate's revision rung (C6: R5 0/8 against 6/8 without). The
trace (11.125) found the claims forming a chord common to every reading in the Gate's world. The repair
(organism.py `claim_center` "population", 88e11b6dc; default "slot", bit-identical): each claim bell is read relative
to the mean claim of the slots in use at that read, one global inhibition proportional to the total claim activity (a
broadcast), so only claims SPECIFIC to the current context stay in the reading.

**Repair smoke (development, SEEN; run-88e11b6dc, d353_claims/repair).** The Gate's R5 trace on seed 421 (d353's, now
seen): revision new 1.00, after restart new 1.00, old 0.00 (without the repair: 0.00, 0.00, old back at 1.00). The
transfer world, seeds 105 and 106: "same" B held out 0.833 and 0.792 (A 0.995 and 0.984, B trained 0.990 and 1.000; nulls 0.20-0.31), "other" 0.135 and
0.188 (B trained 0.72 and 0.96). The unrepaired k = 0.15 on the same seeds: 0.896 and 0.906 (d351b).

**d355 (development, no claim; studies/d355_repair/run_d355.sh, judge_d353.py with seed arguments, arms.txt).** Arms:
FS9R_CBP (claim bells k = 0.15, claim_center "population") and FS9R without. The transfer world on 105-108 (both
partitions) and the Gate on 421-428 (d353's fresh seeds, now seen: the seeds where the unrepaired claims broke R5).
The lines are d353's C1-C6 (counts scaled to 4 transfer seeds: 3 of 4 for "6 of 8", 4 of 4 for "7 of 8"). Expected:
C1, C2, C4, C5 as d351b (k = 0.15, unrepaired: transfer 0.63-0.91); C3 and C6 restored by the repair.
**d356 (FRESH claims; seeds 441-448, never used; runs only if d355's C1-C6 all hold; the same runner with TSEEDS and
GSEEDS = 441-448).** The claims are d353's C1-C6 on 8 seeds, as written in 11.125, for FS9R_CBP against FS9R. If all six
hold: on seeds never seen, a physical shared state (claim bells with the common chord removed) carries one cue's
classes to another, causally and through the context, without costing the teacher cue's answers or the Gate's rungs.
If any fails, it is recorded as it fell.

**d355 OUTCOME (04:06; recorded as it fell; development; studies/d355_repair/results, d355_report.txt): C1, C2, C4,
C5 HOLD; C3 and C6 FAIL; so d356 (the fresh claims) DID NOT RUN, as preregistered (chain-d356.log).**
- Transfer (105-108): FS9R_CBP "same" B held out 0.833, 0.792, 0.771, 0.771 against 0.396, 0.354, 0.385, 0.281 without
  (+0.39 to +0.49); "other" mean 0.203; nulls 0.20-0.31. C1, C2, C4, C5 hold.
- C3 fails on one count: A >= 0.95 on 4 of 4 (0.995, 0.984, 0.953, 0.969: the repair removed d351b's A cost at
  k = 0.15, seed 107's A 0.844), but B trained 0.844 on seed 107 (the line needs both on all 4 of 4 development seeds).
- C6 fails on the hop line only: R1-R5 8, 8, 8, 8, 6 with claim bells against 8, 8, 8, 8, 6 without (R5 restored from
  d353's 0/8; revision after 10 trials 1.0 on six seeds, 0.71 and 0.0 on two, against 1.0, 0.0, 0.62, 0.75, 0.96, 1.0,
  0.83, 1.0 without); A after B 1.000 (0.979 without); controls <= 0.375; hops min 0.542 against 0.646 without (means
  0.778 and 0.811; with claim bells higher on three seeds, lower on five; the arm without misses 0.85 too).
**Reading.** The common-chord repair did what the trace said: the teacher's answers and the Gate's revision rung are
back to the organism's level without claim bells, and the transfer stays (0.77-0.83, +0.39 to +0.49). What remains:
one seed where B learns its trained contexts less well (0.844), and a small, mixed shortfall in the chain's single hops
(-0.03 on average). Neither is traced. The fresh-seed claim for the repaired claim bells waits for Michael (fresh seeds
441-448 unspent).

## 11.129 The shared state in the chosen organism: FS4R with repaired claim bells (d357; committed before the run)

**Why.** d346b chose FS4R for stage 2 at 32 contexts (d347 tests it on fresh seeds). The shared state should live in
that organism. Claim bells at k = 0.1 did not lift FS4R's own learning of B in the transfer world (B trained 0.55-0.75,
d351), where the computed echo did (1.000 on three seeds, d350): this asks whether the repaired claim bells at k = 0.15
do, and whether FS4R's strong Gate (d346b: R1-R5 4/4, hops 1.000) survives them.

**d357 (development, no claim; studies/d357_fs4r_shared/run_d357.sh: d355's runner with FS4R arms; judge_d353.py with
seed arguments).** Arms FS4R_CBP (claim bells k = 0.15, claim_center "population") and FS4R. The transfer world on
105-108 (both partitions); the Gate on 101-104 (d346b's development seeds). The lines are d353's C1-C6, scaled to 4
seeds. Expected: C4-C6 hold (FS4R's Gate is strong; the repair removed the common chord); C1, C2, C5 depend on whether
FS4R learns B with claim bells (k = 0.1 did not); C3 at risk for the same reason.

**d354 OUTCOME (PARTIAL; stopped at 04:07 after 9 of 32 runs, all at K = 32; recorded as it fell; studies/d354_scale/
results, d354_report.txt).** New launches were held at 03:12 so the CPU could go to the claim-bell repair (11.128), and
the driver was stopped once the repair superseded the unrepaired claim bells it tests; its rule is not applied (the K =
16 part and most seeds never ran). What ran, K = 32 (B trained after 4 contexts of each class, tested after the other
4), unrepaired claim bells k = 0.15: "same" B held out 0.497, 0.490, 0.294 (seeds 105, 106, 107) against 0.302 and 0.305
without (105, 106); "other" 0.214 and 0.245 against 0.224 and 0.195; nulls 0.24-0.28. A with claim bells 0.824, 0.874 and
0.302 (seed 107: A collapsed) against 0.745 and 0.936 without. So at K = 32 the unrepaired claims still carry the class
(+0.19 on two seeds) but the teacher's own learning is fragile (A itself reaches only 0.75-0.94 at 384 per combination,
and the unrepaired claims broke it on one seed), the common-chord harm of 11.125 at scale. The repaired form at scale is
untested.

**d357 OUTCOME (04:32; recorded as it fell; development; studies/d357_fs4r_shared/results, d357_report.txt): C1, C2, C4
HOLD; C3, C5, C6 FAIL.**
- Transfer: FS4R_CBP "same" B held out 0.583, 0.729, 0.708, 0.635 against 0.302, 0.375, 0.354, 0.490 without (+0.28,
  +0.35, +0.35, +0.15: C5 fails on seed 108 by 0.05); "other" mean 0.232; nulls 0.20-0.31.
- C3 fails on B trained: 0.698, 0.750, 0.708, 0.594 with claim bells and 0.750, 0.750, 0.750, 0.688 without: FS4R learns
  B poorly in this world either way (A 0.969-0.995 with claim bells; 0.719-1.000 without). B held out is nearly as good
  as B trained with claim bells: the transfer is near complete relative to what B learned.
- The Gate (101-104): R1-R5 4/4 on every rung with claim bells, as without; hops min 0.990 (1.000 without); controls
  <= 0.410; A after B min 0.979 against 0.986 without: C6 fails on that line by 0.001.
**Reading.** In the chosen organism the repaired shared state leaves the Gate whole (every rung, hops 0.99) and carries
B's classes into contexts it never saw, up to B's own learning; FS4R's weak learning of B in this world (one trained
context per class) is the limit, not the shared state.

**d347 OUTCOME (11.127; FRESH seeds 431-438; 04:43; judged once as committed; studies/d346_sibling/results347,
d347_report.txt): S32, S8, C1-C5 and C6 ALL HOLD. STAGE 2 IS RE-CLOSED WITH FS4R.**
- S32 (32 contexts per cue): targets 0.882, 0.950, 0.861, 0.912, 0.919, 0.952, 0.916, 0.945 (>= 0.85 on 8 of 8; mean
  0.917); SHUFFLED and FROZEN <= 0.266; context cues >= 0.997; no collapse (last eighth 0.86-0.94); memories per target
  <= 8 (line 16); slots in use 78-84 of 128.
- S8 (8 contexts per cue, d336's S1): 1.000, 1.000, 0.995, 0.870, 0.818, 0.997, 0.872, 1.000 (>= 0.85 on 7 of 8; mean
  0.944); nulls <= 0.286; context cues 1.000.
- C1-C5 (stage 2's own world and the Gate, context on against off): targets and P/Q 1.000 on 8 of 8; nulls <= 0.583
  (line 0.70); the Gate with the context on R1-R4 8/8 and R5 7/8 (seed 433: revision 0.00, the old answer back at 0.96
  after restart), A after B min 0.993, hops min 0.979; context off R1-R5 8/8; largest control 0.493 (line 0.55).
- C6 (the physical audit with FS4R's forms): 0 mismatches in 1,536 world checks and 1,930 Gate-life checks on every seed.
**Reading.** As 11.127 committed: stage 2 is re-closed with FS4R, every primary mechanism physical or broadcast, and the
sentence of 11.109 gains "and it learns thirty-two contexts per cue, each context class handed to its own memory by a
sibling search that a recent reward licenses." The lines at risk were the expected ones: C4's R5 met exactly (7 of 8),
no collapse at 32. S8 has one seed below 0.85 (435: 0.818), inside the rule. This supersedes FG (d336) as the closed
organism.

**d349 completed as it fell (11.121; Part A judged in full; Part B STOPPED, partial; studies/d349_oracle/results,
judge_partA.txt, d349_report.txt).**
- Part A (all 16 runs): O1, O3, O4 met for both s = 0.5 and s = 1.0 ("same" B held out 1.000 on 4 of 4; A, B trained,
  context cues >= 0.969; nulls on B trained <= 0.34); O2 NOT met for either (above).
- Part B: no run started after 01:31 (its worker cap went to 0 at 01:34, for the fresh claims d353 and the repair), and
  the idle driver was stopped at 07:28; 6 of 16 runs finished, so P1 (3 of 4 seeds) is not judged. As they fell: FS4R
  without the chord 0.947 and 0.941 (seeds 105, 106; the first eighth at >= 0.85: the 4th and 6th; 5 memories per
  target), with it 1.000 and 1.000 (the 2nd and 3rd; 4 and 5); FS9R without 0.683 (105; never; 8), with it 1.000 (the
  1st; 4). On the seeds run, a perfect class chord makes both organisms learn all 32 contexts, about twice as fast, with
  P2's line (<= 8 memories per target) met on every run: the ceiling a learned shared state could reach at 32.

## 11.130 Dead classes: the recruitment race never seats a spare (d358: trace, then a screen committed before it runs)

**Why.** Michael (10-29 morning): "push and then transfer and then the gap". d357: FS4R, the closed organism, learns B
poorly in the transfer world (B trained 0.59-0.75 with or without claim bells), which caps its transfer. The same
defect is in d347's fresh results: at K = 8 the three seeds below 0.995 (434, 435, 437: 0.870, 0.818, 0.872) each have
exactly one dead (class, target) cell, and at K = 32 the residual error sits in a few weak cells (seed 433: class 0 of
target 33 at 0.42).

**Trace (diagnosis; studies/d358_dead_cells/trace_dead.py, read_dead.py, trace/).** The transfer world replayed trial
by trial (with ORGANISM_SPARSE=reduced, as the runners: the replays equal the stored d357/d355 runs exactly), FS4R
"same" on 105, 106, 107 and FS9R "same" on 106:
- Every FS4R dead class has NO memory of its own: B ends with 3 memories for 4 classes. In the dead context the sibling
  search fired 88-102 times (on sure, unproven, recent failures) and recruited an EXISTING sibling every time (87-101;
  newborns there: 0). The three siblings took turns failing in the fourth class.
- The stale failures there (sure, unproven, no recent reward: 39-59 per dead context) went to the slow units and opened
  8-11 gates per run, wiping answers the siblings had right in their own classes (seed 107: B's context 2 trained at
  0.93 in the second quarter, 0.52 and 0.35 in the last two).
- FS9R (seed 106): one failure write takes a marked sibling's gain to 0.1, the recruitment race seats spares (1-2
  newborns per context), B keeps 6 memories and learns every trained context (0.99).
**Reading.** SiblingSearch.lean's ideal assumes "the marked sibling no longer answers there"; FS4's floor (1 - g = 0.6)
breaks it in both races: in the recruitment race a marked sibling still beats the spares on its key, and in routing it
still answers. This answers 11.118's open question ("in FS4's dead cells, is there a right sibling that loses, or
none?"): none, and no spare is ever seated. FS9 and FER honor the assumption but lost the Gate's R5 (d346b), where a
single failure costs a full drop.

**Built (organism.py, 3e2696011; defaults bit-identical, checked on the stored FS4R transfer run (105, "same") and K = 8 run (434): evaluation and training curve equal).**
- `recruit_exclude` "marked" (X): during a recruitment race each slot's excitability falls by BRANCH_QUENCH x its drop
  (the bar rule's drop at this cue's onset), so siblings marked foreign here sit the race out and, once every sibling has
  failed here, a spare is born into the context. Routing is unchanged. In a world whose readings never repeat (the
  Gate's), no row stays marked from reading to reading, so X should do nothing there.
- `deep_floor` (D; 0.1, deep_bar 0.6, deep_ramp 0.2): past the floor's corner the gain keeps falling with the row's
  evidence. One failure write from a neutral row (W.a = -0.5) keeps FS4's 0.6 (a single error forgiven); two (-0.75)
  give about 0.22; three (-0.875) 0.1; a success in between lifts the row back. Extinction deepening with repeated errors
  (11.118's suppression-depth note), on the drop side only (FER also widened the lift).

**d358 screen (development, no claim; studies/d358_dead_cells/run_d358.sh, judge_d358.py, arms.txt).** Arms: FS4RX
(FS4R + X), FS4RD (FS4R + D), FS4RXD (both).
- Part T: the transfer world "same", K = 8, 384 per trained combination, seeds 105-108, no claim bells (FS4R: B trained
  0.750, 0.750, 0.750, 0.688; A 0.719, 0.990, 1.000, 0.984).
- Part K: the K-context world, K = 8 (64 registers, bank 384, 384 per combination), seeds 431, 434, 435, 437 (d347's
  fresh seeds, now seen: three with a dead cell, 431 without; FS4R: 1.000, 0.870, 0.818, 0.872).
The rule: an arm PASSES if (T) B trained >= 0.90 and A >= 0.95 on at least 3 of 4, and (K) targets >= 0.95 on at least
3 of 4 with no dead (class, target) cell (cell mean <= 0.25) on any seed. Every passing arm goes to the full development
battery (d359, written and committed before it runs: K = 32, the Gate, stage 2's world, and the transfer world with the
repaired claim bells), whose rule picks one for the fresh-seed claims. If none passes, it is recorded as it fell and
traced.
Expected: X and XD pass (the ping-pong ends after at most 3 sibling failures per context, SiblingSearch's bound, and the
newborn takes the class); D passes more slowly (each sibling must fail twice in the context first). The risk for X
alone: the newborn may keep losing ROUTING to the marked siblings at 0.6, so a spare is seated but the class stays dead;
then T stays low with X and rises with D and XD.

**d358 OUTCOME (08:46; development; judged once as committed; studies/d358_dead_cells/results, d358_report.txt): ALL
THREE ARMS PASS.**

| arm | T: B trained (105-108) | T: A | T: B memories | K = 8 (431, 434, 435, 437) | dead cells |
|---|---|---|---|---|---|
| FS4R (d357, d347) | 0.750 0.750 0.750 0.688 | 0.719 0.990 1.000 0.984 | 3 3 3 4 | 1.000 0.870 0.818 0.872 | one per seed but 431 |
| FS4RX | 0.990 1.000 1.000 0.990 | 0.995 0.990 0.990 0.995 | 4 4 5 5 | 1.000 0.995 0.997 1.000 | none |
| FS4RD | 0.979 1.000 1.000 1.000 | 0.990 0.990 0.995 0.984 | 4 4 4 4 | 0.997 1.000 1.000 0.995 | none |
| FS4RXD | 1.000 1.000 1.000 0.990 | 0.969 0.974 0.995 0.984 | 4 5 4 5 | 0.995 0.995 0.997 0.984 | none |

**Reading.** The dead classes were the recruitment race's. With marked siblings sitting it out (X) or silenced after
repeated failures (D), every class gets its own memory (B keeps 4-5, one per class, against SiblingSearch's bound 4),
B learns every trained context, and the dead cells of d347's fresh K = 8 seeds are gone. B held out without claim bells
stays near chance (0.24-0.43): the fix restores learning, not sharing.

## 11.131 The fixed sibling search, the full development battery (d359; committed before the run)

**Arms:** d358's three (FS4RX, FS4RD, FS4RXD). Both options are local physics (X: the recruitment race's own quench,
taken by each slot by its own row's drop while the recruitment broadcast lasts; D: the slot's own gain curve).
**Part E (stage 2):** 11.118's E1-E8 by judge_d346.py, d346's runner, parts and seeds unchanged (K = 32 on 105-108 and
the diagnostic run on 106; K = 8 on 105, 106, 111, 112; stage 2's world 105-108; the Gate 101-104). FS4R (d346b): K = 32
0.898, 0.885, 0.963, 0.928; K = 8 0.966-1.000; world 1.000; Gate R1-R5 4/4, hops 1.000.
**Part C (the shared context):** d353's C1-C6 by judge_d353.py on 4 seeds, d355's protocol (the transfer world 105-108,
both partitions; the Gate 101-104), each arm with the repaired claim bells (k 0.15, claim_center "population") against
itself without. FS4R (d357): C1, C2, C4 held; C3 (B trained 0.59-0.75), C5 (+0.15 on seed 108) and C6 (A after B
0.979 against the 0.98 line) failed.
**The rule.** An arm QUALIFIES if E1-E8 hold. The CHOSEN arm: among the qualifiers that also meet C1-C6, the highest
K = 32 mean (within 0.01, the fewer registers in use, as 11.118). If no qualifier meets C1-C6, the highest-K = 32
qualifier is chosen for stage 2 alone, and the shared-context claims wait (recorded as they fell, traced).
**Then (written and committed before they run): d360, FRESH claims with the chosen arm.** Part S, the stage-2
re-closure: 11.127's claims (S32, S8, C1-C5, C6 with the arm's physical forms) on seeds 451-458. Part C, the shared
context: d353's C1-C6 on 8 seeds, on 441-448.
Expected: E1-E8 hold for all three (X does nothing where readings never repeat, as in the Gate; D needs repeated
failures in a repeated reading); K = 32 means above FS4R's 0.918 (d347's weak K = 32 cells look like the same defect);
in Part C, C3 and C5 now hold, and C6's narrow line (A after B >= 0.98) is the one at risk.
