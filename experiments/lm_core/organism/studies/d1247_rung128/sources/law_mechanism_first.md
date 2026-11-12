# A law for stage 2 from mechanism: the depth chain, why 64 back was cheap, the lever, and one law to test

Worker report (mechanism-first), 2026-11-11, written about 23:20 MST. Read-only on every repository. No organism was run;
no file under `foundation-runs/d1235` was opened or listed. Literature not searched (the prior-art sweep is paused).
Scratch scripts and their outputs are in `/Users/parzival/workspace/foundation-runs/workers_2026-11-11/law_mechanism_first/`
(section 7). Every script there reads saved files or does closed-form arithmetic only, single-threaded and niced.

Labels used: **PROVED** (kernel-checked Lean, standard axioms), **MEASURED** (numbers on saved data, with the file),
**DERIVED** (my informal derivation, not in Lean, not tested out of sample unless stated), **ASSERTED** (stated in the
record without data here), **WRONG**, **NOT FOUND**.

---

## 0. Findings in brief

1. **MEASURED. On the ladder's own seeds, 64 back costs almost nothing over 32 back.** Paired by (seed, noise tag),
   C64d minus L32 is +0.012 at P48 and −0.020 at P96 (sd 0.07, se 0.03, six pairs). Fitting the ladder's own curve shape
   (A = 1, k = 3.25) to each cell, the shift from 32 to 64 back is 0.009 per doubling on the development seeds, against
   the fit's β = 0.439 (90% interval 0.296-0.594) and the 16→32 shift of 0.42. The fit missed on the form of the depth
   term, not by noise.
2. **MEASURED, and a mechanism DERIVED from it. The reading hands the context from band to band.** The context's
   between-context power moves from bands 2-3 at 16 back to bands 4-5 at 64 back. In the slow bands the context's share
   of the band *rises* with depth (band 5: 0.040 → 0.063 → 0.085 → 0.18-0.20 of the band at P48). A model with two
   built-in parts (AdaptationHorizon's deviation, solved exactly, cut at a floor of 1/6; and crowding by the other
   contexts' homes, struck in earlier trials with chance 1/K) and one constant fitted on 16-32 back predicts the
   64-back share within 1-9%. The model's form was chosen after I had seen the 64-back band shares (post hoc). On a band
   ladder with no slow end the model's share is flat in depth up to a ±5% ripple (log-periodic), so the cost grows only
   with the number of bands.
3. **MEASURED. Past 32 back, everything else stops growing too.** The filler vocabulary is full (14-16 distinct at 32
   back, 15-16 at 64, 16 on every seed at 128: re-created from the generator). The rows' efficiency at the designated
   right home is 0.44 at 32 and 0.47 at 64 back (P96, development seeds). Families per target are 19.0 and 18.9-19.0.
   Slots in use are 66.7 and 66.2. The reading's LMS rate fell only ×0.94, because the transfer ratio rose (0.84 →
   0.91) while the share fell (×0.865).
4. **PROVED, but the premises fail on this world (MEASURED).** `ReadingBudget.kernel_depth_cost` (each doubling at
   least doubles the writes) and `as_built_cost` (64 back at least 3× the writes of 32 back) are true theorems about
   models whose premises V16 does not meet. The measured share ratio from 32 to 64 back is 0.81-0.87, not ≤ 1/2 or ≤ 1/3.
   DepthLaw's certificate is not contradicted: it is a lower bound on accuracy, and 64 back did better. The fitted point
   law is contradicted.
5. **DERIVED from PROVED KeyWear plus the record's own forecast (MEASURED inputs). The lever changes the law's horizon,
   not its exponent.** As built, a filler key's age when the targets are learned grows in proportion to depth:
   16·P·(D−1)/V hearings. The record's wear forecast (`wear_forecast.py`, unchanged) gives 0.19-0.27 of searches
   accepting nothing over P96-120 at 128 back, and 0 with the lever (KeyWear's `wearPower_no_write`). At 32 back the
   lever did not change learning beyond noise (11.237).
6. **Proposed law and prediction (DERIVED; untested).** P*(D) = P*(D₀)·κ(D₀)s²(D₀)/(κ(D)s²(D)), with s²(D) the
   hand-off sum (section 4). At 128 back, on seeds 105 and 106 with tags 0-2 at P = 120: mean accuracy 0.86, interval
   [0.77, 0.94], the same with and without the lever (|difference| ≤ 0.05). P*(128; 0.80) is 104 [91, 117]. The
   2026-11-09 fit gives 0.65 there and P* = 158. The mechanism's own signature at P96: band 5's share above band 4's,
   which reverses their order at 64 back.

---

## 1. The chain from depth to writes needed, as the Lean files state it

The chain is DepthLaw's (Foundation/Rung0_Substrate/DepthLaw.lean, header lines 1-140; DESIGN_LAW.md section 1.1).
Depth enters through the reach of the bands, the share s²(D), the efficiency ε(D) and the walls (DESIGN_LAW.md line 91).
In formulas:

  writes to the certified line = writesNeeded(3/2, θ_R + 1/2, x(D)), with x(D) = ε(D) · κ · η s²(D)/(K − 1)
  and P*(D) = ⌈writes/8⌉ ≤ L/(8x₀)·(D/D₀)^β + 1 when x(D) ≥ x₀ (D/D₀)^(−β), β = 2(a + a_ε).

Here κ is the transfer ratio between the readings' measured LMS rate and the two-mode rate. It is not in the Lean;
H-LINK2 measures it.

| # | link | Lean statement (file:line) | proof status | measured status |
|---|---|---|---|---|
| L0 | depth → reach: the slowest of B bands reads a six-floor strike for D − 1 < 1.25·3^(B−1) (6 bands: 304) | DepthLaw `bands_for_depth` :682; AdaptationHorizon `per_band_reach` :240 | PROVED (one strike, fixed floor, no noise) | **HOLDS**: storage 0.98-1.00 on the ladder (H-LINK1, DESIGN 23315); 0.998-1.000 at 64 back (`d1215/links/c64_rev.json`, my tabulation) |
| L1 | depth → share s²(D) | H1, a hypothesis (s² ≥ s₀(D/D₀)^(−2a)) entering `rate_power_law` :839. Beside it: ReadingBudget `depth_cost` :233 (equality model), `kernel_depth_cost` :383, `as_built_cost` :552; ThermalReading `strike_share_le` :186 (≤ kA²/(e²D²P₀)); MemoryBudget `budget_ge` :191, `as_built_prediction` :333 | the power law is a HYPOTHESIS; the others are PROVED in their own models | s² at P96: 0.087, 0.075, 0.078 (16, 24, 32), 0.067 (C64d), 0.063 (C64f). **As a lower bound with 2a ≈ 0.3 it HOLDS on 16-64; as a shape it FAILS**: it rises from 24 to 32 back, and the bands hand off (section 2.2). `kernel_depth_cost`'s and `as_built_cost`'s premises **FAIL**: the 32→64 ratio is 0.81-0.87, not ≤ 1/2 or ≤ 1/3. MemoryBudget's ×2 per doubling is not what the organism shows; the file's own imports say it does not apply as built |
| L2 | share → reading's slow LMS rate x = η s²/(K − 1) | DepthLaw `twoMode_mean` :341, `betweenShare_eq` :540 | PROVED, exactly, for two-mode readings (equal-power orthogonal context parts, contexts i.i.d. uniform) | transfer κ = x_read/(η s²/7): **H-LINK2 FAILS** (0.82-0.83 at the last checkpoint, against [0.85, 1.10]; a constant factor with no depth trend over 16-32, DESIGN 25465-25481); **L2′ FAILS at 64 back on the high side** (+0.067 and +0.092; κ 0.88-0.99 in `judge_C64d.txt`, `judge_C64f.txt`). Note: x_read is the held-out LMS rate of the evaluation **readings** (`judge_1214.py` :299-303), not of the organism's rows |
| L3 | reading's rate → the rows' rate x_org = ε x | H2, a hypothesis in `depth_law` :994 and `depth_certificate` :1023 | HYPOTHESIS; its parts are not modelled (DepthLaw header :117-119) | H-EXP as written **FAILS** (0.439 against 0.738); amended to the designated home it **HOLDS** (0.309; DESIGN 23313-23314). My passive pass at P96: ε* = 0.58, 0.49, 0.44, 0.47 (C64d), 0.31 (C64f) (section 2.4) |
| L4 | rows → lift: the writes that reach θ | DepthLaw `lift_writes` :438, `own_tendsto_one_of` :461; ReadingBudget `writesNeeded_iff` :165, `writesNeeded_bounds` :177 | PROVED (the LMS mean recursion is the model) | the designated home is lifted from P96-160 (DESIGN 21912-21923) |
| L5 | match noise at rest | DepthLaw `nlms_steady` :582 | PROVED, given stationarity and an uncorrelated residual (hypotheses) | **HOLDS**: H-LINK3 on the ladder; at 64 back σ_m is 0.15-0.23, below sqrt(J_min/3) + 0.05 = 0.29-0.34 (my tabulation of `c64_rev.json`) |
| L6 | plateau gains → drive gap → race | `barGain_plateaus` :201, `drive_gap_of_plateaus` :628, `winner_not_wrong` :973 (on RaceLead `lead_of_common` :172), `wrong_wins_le` :957 | PROVED (deterministic, one shared law and signal); the thermal race and the union bound enter as hypotheses | **H-LINK4 FAILS** on its gap clause (0.043 against 0.04; step win 0.987 holds; DESIGN 23318); **L4′ HOLDS at 64 back** (step win +0.012, shortfall ≤ +0.003) |
| L7 | winner → answer: acc ≥ q · P(right-class winner) | `acc_ge_sum` :869, `acc_ge` :885; SoftAnswerBound `soft_flow_keeps_bound` :294 (the arm's answer bound) | PROVED (definitional); q is a measured function (G7 open) | **H-LINK5 FAILS** (0.574; shuffles never reach 0.06 on 18 runs, smallest 0.092, so the line could not pass; DESIGN 23414-23419); **L5′ HOLDS at 64 back**; H-BOUND holds on 14 of 14 |
| L8 | composition and certificate | `depth_law` :994, `depth_certificate` :1023, `depth_certificate_asymptote` :1083 | PROVED conditionals | the composition q(1 − p_R* − p_W*) ≤ acc **HOLDS** on 90 of 90 (DESIGN 21932); H3's sub-Gaussian tail **FAILS** on 32 of 54 lift checkpoints (DESIGN 21929); the bound (0.83-0.92) is below the measured 0.99: sound and loose |
| L9 | rate → budget | `budget_scaling` :814, `certified_budget` :1125, `rate_power_law` :839 | PROVED, given a power-law floor on x(D) | **as a bound, not contradicted** (64 back cost less). The fitted point law (β 0.439) **FAILS** at 64 back on the development seeds (local shift 0.009; section 2.1) |
| side | families and copies, which enter only through n_W | FamilyLottery `land_eq_mul` :263, `organism_uniform` :573; CopiesSplit `hold_iff_drive` :114; CoLitCopies `colit_total_lt` :90; FamilySpread `bounded_iff_confined` :455, `extra_le_harmful` :534; HomeDilution `organism_dilution` :147 | PROVED in their models | none is a depth term in the chain. Families per target 17.75, 18.83, 19.00, 18.9-19.0 (DESIGN 26811-26888). The fair lottery's family size 8.33 against the measured 11.55 **FAILS**; its tail of big units **HOLDS** (DESIGN 22888-22891) |
| side | the reading's floor | ThermalReading `universal_floor` :131, `floor_share_one` :98 | PROVED (Gaussian-type tails assumed) | in my model the floor's cut is what drops band 3 at 64 back (section 2.2) |
| side | phase bells | PhaseBellSeparation `more_separation_128` :422 | PROVED (cos identities, no accuracy) | **not in the stage-2 arm**: `d1215/fcxp0ks_r128.json` has no phase_bells key; the file is about FCXP0KB |
| side | horizon | KeyWear `wearPower_closed` :52, `wearPower_no_write` :66, `wearPower_ge_line` :78 | PROVED as a recursion; the recursion itself is assumed | K6a-K6d **HOLD** at 64 back (DESIGN 26746-26764). Not in DepthLaw's chain |

**What the chain lacks for a law that predicts.** It has no mechanism for s²(D) (H1 is a fitted power), none for ε(D)
(H2), none for κ, and no age term. Section 2 shows that s²(D) has a mechanism we can compute. ε and κ remain
measurements.

---

## 2. Why 64 back learned faster than the fit predicted

### 2.1 The size of the miss, on the same seeds (MEASURED)

Cell means. The ladder is the soft ladder (DESIGN 23301-23304); C64 is from `d1215/judge64/confirm.txt`.

| cell | P48 | P96 | P120 / P160 | P*(0.80), fitted per cell with A = 1, k = 3.25 | shift c |
|---|---|---|---|---|---|
| L16 | 0.611 | 0.943 | 0.986 (P160) | 66 | 5.60 |
| L24 | 0.525 | 0.873 | 0.987 (P160) | 78 | 5.84 |
| L32 | 0.454 | 0.830 | 0.977 (P160) | 89 | 6.02 |
| C64d (seeds 105, 106; tags 0-2) | 0.466 | 0.810 | 0.916 (P120) | 89 | 6.03 |
| C64f (eight fresh seeds) | 0.354 | 0.736 | 0.852 (P120) | 109 | 6.32 |

(`predict128.out`.) The shift per doubling is 0.42 from 16 to 32 back and 0.009 from 32 to 64 on the development seeds.
Paired by (seed, tag), C64d minus L32 is +0.052, −0.070, +0.130, +0.034, −0.023, −0.050 at P48 (mean +0.012) and
+0.008, −0.107, −0.047, −0.047, −0.018, +0.091 at P96 (mean −0.020); sd about 0.07, se 0.03. The fit's forecasts for C64d
(0.350 / 0.696 / 0.814, DESIGN 23396) are 0.10-0.12 below at every checkpoint. The fresh cell's larger shift (0.30)
mixes depth with seed: those seeds have no 32-back runs, and seeds differ by more than paths (DESIGN 26702, 23377-23384).

### 2.2 Cause 1: the reading's share hands off between bands and does not follow a power law (MEASURED; mechanism DERIVED)

**Passive check** (`bands.py` → `bands.out`; `ctxhome.py` → `ctxhome.out`). The between-context share of the saved
evaluation readings (`ck{P}_reading`, 6 bands × 128 registers), split by band. Each band carries about 1/6 of the
reading's power at every depth (0.14-0.18). That fits organism.py's one pool per rate band (`_read_bells` docstring,
organism.py :3044-3048).

Between-context share by band (it sums to s²), P96:

| depth | band 2 | band 3 | band 4 | band 5 | s² |
|---|---|---|---|---|---|
| 16 | 0.0202 | 0.0423 | 0.0179 | 0.0063 | 0.0871 |
| 24 | 0.0007 | 0.0384 | 0.0262 | 0.0093 | 0.0749 |
| 32 | 0.0005 | 0.0303 | 0.0336 | 0.0127 | 0.0779 |
| 64 (C64d) | 0.0002 | 0.0005 | 0.0426 | 0.0239 | 0.0672 |
| 64 (C64f) | 0.0003 | 0.0004 | 0.0364 | 0.0260 | 0.0633 |

The same holds for the context home's own coordinate. In band 5 at P48 its power is 0.020, 0.029, 0.036 and
0.055-0.059 of the reading at 16, 24, 32 and 64 back. The number of band-5 coordinates above the floor falls with depth:
10.9, 9.6, 8.8 and 7.2-7.4.

**The mechanism (DERIVED).** Two built-in clocks act on a band of rate r_b = 1/(2·3^b), whose slow average adapts at
α = r_b/3:
- **Decay and the slow average** (AdaptationHorizon's recursion, `dev_succ` :93). n = D − 1 onsets after its strike, the
  context's deviation is d_b(n) = (1−α)^n − (1−ρ)[(1−α)^n − ρ^n]/[(1−α) − ρ] with ρ = e^(−r_b). For small r this is about
  (3/2)e^(−z) − (1/2)e^(−z/3), with z = r_b n. The deviation falls through the floor near z ≈ 1. That removes band 2
  between 16 and 24 back and band 3 between 48 and 64 back.
- **Crowding by earlier trials.** Each of the other K − 1 context homes was struck in an earlier trial k with chance 1/K,
  k(D+1) + D − 1 onsets before the read. Its excess has variance (1/K)(1−1/K)ρ^(2n) y²/(1 − y²), with y = ρ^(D+1). This
  is the exact second moment of a Bernoulli strike train. A longer trial (larger D) spaces those strikes out, so in the
  slow bands the current context stands out more as depth grows. That is why bands 4 and 5 carry a larger share of
  their band at 64 back than at 32.

With w_b = 1[d_b > φ]·d_b²/(d_b² + V_b + F) and s² = (1 − 1/K)/6 · Σ_b w_b (`handoff2.py`):

| version | free constants | 64-back s², P48 (measured 0.0802 dev, 0.0758 fresh) | P96 (measured 0.0672, 0.0631) |
|---|---|---|---|
| zero constants (F = 0) | none | 0.1175 | 0.1175 (**FAILS**: far too high; F is needed) |
| F fitted on 16-32 only | F = 0.49 (P48), 0.67 (P96) | 0.0766 | 0.0689 |
| F and crowding constant fitted on 16-32 | F 0.42/0.46, c_v 0.95/1.25 (derived 0.766) | 0.0729 | 0.0625 |

The one-constant version predicts the 64-back share within 1-9%. It also predicts the hand-off (band 3 to zero, bands 4
and 5 carrying the share). The fitted crowding constant is 1.2-1.6 times the one derived from K = 8, so it agrees in
size only. **Limits:**
- The model's form was chosen after `bands.out` showed the 64-back bands, so this is not a blind test.
- F (the power of fillers and targets above the floor, per band) is fitted, and it grows with training (0.49 at P48,
  0.67 at P96).
- I used α = r/3 for every band. The code uses min(1/100, r/3) (organism.py :3037-3041), which differs only for bands 0-2.
- The floor is a hard cut, not the per-row floor.

**On a ladder with no slow end** (`ladder_ext.out`), Σ_b w_b stays at 0.61-0.72 from 16 to 2,048 back with 10 bands. It
is log-periodic, because w depends on r_b·D only and the rates step by a factor 3. With the six built bands it falls:
0.59 at 32, 0.47 at 64, 0.38 at 128, 0.21 at 256, 0.04 at 512 and 0 by 768 (F = 0.67). **So the reading's whole
depth cost between 32 and 128 back, in this model, is the bank's slow edge approaching: nothing is slower than band 5.**

### 2.3 Cause 2: the transfer ratio rose at 64 back (MEASURED; cause NOT FOUND)

κ = x_read/(η s²/7) at P96 is 0.831, 0.825 and 0.836 at 16, 24 and 32 back, and 0.907 (C64d) and 0.934 (C64f) at 64
(`cells.py` on the link rows). So x_read fell only from 0.00465 to 0.00437/0.00422 (×0.94/×0.91) while s² fell ×0.865/×0.81.
A reading of mine, untested: with only two bands carrying the context, the context's direction is spread over fewer
eigen-directions of unequal power, so the readings come closer to the two-mode law's equal-power assumption.

### 2.4 Cause 3: the rows' efficiency at the designated home stopped falling (MEASURED)

`designated.py` imports `judge_1214.links` read-only (no bytecode written) and runs it on the saved runs. The efficiency
is ε* = k_eff/(8P), where k_eff solves m_R* = −1/2 + (a_R + 1/2)(1 − (1 − x_read)^k_eff).

| cell | u* at P48 | u* at P96 | ε* at P48 | ε* at P96 | right-class winner at P96 |
|---|---|---|---|---|---|
| L16 | 0.433 | 0.778 | 0.23 | 0.58 | 0.940 |
| L24 | 0.365 | 0.685 | 0.25 | 0.49 | 0.866 |
| L32 | 0.305 | 0.671 | 0.17 | 0.44 | 0.818 |
| C64d | 0.381 | 0.656 | 0.27 | 0.47 | 0.826 |
| C64f | 0.305 | 0.557 | 0.15 | 0.31 | 0.719 |

ε depends strongly on the stage (it rises with P in every cell), as DESIGN_LAW's H2-strong allows. From 16 to 32 back
it falls ×0.76 at P96, which the reading's ×0.90 does not explain. That fall is most of the 16-32 depth cost (0.27 of
the 0.42 shift). From 32 to 64 back on the same seeds it does not fall. The fresh seeds are lower at every checkpoint,
and that is a seed effect I cannot separate from depth here.

### 2.5 Cause 4: the world's interference saturates by 32 back (MEASURED)

- Distinct fillers in the window (`fillerseq.py` re-creates `history_world_vocab.make_history_world_vocab`'s RNG calls;
  it matches the traces on all 14 + 18 runs and reproduces K6b's forecasts exactly). Seeds 105/106: 9/12 at 16 back,
  13/13 at 24, 16/14 at 32, 16/15 at 64, 16/16 at 128. Fresh seeds: 11-15 at 32 back, 15-16 at 64, 16 at 128 on all
  eight.
- Filler homes (distinct winners at filler positions over a run): about 11.3, 14.5, 18.0, 17.0 and 17.1.
- Slots in use at P96: 57.8, 64.0, 66.7, 66.2, 66.4. Fable's straight-line forecast of 76 at 64 back (DESIGN 23439)
  missed. Most of the 16→32 slot growth is filler homes (+6.7 of +8.9); the target families grew +2.5 slots in all.
- Dark homes per target at P96: 7.17, 8.50, 10.08, then 10.54 at 64 back (DESIGN 26902-26907). Families: 17.75, 18.83,
  19.00, then 18.92 and 19.00.

So the 16-32 octave over which β was fitted is the octave in which V16's vocabulary fills. DESIGN_LAW.md :355 flagged
this before the ladder ran ("V16's vocabulary fills only by D ~ 24-32"). Which of these causes ε's 16→32 fall is
**NOT FOUND**. The candidates (dark homes, filler homes, vocabulary) all share the same shape: a rise to 32, then flat.

### 2.6 What is not the cause (MEASURED)

- The race and the answers behave at 64 back as on the ladder (L4′, L5′ hold).
- The answer bound holds on 14 of 14.
- Wear is small at this rung: 0.026-0.063 of searches accept nothing over P96-120 (K6b, `d1225/k6/k6_report.txt`).
- Seeds do not explain the development miss: C64d uses the ladder's seeds and tags.

### 2.7 The fit's form

The fitted law put one exponent on a depth axis where two different things happened: a saturating vocabulary (16→32) and
the bank's slow edge (32→128). Fable's re-read already showed that one octave cannot fix the form (DESIGN 23385-23391).
The 64-back result is the first datum beyond the octave. It lies above all three of Fable's forms on the development
seeds (measured 0.466 / 0.810 / 0.916; logarithmic form 0.374 / 0.740 / 0.846).

---

## 3. The key-write lever: what it changes in the law

**As built (KeyWear, PROVED form; the constants MEASURED).** A filler key's off-cue power is r(N) = A/N + ρN, with
A = 1.01 and ρ = 2.572e-5 (`wearPower_closed` :52; 11.225). In V16 with the vocabulary full, each filler is heard about
16·P·(D − 1)/V times by budget P (16 trials per combination). So **the age of the filler keys when the targets are
learned, N*(D) = 16·P*(D)·(D − 1)/V, grows linearly in depth**, because P*(D) is nearly flat. The as-built law
therefore carries a validity clause, P*(D) ≤ P_h(D) ≈ N_h·V/(16(D − 1)), beyond which the targets are learned while the
filler searches accept nothing. The record's own forecast (`wear_forecast.forecast`, imported unchanged, on the
re-created sequences; `wear128.out`) gives:

| depth | stretch | as built: forecast share accepting nothing | lever (ρ = 0) |
|---|---|---|---|
| 64 (check; matches K6b's forecasts digit for digit) | 96-120 | 0.020-0.072 (measured 0.026-0.063) | 0 |
| 128 | 48-96 | 0.059-0.108 | 0 |
| 128 | 96-120 | 0.191-0.267 (seed 105: 0.230; 106: 0.267) | 0 |
| 128 | 120-160 | 0.327-0.392 | 0 |

At 64 back the forecast over the measured share was 0.56-1.72 (K6b). The busiest filler key at 128 back, P160, is
forecast at clean 0.79-0.82 as built and 1.000 under the lever.

**With the lever (PROVED in the model; MEASURED at 32 back).** `wearPower_no_write` (:66) and `_antitone` (:70) give
r = a/N, falling at every hearing, so there is no P_h and the clause goes away. At 32 back to P512 (11.237): wear rate
+0.000 of the law's, and the share accepting nothing 0.0000-0.0001 from P256 on. LEARN differed by +0.034 / +0.013 /
+0.010 at P96 / 160 / 256, which is 1.1, 1.6 and 0.8 standard errors, so no gain is claimed.

**The law's form under the lever (DERIVED).** In the mechanism, the lever touches only the key rows. Those rows do not
enter the reading's share, the rows' contrast or the answer couplings. On a search that accepts nothing, the search
still ends on the filler's own memory (DESIGN 26509-26511), so that filler's bells are struck as usual. Hence:
- the budget term P*(D) is the same with and without the lever (an expectation, tested in section 4);
- the lever removes the age term: the as-built depth cap D_h, where N*(D) reaches the wear horizon, is about 85 back for
  a 5% share accepting nothing at P* ≈ 90-100 (my arithmetic: N_h ≈ 8,000 hearings from 11.233's 32-back stretches);
- the lever adds no cap of its own;
- what it changes in the law is its domain, not its exponent.

The certified read share is a separate matter: under the lever it rose at 32 back to a mean of 0.877 against 0.708
(described in 11.237, no line).

**What would contradict this.** If at 128 back the as-built arm learns the targets worse than the lever by more than
0.05, then filler wear does feed target learning at depth (for example through F, the slow-band power of the fillers),
and the law needs a wear term in the budget, not only in its domain. The sign of such an effect is not derived.

---

## 4. One law, the Lean it needs, and a falsifiable prediction

### 4.1 The law (DERIVED; its constants and their status)

For the stage-2 organism (FCXP0KS: per-band slow averages at c = 3, read prior 0, floored pooled reading, soft answer
bound; 128 registers) in a world whose interfering items recur:

  **P*(D; A*) = P*(D₀; A*) · κ(D₀) s²(D₀) / (κ(D) s²(D))**

  s²(D) = ((1 − 1/K)/B) · Σ_{b<B} 1[d_b(D) > φ] · d_b(D)² / (d_b(D)² + V_b(D) + F)

  d_b(D) = (1−α_b)^n − (1−ρ_b)[(1−α_b)^n − ρ_b^n]/[(1−α_b) − ρ_b], n = D − 1, ρ_b = e^(−r_b), r_b = 1/(2·3^b), α_b = min(1/100, r_b/3)

  V_b(D) = (K − 1)(1/K)(1 − 1/K) ρ_b^(2n) y_b²/(1 − y_b²), y_b = ρ_b^(D+1)

Equivalently, through DepthLaw: P*(D) = ⌈writesNeeded(a_R + 1/2, θ_R + 1/2, ε κ η s²(D)/(K − 1))/8⌉, with ε a function
of the learning stage only.

| constant | value | source |
|---|---|---|
| r_b, c = 3, B = 6 | 1/(2·3^b); 3; 6 | built (organism.py :1085, :3037-3041); DepthLaw header |
| K, η | 8; 1/2 | world; built |
| φ (floor over strike) | 1/6 | AdaptationHorizon's six-floor receipt; the 16-32 data allow 0.13-0.27 |
| F (above-floor power of fillers and targets, per band) | 0.49 (P48), 0.67 (P96) | MEASURED once, on 16-32 back |
| κ | 0.83-0.93 | MEASURED (H-LINK2, L2′); assumed constant or rising past 64 |
| P*(D₀) at D₀ = 64 | 89 (development seeds), 109 (fresh) | MEASURED (C64d, C64f) |

**Asymptotic form (DERIVED).** If a band slower than the depth always exists (one band added per factor 3,
`bands_for_depth`), Σ_b w_b is log-periodic (0.61-0.72 in the model), so s² ≈ 0.6-0.7·(7/8)/B(D) and
**P*(D) ∝ B(D) = O(log₃ D)**. With the six-band bank fixed, the budget rises steeply past about 192 back and the reading
fails by about 500-768 back. That fits the proven reach of 304 at six floors and the cap of 871.

**Domain.** A world whose interferers recur (V16 past 32 back). In a world with ever-new items, F grows with D and this
law does not apply: the interference term then comes back as in ThermalReading's `share_bound_tendsto_zero`.

### 4.2 The Lean statements it would need (none exists now; NOT FOUND in the 13 files or the atlas)

1. `AdaptationHorizon.dev_closed`: the closed form of d_n above, for ρ ≠ 1 − α. By induction from `dev_succ` (:93);
   elementary.
2. `BandHandoff.crowd_moments`: for a strike train with chance p per trial, trials of length T and decay ρ, the excess n
   onsets after a trial's strike position has mean pρ^n y/(1 − y) and variance p(1 − p)ρ^(2n) y²/(1 − y²), y = ρ^T.
   It can be stated on given second moments, as KeyWear does, or on Mathlib's variance of independent sums.
3. `BandHandoff.between_share_block`: in a band block with K context homes (one current per row, contexts uniform), the
   between-context power over the block's power is (1 − 1/K)·G/(G + V + F). Algebra on second moments, like
   `betweenShare_eq`.
4. `BandHandoff.share_logperiodic`: for rates r_b = r₀·3^(−b) and a window function w with w ≥ w_min on an interval of
   log-length at least log 3, and summable tails, S(D) ∈ [w_min, W_max] for every D below the slowest band's window; and
   S(D) → 0 past it for a finite bank.
5. `DepthLaw.log_budget`: from 4, `bands_for_depth` and `certified_budget`, if x(D) ≥ ε κ η (1 − 1/K) w_min/(7 B(D)),
   then P*(D) ≤ L·7·B(D)/(8 ε κ η (1 − 1/K) w_min) + 1. This replaces H1's power law with the hand-off and gives an
   O(log D) certificate.
6. `KeyWear.wear_at_budget`: with N = 16P(D − 1)/V, r ≥ (d2/3)·16P(D − 1)/V − d2/2 (`wearPower_ge_line` composed), and
   r = a/N for d2 = 0. This is the age clause and its removal.

These would be hypotheses-as-reals files, like DepthLaw and KeyWear. What stays measured: ε depending on stage only,
κ, F, the equal band power, and the second-moment independence.

### 4.3 The prediction at an untested rung (DERIVED; written before any such run)

**Rung:** 128 back, V16, FCXP0KS at 128 registers. Seeds 105 and 106 × noise tags 0-2, the C64d design, at P = 120 with
checkpoints 48 and 96. Two arms: as built, and the lever (`write_keys: "none"`). 128 back lies inside the six-band reach
(219-304). Slots are expected at 65-85 of 128. The vocabulary is 16 on both seeds.

**How it is computed.**
- s²(128)/s²(64) from the model: 0.81 (F only, P96), 0.84 (F only, P48), 0.89-0.91 (F and c_v).
- Times κ(128)/κ(64) in [0.95, 1.08].
- That gives an x_read ratio of 0.77-0.98 (central 0.86), so a budget factor of ×1.02-1.30 (central ×1.16).
- This is applied to C64d's fitted curve (c = 6.03, A = 1, k = 3.25). The run spread adds ±0.04 at 90% to a six-run
  mean (run sd 0.04-0.06).

| quantity | as built | lever | 2026-11-09 fit (power form), for contrast |
|---|---|---|---|
| mean accuracy at P120 | **0.86 [0.77, 0.94]** | **0.86 [0.77, 0.94]**, and within ±0.05 of the as-built mean | 0.646 |
| mean accuracy at P96 | 0.76 [0.65, 0.87] | same | |
| P*(128; 0.80) | **104 [91, 117]** | same | 158 [123, 203]; logarithmic form 130; linear 222 |
| share accepting nothing, P96-120 | 0.23 (105), 0.27 (106) forecast; each run in [0.12, 0.45] | ≤ 0.01 on every run | |
| filler keys (≥ 2,000 hearings), clean median at P120 | 0.80-0.90 | ≥ 0.999 | |
| s² at P96 | 0.048-0.061 | same within ±15% | |
| by band at P96 | band 3 ≤ 0.002; band 4 0.013-0.026; band 5 0.030-0.045; **band 5 > band 4** (at 64 back band 4 > band 5) | same | no per-band prediction |
| ε* at P96 (designated home) | 0.40-0.53 | same | |

**What each outcome would mean.**
- Accuracy inside the interval, with band 5 above band 4: the hand-off law holds one rung out of sample.
- Accuracy at or above 0.91 with s² not falling: the reading did not lose its slow edge as modelled, or κ rose further.
  The law is too pessimistic again.
- Accuracy below 0.77 with the per-band prediction met: the efficiency ε fell with depth past 64 (H2-strong is wrong),
  and the law needs an ε(D) term.
- As built below the lever by more than 0.05: wear enters the budget, not only the domain (section 3).

Fresh seeds would need their own 64-back reference. Measured from C64f, the same arithmetic gives 0.77 at P120
[0.65, 0.88], too wide to decide much. A cheaper rung is 96 back (about 1.5 times a 64-back run). There the model gives
s²(96)/s²(64) = 0.94-1.01 and accuracy at P120 ≈ 0.89-0.91 on the development seeds, against the power fit's 0.72. It
cannot tell the hand-off from "no cost at all", but band 4 and band 5 should be about equal there. Michael ruled 128
back for after the Rust kernel (rulings of 11-10); the cost is about twice a 64-back run per presentation.

---

## 5. Assumptions not proved (all of them)

1. The LMS mean recursion stands in for the rows (DepthLaw and ReadingBudget scopes).
2. ε depends on the stage of learning only, from 32 back on (H2-strong). MEASURED consistent from 32 to 64 on two seeds;
   contradicted from 16 to 32.
3. κ is constant or rising past 64 back. MEASURED at four depths; no mechanism.
4. F is constant in depth once the vocabulary is full. MEASURED to grow with training (P48 to P96). Not checked at 128.
5. Equal band power (one pool per band). MEASURED at 0.14-0.18 per band at all depths.
6. The floor is a hard cut at φ = 1/6. The real floor acts per row and is thermal.
7. The model takes the strike train as Bernoulli and independent across trials, and the slow average as settled.
8. AdaptationHorizon's one-strike model: later strikes add linearly; the soft ceiling is ignored.
9. The wear law and its forecast (the recursion and the fitted failure model from 11.225). MEASURED at 32 and 64 back
   only; the bend above 14,000 hearings is not modelled, and at 128 back the busiest keys pass 20,000.
10. Accept-nothing searches leave the reading unchanged: an inference from DESIGN 26509-26511, not measured.
11. The logistic shape (A = 1, k = 3.25) carries to 128 back.

---

## 6. Misses, contradictions, corrections

- **The hand-off model's form was chosen after seeing the 64-back band shares.** Only F was fitted blind to 64 back. So
  "predicts 64 within 1-9%" is post hoc as to form. The 128-back prediction is the first clean test.
- **The zero-constant model fails** (s² about 1.5-2.5 times too high). The fillers' and targets' above-floor power F is
  required and is not derived.
- **The derived crowding constant (0.766) is 1.2-1.6 times below the fitted one.** It agrees in order of magnitude only.
- **11.215's re-read reading** that "past 24 back the copies are the part still growing" and "+12 slots per doubling"
  (DESIGN 23429-23443): most of that slot growth is filler homes from the vocabulary filling. Target families grew
  about +1.25 per target over 16→32 and not at all over 32→64. The slot forecast for 64 back (64 and 76) **missed**
  (53.5-54.5 and 66.2-66.4).
- **ReadingBudget's `as_built_cost` (≥ 3× writes 32→64)** was already corrected in the record (DESIGN 20190-20198) for
  the K family. I confirm its premise fails on the stage-2 arm too (share ratio 0.81-0.87). **`kernel_depth_cost`** is
  listed in the atlas (line 172) as a depth cost of the organism; its premise (D distinct items struck once) does not hold
  in V16, and the measured cost is about ×1.0-1.1 per doubling from 32 to 64 back.
- Not found:
  - a mechanism for ε's fall from 16 to 32 back;
  - a mechanism for κ's rise at 64 back;
  - why the fresh seeds are lower.
- One harmless slip in my scratch: `fillerseq.py` prints at import, so `wear128.out` begins with its table.

---

## 7. Files (all under /Users/parzival/workspace/foundation-runs/workers_2026-11-11/law_mechanism_first/)

| script | reads | output |
|---|---|---|
| `cells.py` | `d1215/links/ladder_rev.json`, `c64_rev.json` | cell means of s², x_read, κ, u, J_min, σ_m, slots (printed in this session; the table in 2.3) |
| `bands.py` | saved `ck{P}_reading`, `pres` in `d1215/runs_ks`, `d1215/runs64_ks` | `bands.out`: per-band shares, distinct fillers, filler homes |
| `ctxhome.py` | same | `ctxhome.out`: the context home's coordinate power by band; coordinates above floor |
| `designated.py` | `judge_1214.links` (imported read-only) on the same runs | `designated.out`, `designated.json` |
| `handoff.py`, `handoff2.py` | the band tables above | `handoff.out`, `handoff2.out`: the model, fitted on 16-32, against 64 |
| `ladder_ext.py` | none (closed form) | `ladder_ext.out`: 6 bands against 10 |
| `predict128.py` | none (arithmetic on cell means) | `predict128.out` |
| `fillerseq.py` | none (re-creates the V16 filler RNG) | `fillerseq.out` |
| `wear128.py` | `wear_forecast.py` (imported unchanged), `d1225/forecast_check.json` | `wear128.out` |

Lean read: DepthLaw, ReadingBudget, MemoryBudget, KeyWear, FamilyLottery, CopiesSplit, CoLitCopies, HomeDilution,
SoftAnswerBound, FamilySpread, RaceLead, ThermalReading, PhaseBellSeparation and AdaptationHorizon (headers and the
cited statements), in /Users/parzival/workspace/foundation-lean-integrate2/Foundation/Rung0_Substrate.

DESIGN entries read: 11.213, 11.214 (the law, the Lean, the as-built full judge, the 11.215 amendment), the soft ladder's
judge and Fable's re-read, 11.216, 11.217, 11.222, 11.223, 11.229-11.234, 11.237 and 11.242. Also DESIGN_LAW.md
sections 0-1.

I worked alone. No one has reviewed these scripts or this reading.
