# Scientific-result publisher authority-successor staging — independent software Review

Verdict: **PASS**

Target Candidate: `916687e811d4c74feec109ef402e0a6c2653143c82f6e5a576c3fc26344e8ecf`  
Work: `lmw2-1a79127ff1ff63f8d92a3a5551aafbaa`  
WorkSpec: `a38ea1c89e4dd9c9a94dea7df820badc0983b2f515cc79c5c20ab0c92c925893`

## Scope and stopping rule

This Review assesses only the Candidate's rung-0, credit-false claim: it stages one content-addressed transition envelope and fourteen exact implementation payloads while leaving every live authority destination and the root activation untouched. It does not activate, compare-and-swap, integrate, execute science, instantiate a seed, mint a successor certificate, publish a scientific receipt or result, or grant publisher-operational, scientific, empirical, capability, safety, Nursery, Living Mind, promotion, or architecture-rung credit. Under the fixed stopping rule, only P0 evidence fabrication, replacement, loss, self-authorization, or a flaw invalidating this narrow claim is a punch. P1/P2 integration refinements remain backlog. The reviewer did not rerun the frozen suites or the staging command.

## Candidate, authority, and custody chain

- The pre-Review v2 object check passes with stage `candidate_submitted`, next action `review_software`, and sole blocker `missing_review:software`. Its exact dependency projects `complete` with no blockers.
- Canonical authority is clean symbolic `main` at `7a2d8568fab02f9ba874368c98f21573f130d135` / tree `1a0977d5209e5fa8efe6f9145d2ad21795cdda8c`. The Candidate clean-parent seal binds that same commit/tree and zero dirty bytes.
- Candidate source commit/tree are `52731fb179d204f7edf33f741bb32a16cdeda9ce` / `b8b93e6c88cb62aefc762b9e4e1071d367027340`; publication commit is `ded550d27f8f3f7c35016f8fc860c4ebeacfb986`; the closed branch tip/tree are `19014e06dc17060abdb9bf42d3e5cd3cbe3d3f80` / `f4a85fdf7ff1eb90ee0da524ea79e81ee8cfc67f` and clean.
- The Candidate source commit descends directly from the registered authority tip. Its delta is exactly sixteen allowed additions: one focused receipt, one envelope, and payloads `00.blob` through `13.blob`. Independent Git-object reconstruction matches every Candidate content-inventory byte count, mode, blob, and SHA-256 seal.
- Producer custody is actor `codex-retention-builder-v1-4`, session `20260821T170505Z-codex-retention-builder-v1-4-b3720419`. This Review uses distinct actor `fresh-lm-core-software-referee`, distinct session `20260821T171852Z-fresh-lm-core-software-referee-1d3ebef9`, and the permitted software-review role.

## Receipt and historical execution evidence

- The focused receipt is exactly 15,926 bytes with SHA-256 `863f6ae347e58d5b4102ae1940a019c2f7034f22a640b299eb7c96e68e462458`. It binds this Work and WorkSpec, the exact pinned command, authority commit/tree, producer custody, environment `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`, exit zero, `passed: true`, and command outcome `passed`.
- The controller's operational execution receipt has semantic SHA-256 `e732674ca40624b3d8821afb91775f94106540432e57202a438597049a7ccfc9`, outcome `passed`, `credit: false`, clean Git status, empty lifecycle and cleanup errors, stopped activity, and committed handoff.
- Captured stdout is exactly 976 bytes / `ef3877276ab63e8f5d46c313a73c8fe124337b4f2b4824ba37fe9fc9e0d8bf15`; stderr is empty / `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`; neither stream is truncated. The sealed stdout reports `status: PASS`, frozen tests 92, hostile tests 8, the exact implementation and inventory seals, preserved activation, zero canonical writes, and false activation/CAS/science/result/credit fields. The exact receipt argv contains the assertions that produced those historical counts; this reviewer treats them as sealed prior evidence and did not execute them again.

## Envelope, payload, and preimage reconstruction

- `envelope.json` is exactly 13,316 bytes with file SHA-256 `eea81bd6e6097d908a832cbe3910449e94900596c3d2d6717f75ba8f3a7e4868`. Stable-JSON semantic recomputation yields its declared object SHA-256 `447c5c298d687b543030044b9e184f26f0f3fa124a4e4a477cbaa7ae71fc19d0`.
- The envelope binds settled qualification Work `lmw2-dcf5d363003954f2ae3c890a9fe24feb`, WorkSpec `8898aba4921f6105b67f50d6be60a8975b025bc0ac3f572491128a0d79ccacb8`, Candidate `f31c76d53f5742dc23d426528e72c6b412b1804fe3b6cff3d2ff29fae5b03740`, Review `0d06fe7c6f052f33f67a88118d541cc48abeb2089ceb9097a295586394c12f68`, and complete Decision `1c97e450a739e5b1df37e0a4e0d8cc9512096fd6539d0db2357cb2a916feecab`. The dependency's own object closure passes independently.
- Implementation commit `a8e2341ad43a6149bf568353f0df360756905301` / tree `745377810e7a7f597b16de3303496a62477c7c49` is the direct child of base `07148ca2829e84c3c4533c4b873a91f406b60d83` / tree `5b94623183f946c80a2b25180cddce25aa0732f2`. Their no-renames diff is exactly the declared fourteen destinations.
- Independent reconstruction of all fourteen preimage/postimage records produces the compact inventory SHA-256 `f47ad86732eeec874abdb3751da9ab804f97d4dae596cb07e9359773968f7b62`. For each destination, its staged payload is a regular file with the exact postimage bytes, length, mode, Git blob, and SHA-256. The payload directory contains exactly `00.blob` through `13.blob`, with no extra entry.
- Every live destination at canonical authority and at the closed Candidate tip still equals its declared base preimage; added destinations remain absent. Thus staging did not perform a canonical destination write.

## Root activation and credit boundary

`program/living_mind/work_activation.json` remains exactly 35,530 bytes with file SHA-256 `ce4f8e06c59ff8a46e03d2609c47e6dadbc064616f16868f4a8bbd3f85a3e912` and semantic object SHA-256 `cd539bca7d6e39f9a5882c8b11cc0fe3aaf2c32bbcffb056039405ab496247c4`. Its bytes are identical at the base, implementation, canonical-authority, and closed-Candidate commits. The envelope grants only `activation_only: true`; capability, empirical, and scientific credit are false. No successor certificate, activation, CAS, scientific execution, result, or empirical credit is present.

## Attacks and conclusion

The Review resisted Candidate/WorkSpec substitution; envelope file/object replacement; payload, destination, mode, blob, or preimage substitution; qualification-dependency laundering; receipt or stream replacement/truncation; producer/reviewer custody collision; root-activation drift; and activation/CAS/science/result/credit expansion. No P0 punch remains. The exact Candidate therefore earns a software **PASS** only for its bounded authority-successor staging claim. A distinct Decision and separately governed integration remain mandatory before any canonical authority destination can move.
