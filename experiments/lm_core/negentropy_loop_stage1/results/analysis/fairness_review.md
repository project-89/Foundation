# Adversarial review of `fairness.md`

**Status.** POST-HOC review, plus two small EXPLORATORY runs. Nothing here is preregistered, and
nothing here changes a preregistered verdict.

**Integrity.**
- `shasum -c results/prereg_hashes_stage1.txt`: 18/18 OK.
- A SHA-256 snapshot of `negloop/`, `tests/`, `run_stage1.py`, `__pycache__/`, `stage1_main/` and
  `stage1_kv_matched/` was identical before and after my runs
  (`analysis/review_fairness_frozen_{before,after}.sha256`). It is also identical to the audit's
  `frozen_snapshot_after.sha256`.
- Both new runs imported negloop read-only with bytecode off. Each used 4 processes and took
  132 s and 4 s. All 12 unquantised A1 retrains reproduce the frozen per-seed test bits exactly
  (max |Δ| = 0.0).

**Files** (under `negentropy_loop/results/analysis/`):

| file | what it holds |
|---|---|
| `review_fairness_recompute.py` → `.json` | Independent re-implementation of the audit's key numbers from the raw `*_items.npz` files. Does not import `fairness_paired_stats.py`. |
| `review_fairness_recompute_b.py` → `.json` | Paired statistics for the two new runs. |
| `review_fairness_recompute_c.py` → `.json` | Paired against unpaired seed SE. |
| `review_fairness_a1_quant.py` → `.json`, `_items.npz`, `.log` | EXPLORATORY: A1 with its trained parameters quantised to 8, 6 and 4 bits. |
| `review_fairness_f_auto.py` → `.json`, `_items.npz`, `.log` | EXPLORATORY: F at 57 and 26 stored samples, choosing its own bandwidth. |

The notation follows the audit: d = A1 − comparator, and z = d / se_comb, with se_comb as the audit
defines it unless stated otherwise.

---

## 1. Confirmed (recomputed independently)

| claim | recomputed | source |
|---|---|---|
| Rule 5, T1: A1 − G | +3.092; se item / seed / comb = 0.069 / 0.538 / 0.542; **z 5.70** | `review_fairness_recompute.json` `R5` |
| Heat matching | Q_G/Q_A1 from 0.9942 to 1.0046 over all 9 (task, seed) pairs | same |
| T2 selection target | A′ val 0.108 (cand 1) against 0.259 (cand 39). The A′ cost of the mean-of-4 target is A1 0.151, B 0.178, C 0.077, E_signed 0.027; D, E_pos and F already picked their best A′ candidate | `M/T2` selection `val` |
| A1 at cand 39, T2 A′ test | 0.281 (seeds 0.3194 / 0.2652 / 0.2588); my retrain reproduces it bit-exactly | `review_fairness_a1_quant.json` |
| Byte ratios for F | 21360/2736 = 7.8×; 21360/1248 = 17.1×; 2736/1248 = 2.2×; 6096/1248 = 4.9× | arithmetic |
| E and F parity numbers | E_pos no-input random-mask −0.009 → d +0.139 (z 3.31); F_c208_fixed 0.142 → d −0.013 (z −0.37) | `R4_E`, `R4_F` |
| Rule 2 on T2 / T3 | d −0.178 (z −7.07) and −0.260 (z −6.54) | `review_fairness_recompute_c.json` |

**A check that could have failed and did not: the T3 statistical unit.**
- The 600 T3 test items fall into only 4 held-out combinations, so the item-level SE could have
  produced the T3 leads by itself.
- It did not. Every comparator except F leads A1 on **all four** combinations:

  | comparator | lead over A1 per combination | z over combinations (n = 4) |
  |---|---|---|
  | C | +0.448 / +0.085 / +0.423 / +0.109 | 2.72 |
  | D | +0.518 / +0.179 / +0.339 / +0.248 | 4.37 |
  | E_pos | +0.73 / +0.21 / +0.55 / +0.24 | 3.48 |
  | E_signed | all four positive | 3.47 |

- F_full against A1 changes sign across combinations (−0.18 / +0.15 / −0.17 / +0.23), so its T3
  "tie" depends on which combination is tested (`T3_per_combo`).

---

## 2. Corrections, most consequential first

### C1. The E "parity" variant is not parity: A1 has the direct cue path that was removed from E

**The asymmetry.**
- A1's energy couples *every* pair of oscillators, including visible–visible pairs. This is
  `init_params` in `body.py`: a full N×N triangle for K and L.
- The parameter counts confirm it: 156 = 2·C(12,2) + 2·12, and 342 = 2·C(18,2) + 2·18.
- So A1 conditions each target directly on the cue through its K and L bonds.
- E's body is built with visible–visible couplings set to 0 (`reservoir.py`: "visible-visible: 0").
  Its only direct cue path is `include_input`.
- Removing `include_input` while A1 keeps its visible–visible bonds is therefore an extra handicap
  on E, not a parity step.

**What the audit's own diagnostics show when only the real asymmetry (task masks) is removed.** The
`input_rand` variant uses random masks and keeps the direct path (`R4_E`):

| comparison | E_pos: d (z) | E_signed: d (z) |
|---|---|---|
| T3 | −0.185 (−4.13) | −0.190 (−3.69) |
| T2 A′, against frozen A1 | −0.199 (−4.27) | −0.167 (−2.99) |
| T2 A′, against A1 cand 39 | −0.047 (−0.87) | −0.015 (−0.25) |

- E still carries the one-mask-per-sample handicap in these runs. That handicap cost D up to
  0.10 bits (§C2).
- Removing *only* the direct path (task masks kept) still leaves E ahead on T3: d −0.235 (z −4.04)
  and −0.249 (z −4.05). E_signed also stays ahead on T2: −0.165 (z −2.67).

**The frozen selection table contradicts "the margin comes from the direct path".**
- E_signed candidate 50 has no direct input and n_hid 24. Its T2 A′ val was 0.419, against 0.460
  for the winner, 0.108 for A1's pick and 0.259 for A1's cand 39.
- Its T3 in-distribution val was 0.502, against 0.588 for the winner (`M/T2`, `M/T3` selection
  tables).

**Corrected reading.**
- At the parity step that matches a real asymmetry, A1 still loses to both E arms on T3 (z ≈ −4)
  and on T2 against the frozen A1. It ties on T2 only against A1 cand 39.
- The audit's result, "A1 ≥ E on T2 (+0.139, z 3.3) and ties on T3", needs both handicaps at once:
  no direct path and one mask per sample.
- The recommended re-run, "run E with `include_input=False`", would write this asymmetry into the
  next protocol. Parity needs one of two things:
  - E keeps the direct path, possibly restricted to A1's first-harmonic form; or
  - A1 also loses its visible–visible bonds.

### C2. "D ties A1 on T2 at matched size" uses the D the audit showed to be handicapped

The audit's 15-mask bracket (`diag_Dmin15.json`) is less handicapped than the 1-mask protocol, yet
it was left out of the verdict row and the summary (`R4_D`):

| comparison | 1 mask per sample: d (z) | 15 masks per sample: d (z) |
|---|---|---|
| T1: A1 (342) vs D [2] (326) | −0.007 (−0.24) | −0.048 (−1.70) |
| T2 A′: A1 cand 39 (342) vs D [2] (326) | −0.065 (−0.71) | **−0.164 (−3.14)** |
| T2 A′: frozen A1 (156) vs D [2] (326) | −0.216 (−2.43) | −0.316 (−6.44) |
| T2 A′: frozen A1 (156) vs D [1] (211) | −0.033 (−0.42) | −0.020 (−0.17) |
| T3: A1 (342) vs D [1] (211) | −0.087 (−1.20) | **−0.192 (−3.27)** |

**What the T2 "tie" rests on.**
- The tie holds only against a D with **one hidden unit**. Under random masks, 192 of D [1]'s 211
  parameters are the 96-way output head. A1 has no separate head.
- That D's seed means range from 0.008 to 0.369. So se_comb is 0.079–0.116, and the 95% interval
  on d is about ±0.16 to ±0.23 bits. This is absence of evidence, not a demonstrated tie.

**"Training only on the test mask is worth 0.09 / 0.28 / 0.18 bits" is overstated.**
- The random-mask comparator for those numbers also carries the one-mask data dilution.
- A D that is 4.5× smaller, with 15 masks per sample, scores 0.468 / 0.445 / 0.191.
- So task-mask knowledge is worth **at most** 0.085 / 0.187 / 0.127 bits.

**Corrected reading.**
- T1: tie.
- T2: D leads by 0.164 at A1's 342-parameter size (z −3.1). At 156 parameters the comparison cannot
  resolve anything smaller than about 0.2 bits.
- T3: D leads by about 0.19.

### C3. The F byte convention is asymmetric, and F's "tie" uses an untuned bandwidth

**The "all-in" budget counts learning-time state for F only.**
- It counts F's 3360-byte score table, which is working state used during learning; only its argmax
  is needed at prediction.
- It excludes A1's persistent chain state (6144 / 9216 B), which is also learning-time working
  state, and D's Adam state (10304 B).
- The strict-byte F also gets a fixed default bandwidth, while A1 got its val-selected
  hyperparameters.

**Under either symmetric convention, F beats A1 at float64 (`R4_F`).**
- *Exclude working state for everyone:*
  - T2, 1248 B: F_c208_auto 0.332 against 0.130, d −0.202 (z −5.24).
  - T1, 2736 B: d −0.192 (z −6.80).
  - T3, 2736 B: d −0.099 (z −2.41).
- *Include it for everyone:* A1 on T2 is 1248 + 6144 = 7392 B. That exceeds F_matched456 plus its
  table (6096 B), which scores 0.485: d −0.355 (z −8.06).

**Precision (new run).**
- The audit's 8-bit argument was untested. I quantised A1's trained parameters, per tensor and
  symmetrically, to 8 bits. A1 loses nothing (`review_fairness_recompute_b.json`):

  | task | Δ from float64 (bits) |
  |---|---|
  | T1 | +0.0008 |
  | T2 | −0.0002 |
  | T2 cand 39 | +0.0008 |
  | T3 | +0.0003 |

  - |z| ≤ 0.08 in every case.
  - Even at 4 bits, A1 loses at most 0.027 (T1, z −1.38).
- So the 8-bit convention is legitimate. But the margins the audit quotes (+0.47 / +0.33 / +0.18)
  come from F's untuned fixed bandwidth.
- With F choosing its own bandwidth at the same bytes, table excluded like A1's chains
  (`review_fairness_f_auto.json`):

  | task | A1 (8-bit) | F | d (z) |
  |---|---|---|---|
  | T1, 342 B | 0.421 | 0.384 | +0.036 (1.20) |
  | T2, 156 B | 0.129 | 0.027 | **+0.102 (2.23)** |
  | T2 cand 39, 342 B | 0.282 | 0.097 | +0.185 (3.15) |
  | T3, 342 B | 0.000 | 0.007 | −0.007 (−0.16) |

**Corrected reading.** F is decided by precision, as the audit says, but with different numbers:
- At float64, F beats A1 on every task under any symmetric state rule.
- At 8 bits, which is tested as lossless for A1, A1 beats F on T2 and ties on T1 and T3.
- "Equal all-in bytes → tie on T2" is the one reading that comes from an *asymmetric* rule.

### C4. The rule-2 T1 "not robust" verdict is itself not robust

**The audit reports the pooled estimate, d̄ = +0.070 ± 0.038, but not its verdict.** Pooled over
world seeds, the frozen verdict holds under three of four methods (`R2_T1_worlds`):

| pooling | d | SE | z | decorative? |
|---|---|---|---|---|
| random effects, SE over worlds | 0.070 | 0.038 | 1.84 | yes |
| inverse variance | 0.031 | — | 1.85 | yes |
| DerSimonian–Laird | 0.038 | — | 1.69 | yes |
| fixed effect | — | — | 2.22 | no |

**The single-world flip depends on the audit's unpaired seed SE.**
- The runner pairs learner seeds: the same seed gets the same predict RNG.
- With the paired seed SE that `rules.md` uses, world 2 gives z 1.82, and **0 of 5 worlds** cross 2
  (`review_fairness_recompute_c.json`).
- Even with the unpaired SE, 1 of 5 at z 2.11 is what multiplicity alone would produce.

**Disclosure.** Worlds 1–4 reused world 0's selected hyperparameters (cand 39 for both arms)
rather than selecting per world. This appears only in the `diag_fairness_runs.py` docstring.

**The real problem is that rule 2 depends on power.**
- The rule "C ≥ A1 − 2 SE" has no effect-size margin.
- The between-world SD of d is 0.085. At d̄ = 0.070, **6 worlds** would flip the verdict.
- So the recommended ≥10-world re-run will likely return "not decorative" through sample size
  alone. It needs a margin fixed in advance, as the draft's "preregistered margin" intended.

**Corrected reading.** Rule 2 on T1 is marginal (z 1.7–2.2 across pooling rules). It is not
overturned.

### C5. Wrong statistical unit for the seed SE

- `fairness_paired_stats.py` uses an unpaired seed SE, √(sd_a²/3 + sd_b²/3). Seeds are paired by
  the runner.
- Where the arms share hyperparameters, initialisation, stream and predict RNG, this inflates the SE
  heavily. Rule 3 on T2 is the clearest case:
  - per-seed B − A1 = 0.024, 0.028, 0.024;
  - unpaired z = 1.16, paired z = 5.16.
- Rule 3 on T1: 4.52 unpaired against 7.29 paired.
- The audit says it "flags every verdict that changes between" its three SEs. It never computed the
  paired one, which `rules.md` in the same folder uses. As a result the two documents report
  z = 1.2 and z = 5.2 for the same T2 difference.

### C6. "H is the uniform predictor" is false on T3 and at T2 A_after_A

- Frozen H minus uniform on T3, per seed: −0.079 / **−1.631** / −0.130 (mean −0.613).
- On T2 A_after_A, seed 0 scores −1.341 against uniform −0.733 (`R7_H_vs_uniform`,
  `PS rule7_H`).
- The audit quotes only T1 (+0.001) and T2 A′ (+0.002).
- Rule 7 (H ≤ 0) is unaffected; it holds more strongly. But the selected H configuration is not
  inert: on some seeds it predicts confidently and wrongly. This bears on the draft's "stores
  coherence but no predictive information" reading.
- H at r* *is* uniform to within 0.004 (confirmed).

### C7. Smaller points

- **Efficiency.** "C is 9–28× more efficient per chain on T1/T2/T3": the ratios are 9.2 (T1) and
  27.7 (T2). On T3 the ratio is undefined, because A1's efficiency is −0.002.
- **G.** "G's negative scores are miscalibration, not anti-learning" is given without evidence.
  `thermo.md` shows G falling from −1.55 (untrained) to −3.49 on T1 seed 0, and calls the A1 − G
  margin a mix of "no learning" and "anti-learning". The verdict is unaffected.
- **C's exact conditional draw** "cannot explain C's lead" is asserted without a citation. The
  supporting evidence exists in `bughunt/d2_T1_sel.json` and `d2_T3_sel.json`: A1 with long predict
  chains gains ≤ 0.012 bits (T1 val 0.338 → 0.350; T3 held-out −0.015 → −0.006). It should be
  cited.
- **Coverage.** Grid coverage (4/12 for F against 4/72 for A1) is listed as an asymmetry with no
  evidence that it matters. F's four candidates span ≤ 0.009 val bits on T1 and T2.

---

## 3. Net effect on the rule-4 reading

The audit's row, "'A1 loses to D, E and F' does not survive parity", should read:

- **T3.** A1 loses to D (15-mask, z −3.3) and to both E arms (mask parity with the direct path
  kept, z −3.7 and −4.1). F depends on precision: a tie at 8 bits, z −2.4 at float64.
- **T2.** A1 loses to E and D, or ties them, depending on A1's size and selection target. F depends
  on precision: A1 wins at 8 bits (z 2.2), F wins at float64.
- **"Not passed" holds under every variant**, as the audit says.

## 4. Changes to the recommended re-runs

- **E.** Do not drop `include_input` unless A1 also loses its visible–visible bonds. Give
  mask-agnostic E and D several masks per sample.
- **D.** Report matched *hidden width* as well as matched total parameters. Total-parameter matching
  forces D to 1–2 hidden units.
- **F.** Apply one rule to every arm's learning-time state: A1's chains, D's Adam state and F's
  table. Use 8-bit accounting, which is tested as lossless for A1 in this review. If F's table is
  excluded, let F choose its bandwidth.
- **Rule 2.** Add an effect-size margin, use the paired seed SE, and pool over worlds with random
  effects.

**Caveats.**
- My quantisation and F runs use world seed 0 only.
- F_c57/c26_auto still omit the 3360-byte table from its budget, which is intended.
- E at mask parity was not re-selected and still uses one mask per sample. Both handicap E, so the
  E conclusions above are conservative.
