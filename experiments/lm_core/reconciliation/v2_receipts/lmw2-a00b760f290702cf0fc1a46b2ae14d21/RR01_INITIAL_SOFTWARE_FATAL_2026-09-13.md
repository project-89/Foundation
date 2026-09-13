# RR01 initial SOFTWARE review — FATAL

## Exact failed evidence

A review that finds nothing is a FAILED review. This independent review finds one actual blocking fixture defect and does not manufacture a learner failure or a development result.

- Work `lmw2-a00b760f290702cf0fc1a46b2ae14d21`; Spec `6dfc971fa8fcf4017d61edefa05ca966458fa36220afddd4c7c64b17f9970420`.
- Candidate `a8613403a3f51499e5411fd14c190606bb5731613bc15dec60e98f61e8b0b53d`, source commit `8eb5a072e4a29412793d482f480a93a49f421714`, tree `dd465f56075555e0d4d88064901e41f10ad87f61`.
- Inspected clean producer-closed HEAD `0477a7c8689b607684b172722162b7e045b1a0e7`, tree `89cc993e8503ee541a0b5499196ccc93284b984c`.
- Run `20260913T034355Z-2ae14d21-qualify-rr01-reliable-re-fec776d4`: failed exit 1 in 21.615566 seconds, under the unchanged 1800-second cap; no lifecycle errors or stream truncation.
- Focused receipt `QUALIFY_RR01_RELIABLE_READOUT_V1.g0.6dfc971fa8fcf4017d61edefa05ca966458fa36220afddd4c7c64b17f9970420.operational.json` in this report directory: 3033 bytes, SHA256 `55d57e33cba9b28c089de59ebd5e36925d24ab713bf90359f6c577c2d64cf49d`.
- Raw archive is under Git common directory `foundation-coordination-v1/research-runtime-v1/runs/WORK/RUN/` using the exact Work/run above. `receipt.json`: 5594 bytes, file SHA256 `1545d443cbb389635416dbcb71e0759bd17f5dab425df71700984037e0f61caa`; its internal receipt identity is `6bef5e9651ade55547c0892aa1832bfb13822b507cde896f447e25d69a0dda12`.
- `stderr.txt`: 1703 bytes, SHA256 `f0c420fe44e6341ef2cb4e1648b6d6bbe189ba0f90e99126c0f4f362f2fd5fb2`. Stdout is empty, SHA256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

I independently matched all nine Candidate inventory entries to disk and all eight source postimages to donor `4199f4f8fd02ada3343e0c0aab721bc809e73c7f`. The only added non-source Candidate path is the focused receipt. The inherited SH06 runtime and completed SH06 evidence are unchanged. Actual argv and environment match the registered exact qualification command.

## Blocking finding: the saturation fixture describes the wrong update magnitude

Actual stderr records all 13 tests in 1.097 seconds, with 12 passing and the sole failure `ControllerTests.test_actual_saturating_proposal_is_rejected`, `test_mechanism.py:129`: `self.assertTrue(saturated)` receives false. The qualification transaction consequently raises at `run_tests`; no command PASS can be inferred from the other twelve tests.

Static arithmetic from the unchanged `runtime.proposal` explains the failure without replay. Each branch has 16384 signed endpoints. The fixture forces the false/first branch endpoint false, giving total +16384 at cue=false; the true/second branch endpoint true gives total -16384. Their difference is 32768, not the fixture comment's 65536. Starting at `(0,1234)` therefore proposes `(-32768,1234)`. The guard rejects only absolute magnitude greater than 32768, so this is an admissible boundary update. The expected saturation is wrong; this evidence does not indict the inherited guard.

Minimal correction recommendation for separate adjudication: retain exactly the same deterministic two-branch tape, change only the rejected-case initial state and expected retained state to `(-1,1234)`, and correct the comment to a -32768 delta. That case proposes -32769 and should be rejected. In the same bounded fixture, retain an explicit zero-start boundary assertion expecting `(-32768,1234)` with saturation false. This distinguishes strict outside-bound rejection from legal endpoint admission. Do not change the production learner, guard, sample count, benchmark tapes, targets, or denominators. This recommendation is not permission to execute a correction or reset the attempt budget; one expressly adjudicated correction/recheck remains the maximum default route.

## No development result; unverified formal source

The top-level command never reaches `benchmark.main()` or `benchmark.run()`, and `experiments/lm_core/results/reliable_readout_v1/development.json` is absent. The benchmark module itself is imported by the unit-test module; describing this as no benchmark import would be inaccurate. Its import defines functions/constants but does not generate development-domain tapes. The 32-lineage census, 5632 routing decisions, 11264 trajectory rows, targets, margins, and accounting were not executed or observed. This is not a negative reliability result, a passing source qualification, or authorization for placement.

The reviewer performed only static inspection and saved-file/hash authentication, with no tests, compiler calls, learner replay, tape generation, model activity, source edits, or retry. Reviewer `fresh-lm-core-software-referee`, packet `built_rig_referee`, native role `software_reviewer`, session `20260913T034629Z-fresh-lm-core-software-referee-88d8add3`, is distinct from producer `codex-retention-builder-v1-4`, session `20260913T034358Z-codex-retention-builder-v1-4-f229aaa4`. Earlier independent design context is shared, not falsely presented as replication.

Static source inspection otherwise finds returned-bit polarity, 63/128 center, strict count edges, factorial read/gate assignments, own prediction before outcome, protected B, no-learning discard, surrogate history, and zero-copy reset consistent with the corrected plan. Restart is only a new Python object from five current bytes. Costs include the retired object's counters, but zero endpoint-sampling cost for strong controls is not zero total computation: full supplied tapes are still checked. Reset's diagnostic coordinate mean refers to live memory, not its zero-copy scored-read mean. These limitations must remain visible in any later result.

`Reliability.lean` and `formal_check.py` remain unexecuted/unverified. Conditional one-sided concentration, independent draw law, truth-aligned reached-history margins, and trajectory composition cannot be treated as compiled proofs or as a theorem about deterministic SHAKE words. No formal registry, hypothesis, scientific, transformer, real-time, infinite-learning, or architecture credit is earned here.

Disposition: FATAL for this exact initial engineering qualification. Preserve the failed Candidate and raw streams. A distinct adjudicator may consider the precise fixture-only correction above, with the original source, tests and failure retained; this Review neither moves main nor authorizes a further run.
