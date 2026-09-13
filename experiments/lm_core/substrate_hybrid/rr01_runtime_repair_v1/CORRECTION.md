# RR01 runtime engineering g1 — signed UID representation only

Unverified source correction, 2026-09-13. No corrected test execution, real
donor restoration or formal proof is reported here. Architecture unassigned;
LMHYP-0043 instrument only, maximum rung 0, no scientific or hypothesis credit.

## Preserved failure and exact authority

Work `lmw2-b7f7d592ec7f071aeb092b9ae708c777` generation 0 Spec
`e673a2cfff6143f8ee9e3160d87c05702d3fbd732a5e080f2d0946e27fb539c7`, Candidate
`57d37b2cee5972036ad42af562e34becf24f06dbffc035a642030b225a2ff47e`, run
`20260913T175208Z-e708c777-qualify-rr01-cache-runti-45859a80` failed at the
initial process-census preflight before any of its 41 fixtures ran. Exit 1;
33.524167 seconds including custody; stdout empty; stderr 1486 bytes, SHA256
`f63a6886347f47fd6ad682815f4b7519a954be4d263039e0f9af15e522502785`.
The offending original row was not saved. A later read-only coordinator census
observed `44559 44559 -2 3136 Ss`; this is evidence of the signed-UID parser
incompatibility, not proof of the particular rejected original row.

Independent SOFTWARE FATAL
`ce8c511678c2d0d47a0be8af442df5da07a72330a85748212217f48570fcf334` and distinct
CORRECTED Decision
`136798b2a9c5ea7e03901d9f97d8b40cd30a6f8c5d6d9e155d2fb1518ca79be4` deny g0
qualification and authorize only this three-path correction and one same-Work
generation-1 complete-suite recheck. Both reports, native objects, source blobs,
raw/focused receipts and closed custody remain immutable.

## Exact change and static checks

Only `process_control.py` UID-column parsing changes: accept decimal signed or
unsigned representations in [-2147483648, 4294967295], range-check, then normalize
with `uid & 0xffffffff`. Preserve all rows and strict PID/PGID/RSS and process
state parsing; duplicate/missing-self/malformed census rejection and ownership
checks before signaling are unchanged. Invalid parser rows now include the
numeric/state row in the diagnostic, not process commands or environment data.
No absolute-value conversion, discarded negative/foreign rows, ignored census,
signal-permission relaxation, budget, scheduling, cleanup or retry change.

`test_runtime.py` adds exactly two regression methods with signed/unsigned
equivalence, valid boundaries, malformed/out-of-range UID rejection, negative
PID/PGID/RSS rejection and foreign-UID no-signal assertions. AST comparison
verified every one of the 41 prior test methods is unchanged; 43 methods now
exist, including the same six real tiny child fixtures. AST parsing is static
preparation, not test execution or qualification.

Corrected source SHA256s:

- `process_control.py`: `389b360e43004aecaa90b2a00a35f48f5e50c1abf6b40e3406a227f5801823ee`
- `test_runtime.py`: `249165174d105b963f8d73b6b24b4b90c8024062f473a0eb513ef9ea56653666`

This additive document's hash is bound by the generation-1 exact command.
`PLAN.md`, original `engineering_manifest.json`, `cache.py`,
`cache_manifest.json`, `formal_check.py`, the theorem and old auditor/helper,
both old BLOCKED Works, three prior formal failures, and every benchmark/model
and source artifact outside these three paths remain byte-identical.

## One remaining engineering recheck

Publish generation 1 of the same Work, display/question/command ID, dependency,
roles, environment, scope and controls, bound to the actual CORRECTED Decision.
Retain all original command pins except these two corrected sources; add this
document's pin. Keep the original concise manifest as g0 history. Invoke the
complete `test_runtime.main()` once through native researchctl, at most 146
seconds, 16 MiB per stream and 20 GiB disk floor. Conservatively,
33.524167 + 146 = 179.524167 seconds is below the original aggregate 180 seconds.
One final independent SOFTWARE recheck and distinct terminal Decision remain;
no further correction, fixture run, review reset or automatic retry is granted.
All caches/roots used by engineering fixtures are synthetic; no real donor
restore, Lake/Lean, sampler, model, old benchmark rerun or rescore is allowed.

The one separately user-approved formal pass remains unspent and requires
accepted engineering plus its own prospective registration. PLAN's proposed
1830-second broker ceiling is not authorized. The future frozen caller may
select existing `Budget(seconds=1770)` within an outer 1800-second maximum,
reserving cleanup time. The unchanged wrapper's printed `seconds_limit:1800`
is its nominal maximum, not the selected 1770-second constructor value. No
proof, source, donor, resource or attempt-budget expansion follows from this
correction. Preserve all conditional premises, retrospective cache/toolchain
provenance, unexplained EAK binary mismatch, cooperative-process limitations,
unverified relocation, strongest-null ties and all scientific claim ceilings.
