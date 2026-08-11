# K write/read localization v1.3 fresh software review

Verdict: **PASS**

Work item: `LMWORK-0026`

Question key: `RETENTION:K:DISJOINT_KEY_WRITE_READ_LOCALIZATION:EXECUTION_COMPATIBILITY_V1_3`

Reviewed candidate: `34d7c4678108b71f3b1e526ddb71ded9294e0c16`

Reviewed tree: `9e9ca8e7f615b15c0747446b242fc0e9e07f298c`

Protocol SHA-256: `6bac691299d776e7f926ff4f953d14314c357777a2e766a7035ab382a6a8fdf7`

## Scope and independence

This was a fresh diff-focused software review. The reviewer did not author v1.3,
materialize a request or seed, build a runner or executable, create an image or
registered command, or execute any scientific or qualification cohort. The
review grants no mechanism, evidence, integration, capability, or rung credit.

The review compared v1.3 against the exact v1.1 and v1.2 protocol and review
objects named by the work contract. Those predecessor bytes and the complete
v1.2 FATAL history are unchanged in the candidate ancestry.

## Exact repairs

Independent IEEE-754 binary64 replay of the frozen loop established:

- the four Hadamard sign rows and loop order match the carried value codebook;
- multiplication by positive zero yields exactly 40 positive-zero words and
  24 negative-zero words in the frozen 64-operation vector;
- all 64 additions remain positive zero;
- all four final scores are positive zero;
- strict-greater, smallest-index tie breaking returns label zero; and
- the balanced 16-cell auxiliary outcome is exactly `4/16`.

The aggregate counts are not used as a substitute for the per-operation word
formula. Negative zero remains visible at each multiplication edge and is not
normalized or tolerance-collapsed.

The N2 failure partition is total and deterministic:

1. missing authority, chronology, or required raw bytes maps to
   `KWRL-V1.1-CUSTODY-INVALID`;
2. execution-boundary, toolchain, capsule, receipt, or custody-join failure maps
   to `KWRL-V1.1-CAPSULE-INVALID`;
3. request, domain, codebook, support, or forbidden-input failure maps to
   `KWRL-V1.1-TASK-INVALID`;
4. word, trace, operation, result, digest, receipt, or replay failure maps to
   `KWRL-V1.1-NUMERIC-INVALID`; and
5. only after all earlier families pass, a wrong outcome or illicit
   answer-bearing influence maps to `KWRL-V1.1-SEVERANCE-INVALID`.

Overlaps are resolved by the inherited global precedence. N2 cannot emit the
instrument or write-contract tokens because it is neither the planted primary
instrument nor the candidate writer.

## Diff and boundary audit

The protocol changes exactly the two authorized E3 surfaces: Z1 repairs the
signed-zero fixture, and Z2 closes the failure-to-token map. No third semantic
change was found. Other files in the candidate commit are the expected
submission and handoff events plus the `ready` to `submitted` work transition.

No request, numeric seed, cohort, runner, executable, image, toolchain,
registered command, qualification output, scoring output, adapter change,
evidence transition, integration change, capability credit, or rung claim is
present.

## Disposition

The exact v1.3 design satisfies `LMWORK-0026`. A trusted adjudicator may mark
this work complete. That disposition authorizes at most registration of a new,
separately scoped construction work item. It does not authorize construction or
execution by itself.
