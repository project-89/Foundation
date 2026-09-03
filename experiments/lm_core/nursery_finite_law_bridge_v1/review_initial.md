# Independent software review — initial FATAL

Reviewer: `nursery_bridge_review`, a separate agent context. This is a bounded
software review, not a published Foundation Review object or Decision.

Reviewed source: `de62263a0bfa4a7e0b3bd044eb77bf6d74016407`;
tree `65cd23edb809c5cc3d019e79ec4b8023b2bffcb7`;
base `f03e55a0035417b8f494d92c26c2c7d5e2372e9b`;
bundle `d101a66b463ade5ef44ef492d518a1528ea901764f596845b4cb8a81e029f48f`.
The result-only descendant was distinguished from the reviewed source.

## Finding

**FATAL: output can escape the declared write scope.** Original `run_check.py`
lines 94–97 resolve both the output and its supposedly allowed results directory.
A clean tracked `results -> external-directory` symlink leaves the bundle
unchanged and permits the writes at original lines 143–145 outside the manifest
scope. The reviewer reproduced the actual `main()` reaching a nonexecuting
census sentinel with only those two path resolutions redirected. No files were
written and the census did not execute.

Required correction: anchor allowed directory and output beneath the repository,
reject symlinked output-path components, and add focused boundary negatives.

## Other attacks

The reviewer independently checked eight transitions covering geometry and six
directed-coordinate changes, uniform-quarter local alignment, mixed quadratures,
raw-record replay, stopped terminal states with a policy, both directions, and
both IV-03 ambient counterexamples. Factor-one mask arithmetic lost the next
selected task; the implemented factor two preserved it. Changed-field selection
returned task 2; zero-hot, multiple-hot and threshold equality failed closed.
Six malformed archive/state cases, invalid actuator levels/alignments, halo-only
disagreement, mismatched directions, forged refinement/readiness flags and an
altered source hash were rejected. The ten source hashes, bundle identity and
fixture-freeze chronology were checked. No additional blocking mathematical or
semantic defect was found.

No edits, full census rerun, Lean build, registration, approval or Decision were
performed by the reviewer. Differential fixture agreement is not formal Python
refinement, complete trajectory provenance, stochastic execution, autonomous
learning or scientific credit. This initial failure remains preserved even if
a corrected source subsequently passes.
