# d444 (S10-A2) Round 2 referee report: **APPROVE_WITH_SCOPING (0B / 0M / 5m)**

All five required revisions are in `REPORT_ADDENDUM.md`, and every statistic I could recompute from the sealed data matches exactly. What's left is text-only: the addendum still overstates what Wave 23 Theorem 1(c) proves. No code change or re-run is needed. I stayed read-only: `git status --porcelain --ignored` returned 0 lines before and after, and I didn't write the plan file (no write tool in this session, same as Round 1).

## 1. Custody
| Check | Result |
|---|---|
| `run_d444.py --verify-lock` | 17/17 match, no mismatches, lock sha `e1a4382a…`, exit 0 |
| `git diff --name-only b34e60593..b6df515d9` | Only `REPORT_ADDENDUM.md`, `reviews/neon_r1_review.md` and `reviews/opus_r1_review.md` (349 lines, all additions) |
| Locked and sealed files from b34e60593 to b6df515d9 | No changes |
| `b229de1b7..b34e60593` | Adds exactly 4 files: REPORT.md, results, audit_extract and the parity artifact |

## 2. Adoption of the required revisions
| Item | Status | What I checked |
|---|---|---|
| #1 / B1 + Neon M1 (CLM-3) | Adopted | REPORT.md L81 and the probes docstrings (L29–30, L1081–1083) are retracted. CLM-3 is scoped to FiniteNudge. MSE-EP results are disclosed: mine 0.9467 (sil 1.000, 10/5/5), Neon's 0.9508 / 0.9567. Uncapped FiniteNudge sweeps top out at 0.152 (810 configs) and 0.1733 (396). Global clip 0.951 (m4) and the slow-decay readout (m5) are noted |
| #2 / M1 + M2 (gates and family) | Adopted | G1, G5, G6 and G4's construction clauses move to unit checks. The "Zero Analytic / Construction Tautologies" claim is retracted. S4 and S5 are withdrawn |
| BH q for the pruned 4-contrast family | Exact | I recomputed it: S2, S3 and S6 all get q = 2.543e-06; S1_devtuned gets q = 3.815e-06 |
| #3 / m1, m2, Neon m1 (S1 and CLM-1) | Adopted, exact | S1_devtuned = +0.087292 (0.7767 − 0.6894), 19/1/0, p = 2/2¹⁹ = 3.815e-06. The old matched-(β, η) value +0.125208 is superseded. Dose-response means are 0.7767 / 0.7685 / 0.7367 / 0.6515 / 0.5073, non-increasing on 6/20 seeds (verified). CLM-1 against the wider grid: +0.1529 (0.6237), still 20/0/0 |
| #4 / M3, M4, m8, m9, Neon m2 (CLM-2) | Adopted | Scoped to a fixed Day-2 duration with Ση matched. Horizon decay 0.9295 → 0.854 → 0.447. wd = 0 gives 0.933–0.934. Oracle-gap closure 0.053 → 0.015. 8-centroid replay at 4,096 B: +0.014, 20/0/0. Relative MSE 0.42 vs 0.59, with Day-1 amplitude shrinking 0.76 → 0.40. r = 8 is stated as given a priori. S2 is reframed as total blind-subspace retention: replay keeps only 0.794 on its own replayed axes, b = 0, and 0.9957 / −0.4720 at rf = 0.95 |
| #5 / M1, m3, m6 (CLM-4) | Adopted | Presented as a numerical instance of Thm 3 (σ√dt = 0.0046). Head-starts widened to [4, 6] drop accuracy to 0.01. Retained receipt: 46.98 ticks; per-seed oracle 0.8346, 20/0/0; a fixed horizon needs t = 72–74 (+53–57%) to reach 1.0. BestFixedT and FixedBudget both use t = 47 |
| m7, Neon m3 (doc drift) | Adopted | 77-point grid, 8 rf values, 420 batch-settles (the "42" is at `d444_probes.py:11,145`), `max` label at REPORT.md L56, and the missing `max_loop_gain` clause at `run_d444.py:109` vs L437 |

One addendum note also resolves part of my m3: the claimed "1/16 batch floor" for rf is real. At `d444_probes.py:846`, rf = 0.02 and rf = 0.05 both give 1 replay sample per 16. So the low boundary pick for `Replay_Centroid_ComputeMatched` has no effect.

The live-probe numbers above can't be recomputed from sealed data. All of them match the archived Round 1 reviews word for word.

## 3. Remaining minor issues (5)
- **m1 – The Theorem 1(c) link is overstated** (addendum L28 "verbatim", L30 "exact dichotomy… whenever g*(A) < g_crit", L75 "confirming").
  - Lean (c) (L822, title L2496) proves that an abstract `mseFlow` stays bounded and subcritical when the decay satisfies λ > (‖t‖ + ‖y₀ − t‖)/g_crit. The g*(A) criterion is Neon's fixed-point estimate for the body; it is not in the theorem.
  - The probes ran at wd = 0, which is outside the theorem's hypothesis.
  - Neon logged a noise-driven excursion at A = 2.0, wd = 0, 100 epochs: silence 0.830, max g_fill 1.241.
  - g* crosses 1 at A ≈ 2.43, not "only at A ≥ 2.5".
  - Neon's required clause that the cap is "an unconditional hard stability guarantee independent of target scale or noise" is missing.
  - **Fix:** say "consistent with", state the theorem's hypothesis, and add the excursion caveat.
- **m2 – The MSE-EP probe numbers sit in a CONFIRMED scorecard row with no exploratory label.**
  - They were not pre-registered, and the target amplitude A was tuned: mine on dev seeds, Neon's on fresh seeds 44411–15, which are part of the 20 evaluation seeds.
  - "A = 1.0 → 0.496" was my Round 1 measurement; the addendum credits it to Neon.
- **m3 – CLM-2 wording.**
  - L52 says the primary "survives unconditionally", which contradicts the horizon scope stated right after it.
  - L57 calls 0.9295 → 0.854 → 0.447 a "U-component norm"; those are HMean values.
  - It doesn't say that Lean Thm 2(a) covers only a static rescaling c•W, not decay acting while U^⊥ keeps learning.
- **m4 – Count and label slips.**
  - The unit checks go to "17/17", but four items are listed as moved for a net change of +3.
  - G4_empirical compares the cap's rare accuracy (0.9333) with Uncapped_DevGrid's *joint* score (0.0000); that arm's rare accuracy is 0.4642.
  - The scorecard attaches "20/0/0" to my 810-config sweep, which used 10 seeds.
- **m5 – Round 1 m4–m6 only partly carried over.**
  - The "Fixed Blind Threshold" wording (REPORT.md L84) is not explicitly retracted.
  - The g_max hand-set note and "silence holds until g_fill ≈ 1.05" are dropped.
  - The rf note is filed under CLM-4, but it concerns a CLM-2 arm.

**Correction to my own Round 1 (not counted against the authors):** S4 = 4 × CLM-4 holds on 14/20 seeds, not 13/20. On 13 seeds BestFixedT is strictly higher, and seed 44411 is a tie. The addendum copied my figure. r = 0.8636 is correct, and the withdrawal stands.

## Verdict: **APPROVE_WITH_SCOPING — R2 counts 0B / 0M / 5m**
The condition: before CLM-3 goes into canon (DESIGN or views entry, or a short erratum appended to the addendum), its MSE-EP text should say "exploratory, consistent with Thm 1(c) under λ > (‖t‖ + ‖y₀ − t‖)/g_crit" and note the wd = 0 excursion (m1–m2). m3–m5 can be fixed in the same edit.
