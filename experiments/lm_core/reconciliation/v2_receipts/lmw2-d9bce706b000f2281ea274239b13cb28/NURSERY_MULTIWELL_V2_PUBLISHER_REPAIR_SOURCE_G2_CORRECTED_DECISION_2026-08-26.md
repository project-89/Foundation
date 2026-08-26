# Nursery Multiwell V2 publisher-repair G2 qualification — corrected Decision

Date: 2026-08-26 (America/Vancouver)  
Disposition: **CORRECTED**  
Credit: **denied**

- Work: `lmw2-d9bce706b000f2281ea274239b13cb28`
- WorkSpec generation 2: `02c13ba044a76855b8f53fb72dc16f8582001f619ba7c231dd1aa999e77ec2ac`
- Failed Candidate: `c32f20b5431dd011d9b4019ba1b4bc25810463ae6f8590780bf8be10df99db04`
- Terminal FATAL Review: `64e58005fadf9ec5fcf2e330cc8e23a8b83c4d89de1c3f1a8dbaf05eb2665699`
- Decision maker: `fresh-v2-publisher-repair-g2-adjudicator`, v2 role `decision_maker`

## Ruling

Generation 2 is terminally FATAL and earns no qualification or source credit.
Its exact current donor authentication succeeded. Both isolated unittest suites
passed—34 tests and 29 tests—and the unchanged 17-test source contract passed,
completing all 80 required cases. The command nevertheless failed its terminal
global-zero-cache assertion because the ambient control-plane launcher had
already created three ignored CPython 3.14 cache files during preflight.

Those ambient files are not Candidate content and were not created by the
pinned CPython 3.12.11 qualification runtime. But the command did not reach its
PASS record, so the successful internal suites cannot be promoted or laundered
into qualification credit.

This Decision authorizes generation 3 for one correction only: replace the
global requirement that every scan root contain zero `__pycache__` directories
and `.pyc` files with a fail-closed exact pre/post cache census. The command
must record every cache path and immutable identity before pinned execution,
repeat the census afterward, require exact equality, and reject any new,
removed, or changed entry. Any non-ambient cache—whether CPython 3.12 or another
interpreter, `__pycache__` directory, or `.pyc` file—must fail the command.

## Frozen generation-3 envelope

Apart from that cache predicate, generation 3 must preserve generation 2
exactly:

1. Current donor authentication by Git blob, SHA-256, mode, and byte size.
2. `scientific_result_publisher.py`: mode `100644`, blob
   `7112317fa15166676b654161b51d7313108bb673`, SHA-256
   `8d2cd70b8042d22b97357acb1f26654d9c5f9b8745abdf8893fbee7bf1e75fd0`,
   188390 bytes.
3. `test_scientific_result_publisher.py`: mode `100644`, blob
   `31fa71e53b972181feddbb03d022b710615da1de`, SHA-256
   `b7b4ba6393f5ed0de82223c264b1c8904a9c2540f35808529380dc37500de5d3`,
   87648 bytes.
4. Isolated routing of the 34-test and 29-test suites through pinned
   `run_exact_python.sh` with the required `-I -B` boundary, the unchanged
   17-test source contract, and the exact 80-test composition.
5. Receipt-only Candidate and execution behavior; no donor source or test path
   may be restored, rewritten, staged, or otherwise mutated.
6. Both dependencies, authority and donor identities, compact inventory,
   registered scope, role and actor separations, environment binding, claim
   ceiling, focused-receipt boundary, and 240-second wall timeout.
7. Every no-science, no-recovery, no-publisher-operation, no-result, no-fence,
   and no-journal-mutation prohibition.

The pre-run census is the sole lawful ambient baseline. It may not be inferred
from interpreter tags, ignored status, timestamps, or a hand-curated allowlist;
the exact pre/post identities must agree.

## Credit and integration boundary

The sole claim
`nursery-multiwell-v2-publisher-runtime-receipt-repair-source-only` is denied
for generation 2. No source, execution, recovery, result, scientific,
empirical, capability, safety, Nursery, Living Mind, integration, or
architecture-rung credit is granted. Integration commit and tree are null.
There is one correction edge to generation 3 and no supersession edge.

The Decision narrows authority to the immutable Work receipt root only. The
failed generation-2 Candidate and receipt remain immutable scars.

## Static custody boundary

This adjudication consumed only clean canonical Git objects, exact source and
cache identities, the focused receipt identity, and the terminal FATAL Review.
It performed no checker, test, recovery, scheduler, scientific command, fence
operation, journal mutation, renderer, or legacy handoff. Custody closes with
this report and its single v2 Decision.
