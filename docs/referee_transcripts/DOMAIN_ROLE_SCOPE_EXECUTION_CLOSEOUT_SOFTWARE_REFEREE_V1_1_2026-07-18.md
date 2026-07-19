# Domain role-scope execution closeout software referee v1.1

Date: 2026-07-18  
Packet: `OPS-DOMAIN-ROLE-SCOPE`  
Review kind: `software`  
Referee: `fresh-role-scope-built-referee`  
Session: `20260719T015632Z-fresh-role-scope-built-referee-9a01ba95`  
Verdict: **FATAL**

## Exact review target

The clean intake object was branch `codex/fluid-ci-count-repair`, commit
`447fed2e08644d43fd7a07bae9d0fc2d5b99aaef` (`H`), tree
`389e894d6f7aff6edd96e1945159ae33bd1a852f`, with zero porcelain bytes.

The v1.1 source commit is
`90d92cc469274f5373ba58dbdb9b9f65fed23235` (`S`). It adds exactly the
contract and runner. Their current bytes still equal their immutable `S` blobs:

- contract: 51,899 bytes, SHA-256
  `5810c255261a53013ea51bb0cdb14ab0bb795f9b02b5836866a2eaecfb28a87f`;
- runner: 197,477 bytes, SHA-256
  `6c6081b8c4369e1c788a9257d1373a732211cc132c43c9337a79b72309885b3d`.

The receipt-introduction commit is
`4456986ee51dd9cf1742aa274bfd8bd7808fd11a` (`R`), with sole parent `S`.
It changes exactly the packet and these two receipt events, in this order:

1. `20260719T014703Z-OPS-DOMAIN-ROLE-SCOPE-artifact-d672ae47cf2b`;
2. `20260719T014746Z-OPS-DOMAIN-ROLE-SCOPE-artifact-f522561a96c4`.

Both content digests recompute exactly. Each event's commit, receipt ID, path,
kind, byte count, and SHA-256 join its packet row, and every current source and
event byte sequence equals the corresponding immutable introduction blob.

## What passed static challenge

The v1.1 repair materially closes the four v1.0 findings while preserving the
old FATAL report, referee event, blocking transition, and versioned reopen as
immutable scars.

- F1 is closed in the artifact semantics by the frozen current-lineage source
  `L`, fresh `--no-local --no-hardlinks --no-checkout` clone `C`, detached exact
  target checkout, distinct common directory, and repeated identity checks.
- F2 is closed by duplicate/nonfinite rejection, canonical v1.1 JSON,
  recursively closed carrier validators, and exact base64/byte/SHA raw-stream
  bindings. The immutable v1.0 blob has a narrow legacy loader and is not
  spuriously subjected to v1.1 canonical reserialization.
- F3 is closed by the frozen two-receipt complete-output transaction: ordinary
  verified log plus verified `gate_role=verdict` verdict, with exact source and
  registration commits.
- F4 is closed by explicit STOP, post-running incident, complete FAIL, and
  complete PASS lifecycle mappings, including no-rerun recovery scars.

The runner parses as Python AST and mirrors the frozen packet, target
commit/tree, interpreter, Git path, command vectors, strict success line,
authority boundary, and eleven-check order. Static call-surface inspection found
no unlink, rename, replacement, chmod repair, shell launch, direct ref write,
hook bypass, object replacement, ref packing, garbage collection, or crash
schedule. Its only Git mutations are the expressly frozen fresh clone and
detached checkout; target launches use direct argv, a closed sanitized
environment, exclusive durable journal/marker/raw files, one launch per command,
and recovery crosslink validation before publication.

Those passes do not cure the lineage defect below.

## FATAL finding

### F1.1 — The frozen review-generation ancestry is already impossible from the mandated intake HEAD

The v1.1 contract freezes the review generation as an exact linear
`S -> R -> Q -> B` chain. It requires report-only commit `Q` to have sole parent
`R`, and review/transition commit `B` to have sole parent `Q`. The runner enforces
the same predicate in `validate_generation_records`: the report's reviewed
commit must have parent tuple exactly `(receipt_intro,)`.

Current `H` is not `R`. It is a distinct sole-parent child of `R` that changes
the two generated views and adds builder handoff event
`20260719T015102Z-OPS-DOMAIN-ROLE-SCOPE-handoff-5aed39e92c04`. Therefore a normal
report-only `Q` created from the required clean current HEAD must have sole
parent `H`, not `R`. Such a `Q` would be rejected by the runner's frozen
generation validator even if every report, receipt, rotation, and transition
field were otherwise exact.

Making `Q` parent `R` would require abandoning or rewriting the mandated current
branch lineage, orphaning/replaying `H`, or directly manipulating the branch
ref. None is authorized by this review, and all would replace the reviewed
intake rather than validate it. The contradiction is thus present before report
publication and cannot be repaired by the referee transaction.

## Verdict and authority boundary

**FATAL.** The contract, runner, receipt joins, historical scars, and individual
execution semantics are statically green, but the frozen generation topology
cannot accept a lawful review built on the mandated current HEAD. The packet
must take `building -> built_referee_blocked` with no artifact-status rotation.

This was a static/read-only merits challenge before the official report
transaction. No runner mode, self-check, preflight, clone, target test, strict
evidence command, CI, science, integration, promotion, execution, or
adjudication was run or authorized.

## Required successor

Repair the successor generation contract and runner together so they explicitly
account for the immutable builder handoff commit between `R` and `Q`, or produce
a newly reviewed receipt generation whose actual branch ancestry already
matches its frozen `S -> R -> Q -> B` topology. Do not improvise around the
lineage check and do not fire v1.1.
