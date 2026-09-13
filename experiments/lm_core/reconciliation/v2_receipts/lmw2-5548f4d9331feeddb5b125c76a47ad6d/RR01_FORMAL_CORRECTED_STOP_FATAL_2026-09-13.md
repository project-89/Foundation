# RR01 formal corrected SOFTWARE recheck — terminal FATAL

A review that finds nothing is a FAILED review. This sole corrected recheck finds a decisive qualification failure: the corrected command was stopped at a resource boundary without complete RR01 compilation or owned-axiom evidence. This is not proof that the arithmetic is false, not an identified defective lemma, and not permission to retry.

## Exact target and preserved correction

Work `lmw2-5548f4d9331feeddb5b125c76a47ad6d`, generation-1 Spec `612d73d3864d5d78546a463a9c522a2bd57dda40578c3dba198aa5221279418d`, follows the initial failed Spec under CORRECTED Decision `92c5762417b201e9d6ee0be3728e66692e3c9d17e75d3182132da52508fbebbb`.

Target Candidate `985182899c01498c4d46c9114016e2148a528585131211ffc732e2253a13edb3` binds commit `129ae561a65ba2625f6fcc25a103ae7da7ac06bb`, tree `fe2c556c29ccfb5b1eaf7557dc1663ceb6b05ff5`. Inspected producer-closed clean tip is `9a495d1852a9a3ea405e3831d14e8fc1e283f47b`, tree `1096ee7f55116dd330c49ee8957d75143ca43f64`. Its Candidate delta is the generation-1 focused receipt only; registered main/source `a4b38de516ea26f7d25ab64f87c58f8d9f0b83c4` is unchanged by execution.

Independent precheck confirmed exactly the authorized three proof-local substitutions, with all 21 declaration names/statements, definitions, constants, imports, options and checker unchanged. Corrected `Reliability.lean` hashes to `ab5265f44555e100094f761316a8ba8926322984dec10ff21fe7fc36c8176e58`; `formal_check.py` remains `e39209db3695f17bfe304226a79ecf641355c7ed8c246af5466f650fef598463`. I rehashed both after closure. Initial Candidate `ec3114411b09b8e352ebc1c12eea1dcb3b21ff69d67758355ec26fab2344f2d4`, initial FATAL Review `8456cddda35e2dfebbb5681fe0c95fb36065823c8a82e7e1a67f0f345042d897`, failed output and correction authority remain preserved. Static correction identity is not successful verification.

## Observed terminal evidence

Actual run `20260913T045506Z-6a47ad6d-check-rr01-conditional-r-471a5459` reports outcome `stopped`, raw exit -15 and signal 15, duration 397.351138 seconds, from 04:55:06.653753Z to 05:01:43.911036Z. Timeout was 3345 seconds, not exhausted; cleanup reports closed activity/handoff and no lifecycle errors. The focused Candidate receipt represents the stopped command with exit code 130 and `passed:false`; retain that alongside the raw operational -15/signal15 representation rather than silently substituting either value.

The independently read stop request at 05:01:27.362664Z names actor `codex-sol` and this exact Work/run, request identity `ceff74d10f4bab16dc1d2647711f9ebc3f84bd9041c555d26844598133b70366`. It records approximately 14 GiB Lean RSS and free disk below the registered 20 GiB safety floor as the reason to stop and preserve evidence without retry.

Raw receipt identifies verified copy-on-write canonical/worktree caches with 8113 artifacts. Stdout records successful inherited `ExecutableAssociationKernel` dependency build (8529 jobs). It contains no `RR01.` axiom entry and no final `owned_axioms` JSON. Stderr is empty. The unchanged checker captures child stdout/stderr and only forwards them after `subprocess.run` returns; interruption therefore can hide intermediate child output. Absence of forwarded output does not establish which theorem was being processed, whether earlier corrected declarations had completed, or the exact allocation source. No complete proof-set or all-owned-axiom PASS exists.

Evidence hashes independently matched to actual files and Candidate bindings:

- Focused receipt in this report directory: `CHECK_RR01_CONDITIONAL_RELIABILITY_V1.g1.612d73d3864d5d78546a463a9c522a2bd57dda40578c3dba198aa5221279418d.operational.json`, 2374 bytes, SHA256 `561d5fe58d705a805a579555ae73feeede79f3a0c28a9fa24d5208581a1455ad`.
- Raw archive: Git common directory `foundation-coordination-v1/research-runtime-v1/runs/WORK/RUN/` with the exact Work/run above. `receipt.json` is 5367 bytes, file SHA256 `04824b77949b2dc9b3e39f96ea96472f3cbf324ca40bd34661a80685d0d1da02`, internal receipt identity `84b4a40b25138ed508d98d11da514db9a5a62208dcb2caf3fe2bb4aaba5b524e`.
- `stdout.txt`: 6680 bytes, SHA256 `d6f130f7e72857529d430db04e10aeac6ac27c1e380dcffdce910ef1f958ba10`.
- Empty `stderr.txt`: SHA256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## Resource-measurement limitation

The operational receipt reports `peak_rss_bytes=6019530752` (about 5.6 GiB). The coordinator separately reported contemporaneous `ps` observation of Lean PID 98447 at 14,985,488 KiB (about 14.29 GiB), and free-disk observations of 19 GiB before stop and 14 GiB after cleanup. This reviewer did not independently repeat those transient measurements; the stop-request reason authenticates their operational use, not the precision of a whole-process-tree peak. The differing figures must not be collapsed into one verified maximum. Nor do these observations attribute all disk loss to Lean. Resource exhaustion is a real execution boundary here, but the available trace does not isolate its exact cause or offending lemma.

Initial plus corrected command duration is 651.993767 seconds, below the original 3600-second allowance. Remaining time does not grant another correction, a profiler run, expanded resource allowance, or retry: both the permitted initial review and sole corrected recheck are now consumed.

## Unchanged mathematical and program limits

The intended conditional mean, strict count threshold and one-sided concentration statements remain unqualified as a complete set. Their independent/sub-Gaussian endpoint law and truth-aligned mean premises are not supplied by deterministic SHAKE, Python execution, or saved development margins. Correct disagreement permission assumes a correct confident prediction. The generic eight-event union inequality requires explicit marginal error premises; a conditional reached-history bound needs additional first-failure/marginal accounting, especially for stopped tails. No actual adaptive-runtime reliability theorem follows merely by composing the named lemmas.

Accepted RR01 engineering scores and completed SH06 scientific evidence are unchanged. This formal failure does not retroactively refute those finite results, nor can those results replace absent compilation/audit evidence. No scientific/model/learner/census execution, source or checker repair, registry/hypothesis/rung/architecture change, main movement, or Decision occurred in this review.

Reviewer `fresh-lm-core-software-referee`, native role `software_reviewer`, packet role `built_rig_referee`, session `20260913T050340Z-fresh-lm-core-software-referee-fdbdba8d`, is distinct from producer `codex-retention-builder-v1-4`, session `20260913T045604Z-codex-retention-builder-v1-4-a0b134a4`. Shared initial-review context is disclosed. Reviewer activity was read-only evidence/source authentication until the narrow report/object/handoff lease; no Lean/test/sampler/training/tape/model invocation was performed.

Disposition: terminal FATAL for the corrected formal qualification. Preserve both attempts and the unverified source status. A distinct adjudicator must record the terminal disposition and any ordinary failure-custody placement; this Review supplies no repair, retry, resource expansion, RR02 launch, or further execution authority.
