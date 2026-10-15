# Independent software review: LM_SSC_STRUCTURE_SPECIFIC_CAPITAL_REPLAY_D2 (lmw2-79f10c9b..., candidate bb9c1d0c...)

**Verdict: PASS.** The registered token SSC_PARTIAL is reproduced and the custody chain binds. No FATAL defect.
Five caveats (P2-P3) limit interpretation. Nothing in them changes the token.

## What I checked

- **Custody.**
  - The receipt sha256 matches the candidate's focused_receipts entry (c4242c38...).
  - All 6 content_inventory entries match on sha256 and bytes.
  - `git diff abcd6ae3 HEAD` over ssc/*.py, PREREG.md, ssc/dev and nursery_gate_v0 is empty. Code and PREREG are unchanged since the freeze.
  - f23bee74 changes only 3 manifest lines (display_id, question_key, question).
  - The new WorkSpec's prepublication_commit is f23bee74. Receipt authority_commit equals the candidate's clean main seal (3e762cd9).
- **Reproduction.**
  - `analyze_ssc.py` on the registered JSONs reproduces analysis.json byte-for-byte (cmp identical).
  - I re-ran replay_ssc_v03.py for flat-herm seed 2 (native and frozen) under the pinned interpreter. The ssc rows, qc1 rows and fidelity are identical to the registered rows.
- **Verdict arithmetic.** I recomputed the contrasts, T1 and Spearman independently of analyze.py:
  - v0.3: T1 6/6 units, 5/5 seeds each. T2 rho 0.824 over n=90 (permutation p 1e-4).
  - v0.5: T1 1/1 (v05-seg-crm 5/5). T2 rho 0.3266 over n=40, p 0.020, which is below the 0.5 and 0.01 bars.
  - By the PREREG table (T2 v0.5 false, others true) the token is SSC_PARTIAL.
  - Fidelity is true for all 130 jobs.
- **Replacement integrity.**
  - The handoff event 708e5add says attempt 1 was killed after v0.3 and before v0.5, with "no candidate produced, no result read". It names the replacement and states the code, command and PREREG are identical.
  - There is no attempt-1 receipt or artifact in the tree. Only the a2813 WorkSpec and the author handoff exist.
  - Nothing from attempt 1 appears in the candidate. The results are internally consistent with the registered v0.3 and v0.5 populations, and a fresh run reproduces the rows.
  - I cannot prove attempt 1's v0.3 output was unread beyond the producer's statement.
- **Instrument (ssc.py).**
  - The measurement uses its own streams ([seed,61] and [seed,62]). It never touches org.rng or org.C. final_checkpoint_sha256 (which covers the organism RNG state) is in the fidelity check and matches for all jobs.
  - Common random numbers work. Frozen controls are exactly constant across all 14 checkpoints (v0.3 flat: 0.0; dense bodies: -0.232 and -0.247 constant; v0.5: 3.0824 and 0.4089 constant).
  - The nudge is a near-clamp. I patched langevin in scratch and ran flat-herm native seed 2. Phase coherence of L with the target was 0.993-0.996, and of P with the cue 0.984-0.996, at every checkpoint.
  - v0.5 energy is the organism's own energy function with drive excluded and the same mu/g/s/lam. `mu_g_vectors(b)` is called without mu_extra, so mu_extra is correctly excluded.
  - I did not independently measure target reach for v0.5.
  - The nudge (nudge/16 per unit) equals the clamp strength per unit. The "16x" label refers to the argument, not an extra-strong drive.

## Attacks (details in review_fields.json)

1. Custody and reproducibility: resisted.
2. Verdict arithmetic: resisted.
3. Instrument correctness and leakage: resisted, with caveats P2-1 and P3-1.
4. Circularity and confounds: partly resisted (see below).
5. The v0.5 dissociation: exploited in part. The PREREG names only the gaussian-twin; shared-read is a second dissociation (P2-2).
6. Replacement integrity: resisted. There is no formal withdrawal object (P3-2).
7. Prior art and scope: resisted. The claim ceiling is respected.

**Circularity (attack 4).**
- The shuffled control assigns a random consequence per episode (learners.py: `world.outcome_codes[org.rng.integers(...)]`). It is not a consistent wrong mapping.
- Shuffled learners grow couplings but have no cue-to-outcome structure, so their SSC against the true rule stays near 0. Native dSSC is +7.9..+17.8 against shuffled -0.26..+0.68.
- Coupling growth alone therefore does not raise SSC. In v0.5, shuffled coupling_mass rises more than native (+44 vs +24) while SSC does not.
- Coupling_mass shows this. It passes v0.3 T1 for 4/6 bodies (dense and flat) but fails T2 (rho 0.07 and 0.02). It is the opposite of tracking for modular bodies (native -6.7 and -14.5).
- PREREG prediction 5 ("coupling_mass will not track") holds at the T2 level. It is slightly overstated at T1.
- The test that would settle the confound was not run: a learner trained on a consistent wrong mapping. SSC should go negative there. The controls cannot show that.

## Punches

- **P2-1. SSC is aligned with the EP training signal.**
  - The native learner is trained by clamping cue and nudging L to the correct outcome. SSC measures the energy of exactly that clamped configuration (cue and L near-clamped to the target, 99% coherent).
  - Rising SSC under EP learning is close to built in. The "tracks learning" evidence covers EP-style learners only.
  - Non-EP learners, and capability not read through this pair-clamp, are untested.
- **P2-2. The v0.5 T2 failure is a broader dissociation than the PREREG names.**
  - Gaussian-twin native: dSSC +20.5 with dA 0.004.
  - v05-shared-read native: dSSC +5.7 with dA -0.028, a second non-learning arm whose SSC rises.
  - Excluding the twin alone leaves rho 0.43 (n=25), still below 0.5.
  - Only 2 of 4 native arms learn at all, and only seg-crm has a shuffled control. The v0.5 T1 evidence is a single arm.
  - What SSC_PARTIAL supports in v0.5: SSC reads stored structure, and the structure can exist without readout.
  - The twin is included as a run, in line with QC-1's T2 rule.
- **P2-3. Much of the v0.3 T2 (rho 0.82) is between-role separation.**
  - Native vs shuffled and frozen clusters carry most of it. Within natives only (n=30), rho is 0.47, just under the 0.5 bar.
  - T2 as registered is satisfied, but "ranks learning strength" is not shown. "Separates learners from controls" is.
- **P3-1. SSC uses world.rule, so it is a supervised external probe.**
  - It is not an organism-intrinsic readout. This is acceptable for an instrument, and PREREG says so implicitly.
  - SSC is not usable for an organism without the world's rule.
- **P3-2. No formal withdrawal record for lmw2-a2813... .**
  - Withdrawal is evidenced only by the handoff event and the replacement manifest's question text. The a2813 WorkSpec and manifest remain unmarked.
  - The replacement WorkSpec has predecessor_work_spec_sha256 null, so the lineage is textual, not structural.
- **P3-3. Dev overlap is disclosed.**
  - 15 of the 130 registered jobs were seen in dev (seeds 1 and 2) and informed predictions (PREREG §5).
  - The first dev pass used a different noise design and was changed before the freeze. Both facts are disclosed.

## Supports and does not support

**Supports (instrument evidence, rung 0, toy):**
- In 6 v0.3 bodies, SSC separates same-seed EP-native learning from shuffled and frozen controls, 5/5 seeds each.
- It is monotone with learning across the whole 90-run population.
- In v0.5 it separates native from controls in the one learning arm with controls.
- It is not a disguised coupling growth measure.

**Does not support:**
- Any claim that capital is intelligence or capability. SSC rises without accuracy gain in the gaussian-twin and shared-read arms.
- Cross-learner generality (P2-1) or ordering within learners (P2-3).
- Anything beyond the manifest ceiling. LMHYP-0031's capacity statement is untested.
- Any change to canon definitions.
