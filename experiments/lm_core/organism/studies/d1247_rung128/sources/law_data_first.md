# Stage 2: what law the data allow (worker `law_data_first`, 2026-11-11, 23:04-23:55 MST)

**My role.** A data-first analyst. I only read files: the DESIGN entries named in the task, the two Lean files, the
lead's four notes and the saved results. I ran three small post hoc scripts on saved `.law.json` checkpoints and on
the frozen link tables. I ran no organism and wrote nothing inside any repository. I did not open anything under
`foundation-runs/d1235`. I did not search the literature.

**Labels.** PROVED: kernel-checked Lean (I did not rebuild it; I rely on DESIGN's record of the check). MEASURED: a
number in a saved file, under a line written before the data. DERIVED: my own computation on saved numbers, or
arithmetic from a fitted law; post hoc, with no line. ASSERTED: a statement in the record with no data behind it.
WRONG: a prediction that failed. NOT FOUND: I looked and could not find it.

**My files** (everything I wrote is in `/Users/parzival/workspace/foundation-runs/workers_2026-11-11/law_data_first/`):

| file | what it does |
|---|---|
| `analysis.py` → `analysis.out` | Refits the judge's model. Computes a free shift per cell. Fits the seven forms, which are stated in the script's docstring before it was first run. |
| `analysis2.py` → `analysis2.out` | Intervals on P*(0.80). Spread of single-run shifts. 128-back predictions on the development seeds. Sensitivity with A and k refit. |
| `analysis3.py` → `analysis3.out` | Intervals on the paired step c(128) − c(64). An in-domain replication. Closed-form wear at 128 back. |

All three scripts were niced and single-threaded, and each ran in under 10 s.

**One disclosure that governs section 2.** Before I wrote any of the forms, I had already read the 64-back checkpoint
means, in DESIGN 11.231 and in `d1215/judge64/confirm.txt`. So every fit in section 2 is post hoc. One form (F4,
saturating) was added because of what I had seen.

---

## 0. Summary

1. **The key-wear law is the program's best-supported quantitative law today. It is also the only depth-scaling
   prediction of stage 2 that has held out of sample.** MEASURED.
   - The law is r(n) = 1.01/n + ρn, with ρ = 2.572e-5 per hearing.
   - It held on 12 unseen organisms (K1) and on all 14 organisms at 64 back, 8 of them on fresh seeds (K6a).
   - Its forecast of the share of searches that accept nothing, made from the filler sequence alone, held at 64 back
     on 14 of 14 runs (K6b).
   - Its cause was measured (11.230). An intervention removes the growing term (11.237). Lean states the recursion
     (`KeyWear.lean`, PROVED as a model; that the organism follows the model is a measurement).
2. **The depth law fitted on 16-32 back failed out of sample at 64 back, and so did every form fitted on 16-32 alone.
   The power, logarithmic and linear forms all predicted C64d too low at every checkpoint.** WRONG.
   - The judge's power law gave 0.814 at P = 120; the measured value is 0.916 (z +6.0 on the six runs).
   - The log and linear forecasts, committed before the data in the 11.215 re-read, missed by z +4.1 and +9.7.
3. **The measured curve flattens after 32 back.** DERIVED, post hoc.
   - With the curve's shape held at the ladder's values, the half-way training rises +0.44 log2 units per doubling of
     depth from 16 to 32 back (se 0.15).
   - From 32 to 64 back it rises **+0.05 (se 0.13)**. That is 2.0 se below the 16-32 exponent when both errors are
     counted, and 3.0 se below it if 0.44 is taken as exact. Each seed alone shows the same flattening.
   - P*(0.80) on the development seeds is 63, 76, 86 and 89 presentations per combination at 16, 24, 32 and 64 back.
   - On this world the filler vocabulary fills by about 32 back (16 distinct items). The flattening may therefore be a
     property of the world, not a law of depth.
4. **Fitted on 16-64 back together, every two-parameter form survives except "no depth cost".** DERIVED.
   - The forms that survive are: a power law with β = 0.236 (90% 0.18-0.29), the logarithmic, the linear and the
     saturating forms, and one-parameter forms driven by the measured reading share or read rate.
   - The data do not identify the law's form.
5. **The strongest law claimable today is not a depth law.** It is the wear law (with its depth forecast), plus two
   preregistered invariances at matched accuracy: the race link and the answer link (L4', L5'). For accuracy there is
   a measured depth curve, not a law.
6. **One more preregistered rung (128 back) could earn a claimable law in the sense of 11.213:** a power law with
   β ≈ 0.24 fitted on 16-64 back, confirmed beyond its range.
   - Predicted step: c(128) − c(64) = +0.236, measured on 12 new seeds run paired at 64 and 128 back (90% interval
     +0.08 to +0.37).
   - On the development seeds: P*(0.80; 128) = 110, and accuracy 0.840 [0.749, 0.916] at P = 120.
   - It would **not** tell the power law from saturation: their intervals overlap.
   - At 128 back the as-built organism would also wear its filler keys during learning. This is a confound to remove,
     with the lever or with a preregistered wear covariate.

---

## 1. Quantitative statements that have already held out of sample under a preregistered line

"Out of sample" here means the line was written before the data it was judged on, and the data were not used to fit
the quantity tested. Each statement is claimable within its scope, and no wider.

### 1a. Held

| # | Statement | Line (where) | Out-of-sample data | Result | Scope and caveats | Label |
|---|---|---|---|---|---|---|
| 1 | Key wear: clean match = 1/√(1 + 1.01/n + ρn), with ρ = 2.572e-5 per hearing (fitted on the eight 32-back organisms) | K1, DESIGN 11.225 follow-up (lines 26054-26056); judged 26094 | 12 organisms not used in the fit (16 and 24 back; seeds 105/106; three paths) | 12 of 12 with median abs error ≤ 0.02 (0.0056-0.0134); pooled r 0.880 over 143 homes (`d1225/followup_report.txt`) | Filler homes with n ≥ 2,000; calibrated 2,000-14,000 hearings (the law bends slower above, 26122-26124); arm FCXP0KS; V16 world; 128 registers; same two seeds as the fit | MEASURED |
| 2 | The same law at a depth never seen, on fresh seeds | K6a (forecast entry, 26234); judged 11.231 (26751) | 14 organisms at 64 back: 6 on development seeds, 8 on fresh seeds 1301-1308 | 14 of 14 and 8 of 8 within 0.02 (median errors 0.0046-0.0130; `d1225/k6/k6_report.txt`) | As above. One bias is visible: predicted clean is below measured on 14 of 14 (mean signed error −0.0005 to −0.0115), and the fillers' median rate at 64 back is 2.37e-5, which is 0.92 of the fitted ρ | MEASURED |
| 3 | One wear rate for every role | K2 (26057-26058; judged 26095); K6d (26237; judged 26754) | Same organisms as rows 1 and 2 | Contexts over fillers: 0.94 (12 organisms) and 1.127 (64 back) | Contexts and fillers only. Targets read 3.2e-5 and 4.9e-5 with wide quartiles; few hearings make the rate poorly determined | MEASURED |
| 4 | The wear forecast of the share of searches that accept nothing, made from the world's filler sequence alone | K6b (26235); judged 26752 | 14 organisms at 64 back, stretch 96-120 | 14 of 14 within a factor 2 (ratios 0.56-1.72) | A factor-2 band. Measured shares 0.026-0.063. This is a depth-scaling forecast that held | MEASURED |
| 5 | The noisy-key prediction bounds that share from above | P1, P5b (25878-25893; judged 25955-25960); K6c (26236; judged 26753) | Horizon pair; the 6 ladder organisms; 14 at 64 back | Ratios 1.22 and 1.41; 6 of 6; 14 of 14 | It is a bound, not an estimate (ratios run up to 3.8 at small shares). K5a's band missed at 16-24 back (7 of 12), but no ratio there was below 1 | MEASURED |
| 6 | On a search that accepts nothing, the first race is won by the cue's own memory | R-E1 to R-E6 (25910-25920); judged 11.229 (26478-26485) | Replay of the two horizon organisms | Own memory 0.9997 and 1.000; the previous winner 0 of 4,820 | 2 organisms, one replay pass after P512 | MEASURED |
| 7 | The learning write wears the key by the size the law needs, as a walk; nothing else moves a key | W1-W5 (11.227); judged 11.230 (26579-26586) | 88 filler homes on 6 organisms, measured at the level of single steps | W2 1.208; W4 1.211; W3 exactly 0; W5 0.987 | The 6 organisms are among the 8 that set ρ. So this is an independent measurement on the same organisms, not new organisms. W6 missed: the step is not along the pattern | MEASURED |
| 8 | With the write's key part removed, keys stop wearing and late accept-nothing searches vanish, with no loss of learning | WEAR, ACCEPT, LEARN, HORIZON (11.233); judged 11.237 (27489-27497; `d1233/judge_lines.txt`) | 6 lever runs against 10 as-built runs | Rate +0.000 of the law's; share 0.0000-0.0001; learning +0.034, +0.013, +0.010 at P96, P160, P256; 0.992 or more at P512 | 32 back only; seeds 105/106 × 3 paths; to P512. Not yet on fresh seeds; confirmation approved in 11.242 (27928) | MEASURED |
| 9 | 64 back is learned at 120 per combination on fresh seeds | H-CONFIRM-fresh (11.215, 21523); judged 11.231 (26693) | 8 fresh seeds | Mean 0.852, inside [0.730, 0.899]; 8 of 8 reach 0.65; 0 of 8 over the slot line | 11.215's re-read (23382-23384) noted the interval does not carry the spread between seeds. Three of eight runs are above the interval and one below. **This hold is weak evidence for the law.** | MEASURED |
| 10 | The race and the answers behave at 64 back as on the 16-32 ladder, at the same accuracy | L4', L5' frozen at 27b503245 (11.226, 26253-26262); judged 26713-26720 | C64d and C64f | Step win +0.012 / +0.012 (allowed down to −0.049). Shortfall +0.003 / −0.001 (≤ +0.049). Answer quality +0.006 / −0.028 (≥ −0.042). Answers after 16 writes 0.994 / 0.986 (≥ 0.90). Answers' share of the loss ≤ 1/3 at every checkpoint | The tolerances are 99th percentiles of ladder rearrangements. They "do not see small changes": a 5% loss of wins passes about half the time (25595-25599) | MEASURED |
| 11 | The answer bound and the physics audit hold at 64 back | H-BOUND and PHYSICS (11.215); judged 26733 and 26743 | 14 runs | 14 of 14 each | The bound holds by construction (AnswerHomeostasis, PROVED) and is also measured | MEASURED |
| 12 | At 64 back the reading certificate's cells still pass | H-READ cell parts (21528-21535); judged 26735-26742 | 14 runs | No filler lit: 1.000 and 0.998. Certified: 0.902 and 0.842 (asked 0.80) | The trend clause failed (row in 1b) | MEASURED |
| 13 | H-LINK1 (storage) and H-LINK3 (match spread) at 64 back | 11.214's lines (20288-20291); 11.223 said they would be computed at 64 back (25548-25549) | 14 runs, last checkpoint (P120) | Storage 0.999 and 0.999 (≥ 0.80). σ_m 0.225 and 0.195 against √(J_min/3) + 0.05 = 0.293 and 0.304 | **NOT FOUND in DESIGN. I computed these myself** from `d1215/links/c64_rev.json`, in the line's form | DERIVED |
| 14 | The physics gate holds at K = 32 on fresh seeds | PG (11.215, 22524 ff.); judged 23459-23484 | Fresh seeds 1401-1404 | Holds; PG-RACE holds on 3 of 4 | The K = 32 world, not depth | MEASURED |

Lines that held but were not out of sample: on the soft ladder, H-STRUCT (amended), H-READ, H-SLIP and H-HOLD were
judged on the same 18 runs that fit the law (23310-23329). H-HORIZON's two evaluation clauses were settled before the
judge read them; the record says so itself (25075-25078). Only its slip clause and H-BOUND were open.

### 1b. Failed out of sample (part of the same record)

| Line | Predicted | Found | Where | Label |
|---|---|---|---|---|
| H-CONFIRM-dev (C64d mean at P120) | 0.814 [0.730, 0.899] | 0.916 (sd 0.041) | 26692 | WRONG (too low) |
| L2' rate ratio, matched | within ±0.033 of the ladder | +0.067 (C64d), +0.092 (C64f) | 26715 | WRONG |
| H-READ trend clause | C64d certified share ≥ the D32 value − 0.05, per seed | Seed 105: 0.878 against 0.957 | 26738-26741 | WRONG |
| The re-read's forecasts for C64d at P48 / P96 / P120 (written before the data, no line) | power 0.350 / 0.696 / 0.814; log 0.374 / 0.740 / 0.846; linear 0.320 / 0.622 / 0.753 | 0.466 / 0.810 / 0.916 | 23392-23398; `confirm.txt` | WRONG (all three, at every checkpoint) |
| The re-read's covariate forecasts at 64 back (no line) | Share at P96: 0.076 if flat, 0.070 if still falling. Slots at P48 / P96: 64 / 76 | Share 0.0674 (C64d) and 0.0633 (C64f). Slots 53.5 / 66.2 and 54.5 / 66.4 | 23438-23439 | WRONG (the share fell further than forecast; the slots did not grow) |
| As-built retrodiction (FCXP0K, 64 back, P96) | 0.710 [0.609, 0.812] | 0.563 | 21855 | WRONG |
| 11.214 priors | β 0.55 ± 0.25; P*(0.80) 104 / 130 / 152 / 220 at 16 / 24 / 32 / 64 back (64: [150, 330]); A_inf 0.88 [0.82, 0.95] | Soft ladder: β 0.439; P* 63 / 76 / 86 / 116; A 1.000. As built: β 0.115; P* 115 / 121 / 125 / 135 | 20274-20280; 23306-23309; 21841-21843 | Mixed: soft β inside the prior, every P* below it, A above it |
| H-LINK2, H-LINK4, H-LINK5 as written (in sample) | as written | failed on the complete ladder | 23316-23320 | WRONG; they stay failed (11.242, 27944) |

---

## 2. The depth scaling, on saved numbers only

### 2.1 Cell means by rung (my `analysis.out`, section B; target accuracy; mean over runs)

| Rung | Runs | P24 | P48 | P96 | P120 | P160 | P256 |
|---|---|---|---|---|---|---|---|
| D16 (seeds 105, 106 × 3 paths) | 6 | 0.357 | 0.611 | 0.943 | | 0.986 | 0.994 |
| D24 | 6 | 0.299 | 0.525 | 0.873 | | 0.987 | 0.994 |
| D32 | 6 | 0.301 | 0.454 | 0.830 | | 0.977 | 0.995 |
| D32, new paths t3 and t4 (HZ32; no line) | 4 | 0.279 | 0.524 | 0.872 | | 0.973 | 0.970 |
| C64d (seeds 105, 106 × 3) | 6 | | 0.466 | 0.810 | 0.916 | | |
| C64f (fresh seeds 1301-1308) | 8 | | 0.354 | 0.736 | 0.852 | | |

- The judge's power fit reproduces exactly: A 1.000, k 3.252, c 5.536, β 0.439, χ² 6.06 on 11 dof. Its prediction for
  64 back is 0.350 / 0.696 / 0.814 at P48 / P96 / P120.
- The four new 32-back paths sit on the ladder's fit: −0.003, +0.054, +0.024, +0.007 and −0.022 from P24 to P256, all
  within 1.6 se. They were not used in any fit. DERIVED.
- C64d at 64 back reads like D32 at the same training: 0.466 against 0.454 at P48, and 0.810 against 0.830 at P96.

### 2.2 The measured curve: one free shift per cell (`analysis.out` E; `analysis2.out` 1)

c = log₂ of the half-way training P50, with A = 1.000 and k = 3.252 held at the ladder's fit. Weights are the judge's.
Standard errors come from resampling runs within each cell.

| Cell | c (se) | P50 | P*(0.80) [90%] | c, seed 105 | c, seed 106 |
|---|---|---|---|---|---|
| D16 | 5.535 (0.114) | 46 | 63.3 [55.0, 70.5] | 5.343 | 5.757 |
| D24 | 5.794 (0.051) | 56 | 75.7 [70.1, 78.8] | 5.638 | 5.852 |
| D32 | 5.974 (0.093) | 63 | 85.8 [78.0, 96.0] | 5.789 | 6.158 |
| C64d | 6.022 (0.094) | 65 | 88.7 [79.4, 99.9] | 5.928 | 6.182 |
| C64f (fresh) | 6.332 (0.098) | 81 | 110.0 [97.8, 123.6] | | |

**Local exponent: the change in c per doubling of depth.** DERIVED.

| Step | Pooled seeds | Seed 105 | Seed 106 |
|---|---|---|---|
| 16 → 24 | +0.443 (0.213) | +0.504 | +0.162 |
| 24 → 32 | +0.434 (0.255) | +0.366 | +0.737 |
| 16 → 32 | +0.439 (0.147) | +0.446 | +0.401 |
| **32 → 64** | **+0.047 (0.132)** | **+0.138** | **+0.024** |

- Using only P48 and P96, the checkpoints every depth has, the cells read 5.582, 5.838, 6.027 and 6.061. That gives
  32 → 64 = +0.034, the same picture.
- The power form (A and k fixed) fitted on a window that starts deeper gives a smaller exponent: β 0.439 on 16-32,
  0.135 on 24-64, 0.047 on 32-64 (`analysis2.out` 4). **The cost of depth decelerates.**
- **The seed costs as much as depth does.** On single-run shifts, seed 106 minus seed 105 is +0.35, +0.40, +0.45 and
  +0.34 at 16, 24, 32 and 64 back. The whole cost from 16 to 64 back is +0.49. The fresh seeds sit +0.31 above C64d.
  Two development seeds cannot size this. The judge's bootstrap over (seed, path) units, and mine, under-state it.

### 2.3 The forms: stated before fitting, then tested (`analysis.out` F)

Each form tunes at most two parameters. A and k stay fixed at the ladder's values; refitting them barely moves the
power law, which gives β 0.242 and χ²/dof 0.91.

Survival rule, stated before fitting: fitted on the ladder plus C64d, a form survives if χ²/dof ≤ 2 and each of C64d's
three cell means lies within 2 se.

| Form, c(D) = | Fit on 16-32: predicts C64d at P48 / P96 / P120 (z) | Fit on 16-64 (ladder + C64d): χ²/dof; C64d z | Survives |
|---|---|---|---|
| F0 constant, c₀ | 0.549 / 0.898 / 0.947 (−1.6, −2.3, −1.8); ladder χ²/dof 2.07 | 2.26; −1.2, −2.0, −1.5 | **no** |
| F1 power, c₀ + b log₂(D/16) | 0.350 / 0.696 / 0.814 (+2.2, +2.9, **+6.0**) | 0.81 (b = 0.236); +0.7, −0.1, +1.1 | yes |
| F2 log, c₀ + log₂(1 + b log₂(D/16)) | 0.374 / 0.740 / 0.847 (+1.7, +1.8, **+4.1**) | 0.73 (b = 0.205); +0.7, −0.1, +1.2 | yes |
| F3 linear, c₀ + log₂(1 + b(D/16 − 1)) | 0.320 / 0.622 / 0.753 (+2.8, +4.9, **+9.7**) | 1.10 (b = 0.116); +0.7, −0.1, +1.1 | yes |
| F4 saturating, c₀ + b(1 − 16/D) (added after seeing C64d) | 0.406 / 0.786 / 0.878 (+1.1, +0.6, +2.2) | **0.54** (b = 0.681); +0.5, −0.3, +0.9 | yes |
| F5 share, c₀ + log₂(s²₁₆/s²_D), s² measured | 0.462 / 0.842 / 0.914 (+0.1, −0.8, +0.1); ladder χ²/dof 1.03 | 0.88; +0.1, −0.8, +0.1 | yes |
| F6 read rate, c₀ + log₂(x₁₆/x_D), x_read measured | 0.514 / 0.879 / 0.936 (−0.9, −1.8, −1.2) | 1.10; −0.7, −1.6, −0.9 | yes |

C64d observed: 0.466 / 0.810 / 0.916. The z values use se = sd/√6 and treat the runs as independent.

**What survives, and with what residuals.**
- **Fitted on 16-32 alone**, F1, F2 and F3 fail at 64 back, and they fail high, by z +4 to +10 at P120. They agree
  with each other on the ladder (χ²/dof 0.47 each), so the 16-32 octave alone could not choose among them, as the
  re-read said (23385-23391).
- F4 comes closest (z ≤ 2.2), but it was written after the data.
- F5 hits 64 back almost exactly. That hit is partly an intercept compromise: the measured share explains only +0.19
  of the +0.44 rise from 16 to 32 back. It says D24 should cost more than D32, which is the reverse of the data. Its
  largest ladder |z| is 2.3.
- F6 is optimistic everywhere: the read rate is nearly flat from 24 to 64 back (0.00490, 0.00506, 0.00496).
- **Fitted on 16-64**, every form except F0 survives. The best χ²/dof is F4's (0.54; largest ladder |z| 1.4), then
  F2, F1, F5, F3 and F6.
- **Per seed** (three runs a cell): F4 also gives the best joint χ²/dof on both seeds (1.33 and 0.93). F0 fails on
  both. F6 and F0 miss C64d at P120 on seed 105 (z −3.3, −3.8).
- **The joint power law is consistent with every cell.** It puts P*(0.80) at 67, 74, 79 and 93 at 16, 24, 32 and 64
  back, and each lies inside its free-shift cell's interval (2.2). The apparent kink at 32 back sits inside the
  errors, so no smooth two-parameter form can be told apart on these four depths.

**Covariates at 64 back** (`analysis.out` D; DERIVED from the frozen link tables).
- The reading share fell by about 13% from 32 to 64 back (P96: 0.0779 to 0.0674).
- The read-rate ratio rose (P48: 0.860 to 0.963). This is the L2' failure, seen as a number.
- Slots stayed flat (P96: 66.7 to 66.2).
- 11.232 found dark homes flat too (10.08 to 10.54), and family size flat.
- So from 32 to 64 back the cost stopped growing, and so did the copies, while the share kept falling. Nothing on
  record explains the higher rate (26784-26785). The copies hypothesis (23434-23437) is not contradicted, and it is
  not tested either.

**World scope, which matters for any law.** V16 has 16 filler cues.
- The number of distinct fillers in the window is 9, 13, 16 and 16 (seed 105) and 12, 13, 14 and 15 (seed 106) at 16,
  24, 32 and 64 back.
- At 128 back it is 16 on every listed seed (`d1213/maps/design_work/vocab_distinct.out`).
- DESIGN_LAW anticipated this: "its vocabulary fills only by D ~ 24-32" (`DESIGN_LAW.md:415-416`). Risk R2 says:
  "likely the V16 vocabulary still filling ... extrapolation to 64 unreliable; run D48" (`DESIGN_LAW.md:524`).
- The flattening coincides with the fill. A fill-only account does not fit seed 106, though: its shift rose +0.40
  from 16 to 32 back with only 2 more distinct items. Not settled.
- Any law claimed on V16 beyond 32 back may be a law of a full vocabulary, not of depth in general.

---

## 3. The law: what can be claimed now, and what one rung could earn

### 3.1 Strongest claimable today

- **(a) The key-wear law, a law of the stage-2 organism's memory keys, with its depth forecast.**
  - Statement: a key's off-cue power is r = 1.01/n + 2.57e-5 n after n hearings. It is the walk of the learning
    write's key step against the trace's running mean.
  - Out of sample on 26 organisms (16, 24 and 64 back; 8 fresh seeds). The forecast from the world's filler sequence
    held at 64 back within a factor 2 on 14 of 14. The growing term is removed when the write leaves the key rows
    alone.
  - Scope: arm FCXP0KS, V16, 2,000-14,000 hearings.
  - Lean `KeyWear.wearPower_closed` gives the form (`KeyWear.lean:52`) and `wearPower_no_write` the lever's case
    (`:66`). That the organism follows the model is a measurement, not a theorem.
  - The one depth-scaling statement of stage 2 that held out of sample is this wear forecast, not the accuracy law.
- **(b) Two links invariant with depth at matched accuracy (L4' race, L5' answers), 16 to 64 back.** Preregistered and
  held on both cells, at the tolerances stated in row 10.
- **(c) For accuracy, a measured depth curve, not a law.** A wording I can defend:
  - "On V16 at 128 registers (arm FCXP0KS, development seeds 105-106), the training to reach 0.80 was about 63, 76,
    86 and 89 presentations per combination at 16, 24, 32 and 64 back. Depth ×4 cost training ×1.4. From 32 to 64 back
    the cost was flat within error (+0.05 ± 0.13 log₂ per doubling). On eight fresh seeds 64 back needed about 110.
  - The power law fitted on 16-32 back predicted 116 at 64 back and was too pessimistic. No form of the depth
    dependence is established."
  - Everything in this wording is MEASURED or DERIVED post hoc on preregistered runs. None of it was a preregistered
    claim.
- **What I would not claim.**
  - "The law holds" in any form.
  - That the 16-32 power law is an upper bound on the budget. Read one-sided, it held on both 64-back cells, but its
    line was two-sided and failed. Turning it one-sided now would be a post hoc rescue.
  - Any form's exponent beyond 64 back.
  - Anything Lean-certified about the organism's depth. `DepthLaw.depth_certificate_asymptote` and `budget_scaling`
    (`DepthLaw.lean:1083`, `:814`) are conditionals. Their row-rate hypothesis H2 is the link that failed: H-LINK2 on
    the ladder and L2' at 64 back.

### 3.2 Strongest that one more preregistered rung could earn

**The rung: C128.** 128 back, V16, 128 registers, the arm of record, trained to P = 120 per combination with
checkpoints at 48 and 96. Run it on **12 new fresh seeds (one path each), each also run at 64 back**: a paired design,
24 runs.
- Fresh seeds and one path each follow Michael's rule for later ladders (25334-25339).
- Pairing removes the seed offset, which is as large as the depth cost (2.2).
- 128 back is inside six bands' reach (219-304 back; 20434-20436), and the vocabulary is full.
- Cost: 22 h per 128-back run to P160 (25328-25329), so about 17 h to P120, and about 10 h per 64-back run. That is
  roughly 320 lane-hours for 12 pairs, or about 215 for 8 pairs.
- **Michael deferred the 128-back rung until the fast kernel (25327-25329). This proposal does not override that.**

**The law to preregister: F1, the power law, fitted on 16-64 back (ladder + C64d).**
- P50(D) ∝ D^β, with β = 0.236 (fit-only 90% [0.178, 0.291]) and P*(0.80; D) ≈ 67 (D/16)^0.236 on the development
  seeds.
- It is the same family as 11.214's law and as Lean's `budget_scaling`.

**The numbers to commit before launch** (`analysis3.out` 1; `analysis2.out` 3; `analysis.out` H):

| Statistic | F1 (the law) | F4 saturating | F0 flat after the fit | F3 linear |
|---|---|---|---|---|
| Paired step c(128) − c(64), mean of 12 seeds, 90% | **+0.236 [+0.080, +0.374]** | +0.085 [−0.036, +0.231] | 0 [−0.131, +0.123] | +0.426 [+0.257, +0.574] |
| The same, 8 seeds | [+0.074, +0.412] | [−0.071, +0.254] | [−0.168, +0.142] | [+0.206, +0.588] |
| 128 back on development seeds 105-106 × 3, mean at P120 | 0.840 [0.749, 0.916]; P*(0.80) 110 | 0.883 [0.799, 0.939]; P* 98 | 0.942 | 0.779 [0.687, 0.862] |
| 128 back on 8 unpaired fresh seeds, anchored at C64f, P120 | 0.762 [0.666, 0.850] | 0.813 [0.738, 0.898] | 0.839 [0.755, 0.917] | |

Intervals come from a bootstrap over (seed, path) units plus the new cell's own sampling. The single-run shift sd is
0.200 (`analysis2.out` 2). Both under-state the spread between seeds.

**What a pass would earn:** "a depth law, P*(0.80) ∝ D^0.24 over 16-128 back on V16, fitted on 16-64 and confirmed
beyond its range on fresh seeds". That is the 11.213 sense of "holds" for the scaling leg, and it is the strongest
claim one rung can earn.

**What it would not earn.**
1. **The form.**
   - With 12 seeds the F1 and F4 intervals overlap on [+0.08, +0.23]. If saturation is true, F1 still passes about
     half the time. If depth costs nothing beyond 64 back, F1 passes about 15% of the time.
   - The rung can separate linear from saturating (4.2 se) or from flat (more), and power from flat (2.9 se). It
     cannot separate power from saturating (1.9 se).
   - Telling those two apart needs a second rung, or about 30 paired seeds. 256 back is past the six bands' reach at
     the raised floor (219), so a second rung there adds a band and a confound.
2. **Generality beyond V16's full vocabulary.** See 2.3.
3. **The certificate.** The links (H2, the row rate) are still not the organism's (L2' failed).

**A confound to remove first: key wear at 128 back.** DERIVED from the wear law, extrapolated beyond its 14,000-hearing
range, where it overstates the wear.
- At 128 back, 127 filler plays a trial over 16 cues gives a mean of about 8 plays per cue.
- Such a cue fails its bar on 13% of its presentations at P96 and 27% at P120. A cue played 12-16 times a trial fails
  43-69% at P96 (`analysis3.out` 3).
- At 64 back the measured share was 0.026-0.063.
- Whether wear during learning costs accuracy is untested. The 32-back horizon kept 0.99 at a share of 0.26, but that
  was after learning.
- Options:
  - Run a lever arm beside the rung. 11.242's approved lever confirmation names "one other depth" (27928), and this
    could be that depth. It assumes the lever leaves the 16-64 curve unchanged, which needs checking, though
    KL32 ≈ HZ32 at P96 suggests it might.
  - Or preregister the K6-style wear forecast for C128 as a covariate line, so that a miss can be assigned to depth
    or to wear.

**A cheaper rung that earns less: an in-domain replication on fresh seeds.** No depth beyond 64 back.
- Design: 8-12 fresh seeds, paired at 16, 32 and 64 back.
- Predicted from the development cells' free shifts: c(32) − c(16) = +0.44 [+0.17, +0.76], and c(64) − c(32) = +0.05
  [−0.22, +0.30] (12 seeds).
- It would earn "the V16 depth curve, a rise to 32 back and flat to 64, holds across seeds". It would not earn "scales
  up".
- It could also test the vocabulary account. Seeds 1301 and 1304 fill their vocabulary only between 32 and 64 back
  (11 and 13 distinct items at 32 back, 16 at 64 back; `vocab_distinct.out`). A fill-driven cost predicts their
  32 → 64 step to be large.

---

## 4. Contradictions and gaps found

- **H-LINK1 and H-LINK3 at 64 back.** 11.223 (25548-25549) says they would be computed on the 64-back cells. I found
  no record of them in 11.231 or in the judge outputs: NOT FOUND. My computation (row 13) has both holding.
- **The prediction intervals do not carry the spread between seeds.** The committed 64-back interval came from six
  (seed, path) units over two seeds. The fresh-seed line was therefore weaker than it looked. The record says so
  (23382-23384), but the line was not changed. The same holds for every interval in section 3.2.
- **The wear law is slightly biased at 64 back.** Fourteen of fourteen runs have predicted clean below measured. The
  bias is small (at most 0.012) and within the line, but systematic. Together with the bend above 14,000 hearings,
  the law over-states wear at high hearing counts. That matters for any 128-back forecast.
- **The record calls H-CONFIRM-fresh "holds"** (26701) **while also saying it is not evidence that the law is right**
  (26776-26777). Both statements are correct. A reader should take the second.
- **The re-read's claim that C64d "can tell the linear form from the logarithmic one" (23400-23401)** was true only as
  a separation. C64d exceeded both forecasts, so it told neither.
- **I did not rebuild the Lean.** `DepthLaw.lean` (1,337 lines; its only "sorry" is the word inside a comment, line 29)
  and `KeyWear.lean` (192 lines) are both imported by `Foundation.lean` (lines 358 and 374). Their kernel checks are
  recorded at 20396-20399 and 27100-27101.
