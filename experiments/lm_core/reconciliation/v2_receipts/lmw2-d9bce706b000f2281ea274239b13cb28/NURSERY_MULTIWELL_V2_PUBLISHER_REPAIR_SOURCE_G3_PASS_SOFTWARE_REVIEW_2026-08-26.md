# Nursery Multiwell V2 publisher-repair G3 source qualification software Review

Verdict: **PASS**  
Review kind: `software`  
Reviewer: `fresh-lm-core-software-referee` / `software_reviewer`

## Exact target and static method

This is an independent static Review of Work
`lmw2-d9bce706b000f2281ea274239b13cb28`, generation-3 WorkSpec
`f88813df3af7e26f83820b315f935e6dac21ba8481ad46198ed6a6b9e5827b24`,
and Candidate
`71d976c9bb0eb9d8d954a896887627cbb7e3da03d819659898bff58950fb3146`.
The Candidate was published at commit
`15356360733e1aec11f393d0719933dacfc0b003`; the closed run branch
`codex/run-9b13cb28-20260826t181541z-feafabcf` ends at
`fc5836fb12bf7315929c4a598101458fea84e2ce`, tree
`5f3786277faa1332ac3b6fec6fc211197160cacd`.

The Review read only sealed governance objects, exact Git and cache identities,
the focused operational receipt, and the immutable runtime receipt and streams.
It did not rerun a test, checker, recovery path, publisher operation, or
scientific command, and it did not mutate `main`.

## Receipt-only Candidate and exact source already on main

The generation-3 Candidate commit
`0b9bfb1a1b816b80fa107f2337d78f8a4d375adf`, tree
`3421bcbc2e4b4cf562aef5583598f120ae4802f0`, has exact clean main parent
`44cbd078b42c34bedb8fbc5ac37bfc497215d7c6`, tree
`7beff67e8a5b4d25f3d83fde395ba6b3d57de351`.

It changes exactly one path, its compact operational receipt:

`experiments/lm_core/reconciliation/v2_receipts/lmw2-d9bce706b000f2281ea274239b13cb28/QUALIFY_NURSERY_MULTIWELL_V2_PUBLISHER_REPAIR_SOURCE_G3.operational.json`
— added, mode `100644`, 11354 bytes, blob
`98e10f28b2b45afc765f5beb72f9810d10288784`, SHA-256
`f15f3c525a77fe94f83e6c618d158aa55e53dfed5c0baf4a296bc7e214cffec1`.

There is no source transplant in G3. Both source paths were already on clean
main and remain exact at the Candidate commit, matching donor
`8a7dd94703b333e799c24fc56d036d79a21d763b`:

- `scientific_result_publisher.py`: mode `100644`, 188390 bytes, blob
  `7112317fa15166676b654161b51d7313108bb673`, SHA-256
  `8d2cd70b8042d22b97357acb1f26654d9c5f9b8745abdf8893fbee7bf1e75fd0`;
- `test_scientific_result_publisher.py`: mode `100644`, 87648 bytes, blob
  `31fa71e53b972181feddbb03d022b710615da1de`, SHA-256
  `b7b4ba6393f5ed0de82223c264b1c8904a9c2540f35808529380dc37500de5d3`.

The compact donor inventory SHA-256 is the frozen
`67a649f2e024e9515f0d751fe4b31b38a96231c18ade78333e96e6a6002e1ed3`.

## Sealed receipt and exact 80-case PASS

The immutable runtime receipt carries sealed digest
`bc30625fc51d05e64cf73948d6590f7f66bf2672b24ec1a53c1e1bf3de06f495`.
The complete 13906-byte receipt file has SHA-256
`6b14f0a905347ee1b177cc6d4d85df8e5f51e7046f5f6ab3d4917c8c7e2753bb`.
It binds exit code `0`, passed outcome, duration `126.996438` seconds, no
signal or timeout, `credit: false`, exact Candidate/publication seals, clean
activity/handoff cleanup with no lifecycle error, and complete streams.

The 197-byte stderr, SHA-256
`023120d927ff7d6681a5ec1441bc7705aa6fa368fb4404306818f76739a32d0a`,
records publisher `34` tests `OK` and work-object `29` tests `OK`. The
1494-byte stdout, SHA-256
`c2aa70eb3c70660b65f91a65fea0a9571cad492a311004f1e17a8798a3f4f2c0`,
is the terminal stable PASS record. It binds the V2 source contract's `17`
focused tests, total `80`, exact current postimages, receipt-only Candidate,
and internal elapsed time `26.274479` seconds within the 240-second wall.

## Runtime authentication and receipt-pending semantics

The expected and actual environment digests both equal
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`.
The outer command and every child route through `run_exact_python.sh`, which
authenticates CPython 3.12.11 and NumPy 2.2.6. Each unittest bootstrap also
asserts `sys.flags.isolated == 1`, `dont_write_bytecode == 1`, and
`no_user_site == 1` before loading tests.

Because the exact two source blobs above were the tested bytes, the 34-test
publisher PASS includes:

- ambient/shadow runtime rejection;
- canonical `receipt_submitted` projection only with blocker
  `missing_review:result`;
- the same exact result-Review handoff requirement for the normal and orphaned
  receipt paths.

The 29-test work-object PASS independently exercises the scientific stage table
through `receipt_submitted`. This qualifies the narrow source semantics; it does
not publish a scientific result or grant result credit.

## Unchanged fail-closed cache census

G3 takes the exact census before the pinned suites, permits only the inherited
`command_center/__pycache__` directory and files matching
`*.cpython-314.pyc`, then requires byte-for-byte census equality after all
suites. The sealed PASS record binds four baseline entries, policy
`preexisting-command-center-cpython-314-only`, unchanged census, and census
SHA-256
`3a2b7d1ad7acc6e872559d8354895ad52a21c52433a33d49ee7e50c481f7e0af`.

Independent reconstruction from the exact run worktree yields the same four
entries: one mode-493 directory plus three mode-420 files (`__init__`,
`work_objects`, and `work_slots`), with exact bytes and SHA-256 identities.
No `cpython-312` or other additional cache appears, and no entry changed.

## Correction lineage is closed, not erased

The WorkSpec predecessor chain is exact: G3 `f88813df…` → G2 `02c13ba0…` →
G1 `63d250e9…` → G0 `3adc634d…`. Each failed generation remains bound to its
terminal FATAL Review and corrected Decision:

- G0 Review `23e204a6495f46576edaf8d68623695b97870348d00ab1dd61c67a94c6e6d941`,
  Decision `fb87bb4c9f20ea8f8b6e2114bc23cf837b95e2f9b7943d416638b363349fa55a`;
- G1 Review `c8db73d8e3cb47f6155accc02216d56f51ad1de3c59c1173e1940646ffbc4975`,
  Decision `44229469f3de1575811bf481aadce5fd7e625745d86113adb609837c3b0ff3b5`;
- G2 Review `64e58005fadf9ec5fcf2e330cc8e23a8b83c4d89de1c3f1a8dbaf05eb2665699`,
  Decision `62d1bda8d67b24e0da2b3f2508f80c6c68f86a8f0a02a866652e6d26adfcde58`.

The PASS does not overwrite those scars; it demonstrates the registered G3
corrections against their exact failure boundaries.

## No operational or scientific widening

The terminal PASS record explicitly binds all of the following false:
scientific execution, scientific seed access, preserved run-corpus access,
recovery, scientific-result publication, fence mutation, journal mutation,
source activation, source transplant, and credit.

## Disposition

**PASS.** The exact G3 Candidate satisfies the generation-3 WorkSpec's narrow,
credit-false engineering source-qualification claim. This Review grants no
science, result, capability, Nursery, Living Mind, safety, architecture-rung,
source-activation, or operational-publication authority. A distinct Decision
remains required; this Review stops before Decision.

