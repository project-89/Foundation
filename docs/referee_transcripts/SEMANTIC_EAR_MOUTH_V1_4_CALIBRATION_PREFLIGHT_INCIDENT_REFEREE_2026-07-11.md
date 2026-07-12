# Semantic ear–mouth v1.4 calibration preflight incident referee — 2026-07-11

**Verdict:** **FATAL for the executable v1.4 lifecycle boundary. Stop; do not rerun calibration.**

**Recommended packet state:** `running -> blocked`, followed by a narrow, freshly reviewed v1.5
preregistration cycle. No scientific token, claim promotion, or rung closure is licensed.

**Exact running base audited:**
`746378b6d9721c958814a9f20f2e71785bbbae7c`
(`program: begin semantic v1.4 calibration`)

The initially supplied long SHA `746378b512f854ad5d0341e1406df3b02b9ba12d` is not a Git object. The branch,
reflog, committed transition, and executor handoff identify the exact object above. Neither long SHA is
stored in the v1.4 scientific artifacts; the mismatch was conversational, not a durable provenance
mutation.

## Scope and independence

I reviewed the failed launch in a fresh ancestry-preserving worktree rooted at the exact running commit.
I did not author the preregistration, rig, control plane, ready transition, execution manifest, or launch.
I did not run `--calibrate` or `--run`, edit a scientific file, or inspect any favorable scientific output.
I independently checked the frozen files, the verified execution manifest, the exact event bytes,
Foundation's event serializer/hash, the rig's loader and call order, the runtime, and the executor
worktree's output paths.

A review finding nothing would be a failed review. This review finds one fatal cross-contract defect:
the rig requires Foundation control events to use the scientific artifact's compact JSON encoding, while
Foundation canonically and validly stores those events in its stable indented encoding. The first event
fails before calibration begins; all six later control events on the same path have the same mismatch.

## Exact frozen and execution identities

| object | bytes | SHA-256 | Git blob |
|---|---:|---|---|
| `docs/SEMANTIC_EAR_MOUTH_PREREG_V1_4.md` | 83,175 | `c7a017484e291e65a86e94012e338aa91581afa72132a7c7be9f04fafd6cb109` | `21d00b1bda369ab24e1f4a5fb47e2af28ed2213e` |
| `docs/SEMANTIC_EAR_MOUTH_V1_4_FIXTURES.json` | 79,520 | `052b6efb38c305e67b912dac417c460369180eba974b5e26bb572c96587290f4` | `3424f0c07676660000010fe32f7445be8713db66` |
| `experiments/ep_kuramoto/semantic_ear_mouth.py` | 423,977 | `8320a705a174f3c81716210ca27d80593a7e866bb2db8c1858d6559769f57f08` | `1fd802c7375da88619254a7b1534a74b24b056e0` |
| `experiments/ep_kuramoto/semantic_ear_mouth.schema.json` | 26,508 | `e3cd449d0de40c58ff7cf52b6152fe5b0dda462029c9156dd3630f8c72947a35` | `bd3e5bb438e80bf9396c8dcef9dd667007d40643` |
| `experiments/ep_kuramoto/semantic_ear_mouth.requirements.txt` | 32 | `e6a4eda44fde7ccef7e17633a36540f6818a964843859286e676b0cf490fb86f` | `efc4838594daa7a66ced0d80dc4e0c3de428997b` |
| `experiments/ep_kuramoto/semantic_ear_mouth_config.json` | 1,930 | `1988de6d835afb1d818b42abbb2b6a89d3382833137cd24f9b341d20765b4e9a` | `ca82f183b3a87d6c07039e07e6e1a2cf458adad7` |
| `experiments/ep_kuramoto/semantic_ear_mouth_adjudicator.py` | 5,517 | `1fb17c0f43d6f44f38422ee372cba6a5272ddf2dd07f4d6989b6bd022d8bb100` | `4be329ecef6e0c391f9ff89c8d1e0fc2567ad8c0` |
| `experiments/ep_kuramoto/semantic_ear_mouth_execution_manifest.json` | 4,344 | `52840e052f7ecdbab805f123ea44263a2cbfc715c81b436906dc533e88d0bcb8` | `94a0fd9d70210e871376e7950b0f10cff3f1a2a1` |

The manifest is valid compact canonical scientific JSON, is registered by receipt
`20260712T015658Z-LM-SEMANTIC-EAR-MOUTH-artifact-9bbfe6939dcb`, binds the exact five verified built
artifacts and their PASS/transition, freezes calibration only, and explicitly withholds verdict and rerun
authorization. It is not the malformed object.

## F1 — the event is Foundation-canonical and the rig rejects the wrong encoding

Foundation defines:

```text
stable_json(x) = json.dumps(x, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
event content hash = sha256(stable_json(event without id/content_sha256/_path))
durable event bytes = stable_json(the complete event)
```

The rig separately defines scientific canonical JSON as compact, ASCII-escaped JSON:

```text
json.dumps(x, sort_keys=True, separators=(",",":"),
           ensure_ascii=True, allow_nan=False) + "\n"
```

`verify_lifecycle` calls the rig's `load_canonical_json` on `program/events/*.json`. That helper requires
the raw bytes to equal the second encoding before it checks any event field. This is incompatible with
the first encoding by construction.

For the first rejected object,
`program/events/20260712T013945Z-LM-SEMANTIC-EAR-MOUTH-transition-b2fc7c1abe11.json`:

```text
raw bytes                                      2804
sha256(raw)                                    58f2ca5fb2618ea47aaaeb3719aac52382e2f68d5463f7d75f538eafc98ff604
raw == Foundation stable_json(whole event)     true
Foundation stable core bytes                   2642
sha256(Foundation stable core)                 b2fc7c1abe11f89fb98aefd5a8e0af063843e6539db6d87a38961da18fdc4f7c
declared content_sha256                        same
event id suffix                                b2fc7c1abe11, exact
rig compact whole-event bytes                  2347
sha256(rig compact whole event)                96e1df0992682c23b076021a94917115f34ff1b294ae44d142344cce98c009ef
raw == rig compact whole event                 false
```

`./foundationctl check --strict` accepts the exact running tree: 26 claims, 9 packets, 140 events,
18 organs, and 186 Lean nodes. It independently recomputes the same content hash, filename suffix,
introduction bytes, history edge, artifact rotation, and receipt ancestry. The event is therefore not a
historically invalid transition and must not be rewritten, compacted, or replaced.

This is not a one-file accident. The complete control-event set reached by the calibration lifecycle has
the following raw hashes; every row is exact Foundation stable JSON, has a valid Foundation content hash
and id suffix, and fails the rig's compact-byte equality:

| event | bytes | SHA-256(raw) |
|---|---:|---|
| ready transition `...b2fc7c1abe11` | 2,804 | `58f2ca5fb2618ea47aaaeb3719aac52382e2f68d5463f7d75f538eafc98ff604` |
| rig receipt `...59f3beb07a47` | 981 | `55e795db0b9abcba9329728af230958e2693703466ec18d80c0a80dabb8a304d` |
| schema receipt `...4119c8cc503d` | 854 | `474aff893c1c70615d14f317953989d0d977cf7dde8e3ad866e268519cc8f908` |
| requirements receipt `...e2628cda2790` | 953 | `ca581d3ba7ac62d65737748c4545a0f326216e6c405f0c61d0a88418719f3f16` |
| config receipt `...65211dba9900` | 873 | `708bd643df1e871b0ec699375d08e976470faace11dd4d54d4673174a2d6cd7e` |
| adjudicator receipt `...faefd36c0c3f` | 871 | `eec7787147459623fe48b29331234e4e3b46f8ee49c6274457d9d2171e1f07da` |
| built-rig referee `...79ec715a3923` | 1,837 | `4026168794cbd4bba71f4a6b221583149be1d745f49cdedc15719cb4387781b9` |

Changing only the first load would merely move the same failure to the first artifact receipt. The
required repair is a typed serialization boundary for every Foundation event consumer, not a special
case or event reformat.

## F2 — exact failure and zero scientific calibration

With the manifest's exact CPython 3.11.7 environment, NumPy 2.3.4, jsonschema 4.25.1, CPU-only setting,
and all five thread variables fixed to `1`, `validate_runtime(strict_blobs=True)` passes. The direct rig
predicate gives:

```text
RIG-INVALID-PROVENANCE: non-canonical JSON:
program/events/20260712T013945Z-LM-SEMANTIC-EAR-MOUTH-transition-b2fc7c1abe11.json
```

Calling only `verify_lifecycle("calibrate", "ear-mouth-executor")` reproduces the same error in 0.85 s.
This rules out a BLAS, Python, dependency, thread, dirty-tree, frozen-blob, or platform mismatch.

The call order in `run_calibration` is load-bearing:

1. validate the frozen runtime;
2. run the production machinery/contract validation bundle;
3. call `verify_lifecycle` and validate the control receipts;
4. only after it returns, build the scientific settle cursor, create the raw-array store, census the
   calibration/verdict splits, generate the calibration noise, and enter G0A/GB/G0B/G1/G2/G3/training.

Step 3 raised. The mutation-seed machinery bundle in steps 1–2 did execute; that is pre-run instrument
validation, not calibration evidence. No calibration seed, selected candidate, baseline calibration,
physical training, scientific gate, estimand, or token was produced.

Both the exact audit worktree and the executor worktree after its immutable blocked handoff have no:

- `semantic_ear_mouth_calibration.json`;
- `semantic_ear_mouth_calibration_arrays/`;
- `semantic_ear_mouth_results.json`; or
- `semantic_ear_mouth_verdict_arrays/`.

The executor worktree is clean. The exact command exited `1`; the executor did not rerun or repair it and
recorded the failing event's exact 2,804-byte hash. Thus this is an instrument-invalid **preflight
abort**, not a scientific calibration result, vehicle infeasibility token, null result, or favorable
selection opportunity.

## Classification

- **Rig invalidity:** yes. The reviewed rig cannot consume the authoritative control-plane objects its
  own lifecycle requires. The earlier built-rig PASS remains informative about weighted geometry and
  checkpoint accounting, but it did not exercise the actual post-transition lifecycle path and cannot
  authorize this executable candidate further.
- **Historical event invalidity:** no. The ready transition and its six downstream evidence/receipt
  events are content-addressed, Foundation-canonical, ancestry-valid, and strict-check clean.
- **Environmental mismatch:** no. The exact frozen runtime and blobs validate; the byte predicate alone
  deterministically reproduces the abort.
- **Scientific outcome:** none. All claims remain frontier and all 54 Living Mind rungs remain open.

## Preregistration consequence

The defect cannot be repaired honestly by compacting old events or by a quiet code-only retry. Frozen
v1.4 says canonical structured JSON is compact/ASCII, M128 attacks compact-to-spaced drift at P, and §9
says any substantive change creates v1.5 with a new receipt/review. The preregistration does not define a
separate canonical domain for Foundation events. Accepting a second byte language at P therefore changes
the set of provenance bytes the executable gate accepts. Under the conservative reading required after
an observed abort, that is substantive.

The same packet may lawfully recover through its existing append-only state machine:

1. The executor or adjudicator records `running -> blocked`, citing this exact preflight abort and zero
   scientific output. Preserve every old event, manifest, PASS, and failed-launch handoff.
2. The author records `blocked -> proposed` and writes a narrow v1.5 amendment. It must change no seed,
   split, candidate, threshold, null, selection budget, budget cap, statistic, token, or scientific gate.
3. v1.5 freezes two disjoint encodings:
   - scientific artifacts retain the existing compact `C_sci` byte law; and
   - Foundation events use exact `C_ctl = foundationctl.stable_json`, including indents, UTF-8/non-ASCII
     behavior, trailing LF, core-hash projection, event-id suffix, and immutable introduction bytes.
4. Add an independent `load_foundation_event` path. It must reject compact reserialization, whitespace
   drift, field drift, bad core hash, bad id suffix, wrong Git introduction, and wrong causal receipt set.
   Built review must exercise the ready transition, all five built receipts, the referee event, and the
   future calibration receipt through this ordinary lifecycle path.
5. Fresh prereg review/freeze, rebuild, a new complete five-blob receipt cohort, and fresh built-rig
   review are required. The v1.4 built cohort remains immutable history and becomes superseded only by a
   lawful atomic transition.
6. A new execution manifest must disclose this aborted process launch, bind the v1.5 receipts and
   reviews, state `scientific_calibration_attempts_completed = 0`, and authorize exactly one post-repair
   calibration launch. It must not silently reuse the v1.4 manifest.

This later launch is not a reroll of scientific data because no v1.4 scientific calibration began, but
that conclusion must be frozen in v1.5 before any bytes are generated. Calling the same command again
under v1.4, or relabeling the invocation without a new preregistration, is forbidden.

One control-plane detail must also be closed before the new launch: the current
`ready_to_fire -> running` gate requires at least one verified `execution_manifest` but does not bind an
exact manifest receipt in the transition or atomically supersede an older verified manifest. Recovery in
the same packet therefore needs a separately reviewed control repair that selects exactly one causal
execution-manifest cohort and records its receipt/status delta, or an equivalent fail-closed mechanism.
Do not leave both the v1.4 and v1.5 manifests active and let the old one satisfy the new run.

## Commands and results

```text
git rev-parse HEAD
  746378b6d9721c958814a9f20f2e71785bbbae7c

./foundationctl check --strict
  PASS — 26 claims, 9 packets, 140 events, 18 organs, 186 Lean nodes

exact Foundation-stable/core-hash versus rig-compact probe
  PASS — raw event is Foundation canonical; declared hash/id exact; compact bytes differ
  PASS — all seven lifecycle control events show the same typed mismatch

exact manifest interpreter + frozen thread environment:
  validate_runtime(strict_blobs=True)
  PASS — Python 3.11.7, NumPy 2.3.4, jsonschema 4.25.1, CPU, threads=1

verify_lifecycle("calibrate", "ear-mouth-executor")
  FATAL reproduced — RIG-INVALID-PROVENANCE/non-canonical ready transition
  elapsed 0.847 s; no scientific mode invoked

executor/audit output-path census and git status
  PASS — clean; calibration/result/raw-array paths absent
```

## Decision

Return **FATAL** for the v1.4 executable lifecycle boundary. Preserve the failed launch as evidence that
the preflight guard worked: it stopped an incompatible rig before nature was asked. Block the packet,
amend narrowly to v1.5, repair and re-review both the typed event adapter and exact-manifest control edge,
and only then authorize one calibration launch. No scientific token exists.
