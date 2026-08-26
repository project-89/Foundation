# Nursery Multiwell V2 publisher-repair source qualification — corrected Decision

Date: 2026-08-26 (America/Vancouver)  
Disposition: **CORRECTED**  
Credit: **denied**

- Work: `lmw2-d9bce706b000f2281ea274239b13cb28`
- WorkSpec generation 0: `3adc634d61c75cda60fd8cef19ea6d7092dd620222c5ffc5683abcb366221184`
- Failed Candidate: `46f701e9f87a6518a9aa479a3240b4b33312b7d40494f3b36169ac7e4b942725`
- Terminal FATAL Review: `23e204a6495f46576edaf8d68623695b97870348d00ab1dd61c67a94c6e6d941`
- Decision maker: `fresh-v2-publisher-repair-evidence-adjudicator`, v2 role `decision_maker`

## Ruling

Generation 0 is terminally FATAL and earns no qualification or source credit.
The isolated-runtime guard correctly refused the first unittest child because
the registered helper launched that child through `sys.executable -B -m
unittest`, dropping the mandatory isolated `-I` bootstrap. The 34-test suite
therefore failed at the custody boundary; the 29-test suite and unchanged
17-test source-contract wrapper did not run. The attempted 34 tests cannot be
laundered into evidence for the required 80-test qualification.

This Decision authorizes generation 1 for one correction only: replace the
unittest child routing used by the 34-test and 29-test suites with the exact
pinned `experiments/lm_core/run_exact_python.sh` isolated bootstrap, yielding
the required `-I -B` interpreter boundary. No source repair, test repair,
receipt repair, recovery path, or broader command change is authorized.

## Frozen successor envelope

Generation 1 must preserve all of the following exactly:

1. The `scientific_result_publisher.py` Candidate postimage: mode `100644`,
   blob `7112317fa15166676b654161b51d7313108bb673`, SHA-256
   `8d2cd70b8042d22b97357acb1f26654d9c5f9b8745abdf8893fbee7bf1e75fd0`,
   188390 bytes.
2. The `test_scientific_result_publisher.py` Candidate postimage: mode
   `100644`, blob `31fa71e53b972181feddbb03d022b710615da1de`, SHA-256
   `b7b4ba6393f5ed0de82223c264b1c8904a9c2540f35808529380dc37500de5d3`,
   87648 bytes.
3. The unchanged 17-test V2 source-contract wrapper and the exact total
   composition of 34 plus 29 plus 17 tests.
4. Both dependencies, the authority milestone and donor identity, the exact
   preimage and overlap checks, the registered read/write scope, role and actor
   separations, environment binding, claim ceiling, and focused-receipt
   boundary.
5. The 240-second wall timeout and every no-science, no-recovery,
   no-publisher-operation, no-result, no-fence, and no-journal-mutation
   prohibition.

The failed Candidate remains immutable. Generation 1 may reuse its two exact
source postimages only as frozen inputs to a fresh qualification; this Decision
does not qualify, integrate, or activate them.

## Credit and integration boundary

The sole claim
`nursery-multiwell-v2-publisher-runtime-receipt-repair-source-only` is denied
for generation 0. No source, execution, recovery, result, scientific,
empirical, capability, safety, Nursery, Living Mind, integration, or
architecture-rung credit is granted. Integration commit and tree are null.
There is one correction edge to generation 1 and no supersession edge.

The Decision narrows authority to the immutable Work receipt root only. It
does not accept any Candidate postimage as qualified authority.

## Static custody boundary

This adjudication consumed only the clean canonical WorkSpec, failed
Candidate, focused receipt identity, terminal FATAL Review, report identity,
and Git object identities. It performed no checker, test, recovery, scheduler,
scientific command, fence operation, journal mutation, renderer, or legacy
handoff. Custody closes with this immutable report and its single v2 Decision.
