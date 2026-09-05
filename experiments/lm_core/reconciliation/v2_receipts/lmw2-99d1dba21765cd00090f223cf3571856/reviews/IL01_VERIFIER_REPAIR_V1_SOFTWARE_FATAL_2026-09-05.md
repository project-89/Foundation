# IL01 verifier repair V1 — independent software FATAL

Verdict: **FATAL** for exact Candidate `7d17530e3993b9c4e4c51b15c17da7be8a25a8a70b3b0ffa73761577c3f6d6b7`. The positive fixture compiled, but the repaired auditor could not enter `main`. None of the eight hostile audit cases or the historical alias reproduction ran. This Candidate does not qualify the verifier for adoption. The failure concerns the engineering instrument, not the frozen real IL01 theorem source or its mathematical truth.

“A review that finds nothing is a FAILED review” governed this first independent software attack. The reviewer did not author the repair, produce the Candidate, run Lean, run the synthetic driver, retry the command, or modify any source. This review preserves the failed attempt and grants no proof, scientific, hypothesis, architecture, runtime, integration, infinite-learning, NodeMeta, umbrella, or rung credit.

## Exact custody

| Object | Identity |
|---|---|
| Work | `lmw2-99d1dba21765cd00090f223cf3571856`, generation 0 |
| WorkSpec | `886432e567acf7def87f017d8f4cb49e5ebdd9e35295f2b5393859b3cabf1daf` |
| Candidate | `7d17530e3993b9c4e4c51b15c17da7be8a25a8a70b3b0ffa73761577c3f6d6b7` |
| Candidate commit / tree | `e3822876188db5a5476e4217cd2eb3e9ce2e9cb3` / `1e68a98500b2eab6c40ed7e70cb71041790ae939` |
| Reviewed complete run HEAD / tree | `1ad7a38add6289ba170c2c54f8a820df6667b2e1` / `5724729ef33237dd59807790ff2b393015e8f054` |
| Registered engineering source | `cfa89417787df44a98a499437aa332514aba7e30` |
| Execution authority | `d6eb939b186da348068da46d23cbc1dfa99cd90e` |
| Run ID | `20260905T171151Z-f3571856-qualify-il01-verifier-re-a8ba1cf8` |
| Focused receipt SHA-256 | `acf5ed3816147803b6fe4572f2e033a9f2fc4f01941010ce9ce6b35a12bf800d` (2,040 bytes) |
| Native operational receipt identity | `5a4195ec9b66ed4d3c44f985711786e910ba60054c0244aa35afb0619f31c31d` |
| Reviewer | `fresh-lm-core-software-referee`; packet role `built_rig_referee`, object role `software_reviewer` |
| Reviewer session | `20260905T171620Z-fresh-lm-core-software-referee-cadf8091` |
| Inspected native context | `7edebbae9b68bfb9bb57c0fe1ea539d99f5073aec9cc59e08a8be625fbc07c4d` |

The producer is `codex-retention-builder-v1-4`, session `20260905T171154Z-codex-retention-builder-v1-4-bb6e7bfc`; the WorkSpec author is `codex-retention-sensitivity-v12-author`, session `20260905T170850Z-codex-retention-sensitivity-v12-author-d7a1d1ae`. The reviewer is distinct from both. Producer activity stopped and its failed handoff is committed at the reviewed HEAD. The review lease covers only this report and this Work's Review namespace. Native review-budget inspection returned `allowed=True`, `used=0`, `remaining=2` before publication.

Governing sources read: `AGENT.md`, `LIVING_MIND.md`, `program/README.md`, the Research agent guide and runtime reference, the judgment handoff's opening material, the exact WorkSpec/Candidate/focused receipt, the V1 source and historical auditor/expected contract, and native Review schema, publication, report identity, context and causal-custody code. Packet next-action prose was not treated as worker authority.

## F1 — P1: positive control cannot enter the auditor

The registered command launched once with a 300-second cap. It exited 1 after 25.924628 seconds, without timeout or signal. The native receipt records `passed=false`, `command_outcome=failed`, `credit=false`, no lifecycle errors, and no Lean cache cloning.

The raw stdout is 461 bytes, SHA-256 `f21c1700cd39d5419fd9cd5432e497a44561cba61ea281b5b2085d577652b4fe`; stderr is 927 bytes, SHA-256 `5758309db8eccd77a7a8979a21b84ced8537247c0b03cb9e99183f2cbde8c664`. Both hashes and byte counts were independently checked against the native files. Neither stream was truncated. Their durable focused-receipt bindings agree with the Candidate.

The complete stdout is:

```text
{"case": "positive", "argv": ["-o", "Foundation/Rung0_Substrate/SquareChainLearningLiveness.olean", "Foundation/Rung0_Substrate/SquareChainLearningLiveness.lean"], "exit_code": 0, "output_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"}
{"case": "positive", "argv": ["--run", "Audit.lean"], "exit_code": 1, "output_sha256": "095983b2c7db53cf5923a8ef467d26f6203d81404efd35518a6035c3acd2e9e8"}
(interpreter) unknown declaration 'main'
```

The stderr traceback ends at `test_verifier.py:91`, the positive-control assertion, with `AssertionError`. The program correctly refused to convert this unrelated execution error into a rejection PASS. No `IL01_ALL_OWNED_AXIOM_AUDIT_OK` marker or final qualification marker was emitted; `synthetic_result.json` was never produced.

This is fatal to the preregistered ten-outcome claim. Only the planted owner compilation succeeded. Its audit failed before executing the checks; the historical alias reproduction is below the failed assertion, and every hostile fixture follows the positive case. All nine remaining outcomes are **not executed**, not rejected, passed, or mathematically refuted.

The reviewer independently checked the proposed static cause in pinned Lean 4.31.0-rc1 source. `Lean/Elab/BuiltinCommand.lean:60` recursively pushes a namespace scope for each name component; its namespace handler at line 103 passes `n.getId` directly. The end handler at line 241 calculates the number of components supplied after `end` and pops only that count. Consequently, the auditor's `namespace _root_.IL01AuthoringAudit` opens a literal `_root_` scope and an `IL01AuthoringAudit` scope. `end IL01AuthoringAudit` closes one, leaving the unqualified `main` in the literal `_root_` namespace. The interpreter asks for global `main` and cannot find it. The inspected `BuiltinCommand.lean` has SHA-256 `8e609af80c82dda4e676a07563096a8787f2f37e02fd834bad2394eef1399829`.

The evidence supports a prospective, separately frozen correction to the namespace opener, with the rooted term references preserved. It does not permit editing this V1 source, reusing this failed receipt as green, or restarting old authoring. No corrected source was executed or accepted by this Review.

## F2 — P1 for adoption: source cohort is absent from the Candidate tree

The three V1 engineering files exist at source commit `cfa89417787df44a98a499437aa332514aba7e30`, but are absent from both the Candidate tree and reviewed run HEAD. Their common ancestor is `abcd96e6afbdf1a9cb79cb3b8bba056fcd31c1c7`; the source commit is not an ancestor of the Candidate. This is an off-lineage Git-object execution, not a Candidate snapshot containing the engineering source. The Candidate inventory contains only the focused receipt.

Execution identity is nevertheless pinned: the WorkSpec command obtains the driver using `git show` at the exact source commit and checks SHA-256 `48f6330d41cf1d77f50e85d1e6c793bcb7d4521fe8c64dc83caf864b4c6d1516`. The driver obtains the repaired auditor from that same commit, checks its exact hash, and verifies the two-replacement identity against the frozen historical auditor. The reviewer independently read and hashed these Git objects. The preregistration hash is `4d58763aa514dedd743ea2a290f4688b05026accfae6118fd3c84242fda847cb`; the repaired audit hash is `8a24e1aee00f6e45ce8deb4a563fc4d4d5695bd5f92a17dfa8e81b7caf6f8b4c`.

These exact blob bindings authenticate which engineering bytes failed. They do not establish the clean-main source placement described by the research runtime, place those source bytes into the Candidate inventory, or grant source adoption. Preserve the source branch and Git objects. Any successor must bind its actual committed source and lawful placement explicitly; do not report the V1 source as present on the execution snapshot. No control-plane implementation change is requested by this review.

## Guard and semantic attacks

| Attack | Finding |
|---|---|
| Treat an interpreter error as hostile rejection | Resisted by the harness: positive assertion aborted. This exposes F1 and prevents a false green result. |
| Weaken a guard while repairing aliases | Static resistance: the historical audit SHA-256 is `0ba7445dbae40c3b5320f8f47717f4fe7404e67f7db18722cfd9eaee152b7b70`; exactly one `_root_.Lean.MetaM` and one `_root_.Lean.getEnv` replacement account for the entire audit diff. Ownership, required theorem-kind checks, namespace normalization, all-owned iteration, axiom traversal and allowlist remain byte-identical. They were not dynamically qualified by this failed run. |
| Smuggle the real owner through the synthetic module path | Static resistance within this run: the real owner path is absent in the reviewed tree and filesystem; the generated owner string contains six `True` theorems, a private `True` theorem and a Nat definition. The case-specific `LEAN_PATH` and temporary cwd select that generated module. The two logged compiler calls are synthetic. The frozen external real owner was not inspected or executed by the reviewer. |
| Count unrun hostile cases as successful audit checks | Rejected. New axiom, forbidden transitive axiom, public escape, private escape, required definition, missing theorem, wrong owner and sorry dependency have only static fixture definitions in this run. Historical alias reproduction also did not run. |
| Borrow literal theorem-statement acceptance from a child marker | Claim narrowing required. Auditor line 68 unconditionally prints `IL01_LITERAL_CONTRACT_AND_AUTHORING_CHECK_OK` after its axiom audit, while this synthetic harness never appends `expected_contract.lean`. The marker was not emitted in V1; even a future synthetic green run would not make that inherited line evidence of literal contract acceptance. |
| Inflate engineering evidence into IL01 proof or capability credit | Rejected by this FATAL review and the WorkSpec's explicit ceiling. The unchanged expected contract, SHA-256 `4ff94a76acf905aeddca5d5d4beefd10e031468506a30931510556ccd292553e`, must still be appended in separately authorized real-source qualification. |

The original auditor iterates every owned declaration and calls Lean's `collectAxioms` outside its theorem-kind match. The pinned Lean implementation traverses types and values of definitions, theorems and opaque declarations, with imported axiom cache support. That is a useful static property, not a dynamic result here. Even the planned hostile suite places its transitive/sorry dependencies in a required public theorem; it does not independently challenge every unused-private/definition placement or positive use of each permitted axiom. Do not advertise exhaustive adversarial coverage.

## Disposition and boundary

Do not adopt V1. Preserve this failed Candidate, native streams, source Git objects and this FATAL Review. A distinct empty-credit Decision must settle the Work; any single corrected successor and recheck must retain these findings and their exact identities. The original withdrawn authoring Work `lmw2-c8b415d9a39bacbb4b9d8f4bc9bc60db`, its nine calls, source hash `251e5199bf947c43a736c4479ba35fc89832bd9d3c8c0357a1f153854b64428e`, and audit9 failure hash `ce58b9988832586df7d19a1e4bf334f401fe53f1b45ea5de068012698dabd899` remain historical references, not targets of this repair or review.

Reviewer verification was read-only source, Git, receipt, hash, byte-count, native context, review-budget and affected-closure inspection. Before publication, native object validation returned PASS for custody with stage `candidate_submitted` and blocker `missing_review:software`; that validator result is not a successful verifier qualification. Publication is limited to this finalized report, its native Review object and the reviewer's handoff event. There was no compiler invocation, synthetic rerun, old authoring restart, source edit, main merge or promotion by the reviewer.
