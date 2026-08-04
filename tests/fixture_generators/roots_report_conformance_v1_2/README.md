# roots_report_conformance_v1_2 — fixture generator

Design-only. Produces the v1.2 fixture cohort for packet
`OPS-ROOTS-REPORT-CONFORMANCE-V2`. Contract:
`docs/ROOTS_REPORT_CONFORMANCE_PREREG_V1_2.md`.

## The rule this directory exists to enforce

**No result value may be typed by a human or a model.** Every commit, tree,
subtree object, entry count, match count, result path and exit status in the
cohort is derived from raw process bytes captured by `generate.py capture`. The
only hand-authored inputs are *questions*: root ids and roles, the canonical ref
name, component ids and subpaths, the search query strings, and the pathspec
filters. Every *answer* is captured.

## Phases

```
python3 generate.py capture --root FOUNDATION=<path> --root WAYFARING=<path>
python3 generate.py emit
python3 generate.py manifest
python3 verify.py    --root FOUNDATION=<path> --root WAYFARING=<path>
```

- **capture** — the only phase that touches the world. Runs each read-only Git
  query with a forced environment (`LC_ALL=C`, `TZ=UTC`, global/system Git config
  disabled) and archives argv, stdin, raw stdout, raw stderr, exit status, tool
  identity and timestamps into
  `tests/fixtures/roots_report_conformance_v1_2/capture/execution_bundle.json`.
  Each record carries an `execution_digest` over its whole content, so no member
  can be edited in isolation.
- **emit** — a pure function of the capture bundle. Derives
  `program/repositories_v1_2.json`, the positive-control search receipts, the
  generated roots report plus its typed slot manifest, the report-binding
  document, every single-fault adversarial mutation, and `INDEX.json`. Re-running
  `emit` on an unchanged capture bundle is byte-identical.
- **manifest** — binds every design input by path, byte count, SHA-256 and Git
  blob id into
  `docs/referee_transcripts/ROOTS_REPORT_CONFORMANCE_V1_2_FREEZE_MANIFEST.json`.
- **verify.py** — the cohort self-check: independent re-execution of every
  captured search, digest recomputation, schema validation against the pinned
  Draft 2020-12 validator, evaluation of the twenty validator obligations over
  every fixture, exact span equality for constraint 6, referenced-path
  integrity, and freeze-manifest completeness.

`verify.py` is **not** the v1.2 conformance checker. No resolver, CLI surface,
`ci/` wiring, `foundationctl` change or `tests/test_*` case is authored under
this design lease; the production checker is a later, separately leased and
separately reviewed build.

## Determinism

`emit` and `manifest` are deterministic given the capture bundle. `capture`
observes the world and will legitimately produce different resolved commits if a
canonical ref has moved; that is an observation, not nondeterminism, and the
bundle records `captured_utc` and its timestamp source (`SOURCE_DATE_EPOCH` when
set, otherwise the process wall clock at second resolution).

Editing any of `common.py`, `renderer.py` or `generate.py` invalidates the
`generator.bundle_sha256` recorded inside every emitted fixture; re-run `emit`
and `manifest`. `verify.py` fails closed on the mismatch.

## Adversaries

Every rejecting fixture is a **deterministic single-fault mutation** of a named
captured control, produced by code in `generate.py`, recording its operator, JSON
Pointer, before/after values, fault class, whether digests were resealed, and the
obligations expected to fire. Two of them reproduce the exact failures that
killed v1.1: `SR_M01`/`SR_M02` (a certified result count for a search that really
matched) and `RB_M01` (a bound value whose report span prints another field's
number).

`RB_M03_slot_key_swapped_identical_bytes` is deliberately an adversary that
**passes** exact span equality: it is the committed proof that constraint 6 is
necessary but not sufficient, and that the typed slot manifest is load-bearing.
