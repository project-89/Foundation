# RR03-B3 sole fixed-statement correction

Committed before any proof edit, 2026-09-15, from integrated failure custody
98a140f6e06d9b0259f84f36d3406bee27b2bdf3. Authority is independent Decision
abc0f60a88c51a9fe3142f4e436b94224c4244511d11af9c2c1f1ca76cc7790e,
following SOFTWARE FATAL
bf1e737c46403d0fff5b5b8b105a19c2a87ecd20ae107254a263cdc510019557.

Preserve Work lmw2-f23ff5e694c6c2b613702af2fe65d3a6 and generation-0 Spec
17fd43276500b530fb4a34c3ffeba96a7d6365300c9785ed0731af41c53a5eba,
Candidate c3460688eb3935a175ad02e11d4975b9dd855fbe106e7fcfe6345323518fc89c,
and failed run 20260915T073727Z-fe65d3a6-check-rr03-b3-read-margi-693b7aa8.
Its actual exit1/37-report transcript contains four forbidden recovery-axiom
entries; successful cache preflight and cleanup do not make it a formal PASS.

Only the following repairs are authorized, without changing any theorem:

1. Replace `congr 1` in `same_coordinates_same_mean` with explicit congrArg
   through division and the existing pointwise Finset.sum_congr argument.
2. Make the same local replacement inside the displacement equality in
   `proposal_overlap_displacement`, keeping its overlap cases unchanged.
3. In `same_tape_cutoff_identity`, derive equality of the two lazyStep functions
   pointwise from the supplied cutoff equality, then rewrite the unchanged
   replay foldl and endpoint count. No new top-level declaration or premise.
4. Add the bare `end` for the unnamed noncomputable section before the existing
   named namespace close.

These address saved stdin diagnostics 538/573 (recursion depth), 644 (unsolved
foldl-step equality), and 775 (scope closure). The inherited contamination in
`disjoint_proposal_mean` requires no edit to that proof. No theorem signature,
definition, import, option, constant, order or print command may change; no
resource/recursion increase, proof escape, checker/test/README/CONTRACT/B1 edit.

Before execution, statically compare the unchanged statement/definition bytes,
freeze the new source and exact unchanged-procedure stdin hashes/lengths, and
add this note's pin to the other 19 source/helper pins (only ReadMargin's old
pin changes). Publish canonical generation1 in the SAME Work, authorized by
the Decision above. No new registration, source-test run or compiler probe.
Uncompiled source/note/g1 placement is explicitly authorized for native clean-
main preparation, not formal acceptance.

One g1 invocation only: outer timeout at most 783 seconds, preserving the
original aggregate900-second allowance after116.215673 seconds used by g0.
The unchanged checker's870-second literal limit is nominal, subordinate to
the outer bound. Keep Lean16384MiB, one thread, serial elaboration,24GiB
cooperative RSS,20GiB disk and16MiB streams. Same verified COW cache/supplement,
one no-build preflight, one owned Lean audit; no network, build or fallback.

Only exit0 with all37 unique clean actual axiom reports and complete accounting/
cleanup may pass the remaining independent SOFTWARE recheck and distinct
Decision. Spare time grants no further attempt or correction. All original
failures and conditional mathematical limitations remain. This is not a
transformer/pilot/scientific launch or Foundation/registry/rung promotion.
