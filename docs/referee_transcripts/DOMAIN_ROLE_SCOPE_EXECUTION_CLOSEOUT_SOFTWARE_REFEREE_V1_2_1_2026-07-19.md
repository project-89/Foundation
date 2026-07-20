# Domain role-scope execution closeout software referee v1.2.1

Date: 2026-07-19
Packet: `OPS-DOMAIN-ROLE-SCOPE`
Review kind: `software`
Referee: `fresh-role-scope-built-referee`
Session: `20260719T052113Z-fresh-role-scope-built-referee-e1d408db`
Verdict: **FATAL**

## Exact review target

The clean intake object was branch `codex/fluid-ci-count-repair`, commit
`f85f4f9798fad2a678e2289ca7fd86a6c49dbc1e` (`H2`), tree
`f589bccb9a8ce28fef5a9399fcde9efa5d5038b8`, with zero porcelain bytes.

The frozen generation prefix is exact and linear:

1. Source commit `aba166b2e5ac36a29f0313524b30141b46f156d7`
   (`S2`), tree `3780e1551c40bca503bf4b857a62b10bab4f7959`, has sole
   parent `8d51d84af72eb7299cce2d96cfabf25dadd5e971` and changes
   exactly the v1.2.1 contract and runner paths.
2. Receipt commit `53c829d0c90366fdfbbb2a19d3fc4f037de84056`
   (`R2`), tree `b4f46d04e6d4b8ec280b6e5a39f864b2c91f65e9`, has sole
   parent `S2` and changes exactly the packet plus the two artifact events.
3. Builder-handoff commit `H2` has sole parent `R2` and changes exactly
   builder handoff event
   `20260719T045903Z-OPS-DOMAIN-ROLE-SCOPE-handoff-b0c9d225ceb8`
   plus `generated/program_graph.json` and `generated/program_status.md`.

The current source bytes equal their immutable `S2` blobs:

- contract: 76,036 bytes, SHA-256
  `15e5b63c70caa4d1a896796f1cb03221b28e9a735f66534524bf302bb8792081`;
- runner: 286,503 bytes, SHA-256
  `8859170e525258ce8b2f9450b2a4700d63ae9f1302d6a2cbf397c80a2daf21a9`.

The ordered receipt cohort is exactly:

1. contract receipt
   `20260719T044815Z-OPS-DOMAIN-ROLE-SCOPE-artifact-7093f53d179c`;
2. runner receipt
   `20260719T044847Z-OPS-DOMAIN-ROLE-SCOPE-artifact-38fc67ac5fa6`.

Both event content digests recompute exactly. Both events share source commit
`S2`, builder actor, role, and session; each event's ID, path, kind, byte count,
SHA-256, and empty claim joins its one packet row. Current source and event bytes
equal the corresponding immutable introduction blobs. The builder handoff also
recomputes its content digest and equals its `H2` introduction blob.

## Preserved authority and scars

The base execution manifest remains exactly 12,979 bytes with SHA-256
`71f27e00b8d1ee339e90eedaf2bc33ada7ee77b8e3d292afd6ee26b3d1ba5ebf`,
`gate_role=execution_manifest`, and `status=verified`. Its receipt event is 989
bytes with SHA-256
`b910a8c2449817f7b073543f327e636910a07c4da4370e76811c33035151e4e6`,
and its exact source, receipt introduction, sole parent, and three-path
transaction are intact.

The v1.1 FATAL report, review, blocked transition, and failed handoff remain
byte-identical ancestors. The failed v1.2 source and repair lineage also remain
exact:

- failed source `7baf7118b577e9efa66ae5016cdea4571f6967fd`, tree
  `680c524790234a4effa671089d466b72b1b1c02e`, sole parent
  `5b8c797711a96f7014bc69ab1cf10a9f815cc3d7`;
- transcription handoff `3f16761493e4ab974e53c57b0b1e00c82dca3810`;
- v1.2.1 scope commit `ac9e3204e6d79fb19d984dbe07270553a467889d`;
- exact-diagnostic handoff `8d51d84af72eb7299cce2d96cfabf25dadd5e971`.

S1 is preserved truthfully: the sole v1.2 sentinel failed because `handoff` was
missing from `validate_event`, the enum was corrected without a rerun, and the
exact recovered diagnostic includes the quoted allowed-kind list. S2 is also
preserved: the failed contract falsely carried a static-green seal while its
top-level version and all six carrier schema versions remained `1.1`.

The v1.2.1 builder's sole sentinel evidence exists and is internally exact, but
it is not adopted as a referee verdict. Its stdout is 58 bytes with SHA-256
`fb70dbed685f1f4fd82dce9156da87b5a9a190cdebc2578b405dd622cbe3f9e0`;
stderr is empty with SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
This referee did not invoke it.

## What passed static challenge

The contract is strict duplicate-free canonical JSON, states version `1.2.1`
in the top level and every carrier schema, and retains a factual pending-sentinel
author seal. The runner parses as Python AST. The source and receipt commits
have no whitespace errors.

Substantial portions of S1/S2 and F1-F8 are correctly repaired:

- The fresh clone topology, detached exact target
  `3d64adc738d34338ddd364f79c0169fc9875b4cf` / tree
  `4ffb9dab6d34ce5cc5f9cf32acc4e89ff9fb7f0a`, frozen control-file
  identities, distinct Git common directory, and A/C no-follow/exclusive
  custody are mechanically represented.
- Canonical carriers reject duplicate, nonfinite, missing, unknown, malformed
  base64, byte-count, digest, enum, type, and primary crosslink drift.
- The complete log plus `gate_role=verdict` verdict transaction, preflight and
  incident transactions, current-byte joins, report/event introduction joins,
  and terminal adjudication topology are present.
- The positive recovery ladder includes preattempt, empty prejournal, ordered
  raw-prefix prelaunch, and full no-rerun closeout branches.
- `S2 -> R2 -> H2 -> Q2 -> B2` is encoded with a report-only `Q2` parented by
  `H2` and an atomic packet/referee/transition `B2` parented by `Q2`.
- The exact five official output paths are checked before preflight authority
  and again before O_EXCL publication; the static self-check source covers five
  singles, ten pairs, incident partial prevention, and status-agnostic
  presence. Verification snapshots all five, including adjudication.
- Canonical regular/symlink/other invalidity descriptors, URL-safe-base64
  reasons, no-receipt/no-rerun transitions, PASS-preflight-only verification,
  and the pure outcome table are present.
- The exact interpreter `-I -B` entry, `sys.orig_argv` ordering, forbidden
  Python/Git/`FOUNDATION_COORD_HOME` set, closed eight-name control/target
  environment, and shell-free subprocess call sites match the contract. The
  security boundary accurately calls the mechanism cooperative-local rather
  than an OS sandbox, and hostile security-control operations remain
  quarantined.

Those static passes and the builder sentinel cannot cure the defects below.

## FATAL findings

### F1.2.1-A - Reachable incident collisions take REFUSAL instead of the frozen invalidity path

The frozen precedence says `incident AND (log OR verdict)` is an invalid
collision. It must preserve every byte, create no carrier or receipt, return the
exit-21 invalidity disposition, and enable the separately leased reason-bound
`running -> blocked` invalidity transition.

`perform_recover_closeout` admits all four post-running official paths as its
allowed dirty set and establishes exact running authority. It then checks only
whether the incident path exists before inspecting log or verdict. Any incident
causes an immediate `ContractError("incident already exists")`. The main mapper
turns that exception into exit 20 `REFUSAL`, not exit 21 `INVALIDITY`.

Therefore the reachable retained cohorts `incident+log` and
`incident+verdict` never reach the contract's second precedence clause. They
emit the wrong exit/token class and fail to establish the required canonical
invalid-output disposition. This is the same class of precedence failure that
the preseal work claimed to have repaired, now surviving in recovery rather
than preflight.

### F1.2.1-B - The exact six-row status rotation is treated as an unordered set

The lawful PASS boundary is unambiguous and contains exactly six updates:

1. historical built manifest `7442a33aa517`: `verified -> superseded`;
2. v1.0 closeout `df1e82e31347`: `present -> superseded`;
3. v1.1 contract `d672ae47cf2b`: `present -> superseded`;
4. v1.1 runner `f522561a96c4`: `present -> superseded`;
5. v1.2.1 contract `7093f53d179c`: `present -> verified`;
6. v1.2.1 runner `38fc67ac5fa6`: `present -> verified`.

The base execution-manifest receipt `97d065d40381` remains verified and is not a
seventh update.

The contract expressly rejects an out-of-order status rotation. The runner
checks list cardinality six, but inserts every row tuple into
`actual_updates: set[...]` and compares that set to another set. Any permutation
of the six rows therefore passes. The executable mirror does not enforce the
frozen order it claims to protect.

### F1.2.1-C - Timestamp validators omit the normative temporal predicate

The `time_range` schema requires `finished_at` to be both lexicographically and
temporally not earlier than `started_at`; command records separately require
`ended_at >= started_at`. The runner's timestamp helper checks only a shape
regular expression. `validate_times` and `validate_command_record` then compare
the original strings lexicographically and never parse calendar time.

For example, a start at `2026-07-18T23:00:00.9Z` and finish at
`2026-07-18T23:00:00Z` passes the runner's lexical test even though the finish
is 0.9 seconds earlier. Syntactically shaped but impossible dates also survive
the helper. Thus canonical preflight/log evidence can pass the advertised
validator while violating a normative closed-schema predicate. The contract's
runner-mirror rule expressly forbids such an omission.

## Verdict and lifecycle boundary

**FATAL.** The exact current generation, receipt joins, historical scars,
sentinel receipt, clone/capture design, output frontier, outer custody, and
cooperative-local security boundary are substantially coherent. The recovery
precedence, ordered six-row rotation, and temporal-schema mirror are not.

The packet must take `building -> built_referee_blocked`. A FATAL transition
rotates no artifact status: both v1.2.1 rows remain `present`, all four older
built-candidate rows retain their current statuses, and the base execution
manifest remains `verified`. No promotion to `ready_to_fire`, execution,
adjudication, completion, claim credit, or science authority is permitted.

This was a static merits challenge. No runner mode, self-check, sentinel,
preflight, clone, recover-closeout, verify, target command, target test, strict
check, CI, Lake, science, integration, or adjudication was run.

## Required successor

Issue a new versioned contract and runner generation. At minimum it must:

1. classify incident/log/verdict collisions before the incident-alone refusal
   and prove the exact exit-21 invalidity disposition;
2. compare the six PASS status updates as one exact ordered list while leaving
   the base execution manifest outside the rotation; and
3. parse and compare timestamps as real UTC instants while retaining the exact
   canonical lexical grammar.

Preserve this report, its referee/blocked events, the v1.2.1 source and
receipts, the builder sentinel evidence, and every earlier scar. Do not run or
repair v1.2.1 in place.
