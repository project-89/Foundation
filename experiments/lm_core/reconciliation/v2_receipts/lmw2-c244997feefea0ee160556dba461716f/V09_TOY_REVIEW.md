# V09 software review: Work lmw2-c244997f (NURSERY_V09_CLAMP_ORGAN_READ), candidate 7397206d

Referee: fresh-lm-core-software-referee. Checkout foundation-review-v09 @ 629eb8a3 (read-only, left clean).

## VERDICT: PASS

The run is a faithful, correctly analysed registered result, and the reported outcomes stand: PRIMARY
GEN_G2_BEATS_DIGITAL_GUARDED FAILED 3/5; R2/R4/R5/R6 and GEN_G2 fail; GEN_G1, CONSOLIDATION_EFFICACY_G1 and
BEATS_EQUAL_STORAGE_G1 pass 5/5; V09_BEATS_V06_G2 passes 4/5; V09_IMPROVES_G2 (3/5) and V09_IMPROVES_A24 (2/5) fail.
No P1. Five P2 narrowings for the Decision follow.

## Attacks

1. CUSTODY_REPRODUCIBILITY: resisted. The authority tree 192d61b9 equals 82c545ab^{tree}. `git diff 82c545ab 629eb8a3` on
   nursery_gate_v0 touches only v09_registered artifacts, and the PREREG_V09.md and analyze_v09.py blobs are identical from
   the freeze commit fb3c1042. The manifest matches. Artifact sha256 values match the candidate inventory. gate.log has 70
   done jobs and stderr is empty. analysis.json re-derives byte-for-byte, and the analyzer stdout sha 50d18a17 equals the
   receipt. Seeds are 21-25; no dev script uses them (dev 101-108, v0.7 1-5, v0.8 11-15). My reruns match registered rows
   exactly: kv and reservoir (30 rows), frozen candidate seed 24 G1/G2, and native v09-no-replay seed 24 G2 (full training).
   Sleep-path determinism: two per-cue-16 candidate-native G2 runs (seed 24, --workers 1 and 2) are byte-identical.
2. VERDICT_ARITHMETIC: resisted. rr/indep_verdict.py imports no analyze_* module and gives 0 mismatches against
   analysis.json on every token and rung. Primary per-seed G2: 0.389, 0.465, 0.583, 0.396, 0.722. It fails at 3/5 because
   seeds 21 (56/144, needs 58) and 24 (57/144, needs 58) miss the 0.40 floor. The digital +0.15 margin is never binding.
   Other near misses: V09_IMPROVES_G2 seed 22 by 1 trial (67 vs 67.6), V09_IMPROVES_A24 seed 24 by 1.6 of 576, R4 seed 21
   by 0.2 of 144 (79 vs 79.2; seed 25 also fails, B 0.667). No threshold ties.
3. PREREG_FIDELITY: resisted, one residue. Thresholds, arms, roles, the primary token, seeds, and the `n >= 4` and
   all-5-seeds rules match the PREREG table exactly. The unguarded GEN_G2_BEATS_DIGITAL is popped only from the printed
   stdout. analysis.json (summary and arms) still carries `GEN_G2_BEATS_DIGITAL: true, 5/5` (see P2-3).
4. READ_PATH_AND_BODY: resisted. A spy under the exact Python (rr/spy_readpath.out) shows the candidate calls langevin once
   per answer, with clamp 96, T on, hidden quench -4, and no key_match call. v09-vote uses vote_fam at clamp 96. v08-candidate
   uses vote_fam at clamp 6. Learner hyperparameters differ across arms only in read_policy or replay, and physics only in
   clamp_strength. Candidate and v09-vote have bit-identical training
   statistics (train_success, T_absmean) on all 5 seeds, so candidate minus vote is a pure read effect on the same net.
   The v08 code is byte-identical to v0.8's registration (empty diff outside v09). On the new seeds it reproduces v0.8's G1
   (0.829 vs 0.835) and G2 (0.260 vs 0.275), but is weaker on A (0.75 vs 0.93) and B (0.52 vs 0.69).
5. CONTROLS: resisted. The shuffled reward is independent of cue and action (code), and train success is 0.19-0.28. Pooled
   cue-level accuracy over the 8 suites is 0.245 (chance 0.25); frozen is 0.254. The shuffled control locks in one random
   action per cue (bimodal per-cue accuracy), so 6-cue A has SD of about 0.18. On seed 22, 3 of 6 cues landed on the true
   action (P of at least 3 is about 0.17) and the native A was also the weakest (0.722). The R2 failure is genuine under
   the rule, not a harness fault. Frozen and shuffled G2 (0.239, 0.197) sit at chance; the candidate exceeds both on 5/5.
6. INTERPRETATION: resisted for "not real", inconclusive for the floor and for attribution. The candidate exceeds v0.8,
   frozen and shuffled on G2 on 5/5 seeds (paired mean +0.25, +0.27, +0.31). The read effect on the same net is +0.133,
   5/5 (t=5.5). The body effect (v09-vote minus v08, both vote_fam) is +0.118 but 3/5; about 0 on seeds 21-22. The mean
   0.511 versus the 0.40 floor gives t=1.76, one-sided p about 0.08. A two-stage bootstrap gives a 95% CI of [0.40, 0.64].
   If the true mean is 0.51 (SD 0.13, normal approximation), P(at least 4/5) is about 0.74, so 3/5 is unremarkable. Dev to registered
   shrinkage (organ 0.599 to 0.511) is expected for a configuration chosen among about six dev cells. Un-selected baselines
   reproduced (v0.8 G2 about 0.24 to 0.26, v06 0.417 to 0.404). Without seed 25 (0.722) the mean is 0.458.
7. OTHER: train and test cues are disjoint, every suite builds a fresh organism, and eval noise is shared across arms. The stiff clamp raises observed-site |w_P| from 2.07 to 4.67 and cuts phase deviation from 0.067 to 0.009
   rad, so it also rescales organ drive about 5x on observed pairs. The reciprocity mechanism is not isolated (PREREG
   disclosures 2 and 4 already say so). The Lean file has no sorry and is not imported.

## Punch list

- P2-1: Record the primary as a registered FAIL (3/5) without rounding up. The failing seeds miss by 2 and 1 trials of 144,
  and the mean against the floor is unresolved (p about 0.08). Say the floor is neither met nor excluded at n=5.
- P2-2: V09_BEATS_V06_G2 4/5 is a thin pass. Two seeds pass by 2.6 trials, seed 24 is -0.267, and the mean paired difference
  is +0.107 +/- 0.073 SE (p about 0.11). Do not cite "beats the plain organ".
- P2-3: analysis.json retains the unguarded GEN_G2_BEATS_DIGITAL=true (5/5). It is not citable. The digital baselines score
  below chance on G2 (KV 0.010, reservoir 0.067), and the no-replay and random-replay controls score 0.078 and 0.083. The
  BEATS_EQUAL_STORAGE_G2 and CONSOLIDATION_EFFICACY_G2 margins are therefore non-discriminating beyond the 0.40 floor.
- P2-4: The R5 failure under the organ-only read is structural. The same trained net revises under vote_fam (new-rule 0.62,
  at least 0.70 on 3/5) and not under the organ read (0.17). The PREREG reason ("the gate blocks it") is wrong. Cite the
  trade-off, not a capacity result. R6 is unchanged (no chaining mechanism).
- P2-5: Attribution. Cite the read effect (+0.133, 5/5, identical training) as clean. Cite the body effect (+0.118, 3/5) only
  as confounded with learning dynamics (EP write rates and observed-site amplitude). There is no clamp x1 + organ read cell,
  so "clamp necessary" and "reciprocity mechanism confirmed" are not supported.
- P3-1: random-replay ends with T exactly 0 on all seeds and suites (the cold commit rejects every random-label sleep), so it
  is equivalent to no-replay. It tests "T learned versus none", not replay-label content.
- P3-2: ARCHIVE_DISCONNECTED is vacuous under the organ read (respond never reads the archive).
- P3-3: Retention: the candidate's A_after_B of 0.853 equals v0.8's own registered 0.858. The "+0.106 over v0.8" arises
  because the paired v0.8 comparator was weak on these seeds (0.747). Do not cite it as improved retention.
- P3-4: R2 with a 6-cue shuffled control (SD about 0.18) is noise-exposed under the all-5-seeds rule.
- P3-5: The organ read is T plus the quenched-register pathways (quench -4, not removal). With T=0 (no-replay) it still scores
  A 0.65, B 0.47; only the held-out G2 (0.078) is clearly T-driven.

## Citable summary

On fresh seeds 21-25 in W1, the v0.8 learner in a x16-clamp body with an organ-only read scored G2 0.511 (per seed
0.389, 0.465, 0.583, 0.396, 0.722) against KV 0.010, reservoir 0.067, frozen 0.239 and shuffled 0.197. The registered PRIMARY
(G2 at least 0.40 and +0.15 over digital) passed 3/5 and therefore FAILED. G1 0.981 passed 5/5 on every G1 token. R2 (seed
22), R4, R5 and R6 failed. Descriptively, the organ read lifts G2 by +0.133 over the vote read on the same trained net (5/5).
KV beats the organism on A, B and A24 (0.97 vs 0.50). Claim ceiling: Rung 0, this organism, W1, these splits.
