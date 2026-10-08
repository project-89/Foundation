# Meter dev series M (2026-10-07): a label-free capital readout

**Status:** development only, NOT registered.
- Dev seeds: 101–103. Bodies: all 6 v0.3 bodies, with the registered v0.3 config.
- Code: `m_series.py`, `analyze_m.py`. Data: `m_series.json`, `m_series.log`.

**Question.** The SSC Decisions (2d860ac3, 00c74a0c) narrowed SSC to a world-rule-supervised readout of EP-trained
associations:
- P2-1: the readout is supervised and EP-specific;
- the wrong-map test is near-forced by the zero-sum identity over the cyclic rule shifts.

Is there a coupling-level signal that needs no labels and survives a null that is not a relabeling?

## Instrument (unchanged settles; new statistic)

The energy table E[c, o, rep] is computed exactly as ssc.py does it:
- clean cue;
- the output nudged toward each outcome at 16× clamp;
- common random numbers [seed, 61].

**SSC_int** is computed from that table in three steps:
1. Double-centre the rep-mean table over cues and outcomes. This removes every cue-only and outcome-only energy term.
2. Split-half cross-validation over reps. Each cue's preferred outcome is the argmin on one half; the gap (mean of the
   other three minus the preferred) is measured on the other half.
3. Average over 16 random splits.

Its properties:
- No labels.
- Zero in expectation without cue × outcome interaction.
- Invariant to any consistent relabeling of outcomes.

**Behaviour, label-free:** I_beh = mutual information (bits) between cue and the organism's answer on the held-out
evaluation.

## Results (18 jobs per arm; post − pre)

| Arm | Δacc | ΔI_beh | ΔSSC_true | ΔSSC_int | ΔSSC_int > 1 | ΔSSC_int / mass (×1000) |
|---|---|---|---|---|---|---|
| native EP | +0.51 | **+0.82** | +12.5 | **+11.3** | 18/18 | **+125** |
| wrongmap EP | −0.17 | **+0.77** | −5.0 | **+11.3** | 18/18 | **+123** |
| shuffled EP (non-relabeling null) | −0.07 | −0.07 | −1.0 | +0.2 | 2/18 | +12 |
| frozen | 0 | 0 | 0 | 0 | 0/18 | 0 |
| hebb 0.001 | +0.12 | −0.03 | +6.0 | +5.5 | 11/18 | +51 |
| hebb 0.003 | +0.08 | −0.10 | +0.2 | +0.5 | 5/18 | −1.5 |
| hebb 0.01 | +0.05 | −0.06 | +1.5 | −3.0 (sd 24.5) | 6/18 | −5.0 |
| wp 0.5 / σ 0.05 (reward-only) | −0.01 | +0.03 | +0.2 | +4.7 | 16/18 | +1.9 |
| wp 2 / σ 0.05 | −0.01 | −0.02 | +0.3 | +1.4 | 8/18 | −2.9 |
| wpnull 2 / σ 0.05 (random-walk null) | 0.00 | +0.01 | +0.5 | +2.3 | 11/18 | −2.3 |

Notes on the table:
- Coupling mass grows by about +14 under EP, and by +470 to +6,400 under Hebbian and weight-perturbation learning.
- Rank correlation of ΔSSC_int with ΔI_beh:
  - EP family: 0.79;
  - all jobs: 0.58;
  - non-EP plus frozen: 0.28.
- Dose (each job's 7 checkpoints, SSC_int vs I_beh): median ρ 0.88 for native and 0.93 for wrongmap.

## Reading

1. **SSC_int removes the relabeling objection.**
   - The consistent wrong mapping now scores exactly like native: +11.3, 18/18, at the same behavioural information.
   - Supervised SSC calls it −5.0.
   - The non-relabeling null (shuffled EP) changes the couplings (mass −5.9) but builds no interaction structure
     (+0.2, 2/18).
   - Within EP-style learning, SSC_int is a label-free, dose-tracking capital readout.
2. **Raw SSC_int can be inflated without behaviour.**
   - Reward-only weight perturbation raises it in 16/18 jobs with no behavioural gain.
   - The random-walk null raises it in 11/18.
   - Large Hebbian coupling growth moves it erratically.
3. **Normalizing by coupling mass separates learning from inflation** (post hoc, dev).
   - Every non-learning arm lands in [−5, +12].
   - Native and wrongmap land at +125 and +123.
   - hebb 0.001 at +51 is the exception. It comes from the flat bodies, where that learner gains a little behaviour
     (flat-herm ΔI_beh +0.18, ΔSSC_int +20.6), so it is consistent rather than a false positive.
   - The normalization was chosen after seeing the data. A registration must freeze it beforehand.
4. **Non-EP generality is still UNTESTED.** No non-EP rule tried here learns this task behaviourally: the best is
   ΔI_beh ≈ +0.03 against +0.82 for EP. The open test needs a non-EP learner that actually learns.

## M4: a three-factor (reward-modulated Hebbian) learner. Mass normalization FAILS.

**Learner:** `RewardHebb`. It makes one free settle per presentation:
- no outcome clamp, no nudge, no energy contrast;
- reward = the decoder's own score for the consequence code minus its mean score for the other codes;
- baseline = the mean reward over the 8 parallel samples of the same presentation, so no cue identity is used.

**Sweep:** η_rh ∈ {0.5, 2, 8}, seed 101, 6 bodies (`m_rh_dev.json`, `m_rh_dev.log`).

| Arm (seed 101) | ΔI_beh | ΔSSC_int | Δmass | ΔSSC_int / mass ×1000 (min/max) |
|---|---|---|---|---|
| native EP | +0.83 | +9.0 | +13 | +102 (+29 / +197) |
| wrongmap EP | +0.76 | +9.4 | +13 | +105 (+32 / +204) |
| shuffled EP | −0.04 | +0.2 | −5 | +11 (−2 / +36) |
| wpnull | +0.06 | +0.9 | +3,161 | −2 (−9 / +5) |
| rh 0.5 | −0.07 | +3.1 | −61 | **+75 (+43 / +97)** |
| rh 2 | −0.05 | +3.4 | −55 | **+71 (+45 / +126)** |
| rh 8 | −0.06 | +5.0 | −35 | **+72 (+54 / +93)** |

**What happened:**
- The three-factor learner does not learn. It mode-collapses (accuracy ≈ 0.33, I_beh → 0: the same answer for every
  cue).
- It shrinks the couplings, yet builds cue × outcome interaction in the CLAMPED energy table.
- Its normalized SSC_int lies inside native EP's range. So mass normalization does not separate learning from
  non-learning: the post-hoc refinement of reading 3 is refuted on its first new learner.

## Conclusion of the M series (dev)

**Energy-table readouts are EP-coupled, not learner-independent.** This covers SSC, SSC_int and their mass
normalizations.
- The table probes CLAMPED configurations (outcome nudged at 16× clamp) that the organism never visits freely.
- EP learns precisely by contrasting such nudged states with free ones, so under EP clamped-energy structure and free
  behaviour move together. That is why SSC_int works within the EP family:
  - relabeling-invariant;
  - passes the shuffled null;
  - dose ρ 0.88–0.93.
- Under the other rules tried here (clamped Hebbian, reward-only perturbation, three-factor Hebbian), clamped-energy
  interaction appears WITHOUT behavioural information, in either direction of mass change.

**This strengthens P2-1** rather than lifting it:
- SSC and SSC_int are readouts of EP-trained association.
- Within EP, SSC_int is a better (label-free, relabeling-invariant) version of SSC.

**Implication for the capital program.** A learner-independent capital has to be defined over the organism's FREE
dynamics, i.e. its own attractor structure under each cue, not over clamped energy tables. The simplest such quantity
is the cue → free-settle-outcome information (I_beh here), which is behavioural by construction. Whether any
coupling-level quantity predicts it across learning rules is open. None of the five non-EP learners tried here even
learns this task, so that test still lacks a learner.

## Next (dev)

- **Do not register SSC_int_norm as a learner-independent meter.** M4 refutes it.
- If an SSC_int Work is wanted, its claim must be "label-free EP-association readout", with the M1–M3 arms on fresh
  seeds.
- **A free-dynamics capital:** attractor/basin structure per cue from free settles, read at the coupling level. Its
  validation still needs a non-EP learner that learns on v0.3, which none of the five tried does.
