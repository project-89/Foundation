# Prior art: nursery organism v0.8

Predecessor: v0.7 two-system organism (registered Work `lmw2-4addaff42ff554008e40fcb3684bff3b`,
Decision `fcc3027b`). This is the pre-registration prior-art search the Decision's own "Permitted
next" section requires before any successor two-system registration. It synthesizes a 4-modality
sweep (Lean kernel, foundation-main ledger, parent repo, this session's own verification pass)
against v0.7's three open findings: (1) fragile nearest-key addressing (`theta_new=0.5`, 2-dev-
seed tuning) collided on registered seeds 1/5; (2) exclusive arbitration traded G1 (0.7333 vs
0.900/0.9458) for retention; (3) G2 (held-out compositional rule) never rose above chance under
reward-only learning (0.21-0.33) despite a supervised isolation ceiling of 0.56.

11 of the sweep's most load-bearing citations were reopened directly this session (Lean theorem
bodies, the registered Decision/Review, DESIGN.md's dev log, INTENT.md, GATED_REGISTER_IMPACT, the
w1 dev README, `learners_2s.py`, and the exhaustive negative-result greps) and all checked out as
stated; nothing below was dropped or corrected.

## 1. Verdict first

**Addressing - prior work reshapes the fix, not just gestures at it.** The failure is formally
characterized (crosstalk bounded by off-address coherence mu; mu->1 is total collision,
`AddressedBankInterference.lean`), independently duplicated on a nonlinear substrate
(`MultiwellPhaseMemory.lean`), and empirically re-derived at the exact fault (clean-code A-cue
cosine 0.527/0.549 on registered seeds 1/5 vs a threshold calibrated on dev seeds that maxed at
0.328/0.349, `NURSERY_V07_REVIEW.md`). A genuine collision is *provably* unfixable by any
downstream classifier/threshold repair (`collision_cannot_both_learn`) - the fix must act at write
time, and a structurally collision-free write mechanism already exists unused
(`protectedInnovation`). No capacity theorem covers non-orthonormal/noisy cues, so any retuned
threshold stays empirical, not derived - and the Decision already binds v0.8 to recalibrate on a
"larger, more representative dev-seed sample," naming the 2-seed sample as the defect.

**Arbitration - genuinely greenfield; prior work sets the shape, not the answer.** Exhaustive
keyword sweeps of the Lean kernel and both repos found zero hits for arbitration, vigilance,
triadic, compositional, or graded/confidence-weighted blending as substantive terms. The one
validated escape (F1 gated-read, `GATED_REGISTER_IMPACT`) is explicitly a hard binary control line
and explicitly *not the same object* as soft/attention-style weighting - a confidence blend is an
untested extension of a proven mechanism, not a port of one. v0.7's own dev log already measures
the exact quantitative bar a blend must clear on both axes at once (G1 0.65/0.79 exclusive vs
0.88/0.88 no-arbitration; A-after-B 0.92/0.73 vs 0.62/0.63). A usable confidence signal already
exists in code (organ decode-confidence) but is wired only as a train-time binary gate, never an
eval-time blend weight.

**G2 - prior work substantially explains the failure and rules out several fixes, but supplies no
validated escape under the organism's actual (reward-only, register-competing) conditions.** An
algebraic cancellation identity explains why partial-combination Hebbian/replay accumulation is
pushed *against* the held-out complement (w1 dev README). Heterosynaptic pruning removes this bias
and reaches noise-free held-out 1.0 under supervision, 0.56 under supervised+noise - but has never
once cleared chance under reward-only learning with the register pathway active, across two
organism generations (v06-bind, v0.7). Addressing and G2 are mechanistically decoupled (r=0.966 vs
r=0.521), so fixing addressing should not be expected to move G2. Program-wide, no cue-
addressing/steering result has ever generalized to a novel/uncatalogued target - G2 is the Nursery
instance of a standing, unclosed boundary. One untested alternative surfaces from an independent
substrate's postmortem: explicit factored/additive per-role structure in T, instead of teaching
generalization only via replay of whole episodes.

## 2. Scope searched

**Lean kernel** (`Foundation/Rung0_Substrate/`, 241 files): exhaustive case-insensitive grep for
collision, interference, vigilance, arbitration, familiar, confidence, triadic, binding,
compositional, generaliz(ation), held-out, key, address; ~16 files read in full/substantial part;
zero hits confirmed this session for arbitration/compositional/triadic/vigilance. Not covered: ~40
files matching only as broad false positives (star-chain/Kuramoto files), spot-checked only.

**Ledger (foundation-main `experiments/`)**: `two_system/{DESIGN.md, PREREG_2S.md, PRIOR_ART.md,
DEEP_READ.md, INTENT.md, learners_2s.py}` read in full/substantial part; the registered
Decision/Review for `lmw2-4addaff42ff554008e40fcb3684bff3b` read in full;
`w1/artifacts/dev_w1/README.md`, `v05/artifacts/dev_diagnostics/README.md`, `GATE_SCOPED_v0.md`
(targeted sections); both `NURSERY_CUE_ASSOCIATION_FRONTIER_*` negative-result Decisions and the
CRM-repair Decision read. Not covered: raw `result.json`/`timing.json`/`gate.log`,
`w1/ERRATA.md`'s full body, ~13 uncited `NURSERY_CUE_ASSOCIATION_*` Decisions,
`v03/`/`thesis_capital/` (skimmed, off-topic), `hypotheses/*.json` beyond a targeted grep.

**Parent repo** (`06_intelligence/coherence_lattice/` - confirmed present in this workspace as a
wayfaring-monorepo sibling, correcting the ledger-modality sweep's claim it was "not locally
cloned"): `coherence-lattice-compression/docs/analysis/{GATED_REGISTER_IMPACT, CONTEXT_INFERENCE,
LIVING_MIND_STEERING, N2_SPINE_RESULTS}_2026-07-2x.md`,
`lattice_engine/docs/MEMORY_PRODUCT_SPEC_2026-07-05.md`, `journal/2025-12-22-addressing-test-
report.md`, `journal/theory/2026-02-13-{exp110-compositional-generalization, exp109-shared-vocab-
scaling}.md`, `papers/current/lattice_theory/{amplitude_as_confidence,
canonical_hebbian_reconsolidation_theorem (LT-181)}.md` - all read directly (some in full, some
targeted). Not covered: most of `journal/`/`papers/` beyond these files; no search for parent-repo
documents postdating v0.7's own 2026-09-27 design-stage sweep.

**This session's direct verification** (spot-checks, not a new sweep, marked `verified` inline in
section 3): `AddressedBankInterference.lean`, `AddressedBank.lean`,
`ContinualAssociationControls.lean`, `NullBroadcast.lean`, `RetentionPlasticity.lean` theorem
bodies; `NURSERY_V07_REVIEW.md`/`NURSERY_V07_DECISION.md` in full; `DESIGN.md`'s dev log;
`INTENT.md`; `GATED_REGISTER_IMPACT`; the w1 dev README; `learners_2s.py`; and a rerun of the
arbitration/compositional/triadic/vigilance greps. All matched; none required correction. Not
reopened: `ProtectedInnovationUpdate.lean`, `RegularizedProtectedInnovation.lean`,
`SequentialAddressedLearning.lean`, `NonorthogonalAddressedLearning.lean`,
`NurseryTransactionLifecycle.lean` (existence/naming taken on the sweep's word);
`MEMORY_PRODUCT_SPEC`/`exp110` beyond excerpts.

## 3. Results that prove, disprove, clarify, or limit the question

**Addressing**
- [proves] `Foundation/Rung0_Substrate/AddressedBankInterference.lean:84-134` (lean_proven,
  verified) - off-address crosstalk <= (address count)x(payload amplitude A)x(off-address coherence
  mu); mu=1 is total collision. Formal mechanism behind the v0.7 fault.
- [duplicates] `MultiwellPhaseMemory.lean:200-244` (lean_proven, verified) - same collision
  phenomenon on a nonlinear multiwell-energy substrate, independent of the linear Gram model above.
- [disproves] `ContinualAssociationControls.lean:703-705` (lean_proven; self-marked "unreviewed
  author candidate", toy 2-class substrate; verified) - `collision_cannot_both_learn`: once two
  distinct cues alias to one sensed address, no learner reading only that address can achieve low
  risk on opposite targets for both. Disproves "tune the threshold harder" as a post-hoc collision
  fix.
- [limits] `AddressedBank.lean:14-20,47-53` (lean_proven, verified) - the only addressing-capacity
  theorem covers exactly orthonormal families; header disclaims any bound for overlapping/noisy
  cues. theta_new cannot be derived, only calibrated empirically.
- [proves] `.../lmw2-4addaff42ff554008e40fcb3684bff3b/NURSERY_V07_REVIEW.md:24-38`
  (measured_adjudicated, verified) - registered seeds 1/5 clean-code A-cue cosine 0.527/0.549, above
  theta_new=0.5 pre-noise; dev seeds 101/102 maxed 0.328/0.349. A_after_A correlates r=0.966 with
  no-replay (shares addressing) vs r=0.521 with v06-organ - localizes the fault to addressing.
- [do_not_do] `.../NURSERY_V07_DECISION.md:97-103,183` (registered Decision, verified) -
  `P2-R2_THIN_PRIOR`: 2-seed sample too thin; binding instruction to recalibrate theta_new "against
  a larger, more representative dev-seed sample" before any successor registration.
- [context] `two_system/DESIGN.md:161-167` (dev log, verified) - fragility was visible pre-
  registration: factor cues sharing a half already showed median cosine 0.36/95th-pct 0.55 against
  theta_new=0.5 in Probe 2, but the 2-seed sample didn't trigger it.
- [duplicates] `w1/artifacts/dev_w1/README.md:71-73` - the same numeric signature (~0.5 cosine at
  threshold 0.5) was documented one generation earlier in v0.5's register addressing, never
  propagated into the theta_new freeze.
- [limits] `.../CONTEXT_INFERENCE_2026-07-21.md:84-107` (measured, cited via DEEP_READ.md,
  corroborated in substance) - untrained cosine-argmax matches oracle ceiling to N=16; a trained
  selector does NOT beat it; the real break is query-time cue-noise, worst for correlated/factorized
  keys - exactly v0.7's failure mode.
- [mechanism_available] `ProtectedInnovationUpdate.lean:26-125` (lean_proven, cited) -
  `protectedInnovation` subtracts the projection onto the span of committed cues before writing,
  giving exact orthogonality by construction. Caveat: can be zero when the new cue is already in the
  protected span; committed-cue set must be supplied, not self-organized.
- [do_not_do] `two_system/PRIOR_ART.md:31` (negative_result, confirmed) - deriving the address key
  from settled phase/amplitude state fails at/below chance 3 independent times (fingerprint accuracy
  0.02-0.13 vs 0.125 chance; LDA d' ceiling ~1.0; Flash's own fingerprint cosine 0.947, non-
  discriminating).

**Arbitration**
- [proves] `two_system/DESIGN.md:192-204` (dev pilot 2, verified) - exclusive vs no-arbitration
  trade: G1 0.65/0.79 vs 0.88/0.88; A-after-B 0.92/0.73 vs 0.62/0.63. Reproduced at registered
  scale: mean G1 0.7333 (candidate) vs 0.900 (no-arbitration) vs 0.9458 (v06-organ); mean A-after-B
  0.6375 vs 0.5417.
- [clarifies] `.../GATED_REGISTER_IMPACT_2026-07-21.md:14-18,71-79` (AUDIT, verified) - F1's gate is
  "a hard external control line," explicitly contrasted with attention's soft/learned weighting:
  "the gate is not the same object." A graded blend is a materially different, unvalidated
  mechanism. Also: F1 "converts stability-plasticity into an ADDRESSING problem" once storage is
  segregated - scopes the segregation no-go to write/storage sharing, leaving read-time output
  blending separately open (this scoping is this session's own inference from the audit's language,
  flagged not asserted as settled).
- [context] `two_system/INTENT.md:40-41` (design intent, verified) - "arbitration by confidence,
  familiarity, or precision" was named as an open option before v0.7 chose the
  exclusive/familiarity-only form; a graded form was never built or tested.
- [mechanism_available] `two_system/learners_2s.py:144-159,210-217` (code, verified) - a usable
  confidence signal exists (organ circular-mean decode confidence vs action codes, `tau_conf=0.85`)
  but is wired only as a train-time binary explore/propose gate, never an eval-time blend weight; no
  symmetric register-side confidence exists yet.
- [mechanism_available] `.../amplitude_as_confidence.md:9-33` (core-principle doc, cited) -
  oscillator amplitude as continuous commitment/confidence, with an adaptive threshold (mean -
  0.5*std) replacing a failed fixed 0.7 cutoff. Reusable pattern for a register-side confidence
  signal.
- [mechanism_available] `RegularizedProtectedInnovation.lean:1-137` (lean_proven, cited) - ridge-
  regularized write correction, gain scaling smoothly as lambda/(energy+lambda). Closest existing
  Lean shape to a graded response to novelty, though applied to write gain, not read-time blending.
- [do_not_do] `NullBroadcast.lean:107-125` (lean_proven, verified) -
  `symUpdate_broadcast_null`/`symUpdate_globalScalar_null`: any bond-symmetric or single global-
  scalar gating signal on an antisymmetric eligibility trace has exactly zero projection onto the
  trainable subspace. Binds any confidence value gating a WRITE to be delivered per-
  site/differenced.
- [do_not_do] `nursery_gate_v0/v04/DESIGN.md:75-84` (dev pilot, rejected design) - module-scoped
  WRITE-only gating failed to segregate even under oracle addressing, because reads were ungated.
  Gating must act on the read/settle path.
- [mechanism_available] repo-wide grep, this session (negative_result) - no prior mechanism for
  confidence-weighted/graded/soft arbitration exists anywhere in either repo. The only tested
  alternative to exclusive arbitration is the binary "read both always" ablation.

**G2**
- [proves] `w1/artifacts/dev_w1/README.md:62-72` (dev diagnostic, verified) - off-structure T
  entries output the training-correct code rotated by (f1*d1+f2*d2)*pi/2; sum over all 16 combos of
  e^{i(f1*d1+f2*d2)pi/2} = 0 unless d1=d2=0 (mod 4), so training-only accumulation equals *minus*
  the held-out complement. Any G2 fix must break this cancellation, not just add replay volume.
- [limits] `w1/artifacts/dev_w1/README.md:74-89` (dev diagnostic, verified) - heterosynaptic pruning
  (kappa_T=0.04) fixes G2 under SUPERVISION: noise-free decode held-out 1.0; with Langevin noise,
  held-out rises to 0.56 (still rising at largest tested budget). Sets a ~0.56 ceiling under best
  conditions.
- [proves] `w1/artifacts/dev_w1/README.md:91-119` + registered Decision (verified) - under reward-
  only learning with register competition, G2 held-out never clears chance in any tested variant
  across two organism generations (v06-bind 0.04-0.17, registered v0.7 mean 0.2722).
- [clarifies] `.../NURSERY_V07_REVIEW.md:23-30` (verified) - addressing failure (r=0.966 with no-
  replay) and G2/consolidation failure are mechanistically decoupled; `CONSOLIDATION_EFFICACY_G1`
  passed 5/5 despite R2 failing 2/5. Diagnose separately.
- [limits] `.../LIVING_MIND_STEERING_2026-07-20.md:78-98` and `N2_SPINE_RESULTS_2026-07-20.md`
  (measured, verified) - every validated cue-steering result works only for catalogued targets
  ("steering toward a novel target basin never catalogued" is not available); the one organ built
  for novel completion (N2-SPINE) does not fire. G2 is this program-wide boundary, not Nursery-
  specific.
- [do_not_do] `.../NURSERY_V07_DECISION.md:90-96` (registered Decision, verified) -
  `GEN_G2_BEATS_DIGITAL`'s 5/5 pass is a below-chance-baseline artifact (kv-equal-bytes 0.0069,
  reservoir 0.0333, both under 0.25 chance) and must never be cited as G2 evidence. Same artifact
  occurred once before in W1 (see section 5).
- [duplicates] `.../exp110-compositional-generalization.md:1-83` (EMPIRICALLY_SUPPORTED, different
  substrate, cited) - an unrelated word-trajectory substrate independently confirms monolithic per-
  item representations don't support compositional generalization; proposes an untested factored
  fix, K = K_base + K_role1(x) + K_role2(y) + ....
- [clarifies] `NonorthogonalAddressedLearning.lean` (lean_proven, cited) -
  `addressedDeltaUpdate_order_defect`: overlapping-cue writes depend on write order. Replay
  order/interleaving into T is a first-class variable v0.7 never swept (only volume/rate).
- [limits] `two_system/DESIGN.md:186-190` (dev log, verified) - replay-volume sweep: G2 held-out
  moved only 0.22->0.35 across 96->288 replays/sleep, saturating under the 0.40 floor. More replay
  alone will not close the gap.

## 4. Mechanisms available

**Use:** organ decode-confidence (`learners_2s.py`, already measured: trained-cue median 0.96 vs
novel-cue 0.72-0.74) as the organ-side blend term, extended from train-time gate to eval-time
weight · amplitude-as-confidence adaptive threshold (mean - 0.5*std) as the pattern for a new
register-side confidence signal · `protectedInnovation`-style orthogonalized write for register
carving, preventing collision structurally rather than gating admission by a fixed cosine cutoff ·
heterosynaptic pruning (kappa_T=0.04), already implemented - keep as the G2 mechanism; the open
problem is making it fire under reward-only + register competition, not replacing it · CRM
running-mean keys, already ported - keep (fixes presentation-noise volatility; does not by itself
fix cross-cue collision).

**Decline:** trained/learned addressing or arbitration selector network - twice-confirmed not to
beat untrained cosine/argmax (CONTEXT_INFERENCE's LS-gate; two independent
CUE_ASSOCIATION_FRONTIER failures) · deriving addressing keys from settled phase/amplitude state -
3x-confirmed dead end, also a different substrate (token LM) with no local analogue here ·
`RegularizedProtectedInnovation`'s lambda-interpolation applied literally to write gain - the
shape is reusable for a graded blend, but the mechanism governs writes, not reads; do not port
unmodified · `NurseryTransactionLifecycle`'s generic CAS model - clean but adds overhead beyond
what v0.8's two commit gates need; decline unless a concrete bug appears · factored/additive T
structure (K_role decomposition) - promising but never implemented or measured anywhere in the
program; treat as an exploratory pilot, not a registration requirement.

## 5. Duplicates and near-duplicates

- `AddressedBankInterference.lean` (linear Gram collision) and `MultiwellPhaseMemory.lean`
  (nonlinear energy-landscape collision) independently formalize the same phenomenon on different
  substrate models.
- v0.7's registered R2 collision (cosine ~0.5 at theta_new=0.5) duplicates a numeric signature
  already documented one generation earlier in v0.5's register addressing, never propagated into the
  theta_new freeze.
- `GEN_G2_BEATS_DIGITAL`'s below-chance-baseline artifact occurred identically twice - once in W1
  (organ alone, `w1/ERRATA.md` item 3), once in registered v0.7 - the same unfixed token, inherited
  unchanged by `analyze_2s.py` from `analyze_w1.py`.
- The SL-oscillator G2 failure is independently duplicated on an unrelated word-trajectory K-field
  substrate (`exp110`) - two substrates, same root cause (no shared structural substrate for novel
  inputs to flow through).
- Two independent `CUE_ASSOCIATION_FRONTIER` (v1.1, v1.2) attempts at a trained arbitration/read
  head both failed on a related shared-carrier substrate, corroborating "a learned selector does not
  beat untrained cosine" from a second angle.
- `NURSERY_MULTIWELL_APPEND_RECALL_V2` duplicates the general caution that write/storage integrity
  does not imply read/retrieval success - the same dissociation v0.7's `ARCHIVE_DISCONNECTED` check
  guards against, on a different design.

## 6. Do-not-do constraints

1. Never assume a post-hoc threshold/classifier repair can rescue a genuine address collision -
   prevent aliasing at the write step (`collision_cannot_both_learn`).
2. Never derive an addressing/archive key from settled phase/amplitude state - 3x-confirmed dead end;
   keep literal-cue-identity keys.
3. Never cite `AddressedBank`'s orthonormal capacity bound for non-orthonormal/noisy cues; no such
   theorem exists - calibrate theta_new empirically, on many seeds.
4. Never gate an eligibility trace or weight-update signal with a bond-symmetric or single global
   scalar - including a confidence value, if it ever gates a WRITE (not just a read-time blend).
   Deliver per-site/differenced (`NullBroadcast`).
5. Never fold FAST and SLOW storage into one shared carrier with a continuous/soft gate - segregation
   is the only retention/plasticity escape; a graded blend must combine the two systems' OUTPUTS,
   never merge their couplings.
6. Never gate only the WRITE path while leaving READ unconditional (v0.4's rejected design) - gating
   must act on the read/settle path.
7. Never spend v0.8 effort training a new addressing or arbitration selector network from scratch -
   twice-confirmed not to beat the untrained baseline.
8. Never read a `GEN_G2_BEATS_DIGITAL`-style pass as G2/compositional-generalization or substrate-
   advantage evidence - happened twice already; guard this explicitly if rerun.
9. Never credit write/storage integrity (archive non-erasure, cold-commit restore) as evidence that
   cue-driven read/retrieval works - measure retrieval directly, per address.
10. Never expect an addressing or arbitration fix, by itself, to move G2 - mechanistically decoupled
    (r=0.966 vs r=0.521), and no cue-steering mechanism in the program has ever reached a
    novel/uncatalogued target.
11. Never assume more replay volume alone closes the G2 gap - already swept and saturates well under
    the 0.40 floor.
12. v0.7's own inherited 14-item do-not-do list (`two_system/PRIOR_ART.md:98-111`) carries forward
    unchanged, not restated item-by-item here - none of it was violated or retired by the v0.7
    registered run.

## 7. Consequences for the design

**Addressing.** Primary candidate: orthogonalize new register writes against the span of already-
committed register cues at carve time (protected-innovation pattern), removing collision
structurally instead of gating admission by one fixed cosine cutoff. If nearest-key cosine is kept
as the addressing rule (with or without orthogonalized writes as a supplement), theta_new must be
recalibrated on far more than 2 dev seeds - the Decision's own binding instruction. Recommend >=8
dev seeds spanning both easy and adversarial (high pairwise-cosine, factor-sharing) cue families,
with the threshold set from the full empirical pairwise-cosine distribution across seeds, not
order-statistic point estimates from 2. Keep literal-cue-identity keys; do not train a selector.

**Arbitration.** Build a genuine confidence-weighted read-time blend: extend the organ's existing
decode-confidence signal to eval time, add a symmetric register-side confidence (key-match margin
via an adaptive amplitude-style threshold, not a fixed cutoff), and mix the two pathways' already-
settled answers by these weights. Never merge underlying storage/couplings. If the blend weight
ever also modulates a learning update, deliver it per-site, not as one scalar. Target: G1 held-out
materially above exclusive arbitration's 0.7333 (approaching no-arbitration's 0.900) while
retention (A-after-B) stays near exclusive's 0.6375, not regressing toward no-arbitration's 0.5417
- beat the registered tradeoff on both axes at once, which no prior design in this lineage has
attempted.

**G2.** Do not expect the addressing or arbitration redesign to move G2; budget it as an
independent problem with its own ablations. Primary lever: diagnose why heterosynaptic pruning
(already correct under supervision) fails to fire once reward-only learning and register
competition are reintroduced - this is the open mechanism gap, not pruning itself. Secondary
lever: treat replay order/interleaving (not just volume/rate) as a swept variable, per the proven
write-order dependence for overlapping cues. Consider piloting an explicit factored/additive T
structure (K_role decomposition) as a structurally distinct, currently untested alternative, kept
separate from the registration-track design so a null result there does not block v0.8's core
registration. If a digital-baseline G2 comparison is run, preregister the below-chance-baseline
guard explicitly.

**Dev protocol.** Use >=8 dev seeds (not 2) for any threshold calibration, chosen to include
adversarial/high-similarity cue sets, and report the full cross-seed similarity distribution, not
just percentile point estimates. Run addressing, arbitration, and G2 probes as separate,
independently-seeded ablations before combining them in the full organism, given the decoupling
evidence. Preregister the `GEN_G2_BEATS_DIGITAL` below-chance-baseline guard and the
`CONSOLIDATION_EFFICACY_G1`-style absolute-performance caveat up front rather than adjudicating
post hoc, since both artifacts have now recurred once already.

## 8. Completeness critique

This document is itself a synthesis of a synthesis: most parent-repo and ~30 of the ~40 keyword-
surfaced Lean files were not independently reopened this session, and several load-bearing numbers
(G2 mechanism identity, addressing collision cosines) trace through one hop of citation (v0.7's
own `DEEP_READ.md`/`PRIOR_ART.md` quoting parent-repo docs verbatim) rather than this session re-
deriving the arithmetic from raw `result.json`. Where this session did reopen a source directly
(11 items, section 2), everything held up unchanged - evidence the underlying sweep was careful, not
proof every uninspected citation is correct. Specific known gaps: `w1/ERRATA.md`'s full body and
~13 uncited `NURSERY_CUE_ASSOCIATION_*` Decisions were never opened (could contain additional
precedent); raw `result.json`/`timing.json` were never opened directly (all per-seed numbers trace
through the Decision/Review's own re-derived tables, a verified secondary source);
`STAGE1_RESULTS.md`/`MIND_GAP_MAP.md` were cited only via `PRIOR_ART_W1_POSTREG.md` quotes, never
opened directly, in either the source sweep or this session; this session's own inference that
`RetentionPlasticity`'s no-go binds write-sharing but not read-time output blending is an
interpretation of `GATED_REGISTER_IMPACT`'s language, not a claim any cited document states in
those terms, and should be checked against the theorem statement itself before being load-bearing
in a preregistration. No file outside this document was modified to produce it; this was a read-
only search plus one new write.


## Addendum (2026-09-29, builder): two in-tree results the sweep missed

- **[limits] `docs/DG_KEY_ENCODER_PREREG_2026-07-06.md`; verdict commit `062cd398` DG-FAILS-INFO-ABSENT (frozen).**
  - A dentate-gyrus pattern-separation key encoder (expansion, sparsification, orthogonalization) was applied to the
    substrate's SETTLED readout fingerprint. Even the supervised upper bound could not separate keys: d′ ≈ 1.0,
    accuracy 0.092, below chance.
  - The information is absent after settling, and the problem was relocated upstream to the raw input.
  - Consequence for v0.8/v0.9: any expansion or pattern-separation stage must act on the RAW observed cue, not on the
    settled state. That is consistent with §6 item 2 and with v0.8's literal-cue archive.
- **[clarifies] `docs/ERRATA_2026-07-09.md` E4.** The claim "neurogenesis buys nothing" is WITHDRAWN. The current
  token is `GROWTH-HELPS(coarse) / PLACEMENT-UNRESOLVED`: weak positive evidence that growing units helps
  separation, with where to place them unresolved.
