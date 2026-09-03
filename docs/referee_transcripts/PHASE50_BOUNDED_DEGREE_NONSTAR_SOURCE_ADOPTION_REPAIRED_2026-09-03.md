# Repaired Phase50 source-adoption referee — GREEN

Date: 2026-09-03. Referee/operator: `fresh-runtime-referee` / OpenAI,
`/root/phase50_repaired_adoption_referee`, distinct from the source author and
the `codex-sol` integrator. Archival session:
`20260903T171225Z-fresh-runtime-referee-ec60adac`.

**Verdict: PASS / GREEN for adoption of candidate
`42e738493ddb54265106f58afb195eb2c39de8d4`.** The new single-use gate ran all
three suites exactly once and exited zero. The guarded cutover subsequently
advanced `main` from `f03e55a0035417b8f494d92c26c2c7d5e2372e9b` to that exact
candidate. This report is a post-cutover archive; it was not part of the tree
reviewed by the gate and is not a scientific Work Review/Decision or a rung
promotion receipt.

A review that finds nothing is a FAILED review. This review found and preserves
the actual defect chain: the first adoption attempt was correctly killed by
four stale `Foundation.lean` custody bindings; the first repaired readiness
candidate was then correctly stopped before its fuse by a stale derived formal
map. The final candidate repaired both currentness failures without changing
the Phase50 proofs or review instruments. The hostile suites also demonstrated
that the axiom and rung analyzers still bite for their intended reasons. No
FATAL defect remained in the exact final adoption bundle; no objection was
manufactured to avoid a PASS.

## Exact candidate, readiness, fuse, and cutover

- Source accepted by the earlier exact-source referee:
  `5f5c5fd229f40d2003e8fb7d1703b4b3af672011`.
- Failed adoption candidate, preserved as RED:
  `c3c99da410fc5de8e9dc05be9418bb4d789835fe`, tree
  `96d4e9fb855259b2c2277900c8e7df19e784e6f5`.
- Repaired gate candidate: `42e738493ddb54265106f58afb195eb2c39de8d4`,
  tree `0a2d10bccadf84a8497e01720b666ef2546470a1`.
- Unchanged Foundation source subtree:
  `78bc8ae9055d6d28a207b690923a90e110cc9d69`.
- Packet / owner role: `FND-LEAN-MIND-BRIDGES` / `integrator`; owner
  `codex-sol`; referee `fresh-runtime-referee`.
- Review ID: `phase50-nonstar-source-custody-repair-20260903-v2`.
- Green readiness receipt SHA-256:
  `7520c54e2460b59cd5cae9cd6b8d42ef498f4d516654da534c090774650ec9bf`.
- Consumed fuse SHA-256, identical under the review-ID and candidate keys:
  `b091ca6a6c146ed82d6c3d2aa77025c45849d4640a91d763400d01fd983e067a`.
- Green attestation SHA-256:
  `3f71f93275c2fa7182165cd96312bf40311fc74026e048969481cd5c04463762`.
- Native cutover receipt SHA-256:
  `15645d3dabe42c1c73344ad6180bf13b4de49ff4fa997395255bd9bf6a9f1738`.
- Cutover time: `2026-09-03T17:11:14.464800+00:00`; the receipt binds the
  same review ID, readiness hash, old main, candidate and tree, with suite
  invocations `{positive: 1, negative: 1, rung-negative: 1}`.

The green readiness record has `review_eligible: true`, no blockers, and seven
checks with invocation one and exit zero. Their log SHA-256 values, independently
recomputed before launch, are:

| Readiness check | SHA-256 | Bytes |
|---|---|---:|
| program-strict | `06b4aa9f5ca48c23860ef27306e3f094c1d015ba5e653d35fa4eb2c9ac1c4959` | 82 |
| program-views | `6dd7636ec025a8b64858d94669a76283489ed4e7aa5a799890fd520c58ff3f17` | 22 |
| formal-map | `01ce3bcda8ac509641dfc818ca65a9e29478ec1dc7602ce2b7f35645da7c36f7` | 114 |
| research-hypotheses | `c86dc9bbb88ec588b78deb20245244012bcd0f70a9b0f620f57f7da16c53cd6c` | 39 |
| research-backlog | `4602afe69957b7ac5b5fae587557721f8f38972e58e1ba0fa09b6c52e73da232` | 39 |
| living-mind-status | `14f8189162a2a0662cc441f6be7c3baced9073a45358207fcbc6efa2047c442a` | 23 |
| research-intake | `1da6aea846092394dc6d7514994116c812ac497a119437e2729398b0e7fc0863` | 104 |

The controller source hash was
`35a29e72364295af725eb7d2ae8a8d05e646e5b883a44decc59bd255314f913b`.
The explicit Python 3.11.7 binary resolved to SHA-256
`6999015a1fc8a43b8fe5381135cd1b49b0349a77b9717fae9f92d58fd662a8ab`.
The gate used the owner worktree's receipt-bearing `.lake` cache. Its COW clone
recorded 152,152 regular files, three symlinks and 4,013 directories; all bytes
and symlink targets were equal and all regular-file inodes were distinct. The
canonical cache-manifest hash was
`f042b472a7a36377f9e6992583b9b6e167eb4ef2e8a4a4460092288873df31ad`.
This is strong local custody, not a hermetic toolchain reconstruction or
host-level proof of authorship.

## Exact single-invocation result

Native certification ran from
`2026-09-03T16:01:29.589543+00:00` through
`2026-09-03T17:08:49.752347+00:00`. The private run root was
`/var/folders/bd/gbspsd8d20s2gn96lh9jl_2m0000gn/T/foundation-review-phase50-nonstar-source-custody-repair-20260903-v2.o0qcn_9t`.

| Stage | Invocation | Exit | Seconds | Log bytes | Log SHA-256 |
|---|---:|---:|---:|---:|---|
| Lean-cache preflight | 1 | 0 | 15.615312 | 161 | `0a9d220e22d72809063b58447e81edf2450d99de50626f4ad71991524c6ce2da` |
| `bash ci/check.sh` | 1 | 0 | 2636.972683 | 112338 | `6fa22168d1c16c6bac41714650b63b037977fcd115ac38e83ff66da53ba26bb8` |
| `bash ci/negative_test.sh` | 1 | 0 | 662.455379 | 669 | `ef07a05150ad68d2cd68a35c5261b91612ad263b81b81be8907c347bb527c250` |
| `bash ci/rung_negative_test.sh` | 1 | 0 | 639.921965 | 653 | `45ab0a6afd3dcebd212430f51656e300377661cf0f39906ba712a6a14e8990fd` |

Every attested repository-before and repository-after identity is clean,
detached, and exactly the repaired candidate/tree. The positive suite built
8,705 jobs. GenViews reported 536 nodes, every `proven` node within the axiom
allowlist, no sorry and no cross-rung leak. Foundation tests ran 219 entries:
218 successes and one skip. The skip was
`test_living_mind_mcp_binds_execution_and_submits_journaled_queue_update`,
whose optional `FOUNDATION_MCP_PYTHON` integration was not exercised. No
environment adjustment or retry was made. Living Mind tests ran 715/715
successfully; the other focused test groups and numeric/empirical certificates
completed before the exact `ALL GATES PASS` marker.

The negative suite rejected `Foundation.NegTest.fake_proven` specifically with
`sorry=true`, `offlist=true`, and axioms `[sorryAx]`: one axiom violation and
zero cross-rung leaks. The rung-negative suite rejected
`Foundation.RungNegTest.leaky` specifically because its rung-0 node depended on
`Foundation.Rung2.bravais_rank_bound` at rung 2: zero axiom violations and one
cross-rung leak. Thus neither hostile PASS was manufactured by an unrelated
analyzer failure. Each suite's restoration phase is part of its single defined
invocation, not a retry.

## The repaired custody chain

Commit `3d0236327828ecce67a08989356acae76907b7c9` made exactly 24 insertions and
24 deletions in six files. It changed custody literals only: four P43-P46
manifest bindings, the P45/P46 expected-root fixtures, the P46 fixture for the
changed P45 test, and the P45/P46 manifest bindings for their changed tests. It
changed no assertion, proof, test branch, semantic card, checker, generator,
umbrella import or scientific instrument.

| Repaired file | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| `experiments/lm_core/reconciliation/size_parametric_star_chain_clr_joint_process_opaque_audit.json` | 838887 | `92222fde6ce9423e6b5bd50bd20e244d6f4b9849` | `c2750c13e5177a8c3d04444e1710008b9212d7b7a35e16b6d41434556fb54d48` |
| `experiments/lm_core/reconciliation/size_parametric_star_chain_joint_process_absorption_opaque_audit.json` | 374787 | `7e76348918553097e17c0a7231b157bb4c5caefe` | `9c6b6845c75930efe327da52ce6fc36ae9cbff221fb7cd7ad03e12783c0682eb` |
| `experiments/lm_core/reconciliation/size_parametric_star_chain_joint_process_continuous_time_completion_opaque_audit.json` | 1141320 | `94750338b704e839a15c2e03b5616c2357429b6e` | `a7105ae2dcb9463701d0ae7eebc4c6dc16e3d933b52afbbd1d080b2458f61978` |
| `experiments/lm_core/reconciliation/size_parametric_star_chain_joint_process_local_polynomial_completion_opaque_audit.json` | 1400038 | `7e127d4c1b9be5bc1ed2d7dc0c33f1c924af5605` | `2084ab3bca5986c84c8cd1cf934c82239ae20718760c93d35bc9962f6eef73e7` |
| `experiments/lm_core/tests/test_size_parametric_star_chain_joint_process_continuous_time_completion_opaque_audit.py` | 17025 | `020af63729649683dd02e883003867455ab44ab3` | `daf254ddfeb92d08b1818c4040a6ac622a2d85414eab568e7b38227aae4cf560` |
| `experiments/lm_core/tests/test_size_parametric_star_chain_joint_process_local_polynomial_completion_opaque_audit.py` | 21508 | `d78d79a34ab109d349a6fae902ae35ba5c8584ab` | `76e6234a22d152bba6530d6ba41b11166e2bc3a19b0a30038c2fd07c26a4f002` |

All four manifests and both fixtures now bind the actual root umbrella tuple:
11,844 bytes, blob `e897baa52499fdaf24009231aa3f720358f1de91`, SHA-256
`90be0134dc28d244eafae15b9dfd8d8c450d6f0574abbbdcd3453686098423ff`.
The generated inventory independently matched every repaired file's bytes,
blob and SHA-256.

Before the fused gate, seven formerly failing methods passed focused checks and
the complete five-module focused audit suite passed 77/77. Those were developer
validations, not this referee's canonical execution. The fused positive suite's
715/715 Living Mind result is the independent gate evidence. The earlier
candidate `0ed2463c842d7d4961448e569f0962d7d103d7ea` was not smuggled through: its
readiness stopped before fuse at the stale `formal_declaration_map.json`. The
owner natively refreshed that one JSON projection, preserved byte-identical TSV
and narrative projections, refreshed generated views, and obtained the final
green candidate. Packet scope grew only to preserve the exact handoff events
and this separately reserved report path; its other fields were unchanged.

## Original RED remains immutable

Review `phase50-nonstar-source-c3c99da4-20260903-v1` remains RED. Its positive
suite was invoked once and exited 1 after 2636.619611 seconds; both hostile
suites have invocation zero because the controller stopped after the first red.
Its readiness SHA-256 is
`f88bac63191eb760de473d1cc63b1f55b29ea8df3693a33c70c65ad34d5715e0`;
attestation SHA-256 is
`ab2a7fff53aebf5e1247f59b1b122084a6670ee383017e59c3b910a706fa9a39`;
both fuse copies have SHA-256
`7cf50fda64607f4b34ac5b9afed3e6d4fac5affba542ece172929abf34ede255`.
Its positive log remains 101,143 bytes with SHA-256
`edbfb475528d8a6215c2ad38a70f458015d4efab03fbb509183e985b3c17e01e`.
No cutover receipt exists for v1. The original report at the same directory
without `_REPAIRED_` remains byte-identical to its introduction commit.

The first RED was not a mathematical refutation: all ten observed errors shared
the stale 11,787-byte `Foundation.lean` binding. Nor does the later GREEN erase
that failure. Together they show that exact-source acceptance and main-adoption
custody are distinct gates.

## Acceptance ceiling and independent limitations

The accepted source proves its stated finite sufficient path-overlap/bipartite
gadget class and the fully active two-C4 realization under the exact theorem
hypotheses reviewed earlier. This adoption gate independently certifies clean
integration of those bytes and the repository's declared hostile controls; it
does not independently re-prove the earlier source review's semantic argument.

Nothing here establishes every bounded-degree graph, logical minimality,
arbitrary-target learning, almost-sure absorption, uniform completion times,
infinite-volume behavior, physical/runtime/device truth, architecture
integration, capability or rung credit. It grants no Phase51 credit and does
not revive the held IV04/IV05 ancestry or any stopped qualifier. The optional
MCP integration remains unattested in this run. The authoring Work's local
withdrawal is not converted into a scientific Decision by adoption or by this
archive.

The repaired source is adopted. The original failure remains visible. No claim
may borrow a larger scope from either fact.
