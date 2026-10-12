# Derivation map: from hand-set numbers to derived ones (W1 nursery organism)

**Goal (Michael, 2026-10-09).** "A zero-free-parameter system as much as possible; always connect everything."

**Canon baseline.** The program imports exactly ONE number, K_BKT = 2/π (`Critical.lean`, CANON_LOCK A9). From it the
canon already derives:
- the operating noise: the edge law, D_high = πK/2 (`BandEdge.lean`);
- settle constants: clamped-Hessian decay rates, a parameter-free match to 0.4–2.5% (EP_BOUNDS).

Its honesty record:
- "zero free parameters" was once claimed and refuted down to "5 calibrated labels" (`certs/noise_band`);
- this map follows the same rule: a number is DERIVED only when a stated principle or theorem produces it and a
  measurement checks it.

**The spine that connects everything** is the Bessel ratio R₀(κ) = I₁(κ)/I₀(κ) (`Bessel.lean`, `ChannelCapacity.lean`).
It appears in:
- the edge law (R₀(K/D) = τ*);
- channel capacity, C(β) = −log I₀ + βR₀;
- the L1 addressing law (self match f R₀², other ~ Rayleigh(1/2d));
- sensory thermal fidelity (concentration κa/T);
- the reciprocity tradeoff (capture law, fidelity floor 1 − 2(B/κ)²).

## Given by the world (not organism parameters)

| Quantity | Value |
|---|---|
| Sites | d = 16 |
| Cue noise | κ_world = 4 |
| Mask fraction | 1/3 (f = 11/16 observed) |
| Actions | 4 Z₄ Fourier codes |
| Presentations per cue | 96 |
| Seeds | — |

## Organism parameters and their routes

**Status labels:**
- **D**: derived and checked;
- **P**: derivation proposed in this map, to test;
- **T**: needs theory first;
- **C**: genuine design choice (a declared body plan, not a fit);
- **G**: numerical guard, which must never bind.

| Parameter | Value | Role | Route (canon hook) | Status |
|---|---|---|---|---|
| amp_max | 6.0 | numerical guard | must NEVER bind. The implanted organs C4–C6 DID hit it (\|w_P\| 5.97), so those runs left the physics. | G — violated (fix) |
| T (temperature) | 0.05 | thermal noise | Edge law: operating point at the BKT edge, D = πK_eff/2 for the effective coupling K_eff (`BandEdge.lean`). Needs the W1 body's K_eff (amplitude-weighted coupling). | T |
| clamp κ | 6 (W1) / 96 (v0.9) | sensory phase stiffness | **Corruption-matching principle (example below):** back-action corruption ≤ the world's own attenuation, giving κ* ≈ 2.8 B_typ. Inputs: R₀(κ_world) from L1 and the reciprocity fidelity floor. | P (example) |
| t_cap | 0.5 | organ drive cap | Reciprocity (C) optimum g* ∝ κ, plus the noise edge (C5). Needs the (a, κ, T) certificate. | T |
| mu_io, g = −1 | 1, −1 | P/L amplitude law | Stuart-Landau fixed point a*(μ, g, drive). It sets amplitude, which D13 shows interacts with stiffness. Derive a from (μ, drive). | P |
| mu_h, g_h, s6_h, lam | −0.2, 1, 1, 1 | hidden register bistability / inhibition | Subcritical bistability window (Landau); inhibition λ from winner-take-all stability | T |
| query_steps, ep_burn_in, samples | 800, 600, 64 | settle lengths | EP_BOUNDS clamped-Hessian decay μτ: steps ≥ ln(1/ε)/(μ·dt) (canon-matched to 0.4–2.5%) | P |
| dt | 0.01 | integrator | Numerical: stability of the stiffest mode. A stiffer clamp shortens the stable dt. | G-like |
| nu (EP nudge) | 1.0 | EP β | EP_BOUNDS: bias ∝ β², variance ∝ 1/β, so an optimal β from the Hessian spectrum | P |
| eta, eta_T, kappa_T, rho | 0.05, 0.004, 0.04, 0.5 | learning rates / shrinkage | EP step-size stability (Hessian); kappa_T as a CLR-type renormalization (canon CLR fixed point R₀(K*) = 2K*/r) | T |
| theta_new, theta_protect | 0.50, 0.70 | address / reconsolidation thresholds | L1 channel law gives optimal thresholds for LITERAL keys from R₀(κ_world), d, f, K. The organism's PHYSICAL keys are less selective (A4), so it needs a physical-key model. | P (literal) / T (physical) |
| commit_streak | 6 | presentations before commit | L1: the prototype separates after n* presentations (A6: 8–16 at d = 16). n* follows from S(n) vs the other-cue p95. | P |
| n_arch, s_replay, held | 128, 288, 128 | archive / replay budget | Organ capacity (degree-3 phasor memory over 120 pair features; canon S3 gives the pairwise α_c ≈ 0.038) and replay throughput (D9: archive ×4 helps) | T |
| tau_conf | 0.85 | organ confidence gate | R₀ of the organ's decode score under its noise; an L1-type law for the organ | T |
| modules / registers | 16 | fast-store capacity | `CyclicLRUThrash`: hits ≤ R per cycle. A design choice given the task load. | C |
| n_hidden | 32 | body size | design choice (2 units per register) | C |
| quench | 4.0 | register silencing | must exceed hidden mu bistability; derivable from the Landau window | P |
| DAY_PER_CUE | 16 | sleep cadence | replay throughput versus interference (D9) | T |

**Tally:**

| Status | Count |
|---|---|
| D (derived) | 0 of about 35 |
| P (proposed) | about 9 |
| T (theory needed) | about 9 |
| C (design choice) | about 3 |
| G (guards) | 2 |

The honest starting point is that today almost every number is hand-set or dev-tuned.

## Worked example: the clamp from the corruption-matching principle (P)

**Principle (a design principle, stated; not a theorem).** The organism should not corrupt its own input more than the
world already does. Every pair feature the organ reads is attenuated by the world to f² R₀(κ_world)² (L1, checked
against A2/A6). Back-action multiplies it by at most the fidelity floor 1 − 2(B/κ)² (`ReciprocalBackAction`,
`pair_fidelity_of_clamp`).

**Requirement.** The back-action loss must be ≤ the world's loss on the same feature:

  2 (B/κ)² ≤ 1 − R₀(κ_world)²  ⇒  κ* = B · √(2 / (1 − R₀(κ_world)²))

For κ_world = 4 (R₀ = 0.8635) this gives **κ* ≈ 2.8 B**, where B is the typical tangential back-action force on an
observed sensory site at the operating point.

**Inputs.** Only world quantities, the canon R₀ and B, which is MEASURED from the organ's own state. Nothing is fit to
accuracy.

**Prediction to check.** κ* from the measured B of trained organisms should fall between W1's 6 (fails) and ×16 = 96
(works). D11b said ×4 = 24 was not enough for G2.

**Caveat to fix first.** The implant runs hit the amp_max guard, so B must be measured in trained, unclipped
organisms (D10 / D13).

## Order of work

1. **Guards first.** Check whether TRAINED organisms (D10 full ×16, D13) ever hit amp_max = 6. If they do, the
   "physics" includes a numerical clip, and amp_max must be raised or derived before anything else is trusted.
2. **Corruption-matching clamp (above).** Measure B in trained organisms, compute κ*, and compare with the observed
   G2-vs-clamp curve.
3. **Settle lengths from EP_BOUNDS** (canon-matched method): derive query_steps and burn-in from the clamped-Hessian
   spectrum of the W1 body.
4. **The two-parameter certificate (a, κ) with the thermal term in Lean.** Signal ∝ a², torque ∝ a, so the fidelity
   penalty ∝ (a/κ)². It should PREDICT D13's interaction: amplitude alone hurts; amplitude with stiffness helps.
5. **L1-derived commit_streak and thresholds** (literal-key version), then the physical-key model.
6. **Edge-law temperature** for the W1 body.

Each derived number replaces a hand-set one only after a dev check. A registered run must then show the derived organism
is at least as good as the tuned one.

## Worked example, result: the corruption-matching clamp FAILS its check (`artifacts/dev/derive_clamp_kappa.log`)

Tangential back-action force on observed sensory units, measured in TRAINED G2 organisms (48 per cue, seeds 101–102):

| Clamp | B rms / p90 | Predicted κ* (p90) | Clamp used | Phase deviation |
|---|---|---|---|---|
| ×1 | 0.85–1.0 / 1.5–1.7 | 4.1–4.9 | 6 | 0.19–0.22 rad |
| ×16 | ≈ 3.0 / ≈ 5.0 | 13.9–14.3 | 96 | 0.03 rad |

**The principle predicts W1's clamp of 6 is already sufficient.** Yet stiffening it roughly doubles G2 (D10, D13), so
the principle is REFUTED as the governing criterion.

**Reading.** Back-action damage is not noise of equal magnitude. By the exact capture law (B), it is SYSTEMATIC: it drags
each input toward the reader's own current state, a self-confirming bias that corrupts the learning contrast.

**Revised hypothesis (step 2b, `derive_capture_collapse.py`).** The governing variable is the capture fraction
c = B / (κ_t + B):
- B: the measured back-action force;
- κ_t: the tangential clamp stiffness.

**Test.** G2 across six bodies (×1, ×4, ×16, ×32, phase-only, amplitude-only), which vary stiffness and amplitude
independently, should collapse onto one monotone curve in c, with no fitted parameter.

## Step 2b result: capture-fraction collapse REFUTED (`derive_capture_collapse.py`, `artifacts/dev/derive_capture_collapse.log`)

G2 trained at 48 per cue, dev seeds 101–103, measured in the same run:

| Body | c = B/(κ_t + B) | B | κ_t | \|w_P\| | Phase deviation | G2 organ |
|---|---|---|---|---|---|---|
| ×1 | 0.131 | 0.90 | 6 | 2.29 | 0.194 | 0.257 |
| ×4 | 0.056 | 1.43 | 24 | 3.16 | 0.063 | 0.275 |
| ×16 | 0.031 | 3.04 | 96 | 4.79 | 0.029 | **0.627** |
| ×32 | 0.023 | 4.48 | 192 | **5.93** | 0.020 | 0.375 |
| phase16 | 0.009 | 0.82 | 96 | 2.23 | 0.017 | 0.375 |
| amp16 | 0.000 | **0.00** (T ≡ 0) | 6 | 4.66 | 0.118 | 0.134 |

Spearman(c, G2) over all 18 points is **+0.17**, against the pre-stated collapse criterion of ≤ −0.8. **REFUTED.**

**Three separate mechanisms, none of them capture alone:**
1. **In the amp16 body the organ NEVER LEARNS** (T stays exactly 0 on every seed). Its low G2 is a consolidation block,
   not back-action. This corrects D13's reading of "amplitude alone hurts" as a back-action effect. Diagnose it: are
   sleeps rejected by the cold commit, or is the EP triple-moment contrast null at low phase stiffness?
2. **Given stiff phases, amplitude still helps.** phase16 has the least capture but loses to ×16.
3. **×32 runs at \|w_P\| 5.93, at the amp_max = 6 guard.** D11's "×32 overshoots" may be a clip artifact. Raise the
   guard and retest before reading anything into ×32.

**Next model.** A derivation must handle three regimes:
- (i) consolidation occurs at all;
- (ii) signal ∝ a²;
- (iii) capture/fidelity.

The two-parameter certificate (a, κ) addresses (ii) and (iii). Regime (i) needs the learning rule's own condition. Two
candidate links:
- the EP contrast requires the nudge to move the state;
- the cold commit requires slow accuracy not to drop.

## Diagnostics after step 2b

**amp16 consolidation block** (`artifacts/dev/diag_amp16_sleep.log`; G2, seed 101, 48 per cue):

| Body | Sleeps accepted | Slow-accuracy deltas | \|T\| max |
|---|---|---|---|
| ×1 | 2 of 3 | +0.42, +0.07, −0.02 | 0.087 |
| ×16 | 3 of 3 | +0.26, 0.00, +0.02 | 0.159 |
| **amp16** | **0 of 3** | **−0.28, −0.63, −0.41** | 0 |
| phase16 | 2 of 3 | +0.47, +0.03, −0.05 | 0.096 |

- In the amp16 body every replay sleep makes the organ WORSE. The cold commit therefore rejects all of them, and T
  stays 0.
- The registers learn normally (training success 0.46).
- So EP replay of the organ is mis-aimed in a body that has high amplitude and a soft phase.

**Hypothesis (step 3, `derive_ep_alignment.py`).**
- Canon FiniteTempEP: EP is exact for any energy at infinitesimal nudge, at equilibrium.
- EP_BOUNDS: a finite nudge β adds bias ∝ β², set by the softest nudged Hessian mode.
- W1's ν = 1 may sit in the biased regime when the phases are soft.

**Test.** Measure the alignment of the EP estimate at ν = 1 and ν = 0.1 with finite-difference true gradients of the
free nudge loss, at fixed T, in each body. If ν → 0 restores alignment in amp16, the required stiffness is derivable
from the nudged Hessian spectrum (the canon method).

**x32 guard artifact** (`diag_x32_guard.py`; amp_max raised from 6 to 30):

| Clamp | G2 organ, guard 30 | G2 organ, guard 6 | \|w_P\| natural mean (max) |
|---|---|---|---|
| ×16 | 0.627 | 0.627 (unchanged; the guard never binds) | — |
| ×32 | 0.428 | 0.375 | 5.93 (6.14) |

×32's drop is mostly PHYSICAL, with a small clip artifact (+0.05). Over-stiffening genuinely costs something: there is a
real interior optimum.

## Step 3 result: finite-nudge EP bias REFUTED (`derive_ep_alignment.py`)

Alignment of the EP estimate with the finite-difference true gradient of the free nudge loss. T is fixed (x1-learned,
G2), with the same replay batch and K = 24 directions:

| Body | ν = 1 | ν = 0.1 |
|---|---|---|
| ×1 | 0.84 | 0.84 |
| ×16 | 1.00 | 1.00 |
| amp16 | **0.94** | 0.94 |
| phase16 | 0.61 | 0.61 |

**EP is not biased here.** Alignment does not depend on ν, and in amp16 EP follows its own objective well. So the
amp16 consolidation block is not an EP-estimation problem.

**Revised hypothesis (step 4, `derive_frame_nudge.py`): OBJECTIVE MISMATCH.**
- EP's nudge loss uses ABSOLUTE-phase targets, while the mouth decodes up to global phase.
- This is the same lesson as `LinearResponseCapital` (the meter tracks behaviour only with the decoder's loss), applied
  to LEARNING.
- When the clamp does not pin the global frame, descending the absolute-phase loss can lower that loss while hurting
  decoded accuracy.

**Test.** Rotate every nudge target into the output's current global frame (`body_modes.frame_nudge`). This makes the
nudge loss the decoder's phase-invariant loss.

**Prediction:**
- amp16's consolidation unblocks;
- part of the clamp's value is frame-pinning.

## Step 4 result: frame-aligned nudge — mechanism partly confirmed, OUTCOME refuted (`derive_frame_nudge.py`)

G2, 48 per cue, seeds 101–103; absolute-phase vs frame-aligned EP nudge:

| Body | G2 organ (abs → frame) | Train organ | Sleeps accepted | \|T\| max |
|---|---|---|---|---|
| ×1 | 0.257 → 0.255 | 0.81 → 0.81 | 2.3 → 2.7 / 3 | 0.11 → 0.11 |
| ×16 | **0.627 → 0.433** | 0.92 → 0.86 | 3 → 3 | 0.15 → 0.13 |
| amp16 | 0.134 → 0.137 | 0.42 → 0.34 | **0 → 1.7** / 3 | **0 → 0.05** |

- **amp16's consolidation unblocks**, as the objective-mismatch account predicted: sleeps are accepted and T > 0. But
  accuracy does not improve.
- **In the stiff body, the frame-aligned nudge HURTS G2 by 0.19.**

**Reading.** G2 is PHASE ADDITION (θ_out = θ_j + θ_k + arg T_ijk). Its answer is defined only relative to an ABSOLUTE
input frame. Rotating the nudge into the output's own frame discards the absolute phase the organ must learn (arg T).
So the clamp has at least two roles:
- (a) protection against capture (back-action);
- (b) the REFERENCE FRAME for phase-additive computation.

`organism_w1.py`'s docstring already relies on (b): "the EAR clamp on P fixes the frame whenever the organ is driven".

## Where the derivation stands (four principled hypotheses, all tested)

| Hypothesis | Outcome | What it taught |
|---|---|---|
| Corruption-matching | REFUTED | back-action is systematic capture, not noise |
| Capture-fraction collapse | REFUTED | three regimes |
| Finite-nudge EP bias | REFUTED | EP follows its objective |
| Objective mismatch | mechanism yes, outcome no | the clamp is also the frame |

Each refutation narrowed the model. Hopping between empirical hypotheses is now yielding less than theory would.

**Next (theory first).** An exactly solvable toy organ:
- 2 sensory oscillators, each clamped (stiffness κ, amplitude a) to cue phases;
- 1 output coupled by a triad T;
- thermal noise T.

Derive, in closed form like the capture law, the stationary output-phase distribution and therefore the
phase-addition accuracy as a function of (κ, a, |T|, temperature). This gives a parameter-free prediction of the
clamp/amplitude optimum and of the frame role, to test against the six-body data (×1 … ×32, phase16, amp16). Canon
hooks: R₀ (thermal phase concentration), the capture law, FiniteTempEP (the learning objective).

## The exactly solvable toy (theory first)

### T1 (EXACT; `toy_2p1.py`, `artifacts/dev/toy_2p1_T1.log`)

**Setup.** Two clamped sensory phases (A = κa), one output, and the triad (G = \|T\|a²b), at temperature τ.

**Result.** The Gibbs density factorizes into three INDEPENDENT von Mises variables, so the phase-addition fidelity is

  E[e^{iε}] = R₀(A/τ)² R₀(G/τ)

**Verification against Langevin simulation:**
- max \|sim − law\| = 0.008, which is sampling noise: the sign varies and the gap does not shrink with dt;
- 4-decimal agreement at the organism's operating points.

**At W1's parameters, single-pair thermal fidelity is 0.96–0.99 in EVERY body**, in an order unrelated to G2. Thermal
noise is not the limiter.

### T2 (EXACT; derivation)

Integrating the output phase out of the Gibbs density gives the inputs the effective potential

  V_eff(φ) = −A Σ_j cos δ_j − τ log I₀(b \|h(φ)\| / τ),  h(φ) = Σ_pairs T_p a² e^{i(φ_j + φ_k)}

The second term is a PATTERN-COMPLETION pull: inputs are attracted to configurations that drive the organ coherently,
i.e. toward stored patterns. This is capture in exact form. The clamp A resists it, and its strength scales as
a·b·\|T\| / κ.

### T3-ideal (`toy_t3_ideal_organ.py`): the body's own G2 CEILING

**The ideal organ.** The EXACT phase-addition organ, built from W1's codes (no learning, no fit):
T[i, jk] = s·e^{i(γ_i − α_j − α_k)} on each output quarter's 4 cross-half pairs. It decodes the G2 rule 16/16 on clean
cues.

**Implanted in fresh bodies, organ-only, noisy masked cues** (held-out at s = 0.1 / 0.2):

| Body | Ceiling | Trained G2 |
|---|---|---|
| ×1 | 0.70 / 0.72 | 0.26 |
| ×4 | 0.76 / 0.76 | 0.28 |
| ×16 | 0.76 / 0.76 | 0.63 |
| ×32 | 0.76 / 0.76 | 0.43 |
| phase16 | 0.72 / 0.75 | 0.375 |
| amp16 | 0.76 / 0.75 | 0.13 |

**EVERY body reads phase addition about equally well. The body limits LEARNING, not readout.** This retires the
readout-time hypotheses (corruption matching, readout capture).

The ceiling of about 0.76 is set by W1's channel: noise, masking, and 4 pairs per quarter. It should be derivable from
R₀(κ_world) and f, L1-style. That is a separate task.

### T4 (running; `toy_t4_rule_alignment.py`)

**Hypothesis.** During learning, the T2 pattern-completion pull lets a soft clamp drag inputs toward stored
configurations, so EP reinforces MEMORIZED train combinations instead of the rule. In ×1, train is 0.81 against
held-out 0.26.

**Measured.** The learned T's alignment ρ_T with the ideal rule tensor.

**Prediction.** ρ_T is high in stiff bodies and tracks G2.

### T4 result: the memorization hypothesis is REFUTED in its strong form (`toy_t4_rule_alignment.py`)

Learned organ vs the ideal rule tensor (G2, 48 per cue, seeds 101–103):

| Body | ρ_T | Rule-support mass | G2 test | G2 train |
|---|---|---|---|---|
| ×1 | 0.655 | 0.57 | 0.26 | 0.81 |
| ×4 | 0.676 | 0.59 | 0.28 | 0.89 |
| ×16 | 0.689 | 0.66 | 0.63 | 0.92 |
| ×32 | 0.658 | 0.60 | 0.43 | 0.87 |
| phase16 | 0.692 | 0.64 | 0.375 | 0.88 |
| amp16 | 0 (no T) | — | 0.13 | 0.42 |

- **Spearman(ρ_T, G2) = 0.59**, driven mostly by amp16's zero.
- **Every body that learns at all learns an about-equally rule-like organ** (ρ about 0.66–0.69, so ρ² ≈ 0.45 rule).

**Combined with T3** (the perfect organ reads equally everywhere): the body limits the READOUT of an IMPERFECT organ.
The T2 reading is that the off-rule part exerts a wrong pattern-completion pull on held-out inputs, which a stiff clamp
neutralizes.

**Decisive test (T5, `toy_t5_swap.py`).** Train in body X, read in body Y, for three bodies.

**Prediction.** The READ body sets accuracy, whichever body trained the organ.

### T5 result: train/read swap (`toy_t5_swap.py`)

G2 held-out, organ-only read in a FRESH body with the learned T implanted (seeds 101–103):

| Trained in \ read in | ×1 | phase16 | ×16 |
|---|---|---|---|
| ×1 | 0.435 | 0.486 | 0.525 |
| phase16 | 0.542 | 0.586 | 0.602 |
| ×16 | 0.567 | 0.646 | 0.685 |

**BOTH bodies matter, roughly additively:**
- the READ body: ×1 → ×16 adds +0.09 to +0.12 in every row;
- the TRAINING body: ×1 → ×16 adds +0.13 to +0.16 in every column.

The prediction that the read body alone sets accuracy is only PARTLY confirmed.

**New finding: register leakage.** The same learned T reads BETTER in a fresh body than in the organism that trained it:

| Body | Fresh body | Trained organism (T4) |
|---|---|---|
| ×1 | 0.435 | 0.26 |
| phase16 | 0.586 | 0.375 |
| ×16 | 0.685 | 0.63 |

**The body plan.**
- There are no direct P–L couplings.
- P–P and L–L couplings are not written by register learning.
- The only learned couplings reaching the read go through the hidden register units (P–H, L–H, H–H), which are
  subcritical and bistable.

So the register network LEAKS into the organ's read despite the quench, most in soft bodies.

**T6 (`toy_t6_register_leak.py`).** Read the trained organism's organ with the default quench 4, quench 16, and the
hidden layer disconnected.

### T6 result: REGISTER LEAKAGE CONFIRMED (`toy_t6_register_leak.py`)

Organ read of TRAINED organisms (G2, 48 per cue, seeds 101–103):

| Body | Default quench 4 | Quench 16 | Hidden DISCONNECTED | Fresh body (T5) | Hidden \|w\| at quench 4 |
|---|---|---|---|---|---|
| ×1 | 0.257 | 0.338 | **0.438** | 0.435 | 0.33 |
| phase16 | 0.375 | 0.454 | **0.590** | 0.586 | 0.29 |
| ×16 | 0.627 | 0.639 | **0.697** | 0.685 | 0.37 |

**The leak.**
- The quenched register units still run at \|w\| of about 0.3 during the "organ-only" read. They are subcritical and
  bistable, driven by their learned P–H couplings.
- They depress the organ's answer.
- Disconnecting the hidden layer at read recovers the fresh-body accuracy exactly.
- A stronger quench helps only partly.

**Fix (PARAMETER-FREE).** GATE the register couplings out during the organ read: disconnection, not a tuned quench.
The gain is:
- +0.07 G2 at ×16;
- +0.18 at ×1;
- +0.22 at phase16 (dev, 48 per cue).

The v0.9 registered "organ-only read" leaked in this way.

**Derivation link.** The quench row of the map ("must exceed the Landau bistability threshold") is answered by
replacing the number with a gate. One hand-set number is retired.

**G2 decomposition (dev, 48 per cue).** Four factors:
- ceiling about 0.76 (the channel; T3);
- organ quality (the training body; T5 rows);
- readout body (T5 columns);
- register leak (T6).

Phase stiffness acts on the second and third. The gate removes the fourth.

## The strong trained baseline: what actually generalizes on G2 (`baselines_v091.py`, `tune_baselines_v091.py`, `artifacts/dev/check_*.log`)

G2 held-out, dev seeds 101–104, same 96-per-cue budget:

| Learner | Feedback | G2 held-out |
|---|---|---|
| MLP policy on the raw cue (dev-tuned) | reward | 0.07 (best config) |
| linear policy on 120 pair products → 4 actions (dev-tuned) | reward | 0.01 |
| same, IDEAL rule weights | — | 0.96 (features/eval correct) |
| linear softmax on pair products | SUPERVISED | 0.00–0.01 |
| … cross-half pairs only | supervised | 0.15–0.21 |
| site-resolved correlation (pairs → 16 output phasors, mouth decode) | supervised | 0.01–0.02 |
| site-resolved least squares (ridge) | supervised | 0.01–0.03 |
| **site-resolved correlation + row-relative SOFT THRESHOLD λ = 3 (the kappa_T form)** | supervised | **0.90–0.96** (ρ to the rule 0.82–0.90) |
| site-resolved ISTA lasso | supervised | **0.88–0.96** |
| **reward-only DIGITAL TWIN of the organ rule** (reward-gated correlation of the chosen action code × conj(pair products), soft threshold λ = 3 at each sleep) | reward | **0.94** (0.95, 0.89, 0.94, 0.97) |
| organism v0.9.1 (clamp ×16, gated organ read; D14) | reward | 0.68 (0.79, 0.51, 0.69, 0.72) |

**Findings:**
1. **The split is ADVERSARIAL for unregularized learners.** Every dense learner (MLP, linear, correlation, least squares,
   supervised or not) interpolates the 10 training combinations with a solution that is systematically WRONG on the 6
   held-out ones: below chance, like KV.
2. **What generalizes is SPARSITY over the SITE-RESOLVED FOURIER output code.**
   - The rule lives on 3% of the organ's entries (T3/T4).
   - An L1-type prior keeps the coherent rule entries and prunes the rest.
   - The organism's own sleep update applies exactly such a shrinkage (kappa_T soft threshold). That is why its learned
     organ concentrates 66% of its mass on the rule support (T4).
3. **The organism's G2 ability is therefore (designed output code) + (a PROGRAMMED L1 shrinkage step in its learner),
   not substrate physics.** A digital twin of that same principle, reward-only, gets 0.94, where the organism gets 0.68.
   The oscillator dynamics currently COST accuracy:
   - the in-body ceiling of the ideal organ is about 0.76 (T3);
   - the digital ideal is 0.96.
4. **What the substrate does natively** is compute the PAIR-PRODUCT feature map: phase addition through the triad. That
   is a native-computation claim, not an accuracy claim.

**Consequences:**
- **For v0.9.1.** A registration that includes the fair strong baseline (the digital twin) will, on dev evidence, show
  the organism LOSING on G2 accuracy (0.68 vs 0.94). The primary GEN_G2_BEATS_DIGITAL (vs KV/reservoir) would likely
  pass, but it is now known to be a weak claim: those baselines lack both the site code and sparsity.
- **For the derivation program, the sparsity threshold is a crux parameter.** It is hand-set (kappa_T = 0.04 per
  sleep), and its value is decisive (λ 2 vs 3 vs 5: 0.63 / 0.94 / collapse). Deriving it is a natural zero-parameter
  target:
  - coherent rule entries average to the channel attenuation (L1: f² R₀(κ_world)²);
  - incoherent entries average to about 1/√(number of training combinations);
  - so the optimal threshold sits between them, computable from the world alone.
- **The physics gap is the other target.** The ideal organ reads 0.76 in the body but 0.96 digitally. That 0.20 loss is
  the oscillator dynamics; T1's single-pair thermal fidelity is ≥ 0.96, so it is a multi-site settling effect.

## Correction + derivations (2026-10-10): the threshold is derived; the "physics gap" was a decoder mismatch

**CORRECTION to the previous section's "the dynamics cost accuracy (0.76 in-body vs 0.96 digital)".** The 0.958 was
the ideal organ read by an amplitude-weighted 4-action linear readout. Read by the MOUTH's decode instead (per-site
phases matched to the action codes, which is what the organism does), the same ideal organ scores 0.720 digitally from
the clean cue. The body reads it at 0.75–0.83, BETTER than its own digital mouth decode (`physics_gap_split.log`).
There is no readout loss from the oscillator physics. The T3 "ideal" organ (4 cross-half pairs per site) is simply
not the best organ for the mouth decode.

**The twin's organ, implanted in the body, reads at 0.88–0.97** (`implant_twin_organ.log`; max-scaled to 0.15, gated
read). With unobserved sensory units silenced, x1 reaches 0.951–0.972, at or above the twin's own digital 0.88–0.97.
**So the whole organism-vs-twin gap (0.68 vs 0.93) is LEARNING, not reading.**

**Masked sensory units are not silent.** Supercritical (mu_io = 1), they oscillate at |w| 1.5–2.6 with uncontrolled
phase. Silencing them (mu −16 on unobserved P sites) adds +0.03 to +0.11 to the ideal-organ read
(`physics_gap_masked.log`). This is a parameter-free body principle ("no input, no oscillation": input-gated gain),
recorded as a candidate; not yet adopted.

### D1: the sparsity threshold (`derive_sparsity_threshold.py`, `twin_fair.py`, `twin_fair2.py`)

**The consistency bound.** An organ entry is a rule entry iff its target-correlation phase agrees across every
distinct training stimulus. With Z4-valued phases, an entry that dissents on ≥1 of N buckets has resultant
≤ √((N−1)²+1)/N. Hence
- **ρ*(N) = (1 + √((N−1)²+1)/N)/2**, which is 0.953 at N = 10.
- With evidence weights: C = |Σ_b n_b u_b| / Σ_{b observed} n_b, using N_eff = (Σn)²/Σn² over the buckets that
  observed the entry. An unobserved entry ABSTAINS.

| Version (reward-only twin, G2 held-out, dev 101–104) | G2 | G1 |
|---|---|---|
| hand-set λ = 3 × row mean (pooled) | 0.938 | 1.000 |
| derived ρ* on the POOLED estimate | 0.443 | 0.578 (pooling is not cue-balanced: fails) |
| derived ρ*(N), true-cue buckets (privileged) | 0.931 | 1.000 |
| derived, FAIR online clusters (θ 0.42), missing = dissent | 0.766 (one seed 0.22) | 0.795 |
| derived, fair clusters, missing ABSTAINS | 0.832 | 0.998 |
| **derived, fair clusters, evidence-weighted + N_eff** | **0.932** | **1.000** |

**Zero fitted parameters**, and the weighted version matches the hand-tuned optimum.

### D2: the clustering threshold θ (`twin_theta_window.log`)

L1 law (d = 16, κ = 4, f = 2/3): other-cue match mean √(π/4d) = 0.222, p95 √(ln 20/d) = 0.433. The organism's 0.42 is
the 5% false-join convention. Young-prototype self-match S(1) = f R0(κ)² = 0.497.
- Fair-twin G2 is FLAT for θ ∈ [0.15, 0.42] (0.929–0.932).
- It breaks at θ = 0.50 ≈ S(1) (0.858; clusters inflate to 13–20).
- Cost asymmetry explains it: splitting a cue inflates N_eff and vetoes rule entries; merging same-action cues only
  blurs a bucket.

**Derived rule:** any θ < S(1) works. The parameter-free choice is the midpoint (√(π/4d) + f R0(κ)²)/2 = 0.36. θ is
not a critical parameter.

### D15–D15c: the derived organ rule inside the organism (`probe_d15*`, `learners_v091.py`)

| Organism (clamp ×16, gated organ read, dev 101–104) | G2 held-out | G1 | bandit A | A12 / A24 |
|---|---|---|---|---|
| v0.9 (EP + κ_T; D14) | 0.679 | 0.996 | 0.952 | 0.78 / 0.53 |
| D15: κ_T → consistency mask over REGISTER buckets | 0.543 | 0.578 | — | — |
| D15b cs_clu: mask over own action-split clusters at θ* (EP kept) | 0.833 | — | — | — |
| D15b heb: organ WRITTEN from the mask-gated Hebbian estimate | 0.863 | — | — | — |
| **D15c v0.9.1 heb, no cold commit** | **0.882** (0.90/0.90/0.95/0.77) | **0.993** | 0.22 (chance) | chance |

**Findings:**
- **Register buckets fail** (the organ empties: 0–3% nonzero, all-zero in 3/16 runs). Registers mix stimuli with
  different rewarded actions; a mixed bucket dissents on every entry.
- **The organism's own sleep clusters, split by rewarded action at the derived θ*, fix it.**
- **Writing the organ directly beats gating EP**, and is about 7× faster (no replay settles).
- **The cold commit is not needed.** It rejected most sleeps on small archive-accuracy dips, so a second hand-set
  gate is removed.
- **The organism (0.882) now sits 0.05 below the fair twin (0.931) on G2, and matches it on G1.**
- **The rule organ cannot memorize arbitrary maps** (bandit and ladder at chance), as the consistency principle
  predicts.
  - With only 16 registers, the register-assisted reads reach just 0.89 / 0.74 (bandit A/B) and 0.69 / 0.37
    (A12/A24).
  - v0.9's dense organ did that memorization: complementary learning systems.

### The full-suite strong comparator (`baselines_v091.TwinConsistency`, `dev_twin_cls.py`, `dev_twin_fam*.log`)

| Fair twin (reward-only, no cue identity, real harness) | G2 | G1 | bandit A/B/AafterB | A12/A24 |
|---|---|---|---|---|
| organ only | 0.931 | 1.000 | chance | chance |
| + episode lookup, θ_fam 0.70 (max over single episodes) | 0.790 | 0.939 | 0.85/0.85/0.86 | 0.86/0.84 |
| + prototype familiarity at the factor-blind midpoint 0.53 | 0.653 | 0.901 | 1.0/1.0/1.0 | 1.0/1.0 |
| **+ prototype familiarity at the ARCHIVE-DERIVED θ_fam** | **0.887** | **0.984** | **1.0/0.98/0.98** | **0.98/0.84** |

The archive-derived θ_fam is the midpoint of:
- the median member-to-own-prototype match; and
- the maximum match between prototypes of DIFFERENT rewarded actions.

That second quantity is how well two distinct stored stimuli can match, so familiarity means matching better than
any two distinct stored stimuli match each other. No parameter is involved. In factor worlds related combinations
share sites (including PAIR = 0 sites shared by all cues), so the ceiling rises automatically there; in bandit worlds
it stays low.

### D16/D16b: superposing the dense memorizer and the rule organ fails (`probe_d16*`)

| T = T_dense (EP, v0.9) + T_rule | G2 | G1 | bandit A/B/AafterB | A12/A24 |
|---|---|---|---|---|
| D16, equal max entry (S_T = 0.1) | 0.694 | 0.991 | 0.95/0.77/0.89 | 0.78/0.53 |
| D16b, equal L1 budget per output row | 0.585 | 0.991 | 0.92/0.77/0.88 | 0.78/0.53 |

- **Memorization is restored** (the rule mask is empty in bandit worlds, as predicted).
- **But generalization is lost.** The dense organ's ~120 entries per row swamp the rule's ~5.
- **Raising the rule's budget makes it WORSE.** EP sees the combined T and co-adapts T_dense against T_rule (entries
  that cancel the rule on training cues), and these misfire on novel cues.
- **Superposition is the wrong composition. Complementary systems must ARBITRATE**, as the fair twin does with
  familiarity → D17.

### D17/D17b: complementary systems by ARBITRATION (`probe_d17*`; the v0.9.1 candidate = D17b)

| Gated read, dev 101–104 | G2 | G1 | bandit A/B/AafterB | A12/A24 |
|---|---|---|---|---|
| v0.9 (D14) | 0.679 | 0.996 | 0.95/0.73/0.90 | 0.78/0.53 |
| D17 (familiar → T_dense, novel → T_rule) | 0.858 | 0.986 | 0.93/0.68/0.80 | 0.72/0.53 |
| **D17b (+ rule abstention)** | **0.858** | **0.986** | **0.946/0.733/0.903** | **0.780/0.533** |
| fair twin (twin-cls) | 0.887 | 0.984 | 1.0/0.98/0.98 | 0.98/0.84 |

- **Familiarity works as designed.** Held-out G2 combinations are judged familiar on only 0–3.5% of presentations,
  against 56% of trained G2 cues and 74–97% of trained bandit cues.
- **Rule abstention closes the residual memorization loss.** In lookup worlds the rule organ is empty, so the
  memorizer answers everything.
- **The result is a Pareto improvement over v0.9:** G2 +0.18, memorization unchanged.
- **The organism trails its digital twin by 0.03 on G2 and matches it on G1.**
- **It trails the twin on memorization** (A24 0.53 vs 0.84), because the twin's lookup is unconstrained.

## v0.9.1 registered result (Work lmw2-8839f3af; seeds 31–35) and the POST-HOC seed-34 diagnosis

**Registered outcome.**
- **PRIMARY PASSED:** GEN_G2_BEATS_TRAINED_DIGITAL 5/5 AND TWIN_PARITY_G2 (mean −0.083 ≥ −0.10).
- **Every secondary token passed;** R2/R4/R5/R6 fail.
- **Candidate G2:** 0.875 / 0.924 / 0.917 / **0.451** / 0.882 (mean 0.810).
  - twin-cls 0.893; twin-rule 0.946; no-rule 0.611; v0.9 0.561; MLP / KV / reservoir ≈ 0.00.

**POST-HOC (labelled; registered seeds used for diagnosis only)** (`posthoc_seed34*.py`, `posthoc_noise_ceiling.py`,
`artifacts/dev/posthoc_*`):
- **The rerun reproduces exactly**, so the run is deterministic.
- **Familiarity routing was fine on seed 34** (2.8% of held-out flagged familiar).
- **The rule organ itself failed:** 16 of 64 ideal entries kept, ρ to the ideal 0.28 (seed 32: 56/64, 0.72).
- **The archive was healthy:** all 10 training cues covered, pure clusters, each agreeing with the ideal (mean cos
  0.80–0.94).
- **The clusters were uniformly SMALL** (7–11 entries). A unanimous rule entry's cross-cluster resultant is lowered by
  within-cluster phase noise: median 0.923, against ρ\*(N_eff) ≈ 0.947. **Rule entries were vetoed by NOISE, not
  dissent.** This is exactly the scope limit stated in Lean `ConsistencyThreshold` ("nothing about noisy phases").
- **NOISE-CORRECTED threshold (parameter-free):** threshold = ρ\*(N_eff) × C_max, where C_max = Σ n_b r_b / Σ n_b.
  - r_b is cluster b's own phase reliability: the unbiased population resultant from its within-cluster resultant R_b,
    r_b = √((n_b R_b² − 1)/(n_b − 1)).
  - **Seed 34:** ideal coverage 16 → 64/64; rule-organ digital accuracy 0.576 → 0.944.
  - **Seed 32:** 0.882 → 0.875 (unchanged).
- **The v0.9.2 candidate, therefore:** validate on dev seeds, then a fresh registration. Formal: extend
  ConsistencyThreshold with a noisy-vote bound (unanimous resultant ≥ the weighted mean reliability).

## PHYSICAL CONSISTENCY (2026-10-10, Michael: "work on the physical consistency now")

**Goal.** v0.9.1's rule organ is computed by a DIGITAL pass over the literal archive (Review P2-5). Can the same
inductive bias be produced by LOCAL coupling dynamics driven by drives MEASURED IN THE BODY?

**Canon search (standing rule).** Foundation Lean, docs and experiments, plus the parent repo, were grepped for
synaptic tagging, coherence-gated plasticity, heterosynaptic, order-parameter consolidation and unanimity.
- **W1 dev README §5 already PROVED the anti-generalization** of unpruned Hebbian accumulation over a partial factor
  set ("residual = −held-out complement"). The strong-baseline finding re-derived it; cite it there.
  `kappa_T` = heterosynaptic depression, chosen as "a standard synaptic-competition principle".
- **Parent exp117 / 122_living_language** "coherence-gated plasticity" is eligibility × advantage with L2 decay
  (REINFORCE-like), not a consistency rule.
- **The canon coherence gate** (`ep_vehicle/coherence_gate.py`) is an EP-precondition certificate. It carries the
  canonical PLM threshold τ\* = R0(K_BKT) = 0.303 (noted, not used).
- **No canon mechanism computes cross-experience phase consistency.** This mechanism is NEW.

**Coherence-gated plasticity (CGP), the local rule.** Each sleep-time cluster b is replayed as one block. Each organ
coupling receives the block drive S_b (the sum of its per-replay drives) and keeps three integrators:
- Z = Σ_b w_b S_b/|S_b|: its PHASE locks to the drives (a phase oscillator entrained by replay);
- W = Σ_b w_b;
- V = Σ_b w_b r̄_b, where r̄_b is the reliability of the block-mean phase, computed from the block's own resultant.

Its strength is the rectified margin a = max(0, |Z|/W − ρ\*(N_eff)·V/W), with phase arg Z.
- **Averaged drift** = W·(C − ρ\*·C_max): exactly the noise-corrected consistency criterion, computed by each coupling
  from its own drive history, with no global pass over the archive.
- **The rectifier makes it a SOFT threshold** (lasso-like): marginal entries get small weight.

**Drives measured in the body:**
- x_e = (TM(nudge to) − TM(nudge away))/(2ν), the EP contrast of triple moments;
- organ off, registers quenched and disconnected;
- unobserved sensory units silenced ("no input, no oscillation"), so unobserved pairs ~abstain;
- the same seed for to/away, so target-independent junk cancels.

**Remaining digital steps (disclosed):** the block identity (the sleep-time clustering) and the familiarity
arbitration. D18 tests the organ itself.

### D18/D18b: the local rule works; body drives are clean; per-stimulus EVIDENCE is the bottleneck (`probe_d18*`)

Dev seeds 101–108, the v0.9.1 organism, rule organ built at the trained state from the SAME archive:

| G2 held-out (arbitrated) | mean | min | rule entries kept / spurious |
|---|---|---|---|
| registered digital organ | 0.873 | 0.778 | 42 / 36 |
| **local CGP rule, literal drives, exact threshold** | **0.865** | 0.708 | 48 / 38 |
| CGP, BODY drives, exact threshold | 0.528 | 0.326 | 12 / 12 |
| post-hoc noise-corrected threshold, literal (the seed-34 "fix") | 0.762 | **0.250** | 64 / 94 |
| noise-corrected, BODY, soft | 0.743 | 0.194 | 63 / 116 |

G1: every variant 0.96–1.00.

- **The local rule computes consistency.** It matches the digital pass (0.865 vs 0.873).
- **The post-hoc noise-ceiling fix FAILS dev.** It admits training-consistent spurious entries, and seeds 101/107
  collapse. The v0.9.2 candidate as drafted is withdrawn.
- **Body-measured drives are high quality (`d18b_body_drive_quality.log`):**
  - per-replay phase agreement with the literal drive is cos 0.94–0.95;
  - unobserved pairs come out ~500× weaker (0.009 vs 5.0): physical abstention works;
  - the residual offset is a constant 3–4° (constancy R 0.97–0.98).
- **The root cause is that rule-entry consistency is NOISE-LIMITED even with literal drives** (median 0.87–0.92, below
  ρ\* = 0.953). The archive keeps only ~8 pre-commit samples per cluster, and any added noise (body: −0.02–0.03;
  small clusters: seed 34) drops rule entries.
- **The fix is more evidence per stimulus, not a lower threshold.** → D19: online prototypes (every rewarded
  presentation) replayed through the body.

### D19: evidence-rich physical consistency (`probe_d19_prototype_replay.py`): ROBUST

Online prototypes (every rewarded presentation, 16 numbers per stimulus: what a register key physically is) are each
replayed through the body (K replays) and fed to the local coherence-gated rule at the EXACT threshold.

| G2 held-out, dev 101–108 | rule-only (min) | arbitrated (min) | rule entries kept / spurious | C on rule entries |
|---|---|---|---|---|
| registered archive organ (digital) | 0.869 (0.708) | 0.850 (0.708) | 42 / 36 | — |
| prototypes, literal | 0.927 (0.903) | 0.892 (0.875) | 64 / 48 | 0.992 |
| **prototypes through the BODY, K = 4, local soft rule** | **0.928 (0.903)** | **0.891 (0.875)** | **64 / 48** | 0.980 |
| … K = 16 | 0.926 (0.903) | 0.893 (0.875) | 64 / 48 | 0.988 |
| … K = 1 | 0.936 (0.882) | 0.905 (0.840) | 52 / 38 | 0.949 |

G1: all variants 0.996–0.998.

- **Every seed is at or above 0.875.** The seed-34 failure mode is gone at the EXACT ρ\*.
- **The organ values are now physical:** drives measured in the body, consistency computed by each coupling's local
  dynamics.
- **It matches the digital twins** (twin-rule 0.93–0.95; twin-cls 0.89).
- **Formal:** `Foundation/Rung0_Substrate/CoherenceGatedPlasticity.lean` (dev, not imported). A locked coupling's drift
  is |Z| − ρV, its sign is the consistency criterion, and noisy unanimous votes build a resultant ≥ Σ w cos ε.
- **Still learner-side:** the prototype table (the online circular mean) and the familiarity gate. The gate costs
  ~0.035 on G2, as it does for the twin.

### D20/D21: the whole organism, and the evidence-STARVATION failure mode (`probe_d20*`, `probe_d21*`, `posthoc_d20_seed107*`)

**D20** (sleep-time physical organ every sleep; dev G2/G1 101–108, bandit/ladder 101–104):
- G2 0.832: seven seeds 0.86–0.93, but **seed 107 at 0.41**.
- G1 0.997; bandit A/B/AafterB 0.965/0.731/0.859; A12/A24 0.797/0.512 (≈ v0.9.1).
- **Confound:** D20's sleep replays drew seeds from `org.rng`, so its training diverged from D19, where seed 107
  read 0.944. Fixed in D21 (own seed stream).

**Seed 107 diagnosis:**
- **The literal-prototype organ fails too (0.34),** so this is not body noise.
- **Wake learning starved some cues.** Online prototypes had members 94/91/85/72/20 for four cues, but 1–10 for five
  cues, and none for cue 12. The wake reward rate is only 0.35–0.51 on every seed (seed 107 train accuracy 0.746).
- **Count-weighted votes made N_eff ≈ 4.9,** and 156 coincidentally-consistent entries passed.
- **Reliability weights** (one stimulus, one vote, discounted by its circular-mean reliability; D21) do not rescue
  thin evidence (smoke 0.306): with few distinct stimuli voting, coincidental consistency cannot be excluded.

**Root cause: v0.9's wake behaviour never consults the rule organ,** so hard cues stay unrewarded and the generalizer
starves. The digital twin acts WITH its organ. → **D22: rule-guided wake.** The v0.9 slow-system proposal for
unfamiliar cues couples the rule organ when it holds drive. Smoke at 32/cue: seed 107 G2 0.833 (rule-only 0.910).

### D22: RULE-GUIDED WAKE closes the loop: the physical-consistency organism (`probe_d22_rule_guided_wake.py`)

| Dev (G2/G1 101–108; bandit/ladder 101–104) | v0.9.1 D17b | D20 | **D22** |
|---|---|---|---|
| G2 held-out arbitrated (min) | 0.858 | 0.832 (0.41) | **0.904 (0.854)** |
| G2 rule-only | — | 0.856 | **0.929** |
| G1 | 0.986 | 0.997 | **0.997** |
| bandit A/B/AafterB | 0.946/0.733/0.903 | 0.965/0.731/0.859 | **0.972/0.712/0.899** |
| A12/A24 | 0.780/0.533 | 0.797/0.512 | **0.775/0.533** |

- **Seed 107 goes from 0.41 to 0.917.** The rule organ proposed on 83% of G2/G1 wake episodes (11–47% in bandit,
  where it is mostly empty).
- **The organism now sits at or above twin-cls** (0.89) and near twin-rule (0.93–0.95).

**The v0.9.2 candidate = the physical-consistency organism:**
1. v0.9 body and dense EP memorizer (unchanged sleep).
2. Online prototypes (wake).
3. Each prototype replayed through the body (K = 4) and turned into a body-measured drive.
4. Local coherence-gated plasticity (soft, exact ρ\*(N_eff), reliability-weighted votes) produces T_rule.
5. Rule-guided wake proposals.
6. Familiarity arbitration with rule abstention, and the gated read.

**Hand-set, disclosed:**
- S_T;
- K = 4 (a sampling budget; converged by D19);
- N_PROTO_MAX;
- the silencing quench (16);
- the memorizer's EP parameters;
- the W1 constants inside θ\*.

**Learner-side, disclosed:** the prototype table and the familiarity gate.

### D23–D23f: can REGISTERS be the physical prototype store? (`probe_d23*`; G2 dev seed 101, 11 well-carved registers)

| Probe | Result |
|---|---|
| D23: recall (engage register, no cue) | absolute agreement with the cue 0.02–0.48; per-site coherence 0.06–0.54 |
| D23b: + receptive (subcritical) sensory units | relative ≈ 0.33, no real gain |
| **D23c: KEY QUALITY (read couplings directly)** | **keys store the cue at 0.96–0.998** (n_acc ≥ 12); online prototypes 0.85–0.999 |
| **D23d: REACTIVATION** (boost engaged hidden +3, sensory −1.5) | per-sample relative recall **0.94**; global phase DRIFTS (absolute 0.32) |
| **D23e: ONE absolute reference** (one sensory site pinned) | absolute recall on the other 15 sites **0.958** (min 0.925) |
| D23f: output action code as the reference | fails: \|C_HL\| 0.03 vs keys 0.30; 0.67 even at clamp 64 |

**What this establishes:**
- **Storage is not the problem.** Register keys are excellent physical circular-mean prototypes.
- **Reactivation needs a boost.** Hidden units are subcritical (μ_h = −0.2), so a memory must be driven into
  self-sustained oscillation to replay.
- **Recall has a U(1) GAUGE problem.** The triadic organ has charge (1, −1, −1) and needs absolute phases, but keys
  store the cue only up to a global phase.
- **Design requirement:** a PHASE REFERENCE present in wake and replay (a pacemaker; cf. theta as the phase reference of
  hippocampal replay). → D24: a weak constant reference field on hidden units, so keys are written against a fixed
  phase; then reactivated registers replace the learner-side prototype table.

### D24–D25: a PACEMAKER makes register recall absolute; the register-only organ is not there yet (`pacemaker.py`, `probe_d24*`, `probe_d25*`)

**D24 (pacemaker):** a constant phase-0 field ε on all hidden units, in wake AND sleep (body element `pacemaker.py`;
exact regression to `organism_w1.langevin` when off). Trained organism, G2 dev seed 101:

| ε | absolute recall from reactivated registers (mean, min) | G2 held-out |
|---|---|---|
| 0 (D23d) | 0.32 | 0.868 (D22) |
| 0.3 | 0.516 (0.06) | 0.785 |
| **1.0** | **0.947 (0.836)** | **0.847** |

At ε = 1.0 a reactivated register recalls its cue's ABSOLUTE phases at ~0.95 (the digital prototypes: 0.85–0.999),
at a G2 cost of ~0.02. **The physical prototype store exists.**

**D25: the rule organ built ONLY from reactivated registers is EMPTY** (0 entries), with archived, decoded or no
output target alike. Two causes:
1. **Action labels.** Rewarded presentations of other cues are routed into a register (the v0.9 misroute/churn
   problem). Register 0 (key = cue 11 at 0.997) has archived action 0, but cue 11's action is 1. Decoding the action
   from the recalled output fails (|C_HL| is weak).
2. **Drive quality under the full replay** (output nudged, pacemaker on). Even with TRUE labels (D25b), the reactivated
   drives agree with their cue's ideal drive at cos −0.50…0.92. Registers that recall cleanly without a nudge give
   wrong drives once the output is nudged (register 4: −0.50). One dissenting register vetoes every rule entry.

**Open problems for a fully physical prototype store:**
- clean register↔stimulus binding (no misroutes), including the action;
- a replay protocol whose drive preserves the recalled pattern (e.g. two-stage: recall, then hold the sensory units
  receptive-but-pinned while nudging the output);
- strong enough H–L coupling to carry the action.

### D26–D27: two-stage register replay; pacemaker superposition; strong inhibition (`probe_d26*`, `probe_d24b*`, `probe_d27*`)

**D26: two-stage replay** (recall, then hold the recalled pattern and nudge the output). Per-register drives at
cos −0.80…0.93 vs the ideal, even with true labels. **CORRECTION:** D24's "absolute recall" measured the STABILITY of
the offset across samples, not a zero offset. The pacemaker pins the gauge, but at a REGISTER-SPECIFIC offset
(register 4: recall 0.97 stable, drive −0.80 ≈ a 72° offset). The corrected metric (Re of the mean offset) is used
from D24b on.

**D24b: superposition.** A global field drives QUENCHED registers to amplitude ~ε/|μ|, so their keys superpose onto
the recall. With the other registers quenched 40 in replay, ε = 10 recall offsets fall to −16…+10° and true absolute
recall rises 0.394 → 0.864.

**D27: pacemaker + strong inhibition (quench 40) in WAKE and sleep** (G2 seed 101):

| ε | G2 | prototype-table organ rule-only | true absolute recall (min) | register-only organ |
|---|---|---|---|---|
| 3 | 0.91 | 0.917 | 0.664 (−0.69) | empty |
| **10** | **0.91** | **0.972** | **0.848 (0.604)** | 10 rule / 5 spurious entries, read 0.26 |

- **Strong inhibition restores wake learning at ε = 10** (D24: 0.375 → 0.91).
- **Register recall is ABSOLUTE at ~0.85.**
- **The register-only organ is no longer empty, but far too sparse.** Consistency needs per-stimulus drives ≈ 0.95+.
- **Remaining:** recall precision (averaging several reactivations), weighting votes by memory quality, and clean
  binding (2/14 action-label errors).

**D28: recall averaging / reliability-weighted register votes** (`probe_d28*`; the D27 ε = 10 organism):
averaging R = 1/4/8 independent reactivations leaves true absolute recall at 0.855 and drive-vs-ideal at 0.73
(min 0.04–0.10). Weighting votes by recall coherence changes nothing (bad recalls are STABLE). **The residual register
recall error is SYSTEMATIC, not noise.** The likely sources are key contamination by misrouted presentations and
residual superposition. Making the prototype store physical therefore reduces to register BINDING/ADDRESSING, the
long-standing v0.9 open problem (D1/D2, churn). **Physics-track status:** the organ VALUES are physical (v0.9.2);
reactivation and the pacemaker phase reference work (absolute recall ~0.85); binding is the blocker.

## v0.9.2 registered result (Work lmw2-2d521353; seeds 41–45) and the Review's CORRECTIONS

**Registered:**
- **PRIMARY PASSED:** ROBUST_G2 5/5 (0.924/0.917/0.875/**0.750**/0.889; seed 44 = 108/144, one trial from failing)
  AND parity vs twin-rule (mean −0.068).
- **Every secondary token passed 5/5;** R2 all seeds PASS (first time); R4–R6 fail.
- **Review b234fb1d: PASS** (no P1, six P2).

**CORRECTION 1 (Review P2-3): the rule-guided wake was INERT.**
- After the first sleep, every wake episode takes the FAMILIAR branch with the organ off. Disabling rule guidance is
  bit-identical on seed 44 (one diverging episode on seed 43).
- D22's "rule proposed on 83%" is merely the fraction of episodes after the first sleep (5/6).
- **D22's rescue of dev seed 107 (D20 0.41 → 0.917) was therefore NOT caused by wake guidance.** The consistent
  explanation is that D21/D22 removed D20's confound (sleep-time body replays drew seeds from `org.rng`, so D20's
  training diverged; D19, with D17b's training, already had seed 107 at 0.944).
- **The v0.9.2 outcome is credited to:** online prototypes, reliability-weighted votes, and the coherence-gated rule
  on body-measured drives.

**CORRECTION 2 (P2-4): only the DRIVES are physical.**
- The plasticity step runs as the CLOSED-FORM fixed point of the local rule (`cgp_organ`), not as simulated coupling
  dynamics.
- Literal and body drives agree at 0.998, so the necessity of the physical measurement is not shown.

**Other narrowings:**
- no "robust" claim (one-trial floor; eval-draw pass ~63%);
- no robustness gain over v0.9.1 (v0.9.2 is lower on 4/5 seeds);
- parity is a mean margin only (the candidate trails the twins on every seed);
- no memory claim (A24 0.50 vs 0.89; the A12 half of NO_MEMORY_REGRESSION is vacuous).

## Items after v0.9.2 (Michael: "do those next"): local plasticity, acting wake guidance, register binding

**D29** (dev seeds 101–108; `learners_v093_dev.py`, `probe_d29_local_guided.py`):

| G2 held-out | mean | min | rule-only | wake reward | rule proposals per run |
|---|---|---|---|---|---|
| A: v0.9.2 as registered | **0.898** | **0.868** | 0.938 | 0.479 | 0 |
| B: LOCAL PERSISTENT CGP (synaptic integrators across sleeps, local normalization) | 0.860 | 0.667 | 0.906 | 0.478 | 0 |
| C: B + guidance while a familiar register is uncommitted | 0.777 | 0.368 | 0.819 | **0.765** | 121 |

G1: all ~0.99–1.00 (C: wake reward 0.77 → 0.91).

- **The new guidance ACTS** (the registered one was inert), and wake reward rises sharply.
- **But C generalizes worse on G2.** A plausible confirmation bias: guided answers are rewarded only where the rule organ
  is already right.
- **The local persistent form is worse than the closed form.**
- D29b separates local normalization (B1), persistence (B2) and guidance-on-the-closed-form (D).

**D30, binding** (pacemaker ε = 10 + quench 40; dev 101–104; `probe_d30_binding.py`):
- The derived θ_bind (midpoint of the self-match median and the max cross-action key match) starts at 0.66–0.76 but
  falls to 0.5–0.6.
- Misroutes 0.065 → 0.059; label errors 4/58 vs 5/39; the register-only organ stays EMPTY in all 8 runs; G2
  0.878 → 0.894.
- **The first-order binding fix does not bind:** sibling cues' keys are near each other, so the "max cross" term stays
  high.

**D31/D31b, binding diagnosis** (`probe_d31*`; the D27 ε = 10 + quench 40 organism):
- **The COMMITTED registers are CLEAN.**
  - 10 committed registers, one per training cue.
  - Each key matches its own cue at 0.93–1.00 (siblings ≤ 0.56).
  - Each received ~90 own-cue presentations with 1–2 misroutes; all archived actions are correct.
- **Contamination is in the UNCOMMITTED registers:** one is a blend of cues 10 and 14 with cue 10's action, and two
  small ones are partly blended.
- **Committed-only replay** (consolidated memories replay):
  - true absolute recall 0.85–0.97, residual global offsets −13…+18°, drive-vs-ideal 0.64–0.94 (mean ≈ 0.80);
  - the organ keeps 16/64 rule entries (read 0.26). Consistency with 10 voters needs ≈ 0.95-aligned drives; the
    prototype-table drives reach C ≈ 0.98–0.99.
- **ε = 30 + quench 40 breaks learning** (G2 0.306) and worsens recall (0.651). ε ≈ 10 is the useful ceiling, because a
  stronger field over-pins the hidden layer in wake.

**Status of the physical prototype store:** binding of consolidated memories is fine. The blocker is recall
PRECISION: residual gauge offsets of ~10–20° and per-site errors cap drive agreement at ≈ 0.8. Next lever: a recall
precision mechanism, e.g. reading the key directly as a coupling pattern (a sensory clamp from K, not a free settle)
or per-register offset calibration against the pacemaker at write time.

**D29b, separation** (G2 dev 101–108; `probe_d29b_separation.py`):

| arm | mean | min | rule-only |
|---|---|---|---|
| A: v0.9.2 | 0.898 | 0.868 | 0.938 |
| **B1: LOCAL normalization (S_T·m/(1−ρ\*)), rebuilt each sleep** | **0.899** | **0.875** | 0.932 |
| B2: PERSISTENT integrators, global rescale | 0.878 | 0.764 | 0.912 |
| D: acting guidance on the closed form | 0.823 | **0.333** | 0.851 |

- **Item 1:** the global max rescale is unnecessary (B1 = A). Persistence across sleeps HURTS: stale drives from
  young, noisy prototypes accumulate. Per-sleep rebuild = full synaptic renormalization each sleep (cf. the
  synaptic-homeostasis hypothesis); this is the defensible local form.
- **Item 2:** guidance that acts DEGRADES the generalizer even on the closed form. Wake reward rises 0.48 → 0.79, but
  rule-only falls 0.938 → 0.851 and seed 107 collapses to 0.333.
- **Finding:** letting the generalizer drive behaviour during learning hurts its own consistency evidence. A plausible
  confirmation loop; mechanism not yet isolated. → Keep guidance OFF.

**D32, PACEMAKER-REFERENCED KEY PLASTICITY** (`probe_d32*`): the key write uses the pacemaker phase (0) in place of
the hidden unit's wake phase, so K ~ e^{−iθ} and the cue drives the register to the pacemaker phase by construction.
ε = 10, quench 40:
- G2 0.91 (seed 101); learning intact.
- Residual recall offsets shrink to −11…+11° (mostly ±6°).
- Drive-vs-ideal rises 0.80 → 0.84 (committed registers).
- The committed-register organ keeps 16–20/64 rule entries (read 0.29–0.39): still too sparse.

**D32b:** replay inhibition 400 is NUMERICALLY INVALID (Euler instability at μ ≈ −400), so the crosstalk hypothesis
(quenched registers held at ε/Q ≈ 0.25 by the field superpose ≈ 2 of drive vs ≈ 1 from the engaged register) is
untested. A valid test needs an implicit or exact step for strongly damped units, or a pacemaker that does not reach
quenched units.

**Items 1–3 conclusion:**
1. Local normalization is free (adopt). The per-sleep rebuild is the defensible local form (persistence hurts).
2. Acting wake guidance degrades the generalizer (keep off).
3. Binding of COMMITTED memories is already clean. The physical prototype store is blocked by recall PRECISION
   (drive ≈ 0.84 vs ≈ 0.95 needed), not binding. Pacemaker-referenced key plasticity is the right principle for the
   gauge but does not close the per-site gap.
