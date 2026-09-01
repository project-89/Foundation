# Phase47 selected-star trace packet scope — independent software Review

Verdict: `PASS`

Review kind: `software`

Reviewer: `fresh-lm-core-software-referee` / `software_reviewer`

Reviewer session: `20260901T075422Z-fresh-lm-core-software-referee-5ea8b09f`

Method: fresh FATAL-capable static Git-object, byte, WorkSpec, Candidate, and committed-receipt audit in a clean successor worktree rooted exactly at the producer's final handoff. I did not rerun the registered command, invoke Lean or Lake, inspect theorem bodies, create Lean source, mutate the Candidate, merge `main`, publish a Decision, or grant scientific or formal credit.

## Exact target and custody

- Work: `lmw2-9053d54e3b9a110062ea30811e95b944`.
- Display: `LMFORMAL_PHASE47_SELECTED_STAR_TRACE_SCOPE_001`.
- WorkSpec: `8ee368ef2822947d08324205d8c579733fe74653e7a4f2d07bf3914a2358917b`; its canonical object digest recomputes exactly.
- Candidate: `2fae2369c528377fb84643f95886b3455998c271d96c6d0e93975b322f3086e2`; its canonical object digest recomputes exactly.
- Candidate parent commit/tree: `4c793660fdda8ed3fd53d9b4f3ba0798e751991f` / `5273cf635d365743b294a0612392331f9a7b4427`.
- Candidate source commit/tree: `186193e2f5cc62a275ffbf98152fe8bfd5262a64` / `31390a32ab076afa907a77c1d00b3e57b9afb58a`.
- Candidate-object publication commit/tree: `e11b7109e1b04041827ea0e0bcd8fd8df4ffa13a` / `fb52efea85ab45c3bca64c1a283f255ab210812a`.
- Producer final handoff commit/tree: `6965348a0720f81719b35cd28809444c0ef3b55b` / `4b1d07095decc866655497b74df7a877167bef15`.
- Author actor/session: `codex-retention-sensitivity-v12-author` / `20260901T045932Z-codex-retention-sensitivity-v12-author-151618e2`.
- Producer actor/session: `codex-retention-builder-v1-4` / `20260901T075022Z-codex-retention-builder-v1-4-84bc668c`.

The reviewer actor and session are distinct from both author and producer. The WorkSpec permits `software_reviewer`, requires author/reviewer and producer/reviewer separation, has engineering gate, generation zero, no dependencies, exactly one required software Review, and no immutable RunReceipt or separate-executor requirement. `researchctl review-budget --work lmw2-9053d54e3b9a110062ea30811e95b944 --kind software --check` reported `allowed=True`, two reviews remaining, and zero used before this Review.

## Exact packet preimage and postimage

The Candidate-parent preimage of `program/packets/LM-CORE-RIG.json` is canonical stable JSON with:

- mode `100644`;
- Git blob `ec6346d1511e81ab0cf85044b354ad0d594b25df`;
- 9,859 bytes;
- SHA-256 `87bab37f85c4424cb843ce94c5c62c001f31d37d846a7f7ccac9d2e96e2e95e7`; and
- exactly 98 `write_scope` entries, all unique.

The Candidate postimage is canonical stable JSON with:

- mode `100644`;
- Git blob `a5ea6c4185568bc84fdf71c1d3f416088e6c7960`;
- 10,145 bytes;
- SHA-256 `e16ee666189a89625d730143c3390c4a19127b2cc303ee8caa7213e38e131420`; and
- exactly 101 `write_scope` entries, all unique.

The complete 98-entry preimage sequence is preserved in order. The postimage then appends exactly these three terminal entries, once each and in this exact order:

1. `Foundation/Rung0_Substrate/FiniteMarkedJumpCensor.lean`
2. `Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalSelectedStarTrace.lean`
3. `Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalSelectedStarTraceContinuousTime.lean`

Every non-`write_scope` JSON field is equal between preimage and postimage, and `role_write_scope` is absent from both. Reconstructing the postimage by assigning exactly `preimage.write_scope + the three registered entries` yields the exact 10,145-byte postimage and all three frozen identities above.

## Hostile packet mutations

I constructed four in-memory counterfeits without changing repository bytes. Every counterfeit failed the exact postimage size/SHA-256/Git-blob seal:

- a fourth terminal Lean path changed the closed 101-path inventory and all exact byte identities;
- swapping the first two appended paths changed the ordered postimage identity;
- replacing the third appended path with a duplicate both changed the identity and violated uniqueness; and
- changing a non-`write_scope` packet field changed the identity and violated the preserved-field predicate.

Therefore a fourth-path injection, reordering, duplication, or other-field drift cannot inhabit the reviewed Candidate while retaining its exact seal.

## Command, receipt, and stream substitution audit

The WorkSpec contains exactly one command, `AMEND_PHASE47_SELECTED_STAR_TRACE_SCOPE`. The Foundation stable-JSON SHA-256 of its exact argv is `c90ffd9039aa3f75e68521310095c1a5ec48a6cc62cfc3e0971240d2e0758e74`. Its registered environment SHA-256 is `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`.

The committed focused receipt is:

`experiments/lm_core/reconciliation/v2_receipts/lmw2-9053d54e3b9a110062ea30811e95b944/AMEND_PHASE47_SELECTED_STAR_TRACE_SCOPE.g0.8ee368ef2822947d08324205d8c579733fe74653e7a4f2d07bf3914a2358917b.operational.json`

It is canonical stable JSON, mode `100644`, Git blob `b3e36042f09576af11b464f705d32fcc0e14fbe6`, 3,673 bytes, and SHA-256 `4a34c26a530d12f5d53beb475fe39d7dd6eda02a81231d695cb0c8b3eaf2676b`. It binds the exact Work, WorkSpec, command argv, authority commit/tree, producer actor/session, and matching expected/actual environment. The digest recomputed from its exact actual-environment variable map is the registered environment digest.

The receipt reports exit code zero and `passed: true`. The only possible success line implied by the registered command is 246 bytes with SHA-256 `54de34ff755704d1481f0b741fb1d2cacd0d479202176bfd51b492d9c5688cfd`, exactly matching the receipt's stdout identity. Stderr is empty with SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. The Candidate's sole focused-receipt row exactly reproduces those argv, environment, receipt, exit, stdout, and stderr identities. I authenticated these committed identities without rerunning the command.

An argv, environment, receipt, stdout, stderr, authority, producer, or WorkSpec substitution therefore breaks at least one independently recomputed binding.

## Candidate seal, inventory, and lineage

The Candidate changes exactly two sorted paths:

1. the added focused receipt above; and
2. the modified `program/packets/LM-CORE-RIG.json`.

Its two-row `content_inventory` covers exactly those paths and agrees with the Candidate tree for mode, change kind, Git blob, byte count, and SHA-256. The clean-main seal binds the exact Candidate parent commit/tree, an empty porcelain identity, and the same exact authority commit/tree. The Candidate binds the exact WorkSpec as its sole predecessor digest.

The closed producer topology is linear and sole-parent:

1. `186193e2f5cc62a275ffbf98152fe8bfd5262a64` has sole parent `4c793660fdda8ed3fd53d9b4f3ba0798e751991f` and changes only the packet and focused receipt.
2. `e11b7109e1b04041827ea0e0bcd8fd8df4ffa13a` has sole parent `186193e2f5cc62a275ffbf98152fe8bfd5262a64` and adds only the immutable Candidate object.
3. `6965348a0720f81719b35cd28809444c0ef3b55b` has sole parent `e11b7109e1b04041827ea0e0bcd8fd8df4ffa13a` and adds only the producer handoff event.

At the reviewed closure there are exactly two v2 authority objects for this Work: its WorkSpec and Candidate. There is no competing Candidate, Review, Decision, RunReceipt, result object, or correction object in this lineage.

## Lean-source smuggling and claim laundering

No Candidate changed path ends in `.lean`; the exact Git delta contains only the receipt and packet. Each of the three newly named Lean paths is absent as a Git object at both the Candidate parent and Candidate commit. The Candidate therefore appends names to a packet boundary but creates no Lean bytes, theorem declaration, build result, checker result, formal seal, or source qualification.

The WorkSpec is an engineering, generation-zero, creditless precursor with `max_rung: 0`. Its claim ceiling says the packet path append is the whole grant. The Candidate contains no Decision and cannot convert path eligibility into source, theorem, selected-star, censor, jump-clock, asymptotic, physical-time, scientific, Living Mind capability, integration, or architecture-rung credit. Any such claim would exceed both the changed-byte evidence and the registered ceiling.

## Punches and ceiling

Punches: none.

This PASS is limited to the exact creditless rung-0 claim: `LM-CORE-RIG` may carry the exact reviewed 101-entry packet postimage, which differs from its authenticated 98-entry preimage only by the three ordered terminal path names above. A separate Decision may adjudicate only that packet-scope change.

This Review does not create, inspect, build, execute, validate, review, qualify, adjudicate, activate, or integrate Lean source. It grants no invariant, censor, selected-star, jump-clock, physical-time, asymptotic, theorem, formal, scientific, empirical, Living Mind capability, integration, or architecture-rung credit.

## Verdict

`PASS` — the exact packet delta, receipt and stream bindings, Candidate inventory, actor separation, and sole-parent custody resist all named substitution and authority-escalation attacks at the registered claim ceiling. The Candidate is fit only for a separate creditless Decision over this exact packet-scope postimage.
