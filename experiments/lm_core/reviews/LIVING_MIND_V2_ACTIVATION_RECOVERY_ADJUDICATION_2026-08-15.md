# Living Mind v2 activation recovery — independent adjudication

Date: 2026-08-15

Packet: `LM-CORE-RIG`

Role: `adjudicator`

Actor: `fresh-lm-core-evidence-adjudicator`

Disposition: **PASS / complete**

Credit: **none**

## Question and authority boundary

Does the exact projection-current descendant
`40029dd808b7b4cbd65d206cc6fb2d0f7fee6363` / tree
`6e021b9ae6b27135bb6b0592f18b72b19807bef1` lawfully complete the bounded
recovery of the one permitted Living Mind v2 activation replay whose exact
source was `113a4ea0e8f9065e2808de676324f6bfe7d99e55` / tree
`f32bc85c7872e0d83e59fdf2479de4343a51834d`?

Yes. The recovery is accepted creditlessly as packet-scoped operational
completion. This is not a second adjudication of `LMWORK-0062`.
`LMWORK-0062` remains authoritatively complete under its existing decision
event `20260814T183325Z-LM-CORE-RIG-decision-7f1f37df329e`. The recovery review
event is intentionally packet-scoped and is not a work-bound referee event.

The current control plane has no lawful generic packet-decision primitive for
this disposition. `lm-work-adjudicate` would falsely create a second work
decision, `transition` would change the unrelated `LM-CORE-RIG` packet stage,
and `lm-work-cutover-activate` would attempt a forbidden second activation.
Accordingly, the durable authority for this bounded recovery acceptance is
this independent adjudication memo plus its terminal packet handoff. No custom
decision event is fabricated.

## Exact review lineage

- The source is the clean activation-custody handoff commit
  `113a4ea0e8f9065e2808de676324f6bfe7d99e55` / tree
  `f32bc85c7872e0d83e59fdf2479de4343a51834d`.
- Projection repair `6312d28b12358a98b443eb355ff88cc4f3101372`
  changes only `generated/living_mind_inventory.json`,
  `generated/program_graph.json`, and `generated/program_status.md`.
- Recovery handoff descendant
  `e1ae58c6034343c42ff92e647c88eace94f689a8` adds only
  `program/events/20260815T082853Z-LM-CORE-RIG-handoff-d71f0993f4e8.json`
  alongside those same three deterministic projections.
- `721ef80ac6d1bfc5389d00364d6763de3379bb0b` / tree
  `34c80cfad77f90646ca28e46f6cda36c8d2ce634` settles only the deterministic
  inventory introduction metadata.
- Fresh review report commit
  `10ea35323a0b5b1aa1945818c54912507deffcf2` adds only
  `experiments/lm_core/reviews/LIVING_MIND_V2_ACTIVATION_RECOVERY_PROJECTION_FORENSIC_REVIEW_2026-08-15.md`.
  The report is SHA-256
  `ea1869babae7ae0f85653b2011437036d78da7b1d34c4726c130b3dadb19091d`,
  6036 bytes, and returns creditless `PASS`.
- The PASS event is introduced exactly by
  `f718c69a0d6e4d0a5fbe806c1c14fc085f900239` / tree
  `39d9b3c30744f4479f84b970111b479c83796be5`, whose sole parent is the
  report commit. Event
  `20260815T084112Z-LM-CORE-RIG-referee-b94efdf9d5c0` has content SHA-256
  `b94efdf9d5c02b2dd22153d8794e11969b977b5caeeac46f1e3b557a45bda859`;
  its whole canonical file is SHA-256
  `32e1f2055f9131ae2e150b71e5efd29eaed4567c8f40b6c0f6deda052bbe036a`,
  1627 bytes.
- Referee handoff `ea52d87cd8971830058dce30ede995d22d143772`,
  deterministic settlement `c28041c0d64421bd1da01ce6523d11693332a00d`,
  projection handoff `eb06b2dd2bab810e6ba22168f3ab120bc27c9eef`,
  and final inventory settlement
  `40029dd808b7b4cbd65d206cc6fb2d0f7fee6363` form a direct single-parent
  descendant chain. The last commit changes only
  `generated/living_mind_inventory.json`.

Both `git merge-base --is-ancestor 113a4ea f718c69` and
`git merge-base --is-ancestor f718c69 40029dd` pass. The report and PASS-event
paths each have exactly the named introduction in this ancestry.

## Durable telemetry custody

The durable vault is
`/Users/parzival/.codex/run-artifacts/foundation-activation-recovery-20260815/foundation-telemetry.kDLkF9`.
At adjudication it is mode `0700` and contains exactly eight singly enumerated
regular files, each mode `0600`: four gate receipts and four event sidecars.
The receipts and matching sidecars are:

| Sequence | Gate | Receipt SHA-256 | Sidecar SHA-256 | Outcome |
|---:|---|---|---|---|
| 0 | `lean-build` | `c8911b0d85c200b6ac198c720271af4ac75f6af794aa0af017a27a12258c9e2b` | `3b69fdfd640cd3c4143c3c4045b0c0e59cd1c0da5071d5be72cc81ee0b58dad2` | exit 0 |
| 1 | `genviews-axiom` | `26b033521e3b255f769d96be50ce81a20ff7aad28418e45a54fe0010671e9985` | `739c9ae56438255ef1bb054ffded2677d78b4bb63a04d45d6ffc3f70c6e4543b` | exit 0 |
| 2 | `program-strict` | `e98406de074d3cc118de214fc3656ccfa81e9d9ce1d06acfbce1f39908022d0b` | `14c9b5b859b8f903eb21dd5ba3e1ae0156eea96a849eeb79d23f980bb28ef56c` | exit 0 |
| 3 | `program-views` | `979ea3eac042f0376a5f5337d532301b9379b49a63b41dad6ec27892a93d5ec6` | `6ccff3b6f14f513865e6de899352eecf99f37e48202205fbaa6bcd96f1ceb753` | exit 1: deterministic views stale |

Every receipt reports valid instrumentation, complete child streams, no
timeout, no transcript parse errors, an empty failure marker, and exact clean
repository identity before and after at `113a4ea` / `f32bc85`. There is no
fifth receipt. The first three gates are the successful prefix. The fourth
gate is the sole failure, and the reviewed Git mutation census proves that its
repair is confined to the three stale generated projections and the recovery
handoff lineage. The adjudicator did not rerun the replay, Lean, GenViews,
tests, CI, negative control, or rung control.

## Preserved authority and currentness

The following Git blobs are identical between source `113a4ea` and terminal
descendant `40029dd`:

- activation certificate blob `71f46025e3a4122c30367db6b35cfc2a056754ae`,
  whole-file SHA-256
  `ce4f8e06c59ff8a46e03d2609c47e6dadbc064616f16868f4a8bbd3f85a3e912`;
- work registry blob `0e950bcac27fb89f9e21f3fadc68bf2395ee5be2`,
  whole-file SHA-256
  `092983b75f3b6d14893e6f8bca6db3fafcf8109fc95b25b63cb46b7fa2d99366`;
- `foundationctl` blob `8b8d678fca3bd8fd5cc6faf47d82689de0e18da7`;
- `ci/check.sh` blob `52d2b40ef7beaddfb47529b3c9b268077edd112d`;
- `ci/negative_test.sh` blob `2de5a92866b036e456ca4ccc999b5206f595f43c`;
- `ci/rung_negative_test.sh` blob `a655f541dcf1ac6075c529fdd049c6dd70a04645`.

At exact terminal descendant `40029dd` the isolated worktree was clean,
`git diff --check` passed, `foundationctl render --check` returned
`PROGRAM VIEWS CURRENT`, and `foundationctl check --strict` returned
`PROGRAM CHECK PASS: 30 claims, 19 packets, 1083 events, 18 organs, 320 Lean
nodes`. No active Foundation session existed before this distinct adjudicator
took the narrowly scoped packet lease.

## Ruling

**PASS / complete, creditless.** The one permitted activation replay produced
a valid, clean, source-identical successful prefix. Its only nonzero gate was
the deterministic program-view check, and the complete descendant mutation
is the bounded projection/handoff/review settlement described above. The
activation certificate, registry, executable control plane, CI scripts, Lean
and scientific authority remain unchanged.

This ruling grants no second `LMWORK-0062` disposition, activation, replay,
experiment, theorem, evidence, integration, promotion, capability, packet,
rung, or scientific credit. It does not advance `main`. Any projection refresh
needed solely because this memo and its terminal handoff become new tracked
history is a separate deterministic settlement; it is not permission to rerun
the activation or its gates.
