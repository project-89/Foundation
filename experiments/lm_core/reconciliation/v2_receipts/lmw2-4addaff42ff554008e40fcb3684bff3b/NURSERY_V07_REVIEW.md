# Independent software review — NURSERY_V07_TWO_SYSTEM

Work `lmw2-4addaff42ff554008e40fcb3684bff3b`, candidate `9ab55bc62e5b6209b68bb03a9ac815e651469a65ae9e1033bcaab144a9b94349`.
Review checkout `/Users/parzival/workspace/foundation-review-v07` at `822f6702`. Scratch/reruns under
`.../scratchpad/review_v07/rr/`. Checkout was not modified.

## Verdict: **PASS**

No custody/reproducibility failure, no miscomputed verdict token, and no harness defect that invalidates the
registered outcome. One real, partly-exploited scope/interpretation problem was found (`GEN_G2_BEATS_DIGITAL`,
P1 below) and several substantive but already-anticipated caveats. None meets the brief's FATAL bar.

## Attack outcomes

1. **CUSTODY_REPRODUCIBILITY — resisted.** `sha256`/byte-counts of `analysis.json` (35232B), `gate.log` (3241B),
   `result.json` (214750B), `timing.json` (2308B) in the checkout match `program/living_mind/work_objects/.../candidate/9ab55bc6....json`'s `content_inventory` exactly, and match the git blobs at HEAD (`git ls-tree HEAD ...` = same blob ids as `content_inventory[*].git_blob`); the candidate's `prepublication_commit` `4166a6d4` is an ancestor of checkout HEAD. Located and used the exact pinned research interpreter (`cpython-3.12.11`, numpy 2.2.6, sha256 `7b83f8c5...` matching `run_exact_python.sh`'s pinned hash). Reran `analyze_2s.py --result artifacts/v07_registered/result.json` from a copy of the tree (`rr/src/nursery_gate_v0`): `analysis.json` reproduces **byte-for-byte** (`diff` empty), and the tool's stdout reproduces the receipt's recorded stdout **byte-for-byte** (2691 bytes, sha256 `c8787d4f...`, matching `RUN_NURSERY_V07_TWO_SYSTEM....operational.json`). Reran the cheap jobs (`kv-equal-bytes`, `reservoir`, seed 1, all 3 roles: 6 rows) and the two medium jobs (`v07-no-replay/native/2`, 475s; `v07-two-system/frozen/5`, 380s) via `gate_2s.py`: all 8 rows are **field-exact** (full dict equality) against the registered `result.json`. Did not run the multi-hour native arms (not needed; everything else passed).
2. **VERDICT_ARITHMETIC — resisted.** Read every formula in `analyze_w1.py` (`r2_ok`, R4/R5/R6, `GEN_G1`/`GEN_G2` at
   the 0.40 floor + 0.15 margin) and `analyze_2s.py:48-54` (`CONSOLIDATION_EFFICACY_*`, `BEATS_EQUAL_STORAGE_*`,
   `ARCHIVE_DISCONNECTED`) against `PREREG_2S.md`'s criteria table and against the canonical thresholds in
   `GATE_SCOPED_v0.md:101-105,117-121`: all match exactly, including the `>= 4/5` seed rule and the `0.40` floor.
   The `two_system.*_seeds` counts (e.g. `BEATS_EQUAL_STORAGE_G1_seeds: 3`) sum the per-seed booleans correctly.
   Byte-exact rerun (attack 1) is independently dispositive: identical frozen code + identical custody-bound input
   cannot yield a different token.
3. **R2_REGRESSION_DIAGNOSIS — resisted as a defect claim; genuine seed-dependence confirmed.** `result.json`
   `config` blocks for pilot 2 (`artifacts/dev/pilot2_seeds101_102/result.json`) and the registered run are
   byte-identical except for the `seeds` list — no setting drifted. Per-seed bandit `A_after_A` for
   `v07-two-system` (0.674, 0.528, 0.854, 0.847, 0.444, seeds 1-5) correlates at **r=0.966** with `v07-no-replay`
   (which shares the FAST register/addressing subsystem but has sleep disabled) and r=0.873 with
   `v07-random-replay`, but only **r=0.521** with `v06-organ` (no register-carving; flat 0.92-0.97 on the *same*
   seeds/harness). This localizes the regression to the FAST addressing mechanism, not the harness or the
   replay/consolidation mechanism. Per-cue accuracy on the bad seeds shows collapse concentrated on 1-2 specific
   cues (seed 2, cue 4: 0.0; seed 2 and seed 5, cue 2: 0.125) rather than uniform degradation, consistent with a
   register-conflation event. Direct check: computing clean (noise-free) pairwise cue-code cosine similarity for
   each seed's 6 A-cues shows dev-tuning seeds 101/102 had comfortable margin under `theta_new=0.5` (max pairwise
   0.328, 0.349), while registered seed 5 has a clean-code pair at **0.549** and seed 1 at **0.527** — *above* the
   frozen addressing threshold even before any presentation noise, a near-collision the 2-seed dev sample never
   hit. Conclusion: the R2 miss is a real property of a threshold tuned on an unrepresentatively easy 2-seed
   sample (`learners_2s.py:84-104` `address()`, theta_new=0.5), not a harness/config/seed-mapping bug.
4. **PHYSICS_LEARNING_CORRECTNESS — resisted.** `self.archive` is referenced only in `__init__`, the mismatch
   invalidation branch (`learners_2s.py:172`), `_archive()` (181-183), `slow_accuracy()`/`sleep()` (223-276, called
   only between days) and `state()` (280, diagnostic) — never in `respond()` (189-219) or the action-selection path
   of `episode()` (113-178). Cold commit restores `T` by a plain `org.T = T0` snapshot copy-back (exact by
   construction, line 275). Replay (`sleep()`, 238-276) draws a register address uniformly, then an entry uniformly
   within that address's bucket — "balanced over addresses" exactly as `DESIGN.md` §4 states. Confidence gating
   (`tau_conf=0.85`) and exclusive arbitration match `DESIGN.md` §5 (novel cues always answered by the organ at
   eval, `respond():210-217`, no confidence gate at eval as designed). Ran `smoke_2s.py` from the reviewer's copy:
   all 6 checks pass, including "archive disconnected: emptying the archive leaves every answer byte-identical"
   and "a rejected sleep restores T exactly."
5. **ARM_FAIRNESS_AND_LEAKAGE — resisted.** Recomputed `plastic_bytes_2s()` (`gate_2s.py:54-60`) independently:
   couplings touching hidden = 1040 bonds × 16B = 16,640B; `T.size` × 16B = 1920×16 = 30,720B; archive = 128 × 264B
   = 33,792B; **total = 81,152B**, `kv_capacity_entries = 81152 // 264 = 307` — both match the registered config
   exactly. The archive's per-entry charge (264B, `KV_ENTRY_BYTES`) is the same formula used for a KV entry and, if
   anything, overcounts the archive's true payload (16 float64 phases + 16-bool mask + 2 small ints), which only
   *grows* the KV baseline's entry budget — favors the baseline, not the candidate. `world1.py:112-122`
   (`make_factor_world`) builds `train`/`test` as a fixed, disjoint partition of the 16 combinations computed once
   per seed and never touched again; each suite (bandit/ladder/G1/G2/chain) builds a **fresh** organism/learner per
   `build(arm, role, seed, tag)` with a distinct `tag`, so no archive/register state crosses between a G1/G2
   "test" cue and any training or other-suite archive — no leakage path exists structurally. `random-replay`
   genuinely draws `int(srng.integers(4))` for the replayed action (`learners_2s.py:256`), independent of the
   archived action.
6. **DEV_SEED_HYGIENE_AND_PRIOR — resisted.** Grep of all `artifacts/dev/**` logs and `result.json` configs finds
   only seeds 101, 102, 103 anywhere in dev; no seed 1-5 value appears. `PREREG_2S.md`/`DESIGN.md`/`gate_2s.py`/
   `learners_2s.py`/`analyze_2s.py` were frozen at commit `f8573037` (2026-09-28 02:40:38); zero commits touch
   `experiments/lm_core/nursery_gate_v0/two_system/*.{py,md}` between that freeze and the registered-run commit
   `4166a6d4` (11:35:00, ~9h later); `f8573037` is a confirmed git ancestor of the work-spec's `authority_commit`
   `84341f1f`. Stated-prior probabilities compare to outcomes as: R2 (P=0.8) misses badly (fails, see attack 3);
   R4/R5/R6 (P≤0.2) correctly predicted fail; GEN_G1 (P=0.7) and CONSOLIDATION_EFFICACY_G1 (P=0.6) pass, exceeding
   the stated confidence; GEN_G2/CONSOLIDATION_EFFICACY_G2/BEATS_EQUAL_STORAGE_G2 (P≤0.1) correctly predicted fail;
   ARCHIVE_DISCONNECTED (P=0.9) passes; BEATS_EQUAL_STORAGE_G1 (P=0.25) fails narrowly (3/5, needs 4/5).
7. **PRIOR_ART_COVERAGE — resisted.** `PRIOR_ART.md` positions this run correctly against `LM-ARCHIVE-REPLAY`'s
   `next_obligation` and `LMHYP-0012`/0009/0010 by name, cites `RetentionPlasticity.lean`, the LT-181 K_fast/K_slow
   production-failure story, and Flash/MNEME, and self-corrects its own citation errors in place (e.g. "correction:
   only kv-equal-bytes actually passes R5/ladder"). §8 "Completeness critique" honestly flags unread high-impact
   sources (MNEME/Flash-archive product spec) and unverified claims (the LT-181 story, cited only via a survey, not
   re-opened at primary sources). No in-tree result was found that the design/interpretation contradicts.
8. **SCOPE_OVERCLAIM_AND_INTERPRETATION — exploited (partial, see P1/P2 punches).** `CONSOLIDATION_EFFICACY_G1`
   passing 5/5 is arithmetically real (candidate beats no-replay/random-replay by ≥0.15 and clears the 0.40 floor)
   but does **not** mean the two-system organism generalizes well in absolute terms: its own `G1_heldout` mean
   (0.733) sits well below `v06-organ` (0.946) and `no-arbitration` (0.900) — exactly the caveat `PREREG_2S.md`'s
   own "descriptive expectations" flagged in advance, so not a surprise, but easy to lose in a headline "G1 pass."
   `GEN_G2_BEATS_DIGITAL` (5/5, present in `analysis.json` though not one of the three headline v0.7 falsifier
   tokens) is a below-chance-comparison artifact: candidate mean `G2_heldout` = 0.2722, only 0.022 above the 0.25
   chance level (one seed, 0.208, is *below* chance), while `kv-equal-bytes` (0.0069) and `reservoir` (0.0333) are
   themselves catastrophically below chance. "Beating" two below-chance baselines while sitting at chance is not
   generalization evidence — see P1.

## What the registered evidence supports

- The candidate's FAST register system plus SLOW replay-consolidation causally improves G1 generalization over
  matched no-replay/random-replay ablations, clearing the 0.40 floor on 5/5 seeds (`CONSOLIDATION_EFFICACY_G1`).
- Archive is genuinely disconnected from action-time behavior on every seed (`ARCHIVE_DISCONNECTED`, code-reviewed
  and smoke-tested, not just asserted).
- Basic Gate rungs (R2 bandit learning, R4 retention, R5 revision, R6 transfer) all **fail** for the candidate at
  the `all-5-seeds` bar; R2's failure traces to real seed-sensitivity of a threshold tuned on only 2 dev seeds.
- The candidate does **not** reliably beat an equal-byte exact digital store on G1 (`BEATS_EQUAL_STORAGE_G1`
  fails, 3/5 not 4/5) and never approaches genuine G2 (phase-addition) generalization — `GEN_G2` fails 0/5, and the
  candidate's G2 performance is statistically indistinguishable from chance.
- This is Rung 0, development evidence, scoped to this organism/world/splits, exactly as `PREREG_2S.md`'s claim
  ceiling states. No capability, growth, substrate-advantage, retention-over-time, or physical-law claim is
  supported, and none of the registered tokens exceeds that ceiling.

## What it does not support

- That the two-system organism generalizes competitively with simpler alternatives (`v06-organ`, `no-arbitration`)
  in absolute terms — it does not, on G1, by a wide margin.
- That the organism shows any G2 (compositional phase-addition) generalization — it is at chance.
- That consolidation is reliable/robust — R2/R4/R5/R6 all fail, and the one clean positive result
  (`CONSOLIDATION_EFFICACY_G1`) is a *relative* effect against weak in-architecture controls, not an absolute
  capability demonstration.
- `GEN_G2_BEATS_DIGITAL` must not be cited on its own as evidence of digital-beating generalization; it documents
  that KV/reservoir anti-generalize on G2, not that the candidate generalizes.

## Punches

- **P1-GEN_G2_ARTIFACT** (P1): `GEN_G2_BEATS_DIGITAL` (`analysis.json` `arms.v07-two-system`, computed at
  `analyze_w1.py:86-89,100-101`) passes 5/5 purely because `kv-equal-bytes` (mean G2_heldout 0.0069) and
  `reservoir` (0.0333) score *below* the 0.25 chance level, while the candidate's own G2_heldout (mean 0.2722) is
  statistically indistinguishable from chance. `PREREG_2S.md`'s stated principle — "the absolute 0.40 floor is the
  W1 lesson: a comparison arm scoring below chance must not manufacture a pass" — was applied to
  `CONSOLIDATION_EFFICACY_*`/`BEATS_EQUAL_STORAGE_*` but not retrofitted onto this token, which is carried over
  unchanged from W1's `analyze_w1.py`. Any downstream summary must not cite `GEN_G2_BEATS_DIGITAL` as evidence the
  candidate generalizes on G2.
- **P2-R2_THIN_PRIOR** (P2): R2 (all-5-seeds bandit learning) fails for the candidate (2/5) against a stated prior
  of P=0.8, the largest miss in the stated-prior table. Root cause (attack 3): `theta_new=0.5` was frozen from only
  2 dev seeds whose A-cue codes had a comfortable similarity margin; at least seeds 1 and 5 of the registered 5
  contain clean-code A-cue pairs (cosine 0.527, 0.549) already above that threshold before noise. A 2-seed dev
  sample is too thin to have exposed this.
- **P2-G1_ABSOLUTE_CAVEAT** (P2): `CONSOLIDATION_EFFICACY_G1` passing must be read as a relative (vs. matched
  ablations) result only — the candidate's absolute G1_heldout (0.733) is well below `v06-organ` (0.946) and
  `no-arbitration` (0.900). `PREREG_2S.md` states this expectation in advance; it must survive into any decision
  write-up rather than being smoothed into an unqualified "G1 pass."
- **P3-BEATS_STORAGE_CLOSE** (P3): `BEATS_EQUAL_STORAGE_G1` fails narrowly (3/5 seeds meet the per-seed margin,
  needs 4/5) — worth stating as a close miss, not a defect.
- **P3-ARCHIVE_BYTE_ITEMIZATION** (P3): the archive's 264B/entry charge does not itemize the stored boolean mask or
  register id separately; not exploitable (it can only inflate the candidate's charged footprint, which grows the
  KV baseline's budget), but `DESIGN.md`/`PREREG_2S.md` could state the derivation more explicitly for future
  audits.
