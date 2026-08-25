# Nursery EP scientific successor software Review

Verdict: **PASS**

Candidate: `2630531a48d1a7208edee20cbe22fab8bc9c2278509a0e010d1dc76fa28383f2`  
Closed producer tip/tree: `35a26dd7bb4e3b3b435269d95bff1f8bb4ee024c` / `a8dd840c05c62316c6979fbf274bc12f9db6d3fd`

This Review attacks the readiness Candidate and the exact scientific dispatch path. It does not run the experiment.

The Candidate's content inventory has exactly one path: the 1,930-byte focused receipt for `RUN_NURSERY_EP_ASSOCIATIVE_COMMIT_V1_SCIENTIFIC`. That receipt binds the registered argv and environment, exit code 2, empty stdout SHA-256 `e3b0c442…`, and 91-byte stderr SHA-256 `c96485df…`. The Candidate is a direct clean child of registered authority `e050d3ad8da9d0e011ba31028ff9cff2c1a64857`. The subsequent producer delta adds only the Candidate and handoff event.

The sealed runtime receipt is `candidate_readiness`, builder role, exit 2, with empty Git status and no lifecycle errors. Read-only execution census returns no executed command IDs for this Work, proving the readiness attempt did not spend the sole scientific command. Both the governed result root and lease-claim path are absent.

Adversarial checks resisted:

- **Science-before-review:** the runner performs its Foundation custody check before output creation, lease loading, NumPy import, or RNG construction.
- **Actor spoofing:** custody is selected from Foundation's active Work projection and exact registered protocol, not ambient argv or environment.
- **Duplicate active Work ambiguity:** zero or multiple protocol matches fail closed.
- **Readiness spends one-shot:** `candidate_readiness` is excluded from both prior-receipt and executed-command censuses.
- **Readiness publishes result:** the publisher rejects every receipt mode except `scientific_execution` for this protocol.
- **Scientific executor publishes Candidate:** ordinary scientific execution still requires `--no-seal-candidate` and executor custody.
- **Retry escape:** scientific `--allow-new-attempt` remains forbidden.
- **Hidden filesystem mutation:** Candidate inventory and producer diff contain no result, lease, seed, cache, or source path.
- **Bulk payload regression:** the protocol retains 64-file / 50,000,000-byte ceilings; expected corpus is approximately 36 files / 729 KB.

Residual limitation: the compact focused receipt stored in Git predates the generic `execution_mode` field; the mode lives in the immutable runtime receipt and is enforced by the execution census. This does not weaken this run's gate because the exit-2 refusal digest, absent science paths, source-controlled custody guard, and empty executed-command census independently converge. A future generic receipt-schema revision should carry the mode into focused receipts.

PASS with no punches. The code and exact Candidate support transition to `execution_ready` once Foundation validates all three Review objects. No scientific or empirical credit is granted.
