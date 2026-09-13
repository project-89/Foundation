# RR01 cache/runtime g1 — final independent SOFTWARE FATAL

**FATAL:** the sole corrected engineering invocation ran all 43 tests, with 42
passes and one failure. The plain deadline fixture received a process-census
ValueError rather than the required TimeoutError. Successful child cleanup and
the other passing fixtures are retained, but do not qualify the complete rig.
This exhausts this Work's one correction/recheck budget. No retry is authorized.

## Exact source, authority and actual evidence

- Work: `lmw2-b7f7d592ec7f071aeb092b9ae708c777`, generation 1.
- Spec: `01342b8a3929aa11b5a6f5013f950f35ee8cffe0877246b6667643849c36a345`.
- Authorizing CORRECTED Decision: `136798b2a9c5ea7e03901d9f97d8b40cd30a6f8c5d6d9e155d2fb1518ca79be4`.
- Candidate: `7038ca130ee08738c91a2e70e038f1520501eac8ceeeb93ef3fe4b1df1d1c231`.
- Candidate commit/tree: `423f4d1b211048fa18698ea6c48d2059990c894c` /
  `e6b051aefdbf350bd85a634a81d2b1f19a22b9db`.
- Registered authority: `ada490f9102b6e910347a9238be268559aaf9a93`.
- Closed producer tip/tree: `a4023d6c5cbadb739960ad9f6835c205159ef4e1` /
  `3e2ac79bd1a60017fb5d984f2e25934621ef8dfa`.
- Run: `20260913T180718Z-e708c777-qualify-rr01-cache-runti-36192183`.

I recomputed canonical Spec/Candidate hashes, all seven exact command source
pins, receipt/stream hashes and sizes, and command/environment equality. Source
matches donor `b04c64ab81c37ba667d0e792510b4383dbc0eb4f`; only the three authorized
paths differ from the original source. Independent AST comparison confirms all
41 original test methods unchanged and exactly two UID regression methods added.
The actual Candidate adds only its focused operational receipt. The original
failed generation, initial SOFTWARE FATAL and correction Decision remain intact.

Raw archive is the Git common directory's `foundation-coordination-v1/research-runtime-v1/runs/`
followed by this Work and Run. Authenticated saved evidence:

- Focused receipt: 3,019 bytes, SHA256 `7d166adcfd1cc3ddcb58c901d5662939979574fd40f9bf35078cf26c9f9f97bc`.
- Raw receipt: 5,579 bytes, SHA256 `f6906e099e27792b42da2f2ecc74924a7221dc8b35c9dffae0bfa064b496874d`;
  internal identity `64d3b1d1b158e8c9f59f2b74fac566f00ebf2396d9ce1ef83291cce0afd4734f`.
- stdout: 4,257 bytes, SHA256 `56a221b703a4190e85c3dbc62862cefa93ca0dc0737260993ef4e00237d8a98f`.
- stderr: 8,444 bytes, SHA256 `117cba664e46fe94c38ea26b9a4720551b689abccb3cef32ca4fb8c1fd05735b`.

Native outcome failed, exit 1, 28.285748 seconds including custody, below the
146-second corrected ceiling. Both executed durations total 61.809915 seconds,
below 180 seconds; unused time does not grant a further attempt. No truncation,
native lifecycle/cleanup error or native Lean cache preparation is recorded.

## Actual failure and contrary successes

Saved stderr reports `Ran 43 tests in 6.062s`, `FAILED (failures=1)`.
`RealProcessTests.test_deadline_terminates_owned_child` fails the assertion that
`error.original` is TimeoutError. Its actual original error is
`ValueError('malformed process census state/identity')`; stdout separately records
this error with `cleanup: null` for child group 8861.

That exact message arises from the unchanged second parser guard: PID <= 0 or
failure of the STAT regex `[A-Za-z+<>=-]+`. Unlike the newly improved UID/format
diagnostics, this guard still omits the rejected row. Consequently the saved
evidence cannot distinguish those branches or identify a specific invalid state
character. This is not evidence of an RSS/disk ceiling, a missed timeout after
successful census validation, or a failure to terminate the child. No particular
new parser correction is justified from the missing row alone, and none is
authorized after this final recheck.

The 14 census, 12 synthetic cache and 11 mocked wrapper tests pass. The two new
UID regressions pass. Five of six real-process tests pass. Their actual group
records are distinct from the two mock records using PGID 876543:

| Real fixture | PGID | Leader exit | Saved termination/cleanup |
|---|---:|---:|---|
| Plain deadline, failed assertion | 8861 | -15 | SIGTERM; two empty censuses |
| Nonzero exit | 8869 | 7 | No signal; two empty censuses |
| Normal payload | 8874 | 0 | No signal; two empty censuses |
| Output cap | 8878 | -15 | SIGTERM; two empty censuses |
| Ignore SIGTERM, actual timeout | 8884 | -9 | SIGTERM then SIGKILL; two empty censuses |
| Surviving grandchild | 8901 | 0 | SIGTERM to group; two empty censuses |

The surviving grandchild is printed as PID 8902. All six real groups report
at least 0.1-second separation; failure-path records have `cleanup: null`.
Thus the deadline fixture's cleanup worked, and the separate ignored-SIGTERM
fixture exercised an actual TimeoutError and escalation. These finite positive
observations must not be erased by FATAL, nor substituted for the failed test.

## Scope, provenance and terminal boundary

The stdout `rr01_cache_supplement` record with manifest
`e5065d0414827832ed563e03fb9a2be481357d2e985d658c9c0686d66f913445`
comes from the mocked wrapper fixture, which substitutes donor/toolchain roots,
Git responses and `restore_files`. Despite its real-looking donor-run label and
77-file counts, it is NOT a real donor restore or verified production bundle.
Only synthetic files/COW clones and tiny Python child processes ran. No Lake,
Lean, learner, transformer, scientific seed or benchmark was executed.

The real cache supplement's retrospective provenance, unresolved 12-byte EAK
binary discrepancy, relocation/no-build gate, trusted OS/standard-library scope
and actual RR01 compilation/21-name axiom audit remain unverified. Cooperative
group observations are not atomic snapshots or hostile containment. The sampled
RSS accounting is not an instantaneous memory bound. No formal mathematical
falsehood follows from this engineering parser failure; conditional probability,
reachable-margin and adaptive first-failure premises remain unchanged.

Keep all old SH06/RR01 results and three prior formal failures in the two BLOCKED
Works. Keep this Work's g0 pre-fixture failure and g1 partial-test failure, exact
source blobs and custody. The user-approved prospective formal pass remains
unspent, but accepted engineering is missing; this Review does not launch it.
No further repair/recheck is allowed under the exhausted correction edge; new
authority is required for additional engineering work. PLAN's 1,830-second
proposal remains excluded in favor of the authorized 1,800-second outer maximum
if a future formal launch ever becomes eligible.

This final same-context independent SOFTWARE recheck performs only saved-data
authentication, static source/AST inspection and native review publication. No
test, process fixture, cache restore or compiler replay was run by the reviewer.
No source/main change or Decision was made. A distinct adjudicator determines
terminal disposition; no engineering, formal, scientific, registry, hypothesis,
architecture, rung or infinite-learning acceptance is supplied here.
