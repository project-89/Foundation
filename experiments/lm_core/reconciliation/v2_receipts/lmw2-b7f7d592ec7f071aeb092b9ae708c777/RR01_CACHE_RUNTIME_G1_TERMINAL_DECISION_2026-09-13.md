# RR01 cache/runtime g1: terminal BLOCKED Decision

A review that finds nothing is a FAILED review. I uphold the final SOFTWARE FATAL: the complete corrected suite failed one of 43 tests because an unsaved process-census state/identity rejection preempted the expected deadline error. I deny complete engineering qualification while preserving all 42 passing tests and six actual cooperative-group quiescence observations. The sole correction/recheck is exhausted; this Decision grants no further repair or run.

## Exact evidence and independent custody

- Work `lmw2-b7f7d592ec7f071aeb092b9ae708c777`, generation 1, Spec `01342b8a3929aa11b5a6f5013f950f35ee8cffe0877246b6667643849c36a345`.
- Authorizing generation-0 CORRECTED Decision `136798b2a9c5ea7e03901d9f97d8b40cd30a6f8c5d6d9e155d2fb1518ca79be4`; its exact permitted correction has now been attempted once.
- Candidate `7038ca130ee08738c91a2e70e038f1520501eac8ceeeb93ef3fe4b1df1d1c231`, commit `423f4d1b211048fa18698ea6c48d2059990c894c`, tree `e6b051aefdbf350bd85a634a81d2b1f19a22b9db`.
- Final SOFTWARE FATAL Review `9d1af09d9dcb60d298853b5b140a50f3f99d749904e5c26a85d8dac3b5df2592`, targeting that Candidate. Its `RR01_CACHE_RUNTIME_ENGINEERING_G1_FINAL_SOFTWARE_FATAL_2026-09-13.md` in this directory is 7003 bytes, SHA256 `1829f47d859ae116f59d061adb332dccc9988a3f60fb94b843441a3fae00547d`.
- Reviewed closed tip `3a7acbc9f2221d269d20a6af613739b95a41cad4`, tree `a67611506e8497cea02ce58e205813952fabe144`. Canonical main independently verified clean at `ada490f9102b6e910347a9238be268559aaf9a93`, tree `02853b4b6e7d65a713dd08b310179561c5a56f75`.

I read the exact native Spec/Candidate/Review, full final report, saved streams and relevant parser/fixture code. I recomputed all three canonical object identities, bound report and focused-receipt identities, raw stream hashes/sizes, all seven exact command pins and command/environment equality; source is unchanged against corrected donor `b04c64ab81c37ba667d0e792510b4383dbc0eb4f`. The independent SOFTWARE review additionally confirms all 41 original test method ASTs unchanged with exactly two UID methods added. Incoming Git delta is only this generation's failed focused receipt, Candidate/Review, report and closed producer/reviewer handoffs, not source.

Adjudicator `fresh-lm-core-evidence-adjudicator`, native `decision_maker`, session `20260913T181403Z-fresh-lm-core-evidence-adjudicator-4d935334`, is distinct from this native author, producer, SOFTWARE reviewer and their sessions. Prior read-only preparation and the generation-0 correction adjudication are disclosed. I ran no fixtures, census, cache restoration, compiler, learner, model or replay; I changed only this report/native Decision/handoff under the narrow lease opened after the reviewer closed and the active-session inventory was empty.

## Saved outcome, adverse and positive evidence

Run `20260913T180718Z-e708c777-qualify-rr01-cache-runti-36192183` failed exit 1 in 28.285748 seconds including custody, within 146 seconds. Together with g0's 33.524167 seconds the total is 61.809915 seconds, below 180 seconds but with no remaining attempt permission. No native lifecycle/cleanup errors, output truncation or Lean-cache preparation are recorded.

The focused receipt is 3019 bytes, SHA256 `7d166adcfd1cc3ddcb58c901d5662939979574fd40f9bf35078cf26c9f9f97bc`. Raw evidence remains in Git common directory `foundation-coordination-v1/research-runtime-v1/runs/WORK/RUN/` using the exact Work/Run above:

- `receipt.json`: 5579 bytes, SHA256 `f6906e099e27792b42da2f2ecc74924a7221dc8b35c9dffae0bfa064b496874d`; internal identity `64d3b1d1b158e8c9f59f2b74fac566f00ebf2396d9ce1ef83291cce0afd4734f`.
- `stdout.txt`: 4257 bytes, SHA256 `56a221b703a4190e85c3dbc62862cefa93ca0dc0737260993ef4e00237d8a98f`.
- `stderr.txt`: 8444 bytes, SHA256 `117cba664e46fe94c38ea26b9a4720551b689abccb3cef32ca4fb8c1fd05735b`.

Saved stderr reports 43 tests in 6.062 seconds, one failure. `test_deadline_terminates_owned_child` expected `TimeoutError`, but its original error was `ValueError('malformed process census state/identity')`. The unchanged second parser guard rejects PID <= 0 or a STAT string outside `[A-Za-z+<>=-]+`; it did not save the offending row. Exact PID/state, which branch rejected it, and its underlying host cause cannot be determined from this archive. Later coordinator samples and a possible platform-source fallback are not the missing original row and do not establish its cause. This is not proof of a renewed UID defect, a missed timeout after valid census, an RSS/disk stop, mathematical falsehood, or inability to terminate the child.

The 14 census, 12 synthetic cache and 11 mocked wrapper tests passed, including both new UID regressions. Five of six real-process tests passed. Preserve all six real cleanup observations, separate from mock PGID 876543 records:

| Fixture | Actual PGID | Leader exit | Saved observation |
|---|---:|---:|---|
| Ordinary deadline, failed assertion | 8861 | -15 | SIGTERM; two separated empty censuses |
| Nonzero exit | 8869 | 7 | No signal; two separated empty censuses |
| Normal payload | 8874 | 0 | No signal; two separated empty censuses |
| Output cap | 8878 | -15 | SIGTERM; two separated empty censuses |
| Ignore SIGTERM, actual timeout | 8884 | -9 | SIGTERM then SIGKILL; two separated empty censuses |
| Surviving grandchild | 8901 | 0 | Group SIGTERM; two separated empty censuses |

Each actual pair is separated by at least 0.1 seconds and the direct leader is reaped; failure records report `cleanup:null`. Grandchild PID 8902 is recorded. Thus the failing deadline fixture's cleanup succeeded, and the separate SIGTERM-ignoring fixture exercised a genuine TimeoutError and escalation. These finite successes are neither erased by FATAL nor sufficient to replace the failed required test.

The real-looking `rr01_cache_supplement` stdout with manifest `e5065d0414827832ed563e03fb9a2be481357d2e985d658c9c0686d66f913445` is mocked wrapper output, not restoration of the real 77-file donor. Only synthetic cache/COW fixtures and six tiny Python child fixtures ran. No production donor restore, no-build EAK verification, Lake/Lean, complete 21-declaration axiom audit, model, learner or scientific benchmark occurred.

## Retained limitations

Real cache relocatability and retrospective, not originally sealed, binary/toolchain provenance remain unqualified, including the unexplained 12-byte EAK cohort difference. Keep trusted OS/standard-library assumptions, non-atomic cooperative-group observations rather than hostile-process isolation, and sampled rather than instantaneous RSS bounds. All old source/proof and conditional probability, reachable-margin and adaptive first-failure premises remain unchanged. Retain both old BLOCKED Works and their three formal failures, this Work's g0 pre-fixture failure, g1 partial result, original source blobs and native history. Accepted RR01 engineering and old SH06 science, including strong-control ties, costs and adverse findings, remain untouched.

The separately user-approved formal pass remains unspent but gated: this engineering prerequisite is not accepted. PLAN's 1830-second proposal remains excluded; the previously described prospective 1770-second checker/1800-second outer configuration is not permission to launch while that gate is unmet. No further diagnosis, repair or qualification is inferred from unused time, passing subsets or prospective user intent.

## Terminal denial and exact failure-custody placement

Deny generation-1 claim `rr01-cache-runtime-repair-engineering`. Native disposition BLOCKED has null integration commit/tree, no correction edges and no supersession edges. No complete engineering/source acceptance, formal/scientific/theorem/registry/hypothesis-state/architecture/rung/RR02 credit is granted. The sole correction and final SOFTWARE recheck are exhausted. No further source, parser, diagnostic, fixture, cache or cleanup repair; test/review/command retry; relaxed budget; new-Work budget reset; donor substitution/import; benchmark/model rerun or rescore; formal registration/launch based on this unaccepted prerequisite; or authority-kernel/fence change is authorized. Additional substantive engineering work requires fresh explicit user authority and prospective scope; this Decision does not provide it.

A separately leased integrator may verify canonical main remains clean at `ada490f9102b6e910347a9238be268559aaf9a93` and fast-forward only the exact **failure-custody** descendant of reviewed `3a7acbc9f2221d269d20a6af613739b95a41cad4`, tree `a67611506e8497cea02ce58e205813952fabe144`, plus this committed report/native Decision and closed adjudicator handoff. I verified the reviewed incoming delta consists only of this g1 failed receipt, native Candidate/Review, SOFTWARE report and closed producer/reviewer handoffs. The grant admits the failure and exact partial observations as history, not as accepted source, a COMPLETE dependency or formal-launch authority. Do not repair, remove or relabel the already-present unverified source. Preserve all raw evidence and original native/source ancestry unchanged. No whole-author branch, unrelated delta, arbitrary merge, native-object cherry-pick, squash/rebase, further correction placement or evidence deletion is authorized. Unexpected main advancement or overlap requires scope verification before placement. No main movement was performed by this adjudicator.
