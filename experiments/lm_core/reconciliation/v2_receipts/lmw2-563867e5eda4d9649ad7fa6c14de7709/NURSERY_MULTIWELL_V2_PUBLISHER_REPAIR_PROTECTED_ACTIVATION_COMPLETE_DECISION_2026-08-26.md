# Nursery Multiwell V2 publisher-repair protected activation — complete Decision

Date: 2026-08-26 (America/Vancouver)  
Disposition: **COMPLETE**  
Scope of grant: **protected operational activation only**

- Work: `lmw2-563867e5eda4d9649ad7fa6c14de7709`
- WorkSpec: `6ddc466eb0e24a28df8fdd63adf859044b24d819350d4367b2631272cd776081`
- Candidate: `cbfea888fa690c1c7a7cb12b74c6f7cca7ccb40c53c29f85b96c9dc4ef099fc4`
- Terminal PASS Review: `ccfe1d8fdd47bfd90eae04e018556837f20ff1ae574ddd41e786b856a94825e3`
- Source qualification Decision: `33db6f6ae606f7b4d4d04a3c49baaf90fcd93d2845b1b85bbd0f9716c1ebf5bc`
- Decision maker: `fresh-v2-publisher-protected-activation-adjudicator`, v2 role `decision_maker`

## Ruling

The Work is complete for its sole rung-0 protected-source activation claim.
The exact two already-qualified postimages remain unchanged; the Candidate is
receipt-only; the pinned isolated runtime and full 80-case regression contract
passed; and two inert dispatch probes proved exact publish/recover parity
without invoking either real operation.

This Decision grants only
`nursery-multiwell-v2-publisher-repair-protected-source-activation-only` for
the exact bytes and authenticated dispatch boundary below. It does not perform
publication or recovery, does not access preserved evidence, and does not
grant result, scientific, empirical, capability, safety, Nursery, Living Mind,
architecture-rung, fence, or journal credit or authority.

## Exact activated postimages

Protected operational activation is limited to:

1. `scientific_result_publisher.py`: mode `100644`, blob
   `7112317fa15166676b654161b51d7313108bb673`, SHA-256
   `8d2cd70b8042d22b97357acb1f26654d9c5f9b8745abdf8893fbee7bf1e75fd0`,
   188390 bytes.
2. `test_scientific_result_publisher.py`: mode `100644`, blob
   `31fa71e53b972181feddbb03d022b710615da1de`, SHA-256
   `b7b4ba6393f5ed0de82223c264b1c8904a9c2540f35808529380dc37500de5d3`,
   87648 bytes.

Any byte, blob, mode, or size change exits this activation boundary and
requires separate source qualification and activation authority.

## Pinned publish/recover dispatch parity

Both future routes are activated only through authenticated
`run_exact_python.sh` isolated `research_runtime` dispatch. The two inert probes
proved one keyword-only call on each route with the same five forwarded fields:
`coord_home`, `publisher_actor`, `repo_root`, `run_id`, and `work_id`.

The source contract additionally binds `recover_result` to the single
`publish_result(..., recover=True)` delegation and requires runtime
authentication before the guarded mutation block. This is parity of protected
dispatch custody, not permission to skip any publish or recovery guard.

## One-shot recovery remains separate

Actual publish and actual recovery were both false. Recovery, preserved-run
access, fence mutation, journal mutation, scientific execution, seed access,
scientific-result publication, and source transplant were all false. Future
recovery remains a distinct one-shot operation requiring its own exact run,
actor, state, and recovery authority. This Decision neither spends that shot
nor converts activation into recovery permission.

The activated source must retain the fail-closed `receipt_submitted` closure:
the sole blocker remains `missing_review:result`, and normal and orphan paths
require the same exact result-Review handoff.

## Dependency and integration boundary

The exact dependency on source Decision
`33db6f6ae606f7b4d4d04a3c49baaf90fcd93d2845b1b85bbd0f9716c1ebf5bc`
is preserved. That Decision qualifies the exact source bytes but grants no
activation; this Decision supplies only the separately reviewed protected
activation layer.

Integration is exactly the receipt-only activation Candidate commit and tree.
There is no correction or supersession edge.

## Static custody boundary

This adjudication consumed only clean canonical Git objects, exact source and
cache identities, the source Decision, sealed operational evidence, and the
terminal PASS Review. It performed no checker, test, recovery, scheduler,
scientific command, fence operation, journal mutation, renderer, or legacy
handoff. Custody closes with this report and its single v2 Decision.
