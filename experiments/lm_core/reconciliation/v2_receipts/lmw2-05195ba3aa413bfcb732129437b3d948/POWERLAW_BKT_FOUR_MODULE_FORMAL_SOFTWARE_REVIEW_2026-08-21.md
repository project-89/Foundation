# Power-law/BKT four-module formal software review

Verdict: **PASS**

Review target:

- Work: `lmw2-05195ba3aa413bfcb732129437b3d948`
- WorkSpec: `58c93ee05030154d548cd41f9cdb568c3487a901882afb1ad80527218182cd07`
- Candidate: `e455f7047450757b59f051d7323da74fb8b126036965678ec429589213247baa`
- Candidate content commit/tree: `e08e2e495efe837f2eaa85abe5594e59a1542229` /
  `d58c62aec8fe92ae89b6ca0f36cbabda8adff660`
- Candidate publication: `e3c1269e95163d7097ecd771bf882ce1a4183de6`
- Producer closed tip/tree: `2d19d45571660a05e4b7638dd69dc4f97403c9c2` /
  `aaefba72ebd6f8ff3ebec010e71d5ae77b640239`
- Source/prereg custody Decision: `9c1ae0c66962d5f5ac21598b195d2b16b09b6ee648fc319ef341f9282c9739c7`

## Exact topology and receipt-only Candidate

The Candidate content commit is the sole-parent child of clean authority commit
`9d0541cb3670c93043af881265eaebe7bd322fca`, tree
`2904fd8b4731bf5520650126d0afa6dd471dcd2b`. It adds exactly one path: the focused operational
receipt. Candidate publication is its direct child and adds only the immutable Candidate object;
producer close is the direct child of publication and adds only its handoff event. The Candidate
therefore changes no Lean source, build configuration, cache input, or generated registry.

`foundationctl lm-work-object-check` passes the exact ten-object affected causal closure at the
producer tip. It binds the complete source/prereg custody Decision above, reports a clean merge state,
and has the sole pre-Review blocker `missing_review:software`.

The focused receipt
`CHECK_POWERLAW_BKT_FOUR_MODULE_FORMAL_EXACT.operational.json` is 6,252 bytes with SHA-256
`76f6df847ede55335ddd49c4a82158471dae07d65dd3eff4e9c47e49ae85df24`. Its Candidate inventory
mode/blob/byte/hash seal agrees exactly. The receipt binds the WorkSpec, command, environment, clean
authority, producer, and exit code zero. Its stdout is 5,205 bytes with SHA-256
`25c55fb053f072e35959b738e1bd8b321800eee80e7b2d0207616ffa1ce99b09`; stderr is empty with the
standard empty SHA-256. Both are untruncated in the retained run archive.

## Four exact source seals

The command checks and the reviewed tree contains exactly these source identities:

1. `PowerLawMemoryHorizon.lean` — 5,050 bytes, SHA-256
   `3bdebaeb17ef8bd354227835d10bdfffa66e021ccfc850888a86d2a045da2dcc`, blob
   `1bd68a0e781de62e0c7d72a41cacc7b8da69eeaf`.
2. `PersistenceQualifiedRichness.lean` — 8,919 bytes, SHA-256
   `64af6adad0e186a8e23cea2b1f7e489a9a99c0a228031a757ca995692790cb9d`, blob
   `1b29e75bda486473e61c793fb15f3764d87539dd`.
3. `FiniteTorusPowerEnvelope.lean` — 15,551 bytes, SHA-256
   `fc781b2943bb1f69a1acf82137cf4a94075d040345f6533765e87fd2242672f7`, blob
   `51c2fc118126411a2fd50eef3114e72f2ce04067`.
4. `SpatialTemporalMemoryBridge.lean` — 14,370 bytes, SHA-256
   `f15bd48fd486d03645bdb21a5d2d63288a5f8e2fbf15a7def2b972695d597f23`, blob
   `03c63d96498d8ade8f5e68a8e99df33daecc89e9`.

All modes are `100644`. These bytes are unchanged from source Candidate/integration commit
`c474f0593de4f287cc46fba170dc60089ac148e3`, are ancestral to the formal Candidate, and match every
pre-build and post-build assertion in the exact command.

## Toolchain and copy-on-write custody

The retained operational run receipt is 8,682 bytes with raw SHA-256
`5effca3317c2b8976489455dfc697c09e0981682d6ef324ae20675ceaf0afe75`; its embedded receipt digest is
`ab2dd2bfdb63059665a088e58ed85912e78ff68fc573658332f1f51c22a94774`. It records run ID
`20260821T101318Z-37b3d948-check-powerlaw-bkt-four--506a4c6a`, PASS, exit zero, 192.122738 seconds,
clean terminal Git status, successful lifecycle cleanup, and source-after identity equal to the producer
closed tip.

Formal cache status is `verified_copy_on_write` with clone method `clonefile`. The runner source refuses
a physical-copy fallback: it verifies the canonical cache, clones by clonefile/reflink only, and verifies
the isolated copy again. The source and isolated worktree receipts are identical:

- `All targets up-to-date (8492 jobs).`
- cache key `foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9`;
- 8,113 Mathlib artifacts.

`ci/lean_cache.py verify` binds `lean-toolchain` and `lake-manifest.json`, requires exact detached package
revisions, runs Lake's rehashing no-build/no-cache preflight, and compares the artifact census with the
cache receipt. The exact command additionally requires toolchain `leanprover/lean4:v4.31.0-rc1`, a
regular non-symlink `.lake`, at least 8,113 Mathlib `.olean` files, and Mathlib commit
`d568c8c09630de097a046763c17b9ea99f95f950` before compilation.

## Recorded build and axiom audit

The retained stdout matches the focused receipt exactly. It records all four requested targets as built:

- `[8519/8522]` `PowerLawMemoryHorizon`;
- `[8520/8522]` `PersistenceQualifiedRichness`;
- `[8521/8522]` `FiniteTorusPowerEnvelope`;
- `[8522/8522]` `SpatialTemporalMemoryBridge`;
- terminal `Build completed successfully (8522 jobs)`.

The only build diagnostics are two pre-existing deprecation warnings replayed from `Kuramoto.lean`; they
do not concern any of the four sealed modules. The command uses one focused four-target
`lake --no-cache build`; this is not a full-project or CI run.

Before compilation, the exact command checks the four byte/hash seals and rejects whole-word source tokens
`sorry`, `admit`, `axiom`, and `unsafe`. The same command rechecks all four seals and clean Git status after
the build. Its terminal marker states that the four exact modules elaborated and the Candidate remained
receipt-only.

The generated temporary audit imports exactly the four modules and issues `#print axioms` for every theorem
declared in them: six from `PowerLawMemoryHorizon`, seven from `PersistenceQualifiedRichness`, nine from
`FiniteTorusPowerEnvelope`, and eight from `SpatialTemporalMemoryBridge`. The retained stdout contains
exactly thirty named axiom reports, including the four theorem declarations referenced by the theorem-graph
registration nodes. Every report is a subset of `propext`, `Classical.choice`, and `Quot.sound`; there is no
`sorryAx`. The command requires all thirty exact declaration names to occur, rejects any extra axiom, and
deletes its temporary audit file in `finally`.

## Exact mathematical ceiling

- `PowerLawMemoryHorizon` proves monotonic finite cutoff sums, a uniform geometric upper bound, a finite
  power lower bound, and divergence of the ideal cutoff horizon for a supplied positive shifted power
  kernel with exponent at most one. It proves persistence, not task memory or finite-device capacity.
- `PersistenceQualifiedRichness` keeps six richness coordinates in distinct types, gives monotonic scalar
  richness only under nonnegative frozen weights and componentwise evidence, advances protected rank by one
  only for an explicit orthonormal nonzero innovation, and makes `C = I rho` nondecreasing only when an
  explicit cross-sector compensation receipt pays the product debt. It proves no NPD-to-learning or
  persistence-to-rank causation.
- `FiniteTorusPowerEnvelope` preserves `1/L^2` normalization and converts supplied finite-torus mode and
  continuum-log-band receipts into a two-sided Gaussian Green-kernel power sandwich. An interacting
  cosine-XY correlation receives only a conditional upper envelope through a separate receipt. There is no
  BKT transition, concrete Fourier construction, matching interacting lower bound, or task-memory theorem.
- `SpatialTemporalMemoryBridge` derives an unbounded family of connected task-signal cutoff horizons only
  from supplied dynamic scaling, carrier lower envelope, positive amplitude/gain, and task-readability
  receipts. Its non-injectivity theorem formally shows that carrier coordinates alone do not determine task
  signal. It proves neither fixed-device capacity nor that NPD creates memory or a readout.

The modules are not imported by the Foundation umbrella and this Candidate performs no registry generation.

## Adversarial attacks

- **SOURCE_SUBSTITUTION:** resisted by four exact byte/hash/blob seals, unchanged source-lineage ancestry,
  pre/post command checks, and a receipt-only Candidate diff.
- **CACHE_ALIAS_OR_PHYSICAL_COPY:** resisted by canonical and isolated verification plus the runner's
  fail-closed clonefile/reflink-only copy-on-write path.
- **TOOLCHAIN_OR_DEPENDENCY_DRIFT:** resisted by the exact Lean toolchain, manifest-derived cache key,
  detached package checks, Mathlib commit assertion, and 8,113-artifact census.
- **PARTIAL_BUILD_OR_TARGET_SUBSTITUTION:** resisted by one exact four-target argv and the four terminal
  target markers followed by successful completion of all 8,522 jobs.
- **FORBIDDEN_PLACEHOLDER_LAUNDERING:** resisted by the whole-word four-token scan before compilation and
  the absence of `sorryAx` in the retained axiom output.
- **AXIOM_AUDIT_OMISSION:** resisted by thirty exact names, source theorem census `6+7+9+8`, thirty retained
  reports, and the allowed-axiom subset check.
- **CONDITIONAL_THEOREM_AS_PHYSICS:** resisted by typed receipt premises, explicit obstruction theorems,
  source comments, Rung-0 claim ceiling, and absence of experiments or device evidence.
- **FOCUSED_BUILD_AS_UMBRELLA_OR_CI:** resisted by the receipt-only diff, exact four-target command, absent
  umbrella import/registry generation, and explicit no-CI ceiling.

There are no punches. This PASS qualifies only conditional Rung-0 kernel elaboration and the focused axiom
surface for these four exact files. It grants no new source custody, umbrella import, theorem-registry
discovery, full-project or CI qualification, BKT/QLRO/critical-point result, temporal or task memory,
persistence-as-memory, NPD causation, NPD-to-learning, richness-causes-learning, empirical result,
experiment, device, Physical Nursery, Living Mind, integration, safety, capability, or architecture-rung
credit.

This Review did not rerun Lean, Lake, the cache verifier, CI, a theorem audit, source build, experiment, or
scientific code. It inspected immutable Git objects, the exact focused receipt, retained run receipt and
hash-matching output, cache/toolchain source, and the four sealed Lean files only.
