# One threshold rule for the three terms that grow with R (prototype, 2026-10-30, night)

REPORT.md found three terms of the physics that grow with the number of memories R: chance key matches above the fixed
match floors, the quiet registers' summed push on the senses (E), and the quiet bells' share of the onset reading. The
question: does ONE principle fix all three? Rectify each term at a threshold that scales with the noise and with the
number N of things that can cross it by chance, so that the expected number of chance crossings stays bounded as N
grows. Everything here is in the prototype (`thresholds.py`, small hooks in `event.py`, off by default); no organism
file was changed.

**Headline.**
- **Yes, in the prototype, at R = 64, 4,096 and 125,000 (measured).** With all three options on, the synthetic organism
  with 125,000 memories runs at the R = 64 operating point: 7.8 race candidates (as built 13,606), feedforward total 0.22
  (as built 32.8), senses 1.84 in recall (as built 6.0, on the AMP_MAX rail; R = 64: 1.84-1.86), one register powered in
  recall (as built 11,165 on average), the quiet bells' share of the onset reading 0.3% (as built 99.6%). The memory won
  16/16; sibling memories told apart only by their context: right sibling 24/24 (as built 3/8, a coin flip).
- **Each option fixes only its own term; all three are needed (measured at 125,000).** Floors alone leave the senses on
  the rail (6.0, 1,032 registers powered); the gate alone leaves 13,638 candidates and a feedforward total of 33; floors
  and gate without the reading threshold leave the context decision at chance (right sibling 14/24).
- **The rule is the (1 - c/N) quantile of the null, not mu + sigma sqrt(2 ln N) (derived, checked by sampling).** Both
  nulls are amplitudes of complex Gaussian sums, whose tails are wider than their own spread (a register's chance match:
  tail scale 0.063 against an sd of 0.041). With the Gaussian formula the chance crossings grow (above the match floor:
  0.34, 2.6, 10.3 at R = 64, 125,000, 10 million; quiet fast bells above the reading floor: 0.8 among 384, about 8
  among 750,000).
  The exact quantile holds them at c. Today's 0.2 feedforward floor is itself the (1 - 1.47/R) quantile at R = 64: it
  was a universal threshold for today's size.
- **At R = 64, (a) and (b) leave the trained organism's behaviour unchanged; (c) does not quite (measured, dense, same
  noise).** (a) universal floor (0.208) and (b) changed no winner and no action in 120 presentations; (b) lowers the
  recall's senses by 1.5% and moves the learning rule's measurement by 1.7% (median; noise alone moves it by 132%).
  (c) moves three gains in the trained d369 organism and flips the context-dependent target's winner in 4 of 80
  evaluations. On d371's mature organisms it keeps the right slot lifted as often (within 0.01), but wrong slots are
  fully lifted more often at depths 4-6 (up to +19 points), because the soft threshold shrinks the reading's length to
  0.52-0.67 and every row's match inflates against the fixed bars.

## The rule, and the two nulls (derived; checked)

- **Key match.** A register with birth keys (complex normal rows) matched against ANY fixed sensory pattern: each unit's
  |k.p|^2/(|k|^2|p|^2) ~ Beta(1, W - 1), so P(unit match > m) = (1 - m^2)^(W - 1); the register's match is the mean of
  its 2 units (`MatchNull`, exact by integration). W = 64: mean 0.1110, sd 0.0407. Against 2 million sampled registers:
  P(> 0.2) 0.0230 exact, 0.0229 sampled; P(> 0.3) 3.98e-5 and 4.25e-5. The same law holds against the live senses
  (sampled 0.0229) and for unit-modulus keys learned for other cues (0.0230). In the trained d369 organism the 48 unused
  registers match its cues at mean 0.108, sd 0.040; 2.2 per cue lie above 0.18 (null 2.7) and 0.7 above 0.2 (null 1.1).
- **Bell reading.** A quiet bell is an OU process with variance TEMP per part, so |z| is Rayleigh. Its deviation
  |z| - amp_mean has the Rayleigh sd sqrt((4 - pi)/2 TEMP) = 0.1465 for a fast bell, and less for slower bells, whose
  slow averages follow them. The model (`quiet_bells`, closed form, onsets 1,700 steps apart) matches d371's quiet bells
  to about 1%:

| rate per presentation | 1 | 1/3 | 1/9 | 1/27 | 1/81 | 1/243 |
|---|---:|---:|---:|---:|---:|---:|
| context_read | 0.125 | 0.0561 | 0.0208 | 0.00719 | 0.00243 | 0.00081 |
| sd of the deviation, model | 0.1465 | 0.1449 | 0.1413 | 0.1320 | 0.1124 | 0.0825 |
| read noise sigma_read, model | 0.0183 | 0.0081 | 0.0029 | 0.00095 | 0.00027 | 0.00007 |
| sigma_read, d371's quiet bells (7 of 8 traces; 36-45 slots each) | 0.0182-0.0185 | 0.0081-0.0082 | 0.0029-0.0030 | 0.00093-0.00099 | 0.00026-0.00032 | 0.00007-0.00010 |

  The eighth trace (d4_105) reads 0.030 on its fast bells: its "rest" slots are not all quiet (REPORT's 31% trace).
- **Why not the Gaussian formula.** The fast bell's exact (1 - 1/N) quantile is 3.35 sd at N = 384, 4.31 at 4,096, 4.88
  at 24,576 and 5.21 at 98,304, against sqrt(2 ln N) = 3.45, 4.08, 4.50 and 4.79. For the match, the tail scale is
  0.061-0.065 (about 1/sqrt(4(W - 1)) = 0.063, the noise per component), against the match's sd of 0.041.
- **(b)'s threshold needs no scaling.** In recall the winner's lateral inhibition (about 73 per time unit) holds a quiet
  register's thermal power near 0.003. The chance that it crosses LIT = 0.553 is about 1e-173 (derived), so the lit
  threshold is a universal threshold for any reachable R. Measured: with the gate and the scaled floors, no register but
  the winner was lit at the end of any recall, at any R. At most one other register was powered (above a quarter of
  LIT): the winner's sibling with the same key, in the context runs. With the gate alone at 125,000 (floors as built,
  feedforward total 33), up to 24 registers were powered, none lit.

## (a) Scale-aware match floors

The floors are the (1 - c/R) quantiles of the null. "Anchored": c is set from today's floors at R = 64 (c = 3.59 for
the candidates' 0.18, c = 1.47 for the feedforward 0.2), so the R = 64 organism is unchanged by construction.
"Universal": c = 1 for both floors.

Derived from the exact law ("above" = expected chance registers above the feedforward floor; "total" = their
feedforward inhibition, gain x sum of excess):

| R | as built: above / total | anchored floors (cand / ff) | anchored: above / total | universal floor | universal: above / total | Gaussian floor | Gaussian: above / total |
|---:|---:|---|---:|---:|---:|---:|---:|
| 64 | 1.47 / 0.017 | 0.180 / 0.200 | 1.47 / 0.017 | 0.208 | 1.00 / 0.011 | 0.228 | 0.34 / 0.003 |
| 4,096 | 94 / 1.06 | 0.258 / 0.271 | 1.47 / 0.012 | 0.276 | 1.00 / 0.008 | 0.277 | 0.95 / 0.008 |
| 125,000 | 2,870 / 32.4 | 0.304 / 0.315 | 1.47 / 0.010 | 0.319 | 1.00 / 0.007 | 0.308 | 2.60 / 0.018 |
| 1,000,000 (projected) | 22,963 / 259 | 0.328 / 0.338 | 1.47 / 0.009 | 0.342 | 1.00 / 0.006 | 0.325 | 4.96 / 0.032 |
| 10,000,000 (projected) | 229,629 / 2,594 | 0.353 / 0.362 | 1.47 / 0.008 | 0.365 | 1.00 / 0.006 | 0.342 | 10.3 / 0.063 |

Measured: REPORT's synthetic organism (64 memories with answers), event-driven, 8 cues x 2 seeds, after one settling
presentation (as built at 125,000: 4 presentations; it simulates about 13,600 registers):

| R | floors | race candidates (by floor) | race feedforward total | registers above ff floor | memory's own excess | winner | action |
|---:|---|---:|---:|---:|---:|---:|---:|
| 64 | as built = anchored | 15.0 | 0.371 | 6.6 | 0.442 | 16/16 | 16/16 |
| 64 | universal (0.208) | 8.1 | 0.338 | 4.8 | 0.444 | 16/16 | 16/16 |
| 4,096 | as built | 459 | 1.42 | 102 | 0.455 | 16/16 | 14/16 |
| 4,096 | anchored | 8.9 | 0.240 | 3.2 | 0.374 | 16/16 | 15/16 |
| 4,096 | universal | 3.5 | 0.231 | 1.8 | 0.372 | 16/16 | 15/16 |
| 125,000 | as built | 13,606 | 32.8 | 2,896 | 0.458 | 4/4 | 2/4 |
| 125,000 | anchored | 8.7 | 0.225 | 2.8 | 0.346 | 16/16 | 16/16 |
| 125,000 | universal | 2.8 | 0.211 | 2.1 | 0.333 | 16/16 | 16/16 |

- The term is fixed. The race's candidates and its feedforward total stop growing with R, and the chance part of the
  total falls to about 0.01.
- The price is the rising floor. As the floor rises (0.2 to 0.315 at 125,000), the matching memory's own excess shrinks
  from 0.44 to 0.33, so the race at 125,000 runs with less feedforward inhibition (0.22) than today's (0.37).
- The measured as-built candidates (10.9% of R) are about twice the derived chance count (7,005 at 125,000): the race
  opens on the larger of two matches, the live senses' and the cue's.
- Floors alone do not fix term 2: the senses stay at 2.96 (R = 4,096) and 6.0 (125,000).

## (b) Lit-gated feedback

Each register's push on the senses passes a rectifier on its power: s_m = clip((A_m - LIT)/LIT, 0, 1). The step
variant, 1[A_m > LIT], gave bit-identical results in every R = 64 measure. The gate acts inside the organism's own
step loop, per step. The quiet registers then push nothing (E = 0 exactly), and the event-driven presentation needs no
mean field for them. Measured, same organisms and presentations as (a):

| R | variant | recall senses | E (diag) | quiet push felt by the senses | registers powered in recall, mean (max) | action |
|---:|---|---:|---:|---:|---:|---:|
| 64 | as built | 1.864 | 0.12 | 0.11 | 1 (1) | 16/16 |
| 64 | no mean field | 1.851 | 0 | 0.05 | 1 (1) | 16/16 |
| 64 | gate | 1.839 | 0 | 0 | 1 (1) | 16/16 |
| 4,096 | as built | 2.984 | 8.92 | 6.32 | 1 (1) | 14/16 |
| 4,096 | no mean field (anchored floors) | 1.853 | 0 | 0.06 | 1 (1) | 16/16 |
| 4,096 | gate | 1.837 | 0 | 0 | 1 (1) | 16/16 |
| 4,096 | gate + anchored floors | 1.840 | 0 | 0 | 1 (1) | 16/16 |
| 4,096, dense | as built | 2.994 | - | 6.39 | 1 (1) | 7/8 |
| 4,096, dense | gate | 1.837 | - | 0 | 1 (1) | 7/8 |
| 4,096, dense | gate + anchored floors | 1.839 | - | 0 | 1 (1) | 7/8 |
| 125,000 | as built | 6.000 (rail) | 461 | 255 | 11,165 (28,546) | 2/4 |
| 125,000 | anchored floors | 6.000 (rail) | 272 | 204 | 1,032 (7,799) | 16/16 |
| 125,000 | no mean field (anchored floors) | 1.858 | 0 | 0.09 | 1 (1) | 16/16 |
| 125,000 | gate (floors as built) | 1.645 | 0 | 0 | 15 (24) | 4/4 |
| 125,000 | gate + anchored floors | 1.842 | 0 | 0 | 1 (1) | 16/16 |

- **The term is fixed.** The senses stay at the R = 64 level at every R. Dense runs at 4,096 (every register
  simulated, no mean field) agree with the event-driven ones (2.994 against 2.984 as built; 1.837 against 1.837 gated).
- **"No mean field" differs from the gate.** It drops the quiet registers' push, but the simulated unlit candidates
  still push (0.05-0.09); the gate removes that push too.
- **The gate alone at 125,000 has lower senses (1.645)**, because the as-built feedforward total of 33 weakens the
  winner.
- **Wrong actions belong to weak synthetic answers.** Every wrong action in these runs falls on a synthetic memory whose
  two units' random answer phases nearly cancel: answer coherence 0.04-0.26, against 0.43-0.98 for the others. The
  dense failure at 4,096 is one cue (cue 2) failing in all three variants, as built included. The louder senses may make
  such weak answers fail more often (event-driven at 4,096: 4 wrong of 48 with the quiet push on, 0 of 64 with it gated
  or dropped), but the numbers are small. Trained organisms align their answers by learning.

## (c) Thresholded onset reading

Each bell's reading is soft-thresholded at k sigma_read(rate) before the normalization, with k = sqrt(2 ln Q).
sigma_read comes from the quiet-bell model, so the floor is thermal and needs no learning.

**d371's trained organisms, R = 64 (measured on the traces).** The traces reproduce the organism's own row matches to
5e-15. "Right lifted" and "wrong lifted" use post_ties.py's definitions: a target's slot with the right (or a wrong)
action is fully lifted (match >= 0.3). "Hard-exact" is a hard threshold at the exact per-rate (1 - 1/Q) quantile.

| trace | targets right | quiet share: built / soft / hard-exact | right lifted: built / soft / hard-exact | wrong lifted: built / soft / hard-exact | lifted set changed: soft / hard-exact | reading's length vs built: soft / hard-exact |
|---|---:|---|---|---|---|---|
| depth 2, 105 | 0.99 | 0.075 / 0.0001 / 0.0035 | 1.00 / 1.00 / 1.00 | 0.02 / 0.01 / 0.02 | 0.01 / 0.01 | 0.63 / 0.92 |
| depth 2, 106 | 0.99 | 0.068 / 0.0001 / 0.0025 | 1.00 / 1.00 / 1.00 | 0.01 / 0.02 / 0.02 | 0.01 / 0.02 | 0.64 / 0.92 |
| depth 4, 105 | 0.98 | 0.312 / 0.256 / 0.262 | 1.00 / 1.00 / 1.00 | 0.03 / 0.10 / 0.10 | 0.10 / 0.08 | 0.52 / 0.86 |
| depth 4, 106 | 0.77 | 0.109 / 0.0002 / 0.0056 | 0.87 / 0.88 / 0.88 | 0.34 / 0.42 / 0.44 | 0.33 / 0.28 | 0.60 / 0.88 |
| depth 6, 105 | 0.57 | 0.080 / 0.0002 / 0.0036 | 0.75 / 0.74 / 0.73 | 0.50 / 0.69 / 0.54 | 0.35 / 0.23 | 0.66 / 0.92 |
| depth 6, 106 | 0.43 | 0.095 / 0.0002 / 0.0050 | 0.50 / 0.50 / 0.50 | 0.64 / 0.68 / 0.64 | 0.14 / 0.12 | 0.64 / 0.91 |
| depth 8, 105 | 0.28 | 0.075 / 0.0001 / 0.0031 | 0.13 / 0.12 / 0.13 | 0.28 / 0.27 / 0.33 | 0.12 / 0.10 | 0.65 / 0.93 |
| depth 8, 106 | 0.24 | 0.061 / 0.0001 / 0.0025 | 0.13 / 0.14 / 0.13 | 0.32 / 0.39 / 0.34 | 0.13 / 0.09 | 0.67 / 0.93 |

The soft threshold keeps 0.3-0.8 of the roughly 250 quiet bells per onset (3.8 on d4_105) and zeroes the rest. It
also zeroes 37-102 of the 114-168 bells of slots in use whose deviation is within their noise, and it shrinks every
surviving bell. That shrinkage, not the removed quiet power (6-11%; 31% on d4_105), is what moves the matches at
R = 64 (mean |change| 0.10-0.19 on the answering slots).

**Extended to large R (emulated).** Each trace's real readings and rows, plus (R - 64) quiet slots of 6 bells drawn
from the quiet-bell model. The rows have no weight on the added bells, which is optimistic for as built. Each cell is
"right slot fully lifted / quiet share of the reading":

| trace | R | as built | soft, k = sqrt(2 ln Q) | hard, exact quantile | soft, k fixed at 2 |
|---|---:|---|---|---|---|
| depth 2, 105 | 1,024 | 1.00 / 0.64 | 1.00 / 0.000 | 1.00 / 0.008 | 1.00 / 0.05 |
| | 4,096 | 0.82 / 0.88 | 1.00 / 0.001 | 1.00 / 0.010 | 1.00 / 0.19 |
| | 16,384 | 0.00 / 0.97 | 1.00 / 0.001 | 1.00 / 0.012 | 1.00 / 0.48 |
| | 125,000 | 0.00 / 1.00 | 1.00 / 0.002 | 1.00 / 0.015 | 0.93 / 0.87 |
| depth 4, 106 | 4,096 | 0.35 / 0.92 | 0.88 / 0.001 | 0.88 / 0.017 | 0.88 / 0.28 |
| | 125,000 | 0.00 / 1.00 | 0.88 / 0.004 | 0.87 / 0.027 | 0.43 / 0.92 |
| depth 6, 105 | 4,096 | 0.51 / 0.90 | 0.74 / 0.001 | 0.73 / 0.012 | 0.73 / 0.21 |
| | 125,000 | 0.00 / 1.00 | 0.73 / 0.002 | 0.73 / 0.018 | 0.47 / 0.89 |

On every trace the as-built context decision is gone by R = 16,384 (right slot lifted 0.00-0.01), while each threshold
that grows with N keeps its own R = 64 value. A threshold that does not grow (k = 2) fails like as built, only later.
The deciding context's share of the reading (depth 2) goes 0.33, 0.044, 0.002 as built at R = 64, 4,096, 125,000, and
0.49, 0.51, 0.53 thresholded.

**Synthetic sibling memories, event-driven (measured).** These are 4 pairs of memories with the same key and different
answers. Sibling x is right when context slot x was struck in the presentation before. Its row points at that slot's
bells, and every bell starts in the quiet bells' stationary state. 24 trials per cell (8 at 125,000 with floors as
built):

| R | variant | right sibling won | deciding share: built / thresholded | quiet share: built / thresholded | right sibling's match: built / thresholded | its gain: built / thresholded |
|---:|---|---:|---|---|---|---|
| 64 | as built | 22/24 | 0.32 / 0.43 | 0.082 / 0.0000 | 1.67 / 1.91 | 1.40 / 1.40 |
| 64 | (c) | 24/24 | | | | |
| 64 | (a)+(b)+(c) | 24/24 | | | | |
| 4,096 | as built | 23/24 | 0.040 / 0.47 | 0.89 / 0.0005 | 0.59 / 1.97 | 1.40 / 1.40 |
| 4,096 | (a)+(b)+(c) | 23/24 | | | | |
| 16,384 | as built | 24/24 | 0.012 / 0.43 | 0.97 / 0.0013 | 0.32 / 1.87 | 1.33 / 1.40 |
| 16,384 | (a)+(b)+(c) | 23/24 | | | | |
| 125,000 | as built | 3/8 | 0.0012 / 0.74 | 0.997 / 0.006 | 0.10 / 2.51 | 0.85 / 1.40 |
| 125,000 | (c), floors as built | 8/8 | | | | |
| 125,000 | (a)+(b) | 14/24 | | | | |
| 125,000 | (a)+(b)+(c) | 24/24 | | | | |

The deciding, quiet, match and gain columns are the onset readings measured in each row's group. The match of the right
sibling falls below the bar at 125,000 as built (0.10 < 0.15), both siblings sit at the neutral gain 0.85, and the race
is a coin flip. The synthetic rows (length 3, on one slot's bells) hold out to 16,384; d371's trained rows do not
(above). With (a)+(b)+(c) at 125,000, 18 of 24 actions were right: 5 of the 6 misses are the memory with answer
coherence 0.04 (above), which also misses with the reading as built.

## At R = 64: how much each option changes the trained organism

The trained d369 organism the prototype already uses (48 pairs, 16 slots in use). Dense presentations (every register
simulated) of agree()'s 10 cues, each option against as built WITH THE SAME NOISE: 80 evaluations and 40 learning
presentations per option. The noise floor is as built against as built with other noise. "Learning signal" is the
learning rule's measurement on the winner's answer couplings (mouth x conj(units), nudged + minus nudged -), with its
relative change.

| option | same winner | same action | right on context cues | recall senses | quiet push | race ff total | median max abs(du) | learning signal change, median / max | gains moved |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| noise floor (other noise) | 0.875 | 0.79 | 0.92 / 0.92 | 1.876 / 1.877 | 0.123 | 0.382 / 0.392 | 2.1 | 132% / 158% | 0 |
| (a) anchored | identical by construction | | | | | | | | |
| (a) universal, floor 0.208 | 1.00 | 1.00 | 0.92 / 0.92 | 1.876 / 1.876 | 0.123 | 0.382 / 0.368 | 6e-4 | 0.02% / 0.6% | 0 |
| (b) gate (ramp or step: identical) | 1.00 | 1.00 | 0.92 / 0.92 | 1.876 / 1.849 | 0.123 / 0 | unchanged | 0.48 | 1.7% / 38% | 0 |
| (c) thresholded reading | 0.95 | 0.95 | 0.92 / 0.92 | 1.876 / 1.877 | unchanged | unchanged | 0.015 | 0.3% / 25% | 3 of 14 |
| (a) universal + (b) + (c) | 0.95 | 0.95 | 0.92 / 0.92 | 1.876 / 1.849 | 0 | 0.382 / 0.368 | 0.48 | 1.8% / 34% | 3 of 14 |

- **(c) in this young organism.** Its quiet bells read +0.11 above their slow averages (96 onsets so far; the
  thresholded reading keeps 2 of 288 quiet bells). The three moved gains are all in the drop zone (0.60 to 0.67, 0.70 to
  0.75, 0.60 to 0.61). All 4 changed winners (5 with learning) are cue 9, a target answered by three siblings in turn.
  Noise alone changes that cue's winner in most presentations.
- **Learning presentations.** Same winner 1.00 / 1.00 / 0.975 and same action 1.00 for (a), (b), (c). 3 of the 40
  learning signals moved by more than 10% under (b).
- **Reading the table.** At R = 64, (a) and (b) are perturbations far below the noise, (b) a systematic 1.5% on the
  senses. (c) is not neutral at today's size. In mature, deep-history organisms (d371) it adds ties among the target's
  slots. A hard threshold at the exact quantile changes less: d371 lifted sets change in 1-28% of trials against 1-35%
  for the soft threshold.

## Decisions that remain for Michael

1. **Floors: anchored or universal.** Anchored leaves today's organism unchanged; universal (c = 1) moves the
   feedforward floor to 0.208 at R = 64, with no measured effect. Either way the floors rise as sqrt(ln R) (0.315 at
   125,000, 0.362 at 10 million) and eat into every legitimate match. Keep FEEDFORWARD_GAIN, or let it grow so the
   matching register's own term stays where it is today? With W = 64 the chance floor stays well below a memory's
   match with its noisy cue (0.56-0.75 in these organisms) up to 10 million memories; partial or noisier cues and
   similar memories narrow that margin first.
2. **The gate.** Choose among:
   - the feedback half only (as tested): it breaks the couplings' Hermitian symmetry for registers below the lit
     threshold, as the lit-only inhibition already is not a gradient term;
   - both halves: Hermitian, but quiet registers would then not hear the cue, which changes the candidates and the
     feedforward measurement;
   - a gate frozen during the learning windows, as the inhibition field is.

   The shape (ramp or step) made no difference at R = 64. The learning rule's measurement moved 1.7% (median).
3. **The reading.** The choices:
   - soft or hard threshold. Soft gives the smallest quiet share at scale, but shrinks every bell and changes R = 64.
     Hard at the exact quantile stays closer to as built, with a quiet share of 1.5-3% at 125,000.
   - k = sqrt(2 ln Q) or the exact per-rate quantile;
   - whether gain_bar and gain_ramp are recalibrated, or the rows relearn under the thresholded reading. Their tags
     would then be thresholded too, so the rows would stop learning quiet-bell noise; this was not tested.
4. **N grows as the organism grows.** The floors and k move as R grows: the anchored feedforward floor goes from 0.200
   at R = 64 to 0.239 at 512. Whether the thresholds follow R continuously (old memories feel a slowly rising floor) or
   step by design is a decision.
5. **Integration.** With (b), the event-driven presentation no longer needs the quiet registers' mean field (the
   Gram-matrix machinery of event.py): their push is exactly zero, so the active set is exact up to missed winners.

## Measured, derived, emulated, synthetic, projected

- **Measured:** every simulation above (the d369 organism at R = 64, the synthetic organisms at 64-125,000, the quiet
  bells' closed form), and the d371 traces' readings and row matches at R = 64. One CPU thread throughout, on a machine
  running 8 experiment workers; the GPU was not used. Timings are incidental (as built at 125,000: 6.9 s per evaluation
  presentation, every option on: 0.34 s, CPU).
- **Derived:** the exact law of the chance key match and everything in the first floors table; the bell read noise's
  Rayleigh value; (b)'s 1e-173.
- **Emulated:** the d371 extension (real readings and rows at R = 64, modelled quiet slots added; rows without weight on
  them).
- **Synthetic:** every organism except d369's and d371's.
- **Projected:** R = 1 million and 10 million in the floors table (from the law, not simulated).

## Not checked

- **Learning at scale with any option.** No writes, filing, row tags or equilibrium-propagation updates beyond R = 64;
  no event-driven learning presentations at large R.
- **Trained organisms at large R.** Every large-R organism is synthetic, including its answers. The weak-answer misses
  above come from the synthetic answers, not from learning.
- **Dense runs at 125,000 with the gate.** The fused GPU kernels have no gate; the gate was checked dense at 4,096 only.
- **The gate's effect on the learning rule's energy argument.** Only measured at R = 64.
- **Rows learned under the thresholded reading.** Every row tested was written under the as-built reading.
- **The options in the organism's own active-set path** (dynamics._run_sparse's mean field, organism._gain_onset), and
  with strike depression, claim bells, row_center or other options. All are off in d369.
- **Long runs.** No run of many presentations at large R.

`results/physics.jsonl` (REPORT's) no longer reproduces bit for bit with today's code, from event.py as it was before
these hooks or after: its event rows differ from the first gap window, and its dense rows agree to 6 decimals. The
original and hooked event.py agree bit for bit (10 of 10 rows), so the difference predates this work.

## Files and reruns

- `thresholds.py` (`MatchNull`, `floors`, `GatedFeedback`, `quiet_bells`, `read_floor_for`, `ProbePresenter`; the
  subcommands below).
- **Hooks in `event.py`, off by default.**
  - `run(..., stepper=None)` and `Presenter(..., stepper=None)`;
  - `onset_gains(eo, read_floor=None)` and `Presenter(..., read_floor=None)`.

  An all-ones gate and a zero read floor reproduce as built exactly (0.0 difference, dense, learning and event-driven).
- **Results.**
  - `results/thresholds_null.json`
  - `results/thresholds_bank.json`
  - `results/thresholds_d369.json`
  - `results/thresholds_d371.json`
  - `results/thresholds_scale.jsonl`
  - `results/thresholds_context.jsonl`
- **Reruns**, from `experiments/` (one thread, ORGANISM_SPARSE=reduced): `python3 -m lm_core.organism.scale.thresholds`
  followed by one of:
  - `null`, `bank`, `d371` (each with an OUT file);
  - `build369 PICKLE`, then `d369 OUT PICKLE`;
  - `scale OUT --R 64,4096,125000` (`--mode dense`, `--variants`);
  - `context OUT --R 64,4096,16384,125000`;
  - `summary`.

  The longest single run (scale at 125,000) took about 10 minutes.
