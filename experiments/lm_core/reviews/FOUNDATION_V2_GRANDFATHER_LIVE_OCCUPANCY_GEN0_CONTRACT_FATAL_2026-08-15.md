# LMW2 grandfather live occupancy generation-0 contract review

Verdict: **FATAL**

Review kind: contract  
Work: `lmw2-121045d8c41c3c3e92a0e25dde1ab032`  
WorkSpec object: `423ce60df8c53739fd4746ef09fb3f72655c3da564a4e9cb29210baf2a67876b` (generation 0)  
WorkSpec file: SHA-256 `2ef5329cee2f274acedd2f1da7826a10bd7e40e190b2d27c5f1eb165f85ad94b`, 5075 bytes  
Out-of-repo contract: SHA-256 `04017f0c6fcffa67329e46755ae3cce014ef467f8dd9b6535d470f742a0bb1e0`, 15013 bytes  
Authority base: commit `94b2e16bfe36a2404682b1c6c48637f8f46b6500`, tree `6f0f7a4b0e4f536f9b3774bdea19e8549e3d46bc`

## Binary ledger

| Gate | Verdict | Exact reason |
|---|---|---|
| Truthful focused-receipt custody | FATAL | The Candidate schema requires one Git-visible `receipt_path`, SHA-256, and byte count for every focused command. Candidate seal validation resolves every receipt at `candidate_commit`. Candidate semantic validation requires three distinct receipt paths. Generation 0 permits writes to exactly six source/test files and no receipt artifact path. None of those six files is a focused-command receipt. Naming a source or test file as a receipt would satisfy a byte lookup while lying about artifact semantics. |
| Terminal/correction authority | FATAL | The WorkSpec `roles.allowed_roles` omits `decision_maker`. Every Decision must carry `decision_maker` custody, and closure validation then rejects any principal role outside the active WorkSpec allowance. A generation-1 WorkSpec requires a correcting or superseding Decision over generation 0. Therefore neither a terminal Decision nor a lawful successor generation can exist in this namespace. |

These defects are independent. Adding receipt storage alone cannot repair the role dead-end; adding the role in a proposed successor is impossible because the predecessor cannot authorize that successor.

## Mechanical evidence

The frozen WorkSpec write scope contains only:

1. `experiments/lm_core/command_center/work_objects.py`
2. `experiments/lm_core/command_center/work_slots.py`
3. `experiments/lm_core/tests/test_work_objects.py`
4. `experiments/lm_core/tests/test_work_slots.py`
5. `foundationctl`
6. `tests/test_foundationctl.py`

Its three exact commands are `GRANDFATHER_IDENTITY_FOCUSED`, `GRANDFATHER_SCHEDULER_FOCUSED`, and `GRANDFATHER_ROUTER_FOCUSED`. `program/living_mind/candidate.schema.json` at SHA-256 `82aad08b4edb92551bb9ecffd23b62b12932297802ab348f7d0a7aaf485661d6` requires a distinct focused receipt identity. `validate_candidate_git_seal` in `experiments/lm_core/command_center/work_objects.py` at SHA-256 `68e27fd3635ded7219b46c38473eb417ac7ebae45d001a3e2c061427407311c6` verifies that identity against the candidate commit. `_validate_candidate_semantics` rejects missing, duplicate, or command-stale receipt rows.

The WorkSpec allows `author`, `producer`, `contract_reviewer`, `software_reviewer`, and `integrator`; it does not allow `decision_maker`. `_validate_decision_independence` requires Decision custody role `decision_maker`. `_validate_role_separations` rejects all roles outside the WorkSpec allowance. `validate_closure` requires generation N>0 to name a correcting/superseding Decision over generation N-1. The bound Decision schema is SHA-256 `8504c7d643a57187af8405a9891d8b4fde6c4ef69f2dc250c8642b9ff8126a4e`.

## Candidate-source evidence, without promotion

The producer froze a six-file source checkpoint at commit `fa31ced3a82625ce6db12718eef5c9682b563308`, tree `de042dda76b084c1270b5de4a9044d308cc00075`, sole parent `94b2e16bfe36a2404682b1c6c48637f8f46b6500`. Its changed paths are exactly the six generation-0 write paths. This review does **not** grant that checkpoint Candidate status, software PASS, integration authority, or test credit. It lacks lawful receipt custody under this WorkSpec. Its source patch may be independently rebased or cherry-picked unchanged into a fresh replacement namespace, but the replacement must rerun the exact commands and seal new receipts against its own clean-main Candidate commit.

## Minimal lawful replacement

Do not publish a Decision or generation-1 WorkSpec in this namespace. Register a fresh generation-0 work object with a fresh `work_id`, `question_key`, and `display_id`. Preserve the scientific/engineering question and exact commands, while adding:

- `decision_maker` to `roles.allowed_roles`, with the necessary independent role separations;
- one dedicated Git-visible read/write receipt root for this work;
- three distinct immutable JSON receipt paths, one per exact command;
- the same six source/test write paths and no broader software scope.

The replacement may reuse the exact source content from `fa31ced3...`; it may not reuse the old commit/tree or producer-reported command results as the replacement Candidate seal. Start from the newly clean canonical main, apply the source patch, run each exact focused command once under the frozen environment, preserve stdout/stderr/exit status, write the three receipt artifacts, and seal source plus receipts in one sole-parent Candidate commit.

## Review boundary

No source was modified by this review. No test, build, experiment, replay, or CI command was run. The verdict concerns contract satisfiability and custody only. The live-occupancy implementation remains subject to a separate hostile software review in the fresh replacement namespace.
