# Contract Review — NURSERY_CUE_ASSOCIATION_FRONTIER_V1_SCIENTIFIC_001

Verdict: **PASS**

Review kind: `contract`  
Work: `lmw2-6873a115814c6658c318b59dcc341031`  
WorkSpec: `8c04b2b14a502f83655eab58966d942bf37aac208792d34498c91ef7cdc1f69f`  
Candidate: `324b32a3a59860eb9e52abb6620ec56ee8f4e8a89948d76d4c0563249b997a67`  
Candidate commit/tree: `418b3d8452bc253617e3bacdbad2693a4c0a81c3` / `0382eab2fc3d0297fb3e5473dd205751f8d2456b`  
Candidate publication: `e205d982374679c0a38a223ad715a94615781e31`  
Reviewed closed producer tip: `78355ad75204735cd0520692053e9da5fb279498`

## Finding

The Candidate is the required fail-closed readiness scar, not a scientific result. Under producer/builder custody, the exact registered governed command reached the runner's executor-custody gate and stopped with exit `2`, empty stdout, and the exact 87-byte stderr:

`INVALID_ASSAY: governed scientific execution requires packet-assigned executor custody`

The stderr SHA-256 is `1de403327fc8db433d02807f7d52bf749701e74aa8e541f3c8efa63f94ae6bd7`; the empty stdout SHA-256 is `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. These match both the committed focused receipt and the immutable runtime receipt. The failure is the expected readiness refusal: the runner requires the active protocol Work actor to be `foundation-ci`, while readiness ran as the distinct producer `codex-retention-builder-v1-4` with role `builder`.

No scientific RunReceipt, governed result directory, or governed lease exists in the Candidate lineage or the preserved execution checkout. The receipt records `execution_mode=candidate_readiness`, `credit=false`, no truncation, no lifecycle errors, stopped activity, committed handoff, and an empty final Git status. It therefore does not spend or impersonate the sole later scientific execution.

## Exact command and custody boundary

The WorkSpec registers exactly one command, `RUN_NURSERY_CUE_ASSOCIATION_FRONTIER_V1_SCIENTIFIC`, with cwd `.` and this exact argv:

`experiments/lm_core/run_exact_python.sh experiments/lm_core/nursery_cue_association_frontier_v1/runner.py --mode governed --out-dir experiments/lm_core/results/nursery_cue_association_frontier_v1/governed-v1 --lease-claim experiments/lm_core/execution_leases/nursery_cue_association_frontier_v1/governed-v1.json`

The expected and observed isolated-environment digests are both `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`. The readiness wall was 180 seconds; the receipt closed after 163.640765 seconds. Scientific retry override is forbidden by the executor for scientific Work.

In the governed runner, path identity checks occur first, followed by `require_governed_executor_custody()`. Only after that function returns does `model.scientific_seed_values(executor_custody=True)` convert the frozen textual cohort. Output resolution, corpus creation, lease issuance, RNG use, and dynamics all occur later. Because custody raised the exact refusal, readiness did not convert the scientific seed cohort, create or inspect governed output, issue or inspect the lease, or enter dynamics.

Candidate commit `418b3d8452bc253617e3bacdbad2693a4c0a81c3` is a sole-parent child of clean authority `595fb5cc927f6b221b5cd572cdd5eef6974780c9`. Its only changed path is the 1,942-byte focused operational receipt, SHA-256 `4f9ad3ed69acb53b6e8f357a369ed15139641bcef1196fed94fa1383d5ee087b`. Candidate publication and custody closure are successive sole-parent commits. The external 4,503-byte runtime receipt is singly linked and read-only; its semantic self-digest recomputes to `152203cde9ea1f2041be2ca26dc2f5d0dc00c8f101970058291308e35e293b4c` and its file SHA-256 is `b9be54b597282325ba7876a4e062034fd6c2db432a5308e84474995a7b50f34f`.

## Three roots, four files, bounded walls

The WorkSpec grants exactly three scientific write roots:

1. `experiments/lm_core/execution_leases/nursery_cue_association_frontier_v1/governed-v1.json`
2. `experiments/lm_core/reconciliation/v2_receipts/lmw2-6873a115814c6658c318b59dcc341031`
3. `experiments/lm_core/results/nursery_cue_association_frontier_v1/governed-v1`

The direct publisher adapter independently requires that exact sorted set. The future result corpus is exactly four files—`result.json`, `EXPERIMENT_JOURNAL.md`, `output-manifest.json`, and `COMPLETE.json`—with no subdirectories and at most 5,000,000 aggregate bytes. The runner and isolated result validator enforce the same four-file census and byte ceiling.

The runner's internal alarm is exactly 480 seconds. The preregistered external timeout ceiling is 600 seconds, so the inner wall is strictly smaller than the permitted outer wall. Any future invocation above 600 seconds, with a changed command/environment, with `--allow-new-attempt`, or outside the three roots is beyond this PASS.

## Dependency and adapter authority

All four exact WorkSpec dependencies have one ancestral Git introduction and active `complete` Decisions before scientific registration:

- sealed Multiwell V2 result Decision `ef3c72ff7203bb33c0c1da9445c32099341b7e48995a04d28e54fa63457680ec`;
- publisher activation Decision `5ef6a3064b034bd6a81d288eed22221fd6607ba8a754dfe53c99cfa1852edc96`;
- publisher source Decision `33db6f6ae606f7b4d4d04a3c49baaf90fcd93d2845b1b85bbd0f9716c1ebf5bc`; and
- combined cue-association source qualification and protected activation Decision `5012743593da55d04d0696c4c116c3d56c09b68378ae17a29886278df749691a`.

The scientific result publisher has a direct adapter for `NURSERY_CUE_ASSOCIATION_FRONTIER_V1_GOVERNED`. It requires the exact command, protocol, rung-0 claim ceiling, V2-result/publisher-source/publisher-activation dependencies, three-root write scope, frozen preregistration identities, 480/600 walls, four-file/5,000,000-byte corpus, execution claim, terminal-token order, completion and manifest hash chains, and stdout-to-result binding. It authenticates every cue, runner, validator, and imported V2 Python module against the eventual executor authority commit, loads the validator in an isolated authority-first namespace, verifies module origins and shared dependency identity, and recomputes the compact numeric evidence before publication. General authority-snapshot validation additionally requires every WorkSpec dependency object, including the combined cue-source activation Decision, at the exact executor authority commit.

Publication remains blocked until independent PASS `contract`, `prereg`, and `software` Reviews exist. A later run must be performed once by the separate packet-assigned executor; a result Review and distinct Decision are still required afterward.

## Attack disposition and ceiling

- Readiness failure laundered as science: resisted.
- Premature seed conversion, RNG, dynamics, output, or lease access: resisted.
- Command, cwd, environment, or custody substitution: resisted.
- Write-root, timeout, file-count, or byte-ceiling broadening: resisted.
- Dependency, activated-source, or publisher-adapter substitution: resisted.
- Receipt mutation, transplant, retry, or false credit: resisted.

This PASS accepts only the frozen execution contract and its readiness Candidate. It grants no preregistration Review, software Review, execution, retry, seed expenditure, RunReceipt, result, empirical finding, cue-association success, autonomous recall, basin certificate, learned write law, capacity, generic NPD, growth, biology, Nursery, Living Mind, architecture, safety, or capability credit.
