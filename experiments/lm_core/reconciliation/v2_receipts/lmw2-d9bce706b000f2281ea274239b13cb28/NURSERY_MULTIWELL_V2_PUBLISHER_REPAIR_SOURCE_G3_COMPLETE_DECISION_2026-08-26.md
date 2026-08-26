# Nursery Multiwell V2 publisher-repair G3 qualification — complete Decision

Date: 2026-08-26 (America/Vancouver)  
Disposition: **COMPLETE**  
Scope of grant: **credit-false source qualification only**

- Work: `lmw2-d9bce706b000f2281ea274239b13cb28`
- WorkSpec generation 3: `f88813df3af7e26f83820b315f935e6dac21ba8481ad46198ed6a6b9e5827b24`
- Candidate: `71d976c9bb0eb9d8d954a896887627cbb7e3da03d819659898bff58950fb3146`
- Terminal PASS Review: `2f0a0b62f4eb33b606e33daffc8929306ead1c9dba180c5da26c292a1bbf38b2`
- Decision maker: `fresh-v2-publisher-repair-g3-adjudicator`, v2 role `decision_maker`

## Ruling

Generation 3 is complete for its sole rung-0 engineering claim. The exact two
existing source postimages were authenticated without transplant or mutation;
the outer command and unittest children used the pinned isolated runtime; all
34 publisher tests, 29 work-object tests, and 17 source-contract cases passed;
and the exact pre/post cache census remained unchanged. The sealed command
exited zero and emitted its terminal stable PASS record with `credit: false`.

This Decision grants only
`nursery-multiwell-v2-publisher-runtime-receipt-repair-source-only` as a
credit-false source qualification. It does not grant operational publication,
result, scientific, empirical, capability, safety, Nursery, Living Mind,
architecture-rung, source-activation, recovery, fence, or journal authority.

## Exact qualified postimages

The qualification binds only these existing bytes:

1. `scientific_result_publisher.py`: mode `100644`, blob
   `7112317fa15166676b654161b51d7313108bb673`, SHA-256
   `8d2cd70b8042d22b97357acb1f26654d9c5f9b8745abdf8893fbee7bf1e75fd0`,
   188390 bytes.
2. `test_scientific_result_publisher.py`: mode `100644`, blob
   `31fa71e53b972181feddbb03d022b710615da1de`, SHA-256
   `b7b4ba6393f5ed0de82223c264b1c8904a9c2540f35808529380dc37500de5d3`,
   87648 bytes.

The generation-3 Candidate changes only its compact operational receipt. It
does not introduce, activate, or transplant either source postimage.

## Isolated runtime and cache authentication

The qualified runtime is exact CPython 3.12.11 and NumPy 2.2.6 reached through
the pinned `run_exact_python.sh` route. Each unittest child proved isolated
mode, bytecode suppression, and disabled user-site loading. The cache contract
permits only the exact inherited CPython 3.14 control-plane baseline captured
before pinned execution and requires byte-for-byte census equality afterward.
No new, removed, or changed cache entry is qualified or tolerated.

## Exact receipt-pending closure semantics

The source qualification covers the narrow receipt-pending closure semantics
proved by the exact suites: after immutable RunReceipt publication, the
canonical projection is `receipt_submitted` with the sole blocker
`missing_review:result`. Normal and orphan-recovery paths require the same exact
result-Review handoff before any later disposition. This is source-level
qualification of a fail-closed transition; no RunReceipt, result Review,
recovery, or scientific result is published by this Work.

## Correction lineage preserved

Completion closes generation 3 without erasing the prior scars:

- generation 0 FATAL Review
  `23e204a6495f46576edaf8d68623695b97870348d00ab1dd61c67a94c6e6d941`
  and corrected Decision
  `fb87bb4c9f20ea8f8b6e2114bc23cf837b95e2f9b7943d416638b363349fa55a`;
- generation 1 FATAL Review
  `c8db73d8e3cb47f6155accc02216d56f51ad1de3c59c1173e1940646ffbc4975`
  and corrected Decision
  `44229469f3de1575811bf481aadce5fd7e625745d86113adb609837c3b0ff3b5`;
- generation 2 FATAL Review
  `64e58005fadf9ec5fcf2e330cc8e23a8b83c4d89de1c3f1a8dbaf05eb2665699`
  and corrected Decision
  `62d1bda8d67b24e0da2b3f2508f80c6c68f86a8f0a02a866652e6d26adfcde58`.

This complete Decision has no correction or supersession edge. Its integration
identity is exactly the generation-3 Candidate commit and tree.

## Static custody boundary

This adjudication consumed only clean canonical Git objects, exact source and
cache identities, the sealed operational evidence, and the terminal PASS
Review. It performed no checker, test, recovery, scheduler, scientific command,
fence operation, journal mutation, renderer, or legacy handoff. Custody closes
with this report and its single v2 Decision.
