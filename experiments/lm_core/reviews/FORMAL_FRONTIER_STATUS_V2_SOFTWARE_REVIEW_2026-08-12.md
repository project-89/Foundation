# Formal Frontier Status V2 Software Review — 2026-08-12

## Review mode

Genuinely fresh, FATAL-capable, read-only `built_rig_referee` review. The referee is distinct
from the author, integrator, adjudicator, and earlier pre-submission reviewers.

No repository file, session, event, work record, packet, claim, theorem, or generated view was
changed during the review.

## Reviewed authority

- Branch: `codex/lm-formal-status-v2-2026-08-12`
- Submitted descendant: `d07005340289500c3aa150eb12849ca60e5f0ae0`
- Tree: `c57e00867aa422a1cf9b6a2010afc5526555b4b4`
- Source candidate: `2f664b5b82b06c2de9365a67e1e6ff2caffe830e`
- Source-candidate tree: `e324d6e1565cb12025c29fe340ac6c2231adc9db`
- Submission commit: `89c3defc796870e7fcfcb0faa4116f897c813230`
- Submission tree: `3193734a69504945d51fd8e65779a035ac824c59`
- Base: `fb2a9aeeb6ad8f3938e16d043cf82903723d4020`
- Work item: `LMWORK-0042`
- Submission event: `20260812T142219Z-LM-CORE-RIG-decision-3071d98751f6`
- Submission event content SHA-256: `3071d98751f646a54b0d86ea2e7318d30aa9d56033880ceaf12eeab1920bd9f2`
- Initial and final tracked porcelain: empty

## Verdict

**PASS.**

The exact submitted descendant is suitable for creditless LMWORK-0042 adjudication and
integration.

This verdict grants no theorem, claim, evidence, packet, integration, capability, experiment-rung,
gate, runtime, or scientific credit.

## Exact submission and code custody

The work registry moves `LMWORK-0042` exactly from `ready` to `submitted` in `89c3def`. The
submission event:

- names source authority `2f664b5`;
- carries `credit: false`;
- binds the active claim, session, execution, context digest, packet, and work;
- is first introduced with the registry transition at `89c3def`.

The final `d070053` commit changes only generated outputs. Between source candidate `2f664b5` and
reviewed descendant `d070053`, the only changes are the work-registry transition, the submission
and handoff events, and deterministic generated views. No implementation or test source drifted
after the source candidate passed its checks.

## Immutable cutover and historical compatibility

The prospective-formal cutover files have exactly one introduction, at
`470f7d3b5f5f5c990f9815735c1b870cfc3a964f`.

Their current bytes exactly equal that immutable introduction:

| File | Bytes | SHA-256 |
|---|---:|---|
| `formal_submission_cutover.json` | 2,831 | `a80d493b6bcdef32d9778e7a54b71068033d690cd831fb9088fe472f643404a4` |
| `formal_submission_cutover.schema.json` | 2,400 | `293689c5a7f6858ba99592dcd54694d3d2f5ff29f6b87265d71025c73c5ec250` |

The cutover binds:

- base `fb2a9ae...` and its exact tree;
- the exact 290-declaration proof registry;
- exactly nine historical formal submissions;
- exactly `LMFORMAL-0001` through `LMFORMAL-0009`;
- no retrospective declaration-to-work or candidate-source mappings;
- no credit or promotion.

A later commit cannot advance the cutover and grandfather a prospective submission. Current
validation compares both live files to their unique introducing blobs.

Legacy work remains conservatively rendered as `legacy_unlinked`, with packet scope
`unknown_no_candidate_source_binding`. Context-only declarations remain a separate reverse index
and cannot create work or claim relations.

## Prospective formal lifecycle

The prospective formal path now requires one sealed, content-addressed request and revalidates it
before release and during historical replay against:

- actor, provider, model, session, work, claim, execution, and packet;
- exact authority commit and tree;
- context digest;
- work-registry and formal-profile identities;
- checker and toolchain inputs;
- exact candidate source path, blob, SHA-256, and byte count;
- exact declared outputs; and
- the request's recomputed digest.

The submission event's commit and payload authority must equal the sealed request authority, which
must precede the event's introduction.

A formal work referee must review a descendant containing exactly the submitted candidate-source
bytes. Source deletion, replacement, or even compile-preserving comment drift is rejected before a
PASS event can be recorded.

Explicit hostile tests cover resealed mismatches in session, execution, work, packet, context,
commit, tree, profile, registries, candidate source, request reuse, forward cutover mutation, and
reviewed-source drift.

## Derived formal-frontier map

The final generated projection binds source snapshot:

- Commit: `89c3defc796870e7fcfcb0faa4116f897c813230`
- Tree: `3193734a69504945d51fd8e65779a035ac824c59`

The following generated-only `d070053` seal does not invalidate that source snapshot.

Current machine-derived totals are:

- 290 declaration rows;
- kernel: 289 proven, 1 assumed;
- claim links: 47 exact, 243 claim-orphaned;
- work status: 290 legacy-unlinked;
- packet scope: 290 explicit unknown-no-candidate-source-binding;
- inferred rung mappings: 0;
- true credit bits: 0.

Kernel, work, claim-link, and packet-scope statuses use separate closed vocabularies. No status
field is inferred from another.

The hand-maintained rooting frontier is conspicuously demoted to design history and is not parsed
as current authority.

## Direct validation

The referee ran these checks on exact clean HEAD `d070053`:

- `./foundationctl check --strict`
  - PASS: 30 claims, 19 packets, 804 events, 18 organs, 290 Lean nodes.
- `./foundationctl render --check --living-mind-only`
  - `PROGRAM VIEWS CURRENT`.
- `python3 experiments/lm_core/reconciliation/formal_map/build_formal_declaration_map.py --check`
  - CURRENT: 290 declarations; 242 proven plus 1 assumed claim-orphaned; zero inferred rung mappings.
- `python3 -m unittest -v tests.test_foundationctl.FormalFrontierStatusV2Tests`
  - 32 tests, all PASS, 129.589 seconds.
- `git diff --check fb2a9ae..HEAD`
  - PASS.
- Working-tree audit
  - clean.

## Full-CI evidence

The committed handoff event `20260812T142230Z-LM-CORE-RIG-handoff-9b3045515603` binds the completed
exact-source-candidate validation:

- 8,568 Lean jobs;
- 146 control-plane tests, one skipped;
- 287 `lm_core` tests;
- strict, render, formal-map, N2 regression, and numeric-certificate gates all PASS.

Its content SHA-256 is
`9b304551560335b2c130224296969ccab2716a9f4647e86adeb4edc2b63d85ae`.

No implementation source changed after that full-CI run. The referee did not launch a redundant
second full CI.

The committed handoff is a content-bound assertion rather than a retained raw CI-log artifact. The
registered LMWORK-0042 contract does not require a raw-log receipt, so this is a disclosure rather
than a blocking punch.

## Non-blocking boundaries

1. MCP `work_release` cannot yet carry `formal_request_id`. Formal completion is therefore
   explicitly coordinator-CLI-only and fails closed through MCP. A separately scoped adapter
   successor is required before claiming MCP end-to-end formal completion.
2. The durable request proves internal request/event/Git consistency. It does not turn same-UID
   access to coordination storage into cryptographic actor identity. Signed hostile-host identity
   remains separate future work.
3. This infrastructure work establishes a trustworthy status and lifecycle surface. It does not
   itself prove a theorem or validate a Living Mind mechanism.

## Final disposition

**PASS for creditless completion of LMWORK-0042.**

The next lawful step is a work-bound referee event over this exact report descendant, followed
immediately by distinct adjudication if the candidate remains unchanged.
