# FORMAL RELEASE LEGACY CUTOVER EMERGENCY REPAIR — FRESH SOFTWARE REVIEW (2026-08-13)

**Verdict: PASS**

Exact reviewed candidate: `b271313272302a3bceab500befec5b8d268700df`  
Source and tests: `ce2df2c576bdc3fb6a8266ce9ade75518a9024a3`  
Source parent: `9856215833683fd9a2a3ec1be9c0e8ff48acc148`  
Builder handoff: `20260813T113225Z-LM-CORE-RIG-handoff-8d04def35fee`  
Reviewer: `fresh-lm-core-software-referee`  
Session: `20260813T113416Z-fresh-lm-core-software-referee-945652c2`

This is a creditless controller-incident review. It grants no theorem,
experiment, evidence, integration, capability, promotion, or Living Mind rung
credit. There is deliberately no work-item adjudication because the defect
prevented the scheduler and claim surfaces from replaying their own authority
bus before an emergency work row could be registered.

## Scope and custody finding

The normal registered-work lifecycle was unavailable, not merely skipped for
convenience. The source session started from exact convergence `9856215`, used
the packet-assigned `codex-sol` integrator identity, and limited its write scope
to `foundationctl`, `tests/test_foundationctl.py`, and `program/events`. Its
recovery note names the catch-22. The source commit changes only the first two
paths; the candidate tip adds only the immutable handoff event.

This narrowly justifies the incident patch. It does **not** create a general
permission to work without a registered claim. The incident still needs a
retrospective, creditless lifecycle binding after this repair restores the
steward. No adjudication is possible or claimed in this review because no work
row exists.

## Load-bearing repair

The prior reviewed candidate validated `provider` and `model` before computing
the immutable-cutover exception. Every lawful pre-cutover event lacks those
post-cutover fields, so real journal replay died at the frozen
`LMFORMAL-0002` operation `07ee1bf4...`.

The repair computes `legacy_bindingless_submission` from exactly the sealed
manifest tuple `(event id, event content SHA-256, work id)` and the absence of
`formal_submission`, then bypasses only the provider/model comparison for that
exact class. The ordinary binding-shape and durable-authority validators remain
behind the same exact exception. No status, operation-id, work-id, prefix, or
provider/model heuristic was introduced.

I compared the abstract syntax of the six shared policy functions across the
source parent and candidate. All are unchanged:

- `formal_release_binding_policy`
- `formal_release_event_binding_errors`
- `living_mind_formal_submission_binding_errors`
- `formal_submission_event_causal_errors`
- `durable_formal_request_authority_errors`
- `complete_formal_submission_authority_errors`

The immutable cutover manifest is also byte-unchanged and remains SHA-256
`a80d493b6bcdef32d9778e7a54b71068033d690cd831fb9088fe472f643404a4`.

## Independent adversarial results

I invoked repository replay against the unchanged real coordination bus, not a
builder summary. The candidate returns exactly 42 submitted reservations and
exactly all nine frozen rows `LMFORMAL-0001` through `LMFORMAL-0009`. Executing
the parent implementation over the same bus reproduces the red control at
operation `07ee1bf4...` with `release journal bindings disagree`.

Seventeen focused tests pass, covering:

- the copied real 42-operation bus and all nine cutover rows;
- ordinary sealed complete submission;
- paused, blocked, and failed negative releases;
- forbidden bindings on negative releases and invalid status/queue tuples;
- the fully resealed `LMFORMAL-0012` request transplanted into
  `LMFORMAL-0011`;
- actor, provider, model, session, work, claim, execution, and packet identity
  transplants;
- authority-commit and context transplants;
- missing exact Git introduction;
- cutover mutation, cutover advancement, and unknown formal events.

I added one uncommitted diagnostic attack in a temporary directory: retain the
real legacy `LMFORMAL-0002` work id, alter its summary, and reseal the event,
claim, recovery digests, and request digest. It is rejected. Thus a legacy
work id alone cannot enter the exception; the exact manifest event/content/work
tuple is load-bearing.

`foundationctl check --strict` passes at 30 claims, 19 packets, 909 events,
18 organs, and 292 Lean nodes. `git diff --check` passes. The source diff is
13 changed lines in `foundationctl` plus the 101-line frozen-bus regression in
`tests/test_foundationctl.py`; no formal science, Lean, evidence, registry,
cutover, generated view, claim, architecture, adapter, or credit path changed.

## Residual boundary

The real-bus regression is deliberately a compatibility fixture over the
frozen 42 operation IDs. It is not a claim that all future journal growth must
remain at 42. The production replay itself was also checked and currently
returns those same 42 reservations.

The PASS is therefore narrow: restore exact immutable-cutover replay while
retaining the already-repaired prospective authority boundary. The next lawful
step is retrospective incident registration/binding through the restored
steward, followed by ordinary registered work for any further controller
change. No science or capability action is authorized here.
