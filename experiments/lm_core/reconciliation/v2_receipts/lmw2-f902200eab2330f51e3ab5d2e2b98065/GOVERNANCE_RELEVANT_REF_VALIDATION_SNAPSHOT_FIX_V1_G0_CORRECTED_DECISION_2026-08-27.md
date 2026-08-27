# Governance Relevant-Ref Validation Snapshot Fix V1 — generation-0 corrected Decision

**Disposition:** `corrected`

**Decision ceiling:** generation 0 is denied qualification, protected activation, activation, and
credit. Exactly one causally new generation 1 is authorized, and only for the packed/reflog-free
relevant-ref ABA defect stated below. This Decision is not an activation, integration, execution,
scientific, recovery, or publication-fence authority.

## Exact causal closure

- Work: `lmw2-f902200eab2330f51e3ab5d2e2b98065`.
- Generation-0 WorkSpec:
  `3a17564faae725fcbc9b463999093a51b14e7f4c9c236ec83f41e326816497b5`.
- Candidate:
  `18c8f836365ca86ff4c90e8b3ee678ecbaf5a7510246106b3a12dc6baaa77074`.
- Candidate commit/tree:
  `9a6b48c31340c925ef6cb303e3fb4e51a0afbfce` /
  `42a1ae0f5936776b5fcc2b71c26b932d0f939a04`.
- Sole applicable SOFTWARE Review:
  `f55d4aeebe6eacc0382b32f102d0d3514e11da1f5d6e5e413bfb8b520d65ed46`, verdict
  `FATAL`.
- Review report:
  `experiments/lm_core/reconciliation/v2_receipts/lmw2-f902200eab2330f51e3ab5d2e2b98065/GOVERNANCE_RELEVANT_REF_VALIDATION_SNAPSHOT_FIX_V1_FATAL_SOFTWARE_REVIEW_2026-08-27.md`,
  8,635 bytes, SHA-256
  `5423bcac9ce23e5a1508faf092490d7b70c00c4d23061832c848f05f010a6098`.
- Valid Review publication commit/tree:
  `5c3ca03b6d13dcc8fb8222c5691a80aa06f7efcc` /
  `34c1b88aee89af8940ca187c8ee13a87cb97c5f5`.
- Reviewer custody closed at
  `ebb0f09679e0f155b82b8535a215e32ca85b2d3b`. That close is custody evidence, not an
  additional causal Review and not a substitute publication lineage.

The three authority objects recompute to their canonical digests. The Candidate is the sole-parent
child of its WorkSpec-bound clean authority commit/tree, its valid publication adds only the named
Candidate object, and producer and reviewer custody are independent. The Decision maker is distinct
from the author, producer, and software reviewer in both actor and session.

## Fatal finding

The sole Review establishes `P1_REFLOG_FREE_RELEVANT_REF_ABA_UNDETECTED`.

Generation 0 binds the current exact value of a relevant ref and the identities of only that ref's
loose file and reflog. That is not a mutation witness for every accepted Git ref storage state.
For an absent relevant ref with no reflog, another writer can create it at `T` and delete it before
the boundary; value, loose-file state, and reflog state all return to absent. For an existing
packed-only ref with no reflog, another writer can move `S -> T -> S` and repack/prune so the same
three observations return to their initial values. Because generation 0 does not bind the packed
or reftable-backed mutation surface, the boundary accepts both ABA traces.

This does not show a mixed live query inside the captured view. The immutable private Git namespace
continues to answer coherently. It does show that the stronger, expressly preregistered claim—every
relevant-ref ABA is rejected—is false. A passing focused receipt whose hostiles cover a reflogged
branch cannot settle the absent or packed-only, reflog-free counterexample.

## Generation-0 judgment

The exact generation-0 claim
`governance-relevant-ref-validation-snapshot-fix-v1-exact-source-and-protected-activation` is
denied. The Candidate source postimages, test postimage, and focused operational receipt remain
immutable evidence only. None is qualified or protected-activated by this Decision. No portion of
the sound mechanism may be split out and activated under generation 0, and no subsequent Work may
treat the Candidate blobs as active merely because several attacks resisted.

The capacity refusal that occurred before command custody remains a non-command operational scar.
It creates no failed run, retry, recovery, preserved-run, or result authority.

## Exact generation-1 correction boundary

One generation-1 WorkSpec may be registered against this Decision. Its correction must be confined
to the following boundary:

1. Preserve the immutable frozen Git namespace for every authority query, including frozen
   `--all` history, explicit immutable object/OID reads, and the prohibition on any live-ref
   fallback after binding.
2. Preserve relevance filtering: only `HEAD`, its direct or recursively symbolic target chain,
   and explicitly queried named refs may affect boundary admission. Movement of an unrelated ref,
   including an unrelated packed ref, must remain irrelevant and must not recreate a repository-wide
   drift abort.
3. For every relevant ref state that generation 1 accepts, install a mutation-sensitive witness
   sufficient to reject endpoint-preserving ABA across loose, packed, and any supported reftable
   storage. If the backend or state cannot provide such a witness without weakening relevance
   filtering, binding must fail closed before authority is yielded. Endpoint equality alone is not
   a witness.
4. Add focused hostile coverage for both reflog-free cases: an initially absent relevant ref that
   performs absent `-> T ->` absent, and an initially packed-only relevant ref with no reflog that
   performs `S -> T -> S` and returns to packed-only storage. Each hostile must prove terminal
   rejection, whether at initial fail-closed bind or at boundary validation, and must prove normal
   cleanup of snapshot state, workers, caches, temporary views, and context bindings.
5. Retain the generation-0 hostiles and the inherited HEAD-ancestral object-history guarantees:
   direct/symbolic HEAD identity and retargeting remain fail-closed; ordinary relevant endpoint
   drift and relevant symbolic-target drift remain fail-closed; nonancestor deletion scars remain
   irrelevant; HEAD-lineage delete/re-add remains fatal; and merged sibling introductions continue
   to authenticate at their original sole-parent introduction.
6. Preserve repository identity, nested snapshot sharing, terminal-unbound sentinels, persistent
   object-reader cleanup, query and validation cache cleanup, stable bytes, declared parent/tree,
   exact blob equality, ancestry, and no-replace publication checks.
7. Preserve the exact engineering surface. Only
   `experiments/lm_core/command_center/work_objects.py`,
   `experiments/lm_core/tests/test_work_objects.py`, and the generation-bound receipt directory may
   change, and only where strictly necessary for this ABA repair and its focused hostiles.
   `foundationctl`, schemas, routers, publishers, qualification transaction machinery, science,
   and every other source or design surface remain byte-exact. No broad ref-storage redesign is
   authorized.

Generation 1 must preserve the original question, credit-false rung-0 claim ceiling, dependency,
roles and required separations, scheduling and concurrency group, read/write scope, common
qualification transaction, exact-command discipline, environment binding, immutable
generation-and-WorkSpec-bound receipt, and single independent SOFTWARE Review. A future COMPLETE
Decision, if and only if that Review is PASS, may jointly qualify and protected-activate only the
exact corrected source/test postimages authorized by the generation-1 WorkSpec. No separate
activation sequel is authorized.

This correction edge authorizes generation 1 only. It grants no generation 2, retry of generation
0, execution or preservation of an old run, source activation now, recovery, result publication,
science or scientific retry, RNG/seed/corpus/result access or reinterpretation, empirical or theorem
claim, lease, publication-fence mutation, incident, recovery artifact, journal, Nursery, Living
Mind, biological, architectural, safety, promotion, capability, or other credit.

## Adjudication mode

This Decision authenticates the committed WorkSpec, Candidate, Review object, Git topology, and
Review report statically. It runs no tests, checker, validator, science, RNG, recovery, or global
validation lap. The one live spark carried forward is the smallest honest one: bind the missing
reflog-free relevant-ref mutation witness, or refuse the view before it can speak with authority.
