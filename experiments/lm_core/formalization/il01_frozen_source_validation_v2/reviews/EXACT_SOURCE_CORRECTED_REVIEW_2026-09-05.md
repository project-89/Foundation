# IL01 sole corrected exact-source review — FATAL

2026-09-05 UTC. Reviewer `fresh-lm-core-contract-referee`, provider `openai`,
native session `20260905T181803Z-fresh-lm-core-contract-referee-f56bbc09`.

**FATAL for real-source acceptance; verification remains incomplete.**
The unchanged owner built successfully. The actual combined audit then rejected
an owned declaration outside its sole permitted namespace. This is a real
source/verifier-contract incompatibility, not a refutation of liveness.

The mandatory instruction was **“a review that finds nothing is a FAILED
review.”** The concrete blocker below satisfies that attack obligation; no
additional mathematical defect is invented. This is the sole corrected
branch-local source recheck after the original FATAL, not another synthetic
instrument review or a native Candidate adjudication.

## Exact object and custody

- Frozen source/protocol: `7cebd086ba67b5a568d08912bf6d04185a025f36`;
  tree `e5096d4d27b33f31c85c73314ad33877b8d784b1`.
- Outcome/raw commit: `167f9addf315340bdb52b04da93b6175c45b3dfb`.
- Closed producer HEAD: `468362c9d564fa5e9d3beb50ce0b9a6687887003`;
  [producer handoff](../../../../../program/events/20260905T181648Z-LM-CORE-RIG-handoff-1be0fc3716b7.json)
  is blocked with no dirty paths.
- Owner: `Foundation/Rung0_Substrate/SquareChainLearningLiveness.lean`,
  967 lines, SHA-256
  `251e5199bf947c43a736c4479ba35fc89832bd9d3c8c0357a1f153854b64428e`.
- Foundation tree `883010fb4eb3f490f7aa310c59e667b363b98f2e` differs from
  inherited `960c426324c2e8c8c9bcbf074d962ac88ef1a4f6` only by this owner.
- Reviewer branch `codex/il01-corrected-source-review-20260905`, worktree
  `/private/tmp/foundation-il01-corrected-source-review.mXXHlc/worktree`,
  created from the closed producer HEAD. Sole write lease: this report.

The reviewer read all owner source, the full literal contract, original
PREREG/manifest/FATAL, new protocol/driver/audit, full raw logs, failure and
product manifests, cache-preflight raw receipts, relevant inherited proofs and
pinned Lean implementation. Applicable repository, Living Mind and research
instructions were read. There were **zero** reviewer Lean/Lake, compiler,
audit, test, old-runner or cache preparation/verification invocations. No
source, instrument, cache, packet or historical result was changed.

## F1 — the actual generated helper fails the frozen namespace guard

The complete [audit raw log](../receipt/02_literal_and_all_owned_audit.log) is:

```text
uncaught exception: Owner declaration escapes the sole namespace: Foundation.Rung0.FiniteRangeLineGraphicalProcess.RingActive.eq_1; normalized=Foundation.Rung0.FiniteRangeLineGraphicalProcess.RingActive.eq_1
```

The accepted audit first requires all six headline names to be theorems owned
by IL01. Its subsequent every-constant traversal erases macro scopes/private
wrappers and requires a strict descendant of
`Foundation.Rung0.SquareChainLearningLiveness`. This exception establishes
that its module mapping attributed the named declaration to IL01 and that its
normalized inherited namespace failed that exact guard.

This is an explicit frozen requirement, not an added reviewer preference.
[Original PREREG](../../il01_learning_liveness/PREREG.md), “Exact executable
assertions,” permits private/generated helpers only inside the sole normalized
owner namespace and forbids inherited-namespace additions. Source text inside
one namespace does not guarantee that all compiler-materialized declarations
meet the compiled-environment rule. No unchanged-inventory exception can claim
this original condition passed.

Static diagnosis supports ordinary on-demand equation generation, not a
hand-authored capture. Inherited `FiniteRangeLineGraphicalProcess.lean:860`
defines `RingActive` as `index.2 < count sample index.1`. Owner line 122
requests `simpa [RingActive, hd.1]`; 824/830 also unfold it. No literal
declaration of `RingActive.eq_1` appears in the owner.

The pinned Lean source was read at
`/Users/parzival/.elan/toolchains/leanprover--lean4---v4.31.0-rc1/src/lean/Lean/`:

- `Meta/Tactic/Simp/SimpTheorems.lean:556–566` requests `getEqnsFor?`
  for definitions to unfold.
- `Meta/Eqns.lean:181–250` constructs a simple equation theorem using
  `Eq.refl` through `realizeConst`, on demand, reusing imported equations
  when present. `Elab/PreDefinition/Eqns.lean:382–395` names its nonrecursive
  result with the definition's `eq_1` suffix.
- `Meta/Basic.lean:2658–2680` documents imported-constant realization in
  the post-import environment. `Environment.lean:1827–1852,2265–2280`
  exports local stage-two constants and maps imported names to their first
  containing module.

This explains how an inherited name can be newly serialized with the importing
IL01 module. It is a source-supported diagnosis, not a fresh execution trace
identifying the first realizing tactic. The error is direct runtime evidence.
Traversal stopped on its first encountered escape; neither other escapes nor
forbidden dependencies have been exhaustively ruled out.

### Completed frontend is not completed verification

The [combined artifact](../receipt/combined_audit.lean) is the accepted auditor,
one LF and the unchanged actual literal contract—not synthetic `True`
placeholders. Pinned `Lean/Shell.lean:545–550` invokes `runMain` only after
`runFrontend` returns an environment; `Lean/Elab/Frontend.lean:184–196`
returns none on elaboration errors. The retained runtime exception therefore
supports completed frontend elaboration of the actual literal examples.
Reaching this guard also entails completion of the preceding six required-name
ownership/theorem-kind checks.

It does **not** establish combined PASS, any complete owned-theorem count,
namespace compliance or the full all-owned transitive basis
`{propext, Classical.choice, Quot.sound}`. Neither success marker was printed.
The audit's trust-level-1024 import is tied to freshly built products through
local source/product custody; this is not hostile-host attestation or
independent replication.

## Six-group hostile source attack

The following static results cannot override F1.

| Group | Concrete alternative attacked and source result |
| --- | --- |
| 1: readout | A renamed counter or isolated rail cannot substitute for physical prefix arrival: `Reached` (21) reads rail `3*k+1`; proofs 199–253 use actual comparison-field equality, unequal alternating bases, front uniqueness, whole-prefix equivalence and countable measurability. The fourteen literal identities and six full group types prevent obligation-alias weakening. |
| 2: actual progress | Phase motion without thermal acceptance and later regression were attacked. Lines 396–415 require both the unchanged thinning inequality and `localSelected = some m`, identify the observed CLR output, and preserve rejection. Lines 293–345 factor sorted finite replay at arbitrary times and transfer the whole physical field through a common barrier anchor. |
| 3: forcing | A clamped surrogate, special initial profile or suppressed early write would fail. Lines 568–740 project actual updates to the finite three-coordinate walk, hold the fourth vertex, prove the explicit `21*c+5*b+a` index by ordinary kernel `decide`, translate arbitrary starting phases and carry early progress monotonically. Complete replay is checked below. |
| 4: recurrence | Count-only independence, reused mark coordinates and assumed temporal restart were attacked. Lines 431–541 use an injective trial/center/offset map and independence of whole marked cells to factor finite intersections; positive equal masses give Borel–Cantelli recurrence and a countable front-index intersection. No across-front independence or uniform-in-front mass bound is asserted. |
| 5: quantifiers | Initial state is fixed before almost-sure quantification (935); recurrence is derived from group 4, not assumed in the headline. Induction 905–931 waits for a later trial and handles an already advanced front. One event covers all natural prefixes. The stronger actual-ring certificate is retained below. |
| 6: controls | Positive finite-horizon nonarrival is not permanent failure, and a zero-measure path does not refute almost-sure arrival. Lines 742–797 use frozen-field nonprogress, the native finite history budget, and a positive finite quiet event keeping front zero through `K*Delta`; inherited domain exclusions remain literal. |

The physical link was independently read: `SquareChainLocalLearning.lean`
defines the binary coupling readout and four observed scalar CLR steps
(320–356), actual local selection/update (495), encoding intertwining (728)
and marked thermal acceptance (1040). `SquareChainInfiniteVolume.lean`
uses that marked update as `squareLocalRule`, defines the actual graphical
process at 379, and derives zero-or-one front progress from the actuator at
414, without a success premise.

**Complete replay:** owner 799–889 accounts for every active ring touching the
inclusive prefix `k+2`. Center `k+3` is included by `center < k+4`;
the exact trial slabs, zero other counts and one designated count force rank
zero. Separate slabs and `(0,Delta]` support give strict order and correct
`(start,end]` endpoints. Remote cells remain unrestricted. Replay acceptance
holds at every intermediate fold state via the global lower-rate lemma
`SquareChainInfiniteVolume.markedPhysicalUpdate_low:1994`.
The actual `LocalClockSolution.replay_of_complete_word` (inherited
`FiniteRangeLineGraphicalProcess.lean:920–985`) uses complete footprints,
at-ring equations and no spontaneous changes; the construction (578) and
proof of those equations (1218–1275) were read.

**Whole cells and actual finite writes:** `CountableMarkedLocalClocks.lean`
21–59 includes count plus time/label/thinning reservoirs; independence at 123
is whole-cell independence, not the count-only theorem. Owner 953–964
intersects and destructures `infiniteFront_finiteWrites`. Its public group-5
type projects away the stronger finite-evaluation equality, so an unused
`hcrosswalk` binding alone would be insufficient evidence. The inherited
implementation (`SquareChainInfiniteVolume.lean:698–739`) actually maps
`eventTime` over chronological active indices to form its finite set, equates
the entire physical field with `finiteEvaluation`, and compares filtered ring
lists on quiet intervals. Inherited 357–373/416–423 enumerate active ranks,
sort real times and replay original sample marks. This certificate is a finite
superset of possible writes; rejected/non-writing proposals may be listed.

No additional mathematical blocker was found by these static attacks. A full
all-owned axiom certificate remains absent.

## Actual receipt and product binding

[Protocol](../PROTOCOL.md), [driver](../validate_once.py),
[begin](../receipt/begin.json), [failure](../receipt/failure.json) and
[producer outcome](../RESULT.md) retain the complete sequence. Begin
18:06:00.934804 UTC froze 1,200 seconds, two Lake calls and no pre-existing owner
products. Both permitted calls ran; failure was not timeout/budget exhaustion.

| Retained call | UTC interval | Exit / raw bytes / SHA-256 |
| --- | --- | --- |
| Fresh `lake --rehash --no-cache build` of sole owner | 18:06:00.944216–18:06:45.741259 | 0 / 59,399 / `80619a4ad04a6368e4a47112882b551a1f40b78b1770aa6e49174a62b755519d` |
| `lake env lean --run` actual combined artifact | 18:06:45.754453–18:10:15.768924 | 1 / 208 / `080213ae56d014915ce96aaa635d436bd63031942b41613a0fefee10cc07c6d8` |

Both use `/Users/parzival/.elan/bin/lake` in
`/private/tmp/foundation-il01-full-verification.Vk6zcB/worktree`.
The entire 902-line build log was read, including its explicit newly built
owner, linter warnings, replayed dependency diagnostics and final success line.
There is no `result.json` and no retry.

Independently checked SHA-256 seals:

| Artifact | SHA-256 |
| --- | --- |
| Literal contract | `4ff94a76acf905aeddca5d5d4beefd10e031468506a30931510556ccd292553e` |
| Accepted auditor | `594ddf568780a319c88bca03a1411616cd76be8864fa4851abe6a2d881c0d06c` |
| Combined artifact, 21,742 bytes | `8f6942146ed8ffa9b187f8307ab9883821a2f549ff70bc5248c35c1671491ab3` |
| Begin | `65678e564b1c6c2fe69750cbcb6d1180b0b29de5adcd363070b2c175d4cc995d` |
| Build / audit record JSON | `13cbf73c63d9dc52d8867d9dac61b5173bda345dcfe98904555ff05eb091eb52` / `15d68ea222e07116ad78ec1be0ad4cba7200a62870b90b12740ce34586cde7b9` |
| Failure | `54cdf2f8ded73eb4396f2cad49325fb0a6215afda65380723de48d74dd262dba` |
| Eight-product manifest | `4d51d5a0837c368218b15c2cdd49c9d8044948005e1249a4e951895916b0117b` |

All eight existing producer products were independently rehashed after failure;
every size/hash matches the pre-audit [manifest](../receipt/fresh_owner_products.json).
The olean is 3,855,088 bytes, SHA-256
`7355129be6b173cfc1c820afd00c945378eff61c0ac43f859a4b4a1e5f9eb3d4`.
Product identity preserves evidence; it is not an audit certificate.

Cache-preflight raw lengths/hashes match the [sealed result](../cache_preflight/result.json)
(`3f4be376a5f6847f84ad51dabab92ecc15cc6d252b05a1b6b097b2768ed634dd`).
Official isolated/canonical logs report 8,113 artifacts; clone records report
byte/symlink equality and distinct regular inodes. The reviewer did not rerun
the clone census or any cache operation.

## Historical and permission boundaries

Preserve original authoring lineage
`0517f78cfd44dde8f5ace151e14d89c7a2aee537`, all nine calls/deadline,
withdrawal and [initial FATAL](../../il01_learning_liveness/reviews/EXACT_SOURCE_REVIEW_2026-09-05.md)
(SHA `ba7fefc0a04b24318568fc815430577417d1183e3b9df56c2ce8b8569bf8a8d4`).
Original sources, instruments and failed attempt are unchanged; natural-expiry
custody recovery is append-only. Preserve synthetic V1 FATAL/BLOCKED, V2's
narrowed COMPLETE, and failed local V1/closed HEAD
`0a7941d5df57207a0064457cec2357ae18efddb1`.

Synthetic authority `db833767962b4d8e2a940f144110ab479db5ff54`, Decision
`da8001ec8c63fcfdabe53202131d8ff0906a4db912ac398ddd39ab5794a9cb7f`
with empty credit effects, accepted only the exact instrument.
Its literal marker over six `True` placeholders is **not** actual IL01 literal
acceptance. This separately authorized real-source run has its own RED outcome.

Do not waive the guard using arbitrary `.eq_1` suffixes or `isEqnThm?`
alone: Lean's equation reverse map is nonpersistent and its
`alreadyGenerated?` reconstruction uses name presence. Do not restrict the
axiom census to six headlines, ignore private/generated declarations or warm
helpers elsewhere to relabel this frozen check. Any policy amendment or minimal
proof-script change requires separate explicit authority, an exact prospective
contract and hostile checks; neither route is performed or authorized here.
No new Work identifier automatically renews the consumed source-review budget.

The theorem ceiling remains qualitative prescribed-curriculum liveness for each
fixed deterministic `GoodAt 0` initial state under unchanged q=4 half-line,
quarter phases, binary couplings, thermal clocks and observed CLR. No deadline,
expected-time/speed claim, general useful acquisition/retention/transfer,
discovery, resource advantage, device/runtime competence, architecture edge,
hypothesis promotion or rung closure follows. IL02/IL03 and Phases52–54 remain
outside scope.

The reviewer sent the native compiler-lane release/no-acceptance message
`20260905T181834Z-fresh-lm-core-contract-referee-3edf4761` to `codex-sol`.
This report completes the source attack, **not** source acceptance. No native
V2 Review/Decision is fabricated for this local check. Main cutover, canonical
qualification, registry acceptance and full release remain blocked. Commit this
report and close/commit its native handoff before importing its lineage.
