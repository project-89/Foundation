# EP V4 scientific 009 — terminal blocked Decision

Date: 2026-08-24 (America/Vancouver)  
Disposition: **BLOCKED**  
Credit: **false**

- Work: `lmw2-9e6b3786425268be64b74464e21141d5`
- WorkSpec: `171d647ebfa3f249cb19e22147ec6073dad472de0a61bdae3ff1d1488d575f1b`
- Candidate: `56e766e7a88c34adec374d5cf0a6c205d89377b03527e370fc79b68770ca39e6`
- PASS contract Review: `0250d9c0f925fd5a2d2b92d5d824cd9c690ce5559e6c7191727ad86d7f3485e4`
- PASS software Review: `028eb0b38acb797e56f32c91be84a92a0362e0564f6182053e369d9ae5d38a56`
- PASS prereg Review: `913dce9076f2232a631c1e2622f97100aa9b411e52567b26abf336037998b532`
- FATAL software Review: `d95750fbb8b788df89965ae9724081dfc1114f251b444f2289893cf5c5a061b4`
- Decision maker: `fresh-ep-v4-009-terminal-adjudicator`, v2 role `decision_maker`

## Ruling

The exact Candidate is terminally blocked. The independent FATAL software
Review proves a deterministic pre-dispatch scheduler refusal: the required
explicit acknowledgement for the singleton dormant-grandfather intersection
was absent from the sole governed invocation. That one run call was spent
without executor dispatch. The protocol denies retry authority, so another
invocation would convert a preregistered one-call experiment into an adaptive
second attempt.

The exact terminal reason is: missing explicit singleton dormant-grandfather
acknowledgement, one run call spent, execution/lease/output/RNG/RunReceipt
false, retry false.

## PASS/FATAL coexistence

All four applicable terminal Reviews remain causally visible and are consumed
by this Decision.

1. The PASS contract Review remains a qualification-only finding about the
   frozen Candidate contract.
2. The PASS software Review remains a qualification-only finding about the
   frozen Candidate software surface.
3. The PASS prereg Review remains a qualification-only finding about the
   frozen preregistration surface.
4. The later FATAL software Review is the terminal blocker for this spent
   scientific Work.

The three PASS Reviews are not revoked or rewritten, but they confer no
execution credit, retry credit, scientific credit, lease credit, output
credit, RNG credit, or RunReceipt credit. Qualification cannot manufacture a
dispatch that never happened and cannot revive a spent one-call boundary. The
later FATAL Review therefore controls the disposition without erasing the
earlier qualification history.

## Terminal boundary

This Decision denies the sole claim
`two-slot-delay-covariance-v4-scientific-execution-v2`. It grants no credit.
Integration commit and tree are null. Correction and supersession edges are
empty. Scientific execution, lease creation, output creation, RNG consumption,
and RunReceipt publication are false. Retry is false.

The narrowed read/write scope is exactly the immutable receipt root
`experiments/lm_core/reconciliation/v2_receipts/lmw2-9e6b3786425268be64b74464e21141d5`.
No broader source or execution surface is accepted by this adjudication.

## Static custody boundary

This ruling consumed only the clean canonical Git authority and the four
applicable terminal Review objects. It performed no test, scheduler call,
strict check, renderer, preflight, scientific execution, recovery, or legacy
handoff. It did not access or emit private launch material, command arguments,
environment, receipt payloads, process output, or protected basenames. The
failed off-authority publication lanes are not causal inputs and are not
incorporated by this report or Decision.
