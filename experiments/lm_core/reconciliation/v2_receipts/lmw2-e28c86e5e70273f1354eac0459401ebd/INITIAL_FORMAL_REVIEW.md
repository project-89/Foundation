# B15 initial formal Review — FATAL

2026-09-22. This completes the initial static-plus-saved-result SOFTWARE/formal
review. The registered candidate fails qualification; no compiler retry or proof
probe was performed by the referee. FATAL was available and is returned.

## Exact target and custody

- Work `lmw2-e28c86e5e70273f1354eac0459401ebd`, generation 0.
- WorkSpec `93f2a337a58e2dced6f481d803abed8e3a0f82754a4d67bc511adeaaf9bb80b1`.
- Candidate `55a85104406349ae559d57fe78f8dcb8ec78bdf2d0e1a3d48f26a9195ce01c96`.
- Candidate commit/tree `150a459966d3aa8ea77eed150c3e93803fe0dc31` /
  `977f534a7da254f890d9e34b277e904ea7ff2566`.
- Authority `78f76295ecb5ebc01c8a6b6fc74816d693b5e553`.
- CLOSED producer `217d223dc4e81785bb360de767a39bf19e05466f`.
- Run `20260922T073306Z-59401ebd-check-rr03-b15-phase-rea-f0de1818`.
- Producer `codex-retention-builder-v1-4`, session
  `20260922T073407Z-codex-retention-builder-v1-4-11360bc6`.
- Independent referee `fresh-lm-core-software-referee`, session
  `20260922T073640Z-fresh-lm-core-software-referee-7dab847b`.

The clean reviewer checkout fast-forwarded to the exact CLOSED producer before
the explicit write lease covering this receipt root and the Work's native Review
namespace. Saved evidence only was inspected; no source, runtime, fixture,
compiler, parser-ruler or learned-state execution was repeated. The full native
stdout, stderr and receipt are preserved byte-identically beside this report.

## Actual failure, not a resource excuse

All 28 formal pins and Candidate inventory bytes authenticate. Static independent
text assembly matched source 6,632 bytes SHA256
`e85c57c244b331ccf21cf8299e199249044234029e79fa573369f21d19af369a`, and marked
stdin 9,117 bytes SHA256
`41edabe1ae8e9a4483370427ae23155440585a8df0ccf99c48e76dda8da18fe5`.
Saved actual stderr independently contains all **27 unique markers in exact
source order**, not merely the driver's printed expected inventory.

There are **18 unique owned axiom reports, two compiler errors, four warnings**.
Sixteen reports list only propext, Classical.choice and Quot.sound. Exactly two
contain disallowed sorryAx: `positive_bit_preserved` and
`negative_bit_preserved`. This is sufficient to reject the entire frozen group;
the sixteen clean reports do not rescue the requested 18-theorem qualification.

The positive body's raw unsolved goal is `2⁻¹ < r` even though local `ht` states
`1 / 2 < r`. The negative body's raw goal is `r ≤ 2⁻¹` with `ht : r < -1 / 2`
and `hn : ¬1 / 2 < r`. Broad `simp [decode, ...]` normalizes the threshold and
does not close these goals using the unnormalized hypotheses. This is a concrete
proof-script failure, not evidence that the mathematical implications are false.
The four warnings remain evidence; two concern unnecessary tactic sequencing
and two identify unused simp arguments. No cosmetic repair is required.

Lean exits 1; the supervising driver records completed=false and propagates
the child failure. Its axiom parser does not run to acceptance after the nonzero
child exit. Thus this is fail-closed, not a false successful certification.
Both child groups quiesce with reaped leaders and two separated empty censuses;
preflight leader exits 0 and Lean leader exits 1, without termination/kill.
Native lifecycle and cleanup errors are empty; streams are not truncated.
The Mathlib cache receipt records 8,113 authenticated COW artifacts and no build.

Native duration is 131.177164 seconds; the distinct, conservatively charged
resource wall is **131.177175 seconds**. Internal duration is
43.08193083293736 seconds. Native peak RSS is 5,602,148,352 bytes; internal
sampled checker/group peak is 6,299,402,240 bytes. No time, disk, stream or memory
limit was crossed. With the initial wall charged, at most 768.822825 seconds of
the stated 900-second aggregate remain, not a fresh 900-second allowance.

## Mathematical and interpretation attack

The nonnegative rails, signed decomposition, ideal-real cue identities and
summed scalar drift derive the score rather than assuming the desired answer.
The arctan equilibrium is an analytic witness, never permission to initialize
the runtime at an evaluator answer. Negative equilibrium derivative is only a
local linearization condition, not global nonlinear or finite-Euler stability.

The bit-preservation statements explicitly require BOTH measured readout error
at most 1/64 and exact learned-score error relative to the desired signed bit at
most 1/4. No theorem proves those premises for f32 dynamics, library functions,
all learned checkpoints, rejected/expired associations or unknown inputs.
The accepted 16-bank engineering qualification remains intact but is not the
unexecuted learned-state corpus. No formal credit, registry/NodeMeta change,
native-plasticity, full-engine, hardware, transformer or milestone claim follows.

Static auditor finding remains narrowed: formal_check emits reversible markers
but does not enforce their actual stderr census internally. This reviewer has
independently discharged the exact 27-marker observation for this failed run.
It is not a reason to launch extra checks or redesign the instrument.

## Narrow correction recommendation, not authorization

A distinct adjudicator may authorize the sole **same-Work generation-1** repair:
change only the two final proof closings to explicit unfolding and if rewrites.
For the positive case: `unfold decode; rw [if_pos ht]`. For the negative case:
`unfold decode; rw [if_neg hn, if_pos ht]`. These consume already derived local
hypotheses without introducing stronger premises or changing the decoder.
This is an unexecuted repair recommendation, not a claim that Lean has accepted it.

Keep all 18 statement headers, all definitions, mathematical constants, runtime,
qualification artifacts and original formal source/pin history preserved in Git.
Permit only the two proof bodies, a reduced retry timer, a correction note and
new corrected manifest/pins. A native 600-second/internal 570-second retry is a
reasonable conservative cap; actual combined native wall including preparation
must still remain at most 900 seconds, with monitoring/stop and over-budget
rejection. No standalone proof probe or third attempt is authorized here.
The corrected result must receive the single bounded recheck of actual output,
all 27 markers, all 18 unique allowed-axiom reports, exit0 and full custody before
any subsequent Decision. This original FATAL and all bytes below remain immutable.

| Preserved file | Bytes | SHA256 |
|---|---:|---|
| initial_formal.stdout.txt | 7175 | 28316530203cf4bd4b15b8772fa5441b3ca483c84f2d77a2ad3b9fb10ecef722 |
| initial_formal.stderr.txt | 2351 | 6379159a48dd266261f58cc078ac369c9c5c0fa97d5aa7a24811351d5144ea04 |
| initial_formal.native_receipt.json | 5622 | 5876328f0edca426db5f5c296f66ccf056a61bcd3571a494f93d869507815d6e |
