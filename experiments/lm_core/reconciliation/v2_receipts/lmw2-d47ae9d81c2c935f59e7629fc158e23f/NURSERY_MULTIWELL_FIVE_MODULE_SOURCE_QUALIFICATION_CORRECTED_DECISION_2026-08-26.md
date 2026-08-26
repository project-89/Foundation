# Nursery multiwell five-module source qualification — corrected Decision

Disposition: **CORRECTED**

This Decision adjudicates generation 0 of Work `lmw2-d47ae9d81c2c935f59e7629fc158e23f`, WorkSpec `331be0ad641c5d0e0f4502cdd03e7f434c631efe7095269cc6e7ed7db2a9ed40`, failed Candidate `d7f5ee9b6f3c1cc5b2c7faa1f3a13d593966535782fcf067a0f36a5e7c0e15ac`, and sole FATAL software Review `4e9b562a3f1ed61f8088558b062d713facdef61849d2650af75fea6f7dfe41bc`.

Generation 0 is denied credit. Its registered command exited 1 on `KeyError: 'candidate_sha256'` before donor transplantation, source inspection, Lean build, or axiom audit. Its compact operational receipt remains immutable failure evidence; it is not formal-source evidence and is not relabeled.

## Correction edge

Generation 1 is authorized for one repair only. In the assertion that validates packet Review `784a78d87f55f0f1439d1e3ea0694dd93ff8065c65d81ea34339e374b9c02370`, replace the nonexistent schema-v2 field assertion

```python
v['candidate_sha256'] == PC
```

with both exact schema-v2 bindings

```python
v['target_type'] == 'candidate'
v['target_sha256'] == PC
```

where `PC` remains exactly `b4dd5095b3bf36918eb90929590077d3b3a94c9078cfb1afa2867d9aa3deabd8`. The successor must preserve the registered `work_spec_sha256 == PWS` and `verdict == 'PASS'` assertions and every other scientific, source, donor, cache, timeout, focused-build, forbidden-token, axiom, path-census, and claim-ceiling term byte-for-byte in meaning. It may not import another repair, loosen a gate, reuse generation-0 execution evidence, or infer a PASS.

This correction follows the schema-v2 correction-edge rule: a `corrected` Decision binds the failed predecessor WorkSpec, consumes its terminal Review, and authorizes exactly the next generation. It does not mutate the predecessor object or its receipt.

## Credit boundary

No source, theorem, Lean-build, integration, empirical, scientific, seed, Nursery, Living Mind, safety, capacity, topology, NPD, basin, attraction, cue, recall, or architecture-rung credit is granted. Generation 1 must execute and earn its own Candidate, independent Review, and Decision under ordinary Foundation control.

No Lean command, test, build, CI job, scientific executable, seed read, or optional whole-object check was run in this Decision lane.
