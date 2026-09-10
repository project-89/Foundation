# SH-06 controller source: compiled and audited; diagnostics blocked

2026-09-10. This source slice is INCOMPLETE, not accepted, merged, scientifically
validated or whole-SH06 complete. No background process is promised.

New source `Foundation/Rung0_Substrate/ExecutableAssociationController.lean`
implements a finite measured-sine port, sampled read, SH05 cell-0 revision
controller, own-prediction latch and SH05 logical 34-bit checkpoint. Thirty
named theorem declarations compile. Source candidate:
e97ae95d7d4d77645ba7710dbc067055b3ef3474.

## Exact verification

- Source SHA256: 34eb98b7b08508ea373a096f9aeb54ba5a91f5caf8492e3a15f38b0f63d63936.
- Compiled olean SHA256: 45ec3d01bdc23962b7fdccbbdb159cfc9d60ba92065404e3fd17928c93c7d5df.
- Call 001: retained proof-tactic failure, 47.68 seconds.
- Call 002: successful source compilation, 26.39 seconds.
- Call 003: FROZEN DIAGNOSTIC HARNESS ELABORATION FAILURE, 28.38 seconds.
  No main/vector executed. Two match-arm arguments have incorrect continuation
  indentation. This is neither a failed learning result nor passing runtime evidence.
- Call 004: unchanged all-owned audit PASS, 164.67 seconds. 59 theorem declarations
  and 43 definitions including generated helpers; zero forbidden axioms.
  Audit raw SHA256: 880a7337aee7b7a218e7abb1010b8dc46ec404209a407f985764abf4f78b33e8.
- Independent static source review found no additional source-level FATAL,
  but explicitly did NOT grant validation/closure. See SOURCE_REVIEW.md.
- Strict program check passed: 31 claims, 21 packets, 1962 events before the
  closing custody event, 18 organs, 560 registered Lean nodes. Registry unchanged.

The original contract/instruments/failure/snapshots remain intact. The reviewer
requires explicit authorization for one recorded whitespace-only harness
amendment. See HARNESS_ADJUDICATION.md. Do not edit the original freeze or create
a replacement attempt. Four of sixteen calls consumed. The original elapsed
budget ends 2026-09-10 19:15:17 UTC (12:15:17 America/Vancouver); waiting does not
reset that clock. If exhausted, additional execution needs explicit budget
adjudication. At audit completion artifact accounting was 801092 bytes and
free disk space was 110697750528 bytes. Dependency caches were linked, not copied.

## What the proofs do and do not establish

Sensor agreement is derived under phase-noise and external measurement-error
bounds. The executable read uses the exact preceding sampler; no class/target
is supplied to query. Busy queries refuse, observations consume the own-prediction
latch, and repeat observations cannot refill permission through the sequential
API. Tick and series equal the SH05 reference for all inputs, retaining Initial
safety, protected cell 1 and eight-write exhaustion. Logical restart preserves
current memory and clears pending/control.

This is cell-0 REVISION, not an acquisition API: fresh accepts existing memory.
Constructors remain public, so the API is not an unforgeable custody mechanism.
No Float.sin implementation, PRNG law, raw parser, bytes, physical phase reset,
OS isolation, crash persistence or bounded live heap has been certified. The
noncomputable measured function is specification only, not an executable path.

Next immediate step is authorized mechanical harness repair and same-attempt
diagnostics, not a scientific run. Then the full acquisition/process interface,
resource accounting, frozen checkpoint/tokenizer/adapter and independently
reviewed matched-control experiment remain. Native predecessor acceptance and
registration cannot be supplied by these source proofs. No transformer inference,
model download, scientific experiment, main merge or architecture promotion ran.
