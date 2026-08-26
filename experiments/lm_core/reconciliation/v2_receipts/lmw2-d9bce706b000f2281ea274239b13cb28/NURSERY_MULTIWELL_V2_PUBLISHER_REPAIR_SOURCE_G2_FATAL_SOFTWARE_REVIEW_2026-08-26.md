# Nursery Multiwell V2 publisher-repair G2 source qualification terminal software Review

Verdict: **FATAL**  
Review kind: `software`  
Reviewer: `fresh-lm-core-software-referee` / `software_reviewer`

## Exact target and static method

This is an independent terminal static Review of Work
`lmw2-d9bce706b000f2281ea274239b13cb28`, generation-2 WorkSpec
`02c13ba044a76855b8f53fb72dc16f8582001f619ba7c231dd1aa999e77ec2ac`,
and Candidate
`c32f20b5431dd011d9b4019ba1b4bc25810463ae6f8590780bf8be10df99db04`.
The Candidate was published at commit
`2e5eaa274079dea9a56183bcfba324f23ba53231`; the closed run branch
`codex/run-9b13cb28-20260826t174619z-1ac5ee2e` ends at
`2635c095f9d9e9fa18c6963b75392ceaf4a310c1`, tree
`7a167298e4a74de134b20519ee170a908c6e9009`.

The Review read only sealed governance objects, exact Git and cache-file
identities, the committed focused operational receipt, and the immutable
runtime receipt and diagnostic streams. It did not run a test, checker,
recovery path, publisher operation, or scientific command, and it did not
mutate `main`.

## Exact Candidate and source authentication

The generation-2 Candidate commit
`880f916a538043b2d3091873f09bb1203c84ae75`, tree
`1c28f2deb17c0987176c379d57b921b45001479a`, has exact clean parent
`d61b3571a83d75689eceae80fe01f638d29fe57f`, tree
`c3fdaf607c8621afdd2357a3636826324990e056`.

It changes exactly one path, its compact operational receipt:

`experiments/lm_core/reconciliation/v2_receipts/lmw2-d9bce706b000f2281ea274239b13cb28/QUALIFY_NURSERY_MULTIWELL_V2_PUBLISHER_REPAIR_SOURCE_G2.operational.json`
— added, mode `100644`, 10167 bytes, blob
`bf949ddc803e3da2cd0d79687e98da428de78a61`, SHA-256
`4a99c3d5fb639050995ca5df423633bf90d61ce0d51b1833aa8a9d36c2c1f1a4`.

G2's current-postimage authentication succeeded. At the Candidate commit, the
two source paths exactly match donor
`8a7dd94703b333e799c24fc56d036d79a21d763b`:

- `scientific_result_publisher.py`: mode `100644`, 188390 bytes, blob
  `7112317fa15166676b654161b51d7313108bb673`, SHA-256
  `8d2cd70b8042d22b97357acb1f26654d9c5f9b8745abdf8893fbee7bf1e75fd0`.
- `test_scientific_result_publisher.py`: mode `100644`, 87648 bytes, blob
  `31fa71e53b972181feddbb03d022b710615da1de`, SHA-256
  `b7b4ba6393f5ed0de82223c264b1c8904a9c2540f35808529380dc37500de5d3`.

## Sealed receipt and suite evidence

The immutable runtime receipt carries sealed receipt digest
`c377408dacc63d6de2f893bc4afe57c698e9ad2ac494e59a976ef230051614ad`.
The complete 12718-byte receipt file has SHA-256
`a692404805c30a4ba999ea0463bb8af4cb05cdecbb1d26fe4692898a9a299b41`.
It binds exit code `1`, `command_outcome: failed`, duration `124.831242`
seconds, no signal or timeout, `credit: false`, the exact Candidate and
publication commit, clean activity/handoff cleanup with no lifecycle error,
zero-byte stdout, and a complete 326-byte stderr stream with SHA-256
`a27e72e7606f3d3c20da6e521f6db89cadd9c990aebf24bfd7e61461faab9ed8`.

The immutable stderr records:

- publisher suite: `Ran 34 tests in 18.132s`, then `OK`;
- work-object suite: `Ran 29 tests in 1.334s`, then `OK`;
- a bare `AssertionError` at exact concatenated command source line 63.

The exact command runs the V2 source contract at lines 58–60, requires empty
stderr, parses the PASS schema, requires `focused_tests == 17`, and checks the
11-package/static scar predicates. Control reached line 63, so those V2
contract assertions passed before the final failure. This establishes that all
80 expected test/contract cases completed successfully inside the failed
command, but does not establish source qualification because the command's
terminal invariant failed.

## Exact cache census and provenance

Line 63 globally requires that no `__pycache__` directory or `.pyc` file exist
anywhere beneath `command_center`, `tests`, or the V2 package. The exact failed
run worktree contains only these three matching files in those scan roots:

- `command_center/__pycache__/__init__.cpython-314.pyc` — 361 bytes,
  SHA-256 `c6518ddd0be75a62d07f06d120891e04f3b65ddb349de81a626df1b8dba94f04`;
- `command_center/__pycache__/work_objects.cpython-314.pyc` — 216146 bytes,
  SHA-256 `5842e2389d417adb062e9a4330681f848c2ddd6159cbc1b14f16a10694feec88`;
- `command_center/__pycache__/work_slots.cpython-314.pyc` — 61778 bytes,
  SHA-256 `9add318386f278b28adeb0bdd010d2790701451cacc5f792b3f22816786ce6b2`.

All three have birth and modification epoch `1787766381`
(`2026-08-26T17:46:21Z`), the run/preflight interval. All are ignored by
`experiments/lm_core/.gitignore`; none is tracked, staged, untracked Candidate
content, or named by the Candidate inventory.

The ambient `researchctl` launcher uses `#!/usr/bin/env python3`; the sealed
PATH resolves that interpreter to CPython 3.14.0, and run/preflight imports the
`command_center` work-object modules. By contrast, the pinned command and both
suite children use exact CPython 3.12.11 through `run_exact_python.sh`, with
`-I -B`, `PYTHONDONTWRITEBYTECODE=1`, and `PYTHONNOUSERSITE=1`. The
`cpython-314` files were therefore ambient control-plane preflight residue
present before the pinned qualification logic, not output of the pinned
runtime or Candidate.

## P0 punch — `G2_GLOBAL_ZERO_PYCACHE_REJECTS_PREFLIGHT_BASELINE`

The global-zero-cache assertion confuses an inherited, ignored control-plane
baseline with cache creation by the candidate command. It makes the exact G2
qualification fail after all suites pass even though no pinned CPython 3.12
cache or other new cache is evidenced. The donor source postimages remain
**unqualified** because the sealed command did not reach its PASS record.

No scientific, result, execution, recovery, publisher-operation, source
activation, capability, safety, Nursery, Living Mind, architecture-rung, or
positive credit is granted.

## Narrow successor boundary

This generation-2 attempt is terminally FATAL. A separate successor may change
**only the global zero-pycache assumption**: take a fail-closed exact cache
census before pinned execution and require the post-execution census to be
identical, while explicitly rejecting any new or changed `cpython-312`, other
interpreter cache, `__pycache__`, or `.pyc` entry. It must preserve the exact
source blobs, G2 current-postimage authentication, G1 isolated suite routing,
donor/authority identities, dependencies, receipt-only Candidate boundary,
80-test composition, 240-second wall, environment binding, credit ceiling, and
every no-science/no-recovery prohibition. This Review grants no successor
authority and stops before Decision.

