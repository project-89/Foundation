# RR01: one explicitly additional memory-bounded formal pass

Unverified source preparation, 2026-09-13. This document grants no proof,
scientific, hypothesis, registry or capability credit. Native WorkSpec,
actual execution, independent SOFTWARE Review and distinct Decision follow.

The user expressly approved one additional memory-bounded proof-repair pass
after being told that the previous correction allowance was exhausted. Two old
attempts exhausted; one additional attempt newly approved by the user. The old
Work `lmw2-5548f4d9331feeddb5b125c76a47ad6d` and terminal BLOCKED Decision
`ee8a2f2a71399de22cfb7a68e93645a8e2236afb00ace7552c41f297620ca65e` remain
immutable failed history, not an accepted prerequisite or a replenished budget.
The complete identities, scope and independent prospective constraints are in
`experiments/lm_core/reconciliation/rr01_memory_bounded_repair_authorization/AUTHORIZATION_2026-09-13.md`
(SHA256 `c9964aaf0dd2c42e12901ea17352942656ecd7c0425b41a5b047e5e9b367e692`).

## Exact mathematical delta

Only the proof body of `finite_one_sided_tail` changes. A local arithmetic
identity first rewrites the constant finite sum with `Finset.sum_const`,
`Finset.card_univ`, and `Fintype.card_fin`; numeric normalization sees no
8192-element finite set. Restricted simplification transports the inherited
Hoeffding inequality using that identity. The unrelated random-variable sum is
not fed to `norm_num`. This is a proposed resource repair, not a claim that the
interrupted previous run identified this proof as its memory consumer.

All 21 owned declaration names and exact declaration headers remain unchanged
from main `1ec58cb269dedd58e5f7a7cbaf0e233843c229ea`. SHA256 of their newline-joined
literal headers (from top-level `def`/`theorem` through the first `:=`) is
`72d2b9b40fe52fcef9f3b013adc65fa0f310ffce397325d403c081eedc93a473`.
All four definition bodies, imports, options, assumptions and mathematical
constants are unchanged; no new top-level declaration exists.

## Checker and fixed budget

One new substantive formal Work will run one exact top-level command. It may
run the 18 mock-only checker tests, then the inherited focused dependency build
and the complete RR01 Lean audit, under one outer **1800-second** limit. There
is one independent SOFTWARE Review and a distinct terminal Decision; zero
corrections, rechecks or additional compiler attempts are available in this
pass. The generic runtime default does not override that explicit ceiling.

`formal_check.main()` wraps both actual command phases in a shared deadline,
20 GiB disk floor and 6 GiB sampled checker-plus-child-process-group RSS ceiling.
The owned Lean command is `lake env lean --memory=4096 --threads=1 --stdin`.
Both stdout/stderr are drained and forwarded while running, with 16 MiB per
stream aggregated across both child phases; broker global caps include progress
and test output too. Axiom checkpoints are interleaved at the 21 declaration
boundaries while retaining every original source byte. A complete result needs
exit zero, exactly one audit result per declaration and only `propext`,
`Classical.choice`, `Quot.sound`. Missing/duplicate outputs and proof escapes
remain failures. Final output includes both original-source and actual audited
input SHA256 values.

Resource checks poll about every 0.25 seconds; periodic samples report phase,
monotonic elapsed time, RSS bytes and free bytes. Terminal accounting includes
observed peak and failure reason. Polling may overshoot and is not an
instantaneous OS RSS guarantee. Lean's allocator limit also does not bound
unrelated processes or all possible native allocations. The trusted child is
started in its own process group; failure cleanup uses the unchanged reviewed
`sh06_translation.process_control` helper, reaps the leader and verifies group
absence. SIGTERM/SIGINT request failure and cleanup, never success. No unrelated
process may be signaled. Copy-on-write canonical-cache verification and a single
Lake user remain prerequisites; no network/physical-copy fallback is permitted.

## Static preparation evidence

Two mock-only unit-test invocations during authoring passed 18/18 each in
0.011 seconds. The second followed added phase/resource/stop telemetry and
missing-process-inventory rejection. No Lean, Lake, real child, model, sampler
or old benchmark was executed. These tests simulate audit corruption, incomplete
or duplicate inventories, proof escapes, deadline/disk/RSS/output failures,
stream draining, nonzero exits, remaining descendants and interrupted cleanup.
Mocks establish neither kernel checking nor an OS-level containment proof.
`git diff --check` and the exact 21-header comparison passed.

Frozen implementation SHA256 values:

- `Reliability.lean`: `e759a241ca2cdcee9d1a7037558902e11d402636a6667f120aaa2927efe3bf2a`
- `formal_check.py`: `8fa4e658fb43f423e5536c0778329e196a18ff000edf80d3b0de2ca7553ecae4`
- `test_formal_check.py`: `adc71004a844b66a332e121fb9c319925f2d90f302201dd1ccbe239fbc18e899`

The new command will bind these, this document, the preflight report and the
unchanged cleanup helper by digest before any compilation.

## Unchanged scientific ceiling

Even successful compilation proves only the stated conditional chain: the
bias-corrected returned-bit decision, independent centered sub-Gaussian error
bound, correct confident disagreement gate, inherited other-cell preservation,
and eight-event union bound under actual marginal-error premises. SHAKE is not
an instantiated independent law; finite saved-state margins are not all-history
guarantees. Adaptive first-failure/reached-history accounting, actual Python/OS
translation and universal learning remain open.

RR01 development data and accepted engineering are unchanged. Treatment ties
the strongest lookup/recurrent controls at much higher sampling cost. The old
actual-transformer SH06 run is unchanged too; its transformer was a relay. This
pass cannot rerun or rescore either corpus, change metrics or controls, promote
LMHYP-0043 or launch RR02. A compositional transformer experiment requires its
own prospective contract, controls, implementation review and separate run
after the accepted prerequisites exist.

## Author custody incident and explicit surrender

Original author session `20260913T071323Z-codex-retention-sensitivity-v12-author-b2fa028d`
started at `1ec58cb269dedd58e5f7a7cbaf0e233843c229ea` with the four source/doc paths
above. While it was active, the author mistakenly fast-forwarded the independently
closed preflight tip `38f00cd8cee0d6ccdcda70a816f9ad93ab5abd09` into that checkout,
then committed only the four source/doc changes at
`194284b09b47808531795e8f446b152ae1d00bb1`. The inherited preflight report and its
handoff `program/events/20260913T071752Z-LM-CORE-RIG-handoff-133cbecdeb78.json`
were unchanged, but outside the original lease inventory. The attempted author
handoff exited 2 with `session changed paths outside its lease since
1ec58cb269dedd58e5f7a7cbaf0e233843c229ea` and those two paths. It did NOT close
successfully; no handoff event or COMPLETE status was issued for that session.

After independent read-only confirmation of the native surrender route, the
idle owner used `session-renew --ttl-hours 0.01`, ceased all writes and waited.
Native `sessions` marked the old session **expired**, observed at
`2026-09-13T07:24:58.376993Z`, following expiry `2026-09-13T07:24:32Z` and renewal
`2026-09-13T07:23:56.879142Z`. The unchanged original base, start time, actor,
worktree and four-path scope remain in its native session record. No lease file,
Git history, source hash, immutable event or guard was edited. A separate raw
pre-renewal JSON snapshot was not captured; this is not a claim that one exists.

New session `20260913T072458Z-codex-retention-sensitivity-v12-author-73d155b9`
starts at the actual clean source commit `194284b0` and leases only this document
to preserve this incident and create its own ordinary handoff. It neither
retroactively authorizes the accidental inherited merge nor converts the old
expired custody into success. All proof/checker/test hashes above are unchanged;
the entire actual source still needs the one registered formal qualification.
