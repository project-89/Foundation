# ROOTS AND REPORT CONFORMANCE v1.2 — FRESH CONTRACT REFEREE (2026-08-04)

**Packet:** `OPS-ROOTS-REPORT-CONFORMANCE-V2`
**Review kind:** `prereg`
**Verdict:** **FATAL**
**Referee:** `fresh-roots-v12-contract-referee` (`openai`, role `referee`)
**Session:** `20260804T180013Z-fresh-roots-v12-contract-referee-28d07b97`
**Independence:** fresh actor, distinct from author/builder `claude-fable`, executor
`foundation-ci`, future software referee `fresh-roots-v12-software-referee`, adjudicator
`fresh-roots-v12-adjudicator`, and integrator `codex-sol`. The referee authored no candidate byte,
fixture, schema, capture, result, implementation, or prior review.

## Exact reviewed lineage

- Packet-birth handoff/base: commit `236f75b74a8b988e10269c830bc31188309f4eb6`, tree
  `1794563ec4c969d7ae533db616d546c80ea0f5fd`.
- Design cohort: commit `cd10d5509ffaacf59fb7f99ec4850d791a6717b8`, tree
  `38896413013b6ec7e20455b20be740473f0ea461`.
- Receipt-registration descendant: commit `ae855182a298bba56d58755970a8c90c11720700`, tree
  `00597fea7305b7875473b9d2d94c6e4311ae66da`.
- Final author handoff and exact reviewed candidate: commit
  `245d2901a7f99e196946784c3130b00b5f7cdcc1`, tree
  `74bc6dbef97df74131ee372a6a66a3c0c4657d61`.
- The worktree was clean at review start. The design and receipt commits are ancestors of the
  reviewed candidate.

The freeze manifest is
`docs/referee_transcripts/ROOTS_REPORT_CONFORMANCE_V1_2_FREEZE_MANIFEST.json`: 28,283 bytes,
SHA-256 `c8b2db492812b09d9eff01935926094fa4a924df66918b828ccf899f411b4420`, Git blob
`5df85f3cd4a636e7311f9e3256c06a71a0d0f104` at the reviewed candidate. It enumerates 36 child
design inputs.

This review binds all seven lifecycle-present freeze-candidate receipts:

1. `20260804T001315Z-OPS-ROOTS-REPORT-CONFORMANCE-V2-artifact-5accfb878269`
2. `20260804T001425Z-OPS-ROOTS-REPORT-CONFORMANCE-V2-artifact-0fbcd65fc6f6`
3. `20260804T001528Z-OPS-ROOTS-REPORT-CONFORMANCE-V2-artifact-cad101492ff0`
4. `20260804T001640Z-OPS-ROOTS-REPORT-CONFORMANCE-V2-artifact-07acd65195c4`
5. `20260804T001752Z-OPS-ROOTS-REPORT-CONFORMANCE-V2-artifact-afa6a6ad1bae`
6. `20260804T001902Z-OPS-ROOTS-REPORT-CONFORMANCE-V2-artifact-65ad1cfdab5d`
7. `20260804T002026Z-OPS-ROOTS-REPORT-CONFORMANCE-V2-artifact-284ca7198c2c`

## Scope and method

This was a fresh, FATAL-capable contract audit. Static analysis and read-only Git/object queries were
used. Adversarial candidate objects were constructed only in memory and were not written. No full
CI, Lake build, experiment, implementation, packet promotion, semantic or curvature action, science
execution, or host-security probe occurred.

The audit inspected the preregistration, four schemas, versioned registry, capture bundle, all control
and mutation fixtures, deterministic generator, verifier, renderer, report, typed-slot manifest,
freeze manifest, packet receipts, and handoff. It attacked the exact prior S_C3 fabrication,
B_C4 wrong-span binding, dangling references, VO-1 partial-universe mutation, and RB_M03
identical-byte slot-key swap, then searched for adjacent counterexamples not represented by those
fixtures.

## Verified-good evidence that survives this verdict

The current cohort is authentic as generated. An independent execution audit established:

- all **17/17** captured Git executions replayed with byte-identical stdout and identical exit status;
- the capture bundle is 233,792 bytes, SHA-256
  `e3949eb2525e4b8d7429f4e734b911a870ebdbc01ce7a8462ddeefdcd0edeeff`;
- the current Git executable and version match the captured identity;
- a fresh temporary `emit` regenerated all **26/26** derived files byte-identically;
- no cohort byte drifted after design commit `cd10d5509ffaacf59fb7f99ec4850d791a6717b8`.

Independent digest checks also found all 36 manifested child inputs at their recorded byte counts,
SHA-256 values and Git blobs; all 17 stored execution records have internally correct raw-stream and
execution digests.

The two v1.1 failures are repaired in this particular cohort:

- `WEIGHTED-VORTICITY-GRADIENT` at exact FOUNDATION pin
  `4c5ffba2dd886064c66329527fb1626fc8ae0be3` has 13 matching files and 19 matching lines, not the
  fabricated zero in v1.1;
- the positive report binding has 34/34 byte-equal governed spans, and RB_M01 reproduces the old
  1032-versus-361 B_C4 error as one exact failing span;
- the committed cohort no longer has the prior dangling-fixture population;
- SR_M04 correctly represents and rejects the schema-valid VO-1 shrunken-universe attack;
- RB_M03 correctly represents and rejects an identical-byte **slot-key** swap under VO-13.

These facts should be preserved. They do not close the following contract defects.

## Verdict basis — load-bearing hard stops

### F1. An identical-value source transposition passes the schema and every declared report obligation

The report contract authenticates a slot's key, offset, length, role and renderer under VO-13. It
does **not** authenticate the slot's source identity or JSON Pointer. VO-14 merely resolves the
writer-supplied pointer and compares its value with `selected_value`.

The positive control binds slot `root:FOUNDATION:canonical_ref` to source `REGISTRY`, pointer
`/roots/0/canonical_ref`, value `refs/heads/main`. A one-field adversary changes only the pointer to
`/roots/1/canonical_ref`, which is WAYFARING's canonical-ref field and has the identical value
`refs/heads/main`; it then recomputes `binding_digest`.

Observed result against the exact reviewed bytes:

- Draft 2020-12 document schema: **accept**;
- VO-12 through VO-17: all satisfied;
- `binding_digest`: satisfied;
- governed-slot coverage: satisfied.

The typed slot manifest emitted by `renderer.py` carries no `source_id`, JSON Pointer, or typed source
origin. Re-rendering does not cure the ambiguity because both source values and the complete report
bytes are identical. RB_M03 catches the shallower slot-key swap but not this source-pointer
transposition.

This is a direct provenance bypass of the constraint meant to prevent B_C4-like wrong-source
bindings. It is independently sufficient for FATAL.

### F2. Receipt executions are not bound to their capture-bundle records, and claimed execution provenance is unchecked

The embedded `execution_id` is not looked up in the digest-bound capture bundle and compared for
exact equality. `execution.cwd_root_id` is not required to equal its enclosing leg's `root_id`.
Consequently changing FOUNDATION's embedded `cwd_root_id` to `WAYFARING`, or substituting an
unrelated execution ID, and resealing the execution and receipt digests passes the schema and every
declared evaluator obligation.

The same is true for several fields the packet explicitly promises to cross-validate. The following
single-fault, fully resealed in-memory adversaries each schema-validated and produced **zero failing
declared obligations**:

- query `bytes_b64`/byte count/SHA-256 disagreeing with `query.text` and argv;
- an inconsistent stdin byte string/count/digest;
- erased or altered forced-environment fields;
- fabricated Git version bytes/digest and executable digest;
- a false conclusion `total_matching_line_count`;
- wrong `execution.cwd_root_id`.

The verifier checks stdout/stderr and their derived per-leg counts, which is valuable, but it does not
establish that the embedded execution is the named capture, that the capture ran in the claimed root,
or that query/stdin/environment/tool identities are mutually consistent. Passing digests only make
the false object internally sealed.

On the reporting side, analogous fully resealed changes to the renderer-module digest, source file
byte count, slot-manifest byte count, and `document_root_pointer` also pass the schema and every
current report evaluator obligation.

This contradicts packet success criterion 5: “Any missing or inconsistent member fails closed.” It
is independently sufficient for FATAL.

### F3. VO-4 confuses a historical capture pin with the live canonical-ref tip and self-invalidates after integration

The preregistration correctly states that `observation.resolved_commit` is a **capture-time pin, not a
currency claim**, and correctly states that the absence probe necessarily appears in later
FOUNDATION commits containing this cohort.

VO-4 and `verify.py`, however, resolve the canonical ref at replay time and require its current tip and
tree to equal the historical captured commit and tree. The captured FOUNDATION pin is
`4c5ffba2dd886064c66329527fb1626fc8ae0be3`. It is a verified ancestor of reviewed candidate
`245d2901a7f99e196946784c3130b00b5f7cdcc1`. A lawful merge therefore advances
`refs/heads/main`, making VO-4 false immediately.

This is not hypothetical content drift. At the reviewed candidate, the probe token
`ROOTS-V12-ABSENCE-PROBE-9F3A2C` already occurs in nine files, while it is absent at the captured
pin. Exact search replay against the immutable captured commit remains valid; equality to today's
mutable ref tip does not.

The contract provides no stable interpretation that reconciles these requirements. Historical
capture validation and live-ref currency must be separate decisions. As frozen, the checker would
invalidate its own evidence by successfully integrating it. This is independently sufficient for
FATAL.

### F4. A path-filtered partial search can be promoted to an unqualified program-wide absence

The search schema allows arbitrary `pathspec_include` and `pathspec_exclude` arrays for every claim
type. Neither the schema nor VO-1 through VO-11 requires an unfiltered root domain for
`program_wide_absence`, and the generated report prints only the root scope kind, not the filters.

Thus an execution may search every registered root at the correct pinned commits while including a
nonexistent path, or excluding every matching path. Its authentic exit-1/empty stdout can be
correctly captured, parsed, replayed and sealed; the document can then claim
`program_wide_absence`. All-root identity does not make a partial **path** domain total.

This is the same partial-to-total failure the packet exists to prevent, moved from the root axis to
the path axis. It is independently sufficient for FATAL.

The `-I` Git option is also a declared search-domain restriction: it excludes binary files. Future
claims must say whether they mean absence from Git's text-visible domain or absence from every tracked
blob; “program-wide absence” cannot silently mean both.

## Additional material contract defects

### F5. Repository-relative path vocabulary does not enforce repository containment

The shared `subpath` regex rejects a leading slash but accepts `../escape`, non-normalized aliases,
backslashes, and Git pathspec magic. VO-19 tests `(ROOT / path).exists()` without resolving and proving
containment under the reviewed root. A schema-valid path may therefore escape the repository while
still “resolving.” Filter fields use the same weak vocabulary, so a purported include string may
carry Git pathspec semantics other than a literal include.

A future checker must reject empty, absolute, dot, dot-dot, non-normalized and symlink-escaping paths;
require containment in the reviewed tree; and either use literal Git pathspecs or validate an exact
closed pathspec grammar.

### F6. The closed-vocabulary claim is factually overstated

The preregistration and handoff say `additionalProperties: false` applies throughout the registry
and receipt schemas. `repositories_v1_2.schema.json` instead sets `additionalProperties: true` on
the operational `path_evidence` object. The fixture envelopes also contain intentionally open
metadata maps. The intended canonical-ref rule may still be imposed semantically, but the frozen
unrepresentability explanation is false as written and must not be carried forward.

### F7. Freeze-scope receipt prose does not match the lifecycle objects

The preregistration says every item in its freeze-scope list is registered by its own
`record-artifact` receipt. The packet has seven present receipts: six direct top-level artifacts and
one receipt for the aggregate freeze manifest. The manifest, in turn, binds 36 child inputs. That
aggregation is a reasonable custody design, but it is not “each [scope item] registered by its own
receipt,” and the manifest cannot recursively bind itself. The corrected statement must distinguish
directly receipted anchors, manifest-bound children, and the manifest's own artifact receipt.

## Required versioned repair

No in-place mutation of v1.2 is authorized. A successor design must, at minimum:

1. Make the renderer's slot manifest carry a canonical source origin—at least `source_id` plus an
   unambiguous source-root-relative JSON Pointer—and require exact agreement with each binding.
   Add the identical-value source-pointer transposition above as a mandatory adversary.
2. Require each embedded execution to equal exactly one uniquely named execution in the bound
   capture bundle. Require `execution.cwd_root_id == leg.root_id`, unique execution IDs, and exact
   capture-bundle linkage.
3. Add explicit fail-closed obligations and single-fault fixtures for query text/bytes/argv,
   stdin bytes/count/digest, exact environment, actual tool identity/version, both conclusion totals,
   renderer identity, every file byte count, and `document_root_pointer` semantics.
4. Split historical-pin verification from current-ref reporting. Replay searches against the captured
   commit. Report current canonical ref as unchanged, descendant-advanced, or diverged without
   retroactively invalidating a valid historical capture. Freeze the treatment of force-update or
   non-ancestor drift.
5. Permit unqualified `program_wide_absence` only over the entire declared file domain with empty
   include/exclude filters, or introduce an explicitly path-filtered claim type whose complete filter
   domain is rendered and bound. State the `-I`/binary scope explicitly.
6. Enforce normalized, contained, literal repository paths and close the actual operational object
   vocabulary. Correct the direct-versus-manifest receipt account.
7. Give every new defect above a generated positive control and deterministic single-fault adversary,
   then obtain a genuinely fresh contract review before any checker implementation.

Because the packet's current referee assignment is now consumed by this immutable FATAL, the lawful
governance choices are:

- retire `OPS-ROOTS-REPORT-CONFORMANCE-V2` and open a fresh V3 packet with wholly versioned objects,
  new receipts and a genuinely fresh referee actor; or
- first land a separately authored, separately reviewed causal role-history repair, then authorize a
  versioned amended generation and fresh actor without retroactively invalidating this review.

## Final disposition

**FATAL.** Keep `OPS-ROOTS-REPORT-CONFORMANCE-V2` at `referee_blocked`. Do not implement a checker,
write tests or CI, promote the packet, or use this cohort as program/science authority. No physics,
theorem, semantic, curvature, Living Mind mechanism, rung, or empirical claim is changed by this
operations-only verdict.
