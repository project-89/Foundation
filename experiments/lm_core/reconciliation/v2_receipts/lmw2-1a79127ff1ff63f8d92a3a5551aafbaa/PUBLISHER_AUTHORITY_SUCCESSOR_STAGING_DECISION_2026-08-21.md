# Scientific-result publisher authority-successor staging — Decision

Disposition: **COMPLETE**, bounded staging and cutover eligibility only

- Work: `lmw2-1a79127ff1ff63f8d92a3a5551aafbaa`
- WorkSpec: `a38ea1c89e4dd9c9a94dea7df820badc0983b2f515cc79c5c20ab0c92c925893`
- Candidate: `916687e811d4c74feec109ef402e0a6c2653143c82f6e5a576c3fc26344e8ecf`
- Software Review: `24833cfc02deb29577cbe6bb1f7babcb830cc4a215a7f0df9ebb2ee6d4dc7674`
- Required source-qualification Decision: `1c97e450a739e5b1df37e0a4e0d8cc9512096fd6539d0db2357cb2a916feecab`

## Ruling

The exact Candidate earns the WorkSpec's single rung-0 claim. Transition envelope `447c5c298d687b543030044b9e184f26f0f3fa124a4e4a477cbaa7ae71fc19d0` and its fourteen staged payloads are qualified as the exact authority successor for implementation commit `a8e2341ad43a6149bf568353f0df360756905301` / tree `745377810e7a7f597b16de3303496a62477c7c49`. The fourteen destination preimage/postimage records reconstruct to compact-inventory SHA-256 `f47ad86732eeec874abdb3751da9ab804f97d4dae596cb07e9359773968f7b62`.

This Decision makes only that exact staged envelope and payload set eligible for a separately governed integrator to propose the exact atomic fifteen-path authority transition. It performs no live write, install, successor-certificate mint, activation, compare-and-swap, or cutover. Every destination remains at its registered preimage, and root activation remains byte-identical.

## Sealed closure

The WorkSpec, Candidate, Review, and required source-qualification Decision independently recompute to their embedded content-addressed identities. The reviewed branch is closed cleanly at `184642613705a6ffb7bb368f8e6bd8576ea04fc5` / tree `c34157f0a260e45ad1b5fc80b12ee3a9e440a300`. Object validation reports seven causally visible objects, the exact complete dependency, stage `decision_pending`, no blockers, and next role `decision_maker`.

Candidate commit/tree are `52731fb179d204f7edf33f741bb32a16cdeda9ce` / `b8b93e6c88cb62aefc762b9e4e1071d367027340`, directly above clean registered authority `7a2d8568fab02f9ba874368c98f21573f130d135` / tree `1a0977d5209e5fa8efe6f9145d2ad21795cdda8c`. Its delta is exactly sixteen allowed additions: one operational receipt, one stable envelope, and payloads `00.blob` through `13.blob`. All sixteen Candidate inventory entries match their Git-object byte, mode, blob, and SHA-256 seals.

The focused receipt is 15,926 bytes / `863f6ae347e58d5b4102ae1940a019c2f7034f22a640b299eb7c96e68e462458`. It binds the exact Work, WorkSpec, command, clean authority, packet builder, environment `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`, exit zero, and `passed: true`.

The retained operational receipt has semantic SHA-256 `e732674ca40624b3d8821afb91775f94106540432e57202a438597049a7ccfc9`; its on-disk bytes are 17,926 / `0c23d8930aaac87f0479656a09b12323e771fee27e9f4a2b07f28b4eee537cfd`. Terminal state is 685 bytes / `4e8a0dff52267267d99d45b96a454e03926bfb496f2b82719a40ca5484310b5c`. Outcome and command outcome are `passed`; Git status, lifecycle errors, and cleanup errors are empty; activity stopped and handoff committed; `credit` is false.

Captured stdout is 976 bytes / `ef3877276ab63e8f5d46c313a73c8fe124337b4f2b4824ba37fe9fc9e0d8bf15`. Captured stderr is empty / `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Both streams are untruncated. The sealed stdout records the frozen 92-test publisher suite and fixed 8-test hostile matrix as passing, with zero canonical writes and false certificate, activation, CAS, science, result, and credit fields. Neither Review nor Decision reran a command, suite, experiment, or scientific seed.

## Exact staged payloads

`envelope.json` is 13,316 bytes / file SHA-256 `eea81bd6e6097d908a832cbe3910449e94900596c3d2d6717f75ba8f3a7e4868`; stable semantic recomputation yields object SHA-256 `447c5c298d687b543030044b9e184f26f0f3fa124a4e4a477cbaa7ae71fc19d0`. The staged payloads are regular, single-link, nonsymlink files and match these exact destination postimages, all mode `100644`:

| Payload | Destination | SHA-256 | Bytes |
|---|---|---|---:|
| `00.blob` | `experiments/lm_core/RESEARCH_RUNTIME.md` | `ac70852108a087ec80c4121760d5a0f4baeb576ee94eb418684429de73688b3f` | 9,770 |
| `01.blob` | `experiments/lm_core/command_center/research_executor.py` | `0944c4a06bbc8c8ce8f4bbffe2f7682e0a244aaf2e58cac346e0e125aebcb341` | 44,695 |
| `02.blob` | `experiments/lm_core/command_center/research_registration.py` | `54ff8ccaf7f21bb12649550c0b9b0bbf81c87b16093579e58c4b65c7c8454abe` | 17,469 |
| `03.blob` | `experiments/lm_core/command_center/research_runtime.py` | `e34c98a34801b53eb79cdcb92d21cd5fda8ff1f111aabb5c04f17c44d7188b6c` | 36,951 |
| `04.blob` | `experiments/lm_core/command_center/scientific_result_publisher.py` | `011c2df3fc8cabf313f3e5f274cbfb0d778f0162999c479a223085ec3960a059` | 118,404 |
| `05.blob` | `experiments/lm_core/command_center/work_objects.py` | `15f7231e77e97714ba6337323ac7e5c5142ea1c6f1f42983aa8b4ad9e1f6c3f8` | 145,564 |
| `06.blob` | `experiments/lm_core/tests/fixtures/work_objects/run_receipt.valid.json` | `050d17de803b58e6c4432c0cf80709409e0651a58934366ee584bcb6a75c9d53` | 2,766 |
| `07.blob` | `experiments/lm_core/tests/test_research_executor.py` | `a520cec52d4e012d4b46780ef486d7685626ff45446affd983960a62c84b1055` | 17,054 |
| `08.blob` | `experiments/lm_core/tests/test_research_runtime.py` | `64e31ab18d811589de69a2f314e2f3913dddc31addb4ed8ca8e6e594d8e227d5` | 32,931 |
| `09.blob` | `experiments/lm_core/tests/test_scientific_result_publisher.py` | `88508e72b695968e8838bd66fb1ae19effc84e9b130a8d4b12fb9ea329f51380` | 43,105 |
| `10.blob` | `experiments/lm_core/tests/test_work_authority_successor.py` | `42c846612e4e6facacf59a48b2b60f13e0050ecd0762d5a2df05980fa9e30877` | 15,408 |
| `11.blob` | `experiments/lm_core/tests/test_work_objects.py` | `54a93f32ad309fcff7428e0273d856bad4593949a895636ddf1f2880f9c2e11c` | 62,244 |
| `12.blob` | `program/living_mind/run_receipt.schema.json` | `a228da5a34a707b1f55835e7b03949053f5afef0fb1ca09df0d233825dc11715` | 8,261 |
| `13.blob` | `program/living_mind/work_authority_successor.schema.json` | `91052dbbfc51193cc519ddc93385ffb30a28df516755c996ab76460b3810b36c` | 5,717 |

Root activation `program/living_mind/work_activation.json` remains exactly 35,530 bytes / file SHA-256 `ce4f8e06c59ff8a46e03d2609c47e6dadbc064616f16868f4a8bbd3f85a3e912` / semantic object SHA-256 `cd539bca7d6e39f9a5882c8b11cc0fe3aaf2c32bbcffb056039405ab496247c4` at the base, implementation, canonical, Candidate, and reviewed revisions.

## Review custody and stopping rule

The software report was authored and committed by `fresh-lm-core-software-referee` under session `20260821T171852Z-fresh-lm-core-software-referee-1d3ebef9`, then paused with a durable handoff before any Review object existed. A later packet-authorized session for the same reviewer actor, `20260822T035657Z-fresh-lm-core-software-referee-a9982aef`, published the unchanged sealed report as the sole Review object and closed cleanly. Both sessions are distinct from producer session `20260821T170505Z-codex-retention-builder-v1-4-b3720419`; the two-session resume chain does not weaken role separation or substitute evidence.

Under the fixed stopping rule, only P0 evidence-integrity or claim-invalidating defects punch this Decision. Independent Review and Decision audit found none. P1/P2 integration refinements remain backlog for the separately governed cutover.

## Explicit ceiling

This Decision grants no live destination write, canonical source installation, successor-certificate mint, root-activation mutation, compare-and-swap, activation, cutover execution, publisher-operational claim, scientific execution, seed instantiation, official scientific RunReceipt, result, experiment, empirical conclusion, safety claim, promotion, Nursery claim, Living Mind claim, architecture-rung claim, or capability credit.

A distinct integrator must consume this exact Decision and revalidate every envelope, preimage, payload, root-activation, and custody guard before proposing any atomic fifteen-path transition. That later transition remains separately reviewable and adjudicable.
