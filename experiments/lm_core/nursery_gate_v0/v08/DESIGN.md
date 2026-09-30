# Organism v0.8: design (dev; frozen only in the preregistration)

Prior art: `PRIOR_ART.md`, a four-modality sweep.

## 1. Addressing (probes A1-A3)

**A1: cue-level separability** (`probe_a1_addressing.py`, dev seeds 101-108).
- Keys here are proxies: the clean cue direction that the CRM key converges to.
- **Protected-innovation (orthogonalized) keys are rejected on this substrate.** There are 12-24 cues in a
  16-dimensional cue space, so orthogonalizing against earlier keys strips most of each key's signal.
  - Self-match falls from 0.73 to 0.58 (12 cues) and to 0.34 (24 cues).
  - The best-matching key is wrong 18% and 57% of the time, against 0.15% and 0.31% for plain keys.
  - The Lean caveat ("zero when the cue is already in the protected span") binds here.
  - This overrides PRIOR_ART §7's primary addressing candidate.

**A2: the novelty decision that failed in v0.7** (`probe_a2_novelty.py`).
- For a cue that is not yet carved, the best match to an existing key has a mean of 0.42 and p95 of 0.56-0.58.
- At θ_new = 0.5 a novel cue is therefore read as familiar in 15% (12 cues) to 29% (24 cues) of presentations. This
  is v0.7's failure, and it occurs on dev seeds too.
- For familiar cues with one presentation, self-match p05 is 0.64.
- With one presentation, total error is lowest at θ ≈ 0.60 (about 3.4%).
- Pooling two presentations would allow θ = 0.70 (about 0.25% total), but a training episode sees one presentation.

**Mechanism** (`learners_v08.TwoSystemV08`):
- **θ_new = 0.60.**
- **RECONSOLIDATION GATE.** A committed register is reopened only if the failing presentation matched it at
  ≥ θ_protect = 0.70. A failure on an ambiguous match writes nothing.
  - This is the Lean rule that a collision must not be written.
  - It is not a post-hoc repair of the address.
  - Genuine revisions pass: a cue's own presentations exceed 0.70 about 2/3 of the time.
- **Instrumentation** records the true carving cue of each register for misroute counting. It is never used for
  decisions.

**A3: the real organism** (`probe_a3_bandit.py`). The W1 bandit suite on 8 dev seeds, no-replay, in four arms:

| Arm | θ_new | θ_protect |
|---|---|---|
| v07 | 0.50 | none |
| th060 | 0.60 | none |
| protect | 0.50 | 0.70 |
| v08addr | 0.60 | 0.70 |

Its first launch encoded "no gate" as θ_protect = 9.99, which blocks every reconsolidation. The run was stopped and
its log kept as `probe_a3_bandit_BUGGED_noGateEncoding.log`. The fix: no gate means θ_protect = −1.

**A3 results** (8 dev seeds, no-replay, bandit; reproduction check exact: the v07 arm on seeds 101/102 gives A = 0.958 and 0.861, identical to pilot 2).

| Arm | A | A after B | B | Revision | Misroutes / familiar presentations |
|---|---|---|---|---|---|
| v07 | 0.760 | 0.628 | 0.547 | 0.474 | 200/9006 |
| th060 | 0.522 | 0.504 | 0.441 | 0.292 | 98/7186 |
| protect | 0.759 | **0.703** | 0.548 | 0.318 | 121/8976 |
| v08addr | 0.528 | 0.507 | 0.392 | 0.156 | 59/6708 |

- **Raising θ_new to 0.60 BACKFIRES on the real organism.** Familiar cues read as novel, all 16 registers get
  carved, and uncommitted ones are recycled hundreds of times (187 on one seed), so nothing consolidates.
- **The reconsolidation gate helps.** Retention rises by 0.075 and misroutes fall by 40% at unchanged A. It costs some
  revision.
- **Dev seeds are fragile too.** v07 scores A = 0.34 on seed 106.

**A4: the real CRM keys are not selective** (`probe_a4_calibrate.py`, v07 settings).
- A cue with its own register matches it at mean 0.677 (p05 0.541).
- A cue without its own register has a best match to another register of mean 0.530 (p95 0.737).
- These overlap too much for any threshold: at θ = 0.5, false-familiar is 64%.
- Cause: v0.7 addresses against the register's physical P→H coupling rows. Those are a CRM running mean of settled
  hidden-sensory correlations, which respond broadly.
- So the clean-cue proxy of A1/A2 overstated key selectivity, and PRIOR_ART §6 item 2 applies: keep literal-cue keys.

**v0.8 addressing, revised.** A per-register LITERAL PROTOTYPE for the address decision: the running mean of the masked
observed-cue phasors the register has answered successfully. It converges to the clean cue direction, whose
separability probe A2 measured. The physical couplings are unchanged. Prototype bytes count toward the equal-storage
budget. This is tested in probe A5.

**A5: literal prototype keys in the real organism** (`probe_a5_proto.py`; prototype set at carve, updated on
rewarded answers). All arms are WORSE than v0.7's coupling keys.

| Arm | A | A after B | Recycled |
|---|---|---|---|
| p050g (0.50, gate) | 0.640 | 0.609 | 335 |
| p055g (0.55, gate) | 0.524 | 0.477 | 875 |
| p060g (0.60, gate) | 0.491 | 0.435 | 2166 |
| p055 (0.55, no gate) | 0.492 | 0.410 | 615 |

**A6: why** (`probe_a6_proto_n.py`, cue level). A prototype built from n noisy masked presentations matches a new
presentation of its own cue with p05 of 0.37 (n = 1), 0.46 (n = 2), 0.54 (n = 4), 0.58 (n = 8) and 0.61 (n = 16). The
best match among the ~11 other cues has p95 ≈ 0.56 (A2, clean keys). So a literal prototype separates reliably only
after 8-16 samples. Early decisions are inherently ambiguous, so registers are over-carved and recycled.

**ADDRESSING VERDICT (dev).**
- With one presentation per episode, κ = 4 noise and 1/3 masking in 16 dimensions, single-presentation addressing
  has an irreducible error floor. Neither a higher threshold nor literal prototypes beat v0.7's coupling keys.
- Consistent with Lean (`collision_cannot_both_learn`), v0.8 limits the DAMAGE instead: v0.7 coupling keys at θ_new
  0.50 plus the reconsolidation gate at θ_protect 0.70.
- Probe A3 "protect": A 0.759 (= v0.7), A after B 0.703 (+0.075), misroutes −40%, revision 0.32 (v0.7: 0.47).
- θ_protect may be tuned in the full organism; revision is the cost.

## 2. Arbitration (probes B1, B2)

**B1** (`probe_b1_arbitration.py`, 8 dev seeds).
- Setup: the v0.8 candidate so far is the v0.7 two-system with own replay and coupling keys at θ 0.50, plus the
  reconsolidation gate. It is trained once per seed with EXCLUSIVE writes. At every evaluation point it is scored under
  four read policies with identical evaluation randomness.
- **Harness bug, found and corrected.** The per-worker evaluation log was not cleared between jobs, so a worker's
  second job carried its first job's evaluations in front. Correction: take each job's own evaluations as the last 9
  (bandit) or last 4 (G1) entries. The log lengths confirm this: bandit 9,9,9,9,13,13,18,18; G1 4,4,4,4,8,8,13,13.
  `probe_b1_arbitration_CORRECTED.json` holds the result; the positional summary lines in the log are wrong. The
  harness now clears the log per job.

| Policy | G1 held-out | G1 train | A | B | A after B |
|---|---|---|---|---|---|
| exclusive (v0.7) | 0.700 | 0.619 | 0.791 | 0.486 | 0.779 |
| none (one settle) | 0.878 | 0.947 | 0.902 | 0.641 | 0.722 |
| **vote** (more confident pathway) | **0.890** | 0.950 | 0.896 | 0.648 | 0.739 |
| graded (familiarity blend) | 0.822 | 0.643 | 0.794 | 0.523 | 0.784 |

- **Vote:** +0.19 G1 held-out on EVERY seed (+0.13 to +0.28) and +0.16 on B. Retention drops 0.04 on average, driven
  by one seed at −0.33, where the organ confidently overrides a correct older register.
- **Why exclusive fails G1 train:** factor cues share half their sites, so they misaddress registers, while the
  replay-trained organ knows them. Graded fails for the same reason: factor cues look familiar to the wrong registers.
- **Retention comes from segregated WRITES.** Exclusive-write training protects retention whatever the read policy.
  v0.7's no-arbitration arm lost retention because it was also trained non-exclusively.

**B2** (`probe_b2_votefam`): exclusive vs vote vs vote_fam (a register whose key match is ≥ θ_protect answers; otherwise
vote). It tests whether the hybrid keeps vote's G1 gain without the retention cost.

- Blend the settled answers of the register pathway and the organ pathway by confidence.
- **Organ confidence:** decode confidence, already computed at train time.
- **Register confidence:** key-match margin through an adaptive threshold.
- Never merge storage. Never gate a write with one scalar.
- **Target:** G1 held-out well above 0.73 with A-after-B at least 0.64.

## 3. G2 (probes C1-C3)

**C1: diagnosis** (`probe_c1_g2.py`, dev seeds 101-104, G2 suite; the oracle arms read the world's truth and are
diagnostic only). Organ-only accuracy after the last sleep:

| Replay source | Organ-only train | Organ-only held-out |
|---|---|---|
| the organism's own archive | 0.83-0.90 | 0.23-0.31 (chance) |
| oracle: fresh presentations, balanced per combination | 0.87-0.93 | 0.39-0.56 |
| oracle without the cold commit | 0.87-0.90 | 0.48-0.63 (mean 0.56 = supervised isolation) |

- **The sleep machinery CAN learn the addition law.** The organism's own archive teaches lookup.
- The cold commit costs about 0.08 of held-out.

**C2: legitimate archive processing** (`probe_c2_g2fix.py`; suite G2 held-out; chance 0.25).

| Arm | Suite G2 held-out |
|---|---|
| actual | 0.285 mean; reproduces C1 exactly |
| cluster-balanced (offline average-linkage literal-cue clusters, θ 0.42; ~12 clusters for 10 combinations) | 0.311 (0.40 / 0.26 / 0.28 / 0.31) |
| re-noised (κ 8 jitter plus 25% extra drop on stored samples) | 0.14-0.35, WORSE; train accuracy falls too |
| cluster + re-noise | worse |
| cluster + re-noise with a 0.05-tolerant commit | worse |

- Re-noising stacks noise on an already noisy sample. The oracle helped because FRESH samples average the noise out
  across replays.
- The organ-only numbers in C1/C2 carry evaluation noise: the eval seed used Python's per-process randomized `hash()`.
  Fixed for C3. The suite numbers are exact.

**C3: generative replay** (`C3=1 probe_c2_g2fix.py`).
- One consolidated literal prototype per sleep-time cluster: the mean phasor over the observed sites, with the
  cluster's rewarded action.
- Each replay adds fresh world-like noise (κ 4) and a fresh 1/3 mask. This emulates fresh presentations using only
  the organism's own experience.
- Arms: prototype, prototype with a 0.05-tolerant commit, prototype at κ 8.

**C3 results** (suite G2 held-out; organ-only in brackets).

| Arm | Suite held-out (organ-only) |
|---|---|
| actual | 0.285 (0.31) |
| prototype | 0.285 (0.28) |
| prototype with a tolerant commit | **0.325** (0.35): 0.33 / 0.33 / 0.22 / 0.42 |
| prototype at κ 8 | worse |

- Generative prototype replay alone does not reach the oracle (organ-only 0.48-0.56).

**Coverage check** (C1 instrumentation).
- On every seed the archive holds all 10 training combinations and no held-out one.
- Every factor value of every held-out combination appears in training.
- So coverage at the END is complete.

**Remaining suspects:**
- (i) Coverage over TIME. Early sleeps consolidate a partial set; the program's cancellation identity says partial
  sets push the organ against the complement. The oracle is complete from sleep 1.
- (ii) The cold commit's reference set. The organism's own frozen, unbalanced archive, vs fresh balanced samples.

**C4** (`C4=1 probe_c2_g2fix.py`) tests these. Arms:
- actual;
- actual without the cold commit;
- prototype without the cold commit;
- oracle_partial: fresh balanced presentations of only the combinations already in the organism's archive at each
  sleep. It is coverage-matched and diagnostic.

**C4 results** (organ-only held-out mean; suite in brackets).

| Arm | Organ-only held-out (suite) |
|---|---|
| actual | 0.309 (0.285) |
| actual without the cold commit | 0.330 (0.299) |
| prototype without the cold commit | 0.368 (0.335) |
| **oracle_partial** (coverage-matched) | **0.463** (0.380) |

- **Coverage history is NOT the culprit.** Fresh balanced replay restricted to the organism's own coverage timeline
  nearly matches the full oracle (0.48).
- **The cold commit costs only 0.02-0.04.**
- **The remaining gap is stimulus QUALITY per replay.** Sleep-time clusters are imperfect (9-12 for 10
  combinations), and a merged cluster replays a blend of two combinations under one action.

**C5** (`C5=1 probe_c2_g2fix.py`): ACTION-AWARE clustering.
- Every archived entry was rewarded, so entries with different rewarded actions are different stimuli and are never
  merged. Only the organism's own data is used.
- Cluster purity is logged using the diagnostic true cue ids.
- Arms: prototype without the cold commit (repeat, with purity), action-aware prototype without the cold commit, and
  action-aware prototype with the cold commit.

**C5 results** (organ-only held-out mean; suite in brackets).

| Arm | Organ-only held-out (suite) | Cluster purity |
|---|---|---|
| prototype without the cold commit | 0.368 (0.335) | 0.92-0.97 |
| action-aware prototype without the cold commit | 0.344 (0.318) | **1.0** (11 clusters for 10 combinations) |
| action-aware prototype with the cold commit | 0.215 (0.221) | — |

- **Cluster purity is NOT the bottleneck.**
- Remaining suspect: prototype FIDELITY early. The first sleeps build prototypes from 1-3 samples, which are as noisy
  as raw samples, while the oracle is clean from sleep 1.
- Next G2 probe: consolidate only well-sampled stimuli (replay a cluster only once it has ≥ n_min members), in the
  spirit of slow systems consolidation.

### Planned
- Factored-T pilot (outside the registration track).
- Theory link: `experiments/lm_core/theory/driven_lattice/` (branch `claude/driven-lattice`). A world-coupled EP channel
  stores structure that the agreement-only CLR loses. That is consistent with the organism's EP learning being the
  channel that matters.- **Driven-lattice §6-7 bear on G2 and v0.9** (branch `claude/driven-lattice`, `theory/driven_lattice/README.md` §6-7;
  cross-program record in `SYNTHESIS.md` there). Scratch, 4 seeds.
  - A fast learner overwrites; a slow, interleaved learner accumulates. The two-system split falls out of the physics.
  - A shared-structure family keeps the gist and loses individuals. This parallels G2's merged clusters and the own
    archive teaching lookup.
  - Sparse expansion (64 → 256, k-WTA 26) on the RAW cue, with error-driven or mean-subtracted storage, recovers
    individuals: identity 0.55-0.75 vs 0.12-0.55 at matched units. It does nothing with plain Hebbian superposition.
  - Candidate v0.9 stage: a DG expansion on the literal cue (consistent with DG-FAILS-INFO-ABSENT), before the
    register/organ write.
