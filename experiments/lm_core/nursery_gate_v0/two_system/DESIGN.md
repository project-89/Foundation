# Organism v0.7: the two-system organism (design; dev only, nothing registered)

**Inputs:** `INTENT.md` (Michael's goal), `PRIOR_ART.md` (design-stage sweep), `DEEP_READ.md` (primary sources read in
full). Every component below is either ported from those sources (cited) or marked NEW.

## The one idea that reconciles the canon with the goal

The canon measured that rehearsal into a shared store erases both old and new content
(`TWO_VARIABLE_SUBSTRATE` §5 Q3, REHEARSAL_LOAD_BEARING=NO), and that segregation alone matches segregation plus
rehearsal (`CONTINUAL_LOOP` §Q3). `DEEP_READ.md` gives the mechanism: per-item content summed into one shared linear
map collides whenever two items share a cue. `RetentionPlasticity.lean` says the same formally.

Our slow store is not asked to hold per-item content. It is asked to hold structure: one law that all items obey.
Consistent items reinforce the same entries instead of colliding. The dev pilot showed that inconsistent residue (for
G2, minus the held-out complement) is exactly what destroys generalization, and that heterosynaptic pruning removes
it (`../w1/artifacts/dev_w1/README.md` §4-5).

The design rule is therefore:

- **per-item content lives only in the segregated FAST store;**
- **the shared SLOW store receives only what survives a consistency filter**, which is interleaved replay followed by
  pruning.

## Components

### 1. FAST: segregated registers

Ported from v0.5 `SegregatedEP` and W1 `RewardSegEP`: 16 bistable registers with winner-take-all by inhibition, CRM
running-mean keys, and universal-vigilance search.

- **Writes use the W1 reward rule:**
  - on success, a symmetric EP contrast toward the taken action on the resonant register's bonds only;
  - on failure, multiplicative depression of that register's output bonds;
  - the write gate follows `ContinualAssociationControls` (`matched_success_no_permission`, `mismatch_opens`): success
    closes a committed register, and a mismatch reopens it.
- **Reads are gated:** a register is read only when it wins and its key matches (the GATED read mode of
  `TWO_VARIABLE`).
- **Vigilance is raised** from 0.5 so that factor cues sharing one half (key cosine about 0.5) do not merge. This was
  a W1 dev finding; the value is set on dev seeds.

### 2. ARCHIVE: a record of the organism's own experienced successes (NEW on this substrate)

Shape ported from Flash (`FlashEntry` = key + payload + value; bounded store with stable indices).

- **Entry:** the observed noisy, masked cue exactly as presented (the key is the literal stored cue, never a derived
  phase fingerprint, which failed three times: FLASH_ROUTING, DG_KEY_ENCODER, the flash.rs diagnostic); the action the
  organism took; the register it came through; and the episode index.
- **Write selection:** every rewarded episode (the world's consequence of the organism's own action, so no truth
  channel; LMHYP-0012). FIFO at capacity N_arch.
- **Invalidation:** when a mismatch reopens register w, the archive drops every entry written through w. This is the
  reconsolidation boundary. Revision then replaces the old successes with new ones, so replay cannot resurrect the old
  rule.
- **Never read at action time.** It is replay material only. A harness assertion checks this: deleting the archive
  before an evaluation leaves every answer byte-identical (the canon's "archive disconnected" control, by
  construction).
- **Its bytes count** toward the organism's memory budget for the equal-storage KV comparison.

### 3. SLOW: the triadic binding organ T, trained only in sleep

The organ is v0.6's (`../w1/organism_w1.py`): EP via triple moments, heterosynaptic pruning.

- **It learns ONLY from replay.** It has no online writes, so everything it knows was consolidated. The no-replay
  control therefore leaves T at exactly zero, a clean ablation.
- **Zero at birth** (the LT-181 §6.8 lesson: the slow store holds only validated content).

### 4. CONSOLIDATION: sleep (NEW; no consolidation code exists anywhere in the program; Flash M9 SLEEP is open)

After each "day" (one block of 16 episodes per cue), the organism sleeps.

- **Replay:** S_replay episodes sampled uniformly from the whole archive, so A's successes are replayed while B is
  learned; the replay is interleaved.
  - Each replay clamps the stored cue on P and applies T's EP triple-moment contrast toward the stored action's code.
  - The registers are held: no fast writes in sleep.
  - Then comes one heterosynaptic pruning pass over T.
- **Cold-commit legality** (shape from `ThermalEpochCapitalLegality.ColdReconsolidationReceipt`):
  - The protected measure is the slow system's accuracy on a fixed held sample of the archive.
  - It is evaluated with registers quenched and deterministic eval noise, before and after.
  - The sleep update is ACCEPTED if the measure does not decrease. Otherwise T is RESTORED exactly (snapshot
    rollback; the `.restored` branch).
  - The harness logs every accept or restore.
- **Protection:** the registers are frozen during sleep and T is separate from the register bonds, so sleep cannot
  erode fast content. This is the Mechanism A′ lesson, applied by construction.

### 5. READ: familiarity arbitration

Ported from the untrained cosine rule of `CONTEXT_INFERENCE`; a learned selector did not beat it there, so none is
trained here. This is the engagement gate F1 of `GATED_REGISTER_IMPACT`.

- **Familiar:** the settled winner is a carved register whose key cosine with the cue is ≥ θ_fam. The organism
  answers with registers and T both driving the output.
- **Novel:** otherwise the organism re-settles with every register quenched, and T answers alone.
- **θ_fam is set on dev seeds.**

### 6. GATING: every write is gated by surprise or its complement

| Where | Gate | Canon source |
|---|---|---|
| FAST, success | writes only while the register is uncommitted (not yet reliable) | `matched_success_no_permission` |
| FAST, failure | mismatch opens: depress, uncommit, invalidate archive | `mismatch_opens` |
| SLOW | writes only in sleep, only from archived successes, only if the cold commit accepts | ThermalEpoch shape |

- Every scalar gates a symmetric contrast or a bond-symmetric rescaling (`NullBroadcast.lean`).
- No gate is a magnitude threshold (the LT-181 apr30 lesson).

## Arms (for the eventual registration; dev first)

| Arm | What it tests |
|---|---|
| **v07-two-system** (candidate: native, shuffled, frozen) | the full design |
| v07-no-replay | sleep off; T stays 0 (the fast-only organism). LM-ARCHIVE-REPLAY's no-replay arm |
| v07-random-replay | sleep replays archived cues with UNIFORMLY RANDOM actions (content-shuffled replay): isolates that replaying the organism's own successes matters, not replay activity. LM-ARCHIVE-REPLAY's random-replay arm |
| v07-no-arbitration | both pathways always read: isolates the familiarity gate |
| v06-organ | the W1 candidate, as reference |
| kv-equal-bytes | at the candidate's total bytes (registers + T + archive, strict count) |
| reservoir | digital reference |

The world, suites and criteria are W1's (`../w1/`), unchanged: R2, R4, R5, R6, the ladder, GEN_G1, GEN_G2, and G2
against digital. Controls must fail as specified.

## Predictions (to be frozen in the prereg after dev)

- **R4 improves over v06-organ.** Segregated registers keep A; T consolidated by interleaved replay keeps A's
  structure.
- **R5 improves.** Mismatch reopens only the changed cue's register, and archive invalidation prevents resurrection.
- **G2 held-out rises above chance.** T is now trained on every success the fast system discovers, interleaved and
  pruned. This is exactly the condition under which the organ learned the addition law in dev (supervised isolation:
  noise-free decode 1.0).
- **Controls:**
  - no-replay should match the fast-only organism: good R4, no generalization (G1 and G2 near lookup levels);
  - random-replay should fail G2.
- **Open risks:**
  - register conflation on factor cues (vigilance);
  - θ_fam at held-out cues sharing a half;
  - the ladder above 16 cues (T cannot hold per-item content, by the canon itself);
  - R6 remains out of reach (no recurrence organ).

## Hypothesis links for the registration

- **LMHYP-0012** (archive consolidation without truth leakage): primary.
- **LMHYP-0009** (R4) and **LMHYP-0010** (R5): secondary.
- Claim frontier: `program/claims/LM-ARCHIVE-REPLAY.json` (this design is its `next_obligation`).

## Dev log (dev seeds 101 and 102 only; seed 103 only for the harness crash smoke; `artifacts/dev/`)

1. **Pilot 1** (`pilot1_seeds101_102`, full budget, v0.5 vigilance search at 0.7).
   - The two-system arm learned A (0.62–0.78) and kept it (A after B 0.62–0.77), but never learned B (0.19–0.25).
     G2 held-out was below chance (0.06–0.14).
   - Its fast system alone (no-replay) barely learned A (0.37–0.49).
2. **Probe 1** (instrumented bandit, seed 101): the fast system was broken.
   - The vigilance search carved all 16 registers for 6 A cues; 80% of A episodes and 100% of B episodes were
     blocked (no accepting register).
   - Blocked episodes never reached the archive, so B was never archived or consolidated.
   - The organ alone, from 31 archived A successes, took A from 0.25 to 0.79.
3. **Probe 2** (key-match distributions, seeds 101-102): why the search failed.
   - A noisy presentation matches its own CRM key at median 0.69, 5th percentile 0.56-0.58. Vigilance 0.7 therefore
     rejected half of each cue's own presentations.
   - Other random cues: 95th percentile 0.43. Factor combinations sharing a half: median 0.36, 95th percentile 0.55.
   - **Change:** nearest-key addressing (the canon's untrained cosine argmax) with theta_new = 0.5; archive every
     surprising success, including blocked ones; recycle the least-recently-used uncommitted register when all are
     carved.
4. **Probe 3** (bandit, seed 101, after the change): the fast system works.
   - Fast system alone: A 0.98, B 0.79, A after B 0.94, blocked 0.
   - The full organism was worse (A after B 0.76, B 0.67), for two reasons:
     - the organ's proposals for novel random cues were confidently wrong (negative transfer);
     - the cold commit protected only the oldest 32 entries (all A), so it rejected every B sleep.
5. **Probe 4** (organ decode confidence, seeds 101-102): confidence separates known from unknown random cues.
   - Trained A cues: median 0.96, 10th percentile 0.83-0.88. Novel B cues: median 0.72-0.74.
   - On G2 the consolidated organ anti-generalized (held-out 0.08-0.14), more confident when wrong.
   - **Changes:**
     - confidence-gated proposals (tau_conf 0.85: the organ proposes a novel action only when confident, otherwise the
       organism explores);
     - cold commit on the whole archive (up to 128 entries);
     - replay balanced over the organism's own register addresses (uneven per-cue archive counts break the
       complement cancellation that pruning relies on).
6. **Probe 5** (same probes after the changes).
   - Bandit, seed 101: every sleep accepted; A 0.96, B 0.67, A after B 0.86. The organ can only cost on random cues.
   - G2 held-out: 0.17 / 0.26, no longer below chance but not generalizing.
   - Probe 6 sweeps replay volume and organ rate on G2.
7. **Probe 6** (G2 sweep, seeds 101-102): replay volume and organ rate.
   - G2 held-out: 0.22-0.27 at 96 replays per sleep (rate 0.004); 0.26-0.35 at 288 replays per sleep (either rate).
   - The organ learns the training combinations through replay (0.79-0.90), but held-out stays near chance, far
     below its supervised isolation result (0.56).
   - Consolidation from the organism's own experience does not yet recover the rule.
   - **Setting fixed for pilot 2:** 288 replays per sleep, rate 0.004.
