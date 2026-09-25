# Stage 1 results: can an oscillator body learn by a local rule?

*For Michael, 2026-09-22. This is a POST-HOC report on the frozen stage-1 run. It was a creditless
development run, not a Foundation-registered experiment. It combines five analyses and their five
adversarial reviews. Where a review upheld a correction, this report uses the corrected reading.
Appendix A lists every correction.*

**Where things are.** All paths are relative to `negentropy_loop/`, which is
`/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/89541405-bcd3-4b07-922d-bb4d6b4daa5d/scratchpad/negentropy_loop/`.
Analysis files are in `results/analysis/`, abbreviated `an/` below.

**How to read the numbers:**

- **Bits** means test bits per target coordinate, measured against the train-stream prior.
  - 0 is as good as the prior.
  - A negative value means the arm is confidently wrong.
- **Paired differences.** Every arm is scored on the same 600 test items, so arm differences are
  paired per item.
- **Standard errors.**
  - SE_comb = √(SE_item² + SE_seed²), and z = difference / SE_comb (`an/rules.md` §1).
  - The seed term rests on 3 learner seeds, which is 2 degrees of freedom. A z near 2 is therefore
    weak evidence. Where it matters, t(2) p-values are given.
- **Scope.** One world seed (0) and three learner seeds. The design draft asked for 10 seeds
  (`../design/NEGENTROPY_LOOP_DESIGN_DRAFT.md` §7). Every statement here holds for one world.
- **Sources for my own numbers.** I recomputed every headline and paired number in this report from
  the frozen per-item files with `an/stage1_report_checks.py`. It is read-only, imports nothing from
  negloop and runs no learner. Its output is `an/stage1_report_checks.json`, and all values match
  the analyses.

---

## 1. Bottom line

**What worked.**

- **The instrument works.**
  - The heat ledger closes to within 0.24%.
  - All 18 preregistered file hashes still match.
  - Every retraining done in the analyses reproduced the frozen scores and heats exactly (T3 scores
    to about 4e-8, the float32 storage precision).
  - A dedicated bug hunt, checked by a reviewer, found no implementation defect.
- **The local contrast rule learns.** On T1 (associative completion), A1_replica reaches 0.420
  bits, which is 62% of the Bayes ceiling of 0.681. It clearly beats three controls:
  - a random-update control dissipating the same heat (G);
  - the same rule on shuffled data (I_shuffled);
  - the untrained body (I_frozen).

**What failed.** Every claim specific to the thesis failed or could not be tested.

- **No substrate value (rule 4).** A1 loses on every task to backprop (D), to fixed oscillator
  reservoirs with a trained readout (E) and to a key-value store (F).
  - On T3 (unseen combinations) it composes nothing: 0.000 bits.
  - On T3 D, E and the non-periodic twin (C) reach 0.26–0.43 bits, against a fair ceiling of 0.720.
- **Periodicity is decorative (rule 2).** The non-periodic Gaussian twin C uses the same rule. It
  ties A1 on T1 and beats it on T2 and T3.
- **No retention (rule 6, thesis clause 4).** Every oscillator variant forgets task A to below the
  prior after learning B. Only the KV store keeps A.
- **The thermodynamic clauses cannot be tested with this ledger (thesis clauses 2–3).**
  - About 95% of the heat is the cost of injecting data, which a frozen body pays too.
  - The learned couplings have no heat channel of their own.
  - So Goldt–Seifert η cannot be computed.
- **Rule 7 on the program's native CLR (H) passes by wording, but the test could not have failed.**
  H has no working bias channel, and any bias-free learner in this family scores below the prior.

**What it means for the thesis at this scale** (6 visible and 6–12 hidden oscillators, 3000
samples, one world):

- The contrast rule behaves like an ordinary energy-based learner, the directional-unit Boltzmann
  machine of Zemel, Williams & Mozer.
- The run gives no evidence that the oscillator substrate, its periodicity or its heat budget buys
  anything over the controls.
- **The design's refutation clause is met on T1 and T2.** It reads: "A1 losing to D, E and F on
  every task refutes the thesis at this scale; record that as a finding." On T3, A1 loses to D and
  both E arms, and ties full KV at about 0 bits.
- **Stage 2 and stage 2T: NO-GO.** Both are gated on stage 1 passing.
- **Robustness.** Several comparisons depend on fairness conventions (§3.5). The "not passed" verdict
  on rule 4 held under every variant that was tested.

**Headline, test bits (mean over 3 learner seeds; per-seed spreads are in the source JSON).**

| arm | what it is | T1 | T2 (A′ after A′) | T3 (held-out combos) |
|---|---|---|---|---|
| A1_replica | treatment: 32 clamped + 32 free chains | 0.420 | 0.130 | −0.000 |
| A1_onebody | treatment: one physical body | 0.361 | 0.067 | −0.028 |
| B_precise | same rule, 256 + 256 chains, longer windows | 0.483 | 0.155 | 0.010 |
| C_gaussian_twin | non-periodic twin, same rule | 0.386 | 0.307 | 0.260 |
| D_backprop | online backprop denoiser | 0.553 | 0.632 | 0.318 |
| E_pos / E_signed | fixed oscillator reservoir + trained readout | 0.483 / 0.499 | 0.523 / 0.507 | 0.427 / 0.411 |
| F_kv (full, ~21 KB) | key-value store | 0.643 | 0.554 | 0.011 |
| F_kv (memory-matched, 456 samples) | key-value store | 0.611 | 0.485 | 0.099 |
| G_heat_matched | random updates at A1's heat | −2.672 | −0.550 | −1.981 |
| H_native_clr | program's own CLR rule | −0.739 | −0.426 | −1.108 |
| I_frozen / I_shuffled | frozen body / same rule on shuffled data | −0.709 / −0.112 | −0.471 / −0.289 | −0.489 / −0.240 |
| Bayes ceiling | exact; T3 uses the fair factorised version | 0.681 | 0.844 | 0.720 |

Sources:
- `results/stage1_main/stage1_T{1,2,3}_ts0_n3000_k4_s3_20260922_151526.json`;
- `results/stage1_kv_matched/stage1_T{1,2,3}_ts0_n3000_k4_s3_20260922_161312.json`;
- recomputed in `an/stage1_report_checks.json` (`headline_means`).

---

## 2. Instrument and validation gates

The preregistration replaced the draft's "η ≤ 1" gate with first-law closure plus the validation
tests. The runner's "efficiency" is not Goldt–Seifert η: the system entropy change ΔS_sys is
unmeasured, and the efficiency is not bounded by 1 (`PREREG_STAGE1_RUN.md`, "Instrument gate").

| check | result | source |
|---|---|---|
| Prereg hashes, 18 files | **18/18 OK.** Re-checked for this report. | `results/prereg_hashes_stage1.txt` |
| Frozen snapshot, 64 files (code + both result folders) | **64/64 OK.** Re-checked for this report. | `an/frozen_snapshot_before.sha256` |
| Validation test suite | **27 tests, OK**, at 15:12:54, after the last source edit (15:03) | `results/integration/test_suite_final.txt` |
| First-law closure, gate < 1e-2 | **PASS.** Worst final value 2.14e-3 (E_pos, T1); worst selection value 2.35e-3 (B_precise, T1) | `an/rules.md` §3; `an/thermo.md` §1 |
| Failed jobs and null draws | 0 of 108 jobs failed; 0 of 54 intervention-null draws failed | `an/rules.md` §0 |
| G's heat matches its A1 shadow | \|ΔQ\| = 0 on 9 of 9 seed × task pairs | JSON `checks`; `an/rules.md` §3 |
| Reproduction | A1 retrains reproduce frozen test bits and Q_bath exactly, in every analysis that checked | `an/bughunt.md` §0; `an/thermo.md` §0; `an/thermo_review.md` |

**Gate verdict: PASS.** Three caveats:

- **C's closure is vacuous.** C's ~1e-16 closure is exact by construction for a quadratic energy.
  It tests arithmetic, not the instrument (`an/thermo.md` §1).
- **Unbooked integration bias.** The Euler–Maruyama heat bias at dt = 0.02 under-counts heat by
  about 1–2% (`an/thermo.md` §1). That is too small to matter.
- **Two design gates were not run.**
  - The soft-clamp bias gate (F4) was not run, because the hard clamp is the default
    (ARCHITECTURE §9, risk 10).
  - The equilibration diagnostics required by the design (§8) were not gated in advance. Post hoc,
    fresh chains at the trained couplings mix well: R-hat max 1.029 (T3) and 1.019 (T1)
    (`an/bughunt.md` §2).

---

## 3. Preregistered rules

| rule | corrected verdict | deciding numbers |
|---|---|---|
| Gate | **PASS** | closure ≤ 2.35e-3; 27 tests OK |
| 5: A1 beats G at matched heat | **PASS**, but a low bar | T1 +3.09 bits (z 5.65); heat matched within 0.58% |
| 7: H ≤ 0 | **PASS by wording; uninformative** | H equals the uniform predictor on T1/T2; any bias-free learner scores below the prior |
| 2: periodicity | **Decorative on all three tasks** | A1 − C: +0.034 (inside 2 SE), −0.178, −0.260 |
| 3: local rule vs precise estimator | **INCONCLUSIVE** (no margin; no substrate attribution) | B − A1: +0.063, +0.025, +0.011 |
| 4: substrate value | **FAIL** | A1 loses to D, E and F on T1 and T2; on T3 loses to D and E and ties full F at about 0 |
| 6: continual | **INCONCLUSIVE as preregistered; retention unsupported** | clause 1 met on point estimates only because A1 learned less; clause 2 not evaluable |

### 3.1 Rule 5: negentropy ≠ intelligence (A1_replica vs G)

| task | A1 − G | SE_comb | z | per seed | Q_G/Q_A1 per seed | seed-level p |
|---|---|---|---|---|---|---|
| T1 | **+3.092** | 0.547 | 5.65 | +3.92, +2.07, +3.28 | 0.9967, 1.0012, 1.0010 | t(2) 0.029 |
| T2 | +0.679 | 0.059 | 11.5 | +0.67, +0.60, +0.77 | 0.9987, 1.0046, 1.0035 | Welch 0.001 |
| T3 | +1.981 | 0.487 | 4.07 | +2.77, +1.10, +2.07 | 0.9942, 0.9969, 0.9964 | t(2) 0.054 |

Sources: `an/rules.md` §3, `an/review/review_rules.md`, `an/thermo_review.md` §5, and
`an/stage1_report_checks.json` (`rule5_A1_minus_G`).

**Verdict: PASS as preregistered.** T1 is the task of record. It also passes the stricter
seed-level test.

**Why the bar is low.** G does not sit at "no information". It is confidently wrong, and on T1 and T3
it ends *below its own untrained state* (−0.96 and −0.97 bits; `an/thermo.md` §4.1).

- **An A1 that never learned nearly passes** (`an/thermo_review.md` §5):

  | task | untrained A1 − G | z |
  |---|---|---|
  | T1 | +0.960 | 1.53 |
  | T3 | +0.965 | 1.99 |
  | T2 | −0.299 | −1.99 |

- **T2 is the only task where G is an informative comparator:** there, G beats the untrained state.
- **The evidence that A1 learns comes from the neutral references:**
  - against the prior (an ideal G at 0 bits), T1 +0.420, z 12.3 (`an/fairness.md` §1);
  - against I_shuffled, T1 +0.532 (z 14.4) and T2 +0.419 (z 15.5), but T3 only +0.240 (z 1.77,
    below 2 SE);
  - against I_frozen, +1.129, +0.601 and +0.489 (`an/rules.md` §3).
- **On T3, the contrast rule buys nothing on held-out combinations.** Rule 5 passes there only
  because G is so negative.
- **Not measured:** the draft's extra condition that "G must store coherence".

### 3.2 Rule 7: the native CLR (H) carries no predictive information

| task | H | per seed | uniform predictor | H − uniform |
|---|---|---|---|---|
| T1 | −0.739 | −0.745, −0.726, −0.746 | −0.740 | +0.0006 |
| T2 | −0.426 | −0.429, −0.425, −0.423 | −0.428 | +0.0018 |
| T3 | −1.108 | −0.574, −2.126, −0.625 | −0.495 | −0.613 (per seed −0.079, −1.631, −0.130) |

Sources: `an/rules.md` §3, `an/fairness_review.md` C6.

**Verdict: PASS by wording, but uninformative on T1 and T2.**

- **Why H cannot learn a marginal.** H's bias update is multiplicative in R0(h), and h starts at 0,
  so h stays 0 by construction (`negloop/learners/osc_nulls.py`, `_clr_update`). Without a bias no
  marginal can be learned, and the prior carries the marginals.
- **The treatment rule does no better without a bias** (`an/review/review_diag.json`, key `r7`):
  - A1 trained with `bias=False` at the frozen T1 settings scores −0.080, −0.082, −0.086.
  - A1's own trained couplings with h set to 0 score −0.41, −0.50, −0.48.
  - So "≤ 0 against the prior" holds for any bias-free learner here.
- **The informative comparison is bias-matched.** Bias-free A1 gains about 0.66 bits over the
  uniform predictor. H gains 0.0006.
- **Even so, H's zero is not clean evidence of target-blindness.**
  - On T1 its selected weight decay drove the couplings to zero: \|K\|_F went from 5.21 to 0.012
    (`an/rules.md` D1).
  - Decay alone would give the same score.
  - At the canonical radius r* = 6.92, which was never drawn, H is still uniform to within 0.004
    (`an/fairness.md` §2.3).
- **T3 shows the pattern the draft predicted,** coherence stored without prediction:
  - H kept \|L\|_F of 3.6–3.8;
  - it was confidently wrong (seed 1: −2.13).
  - The 2-SE upper bound is −0.088 under the normal convention but +1.08 under t(2) on the seed
    term.
- **Net.** The result is consistent with `one_drift_forbids_two_distinct_targets`, but this run does
  not test it stringently.

### 3.3 Rule 2: periodicity (A1_replica vs C_gaussian_twin)

| task | A1 − C | SE_comb | z | per seed | reading |
|---|---|---|---|---|---|
| T1 | +0.034 | 0.032 | 1.06 | +0.070, +0.041, −0.008 | decorative (inside 2 SE) |
| T2 | −0.178 | 0.024 | −7.3 | −0.168, −0.208, −0.156 | decorative; C better |
| T3 | −0.260 | 0.043 | −6.0 | −0.204, −0.257, −0.319 | decorative; C better |

Sources: `an/rules.md` §3, `an/stage1_report_checks.json` (`rule2_A1_minus_C`).

**Verdict: periodicity is decorative on all three tasks.** The periodicity part of the thesis fails
here.

**Robustness:**

- **T3's unit of analysis.** The 600 T3 test items come from only 4 held-out combinations.
  - Clustered by combination, the SE of A1 − C is 0.098.
  - C still leads on all four combinations: +0.448, +0.085, +0.423, +0.109 (z 2.72 over
    combinations).
  - Sources: `an/review_bughunt_adversarial.md` §2; `an/fairness_review.md` §1.
- **T1 across world seeds (exploratory).**
  - A1 − C over world seeds 0–4 was +0.034, +0.213, +0.084, 0.000, +0.020.
  - Pooled, the result is marginal: random effects z 1.84, inverse variance 1.85,
    DerSimonian–Laird 1.69, fixed effect 2.22.
  - With the paired seed SE, 0 of 5 worlds cross z 2.
  - Worlds 1–4 reused world 0's hyperparameters.
  - Sources: `an/fairness.md` §1; `an/fairness_review.md` C4.
- **Caveat on the fairness audit.** Its claim that the T1 verdict is "not robust" is itself not
  robust. The T1 verdict holds but is marginal.
- **The rule has no effect-size margin, so its verdict depends on power.** At the current
  between-world SD of 0.085, about 6 world seeds would flip T1 to "not decorative" by sample size
  alone.
- **Context, not a rule.** The precise estimator B beats C on T1 by +0.097 (z 2.9) but loses on T2
  (−0.152) and T3 (−0.249) (`an/stage1_report_checks.json`, `context_B_minus_C`). So on T1 alone,
  the periodicity verdict is sensitive to estimator quality.
- **Efficiency.** Within the energy family, C is also 9.2× (T1) and 27.7× (T2) more efficient per
  chain than A1 (`an/fairness_review.md` C7).

### 3.4 Rule 3: is the local rule the bottleneck? (B_precise vs A1_replica)

B and A1 selected the same hyperparameters on every task, so only the estimator differs.

| task | B − A1 | SE_comb | z | per seed | share of A1's gap to Bayes closed | Q_B/Q_A1 |
|---|---|---|---|---|---|---|
| T1 | +0.063 | 0.009 | 7.3 | +0.065, +0.070, +0.055 | 24% | 16.5× |
| T2 | +0.025 | 0.005 | 5.2 | +0.024, +0.028, +0.024 | 3.5% | 18.0× |
| T3 | +0.011 | 0.037 | 0.29 | −0.055, +0.016, +0.070 | 1.5% (a floor: both arms are at ~0) | 12.6× |

Sources: `an/rules.md` §3, `an/stage1_report_checks.json` (`rule3_B_minus_A1`).

**Verdict: INCONCLUSIVE.** No margin was preregistered.

- **Drop the "close, so the substrate is the limit" attribution** (`an/review/review_rules.md`
  item 5).
  - B is not the draft's "exact KL gradient". It is the same persistent-chain estimator with 8× the
    chains and longer windows, so it shares A1's mode-mixing risk.
  - The corroboration offered (ARCHITECTURE §8: B 0.271 against A1 0.268) was measured at default
    settings. At the selected settings, B beats A1 by +0.046 on T1 val and by +0.104 on T3
    in-distribution val (one seed each).
- **B does help, in 3 of 3 seeds,** on T1 and T2 test and on T3 in-distribution val (+0.070)
  (`an/review_bughunt_adversarial.md` §3).
- **Not the precise estimator in the fairness audit.** `an/fairness.md` reports z 1.2 on T2 because
  it used an unpaired seed SE. Seeds are paired, so z 5.2 is right (`an/fairness_review.md` C5).

### 3.5 Rule 4: substrate value

Rule 4 requires A1 ≥ D, A1 > E and A1 > F. The prereg reads it on T2 and T3 only. The design draft
reads it on "T1 noise or T3 composition". It fails under either reading.

**A1_replica minus comparator, frozen run.** Each cell gives the difference and its z.

| task | D | E_signed | E_pos | F full | F memory-matched |
|---|---|---|---|---|---|
| T1 | −0.133 (−5.1) | −0.079 (−3.1) | −0.063 (−2.5) | −0.223 (−7.9) | −0.192 (−6.8) |
| T2 (A′) | −0.503 (−12.9) | −0.377 (−9.7) | −0.393 (−11.0) | −0.424 (−10.7) | −0.355 (−7.2) |
| T3 (held-out) | −0.319 (−8.9) | −0.412 (−7.2) | −0.427 (−9.6) | −0.011 (−0.27): **tie** | −0.099 (−2.41) |

Sources: `an/rules.md` §3, `an/review/review_rules.md` item 6, `an/stage1_report_checks.json`
(`rule4_A1_minus_X`).

**Verdict: FAIL.**

**The draft's refutation clause ("A1 losing to D, E and F on every task"):**

- It holds in full on T1 and T2.
- On T3 A1 loses to D and both E arms, and ties full F because both score about 0.
- A1's T3 loss to memory-matched F is fragile: t(2) p is 0.073.

**Fairness audit, as corrected by its review.** None of this is preregistered, and nothing here
flips the verdict. Sources: `an/fairness.md`, `an/fairness_review.md`.

- **What the digital arms got that A1 did not:**
  - D and E trained only on the test mask;
  - E read the raw cue directly into its readout (`include_input`);
  - F's 3360-byte score table was left out of its budget.
- **A1 has a direct path too.** It couples every pair of oscillators, including visible–visible
  pairs, so it has its own direct cue path. Removing E's direct path is therefore an extra handicap,
  not parity.
- **With only the mask asymmetry removed (random masks, direct path kept):**
  - T3: E still beats A1 by 0.185 (z −4.1) and 0.190 (z −3.7).
  - T2: E beats the frozen A1 by 0.199 (z −4.3) and 0.167 (z −3.0), and ties A1 retrained at
    candidate 39.
- **D, trained mask-agnostic with 15 masks per sample** (to avoid diluting the data):
  - T1: tie (−0.048, z −1.7).
  - T2: D leads at A1's 342-parameter size (−0.164, z −3.1).
  - T3: D leads (−0.192, z −3.3).
  - What task-mask training is worth to D: at most 0.085, 0.187 and 0.127 bits on T1, T2 and T3.
- **F depends on the precision convention:**
  - At float64, under either symmetric rule for learning-time state, F beats A1 on T2 (−0.202,
    z −5.2; or −0.355, z −8.1).
  - At 8 bits per parameter, A1 loses nothing: \|Δ\| ≤ 0.001 (`an/review_fairness_a1_quant.json`).
    There, with F choosing its own bandwidth, A1 beats F on T2 (+0.102, z 2.2) and ties on T1 and
    T3 (`an/review_fairness_f_auto.json`).
- **Net.** "Not passed" holds under every variant tested. "A1 loses to everything" becomes "loses to
  or ties D and E on T2, loses to D and E on T3, and F depends on precision".

### 3.6 Rule 6: continual learning (T2)

The rule's wording comes from the draft and was not re-fixed in the prereg: "A1's forgetting must be
below D's, *and* the marginal dissipation for B must be below relearn-A." No margin is set.

**Clause 1: forgetting.** Forgetting is A-after-A minus A-after-B, on world A's test items.

| arm | forgetting | minus D's (SE_comb, z) | seeds below D | A after A | A after B |
|---|---|---|---|---|---|
| A1_replica | 1.768 | −0.079 (0.068, −1.15) | 2 of 3 | 0.277 | −1.490 |
| A1_onebody | 1.217 | −0.629 (0.071, −8.9) | 3 of 3 | 0.161 | −1.056 |
| D_backprop | 1.846 | — | — | 0.434 | −1.412 |

Source: `an/stage1_report_checks.json` (`rule6_*`, `T2_A_after_*`).

- **Both A1 variants meet clause 1 on point estimates;** A1_onebody decisively
  (`an/review_continual_adversarial.md` item 1).
- **They do so because they learned less A.** Raw forgetting rewards arms that learned little.
- **Neither variant retains A.** Both end below the prior (A after B is −1.06 and −1.49).
- **The claim "A1 ends lower than D" is not established** (−0.078, z −1.1, 2 of 3 seeds). It should
  not be stated as fact.

**Clause 2: dissipation.** It cannot be evaluated as intended.

- The frozen protocol has no relearn-A segment. The candidate references disagree, and each is
  confounded:

  | Q_B after A, divided by | ratio | source |
  |---|---|---|
  | Q_A learned first | 0.705 | `an/continual.md` §5 |
  | the A′ segment | 1.016 ± 0.252 | `an/continual.md` §5 |
  | an exploratory relearn-A segment | 1.29–1.59 | `an/rules.md` D2 |
  | B learned from scratch | 0.718 ± 0.040 | `an/continual.md` §5 |

- **The clause presumes A is held while B is learned.** No seed holds A. §4.3 explains why none of
  these heat ratios measures retention.

**Verdict: INCONCLUSIVE as preregistered, not "FAIL" and not "PASS".**

- In substance, thesis clause 4 ("retaining A while learning B costs less than relearning A") is
  **unsupported**: there is no retention to credit.
- Labelling rule 6 "FAILS" (`an/continual.md` §7) was a post-hoc switch to a retention metric. The
  review withdrew it.

### 3.7 Intervention nulls on the trained couplings (design §9a)

The spectrum null keeps the eigenvalue spectrum and shuffles the eigenvectors. The time-constant null
keeps the relaxation rates. The trained couplings beat the nulls by +1.52 / +1.16 / +1.42 and
+1.95 / +1.07 / +1.77 bits on T1 / T2 / T3; the smallest single-draw gap is 0.28 bits at z ≥ 7
(`an/rules.md` §4).

**These nulls could not fail.**

- Both keep the trained bias h.
- Both score at or below A1's own *untrained* body:

  | task | spectrum null | time-constant null | untrained A1 |
  |---|---|---|---|
  | T1 | −1.10 | −1.53 | −1.71 |
  | T2 | −1.03 | −0.94 | −0.85 |
  | T3 | −1.42 | −1.77 | −1.02 |

- On T3, A1 holds 0 bits and still "beats" them by 1.4–1.8.
- **Withdraw** the claim that A1's information "lives in learned eigenvectors, not spectrum or time
  scale" (`an/review/review_rules.md` item 4).

---

## 4. Continual learning and composition

### 4.1 T2 by segment

| arm | A after A | A after B | B after B | A′ after A′ |
|---|---|---|---|---|
| Bayes | 0.688 | 0.688 | 0.727 | 0.844 |
| A1_replica | 0.277 | −1.490 | 0.162 | 0.130 |
| A1_onebody | 0.161 | −1.056 | 0.076 | 0.067 |
| B_precise | 0.286 | −1.480 | 0.161 | 0.155 |
| C | 0.240 | −0.800 | 0.343 | 0.307 |
| D | 0.434 | −1.412 | 0.510 | 0.632 |
| E_pos / E_signed | 0.373 / 0.405 | −0.909 / −0.835 | 0.403 / 0.453 | 0.523 / 0.507 |
| F_kv full | 0.612 | **+0.445** | 0.536 | 0.554 |
| F_kv memory-matched | 0.592 | **+0.373** | 0.450 | 0.485 |

Source: `an/continual.md` §2.

- **Every learner except the KV store loses A below the prior.**
- **B_precise ≈ A1 at every eval point,** so estimator noise does not cause the forgetting.
- **Every one of the 28 validation candidates of the learning arms forgets.** The best was E_pos
  candidate 1, at −0.625 (`an/continual.md` §3).

### 4.2 Retention as a fraction (post-hoc)

r = (A after B − B-only on A) / (A after A − B-only on A). Here "B-only on A" is a model trained on
B alone and scored on A, so r = 0 means no trace of A and r = 1 means A fully kept. This metric is
post-hoc, not preregistered.

| arm | r |
|---|---|
| A1_replica | 0.135 ± 0.028 |
| B_precise | 0.153 |
| C | 0.160 |
| D | 0.204 ± 0.049 |
| A1_onebody | 0.259 ± 0.088 |
| E_pos / E_signed | 0.430 / 0.462 |
| F full / F memory-matched | 0.932 / 0.905 |

Sources: `an/continual.md` §3; `an/review_continual_adversarial.md` item 1.

- **A1_replica keeps the least of any learner.**
- **A1_onebody keeps more than D** (0.259 against 0.204). That difference is not reliable across
  seeds (Welch t ≈ 0.9).
- **So "the oscillator body keeps the least" is true for the replica only.**
- **F retains only by storage.** Among the memory-matched variants, only reservoir eviction retains;
  FIFO eviction forgets like D. Storage also costs it: stored obsolete A samples cut F's A′ score on the revised
  prototypes by 0.447 bits (`an/continual.md` §3).
- **Why E retains more is untested.** "E retains because its features are fixed" is a hypothesis.

### 4.3 The B-segment heat saving has nothing to do with retention

**The effect.** A body that has already learned A dissipates 0.718 ± 0.040 of the heat that a fresh
body spends on the same B samples (A1_replica, 3 of 3 seeds: 0.684, 0.707, 0.763)
(`an/continual.md` §5).

**The history does not need to be A, or to have structure** (`an/review_continual_adversarial.md`
item 3; `an/review_continual_heat_summary_stdout.txt`). Ratios for A1_replica, B after history
against B from scratch:

| history before B | ratio |
|---|---|
| real A | 0.718 |
| A with its columns shuffled | 0.638 |
| iid uniform phases | 0.435 |

**What drives it.** The saving tracks the coupling norm \|K\|:

| state | \|K\| |
|---|---|
| init | 5.29 |
| after A | 4.53 |
| after shuffled A | 4.11 |
| after uniform phases | 3.55 |

- **It is not a one-off transient.**
  - In the last 500 samples of B, the ratio is still 0.848.
  - The scratch learner's heat per 50 samples is still falling at sample 1000.
  - So any per-segment heat ratio depends on segment length.
- **It is not specific to init_scale 0.5.** At init 0.1 the ratio is 0.632 ± 0.039, even though the
  couplings grow during A there. The mechanism at init 0.1 is untested.
- **The fixed-coupling controls could not have shown it.** E (≈ 1.00) and I_frozen (0.97) show no
  saving, but a body whose parameters never change cannot show any history effect.

**Relearning.**

- **The review's heat finding.** Relearning A after A→B costs 29,097 k_B. The same A samples learned
  after B, by a body that never saw A, cost 42,758: 32% cheaper in 3 of 3 seeds
  (`an/review/review_rules.md` item 3; `an/review/review_diag_output.txt`). The review read this as
  latent A structure in heat terms.
- **My integration caveat (untested).** The relearn-A body has 2000 samples of history against
  1000, and §4.3 shows that heat falls with any history as \|K\| shrinks. So the 32% is not clean
  evidence of A-specific savings.
- **In bits there is no savings.** A′ learned after A→B scores the same as A′ from scratch
  (+0.008 ± 0.035) (`an/continual.md` §4).

### 4.4 The T2 selection target handicapped A1's headline

The prereg made T2 select on the mean of its four eval points. Forgetting dominates that mean, so
selection picked A1's slowest candidate (η 0.005, n_hid 6).

| | frozen pick (candidate 1) | candidate 39 |
|---|---|---|
| A1 A′ val | 0.108 | 0.259 |
| A1 A′ test | 0.130 | 0.281 |
| A1 A after B | −1.490 | −2.603 |

Sources: `an/fairness.md` §2.4; `an/fairness_review.md` §1.

- **C beats A1 at every candidate** (`an/bughunt.md` §4).
- **Candidate 39 does not flip rule 4:** D − A1 is +0.351 (z −8.5).
- **Candidate 39 is a different selection question.** It must not replace the preregistered number.

### 4.5 T3: does anything compose?

**The preregistered full-cue test.**

| arm | held-out | share of the factorised ceiling (0.720) |
|---|---|---|
| E_pos | 0.427 | 59% |
| E_signed | 0.411 | 57% |
| D | 0.318 | 44% |
| C | 0.260 | 36% |
| F memory-matched | 0.099 | — |
| F full | 0.011 | — |
| B_precise | 0.010 | — |
| A1_replica | 0.000 | — |

- **The leads of C, D and both E arms hold on every one of the 4 held-out combinations** (z over
  combinations 2.72 to 4.37; `an/fairness_review.md` §1).
- **A near-perfect memory of the training joint fails by design:**
  - F reaches in-distribution 0.717 but held-out 0.011;
  - the exact Bayes model of the training world scores −0.153 on held-out.

**The block-local diagnostic could not have failed.** Each target was predicted from its own block's
cues only (`an/continual.md` §6).

- The result: A1's held-out score rose from 0.000 to 0.330, equal to its in-distribution 0.322.
- But every sub-pattern appears in 3 of the 12 training combinations, so this query is
  in-distribution within each block (`an/review_continual_adversarial.md` item 4).
- All three exact Bayes models score an identical 0.7199 on it, including the pure memoriser.
- **What it does show:** A1 learned some within-block structure (0.33 of 0.77).
- **What it does not show:**
  - that A1's parts are "compositional";
  - that T3 "measures factorisation bias, not reusable parts". Giving probability to unseen
    combinations of seen parts is what T3 was built to test.

**The mechanism of A1's held-out deficit is open.** The bug hunt's account was "maximum-likelihood
fitting learns to exclude the held-out combinations". Its own extended learning curve contradicts it
(`an/review_bughunt_adversarial.md` §1; `an/review_bughunt/r4_curve_stats_stdout.txt`). From 3000
to 9000 samples:

- A1's equilibrium mass on held-out combinations falls in every seed (0.078–0.093 → 0.030–0.046).
- Its held-out val bits rise in every seed (+0.135 ± 0.024).
- It moves away from the training-world Bayes score, not toward it.
- The 3-seed gap to C stays flat: −0.339, −0.297, −0.309.

**What survives at n = 3000:**

- More precise fitting of the training world does not compose. B beats A1 in-distribution by +0.070
  (3 of 3 seeds) but on held-out by only +0.010.
- On tiny worlds, train-world fits scored negative on held-out in every run (−0.076 to −0.147). The
  fits that "composed" had seen the held-out combinations, so they were a capacity check, not a
  composition test.

---

## 5. Thermodynamics

### 5.1 What the heat ledger actually measures

**About 95% of A1_replica's heat is the cost of injecting data** into a body with these couplings.
A frozen body pays it too.

- **Measured by counterfactual.** From checkpoints, the learner was copied with identical random
  numbers and fed the same next samples, once with updates on and once with updates off. At the
  trained state, the updates cause:

  | task | share of heat caused by updates | source |
  |---|---|---|
  | T1 | +0.047 ± 0.003 at n = 3000; +0.048 at n = 2700 | `an/diag_thermo_posthoc.json`; `an/review_thermo_d2_t2t3.json` |
  | T2 | −0.016 at n = 2700 | `an/review_thermo_d2_t2t3.json` |
  | T3 | +0.030 at n = 2700 | `an/review_thermo_d2_t2t3.json` |

- **At the start, learning *lowers* the heat:** by 34%, 19% and 58% on T1, T2 and T3.
- **The booked split misleads.** W_clamp = 1.27 Q and W_param = −0.28 Q. The sign of W_param is set
  by where in the cycle the update is applied. It is not "learning heat" (`an/thermo.md` §5).
- **Consequence.** Any "bits per k_B" for A1_replica is essentially bits per unit of data-injection
  relaxation.

### 5.2 One body vs replica: the "70×" efficiency is apparatus, not physics

**Arithmetic on T1.** A1_onebody reaches efficiency 0.164 against A1_replica's 0.00228: 71.8×, for
86% of the bits at 1/83.8 of the heat. On T2 the heat ratio is 29.4×, the onebody gets 51% of the
bits and the efficiency ratio is 15×. On T3 the ratio is undefined, because both score about 0
(`an/thermo.md` §3.1). Paired, the replica beats the onebody by +0.059 bits on T1 (z 2.19) and
+0.063 on T2 (z 3.84) (`an/stage1_report_checks.json`, `onebody_vs_replica`).

**Corrected decomposition** (`an/thermo_review.md` items 1–4):

- **Per chain-time, not per chain.** The onebody runs each chain for 2 time units per sample; each
  replica chain runs 1.
  - At the frozen configurations, efficiency per chain-time is 0.328 (onebody) against 0.146
    (replica): 2.25×.
  - The heat ratio decomposes as 32 clamped + free pairs × 2.62. It does not decompose as
    "64 chains × 1.31".
- **Withdraw "the replica is the more heat-efficient body per chain at matched settings".**
  - That was a unit artifact.
  - At equal apparatus (onebody against a replica with R = 1), the onebody books less heat in 6 of
    6 pairs (0.54–0.80×) with at least as many bits.
- **But the onebody has an unbooked entropy cost.** Each injection overwrites visible phases that
  have just thermalised.
  - The ceiling on the removed entropy is 2.1–2.4 nats per sample, against 1.48–1.57 k_B of booked
    heat per sample (`an/review_thermo_reset_entropy.json`).
  - Charging the ceiling cuts the 71.8× to about 28×.
  - **Which body is more efficient per unit of apparatus cannot be decided from these data.**
- **Chain count and coupling scale are not separable.**
  - The chain-count factor is 3.4× at candidate 50 but 42× at candidate 39.
  - Coupling scale is partly an outcome of the replica count (rms vis–hid coupling 0.41, 0.24 and
    0.10 at R = 1, 4 and 32).
- **More chains do buy bits.** Within the replica, going from 2 to 64 chains raises val bits by
  +0.084 and +0.062, in 6 of 6 seeds.

**What stands.** The 70× measures apparatus size and coupling scale, not the physics of learning. It
is still at least 28× after the unbooked term is charged.

### 5.3 G vs A1 at matched heat

- **"Heat alone does not buy predictive information" is well supported.**
  - G at matched heat is below the prior on every task.
  - H and I_frozen dissipate heat and get negative bits.
  - I_shuffled uses the same rule and body on structure-free data. It dissipates 0.46, 0.79 and 0.42
    of A1's heat per observed sample and gets −0.11 to −0.29 bits.
  - Sources: `an/thermo.md` §4.2; `an/thermo_review.md` item 9.
- **"The contrast direction does buy it" needs two qualifiers.**
  - It holds only on data with joint structure. On T3 held-out it buys nothing.
  - Matched heat mostly matches injection dissipation, which G reaches by rescaling its couplings.
    It does not match learning dissipation.
- **E does not belong among the heat-without-bits arms.** It has the most bits of any arm with a
  ledger, and those bits come from an unbooked digital readout (`an/thermo_review.md` item 7).

### 5.4 Goldt–Seifert: the bound cannot be tested with these numbers

Five reasons (`an/thermo.md` §6):

1. **The numerator is the wrong quantity.** Test bits are a signed predictive score, not a mutual
   information.
2. **The heat comes from the wrong subsystem.** It is the phases' heat. The couplings change by
   deterministic off-body updates that have no heat channel.
3. **ΔS_sys is unmeasured.**
4. **About 95% of the heat is the cost of presenting data.**
5. **The runner's efficiency is unbounded.** C's per-chain value is 1.35–3.82 with nothing violated.

**Only an order-of-magnitude statement is possible.**

- Exported entropy is 6.6e3 to 9.1e6 Landauer bits.
- What the parameters could know about the prototypes is at most about 96 bits.
- So any bound of the Goldt–Seifert form would hold with margins of 10^1.8 to 10^5. Those margins
  are set by injection and chain count, so they say nothing about learning.

**The review adds two caveats** (`an/thermo_review.md` item 8):

- The 96 bits bounds information about the prototypes, not about the training sample. The onebody's
  margin would close at about 19 bits per parameter.
- Only the phase part of ΔS_sys was bounded.

### 5.5 Metrics not to use

- **`efficiency_gain` (per unit of gain over the untrained state) misranks the arms.** H and
  I_shuffled rank above A1 on T1, because the init-0.5 body starts confidently wrong
  (`an/thermo.md` §7).
- **No cross-family efficiency.** D and F have no ledger. E's ledger omits its trained readout. The
  only shared currency is simulation CPU time (`an/fairness.md` §3).

---

## 6. Bug hunt

**Verdict: no implementation defect.** The adversarial review confirmed this. **No preregistered
verdict is provisional.** Sources: `an/bughunt.md`; `an/review_bughunt_adversarial.md`.

**Confirmed.**

- **Bit-exact reproduction.** Retrained A1 reproduces the frozen seed-0 test bits exactly, for
  example T3 0.04690600506907796.
- **Exact tracking on tiny worlds.** At n_hid 1, the run's A1 code tracks an exact-statistics
  learner:
  - within 0.035 KL bits at every checkpoint;
  - through both world switches of a tiny T2.
- **Predict protocol converged.** A 40× longer protocol changes T3 held-out val only from −0.015 to
  −0.006.
- **Hidden-unit handling.** Signs and indexing agree by derivation and numerically, to 1e-14.
- **T2 selection.** The account of how T2 selection worked is exact.

**Corrections to the bug hunt's supporting arguments.**

- **"The estimator does not limit A1" holds only for T3 held-out.**
  - The preregistered precise arm B beats A1 on T1 (+0.063, 3 of 3 seeds), T2 (+0.025) and T3
    in-distribution (+0.070).
  - The near-exact learner d8 fits in-distribution worse than A1, so it cannot adjudicate.
- **The T3 mechanism is open** (§4.5).
- **"No PCD lag" is overstated.**
  - The d7 test rules out lags above about 0.07 rms only; lags as large as the mean update are not
    excluded.
  - It left out an unreported cos(mean used, mean true) of 0.751.
  - It does refute the earlier d6 lag of 0.11–0.28.
- **Full-scale gradient check.** 6.7% (T3) and 7.9% (T1) of parameters have \|z\| > 3, against
  0.27% if unbiased. This is either estimator bias or noise in the reference, and it is unresolved.
- **Wrong statistical unit.** The paired SEs used items as the unit. On T3, A1 − B has a seed SE of
  0.036, not 0.006, and A1 − C has a combination-cluster SE of 0.098, not 0.027.

**Why none of this makes a verdict provisional.**

- **The residual estimator effects are small next to the rule-4 and rule-2 gaps.**
- **B_precise, the better estimator, fails the same comparisons.** It scores T2 0.155 and T3 0.010
  against D 0.632 / 0.318 and C 0.307 / 0.260.
- **The only verdict an estimator upgrade could plausibly move is rule 2 on T1,** where B beats C
  by +0.097. The prereg reads rule 2 on A1_replica, so that is a question for a re-run, not a
  correction.

---

## 7. The most important surprises

1. **On T3, fixed oscillator reservoirs with a trained readout (E) composed best:** 0.427 and 0.411
   bits, 57–59% of the fair ceiling. That is ahead of backprop D (0.318) and the Gaussian twin C
   (0.260); the learning oscillator scored 0.000.
   - **Much of E's edge is not the reservoir.** It comes from a direct linear path from the raw cue
     into a readout trained on the test mask. A linear softmax on the raw cue alone scores 0.317 and
     0.381 on T3 held-out val (`an/bughunt.md` §3), and `D_linear_task` scores 0.339 on test
     (`an/fairness.md` §2.1).
   - **Some of it survives parity.** With random masks and the direct path kept, E still beats A1
     by about 0.19 (z ≈ −4). An E_signed candidate with no direct input reached 0.502
     in-distribution val (`an/fairness_review.md` C1).
   - **What this suggests.** On this task, discriminatively trained additive readouts carry a
     factorising bias that transfers to unseen combinations. Faithful generative models of the
     training joint do not (A1, F, train-world Bayes).
   - **What it does not show.** Whether the reservoir body adds anything beyond the linear cue path
     is untested.
2. **Periodicity is not neutral; it is worse.** With the same rule, the non-periodic twin beats A1
   on T2 and T3 by 0.18 and 0.26 bits. It is also 9–28× more efficient per chain.
3. **The heat is almost all data injection.** Learning adds about 5% at the trained state, and less
   than nothing early on. Heat savings from prior training appear with any history, including
   structure-free noise, and are largest for the least structured history.
4. **More data helps A1 on T3 held-out while its mass on the held-out combinations falls.**
   - Held-out val rises by +0.135 between 3000 and 9000 samples.
   - The simple "it learned to exclude them" account is wrong.
   - The gap to C does not close.
5. **Raw forgetting rewards not learning.** A1_onebody "forgets 0.63 bits less than D" because it
   learned 0.27 bits less A. The preregistered forgetting metric needs normalising.
6. **Two controls in the design are structurally unfailable as built:**
   - H, because it has no bias channel (§3.2);
   - the spectrum and time-constant nulls, because they keep the trained bias and start far below
     the prior (§3.7).

---

## 8. Recommended next steps

### 8.1 Stage-2 go/no-go

**NO-GO for stage 2 and stage 2T.**

- **The design gates both on stage 1 passing** (§7: "only if stage 1 passes"; §3: "stop at the
  first stage that fails").
- **Stage 1 fails on substance:**
  - rule 4 fails on every task;
  - periodicity is decorative on every task;
  - retention is absent;
  - the thermodynamic clauses are untestable with this ledger.
- **Scaling up would not address any of these.** Stage 2 means 64–256 oscillators, Stuart–Landau
  amplitudes and learned ω.
- **Record the finding.** Per design §6, rule 4: "A1 losing to D, E and F on every task refutes the
  thesis at this scale; record that as a finding." It is met on T1 and T2, with the T3 tie
  described in §3.5.

### 8.2 Minimal robustness re-runs (still stage 1)

Declare each one in a separate note *before* running it. Each applies to all arms and keeps KV as
the strongest null. Choose nothing using this run's test data. Sources: `an/fairness.md` §4, as
amended by `an/fairness_review.md` §4.

1. **World seeds.** Run ≥ 3 world seeds for A1, C, D, E and F on T2 and T3, with selection per world.
   On T1, run ≥ 10 world seeds for A1 and C, but only once rule 2 has:
   - an effect-size margin fixed in advance, because the current rule flips by sample size alone;
   - the paired seed SE;
   - random-effects pooling over worlds.
2. **Rule 4 parity.**
   - **D and E:** mask-agnostic, with several masks per sample.
   - **E's direct path:** either keep it, or also remove A1's visible–visible bonds. Do not drop it
     from E alone.
   - **D's size:** report matched hidden width as well as matched parameter count.
   - **Memory:** one byte rule for everyone's learning-time state (A1's chains, D's Adam state, F's
     table), at 8 bits per parameter, with F choosing its own bandwidth.
3. **T2 readout.** Declare whether rule 4 reads A′ (then select on A′ val) or all four eval points.
   Normalise forgetting by what was learned, for example the retention fraction r.
4. **Rule 6, clause 2.**
   - Define the relearn-A reference exactly, and include relearn-A and B-from-scratch segments in
     the protocol.
   - Add a structure-free-history control (shuffled or uniform history).
   - Use segments long enough for the heat per sample to reach steady state, or report the heat
     time course.
5. **Rule 3.**
   - Preregister a margin.
   - Add a genuinely exact-gradient reference on a tiny configuration where it is computable; B is
     not one.
6. **Rule 7.** Use a bias-matched readout: H against the uniform predictor and against a bias-free
   A1. Alternatively, give H a working bias channel, and run it at r*.
7. **Thermodynamics, before any efficiency claim.**
   - Subtract a frozen-body counterfactual at A1's own configuration.
   - Book the onebody's reset entropy.
   - Use an information numerator, such as the exact KL decrease on tiny configurations.
   - Give the couplings a booked heat channel before invoking Goldt–Seifert.

### 8.3 Questions worth registering separately, labelled as new

- **Does a fixed oscillator body add anything to a readout's composition?** Compare E against a
  linear readout on the raw cue, at mask parity and with matched direct paths. This is a new
  hypothesis prompted by §7.1. It is not a rescue of A1.
- **Is the T3 held-out deficit a matter of sample count or of inductive bias?** Run A1 against C on
  longer streams across world seeds. The single-world curve so far shows a flat gap.

### 8.4 What not to do

- **Do not change the tasks after the fact to rescue the treatment.** Specifically:
  - no block-local cues as the T3 endpoint;
  - no switch of the T2 headline or selection target, and no reporting of candidate 39's 0.281 as
    the result;
  - no "harder T1" that has not been declared first.
- **Do not tune or re-select on this run's test data.**
- **Do not cite these as evidence for the thesis:**
  - the 71.8× onebody efficiency, `efficiency_gain`, or any cross-family efficiency;
  - the B-segment heat saving, which is content-free, not retention;
  - the intervention nulls;
  - H's T1/T2 result as confirmation of `one_drift_forbids_two_distinct_targets`;
  - anything about the Goldt–Seifert bound.
- **Do not drop E's direct input path unless A1 loses its visible–visible bonds too.**
- **Do not run the ≥10-world rule-2 check without a margin fixed in advance.**
- **Do not start stage 2 or 2T.**

---

## Appendix A. Corrections applied from the adversarial reviews

| original claim | corrected reading | review |
|---|---|---|
| Rule 7 PASS confirms target-blindness | Passes by wording but is uninformative; any bias-free learner is ≤ 0 | `an/review/review_rules.md` 1 |
| A1's B-segment heat drop matches G's, so it is the schedule, not learning | G matches A1 by construction; I_frozen shows no drop, I_shuffled does | `an/review/review_rules.md` 2 |
| D2: rule 6 clause 2 "would fail" | Not evaluable; the answer depends on the reference; 32% relearn saving in heat (confounded by history length; §4.3) | `an/review/review_rules.md` 3 |
| Information lives in learned eigenvectors | Withdrawn; the nulls could not fail | `an/review/review_rules.md` 4 |
| Rule 3 "close", so the substrate is the limit | Attribution dropped; B is PCD, not the exact gradient | `an/review/review_rules.md` 5 |
| Rule 4 refutation read on T2/T3 only | Also holds on T1; T3 loss to matched F is fragile (p 0.073) | `an/review/review_rules.md` 6 |
| "A1 beats I_shuffled" on every task | Not on T3 (z 1.77) | `an/review/review_rules.md` 7 |
| Rule 6 FAILS | INCONCLUSIVE; clause 1 met on point estimates (onebody decisively) only because A1 learned less; clause 4 of the thesis unsupported | `an/review_continual_adversarial.md` 1 |
| The oscillator body retains the least | True for the replica only; onebody r 0.259 > D 0.204 (not reliable) | `an/review_continual_adversarial.md` 1 |
| "A1 ends lower than D" as fact | z −1.1, 2 of 3 seeds; not established | `an/review_continual_adversarial.md` 2 |
| Heat saving is one-off and specific to init 0.5 | Slow transient over the whole segment; also at init 0.1 (0.632); content-free confirmed and stronger | `an/review_continual_adversarial.md` 3 |
| Block-local test shows compositional parts | Could not have failed; shows only within-block structure | `an/review_continual_adversarial.md` 4 |
| A1 loses to F on T3 | A tie with full F; a fragile loss to matched F | `an/review_continual_adversarial.md` 5 |
| Forgetting grows with learning rate | Confounded with n_hid; one clean pair only | `an/review_continual_adversarial.md` 6 |
| At matched settings the replica is more heat-efficient per chain | Unit artifact; per chain-time and at equal apparatus, the booked data favour the onebody | `an/thermo_review.md` 1 |
| (new) Onebody reset entropy | An unbooked ceiling of 2.1–2.4 nats/sample makes the per-body direction undecidable; 71.8× → ~28× | `an/thermo_review.md` 2 |
| The 70× is almost entirely chain count | Interaction-dominated (3.4× or 42×); coupling scale depends on R | `an/thermo_review.md` 3 |
| Bits barely move with chain count | Within the replica, 2 → 64 chains gives +0.06 to +0.08, 6 of 6 seeds | `an/thermo_review.md` 4 |
| Rule 5 tests learning on all tasks | Untrained A1 nearly passes on T1/T3; T2 is the informative task; z values are t(2) | `an/thermo_review.md` 5 |
| E dissipates without matching bits | Misfiled; E has the most bits of any arm with a ledger | `an/thermo_review.md` 7 |
| GS margin 10^1.8 to 10^5 | Depends on the numerator; the parameter part of ΔS_sys is omitted | `an/thermo_review.md` 8 |
| I_shuffled heat per sample 57.7 | 59.0 (2936 observed samples) | `an/thermo_review.md` 9 |
| T3 failure = ML fit of the training world; persists under exact gradients | Not supported at full scale; mechanism open | `an/review_bughunt_adversarial.md` 1 |
| Paired SEs ±0.006 / ±0.027 | Seed SE 0.036; combination-cluster SE 0.098 | `an/review_bughunt_adversarial.md` 2 |
| The estimator does not limit A1 | Only on T3 held-out; B wins on T1, T2 and T3 in-distribution | `an/review_bughunt_adversarial.md` 3–4 |
| No PCD lag detectable | No lag above ~0.07 rms; cos(mean used, mean true) 0.751 | `an/review_bughunt_adversarial.md` 5 |
| Gradient bias confined to hidden bonds | Shown on the tiny world only; full-scale \|z\| excess unresolved | `an/review_bughunt_adversarial.md` 6 |
| Tiny exact optimum; worse with capacity | Not fully converged; "worse with capacity" not supported; held-out negative in every run | `an/review_bughunt_adversarial.md` 7 |
| E parity: A1 ≥ E on T2, ties on T3 | Needs two handicaps on E; with only the mask asymmetry removed, E still wins on T3 (z ≈ −4) | `an/fairness_review.md` C1 |
| D ties A1 on T2 at matched size | Uses the handicapped D; with 15 masks D leads by 0.164 (z −3.1); task-mask value ≤ 0.085 / 0.187 / 0.127 | `an/fairness_review.md` C2 |
| F ties at equal all-in bytes; 8-bit margins 0.47 / 0.33 / 0.18 | The byte rule was asymmetric; at 8 bits (tested lossless for A1) with F auto-bandwidth: +0.036 / +0.102 / −0.007 | `an/fairness_review.md` C3 |
| Rule 2 T1 not robust over worlds | Marginal but holds under 3 of 4 pooling rules; 0 of 5 worlds cross 2 with the paired SE | `an/fairness_review.md` C4 |
| Unpaired seed SE | Seeds are paired; rule 3 on T2 is z 5.2, not 1.2 | `an/fairness_review.md` C5 |
| H is the uniform predictor | Not on T3 or on T2 A after A (seed 0) | `an/fairness_review.md` C6 |

## Appendix B. Files

- **Frozen inputs (read-only):**
  - `results/stage1_main/stage1_T{1,2,3}_ts0_n3000_k4_s3_20260922_151526{.json,_items.npz}`
  - `results/stage1_main/run.log` (`MAIN_EXIT=0`)
  - `results/stage1_kv_matched/stage1_T{1,2,3}_ts0_n3000_k4_s3_20260922_161312{.json,_items.npz}`
  - `results/stage1_kv_matched/run.log` (`KV_EXIT=0`)
- **Preregistration and hashes:** `PREREG_STAGE1_RUN.md`, `results/prereg_hashes_stage1.txt`.
- **Analyses and reviews in `an/`:**

  | analysis | review |
  |---|---|
  | `rules.md` | `review/review_rules.md` |
  | `continual.md` | `review_continual_adversarial.md` |
  | `thermo.md` | `thermo_review.md` |
  | `bughunt.md` | `review_bughunt_adversarial.md` |
  | `fairness.md` | `fairness_review.md` |

  Each report lists its own scripts and outputs.
- **This report:** `an/STAGE1_RESULTS.md`.
  - Cross-check script: `an/stage1_report_checks.py`. It is read-only and runs no learner.
  - Outputs: `an/stage1_report_checks.json` and `an/stage1_report_checks_stdout.txt`.
