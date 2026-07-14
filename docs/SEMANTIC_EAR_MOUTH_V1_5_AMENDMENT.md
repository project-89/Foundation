# Semantic ear–mouth v1.5 serialization-boundary amendment

*Proposed narrow repair, 2026-07-12. Packet `LM-SEMANTIC-EAR-MOUTH`. This is a
preregistration amendment, not a result, rerun, vehicle verdict, or capability
claim.*

## 0. Effective frozen contract and conservation rule

The effective v1.5 contract is the ordered composition of these exact objects:

1. `docs/SEMANTIC_EAR_MOUTH_PREREG_V1_4.md`, 83,175 bytes, SHA-256
   `c7a017484e291e65a86e94012e338aa91581afa72132a7c7be9f04fafd6cb109`;
2. `docs/SEMANTIC_EAR_MOUTH_V1_4_FIXTURES.json`, 79,520 bytes, SHA-256
   `052b6efb38c305e67b912dac417c460369180eba974b5e26bb572c96587290f4`;
3. this amendment; and
4. `docs/SEMANTIC_EAR_MOUTH_V1_5_LIFECYCLE_FIXTURES.json`.

The first two objects remain byte-for-byte unchanged. This amendment overrides
v1.4 only where it explicitly names the control/scientific serialization
boundary, lifecycle-cohort selection, preflight, mutation extension, and
post-abort launch accounting. Every other v1.4 clause remains controlling.

In particular, v1.5 changes no graph, generator, clamp, arm, cut, baseline,
candidate tuple, seed, split, episode, RNG byte, optimizer, epoch, threshold,
null, statistic, Holm family, geometry weight, settle rule, checkpoint cap,
compute cap, calibration selection rule, verdict rule, or scientific token.
The 132 v1.4 mutations remain exact and in the same order. No observed
scientific value exists to condition this repair on.

Any implementation that changes an unlisted scientific object is not v1.5 and
must emit `RIG-INVALID-PROVENANCE` before scientific state is created.

## 1. Frozen incident fact and attempt accounting

At exact running commit
`746378b6d9721c958814a9f20f2e71785bbbae7c`, the one v1.4 process launch exited
with code 1 while `verify_lifecycle` loaded the authoritative `ready_to_fire`
event. The event was valid Foundation stable JSON, but the rig incorrectly
required compact scientific JSON. The failure occurred before construction of
the calibration settle cursor, raw-array store, data census, calibration noise,
candidate selection, training, gates, estimands, or token.

The exact immutable incident referee is
`docs/referee_transcripts/SEMANTIC_EAR_MOUTH_V1_4_CALIBRATION_PREFLIGHT_INCIDENT_REFEREE_2026-07-11.md`.
It records:

- process launches attempted under v1.4: exactly 1;
- scientific calibration attempts begun or completed: exactly 0;
- calibration/result JSON artifacts: 0;
- calibration/verdict raw-array directories: 0; and
- scientific or vehicle tokens: 0.

The failed process launch is never erased or relabeled. Because zero scientific
calibration began, v1.5 may authorize at most one new calibration launch after
all gates in §6 pass. That authorization is frozen here, before any scientific
bytes exist. A v1.4 command retry, a launch before v1.5 freeze, or a second v1.5
calibration launch is forbidden.

## 2. Two typed canonical JSON domains

### 2.1 Scientific artifacts: `C_sci` unchanged

Every v1.4 fixture, config, manifest, checkpoint record, calibration artifact,
verdict artifact, and raw-array registry retains the exact v1.4 encoding:

```text
C_sci(x) = UTF8(json.dumps(normalize(x),
                 sort_keys=true,
                 separators=(",", ":"),
                 ensure_ascii=true,
                 allow_nan=false) + "\n")
```

The existing `load_canonical_json` and `durable_canonical_write` remain reserved
for this domain. Spacing, alternate escaping, nonfinite floats, duplicate keys,
or byte drift fails provenance exactly as in v1.4.

### 2.2 Foundation durable events: `C_ctl`

Files under `program/events/*.json` are a different typed domain. Their exact
canonical encoding is the Foundation control plane's immutable serializer:

```text
C_ctl(x) = UTF8(json.dumps(x,
                 indent=2,
                 sort_keys=true,
                 ensure_ascii=false) + "\n")
```

The rig must consume them only through a new `load_foundation_event` path. For
an event path `program/events/<id>.json`, that path must fail closed unless all
of the following hold:

1. raw bytes equal `C_ctl(parsed_event)` exactly;
2. the parsed value is an object and its `id` equals `<id>`;
3. removing exactly `id`, `content_sha256`, and internal `_path` yields the
   event core, and `sha256(C_ctl(core))` equals `content_sha256`;
4. `id` ends with the first twelve hexadecimal characters of that digest;
5. the event has exactly one Git introduction commit on the current ancestry,
   the bytes at that introduction equal the current raw bytes, and the event's
   claimed candidate commit is an ancestor of both introduction and current
   `HEAD`; and
6. packet, kind, actor, role, stage edge, evidence, receipt set, and status
   snapshot equal the causal objects required by §3.

Compact reserialization of an event is invalid even when it parses to the same
object. Conversely, `C_ctl` must never be accepted for a scientific artifact.
Historical events are immutable and are not reformatted to satisfy the rig.

## 3. Exact causal lifecycle and cohort selection

The v1.4 search for exactly one historical `ready_to_fire` row is superseded.
Recovery intentionally leaves earlier ready/running rows in the append-only
history. The ordinary v1.5 lifecycle validator instead binds the current tail:

1. current packet stage is `running` and the final history row is its executor
   transition;
2. `load_foundation_event` validates that exact running transition, whose edge
   is `ready_to_fire -> running`;
3. the immediately preceding history row is the current built-rig referee's
   `ready_to_fire` transition;
4. that exact event validates under `C_ctl`, binds its current PASS evidence,
   and names one complete five-receipt built-candidate cohort;
5. each of those five receipt events and the PASS referee event validate under
   `C_ctl`, match their current verified packet artifacts, share the required
   causal built cohort, and bind exact Git blobs; and
6. the running transition names exactly one complete execution-manifest receipt
   cohort and its atomic status delta. The selected v1.5 manifest is verified;
   every strictly older active execution-manifest cohort is superseded; no
   unrelated or non-older cohort is changed.

Scanning all historical ready rows, accepting an arbitrary active manifest,
using the old v1.4 manifest, selecting a partial receipt cohort, or accepting a
receipt not causally available at the transition is
`RIG-INVALID-PROVENANCE`.

The control plane must implement and separately pass software review for the
exact execution-manifest selection in item 6 before v1.5 can launch. Legacy
events remain valid only on the pre-repair side of a causal Git cutover; no
timestamp or mutable allowlist may exempt a new transition.

## 4. Read-only production preflight

The v1.5 rig adds `--preflight --actor ear-mouth-executor`. It executes the
exact strict runtime/blob validation, complete production contract validation,
and ordinary lifecycle validation used at the head of `--calibrate`, then exits
without constructing or writing scientific state.

A successful preflight emits only a canonical stdout record containing
`mode="preflight"`, token `PREFLIGHT-MACHINERY-PASS`, current Git commit, actor,
current running-transition id, current ready-transition id, selected built
receipt ids, and selected execution-manifest receipt id. It creates or changes
no repository file, calibration/result JSON, raw-array directory, checkpoint,
RNG stream, candidate table, or selection state. The stdout record may be
preserved outside the repository as machinery evidence, but is never a
scientific artifact or claim token.

After the exact `ready_to_fire -> running` commit, the executor must run
preflight once from a clean worktree under the frozen environment. A preflight
failure blocks the packet and forbids calibration. A preflight PASS authorizes
only the single exact `--calibrate` command already frozen by v1.4 and the new
execution manifest. The calibration command must repeat the same lifecycle
validation before it creates the raw store, preventing drift between preflight
and fire.

## 5. Lifecycle mutation extension

The v1.4 M001–M132 table is retained unchanged. v1.5 appends exactly ten
isolated mutations M133–M142, in that order, from pristine state. Each must make
`P` the first false predicate and emit `RIG-INVALID-PROVENANCE`:

| id | sole mutation |
|---|---|
| M133 | compact-serialize an otherwise valid Foundation event |
| M134 | change only Foundation event whitespace or trailing LF |
| M135 | change one event field while retaining the old core hash |
| M136 | replace `content_sha256` with a wrong 64-hex digest |
| M137 | retain the content digest but change the event-id suffix/path |
| M138 | supply bytes or an introduction commit that is not the unique immutable Git introduction |
| M139 | delete one receipt from the current built candidate cohort |
| M140 | select the earlier v1.4 ready/review cohort instead of the current tail |
| M141 | select the superseded v1.4 execution manifest instead of the exact current cohort |
| M142 | make preflight create any scientific output path or advance any RNG/cursor state |

The positive lifecycle fixture must traverse the current ready transition, all
five built receipts, built-rig PASS, running transition, and exact execution
manifest through the ordinary loader. Testing only a detached serializer helper
is invalid. Machinery smoke now requires 142/142 exact mutation routes. As
before, smoke and preflight leave every scientific gate and token null.

## 6. Gate order after this amendment

No step may be skipped or combined with its referee:

1. content-address this amendment, the lifecycle fixture, and the unchanged
   parent v1.4 prereg/fixture as one complete v1.5 freeze-candidate cohort;
2. fresh preregistration referee attacks conservation, both byte domains,
   Git-introduction checks, tail/cohort selection, attempt accounting, the ten
   new mutations, and the no-output preflight; only PASS freezes v1.5;
3. a distinct builder produces a new complete rig/schema/requirements/config/
   adjudicator receipt cohort; unchanged files still receive new receipts so
   the reviewed cohort is complete;
4. machinery smoke and fresh built-rig review exercise all 142 mutations and
   the ordinary typed lifecycle path; only PASS reaches `ready_to_fire`;
5. the separately reviewed control repair must be integrated and exact full CI
   must pass;
6. a distinct executor writes a new canonical execution manifest disclosing
   the v1.4 aborted launch and zero completed scientific attempts. Its receipt
   begins `present` and the exact `ready_to_fire -> running` transition must
   atomically select/promote it and supersede the older manifest;
7. from the exact clean running commit, run one read-only preflight; and
8. only preflight PASS permits one calibration launch. Preserve every output
   unchanged and hand it to a distinct adjudicator. Verdict remains separately
   gated and unauthorized by calibration alone.

## 7. Token and failure semantics

`PREFLIGHT-MACHINERY-PASS` is machinery authorization only. It is not
`CALIBRATION-PASS`, an EAR/SEPARATION/MOUTH token, or evidence for a Living Mind
rung. Any preflight provenance failure emits `RIG-INVALID-PROVENANCE`, creates
no scientific artifact, and returns the packet to blocked through the lawful
control edge.

All v1.4 calibration and verdict first-failure precedence, tokens, and terminal
logic remain exact. A later calibration failure is a result and is never
repaired, rerolled, or rescaled. A later calibration PASS selects frozen
hyperparameters only; it does not itself promote a claim or authorize verdict
without the separately registered lifecycle gate.

## 8. Scientific and capability boundary

Even a future composite verdict PASS would establish only the preregistered
finite synthetic simultaneous three-symbol, two-object, externally requested
one-step task. It would not establish natural language, continual learning,
autonomous thought, agency, consciousness, scale invariance, thermodynamic
negentropy, or Raspberry Pi superintelligence. All three semantic claims remain
frontier and all 54 Living Mind rungs remain open until their exact independent
closure contracts pass.

