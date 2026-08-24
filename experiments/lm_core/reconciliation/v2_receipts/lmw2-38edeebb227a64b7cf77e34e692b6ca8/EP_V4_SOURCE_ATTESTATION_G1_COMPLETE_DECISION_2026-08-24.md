# EP V4 source attestation generation 1 — Decision

Date: 2026-08-24 (America/Vancouver)  
Disposition: **COMPLETE**, at rung 0 only

## Ruling

The exact sealed generation-1 evidence supports only static source custody for
the frozen EP V4 noncircular authorization-source surface. This Decision grants
the exact WorkSpec claim at rung 0 and nothing else. It grants no envelope,
execution readiness, execution, nonce reveal, seed use, lease, output, RNG,
RunReceipt, result, scientific finding, integration credit, architecture,
Nursery, device, capability, or safety credit.

## Exact causal chain

- Work: `lmw2-38edeebb227a64b7cf77e34e692b6ca8`
- WorkSpec generation 1: `7ff6c7c86974b4f28b3d3866c20fc0863f1697088b7c951ef8657f972b221619`
- Candidate: `d6d4d5bd3916a8921b1665954e438650f50652ed41c6fbcaf0c4375afec17353`
- Software Review: `b54246c17f44276d4d14634080fcfb4959237cea12b830907a02d954dedb9abf`, PASS with no punches
- Candidate commit/tree: `6f4ce42a20d0125f0cc146ca093b5c228d092eb8` / `f6916cf2ff57be7b77dbd8a8bbc426b10942bfc6`
- Exact reviewed integration tip/tree: `11f84869b0684511032e26a9fe76c4f292f4734d` / `2a5b370403adf61d650bfe52064af10548379421`

## Frozen claim and scope

The sole granted claim is
`two-slot-ep-v4-noncircular-authorization-source-successor-only`, at rung 0.
Its narrowed and credited scope equals the generation-1 WorkSpec scope exactly.
The write surface contains the receipt root and all four required source paths:

1. `experiments/lm_core/reconciliation/v2_receipts/lmw2-38edeebb227a64b7cf77e34e692b6ca8`
2. `experiments/lm_core/two_slot_delay_covariance_v4/README.md`
3. `experiments/lm_core/two_slot_delay_covariance_v4/common.py`
4. `experiments/lm_core/two_slot_delay_covariance_v4/execution_authorization.schema.json`
5. `experiments/lm_core/two_slot_delay_covariance_v4/tests/test_v4_runner.py`

The PASS Review binds the exact corrected premise, current source blobs, passed
sealed receipt, single-path Candidate inventory, failed-generation correction
lineage, scientific-007 blocked boundary, and continued separation from the
quarantined poison lane. No focused test or scientific execution was rerun.

## Boundary

This is credit-false static source custody only. The Decision has no correction
or supersession edge. Its integration target binds the exact reviewed tip, but
that binding grants no integration credit or downstream execution authority.
The scientific-007 Work remains blocked, nonce-burned, credit-false, and
retry-forbidden.

The adjudication was static. It invoked no registered command, test, validator,
strict check, render, readiness path, recovery, or scientific execution. It did
not access or emit raw diagnostics, raw argv, raw environment, nonce material,
or a nonce reveal. Canonical settlement remains the responsibility of a
distinct integrator. No legacy handoff is emitted.
