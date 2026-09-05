# IL-01 exact source attack — FATAL: frozen verifier failure

Date: 2026-09-05 UTC. Reviewer: `fresh-lm-core-contract-referee`, provider
`openai`, native session
`20260905T095557Z-fresh-lm-core-contract-referee-0b30c0bb`.

**Verdict: FATAL for acceptance of this authoring result.** The sole owner
build succeeds, but the unchanged required verifier fails before its all-owned
transitive axiom audit can run. This is incomplete verification caused by a
frozen instrument defect, not a refutation of the liveness statement. No
corrected recheck, verifier edit, proof edit, compiler invocation, canonical
qualification, native Candidate, v2 Review/Decision, registry acceptance, or
scientific/capability credit is performed or granted by this report.

The mandatory attack instruction was: **“a review that finds nothing is a
FAILED review.”** The reviewer can return FATAL and does so for the real
blocking defect below. An additional mathematical defect is not invented to
make the finding sound stronger.

## Exact object and review custody

- Candidate commit: `734b77b9eb8ba08db0d82a61b5c091ebb75d628a`.
- Candidate tree: `117faa9597b0b929d445ff16620e191603c84686`.
- Work: `lmw2-c8b415d9a39bacbb4b9d8f4bc9bc60db`.
- WorkSpec: `fc2fd64ca442697739951315456122940c4ab4eb7ad29f8d97d116cab7e4d315`.
- Owner: `Foundation/Rung0_Substrate/SquareChainLearningLiveness.lean`, 967
  lines, SHA-256 `251e5199bf947c43a736c4479ba35fc89832bd9d3c8c0357a1f153854b64428e`.
- Review worktree: `/private/tmp/foundation-il01-source-review.Mle0jw/worktree`;
  branch `codex/il01-source-review-20260905`.
- Sole review write lease:
  `experiments/lm_core/formalization/il01_learning_liveness/reviews/EXACT_SOURCE_REVIEW_2026-09-05.md`.

The candidate was clean when inspected. Its Foundation subtree differs from
the frozen inherited tree `960c426324c2e8c8c9bcbf074d962ac88ef1a4f6` only by
addition of the sole owner. The owner is byte-identical to both final call 008
and 009 source snapshots. The reviewer read all owner source, all six literal
contract groups, PREREG, authoring manifest, actual WorkSpec, all-owned audit,
and fixed-mode runner. Required repository, Living Mind, research, judgment,
and review-gate instructions were read. The inspected historical narrative
was not treated as mathematical or lifecycle authority.

This is the one independent branch-local source attack, not the fused final
integration gate. All Lean/Lake results below are retained authoring evidence;
the reviewer made zero compiler, build, audit, test, or helper invocations and
did not copy or modify a Lean cache. Reading toolchain source to diagnose name
resolution is not an alternate verifier.

## F1 — the frozen all-owned auditor cannot elaborate

Location: `experiments/lm_core/formalization/il01_learning_liveness/axiom_audit.lean:27`.
The return type of `audit` is written as `_root_.Lean.MetaM _root_.Nat`.
The pinned `leanprover/lean4:v4.31.0-rc1` runtime defines the real constant as
`Lean.Meta.MetaM` in `Lean/Meta/Basic.lean:564`, inside namespace `Lean.Meta`.
At line 2803, `export Meta (MetaM)` adds the alias `Lean.MetaM`; it does not
create a declaration with that name.

The same runtime's `Lean/ResolveName.lean:154` implements `resolveExact` by
removing the `_root_` prefix and checking a declaration or private declaration.
It does not consult aliases there. After this fails, the fallback at line 211
consults aliases using the original name `_root_.Lean.MetaM`, which does not
match the exported alias `Lean.MetaM`. These runtime files were read at
`/Users/parzival/.elan/toolchains/leanprover--lean4---v4.31.0-rc1/src/lean/`.

The exact retained final audit log, `attempt/invocations/009/raw.log`, reports:

```text
combined_audit.lean:27:91: error(lean.unknownIdentifier): Unknown identifier `_root_.Lean.MetaM`
combined_audit.lean:66:2: error: Invalid match expression: The type of pattern variable 'count' contains metavariables
```

The second error is downstream of the unresolved audit type. No
`IL01_ALL_OWNED_AXIOM_AUDIT_OK` or combined-success marker was emitted. The
all-owned traversal that checks declaration ownership, strict namespace,
new axioms, and every constant's transitive axiom basis therefore did not
complete. The frozen contract requires that traversal; an owner build or
static source inspection cannot replace it.

Call 007 also retained a literal `Reached` definitional-equality error. The
final source uses an explicit `match n` and the final call 009 log contains no
such error. That repair does not cure F1. Absence of an additional literal
error in a failed run is not a successful combined verification receipt.

Classification: frozen experiment/verifier defect. It is not evidence that
the theorem is false, that the 84-move route fails, or that the attempt budget
was exhausted. An owner-side namespace capture or shim would violate the
frozen namespace/source boundary. Repairing the frozen instrument within this
attempt is not authorized. Preserve the failed attempt; any instrument repair
and later exact-source qualification must have separate authority. No retry
or successor work is authorized here.

## Six-group source attack

All locations in the following table are in the exact owner unless another
file is named. “No additional blocker found” is a static source finding; it
does not upgrade the failed verifier to PASS.

| Required group | Attack and result |
|---|---|
| 1. `reached_iff_front` (255) | `Reached` (21) reads physical rail `3*k+1` against `taskBaseNat (k+1)`, with `Reached 0 = True`. The proof (199–227) uses `GoodAt`'s actual comparison field, alternating unequal bases, front uniqueness, and every earlier rail. State, slab, arrival, and all-prefix sets (229–253) are proved measurable with countable unions/intersections. No auxiliary counter is substituted. No additional blocker found. |
| 2. `actual_progress_monotone` (417) | Arbitrary-time monotonicity (293–345) factors a chronological finite marked replay and transfers its whole physical field through an inherited barrier anchor. The exact write criterion (347–415) requires both thinning acceptance and `localSelected = some m`, then identifies the output with `observedMaskEuler m after`. Rejection preserves the state; phase movement alone cannot establish the next rail. No additional blocker found. |
| 3. `local_forcing_word_progress` (890) | The literal word has 84 actual updates. The finite phase proof uses the explicit index `21*c.val + 5*b.val + a.val`, kernel `decide` over the finite alphabet, translation of the starting profile, and a held fourth vertex (543–710). It neither clamps phases nor changes the actuator. `forcing_progress` (712) allows an earlier lawful write and carries its progress through the remaining word. Replay is checked separately below. No additional blocker found. |
| 4. `forcing_events_recur_ae` (519) | Positivity comes from the exact first-mark and zero-count cell masses. `trialCellAddress` is injective across trial, center, and offset. `forcingEvent_inter_mass` (466) precomposes `clock_cells_independent` for the complete `CellSample`, then proves finite intersections factor. The argument includes count, local time, label, and acceptance mark; it does not rely only on count independence. Equal masses, disjoint trial cells, and second Borel–Cantelli yield recurrence, followed by a countable intersection over fixed front indices. No uniform-in-front mass bound or cross-front independence is claimed. No additional blocker found. |
| 5. `every_finite_prefix_reached_ae` (935) | The deterministic `s0` and `GoodAt 0 s0` bind before the almost-sure quantifier. `reached_all_prefixes` (905) waits for a later recurrent trial, transfers prior progress by path monotonicity, and either observes that the front already advanced or applies the forcing word. It derives recurrence from group 4 for the headline; the internal pathwise helper's recurrence premise is not a headline assumption. The same event covers every natural prefix. The inherited finite-write crosswalk is retained below. No additional blocker found. |
| 6. `liveness_boundary_controls` (787) | Frozen whole-field paths cannot reach rail 1. The finite control uses the native `finiteRawClockProcess` history's terminal count bound, without reading outside its carrier. The literal quiet event silences centers below 4 for slabs below `K`, has positive measure for every finite `K`, and creates a barrier that keeps front zero through the endpoint `K*Delta`. The distant-hot and outside-support controls remain the inherited exact propositions. No deterministic deadline or all-state extension is asserted. No additional blocker found. |

## Load-bearing crosswalks

The law aliases (17–19), forcing addresses/word/fold (26–37), trial timing and
cell sets (39–54), and quiet event (56) match the frozen literal definitions
by source inspection. The source adds no alternative measure, temporal restart,
new thermal rate, prescribed front process, or success-valued hypothesis.
`shiftClockSample` is not used as a temporal restart.

**Physical write, not a renamed state counter.** In inherited
`SquareChainLocalLearning.lean`, `PhysicalState` is a column configuration;
`physicalField` reads its binary physical couplings (320–342).
`observedMaskEuler` (356) folds four actual `observedEdgeEuler` scalar CLR
steps (351). `actualLocalUpdate` (495) changes one phase and invokes that
observed fold only for a locally selected ready, aligned square.
`actualPhysicalUpdate_intertwines` (728) proves the encoding preserves these
phase/field results. `markedPhysicalUpdate` (1040) applies the unchanged
thermal acceptance threshold. The owner's criterion uses those exact
definitions. In inherited `SquareChainInfiniteVolume.lean:311`, `GoodAt m`
is the comparison-field equality plus nonalignment at the current front;
`actualPhysicalUpdate_goodAt` (414) derives preservation and a zero-or-one
front increment from the actuator. It does not assume eventual progress.

**Complete 84-ring replay, including the outer footprint.**
`trial_events_complete` (799) quantifies over every active ring whose
radius-one footprint touches any column through the inclusive boundary
`k+2`. This implies its center is below `k+4`, exactly the frozen silence
range. Time bounds put its slab inside the trial. Every other center has zero
count; the designated center has count one, forcing rank zero. Strict time
order follows from separate slabs and the inherited `(0,Delta]` support.
`trial_replay_eq_word` (835) uses `markedPhysicalUpdate_low` at every fold
state, so its acceptance argument does not silently assume the current front
has remained unchanged. That inherited lemma (1994) follows from the global
lower bound on the actual thermal rate.

`trial_replay_prefix` (860) applies the actual
`LocalClockSolution.replay_of_complete_word`, whose signature and inductive
proof were read in `FiniteRangeLineGraphicalProcess.lean:920–985`. It requires
the complete footprint event list and the real clock solution's no-spontaneous
change and at-ring equations. Remote cells remain unrestricted; their silence
is not smuggled into the event. Physical-rail equality is then transferred by
`prefixAgree_physicalField` at the actual endpoint.

**Full marked-cell independence.** In inherited
`CountableMarkedLocalClocks.lean:21–59`, a cell is `(center, slab)` and a
`CellSample` contains a count and a reservoir of time/label/thinning marks.
The clock measure is the product of these whole cell measures.
`clock_cells_independent` (123) is independence of entire cell evaluations,
distinct from the count-only theorem beside it. The owner uses the former.
The event intersection proof checks every coordinate in every selected trial,
so within-cell mark constraints are included in the independence calculation.

**Actual-ring/finite-evaluation certificate retained.** The owner explicitly
intersects `infiniteFront_finiteWrites s0 0 hs0` with GoodClocks and recurrent
forcing events (953–956), and destructures its barrier, finite-evaluation
crosswalk, front bound, and quiet-interval clauses (960–964).
The inherited theorem at `SquareChainInfiniteVolume.lean:698–739` constructs
`times` by mapping actual `eventTime` over `chronologicalIndices` and taking
the finite set. It equates the whole infinite-process coupling field with
`finiteEvaluation`, not a proxy field. In
`FiniteRangeLineGraphicalProcess.lean:357–373`, those indices enumerate the
finite window's active ranks and sort by actual event time; at 416–423,
`indexReplay` reads each original sample mark and `finiteEvaluation` filters
by time before replaying the actual rule. The interval proof equates the two
filtered ring lists when no certificate time intervenes. The certificate may
include rejected or non-writing proposal times; it is a finite superset of
possible physical write times, not a claim that each listed ring changes a
coupling. The literal group-5 statement projects the finite-set consequence;
source review retains its stronger inherited crosswalk.

## Axiom and verification boundary

The entire owner is inside the one required namespace. Static inspection
finds no `sorry`, `admit`, new axiom, unsafe declaration, `native_decide`,
external implementation hook, initializer, macro, or elaborator. The finite
coverage certificate uses ordinary kernel `decide`. No umbrella import,
NodeMeta, registry declaration, or inherited source mutation is present.

These observations are not a transitive axiom certificate. The required basis
is exactly a subset of `propext`, `Classical.choice`, and `Quot.sound`, over
every owned constant including helpers and generated declarations. F1 prevents
the frozen program from establishing that fact. The final owner build proves
successful elaboration/build of these source bytes in the authoring runtime;
the review does not infer a successful all-owned axiom traversal from it.

The scope remains the inherited q=4 half-line, finite phase alphabet, binary
couplings, unchanged thermal marked-clock law and observed CLR actuator,
from a fixed deterministic `GoodAt 0` state. It is qualitative progress through
a prescribed curriculum. It establishes no expected time, speed, resource
advantage, arbitrary acquisition, retention, transfer, autonomous discovery,
continuous device realization, runtime competence, architecture edge,
hypothesis support, or rung closure. IL-02/IL-03 and original Phases52–54 stay
outside this attempt.

## Retained attempt evidence

The immutable begin records start `2026-09-05T09:32:46.833650+00:00`, deadline
wall nanoseconds `1788607966833634000` (11:32:46.833634 UTC), budget 7200
seconds, maximum 72 calls, and owner absent at begin. Calls 001–009 are all
retained with terminal `finished` records: build exits `0,0,1,1,0,0`, audit
007 exit `1`, build 008 exit `0`, audit 009 exit `1`. The final audit ended at
09:52:50.483827 UTC. No reset or exhaustion is inferred; the attempt stops
because the required frozen verification is red.

The reviewer independently compared the final two source snapshots, examined
all nine terminal record entries, and checked the begin and final record
SHA-256 seals, final raw logs and final combined audit artifact. Earlier
failed calls remain visible; their omission or replacement is not authorized.

| Artifact | SHA-256 |
|---|---|
| `attempt/begin.json` | `70dd4cee1e8e68f5ac426e10935706d0a8c85c67a85268c1d3c69927dcd42071` |
| `attempt/invocations/008/record.json` | `f74837d3a0d58666f3ee5c616ca335845206263698e0102b0910da66fc905c01` |
| `attempt/invocations/008/raw.log` | `6a397d878bcc1ef15e0b0f9dbe12aaa38781a1ad4c6c4adb2dfa3bae77781e58` |
| `attempt/invocations/009/record.json` | `6770c985389d9d7a06874fddcc184f8b7217948f98f00fbe07b57262755952a4` |
| `attempt/invocations/009/raw.log` | `ce58b9988832586df7d19a1e4bf334f401fe53f1b45ea5de068012698dabd899` |
| `attempt/invocations/009/combined_audit.lean` | `8f8a761bcb542732ea4c9e6f49fa012c0a63c984d19a796ed49c614ab563816d` |
| `PREREG.md` | `c8585cb580bbefd7a050dffd7dd0129880f05e5e0df1c790120795f8262d3e31` |
| `expected_contract.lean` | `4ff94a76acf905aeddca5d5d4beefd10e031468506a30931510556ccd292553e` |
| `axiom_audit.lean` | `0ba7445dbae40c3b5320f8f47717f4fe7404e67f7db18722cfd9eaee152b7b70` |
| `run_focused.py` | `d64507834ec0689cc1cb4ed2cfac4ec2f98acae7d4636760ea5975f3209aca20` |
| `authoring_manifest.json` | `eeeb47a944d263f29106deee21901ae743f8ec1b7fd09fbda600875d6e43514a` |

The source attack is complete. The authoring acceptance remains FATAL with
incomplete verification. Completing this review session does not complete or
accept the mathematical authoring Work.
