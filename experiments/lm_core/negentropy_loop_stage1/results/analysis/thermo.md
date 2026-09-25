# Stage-1 thermodynamics: oscillator and energy arms

*POST-HOC analysis of the frozen stage-1 run (2026-09-22). This is a creditless development run, not
preregistered, except that two items were fixed in the preregistration: rule 5 and the closure
instrument gate.*

- **Sections 1–2, 4 and the tables** are arithmetic on the frozen JSON/NPZ files.
- **Diagnostics D1 and D2 are EXPLORATORY.** They run on T1 validation only, never on test. They
  tune nothing and are used only to explain the frozen numbers.
- **Units.** k_B = 1 and T = 1, so dS_med = Q_bath in k_B.
- **Seeds.** "±" is the sd over the 3 learner seeds unless stated otherwise.
- **Scope.** One world seed (task seed 0) per task.

## 0. Provenance and integrity

- **Preregistration hashes.** `shasum -a 256 -c results/prereg_hashes_stage1.txt` passes for all 18
  files: PREREG, run_stage1.py and every negloop module. The run's code is the frozen code.
  - The check was run from the negentropy_loop root before the analysis and again after the
    diagnostics. Both times all 18 were OK.
  - The `stage1_main` and `stage1_kv_matched` files are untouched (mtime 16:13).
  - Other analyses share `results/analysis/`. This report's files are only those listed below.
- **Sources:**
  - `results/stage1_main/stage1_T{1,2,3}_ts0_n3000_k4_s3_20260922_151526.json`, with `*_items.npz`
    for the paired per-item tests;
  - `results/stage1_main/run.log`, which ends in `MAIN_EXIT=0`.
  - The memory-matched KV run (`results/stage1_kv_matched/`) contains only F_kv, which has no
    ledger, so it does not enter this analysis.
- **Scripts and outputs** (all in `results/analysis/`):

| script | kind | writes |
|---|---|---|
| `thermo_extract.py` | read-only extraction | `thermo_extract.json`, `thermo_extract_stdout.txt` |
| `thermo_derived.py` | ratios and rule 5 | `thermo_derived.json`, `thermo_derived_stdout.txt` |
| `selection_matched_hp.py` | read-only | `selection_matched_hp_stdout.txt` |
| `diag_thermo_posthoc.py` | **EXPLORATORY** | `diag_thermo_posthoc.json` / `.log` |
| `diag_summarize.py` | summary of the diagnostic | `diag_summary.json`, `diag_summary_stdout.txt` |

- **Diagnostic setup.** `diag_thermo_posthoc.py` imports negloop read-only, uses 4 processes and took
  286 s of wall time.
- **Reproduction check.** The diagnostic re-trained A1_replica (at cand 39) and A1_onebody (at cand
  50) with learner seeds 0–2. It reproduces the frozen per-seed Q_bath **exactly**: |ΔQ| = 0.0 in
  all 12 checks, for example 419307.296474446 for A1_replica seed 0. The harness is deterministic, so
  the counterfactuals in D2 branch from the exact frozen trajectories.

## 1. Instrument gate (first-law closure)

**Largest per-seed closure_rel over every ledger arm and task:**

| arm | T1 | T2 | T3 |
|---|---|---|---|
| E_reservoir_pos | 2.14e-3 | 2.08e-3 | 1.69e-3 |
| A1_onebody | 1.29e-3 | 1.71e-3 | 1.68e-3 |
| A1_replica | 3.9e-4 | 9.5e-4 | 8.3e-4 |
| B_precise | 8.9e-4 | 6.7e-4 | 9.9e-4 |

- Every arm is below the 1e-2 gate. **The gate passes.**
- **Caveat: C_gaussian_twin's closure (~1e-16) is vacuous.** For a quadratic energy the midpoint
  heat rule is exact (see the `gaussian_twin.py` docstring). Its closure therefore tests arithmetic,
  not the instrument.

**Unbooked systematic: Euler–Maruyama heat bias.**

- **Measured rate.** Test b measured the stationary heat bias at dt = 0.02 on a stiff random body:
  −0.302 ± 0.129 per chain over τ = 20. That is about −0.015 k_B per chain per time unit.
- **Scaled to this run's chain-time:**

| arm | chain-time | bias | share of Q |
|---|---|---|---|
| A1_onebody | 6000 | about −90 ± 40 k_B | about 2% |
| A1_replica | 64 × 3000 | about −2.9e3 | about 0.8% |
| B_precise | 512 × 9000 | about −7e4 | about 1.1% |

- **Direction.** Heat is slightly under-counted. The bias is too small to change any conclusion
  below.

## 2. Ledger tables (test split, mean over seeds 0–2)

**Definitions:**

- **Heat and work.** Q = Q_bath is the heat into the bath, summed over all chains during observe().
  First law: ΔU = W_param + W_clamp − Q.
- **eff** = ln2 · bits / (Q/3000): the runner's efficiency, in nats per test coordinate per (k_B per
  training sample).
- **eff/chain** is the same quantity with Q divided by the number of chains.
- **eff_gain** replaces bits by (bits − untrained bits).
- **Prior reference.** Bits are measured against the train-stream prior (0 = prior).

### T1 (Bayes 0.681)

| arm | chains | test bits | untrained | Q | W_param | W_clamp | ΔU | dS/sample | dS/chain-sample | eff | eff/chain | eff_gain |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A1_onebody | 1 | 0.361 ± 0.034 | −0.783 | 4.57e3 | +2.93e3 | 1.59e3 | −38 | 1.52 | 1.52 | 0.164 | 0.164 | 0.521 |
| A1_replica | 64 | 0.420 ± 0.012 | −1.713 | 3.83e5 | −1.07e5 | 4.86e5 | −3.5e3 | 127.7 | 2.00 | 0.00228 | 0.146 | 0.0117 |
| B_precise | 512 | 0.483 ± 0.016 | −1.713 | 6.31e6 | −9.34e5 | 7.22e6 | −2.7e4 | 2102 | 4.11 | 0.00016 | 0.082 | 0.00072 |
| C_gaussian_twin | 64 | 0.386 ± 0.030 | −0.908 | 3.81e4 | −5.11e4 | 8.89e4 | −333 | 12.7 | 0.198 | 0.0211 | 1.35 | 0.071 |
| E_reservoir_pos | 16 | 0.483 ± 0.010 | −1.008 | 4.93e5 | 0 | 4.90e5 | −427 | 164 | 10.3 | 0.0022 | 0.035 | 0.0068 |
| E_reservoir_signed | 16 | 0.499 ± 0.010 | −1.046 | 7.11e5 | 0 | 7.08e5 | −511 | 237 | 14.8 | 0.0016 | 0.026 | 0.0049 |
| G_heat_matched | 64 | −2.672 ± 0.932 | −1.713 | 3.83e5 | +652 | 3.80e5 | −1.9e3 | 127.7 | 2.00 | −0.0144 | −0.92 | −0.0050 |
| H_native_clr | 32 | −0.739 ± 0.011 | −1.401 | 2.41e4 | +147 | 2.39e4 | −6 | 8.04 | 0.251 | −0.065 | −2.07 | +0.062 |
| I_frozen | 64 | −0.709 ± 0.267 | −0.709 | 6.67e3 | 0 | 6.40e3 | −269 | 2.22 | 0.035 | −0.217 | −13.9 | 0 |
| I_shuffled | 64 | −0.112 ± 0.030 | −1.713 | 1.73e5 | −1.00e5 | 2.71e5 | −2.4e3 | 57.7 | 0.902 | −0.0014 | −0.090 | +0.0198 |

### T2 (test = A′ after A′; Bayes 0.844) and T3 (held-out combos; factorised Bayes 0.720)

| arm | T2 bits | T2 Q | T2 eff | T2 eff/chain | T2 eff_gain | T3 bits | T3 Q | T3 eff | T3 eff/chain | T3 eff_gain |
|---|---|---|---|---|---|---|---|---|---|---|
| A1_onebody | 0.067 ± 0.013 | 4.95e3 | 0.0279 | 0.0279 | 0.380 | −0.028 ± 0.047 | 4.67e3 | −0.011 | −0.011 | 0.774 |
| A1_replica | 0.130 ± 0.027 | 1.45e5 | 0.0019 | 0.119 | 0.0139 | −0.0002 ± 0.049 | 4.62e5 | −3e-5 | −0.002 | 0.0048 |
| B_precise | 0.155 ± 0.025 | 2.62e6 | 0.00012 | 0.063 | 0.0008 | 0.010 ± 0.016 | 5.81e6 | 4e-6 | 0.002 | 0.0004 |
| C_gaussian_twin | 0.307 ± 0.011 | 1.29e4 | 0.052 | 3.30 | 0.156 | 0.260 ± 0.008 | 1.05e4 | 0.060 | 3.82 | 0.208 |
| E_reservoir_pos | 0.523 ± 0.010 | 4.15e5 | 0.0028 | 0.045 | 0.0068 | 0.427 ± 0.002 | 3.49e5 | 0.0028 | 0.044 | 0.0065 |
| E_reservoir_signed | 0.507 ± 0.014 | 3.48e5 | 0.0035 | 0.056 | 0.0078 | 0.411 ± 0.031 | 3.26e5 | 0.0029 | 0.047 | 0.0068 |
| G_heat_matched | −0.550 ± 0.063 | 1.46e5 | −0.0078 | −0.50 | 0.0042 | −1.981 ± 0.820 | 4.60e5 | −0.0090 | −0.58 | −0.0042 |
| H_native_clr | −0.426 ± 0.003 | 1.89e3 | −0.47 | −15.1 | 0.047 | −1.108 ± 0.882 | 2.01e3 | −1.24 | −39.8 | −0.75 |
| I_frozen | −0.471 ± 0.044 | 3.32e4 | −0.030 | −1.92 | 0 | −0.489 ± 0.051 | 3.71e4 | −0.028 | −1.78 | 0 |
| I_shuffled | −0.289 ± 0.027 | 1.12e5 | −0.0054 | −0.35 | 0.0102 | −0.240 ± 0.189 | 1.89e5 | −0.0025 | −0.16 | 0.0092 |

- **Arms without a ledger.** D_backprop and F_kv (both runs) are digital and have none.
- **What E's ledger covers.** E's ledger is the injection cost of a *fixed* body. Its learned
  readout is digital and unbooked, so W_param = 0.
- **Comparability.** Per-chain heat of C (a real-valued state in R^D) and of E (a different body,
  g_in = 3, 200 steps per sample) is not physically comparable with the A1 body. Only the A1 family,
  G, H and I share A1's body.

**Heat alone does not rank the arms.**

- Ranking the 10 ledger arms by heat on T1: B 6.3e6 > E_signed 7.1e5 > E_pos 4.9e5 > A1_replica ≈
  G 3.8e5 > I_shuffled 1.7e5 > C 3.8e4 > H 2.4e4 > I_frozen 6.7e3 > A1_onebody 4.6e3.
- Their bits: 0.48, 0.50, 0.48, 0.42 / −2.67, −0.11, 0.39, −0.74, −0.71, 0.36.
- Nothing monotone links heat to bits.

## 3. (a) A1_onebody vs A1_replica vs B_precise: bits per unit heat

### 3.1 Verified

- **The T1 efficiency ratio is 71.8×.** A1_onebody reaches 0.1641 against A1_replica's 0.00228 nats
  per (k_B/sample).
- **The bit ratio is 0.859.** Test bits are 0.361 against 0.420.
- **The heat ratio is 83.8×.** Q is 4.57e3 against 3.83e5.
- **Paired test difference, replica − onebody** (same predict rng per seed): +0.059 ± 0.008. That SE
  is the item SE; per seed the difference is +0.090, +0.076 and +0.011.

**The claim holds on T1 only:**

| task | heat ratio | onebody bits as % of replica's | efficiency ratio |
|---|---|---|---|
| T1 | 83.8× | 86% | 71.8× |
| T2 | 29.4× | 51% (0.067 vs 0.130) | 15× |
| T3 | — | — | undefined |

On T3 both arms sit at 0 bits (−0.028 and −0.0002), so the efficiency is undefined.

### 3.2 Decomposition: chain count × per-chain heat × hyperparameters

**Chain count.** On T1, 83.8 = 64 (chains) × 1.31 (per-chain heat ratio).

- Per chain the two arms are close. eff/chain is 0.164 for the onebody and 0.146 for the replica, a
  factor of 1.12.
- The "70×" is therefore almost entirely **the number of chains**. It is not a per-body physical
  advantage.

**The frozen comparison is confounded by different selected hyperparameters.**

- A1_onebody selected cand 50: η 0.02, λ 1e-2, n_hid 12, init 0.1.
- A1_replica selected cand 39: η 0.02, λ 1e-4, n_hid 12, init 0.5.
- **Three pieces of matched-hyperparameter evidence:**
  1. **The frozen selection table** (VAL, learner seed 1000; `selection_matched_hp_stdout.txt`). The
     three arms were trained on identical candidates. In **all 12 task × candidate cells**, the
     replica's per-chain heat is **0.03–0.68 of the onebody's**:
     - 0.44–0.68 at init 0.5;
     - 0.03–0.06 at init 0.1.

     At matched hyperparameters the single body is the *less* heat-efficient body per chain.
  2. **T2's frozen finals are a natural matched comparison,** because both arms selected cand 1
     (η 0.005, λ 1e-4, n_hid 6, init 0.5).
     - Heat ratio 29.4 = 64 × **0.46**.
     - The onebody's eff/chain is 0.235× the replica's.
  3. **Diagnostic D1** (EXPLORATORY; T1 VAL, 3000 samples, learner seeds 0–2; replica R clamped +
     R free chains):

| config | chains | val bits | Q | Q/chain | W_param/Q | clamped-heat share | rms\|M_vis-hid\| | eff | eff/chain |
|---|---|---|---|---|---|---|---|---|---|
| onebody @cand50 (onebody's pick) | 1 | 0.253 ± 0.030 | 4.57e3 | 4.57e3 | +0.64 | 0.86 | 0.36 | 0.115 | 0.115 |
| replica R=1 @cand50 | 2 | 0.196 ± 0.074 | 6.64e3 | 3.32e3 | −0.13 | 0.39 | 0.41 | 0.064 | 0.128 |
| replica R=4 @cand50 | 8 | 0.253 ± 0.033 | 9.62e3 | 1.20e3 | −0.90 | 0.42 | 0.24 | 0.055 | 0.44 |
| replica R=32 @cand50 | 64 | 0.280 ± 0.009 | 1.55e4 | 242 | −3.01 | 0.48 | 0.10 | 0.038 | 2.42 |
| onebody @cand39 | 1 | 0.291 ± 0.013 | 9.07e3 | 9.07e3 | +0.24 | 0.89 | 0.70 | 0.067 | 0.067 |
| replica R=1 @cand39 | 2 | 0.257 ± 0.036 | 1.50e4 | 7.52e3 | −0.06 | 0.74 | 0.87 | 0.035 | 0.071 |
| replica R=4 @cand39 | 8 | 0.290 ± 0.045 | 4.69e4 | 5.86e3 | −0.24 | 0.88 | 0.78 | 0.013 | 0.104 |
| replica R=32 @cand39 (replica's pick) | 64 | 0.319 ± 0.018 | 3.83e5 | 5.99e3 | −0.28 | 0.96 | 0.81 | 0.0017 | 0.111 |

**Reading D1:**

- **The frozen 84× factorises two ways:**
  - 3.4× (64 chains against 1 at cand 50) × 24.7× (R=32 at cand 39 against cand 50);
  - equivalently, 2.0× (onebody at cand 39 against cand 50) × 42× (64 chains against 1 at cand 39).
- **Heat scales with R only when the couplings are strong.**
  - At cand 39 (init 0.5, λ 1e-4; rms |M_vh| ≈ 0.8) the per-chain heat is flat (5.9–7.5e3), so the
    total grows ∝ R.
  - At cand 50 (rms |M_vh| ≈ 0.1–0.4) 64 chains cost only 3.4× one body.
- **Why the coupling scale matters.** Most of the heat is the relaxation of the injection jump
  x_{t−1} → x_t. It scales with the visible–hidden coupling energy. The init-0.5 / λ-1e-4 corner
  keeps the couplings large.
- **Bits saturate.** Going from 1 to 64 chains moves val bits 0.253 → 0.280 (cand 50) and
  0.291 → 0.319 (cand 39). The heat meanwhile spans 4.6e3 to 3.8e5.

**B_precise follows the same pattern.** On T1 test it gives +0.063 ± 0.005 bits over A1_replica
(paired; seeds +0.065, +0.070, +0.055) for **16.5×** the heat. On T2 it gives +0.025 ± 0.004 for 18×
the heat.

- This matches test f in ARCHITECTURE: the update noise is dominated by data-sample variability
  (0.306 rms), not by estimator noise (0.139 rms). More chains buy little.

### 3.3 Mechanism: why a single body pays more per chain

- **The single body's update acts on a free configuration.** The free window runs last, so the update
  is applied to a free-phase configuration. The Hebbian half of the update (deepening the wells of
  the data) therefore cannot act on a data-clamped state. The anti-Hebbian half raises the energy of
  the current state.
- **So its update does positive work.** W_param/Q = +0.64 on T1 (D1: +0.64 at cand 50 and +0.24 at
  cand 39), and that work is then dissipated.
- **In the replica, the Hebbian half extracts work.** It acts on 32 replicas sitting at the data,
  giving W_param/Q = −0.28 (−3.0 at weak couplings). This partly offsets the injection work.
- **A second cost for the single body.** Each free window restarts from the data configuration and
  relaxes, which is its CD-k-like price.

**Conclusion for (a).** "One body is about 70× more heat-efficient for 86% of the bits" is
arithmetically correct on T1. It is best read as follows:

- bits per k_B here measure **apparatus size (chain count) × coupling energy scale**. Both are
  choices of the estimator and of selection, not properties of local learning.
- At matched hyperparameters, and per chain, the replica is the more heat-efficient body: 1.5–32×
  less heat per chain in every selection cell.
- The single body's genuine advantage is the smaller total apparatus. It pays for that with 14% (T1)
  to 49% (T2) of the bits.
- Selection note: on validation with seeds 0–2, onebody @cand39 reached 0.291 bits for 9.07e3 k_B.
  Seed 1000 selected cand 50 (0.284 vs 0.276). Selection noise at k = 4 is of the same size as these
  differences.

## 4. (b) G vs A1 at matched heat

### 4.1 Rule 5 as preregistered: A1_replica − G > 2 combined SE, with |Q_G/Q_A1 − 1| < 0.05

| task | A1_replica | G | diff | combined seed SE (sd/√3) | z | paired item SE | min per-seed diff | Q_G/Q_A1 per seed | G − its untrained |
|---|---|---|---|---|---|---|---|---|---|
| T1 | 0.420 ± 0.012 | −2.672 ± 0.932 | +3.092 | 0.538 | 5.7 | 0.054 | +2.07 | 0.9967, 1.0012, 1.0010 | −0.96 |
| T2 | 0.130 ± 0.027 | −0.550 ± 0.063 | +0.679 | 0.039 | 17.2 | 0.019 | +0.60 | 0.9987, 1.0046, 1.0035 | +0.30 |
| T3 | −0.0002 ± 0.049 | −1.981 ± 0.820 | +1.981 | 0.474 | 4.2 | 0.051 | +1.10 | 0.9942, 0.9969, 0.9964 | −0.97 |

- **Rule 5 passes on all three tasks.** The largest |Q_G/Q_A1 − 1| is 0.0058.
- **The heat matching also holds within T2's segments.** G against A1_replica:
  - A: 60109 vs 60312;
  - B: 42474 vs 42050;
  - A′: 43190 vs 43098.

### 4.2 Does this support "heat alone does not buy predictive information; the contrast direction does"?

**The first half is supported robustly, on four independent lines:**

1. **G at matched heat is below the prior on every task.** On T1 and T3 it is also below its own
   untrained state (−0.96 and −0.97 bits).
2. **I_shuffled** uses the same rule, the same selected hyperparameters and the same body, with the
   stream's joint structure destroyed. It dissipates 0.45 / 0.77 / 0.41 of A1's heat and gets
   −0.11 / −0.29 / −0.24 bits. Paired, A1 − I_shuffled is +0.53 ± 0.02 / +0.42 ± 0.02 / +0.24 ± 0.02.
3. **H, I_frozen and E dissipate without matching bits.** H and I_frozen dissipate 2e3 to 4e4 k_B
   and get negative bits. E dissipates the most per chain-sample of any arm and learns only through a
   digital readout.
4. **A1_onebody** reaches 86% of A1_replica's T1 bits with 1.2% of its heat (section 3).

**The second half needs two qualifications:**

- **"Contrast direction" works only on data with joint structure.** The same contrast rule on
  shuffled data (I_shuffled) buys no information: −0.11 bits against the prior. What predicts the
  bits is the rule's direction *applied to structured data*.
- **G is a harmful control, not a neutral one.**
  - Its norm-matched random steps random-walk the couplings. Its heat-feedback rescale (net log-scale
    −0.47 / −0.77 / −0.23) holds the dissipation fixed.
  - A random-coupling body of that scale predicts confidently and wrongly. For example, on T1 seed 0
    G scores −3.49 against −1.55 untrained.
  - The A1 − G margin therefore mixes "no learning" with "anti-learning".
  - Measured against the neutral reference (the prior), A1's information at matched heat is
    **+0.42 / +0.13 / −0.0002 bits**.
  - **On T3 the contrast direction buys no predictive information on held-out combinations.** Rule 5
    passes there only because G is strongly negative.

**What "matched heat" actually matches:**

- G's heat is 99.2% W_clamp (W_param/Q = +0.002).
- A1_replica's heat is W_clamp = 1.27 Q plus W_param = −0.28 Q.
- D2 (section 5) shows that about 95% of A1_replica's per-sample heat at the trained state is paid
  equally by a body whose parameters are frozen.
- Heat matching therefore matches mostly **injection dissipation**, which is set by the coupling
  energy scale (G reaches it by global rescaling). It does not match "learning dissipation". The
  comparison is valid as preregistered. The run did not test whether a heat-matched *learning*
  budget would produce information.

**A ledger signature that is not information.**

- The contrast update extracts work at the moment of update: W_param/Q = −0.28 (A1), −0.15 (B). The
  random update does not: +0.002 (G).
- I_shuffled shows an even stronger extraction (−0.59) with no information. Work extraction at the
  update marks updates that are *correlated with the current clamped state*, not predictive
  learning.

**Verdict for (b).** In this implementation, the data support "heat alone does not buy predictive
information" strongly. They support "the contrast direction does" only in the form "the contrast
direction on jointly structured data does, on T1 and T2". On T3 it does not.

## 5. (c) How much of the heat is data injection and how much is learning

**Three readings. They disagree, and the counterfactual is the one to use.**

### 1. The booked first-law split (Q = W_clamp + W_param − ΔU)

| arm | W_clamp/Q (T1, T2, T3) | W_param/Q (T1, T2, T3) | clamped-chain heat share |
|---|---|---|---|
| A1_replica | 1.27, 1.09, 1.26 | −0.28, −0.10, −0.26 | 96%, 99.4%, 97% |
| B_precise | 1.15, 1.04, 1.17 | −0.15, −0.05, −0.18 | 98%, 100%, 99% |
| A1_onebody | 0.35, 0.89, 0.88 | +0.64, +0.10, +0.11 | 85%, 86%, 86% |
| G | 0.99, 0.99, 0.99 | +0.002, +0.002, +0.0005 | 99.8% |
| H | 0.99, 1.05, 1.03 | +0.006, −0.06, −0.05 | 100% (no free chains) |
| I_frozen | 0.96, 0.99, 0.99 | 0 | 98–100% |
| I_shuffled | 1.57, 1.12, 1.55 | −0.59, −0.13, −0.56 | 95–99% |
| E_pos / E_signed | 0.995 | 0 | 100% |
| C | 2.3–3.0 | −1.3 to −2.0 | 14–80% |

ΔU/Q is at most 4% for every arm.

- **For every persistent-replica arm the booked parameter work is negative.** Taken literally, all of
  the heat is data-injection work and learning is a net work *extraction*.
- **This split depends on the protocol.** It depends on where in the cycle the update is applied
  (compare the onebody, section 3.3). It is not a learning cost.

### 2. D2 counterfactual (EXPLORATORY)

**Setup.**

- At checkpoints n = 0, 300, 1000 and 3000 the learner is deep-copied, with an identical body rng
  (common random numbers).
- Both copies observe the same next 300 samples: the train stream for n < 3000, fresh world draws for
  n = 3000.
- One copy keeps learning. The other has its parameter update disabled.
- Reported: (Q_on − Q_frozen)/Q_on, the share of heat the updates cause. Mean ± sd over seeds 0–2.

| config | n = 0 | n = 300 | n = 1000 | n = 3000 |
|---|---|---|---|---|
| **A1_replica @cand39 (the reported config)** | −0.34 ± 0.07 | +0.01 ± 0.04 | +0.06 ± 0.01 | **+0.047 ± 0.003** |
| A1_onebody @cand39 | −0.98 ± 0.15 | −0.02 ± 0.05 | +0.24 ± 0.07 | +0.09 ± 0.11 |
| A1_replica @cand50 | −0.20 ± 0.28 | +0.28 ± 0.04 | +0.35 ± 0.12 | +0.34 ± 0.22 |
| **A1_onebody @cand50 (the reported config)** | +0.62 ± 0.08 | +0.53 ± 0.20 | +0.41 ± 0.06 | +0.13 ± 0.24 |

Per chain-sample, the reported A1_replica at n = 3000 dissipates 3.10 k_B learning against 2.96
frozen.

- **The reported A1_replica.** About **95% of its per-sample heat at the trained state (and 94–99%
  during training) is the cost of injecting data into a body with these couplings.** A body that does
  not learn pays it too.
  - The updates add about 5%.
  - At the very start, learning *lowers* the heat by 34% relative to the frozen random-init body.
  - The booked W_param (−28% of Q) hides this: the updates extract 1.15e4 k_B at update time but raise
    the later injection work by 25% (W_clamp 7.09e4 vs 5.67e4 at n = 3000). The net is +4.7%.
- **The reported A1_onebody (weak couplings).** Learning is a larger share: 62% at the start, falling
  to 41% at 1000 and 13 ± 24% at the trained state. Its absolute heat is about 1.5 k_B per sample.

### 3. Frozen-body arms

- I_frozen, E_pos and E_signed pay 96–99.5% of their heat as W_clamp with W_param = 0. I_frozen's
  selected couplings are weak (scale 0.0725), so its heat is small: 6.7e3 on T1.

**Answer to (c).** For the arm the thesis is read on (A1_replica), about 95% of the heat is
data-injection work, and learning accounts for about 5% at the trained state. The ledger's W_param
line should not be quoted as "learning heat": its sign is set by where in the cycle the update is
applied. Any "bits per k_B" for A1_replica is therefore essentially "bits per k_B of data-injection
relaxation".

## 6. (d) What these numbers can and cannot say about the Goldt–Seifert bound

**The bound.** Goldt–Seifert (PRL 118, 010601, 2017) bounds the information that the *learning
degrees of freedom* (the weights) acquire about the data-generating labels. The bound is the total
entropy production *of those stochastic weight dynamics*: their Shannon-entropy change plus the heat
they dissipate over T. This gives η ≤ 1.

**Why the stage-1 numbers are not that η:**

1. **The numerator is the wrong kind of quantity.** Test bits are an intensive log-score gain over the
   prior, per held-out query coordinate.
   - They are not a mutual information between parameters and world, and they can be negative:
     G −2.67, H −0.74, I_frozen −0.71.
2. **The heat comes from the wrong subsystem.**
   - Q_bath is dissipated by the *phases*.
   - The learned parameters (K, L, h) are not thermal degrees of freedom. They change by
     instantaneous deterministic quenches computed off-body.
   - The dissipation of the machinery that measures ⟨·⟩_c − ⟨·⟩_f and applies the update is in no
     ledger. W_param is the work those quenches do *on the phases*, not heat of the weights.
3. **ΔS_sys is unmeasured,** for both the phases and the parameters.
4. **About 95% of A1_replica's heat is the data-injection protocol** (D2). A frozen body pays it, so
   it is a driving cost of presenting data, not a cost of learning.
5. **The runner's "efficiency" is not dimensionless and not bounded.** It is nats per test coordinate
   divided by k_B per training sample.
   - C's eff/chain is 1.35 / 3.30 / 3.82, above 1 with nothing violated.
   - H's is −15 and −40.

**What can be said: an order-of-magnitude statement only.**

- **Exported entropy, in Landauer bits** (Q/(T ln 2)), on T1:
  - A1_onebody 6.6e3;
  - A1_replica 5.5e5;
  - B_precise 9.1e6.
- **What the parameters could know about the T1 world.** At the resolution the score uses, it is at
  most about 4 prototypes × 6 coordinates × log2 16 = 96 bits.
- **The phase part of ΔS_sys is small and non-positive.** Chains start uniform (maximum entropy), so
  it cannot be positive. An estimate assuming Gibbs-like conditionals with local fields κ ≲ 10 puts
  it at no less than about −1.6 nats per free coordinate. That is about −30 nats for the onebody's 18
  oscillators and about −1.5e3 for the replica's 960 free coordinates. Both are one to two orders of
  magnitude below Q/T.
- **Consequence.** Any GS-type inequality applied to the whole apparatus with the available
  quantities would hold with a margin of about 10^1.8 (onebody) to 10^5 (B). That margin is set by
  injection dissipation and chain count, which is exactly why it carries no information about
  learning.

**What cannot be said:**

- whether η ≤ 1 holds for the right quantities;
- whether the learning channel is efficient;
- draft clauses 2 and 3 ("ΔI_pred ≤ ΔS_tot"; "η(A1) > η(G)" in the GS sense).

Rule 5 as preregistered compares bits at matched phase heat. It is not a GS comparison.

**What a real test would need:**

- **Physical couplings.** Either give the couplings their own stochastic dynamics (Langevin at T)
  with a booked heat channel, or book the update as measurement plus feedback, with its information
  cost (Sagawa–Ueda).
- **An information numerator.** Use I(θ; world), for example via an exact KL(world ‖ model) decrease
  in a tiny config (`exact_kl_bits`), instead of test log-score.
- **The system entropy.** Estimate ΔS_sys from ensembles over seeds, or bound it explicitly.
- **Learning-attributable heat.** Subtract the frozen-body injection heat (the D2 counterfactual)
  before forming any efficiency.

## 7. The "per unit gain over the untrained state" metric misranks the arms

- **eff_gain ranks no-information controls above the treatment.**
  - On T1: H (+0.062, while its bits are −0.74) and I_shuffled (+0.0198, bits −0.11) both rank above
    A1_replica (+0.0117).
  - On T3: I_shuffled (+0.0092) ranks above A1_replica (+0.0048).
  - A1_onebody tops every task, including T3 where its bits are −0.03.
- **Cause.** Init 0.5 makes the untrained state confidently wrong (A1_replica untrained −1.71 on T1).
  Any process that shrinks or reorganises the random couplings then earns "gain": weight decay, the
  CLR decay, learning marginals only.
- **Recommendation.** Read bits against the prior (the eff column), or subtract a matched
  zero-learning body. Do not use eff_gain as evidence of predictive learning.

## 8. Limitations

- **Sample.** One world seed per task and 3 learner seeds. G's seed sd is large (0.93 on T1), though
  every seed is at least 2 bits below A1.
- **Diagnostics are post-hoc.**
  - D1 and D2 are T1-only and validation-only, and explain rather than test.
  - D1's validation bits use learner seeds 0–2, so they differ from the selection table's seed 1000
    (for example, onebody @cand50: 0.253 vs 0.284).
- **Non-comparable bodies.** Heat per chain across different bodies (C in R^D, E with g_in = 3 and
  200 steps per sample) is not a like-for-like physical comparison.
- **Time per sample differs.** The onebody runs 2 time units per sample and the replica 1. Per
  chain-*time* the onebody dissipates 0.76 k_B and the replica 2.0 on T1.
- **Unbooked bias.** The Euler–Maruyama heat bias is about 1–2% (section 1).
