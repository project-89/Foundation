# Phase47 local selected-star trace and continuous time — independent software Review

Verdict: `PASS`

Review kind: `software`

Reviewer: `fresh-lm-core-software-referee` / `software_reviewer`

Reviewer session: `20260901T224533Z-fresh-lm-core-software-referee-08df01d5`

Method: fresh hostile static review in a new isolated successor worktree rooted
exactly at the producer's final handoff tip. I authenticated the complete Git
lineage, canonical v2 objects, dependency Decisions, registered manifest and
WorkSpec, compact and external execution receipts, preserved streams,
Candidate inventory, author/producer handoffs, and the complete 1,476-line
Lean source. I reviewed theorem statements and proof bodies against the claim
fence. I did not mutate source or Candidate bytes, invoke Lean or Lake, rerun
the qualification command, publish a Decision, update `main`, or render
generated views.

## Exact target, independence, and initial stage

- Work: `lmw2-68583fd78eaf19d6731bd5124420f994`.
- Display: `LMFORMAL_PHASE47_LOCAL_SELECTED_STAR_TRACE_CONTINUOUS_TIME_001`.
- WorkSpec: `fba57483a419b1c3841e43162e1a77982cbfbfb47a15d69a856fdd4281382fd8`;
  its canonical digest recomputes exactly. The stable file is 33,928 bytes
  with SHA-256 `25ff60c90da18fc6424cb171a97140f9925cbde565657b964d9619db6dde4441`.
- Candidate: `28efafca3f232dd521bc80912c7b4be513502ab4c2cd24b5f0e916caec542edb`;
  its canonical digest recomputes exactly. The stable file is 3,694 bytes
  with SHA-256 `04ffa9dea0ed64a1932938fea635a0b8aaef3e38a137af2fc3fdca4036fe7e86`.
- Review base commit/tree: `99f2f68c2382a396f5b2a8001f83cb689a67d28b` /
  `5329652db1c2b349bcd7d18180e42af5124cb0b8`.
- Review branch: `codex/phase47-selected-trace-ct-software-review-20260901`.
- Author actor/session: `codex-retention-sensitivity-v12-author` /
  `20260901T215406Z-codex-retention-sensitivity-v12-author-fcebab55`.
- Producer actor/session: `codex-retention-builder-v1-4` /
  `20260901T222249Z-codex-retention-builder-v1-4-49acf575`.
- Producer context: `05de3222cc1d074642db048bf2cd58848a48dbbc647580c642dc88de79967954`.

The reviewer actor and session are distinct from both author and producer.
Before any report byte was written, the worktree was clean and the reviewer
opened one `LM-CORE-RIG` WRITE session at the exact review base. Its only
leases are this report path, this Work's `review` namespace, and
`program/events`; this makes the intended report-only, Review-only, and
handoff-only commits admissible without widening into source or Decision
custody.

Before publication, `researchctl review-budget --kind software --check`
reported `allowed: true`, `used: 0`, `remaining: 2`, and no prior verdicts.
The initial `foundationctl lm-work-object-check` passed at stage
`candidate_submitted`, next role `software_reviewer`, next action
`review_software`, sole blocker `missing_review:software`, exact Candidate
launch context, `Decision: null`, immutable RunReceipt list `[]`, clean merge
state, object count 14, and projection SHA-256
`80551770738b1c81df5de13ca4a2967237f2ae1c3a40cb213a2fe8f8578b6599`.

## Hostile attack 1 — Work, dependency, or successor substitution

The WorkSpec and Candidate are generation zero and have the exact identities
above. The WorkSpec binds two sorted dependencies, both independently
canonical and COMPLETE:

1. LocalSharpGood Work `lmw2-2a8d316a09bfb20113a1a81cfa43c2ed`, WorkSpec
   `a6452955919bdca19d7f191e1997bdd72064f2c4526c42dacb3f9cf3c999411f`,
   Candidate `7bca4808c24096d6e7e5a5c0cb00e0f7fc27284cbfbd742e986da5de0bd0f252`,
   Review `b0fbd581af83a72c48a2fd92fa27fe3a2072b2a7d5e15d7888c42045fdc18ef0`,
   Decision `432c3b9a89bab847b31eb9a7fca96c05cf866b00356e152f01802d385008ceb5`,
   and integration commit/tree `dc53d915059d541382de6c979d798ce07bbf85f9` /
   `4c766181a416418fc613b18f85b113b7f2d3a6f6`.
2. Generic marked-censor Work `lmw2-7d8b61526e3808976ada124f227061c3`,
   WorkSpec `58d7284e23dccdf1537f12a6353ace82c44dbc165a0fc22f94ee2d074b0498a6`,
   Candidate `bd3866499dea244c2a060a10f1d9c321113a6bd8e4a60b110b9105cd777688d1`,
   Review `408c4ee51709639ecd149737a0af2a9263db940e8d6af3a335dc297d2618c0b4`,
   Decision `3fabb9562745d29b574fc449847058e088f3e99b55bb504bfac2ea36d6e87a9f`,
   and integration commit/tree `5d30d87ac3214d267624b4399aef91d5724fdcf1` /
   `73d257c20c55fee05d3551f9c8eef73169642bfb`.

Each dependency Decision binds exactly its WorkSpec, Candidate, sole PASS
software Review, and recorded integration coordinates; both integration
commits are ancestors of the reviewed successor. No alternate generation,
dependency Decision, Candidate, or successor can be substituted without
breaking a canonical object digest, causal edge, or Git-ancestry check.

Outcome: resisted.

## Hostile attack 2 — donor, build closure, or Candidate substitution

The frozen donor `8d4257d90a258f9ce8cd2aeadea9ca53fa8161f5` has sole parent
`03cfc6579f653b066d75e8a7ba9bdfa376a9cee3`, tree
`c65f2a977e38fdeaa2ead2f95dac208ab0dbb1f9`, and adds exactly
`Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalSelectedStarTraceContinuousTime.lean`.
Its full binary delta has SHA-256
`08403ee3f297c198afb65d50da17bd57dcaf96cecaab25dc611e5fbb96536e68`.
The donor parent is the frozen clean main milestone/tree
`03cfc6579f653b066d75e8a7ba9bdfa376a9cee3` /
`9926296ab4c503525ccda4a7f9795c9dcbb65e6e`.

The registered producer lineage is linear and sole-parent:

1. authority `1276e89e20b21c4567d0e997e2d56d178745a766` / tree
   `f2d4072d9efdfca6724de8b3846f473f06b89e5f`;
2. source commit `8b7734d121bad394bd82688a81b8e626d5a5c5e5` / tree
   `43d83a71718145a914e077cd2a43d6c2a32911a5`, adding exactly the frozen
   source blob and compact focused receipt;
3. Candidate publication commit `7e22972df90a01e2b1806351888dbb1a4812898c` /
   tree `9255eed42e2b25567fb2f45d9a1cb0e0bb1e1c15`, adding exactly the canonical
   Candidate JSON; and
4. producer close commit `99f2f68c2382a396f5b2a8001f83cb689a67d28b` /
   tree `5329652db1c2b349bcd7d18180e42af5124cb0b8`, adding exactly the producer
   handoff event.

The repository is not shallow, `refs/replace` is empty, none of these commits
is a merge, and the fresh review base was clean. Candidate inventory contains
exactly the source and compact receipt. Its clean-main seal binds authority as
both main and sole Candidate parent with zero porcelain bytes. The source blob
is byte-identical to the donor.

The registered command seals the anchor Foundation tree, five root
build-control blobs and SHA-256 values, nine detached package revisions and
config bytes, and the sole copy-on-write cache receipt. The authority
Foundation tree is exactly the registered pre-source tree
`4763f0d4afa26f26d6d98a21ba588f69d093ddd2`; the five root build-control
blobs are unchanged from the donor parent through authority. The runner checks
the staged donor transplant, explicit `lakefile.toml`, `--reconfigure`,
`--rehash`, and `--no-cache` target, then the axiom audit. As fenced, this
attests neither Python/Git/Lake/Lean executable bytes nor individual `.olean`
bytes, and is not represented as a hermetic fresh-source rebuild.

Outcome: resisted.

## Hostile attack 3 — source, declaration, or proof-token substitution

The Candidate source is mode `100644`, Git blob
`bfcfe90faa8f682e07eaa19f3dff8a68454e9626`, SHA-256
`4a5af2bc663e0d8f8515e3aec514d4b2feca09dd7cf246c96a40c1f1e551ef44`,
68,361 bytes, and exactly 1,476 newline-terminated lines. It imports exactly,
in order:

1. `Foundation.Rung0_Substrate.FiniteMarkedJumpCensor`
2. `Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalSelectedStarTrace`
3. `Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalContinuousTimeCompletion`

The registered ordered sequence of 82 public declarations was reproduced
with no duplicate or extra declaration: 2 `abbrev`, 16 `def`, and 64
`theorem`, plus the one explicitly excluded named local instance. The sequence
begins with the full-edge mark, neighbor-index and eight-edge enumeration;
continues through exact pushed-rate, row-mass, support-aware flow, completion
clock, rank-edge, physical-arrival, count/occupation, raw-clock and physical
lower-bound APIs; and ends with the zero/unit-budget regressions, capstone, and
scope fence. Whole-word `sorry`, `admit`, `axiom`, `unsafe`, and `opaque` are
absent. `NodeMeta` is absent. Unicode `∑'`, whole-word `tsum`, and
`tsum_eq_single` each occur exactly once, matching the narrow finite-volume
exception in the claim.

Outcome: resisted.

## Hostile attack 4 — eight-edge enumeration or rate-row laundering

`localSelectedStarNeighborIndex` embeds `Fin 4 × Bool` into the complete
phase-neighbor index using the selected task's four `starSite` coordinates.
Injectivity is proved first for the index and then for the actual cyclic
neighbors. `localPhaseMove_indexedCyclicNeighbor_iff` proves that among the
complete neighbor enumeration precisely the indices whose moving coordinate
lies in the selected star are local moves. The source therefore enumerates
exactly eight distinct source-relative edges; it does not identify an
unproved local selector.

`localSelectedStarPushedRate_eq_phase_sum` expands the genuine
collision-summed pushforward over complete destination states. The later
`localSelectedStarPushedRate_eq_rate` reindexes exactly through the full
cyclic-neighbor equivalence and the selected-star subtype equivalence. On an
active `LocalSharpGood` source, each of the eight physical proposal rates is
between `localDirectRateLower` and `localDirectRateUpper`, yielding selected
physical intensity between the volume-independent constants `8*rLower` and
`8*rUpper`.

The marked row theorem normalizes that exact selected pushed intensity by the
genuine full `localDirectExitIntensity`. It is not a selected-edge
renormalization. The lower comparison uses the full active exit ceiling
`4*(m+1)*rUpper`; the upper comparison uses the existing full active exit
floor. `localSelectedStarRowUpper` is explicitly an uncapped comparison
constant and is never called a probability. Stopped sources have zero marked
row mass because the mark itself requires an active source.

Outcome: resisted.

## Hostile attack 5 — ambient-goodness or occupation substitution

The flow bounds do not apply a `LocalSharpGood` rate envelope to every ambient
state. For each canonical iterate and source they split on zero source mass.
Only a positive-mass source invokes
`localSharpGood_iteratePMF_support`, which transports the canonical initial
invariant to the actual reachable support. Active states receive the exact
row bounds; stopped states are discharged by the separately proved zero
marked mass.

Finite marked flow is then summed over the actual iterate, and the all-time
occupation comparison uses nonnegative `ENNReal` Tonelli sums. Both sides may
remain infinite. `localDirect_firstStoppedIndex_eq_completionClock` is
definitionally exact, so the observable occupation sandwich is against the
genuine raw completion clock, not a projected or censored clock. No division,
finiteness premise, or illicit cancellation occurs in this occupation stage.

Outcome: resisted.

## Hostile attack 6 — rank, hitting, or stopping-time inflation

`localSelectedStarRawIndex` is exactly the generic zero-based, top-capable
`markedRawIndex`. Its finite-value theorem says index `n` exactly when the
earlier prefix contains `rank` marks and raw edge `n` is marked. The search
reads the edge destination, so the source explicitly labels it anticipative
and proves only ambient measurability; it does not claim a natural-filtration
stopping-time theorem.

`localSelectedStarRankEdge` returns the complete source/destination raw edge
at a finite rank and `none` at top. Its almost-sure specification retains the
exact prefix rank, the selected-star mark, and positive support under the
actual source row. No measurability theorem is provided for this
Option-valued edge trace, and both the source scope string and WorkSpec deny
one.

The completion-forced rank theorem is also correctly one-sided. Positive raw
edges make the history count monotone and increase it by at most one. On a
sharp-good path, any actual unit count increase implies a selected-star mark;
induction therefore bounds the state count by the earlier marked-prefix
count. The pre-existing almost-sure finite completion theorem supplies a
terminal state of count `m`, forcing at least `m` selected marks and only the
first `m` raw ranks finite. The proof does not infer selected-rank hitting
beyond that completed budget.

Outcome: resisted.

## Hostile attack 7 — physical-arrival or continuous-time substitution

For each finite rank/index pair, the physical-arrival summand tests the exact
raw-rank equality and returns the genuine full-process `physicalArrival` at
`n + 1`, immediately after raw edge `n`. The complete observable sends a
missing rank to infinity and otherwise uses a countable nonnegative sum. The
finite-index theorem reduces that sum to the unique matching index; the
measurability proof uses the measurable anticipative rank and a measurable
countable sum, not a stopping-time theorem.

The physical completion lower seam likewise remains on the original clock.
Before completion, unit seed work divided by the full active exit ceiling is
bounded by the genuine holding time because the actual exit intensity is no
larger than that ceiling. Summing pointwise, passing through the exact prior
seed-work expectation identity, and integrating the almost-sure
`LocalSharpGood` support gives expected raw completion divided by the exit
ceiling no larger than expected physical completion. No selected-edge
holding law, exponential interarrival assertion, compensator, or projected
chain appears.

Outcome: resisted.

## Hostile attack 8 — asymptotic or ENNReal cancellation inflation

Completion forces

`m <= E[selected marked occupation] <= RowUpper(m) * E[raw completion]`.

The source proves `RowUpper(m)` strictly positive and finite before
cancelling it. Its inverse is exactly

`ofReal(rLower / (2*rUpper)) * (m+1)`,

so the resulting theorem is the finite-budget, one-sided inequality

`C_raw * m * (m+1) <= E[raw completion]`,

where `C_raw = ofReal(rLower/(2*rUpper))` is separately proved positive and
less than top. The physical argument similarly proves the exit-ceiling and
row-upper inverses combine exactly to

`C_phys = ofReal(rLower/(8*rUpper^2))`,

again separately positive and less than top, yielding only

`C_phys * m <= E[physical completion]`.

The multiplication and cancellation are guarded against both zero and top;
the inequalities remain valid if either expectation is infinite. These are
uniform finite-budget lower bounds, not an asymptotic limit theorem or a
matching upper/Theta result. The exact `m=0` clock/occupation regression and
the `m=1` first-rank, marked-occupation, and physical lower regressions exercise
both boundary seams.

Outcome: resisted.

## Hostile attack 9 — command, receipt, actor, or stream laundering

The manifest SHA-256 is
`68583fd78eaf19d6731bd5124420f9942f9a75521afcc4b6057710aba7e0b019`,
equal to the author context. Manifest and WorkSpec bind the same exact command
ID, argv, cwd `.`, claim, and dependencies. The WorkSpec, compact receipt, and
external receipt carry byte-for-byte equal argv. Registered, expected, compact
actual, and external actual environment SHA-256 values are all
`4fddab1b3c58e4d3cd8850d835f7d5266822e268d10c67266006dc0983316c46`.

The committed compact receipt is 26,118 bytes with SHA-256
`b9f60ec2db05d2c6232d5f7eadb209ac552f0347613c3d87e21d6f4b1f766551`.
The external operational receipt is 29,095 bytes with raw SHA-256
`ea2b26c7a4f8823027a9e4abd7dab90a89eea22a9c1f9612235e53daa88623fe`
and independently recomputed canonical self-digest
`cb90355dc42f7aa11f9aaf0a69715415bfc1450169e2289fad810f5e8b6eff1c`.
The distinction between raw and canonical receipt digests is preserved.

Stdout is exactly 7,545 bytes with SHA-256
`8794e25d4b8668482d9ce6c8fc65424327743608aa70ac297b67d58a53ee5bfa`;
stderr is empty with SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Neither stream is truncated. The receipt reports exit zero, no signal, no
lifecycle errors, clean Git status, verified copy-on-write cache, and
successful activity/handoff cleanup. Inner execution took
`269.660021 < 300` seconds and the wrapper took `339.826414 < 900` seconds.
Parsed stdout binds the exact donor/source/build closure, 82 declaration
audits and allowlist, positive result flags, and false values for every denied
scope escalation.

Candidate, compact receipt, external receipt, producer session, and producer
handoff consistently bind the same producer actor/session/context. The
producer handoff's canonical content digest recomputes as
`947d7bc6f2b9e7adb30027762f211fad8ca3151c0e01f87fe8cd6aa5cd49690f`;
it binds Candidate publication commit `7e22972d`, clean status, and the exact
passed command. The external receipt separately binds final close tip/tree
`99f2f68c` / `5329652d`. The author handoff canonical digest likewise
recomputes as
`555ebd0fd4a06f061c898a604187696500955f546382349da7c020afd23ceb6e`.

Outcome: resisted.

## Hostile attack 10 — scope, stage, or verdict laundering

The complete source was searched and read against every forbidden escalation.
It defines no projected or censored transition kernel and no new homogeneous
selected-edge chain. It proves no selector locality for global
`selectUniqueHot`; Option-edge measurability; natural-filtration stopping
theorem; selected-rank hitting beyond the first `m`; first-mark resolvent;
linear marked-count upper bound; matching upper or two-sided Theta theorem;
iid, geometric, or renewal gap law; strong Markov or new cadlag result;
cross-budget projectivity; process limit or infinite-volume statement;
NodeMeta; `Foundation.lean` umbrella or registry integration; empirical or
scientific result; runtime or device capability; Living Mind capability;
safety; integration; or architecture-rung credit.

The initial stage contains exactly one missing software Review, and every
earlier attack resisted while source and Candidate bytes remained exact.
Therefore the exact punch list is `[]`. Any failed identity, proof seam,
receipt binding, cancellation guard, claim fence, or final governance check
would instead require a nonempty punch list and forbid PASS.

Outcome: resisted.

## Punches and claim ceiling

Punches: none.

This PASS is limited to the exact credit-false Rung-0, fixed-finite-budget and
finite-volume source qualification in the WorkSpec: eight complete
source-relative selected-star edges; active `LocalSharpGood` physical-rate and
true-row marked-mass bounds; support-aware occupation against the genuine
completion clock; top-capable anticipative raw rank; measurable physical
arrival after the original edge; completion-forced finiteness of only the
first `m` ranks; and the one-sided finite-budget raw `C*m*(m+1)` and physical
`C*m` expectation lower bounds with explicit positive finite constants.

This Review grants none of the denied selector, filtration, projected-kernel,
resolvent, upper-bound, renewal, strong-Markov, projectivity, limit,
infinite-volume, NodeMeta, umbrella, runtime, empirical, capability,
integration, safety, or higher-rung claims.

## Verdict

`PASS` — all ten exact hostile attacks are resisted with punches `[]`. A
distinct `decision_maker` may next adjudicate only Candidate
`28efafca3f232dd521bc80912c7b4be513502ab4c2cd24b5f0e916caec542edb`
at this frozen creditless claim ceiling.
