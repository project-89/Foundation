# RR01 census-state compatibility repair — 2026-09-13

## Fresh authority and prospective scope

After terminal BLOCKED Decision
`18be719a8f991a86ea3e15bdb698f7aaf54ebf0113f0f52cb981b01315633caf`,
the coordinator asked, “May I diagnose and repair that remaining parser failure,
then rerun qualification?” The user answered “Yes.” This is a new substantive
engineering task, not reopening Work `lmw2-b7f7d592ec7f071aeb092b9ae708c777`,
erasing its two failures, or resetting its exhausted correction budget.

Source base is clean main `ea7b3340fa3e145d464e55f46167438a3a189878`.
Change only the RR01-local state/identity guard and its diagnostics, add four
regression methods without changing any of the existing 43 test method ASTs,
and add this scope plus `state_engineering_manifest.json`. Preserve the old
manifest, PLAN, CORRECTION, cache implementation/manifest, formal driver, all
old proof/auditor/helper bytes, failures and native records unchanged.

## Diagnosis and remaining uncertainty

The saved g1 failure says only `malformed process census state/identity`.
Its combined guard rejected PID <= 0 or a STAT string outside the old alphabet;
the rejected row was not saved. The exact branch and underlying host cause
therefore remain unknown. A later read-only diagnostic took 250 full `/bin/ps`
snapshots in 6.796387 seconds and reproduced no rejected rows. This is not
original-run evidence, fixture qualification or proof of the original cause.

A concrete portability defect exists independently: Apple's
[ps task-state implementation](https://github.com/apple-oss-distributions/adv_cmds/blob/main/ps/tasks.c)
uses a question-mark fallback; its
[state printer](https://github.com/apple-oss-distributions/adv_cmds/blob/main/ps/print.c)
can append flags. The installed `/bin/ps` also contains the state table
` RUSITH?`; SHA256 is
`7323501f54d9771476d1a2ed94d8373ae61de680d12fc8eb133a34503a8e8a0c`,
on macOS 15.6.1 build 24G90. Public source main is not claimed to be the exact
installed source revision, and this fallback is not claimed to be the missing
historical row.

Accept a leading `?` with the pre-existing flag alphabet; preserve every old
accepted state. Do not accept embedded/repeated `?`. Every accepted unknown-state
row remains a present process, counted in RSS and group membership. It cannot
certify absence; foreign UID still prevents any signal. Split invalid PID and
invalid state errors and retain the exact offending row in each. No malformed
row skipping, silent retry, selective resampling or treating unknown state as
process disappearance. PID > 0, UID normalization/range, PGID/RSS syntax,
duplicate/missing-checker gates and all resource/cleanup rules remain unchanged.

## Qualification and stop rules

The new manifest registers one engineering command on clean main, with all
source and documentation hashes pinned before execution. Run exactly 47 tests:
the unchanged 43 plus four state regressions. These include the same six real
tiny Python process fixtures, synthetic cache/COW fixtures and mocked production
wrapper guards. No actual donor restore, Lake, Lean, sampler, transformer,
benchmark, source/proof edits during the run, or full CI. Broker timeout 180s,
16 MiB per stream, 20 GiB free-disk floor; unchanged internal test preflight and
child/resource budgets. No automatic retry. One independent SOFTWARE attack
and distinct Decision, with at most one explicitly adjudicated correction and
final recheck under the ordinary engineering budget; no review mill. Failure
and positive subsets are both retained, never rounded to complete qualification.

## Formal gate and claim ceiling

Acceptance can qualify the exact local harness only. It cannot verify the real
cache or theorem. The separately user-approved single formal pass remains
unspent, gated on accepted engineering and a separate prospective formal Work.
That Work must freeze an effective 1770-second shared checker budget and an
1800-second broker ceiling, reserving 30 seconds for cleanup/diagnostics.
The unchanged formal driver's literal `seconds_limit: 1800` output is nominal,
not the selected effective limit. PLAN's old 1830-second proposal is excluded.
Freeze the factory assignment in the formal command, all accepted source pins,
the existing 77-file g0 donor manifest and unchanged theorem/auditor identities.
One real restore, exact rehash/no-build/no-cache EAK preflight and at most one
owned Lean stdin audit, no compiler probes, rebuild, donor switch, proof edits,
formal correction/recheck or retry.

All PLAN claim ceilings remain: retrospective current-byte cache/toolchain
identity, unexplained 12-byte EAK cohort mismatch, unverified relocatability,
trusted OS/standard library, cooperative non-atomic process observations,
sampled RSS rather than instantaneous containment. Preserve both old formal
BLOCKED Works and three failures, the now-BLOCKED engineering Work and its two
failures, accepted RR01 development and adverse SH06 transformer evidence.
No scientific, theorem-registry, hypothesis-state, architecture, rung, universal
or infinite-learning, real-time or oscillator-advantage credit; no RR01/SH06
rerun/rescore or RR02 launch.
