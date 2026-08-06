# Chassis repair: immutable EXECUTION MANIFEST vs mutable STATUS/REVIEW state

**Scope: chassis only.** No science, no RETENTION work, no ledger work. This
closes results-review narrowing 4 (`SUBSTRATE_SEAM_V2_RESULTS_REVIEW.md`) and the
builder-disclosed defect: *any post-run status transition invalidated
`organ_adapter_registry_sha256`*.

## The defect

`current_implementation_identity()` bound run identity to
`organ_adapter_registry_sha256 = sha256(mechanisms.json)`. But `mechanisms.json`
carries three orthogonal states per mechanism, only one of which is a fact about a
run. When BODY's `development_status` moved `post_hoc_development_diagnostic_unpreregistered
-> development_demonstration` (commit `e7c17b7`) and its `known_defects` were
rewritten, the whole-file digest changed from `7c8eebff…` to `88d5eae…`. Every
already-committed execution record embeds `7c8eebff…`, so a re-validation against
the working tree would fail — a *lawful status edit retroactively broke sealed
evidence*. The records were never wrong; the identity was hashing the wrong thing.

## The split

Each mechanism record has 14 fields (`MECHANISM_RECORD_FIELDS`). They partition
cleanly — asserted at import in `rig.py`, so the split cannot silently drift:

**EXECUTION MANIFEST — immutable (a fact ABOUT THE RUN).**
`EXECUTION_MANIFEST_MECHANISM_FIELDS`:

| field | why it is a run-fact |
|---|---|
| `organ_id` | which organ ran |
| `claim_id` | architecture-bound claim (pure function of architecture) |
| `depends_on` | architecture-bound dependency structure |
| `clocks` | architecture-bound clock set the run used |
| `rung_ids` | architecture-bound experiment ladder |
| `feature_flag` | the flag that gated the run |
| `implementation_status` | the implementation vocabulary that was live **at run time** |

Plus, already immutable in the `implementation` block: `rig_sha256`, the four
`u1_*_adapter/seam/replay_sha256` source digests, `mechanism_evidence_ledger_sha256`,
`adapter_generation`. A record binds and validates against these forever.

**STATUS/REVIEW — mutable (a mechanism's lawful lifecycle).**
`STATUS_REVIEW_MECHANISM_FIELDS`: `development_status`, `independent_validation`,
`integration_status`, `counts_toward_gate`, `formal_nodes`, `empirical_artifacts`,
`known_defects`. These change as a mechanism is reviewed / integrated / annotated
and **never** enter the immutable digest.

The three states stay orthogonal (as they already were in
`validate_mechanism_registry`): wiring an organ never reviews or integrates it. The
only change is that *run identity* now reads exactly the immutable half.

## What moved to which object

- **`registry_execution_projection(registry)`** — the status-stripped projection:
  each mechanism reduced to its 7 immutable fields, sorted by `organ_id`. A pure
  function of the architecture + committed adapter set. Re-projecting after any
  lawful status edit yields a byte-identical object.
- **`execution_manifest_digest()`** = `sha256(canonical(projection))`.
- **`current_implementation_identity()`** now emits `execution_manifest_sha256`
  (the projection digest) in place of `organ_adapter_registry_sha256`. Every other
  field is unchanged. This is the **only** behavioural change to live run identity;
  a status edit no longer moves it.

## The committed execution manifest (`manifests/body_causal_seam_v2/`)

Two files, self-verifying and offline:

- `registry_snapshot.json` — the **byte-exact** pre-transition registry the sealed
  run bound. Its whole-file `sha256 == 7c8eebff…` — exactly the legacy digest the
  sealed records carry. (Origin: `git show e7c17b7~1:experiments/lm_core/mechanisms.json`.)
- `manifest.json` (`kind: lm_core_execution_manifest`) records:
  - `source_registry_sha256` = `7c8eebff…` (the legacy whole-file digest),
  - `execution_manifest_sha256` = digest of the snapshot's immutable projection,
  - `registry_execution_projection` (the immutable subset),
  - `implementation_source_digests` — the run-time `rig`/adapter/ledger digests +
    `adapter_generation`, reconstructed independently from git at the run commit
    `e7c17b7` and cross-checked to equal what the sealed records carry.

`validate_execution_manifest(manifest, snapshot_bytes)` re-derives the projection
and both digests from the committed snapshot and requires an exact match, so a
manifest cannot claim a projection or a legacy digest its snapshot does not
produce. It **never reads `mechanisms.json`**. Nothing status-shaped enters the
manifest's identity digest: `execution_manifest_sha256` is over the projection only;
the snapshot is raw provenance for the legacy whole-file digest, not the identity.

## How already-sealed BODY records validate — WITHOUT editing them

`validate_record_identity_against_manifests(record)` resolves the manifest a record
binds and never consults today's `mechanisms.json`:

1. Read the record's `implementation` block and its single registry digest —
   legacy `organ_adapter_registry_sha256` or current `execution_manifest_sha256`
   (carrying both, or neither, fails closed).
2. A **legacy** record matches the manifest whose `source_registry_sha256` equals
   its digest; a **current** record matches on `execution_manifest_sha256`.
3. Every committed source digest (`rig_sha256`, adapter/seam/replay digests,
   `adapter_generation`) must equal the manifest's pinned value.

Because the snapshot's byte-exact digest **is** `7c8eebff…`, all 10 sealed
execution records — the 6 control raw records, the 3 scoring raw records, and
`substrate_seam_v2_results.json` — bind the committed manifest unchanged. (The
transcribed negative fixture carries no identity by design and is excluded.) The
sealed BODY records were **not** rewritten or re-sealed; they validate because
their bound manifest is derivable and committed and its snapshot digest matches the
digest they already carry.

## Proof (tests, `tests/test_execution_manifest.py`)

- **(a) a status edit does NOT move the digest** — every mutable field edited on a
  mechanism leaves `execution_manifest_digest` unchanged; and the *real* BODY
  transition (`e7c17b7~1 -> HEAD`) leaves it invariant while the whole-file digest
  changes.
- **(b) a manifest edit DOES move it** — editing `clocks` / `rung_ids` /
  `feature_flag` / `implementation_status` changes the digest; an adapter-source
  drift unbinds a record from its manifest.
- **(c) a sealed record validates after a status change** — in the current
  post-transition tree the sealed record's legacy digest matches neither the
  whole-file digest nor the new projection digest (the defect is real), yet it
  resolves and validates against its bound committed manifest.
- Plus fail-closed coverage: tampered projection, lying `source_registry_sha256`,
  mutated snapshot, and both-/neither-digest records all raise `RigError`.

`render_status.py` is unchanged: the human board legitimately shows the **mutable**
status, which is the correct object for it to read. STATUS.md staleness is the
pre-existing, separately-owned condition disclosed in BODY's `known_defects`, not a
product of this repair.

## Go-forward

New runs emit `execution_manifest_sha256` and are immune to the defect by
construction. When a run is preregistered and committed, commit its execution
manifest (byte-exact registry snapshot + `build_execution_manifest(...)` output,
self-verified by `validate_execution_manifest`) so its records remain validatable
against a frozen manifest for life.
