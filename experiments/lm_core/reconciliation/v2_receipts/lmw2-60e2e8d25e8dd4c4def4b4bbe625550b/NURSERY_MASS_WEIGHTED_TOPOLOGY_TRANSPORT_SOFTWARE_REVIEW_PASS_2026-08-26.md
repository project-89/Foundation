# Nursery mass-weighted topology-transport source software Review

Verdict: **PASS**

Work: `lmw2-60e2e8d25e8dd4c4def4b4bbe625550b`  
WorkSpec: `eee5f86122ce10122c492d6bccadc98fbafed8ffbd2c87d8c027b68255fd2f2d`  
Candidate: `f3ae1b531ee3a5f96ec695432c017f794629964137ffdf09d856d7cd58adf62b`  
Candidate commit/tree: `4d8d7b9aac3013e90890910fe6a2df7bce4684ef` /
`b8eabc07e4fecdcd559b6e5b2be910d7c4f397a2`

## Independence and method

`fresh-formal-transport-pair-software-referee` is distinct from author and producer. The producer
is `codex-retention-builder-v1-4`, session
`20260826T130645Z-codex-retention-builder-v1-4-c0a85a2b`.

This was a static review of exact Git blobs and trees, source text, canonical work objects, packet
authority, and the already-written focused and operational receipts. It did not run Lean, Lake, a
build, tests, CI, a theorem checker, or science, and it did not create or touch `.lake`.

## Exact Candidate and source custody

- The WorkSpec and Candidate canonical self-digests recompute exactly. Candidate commit
  `4d8d7b9a...` is the direct child of clean-main authority `b81f031d...`; publication commit
  `2e47539f...` and closed execution tip `e43dcea6...` preserve its ancestry.
- The Candidate inventory and parent-to-Candidate tree diff agree on exactly three additions: two
  Lean sources and one compact focused receipt.
- `MassWeightedModeMap.lean` is blob `774d7673b68f6c9b325ddb15d7d7fdecdf4f2c85`, 13,507
  bytes, SHA-256 `eb5754847938e3043eb92f2513fae0b4298b4826f1d94795bc05e533f8d5f720`.
- `KuramotoTopologyTransport.lean` is blob `fda66572e7ff780167f92bc1bcd2f763283f4f60`,
  17,965 bytes, SHA-256
  `6072a5757102113e548f4a3b538598d98e991c39ec8633b54da58ad102b9e928`.
- Both blobs exactly equal their counterparts in donor commit
  `cc248d52322ecb8fd6e08544e40914e005f600a8`, whose parent is `b02385d1...`, tree is
  `57b1123c...`, and two-path binary-delta SHA-256 is
  `71d6c0d9767515625a6504092603fe023023ca124a0f9dbed578b449b73bc094`.
- Direct whole-word scans of both reviewed source blobs found none of `sorry`, `admit`, `axiom`,
  `unsafe`, or `opaque`.

## Declaration and receipt census

The source census is exact, name-for-name and in required order: 16 public declarations in
`MassWeightedModeMap` plus 24 in `KuramotoTopologyTransport`, including the six already-present
`node_*` values, for 40 total. This review did not generate or discover metadata.

The focused Candidate receipt is 9,751 bytes, SHA-256
`75d1efcecedc98f4049c6a4c201b1703dd9bdf20e3b56d57cde15243ddea9cad`, with exit 0, empty
stderr, and exact Work, WorkSpec, command, environment, donor, blob, and dependency bindings. Its
1,515-byte stdout is SHA-256
`4b94269e5c6b6f7127f5b381ca00b67b0029176b8864577a46af0396d84fed03` and reports:

- two focused targets and 40 public declarations;
- the exact five-token forbidden scan and axiom allowlist `Classical.choice`, `Quot.sound`,
  `propext`;
- status `PASS`, `credit=false`;
- no Foundation umbrella, generated views, NodeMeta generation, full CI, science, or seed access.

The enclosing operational receipt self-digest recomputes as
`e3fbe1b3abc61af4cbdb4bfe41f4f635457e3aea43985203de9ce18c219ac007`. It records
`clone_method=clonefile`, `status=verified_copy_on_write`, 8,113 verified Mathlib cache artifacts,
clean terminal Git status, stopped activity, committed handoff, no lifecycle errors, and no output
truncation. This referee did not recreate or mutate that cache.

## Packet and dependency authority

The exact `LM-CORE-RIG` packet is 9,840 bytes, SHA-256
`41976a891ada5e7d4fe1dee91db81340396a3c38c07643c3d5a26a10ff909820`; its write scope contains
each of the two source paths exactly once. The declared packet-authority chain is Work
`lmw2-80fcf170ea8f33481d41078e0d960f4e`, WorkSpec `26fd92fc...`, Candidate `b4dd5095...`, PASS
software Review `784a78d8...`, and COMPLETE Decision `c449811e...` anchored at integration commit
`a72bf277f72352feca5a29e1e1965ec12458409a`. All four object self-digests recompute, and the
Decision's causal inputs and sole Review binding are exact.

## Semantic boundary

The two sources prove a narrow static transport kernel:

- `MassWeightedModeMap` defines a total-mass-normalized harmonic fingerprint over all ordered
  pairs, including the diagonal. It proves gauge shift and relabeling invariance, then exact
  invariance under a finite conservative refinement only when each child's phase equals its
  parent's phase and each fiber's masses sum to the parent mass.
- `KuramotoTopologyTransport` defines equal-sibling phase prolongation, fiber-summed force
  restriction, and blockwise coupling pushforward. Under exact fiber mass and ordered-coupling
  conservation, it transports total mass, total ordered coupling, Kuramoto energy, and only the
  fiber-summed gradient. It proves child-critical-to-parent-critical in one direction and a
  two-step static energy composition law.
- The source explicitly refuses the tempting converse: a zero fiber-summed child force does not
  imply every child force vanishes. It supplies neither invariance of the equal-sibling manifold
  under dynamics nor a topology-change trajectory.

The claim ceiling therefore remains credit-false Rung-0 source qualification. There is no manifold
invariance, unequal-phase split/merge invariance, adiabatic or slow-growth theorem, basin survival,
write, storage, addressability, recall, capacity increase, generic NPD, empirical result,
Nursery-wide or Living Mind capability, integration, safety, science, or architecture-rung credit.

## Adversarial manifest and disposition boundary

1. `SOURCE_OR_CANDIDATE_SUBSTITUTION` — resisted by canonical self-digests, exact ancestry, tree,
   path inventory, donor identity, blob IDs, byte counts, and SHA-256 values.
2. `DECLARATION_AXIOM_OR_FORBIDDEN_LAUNDERING` — resisted by direct two-blob token scans, the exact
   static 16+24 declaration census, and bound focused receipt/stdout evidence for allowed axioms.
3. `COW_OR_RECEIPT_SUBSTITUTION` — resisted by focused receipt hashes and the immutable operational
   receipt's verified clonefile-COW, clean-state, output, lifecycle, and handoff custody.
4. `PACKET_DECISION_SUBSTITUTION` — resisted by exact packet bytes/hash/write scope and the
   self-digest-valid COMPLETE four-object dependency chain.
5. `TRANSPORT_MEANING_EXPANSION` — resisted by theorem signatures, explicit source comments, and
   the WorkSpec's credit-false exclusions of dynamics, basin, memory, capacity, and growth claims.

No blocker or punch was found. A distinct decision-maker may consume this exact PASS Review. This
review does not adjudicate, integrate, or authorize a canonical-main merge.
