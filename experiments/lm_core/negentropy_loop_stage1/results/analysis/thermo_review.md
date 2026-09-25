# Adversarial review of thermo.md (stage-1 thermodynamics)

*Review, 2026-09-22. Every number below comes from the frozen files or from my own computation. Paths
are relative to `negentropy_loop/`. Two new diagnostics are **EXPLORATORY / POST-HOC**. They use the
T1–T3 train streams only, touch no val or test item, tune nothing and use at most 4 processes:*

- `results/analysis/review_thermo_d2_t2t3.py`, with its `.json` and `.log` (183 s);
- `results/analysis/review_thermo_reset_entropy.py`, with its `.json` and `.log`.

## Integrity (re-checked)

- **Preregistration hashes.** `shasum -a 256 -c results/prereg_hashes_stage1.txt` passes for all
  18 files, before and after my diagnostics.
- **The hash file does not cover the result files.** thermo.md relied on mtimes for those.
- **Result files.** I checked all 14 files in `stage1_main` and `stage1_kv_matched` against
  `results/analysis/frozen_snapshot_before.sha256`. All are OK.
- **No frozen file changed.** No frozen file is newer than my scripts.
- **Reproduction.** My T1–T3 rerun reproduces the frozen A1_replica Q_bath exactly (|ΔQ| = 0 in 9 of 9
  seed × task runs). The onebody cand-50 Q also reproduces: 4446.225, 4715.270, 4558.850.
- **Wording.** thermo.md's "12 checks" are **6 distinct trajectories, each replayed twice**, because
  EXP1 and EXP2's full-stream replay are the same computation.

## Numbers recomputed and confirmed

| claim | recomputed | source |
|---|---|---|
| T1 eff ratio 71.8×, bits 0.859, heat 83.8× | 0.1641 / 0.002284 = 71.8; 0.3605/0.4198 = 0.859; 3.832e5/4573 = 83.8 | stage1_main T1 JSON, per-seed `thermo_full` |
| T2 29.4×, 51%, 15× | 1.455e5/4949 = 29.4; 0.0667/0.1296 = 0.515; 15.1 | T2 JSON |
| Rule 5 diff / comb SE / z | T1 +3.092 / 0.538 / 5.75; T2 +0.679 / 0.039 / 17.25; T3 +1.981 / 0.474 / 4.18 | T{1,2,3} JSON, test bits (T2: A′ after A′) |
| Heat matching | Q_G/Q_A1 per seed: T1 0.9967, 1.0012, 1.0010; T2 0.9987, 1.0046, 1.0035; T3 0.9942, 0.9969, 0.9964 (max deviation 0.58%) | `thermo_full` Q_bath |
| G − its untrained | −0.960 / +0.299 / −0.965 | `untrained_test` |
| D2 A1_replica at trained state | +0.047 ± 0.003 (seeds 0.047, 0.049, 0.043); W_clamp on/off 7.09e4 / 5.67e4 = 1.25 | `diag_thermo_posthoc.json` |
| Closure gate | largest per-seed closure_rel 2.14e-3 (E_pos, T1). Untabulated arms are also < 1e-2 (E_signed 2.07e-3, H 1.76e-3, G 1.56e-3) | `thermo_full.closure_rel` |

The arithmetic is right. The problems are the normalisation, the units and the inference.

## Corrections

### 1. [Major] "Per chain" halves the onebody's resource. The matched-HP direction is a unit artifact.

**What each chain does per sample.**

- A1_onebody runs one chain for **2 time units per sample**: a 50-step clamped window, then a 50-step
  free window (`contrast.py::_onebody_windows`; `thermo_full.sim_time` = 6000).
- Each replica chain runs **1 time unit** (sim_time = 3000). A replica chain does *either* the clamped
  job *or* the free job. The onebody does both.
- The apparatus-matched unit is therefore chain-time, or equivalently one clamped + free pair.
- thermo.md mentions this only in its limitations (0.76 vs 2.0 k_B per chain-time). It never carries
  it into section 3.

**Selection table, re-normalised** (VAL, learner seed 1000; from `thermo_extract.json`):

| task | cand (init) | heat per chain, rep:one (thermo.md) | heat per chain-time, rep:one | eff per chain-time, one:rep |
|---|---|---|---|---|
| T1 | 1 (0.5) | 0.652 | **1.304** | 1.04 |
| T1 | 21 (0.5) | 0.648 | **1.296** | 1.09 |
| T1 | 39 (0.5) | 0.682 | **1.364** | 1.17 |
| T1 | 50 (0.1) | 0.053 | 0.106 | 0.11 |
| T2 | 1, 21, 39 (0.5) | 0.447, 0.502, 0.444 | 0.893, **1.004**, 0.887 | undefined (val ≤ 0 for both arms) |
| T2 | 50 (0.1) | 0.061 | 0.123 | undefined |
| T3 | 1, 21, 39 (0.5) | 0.497, 0.467, 0.557 | 0.994, 0.933, **1.114** | 0.83, 0.80, 0.81 |
| T3 | 50 (0.1) | 0.031 | 0.063 | 0.06 |

- **Per chain-time, the replica pays more heat in 5 of 12 cells** (bold), including all three T1
  cells at init 0.5.
- The replica is robustly cheaper only at init 0.1, where it pays 0.06–0.12 of the onebody's heat.
- **The claim "less heat-efficient ... in all 12 cells" is also wrong as worded.** All four T2 cells
  have negative val scores (−0.236 to −0.464), so bits per heat is undefined there. Only heat is
  defined.

**D1's equal-apparatus comparison (onebody vs replica R = 1).** Both use 2 chain-time units per
sample (`diag_thermo_posthoc.json`, EXP1).

- In **6 of 6 seed × HP pairs** the onebody has *less* booked heat (ratios 0.54–0.80; mean 0.69 at
  cand 50 and 0.60 at cand 39) and *at least as many* val bits.
- Booked efficiency favours the onebody: 0.115 vs 0.064 (1.8×) and 0.067 vs 0.035 (1.9×).
- At the replica's own pick (cand 39, R = 32), heat per chain-time is 5988 for the replica against
  4535 for the onebody (1.32×). Efficiency per chain-time is 0.134 for the onebody against 0.111.

**Consequences.**

- The section-3.2 and summary statement "at matched settings the single body is the less
  heat-efficient one per chain" should be withdrawn.
- The same applies to section 3.3's "1.5–32× less heat per chain in every selection cell" and to its
  heading "why a single body pays more per chain".
- **On the frozen configs**, per chain-time efficiency is 0.328 (onebody) against 0.146 (replica),
  a factor of 2.25. thermo.md's "0.164 vs 0.146, close" is not the right picture.
- **The 83.8× decomposes as 32 clamped + free pairs × 2.62** in heat per pair. It does not decompose
  as "64 chains × 1.31".

### 2. [Major, new] The onebody has an unbooked reset-entropy term of the same size as its booked heat

**The mechanism.**

- Each onebody injection overwrites visible phases that have just thermalised in the free window. The
  ledger books only ΔU (W_clamp).
- The minimum entropy cost of that many-to-one overwrite (Landauer) appears in no ledger.
- In the replica, the clamped visibles sit exactly at x_{t−1} before injection. The measured
  max |φ_vis − x_{t−1}| is **0.0**, so their overwrite removes no thermal entropy. Its free chains are
  never reset.

**The measurement** (`review_thermo_reset_entropy.json`, T1 train stream, cand 50, seeds 0–2):

- H(φ_vis,pre − x_{t−1}) is 8.39–8.43 nats (kNN on the 6-torus) and at most 8.56–8.60 (the sum of
  marginals).
- H(data) is 6.24 nats (Monte Carlo with the exact density).
- The entropy removed per injection is therefore **about 2.1–2.4 nats per sample**. This is a ceiling,
  because the estimate does not condition on the retained hidden phases.
- For comparison, the booked Q is **1.48–1.57 k_B per sample**. At cand 39 (seed 0) the removed
  entropy is 1.95–2.12 nats against 3.28 booked.

**Effects.**

- **On the headline.** Charging the ceiling lowers the onebody-vs-replica efficiency ratio from 71.8×
  to about **28×**. The conclusion "apparatus, not learning physics" survives.
- **On the per-body comparison.** Once the ceiling is charged, the onebody goes from 0.60–0.69× of
  R = 1's heat to 1.02–1.75×.
- **Net result.** The per-body direction, in either direction, lies inside a term the ledger does not
  book. **These data cannot say which body is more heat-efficient per unit of apparatus.**

### 3. [Moderate] "The 70× is almost entirely the number of chains" contradicts D1

- Section 3.2 first attributes the gap to chain count (64 × 1.31). D1 then shows that the heat factor
  from chain count is **3.4× at cand 50 but 42× at cand 39**.
- The split is interaction-dominated and depends on the order in which the factors are taken. The
  summary picks one order (3.4 × 24.7).
- **Coupling scale is partly an outcome of R.** At cand 50 the trained rms |M_vis-hid| is 0.414,
  0.237 and 0.098 for R = 1, 4 and 32 (init ≈ 0.14). "Chain count" and "coupling scale" are
  therefore not independent factors.
- **At cand 39, coupling scale is mostly the init.** The couplings go from 0.71 at init to 0.70–0.87
  trained, because λ = 1e-4 barely decays them. The "coupling-scale" factor is largely the
  init_scale choice.

### 4. [Moderate] "Bits barely move (+0.03 from 1 to 64 chains)" compares two different estimators

- The +0.03 compares the onebody (1 chain) with the replica at R = 32.
- **Within the replica estimator, going from 2 to 64 chains raises val bits:**
  - cand 50: +0.084 (0.196 → 0.280; per seed +0.164, +0.068, +0.019);
  - cand 39: +0.062 (0.257 → 0.319; per seed +0.052, +0.035, +0.099).
- All 6 are positive, which is 24–43% of the R = 1 value.
- On frozen T2 test at identical hyperparameters, the onebody gets only 51% of the replica's bits.

### 5. [Moderate] Rule 5 barely tests learning on T1 and T3

G ends below the shared untrained state, so an A1 that never learned nearly passes rule 5:

| task | untrained A1 − G | combined SE | z | per seed |
|---|---|---|---|---|
| T1 | +0.960 | 0.627 | 1.53 | +1.94, +0.40, +0.54 |
| T3 | +0.965 | 0.485 | **1.99** | +1.91, +0.03, +0.96 |
| T2 | −0.299 | 0.150 | −1.99 | −0.37, −0.08, −0.45 |

- On T2, G beats the untrained state. **T2 is the only task where rule 5's comparator is
  informative.** thermo.md's "passes on T3 only because G is so negative" is correct but understated:
  a zero-learning body misses the 2-SE bar on T3 by 0.01 SE.
- **Unit caveat.** With n = 3 per arm, the "z" values are Welch t statistics with about 2 degrees of
  freedom:
  - T1: p = 0.029;
  - T2: p = 0.001;
  - T3: p = 0.052.

  The rule passes as preregistered (> 2 SE), but calling these "z" invites a normal reading.

### 6. [Confirmed, and extended] The ~95% injection share holds on T2 and T3

- thermo.md applied the T1-only D2 figure to rule 5 on all tasks and to the Goldt–Seifert section
  without measuring it elsewhere.
- **My rerun** uses train-stream blocks only; the T3 `world` is the held-out test world, so no fresh
  draws were taken from it. It gives the share of heat caused by updates at n = 2700:
  - T1: +0.048 ± 0.021 (consistent with D2's +0.047 at n = 3000);
  - T2: −0.016 ± 0.020;
  - T3: +0.030 ± 0.022.
- At n = 0 the share is negative on every task: −0.34, −0.19 and −0.58.
- **The claim stands on all three tasks.** On T2 the updates cause no net heat.

### 7. [Minor] E is listed wrongly as an arm that "dissipates without matching bits" (section 4.2, item 3)

- E_pos and E_signed have the most bits of any arm with a ledger:
  - T1: 0.483 / 0.499;
  - T2: 0.523 / 0.507;
  - T3: 0.427 / 0.411;
  - against A1_replica's 0.420 / 0.130 / 0.000.
- E shows that booked heat is not what buys bits: its bits come from an unbooked digital readout. It
  is not an example of heat without bits.

### 8. [Minor] The Goldt–Seifert margin depends on the choice of numerator

- **The 96-bit ceiling bounds the wrong quantity.** It bounds I(θ; world prototypes) at 16-bin
  resolution. GS's numerator is the information the weights hold about the *training sample*, and that
  can include memorised noise.
- **The onebody's 10^1.8 margin closes at about 19 bits per parameter** (6.6e3 bits / 342 params).
  The replica would need about 1.6e3 bits per parameter, so its margin is safe.
- **ΔS_sys is only half bounded.** Only its phase part was bounded; the parameter part is omitted.
  The qualitative verdict ("says nothing about learning") stands.

### 9. [Minor] I_shuffled's per-sample normalisation

- I_shuffled observes 2936 samples (64-slot shuffle buffer; sim_time 2936), but the extraction divides
  by 3000.
- Its dS per sample on T1 is therefore 59.0, not 57.7.
- Its heat per observed sample relative to A1 is 0.46 / 0.79 / 0.42, not 0.45 / 0.77 / 0.41. This is
  negligible.

## Net verdict

- **Stands:**
  - integrity and closure;
  - rule 5 as preregistered;
  - "heat alone does not buy bits";
  - the ~95% injection share, now confirmed on T1–T3;
  - "the 70× is apparatus, not learning physics", which holds at ≥ 28× even after charging the reset
    ceiling;
  - the eff_gain warning.
- **Withdraw:** the claim that at matched hyperparameters the replica is the more heat-efficient body
  per chain, and the mechanism offered for it. Per chain-time and at equal apparatus, the booked data
  favour the onebody. The unbooked reset entropy of item 2 makes the per-body direction undecidable.
- **Rewrite:**
  - the chain-count attribution (item 3), which is interaction-dominated;
  - "bits barely move" (item 4);
  - rule 5 on T1 and T3 (item 5), which a non-learning body nearly passes.
