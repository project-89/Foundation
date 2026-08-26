# Nursery Multiwell V2 publisher-repair G1 qualification — corrected Decision

Date: 2026-08-26 (America/Vancouver)  
Disposition: **CORRECTED**  
Credit: **denied**

- Work: `lmw2-d9bce706b000f2281ea274239b13cb28`
- WorkSpec generation 1: `63d250e9c77db48c9727e57b3fbb2fa06f66715d46465c3938fdd527cbca9f28`
- Failed Candidate: `eadd5fa57150d831668b3c9cf3967b78126d012bc91d88c865bf8974d5fdb50f`
- Terminal FATAL Review: `c8db73d8e3cb47f6155accc02216d56f51ad1de3c59c1173e1940646ffbc4975`
- Decision maker: `fresh-v2-publisher-repair-g1-adjudicator`, v2 role `decision_maker`

## Ruling

Generation 1 is terminally FATAL and earns no qualification or source credit.
Its corrected isolated unittest routing never ran because the registered
command first demanded an empty historical donor-path diff from stale authority
`5d221b6bea72de6dacb4180317595a3288f8409e` to current `HEAD`. The corrected
lineage legitimately contains the generation-0 commit that installed the exact
donor postimages, so this historical no-change assertion rejected correct
present bytes before either isolated unittest suite or the 17-test source
contract executed.

This Decision authorizes generation 2 for one correction only: remove the
stale `diff AUTH HEAD paths empty` and related historical no-change predicate,
and replace it with exact authentication of each current donor postimage by
Git blob, SHA-256, mode, and byte size. Generation 2 must then perform
receipt-only qualification execution. It may not restore, rewrite, stage, or
otherwise mutate either donor source path.

## Exact current identities

Generation 2 must authenticate and preserve:

1. `scientific_result_publisher.py`: mode `100644`, blob
   `7112317fa15166676b654161b51d7313108bb673`, SHA-256
   `8d2cd70b8042d22b97357acb1f26654d9c5f9b8745abdf8893fbee7bf1e75fd0`,
   188390 bytes.
2. `test_scientific_result_publisher.py`: mode `100644`, blob
   `31fa71e53b972181feddbb03d022b710615da1de`, SHA-256
   `b7b4ba6393f5ed0de82223c264b1c8904a9c2540f35808529380dc37500de5d3`,
   87648 bytes.

These identities already hold at both the generation-1 Candidate parent and
Candidate commit. Their historical installation is not a defect; current
identity is the safety predicate.

## Frozen generation-2 envelope

Apart from the stale-precondition replacement, generation 2 must preserve
generation 1 exactly:

- isolated routing of the 34-test and 29-test unittest suites through the
  pinned `experiments/lm_core/run_exact_python.sh` bootstrap with the required
  `-I -B` interpreter boundary;
- the unchanged 17-test source-contract wrapper and exact 80-test composition;
- both source postimages and all test bytes;
- both dependencies, authority and donor identities, compact inventory,
  registered read/write scope, role and actor separations, environment binding,
  claim ceiling, and focused-receipt boundary;
- the 240-second wall timeout and every no-science, no-recovery,
  no-publisher-operation, no-result, no-fence, and no-journal-mutation
  prohibition.

The generation-2 Candidate and execution may change only its compact receipt.
No tracked source or test path may differ from the authenticated current
postimages.

## Credit and integration boundary

The sole claim
`nursery-multiwell-v2-publisher-runtime-receipt-repair-source-only` is denied
for generation 1. No source, execution, recovery, result, scientific,
empirical, capability, safety, Nursery, Living Mind, integration, or
architecture-rung credit is granted. Integration commit and tree are null.
There is one correction edge to generation 2 and no supersession edge.

The Decision narrows authority to the immutable Work receipt root only. The
failed generation-1 Candidate and receipt remain immutable scars.

## Static custody boundary

This adjudication consumed only clean canonical Git objects, exact current
file identities, the focused receipt identity, and the terminal FATAL Review.
It performed no checker, test, recovery, scheduler, scientific command, fence
operation, journal mutation, renderer, or legacy handoff. Custody closes with
this report and its single v2 Decision.
