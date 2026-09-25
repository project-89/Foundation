# Bug hunt: why A1 scores ~0 on T3 and 0.13 on T2 (EXPLORATORY / POST-HOC)

All diagnostics below are exploratory and post hoc. They are not part of the frozen stage-1 run and create no credit. Scripts and raw outputs are in
`results/analysis/bughunt/`. The scripts import `negloop` read-only, with bytecode writing disabled. At most 4 processes ran at a time, and every script finished in under 16 minutes of wall time.

- **Evaluation sets.** Diagnostics are scored on VAL sets only. For T3 this means the in-distribution `val` and the diagnostics-only `val_heldout`.
- **Test-split use.** The test split was used for one thing only: checking that a retrained model reproduces the frozen per-seed number bit for bit.
- **No tuning.** Nothing was tuned or re-selected.

## Verdict: NO DEFECT FOUND

No implementation defect explains A1's T2 and T3 deficit. Each suspected mechanism was checked separately.

**Mechanisms ruled out:**
- a wrong gradient;
- chain mis-mixing;
- a biased predict protocol;
- sign or index errors in hidden-unit handling.

**What the evidence points to instead:**
- **T3.** This is a real property of maximum-likelihood fitting of the *training* distribution with this energy family. The exact optimum of the A1 family fails on held-out combos whenever it is trained on the 12 train combos. It composes when trained on all 16 combos.
- **T2.** This is a real property of relearning in this family, made worse by the preregistered T2 selection criterion, which picks the slowest learner. It is not an estimator artifact: exact and near-exact learners reproduce it.

**Minor, non-outcome-relevant items found:**
- a small window/discretization bias in the estimator, confined to hidden bonds;
- a PCD-lag hypothesis from a block-level test (d6). A per-window test (d7) refuted it.

## 0. Inputs and integrity

- **Hashes.** `shasum -a 256 -c results/prereg_hashes_stage1.txt` gives 18/18 OK. The same check was re-run at the end, still 18/18. `find -newermt 16:14` over `negloop/`, `tests/`, `run_stage1.py`, `results/stage1_main/` and `results/stage1_kv_matched/` returns nothing, so none of them was touched.
- **Reproduction.** Retraining with the run's code, the selected hp and learner seed 0 (d1) reproduces the frozen seed-0 test bits exactly:

| task | arm | reproduced | frozen JSON |
|---|---|---|---|
| T1 | A1 | 0.4337365591553273 | 0.4337365591553273 |
| T2 | A1 | 0.12617565479079867 | 0.12617565479079867 |
| T3 | A1 | 0.04690600506907796 | 0.04690600506907796 |
| T3 | C | 0.2510061476177243 | 0.2510061476177243 |

  Sources: `d1_*_sel.json`, `d1_T3_C_sel.json`, `stage1_main/*.json`.
- **Paired frozen test gaps.** Per item, seed-averaged, 600 items, from `stage1_main/*_items.npz` (A1 = A1_replica):

| task | A1 − C | A1 − B_precise |
|---|---|---|
| T3 | −0.260 ± 0.027 | −0.011 ± 0.006 |
| T2 | −0.178 ± 0.019 | −0.025 ± 0.005 |
| T1 | +0.034 ± 0.023 | — |

## (1) Does A1 follow the exact KL gradient in the trained regime?

### (1a) Tiny exact instances (`tiny_exact.py`, `d3_tiny.py`)

**Setup.**
- Tiny worlds use the same `PrototypeWorld` class: n_vis 4, 16 bins, κ 4.
- The model is the A1 family at n_hid 1, which is exactly A1's family.
- The hidden unit is marginalised analytically (log I0). Visible coordinates are integrated on a 20⁴ grid.

**Engine validation.** Against a brute-force 4-D grid built on negloop's own `EnergyModel`, the engine agrees to max |Δlog p| 7.1e-15, |ΔC| 5.1e-15 and |ΔE[z_h\|v]| 1.0e-15. Changing the grid from G = 20 to G = 36 changes the KL by less than 1e-9.

**The comparison.** The run's A1_replica code (η .02, λ 1e-4, init .5, R 32, windows 25/25, dt .02) was run against an exact-statistics online learner. The exact learner uses the same init, stream and update law, but takes exact clamped and model expectations at every step.

| n = 3000 | KL (bits), A1 / exact | val bits, A1 / exact | held-out val, A1 / exact |
|---|---|---|---|
| tT1 (Bayes 0.983) | 2.3751 / 2.3408 | 0.254 / 0.264 | – |
| tT3 | 1.1395 / 1.1271 | 0.050 / 0.054 | −0.122 / −0.117 |

The two stay within 0.035 KL bits at every checkpoint (`d3_tiny_online_tT{1,3}.json`).

**Tiny T2 (A → B → A′, `d4_tiny_T2_eta*.json`).** A1 tracks the exact learner through both world switches:
- A′ at n = 3000: 0.257 vs 0.263 (η .005) and 0.310 vs 0.316 (η .02).
- A after B: −0.476 vs −0.480 and −1.156 vs −1.130.

**Trained-regime gradient check (1b).** At A1's final tiny parameters, the estimator was averaged over 3000 training windows and compared with the exact expected gradient:

| world | cos | rms(est−exact) | rms SE | params with \|z\| > 3 |
|---|---|---|---|---|
| tT3 | 0.982 | 0.0101 | 0.0105 | 0/30 (max 2.34) |
| tT1 | 0.985 | 0.0106 | 0.0103 | 5/30 |

The five tT1 outliers are **all hidden-unit bonds**: K24 7.6, L34 5.6, K14 4.8, L04 4.1, K04 −3.7. This is the window/persistence bias that ARCHITECTURE §9 risk 6 predicts. It is small, and its effect on the outcome is +0.034 KL bits and −0.010 val bits.

### (1b) Full scale, trained regime

**Estimator bias at fixed trained parameters (`d2_{T1,T3}_sel.json` §grad_bias).** A1's own estimator, averaged over 3000 windows, was compared with a precise gradient. The precise gradient uses hidden units relaxed from uniform for 300 + 300 steps and 256 fresh chains run 2000 + 8000 steps.

| task | cos | rms diff | rms SE | rms gradient | params with \|z\| > 3 |
|---|---|---|---|---|---|
| T3 | 0.9995 | 0.0074 | 0.0096 | 0.215 | 6.7% |
| T1 | 0.9986 | 0.0074 | 0.0096 | 0.136 | 7.9% |

The Euler–Maruyama bias (dt .02 vs .005) is rms 0.0045 (T3) and 0.0061 (T1).

**Near-exact gradient descent on the same family (`d8_nearexact_*.json`).** Same init, stream, η and λ. The update is the same law (`a1_update`, identical to `_update`) on mini-batches of 10 with η×10. The clamped phase uses fresh hidden phases (150 + 100 steps). The free phase uses 128 chains advanced 10 time units before measuring.

| run, n = 3000 | val bits | held-out val | true-gradient rms |
|---|---|---|---|
| T3 s0, near-exact / A1 | 0.201 / 0.357 | −0.135 / −0.015 | 0.080 / 0.207 |
| T3 s1, near-exact / A1 | 0.190 / 0.290 | −0.210 / −0.052 | 0.062 / – |
| T1 s0, near-exact / A1 | 0.337 / 0.338 | – | 0.085 / 0.138 |
| T2 s0 (A′ val), near-exact / A1 | 0.075 / 0.105 | – | 0.040 / 0.042 |

Near-exact descent reaches a point closer to KL-stationary, but it is **not** better on T2 or T3 (it is worse on T3). The gradient estimator is therefore not what limits A1.

## (2) Free-chain mixing at trained couplings (`d2_*`, `d7_*`)

**Fresh chains (256 chains, 400 time units).**
- **T3.** The combo label switches with probability 0.41 per 0.2 time units. Every chain visits 15.99 of 16 combos (minimum 15). R-hat of the visible statistics has max 1.029 and median 1.008.
- **T1.** Switch probability 0.14 per 0.2 time units; every chain visits 4 of 4 combos; R-hat max 1.019.

**The learner's own persistent chains at frozen parameters.**
- They switch labels with probability 0.64 per window (T3) and 0.30 (T1).
- Their occupancy matches the fresh chains: held-out combo mass 0.082 vs 0.077.

**During learning (d7, the equilibrium recomputed at every window's parameters, 100 windows).**
- The negative-phase lag has rms 0.0157 against an SE of 0.0223, with only 0.6% of parameters at |z| > 3.
- The median per-window cosine between the used update and the true update is 0.975.
- No PCD bias is detectable.

**Superseded d6 result.** The block-level version (`d6_pcd_lag_T3.json`) showed an apparent lag of rms 0.11–0.28. That was an artifact: the equilibrium itself drifts within a block (equilibrium combo-occupancy TV is 0.44 between window 0 and window 99; the median between consecutive windows is 0.18). The end-of-training snapshot of 9/32 chains on held-out combos (binomial P = 5e-4 against 0.077) has the same cause.

**Consequence.** At η 0.02 the model's mode weights fluctuate strongly from sample to sample. This is a step-size property, not a sampler defect.

## (3) Is the predict protocol equally exact for A1, C and E?

**A1.** A1's protocol (RB conditionals, chains from uniform init) has converged at its trained parameters.
- **T3 held-out val.** The standard protocol gives −0.015. A 40× longer protocol (64 chains, 2000 + 2000 steps) gives −0.006, and dt .005 gives −0.003. The TV between standard and long (0.028) is below the TV between two standard seeds (0.038).
- **T3 in-dist val.** 0.357 standard vs 0.354 long.
- **T1 val.** 0.338 standard vs 0.350 long; TV 0.023 vs 0.031 between seeds.
- **Tiny instances.** The protocol matches the exact predictive: TV 0.004 on tT3 (−0.121 vs −0.122 bits) and 0.031 on tT1 (0.251 vs 0.254).

**C.** C's protocol is exact by construction: it starts from an exact conditional draw and uses the closed-form projected normal.

**E and the arms are not like for like.** E is not an energy-model predictive. It always selected `include_input=True`, so its linear softmax sees the raw cue and is trained discriminatively on the exact test mask. That path alone (D with `hidden=[]`, no reservoir; `d5_linear_readout.json`, mean of 3 seeds at lr .003 / .01) scores:

| task | val bits |
|---|---|
| T1 | 0.421 / 0.398 |
| T2, A′ | 0.386 / 0.421 |
| T3, in-dist | 0.548 / 0.569 |
| T3, held-out | 0.317 / 0.381 |

Most of E's edge is this discriminative, additive readout. It is not the reservoir, and it is not a defect of A1.

## (4) Hyperparameter coverage and learning curves

**What the grid drew.** The k = 4 candidates from the 72-entry grid were cand 1, 21, 39 and 50:

| cand | η | λ | n_hid | init |
|---|---|---|---|---|
| 1 | .005 | 1e-4 | 6 | .5 |
| 21 | .01 | 1e-4 | 12 | .5 |
| 39 | .02 | 1e-4 | 12 | .5 |
| 50 | .02 | 1e-2 | 12 | .1 |

η .04 and n_hid 24 were never drawn. T is fixed at 1 by design (it is a unit), and the windows are fixed at 25/25.

**What was selected.**
- **T1 and T3: cand 39**, the largest η drawn.
- **T2: cand 1**, the slowest learner. The preregistered T2 score is the mean of 4 eval points, and A_after_B dominates it (−1.58 at cand 1 vs −2.72 at cand 39).

A′ val per candidate (frozen JSON):

| arm | cand 1 | cand 21 | cand 39 | cand 50 |
|---|---|---|---|---|
| A1 | 0.108 | 0.239 | 0.259 | 0.096 |
| C | 0.321 | 0.352 | 0.397 | 0.398 |

So the T2 value of 0.13 is partly a product of the selection rule. C still beats A1 at every candidate.

**Probes on T3 (VAL only, n = 3000).** In-dist val / held-out val:

| config | val | held-out val |
|---|---|---|
| selected | 0.357 | −0.015 |
| η .04 | 0.369 | −0.151 |
| n_hid 24 | 0.372 | −0.019 |
| cand 50 | 0.176 | −0.100 |
| cand 1 | 0.220 | −0.079 |

No drawn or undrawn setting composes.

**Learning curves (selected hp, seed 0; stream extended with fresh train-world samples).**

| n | 1000 | 3000 | 4500 | 6000 | 9000 |
|---|---|---|---|---|---|
| A1 T3 in-dist val | 0.269 | 0.357 | 0.446 | 0.441 | 0.541 |
| A1 T3 held-out val | −0.107 | −0.015 | 0.051 | 0.067 | 0.167 |
| C (cand 1) T3 held-out val | 0.031 | 0.266 | – | 0.339 | 0.378 |
| A1 T1 val | – | 0.338 | 0.333 | 0.362 | 0.333 |

A1 is still improving on T3 at 3000 samples but stays far below C at every n. T1 has plateaued.

## (5) Can the A1 family represent the T3 world?

**Full scale.** The same code and hp, trained on 3000 samples of the factorized world (all 16 combos), score in-dist val 0.337 and **held-out val 0.280**, against −0.015 when trained on the train combos (`d1_T3_fact.json`). The model trained on the train world puts 0.077 of its equilibrium mass on held-out combos. For comparison, the data-labelling floor is 0.043 and a factorized world would put 0.25 there. The model has learned the training world's cross-block exclusion.

**Tiny, at the exact optimum** (Adam on the exact KL, `d3_tiny_capacity_{0,1,2,4}.json`; n_hid > 1 is the RBM-structured subfamily). Each cell is KL / in-dist val / held-out val:

| n_hid | fit to TRAIN world | fit to FACTORIZED world |
|---|---|---|
| 0 | 1.049 / 0.080 / −0.098 | 0.897 / 0.076 / +0.082 |
| 1 | 0.798 / 0.102 / −0.120 | 0.671 / 0.121 / +0.146 |
| 2 | 0.522 / 0.158 / −0.077 | 0.440 / 0.125 / +0.154 |
| 4 | 0.492 / 0.172 / −0.190 | 0.423 / 0.153 / +0.220 |

Reference Bayes ceilings: in-dist 0.288 (train world); held-out 0.292 (factorized) and −0.271 (train-world lookup).

**Reading.** Better maximum-likelihood fits of the train world do not compose, and at n_hid 4 they compose worse. The same family composes when it is shown the combos. The T3 failure is a property of the objective, the family and the data, and it would persist under exact gradients.

**Interpretation (not tested at tiny scale).** C cannot represent combo-level exclusions, because its visible marginal is Gaussian. That would explain why C partly composes: held-out 0.266 against in-dist 0.393.

## (6) Hidden-unit sign and indexing

**By derivation.** The following all match body.py's energy:
- the energy and gradient: dE/dφ_k = Im(M_kj z_k z̄_j);
- the conditional H_t = Σ_j conj(M_tj) z_j + h_t;
- the update signs: K += η Re ΔC, L += η Im ΔC (L_ij on the sin(φ_i−φ_j) term), h += η Δm;
- the replica clamp mask, which clamps visible coordinates only in rows 0..R−1.

**Numerically:**
- the independent engine agrees with negloop to 1e-14;
- A1 at n_hid 1 tracks the exact learner (§1a);
- the full-scale estimator, including hidden–hidden entries, agrees with the precise gradient (cos 0.9995).

No error found.

## Caveats

- **Seeds.** One world seed (0). The near-exact T3 comparison was run on 2 learner seeds; everything else on 1.
- **Tiny instances.** These use n_vis 4.
- **Near-exact learner.** It changes the batch size (10) as well as the estimator.
- **Standing of the evidence.** All of this is exploratory evidence about mechanism. It is not a re-analysis of the preregistered endpoints.
