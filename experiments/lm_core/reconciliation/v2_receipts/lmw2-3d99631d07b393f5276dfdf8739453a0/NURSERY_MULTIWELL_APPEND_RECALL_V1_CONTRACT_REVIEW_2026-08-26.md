# Contract Review — NURSERY_MULTIWELL_APPEND_RECALL_V1_SCIENTIFIC_001

Verdict: **PASS**

Review kind: `contract`  
Work: `lmw2-3d99631d07b393f5276dfdf8739453a0`  
WorkSpec: `e62dfe26b6ff5c8def54b9bbe0074dd3a149a3dd55e72ff7da6c477dace30b07`  
Candidate: `a4bfde4c001ee2e75f5f78eed2a194c15cda8a39d6ecea08adbf641c4b6e92cb`  
Reviewed closed tip/tree: `5b8e20274d095004466d81ddbba51d5ec8ceb7d5` / `413f1fe217f8a3dc5eed0323aec4e2aeaf896dd6`

## Contract finding

The Candidate is an honest readiness refusal, not a scientific result. It seals the exact governed command under producer/builder custody, reaches the protocol's executor gate, and stops there with exit `2` and the exact 91-byte diagnostic:

`READINESS-REFUSAL: governed scientific execution requires packet-assigned executor custody`

No result directory, lease claim, RunReceipt, scientific terminal, or scientific credit exists in the Candidate lineage. The sole Candidate payload is the immutable focused readiness receipt. This is the correct pre-execution boundary.

## Exact launch envelope

- The WorkSpec contains one command only: `RUN_NURSERY_MULTIWELL_APPEND_RECALL_V1_SCIENTIFIC`.
- Its argv is exactly `run_exact_python.sh runner.py --mode governed --out-dir .../governed-v1 --lease-claim .../governed-v1.json`; cwd is exactly `.`.
- Expected and observed readiness environment digests are both `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`. The public environment is the isolated fixed profile, and `run_exact_python.sh` additionally binds CPython 3.12.11, its executable SHA-256, isolated mode, and NumPy 2.2.6.
- The frozen runner alarm is 480 seconds. The readiness operation used an outer wall of 180 seconds and closed in 91.839157 seconds. The Work claim requires the later executor operation to use an outer wall no greater than 600 seconds, a 4 MiB per-stream cap, and a 5 GiB free-space floor. This Review does not authorize any looser invocation. Scientific retry override remains forbidden.
- The scientific corpus is independently bounded to exactly four files and at most 5,000,000 aggregate bytes by the runner, preregistration, isolated result validator, and publisher adapter.

The exact effective write roots are only:

1. `experiments/lm_core/execution_leases/nursery_multiwell_append_recall_v1/governed-v1.json`
2. `experiments/lm_core/reconciliation/v2_receipts/lmw2-3d99631d07b393f5276dfdf8739453a0`
3. `experiments/lm_core/results/nursery_multiwell_append_recall_v1/governed-v1`

The publisher rejects any other effective scientific write scope. The future output census is exactly `result.json`, `EXPERIMENT_JOURNAL.md`, `output-manifest.json`, and `COMPLETE.json`; no directories or extra leaves are admitted.

## Authority and publication chain

The sole dependency is the completed protected-source activation Work `lmw2-74fb25952df6ca55a049f2b2b5540e0d`, WorkSpec `2bd78f5ff290e571825cdc9ad92848603bcbc2943c73baabdc4921d713bb38ab`, Decision `b7ba9ea5361d2ec5a27e9a75fe1e3b15f7ada7435ade03bb0fe898c65c5ab08c`. Its Decision introduction is ancestral to the scientific authority commit and grants only the exact reviewed 17-postimage activation.

The result publisher maps only the exact protocol id to the multiwell adapter. Before publication it:

- authenticates the package, model, runner, and validator bytes against the executor authority commit;
- removes other Foundation checkouts from the import fallback and verifies every loaded module origin;
- requires a separate packet-assigned executor, a successful untruncated operational receipt, no Candidate-seal attempt, clean custody closure, and exact environment/command bindings;
- checks the exact three write roots, exact lease claim, exact four-file/5,000,000-byte census, stable JSON, output-manifest and completion hash chain, four-seed order, terminal-token hierarchy, and stdout-to-result digest binding; and
- calls the isolated `validate_results.py`, which recomputes the compact numeric evidence and classifier before a credit-false RunReceipt can be published.

The adapter therefore cannot promote a substituted source, validator, seed census, lease, corpus, terminal, or result envelope.

## Readiness custody and absence of science

The producer is `codex-retention-builder-v1-4`, role `producer`, session `20260826T113408Z-codex-retention-builder-v1-4-39322605`. The runner checks the active Work and requires actor `foundation-ci` before selecting the governed seed sequence, checking/creating the governed output, issuing the lease claim, or entering dynamics. Builder custody therefore reached only the refusal.

The Candidate commit `ce774ee85c947ddff7d519b1fe12336915cc108b` is a sole-parent child of clean authority `a7d6ebc0e40252fd6003dda14131becf090f8c18`. Its only changed path is the 1,938-byte focused receipt, SHA-256 `10e1f4c662ce14f5bbbd4828790d7fa4d2c26b31b799d759737eb4b53841f5d2`. The receipt binds empty stdout and the 91-byte refusal stderr SHA-256 `c96485df707de1f1c86a450bb3c727a9961c1a635aff84d0f3732532a45a7213`. Candidate publication and custody close are successive sole-parent commits, and the closed tree is clean.

The external operational readiness receipt is singly linked and read-only, internally sealed as `cd3dee8f22c6b55173f61239edf888a77fee8cd9f470ee8c2e78989756091fb0`, and its file SHA-256 is `ed781ae74c7f56753110929a4f44246c45171ff8f037918ae7984d6acb9252dd`. It records `execution_mode=candidate_readiness`, builder role, exit `2`, no truncation, no lifecycle errors, stopped activity, committed handoff, and `credit=false`.

Both governed result and lease paths are absent from the reviewed lineage. No test, dynamics run, CI suite, result validator execution, or scientific-seed execution was performed by this Review. The optional object checker was skipped to preserve the static-only and 15-second review boundary.

## Attack disposition

- Command, cwd, and environment substitution: resisted.
- Timeout, stream, corpus, and inventory broadening: resisted by the frozen invocation obligation plus runner/publisher corpus guards; any later outer invocation above 600 seconds or 4 MiB per stream is outside this PASS.
- Write-scope or lease escape: resisted.
- Protected-source dependency substitution: resisted.
- Builder readiness laundered as execution: resisted.
- Premature seed, output, or lease access: resisted.
- Publisher/validator checkout or module substitution: resisted.
- Receipt mutation, transplant, or false credit: resisted.

## Ceiling

This PASS accepts only the contract and its readiness Candidate. It grants no preregistration Review, software Review, execution, retry, seed expenditure, RunReceipt, result, interpretation, empirical finding, basin/recall claim, capacity claim, learned write law, generic NPD, topology invariance, growth, biological memory, Nursery, Living Mind, architecture, safety, or capability credit.
