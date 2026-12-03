# d444 (S10-A2) Referee Report: **MAJOR_REVISIONS (1B / 4M / 9m)**

The custody, statistics and reproducibility all check out, and CLM-1 and CLM-2 survive every probe I threw at them. CLM-3 does not: the study claims the local cap is what causes the result and that this cures d442 B1, but an EP-legal recurrent MSE learner with no cap matches the cap on the same task.

Everything I ran was read-only. The worktree showed 0 entries under `git status --porcelain --ignored` before and after, and all probes ran from stdin with no files written. I also did not write the plan-mode plan file, because no write tool was available in this session.

## 1. Custody, purity, statistics, parity, dev grid: all pass, all reproduced
| Check | Result |
|---|---|
| `run_d444.py --verify-lock` | 17/17 files match, lock sha e1a4382a… |
| Commit 1 vs Commit 2 | Commit 1 has 13 files and none of the 4 fresh outputs; Commit 2 adds exactly those 4 and changes nothing locked |
| AST and raw text, 12 executed files | 0 asserts, 0 forbidden imports, 0 forbidden hits in d444_body (incl. eigh/svd/qr/det), 0 "argmax" strings |
| Live sys.setprofile, full seed 44411 | clean: 0 banned calls, 0 pickle |
| My own Wilcoxon / Holm / BH / t-CIs | identical: p=1.907e-06, Holm 7.63e-06 |
| `python3` vs `python3 -O` on 44411 | bit-exact; matches the sealed per-seed row (c3ac3f12…) |
| Dev grid re-run | selection_sha256 4682f94373d5… and payload identical |

Two of the requested checks fail. These go in the minors list, except the S4/S5 duplication, which is part of M1:
- **Not all dev picks are interior.** `Replay_Centroid_ComputeMatched` picked rf=0.02, the lowest grid value. CLM-4's best fixed t is forced to 47, the top of the range.
- **"0 duplicate secondaries" is false.** S4 is exactly 4 × the CLM-4 primary on 13 of 20 seeds. S5 has zero variance: it is +1.000 on every seed.

## 2. Findings

### B1 – CLM-3: the cap is not causal once the learning rule is MSE (the d442 B1 objection still stands)
- I trained the same recurrent blocks on the same task with exact recurrent MSE-EP (gradient matches finite differences, cos = 0.99999999997). Same 6× skew, identical eta and wd on both blocks, no cap, picked from the locked 7×11 grid plus one dev-tuned target amplitude (A=2.0).
- On fresh seeds it scores a joint **0.9467** against LocalSpecCap's **0.9333**. Paired W/T/L is 10/5/5, silence is 1.000, and the block gains come out nearly equal (g_fill 0.91, g_rare 0.87) despite the 6× skew.
- Even with the literal target P (A=1), MSE scores 0.496, against 0.000 for the uncapped FiniteNudge arm.
- The report says "local saturation is specifically causal under skewed recurrent reverberation". That is false, and it contradicts Wave 23 Thm 1's own SCOPE, which proves the MSE flow stays bounded and subcritical. The feedforward MSE "calibration" is a different task and cannot cure this.
- Under the FiniteNudge rule the impossibility does hold. Across 810 uncapped configurations (15 eta × 18 wd × 3 epoch budgets, 10 seeds) the best mean joint is 0.152. Locality also isn't what helps: a non-local global spectral clip scores 0.951.
- **Fix:** add a pre-registered `Recurrent_MSE_EP_Uncapped` arm, or scope CLM-3 to FiniteNudge (linear-alignment) growth.

### M1 – CLM-4 is an analytic demonstration, not an empirical law
- Adaptive accuracy of 1.0 is guaranteed by design. The threshold c_min=0.72 sits above the largest possible head-start contrast (0.60), and noise per tick is only σ√dt ≈ 0.005.
- The c_min sweep puts the threshold exactly at 0.60–0.62. If the head-start range grows to [4, 6], accuracy drops to 0.01.
- `ZeroContrast_Cmin0` is the same as reading at t=1, where the rival leads by construction. Fixed t=1..3 scores 0.000 on every seed, which is why S5 has zero variance.
- `BestFixedT` and `FixedBudget_MeanT` are the same t=47 arm with different noise streams.
- What survives: at the matched mean of 47 ticks, adaptive beats every fixed t ≤ 47, including the per-seed oracle on fresh seeds (0.8346). A fixed horizon needs t=74 (57% more ticks) to reach 1.0.

### M2 – Gate honesty: the d442 M6 problem is back
The report header says the gates contain "Zero Analytic / Construction Tautologies". That is not true:

| Gate | Problem |
|---|---|
| G6 (cmin0 < 0.15) | Tautological: the head-start rival always wins at t=1 |
| G5 | Determined analytically, and its budget clause is circular: t_ceil comes from the same adaptive arm |
| G1 | A Taylor-order identity on noise-free settles, filed as an empirical gate |
| G4 | The cap's silence part is guaranteed (silence = 1.000 for every g_max from 0.30 to 0.99); its MSE part tests a different, feedforward task |

Only G2, G3, and the falsifiable parts of G4 are genuinely empirical. All 14 unit checks are clean.

### M3 – CLM-2: S2 does not isolate the ker(Φ) mechanism
- The tuned 4-centroid replay arm keeps only 0.794 Day-1 cosine on its *own replayed axes* (Protected 0.926, Naive 0.702). So about 2/3 of the 0.19 S2 gap appears even where replay holds the data.
- Replay is effectively switched off. With separate Day-2 and replay rates, the best replay weight is b=0.
- Every 4-pair selection rule tops out at about 0.79 dev HMean, roughly the same as Naive: label centroids, superposition, unlabeled k-means, random mixing, and PCA with least-squares targets.

### M4 – CLM-2: the protected advantage depends on the Day-2 horizon, and the oracle gap is mostly a parametrization artifact
- **Horizon.** At fixed η, Protected's HMean falls 0.9295 → 0.854 → 0.447 at 12, 24 and 48 Day-2 epochs.
  - The cause is the uniform decay alone. With the true U and decay, it collapses the same way. With wd=0 it stays at 0.934.
  - It only survives because η is retuned in proportion to 1/H. The 8-centroid replay is stable across horizons.
  - Lean Thm 2's decay invariance is proven for a static rescaling c•W, not for decay acting while U^⊥ keeps learning.
- **Oracle gap.** Switching the replay to separate additive learning rates closes the reported 0.053 gap to the 8-centroid oracle down to 0.015.
- **The CLM-2 primary itself survives:**

| Comparison (each arm retuned at its own horizon) | Result |
|---|---|
| Protected vs best 4,096 B 4-pair replay | +0.14 to +0.20, 20/0/0 |
| Protected vs float32 8-centroid replay (exactly 4,096 B) | +0.014, 20/0/0 |

### Minors (9)
- **m1 – S1 label:** S1 uses the *untuned* eps=1.6 arm. The dev-tuned arm gives +0.087 (19/1/0), not the reported +0.125. The dose-response curve is non-increasing on only 6 of 20 seeds.
- **m2 – CLM-1 comparator slightly under-tuned:** the best uncentered point is outside the locked grid (β=3.5, η=0.38). On fresh seeds it scores 0.6237, so the gap shrinks from +0.2025 to +0.1529. Still 20/0/0.
- **m3 – Boundary picks:** rf=0.02 for `Replay_Centroid_ComputeMatched`, and t=47 for CLM-4.
- **m4 – Locality and g_max:** locality is not causal (global clip 0.951). g_max is hand-set, but performance is smooth in it with no cliff.
- **m5 – "Sustained" reverberation is a slow-decay test:** it passes once g_rare ≳ 0.45. Silence holds until g_fill ≈ 1.05.
- **m6 – CLM-4's "blind" threshold** depends on knowing the head-start bound.
- **m7 – Doc drift:** the grid is described as "70-pt" but is 7×11 = 77; the rf list in the docstring is stale; "42" batch-settles should be 420; the G4 rule string omits the max_loop_gain clause.
- **m8 – Cosine hides the decay cost:** Protected's Day-1 amplitude drops from 0.76 to 0.40. The ordering still holds under relative MSE (0.42 vs 0.59).
- **m9 – Oja rank:** r=8 is given a priori.

### Survives intact
- **CLM-1:**
  - **Compute match:** exactly 420 vs 420 batch-settles, with equal wall-clock.
  - **Overlay:** exactly skew-symmetric, stationary, and training-only.
  - **Wider grid:** the 11×9 uncentered grid still loses on fresh seeds, 20/0/0.
  - **Dev-tuned overlay:** still loses (19/1/0).
- **CLM-2 basics:**
  - **Decay:** genuinely uniform, with no exemption.
  - **Oja:** unlabeled, with no svd/eigh/qr.
  - **Byte counts:** exact, 4,096 B for both arms.

## Verdict: MAJOR_REVISIONS
The data and statistics are sound, and CLM-1 and CLM-2's primaries hold under hard counterfactuals. Approval needs these changes:
1. Add the recurrent MSE-EP arm to CLM-3, or scope it to FiniteNudge.
2. Move G1, G5 and G6 into unit checks, and drop S5 and S4 from the secondary family.
3. Relabel S1 to the dev-tuned arm.
4. Reframe S2, and scope CLM-2 to a fixed Day-2 duration (Ση matched).
5. Present CLM-4 as a numerical instance of Thm 3.
