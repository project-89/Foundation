# SH-05 exact contract review — first pass

Reviewer: `fresh-runtime-referee`, provider OpenAI, packet
`FND-LEAN-MIND-BRIDGES`, independent of `codex-runtime-author` / `codex-sol`.
Mandatory FATAL-capable standard: **"a review that finds nothing is a FAILED review"**.

**Verdict: FATAL / NOT READY TO BEGIN on this exact contract.** The blockers are
repairable pre-freeze driver and resource/control-specification defects below,
not a mathematical refutation or a prohibition on the bounded formal direction.
No begin, proof source, compiler, test, scientific attempt or release was run.
This is the first exact contract attack; only the authorized single coherent
correction/recheck may close these findings.

## Exact reviewed bytes and authority

Candidate: `955cf3f7256f4c1058415959326453e6f2295a63`.
Tree: `8726488f54b6bf71530cd929263ec10a563c1e40`.
Branch: `codex/sh05-continual-memory-20260909`.
Contract/driver/auditor introduction: `00594124`; the candidate adds the
separate closed-author handoff. The worktree was clean and sessions empty.

| File in this directory | SHA256 |
| --- | --- |
| ATTEMPT.md | 9fe21a07b6ddda4356cceff34165c7101c0b0609eca2a7f5bc275ff85578a9e6 |
| check.py | 535b7569b10fb38126fed5070681f8bfe6226efa1bdfdb44aef3fa5e512dab5f |
| axiom_audit.lean | 5dc790d49b026b38e3502895dcd16dadd5c3f7fc7d2c0404608ffe55a5da704c |

The four proposed owner files and `attempt/` are absent. Read-only hashing
confirmed all nine inherited source and cached-olean fingerprints in `FROZEN`.
Concrete contract/source-report and later integration paths are reserved in the
committed packet. No missing native predecessor Decision is supplied by this review.

## Blocking findings and smallest necessary correction

### F1 — first begin dirties its own clean-worktree precondition

`check.py:101` opens `BASE/.check.lock` before the `git status --porcelain`
check at lines 107–108. That file is absent and `git check-ignore` reports no
matching exclusion. First invocation therefore creates untracked worktree dirt
and refuses before writing `begin.json`. This is a static deterministic finding,
not a claimed observed driver failure: the driver was not executed.

Move the lock to private/ignored coordination storage, retaining the exact clean
worktree prerequisite. Do not repair this by overlooking arbitrary dirty paths.
If an attempt-local ignore file is added for generated libraries/bytecode, freeze
its exact bytes too; raw logs, snapshots and receipts must remain retained.

### F2 — the promised finite resource census is not frozen completely

ATTEMPT lines 117–123 name transient input/prediction/target/permission storage
without choosing its exact fields/cardinalities. The stated fresh prediction
cost omits the independent fair sign probe: six innovations cost 102 bits, but
a balanced random query costs **103 bits**. The mismatch probability calculation
uses that balanced query, so the missing bit is load-bearing accounting, not
optional prose. A deterministic two-probe evaluator would instead need its own
distinct two-read ledger; it cannot silently replace the random detection query.

Freeze the actual transient record and counter ranges, absence/presence states,
proposal/staging storage, restart code boundary, and exact per-query/eleven-batch
ceilings. Distinguish ideal physical phase/sensing state from digitally encoded
storage and arithmetic workspace. Count rejected proposals in the same budget.

### F3 — advertised resource and overnight stops are not enforced during a call

`gate()` checks free disk and accumulated artifacts only before launch. The
child then writes directly to an unbounded raw log/olean while `proc.wait` may
wait 900 seconds. A single call can cross the 2 GiB artifact budget or 20 GiB
reserve before the next gate. The relative 14400-second limit also lacks the
user's absolute September 9 08:00 Vancouver / 15:00 UTC cutoff.

Add bounded live enforcement with reserved write headroom and an absolute
deadline, terminate the process group on a limit, and preserve its stop reason,
raw output and result. Reserve space before parent-side source snapshots as well
as child output. A small per-file OS limit plus live combined-budget checks is
an appropriate bounded remedy; no new harness campaign or relaxed limit is needed.

### F4 — two control interventions need exact temporal/distribution definitions

"Declared-carrier reset" does not say when K is reset relative to subsequent
learning, so its proposed chance claim can denote different experiments.
"Independently shuffled COMPLETE consequence trace" does not yet select the
joint surrogate law across repeated A exposures and the revision outcome.

Freeze reset immediately before each isolated evaluation fork if zero-bank
chance is the intended control. Freeze one independent surrogate target map
generating the complete structured consequence trace, including its revision
outcome, if that is the intended shuffle. Do not separately shuffle only a
convenient final label or leave actual private truth in earlier observations.
Retain matched exposure, sensing, maximum resources and zero selection budget.

## Substantive attacks that the proposed direction survives

The guarded proposal is an explicit admission refinement: an accepted update is
literally the inherited SH01 `train`, and rejection preserves the current K.
This can address the actual gap in SH02 `learned_initial_all_paths`, whose proof
relies on each zero cell being written once. It is not an unchanged-law claim
about unrestricted repeated writes. Physical safety must hold on every path;
success-event conditioning cannot replace it.

The proposed arithmetic is coherent on inspection, not yet proved. The inherited
`abs_tanh_le_abs` supports the stronger 3/4 derivative lower bound on [-1/2,1/2].
Combining contrast [3/8,1/2] with error 3/16+1/8192 gives signed ticks
[3070,11266]. Two good A writes are at most 22532; eight opposite-direction
increments have lower endpoint -22532+8*3070=2028. Rejection is possible only
above 32768-11266=21502 in the new-target direction. The recursive guard, not
these arithmetic observations alone, must prove the endpoint and risk claims.

The probability targets 29/32, 3/4 and their product with detection 1/2,
87/256, are consistent with conditional union bounds. They require the literal
adaptive product-law bridge with current K depending on prior draws. They are
not accuracy or unconditional expected-improvement claims. The unchanged-world
zero-revision claim is correctly conditional on the shared old-correct prediction
event; stochastic false mismatches outside it must remain reported failures.

The cue overlap 1/2 and 3/16 selection margin are consistent with the proposed
phases and Lipschitz sine bound. This is a fixed two-class physical sensor/address
front end, not learned addressing or distributed interference tolerance. Its extra
oscillator and exact sensing assumption must stay explicit. Repeated A before
restart and eight revision proposals are genuinely non-fresh-cell obligations;
B retention alone would not suffice.

The auditor checks module ownership, normalized private namespaces, rejects
owned axioms and checks transitive axiom bases for definitions and theorems.
It is not a semantic validator or hostile-host proof; the trusted imported olean
boundary and later exact-source review remain necessary. No audit was rerun.

## Same-object mode and completion ceilings

Reusing SH02's permitted observed-outcome mode is allowed by the SH05 proposal
and SERIES same-learner rule: the update/readout remain the same object with an
explicit admission/sensing refinement. Observed successor labels are genuinely
richer information than SH04b's terminal conjunctive reward bit. State this mode
switch explicitly before freeze; do not claim that SH04's reward-only mechanism
has gained continual acquisition or revision. No private target map may enter
the student, and the mismatch outcome/address permission must be observation-derived.

The immutable SH05 exit is finite readable acquisition, old retention, restart
persistence and selective revision under budgets. It does not require an infinite
stream theorem or guessing genuinely unobserved independent truth. The IL03
contract provides separately falsifiable competence dimensions; its stronger
novel-task claim must remain unresolved when lookup explains the result.
Accordingly, lookup dominance is not by itself a prohibition on this finite SH05
formal attempt. It does prohibit presenting noisy-query transfer as novel-task
competence or oscillator advantage. A two-world obstruction is a legitimate
bounded negative deliverable, not a license to change the learner or discard
any registered SH05 criterion. Any eventual completion label must enumerate the
exact finite criteria actually established, without claiming all IL03 or native
scientific acceptance. No goal-completion authority is granted by this review.

The one new user-authorized formal attempt is permissible after the blockers
are corrected and the exact recheck passes. Native Decisions, empirical Nursery
hypotheses, SH06, paid resources and prior-attempt resets remain outside scope.

## Archival custody

Report-only lease: `20260909T071415Z-fresh-runtime-referee-7104ebf4`.
Only this report is written under it. Its separate non-rendering COMPLETE
handoff will mean review archival is complete, while this exact contract verdict
remains FATAL / not ready. Neither commit edits the reviewed contract or begins
proof authoring; the first reviewed bytes and findings remain immutable history.
