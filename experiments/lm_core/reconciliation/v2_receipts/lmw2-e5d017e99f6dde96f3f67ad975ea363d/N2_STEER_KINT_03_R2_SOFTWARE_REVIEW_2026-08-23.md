# N2 K_int=0.3 steering software Review

Verdict: **PASS**, with the exact development-only credit ceiling below.

This is an independent, receipt-and-hash-only software Review. It did not rerun the
experiment, producer command, tests, or scientific computation.

## Authority and topology

- Work: `lmw2-e5d017e99f6dde96f3f67ad975ea363d`
- WorkSpec: `d203ed450518274ed671dabdd6af2938a6de2e17418785946bd4bd1d81cc8b4c`
- Candidate: `e6611009158fccb396b45391bed583aceb0985ce76f43ae615d9c63a0776b8e3`
- Clean authority commit/tree: `a3da1b9390faa4684b074e3d15d168f9cffb0ed9` / `50f1ae6ee3545022c3e1f9b82515e5c79a3198b0`
- Candidate commit/tree: `b47a7920b62533813fbf1f80ab4065c0cfdebb37` / `69327abe2be3dff203e80474488fe5180b620e49`
- Candidate publication commit: `6fd149d61ecafc60c256fd1280221dc1f525cfae`
- Preserved execution close tip/tree: `03c21b57a8c01f6b268021861650bc1d323ac2af` / `d5caeb0607a079fc808b005858eb9464bd5cf208`

The WorkSpec and Candidate stable-JSON self-digests reproduce their filenames. The
Candidate is the sole-parent child of the recorded clean authority commit. Its exact
two-path diff is added-only, equals `changed_paths`, is inside the WorkSpec write
scope, and every mode, Git blob, byte count, and SHA-256 matches the Candidate
inventory. Both paths remain absent from canonical `main`, while the registered
WorkSpec on `main` is byte-identical.

## Receipt and output seals

- Operational receipt self-digest: `73f3caf8353023cc1177eed8897a57cacef282cc8d51d5c7c261dc7f40dfada7`
- Focused receipt SHA-256: `ac7d0066977be00ad1d6971dd672e9c178c61d533661d1e5b538a7b0e6d64c5a`
- Result SHA-256: `fa6ffe0038a026842bae78547e61f5f1dd7b98a4e8b6182333b4e84cbd5c6715`
- Exact argv SHA-256: `086ef7e550cbf1bfbf6e43ce981ed66be79a36b1309be5538e3db2ee35c6e378`
- Environment SHA-256: `14bfcc27bda76ed63689be9681e0e060b50e3ee05fb0c9e3b76ddd27dcb465c9`
- stdout: 1,750 bytes, SHA-256 `5b5007a56c4caf3f1129899dc4cd7c8d7a08db62c49315322f722e89effc0976`
- stderr: 0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- Handoff content SHA-256: `475c834bf2715e24e0d98d644b26c28b09836b5850d168f67d3aba4ea33d3ecb`

The external receipt self-digest reproduces; its exact argv equals the WorkSpec
command; its Candidate seal equals the committed Candidate; and its stdout/stderr
byte counts and hashes match the preserved log files. Exit code is zero, outcome is
`passed`, lifecycle and cleanup error lists are empty, and execution credit is false.

## Result and credit ceiling

The disclosed development artifact reports seven certified basins; content-full
target arrival `1.0` over 126 runs; content-band and attention-full arrival
`0.190476...`; static-full, random-full, and no-pulse target arrival `0.0`; and
no-pulse stay `1.0`.

It also reports `n_swap_targets: 0`. Therefore the preregistered non-disturbance
bar has no observations and the preregistered YES/PARTIAL organ verdict cannot be
adjudicated. The artifact correctly says `NOT_A_VERDICT`. This PASS accepts only
the WorkSpec's rung-0 development observation: the frozen K_int=0.3 panel was run
and reported. It grants no positive steering-organ verdict, generalization,
non-disturbance result, Foundation/N2 capability, integration readiness, or higher
rung credit. Any Decision must preserve that ceiling.

## Adversarial findings

- Object, source, or inventory substitution: resisted by reproduced self-digests,
  Git identities, clean-parent topology, and exact two-path scope.
- Command, environment, receipt, or log substitution: resisted by matching
  WorkSpec argv, environment seal, focused/external receipts, and preserved streams.
- Retry or lifecycle laundering: resisted by the sole recorded run, clean close,
  empty lifecycle errors, and published Candidate seal.
- Scientific-verdict inflation: resisted only by retaining `NOT_A_VERDICT` and the
  zero-swap-target caveat above.

No P0 punch is present. The absent non-disturbance cohort invalidates a positive
organ-existence claim, but it does not invalidate the narrowly registered claim
that this development panel and its disclosed limitations were observed.
