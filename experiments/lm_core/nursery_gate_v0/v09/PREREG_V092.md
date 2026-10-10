# Nursery organism v0.9.2: registered run (pre-registration)

**Status:** frozen before the registered run.
- Predecessor: v0.9.1 (Work lmw2-8839f3af; Review b5d8e9cc PASS; Decision d1524249, narrowed grant; PRIMARY passed).
  Its rule organ was a DIGITAL pass over the literal archive (P2-5). Its parity was a mean pass carried by four seeds;
  seed 34 collapsed to 0.451 (P2-1, P2-4).
- Dev record: `DERIVATION_MAP.md` "PHYSICAL CONSISTENCY" (D18–D22) and the post-hoc seed-34 diagnosis.
- Formal (dev, not imported): `Foundation/Rung0_Substrate/{ConsistencyThreshold,CoherenceGatedPlasticity}.lean`.

## Candidate (`gate_v092.py`, `learners_v092.TwoSystemV092`): the PHYSICAL-CONSISTENCY organism

v0.9's body (clamp ×16) and dense EP memorizer (sleep unchanged), and v0.9.1's familiarity arbitration with rule
abstention and gated read, plus four changes:

1. **Online prototypes.** Every rewarded presentation updates its stimulus's running circular-mean prototype (per-site
   phasor sums and counts), not only the ~8 pre-commit archive entries. Familiarity is judged against these.
2. **Prototypes are replayed through the body at every sleep**, K = 4 times each:
   - sensory units clamped to the prototype's phases; unobserved sensory units silenced;
   - organ off; registers quenched and disconnected;
   - output nudged to and away from the action code.
   The drive is the EP contrast of triple moments, **measured in the body**.
3. **Local coherence-gated plasticity** (Lean `CoherenceGatedPlasticity`): each coupling phase-locks to its drives
   and keeps the rectified margin max(0, |Z|/W − ρ\*(N_eff)), at the EXACT threshold of `ConsistencyThreshold`.
   - Votes are weighted by each prototype's phase reliability (one stimulus, one vote).
   - **No digital pass computes the organ values.**
4. **Rule-guided wake.** v0.9's slow-system proposal for an unfamiliar cue couples the rule organ when it holds drive.

## Arms

| Arm | Roles | Purpose |
|---|---|---|
| v092-candidate | native, shuffled, frozen | the candidate |
| v091-candidate | native | the registered predecessor, paired (robustness comparison) |
| v091-no-rule | native | the memorizer alone (v0.9 learner + gated read) |
| v092-random-replay | native | consolidation control (phase-scrambled rule drives + v0.9 random replay) |
| **twin-rule** | native | the fair digital twin's RULE ORGAN alone: the PRIMARY parity reference |
| twin-cls | native | the twin with lookup memory |
| **twin-l1** | native | a SPARSE digital learner (reward-only correlation + dev-tuned L1 soft threshold λ = 3) |
| mlp-policy | native | trained network (descriptive: split-floored, Review v0.9.1 P2-3) |
| kv-equal-bytes, reservoir | all three | equal-storage baselines |

W1 and every suite are unchanged.
- **Seeds 41–45 are fresh.** Dev used 101–108; v0.9.1's registered seeds 31–35 were used post-hoc for the seed-34
  diagnosis only.

## Criteria (`analyze_v092.py`)

**PRIMARY = ROBUST_G2 AND PARITY_G2_TWIN_RULE.**

| Token | Pass condition |
|---|---|
| ROBUST_G2 | G2 ≥ 0.75 on ALL 5 seeds |
| PARITY_G2_TWIN_RULE | MEAN of (G2 − twin-rule G2) ≥ −0.10 |
| PARITY_G2_TWIN_L1 | MEAN of (G2 − twin-l1 G2) ≥ −0.10 |
| PARITY_G1_TWIN_RULE | MEAN of (G1 − twin-rule G1) ≥ −0.05 |
| RULE_ORGAN_EFFECT_G2 | G2 ≥ v091-no-rule + 0.10 (≥ 4/5) |
| NO_MEMORY_REGRESSION | bandit A and A12 ≥ v091-no-rule − 0.05 (≥ 4/5) |
| CONSOLIDATION_EFFICACY_G2 | ≥ 0.40 and ≥ random-replay + 0.15 (≥ 4/5; RELATIVE ONLY) |
| BEATS_EQUAL_STORAGE_G1/G2 | ≥ 0.40 and ≥ KV + 0.15 (≥ 4/5) |
| ARCHIVE_DISCONNECTED | every seed |

- **Gate rungs:** W1's `analyze_w1` unchanged.
- **Descriptive:**
  - v091-candidate paired (mean and minimum G2);
  - twin-cls; MLP / KV / reservoir G2 (split-floored, not a claim);
  - memorization vs the twins;
  - A24, A_after_B, B.
- **Not citable:** W1's unguarded GEN_G2_BEATS_DIGITAL, now removed from every arm's summary (Review P3-1).

## Stated prior (dev seeds 101–108 for G2/G1, 101–104 for bandit/ladder; written so it can be wrong)

| Criterion | P(pass) | Dev basis |
|---|---|---|
| ROBUST_G2 | 0.70 | 8/8 dev seeds ≥ 0.854 (mean 0.904); v0.9.1's registered seeds had one 0.451 |
| PARITY_G2_TWIN_RULE | 0.75 | dev mean ≈ −0.03 (rule-only read 0.929 vs twin-rule ≈ 0.93) |
| **PRIMARY** | **0.55** | both |
| PARITY_G2_TWIN_L1 | 0.70 | twin-l1 ≈ 0.94–0.96 |
| PARITY_G1_TWIN_RULE | 0.90 | 0.997 vs 1.00 |
| RULE_ORGAN_EFFECT_G2 | 0.75 | no-rule ≈ 0.61–0.68 |
| NO_MEMORY_REGRESSION | 0.70 | bandit A 0.972, A12 0.775 vs v0.9.1 0.946 / 0.780 |
| CONSOLIDATION_EFFICACY_G2 | 0.85 | scrambled drives give an empty rule organ |
| BEATS_EQUAL_STORAGE_G1/G2 | 0.85 | — |
| R2 | 0.50 | v0.9.1 R2 4/5 |
| R4, R5, R6 | < 0.10 | no mechanism |
| ARCHIVE_DISCONNECTED | 0.95 | — |

## Disclosures

1. **The design was SELECTED on dev seeds through a sequence of probes:**
   - **Failed:** D18's noise-corrected threshold (withdrawn) and D20 (evidence starvation, seed 107 at 0.41).
   - **Not separately validated:** D21's reliability weights. They were adopted on principle; their smoke run was
     worse.
   - **Kept:** D22.
   - Count weights combined with rule-guided wake were never tested.
2. **Registered seeds were used post-hoc.** v0.9.1's seeds (31–35) were used to diagnose seed 34; none of 41–45 was
   used.
3. **What is physical:**
   - the drives (measured in the body);
   - the consistency computation (local coupling dynamics; the cycle-averaged drift is proven in Lean);
   - the rule organ's use in behaviour.
4. **What is learner-side (digital):** the prototype table (a running circular mean; physically what a register key
   is) and the familiarity gate.
5. **Hand-set:** S_T = 0.1, K = 4, N_PROTO_MAX = 32, SILENCE = 16, the memorizer's EP parameters, and the W1
   constants in θ\*. The θ\*, ρ\*(N_eff) and θ_fam rules are derived.
6. **Comparators.** The twins are not storage-matched (unconstrained references). twin-l1's λ = 3 was dev-tuned, which
   favours the baseline. The G2 split floors similarity learners (MLP, KV, reservoir) by construction.
7. **Code consolidation.** The registered learner (`learners_v092`) consolidates the dev classes. A small-budget check
   agrees with them (0.931 vs 0.938) up to body-replay random seeds.

## Claim ceiling

Rung 0 development evidence, bounded to this organism, W1's Fourier codes and these splits. No capability, growth,
substrate-advantage, retention-over-time or physical-law claim.

A PRIMARY pass would support exactly this: with organ values produced by body-measured drives and local
coherence-gated plasticity, this organism's held-out G2 accuracy is ≥ 0.75 on every fresh seed, and its mean is within
0.10 of the digital twin's rule organ.

**Hypothesis links:** as v0.9 and v0.9.1.
