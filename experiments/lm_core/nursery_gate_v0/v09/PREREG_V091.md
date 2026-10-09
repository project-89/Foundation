# Nursery organism v0.9.1: registered run (pre-registration)

**Status:** DRAFT, to be frozen before the registered run.
- Predecessor: v0.9 (Decision e0a2673d, narrowed grant). Its primary FAILED 3/5, with G2 at 0.389 and 0.396 against
  the 0.40 floor.
- Dev record: `DERIVATION_MAP.md` (T1–T6, D1–D2, D15–D17b, the strong-baseline sections) and `DESIGN.md` (D6–D14).

## What changed and why

A fair trained baseline showed something important. On W1's held-out-combination split, every DENSE learner
anti-generalizes (MLP, linear, correlation, least squares; supervised or reward-only), including the dev-tuned
reward-only MLP.

What generalizes is SPARSITY over the site-resolved Fourier output code. v0.9's organism got its G2 from a HAND-SET
shrinkage (kappa_T). v0.9.1 replaces that with a DERIVED rule, and adds the missing half of a complementary-learning
system.

## Candidate (`gate_v091.py`, `learners_v091.TwoSystemV091`)

The v0.9 body (clamp ×16) and v0.9's training are UNCHANGED; its EP-learned dense organ is the MEMORIZER. Added:

**1. The consistency organ (the GENERALIZER). Zero fitted parameters.** At each sleep the archive is clustered by the
organism's own sleep-time clustering, split by rewarded action.
- The threshold is **θ\* = (√(π/4d) + f R0(κ)²)/2 = 0.359**, from the L1 law (D2): any θ < S(1) = 0.497 works.
- An organ entry is kept iff its evidence-weighted cross-cluster phase coherence exceeds
  **ρ\*(N_eff) = (1 + √((N_eff−1)²+1)/N_eff)/2**.
  - Lean `ConsistencyThreshold.lean` (kernel-checked; dev, not imported): Z4 dissent of weight m caps coherence at
    √((W−m)²+m²)/W, and the midpoint strictly separates.
  - Unobserved entries ABSTAIN.
- The organ is written as the mask-gated, cluster-balanced Hebbian estimate at scale S_T = 0.1.
  **Its values are COMPUTED at sleep from the literal archive** (as kappa_T's shrinkage was) and written into the
  body; the body computes the pair-product drive and the read physically.

**2. Arbitration.**
- A persistent prototype table (≤ 32 prototypes) has an ARCHIVE-DERIVED familiarity threshold:
  θ_fam = (median member-to-own-prototype match + max match between prototypes of different actions)/2.
- **Familiar** presentations are read with the dense organ coupled.
- **Novel** ones are read with the rule organ, unless the rule system holds no drive for them; then it ABSTAINS and
  the dense organ answers.
- Every read is GATED (D14): registers quenched AND disconnected. The read uses sleep-time state only, never the
  archive.

## Arms

| Arm | Roles | Purpose |
|---|---|---|
| v091-candidate | native, shuffled, frozen | the candidate |
| v09-candidate | native | the registered predecessor (its organ read), paired |
| v091-no-rule | native | v0.9 learner + gated read (= dev D14); isolates the rule organ + arbitration |
| v091-no-replay, v091-random-replay | native | consolidation controls |
| **twin-cls** | native | **the FAIR DIGITAL TWIN of the candidate's own algorithm** (below) |
| twin-rule | native | the twin's rule organ alone (no lookup memory) |
| **mlp-policy** | native | a trained network (reward-only; dev-tuned config, see disclosures) |
| kv-equal-bytes | all three | lookup; capacity = the candidate's plastic bytes incl. rule organ + prototype bound (455 entries) |
| reservoir | all three | as v0.7–v0.9 |

**The twins** (`baselines_v091.TwinAdaptive`):
- They learn from reward only, with no cue identity, under the same harness, feedback and budget.
- They use the same derived θ\*, ρ\*(N_eff) and θ_fam, with online leader clustering.
- **Storage is NOT matched.** They accumulate every rewarded episode; this is an unconstrained digital reference
  for the algorithm.

W1 and every suite are unchanged. **Seeds 31–35 are fresh** (dev 101–108; v0.7 1–5, v0.8 11–15, v0.9 21–25).

## Criteria (`analyze_v091.py`)

**Gate rungs and generalization:** W1's `analyze_w1` unchanged. R2, R4, R5 and R6 need all seeds; GEN_G1 and GEN_G2
need ≥ 4/5, against the candidate's own frozen and shuffled controls.

**PRIMARY = GEN_G2_BEATS_TRAINED_DIGITAL AND TWIN_PARITY_G2.**

| Token | Pass condition |
|---|---|
| GEN_G2_BEATS_TRAINED_DIGITAL | G2 ≥ 0.40 AND ≥ max(kv-equal-bytes, reservoir, mlp-policy) + 0.15, on ≥ 4/5 seeds |
| TWIN_PARITY_G2 | MEAN over seeds of (G2 − twin-cls G2) ≥ −0.10: non-inferiority to the digital twin of its own algorithm |
| V091_IMPROVES_G2 | G2 ≥ v09-candidate G2 + 0.10 (≥ 4/5) |
| RULE_ORGAN_EFFECT_G2 | G2 ≥ v091-no-rule G2 + 0.10 (≥ 4/5) |
| NO_MEMORY_REGRESSION | bandit A ≥ v091-no-rule − 0.05 AND A12 ≥ v091-no-rule − 0.05 (≥ 4/5; same memorizer and read) |
| TWIN_PARITY_G1 | MEAN of (G1 − twin-cls G1) ≥ −0.05 |
| CONSOLIDATION_EFFICACY_G2 | G2 ≥ 0.40 and ≥ max(no-replay, random-replay) + 0.15 (≥ 4/5; RELATIVE ONLY) |
| BEATS_EQUAL_STORAGE_G1/G2 | ≥ 0.40 and ≥ kv-equal-bytes + 0.15 (≥ 4/5) |
| ARCHIVE_DISCONNECTED | every seed |

**Descriptive:**
- twin-rule (the rule organ's digital ceiling);
- twin-cls memorization (A, A12, A24);
- the gated read's memorization cost vs v0.9's leaky read (A_v09, A12_v09; dev D14 −0.01 to −0.03);
- A24, A_after_B, B, revision;
- every arm's means.

**Not citable:** W1's unguarded GEN_G2_BEATS_DIGITAL.

## Stated prior (dev seeds 101–104; written so it can be wrong)

| Criterion | P(pass) | Dev basis |
|---|---|---|
| GEN_G2 | 0.85 | 0.917 / 0.792 / 0.944 / 0.778 vs controls ≤ 0.32 |
| GEN_G2_BEATS_TRAINED_DIGITAL | 0.85 | digital ≤ 0.07 (MLP best 0.07); needs G2 ≥ 0.40 on 4/5 |
| TWIN_PARITY_G2 | 0.70 | mean −0.03 (per seed 0.00 / −0.05 / +0.06 / −0.13) |
| **PRIMARY** | **0.65** | both |
| V091_IMPROVES_G2 | 0.80 | +0.31 / +0.16 / +0.21 / +0.35 over v0.9's organ read |
| RULE_ORGAN_EFFECT_G2 | 0.45 | +0.22 / +0.07 / +0.16 / +0.26 over no-rule (3/4 at +0.10) |
| NO_MEMORY_REGRESSION | 0.70 | bandit A 0.946 vs 0.952, A12 0.780 vs 0.78 (seed noise ±0.03) |
| GEN_G1, TWIN_PARITY_G1, BEATS_EQUAL_STORAGE_G1 | 0.85 | G1 0.986 vs twin 0.984 |
| CONSOLIDATION_EFFICACY_G2, BEATS_EQUAL_STORAGE_G2 | 0.80 | follow G2 |
| R2 | 0.70 | same memorizer as v0.9 |
| R4 | 0.25 | B 0.73 |
| R5, R6 | < 0.05 | no mechanism |
| ARCHIVE_DISCONNECTED | 0.95 | the read uses sleep-time state only |

## Disclosures

1. **Selection on dev.** v0.9.1's design was SELECTED on dev seeds 101–104 through a sequence of probes; selection
   inflates expectations.
   - **Failed:** D15 (register buckets), D16 and D16b (superposition).
   - **Partial:** D15b, D15c and D17.
   - **Kept:** D17b.
   - The DERIVED thresholds were chosen by derivation, then checked on the same dev seeds.
2. **The organism's G2 ability is ALGORITHMIC:** the consistency principle over a DESIGNED Fourier output code,
   executed in an oscillator body.
   - The rule organ's values are computed digitally at sleep.
   - A pass shows the organism carries this algorithm at parity with its digital twin. It does not show that the
     oscillator substrate is advantageous for learning it.
3. **The twins are not storage-matched; they are references.** TWIN_PARITY is a MEAN non-inferiority test at −0.10.
4. **Remaining hand-set quantities:**
   - S_T = 0.1;
   - N_PROTO_MAX = 32 (a storage bound; dev max 25);
   - the memorizer's EP parameters, including kappa_T;
   - the twin's projection period (160) and exploration temperature (0.1);
   - the midpoint form of θ\*, ρ\* and θ_fam.
   θ\*, ρ\*(N_eff) and θ_fam are derived; the cold commit was removed (D15c).
5. **The mlp-policy config was dev-tuned.**
   - The G2-best config reaches only 0.07.
   - The registered config is the G1-best (`qreg`, lr 0.1, hidden 128), the most competent network overall.
6. **Correction recorded:** the "0.76 in-body vs 0.96 digital physics gap" was a decoder mismatch (DERIVATION_MAP).

## Claim ceiling

Rung 0 development evidence, bounded to this organism, W1's Fourier codes and these splits. No capability, growth,
substrate-advantage, retention-over-time or physical-law claim.

A PRIMARY pass would support exactly this: on W1's held-out phase-addition rule, this organism beats every trained
digital learner lacking the derived principle by ≥ 0.15 on ≥ 4/5 fresh seeds. Its mean accuracy is within 0.10 of an
unconstrained digital twin of its own algorithm, with zero fitted parameters in the generalizing organ.

**Hypothesis links:** as v0.9 (LMHYP-0012, `test`, primary; LMHYP-0009 and LMHYP-0010, `test`, secondary).
