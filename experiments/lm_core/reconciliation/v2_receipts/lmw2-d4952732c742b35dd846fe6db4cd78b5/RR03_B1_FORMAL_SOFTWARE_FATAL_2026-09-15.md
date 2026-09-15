# RR03-B1 focused formal SOFTWARE review — FATAL

Independent reviewer: fresh-lm-core-software-referee, packet LM-CORE-RIG,
built_rig_referee / native software_reviewer. This context previously reviewed
B1 engineering and prepared the formal source review; it did not author or
execute the source. A review that finds nothing is a FAILED review; FATAL was
available and is the actual verdict. No reviewer compiler, test, cache restore,
sampler, model or experiment execution occurred.

## Exact target and custody

- Work: `lmw2-d4952732c742b35dd846fe6db4cd78b5`, generation 0.
- Spec: `1110434546dc4d6df50a00edada9ec9e8d7038d061baa51bb3b820037a31d0f4`.
- Candidate: `f23785d606373d9e8d95e8b94e6ceb42c10380fe04b1dd838efea0422d8c6f48`.
- Candidate commit/tree: `9d30534f7733c4281afebd364d09a9eebac188f7` /
  `f3e460b73335730256a4eaccc506130f29e72ef5`.
- Registered main: `43faca94c183cf18b5c30bedaabea5c472e8b16a`.
- Closed producer: `a05ad1042006ac924057699d6e7fde479174846b` /
  `b7a6a9650d85194a51310e46905b322d455c5053`.
- Run: `20260915T013754Z-b4cd78b5-check-rr03-b1-guarded-ba-a707dc45`.
- Operational receipt identity: `01bcf76c58fd253428c5207b925dee6f2f5fc2121006fadd2157df95468bf950`.
- Raw receipt: 7,030 bytes, SHA256 `be0901185850df78c16888330aeeae80b16b1f4744e1850ebae94c8e7b39e9ef`.
- Raw stdout: 8,374 bytes, SHA256 `3077bd0cc6bc699c968cc999236bba9a36a73f387c77cbe1817e7f56d37ae9ec`.
- Raw stderr: 1,673 bytes, SHA256 `14a7265b493ddbe9c61d82d083d37e379b51892fb9823f6ed5924963d72d6149`.

The canonical raw archive is Git-common
`foundation-coordination-v1/research-runtime-v1/runs/<Work>/<Run>/`.
Both streams were read completely and independently byte/hash checked. Native
Spec/Candidate canonical digests, actual argv/environment and all 16 command
source pins authenticated. The sole Candidate inventory entry is the 4,039-byte
focused operational receipt, SHA256
`b9d252a3d57e88fc3f4572d32bcfaa66c2267586e1c6739bfd2f3de8905b3bfe`,
under this Work receipt root, named
`CHECK_RR03_B1_GUARDED_BANK_FORMAL_V1.g0.<Spec>.operational.json`.
The complete producer delta is that receipt, Candidate object and committed
producer handoff `20260915T013930Z-LM-CORE-RIG-handoff-b23f485aa369.json`.
No proof/source postimage changed. No active sessions preceded this review lease.

B1 engineering Decision
`7b0be0adc2fb042f511eea95a4bd34ab2b19283a950e4853eb9273250a586e08`
is the exact accepted dependency; it supplied source admission, not kernel
success. The registered manifest is preserved separately from author-only
manifest commit `f2ebee5a996cdb249dcf83fd0bd6b65e2869455e`. Root reported an
earlier stale-checkout dry preview refused the new dependency before publication
or execution; that administrative report is not an additional compiler result.

## Actual failure and positive subsets

Native command failed exit 1 in 96.689556 seconds, within outer 900 seconds.
Verified COW Mathlib cache recorded 8,113 artifacts. Actual supplemental restore
authenticated/cloned 77 files totaling 15,877,223 logical bytes against manifest
`629efc867749c0271e9df75fe8487be82f947b310a9c0677ad24ecd2a597b256`.
The unchanged rehash/no-build/no-cache EAK preflight returned all targets
up-to-date (8,529 jobs), exit 0. Replayed inherited messages are not fresh B1
compilation. Retrospective, not originally compiler-sealed, supplement provenance
and the historical 12-byte EAK discrepancy remain limitations.

**P0 — Missing complete formal qualification.** The one owned Lean invocation
used `--memory=4096 --threads=1 --stdin`, exited 134, and stderr reports an
uncaught `lean::memory_exception` at `interpreter`. The launcher correctly
failed closed: completed=false, phase=owned_lean_audit, elapsed=21.247478291974403
seconds; no owned B1 axiom messages or success JSON were emitted. Thus none of
the 16 requested audit outcomes can be credited from this invocation. This is
a resource-aborted qualification, not evidence that a mathematical statement
is false or that a particular declaration failed. Buffered silence does not
locate how far elaboration progressed.

**P2 — Resource and localization boundary.** Sampled checker/group peak was
5,584,125,952 bytes, below 6 GiB (6,442,450,944 bytes); native receipt peak
4,898,570,240 bytes is a different measurement, not a whole-tree maximum.
The allocator exception and sampled OS RSS are distinct; no disk-floor or
supervisor-RSS breach was reported. This does not prove a larger threshold
would pass or identify a pathological proof tactic. Static scripts include
simplification over the imported primitive, but the trace singles out no lemma.

Both actual groups were reaped with two separated empty censuses: preflight
1445 exited 0; owned audit 1492 exited 134. No TERM/KILL was sent. The helper
reported cleanup=null; native cleanup/lifecycle error lists are empty, with no
stream truncation. Cooperative census/periodic sampling is not instantaneous
OS confinement. Successful cleanup and cache authentication do not erase the
compiler failure.

## Mathematical review and next-action boundary

Exact source SHA256 `c93576d21cad431040be454301bafc4b8b8fb0d6b74cca8ce65de4bcf01867c3`
and checker SHA256 `b0e260b70846503c89746ca9f1152e0248de3e7d5c620091b94fde799a3ffe77`
are unchanged. All 16 statement/proof candidates and the exact imported EAK
definitions were inspected. The substantive intended bounds/locality/fold
statements use pointwise guarded proposals. Permission cases certify the
declared 2/8/8/0 definition, not efficacy. The identical-cue obstruction fixes
one state and one output; it is not a capacity law or a contradiction between
independent random read tapes. The checker demands 16 unique actual outputs
with only propext, Classical.choice and Quot.sound; none were available here.

**P2 — Scope remains narrow even after any future successful check.** No full
Python-controller, SHA cue map, seen-bit, codec, sampled reader, costs or mission
refinement follows. No stochastic margin, conditional-history success, universal
learning, language/oscillator advantage, hypothesis/rung or registry promotion.
Previously accepted engineering and SH/RR evidence retain their existing tiers.

Recommend a distinct terminal adjudication preserving this exact failure. Any
follow-up should first choose an explicitly bounded diagnostic or resource
amendment, preserving theorem statements and recording progress by declaration
if localization is its purpose; neither is authorized or executed by this
review. Do not infer a specific proof correction from this trace, silently raise
limits, reuse residual time as retry permission, or replace the failed receipt.
There is no partial formal PASS. No source, main, Decision or scientific state
was changed by the reviewer.
