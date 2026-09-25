# Adversarial review of `results/analysis/rules.md`

*POST-HOC review, 2026-09-22. Paths are relative to `negentropy_loop/`.*

**Sources for every number below:**

- `results/analysis/review/review_recompute.py` recomputes from the frozen npz and JSON with its own
  code; it does not import `rules_analysis.py`. Output is in `review_recompute_output.txt` and
  `review_recompute.json`.
- `results/analysis/review/review_diag.py` is an EXPLORATORY/POST-HOC run: 4 processes, 182 s wall,
  frozen selected hyperparameters, no selection. Output is in `review_diag_output.txt` and
  `review_diag.json`.
- `results/analysis/review/review_integrity.txt` holds the hash checks.

## Verdict on the review target

- **The arithmetic is right.** Every headline and rule number reproduces from the npz files.
- **The integrity claims hold:**
  - the prereg hashes match (18/18);
  - the frozen snapshot is unchanged (64/64 OK after my runs) and the tree listing is identical;
  - the gate maximum closure_rel is 2.35e-3;
  - the test suite ran 27 tests, OK, at 15:12:54, after the last source edit at 15:03:17.
- **Four verdicts stand:** gate PASS, rule 5 PASS, rule 2 "decorative on T1–T3", and rule 4 FAIL.
- **Five readings need correcting**, and one verdict (rule 7) is uninformative as scored. See below.

## Recomputed (confirmed)

| quantity | recomputed | rules.md |
|---|---|---|
| **Rule 5, T1: A1 − G** | +3.092 bits | same |
| SE item / seed / combined | 0.069 / 0.543 / 0.547 | same |
| z | 5.65 | same |
| two-way bootstrap 95% | [+2.09, +3.91] | — |
| seed-level t(2) | p = 0.029 | — |
| Q_G/Q_A1, from the per-seed `thermo` (independent of the `checks` block) | 0.9967, 1.0012, 1.0010 | same |
| **Rule 2: A1 − C** | +0.034 (2 SE 0.065), −0.178 (z −7.3), −0.260 (z −6.0) | same |
| T1 bootstrap 95% | [−0.025, +0.091] | — |
| **Rule 4: A1 − X** (T2 and T3, all 10 cells) | identical to rules.md, e.g. T2 vs D −0.503 (z −12.9) | same |
| **Rule 6, clause 1: A1 − D forgetting** | −0.079, SE 0.068, z −1.15 | same |
| t(2) | p = 0.275 | — |
| bootstrap 95% | [−0.193, +0.048] | — |

**Unit of analysis.** Pairing on the 600 shared items, with a quadrature seed term, is sound. It
counts the residual item×seed variance twice (σ_e²/1800 twice), so it errs conservative.

## Corrections

**1. Rule 7's PASS could not have failed on T1, the task of record.** It is uninformative, not a
confirmation.

- **Why the bar is structural.** H's bias update is multiplicative in R0(h), and h starts at 0
  (`negloop/learners/osc_nulls.py`, `_clr_update`). So h ≡ 0 always, and H cannot learn the
  marginals that the prior carries.
- **The treatment rule itself clears no better without a bias.** A1_replica trained with
  `bias=False` at the frozen T1 hyperparameters scores:
  - test: −0.080, −0.082, −0.086;
  - val: −0.216, −0.210, −0.205.
- **A1's own trained couplings do no better.** With h zeroed at predict time, A1 scores −0.41,
  −0.50 and −0.48 on test (`review_diag.json`, key `r7`).
- **So "test bits ≤ 0 against the prior" holds for any bias-free learner of this family.** A1 still
  gains 0.66 bits over the uniform predictor this way.
- **The informative comparison is bias-matched.** H scores −0.739, uniform −0.740 (H − uniform
  +0.0006), and bias-free A1 about −0.083. Read that way, H extracts no coupling information where the
  contrast rule extracts about 0.66 bits.
- **Other points:**
  - On T3, the upper bound with t(2) on the 2-df seed term is +1.08, not −0.088.
  - rules.md flagged the collapse, but kept an unqualified PASS in the table and the summary.

**2. The segment-heat argument uses a control that matches by construction.** This affects rule 6
clause 2 and D2.

- **G cannot disagree with A1 here.** G rescales its parameters each sample so that its cumulative
  Q_bath tracks a shadow A1 (osc_nulls.py lines 58–65 and 341–350). G's Q_B/Q_A per seed is 0.725,
  0.610, 0.811 against A1's 0.713, 0.610, 0.792: \|diff\| ≤ 0.018, r = 0.99993.
- **The valid controls contradict "a property of the injection-work schedule, not of learning":**
  - I_frozen shows no drop (1.02, 1.30, 0.91);
  - I_shuffled drops (0.68, 0.63, 0.74).
- **So the drop needs parameter updates, but not the task's correlations.**
- **Order-swap check (`review_diag.json`, key `d2c`).** A fresh body learning A *after* B, with no
  prior A, costs 45,414, 49,142 and 33,717 (mean 42,758). That is about the same as B after A
  (42,050), while first segments cost about 60k (Q_A 60,312, B from scratch 58,824).
- **"Not evidence of reuse" survives, but on this evidence and I_shuffled, not on G.**

**3. D2's "clause 2 would fail" depends on the reading, and it hides a savings effect.**

- **Relearning A is cheaper than learning A after B from scratch**, in 3 of 3 seeds:

  | seed | relearn-A (A seen before) | A after B, no prior A |
  |---|---|---|
  | 0 | 35,538 | 45,414 |
  | 1 | 25,310 | 49,142 |
  | 2 | 26,444 | 33,717 |
  | mean | **29,097** | **42,758** |

  That is 32% cheaper on the same 1000 samples.
- **A1 therefore keeps latent A structure in heat terms**, although its A val bits after B are −1.56
  to −1.65. This qualifies "catastrophic interference in both directions" and "neither retains A":
  both are true for bits, not for dissipation.
- **The readings disagree:**
  - The claim (§0, clause 4) presumes A is *retained* while B is learned. No seed retains A, so the
    literal "Q_B with A held < Q_relearn-A" (42,050 against 29,097) does not test it.
  - The design's §5 endpoint reading, "B with and without A held", gives 42,050 against 58,824. That
    would "pass", but it is the same first-versus-second-segment effect as in item 2.
- **Correct wording:** clause 2 cannot be evaluated as intended. The label "Q_B with A held" should
  read "Q_B after A".

**4. The intervention nulls cannot fail, so the "Reading" bullet overreaches.**

- **The nulls keep the trained h** (interventions.py, lines 9–11 and 61).
- **They score at or below A1's own untrained body:**

  | task | spectrum null | time-constant null | A1 untrained |
  |---|---|---|---|
  | T1 | −1.10 | −1.53 | −1.71 |
  | T2 | −1.03 | −0.94 | −0.85 |
  | T3 | −1.42 | −1.77 | −1.02 |

- **A1's selected init_scale is 0.5 on every task**, and its trained \|K\|_F stays near its initial
  value (T1 8.69 → 10.07; T2 5.21 → 4.82).
- **So "trained − null" is roughly "trained − random init".** On T3, A1 holds −0.000 bits yet "beats"
  the nulls by 1.42 and 1.77 bits.
- **Drop** "the information lives in its learned eigenvectors, not in its coupling spectrum or its
  relaxation time scale".

**5. Rule 3's "close, which points at the substrate" is offered without evidence.**

- **B is not the draft's "exact KL gradient".** It is the same persistent-chain (PCD) estimator with
  8× the chains and longer windows. It shares A1's free-chain mode-mixing risk (ARCHITECTURE §9, risk
  1), so B ≈ A1 cannot separate substrate from estimator bias.
- **The cited corroboration uses a different configuration.** ARCHITECTURE §8 (B 0.271 against A1
  0.268) is at the default hyperparameters. At the selected configuration, the frozen selection runs
  give B − A1 = +0.046 on T1 val (0.368 vs 0.322) and +0.104 on T3 in-distribution val (0.356 vs
  0.252). These are one learner seed each.
- **T3's "1.5% of the gap closed" is a floor.** Both arms are at about 0 on held-out combinations
  (A1 −0.000, B +0.010).
- **Keep INCONCLUSIVE; drop the substrate attribution.**

**6. Omission and fragility in rule 4's refutation clause ("on every task").**

- **T1 was not read.** There, A1 loses to all five comparators:

  | comparator | A1 − X | z |
  |---|---|---|
  | D | −0.133 | −5.1 |
  | E_signed | −0.079 | −3.1 |
  | E_pos | −0.063 | −2.5 |
  | F full | −0.223 | −7.9 |
  | F memory-matched | −0.192 | −6.8 |

- **T3's only F loss is fragile.** Against memory-matched F it is −0.099 with z_comb −2.41, but the
  seed-level t(2) is −3.48 (p = 0.073), with bootstrap [−0.175, −0.029]. Against full F it is a tie.
- **The rule 4 FAIL itself is robust**, because a tie already fails "A1 > F".

**7. Minor points:**

- **2-df seed SE read as normal.** Rule 5 on T3 has t(2) p = 0.054. The claims "PASS under every SE
  definition" and "upper bound ≤ 0 on every task" hold only under the prereg's normal 2-SE
  convention. T1 survives the stricter test.
- **§6's "A1 learns: beats … I_shuffled"** is false on T3: +0.240, z 1.77, with A1 at −0.000 bits.

## Net corrected verdicts

| rule | verdict |
|---|---|
| Gate | PASS |
| Rule 5 | PASS (T1; a low bar) |
| Rule 7 | PASS by wording, but **uninformative**: the bar is structurally unfailable without a bias |
| Rule 2 | decorative on all 3 tasks |
| Rule 3 | INCONCLUSIVE, with no substrate attribution |
| Rule 4 | FAIL; the refutation holds on T1 and T2, partly on T3 |
| Rule 6 | INCONCLUSIVE; clause 2 is **not evaluable** rather than "would fail"; relearn-A savings of 32% |
