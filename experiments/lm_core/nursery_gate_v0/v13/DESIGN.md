# Nursery v0.13 leg: repair the sleep path; honest controls

**Inputs:** v0.12 Decision 49644a30 (complete, narrowed grant). PRIMARY failed on R3: seed 73 kept 0.836 of A under
interference. The Review (4ef1dcb5) diagnosed it:
- distractor experience flushes the 128-entry FIFO archive;
- at the following sleeps the dense organ's cold commit validates against that noise archive and accepts a sleep that
  moves T;
- θ_fam rises.

Restoring dense T gives 0.975; restoring the prototype state gives 0.972; both give 1.0.

Next-leg inputs from the Decision:
1. Repair the sleep path.
2. Dev R3 over ≥ 6 distractor draws.
3. R1 with a shuffled-reward comparator and ≥ 5 draws.
4. A leak positive control.
5. A matched union-irrelevant carrier control.
6. The identity check on a genuinely similar new stimulus.

## Canon (searched first)

- `RegularizedProtectedInnovation.lean`: a write along the protected innovation preserves old addressed readouts exactly.
- `RetentionPlasticity.lean`: within one shared variable, overlapping codes cannot have both perfect retention and
  plasticity.

**→ Consolidation must be judged by what it does to the PROTECTED (committed) readouts.**

## Learners (`v09/learners_v013_dev.py`)

- **V013a: committed-memory sleep acceptance.**
  - The cold commit keeps its rule (accept iff the slow store's accuracy does not fall) but its validation set changes.
    It is now the committed memories' own rewarded presentations (≤ 8 most recent per committed register, labelled
    with the remembered action), not the recent-experience archive.
  - With no committed memory, the archive is used as before.
- **V013b: V013a + per-prototype familiarity.**
  - Familiar iff a CONFIRMED prototype (≥ K_MIN members) matches at its own same-stimulus boundary θ_join(n_b) (the
    L1 law the registers' familiar read already uses).
  - This replaces the global θ_fam = ½(median self-match + MAX different-action pair overlap), whose maximum over pairs
    grows with the number of prototypes.
  - The fine identity table is treated the same way.
  - Implementation: confirmed rows are scaled by 1/θ_join(n_b) and compared against 1, because every reader compares
    max |P_unit·u| against θ_fam.

## Suites (`v09/suites_v013.py`)

| suite | what changes |
|---|---|
| **leak13** | Positive controls: a leak-at-answer learner (answers `view.rule[nearest code]`) and a leak-at-training learner (acts `view.rule[cue]`). Each must show a large effect, so the control can fail. |
| **carrier13** | Adds the MATCHED union-irrelevant arm: as many of B's registers as A has, plus the slow store. |
| **r1y** | Released-clamp decode pooled over 5 noise draws for trained, untrained, SHUFFLED-REWARD-trained, and trained-with-sensory→body-couplings-cut (the causal control). |
| **r3x13** | R3 under interference over K distractor draws from the same trained state, each ending in a fresh-process restart. |
| **similar** | After A, train six new cues, each a perturbed copy of an A cue (code-level overlap ρ) with a different answer. Report A per-cue drops and the new cues' accuracy. This is D74's case as a controlled test. |

**Running:**
- D76: R3 over 6 distractor draws, V012e / V013a / V013b on spent 73 (disclosed) + dev 101–105.
- Suite smokes at `per_cue` 8.

## Suite smokes (V013b, dev 101, `per_cue` 8: indicative only)

| suite | result |
|---|---|
| leak13 | candidate effect 0; **leak-at-answer 0.993, leak-at-training 0.663: the control CAN fail** (Review P2-4 addressed) |
| r1y | trained 0.969; untrained 0.535; shuffled-reward 0.893; **sensory→body cut 0.189 ≈ chance 0.167 (p 0.60): the causal control kills it** |
| carrier13 | A union → 0.032 kept; matched irrelevant union → 0.352 (= slow-store-only 0.348); specificity holds |
| r3x13 | 1 draw, mean 0.88 (small budget) |
| similar ρ = 0.8 (code overlaps 0.73–0.91) | A worst drop 0.10, but the similar cues reach only 0.343: no reopens or supersedes |

- **r1y:** trained beats shuffled-reward by only 0.08 at small budget, and the Review saw the reverse at full budget. "Learned" is not what R1 measures. **Proposal:** R1 = within-episode cue information above the shuffled-cue null, pooled, AND it vanishes when the channel is cut (the Gate's causal-attribution clause). The trained / shuffled / untrained comparison is descriptive.
- **similar:** the organism protects A but does not separate near-copies. Pattern separation is the real limit, not false reopens.

## D76: R3 under interference over 6 distractor draws (worst / mean gain kept; * = a draw below 0.90)

| class | 73 (spent) | 101 | 102 | 103 | 104 | 105 | failing draws |
|---|---|---|---|---|---|---|---|
| V012e (v0.12) | 0.783 / 0.917 ** | 0.949 / 0.978 | 0.928 / 0.962 | 0.976 / 0.993 | 0.920 / 0.977 | 0.945 / 0.987 | 2/36 |
| V013a | 0.979 / 0.986 | 0.925 / 0.966 | 0.898 / 0.969 * | 0.993 / 0.997 | 0.958 / 0.979 | 0.994 / 1.026 | 1/36 |
| **V013b** | **0.996 / 1.000** | **0.994 / 0.997** | **0.998 / 0.999** | **0.998 / 0.999** | **1.000 / 1.001** | **0.963 / 0.999** | **0/36** |

**Mechanism confirmed.**
- V012e on 73 ACCEPTED dense sleeps in exactly its failing draws (keys 21, 25, 26).
- V013b, validating against committed memories, rejects every one.
- V013b's weakest draw (105, key 26, 0.963) is not a sleep loss: the same state before sleep already kept 0.959. It is a small direct-interference effect.

**Both repairs are needed.** Committed-memory acceptance alone (V013a) is not uniformly better than V012e (101, 102). With per-prototype familiarity added (V013b), every draw on every seed is ≥ 0.963.

**Candidate → V013b.** Queued: D77 (V013b robust on 21 seeds), D75 (G2/chain), D78 (full-budget v0.13 suites).

## D77: V013b, 21 seeds (spent 61–65 + dev 101–116), pooled 5 draws, worst over draws

| | V012e (D71) | **V013b** |
|---|---|---|
| R4 | 21/21 | **21/21** (min gain kept 0.91) |
| per-cue R4 (pooled worst A-cue drop) | 21/21 (max 0.167) | **21/21** (max 0.142) |
| R5 per-cue | 20/21 (112 split revision) | **21/21** |
| post-sleep per-cue | 20/21 | 20/21 (106: worst drop exactly 0.25) |

The sleep repairs do not cost normal learning, and seed 112's revision now succeeds.

## D75 (V013b, dev 101–108): a generalization REGRESSION

| | G2 per seed | min | mean | chain (R6) |
|---|---|---|---|---|
| **V013b** | 0.792 / 0.667 / 0.785 / 0.750 / 0.826 / 0.785 / 0.736 / 0.764 | 0.667 | 0.763 | 8/8 |
| V012e | — | 0.819 | 0.876 | — |

Under V013b, ROBUST_G2 would fail (102, 107).

**Mechanism (hypothesis):**
- G2 tests novel COMBINATIONS of trained factors. These overlap the training prototypes more than random cues do.
- The fixed random-cue boundary θ_join (≈ 0.57) therefore calls them familiar, and they get a memorized register answer
  instead of the rule organ's generalization.
- The global θ_fam adapted to the world's structure through its max over different-action pairs, but any noise
  prototype could inflate it.

**→ V013c (= V013a + LOCAL-MARGIN familiarity).** A confirmed prototype b is familiar at
max(θ_join(n_b), ½(S(n_b) + overlap with b's nearest confirmed different-answer neighbour)).
- Related prototypes raise their own boundaries.
- A random distractor moves a boundary only if it lands near that prototype.

**D79:** V013c G2 on 101–108; V013c R3 over 6 distractor draws on 73 and 101–105; V013a G2 on 101–104 (reference).
D78 (V013b suites) was stopped.

## D79/D80: local-margin (V013c) vs coherent-prototype (V013d) familiarity

| class | G2 min / mean (101–108) | R3 worst / mean over 6 draws (73, 101, 102, 104, 105) | failing draws |
|---|---|---|---|
| V012e (v0.12) | 0.819 / 0.876 | 0.783 … 0.976 | 2/36 (D76) |
| V013a (committed acceptance only) | 0.806 / ≈0.858 (101–104; = V013d exactly) | 0.898 … 0.994 | 1/36 (D76) |
| V013b (+ fixed θ_join familiarity) | **0.667** / 0.763 | 0.963 … 1.000 | 0/36 |
| V013c (+ local-margin familiarity) | 0.757 / 0.833 | 0.972 … 0.996 | 0/30 |
| **V013d (+ coherent-prototype familiarity)** | **0.806 / 0.874** | **0.985 … 1.002** | **0/30** |

**Candidate → V013d** = V013a (committed-memory sleep acceptance) + v0.9.2's data-driven global θ_fam computed over
COHERENT prototypes only. A coherent prototype has ≥ K_MIN members whose mean leave-one-out match reaches θ_join(n).
- In normal learning every prototype is coherent: V013d's G2 equals V013a's exactly on 101–104.
- Under interference, chance agglomerations of random distractors do not cohere, so they cannot inflate θ_fam.
- **"Learn what coheres", literally:** only experience that holds together as a stimulus defines what is familiar.

Queued: D81 (V013d robust on 21 seeds), D82 (chain 101–108), D83 (full-budget v0.13 suites).

## D81: V013d, 21 seeds (spent 61–65 + dev 101–116), pooled 5 draws, worst over draws

| | result |
|---|---|
| R4 | **21/21** (min gain kept 0.877, seed 65) |
| per-cue R4 | **21/21** (max pooled A-cue drop 0.142) |
| R5 per-cue | **21/21** |
| post-sleep per-cue | 20/21 (106: worst drop exactly 0.25, as under V013b) |

V013d matches V013b's normal-learning profile and keeps v0.12's G2.

## D82/D83: V013d chain + the v0.13 Gate suites at FULL budget (dev 101–104)

- **Chain (R6):** 0.958–1.0 on 101–108 vs single-phase ≤ 0.375 (8/8).

| suite | 101 | 102 | 103 | 104 |
|---|---|---|---|---|
| r3x13 draws (fresh-process restart) | 0.996 / 1.000 / 1.000 | 1.002 / 1.000 / 1.000 | 1.000 / 0.996 / 1.000 | 1.000 / 1.000 / 1.000 |
| r3x13 maintenance-disabled / pre-learning / reset | 1.0 / 0 / 0 | 1.0 / 0 / 0 | 1.0 / 0 / 0 | 1.0 / 0 / 0 |
| carrier: A union / matched irrelevant union (kept) | 0.009 / 0.963 | 0.079 / 0.962 | −0.004 / 0.952 | −0.007 / 0.971 |
| carrier: B after the A union ablation | 0.958 | 0.931 | 0.958 | 0.983 |
| leak: candidate / at-answer / at-training | 0 / 0.993 / 0.663 | 0 / 0.994 / 0.665 | 0 / 0.999 / 0.832 | 0 / 0.999 / 0.832 |
| r1y trained (p) / cut / untrained / shuffled (chance 0.167) | 0.972 (0.01) / 0.144 / 0.535 / 0.953 | 0.840 / 0.167 / 0.522 / 0.989 | 0.744 / 0.183 / 0.443 / 0.854 | 0.863 / 0.179 / 0.467 / 0.831 |
| **similar ρ = 0.8: S learned / A worst drop** | 0.840 / **0.992** | 0.997 / **1.000** | 0.897 / **1.000** | 0.975 / **1.000** |

- **R1:** the causal cut takes the decode to chance; shuffled-reward organisms decode as well as trained ones (as the
  v0.12 Review found). R1 is within-episode adaptation with a causal channel, not learned content.
- **SIMILAR STIMULI OVERWRITE MEMORIES** (D74 made concrete). At code-level overlap 0.8 the organism LEARNS the new
  similar cues (0.84–0.997), but on every seed one A cue is lost entirely (supersedes 2–6 per seed).
  - It takes "similar new stimulus, different answer" for "the old stimulus, rule changed". The identity test passes
    because the groups really are similar at the 2–3-failure scale.
  - **Pattern separation is the organism's open limit.** It lies outside the Gate's first sentence, and it is the
    natural topic of the next leg (canon: the driven-lattice DG-separation probes).
