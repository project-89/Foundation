# Living Mind v2 activation recovery projection — fresh software/forensic review

Date: 2026-08-15  
Packet: `LM-CORE-RIG`  
Review kind: software / forensic recovery  
Verdict: **PASS**  
Credit: none  

## Question

Does the exact clean descendant `721ef80ac6d1bfc5389d00364d6763de3379bb0b` / tree `34c80cfad77f90646ca28e46f6cda36c8d2ce634` lawfully settle the successful prefix of the one permitted replacement activation replay from source `113a4ea0e8f9065e2808de676324f6bfe7d99e55` / tree `f32bc85c7872e0d83e59fdf2479de4343a51834d`, where the only failing gate was stale deterministic program views and the repair changed only those projections plus one recovery handoff?

Yes. The exact packet passes.

This PASS does not authorize another `ci/check.sh`, Lean build, GenViews build, test suite, negative control, rung control, activation replay, main advance, projection settlement beyond the reviewed chain, experiment, or scientific credit.

## Exact authority and ancestry

- Source: `113a4ea0e8f9065e2808de676324f6bfe7d99e55` / `f32bc85c7872e0d83e59fdf2479de4343a51834d`.
- Projection settlement: `6312d28b12358a98b443eb355ff88cc4f3101372` / tree `b36d81ee2873c192f66882db96176110e415abef`.
- Recovery handoff descendant: `e1ae58c6034343c42ff92e647c88eace94f689a8` / tree `1d269ada89705e2bdb9be9b17279cb4dbf6c02f6`.
- Terminal deterministic inventory settlement: `721ef80ac6d1bfc5389d00364d6763de3379bb0b` / tree `34c80cfad77f90646ca28e46f6cda36c8d2ce634`.
- `git merge-base --is-ancestor 113a4ea 721ef80` passed. The three commits are a single-parent chain in that exact order.
- The reviewed worktree was clean before review; `git diff --check 113a4ea..721ef80` passed; no active Foundation sessions existed.

## Telemetry custody

The vault `/tmp/foundation-telemetry.kDLkF9` was mode `0700`; all eight files inside were regular mode `0600`. The four receipt identities supplied by the recovery integrator match their exact bytes:

| Sequence | Gate | Receipt SHA-256 | Outcome |
|---:|---|---|---|
| 0 | `lean-build` | `c8911b0d85c200b6ac198c720271af4ac75f6af794aa0af017a27a12258c9e2b` | exit 0 |
| 1 | `genviews-axiom` | `26b033521e3b255f769d96be50ce81a20ff7aad28418e45a54fe0010671e9985` | exit 0 |
| 2 | `program-strict` | `e98406de074d3cc118de214fc3656ccfa81e9d9ce1d06acfbce1f39908022d0b` | exit 0 |
| 3 | `program-views` | `979ea3eac042f0376a5f5337d532301b9379b49a63b41dad6ec27892a93d5ec6` | exit 1, stale views only |

Each receipt reports valid instrumentation, complete child streams, no timeout, an empty failure marker, no transcript parse errors, and exact clean repository identity before and after at `113a4ea/f32bc85`. The ordered timestamps are contiguous from sequence 0 through 3. The transcript digests also match the four sidecars:

- lean-build: `3b69fdfd640cd3c4143c3c4045b0c0e59cd1c0da5071d5be72cc81ee0b58dad2`;
- genviews-axiom: `739c9ae56438255ef1bb054ffded2677d78b4bb63a04d45d6ffc3f70c6e4543b`;
- program-strict: `14c9b5b859b8f903eb21dd5ba3e1ae0156eea96a849eeb79d23f980bb28ef56c`;
- program-views: `6ccff3b6f14f513865e6de899352eecf99f37e48202205fbaa6bcd96f1ceb753`.

The vault contains no fifth gate receipt. The committed recovery handoff explicitly records that `ci/check.sh` was not rerun and that negative and rung controls were not run. Repository ancestry contains no corresponding workflow, test, result, or source artifact. This is sufficient custody for the bounded recovery question; it is not generalized proof about uninstrumented activity outside the packet.

## Mutation census

The complete `113a4ea..721ef80` diff contains exactly four paths:

- `generated/living_mind_inventory.json`;
- `generated/program_graph.json`;
- `generated/program_status.md`;
- new recovery handoff `program/events/20260815T082853Z-LM-CORE-RIG-handoff-d71f0993f4e8.json`.

Commit-local census:

- `6312d28` modifies only the three named generated projections.
- `e1ae58c` adds only the recovery handoff and refreshes those same three projections.
- `721ef80` modifies only `generated/living_mind_inventory.json` to settle the handoff's deterministic Git-introduction metadata.

All other tracked bytes are identical by the Git tree delta. In particular, the activation certificate remains SHA-256 `ce4f8e06c59ff8a46e03d2609c47e6dadbc064616f16868f4a8bbd3f85a3e912`, and the work registry remains SHA-256 `092983b75f3b6d14893e6f8bca6db3fafcf8109fc95b25b63cb46b7fa2d99366`. Git blob identities for `foundationctl`, `ci/check.sh`, `ci/negative_test.sh`, `ci/rung_negative_test.sh`, `work_activation.json`, `work_registry.json`, and `work_registry.schema.json` are identical between source and terminal descendant. No Lean, source, policy, schema, workflow, test, registry, activation, claim, packet, or scientific evidence byte changed.

## Independent read-only validation

The fresh referee ran only the allowed non-mutating checks at `721ef80`:

- `python3 foundationctl render --check` → `PROGRAM VIEWS CURRENT`;
- `python3 foundationctl check --strict` → `PROGRAM CHECK PASS: 30 claims, 19 packets, 1080 events, 18 organs, 320 Lean nodes`;
- HEAD/tree, ancestry, commit-local and aggregate diff, `git diff --check`, clean status, and session inspection all passed;
- `python3 foundationctl sessions` → `no active sessions`.

No Lean command, test, build, CI, negative control, rung control, replay, or write-render command was invoked by this referee.

## Ruling

**PASS.** The successful one-shot prefix is valid and source-identical. Gate 3 detected only stale deterministic projections. The descendant chain performs precisely the smallest lawful repair: three generated views, then one recovery handoff and its deterministic inventory settlement. The activation source and all executable/scientific authority are untouched.

The recovery may be adjudicated as complete at this descendant. Canonical `main` must not be advanced by this referee. Any later main advance, v2 publication, or experiment registration remains a separate integration act with its own clean-head and authority checks.
