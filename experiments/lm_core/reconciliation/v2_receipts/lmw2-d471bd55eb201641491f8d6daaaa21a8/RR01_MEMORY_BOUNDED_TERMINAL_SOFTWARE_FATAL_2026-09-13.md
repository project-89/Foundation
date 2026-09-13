# RR01 memory-bounded pass: terminal SOFTWARE FATAL

A review that finds nothing is a FAILED review. This one independent review finds two actual execution blockers: the dependency build crossed the sampled RSS ceiling, and failure cleanup could not certify process-group absence because its final probe returned EPERM. No RR01 proof audit ran. The checker did not turn the failures into success, but the requested full qualification was not achieved.

## Exact authority and evidence

- Work `lmw2-d471bd55eb201641491f8d6daaaa21a8`, Spec `4e769e078d32ab04acfad750e6620359c812a415b1ffa474b9cefef95328e8cd`, display `RR01_USER_AUTHORIZED_MEMORY_BOUNDED_FORMAL_V1`.
- Candidate `53fe18fad9c43c8c0b34abc6f69b54bfda1d6a516a6bf60d10d741c4136286d8`, commit `538f1a2ae7358b78597e185af982ce076538094b`, tree `c884f8b1d9196062fd00cc427d058d5213c888b4`.
- Inspected clean producer-closed tip `d7b6e6cc34f4c064ccc13ac935dfb98ede44f280`, tree `0af662185d6aab1a190c892aa10040787e1aaeb8`; registered main/source `ba7cf6305c48f748bd16be21306973363b729969` unchanged. Candidate delta is only its focused receipt.
- Run `20260913T073149Z-aaaa21a8-check-rr01-memory-bounde-1afedae8`: failed exit 1, 94.435153 seconds including native preparation, within outer 1800-second limit; no broker lifecycle errors or output truncation.

This is the one additional user-authorized attempt after two exhausted old attempts, not a new allowance inferred from old remaining time. The read-bound authorization report and `MEMORY_BOUNDED_REPAIR.md` preserve old Work `lmw2-5548f4d9331feeddb5b125c76a47ad6d` generation-1 BLOCKED Decision `ee8a2f2a71399de22cfb7a68e93645a8e2236afb00ace7552c41f297620ca65e`, both failed Candidates/Reviews, and the expired original author-custody incident. The latter is not retrospectively COMPLETE. This pass permits zero corrections or retries.

I independently matched the actual command/environment to the registered Spec, Candidate focused-receipt hash to disk, and all six command pins to unchanged registered source: proof, checker, mock tests, repair document, authorization report and cleanup helper. The four implementation/documentation hashes are respectively `e759a241ca2cdcee9d1a7037558902e11d402636a6667f120aaa2927efe3bf2a`, `8fa4e658fb43f423e5536c0778329e196a18ff000edf80d3b0de2ca7553ecae4`, `adc71004a844b66a332e121fb9c319925f2d90f302201dd1ccbe239fbc18e899`, and `8c9afb6e6e46e8b372a3160715ac6d20cf5e029ca8d42247ab776c9f9cfb87de`. All 21 literal declaration headers match original header SHA256 `72d2b9b40fe52fcef9f3b013adc65fa0f310ffce397325d403c081eedc93a473`; only the named finite-sum proof body changes. This proves source identity, not compilation.

The focused receipt in this directory, `CHECK_RR01_MEMORY_BOUNDED_FORMAL_V1.g0.4e769e078d32ab04acfad750e6620359c812a415b1ffa474b9cefef95328e8cd.operational.json`, is 3173 bytes/SHA256 `0796b1ff765e880a05c2ace750e97b885b71cb7e0ec3c56d6c28d80e0f8b34df`. The raw archive is under Git common directory `foundation-coordination-v1/research-runtime-v1/runs/WORK/RUN/` with exact identities above. Independently hashed files:

- `receipt.json`: 6164 bytes, file SHA256 `5cd8223dbf3df13191f749b57cc6e6355d949102805dfca0282cde4de67b9a80`; internal identity `b383a2138eb6d4e330a3362d5093c244e615699b34e0a7df4a2cc1585da9f2a4`.
- `stdout.txt`: 2276 bytes, SHA256 `3974ba8a387cac2b4f193473fc03f56dab981d04e56a81a973c9e1ad63e806f9`.
- `stderr.txt`: 5510 bytes, SHA256 `965b5fe8ac66002ac34a48596a2ec485e5e621abdc551f1d41023ee390e6c7fb`.

## Actual failure sequence, not mock telemetry

Stderr confirms 18/18 mocked checker tests OK in 0.013 seconds. The initial stdout `phase:preflight` disk-stop and resource samples, including fake group 20, are intentional mock outputs. They are not actual disk/RSS trips and must not be counted as real resource observations.

Actual execution begins at `RR01 bounded dependency build starting`. Verified canonical/worktree copy-on-write caches cover 8113 artifacts. The only build progress emitted is replay of the inherited Kuramoto target and warnings; no completed dependency build is reported. At checker elapsed 18.538704917067662 seconds, phase `dependency_build`, group 27571, sampled checker-plus-group RSS is 6,466,338,816 bytes, exceeding the frozen 6,442,450,944-byte (6 GiB) ceiling. Free disk is 28,145,451,008 bytes, above the 21,474,836,480-byte (20 GiB) floor. This actual failure is RSS, not disk or timeout.

The first traceback identifies `formal_check.py:141` calling `budget.check`, which raises the RSS-limit RuntimeError at line 112. During its failure cleanup, `stop_group` reaches the post-wait group-absence loop at `process_control.py:43`; `os.killpg(pgid,0)` then returns PermissionError/EPERM. Reaching that loop shows the helper's preceding leader wait returned, but EPERM does not establish group absence. The final accounting at 18.586406750022434 seconds reports `completed:false`, phase `dependency_build`, and PermissionError as terminal `stop_reason`; the original RSS exception remains visible in the chained traceback. Neither failure is erased by the other.

Broker activity closure and committed handoff have no reported lifecycle error. That outer lifecycle result is distinct from the inner helper's failed absence check. The coordinator's later read-only observation of no Lean/Lake process is useful context, not a replacement for the missing contemporaneous cleanup certificate. Do not blanket-ignore EPERM or equate it with ESRCH.

Outer receipt `peak_rss_bytes=903872512` is not a verified whole-live-group maximum; the actual checker sample above is larger and has a different scope. The polling guard detects an overshoot rather than imposing an instantaneous OS ceiling. The `--memory=4096 --threads=1` flags belong to the subsequent owned Lean audit command, which was never reached; they did not constrain this inherited `lake --no-cache build` as an individual Lean invocation. Do not claim the new symbolic proof was tested under those flags, that a particular proof caused this failure, or that the prior stopped run's cause was diagnosed.

## Qualification and conditional-math limits

No `RR01 bounded 21-declaration Lean audit starting`, actual owned axiom entries, or complete success JSON was emitted. All 21 proof declarations therefore remain unqualified as a complete set. Passing mocked tests validates only their simulated cases; it neither proves actual process containment/cleanup nor supplies kernel evidence. The checker honestly failed closed, but successful bounded dependency execution and verified cleanup were not demonstrated.

The unchanged conditional theorem statements still require independent centered sub-Gaussian errors, truth-aligned mean margins and actual per-event marginal bounds. SHAKE words and finite engineering margins do not instantiate those premises. Generic eight-event union algebra does not supply adaptive first-failure/reached-history accounting or justify treating stopped tails as independent fresh per-step failures. No Python/OS/device translation, universal learning, theorem registry, hypothesis, scientific, transformer, real-time, infinite-learning, architecture or rung credit follows.

Completed SH06 science, accepted RR01 engineering and their strong-control ties/high sample costs remain untouched. This attempt supplies no rerun/rescore of those corpora or RR02 launch. Preserved previous failures are not COMPLETE dependencies. Unused seconds do not authorize another compiler attempt, mock recheck, resource-limit change, cleanup repair or proof edit.

## Independence and terminal disposition

Reviewer `fresh-lm-core-software-referee`, packet `built_rig_referee`, native `software_reviewer`, session `20260913T073525Z-fresh-lm-core-software-referee-9b775c4e`, is distinct from producer `codex-retention-builder-v1-4`, session `20260913T073247Z-codex-retention-builder-v1-4-854a13fe`. Earlier independent context is disclosed. The reviewer ran no tests/mocks, compiler, learner, model, tapes or replay and changed only this report/native Review/handoff under the narrow lease. Main and source were not changed.

Disposition: terminal SOFTWARE FATAL. Preserve the actual resource and cleanup failures, all prior history and unverified-source status. A distinct adjudicator may record the terminal Decision and ordinary failure-custody placement. This one permitted Review is now consumed; zero corrections, rechecks or further execution are granted.
