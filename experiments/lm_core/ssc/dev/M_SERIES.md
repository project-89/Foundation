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

## G: free-energy (Gibbs) capital (`gibbs_capital.py`, `analyze_g.py`) — Law B in its simple form is REFUTED

**Method.** Conditional free energy of steering the mouth to outcome o, by thermodynamic integration along the nudge
(Hellmann–Feynman): ΔF(c, o) = ∫₀⁹⁶ ⟨U_o⟩_b db, with U_o = Σ_L (1 − cos(θ_L − code_o))/16.
- **SSC_F:** the label-free split-half gap on ΔF.
- **I_G(β):** the information of the channel p_G(o|c) ∝ exp(−β ΔF).

**Scope.** 9 arms × 6 bodies × seeds 101–102 (108 jobs). Training is identical to the M series: post I_beh matches in
all 102 jobs that have an M-series counterpart.

| Arm | ΔI_beh | ΔSSC_int | ΔSSC_F | ΔI_G(1) | ΔI_G(20 = the organism's β) |
|---|---|---|---|---|---|
| native | +0.83 | +10.1 | +10.1 | +1.74 | +0.60 |
| wrongmap | +0.78 | +10.3 | +10.2 | +1.75 | +0.60 |
| shuffled | −0.06 | +0.2 | +0.9 | +0.04 | −1.01 |
| hebb 0.001 | −0.01 | +4.3 | +13.2 | +0.62 | −0.51 |
| hebb 0.01 | −0.05 | +6.4 | +12.0 | +0.27 | −0.94 |
| rh 2 | −0.06 | +3.4 | +2.6 | +0.50 | −0.13 |
| wp 0.5 | +0.05 | +4.6 | +7.3 | +0.86 | −0.17 |
| wpnull 2 | +0.03 | +2.1 | +8.6 | +1.00 | −0.09 |

**False positives** (the metric rises by more than 25% of native's rise while ΔI_beh < 0.1), out of 78 jobs:

| Metric | False positives |
|---|---|
| SSC_int | 20 |
| SSC_F | **46** |
| I_G(1) | 35 |
| I_G(20) | **14** |

**Correlation with ΔI_beh** among non-EP jobs (Spearman ρ):

| Metric | ρ |
|---|---|
| SSC_int | −0.04 |
| SSC_F | −0.04 |
| I_G(20) | +0.22 |

**Reading:**
- Adding entropy, i.e. free instead of clamped energy, makes the label-free gap WORSE. Hebbian learning yields
  ΔSSC_F above native's.
- I_G at the organism's own temperature is the only point statistic whose arm means separate learners (+0.60) from
  every non-learner (≤ 0). Per job it is noisy, with 14/78 false positives.

## K: is behaviour kinetic? (`kinetic_probe.py`) — NO

**Method.** After identical training (seed 101, 6 bodies), I_beh was measured with free settles of 1×, 4× and 16× the
query length.

| Arm | 1× / 4× / 16× I_beh | 1× / 4× / 16× accuracy |
|---|---|---|
| native | 0.91 / 1.14 / 1.24 | 0.75 / 0.80 / 0.83 |
| non-EP | all flat, or tracking frozen (0.08 / 0.11 / 0.12) | — |

- Longer settles do NOT unlock behaviour in the non-EP organisms. Their landscape structure is not latent,
  slow-to-reach capability.
- Side finding: EP capability is partly SETTLE-LIMITED. +0.33 bits and +0.08 accuracy come from longer settles alone,
  a lead for the W1 organism.

## Conclusion (M + G + K)

**Every POINT-based readout is gameable by a learning rule.** This covers the landscape evaluated at the answer
codes: clamped energy, pinned free energy, and the point-density Gibbs channel.
- Behaviour is the free state's MASS over whole decode regions.
- Non-EP rules here reshape the landscape at the code points while the free mass sits in cue-independent attractors.
  RewardHebb's collapse onto one answer is the clearest case.
- EP is the exception because it learns from the free settles themselves.

**The learner-independent invariant** is the stationary cue → decode-region channel information. It is a function of
the couplings, but no local or point readout is known to compute it. Estimating it means sampling the free dynamics
(behaviour) or doing exact region integration.

**Law B, restated:**
- Capital that tracks capability must be a functional of the free-state distribution over decision regions.
- Point-landscape capitals (C = I_φ·ρ readouts, SSC, ΔF) track capability only for learners whose updates are driven
  by that same free distribution.
- This dovetails with the Lean finding that the canon ascent law dC/dt ≥ 0 is circular as proved.

## L3: the meter result as a theorem (`Foundation/Rung0_Substrate/LinearResponseCapital.lean`, kernel-checked)

Canon conventions apply: u is the coherence (negative energy), F = −(1/β) log Σ e^{βu}, and the nudge is u − λL.

**`linearResponse_eq_behaviour`:**
- d/dλ F(u − λL) at λ = 0 equals ⟨L⟩_free for EVERY coupling state u.
- The infinitesimal-nudge readout IS behaviour, whatever rule produced the couplings. It is a corollary of
  `gibbsFree_hasDerivAt`.
- With `finiteTempEP` (EP is exact descent on ⟨L⟩_free), EP is exactly the rule that climbs it.
- The SSC/SSC_int/SSC_F readouts measured here are FINITE-nudge, answer-point readouts. Large nudges pin the mouth at
  the codes.

**`point_capital_gameable`:** an explicit 3-state organism:
- the states are correct answer, wrong answer, and an off-code attractor that decodes wrong;
- the point gap u(correct) − u(wrong) RISES from 1 to 2;
- the free expected loss ALSO rises, from 2/(e+2) < ½ to (1 + e³)/(e² + 1 + e³) > ½.

This is the M/G/K false-positive mechanism (RewardHebb's collapse) in its minimal form.

**Axioms:** propext, Classical.choice, Quot.sound. No sorry.

**Status:** dev file, not imported or registered.

## L3 check: linear-response readouts on the v0.3 organisms (`lr_capital.py`) — the theorem's prescription HOLDS

At zero nudge, the free (cue-clamped) settle gives each outcome's readout. The label-free split-half interaction gap is
taken on it, with the same arms and training as G (108 jobs).

| Arm | ΔI_beh | ΔLR_int (absolute-phase loss U) | ΔLRdec_int (DECODER's phase-invariant score) | ΔSSC_F |
|---|---|---|---|---|
| native | +0.83 | +0.73 | **+0.54** | +10.1 |
| wrongmap | +0.78 | +0.72 | **+0.55** | +10.2 |
| shuffled | −0.06 | +0.03 | +0.04 | +0.9 |
| frozen | 0 | 0 | 0 | 0 |
| hebb 0.001 | −0.01 | +0.31 | +0.09 | +13.2 |
| hebb 0.01 | −0.05 | +0.20 | +0.00 | +12.0 |
| wp 0.5 | +0.05 | +0.09 | +0.03 | +7.3 |
| wpnull 2 | +0.03 | +0.09 | +0.02 | +8.6 |
| rh 2 | −0.06 | +0.20 | +0.02 | +2.6 |

**False positives**, out of 78:

| Readout | False positives |
|---|---|
| LRdec_int | **2** |
| SSC_int | 20 |
| LR_int | 23 |
| SSC_F | 46 |

**ρ(ΔI_beh, ·) over all jobs:** LRdec_int 0.64, LR_int 0.45.

**Reading.** `linearResponse_eq_behaviour` says the zero-nudge readout equals the expected value of the NUDGED loss. It
equals behaviour only when that loss IS the behavioural loss.
- With the absolute-phase loss U, non-EP learners can move the mouth's absolute phase cue-dependently without changing
  any decoded answer: 23 false positives.
- With the decoder's own global-phase-invariant score, the false positives all but vanish (2/78).

**Result:** a label-free capital that tracks capability for every learner tried is the linear response of the
BEHAVIOURAL loss. It is not any answer-point energy, free energy, or phase-sensitive surrogate.

**Caveat.** This readout is computed from free settles, so it is a soft behavioural readout, not a local coupling
statistic. That is consistent with the theorem: the capability invariant lives in the free distribution.
