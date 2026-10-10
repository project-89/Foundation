# V091 software review: lmw2-8839f3aff5bdf8df2d61fe727a05af6a (candidate 3344210e)

**VERDICT: PASS.** The run is a faithful, correctly analysed, deterministic registered result. No P1. Five P2 narrowings
for the Decision (below): the token outcomes stand, but PRIMARY is weaker evidence than its headline reads.

## Attacks
1. **CUSTODY_REPRODUCIBILITY: resisted.** `git diff 6a7340b1..HEAD` and `bc65aefe..HEAD` over `nursery_gate_v0` (non-artifact),
   `run_exact_python.sh` and all imported dirs is empty. Candidate commit a2e767e9 changes only the 4 artifacts plus the receipt;
   artifact sha256 equal the candidate inventory. `analyze_v091.py` on result.json gives analysis.json **byte-identical**, and my
   stdout sha256 (43c0e951..., 1879 B) equals the run receipt's. Seeds 31-35 only; dev artifacts use seeds 101-104 only.
2. **VERDICT_ARITHMETIC: resisted.** Independent script (`rr/recompute.py`) reproduces every token, all rungs and the mean
   diffs: GEN_G2_BEATS_TRAINED_DIGITAL 5/5 (min margin +0.444, seed 34), TWIN_PARITY_G2 -0.0833 (slack 0.0167 = 0.083 summed
   over seeds), V091_IMPROVES 4/5 (seed 34 -0.167), RULE_ORGAN 4/5 (min pass margin +0.111, seed 32), NO_MEMORY_REGRESSION 5/5,
   CONSOLIDATION 5/5 (seed 34 margin +0.194 vs 0.15), TWIN_PARITY_G1 +0.0028, R2 4/5, R4/R5/R6 fail, GEN_G1/G2 5/5.
3. **PREREG_FIDELITY: resisted.** Thresholds, arms, roles, primary = AND, mean-based parity, NO_MEMORY vs no-rule: all match
   PREREG_V091.md. Registered arms/roles in config match the table (80 rows = 16 arm-roles x 5).
4. **CANDIDATE_IMPLEMENTATION: resisted.** train_success and T_absmean are bit-identical for candidate, v09-candidate and
   no-rule on every seed (G1, G2, bandit): training IS v0.9 (`LV._sleep_v08` EP sleep, same cold commit). Rule organ: action-split
   average-linkage clusters at theta*=0.3593, rho*(N_eff), unobserved abstain. Read uses only P_unit, theta_fam, T_rule (no
   archive). no-replay/random-replay both end with T_dense=0 (pure "no organ" controls). See P2-5 for a wording gap.
5. **BASELINE_VALIDITY: exploited (arms valid; margin uninformative).** Arms are not broken: MLP A 0.98, G1 held-out 0.93; KV
   train 0.98. But the split is a Latin square: for all 5 seeds, 0/6 held-out cells have a row/column training neighbour with the
   correct action (`rr/latin.py`), so any similarity learner scores 0 by construction (MLP 0.000, KV/res 0.007). Margins vs them
   equal G2 itself. Only 3 digital learners; dev record has sparse digital learners at 0.88-0.96. MLP fits G2-train only 0.64.
6. **TWIN_FAIRNESS: exploited (twin fair; parity conditional on comparator).** Reward-only, no cue identity, same budget and
   thresholds; digital rows rerun byte-identical (45/45); matches dev. Not handicapped, but twin-cls pays a lookup-memory cost
   (G2 0.893 vs twin-rule 0.946): parity vs twin-rule is **-0.136** and would fail -0.10.
7. **SEED_34_AND_INTERPRETATION: exploited.** Parity is carried by four seeds (+0.04..-0.02; mean excl. 34 = +0.010) and one at
   -0.458. Re-evaluating the same trained states over 16 eval seeds (`rr/evalnoise.py`; all 5 candidate G2 suites reproduce
   bit-exactly): mean diff **-0.0907 +/- 0.017**, P(pass) ~0.71. Seed 34 spy (`rr/diag_cand2.py`): T_rule keeps 44/112
   true-support entries, all correct (seed 31: 76/112); digital readout 0.58 (seed 31: 0.90); arbitration has no quality guard,
   so the weak rule read replaced a better dense read (no-rule 0.653).
8. **DETERMINISM_LEAKAGE_BYTES: resisted.** Reruns are deterministic; archive-disconnect holds by code; test cues never trained.
   Bytes: 81152+30720+8448=120320 -> 455 KV entries (checked); P_mem (unbudgeted) is P3.

## Punch list
- **P2-1** Parity is a mean pass: slack 0.017, one seed -0.458, eval-draw pass probability ~0.71. Do not cite per-seed parity.
- **P2-2** Parity reference is twin-cls (-0.083); vs rule-only twin -0.136. Memorization far below twin (A -0.15, A12 -0.21,
  A24 -0.42); R2 4/5, R4/R5/R6 fail. Scope the claim to G1/G2.
- **P2-3** GEN_G2_BEATS_TRAINED_DIGITAL compares to learners pinned at the split's structural floor; drop "every trained
  digital learner"; name KV, reservoir, one dev-tuned reward-only MLP.
- **P2-4** Seed 34 is rule-organ recall limited by the 128-entry archive (twin unconstrained); RULE_ORGAN_EFFECT is -0.20 there.
- **P2-5** Rule organ, prototypes and arbitration live in the learner; `org.T` keeps only the dense organ and T_rule is swapped
  in per read. "Written into the body" is inaccurate. "Zero fitted" = zero tuned; theta* bakes in W1 constants (k=4, f=2/3,
  d=16); S_T=0.1 hand-set; Lean covers exact Z4 only.
- **P3-1** analysis.json keeps the unguarded W1 GEN_G2_BEATS_DIGITAL (true, 5/5); not citable.
- **P3-2** P_mem (80-83 literal unit cues, ~20 KB, ~17%) is outside the equal-bytes budget; no token is sensitive.
- **P3-3** Seed 34 G2 0.451 is 0.051 above the 0.40 floor (eval-draw P(>=0.40) ~0.69); tokens need 4/5 so they hold.
- **P3-4** Dev optimism: bandit A 0.946 (dev) vs 0.844, G2 0.858 vs 0.810; PairPolicy dev baseline unregistered.

## Citable summary
Rung 0, W1, seeds 31-35, one deterministic run reproduced independently. Candidate G2 = 0.810 (0.875/0.924/0.917/0.451/
0.882) vs MLP 0.000, KV 0.007, reservoir 0.007 (all structurally floored), controls <= 0.27, v0.9 0.561, same-state no-rule
0.611. Mean G2 is -0.083 vs the unconstrained digital twin of its own algorithm (-0.136 vs its rule organ alone), passing the
-0.10 mean bar by 0.017: four seeds at parity, seed 34 at -0.46. G1 0.976 (twin +0.003). The ability is algorithmic
(digital consistency organ + familiarity arbitration held by the learner), not substrate advantage; memorization and Gate
R4/R5/R6 are not at parity or fail.
