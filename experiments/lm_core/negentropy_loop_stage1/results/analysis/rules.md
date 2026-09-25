# Stage-1 decision rules, read with paired statistics

*Post-hoc reading of the frozen stage-1 run against `PREREG_STAGE1_RUN.md`. Written 2026-09-22.*

All paths are relative to `negentropy_loop/`, which is
`/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/89541405-bcd3-4b07-922d-bb4d6b4daa5d/scratchpad/negentropy_loop/`.

**Where the numbers come from:**

- `results/analysis/rules_analysis.py` computes every number below from the frozen JSON and npz files. Its
  full output is in `results/analysis/rules_analysis_output.txt`, and the machine-readable version is
  `results/analysis/rules_stats.json`.
- The section **Exploratory diagnostics** comes from `results/analysis/diag_exploratory.py`, with
  output in `diag_exploratory_output.txt` and `diag_exploratory.json`.
  - It is labelled EXPLORATORY/POST-HOC.
  - It used 4 processes and ran for 85 s of wall time.
  - It used validation sets only, and made no choice of hyperparameters.
  - None of its output changes a preregistered verdict.

**Frozen inputs:**

- `results/stage1_main/stage1_T{1,2,3}_ts0_n3000_k4_s3_20260922_151526{.json,_items.npz}`
- `results/stage1_main/run.log`
- `results/stage1_kv_matched/stage1_T{1,2,3}_ts0_n3000_k4_s3_20260922_161312{.json,_items.npz}`
- `results/stage1_kv_matched/run.log`

## 0. Integrity checks, run before any rule was read

| check | result |
|---|---|
| `results/prereg_hashes_stage1.txt` against the current files | **18/18 OK** (the prereg, `run_stage1.py` and all 16 `negloop/` files) |
| npz per-item means against JSON `test.bits` | max abs difference 4.7e-9 (main run), 1.1e-9 (KV run) |
| Failed final jobs | 0 of 108 |
| Null draws that errored | 0 of 54 |
| Test sets identical across the two runs | Bayes test bits are equal (T1 0.68103, T2 0.84437, T3 0.71990) |
| Frozen tree untouched by this analysis | mtime and size listing identical before and after (`frozen_tree_before.txt` against `frozen_tree_after.txt`) |
| Re-running A1/H at their frozen seeds reproduces Q_bath | 12 of 12 runs with \|dQ\| = 0 (the 9 H runs and 3 A1_replica runs in D1 below); the T2 segment heats also match |

## 1. Statistical unit

Every arm, seed and run is scored on the **same 600 test items**: a single task seed of 0, with the
same predict random number generator per learner seed shared by all arms. Arm differences are
therefore paired per item. For arms A and B:

- **d_{s,i} = bits_A − bits_B**, for seed s and item i.
- **D** = the mean over items of (the mean over seeds of d_{s,i}). This equals the difference of the
  headline means.
- **SE_item** = sd over items of the seed-averaged d_i, divided by √600. It covers test-item sampling
  and is paired.
- **SE_seed** = sd over the 3 per-seed mean differences, divided by √3. It covers learner-seed spread,
  including training and the predict RNG, and has 2 degrees of freedom.
- **The primary SE is SE_comb = √(SE_item² + SE_seed²)**, and z = D / SE_comb.

**Why this unit.** The prereg does not define "standard error".

- Items are the shared unit, so pairing on them removes item difficulty. That difficulty is large
  here, because arms share hard items.
- The item SE alone ignores the fact that learner seeds genuinely differ. G, for example, has a
  seed sd of 0.93 bits on T1.
- The seed SE alone rests on 2 degrees of freedom.
- The quadrature sum is therefore the conservative choice.

**Robustness.** Every verdict was also checked under SE_item, SE_seed and the prereg-literal
**unpaired** combined SE, √(SE_A² + SE_B²), where each arm's SE itself combines item and seed
terms. Only one verdict depends on the choice of SE, and it is flagged where it occurs (rule 3).

**Scope.** There is 1 world seed and 3 learner seeds. The design draft asked for 10 world seeds, so
every statement here holds for world seed 0 only.

## 2. Verdicts

| Rule (prereg wording) | Verdict | Deciding numbers |
|---|---|---|
| **Instrument gate:** closure_rel < 1e-2 for every oscillator arm, and the validation tests pass | **PASS** | Max closure_rel is 2.14e-3 over all 90 final oscillator ledgers (T1 E_reservoir_pos) and 2.35e-3 over the selection runs (T1 B_precise). `results/integration/test_suite_final.txt` shows 27 tests, OK. |
| **Rule 5:** A1 − G > 2 combined SE at \|Q_G/Q_A1 − 1\| < 0.05 | **PASS** (T1, the task of record; also T2 and T3) | T1: +3.092 bits, SE 0.547, **z = 5.65**, with \|Q_G/Q_A1 − 1\| ≤ 0.0033. T2: +0.679, z 11.5. T3: +1.981, z 4.07. |
| **Rule 7:** H test bits ≤ 0 against the prior | **PASS** (T1, T2, T3) | H scores −0.739, −0.426 and −1.108. The upper 2-SE bounds are −0.682, −0.375 and −0.088. |
| **Rule 2:** periodicity is decorative on a task when C ≥ A1 − 2 SE | **FAIL: periodicity decorative on T1, T2 and T3** | A1 − C is +0.034 (2 SE = 0.065), −0.178 (z −7.3) and −0.260 (z −6.0). |
| **Rule 3:** B against A1 ("wide margin": the rule is the bottleneck; "close": the substrate is) | **INCONCLUSIVE**: no margin was preregistered. The post-hoc reading is "close". | B − A1 is +0.063 (z 7.3), +0.025 (z 5.2) and +0.011 (z 0.3). B closes 24%, 3.5% and 1.5% of A1's gap to Bayes, while dissipating 16.5×, 18.0× and 12.6× A1's heat. |
| **Rule 4:** on T2 and T3, A1 ≥ D and A1 > E and F | **FAIL** | T2: A1 is below all five comparators by 0.36–0.50 bits (z −7.2 to −12.9). T3: A1 is below D, both E arms and memory-matched F by 0.10–0.43 (z −2.4 to −9.6), and ties full F (−0.011, z −0.27). |
| **Rule 6:** A1 forgetting < D forgetting, *and* marginal dissipation for B < relearn-A | **INCONCLUSIVE** (cannot PASS) | Forgetting A1 − D = −0.079 bits, SE 0.068, z −1.15. Clause 2 was not measured by the frozen protocol; an exploratory measurement says it fails in 3 of 3 seeds (see D2). |

## 3. Rule by rule

### Instrument gate (prereg: first-law closure plus the validation tests)

- **Closure.** closure_rel is below 1e-2 for every final and selection ledger of every oscillator
  arm, on all three tasks.
  - The oscillator arms are A1_onebody, A1_replica, B_precise, C_gaussian_twin, E_pos, E_signed, G,
    H, I_frozen and I_shuffled.
  - The largest final value is 2.14e-3 (T1 E_reservoir_pos). The largest selection value is 2.35e-3
    (T1 B_precise, candidate 50).
  - C's closure is about 1e-16.
- **Validation tests.** `results/integration/test_suite_final.txt` (mtime 15:12:54) reports "Ran 27
  tests … OK".
  - That run finished after the last change to any hashed source file: `negloop/learners/osc_nulls.py`
    at 14:35:54 and `run_stage1.py` at 15:03.
  - The hashes still match.
- **Integration check.** G's shadow A1 reproduces A1_replica's heat exactly: \|dQ\| = 0 on 9 of 9
  seed–task pairs (JSON `checks`).
- The prereg explains why the draft's "η ≤ 1" is not applicable, so it is not used.

### Rule 5: negentropy ≠ intelligence (A1_replica against G_heat_matched)

**Heat matching.** Q_G/Q_A1 per seed was:

| task | seed 0 | seed 1 | seed 2 |
|---|---|---|---|
| T1 | 0.9967 | 1.0012 | 1.0010 |
| T2 | 0.9987 | 1.0046 | 1.0035 |
| T3 | 0.9942 | 0.9969 | 0.9964 |

The largest \|Q_G/Q_A1 − 1\| is 0.0058, well inside the 0.05 limit.

| task | A1 | G | D (A1 − G) | per-seed D | SE_item | SE_seed | SE_comb | z_comb | z_unpaired |
|---|---|---|---|---|---|---|---|---|---|
| T1 | 0.420 | −2.672 | **+3.092** | +3.92, +2.07, +3.28 | 0.069 | 0.543 | 0.547 | **5.65** | 5.71 |
| T2 | 0.130 | −0.550 | +0.679 | +0.67, +0.60, +0.77 | 0.029 | 0.052 | 0.059 | 11.5 | 11.6 |
| T3 | −0.000 | −1.981 | +1.981 | +2.77, +1.10, +2.07 | 0.064 | 0.482 | 0.487 | 4.07 | 4.14 |

**Verdict: PASS**, under every SE definition, on all tasks and all seeds. T1 is the task of record
(prereg: "T1 can test … rule 5").

**Caveat: the bar is low.** G is confidently wrong. It scores far below the prior, and on T1 it
scores below its own untrained state (untrained −1.546, −1.258 and −2.334, the same as A1's
initialisation). It is also significantly worse than I_shuffled:

| task | G − I_shuffled | z |
|---|---|---|
| T1 | −2.56 | −4.6 |
| T2 | −0.26 | −5.0 |
| T3 | −1.74 | −4.5 |

Rule 5 therefore shows that heat alone buys no prediction. It does not show that A1 extracts much
from its heat.

Context comparisons, which are not rules:

| task | A1 − I_shuffled | z | A1 − I_frozen | z |
|---|---|---|---|---|
| T1 | +0.532 | 14.4 | +1.129 | 6.9 |
| T2 | +0.419 | 15.5 | +0.601 | 15.8 |
| T3 | +0.240 | 1.77 (below 2 SE) | +0.489 | 7.3 |

The draft's extra condition, that "G must store coherence", was not part of the prereg's fixed
wording and was not measured.

### Rule 7: native CLR (H_native_clr)

| task | H | per-seed | SE (item ⊕ seed) | upper 2 SE | H − uniform predictor | H − I_frozen |
|---|---|---|---|---|---|---|
| T1 | −0.739 | −0.745, −0.726, −0.746 | 0.029 | −0.682 | +0.0006 ± 0.0064 | −0.03 ± 0.16 |
| T2 | −0.426 | −0.429, −0.425, −0.423 | 0.026 | −0.375 | +0.0018 ± 0.0018 | +0.045 ± 0.027 |
| T3 | −1.108 | −0.574, −2.126, −0.625 | 0.510 | −0.088 | −0.613 ± 0.509 | −0.619 ± 0.489 |

**Verdict: PASS.** The mean is ≤ 0 on every task, every seed is ≤ 0, and the upper 2-SE bound is
≤ 0 on every task.

**Caveat: this is a weak confirmation of `one_drift_forbids_two_distinct_targets`.**

- **The uniform reference.** The uniform predictor, computed here from the rebuilt tasks with no
  training, scores −0.740, −0.428 and −0.495 against the prior. H is indistinguishable from uniform
  on T1 and T2 (within 0.002 bits).
- **Why: H's couplings decayed to zero** (see D1).
  - H's bias h is identically 0, because R0(0) = 0, so no marginal can ever be learned.
  - The selected coupling cost λ drove K toward 0. On T1, \|K\|_F fell from 5.2 to 0.012 and \|L\|_F
    from 6.0 to 0.15. On T2 the final \|K\|_F is ≤ 0.055.
  - Validation scores for H's candidates, against the uniform predictor on the same validation set:

    | task | uniform predictor (val) | H candidates (val) | selected |
    |---|---|---|---|
    | T1 | −0.800 | −0.798, −0.799, −0.800 (all three with λ 0.217), and −1.361 | −0.798, which is uniform |
    | T2 (mean of 4 eval points) | −0.605 | −0.598 to −0.603, and −0.562 | −0.562 |
    | T3 (in-distribution) | −0.451 | −0.440, −0.451, −0.451, and −0.185 | −0.185 |

    These uniform scores are in `rules_analysis_output.txt`. On T1, selection picked a
    near-collapsed body.
- **What this supports.** The data support "H carries no predictive information against the prior".
  On T1 and T2 they do *not* isolate target-blindness as the cause, because decay to K ≈ 0 plus
  h ≡ 0 would give the same score.
- **T3 differs.** H kept \|L\|_F ≈ 3.6–3.8 there. It scored 0.27 bits above uniform on
  in-distribution validation, still below the prior, and was confidently wrong on held-out test
  combinations (seed 1: −2.13). That is stored coherence without predictive information, which is the
  draft's rule-7 pattern, but on one task only.

### Rule 2: periodicity (A1_replica against C_gaussian_twin, per task)

| task | A1 | C | A1 − C | per-seed | SE_comb | 2 SE_comb | Decorative under comb / item / seed / unpaired SE |
|---|---|---|---|---|---|---|---|
| T1 | 0.420 | 0.386 | +0.034 | +0.070, +0.041, −0.008 | 0.032 | 0.065 | yes / yes / yes / yes |
| T2 | 0.130 | 0.307 | −0.178 | −0.168, −0.208, −0.156 | 0.024 | 0.049 | yes / yes / yes / yes |
| T3 | −0.000 | 0.260 | −0.260 | −0.204, −0.257, −0.319 | 0.043 | 0.086 | yes / yes / yes / yes |

**Verdict: FAIL.** Periodicity is decorative on every task.

- On T1, A1 does not beat C by the margin: z = 1.06, with one seed negative.
- On T2 and T3, the non-periodic twin beats A1 significantly.
- A1 and C selected the same hyperparameters on T1 and T2. On T3 their selections differed: C took
  candidate 1 (η 0.005, n_hid 6) and A1 took candidate 39.

### Rule 3: local rule (B_precise against A1_replica)

B and A1 selected **identical hyperparameters** on all three tasks, each from its own budget, so
only the estimator differs: 256+256 chains with 50+100 steps, against 32+32 chains with 25+25 steps.

| task | B − A1 | per-seed | SE_comb | z_comb | z_unpaired | A1's gap to Bayes | Fraction closed by B | Q_B/Q_A1 |
|---|---|---|---|---|---|---|---|---|
| T1 | +0.063 | +0.065, +0.070, +0.055 | 0.0087 | 7.3 | 1.36 | 0.261 | 24% | 16.5 |
| T2 | +0.025 | +0.024, +0.028, +0.024 | 0.0049 | 5.2 | 0.47 | 0.715 | 3.5% | 18.0 |
| T3 | +0.011 | −0.055, +0.016, +0.070 | 0.037 | 0.29 | 0.20 | 0.720 | 1.5% | 12.6 |

**Verdict: INCONCLUSIVE.** The prereg did not re-word rule 3, and the draft gives no number for a
"wide margin".

- **Descriptive (post hoc):**
  - On T1 and T2, B is reliably better, but only when the comparison is paired. Unpaired, it is
    within noise, and this is the one place where the choice of SE matters.
  - The improvement is small next to the remaining gap: B removes at most 24% of A1's shortfall from
    Bayes, at 13–18× the dissipation.
  - This reads as "close", so the bottleneck is the substrate or model family, not the noise of the
    estimator.
  - This agrees with ARCHITECTURE.md §8 (val: B 0.271 against A1 0.268).

### Rule 4: substrate value (T2 and T3 only)

The comparisons use the T2 contract test point, A′ after A′. Memory is listed per arm:

- A1_replica: 1248 B on T2 (it selected n_hid 6) and 2736 B on T3.
- D: 5152 B.
- E: 8344 B.
- F full: 21360 B.
- F memory-matched: 6096 B, made of 456 samples × 6 B plus the 3360 B score table that is not counted.

| task | comparator | comparator bits | A1 − X | SE_comb | z_comb | A1 > X? | X > A1? |
|---|---|---|---|---|---|---|---|
| T2 | D_backprop | 0.632 | −0.503 | 0.039 | −12.9 | no | **yes** |
| T2 | E_reservoir_signed | 0.507 | −0.377 | 0.039 | −9.7 | no | **yes** |
| T2 | E_reservoir_pos | 0.523 | −0.393 | 0.036 | −11.0 | no | **yes** |
| T2 | F_kv (full) | 0.554 | −0.424 | 0.040 | −10.7 | no | **yes** |
| T2 | F_kv (memory-matched) | 0.485 | −0.355 | 0.049 | −7.2 | no | **yes** |
| T3 | D_backprop | 0.318 | −0.319 | 0.036 | −8.9 | no | **yes** |
| T3 | E_reservoir_signed | 0.411 | −0.412 | 0.057 | −7.2 | no | **yes** |
| T3 | E_reservoir_pos | 0.427 | −0.427 | 0.044 | −9.6 | no | **yes** |
| T3 | F_kv (full) | 0.011 | −0.011 | 0.042 | −0.27 | no | no (tie) |
| T3 | F_kv (memory-matched) | 0.099 | −0.099 | 0.041 | −2.41 | no | **yes** (z_unpaired −2.03) |

T2 secondary endpoint, the mean over the 4 eval points (the T2 selection target), scored on test:
A1 is below every comparator by 0.27–0.77 bits, with z between −12.7 and −37.8.

**Verdict: FAIL.** The claim needs A1 ≥ D and A1 > E and F, and that is met on neither T2 nor T3.

**The draft's refutation clause**, "A1 losing to D, E and F on every task":

- On T2 it holds in full.
- On T3 it holds against D, both E arms and memory-matched F. Against full F it is a tie, because
  both score about 0 bits: A1 does not compose, and whole-pattern lookup fails by design.
- On T3 A1 has 0 bits against a factorised Bayes ceiling of 0.720.

**Caveat on fairness.** D, E and F are trained with the task's fixed target mask
(`mask_mode='task'`), an advantage the energy arms do not get (ARCHITECTURE.md). On T2, A1 also
selected a smaller body (1248 B) than the memory-matched KV.

### Rule 6: continual (T2)

"Forgetting" is measured as bits(A after A) − bits(A after B) on world A's test set. The items and
the predict RNG are the same at both eval points, so this is paired within each arm and then paired
across arms.

| arm | A after A | A after B | B after B | A′ after A′ | Forgetting (seTot) |
|---|---|---|---|---|---|
| A1_replica | 0.277 | −1.490 | 0.162 | 0.130 | 1.768 (0.051) |
| D_backprop | 0.434 | −1.412 | 0.510 | 0.632 | 1.846 (0.094) |
| B_precise | 0.286 | −1.480 | 0.161 | 0.155 | 1.766 |
| C_gaussian_twin | 0.240 | −0.800 | 0.343 | 0.307 | 1.040 |
| E_pos / E_signed | 0.373 / 0.405 | −0.909 / −0.835 | 0.403 / 0.453 | 0.523 / 0.507 | 1.282 / 1.240 |
| F_kv full / memory-matched | 0.612 / 0.592 | +0.445 / +0.373 | 0.536 / 0.450 | 0.554 / 0.485 | 0.166 / 0.219 |

**Clause 1 (A1 forgetting < D forgetting):**

- A1 − D = **−0.079 bits**. Per seed the values are −0.116, −0.146 and +0.026. SE_comb is 0.068,
  so z = −1.15, and z is −1.83 on SE_item alone.
- This is not established. The difference is within 2 SE in either direction.
- The point estimate favours A1 only because A1 learned less A in the first place: A after A is
  0.157 lower for A1, z −6.0.
- Measured as a fraction of what each arm acquired, A1 forgets more: it loses 5.95–6.72× its
  A-information, against 4.00–4.40× for D.
- Both arms end *below the prior* on A (−1.49 and −1.41), so neither retains A.

**Clause 2 (marginal dissipation for B < relearn-A):**

- The frozen protocol has no relearn-A segment and no run of B from scratch, so this clause was not
  measured.
- The segment ledgers alone cannot stand in for it. A1's Q_B/Q_A is 0.61–0.79 per seed, and the
  heat-matched random G shows the same ratio (0.61–0.81), as does I_shuffled (0.63–0.74). The drop is
  a property of the injection-work schedule, not of learning.

**Verdict: INCONCLUSIVE.**

- Clause 1 is inside 2 SE and clause 2 is unmeasured.
- The rule cannot PASS on this run.
- The exploratory D2 indicates that clause 2 fails.

## 4. Intervention nulls on the trained A1_replica couplings

There were 3 draws per seed, giving 9 draws per kind per task. Each null is scored with the trained
model's predict RNG, so the difference is paired over test items.

| task | trained bits, same RNG (per seed) | spectrum-null bits: mean [min, max] | trained − spectrum null: mean (smallest; smallest z) | time-constant-null bits: mean [min, max] | trained − time-constant null: mean (smallest; smallest z) |
|---|---|---|---|---|---|
| T1 | 0.434, 0.414, 0.411 | −1.102 [−2.013, −0.474] | **+1.522** (+0.886; z ≥ 18.0) | −1.529 [−2.637, −0.240] | **+1.949** (+0.655; z ≥ 13.9) |
| T2 | 0.126, 0.105, 0.158 | −1.031 [−1.376, −0.681] | **+1.161** (+0.807; z ≥ 16.8) | −0.936 [−1.585, −0.173] | **+1.066** (+0.277; z ≥ 10.5) |
| T3 | 0.047, 0.004, −0.051 | −1.415 [−2.832, −0.382] | **+1.415** (+0.330; z ≥ 7.1) | −1.772 [−4.435, −0.807] | **+1.772** (+0.756; z ≥ 11.8) |

- **The nulls were built correctly:**
  - Spectrum: the largest eigenvalue error is ≤ 7.1e-15.
  - Time constant: the relative rate mismatch is ≤ 2.4e-9, and the null's smallest Hessian
    eigenvalue is ≥ 0.080.
  - None of the 54 draws errored.
- **All 54 null draws score below the prior.**
- **Reading.** The information A1 holds lives in its learned eigenvectors, not in its coupling
  spectrum or its relaxation time scale. Every null draw is worse than the trained body, by at least
  0.28 bits and at z ≥ 7.
- **Caveat.** Both nulls are confidently wrong floors, not competitive nulls. On T3 they "lose" to a
  trained model that carries about 0 bits. They cannot certify predictive information: that is the
  job of rules 4 and 5.

## 5. Exploratory diagnostics (POST-HOC, not preregistered)

**D1: H and A1 coupling norms.** H was retrained at the frozen selected hyperparameters and seeds.
Every run reproduces the frozen Q_bath exactly. Norms are listed at samples 0, 1000, 2000 and 3000.

- **H on T1** (λ 0.217, init 0.5):
  - \|K\|_F: 5.21 → 0.69 → 0.087 → 0.012 (seed 0).
  - \|L\|_F: 6.00 → 0.85 → 0.29 → 0.15.
  - \|h\| is 0 throughout, on all 3 seeds.
- **H on T2** (λ 0.072, init 0.1): the final \|K\|_F is 0.017–0.055 and \|L\|_F is 0.90–1.77.
- **H on T3** (same hyperparameters): \|K\|_F stays at 0.12–0.33, and \|L\|_F *grows* to 3.62–3.83.
- **A1_replica, for reference (seed 0):**
  - T1: \|K\|_F 8.69 → 10.07, \|L\|_F 9.02 → 10.82, \|h\| 0 → 4.83.
  - T3: \|K\|_F 10.94, \|L\|_F 11.07, \|h\| 4.39.
- H's segment ledger on T2 agrees: Q_bath is 1883 in segment A, 5 in B and 0 in A′.

**D2: rule 6, clause 2.** The setup was A1_replica at its T2-selected hyperparameters with seeds
0–2, running the A segment, then the B segment, then RELEARN-A on 1000 fresh samples from world A
(`SeedSequence([0, 77, seed])`). A separate fresh body learned B from scratch. The chain reproduces
the frozen segment heats exactly: seed 0 gives A = 64274.0 and B = 45812.5.

| quantity | per seed (0, 1, 2) | mean |
|---|---|---|
| Q_A (first learning of A) | 64274, 66208, 50454 | 60312 |
| **Q_B, with A held (marginal B)** | 45813, 40355, 39981 | **42050** |
| **Q_relearn-A (after B)** | 35538, 25310, 26444 | **29097** |
| Q_B from scratch (B without A held) | 66993, 57046, 52433 | 58824 |
| Q_B with A held / Q_relearn-A | 1.29, 1.59, 1.51 | |
| Q_B with A held / Q_B from scratch | 0.68, 0.71, 0.76 | |
| Val bits on A: after A → after B → after relearn | 0.197→−1.653→0.221; 0.194→−1.563→0.172; 0.192→−1.575→0.210 | |
| Val bits on B: after B in the chain → after relearn-A | 0.207→−2.534; 0.176→−2.226; 0.179→−2.303 | |

**Reading.** The marginal dissipation for B exceeds relearn-A in 3 of 3 seeds, so clause 2 would
**fail**. Relearning A recovers A fully and wipes B again, which is catastrophic interference in both
directions.

- Holding A lowers the heat of learning B by 24–32%.
- G, which is heat-matched to A1 by construction and learns nothing, shows a similar A-to-B heat
  drop in the frozen segment ledgers.
- The heat reduction is therefore not evidence of reuse.
- In every run, closure_rel was ≤ 1.33e-3.

## 6. What the verdicts add up to, and the limits

**The findings:**

- The gate holds.
- A1 learns: it beats G, I_shuffled, I_frozen and both intervention nulls.
- H carries no predictive information.
- Periodicity is decorative on every task: the non-periodic Gaussian twin matches A1 on T1 and beats
  it on T2 and T3.
- A1 has no substrate value on T2 or T3. D, both reservoirs and both KV variants beat it, except for
  a tie at 0 bits with full KV on T3.
- There is no continual-learning advantage over D.
- On rule 3, the precise estimator helps only a little, which points to the model family rather than
  the local rule as the limit.

**The limits:**

- There is 1 world seed and 3 learner seeds, so SE_seed has 2 degrees of freedom.
- Rules 3 and 6 have no preregistered margin; they were read here with the same 2-SE convention as
  rules 2 and 5.
- H's null result is confounded by collapse to K ≈ 0 on T1 and T2.
- G and both intervention nulls sit far below the prior, so they are weak controls.
- The digital arms had the task-mask advantage. On T2, A1 also used less memory than memory-matched
  KV.
