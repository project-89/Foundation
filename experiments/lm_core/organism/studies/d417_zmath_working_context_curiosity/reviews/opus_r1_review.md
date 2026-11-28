# Referee Audit: `d417_zmath_working_context_curiosity`

## Verdict: **REVISE**

The four primary results hold up. I found no leakage of test labels, no hidden oracle, and no errors in the statistical computations. The revisions needed are in what the report claims and how it labels provenance:

- The report's ZM1 mechanism story is contradicted by its own `BareDeltaRaw` null.
- The ZM3 win over the permuted-SR (`PermSR`) control does not replicate on the canonical split.
- The canonical-split ZM3 primary effect is only marginal.
- The Haar "null" contains no information at all, so it can't support claims about semantic geometry.
- The ZM2 latch only ever holds the first input it sees.
- A preregistered quality-control (QC) gate failed and was relaxed after the data were seen. This was only partly disclosed, and the provenance log hard-codes a false line.

These are text and provenance fixes plus two cheap diagnostics. No new experiment is needed.

---

## Checked and found correct

- **No leakage at test time.**
  - PCA, the ridge regression (`W_ols`/`M1`), the ZM2 drive z-scoring, the ZM3 `mu_h/sd_h`, `val_emb`, `mu_raw`, `var_cp`, `M2_hat`, `w_R` and `w_MF` are all fit on train only.
  - `te_idx` entities never contribute to `val_sum`.
  - Test labels are used only for scoring and for building the ZM2 distractor stream.
  - ZM3 evaluation uses only `W` (critic OFF is confirmed). `_mk_targets` reads only `H_tr`/`occ_sr`.
- **Statistics.**
  - The exact DP Wilcoxon is correct: doubled midranks, zeros dropped, and a two-sided tail `min(W, T−W) ≤ w_min` that is valid for a symmetric null.
  - All 20/0/0 rows sit at the attainable floor `2/2^20 = 1.907e-6`, and Holm gives `4p = 7.63e-6`.
  - I recomputed BH and BY by hand and they match: ranks 1–10 give 2.67e-6, ranks 11–12 give 4.45e-6, `0.04256·14/13 = 0.0458`, and `h_14 = 3.2516` gives the BY values.
  - Every arm-difference identity in REPORT matches `audit_extract`.
  - Every canonical diff equals `(n10−n01)/n`. For example, 49/664 = 0.0738 and −13/458 = −0.0284.
- **Equilibrium-propagation (EP) physics.**
  - The energy is `E = −Σ W_ij cos(θ_i−θ_j) − α Σ cos θ_i`.
  - The nudge is the cross-entropy loss linearized at the free equilibrium. That makes the β→0 limit exact, so the comparison against finite differences of the true loss is valid.
  - The sign is right: `−(cos⁺−cos⁻)/2β`. The ratios of ≈4.0 confirm the error shrinks as β².
- **Latch autonomy.** `wc` dynamics never read `seg_idx`; `is_last` gates only the experimenter's ablation.
- **Post-hoc patch scope.** The diff touches only reporter gates and text. The four execution and dev hashes match the lock, and the archive's hash equals the locked `827d88ef`.

## C — Critical/Fatal

**None.**

## M — Major

**M1. A preregistered QC gate failed and was relaxed post hoc, with incomplete disclosure.**
- Both locked gates failed: `total_eval_caps == 0` (actual: 6) and `max_g_eval ≤ eval_tol = 1e-6` (actual: 1.37e-3).
- The replacement thresholds (`<0.1%`, `<5e-3`) were chosen after seeing 0.0069% and 1.37e-3.
- REPORT discloses the cap gate but not the 5000× relaxation of the residual gate.
- "6 boundary-saddle eval settles" is not backed by any diagnostic.
- There is no sensitivity analysis.

My bound on the impact: the caps can only affect ZM3. ZM3 evaluates 312 test entities per run over 4 languages. If each language has roughly 20 or more test entities, one flipped prediction moves the macro score by at most about 0.0125. The smallest per-seed ZM3 difference is 0.050, so all 6 caps together can flip at most one seed. In the worst case, with the flipped seed holding the largest rank, the two-sided p is `2·371/2^20 = 7.1e-4`, and Holm gives at most 2.8e-3. So no inference changes. It must still be labelled **PROTOCOL DEVIATION**, with the 6 settles rerun at 10× `max_steps`.

**M2. The provenance artifacts state something false.**
- `provenance_check.log` prints a hard-coded literal, `ALL_LOCKED_HASHES_MATCH=TRUE`. It is false: `generate_report.py` is b3ec…, not the locked 827d….
- REPORT §7 lists the patched hash under "Locked Digests".
- The flag must be computed, and the line should read 4/5 match with the deviation archived.

**M3. The ZM1 mechanism claim is contradicted by the report's own control.**
- `SNR − BareDeltaRaw = −0.0016`, CI `[−0.0035, +0.0004]`, split 6/10/4, p = 0.155.
- So the whole gain over `BareDeltaUnit` comes from not re-normalizing the centroids. Explicit Fisher debiasing and the denominator add nothing detectable.
- The narrative ("Removing … unit normalization AND penalizing … variance flips … null") and the "Variance-Debiased Fisher SNR" framing claim both parts.
- The canonical audit leaves out SNR vs BareDeltaRaw, even though `per_entity["bare_delta_raw"]` is already computed. The one contrast that settles the mechanism question has no check on the non-overlapping split.

**M4. "Persisting when language probes are excluded" overclaims the win over BareDeltaUnit.**
- `NoLang SNR − BDU`: split 13/7, sign test p = 0.263, BY q = 0.149, worst leave-one-out p = 0.078 (not significant even before correction).
- Only the win over Random survives language exclusion (+0.0755, 20/0).

**M5. The canonical-split evidence for ZM3 is weak and is presented as strong.**
- The preregistered macro endpoint shrinks 57%, from +0.170 to **+0.0725 [+0.004, +0.138]**.
- §5's headline `p = 2.76e-7` is for raw accuracy. That metric was not preregistered and is weighted toward French speakers (France is 415 of the 856 ZM3 entities), and French is a language where MF fails by construction.
- `EP_SR − PermSR` does **not** replicate: raw −0.028 (p = 0.41), macro +0.089 [−0.004, +0.179].
- The canonical CIs come from one training run and one derangement, so they miss training-seed variance. `PermSR`'s across-seed SD is 0.17.
- §4C's unqualified "beating … EP_PermutedSR" and §5's "NONE of the primary effects rely on…" are not supported for ZM3.

**M6. The ZM3 model-free (MF) control gets no information about the flip, by design.**
- `tgt_mf = X_tr @ w_MF`, and `w_MF` is never updated after the flip. So the primary contrast compares an arm that can revalue with one that, by design, cannot.
- "Matched-budget" means matched compute, not matched information.
- "Rewires … using ONLY 32 … reward updates" leaves out 25 epochs × 544 entities × 3 settles of offline EP replay. The 32 updates are the information source; the replay is what rewires.

**M7. The Haar null contains no information, so Z_L3-vs-Haar ≠ "semantic geometry".**
- Centering, PCA, L2 normalization and the ridge regression are all unchanged by an orthogonal rotation. A Haar-rotated copy of Z_L3 would therefore reproduce Z_L3's results exactly.
- Instead, Haar sits at chance: ZM2 0.1265, ZM3 0.50.
- So `Z_NULL_haar_random` holds no entity-country information. Every Z_L3−Haar contrast shows only that the embedding is informative versus noise.
- On top of that, Z_L3 inherits an 8.96% hit rate on Wikipedia target words.

**M8. Disjoint seeds are not disjoint data.**
- The dev seeds' test halves were drawn from the same out-of-sample pool, including `fresh_test`. About 1−0.5³ ≈ 87.5% of `fresh_test` entities landed in at least one dev test half during calibration.
- The dev scripts (`dev_calibrate_d417.py`, `dev_proto*.py`) are not in the lock.
- "100% unseen fresh Wikidata cohort" (`make_canonical_fixed_split`) is false relative to the study's own dev phase.
- The large structural effects (ZM2) are robust to this. The subtle ZM1 contrasts and the ZM3 magnitude are exposed.

**M9. The 20-seed p-values assume independence that doesn't hold.**
- The test sets overlap by about 50%, and every seed shares the same v4-train base. The exactness of the Wilcoxon and sign tests depends on independent seeds.
- I did a rough Nadeau–Bengio corrected-t check myself. Inputs: n_te/n_tr = 451/795 for ZM1/ZM2 (from the 1/451 granularity of the diffs) and 312/544 for ZM3 (from the settle counts).
- Results: ZM1 p ≈ 1e-6, ZM2 p ≪ 1e-6, ZM3 p ≈ 0.006. **All four primaries survive Holm.**
- These do not survive: `SNR−BDU` All (p ≈ 0.08) and Top-2 (≈ 0.08), and `NoLang SNR−BDU` (≈ 0.54). `SNR−PermSR` gives ≈ 0.02 before any FDR correction.
- The All-entity `SNR−BDU` result is rescued by the canonical split (+0.035, McNemar 3.4e-5).

**M10. The ZM2 framing overreaches.**
- With no cue flag and an occupancy shield that is never released, the first channel to latch wins. That makes it a **primacy latch**, and the cue always comes first. Order is never varied, so the results don't show the latch telling cues from distractors.
- What it holds is an 8-way channel index, not "Z_math semantic concepts"; all of Z_math's contribution is in the decoder that feeds it.
- "Chance 0.125" ignores class imbalance. France is 466/1246 ≈ 0.37 of top-8 entities, so a memoryless constant-France guess could plausibly match the canonical latch score of 0.417. The majority baseline is never reported.
- ZM2a and ZM2b are near-duplicates (0.3822 vs 0.3820). They are one piece of evidence counted twice in "4/4".

## m — Minor / Nits

1. The identity `‖μ‖² = 1 − σ²` holds only for the trace variance with a 1/n denominator. The code uses 1/(n−1), which gives `‖μ‖² = 1 − ((n−1)/n)·v`.
2. The train leave-one-out (LOO) subtraction is exact only if a `(p,v)` pair appears once per entity. Duplicate claim values would leave the entity's own contribution in. This affects training only.
3. Train LOO observations skip singleton values (`val_cnt ≤ 1`), but test observations use them. That's a train/test distribution mismatch.
4. `top8` / `zm3_top8` are chosen from label counts over the whole corpus, including test.
5. The `run_d417.py` docstring says the secondary family has m = 13; the lock and REPORT say 14.
6. The gradcheck runs at tolerance 1e-12, on one input, at two checkpoints, on Z_L3 only. It certifies the estimator, not the production gradients at tolerance 1e-5 (with 454 training caps). Also: "Boltzmann" EP is a misnomer for deterministic gradient flow, and the "exact finite-difference" check is really a central difference with ε = 1e-6.
7. The determinism check compares `python3` with `python3 -O` but never compares against `raw_runs[41711]` in `results_d417.json`. The receipts are not locked.
8. The replay's "100% REAL … zero synthetic" claim is false:
   - The ZM1 curiosity-node amplitudes and the ZM2/ZM3 edge weights are visual encodings.
   - ZM3 frames 18–20 are labelled `heldout_critic_off_eval` / `sr_critic_active=False` while EP training on SR targets is still running.
   - The ZM3 replay uses 21 epochs rather than 25, and a different random-number stream from the confirmatory run.
   - `ep_invariant_ok` is hard-coded.
   - The d414 check validates the schema only.
9. `M2_hat` is an exponential moving average (rate 0.15, roughly a 7-sample, order-dependent window), not a count estimate.
10. "0 QID duplicates" is true by construction. The number of dropped items, the risk of homonyms in the label fallback, and whether a dropped duplicate was in v4-train are not reported.
11. "Preserving accuracy on unchanged languages" has no pre-flip Fi/Ru baseline to compare against.
12. The language label is whichever language Wikidata lists first, so multilingual entities (Canada, Switzerland) get order-dependent labels.
13. "Zero ML libraries" is true. "Pure physics" is not: ridge regression, PCA and softmax cross-entropy are ML algorithms written in numpy.
14. ZM2 trials share distractor entities, so the McNemar independence assumption is approximate. The canonical split also has no immediate-readout ceiling, so retention can't be computed there.
15. Not verifiable from the enclosed files: the Bridge v2 E3 figure of −0.010, and how Z_L3 was built upstream. If `fc_lohe` couples all entities together, the leakage-free claims hold only conditionally.

---

## Strictest Permitted Claim Boundaries

**ZM1 — permitted:**
- On Z_L3, choosing one non-country probe by train-estimated raw centroid separation (SNR or BareDeltaRaw, which are indistinguishable) raises held-out top-8 country accuracy:
  - over random probe choice: +0.102 across 20 seeds; +0.074 [0.051, 0.098] on `fresh_test` (McNemar 3e-10).
  - over unit-normalized selection: +0.023 across seeds; +0.035 on `fresh_test`.
- The improvement over Bridge-v2-style selection comes from not re-normalizing the centroids. This fits the geometry: a raw centroid's squared norm already falls as the class's spread grows.
- The win over Random survives removing the language probes.

**ZM1 — not permitted:**
- "Fisher debiasing/denominator is the mechanism".
- A gain over BDU that persists without language probes.
- Any "semantic geometry" claim beyond "Z_L3 is country-decodable and the noise null is not".

**ZM2 — permitted:**
- A hand-specified 8-slot bistable latch with lateral inhibition and occupancy gating, and no cue flag, retains the cue-time linear decode of Z_L3 through 3 other-country inputs and 9 tu of silence:
  - 0.506 vs an immediate readout of 0.523, about 97% retention.
  - Fast decay and mid-delay `wc` zeroing both return it to about 0.124.
  - The result replicates on `fresh_test` (+0.31).
- Mid-delay ablation places the retained information in `wc`, not in leftover sensory state.

**ZM2 — not permitted:**
- Separating cues from distractors (it is primacy-only, and order was never varied).
- Holding "semantic concepts".
- Updating or releasing context.
- Gains measured against any baseline other than a uniform-random readout.

**ZM3 — permitted:**
- In a 96-bond U(1) oscillator body trained by centered ±β EP, with the estimator checked against finite differences under tight settling, retraining on targets passed through a learned country→language map after a terminal reward change gives a held-out, critic-OFF policy with selective macro accuracy of 0.772.
- The comparison arm is an MF arm that receives no post-flip information: 0.602, a gain of +0.170 across 20 seeds.
- On the single fixed split, the preregistered macro gain is +0.073 [+0.004, +0.138], from one training draw.
- The win over a random-derangement SR control holds on average across 20 derangements but **not** on the canonical split.
- Six of 87,360 evaluation settles failed to converge. That was a preregistered QC failure, and it cannot change the inference.

**ZM3 — not permitted:**
- SR beats a matched-information MF learner.
- An unqualified win over PermSR.
- "Rewiring from only 32 updates" without mentioning the offline replay.
- Production EP gradients being "exact".
- Preservation of the unchanged languages without a pre-flip baseline.

## Required to clear REVISE

1. Compute the provenance flag.
2. Label the QC deviation, disclosing both relaxed gates.
3. Rerun the 6 capped settles at 10× the step limit and report whether any prediction changes.
4. Add canonical SNR vs BareDeltaRaw.
5. Add Nadeau–Bengio-corrected p-values next to the 20-seed tables.
6. Report the majority-class baselines and the pre-flip Fi/Ru accuracy.
7. Rewrite the ZM1/ZM2/ZM3 narrative to fit the boundaries above.
8. State the dev/fresh data overlap.
