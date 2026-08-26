# Contract Review — NURSERY_MULTIWELL_APPEND_RECALL_V2_SCIENTIFIC_001

Verdict: **PASS**

Review kind: `contract`  
Work: `lmw2-0f845171e9ed11b4153ac7a9d373ae79`  
WorkSpec: `6b31892898e002be8820fead64c749355d05de558a280657e69a662a8a52c02c`  
Candidate: `84ddb8cee639a3aff097ad06e5044cdabae08e00f4c0499a6d80b88b9b63eeeb`  
Reviewed closed tip/tree: `70008a7caa7095ff636a39fd12b9f87232577e54` / `062922635cf190e71ac8b37e259f559bda96baad`

## Contract finding

The Candidate is an honest readiness refusal, not a scientific result. It seals the exact governed V2 command under producer/builder custody, reaches the protocol's executor gate, and stops there with exit `2` and the exact 91-byte diagnostic:

`READINESS-REFUSAL: governed scientific execution requires packet-assigned executor custody`

No result directory, lease claim, RunReceipt, scientific terminal, or scientific credit appears in the Candidate lineage. The sole Candidate payload is the immutable focused readiness receipt. This is the correct pre-execution boundary.

## Exact launch envelope

- The WorkSpec contains one command only: `RUN_NURSERY_MULTIWELL_APPEND_RECALL_V2_SCIENTIFIC`.
- Its argv is exactly `run_exact_python.sh runner.py --mode governed --out-dir .../governed-v2 --lease-claim .../governed-v2.json`; cwd is exactly `.`.
- Expected and observed readiness environment digests are both `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`. The public environment is the isolated fixed profile, and `run_exact_python.sh` additionally binds CPython 3.12.11, executable SHA-256 `7b83f8c544f5b359b881296bb1d91fc82a739cfa0376fac055d343bbdf438bd2`, isolated mode, and NumPy 2.2.6.
- The frozen runner alarm is 480 seconds. The readiness operation used an outer wall of 180 seconds and closed in 98.079587 seconds. The frozen future executor obligation is an outer wall no greater than 600 seconds, a 4 MiB per-stream cap, and a 5 GiB free-space floor. This Review does not authorize any looser invocation. Scientific retry override remains forbidden.
- The scientific corpus is independently bounded to exactly four files and at most 5,000,000 aggregate bytes by the runner, preregistration, isolated result validator, and publisher adapter.

The exact effective write roots are only:

1. `experiments/lm_core/execution_leases/nursery_multiwell_append_recall_v2/governed-v2.json`
2. `experiments/lm_core/reconciliation/v2_receipts/lmw2-0f845171e9ed11b4153ac7a9d373ae79`
3. `experiments/lm_core/results/nursery_multiwell_append_recall_v2/governed-v2`

The publisher rejects any other effective scientific write scope. The future output census is exactly `result.json`, `EXPERIMENT_JOURNAL.md`, `output-manifest.json`, and `COMPLETE.json`; no directories or extra leaves are admitted.

## Authority and publication chain

The sole dependency is the completed V2 protected-source activation Work `lmw2-fd8727842e645937c075ff3c65764e67`, WorkSpec `8380ec30c398b401b813f5754ec9dbf168dc2013facebeb349d683a2819cf6a3`, Decision `ee34a5c6f4074f32c99823dc4362f667e976acef79be3bd2eb42be7ea82866f4`. Its Decision introduction is ancestral to the scientific authority commit and grants only exact, credit-false activation of the reviewed sixteen V2 postimages. It grants no science in advance.

The result publisher maps only the exact V2 protocol id to the dedicated V2 adapter. Before publication it:

- authenticates the package, model, runner, and validator bytes against the executor authority commit;
- removes other Foundation checkouts from the import fallback, gives the authority worktree precedence, verifies every loaded module origin and dependency identity, and restores the prior namespace afterward;
- requires a scientific WorkSpec with a pre-existing Candidate, all execution-readiness blockers cleared, a separate packet-assigned executor, a successful untruncated operational receipt, no Candidate-seal attempt during execution, clean custody closure, and exact environment/command bindings;
- checks the exact three write roots, exact lease claim, exact four-file/5,000,000-byte census, stable JSON, output-manifest and completion hash chain, four-seed order, terminal-token hierarchy, and stdout-to-result digest binding; and
- calls the isolated `validate_results.py`, which independently recomputes every compact numeric gate and persisted per-seed overwrite/scramble hard-control diagnostic before a credit-false RunReceipt can be published.

The adapter therefore cannot promote a substituted source, validator, seed census, lease, corpus, terminal, hard-control projection, or result envelope.

## Readiness custody and absence of science

The Candidate producer is `codex-retention-builder-v1-4`, session `20260826T142955Z-codex-retention-builder-v1-4-41ae7a89`. The runtime records `execution_mode=candidate_readiness` and role `builder`. The runner checks the active Work and requires actor `foundation-ci` before assigning the governed seed tuple, checking or creating the governed output, checking or issuing the lease claim, or entering dynamics. Builder custody therefore reached only the refusal.

Candidate commit `80fe3af08a3f5927a4dbefc362c9cc4656eef6c2` is a sole-parent child of clean authority `a18f7e04bbf17cea79b893c49aca849bc70059bf`. Its only changed path is the 1,938-byte focused receipt, SHA-256 `de0c10e6afbeb6830ecfa75708372e24b6fc2cde0b7a52ccf3dbab3c95b532be`. The receipt binds empty stdout and the 91-byte refusal stderr SHA-256 `c96485df707de1f1c86a450bb3c727a9961c1a635aff84d0f3732532a45a7213`. Candidate publication `aba942d3dc156749ababab745f8577870a1c8242` and custody close `70008a7caa7095ff636a39fd12b9f87232577e54` are successive sole-parent commits, and the operational receipt records an empty final Git status.

The external operational readiness receipt is singly linked and read-only, internally sealed as `bfe657802b1719eb70c5e8b974db24fab87d0fc96ba9a49bafdb05cb153bf3e2`, and its 4,478-byte file has SHA-256 `5b56c86ab0ac2101a0e734f916a3ac22639e1458b3641cec577f566cbb1aca5c`. It records builder readiness, exit `2`, empty stdout, the exact refusal stderr, no truncation, no lifecycle or cleanup errors, stopped activity, committed handoff, and `credit=false`.

This Review accessed neither governed output nor lease roots and did not instantiate or inspect scientific seeds. It ran no test, dynamics, CI suite, publisher, result validator, or object checker. Its finding is static: committed source/control flow, immutable gate objects, Git ancestry, and the sealed readiness receipt only.

## Attack disposition

- Command, cwd, or environment substitution: resisted.
- Timeout, stream, corpus, or inventory broadening: resisted by the frozen invocation obligation plus runner/publisher guards; any later outer invocation above 600 seconds, above 4 MiB per stream, or below a 5 GiB free-space floor is outside this PASS.
- Write-scope or lease escape: resisted.
- Protected-source activation dependency substitution: resisted.
- Builder readiness laundered as scientific execution: resisted.
- Premature seed, output, lease, RNG, or dynamics access: resisted.
- Publisher/validator checkout, import, hard-control, or result substitution: resisted.
- Receipt mutation, transplant, replay, or false credit: resisted.

## Ceiling

This PASS accepts only the contract and its readiness Candidate. It grants no preregistration Review, software Review, execution, retry, seed expenditure, RunReceipt, result, interpretation, empirical finding, basin/recall claim, capacity claim, learned write law, generic NPD, topology invariance, growth, biological memory, Nursery, Living Mind, architecture, safety, or capability credit.
