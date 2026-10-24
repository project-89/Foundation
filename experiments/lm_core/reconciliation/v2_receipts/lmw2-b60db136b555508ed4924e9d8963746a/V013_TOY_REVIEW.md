# v0.13 software Review: Work lmw2-b60db136 (Candidate a01dcc1c, publication aed6d527)

Reviewer: fresh-lm-core-software-referee. Checkout bf9765d1, read-only. Scripts: `review_scratch/v013/` (`recompute.py`, `rr/`).

## Verdict: PASS

The result is faithful and correctly analysed. PRIMARY = R1 ∧ R2 ∧ R3 ∧ R4 is true on 5/5 seeds per rung, and I reproduce every token independently. No P1. Five P2 narrowings are required in any Decision. The two protection tokens failed as stated.

## Attacks

**1. CUSTODY_REPRODUCIBILITY: resisted.**
- `nursery_gate_v0` code is byte-identical from merge 658ae06e through authority b1309b83 to bf9765d1.
- The Candidate object hash reproduces: sha256 of the indent-2 sorted JSON without `object_sha256`, plus "\n". The 4 artifact hashes match the inventory.
- `analyze_v013.py` re-run via `run_exact_python.sh` is byte-identical to `analysis.json`.
- Seeds 81–85 appear in no earlier result or dev note.
- r3x13: 75 distinct restart PIDs, none equal to the parent. In `r3i` the fresh-process eval equals the in-process eval to the digit on all 5 seeds (incl. seed 82, 0.9778).
- A_after_A is identical across the r3x13, carrier13, leak13, r1y and similar processes on every seed.
- Not verifiable here: the 6.6 h run itself and the `per_cue` 3 smoke.

**2. VERDICT_ARITHMETIC: resisted.** `recompute.py` (no `analyze_*` import) reproduces R1–R6, R5_SLEEP, ROBUST_G2, GEN_G1/G2, HOP_CAUSES_R6 and the 3 protection tokens.
- Tightest margins:
  - R1 p-gate .0401 (structural: p ≥ 1/101);
  - R1 cut .075 (seed 85);
  - R3 worst draw .0946 (seed 81, .9946);
  - R5 others .089;
  - G2 ≥ .75 by .111 (seeds 83, 84);
  - R4 per-cue drop .142 and gain kept .156 (seed 81);
  - R5_SLEEP worst drop .175; everything else ≥ .22.
- COMMITTED_ACCEPTANCE: [.029, .2185, .0641, 0, 0], 3/5 positive, mean .0623. FAIL on seed count.
- COHERENT_FAMILIARITY: [.0127, 0, .0037, .0164, .0332], 4/5 positive, mean .0132. FAIL on mean.
- EVIDENCE_GATE passes (mean .0755) only through seed 82 (+.296). Without it the mean is +.020. COMMITTED_ACCEPTANCE without seed 82 is +.023.

**3. PREREG_FIDELITY: resisted.** Thresholds, roles, arms, pooling (keys 0, 100–103), all-seed rule, R1 (mean decode ≥ chance + .15, max p ≤ .05, cut ≤ chance + .10), R3 (min of 3 draws ≥ .90, fresh process, controls < .5) and R4 (union < .5 AND matched union ≥ .5) match `PREREG_V013.md`.
- Versus v0.12, R1 dropped "trained − untrained ≥ .10" (it would still pass, gains .14–.41). R2, R3 and R4 got stricter.
- P3 slips: docstring says 200 permutations (code and PREREG: 100); `n_irrelevant == n_A` is not enforced (6 = 6 on all seeds).

**4. CANDIDATE_IMPLEMENTATION: resisted.** Static reading plus spies, reduced budget, seed 82 (`rr/spy*.out`):
- **Sleep validation.** Early sleeps with no committed register used the archive (n_prot 0). Every later sleep, including those inside training from day 1, used the committed set (27–35 presentations, ≤ 8 per register). All 3 post-distractor sleeps were rejected (protected accuracy .97 → .80–.86).
- **Protected set.** It holds post-commit confirming presentations, not "those that built the commitment". Late registers have 0–1 entries and are unprotected, and the archive fallback fires when no register has any.
- **Distractors in the window.** After 192 distractors, 2 of 35 window slots held misrouted distractors. A flush path, not an exercised failure.
- **Coherent familiarity.** After a sleep, the nonzero `P_unit` rows equal my independent coherent set (8 of 15 confirmed prototypes). θ_fam equals my coherent-only value (.6275); the all-confirmed value is .6273, so the filter barely matters there.
- **Leak positive controls.** They read `view.rule` and reproduce the registered effects for seed 82 (.997 and .665).
- **Candidate leak.** Candidate training is byte-identical under a corrupted answer table and under scrambled `cue_idx` (real `G.train` path, `per_cue` 32).
- **Causal cut.** It zeroes sensory↔rest couplings and T. On the untrained organism it gives .183, and I reproduce the registered untrained decode .5819 exactly.
- **v012-style failure.** Not reproduced at reduced budget: the archive validator also rejected all 3 sleeps.

**5. R1_MEANING: exploited.** R1 meets the Gate's R1 wording, but the UNTRAINED organism passes it on 5/5 seeds (.613 vs bar .317, p .0099) and so does the shuffled-reward organism (.841; seed 83 shuffled .994 > trained .981). Trained − shuffled is −.014…+.207, mean +.06. R1 measures a pre-existing sensory→body relay. The cut is structural. The Gate's update-channel attribution is untested for R1 (no frozen r1y).

**6. R3_DISCRIMINATION: exploited.** The pass (15/15 draws, worst .9946, controls exactly 0) is real but not attributable to the repairs.
- Only draw 82/21 was vulnerable: v012 .738, no-committed-acceptance .778, candidate 1.002, V013a 1.004.
- v012 fails 1/15 draws. At the pooled predecessor rate (3/51), P(15/15 pass without any repair) ≈ .4.
- Maintenance-disabled retention is 1.0 on every candidate draw: the Gate's must-fail control does not fail, so sleeps can only subtract.
- Pre-learning and memory-reset controls equal A_pre by construction.
- V013a passes R3 15/15 (min .967) with identical G2. Coherent familiarity has no detectable role.

**7. R4_AND_LEAK_VALIDITY: exploited.**
- Carrier: the double dissociation is clean.
  - A-union ablated: A kept .012, B acc .91–.98.
  - Matched B-union ablated: A kept .917, B acc .26–.37.
- It is a union result. A's registers alone leave .70–.84 and the slow store alone leaves .88–.95, so A is redundantly carried. The Gate's literal "A's blocks ablated" control is not met.
- leak_candidate = 0.0 is by construction (see 4). The positive controls show only that the instrument can detect an explicit table read.

**8. FIRST_SENTENCE_OVERREACH: exploited.** The `similar` suite (ρ .8, different answer) erases A on 5/5 seeds.
- Worst cue drop .99–1.0; 3–5 of 6 A cues drop > .5.
- A_after_S .13–.39, gain kept −.12…+.20 (mean +.02) against the R4 bar of .80. D83's "one cue lost" understates this.
- Also: 5 seeds (95% lower bound on per-seed pass rate .55), one world family.

## Punch list
- **P2-1.** R1 passes for untrained and shuffled-reward organisms; the cut is structural. Cite it as channel-level, pre-existing cue information only.
- **P2-2.** R3 cannot be attributed to the repairs (one vulnerable draw, tokens failed, V013a passes, maintenance-disabled = 1.0). Cite it as persistence under random-distractor interference.
- **P2-3.** The R4 carrier is the union only; A's blocks alone keep .70–.84. Cite the union double dissociation.
- **P2-4.** leak_candidate is zero by construction; do not cite it as evidence that no other leak channel exists.
- **P2-5.** Do not state the Gate's first sentence unqualified: similar-stimulus learning erases old memories. Restrict it to distinct W1 cues, rung 0, 5 seeds.
- **P3-1.** The protected set is post-commit and ≤ 8 most recent, and distractors can enter it; PREREG wording is inaccurate.
- **P3-2.** The EVIDENCE_GATE and COMMITTED_ACCEPTANCE results hinge on seed 82.
- **P3-3.** Docstring says 200 permutations (code: 100); `n_irrelevant` is not enforced.
- **P3-4.** The R1 definition changed from v0.12; θ_join constants come from W1's known noise model.

## Citable summary
On fresh seeds 81–85 in W1, the v0.13 organism passed R1 (channel-level, pre-existing), R2 (leak check validated by positive controls), R3 (15/15 random-distractor draws ≥ .9946 after fresh-process restart) and R4 (B .97, gain kept ≥ .956, per-cue drop ≤ .11, union-carrier dissociation) on 5/5 seeds, plus R5, R5_SLEEP, R6, ROBUST_G2, GEN and HOP_CAUSES_R6. Both retention-repair protection tokens failed (+.062, +.013), so the R3 pass is not attributable to the repairs. Similar-stimulus learning erases old memories (kept ≈ .02). Rung-0 development evidence for W1 only.
