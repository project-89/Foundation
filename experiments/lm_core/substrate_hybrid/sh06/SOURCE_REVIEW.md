# Independent source review — FATAL retained

Root transcription of the read-only `sh06_contract_referee` response. This is
documentary source review, not a native Review object or a referee-owned commit.
Exact reviewed candidate: `5cc3236c4322427da242dd9c1748029e2aa43911`.

Verdict: **FATAL for advertised frozen-model enforcement**. `assert_frozen`
existed but neither the adapter's decision method nor its consumer called it.
Changed model weights/buffers, training mode or enabled gradients could reach
returned decisions undetected. Required correction: an enforced before/after
decision check and pure mutation tests that load no model.

Other findings: arithmetic, branch order, full batch/tape shape, acquisition
label conversion, read/latch/revision and checkpoint ordering appeared
consistent by source inspection. This does not establish translation equality.
Python Control carries six of the sixteen Lean fields: qualify as an explicit
active-field projection, not universal full-Control identity. Parser rules do
not establish epochs or process isolation. The adapter is honestly a memory
message connection, not an internal transformer layer. Unit fixtures cannot
establish learning, model compatibility, or universal translation validity.

The reviewer explicitly allowed one bounded pure unittest invocation as source-
authoring validation after correction/recheck, under the narrowed builder lease.
This is development evidence, not native qualification or a scientific run.
Only one initial review and one corrected recheck are allocated. No tests,
weights or task samples were executed by the reviewer.

## Correction, not yet a reviewed pass

The following candidate enforces `assert_frozen` before inference and before
returning scores. Pure mock tests attack changed weights, buffers, training and
gradient flags at both boundaries, plus the score/tie behavior. Documentation
now records the active-field projection explicitly. No historical source,
controller proof, prior diagnostic expectation or previous attempt was changed.

One source validation invocation after the recheck: Python `-B test_source.py`
in this directory, at most 60 seconds, single process, stdout/stderr capped at
1 MiB, free-space floor 20 GiB. No retry, dependency install, model download,
model inference, Lean launch or experimental sampling. Persist the exact source
hashes, command, runtime, status and raw output as development-only evidence.
