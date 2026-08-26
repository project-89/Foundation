# Nursery multiwell five-module source qualification — software Review

Verdict: **FATAL**

This Review is bound to Work `lmw2-d47ae9d81c2c935f59e7629fc158e23f`, WorkSpec `331be0ad641c5d0e0f4502cdd03e7f434c631efe7095269cc6e7ed7db2a9ed40`, and failed Candidate `d7f5ee9b6f3c1cc5b2c7faa1f3a13d593966535782fcf067a0f36a5e7c0e15ac`. The Candidate cannot support completion: its sole focused command receipt records exit 1, and the immutable operational run receipt `eedf8dc29d64588018c220517899ddfa5b364c759819e2a721cc0db02e4f8621` records the same failed outcome.

## P0 punch: Review-schema field mismatch

The registered command loads packet Review `784a78d87f55f0f1439d1e3ea0694dd93ff8065c65d81ea34339e374b9c02370` and then reads `v['candidate_sha256']`. A schema-v2 Review has no `candidate_sha256` field. The exact packet Review instead binds:

- `target_type = "candidate"`
- `target_sha256 = "b4dd5095b3bf36918eb90929590077d3b3a94c9078cfb1afa2867d9aa3deabd8"`

The command therefore terminated with exact stderr `KeyError: 'candidate_sha256'` (229 bytes, SHA-256 `d88deee5a5aeb363079116658a2b9eb29449608fff5f752dc75ba079f910c2eb`) before donor transplantation, source inspection, focused Lean build, or axiom audit. The focused operational receipt is SHA-256 `de0d595b411bdfba401c468d88138473315ca0b248d0e96823a67c3fc78bbc1f`; stdout was empty.

The narrow successor correction is:

```python
assert (
    v['work_spec_sha256'] == PWS
    and v['target_type'] == 'candidate'
    and v['target_sha256'] == PC
    and v['verdict'] == 'PASS'
)
```

This correction requires a successor WorkSpec or other ordinary governed retry authority; it cannot be inferred into the immutable registered command.

## Receipt and custody audit

Candidate `d7f5ee9...` contains only the failed compact operational receipt. Its changed-path inventory contains no Lean source. The run receipt reports `credit: false`, `command_outcome: failed`, exit 1, no lifecycle errors, and a verified clonefile copy-on-write Lean cache. The recorded execution worktree is absent after cleanup, so its per-run `.lake` COW was removed rather than stranded or promoted. The producer handoff is committed at run-branch tip `8067df903ede4c0806a467c32664e06a7093ccba`, and the branch delta contains only the operational receipt, failed Candidate object, and handoff event.

## Hostile successor audit

A static audit of every command segment after the failing assertion found no second confirmed successor blocker:

- packet Decision `c449811e...` really has `review_sha256s = [784a78d8...]`, disposition `complete`, and the asserted three causal inputs;
- the packet preimage is exactly 9,840 bytes with SHA-256 `41976a891ada5e7d4fe1dee91db81340396a3c38c07643c3d5a26a10ff909820`;
- all four donor commits have the registered single-parent chain, trees, and exact five-path deltas;
- all five destination paths remain absent on the failed run's authority line;
- the later command retains its 240-second internal wall, focused five-target build, forbidden-token scan, 34-theorem axiom audit, and exact staged-path seal.

This is a static successor audit, not a build qualification. No Lean command, project build, CI, or scientific executable was run by this Review.

## Credit boundary

FATAL means only that the registered execution cannot pass as written. It grants no source, theorem, formal, integration, scientific, empirical, Nursery, Living Mind, safety, capacity, topology, NPD, basin, attraction, cue, recall, or architecture-rung credit. The failed receipt is preserved as an operational scar and must not be overwritten or relabeled as passing evidence.
