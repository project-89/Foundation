# LMWORK-0058 compiled-GenViews forensic-path scope software review

Date: 2026-08-14  
Reviewer: `fresh-lm-core-software-referee`  
Packet role: `built_rig_referee`  
Review session: `20260814T084949Z-fresh-lm-core-software-referee-2d9de4db`  
Review kind: software  
Verdict: **PASS**  
Credit: **false**

## Review boundary

This is a fresh, work-bound review of submitted `LMWORK-0058` at the exact
submission-event introduction
`4eb6c177fc24e910a8969893aae704fddf197dd7` / tree
`7764309494dc72a08c4cbf0370630a2c5ce4077a`. The reviewed submission event is
`20260814T084548Z-LM-CORE-RIG-decision-fa938cee81ac`, content SHA-256
`fa938cee81ac9842dbc8a7562437c89799f669a14398b689f9c10d950c590ce8`,
introduced by that commit. It binds packet candidate
`f036433c8b9c14b9536d30d8f80db95aa6d9b265` / tree
`b5146ad7b9106fb8c0dbae1ca46a3499b31aee1d`.

The review was performed in an isolated worktree rooted directly at the
submission introduction. I ran read-only Git, JSON, byte, hash, and prospective
registry checks plus `./foundationctl check --strict`. I did not run tests,
rendering, GenViews, Lean or Lake, compilation, either negative gate, the
Foundation suite, or `ci/check.sh`.

## Exact authority and lifecycle

The clean pre-registration authority is exactly canonical-main commit
`152967680acb5cdafd7440c44588f8d94d3f8584` / tree
`115ba8d65122b423d51da68c3a502b88c0f1b0e1`. At that commit:

- `program/living_mind/work_registry.json` is 403,768 bytes with SHA-256
  `e1f9e07c52dea5183a30c5cea622ef16997f520bff822bf909c8dd7136c973e8`;
- `program/living_mind/work_registry.schema.json` is 10,394 bytes with SHA-256
  `cf0f77b50f89aa68baf345a3393b09504e1055e09e2633e921f57f0a784cf5ab`;
- the LM-CORE-RIG packet is the preimage identified below.

The registration event
`20260814T083438Z-LM-CORE-RIG-decision-ba24bc059068`, content SHA-256
`ba24bc059068ded31792ff32b72497b82f552f8a1166cd7e5a4befd7d2363115`,
was introduced at `47bb6407eec12c594a79ddf1c0ca9bbfbf99213f`. It binds the exact
8,235-byte ready work record with stable SHA-256
`259f891bd2057d94d889b4abfe88149a496d8b5cd8c10c112424109f61c3959b`.
The registration handoff was introduced at
`286d1685e5a9cf71940bdce3e521b15c08c40b99`. The candidate then changes only
the packet, and the submission commit changes only the work row's
`queue_state` from `ready` to `submitted` plus the append-only submission
event. The submitted row is 8,239 stable bytes with SHA-256
`e063b2098f06a4b6b306b8111cd7a2b9fad9d3121bf560a2a8b85c10f68e6560`.

## Packet mutation

`git diff-tree` reports one candidate path only:
`program/packets/LM-CORE-RIG.json`. Removing `write_scope` from the parsed
preimage and postimage produces equal objects. The old array is an exact prefix
of the new array, and all entries are unique.

| packet state | Git blob | SHA-256 | bytes | write-scope entries |
|---|---|---|---:|---:|
| preimage at `286d1685` | `a80b51b0d1cbaa65f2270b14605c8f7d778892cc` | `557d224ccef5602578a751fc11eecfd5a24fe24d13674524b1b8151f658febc3` | 5,783 | 33 unique |
| postimage at `f036433c` | `eb12c185de3d7f3452911b09dbaec8ceb597e259` | `ce767d4f319f4ddf8b6f72aa41ae9b41f9d9ad5fb45e7fee93e740b18520ce9c` | 5,873 | 36 unique |

The postimage appends exactly these three entries, in this order:

1. `ci/negative_test.sh`
2. `ci/rung_negative_test.sh`
3. `generated/registry.yaml`

No existing entry was removed, reordered, or duplicated. No packet field
other than `write_scope` changed. No wildcard-bearing scope was introduced.
All three paths were already tracked regular files at the bound main authority
and remain byte-identical in the candidate; none was covered by the preimage's
packet-prefix semantics, and all three are covered by the postimage.

## LMWORK-0057 prospective seam

The unregistered draft
`/tmp/LMWORK-0057.compiled-genviews-projection-dedup.row.json` is exactly 11,552
bytes with SHA-256
`36a27f5fabca5c079f6bc29f85e842c6d60e51df730e36ee9ff9410a98e76a7f`.
It has exact dependencies `[LMWORK-0052, LMWORK-0058, LMWORK-0059]` and eight
unique write-scope paths:

- `ci/check.sh`
- `ci/negative_test.sh`
- `ci/rung_negative_test.sh`
- `foundationctl`
- `generated/registry.yaml`
- `program/events`
- `program/living_mind/work_registry.json`
- `tests/test_foundationctl.py`

Packet-prefix comparison proves that the preimage fails to cover exactly the
three newly appended paths and no others; the postimage covers all eight.
After simulating only the prospective `LMWORK-0058` transition from submitted
to complete, all three dependencies are complete and the live aggregate work
registry validator returns zero errors with the draft appended in memory.

The draft preserves both hostile negative controls and the kernel-derived
`generated/registry.yaml`; it requires focused compiled/interpreted
equivalence and currentness checks while leaving the complete forensic replay
mandatory under the separately registered weekly/release/recovery lane. It
does not make generated output independent authority. At the reviewed root,
there are zero durable `LMWORK-0057` work rows and zero events whose
`payload.work_id` is `LMWORK-0057`: this amendment neither registers nor
executes that work.

## Dependency and custody audit

At the exact review root, `LMWORK-0052` and `LMWORK-0059` are complete and
`LMWORK-0056` remains blocked. The durable `LMWORK-0059` chain is intact:

- submission `20260814T074215Z-LM-CORE-RIG-decision-bd09eb8c53d9`, content
  SHA-256 `bd09eb8c53d93acbd1150e4f3a4b6eb040dfceee57bfd83f46a85e819e049d7a`,
  introduced at `6a1b6c09745c0278b54cf2ed186f584e8306695a`;
- fresh PASS review `20260814T075629Z-LM-CORE-RIG-referee-41c726603176`,
  content SHA-256
  `41c726603176931e08876120c0e60358a02bf4df652411db382fc5b2ee466979`,
  introduced at `27802a218687fdac17269c88136432c7585a487f`, binding reviewed commit
  `0fab60ed36351db7986bc9fd4f46c6ab36b1c72d`; its 12,760-byte report has
  SHA-256 `807134d89254eb54692806b1e1e0cb7171dbbfa9b78cacea877b243f653b42c7`;
- distinct adjudication `20260814T080215Z-LM-CORE-RIG-decision-05416dbce9ec`,
  content SHA-256
  `05416dbce9ecfd9e5cfe3b8a91b241f9119f6f816234e545e712da0bd258291e`,
  introduced at `91c981382080dd1b4126a8b870108ee65e799428`, with queue state
  `complete` and `credit=false`.

The packet assigns `codex-sol` to `integrator`,
`fresh-lm-core-software-referee` to `built_rig_referee`, and
`fresh-lm-core-evidence-adjudicator` to `adjudicator`. The 0058 registration
and submission were performed by the packet integrator. This review is by the
distinct packet-assigned built-rig referee in a fresh session and isolated
worktree. Any disposition must still be performed by the distinct assigned
adjudicator.

## Validation and verdict

`./foundationctl check --strict` passes at the exact submission introduction:
30 claims, 19 packets, 1,019 events, 18 organs, and 320 Lean nodes. The tree was
clean before the review artifact was written.

**PASS.** Candidate `f036433c` is the exact, minimal, creditless packet-scope
append authorized by `LMWORK-0058`. A distinct adjudicator may decide the
submitted work. This verdict grants no registration or implementation of
`LMWORK-0057`, no compiled/interpreted equivalence finding, no performance or
speedup claim, and no theorem, experiment, evidence, independent-validation,
integration, capability, packet, promotion, or rung credit.
