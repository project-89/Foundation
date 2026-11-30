**Verdict: `PASS-WITH-REPAIRS`**

The six preregistered contrasts are met as written and I found no arithmetic errors, but most of the interpretation does not survive.

I had no shell or file access in this session, so I ran nothing: every number below is recomputed by hand from the pasted material, and the diagnostics are proposed, not executed. The package is not complete: `d425_engine.py`, `d425_data.py`, `results_d427.json`, `artifacts/results_dev.json` and `reviews/fable_r1_review.md` are absent, so the core fitting routines, the loaders and splits, per-seed values, and closure of `M4-M6` and `m2-m5` are unaudited.

**Arithmetic reproduced:**
- **Wilcoxon, Holm, BH:** `2/2^20 = 1.9073e-06`; Holm `1.1444e-05` and `0.024679`; BH `2.2888e-06` and `0.003916`.
- **Nadeau-Bengio:** SE `sqrt(1.05)·0.020351 = 0.020854`, `t = 2.44`, `p ≈ 0.0247`, CI `[+0.0072, +0.0945]`; the S7 and S8 values also check.
- **CIs and leave-one-out:** all Student-t intervals and LOO means match.
- **McNemar:** `z = 7.59 / 4.92 / 1.19` are consistent with the three reported exact p-values.
- **`FB4` canonical means:** both the unweighted and query-weighted figures follow from the per-chain rows.
- **`FB5` and counts:** every PPL follows from its NLL; chunk tokens sum to `231,466`; `128,000 = 20·80·80`; `4,000` `R_super` applications is one per test sentence.

## Summary across `FB1-FB6`

| Rung | Prereg contrast | Why the primary control scores what it does | What the data support |
|---|---|---|---|
| `FB1` | Met (`+0.640`, 20/20) | The swapped operator tokens have zero embedding, so any commuting family gives `h(A) = h(B)`; `0.0000` is algebra | Intact arm is above zero on minimal pairs (`0.64`, range `0.29-1.00`) |
| `FB2` | Met (`+0.492`) | The label depends on `VMOD` tokens that the control deletes; its mode accuracy is chance (`0.2545 / 0.2535`) | Folding with `R_super` generalises to depth 2-3; the informative comparison is S3 against the flat arm |
| `FB3` | Met (`+1.000`, SD 0) | Each anchor carries 3 of 6 bits and information moves one hop per Euler step on a 3-hop chain | Richardson iteration of a linear solve converges |
| `FB4` | Met (`p_NB = 0.0247` plus canonical gate) | An isometry cannot fit many-to-one relations such as `P27` | A ridge-type map beats an orthogonal map; the fiber is inert |
| `FB5` | Met (`+0.060` nats) | The control is a component of the hybrid | Mixture beats component; the gauge part is `0.007` nats |
| `FB6` | Met (`+0.422`) | Baselines omit the size normalisation that defines the label; `0.5000 ± 0.0000` is fixed by generator constants | Whitening corrects class imbalance |

## BLOCKER

**B1. The lock and the pure-physics audit do not cover the code that does the work.** This is repairable read-only; the verdict assumes D1 clears, and becomes `FAIL` if it does not.
- `locked_code_sha256` hashes seven files in the d427 directory only.
- `fit_gauss_seidel_gauge_transport` (the whole intact arm of `FB1` and `FB2`), `fit_procrustes_pairs`, both Coherence Capital solvers, `transport_sequence_state`, and the loaders that define the test chunks and `fresh_test` are imported from `../d425_organ4_procrustes_gauge_npd/`, which is unhashed.
- `verify_prereg_lock` does not re-check dataset hashes, and the expected-hash constants live in the unlocked `d425_data.py`.
- The AST audit scans the same seven files, so `pure_physics_ast_clean = True` says nothing about the d425 modules. `d425_data.py` must read Arrow files, yet `pyarrow` and `datasets` are on d427's own forbidden list.
- "ALL MATCH (10/10)" is therefore true but does not bind the executed code.

## MAJOR

**M1. `FB4`: the "Fiber Bundle" is ridge regression and the fiber contributes nothing.**
- `P_raw = (UᵀU + 2I)⁻¹Uᵀ(V Q_B)` is exactly `W_ridge · Q_B`, with the same λ as the ridge arm.
- The `gamma_f = 0` ablation is at least as good in both protocols: `0.6545` vs `0.6540` (20-split) and `0.5975` vs `0.5972` (canonical).
- The fiber channel is scaled by `0.2` per hop, about `0.008` over three hops, before row normalisation, so "isometric fiber" is nominal.
- Against Ridge: `p_NB = 0.975`, W/L `9/11`, median `-0.0006`, and the two arms agree on 97.45% of canonical pairs (`102` discordant of `4,000`). The report's "Honest Ridge Comparison: FiberBundle exceeds Unconstrained Ridge" is unsupported; "indistinguishable" is the accurate word.
- The decisive ablation (Fiber Bundle minus base-only) is absent from the 12 secondaries.

**M2. `FB4`: the canonical `fresh_test` evidence is fragile.**
- McNemar `p = 3.3e-14` treats `4,000` pairs as independent, but they share queries, at most 75 `P150` tails, and entities across chains. The entity bootstrap implies SE ≈ `0.023` against McNemar's `0.0096` (design effect ≈ 5.8), i.e. `z ≈ 3.2`.
- The bootstrap clusters on query entity, while target sets are fixed by the first-hop hub (everyone with the same citizenship shares one), so its lower bound of `+0.0266` is probably optimistic too.
- The four `P495` chains (85-151 queries each) supply `0.6975` of the `0.735` summed per-chain difference, about 95%. The other six chains average `+0.006`.
- Under query weighting the Fiber Bundle scores `0.5372`: no better than the permuted-edge null (`0.5373`) and Haar null (`0.5339`), and below Identity (`0.5562`) and TransE (`0.5651`).
- On the largest 3-hop chain, `P27->P150->P47` (`n_q = 415`), the Fiber Bundle scores `0.3925`, Ridge `0.38` and Procrustes `0.375`, while Identity scores `0.5725`. The report does not mention this.

**M3. `FB3`: both truncated controls sit inside the light cone.** The numbers match the information argument exactly:
- One step gives per-slot `1/8` (observed `0.1225`).
- Two steps give `(1 + 1 + 1/8 + 1/8)/4 = 0.5625` (observed `0.5658`) and joint `(1/8)² ≈ 0.016` (observed `0.0194`).
- Greedy is capped at `1/8` by anchor ambiguity (observed `0.139 / 0.124`).
- No control is given three or more hops, and none is the closed-form `z* = L⁻¹H`, which the 80-step relaxation approximates.
- The relations are exact orthogonal maps of an additive two-attribute code, so held-out-edge generalisation is guaranteed by realisability.

**M4. `FB6`: the baselines are engineered to fail, and a one-line fix beats the intact arm.**
- A minority entity gets own-cluster weight `[1.10, 1.30]` against sibling weight `[1.40, 1.68]`, so the weighted and unweighted votes are wrong with certainty; nearest-centroid is observed at `0.0000` on minority in every seed.
- A size-normalised vote gets every case right from the generator constants: minority `[0.275, 0.325]` vs `[0.088, 0.105]`; majority `[0.138, 0.163]` vs `[0.075, 0.088]`. That is `1.000` against the intact arm's `0.9219` (computed, not run).
- The intact arm's majority accuracy is `2·0.9219 − 1 = 0.844`, so whitening over-corrects. The report omits this.

**M5. `FB1`: the primary test is a one-sample test in disguise.**
- The report does say "provably collapsing", but the Wilcoxon p-value then certifies only that the intact arm is above zero.
- The intact arm is 29 points worse than the commuting control on main-clause exact (`0.7095` vs `0.9995`) and worse on Depth-0 (`0.929` vs `0.982`).
- Optimisation budgets differ: 45 sweeps for the intact arm, 3 for the control.

**M6. `FB5`: the attribution overstates the gauge.**
- From KN3 to the static-atlas hybrid is `0.0525` nats; from static to gauge is `0.0069` nats, which is 11.6% of the gain, or `72.468 → 71.970` PPL (−0.7%). "Proving … genuine non-redundant structure" is hardcoded prose.
- No control separates gauge transport from simply having longer context (recurrence with `R = I`), and none removes the relaxation.
- The static hybrid reuses blend weights and β computed from and tuned for the gauge arm.
- "Classical_KN_Trigram" is not standard Kneser-Ney: the bigram backoff uses raw counts rather than continuation counts, with one fixed discount.
- The hybrid is worse than KN3 on Top-1 (`0.2480` vs `0.2504`) and MRR (`0.3510` vs `0.3515`), yet those cells are bolded.

**M7. `FB2`: the primary control is at its information ceiling.** The mechanism is real: `R_super` is applied, and the fold re-brackets into depth-1 clause operators in label order. But the fold changes three things at once (bracket detection, child-first reordering, masking of distractor nouns), and no control separates them.

## MINOR

- **m1.** The `FB5` and `FB6` trajectory audits are still tautological: moves are accepted only if energy does not rise, and the audit re-reads those stored energies. Only `FB3` closes `d425 m1`. `FB3`'s capital count is identical to its Lyapunov count, since `ΔC` is defined as `−ΔE`.
- **m2.** `FB6` invariants hold by construction: read-only anchors, placement that is a pure function of `P_0`, and the matrix-determinant lemma. Sherman-Morrison never influences a prediction; whitening is a static `inv(S_0)`. With `nematic_scale = 0.03` the relaxation is close to a no-op and has no whitening-only ablation. "2-hop" is 8-way classification followed by a fixed bijection.
- **m3.** Order disambiguation: `0.6742` against the shuffled-query null's `0.6603` is `+1.4` pp, within noise at `n = 574`. The report quotes only the lift over the weaker null (`+0.0767`).
- **m4.** S2 is the same vector as the `FB1` primary and S12 the same as the `FB6` primary, so the BH family has 10 distinct tests.
- **m5.** The 20-split test sets include val/test entities used in dev (560 of 2,321, 24%). "`n = 1,761`" is the entity pool, not the test n. The Fiber Bundle's `3,192` DOF against Procrustes's `2,016` is undisclosed.
- **m6.** `FB1` uses `x = idx % 16` with `kind = idx % 2`, which confounds subject parity with sentence type. "Unique noun clusters = `2.0000 ± 0.0000`" is that artifact.
- **m7.** `generate_report.py` claims zero hardcoded prose but hardcodes several conclusions, and its Ridge wording ignores significance.
- **m8.** "Zero nonlinear activation layers" is literally false: there is a per-step L2 normalisation, a softmax, a Hill gate and a clip. The commuting controls are trained by hand-coded backpropagation through time with projected gradient steps.
- **m9.** `results_d427.json` is neither hashed nor committed. Most of the 16 gates hold by construction (clamp, SVD projection, `120 == 120`) and are regression checks, not evidence.

## NOTE

- The Nadeau-Bengio ratio of `1.0` is conservative; the realised `n_test/n_train = 1161/1945 = 0.60` would give `p ≈ 0.006`.
- The Haar null at `0.5003` on the 20-split argues against pipeline leakage.
- The lock commit time equals `locked_at_utc` to the second, and fresh parity is stamped 11 min 46 s later. That is plausible for a chained script, but worth confirming.
- I cannot assess reuse of WikiText-2 `test` or `fresh_test` across d425 and d427; "harmful lag-2 gate" implies d425 results informed the design.
- The lock stores test-chunk token counts and test coverage, so the test split was read before the lock, for metadata only.
- Seeds outside the listed sets reach `fresh_test` in `FB4` with no guard, and `split_mode="test"` is an unused path to the test chunks.
- `seed*10+11` (`FB6`, seed s) equals `(s+1)*10+1` (`FB1`, seed s+1); this is harmless but not independent streams.

## Diagnostics for `REPORT_ADDENDUM.md`

All of these go in a new script outside the locked set, importing locked functions unchanged, and are labelled post hoc.

- **D1 (clears B1).** Hash `d425_engine.py` and `d425_data.py` now, at `c66f2dd`, and against d425's own lock; run `git status` on that directory; run the AST audit over both; hash `results_d427.json`; check the reflog for commit ordering.
- **D2 (`FB4`).**
  - Per-seed Fiber Bundle minus base-only with `p_NB`.
  - Canonical result without the `P495` chains.
  - Hub-level and two-way cluster bootstrap.
  - Query-weighted contrasts against the nulls, Identity and TransE, with CIs.
  - Calibration-edge counts per relation.
  - The 20-split restricted to `fresh_test` test entities.
  - A paired test against the shuffled-query null.
  - An account of the `0.3925` chain.
- **D3 (`FB3`).** `n_steps ∈ {3, 4, 6, 10, 20}`, the direct solve, and a 3-hop forward-plus-backward sum.
- **D4 (`FB6`).** Size-normalised vote, whitened nearest centroid, whitening without relaxation, and majority accuracy for every arm.
- **D5 (`FB5`).** A correct interpolated or modified KN trigram; an `R = I` recurrent hybrid; a no-relaxation ablation; a static hybrid with its own validation-tuned weight; paired Top-1 and MRR against KN3.
- **D6 (`FB1`).** A per-seed table of clustering against min-pair accuracy; the main-clause paired difference; the control at 45 sweeps.
- **D7 (`FB2`).** Flat transport with distractor nouns masked, to separate masking from re-bracketing.
- **D8.** A closure table for `B1`, `M1-M6`, `m1-m5` against the d425 review, and a statement of which splits d425's confirmatory run touched.
