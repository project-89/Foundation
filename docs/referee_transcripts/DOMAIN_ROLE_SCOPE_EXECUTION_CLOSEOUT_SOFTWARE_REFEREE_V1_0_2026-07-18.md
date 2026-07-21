# Domain role-scope execution closeout software referee v1.0

Date: 2026-07-18
Packet: `OPS-DOMAIN-ROLE-SCOPE`
Review kind: `software`
Referee: `fresh-role-scope-built-referee`
Session: `20260718T220147Z-fresh-role-scope-built-referee-957e8d6e`
Verdict: **FATAL**

## Exact review target

The clean intake object was branch `codex/fluid-ci-count-repair`, commit `0bd0ec24efdb5e11b02de0f414f64020ecac3bf2`, tree `b0cd00de6ba8a2f24441884f54c03fe362769b9c`, with zero porcelain bytes.

The official built-review receipt set is exactly one receipt:

- `20260718T214816Z-OPS-DOMAIN-ROLE-SCOPE-artifact-df1e82e31347`, content SHA-256 `df1e82e313477f0c244299fe95eed0dbdd7676fd54018db1893356662fa36c42`, file SHA-256 `f3ffa3e507fb8a5273e2c39af303df9300c79a56dc7e449629aac2440ca7288b`, 1,041 bytes. It binds the closeout manifest at introduction commit `9f616e6f09f1d3d72a689164cd0d3c955dcfa2d0`, 12,884 bytes, SHA-256 `ff505dfdd98e5c79bb16e12ac024efdb0e6f5b7b2e6c59a2e8eed9e97598faaf`, as `gate_role=built_candidate`, `status=present`.

Two other receipts were audited for consistency but are deliberately excluded from the official built-review receipt set:

- execution-manifest receipt `20260718T214745Z-OPS-DOMAIN-ROLE-SCOPE-artifact-97d065d40381`, content SHA-256 `97d065d4038168eb40a849b4ffc36225c592fd8067eb30f729ea92314bbbacf0`, file SHA-256 `b910a8c2449817f7b073543f327e636910a07c4da4370e76811c33035151e4e6`, 989 bytes; and
- historical built receipt `20260718T003010Z-OPS-DOMAIN-ROLE-SCOPE-artifact-7442a33aa517`, content SHA-256 `7442a33aa517ad174fc1a5d1718433be4778e1f2fbd67ef7b4b15388eff27a00`, file SHA-256 `d96a1db79e213df1c807b56fc0815f19f5f1cb7bf7910a88e0275e38993bbb36`, 1,004 bytes.

The two v1.0 manifests were introduced together at `9f616e6f09f1d3d72a689164cd0d3c955dcfa2d0`; their two receipt events and packet rows were registered together at `3bde329ab05f60de272c7f8ac73be9b197c846ca`. The historical receipt introduction is an ancestor of that cohort. There is exactly one new `present` built candidate.

## What passed static challenge

The scope repair itself is narrow and ancestry-preserving. From `69819eb907782d1379e61582eb45bbda4787cdc7` through the Phase A handoff `3d64adc738d34338ddd364f79c0169fc9875b4cf`, only the packet, its transition/handoff events, and generated views changed. The packet added exactly six concrete execution-closeout paths and no glob.

The manifest-bound implementation, policy, schemas, focused integration test, README, historical design/software artifacts, and `PHY-FLUID-MIGRATION` packet match their frozen blobs, byte counts, and SHA-256 values. The interpreter and host identity also match: CPython 3.11.7, executable SHA-256 `6999015a1fc8a43b8fe5381135cd1b49b0349a77b9717fae9f92d58fd662a8ab`, `pyvenv.cfg` SHA-256 `8118e5c297f7f33d66eb737e894732b8de72c196ac6dec075608263ad75bf098`, macOS 15.6.1 build 24G90, arm64, Git 2.44.0. The future execution log, verdict, and adjudication paths are absent.

The committed focused test statically covers the positive exact path, sibling/descendant denial, stale-scope revocation, nonpromotion, and ordinary unscoped-prefix control. No code, policy, schema, test, science, or historical receipt drift was found.

Those facts preserve the earlier implementation evidence. They do not cure the following prospective execution defects.

## FATAL findings

### F1 — Source materialization has no mechanically satisfiable frozen topology

The execution manifest freezes the clone at `3d64adc738d34338ddd364f79c0169fc9875b4cf` / tree `4ffb9dab6d34ce5cc5f9cf32acc4e89ff9fb7f0a`, and its preflight requires both “the source worktree and isolated clone” to have that exact identity and zero porcelain bytes. Yet the reviewed lifecycle necessarily advances the live executor worktree beyond that object before `ready_to_fire->running`. The materialization section merely names “the clean Foundation Git repository containing” the candidate and does not freeze a separate exact-`3d64adc` source worktree, source path, source creation transaction, or a rule resolving the conflict between “containing” and “exact required HEAD/tree.”

An executor therefore cannot derive one mandatory source topology from the frozen bytes. Choosing the later lifecycle tip violates the exact-source preflight; inventing a new detached source worktree adds an unfrozen operational step and identity. This is a launch-control ambiguity and fails closed before execution.

### F2 — Log framing and verdict serialization are noncanonical

The capture contract says only that the text log has a UTF-8 header followed by four “length-delimited sections.” It does not freeze the header keys/order/encoding, delimiter bytes, length grammar, newline treatment, section ordering markers, or an unambiguous parser. The verdict is named as a JSON path, but no required keys, types, canonical serialization, raw-stream references, digest bindings, status token field, or schema are frozen.

Consequently two incompatible log/verdict encodings can both satisfy the prose, and a later adjudicator cannot mechanically distinguish a faithful byte-for-byte receipt from a plausible reconstruction. SHA-256 over an underspecified container authenticates whichever encoding the executor invents; it does not supply the missing grammar.

### F3 — The verdict artifact/receipt transaction required by policy is absent

Policy requires at least one `status=verified`, `gate_role=verdict` artifact for `running->adjudicating`. The v1.0 packet presently contains no verdict row. That is appropriate before execution, but the prospective contract never freezes:

- the log and verdict artifact `kind` values;
- which outputs receive receipts;
- the exact `record-artifact` invocation count;
- the receipt introduction commit(s) and atomicity rule;
- the verdict row’s `gate_role=verdict` and initial `status=verified`; or
- whether the log has a non-gating row and what its status must be.

The closeout manifest freezes those details for its own two-manifest registration cohort, proving the program knows how to specify such a transaction, but it does not do so for execution outputs. The future executor would have to invent lifecycle-critical packet metadata after review. A successful command run could therefore be stranded in `running`, or be made transitionable only through an unreviewed choice of kind, gate role, status, and receipt count.

### F4 — Failure tokens are not mapped to complete lifecycle outcomes

The manifest defines a preflight STOP token, a complete FAIL token, retention on interruption/timeout/incomplete capture, and a no-rerun rule. It does not define which artifacts must exist or which policy-legal transition must occur for:

1. preflight STOP before either command;
2. failure after the first command or during the second, including incomplete capture; and
3. a complete, fully captured FAIL.

This matters because the packet must transition to `running` before execution authority, while policy offers materially different routes (`running->blocked`, `running->adjudicating`, or an evidence-bound `running->void`). A preflight STOP may have no log/verdict at all; a partial run may be unable to satisfy the unspecified verdict transaction; and a complete FAIL is not mapped to a particular executor/adjudicator responsibility or terminal token. “Preserve and stop” is scientifically conservative but is not a durable Foundation lifecycle contract.

## Verdict and authority boundary

**FATAL.** The unchanged role-scope implementation remains previously verified, but v1.0 is not ready to fire. The defects are in prospective materialization, evidence serialization, receipt registration, and failure closure. No focused test, strict execution campaign, full CI, Lake, Lean, GenViews run, science action, promotion, integration, or claim/rung credit is authorized by this review.

The lawful transition is `building->built_referee_blocked`. It must bind only receipt `20260718T214816Z-OPS-DOMAIN-ROLE-SCOPE-artifact-df1e82e31347`; FATAL performs no artifact-status rotation. The execution-manifest receipt and historical built receipt remain exactly as registered.

## Required successor

Do not repair either v1.0 manifest in place. A versioned successor must receive a new artifact/receipt cohort and fresh built review. At minimum it must freeze:

1. one unambiguous source topology, including exact source and detached execution-object identities;
2. a canonical, parseable log framing and verdict JSON schema/serialization with exact raw-stream bindings;
3. exact log/verdict artifact kinds, receipt counts, introduction/atomicity rules, packet gate roles, and statuses sufficient for policy replay; and
4. an exhaustive mapping from preflight STOP, partial/incomplete run, complete FAIL, and PASS to retained artifacts, responsible actor, and policy-legal transition.

Until then, the small machine stays on the bench: scientifically unharmed, operationally blocked, and not permitted to improvise its own launch ledger.
