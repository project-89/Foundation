# Stage-1 fairness audit

**Status.** POST-HOC analysis of the frozen stage-1 run, plus EXPLORATORY diagnostic runs. Nothing
here is preregistered, and nothing here changes a preregistered verdict. It says which verdicts
would survive a fairer comparison, and which re-runs would settle the rest.

**Integrity.**
- All 18 hashes in `results/prereg_hashes_stage1.txt` still match (`shasum -c`: 18 OK), before
  and after the diagnostics.
- A full SHA-256 snapshot of `negloop/`, `tests/`, `run_stage1.py`, `__pycache__/`,
  `results/stage1_main/` and `results/stage1_kv_matched/` was identical before and after every
  diagnostic run. The snapshots are `analysis/frozen_snapshot_{before,after}.sha256`.
- Diagnostics imported `run_stage1.run_job` and `negloop` read-only, with bytecode writing off.
  Each run used at most 4 processes and took at most 543 s of wall time.
- Reproduction checks are bit-exact per seed:
  - D and F-matched: max |Δ| = 0.0 on T1, T2 and T3;
  - E_pos and E_signed, T3 seed 0: 0.4285 and 0.3773, the same as the frozen values.

**Path aliases** (under `negentropy_loop/results/`):

| alias | file |
|---|---|
| `M/T*` | `stage1_main/stage1_T*_ts0_n3000_k4_s3_20260922_151526.json` (+ `_items.npz`) |
| `KV/T*` | `stage1_kv_matched/stage1_T*_ts0_n3000_k4_s3_20260922_161312.json` |
| `PS` | `analysis/fairness_paired_stats.json`: every paired difference, SE and table below; made by `analysis/fairness_paired_stats.py` |
| `dD`, `dF`, `dE`, `dA1T2`, `dR2` | `analysis/diag_{D,F,E,A1T2,R2}.json`, from `analysis/diag_fairness_runs.py --group …` |
| `dDsym`, `dDmin`, `dDmin15`, `dH` | `analysis/diag_{Dsym,Dmin,Dmin15,H}.json`, from `diag_dsym.py`, `diag_dsym_min.py`, `diag_dsym_min15.py`, `diag_h.py` |

**Standard errors.** The prereg says "2 (combined) standard errors" without defining them. `PS`
therefore reports three (item-paired, seed and combined) and flags every verdict that changes
between them. The notation is:
- **d** = A1_replica − the comparator, in test bits;
- **z** = d / se_comb, where se_comb = √(se_item² + se_seed²);
- se_item is paired over the 600 test items, after averaging each arm's seeds;
- se_seed is taken over the 3 learner seeds.

---

## 1. Verdicts

| rule | frozen reading | robust to the audited asymmetries? |
|---|---|---|
| **5** (A1 vs G, matched heat; read on T1) | pass: d = +3.09, z 5.7 | **Robust.** A1 even beats an ideal G that sits exactly at the prior: d = +0.420, z 12.3. On T3 the "pass" is meaningless, because A1 = −0.000 bits (d vs ideal G = 0.000, z 0.0). |
| **7** (H ≤ 0) | H = −0.739 / −0.426 / −1.108 | **Robust.** H *is* the uniform predictor: H − uniform = +0.001 on T1 and +0.002 on T2 A′. At the untested canonical r* = 6.92, \|H − uniform\| ≤ 0.004 on all tasks. |
| **2** (periodicity) on T2, T3 | decorative: C ahead by 0.178 and 0.260 (z −7.1, −6.5) | **Robust** to the audited asymmetries (one world seed only). |
| **2** on T1 | decorative: d = +0.034, z 1.16 | **Not robust.** Over world seeds 0–4, d = +0.034, +0.213, +0.084, 0.000, +0.020 (mean +0.070 ± 0.038), and world seed 2 is *not* decorative (z 2.11). |
| **4** (substrate value) pass/fail | not passed | **Robust.** No tested condition had A1 ≥ D, A1 > E and A1 > F on T2 or T3. |
| **4**, reading "A1 loses to D, E and F" (the draft's refutation clause) | T2: loses to all (z −8 to −14). T3: loses to D and E; vs F-full a tie (d −0.011, z −0.27) | **Not robust.** With the asymmetries removed, A1 ≥ E on T2 (+0.139, z 3.3) and ties E on T3. A1 ties F at equal all-in bytes on T2 (−0.012, z −0.37), and ties D on T2 at matched size and masks (−0.033, z −0.42). Only D keeps a lead, on T3 (≈ +0.19–0.21 bits, z 0.7–3.3 across the val-picked parity variants). |

Rule 3 (B vs A1) has no preregistered margin. The data are B − A1 = +0.063 (z 4.5) on T1, +0.025
(z 1.2) on T2 A′ and +0.011 (z 0.35) on T3 (`PS` `rule3_*`).

---

## 2. Asymmetries, measured

All the "diag" numbers below are 3-seed test means from the exploratory runs. Every variant was
fixed before it was run, and whenever a variant chose among configurations it did so on val,
never on test.

### 2.1 D and E train in task mode (both directions checked)

Every D and E training sample masks exactly the test targets. This is `mask_mode='task'`,
acknowledged in ARCHITECTURE as "an advantage the energy arms do not get". A1 learns the whole
joint distribution without knowing the query.

**D, same hyperparameters, only the mask changed** (`dD` `D_randmask` vs `D_sel_repro`):

| task | task mode | random mask |
|---|---|---|
| T1 | 0.553 | 0.464 |
| T2 A′ | 0.632 | 0.353 |
| T3 | 0.318 | 0.143 |

**Cue-noise knowledge is negligible.** All 4 drawn D candidates carried `input_noise_kappa = 8`,
the tasks' κ_cue. Removing it moves D by +0.002 / +0.002 / −0.002 on T1 / T2 / T3 (`dD`
`D_nonoise`).

**At matched size with mask-agnostic training, D and A1 are close except on T3.** Under
`mask_mode='random'` D needs 6 output heads, so width [12] becomes 1476 parameters and [6]
becomes 786. The only
mask-agnostic D at or below A1's size is width [2] (326 parameters) or [1] (211). Each family
below picked its lr on val (`dDmin`, `dDmin15`, `dDsym`):

| comparison | d (A1 − D) | z |
|---|---|---|
| T1: A1 (342) vs D [2] (326) | −0.007 | −0.24 |
| T2 A′: A1 (156) vs D [1] (211) | −0.033 | −0.42 |
| T2 A′: A1 cand 39 (342) vs D [2] (326) | −0.065 | −0.71 |
| T3: A1 (342) vs D [2] (326) | −0.212 | −1.89 |

**Random masks may over-handicap D.** With one mask per sample, each head sees only about a third
of the stream. The 15-masks-per-sample bracket (`dDmin15`, still one pass and one Adam step per
sample) gives D [2] = 0.445 on T2 (d −0.164, z −3.1 vs A1 cand 39) and D [1] = 0.191 on T3
(d −0.192, z −3.3).

**E loses its lead at parity** (`dE`; the other hyperparameters are the frozen selection and
were *not* re-selected):

| E_pos / E_signed | T2 A′ | T3 |
|---|---|---|
| frozen (task mode, direct input) | 0.523 / 0.507 | 0.427 / 0.411 |
| no direct input, task mode (416 params) | 0.170 / 0.295 | 0.235 / 0.249 |
| no direct input, random masks (1248 params) | −0.009 / 0.048 | 0.027 / 0.035 |
| A1_replica | 0.130 | 0.000 |

- At parity, A1 − E_pos = +0.139 (z 3.3) and A1 − E_signed = +0.081 (z 1.0) on T2. On T3 they
  are −0.027 (z −0.58) and −0.035 (z −0.49).
- Every E winner had `include_input=True`, a direct linear path from the raw cue into the
  readout. That path alone, `D_linear_task` (608 params), scores 0.499 / 0.455 / 0.339.
- So most of E's frozen margin comes from that path plus task masks, not from the fixed
  reservoir. This matters for E's design question ("does learning K matter?") as well as for
  rule 4.

### 2.2 Parameter and memory budgets

Sources: `PS` `tables`, and `n_params` / `memory_bytes` / `state_bytes` in `M/T*`.

| arm | params T1 / T2 / T3 | learned bytes | not counted |
|---|---|---|---|
| A1_replica | 342 / 156 / 342 | 2736 / 1248 / 2736 | chain state 9216 / 6144 / 9216 B |
| C | 337 / 148 / 148 | 2696 / 1184 / 1184 | chain state 12800 / 8192 / 8192 B |
| D | 644 (all tasks) | 5152 | Adam state 10304 B |
| E_pos / E_signed | 992 / 992 / 992 and 1376 / 992 / 992 | 8344 (incl. 51 fixed) and up to 12112 | chain state 1536–2304 B |
| F full | 18000 stored angles | 21360 (18000 + 3360-B score table) | — |
| F memory-matched | 2736 | 6096 (2736 + table) | — |

- **The draws were uneven.** A1's 4 drawn candidates contained no n_hid 24 option, so its
  largest option was 342 params. D's draws included 644 and E's were all ≥ 992. The same k does
  not buy the same capacity range.
- **F-full holds 7.8× A1's bytes** on T1/T3 and 17× on T2.
- **The "memory-matched" F is matched to A1 at n_hid 12 only, and excludes F's table.** On T2,
  A1 selected n_hid 6 (1248 B), so F-matched holds 2.2× A1's stored bytes (4.9× with the table).
- **F under strict all-in byte matching** (`dF`; fixed bandwidth, so there is no table):

  | comparison | F | A1 | d | z |
  |---|---|---|---|---|
  | T2, 1248 B | 0.142 | 0.130 | −0.012 | −0.37 |
  | T2, 2736 B (vs A1 cand 39) | 0.312 | 0.281 | −0.031 | −0.61 |
  | T3, 2736 B | 0.078 | 0.000 | −0.079 | −1.91 |
  | T1, 2736 B | 0.460 | 0.420 | −0.040 | −1.39 |

- **Precision cuts the other way.** A1 is charged 8 B per parameter, F 1 B per angle. At 8-bit
  A1 accounting, F gets 57 samples (T1/T3) or 26 (T2) and scores −0.053 / −0.199 / −0.177, so A1
  wins by 0.47 / 0.33 / 0.18 bits (z 13.5 / 9.1 / 4.0). A1's accuracy at 8-bit precision is
  untested.
- **Chain state is also uncounted.** A1's 6–9 KB of persistent chain state would, if counted, let
  F store about 1000–1500 samples.
- **Conclusion:** the F comparison is decided by the accounting convention, which the prereg
  fixed for T1/T3 sizes only.

### 2.3 Selection budgets

- **Symmetric in count, not in coverage.** Every selected arm used k = 4 candidates. That covers
  4/72 of the grid for A1/B/C/E/H, 4/48 for D, 4/24 for I_frozen and 4/12 for F. F also runs a
  420-candidate prequential bandwidth search on the training stream (legitimate, since it uses
  no val data, but it is extra tuning).
- **Tied G.** G ran A1_replica's hyperparameters, which it must do to be heat-matched to the
  reported A1. Q_G/Q_A1 was 0.9942–1.0046 on every seed and task (`M/T*` `checks`). G gets no
  budget of its own, but even an ideal G at 0 bits loses on T1, so the tie cannot flip rule 5.
  G's large negative scores (T1 seeds −3.49 / −1.66 / −2.87) are miscalibration of its random
  couplings, not "anti-learning".
- **Tied I_shuffled.** It is in no preregistered rule.
- **B was untied**, but it picked A1's hyperparameters on every task, so tying it would have
  changed nothing.
- **H never saw its canonical radius.** Its draws had r = 4.6 three times and r = 13.84 once,
  never r* = 6.92. H at r* (`dH`) scores −0.740 / −0.428 / −0.494, the uniform predictor to
  within 0.004 bits. This closes the only untested region relevant to rule 7.

### 2.4 The T2 selection target is not the T2 headline

- T2 selects on the mean of the 4 eval points, which rewards retention, but the headline is A′.
  This pushed A1 (and B) to a slow, small candidate:
  - frozen pick, candidate 1 (n_hid 6): A′ val 0.108;
  - candidate 39: A′ val 0.259 (`M/T2` selection table).
- Retrained at candidate 39 (`dA1T2`), A1's A′ test score rises from 0.130 to 0.281 (seeds
  0.319 / 0.265 / 0.259), and A_after_B falls from −1.490 to −2.603.
- D's, E_pos's and F's winners were already their best-A′ candidates. The cost in A′ val falls
  mostly on A1 (0.151) and B (0.178); C gave up 0.077 and E_signed 0.027.
- On its own it does not flip rule 4 in the frozen run: D − A1 at candidate 39 is still +0.351,
  z −8.5. It does matter in the parity comparisons of §2.1.

### 2.5 Checked and not verdict-relevant

- **C's advantages.** C has a non-local positive-definiteness projection. It bound on 169–216 of
  3000 T1 updates (shrink factor α ≥ 0.51), but only 1–40 times on T2 and T3. C also starts its
  predict chains from an exact conditional draw. Neither can explain C's T2/T3 lead, and C used
  A1's grid, candidates and budget with ≤ A1's parameter count.
- **H's built-in handicaps** (h stuck at 0, bond signs fixed) do not bear on the verdict, since
  H is uniform even at r*.

---

## 3. The efficiency definition, and why cross-family comparison is impossible

**Definition as implemented** (`run_stage1.py` `efficiency()`, prereg "Instrument gate"):

  efficiency = ln2 · test_bits / (Q_bath / T / n_stream)

It is summed over all chains of the apparatus during `observe()`. It is not Goldt–Seifert η, and
the η ≤ 1 gate is correctly not applied. The reported numbers reproduce, for example A1_replica on
T1: 0.4198 · ln2 · 3000 / 383217 = 0.00228 (reported mean over seeds: 0.00228).

**Problems:**
1. **The numerator is signed.** G, H and I get negative efficiencies, so any ranking that
   includes them is meaningless.
2. **The denominator scales with chain count.** A1_onebody scores 0.164 and A1_replica 0.00228
   on T1, 72× apart, almost entirely from 1 versus 64 chains. Per chain they are 0.164 and 0.146.
3. **Most of the heat is data-injection work, not learning.**
   - W_clamp/Q is 1.27 for A1_replica, 2.34 for C and 0.99 for E on T1.
   - No matched frozen-body baseline exists. I_frozen chose its own size and scale (n_hid 6,
     scale 0.0725, Q 6.7e3 on T1), so it is not A1's baseline.
4. **`efficiency_gain` rewards bad initialisations.** Its baseline is the arm's own untrained
   score. A1_replica's init_scale 0.5 starts at −1.71 bits, and A1_onebody's gain on T1 is
   0.52.
5. **ΔS_sys and predict-time dissipation are unbooked** for every arm.

**Digital compute energy is not measured, so cross-family efficiency cannot be computed.**
- D and F have `thermo = None`, so their efficiency is null.
- E's ledger covers only the fixed reservoir body (Q_by_tag `reservoir`). Its Adam-trained
  readout (992–1376 params) is unledgered, so E's efficiency omits a term.
- The only common measured currency is simulation CPU time (train ms per sample, under load
  average 30–76 on 10 cores, `M/T*` `train_s_per_sample`):

  | arm | ms per sample |
  |---|---|
  | D | 0.24–0.30 |
  | F | 2.2–3.6 |
  | C | 2.5–4.3 |
  | A1_replica | 8.3–14.5 |
  | E | 10.7–26.4 |
  | B | 325–462 |

  That measures the cost of simulating a device, not the hypothetical device itself.
- **No efficiency verdict should cross families.** No preregistered verdict does: rule 5 is read
  in bits at matched heat, where the efficiency ratio equals the bits ratio.

**Within the energy family.** Under the runner's own per-chain definition, C is 9–28× more
efficient than A1_replica (1.35 / 3.30 / 3.82 vs 0.146 / 0.119 / −0.002 on T1 / T2 / T3,
`PS` `tables`). Periodicity buys no efficiency here either.

---

## 4. Minimal re-runs that would make each verdict robust

Costs are estimated from the measured job times.

| rule | needed | minimal re-run |
|---|---|---|
| 5 | none for T1 | Declare rule 5 a T1-only rule, since A1 has 0 bits on T3. |
| 7 | none | Optionally preregister "H − uniform" as the H readout. |
| 2, T2/T3 | small | A1_replica + C at 2 extra world seeds, as a spot check (~25 CPU-min). |
| 2, T1 | **yes** | A1_replica + C on T1 over ≥ 10 world seeds, with per-world symmetric selection (k = 4, same candidates), and SE defined in advance over world seeds (combined). ≈ 70 CPU-min, about 17 min on 4 processes. |
| 4 (D, E) | **yes** | Re-run D and E as mask-agnostic arms (`mask_mode='random'`, all masks per sample for D) with their own k = 4 selection. Run E with `include_input=False` (add `D_linear` as a separate null if wanted). Cap D/E hp spaces at A1's parameter range, or force A1's draw to include n_hid 24. Keep today's task-mode D/E as a declared "task-informed" upper bound. D: seconds. E: 2 arms × (4 candidates + 3 finals) × ~45 s ≈ 11 CPU-min per task, about 3 min on 4 processes. |
| 4 (F) | **yes** | Fix one all-in byte convention *before* running: A1 parameter precision; whether chain state counts; F's table inside the budget, or fixed bandwidth. Set F's capacity per task from A1's selected size (T2: 1248 B, not 2736). About 1 min. |
| 4 (T2 readout) | **yes** | Preregister whether rule 4 on T2 reads A′ (then select on A′ val) or all eval points. F's retention (A_after_B +0.445 vs A1 −1.490) decides the latter by itself. |
| 4 (all) | **yes** | ≥ 3 world seeds for A1, D, E and F on T2/T3. The T3 F-full comparison sits at z −0.27, and the T3 D lead at parity at z 0.7–3.3. |
| 3 | prereg only | State the margin. |
| efficiency | redefinition | Report per chain; subtract a frozen-body ledger run at A1's *own* configuration; report only for arms with positive bits; no cross-family claims unless a common currency (e.g. a Landauer bound for digital updates) is declared in advance. |

**Diagnostic caveats.**
- Everything above uses world seed 0 only, except the rule-2 world-seed check.
- E's parity variants were not re-selected. One mask per sample may over-handicap E, as it
  over-handicapped D by up to about 0.10 bits.
- F's fixed bandwidth uses untuned class defaults.
- A1 at 8-bit precision and A1 with its own mask-matched selection were not run.
- A1 candidate 39 answers a different selection question (A′ val) from the preregistered one.
