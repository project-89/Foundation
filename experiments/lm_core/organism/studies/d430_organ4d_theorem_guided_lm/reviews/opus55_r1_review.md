# Referee audit: `d430_organ4d_theorem_guided_lm`

**Bottom line.** Only TG1 survives intact. TG4 and TG6 survive once their claims are narrowed, and TG3 does not survive as written. TG3's headline gain mostly comes from machinery that has nothing to do with folding. Its "best non-folding control" is a hard-coded string, and the val artifact contradicts it. The headline "12/12 secondaries" also counts a significant reversal as a success.

**What I did:**
- **Lock.** Re-hashed all 25 locked files on disk; all match. The lock file's own hash is `75943a3a…`.
- **Statistics.** Reproduced all 18 Wilcoxon p-values with scipy's exact test.
- **Raw data.** Mined the per-seed data in `results_d430.json` and `artifacts/results_dev.json`.
- **Probes.** Ran two probes, TG1 baselines and TG4 ablations. Both first reproduce the reported numbers exactly, then add the missing arms.
- **Independence.** I deliberately did not open the earlier `reviews/opus55_r1_review.json`.
- **Footprint.** Nothing in the study directory was modified. Probe scripts and logs are in `/tmp/d430_audit/`.

---

## BLOCKING

**B1. The TG3 primary comparator contradicts its own preregistered definition, and about 91% of the gain involves no folding.**

- The lock names the contrast `…_vs_BestValNonFoldingCtrl` (PREREG_LOCK.json:254). The code hard-codes `best_val_nonfolding_ctrl = "sal_ema_dual_s"` (d430_tasks.py:1307).
- In the locked val artifact, `typed_dualfiber_no_rsuper` (R_super = I, so no folding) beats `sal_ema_dual_s` on all 4 dev chunks: 8.7565 vs 8.8459, 8.5606 vs 8.6219, 9.0194 vs 9.0338, 8.4792 vs 8.6226.
- On val, `rconst` (one span-independent rotation) had a mean of 8.70015, which beats the full model's 8.70145.
- The control's 0.45/0.55 mixture weights are literals (line 1249). The treatment gets five tuned weights (cfg lines 160–168).

Decomposition on test, as per-chunk NLL gains (n = 20):

| Step | Δ nats | W/T/L | exact p | Share |
|---|---:|---:|---:|---:|
| `sal_ema_dual_s` → NoRSuper (multi-slot readout, no folding) | +0.075922 | 20/0/0 | 1.9e-6 | 90.8% |
| NoRSuper → R_const (one constant SO(d) rotation) | +0.005384 | 20/0/0 | 1.9e-6 | 6.4% |
| R_const → class-specific R_super (the actual folding claim) | +0.002320 | 13/0/7 | 0.0056 | 2.8% |
| Total = reported primary | +0.083626 | 20/0/0 | 1.9e-6 | 100% |

If the preregistered rule were applied correctly, the control would be NoRSuper (+0.0077, 20/0/0) or R_const (+0.0023, 13/0/7). With R_const, Holm still passes (rank 5, adjusted p = 0.0112). Either way, the confirmed claim is 11–36× smaller than reported. The folding-specific part loses in 7 of 20 chunks and was reversed on val.

**B2. The headline "Secondary BH-FDR: 12/12" counts a significant reversal as a success.**

`generate_report.py:195` counts BH significance without checking direction. S9 (Contrastive vs TransE) has mean −0.012973, W/T/L 5/0/15, q = 0.03999, and `direction_matched = false`. REPORT line 3 says 12/12 and line 37 says "YES". The correct count is 11/12 in the preregistered direction, and S9 is a significant failure against the simplest relation baseline. It is a one-line fix, but as published the headline is factually wrong.

---

## MAJOR

**M1. The purity gate passes for a configuration that never ran.**
- `d430_tasks.py:34` (`from scipy.stats import t`) loads `scipy.optimize`. I verified this in the locked environment: after `import d430_tasks`, the `scipy.optimize.*` submodules are in `sys.modules`.
- The live audit imports only `d430_engine` (check_seed_disjointness.py:230–241), so `ml_autograd_opt_runtime_hits = []` describes the wrong process.
- The AST scan also can't see transitive imports or what `importlib` loads (d430_engine.py:78–83), and `importlib` is not on the forbidden list.
- I found no optimizer call: `t.ppf` resolves to a special function, so the numbers are unaffected.
- By the study's own standard, `live_zero_ml_autograd_opt` should read FAIL, making the gate count 21/22.

**M2. The "analytical / closed-form" framing hides pervasive gradient-based fitting.**
- The 38,430-word atlas behind TG1, TG2, TG3 and TG6 comes from 35 outer steps × (2+2) inner steps of backtracking Riemannian gradient ascent (sparse_coherence_capital.py:398–466, called at d430_tasks.py:2086).
- The TG3 and TG4 operator fitters build `M = Σ prefix ⊗ (adjoint-propagated target)`. That is ∂obj/∂R_k followed by a projection, i.e. projected-gradient block updates (d430_engine.py:947–975, 1056–1099). The docstring at line 1024 still says "ZERO gradient steps".
- The commuting control is literal backpropagation-through-time of the squared loss: `b = (y − hW)Wᵀ` (line 1207) with an adjoint rotation (1217–1219).
- "No autograd framework, no SGD" is true. "Pure analytical geometry" is not, and REPORT's disclosure list leaves the atlas out.

**M3. The "fresh" data is on its fourth confirmatory look, and the design was derived from earlier test results.**
- The WT2 test set and Wikidata `fresh_test` were already used by d425, d427 and d429. d430's rungs were built specifically to fix d429's test-set failures (FV2–FV6).
- "Fresh seeds" just index fixed test chunks and folds (d430_tasks.py:614, 1002, 2037).
- `test_parsed_at_load: false` is a literal (run_d430.py:256). It attests only that the lock process itself didn't parse test.
- The lock records final hyperparameters but no search grids or dev iteration counts. "4/4 dev wins" is weak selection evidence (p = 0.125 per configuration).
- REPORT line 5 discloses the reuse in one clause.

**M4. TG2: the gate barely discriminates, S3 is an artifact, and the "barrier" prose is spin.**
- **Gate specificity.** Under the identical gate, random sectors pass 68.3 words per seed against 78.15 for real sectors. Real eligibility averages 302.9 words (a 25.8% pass rate). Random eligibility isn't exported, but even the lower bound (68.3/512) is a 13.3% false-positive rate.
- **S3.** S3 (+0.003814) = TG2 primary (+0.000309, null) + (RandSec − FlatVal) (+0.003505, 20/0/0). Random sectors are redrawn independently for every eval position (line 661), so RandSec is just FlatVal plus noise. 91.9% of S3 is that noise penalty.
- **S4.** DOF-matched flat beats curvature 20/0/0 standalone (+0.0101) and 15/0/5 inside MKN3 (+0.00027, p = 0.017). So S4 measures extra operator capacity, not curvature.
- **Prose.** `generate_report.py:324` pre-writes "direct empirical confirmation of … curvature-SNR barrier" for the null case. A null on one contrast confirms no theorem.

**M5. The TG3 evaluation subset is selected by the same dictionary that trains the cue alignment, and strong baselines are missing.**
- `Q_v2w` and `Q_u2w` are fit on `strong_lr_pairs` (lines 1019–1029). Eval positions are chosen by target identity using that same dictionary (1265–1271).
- Comparisons between arms are internally fair. But the obvious baselines for PMI-trigger-selected targets are absent: a trigger-pair model, the unigram cache (worth 0.36 nats in TG6), and MKN on the subset.
- Every arm sits at PPL 5,843–23,520.

**M6. TG4 Part A uses an oracle base, despite the "ZERO oracle Q_role leakage" claims.**
- `V_g = Cat_proto[true label] @ P_slot[0]` (line 1425), where `P_slot` are rows of the oracle `Q_role` (1355). So `Q_B = SVD(V_g)` (1426) is exactly the oracle slot-0 basis.
- This contradicts the claims at line 1334 and engine line 1021.
- `P_Y` from SVD(`Y_cal`) is legitimate. All arms share the oracle base, so the bias is not differential.
- The generator is built so that r_y = 16 = 4 slots × 4 dimensions and the 4-dimensional complement holds exactly the function tokens.
- Credit: my ablation shows block preservation is load-bearing. Full SO(20) on the same embeddings scores 0.0005 against 0.979.

**M7. S7 is a rank-8 vs rank-1 comparison, not an "affine midpoint" result.**
- Midpoints are generated inside the neutral subspace (line 1599), so P̂m ≈ 0 and the affine reflection reduces to ≈ (I − 2P̂)x.

  | Probe arm | Normalized swap error |
  |---|---:|
  | Affine midpoint (as reported) | 0.004765 |
  | Origin-anchored rank-8 reflection, no midpoints, no routing | 0.005235 |
  | Single global midpoint | 0.005183 |
  | Rank-1 Householder | 0.875441 |

- So 99.95% of S7 comes from reflection rank alone.
- The affine arm also receives the true domain index at test time (`m_hat[i]`, line 1641). This is oracle routing, inert here only because P̂m ≈ 0.
- Its neutral drift (0.0744) is 4.3× the Householder's (0.0172). That contradicts the "fixes every neutral perturbation" framing, and REPORT bolds the 0.074 without comparison.

**M8. TG5 is a significant falsification reported as a bland null, and its precondition was violated.**
- The result is 0/0/20 with Holm-adjusted p = 1.1e-5 in the wrong direction. REPORT says only NOT_CONFIRMED, with no prose.
- α = 0.5 lies outside the "Goldilocks" interval (c², 1/c²) on both dev (0.5025, 1.990) and test (0.5037, 1.985). This contradicts cfg line 197 ("val-locked inside Goldilocks").
- Dev gave +0.034 (4/0/0); test gave −0.048 (0/0/20).
- Likely mechanism: `V_neg` (lines 1799–1808) is close to the same global tail centroid for nearly every head. So J+ − αJ− amounts to partially de-meaning the targets, which strips the popularity direction that AUC rewards.

**M9. S10 is a query-weighting artifact, and the "0% overlap" folds are not independent units.**
- Across the 10 canonical chains, Contrastive wins swap accuracy on 4 and loses on 6.
- The three P27 chains hold 64% of queries (1,401 of 2,177) and supply the gain (+0.132, +0.018, +0.176).
- The chain-unweighted gain is only +0.0095.
- All 20 folds share one operator set (fit once) and the same 33 hub targets. The hub-cluster CI for Contrastive − PositiveOnly AUC is [−0.146, +0.058], which crosses zero.
- No hub-clustered CIs are reported for S8–S10.

**M10. TG6's ranking metrics get significantly worse, and REPORT doesn't mention it.** Paired per-chunk results (positive = hybrid better):

| Comparison | Mean Δ | W/T/L | p |
|---|---:|---:|---:|
| Hybrid vs cache, top-1 | −0.0039 | 1/0/19 | 3.8e-6 |
| Hybrid vs cache, MRR | −0.0028 | 1/0/19 | 2.7e-5 |
| Hybrid vs plain MKN3 (no cache), top-1 | −0.0020 | 3/0/17 | 2.6e-4 |
| Hybrid vs cache, repeated-token NLL | −0.0180 | 4/0/16 | 2.6e-4 |

On repeated tokens the hybrid is worse in 16 of 20 chunks.

**M11. TG6's attribution is unresolved.**
- **S11 is an algebraic identity.** On novel (c_w = 0) targets the cache contributes nothing in either arm. So `NLL_cache = NLL_MKN3 + ln 1.25` and `NLL_hybrid = NLL_geomonly + ln 1.25`, exactly (per-chunk 0.223143–0.223144). S11 is therefore identical to "geometry-only vs MKN3 on novel tokens" (both +0.212385). It is a genuine geometric effect, but it tells you nothing about cache synergy. The hybrid is still 0.0102 nats worse than plain MKN3 on novel tokens.
- **Redundancy with the cache.** Geometry-only vs MKN3 gains 0.068 nats. With the cache added, the gain is 0.034, so half the geometric benefit duplicates a unigram cache.
- **No component ablation.** Nothing separates the semantic-EMA term from the "local gauge" term. That local gauge is `Q_flat_val`, the flat TG2 operator (line 881), not the curvature one.
- **Tuning budget.** The hybrid has ≥6 dedicated hyperparameters against 2 for the cache.
- **Prior art.** No comparison with topic/LSA-augmented n-gram + cache models (Bellegarda 2000; Coccaro & Jurafsky 1998).
- **Credit on question (c):** `<unk>` does not inflate the gain. The in-vocab gain is +0.0414 (20/0/0), and `<unk>` is a net loss for the hybrid (TW +0.115, 0/0/20).

---

## MINOR

- **m1. Base_Commuting_Opt was never actually optimized.**
  - `sweeps_executed = 1` on 24/24 seeds, which was already visible in the dev artifact before the lock.
  - Its calibration MSE is 0.1665 against a target variance of 0.997. The loop stops on a per-sweep change below 1e-7 (engine line 1235), with damping starting at 2.0 (line 1222). The angles stay effectively at their random initialization.
  - This does not overturn TG4. In a commuting recurrence, swapping the adjacent OP1 and OP2 changes h by a term that does not depend on the nouns wx and wy. A linear readout therefore cannot produce the content-dependent role swap the task needs (observed 0.0115).
- **m2. The evaluated gate set differs from the preregistered one.** The lock's `tg4_comm_max_commutator_fro_lt` gate (PREREG_LOCK.json:297) was dropped, and a runtime target was counted in its place. The dropped gate would have passed (1.0e-15). Several gates are true by construction: drift, in-span drift, overlap, and py/-O parity.
- **m3. Latency.** The 0.046 ms figure is one 64×64 matrix-vector product plus a rank-1 update, which NaiveSpawn essentially shares, so it doesn't distinguish the method. The 137 ms harvest is a whole-corpus scan, and the MDL bookkeeping is never used in retrieval.
- **m4. S1 (+0.427) and S5 (+0.856) are measured against known-broken d429 designs.** They are uninformative about the theorems.
- **m5. TG3 internals.**
  - The `buf *= 0.96` decay (lines 1213–1215) is undone by row normalization (1236–1238).
  - R_cls's distance from the identity is computed but not exported, despite damping of 400–4000.
- **m6. Bundle completeness.** The executed `d425_data.py` was omitted from the bundle; I checked it on disk and it imports only stdlib and numpy. The non-executed zero_nn `__init__.py` and two d429 files were included.
- **m7. Labeling.** "Repeated in-window (c_w > 0)" really means "seen anywhere earlier in this article", because the 0.995 decay never reaches zero.
- **m8. TG1's gain lives in a narrow κ band.** At r = 10, κ = 4 halves the gain (test MRR 0.4316) and κ = 16 collapses MRR to 0.2124. The method amounts to W = I − 0.2546·P_dom. A monotone "O(1/√κ) hub suppression" account doesn't explain that shape.
- **m9. Z_L3 provenance.** The bundle doesn't show whether the frozen v4 manifold was fit transductively, including `fresh_test`.

---

## What survives

**TG1: confirmed, and it survived my attack.** Leakage is clean: G uses train-only statistics and r_dom/κ were chosen on val. W is applied consistently to queries (lines 512–515), all 38,430 anchors (engine 222–223), and the 64 OOVs (engine 253–258). The probe tuned each baseline family on the 4 val seeds and scored it on the 20 test seeds:

| Arm | Val MRR | Test MRR | SymMahalW − arm (test) |
|---|---:|---:|---|
| SymMahalW, r = 10, κ = 1.8 (as run) | 0.4651 | 0.4461 | — |
| Best other two-subspace (r = 20, κ = 4) | 0.4602 | 0.4429 | +0.0032, 12/8, p = 0.19 |
| Best ridge (grid 3e-4 to 0.8; best λ = 0.8) | 0.4489 | 0.4251 | +0.0211, 20/0 |
| Best hard top-D removal (all-but-the-top, D = 1–20; best D = 1) | 0.1319 | 0.1046 | +0.3416, 20/0 |

The ridge "tie" is explained by the spectrum of C_freq: top eigenvalue 0.284, then 0.100 and 0.064, a tail near 0.015, and trace 1.0. A small λ amplifies the noisy tail; λ = 0.8 is nearly isotropic and so ≈ naive. Ridge cannot shrink the head without inflating the tail; the two-level G can.

**TG4: survives as an in-silico demonstration under oracle base grounding (M6).** Block preservation and base contraction are both load-bearing: full SO(20) scores 0.0005 and the rigid arm 0.0.

**TG6: survives on NLL only.** −6.84 PPL overall and +0.041 nats on in-vocab tokens, with the rank regression (M10) and the open attribution questions (M11).

**TG3: survives only at roughly the S6 level (B1).** **TG2** is a null, not a confirmation of the barrier. **TG5** is a significant reversal with an unmet precondition.

**Statistics machinery:**
- All 18 p-values reproduce exactly with scipy.
- Holm: ordering and running max are correct (1.1444e-5 for TG1 and TG3–TG6; 0.9563 for TG2).
- BH: ranks and q-values are correct.
- TG1 t-CI: [0.015103, 0.026801] ✓.
- Positions: 231,404 ✓.
- REPORT and `audit_extract.json` agree throughout.

VERDICT: REJECT | 2 Blocking, 11 Major, 9 Minor