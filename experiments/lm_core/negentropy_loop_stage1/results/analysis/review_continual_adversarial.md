# Adversarial review of `continual.md` (T2 continual, T3 composition)

*2026-09-22. Reviewer: an independent subagent. All paths are relative to `negentropy_loop/results/`.
The one new run is labelled EXPLORATORY / POST-HOC. It selects nothing, uses the frozen T2
hyperparameters and seeds 0–2, runs 4 processes and took 80 s of wall time.*

## Integrity (confirmed)

- **Preregistration hashes.** `prereg_hashes_stage1.txt` passes 18 of 18.
- **Frozen files.** The 39-file list in `continual_frozen_hashes_{before,after}.sha256` is identical.
- **My own run.** I hashed 63 frozen files before and after it (`analysis/review_continual_frozen_{before,after}.sha256`). They are identical, and no frozen file has a newer mtime.
- **Reproduction.** My re-run gives Q_B|A equal to the frozen `segment_ledger['B']` with Δ = 0.0 in every seed, for both A1_replica and C.

## Numbers I recomputed

All of these match `continual.md`.

| quantity | recomputed | source |
|---|---|---|
| Forgetting (A\|A − A\|B), A1_replica / D | 1.768 / 1.846 | frozen T2 `_items.npz` |
| Paired A1 − D forgetting | −0.0787 (sd 0.092, ise 0.0431, combined SE 0.0683; per seed −0.116, −0.146, +0.026) | same |
| Retention r, A1_replica / D / A1_onebody | 0.135 / 0.204 / 0.259 | frozen items + `continual_diag_t2_items.npz` (scratchB/trained_A) |
| Q_B\|A / Q_B scratch, A1_replica | 0.718 ± 0.040 (0.684, 0.707, 0.763) | frozen T2 JSON + `continual_diag_t2.json` |
| Q_B\|A / Q_A′\|AB | 1.016 ± 0.252 | same |
| Q_B\|A / Q_A | 0.705 ± 0.092 | same |
| W_clamp on segment B, with A / scratch | 47,022 / 62,309 | same |
| T3 held-out, A1: full cues / block-local cues / in-dist block-local | 0.000 / 0.330 / 0.322 | `continual_diag_t3_items.npz` |
| T3 held-out, full cues, F_kv / train-world Bayes | 0.011 / −0.153 | `continual_diag_t3_items.npz`, `continual_diag_t3.json` |

## Corrections, most consequential first

### 1. "Rule 6 FAILS" is a post-hoc reinterpretation, and the rule 6a readout leaves out A1_onebody

The preregistered wording is: "A1's forgetting must be below D's; the marginal dissipation for B
must be below relearn-A." No margin is fixed.

**The literal 6a metric is forgetting = A|A − A|B.**

| arm | forgetting | A1 − D (combined SE) | z | seeds with A1 below D |
|---|---|---|---|---|
| A1_replica | 1.768 | −0.079 (0.068) | −1.16 | 2 of 3 |
| A1_onebody | 1.217 | −0.629 (0.071) | −8.9 | 3 of 3 (−0.651, −0.705, −0.531) |
| D | 1.846 | — | — | — |

- Both variants meet 6a on the point estimate, and A1_onebody meets it decisively.
- `continual.md` treats "A1" as A1_replica without saying so. The preregistration names A1_replica only in rule 5.
- To call 6a failed, the analysis replaces the preregistered metric with a retention fraction r. That fraction comes from post-hoc B-only runs.

**On r itself:**
- A1_onebody keeps 0.259 (per seed 0.289, 0.159, 0.327), which is above D's 0.204.
  - Paired item-bootstrap: +0.055, SE 0.0095.
  - Across seeds (Welch): t ≈ 0.9.
- The summary line "the oscillator body keeps the least of any learner" is therefore false for the one-body oscillator. It holds only for A1_replica.
- A1_replica's r is below D's by 0.069. The item-bootstrap SE is 0.009, but across seeds Welch t = −2.10 with n = 3.

**6b is also ambiguous as preregistered.**
- Measured against Q_A from scratch, the ratio is 0.705 (below 1). Against the A′ segment it is 1.016 (not below). The preregistration fixes neither reference.
- `continual.md` calls A′ "the intended relearn-A reference" but cites no source for that choice. A′ also revises 2 of the 4 prototypes, so it is not a pure relearn of A.

**Correct readout.**
- The literal clauses 6a and 6b are met on point estimates, for A1_onebody strongly and for A1_replica weakly. The one exception is 6b measured against A′.
- The raw-bit metric favours arms that learned less (A1_onebody reached A|A = 0.161).
- In substance, no A1 variant retains A: A|B is −1.06 for A1_onebody and −1.49 for A1_replica, both below the prior. On the post-hoc r scale, no A1 variant beats D reliably.
- Report this as: "rule 6 literally met on point estimates; thesis clause 4 unsupported (no retention)". "FAILS" is the wrong label.

### 2. The significance standard is applied unevenly

- The analysis rejects "A1 forgets less" as unreliable (z −1.16), yet states as fact that "A1 ends lower (−1.490 vs −1.412)".
- That level difference is −0.078 with combined SE 0.070 (z −1.1).
- A1 ends lower in only 2 of 3 seeds (per seed −0.044, +0.005, −0.195).
- The only claim that holds in 3 of 3 seeds is the one about r. With n = 3, a 3-of-3 split has a two-sided sign-test p of 0.25.

### 3. The mechanism behind the 6b heat saving was untested. Now tested: partly confirmed, partly corrected

The claim under test is: "content-free ... one-off cost of moving off the random initialisation … specific to init_scale 0.5".

Source: `analysis/review_continual_heat_timecourse.py` (EXPLORATORY / POST-HOC). Outputs are the `.json`, `.log` and
`review_continual_heat_summary_stdout.txt`. The history-to-scratch ratio is Q_B after history divided by Q_B from scratch; the plain ratio is the history-over-scratch value for each seed.

**Content-free: confirmed and strengthened.** Every A1_replica history cuts B's heat, and real A content cuts it the least:

| history before B (A1_replica) | history / scratch |
|---|---|
| real A | 0.718 ± 0.040 |
| A with its columns shuffled | 0.638 ± 0.028 (lower than real A in 3 of 3 seeds) |
| iid uniform phases | 0.435 ± 0.076 |

- C shows the same pattern: 0.618 with real A, 0.559 with shuffled A.
- The frozen I_shuffled ledgers already showed this: Q_B/Q_A = 0.675, 0.628, 0.736. The analysis did not use them.

**Why the saving follows the couplings (at init 0.5).** Heat tracks the coupling norm |K|:

| state | \|K\| |
|---|---|
| init | 5.29 |
| after A | 4.53 |
| after shuffled A | 4.11 |
| after uniform phases | 3.55 |

**"One-off": wrong for A1_replica.** The saving is a slow transient that lasts the whole segment:

- Share of the scratch − history heat gap by position in segment B:
  - first 100 samples: 27 %;
  - first 200 samples: 42 %;
  - samples 501–1000: 23 %.
- In samples 501–1000 the ratio is still 0.848 (0.798, 0.830, 0.917).
- The scratch learner's heat per 50 samples falls from 4,862 to about 2,100–2,700 and is still falling at sample 1000.
- So the per-segment Q is not a steady-state quantity, and any 6b ratio depends on the segment length.
- For C the transient really is short: all of the gap falls in the first 500 samples, and the second-half ratio is 1.21.

**"Specific to init 0.5": wrong.** At init_scale 0.1 the ratio is 0.632 ± 0.039, below 1 in 3 of 3 seeds.
- There |K| grows during A (1.06 → 1.81), so the "shrinking big random couplings" account does not carry over.
- The mechanism at init 0.1 is untested.

**Two supporting arguments are weak.**
- The fixed-coupling bodies (E ≈ 1.00, I_frozen 0.97) could not have failed. A body whose parameters never change cannot show any history effect, content-driven or not. They rule out chain-state carry-over only.
- The A′ saving (0.525) is not an unrelated-task control, because A′ shares prototypes {1, 2} with A.

### 4. The T3 block-local diagnostic could not have failed, and it is over-read

- Every sub-pattern of each block appears in exactly 3 of the 12 training combos (checked with `make_task('T3')`). Predicting each target from its own block's cues on held-out combos is therefore an in-distribution query within each block.
- All three exact Bayes models score an identical 0.7199 block-local: the train-world model (a perfect memoriser that scores −0.153 with full cues), the factorised model and the held-out-world model.
- F_kv, a store of training samples, scores 0.697 block-local, the best of any arm.
- So A1's match of 0.330 against 0.322 was guaranteed. It shows that A1 learned some within-block conditional structure (0.33 of 0.77). It does not show that A1's parts "are compositional".
- It also does not support "the held-out test measures factorisation bias, not reusable parts". Giving probability to unseen combinations of seen parts is exactly what T3 was designed to test.
- The numbers themselves reproduce.

### 5. The summary and the body disagree on rule 4 for T3

The summary says A1 "loses to D, E and F on … T3 held-out". Against full F_kv it is a tie, as §7 of the body says:

| comparison on T3 held-out | paired difference (combined SE) | z | per seed |
|---|---|---|---|
| F_kv − A1 | +0.011 (0.042) | 0.27 | −0.036, +0.007, +0.062 |
| F_kv_m456 − A1 | +0.099 (0.041) | 2.4 | — |
| D − A1 | — | 8.9 | — |
| E_pos − A1 | — | 9.6 | — |
| E_signed − A1 | — | 7.2 | — |

- A1 loses to memory-matched F (F_kv_m456), D and both E arms.
- Rule 4's refutation clause ("losing to D, E and F on every task") is therefore not strictly triggered on T3 against full F.
- Rule 4's success condition (A1 > F and E) fails regardless.

### 6. Minor

- **"Forgetting grows with learning rate" (A1).** η is confounded with n_hid: only the η = 0.005 candidate has n_hid 6, and candidate 50 also changes λ and init. The only clean pair is η 0.01 against 0.02 at n_hid 12: val forgetting 2.443 against 3.003, from a single selection seed.
- **"E keeps ~45 % because its features are fixed".** Plausible, but no experiment tests it.

## Verdict

- **Numbers.** The core numbers are correct and reproduce exactly. That includes F_kv retaining A and A1_replica retaining the least, with no oscillator arm retaining A.
- **Content-free heat saving.** Confirmed, and more strongly than the analysis claimed.
- **Needs correcting:**
  - the "Rule 6 FAILS" label: literal 6a is met, strongly so by A1_onebody;
  - the claim that the oscillator body keeps the least, which is false for A1_onebody;
  - the uneven significance standard;
  - "one-off" and "specific to init 0.5";
  - the claim that A1's parts are compositional, which rests on a block-local test that could not have failed;
  - the summary's "A1 loses to F on T3".
