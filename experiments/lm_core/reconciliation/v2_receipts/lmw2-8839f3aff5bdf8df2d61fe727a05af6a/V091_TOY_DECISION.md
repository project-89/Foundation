# Decision: NURSERY_V091_DERIVED_CONSISTENCY_CLS (Work lmw2-8839f3aff, Candidate 3344210e)

Actor: fresh-lm-core-evidence-adjudicator. Claim `nursery-organism-v091`, rung 0. Lineage: v0.9 Decision e0a2673d (PRIMARY failed 3/5).

**Disposition: complete. Credit effect: grant, narrowed.** The PRIMARY passed as registered and is credited, but it is weaker than its headline: one leg is floor-pinned by the split, the other is a mean test carried by four seeds. Review PASS (b5d8e9cc, no P1); all five P2 and four P3 punches are applied.

## Credited statement (verbatim)

> Rung 0 development evidence, v0.9.1 organism (v0.9 body and dense organ plus a digital consistency organ and familiarity arbitration held in the learner; gated read), W1 seeds 31-35 only. PRIMARY passed as registered: G2 0.810, 5/5 >= 0.40, over KV, reservoir and one dev-tuned MLP (0.00-0.007, split-floored); G2 mean -0.083 vs twin-cls (mean test, slack 0.017; seed 34 -0.458; -0.136 vs twin-rule). GEN_G1 5/5. Rule organ +0.20 (4/5). R2 4/5, R4-R6 fail; memorization far below twin. Algorithmic, not substrate; no per-seed parity or capability claim.

## Verified here (no training rerun)

Review target_sha256 = Candidate 3344210e; report sha ad5893e5 matches; receipt exit 0. From `analysis.json`: G2 per seed 0.875/0.924/0.917/0.451/0.882; diffs vs twin-cls -0.014/+0.035/+0.042/-0.458/-0.021, mean -0.0833, seed SE 0.095 (slack 0.017 = 0.18 SE). The Review's reruns are accepted.

## Tokens

| Token | Result | Status | Reason |
|---|---|---|---|
| PRIMARY | pass | **credited, narrowed** | both legs below |
| GEN_G2_BEATS_TRAINED_DIGITAL | 5/5, min margin +0.444 | credited, narrowed | three named arms, all at the Latin-square floor (neighbour-majority accuracy 0.0, 5 seeds); margin = G2 |
| TWIN_PARITY_G2 | mean -0.083 | credited, mean vs twin-cls only | see P2-1, P2-2 |
| GEN_G2 / GEN_G1 | 5/5 / 5/5 | credited | own frozen/shuffled; G1 0.976, but KV and reservoir also pass GEN_G1 (MLP 0.929): no G1 digital claim |
| V091_IMPROVES_G2 | 4/5 | credited 4/5 | mean +0.249 over v09-candidate; seed 34 -0.167 |
| RULE_ORGAN_EFFECT_G2 | 4/5 | credited 4/5 | same trained state; +0.465/+0.111/+0.194/-0.201/+0.424 |
| NO_MEMORY_REGRESSION | 5/5 | credited, vs no-rule only | A -0.015, A12 -0.010; not memory parity |
| TWIN_PARITY_G1 | +0.003 | credited (mean) | |
| CONSOLIDATION_EFFICACY_G2 | 5/5 | credited, relative only | no/random-replay end with T_dense=0 (no-organ controls) |
| BEATS_EQUAL_STORAGE_G1/G2 | 5/5 | credited vs KV only | 455 entries; budget excludes P_mem (P3-2); KV floored on G2 |
| ARCHIVE_DISCONNECTED | all seeds | not credited | by construction (v0.9 precedent) |
| R2 | 4/5 | not credited | needs all seeds (seed 35 fails) |
| R4 / R5 / R6 | 1/5 / 0/5 / 0/5 | not credited | R4 passes on seed 32 only |
| Unguarded W1 GEN_G2_BEATS_DIGITAL | 5/5 | **not citable** | PREREG; P3-1 |

Descriptive, not claims: candidate A/A12/A24/B vs twin-cls -0.149/-0.214/-0.416/-0.279; gated-read cost (no-rule vs v09): A -0.003, A12 -0.020.

## Narrowings by Review punch

- **P2-1.** Parity is a mean pass, slack 0.017 (0.18 seed-SE), four seeds within 0.05 of the twin (ex-34 mean +0.010), seed 34 -0.458. Re-evaluating the same trained states: -0.091 +/- 0.017, P(pass) about 0.71 (eval noise only). No per-seed, robust or distributional parity.
- **P2-2.** The reference is twin-cls. Against twin-rule parity is -0.136 and would fail. Scope: G1/G2 held-out only; A12, A24, B and R2/R4-R6 are not at parity.
- **P2-3.** Not "beats every trained digital learner". It beats KV, reservoir and one dev-tuned reward-only MLP, all pinned at the split's structural floor (0/6 held-out cells have a training neighbour with the correct action). The binding half is G2 >= 0.40. Digital learners with the principle (twin-cls 0.893, twin-rule 0.946; dev supervised sparse learners 0.88-0.96) reach or exceed 0.810.
- **P2-4.** Seed 34 is rule-organ recall failure (44/112 true entries kept, none false; 128-entry archive; twin unconstrained). Arbitration has no quality guard, so the rule read (0.451) replaced a better dense read (no-rule 0.653). The builder's post-hoc seed-34 diagnosis (dev branch) is outside this Work: an untested future direction only.
- **P2-5.** Rule organ, prototype table and arbitration are learner-side digital state; `org.T` holds only the dense organ, T_rule is swapped in per read, and only the final settle runs in the body. "Zero fitted" means zero tuned: theta* uses W1 constants (k=4, f=2/3, d=16), S_T=0.1 and N_PROTO_MAX=32 are hand-set, and the Lean bound (dev, not imported) covers exact Z4 votes only.
- **P3-1.** Unguarded token retained in analysis.json; not citable. **P3-2.** P_mem (~17% of 120,320 B) is outside the KV budget; no token is sensitive. **P3-3.** Seed 34 G2 is 0.051 over the floor (eval-draw P(>=0.40) about 0.69); the 4/5 rules hold, but 5/5 is not robust. **P3-4.** Dev optimism: bandit A 0.946 dev vs 0.844, G2 0.858 vs 0.810; the unregistered PairPolicy is no comparator.

## Priors against outcomes

Wrong: **R2** (0.70, failed 4/5, as in v0.9); RULE_ORGAN_EFFECT_G2 (0.45) passed, under-predicted and bimodal. Held: PRIMARY 0.65 and both legs, IMPROVES 0.80, NO_MEMORY 0.70, G1 tokens 0.85, CE/BEATS_ES_G2 0.80, R4 0.25, R5/R6, ARCHIVE 0.95. Brier about 0.08 (17 items, R5/R6 at 0.05). Dev worst per-seed parity -0.13, registered -0.458: tail not anticipated.

## What the PREREG did not anticipate

1. The digital leg cannot bind: the Latin-square split floors every similarity learner at about 0, so the PREREG's "digital <= 0.07" was a structural zero. The unfloored comparators (twins) are not beaten.
2. Parity is comparator-conditional (twin-cls pays a lookup-memory cost) and tail-driven by one seed.
3. Arbitration can underperform its own memorizer.
4. v09-candidate on seeds 31-35 again reaches G2 >= 0.40 on 3/5 (mean 0.561): the v0.9 failure replicates; v0.9.1's +0.249 comes from the learner-held digital organ.
5. Shuffled-control G2 spans 0.09-0.472 (seed 35): 0.40 is not a chance gate; GEN_G2 is relative and unaffected.
6. No arm revises (candidate 0.025, twin 0.000).

## Citable summary

On fresh seeds 31-35 in W1, the v0.9.1 organism passed its PRIMARY as registered: G2 0.810 (>= 0.40 on 5/5) over KV, reservoir and one dev-tuned reward-only MLP, which sit at 0.00-0.007 because the Latin-square split floors similarity learners, and mean G2 -0.083 against the unconstrained twin-cls, inside the -0.10 bar by 0.017. Four seeds are at parity (ex-34 +0.010); seed 34 is -0.458, an unguarded rule-organ recall failure; against the rule-only twin the gap is -0.136. G1 0.976; the rule organ adds +0.20 G2 on the same trained state (4/5). R2 4/5 and R4-R6 fail; memorization is far below the twin. The ability is algorithmic (a digital consistency organ held by the learner), not a substrate advantage. Rung 0, this organism, W1's codes and splits; design selected on dev seeds; unguarded GEN_G2_BEATS_DIGITAL is not citable.
