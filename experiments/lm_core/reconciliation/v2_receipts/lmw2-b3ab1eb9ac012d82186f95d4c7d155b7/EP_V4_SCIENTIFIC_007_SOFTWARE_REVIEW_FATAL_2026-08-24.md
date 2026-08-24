# EP V4 scientific 007 terminal software Review

Verdict: **FATAL**  
Review kind: `software`  
Reviewer: `fresh-ep-v4-scientific-007-software-referee` / `software_reviewer`

## Exact target and method

This is an independent terminal static review of Work
`lmw2-b3ab1eb9ac012d82186f95d4c7d155b7`, WorkSpec
`1333dcf8a44f688e7501a080a56c7225054fd61ed85e707dd94cfaa40739e030`,
and Candidate
`af619c3b4a1aca37099fe5284ec507cd3cac68ec76479d8d241c2ae63ec85bf4`.
The exact archived producer tip is
`5c7573d5214e079fb13453a02afa73b7659598a0`, tree
`44d2922cdbaa5801481d7bda012bcf8d2c6bf4b9`; the Candidate seals
prepublication commit `550370eabac00f1a0c92eb0f2560e3a82b20f65a`, tree
`54315a7131095b09b3b04728ab4dfde3deddc1be`.

The review inspected only committed governance objects, the failed Candidate,
its hashed operational receipt metadata, and the already-reported credential
exposure incident. It did not rerun the exact command, any test, validator,
strict check, render, readiness path, or scientific execution. It did not read,
reconstruct, or disclose the nonce/reveal, raw diagnostic streams, process
arguments, process environments, or command lines.

## P0 punch 1 — envelope 007 lacks the frozen authorization-source grant

Envelope `EP_V4_ENGINEERING_AUTHORITY_007` binds source Decision
`8399763b77dbd51cbf3cc1e690b2fdbadb80a41c0b4d621ff78e085cccf78aff`.
That Decision grants claim
`two-slot-ep-v4-policy-bound-router-adapter-source-successor-only`, not the
frozen required claim
`two-slot-ep-v4-noncircular-authorization-source-successor-only`.

Its grant write scope contains the receipt root, `common.py`, and
`tests/test_v4_runner.py`; it omits both
`experiments/lm_core/two_slot_delay_covariance_v4/README.md` and
`experiments/lm_core/two_slot_delay_covariance_v4/execution_authorization.schema.json`.
The frozen source validator requires one exact grant for the frozen claim whose
write scope includes all four authorization artifacts: README, common, schema,
and test. Therefore this envelope cannot satisfy the source-successor contract,
and scientific 007 cannot reach `execution_ready`.

The failed Candidate is honest evidence of that gate refusal: it contains only
one failed operational receipt, with exit code `2`, empty stdout, and no
scientific postimage. Failure evidence does not confer launch authority.

## P0 punch 2 — launch credential exposed and burned

The launch nonce for scientific 007 was exposed in an internal process-health
transcript. A bearer credential that has crossed into transcript storage is no
longer private, irrespective of whether the repository itself contains the
reveal. The nonce is therefore burned and scientific use of Work 007 is
irrecoverably unsafe. This Review records only the exposure fact; it does not
repeat or derive the credential.

## No scientific custody or output

Static path inspection at the exact archived tip finds no scientific-007 lease,
no result/output directory, no RunReceipt, and no scientific Candidate
postimage. The failed receipt and Candidate inventory establish that execution
stopped before lease custody, output creation, or scientific RNG use.

## Disposition

**FATAL.** Preserve Work 007, its failed Candidate, receipt, terminal handoff,
and this Review as immutable scars. Zero retry: do not execute, recover, or
republish this Work, and do not reuse its burned nonce. Grant no execution,
result, empirical, scientific, architecture, capability, or integration credit.
This reviewer creates no successor authority or successor scientific Work.
