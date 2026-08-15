# R9 execution-custody forensic report — FATAL, non-authoritative

Date: 2026-08-15  
Work: `lmw2-c489904d5dd07b62b084d03fb9626785`  
Published WorkSpec object: `00016452f1fe5bd9c4a26e159d58df0b58f8794efcca48ca0ca815e9a4e3457a`  
Review custody: `fresh-lm-core-software-referee`, session `20260815T145609Z-fresh-lm-core-software-referee-191ee14e`  
Verdict: **FATAL for execution under the published R9 contract**

This report is deliberately non-authoritative. No schema-valid v2 Review can represent this verdict against the WorkSpec, and no terminal Decision can lawfully close the work. The report records the stop condition without fabricating an object.

## Exact boundary

The review branch is rooted at producer stop commit `4bec5263af379a3cc353f7256b602c99585dac0c`, tree `5fc75339d1580d07b7fa851d72f7184970eb6bdc`, whose sole parent is canonical published-main commit `1b850959e4ab991ada1893b6ec59efd1f6f6e1f4`, tree `ab87f7ddc729a4fa5cdd0ef5443c7b802e682f4c`.

The producer stop event is `program/events/20260815T145112Z-LM-CORE-RIG-handoff-06f3bfcd96e5.json`, Git blob `16dd81c90fb26c288c7c43be49fa6c1f65620bf7`, file SHA-256 `808d695157b03e48cf5c1a288f6df4523740bb61e2713f173821ca3540b0236c`, 1,582 bytes. It records a clean stop before implementation, exact commands, receipts, Candidate publication, v2 activity, or producer session. The stop commit adds only that event.

The published WorkSpec file is `program/living_mind/work_objects/lmw2-c489904d5dd07b62b084d03fb9626785/work_spec/00016452f1fe5bd9c4a26e159d58df0b58f8794efcca48ca0ca815e9a4e3457a.json`, Git blob `55181cebca142a6bbd6bbc14dbc62b51f22cd881`, file SHA-256 `0910872155d0e3b2c5b513db3bc9c28eb4c9cca75e6087d4205b2f7be601a91c`, 8,219 bytes. Its stable-object digest is the object identifier above.

The exact out-of-repository build contract is `/tmp/FOUNDATION_V2_EPOCH1_BOOTSTRAP_COMPILER_BUILD_CONTRACT_R9_2026-08-15.json`, SHA-256 `1081d76450313b1e49832977dab73c740e258a3475bd85a25179b22a59cfe9f9`, 49,502 bytes. The bound protocol schema is `/tmp/FOUNDATION_V2_EPOCH1_BOOTSTRAP_PROTOCOL_SCHEMA_R9_2026-08-15.json`, SHA-256 `2db498304cb063ea80445eef01c44d83c7fae6b38eb740c22eb02ad1efbf0461`, 49,322 bytes.

## P0-1 — the required execution custody does not exist

The contract's immutable execution rule requires `foundationctl/MCP lm-run only`. Under one bootstrap lock, its evidence model also requires typed, live, mutually consistent session, activity, claim, lease, operation, and reservation records. The protocol's `custody_snapshot` requires selected paths for session, activity, claim, lease, operation, and reservations; its `live_record.record_type` enumerates those records plus the bootstrap lock.

At the bound predecessor, `foundationctl lm-run` is the legacy registry runner. In `foundationctl` Git blob `8b8d678fca3bd8fd5cc6faf47d82689de0e18da7`, file SHA-256 `07ee47bc109002252905343e61ddfdfa29e786d990834a8a7b079ea7b0fca776`, 817,305 bytes, `run_living_mind_command` begins at line 13,858. It authorizes a legacy claim against a legacy work-registry command, requires the command profile `registered_science`, mutation class `isolated_output_only`, and an enabled execution contract. It seals a request whose response is `state: pending`, `trusted_supervisor_required: true`, and `execution_authorized: false`. It does not execute any R9 WorkSpec command or mint a v2 receipt.

The v2 activity operation is expressly local and non-authoritative. `cmd_lm_work_activity_start` at lines 15,237–15,271 verifies only that the target object occurs in the work closure and then writes one expirable activity record. It does not establish or validate the R9 claim, lease, operation, reservation, or bootstrap-lock members.

Therefore neither of the tempting paths is lawful:

1. Current v2 session/activity plus direct execution violates the immutable `lm-run only` rule and cannot truthfully populate the required custody snapshot.
2. Legacy `lm-run` cannot select or execute the R9 WorkSpec commands and returns only an unauthorized pending request.

The three commands are unspent. Executing them now, inventing missing custody rows, or constructing receipts from direct process output would turn a clean stop into counterfeit evidence.

## P0-2 — the v2 Review channel cannot encode the required failure

The WorkSpec requires a `software` Review. The exact Review schema, Git blob `096da424a445cd817b726837c150b9a9ccd77047`, file SHA-256 `e27fa8ca3cd680720ffdcb5882d38bc64794572c7b1b537d3df59e6944a347dc`, 8,162 bytes, requires every `review_kind: software` object to target a `candidate`. The kernel repeats the same matrix in `experiments/lm_core/command_center/work_objects.py`, Git blob `ef155e3e078fec52c9a9b8cfd6c6492c0719f322`, file SHA-256 `68e27fd3635ded7219b46c38473eb417ac7ebae45d001a3e2c061427407311c6`, 120,387 bytes, lines 1,201–1,208: software Reviews may target only Candidates.

No Candidate exists, correctly. A software Review against the WorkSpec is therefore schema-invalid. A contract or prereg Review could name a WorkSpec at the schema layer, but the active WorkSpec allows neither `contract_reviewer` nor `prereg_reviewer`; closure validation rejects any principal role outside the WorkSpec allowance. Such an object would also be invalid. No Review object was published.

## P0-3 — no terminal Decision can close or supersede this WorkSpec

The WorkSpec does allow `decision_maker`, but the kernel rejects every non-complete disposition without terminal Review evidence (`work_objects.py` line 1,430). Because P0-2 makes all applicable Review paths impossible before a Candidate, a blocked, corrected, or superseded Decision cannot truthfully be published. No Decision was created.

## Minimal lawful resolution

Treat R9 as **registered but inert by contract and manual exclusion**. Do not schedule it, execute its exact commands, publish a Candidate, or claim a terminal v2 disposition.

The smallest truthful continuation is a fresh work ID and question key, not a generation-1 successor of this dead-ended closure. That replacement must do one of the following before publication:

- bind execution and receipt evidence to capabilities the current predecessor actually provides, explicitly allowing the exact direct producer process and removing nonexistent claim/lease/operation/bootstrap-lock assertions; or
- depend on a separately reviewed and activated v2 execution adapter that really creates and verifies every custody record and executes WorkSpec commands through Foundation control.

The replacement must also make pre-Candidate failure representable: either permit an applicable WorkSpec-targeting reviewer role and require that Review kind, or define a separately validated failure object/lifecycle transition. It must preserve fresh command identities and must not inherit or imply that the unspent R9 commands ran.

## No-mutation statement

This review executed no R9 exact command, producer command, test, build, CI, Mathlib, experiment, replay, or source mutation. It published no WorkSpec, Candidate, Review, RunReceipt, or Decision object and did not update canonical `main`. The only intended Git-visible additions on this isolated review branch are this non-authoritative report and the terminal reviewer handoff event.
