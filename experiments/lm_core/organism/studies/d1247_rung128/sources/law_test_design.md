# A law for stage 2: why it cannot be claimed today, and the cheapest test that could earn it

Worker report, 2026-11-11, written as a skeptical test designer. Read-only: no repository was edited, no organism was
run, nothing under `foundation-runs/d1235` was opened. Literature not searched (the prior-art sweep is paused).
Scratch scripts and their outputs are in `/Users/parzival/workspace/foundation-runs/workers_2026-11-11/law_test_design/`.
They read saved run files only, single-threaded and niced.

Tags: **PROVED** (kernel-checked per the record; I read statements and did not build), **MEASURED** (a number in a saved
file, or my arithmetic on saved files), **DERIVED** (my computation or simulation under stated assumptions),
**ASSERTED** (stated in the record without data), **NOT FOUND**, **WRONG**.

Paths: `DESIGN` = `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/nursery_gate_v0/v15/DESIGN.md`;
`DESIGN_LAW` = `.../experiments/lm_core/organism/studies/d1213_law/DESIGN_LAW.md` (same worktree).

---------------------------------------------------------------------------------------------------------------------

## 0. Summary

1. **A law cannot be claimed today on any clause of 11.213.** Here is where each clause stands. (a) "Holds": the original
   H-LINK2, H-LINK4 and H-LINK5 failed on the complete soft ladder (DESIGN 23316-23320). The frozen revised rate line
   L2' failed at 64 back on both cells (26715). H-CONFIRM-dev failed: 0.916, above the committed [0.730, 0.899]
   (26692). (b) "Proven" and the certificate: DepthLaw's theorems are conditionals whose link hypotheses are measured,
   not proven (20437-20443; DepthLaw.lean:1083-1098). The rows' training efficiency ε has no law (DESIGN_LAW 1.11). The
   schedule has no term for copies or registers (11.222, 25388-25391). (c) The physics rule: I found no ruling that the
   soft answer gain of arm FCXP0KS counts as physics (21556, 21579, 21812). The lever's physics status is unruled too
   (27931). **MEASURED / NOT FOUND.**
2. **On the development seeds the depth cost stops at about 32 back.** I inverted the fitted curve run by run. The
   log2 half-way budget is 5.59 at 16 back, 5.78 at 24, 6.00 at 32 and 6.01 at 64 (seed means of runs). The local
   exponent from 32 to 64 back is +0.18 on seed 105 and −0.04 on seed 106; the fit assumed 0.439. The held-out
   learnable rate x_read at P96 is flat from 24 to 64 back (0.0044-0.0047). This is why H-CONFIRM-dev missed high. The
   fresh cell "held" because two errors offset: the law over-stated the depth cost, and the two development seeds are
   on the fast side of the fresh-seed population (fresh mean 6.26, sd 0.33). **MEASURED (post hoc).**
3. **The depth cost on 16-32 back coincides with the filler vocabulary filling up.** Each V16 world is one fixed
   filler sequence per seed. I replicated the generator, and it matches DESIGN_LAW.md:72. It gives 9-12 distinct items
   at 16 back, 13-16 at 32, and 15-16 at 48 and beyond, for every seed checked. A hostile referee's strongest attack is
   that the "depth exponent" is this world's vocabulary curve. **DERIVED.**
4. **Within 16-96 back the confirmation cannot separate the law from saturation.** I simulated 8 fit seeds on rungs
   16, 32 and 64 plus 8 fresh confirmation seeds at 96 back, with each line at 95%. A true power law passes about 0.86
   of the time. A world whose cost stops at 64 back passes 0.73-0.77; one whose cost stops at 32 passes 0.52-0.54. So a
   pass can earn a law over 16-96 back with a measured exponent and a confirmed budget, but not its form beyond 96.
   **DERIVED.**
5. **Proposed program.** The form is fixed now: 11.214's logistic, written in P/P50(D), with P50 ∝ D^β. Fit rungs are
   16, 32 and 64 back on 8 fresh seeds, one path each. Confirmation is at 96 back, on those seeds and on 8 new fresh
   seeds. One added control, the V16-perm world at 16 back, decides whether the claim may be called a depth law. Cost is
   about 550-730 worker-hours (69-92 h on 8 lanes). About 460 of that is the lever confirmation shaped as below, so
   the law's own extra cost is about 250 worker-hours. **DERIVED** (timing model fitted to the logs; it reproduces
   measured run times within about 10%).

---------------------------------------------------------------------------------------------------------------------

## 1. Why a law cannot be claimed today, in the owner's closure terms

The closure rule (DESIGN 20134-20144, 11.213) has three clauses. **Proven:** a Lean law that gives accuracy from the
resources, plus a certificate that holds a fixed accuracy at every depth. **Holds:** a ladder fits the exponent with
three paths per arm, and the law's budget prediction beyond the ladder is confirmed on development seeds, then on
fresh seeds. **The physics rule** (11.102): every primary mechanism of the arm is physics or broadcast. 11.215 turned
this into an "iff" list (21576-21587).

| clause (11.213 / 11.215) | state on the record | evidence | tag |
|---|---|---|---|
| Lean law exists, standard axioms | DepthLaw.lean (64 theorems), AnswerChain, RaceOrderCertificate, SnapshotEvaluation, MouthCapture, AnswerHomeostasis are present in `Foundation/Rung0_Substrate` and recorded as kernel-checked | DESIGN 20396-20425, 20727-20743, 20886-20913, 20844-20849; files listed by me | PROVED (per record) |
| ...and it "gives accuracy at depth D from the resources" | Only conditionally. The per-link tail probabilities, union bounds, the race's multiplication rule and q's dependence on writes are hypotheses (20437-20443). ε (the share of writes that count) is "hypothesis, measured" (DESIGN_LAW:349). Copies and wrong-home counts n_W(D) are not in the schedule (25388-25391). `depth_certificate_asymptote` takes every link as a hypothesis for every D (DepthLaw.lean:1083-1098) | as cited | MEASURED (what the theorems assume) |
| Certificate at the organism's constants | As built, `depth_law`'s bound is 0.000 at the mixture constants (21863-21866). At the designated right home it is 0.62-0.67 as built and 0.83-0.92 soft, against measured 0.994 (21925-21935, 23336-23339). As built, the sub-Gaussian tail hypothesis H3 was violated on 32 of 54 lift-regime checkpoints (21929-21931). "Certify it will scale up" beyond the measured range is not shown by anything | as cited | MEASURED |
| Ladder fits the exponent (H-STRUCT, H-EXP) | Soft ladder: H-STRUCT holds (χ²/dof 0.55). H-EXP fails as written (0.439 against 0.738) and holds only as amended, at the designated home (0.309; the u* fit itself has χ²/dof 7.32) | 23311-23314 | MEASURED |
| Link lines H-LINK1-5 | Links 2, 4 and 5 FAIL on the complete soft ladder and "stay failed on the record" | 23316-23320, 25309-25312, 26262 | MEASURED |
| Revised link lines (frozen 27b503245) | L2' FAILS at 64 back on both cells (+0.067, +0.092; tolerance 0.033). L4' and L5' hold | 26713-26725 | MEASURED |
| Prediction beyond the ladder, development seeds | **H-CONFIRM-dev FAILS**: 0.916 against [0.730, 0.899], a high miss | 26692-26698 | MEASURED |
| Prediction, fresh seeds | H-CONFIRM-fresh holds (0.852). The record itself says this is "not evidence the law is right": 3 of 8 seeds lie above the interval and 1 below | 26693, 26775-26777 | MEASURED |
| Arm lines | H-READ fails on its trend clause at 64 back (pooled 0.9022 against 0.9023) | 26735-26742 | MEASURED |
| Physics rule on the arm | judge_c6s passes, but it audits FCXP0KS's forms only. Whether `answer_bound` (the soft gain) counts as physics was left to Michael (21556, 21579, 21812-21814). **I found no ruling after 21812.** The lever's status is also unruled (27931) | grep of DESIGN after line 21000 | NOT FOUND |
| The owner's current wording | "The law is not claimed. The law fitted on 16 and 32 back was too pessimistic at 64 back on the development seeds." The revision is owed "on the organism that is published" | 27942-27947, 25316 | MEASURED (record) |

**One-line answer.** Two clauses of the "iff" failed, H-LINK2/4/5 and H-CONFIRM-dev. The certificate's hypotheses are
measured rather than derived, and only over 16-64 back. The arm has no physics ruling. Any one of these blocks the
claim under 11.213 as written.

---------------------------------------------------------------------------------------------------------------------

## 2. What the saved data say that a new program must face (post hoc, development)

### 2.1 The depth cost on the development seeds stops near 32 back

**Method** (`shifts.py`). For each run, I invert the soft ladder's fit (A = 1.000, k = 3.25; DESIGN 23306) at every
checkpoint where 0.30 < accuracy < 0.97. That gives the log2 of the half-way budget P50 (the "shift"). I average it
over the run's steep checkpoints: P 48 and 96, plus 120 for the 64-back runs. Sources:
`d1215/runs_ks/*.law.json`, `d1215/runs64_ks/*.law.json`, `d1233/runs/*.law.json`.

| cell | seed 105 runs | seed 106 runs | seed means | power-law prediction (β 0.439) |
|---|---|---|---|---|
| 16 back (ladder) | 5.25, 5.43, 5.52 | 5.84, 5.68, 5.82 | 5.40 / 5.78 (mean 5.59) | 5.54 |
| 24 back (ladder) | 5.40, 5.58, 5.46 | 6.09, 5.88, 6.29 | 5.48 / 6.09 (5.78) | 5.79 |
| 32 back (ladder + HZ32 t3, t4, as built) | 5.77, 5.92, 5.68, 5.73, 5.37 | 5.95, 6.31, 6.40, 6.36, 5.93 | 5.69 / 6.19 (5.94; ladder only 6.00) | 5.98 |
| 32 back (lever KL32) | 5.49, 5.72, 5.97 | 6.10, 5.52, 5.91 | 5.73 / 5.84 | |
| 64 back, C64d | 5.75, 6.15, 5.73 | 5.84, 6.23, 6.40 | 5.87 / 6.15 (6.01) | 6.41 |
| 64 back, C64f (8 fresh seeds) | 5.85, 6.56, 6.26, 6.37, 6.01, 6.60, 5.84, 6.62 | | mean 6.26, sd 0.33 | 6.41 |

- Local exponents per seed (log2 units per doubling). Seed 105: +0.29 from 16 to 32 back, +0.18 from 32 to 64.
  Seed 106: +0.41 and −0.04. The ladder fit assumed 0.439 throughout. **MEASURED (post hoc).**
- At P96 the reading's held-out learnable rate x_read is 0.00518 (16 back), 0.00442 (24), 0.00465 (32), 0.00437
  (C64d) and 0.00422 (C64f). The share s² keeps falling: 0.087, 0.075, 0.078, 0.067, 0.063. So the rate stops falling
  after 24 back while the share keeps falling, and that is exactly why L2' (rate over η s²/7) failed high at 64.
  Source: `d1215/links/ladder_rev.json`, `c64_rev.json`. **MEASURED.**
- Why C64d failed high while C64f held: the dev-fitted law over-predicts the 32→64 cost by about 0.4 log2 units on
  these seeds. The fresh population is about 0.25 log2 units slower than the two development seeds. A gap of that
  size is about 1 standard error of a two-seed mean, so the development seeds are plausibly just on the fast side.
  The two errors roughly cancel on the fresh cell. **DERIVED (post hoc; two seeds).**
- Refit on ladder + C64d (16-64 back, development seeds; post hoc, no line). Power: β 0.24, χ² 12.7 on 14 dof.
  Logarithmic: 11.4. Linear: 17.2. Saturating (shift ∝ 1 − 16/D): 8.5. All are acceptable fits. P*(0.80) at 96 back
  is 101-110 per combination under every form. So two octaves on two seeds still do not fix the form. **DERIVED.**

### 2.2 The world's vocabulary (`vocab.py`; generator from `d388_vocab/history_world_vocab.py`:33-41)

Every V16 world uses **one fixed filler sequence per seed, the same on every trial**, and depth D uses its first D − 1
positions (history_world_vocab.py:1-7). The distinct filler items in the middle are:

| seed | 16 back | 24 | 32 | 48 | 64 | 96 |
|---|---|---|---|---|---|---|
| 105 / 106 | 9 / 12 | 13 / 13 | 16 / 14 | 16 / 15 | 16 / 15 | 16 / 16 |
| 1301-1308 | 9-12 | 11-15 | 11-15 | 15-16 | 15-16 | 16 |
| 1501-1512 (candidate fresh seeds) | 9-12 | 10-15 | 13-15 | 14-16 | 15-16 | 16 |

The replication matches DESIGN_LAW.md:72 for seeds 105 and 106. DESIGN_LAW.md:355 already flags "V16's vocabulary
fills only by D ~ 24-32" as a way the share law could be violated. Distinct count alone does not explain the seed
differences: seed 106 at 16 back, with 12 items, is slower than seed 105 at 32 back with 16. **DERIVED.**

### 2.3 Noise, in log2 units of budget (per-run shift)

| component | value | source |
|---|---|---|
| path and snapshot, within a seed | 0.12 (16 back), 0.16 (24), 0.19-0.28 (32), 0.26 (64); grows with depth | three-path cells, `shifts.out` |
| seed (C64f, one path each, includes path) | 0.33; about 0.2-0.25 for the seed alone | C64f |
| seed × depth slope | not separable from noise on two seeds; plausibly 0 to 0.15 per octave | seed slopes above |

Slope of accuracy against shift at the steep point: about 0.41 per log2 unit (DESIGN 23400-23401). So 0.1 in shift is
about 0.04 in accuracy. **MEASURED / DERIVED.**

### 2.4 Time per run, from the logs (`timing.py` → `timing.out`; all under the 8-lane load)

| depth | training s per P | one checkpoint (normal, shuffled, frozen) | read certificate |
|---|---|---|---|
| 16 | 45.7 (35.8-60.3) | 1,310 s | ~430 s |
| 24 | 56.0 | 1,940 s | ~640 s |
| 32 | 77.0 ladder; 79.4 lever batch | 2,530-2,800 s | 600-880 s |
| 64 | 162.4 (143-179) | 5,705 s | 1,150-3,900 s |

Linear fits: training ≈ 2.51 D s per P, a full checkpoint ≈ 92.5 D − 240 s, and the normal pass is about a third of
that (run_probe.py:176-186; the null passes come after it and cannot change it). The model gives 9.75 h for D32 to
256 with 4 checkpoints (measured 8.7-9.6), 10.6 h for D64 to 120 with 2 checkpoints (10.4-11.4), and 17.0 h for D32 to
512 with 6 checkpoints (16.4-18.4). At 96 back it extrapolates to 241 s per P and 8,640 s per full checkpoint; no run
at 96 exists. Checkpoints cost 30-35 P of training each, at every depth. **MEASURED / DERIVED.**

---------------------------------------------------------------------------------------------------------------------

## 3. The program (a preregistration draft; every form, rung, threshold and stopping rule is fixed before any run)

### 3.1 The law, form fixed now

On the law's arm, in the V16 world (K = 8, T = 2, HISTORY_VOCAB 16, 128 registers, bank 768), for 16 ≤ D ≤ 96, the
cell-mean target accuracy after P training trials per combination is

    acc(D, P) = 1/4 + (A − 1/4) / (1 + (P / P50(D))^(−k)),    P50(D) = P50(16) · (D/16)^β,

with A and k shared by all depths. This is 11.214's model (DESIGN 20264-20271), with c = log2 P50(16) and no new
shape. The budget corollary is P*(D; a) = P50(D) · ((a − 1/4)/(A − a))^(1/k).

Three claim tiers, with the rule fixed now:

| tier | what may be said | requires |
|---|---|---|
| **LAW** | "Over 16-96 back the budget to a fixed accuracy grows as D^β, β = … [CI]; one curve shape at every depth; the budget at 96 back was predicted on development and fresh seeds." | V, S1, S2, S3, C-DEV, C-FRESH, PHYS, rulings |
| **BOUND** | "The budget grows no faster than D^β_U over 16-96 back" (what `budget_scaling` consumes) | V, S1, S3, C-BOUND, PHYS, rulings; used when S2 fails or a confirmation misses high only |
| none | as today: a measured depth curve | anything else |

**Stage-2 closure (11.213)** = LAW, plus the certificate tier (3.5), plus the guards, plus the physics rulings.

**Wording gate (the control, section 5).** The claim may say "depth law" only if line VOC holds. Otherwise it must
name the vocabulary.

**Stopping rule.** If neither LAW nor BOUND is earned, no further law program is run on this world and arm within
16-96 back. A later attempt needs a preregistered mechanism change or the far rung (128-256, after the fast kernel).
This answers the "law-shopping" objection (section 5, item 6).

### 3.2 Arm, world, seeds, paths

- **Arm.** The arm is FCXP0KS + `write_keys: "none"` if the lever confirmation holds and Michael adopts the lever.
  Otherwise it is FCXP0KS as built. The rule is fixed now, so the paired as-built runs in 4 are fallback rungs. If
  the bridge (11.235, unread) leads to cycle "exact" for the published organism, the law stays on the arm above. A
  later transfer rung (32 and 64 back, fresh seeds, prediction from this law) would carry it over. Cycle "exact" costs
  1.25-1.30× (DESIGN 27292, 27315).
- **World.** V16 as everywhere. The control world V16-perm is used only for line VOC.
- **Seeds.** F = 8 fresh seeds are the fit seeds, and they are also the lever confirmation's seeds. C = 8 other fresh
  seeds are the fresh confirmation and are not run until the prediction commit. Seeds 1501-1516 do not appear as seeds
  in DESIGN.md (grep). The lead must check other records. Seeds 101-108, 1301-1308 and 1401-1404 are seen.
- **Paths.** One noise path (tag 0) per seed (ruling of 2026-11-10, DESIGN 25334-25339). No comparison in the program
  is a one-seed comparison, so the three-path rule of 11.177 is not triggered.

### 3.3 Rungs and checkpoints

| rung | arm | seeds | end P | checkpoints read by the law | notes |
|---|---|---|---|---|---|
| 16 back | law arm (and as built as fallback) | F | 128 | 24, 48, 72, 96, 128 | cheap; the vocabulary is still filling here (9-12 items) |
| 32 back | lever runs of the lever confirmation | F | 512 (lever's needs) | 24, 48, 72, 96, 160 only | add checkpoint 72 to the lever's 11.233 grid |
| 64 back | lever runs of the lever confirmation | F | 160 | 48, 72, 108, 160 | the lever's "other depth" |
| 96 back, C96d | law arm | F | P_c | about P_c/2, 3P_c/4, P_c | dev confirmation |
| 96 back, C96f | law arm | C | P_c | same | fresh confirmation |
| control | law arm, V16-perm | F | 128 | as the 16-back rung | line VOC |

- The fit uses checkpoints with P ≤ 160 at every rung, so the 32-back horizon checkpoints do not weigh the fit.
- 96 back is inside the bank's reach: 6 bands reach 304 (`bands_for_depth`, DESIGN 20412-20414).
- Slots at 64 back were 65-83 of 128 (26700-26701). The validity line of 120 is a stated risk at 96.
- **Optional saving.** Intermediate checkpoints could run the normal pass only, with nulls at the final evaluation.
  The normal pass comes first and cannot be changed by the nulls (run_probe.py:176-186), so target numbers are
  identical. This needs a flag and a twin. It changes the validity check (nulls at the final only), so it is the
  owner's call. I apply it only to law-only runs (16, 96, control). The lever-test runs keep 11.233's full protocol so
  they stay comparable with KL32 and HZ32.

### 3.4 Fit and intervals (fixed now)

- **Fit.** 11.214's procedure: refit.py / judge_1214's weighted least squares on cell means, with weights n/var
  floored at 0.03². Inputs are the law arm's three rungs, all valid checkpoints with P ≤ 160.
- **Intervals.** 2,000 bootstrap resamples over **seeds**, per the ruling of 2026-11-10.
- **Per-run shift.** As in 2.1, with A and k from the fit, averaged over checkpoints with 0.30 < acc < 0.97.
- **Prediction commit**, after the fit stage is judged and before any 96-back run. The script prints, and the commit
  carries (pushed if approval allows, as 4deb0bc6d was):
  - P_c(96) = P*(96; 0.80), rounded up to a multiple of 8;
  - for the F seeds, the per-seed predicted shift at 96 (the seed's own level plus the pooled slope), the cell mean,
    and its 95% interval;
  - for a new population of 8 seeds, the predicted cell-mean shift and accuracy at P_c, with a 95% interval that adds
    a new-seed draw from the fitted seed and path components;
  - the rivals' predictions (β = 0.439 from the soft ladder; flat beyond 32; flat beyond 64; the logarithmic and
    saturating forms), each with its distance from the law in interval units. The commit says in advance which
    rivals the confirmation can exclude.

### 3.5 Lines

| line | asks | threshold | tier |
|---|---|---|---|
| V | every checkpoint used: slots ≤ 120 of 128, contexts and fillers ≥ 0.95, nulls ≤ 0.35 where run; a run invalid at its final is excluded | > 1 of 8 excluded in any cell fails | all |
| S1 shape | shared-shape fit χ²/dof ≤ 2; freeing k per depth lowers weighted χ² by ≤ 4.61 (χ²₂, 90%) | both | LAW, BOUND |
| S2 form | freeing the three per-depth shifts lowers χ² by ≤ 2.71 (χ²₁, 90%; 11.215's amended H-STRUCT, 21953-21954) | — | LAW |
| S3 exponent | seed-bootstrap 95% upper bound β_U < 1 (sublinear in trials); β and its CI reported, and whether β > 0 is resolved | — | LAW, BOUND |
| C-DEV | C96d: mean of (observed − per-seed predicted) shift inside the 95% interval; cell-mean accuracy at P_c inside its 95% interval and ≥ 0.70; all runs valid | two-sided: a high miss is a miss | LAW |
| C-FRESH | C96f: cell shift inside the population 95% interval; cell-mean accuracy at P_c inside its interval and ≥ 0.70; ≥ 6 of 8 runs ≥ 0.65 at P_c; ≤ 2 of 8 over the slot line | two-sided | LAW |
| C-BOUND | both 96-back cells: observed shift ≤ the upper 95% bound computed with β_U | one-sided | BOUND |
| RETRO (on the as-built arm only) | the law fitted on F retrodicts C64f (8 other fresh seeds, 64 back) inside its population interval; costs nothing | two-sided | LAW (as-built arm); reported on the lever arm |
| VOC (the control) | see section 5 | — | wording |
| PHYS | judge_c6s passes on every run; on lever runs, K-C3 (no key change at a learning write; 11.237, 27483-27485) on every run | — | all |
| Rulings | Michael rules the soft answer gain physics; if the lever arm, also the lever | — | closure |
| K-LEAN | DepthLaw, AnswerChain, RaceOrderCertificate, SnapshotEvaluation, MouthCapture, AnswerHomeostasis, SoftAnswerBound (and KeyWear on the lever arm) build on standard axioms | — | certificate |
| K-EXP | H-EXP at the designated home: \|β_acc − β_rows*\| ≤ 0.25 (the rows carry the depth cost; this is `budget_scaling`'s hypothesis measured) | as 11.215 | certificate |
| K-COMP | the composition q(1 − p_R* − p_W*) ≤ measured accuracy on every run-checkpoint (as built it held 90 of 90, 21932-21933) | all | certificate |
| L4', L5' | frozen 27b503245 lines on the 64- and 96-back cells against the 16-32 ladder | frozen tolerances | certificate |
| GUARDS | the lever confirmation's Gate (R1-R5, 4 of 4) and the physics gate at K = 32 on fresh seeds (PG lines, 11.215) | as preregistered there | closure |

**Two changes from 11.215 that must be ruled before any run, not after.**

1. **L2' and H-READ's trend clause** are reported, not lined. L2' assumes a constant rate factor. The certificate needs
   only a floor on x(D), which K-EXP measures. The H-READ trend failed by 0.0002 pooled, and the budget law does not
   rest on per-recall certification. A referee will see this as dropping two failed lines. They stay failed on the
   record, and keeping them in the certificate tier is the conservative choice. This is the owner's call.
2. **The primary confirmation statistic is the shift**, which uses all steep checkpoints. Accuracy at P_c, 11.215's
   statistic, must hold too. Requiring both removes the charge of metric-shopping, at a small cost in power because
   the two are highly correlated.

### 3.6 What each outcome means

- **V fails:** the cell is invalid. It is reported and not re-seeded.
- **S1 fails:** curves at different depths are not one shape. There is no law of this form; record the measured curves.
- **S2 fails but S1 and S3 hold:** the power form is wrong on 16-64 back, for example saturation, as the development
  data suggest. Only BOUND can be earned.
- **C-DEV or C-FRESH misses high:** the law over-states the cost (the C64d pattern). LAW fails. BOUND can still hold.
- **A confirmation misses low:** the organism is worse than predicted at 96 back. LAW and BOUND both fail. The
  stopping rule applies.
- **A ruling is negative:** the empirical law can still be recorded, but stage 2 does not close (11.102).
- **VOC fails:** the claim is worded as a law in intervening vocabulary and depth, not a depth law.

### 3.7 What the test can and cannot see (`power.py`, `power95.py`; DERIVED)

Simulation in shift units with the measured components: path 0.12/0.21/0.26/0.30 at 16/32/64/96; seed 0.22; seed ×
slope 0 to 0.15. The fit uses 8 seeds × {16, 32, 64}. Confirmation is 8 F seeds plus 8 C seeds at 96.

| truth | mean β̂ | P(S2 holds) | P(C-DEV) | P(C-FRESH) | P(all three), 95% lines |
|---|---|---|---|---|---|
| power, β 0.24 | 0.24 | 0.95 | 0.95 | 0.95 | 0.86-0.87 |
| logarithmic, b 0.21 | 0.25 | 0.94 | 0.94-0.95 | 0.95 | 0.85-0.86 |
| power, β 0.44 (old fit) | 0.44 | 0.95 | 0.95 | 0.95 | 0.86 (β̂ itself excludes 0.24 at ~3-4 se) |
| cost stops at 64 back | 0.24 | 0.95 | 0.84-0.87 | 0.88-0.90 | 0.73-0.77 |
| rise to 32 back, then flat | 0.20 | 0.70 | 0.84-0.86 | 0.88-0.89 | 0.52-0.54 |

- The standard error of β is 0.05-0.07 with 8 fit seeds, and 0.04-0.06 with 12.
- The 95% interval half-width at 96 back is 0.30-0.32 log2 units (dev) and 0.37-0.41 (fresh). That is about ×/÷ 1.25
  in budget, or ±0.12-0.17 in accuracy at P_c.
- With 90% lines, a true law passes all three only 0.72-0.76 of the time, so I recommend 95% lines.
- **Plainly:** at β ≈ 0.24, the law and "cost stops at 64 back" differ by 0.14 log2 units at 96 back. That is under
  half the interval. Resolving it would take tens of confirmation seeds or the 128-256 rung. The program can earn an
  exponent over 16-96 back and a confirmed budget at 96. It cannot establish the form beyond 96. "Certified to scale
  up" beyond 96 stays a conditional theorem.

### 3.8 Compute (`cost2.py`; worker-hours = lane-hours under the 8-worker cap)

| item | role | runs | h/run | worker-h |
|---|---|---|---|---|
| lever, 32 back to 512, checkpoints 24/48/72/96/160/256/384 | lever test + law rung 32 | 8 | 17.7 | 142 |
| as built, 32 back to 256, 5 checkpoints | lever's LEARN comparator; fallback rung | 8 | 10.5 | 84 |
| lever, 64 back to 160, 3 checkpoints | lever's other depth + law rung 64 | 8 | 14.0 | 112 |
| as built, 64 back to 160 | paired comparator; fallback rung | 8 | 14.0 | 112 |
| lever, 16 back to 128 (normal-only checkpoints) | law rung 16 | 8 | 2.3 | 19 |
| as built, 16 back to 128 | fallback rung 16 | 8 | 2.3 | 19 |
| lever, V16-perm, 16 back to 128 | the control | 8 | 2.3 | 19 |
| K = 32 world, lever, 4 fresh seeds | lever guard (PG) | 4 | 3.1 | 12 |
| the Gate, lever | lever guard | 4 | 0.1 | 0.4 |
| C96d, 96 back to P_c ≈ 128 | dev confirmation | 8 | 13.4 | 107 |
| C96f, 96 back to P_c ≈ 128 | fresh confirmation | 8 | 13.4 | 107 |
| **total** | | | | **733 (about 92 h on 8 lanes)** |

- **Minimum variant: about 550 worker-hours (69 h).** It drops the as-built 64- and 16-back comparators and uses C64f
  as an unpaired 64-back reference, which is weaker. It runs C96d on 4 F seeds.
- The law's own marginal cost (16-back rung, control, C96d, C96f) is about **250 worker-hours**.
- Full null passes at every checkpoint add about 145 worker-hours.
- Lever key-step passes add about 0.3 worker-hours per lever run.
- The 96-back figures are extrapolated.
- Order: stage 1 (the lever confirmation plus rungs) is about 57 h on 8 lanes. The fit and commit take minutes.
  Stage 3 (the 96-back cells) is about 27 h.

### 3.9 Prerequisites (no compute)

1. Rulings: soft gain physics; the lever's physics (if it is to be the arm); the arm rule in 3.2; the two changes in
   3.5; the stopping rule.
2. Code and twins: a nulls-at-final flag, if used; the V16-perm world variant (when disabled it must reproduce V16 bit
   for bit, and enabled it must give 15 distinct items at 16 back for every seed); checkpoint 72 added to the lever
   driver.
3. **Freeze**: the statement, the scripts, the lines, the seeds F and C, and the stopping rule go in one commit
   **before the lever confirmation launches** (section 4).

---------------------------------------------------------------------------------------------------------------------

## 4. Shaping the approved lever confirmation as the first rung, without weakening either test

The lever confirmation is approved in 11.242 (27928-27931): fresh seeds at 32 back, one other depth, the stage-2 world
at K = 32, and the Gate. It waits for the bridge.

1. **Freeze the law program first.** The lever's LEARN line reads accuracy at 96, 160 and 256 (and at the other depth),
   which are law data. If the law's statement, fit script, rungs, lines and stopping rule are committed before the
   lever launches, reading those numbers for the lever exposes nothing the law can still tune. This is the one
   condition without which the doubling weakens the law.
2. **Seeds.** The lever's fresh seeds are the law's fit seeds F (8, one path). After the lever judge they are seen.
   The law treats them as its development seeds, which is the 11.213 order ("development seeds, then fresh seeds").
   The law's fresh seeds C are named in the freeze and not run until the prediction commit.
3. **"One other depth" = 64 back, not 16.**
   - 64 is a law rung.
   - It is also the stronger lever test: as built, searches that accept nothing are already 0.026-0.063 of searches at
     P96-120 at 64 back (K6b, DESIGN 26756-26757), against about 0.001-0.002 at 32 back by P96 (27525-27528). So the
     lever's ACCEPT and WEAR effects are visible within P ≤ 160 there.
   - The busiest filler keys reach 10,500-15,500 hearings by P120 at 64 back (26758-26759), enough for the wear rate.
4. **Checkpoints.** Keep 11.233's grid on the 32-back lever runs and add 72 for the law. At 64 back use 48, 72 and
   108, ending at 160. Checkpoints are deep-copy evaluations, shown not to perturb the run: the twin at 03:01 on 11-09
   (20382-20386) and copy fidelity (20573-20580). So they change neither test.
5. **Comparators.** As built on the same F seeds at 32 back (to 256) and 64 back (to 160) give the lever's paired LEARN
   comparison. They are also the fallback law rungs if the lever is not adopted or not ruled physics. Add a 16-back
   rung on both arms (19 worker-hours each), so the law has three rungs on whichever arm wins.
6. **Judging order, nothing on a part:**
   - the lever's controls and lines on all lever runs, exactly as the lever's own preregistration states them;
   - Michael's arm decision (adopt? physics?);
   - the law fit on the chosen arm's three rungs, once all are done;
   - the prediction commit;
   - C96d and C96f, judged together after "done".
7. **What is not shared.** The law adds no line to the lever test, and the lever adds none to the law. The law reads
   only checkpoints with P ≤ 160. The lever-test runs keep the full evaluation protocol of KL32/HZ32 for
   comparability. The lever's guards (Gate, K = 32 physics gate on fresh seeds) are the law program's guards.
8. **Risk if the lever fails a line.** The law continues on as built, on the comparator runs, with no new runs at 32
   or 64. This is the reason to pair rather than reuse C64f.

---------------------------------------------------------------------------------------------------------------------

## 5. How a passed claim could still be wrong (hostile referee), and the one extra control

| # | objection | how strong | answer in this design |
|---|---|---|---|
| 1 | **"It is the world, not depth."** Each V16 world is one fixed 16-item middle per seed. Distinct items go 9-12 (16 back) → 13-16 (32) → 15-16 (≥ 48). On the development seeds the cost is 16→32 back and about 0 from 32→64. x_read is flat from 24 to 64 back. So the exponent may be the generator's vocabulary curve, and the law would not carry to sequences where depth brings new items | **worst**: it attacks what the law is about, and the saved data lean its way | **THE CONTROL** (below) |
| 2 | "Your confirmation could not fail" against saturation | strong | 3.7's table is published with the commit; the claim is limited to 16-96; the form beyond 96 waits for the far rung |
| 3 | "A five-parameter curve fit is not a law" | medium | S1 (one shape, k shared) is a falsifiable collapse; the prediction is made at a depth the fit did not see |
| 4 | "The certificate restates the fit": DepthLaw is conditional on hypotheses measured on the same runs; the bound is loose (0.81-0.92 against 0.994); the tails failed as built; ∀D quantification cannot be tested | strong | say "certified at the measured constants on 16-96; beyond, conditional"; K-COMP and K-EXP check the hypotheses rung by rung |
| 5 | "The arm drifts and is not physics": soft gain unruled; lever unruled; cycle "exact" pending; the published organism will differ | strong for closure | rulings before the freeze; a transfer rung on the published arm |
| 6 | "Law-shopping": the first law failed (dev high, H-LINK2/4/5, L2'); lines were revised after failures; now a new program | strong | one freeze, pushed before any run; failed lines stay failed on the record; the stopping rule in 3.1 |
| 7 | "Memorising 16 combinations behind a fixed delay; no outside baseline" (fable review: no backprop/LSTM/reservoir baseline in v15) | medium | out of scope: the law is about this organism; state it |
| 8 | "Budget in trials hides compute": training time per trial is ≈ 2.51·D s (measured), so compute grows as D^(1+β) | low | report both |
| 9 | "Seeds are worlds; two development seeds" | answered | 8 + 8 seeds; intervals resampled over seeds |

**The one extra control: line VOC, constant vocabulary at the shallow rung.** Run the law arm in a V16-perm world at
16 back on the same 8 F seeds, one path, with the 16-back rung's checkpoints. In V16-perm the middle cycles through
random permutations of all 16 items, so 15 distinct items appear already at 16 back. Cost: about 19 worker-hours plus
a twinned world variant.

- Statistics, paired by seed:
  - Δ_voc = shift(perm, 16) − shift(V16, 16);
  - Δ_depth = shift(V16, 32) − shift(V16, 16).
- **Expected precision.** Per-seed sd of Δ_voc ≈ √2 × 0.12 ≈ 0.17, so the standard error over 8 seeds is about 0.06.
  Δ_depth on the development seeds is 0.29-0.41, so the line separates "all vocabulary" from "all depth" by about 5
  standard errors.
- **Line (wording gate):**
  - "depth law" is allowed only if Δ_voc ≤ 0.5·Δ_depth and Δ_voc's 90% interval excludes Δ_depth;
  - if the interval of Δ_voc includes Δ_depth and excludes 0, the claim must say the 16→32 cost is the vocabulary
    filling, and the depth exponent at saturated vocabulary must be quoted from the 32-96 back part;
  - otherwise the claim says "depth and intervening vocabulary, not separated".
- **Conditional follow-up, not costed in the total.** If VOC shows a vocabulary effect, V16-perm at 64 back (both
  worlds then hold 15-16 items) checks that the perm world is otherwise equivalent. That is 8 runs at about 14 h each.

---------------------------------------------------------------------------------------------------------------------

## 6. Files

- Report: `/Users/parzival/workspace/foundation-runs/workers_2026-11-11/law_test_design.md`
- Scratch in `/Users/parzival/workspace/foundation-runs/workers_2026-11-11/law_test_design/`:
  - `timing.py` / `timing.out`: per-run training and evaluation seconds from the law.json files and logs;
  - `shifts.py` / `shifts.out`: per-run shifts, variance components, refits with 64 back. It imports the fable review's
    `refit.py` read-only with `-B`;
  - `vocab.py` / `vocab.out`: distinct items per seed and depth;
  - `power.py`, `power95.py` and their `.out` files: the simulation;
  - `cost.py`, `cost2.py` and their `.out` files: the compute model.
- Not read: anything under `foundation-runs/d1235` (the bridge).
- Not checked: whether seeds 1501-1516 appear in records other than DESIGN.md.
- Not built: no Lean module was compiled.
