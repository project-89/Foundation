# Fable successor Lane A V4 R2 software Review

Verdict: **PASS**, as an honest unresolved development result with no positive
mechanism or architecture credit.

This is an independent, receipt-and-hash-only software Review. It did not rerun the
experiment, producer command, tests, Rust/Python computation, or raw-array analysis.

## Authority and topology

- Work: `lmw2-fd900f0c918c505bec4b3cc4c523aeac`
- WorkSpec: `19c6d6d753c409b47165226c682e8de01de1e2791ba0a53e4c76e7a01f06db1e`
- Candidate: `e06b8d253be91554c7e4987806b764636902b4ea211a1c117a3c0b941dceab98`
- Clean authority commit/tree: `a3da1b9390faa4684b074e3d15d168f9cffb0ed9` / `50f1ae6ee3545022c3e1f9b82515e5c79a3198b0`
- Candidate commit/tree: `b064fc4e79f0fbf62b0fdccdbbf58e013bb20490` / `476db702cc45aa21af32a1f1bd4e5ab5d0359758`
- Candidate publication commit: `ff66562f87a10054f1ae646a066dfb458e0349fc`
- Preserved execution close tip/tree: `958c8fa3bbc6006e61684a54d8743ee7fea4a346` / `89204436bd4b2d619b5d92193e03759035cb955a`

The WorkSpec and Candidate stable-JSON self-digests reproduce their filenames. The
Candidate is the sole-parent child of the recorded clean authority commit. Its exact
eleven-path diff is added-only, equals `changed_paths`, is inside the WorkSpec write
scope, and every mode, Git blob, byte count, and SHA-256 matches the Candidate
inventory. All eleven paths remain absent from canonical `main`, while the registered
WorkSpec on `main` is byte-identical.

## Receipt and corpus seals

- Operational receipt self-digest: `e10b0ae62be1102d5bdff6f75acbd4c386c5b39464a3a7ce239440e7dcb783ce`
- Focused receipt SHA-256: `74f86274ca07f849fdb0cfeac352206dad4f32ae3e299edc183e5ecffcc21d4c`
- Exact argv SHA-256: `f4251a4ce58e79f437773b154fca6135476dc28b9f2c1c5fa58e17356159efce`
- Environment SHA-256: `14bfcc27bda76ed63689be9681e0e060b50e3ee05fb0c9e3b76ddd27dcb465c9`
- Corpus manifest SHA-256: `cb9d83010c3e004bdc78886fb4373459fbf4555208f0f0ae0569d485b65db5f0`
- Results SHA-256: `024993d9facfcb0f3d1269dd98fc3fabc7af19898c4f82e7c51ad4f77692dac7`
- Events JSONL SHA-256: `17dffb06b6ada4e4b9f0030123d4a9eedbb788905cb17eddd980fc10336c4a5f`
- Raw arrays SHA-256: `19d342a6ad7cb90800eb09aa8f317733eb50793c676400209ef20a1941f0c234`
- stdout: 181 bytes, SHA-256 `7f17d9637256337033f384066804df3e9f66b2a5a0b2eeb2da93e54707da7ca5`
- stderr: 0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- Handoff content SHA-256: `4837f002620840500e65683ab656d84f005ca31542138d01181429f4a3ebe6b6`

The external receipt self-digest reproduces; its exact argv equals the WorkSpec
command; its Candidate seal equals the committed Candidate; and its stdout/stderr
counts and hashes match the preserved streams. Exit code is zero, retries are zero,
outcome is `passed`, and lifecycle and cleanup error lists are empty.

Every one of the manifest's nine internal files matches its byte count and SHA-256,
including the 10,908,120-byte raw-array corpus. All 242 event lines parse as JSON;
the stream begins with `execution_started` and ends with `execution_finished` carrying
the same three reported statuses. The frozen environment record has no mismatches.

## Result and credit ceiling

The corpus reports qualification passed and Rust fixtures characterized, but the
scientific/development outcome is not positive: Python is `UNRESOLVED`, the cross-rule
relation is `COMPATIBLE-MAPPING-IDENTITY`, zero of ten eligible units passed the full
arm criteria, zero passed controls, and only four passed alignment. All ten units are
retained in `nulls_and_failures.json` as `CONTROL-OR-ALIGNMENT`; repair or retry is
explicitly forbidden.

The summary and result label this `DEV-TIER / exploratory / not preregistered / no
Foundation, N2, rung, or runtime credit`. This PASS accepts the faithful execution,
custody, and reporting of that unresolved result. It grants no directional-mechanism
support, runtime equivalence, Rust/Python equivalence, Foundation or N2 capability,
theorem certification, integration readiness, safety, or architecture-rung credit.
Any Decision must preserve that ceiling and the nulls.

## Adversarial findings

- Object, source, corpus, or extra-path substitution: resisted by reproduced
  self-digests, clean-parent topology, exact scope, Candidate inventory, and internal
  manifest seals.
- Command, environment, receipt, log, or retry substitution: resisted by the exact
  WorkSpec argv, matching environment, focused/external receipts, preserved streams,
  zero-retry command record, and complete event boundaries.
- Null deletion or result laundering: resisted by the ten retained failures, frozen
  results, summary label, and raw-array seal.
- Qualification-to-mechanism or architecture-credit inflation: resisted only by
  retaining the explicit unresolved, development-only ceiling above.

No P0 punch is present. The unresolved outcome defeats a positive mechanism claim,
but does not invalidate the registered rung-0 claim that this frozen cohort faithfully
reports whether the signs, paths, permutations, and controls behaved as observed.
