# Nursery PLM basin and cue-withdrawal source software Review

Verdict: **PASS**

Work: `lmw2-d98b81e489f76fd3ab6dc193c71712f9`  
WorkSpec: `78bbb31e3274d1596b21a424c9d85f3d35e928842bc9f15e461f3bfaa6754f8c`  
Candidate: `5738e0f1074ca4dc39bf1609e7b2b4f4690bf21913c579af0827b21dfc08f3eb`  
Candidate commit/tree: `be72f0b3462c694b11a214efacd95c055d69fe0b` /
`868565a788a05d083bc144c891f6d1f71016c4f1`

## Independence and method

`fresh-plm-basin-cue-withdrawal-software-referee` is distinct from author and producer. The producer
is `codex-retention-builder-v1-4`, session
`20260826T102600Z-codex-retention-builder-v1-4-8f85464a`.

This was a static review of Git blobs, Lean source text, immutable work objects, packet authority,
the existing focused/operational receipts, and their already-written stdout/stderr. It did not run
Lean, Lake, a build, CI, a theorem checker, or a scientific command, and it did not create `.lake`.

## Exact Candidate and source custody

- The Candidate and WorkSpec canonical self-digests recompute exactly. Candidate commit
  `be72f0b3...` is the direct child of clean-main authority `e6c05e78...`; Candidate publication
  commit `fccefea4...` is its direct child.
- The Candidate diff and inventory agree on exactly three additions: the two source blobs and one
  compact focused receipt. No destination existed in the clean parent.
- `StrongPLMBasin.lean` is blob `a40102ab9094a2862ae0b8df9ab2e100e9349891`, 10,070 bytes,
  SHA-256 `1ad9094017609aad937dbc1ff9e505d9a36565a5f70b7ff4c401a8e1446f45ed`.
- `CueWithdrawalRecall.lean` is blob `b1d3cd554727a0ecc855665aef5cda3c281576a5`, 8,023 bytes,
  SHA-256 `442662428dbd95b3a8387c6b1fffaff79979fb4a41d43e3a85a079cc961b0942`.
- Both exact source blobs are whole-word free of `sorry`, `admit`, `axiom`, `unsafe`, and `opaque`.
  The review inspected the named 23-public-declaration manifest statically; execution evidence for
  elaboration and `#print axioms` remains the immutable receipt rather than a referee rerun.

## Receipt and COW custody

The focused Candidate receipt is 8,830 bytes, SHA-256
`22e40673df015a25ce20d6af1fe18c263583ef9861e997f241d8b7cf7453ff0d`, with exit 0, empty stderr,
and exact Work/WorkSpec/command/environment bindings. Its 1,465-byte stdout is SHA-256
`01ec90bbc62515c6138da495df611221a0825ba3084e824ddf971e658ec1fa26` and reports:

- two focused targets and 23 public declarations;
- forbidden-token set `admit`, `axiom`, `opaque`, `sorry`, `unsafe`;
- axiom allowlist exactly `Classical.choice`, `Quot.sound`, `propext`;
- status `PASS`, `credit=false`, no umbrella import, registry generation, science, or seed access.

The enclosing operational receipt is SHA-256
`e70ec7b3fa230aabdf3840f18fb0931ab9c221238ba0fcc54448fc71f8e92651`. It records
`lean_cache.status=verified_copy_on_write`, `clone_method=clonefile`, 8,113 verified Mathlib cache
artifacts at the pinned cache identity, clean terminal Git status, no lifecycle errors, and no output
truncation. This review did not mutate or recreate that cache.

## Packet and five-module dependency

The exact `LM-CORE-RIG` packet is 9,840 bytes, SHA-256
`41976a891ada5e7d4fe1dee91db81340396a3c38c07643c3d5a26a10ff909820`, and its write scope contains
both source paths. The declared dependency is the complete generation-1 five-module source Work
`lmw2-d47ae9d81c2c935f59e7629fc158e23f`, WorkSpec `d718fe7f...`, Candidate `a70a22d3...`, software
Review `57e6001a...`, and COMPLETE Decision `1bd3d763...`. All four dependency object self-digests
recompute. Its five exact Lean blobs remain byte-identical in the reviewed lineage.

## Semantic boundary

The source matches its narrow prose contract:

- `StrongPLMBasin` assumes a positive uniform strong-monotonicity modulus, a critical center,
  forward invariance, and exact negative-gradient-flow velocity before deriving exponential
  convergence and a singleton omega-limit.
- The restricted-Kuramoto wrapper discharges only the velocity bridge. It supplies no gauge quotient,
  isometric gauge slice, neighbourhood modulus, or invariant basin.
- `CueEntryReceipt` separately supplies basin entry and an explicit pulse-to-autonomous release map.
  Cue withdrawal then inherits basin convergence and continuous/Lipschitz readout bounds.
- Wrong-code comparison spends an explicit decoder separation margin. It proves neither wrong-cue
  basin exclusion nor a source-capture mechanism.

The claim ceiling remains credit-false formal source qualification only: no umbrella integration,
pointwise-Hessian-to-basin implication, basin existence, learned write, finite-time exact recall,
topology invariance, capacity, growth, generic NPD, empirical result, Nursery-wide/Living Mind
capability, safety, science, or architecture-rung credit.

## Adversarial manifest and disposition boundary

1. `SOURCE_OR_CANDIDATE_SUBSTITUTION` — resisted by exact self-digest, ancestry, tree, path, blob,
   byte, and SHA-256 reconciliation.
2. `FORBIDDEN_TOKEN_OR_AXIOM_LAUNDERING` — resisted by direct source scans and exact 23-declaration
   receipt/stdout bindings.
3. `PACKET_OR_FIVE_MODULE_DEPENDENCY_SUBSTITUTION` — resisted by packet hash/scope and the COMPLETE,
   self-digest-valid five-module causal chain.
4. `CACHE_COPY_OR_DIRTY_CUSTODY` — resisted by the immutable verified-COW operational receipt and
   clean terminal state.
5. `CONDITIONAL_THEOREM_SCOPE_EXPANSION` — resisted by source signatures/comments and the explicit
   credit-false claim ceiling.

No blocker or punch was found. A distinct decision-maker may consume this exact PASS Review. This
review does not adjudicate, integrate, or authorize a canonical-main merge.
