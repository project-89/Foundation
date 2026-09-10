# Independent preparation review — FATAL

Root-transcribed report from independent read-only task
`/root/sh06_contract_referee`; not a native Review or referee-owned Git commit.
Candidate `8c07c51e8a7a462beee66d7071d1830c8c2008b9`.
The prompt required “a review that finds nothing is a FAILED review.”

1. Incorrect frozen wire expectation: diagnostics expects 8589934592 rejected,
   but it is 65536 * 131072 + 0; both codes satisfy SH05's <65537 bound. Preserve
   as an accepted high-endpoint vector; use 8590065664 for invalid high code.
2. Unfrozen budget-enforcing dependency: the wrapper executes the previous driver
   without checking its identity. Verify SHA256
   bbc9439d6cf5e86ffc31a6605510e642627f575921c4f8634950c04bc4ff2192
   BEFORE import execution. Keep the kernel pin and freeze correction/recheck.

Other boundaries appropriate: phase noise plus measurement error leaves margin
for derived sensor agreement; own prediction must derive from sampled read;
tick/series must preserve every Control field including saturation/erasure;
public constructors/grant remain forgeable and are not an authority boundary;
logical 34-bit wire is not byte/crash/live-memory proof; source success does not
replace predecessor acceptance or scientific authorization. No source/compiler
execution performed. One corrected recheck remains.
