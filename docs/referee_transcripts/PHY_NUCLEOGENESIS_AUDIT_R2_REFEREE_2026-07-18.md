# PHY-NUCLEOGENESIS-AUDIT adversarial R2 artifact referee — 2026-07-18

**Verdict:** `PASS-WITH-PUNCHES`

**Referee:** `codex-phy-audit-r2-referee`

**Session:** `20260718T004651Z-codex-phy-audit-r2-referee-1ae60fda`

**Role:** packet auditor, distinct from the author, first referee, and repair integrator

**Immutable repair cohort candidate reviewed:** `2a96ab883765da90a3e52bd663842523bc53be7b`

**Integrator handoff commit inspected:** `50c4d47bba78648b70f58c39aa1fa7ee8d638940`

**Independence:** fresh-context procedural separation; not an independent scientific replication

## Outcome

R1 finding F1 is repaired. The R2 graph preserves all 67 predecessor nodes and E001--E088 exactly,
then adds exactly five direct `executable Rust implementation` edges E089--E093 from `T-RUST-Q` to
the five omitted consumers. The cited parent bytes confirm that `proton_mass`, `hydrogen`,
`deuterium`, `transmutation`, and `universe` really call the disputed Rust topology routines at the
declared lines. Each new edge explicitly limits itself to executable computation flow and carries the
identity-null failure into the corresponding contradiction. It does not promote the meter to physical
charge, particle, atom, nucleus, force, or universe identity.

The fail-closed checker passed on the immutable R2 bytes. Six independently planted mutations were
rejected: deleting E089, reclassifying E090, deleting an E091 source anchor, weakening E092's physical-
identity caveat, deleting E093 from fatal contradiction C01, and mutating predecessor edge E021. The
repair is therefore accepted as an honest dependency-ledger repair, not as evidence that the topology
instrument is valid. The instrument remains falsified on its identity null and remains the mandatory
first Lean/reference/Rust slice.

This verdict authorizes closure of the narrow audit repair and drafting of a separately reviewed,
Lean-first topology-instrument migration packet. It authorizes no topology verdict, particle claim,
force-sector claim, atomic/nuclear claim, expensive simulation, or packet-stage promotion by itself.

## Exact reviewed bytes and receipt cohort

| artifact | bytes | SHA-256 | receipt |
|---|---:|---|---|
| predecessor graph `docs/PHY_NUCLEOGENESIS_DEPENDENCY_GRAPH_2026-07-17.json` | 54,145 | `de08130f42036e3e0ab78b1ebe2efd1d2d12ce26e44060b0ca8e3052435e0e33` | preserved predecessor receipt `20260717T225534Z-PHY-NUCLEOGENESIS-AUDIT-artifact-7bd134602c93` |
| R2 graph `docs/PHY_NUCLEOGENESIS_DEPENDENCY_GRAPH_R2_2026-07-18.json` | 59,131 | `ec575fd10952e4c7427b5c71d41338a255227fec50ea79a4ccda22aad0ada60a` | `20260718T003625Z-PHY-NUCLEOGENESIS-AUDIT-artifact-39518e3f8f14` |
| checker `docs/PHY_NUCLEOGENESIS_GRAPH_CHECK_2026-07-18.py` | 13,054 | `1414d6224299ca0f1fbd3f41ac8ec0a60321308476189b1a4be23f672fd7cfa5` | `20260718T003656Z-PHY-NUCLEOGENESIS-AUDIT-artifact-95334edde3af` |
| repair addendum `docs/PHY_NUCLEOGENESIS_AUDIT_REPAIR_2026-07-18.md` | 2,847 | `cb04f3f20ef3b14a1712e84ba77381919cc08928a7c6deed4316ed52c778d8e6` | `20260718T003727Z-PHY-NUCLEOGENESIS-AUDIT-artifact-a28f239b5996` |
| immutable R1 FATAL report `docs/referee_transcripts/PHY_NUCLEOGENESIS_AUDIT_REFEREE_2026-07-17.md` | 8,075 | `df73f84370fcecc1360a10fb880f8cfebcb8cd5f651c20ae9075dacdc950af69` | preserved R1 evidence |

The three R2 artifacts at candidate `2a96ab8` are byte-identical to their receipt-bearing artifact commit
`58770871687e348a27c90404ca7f50a2ddd400b2`. The candidate adds only packet binding over that cohort;
the later `50c4d47` commit adds only the integrator handoff event.

## R1 F1 closure

Independent comparison, not the repair checker's own assertion, found:

- the R2 `nodes` array is byte-for-byte JSON-equivalent to the predecessor `nodes` array;
- R2 `edges[0:88]` is byte-for-byte JSON-equivalent to predecessor E001--E088;
- the only appended edge IDs are the ordered sequence E089--E093;
- all five appended edges have source `T-RUST-Q` and the single classification
  `executable Rust implementation`;
- the graph freezes 67 nodes, 93 edges, and 23 contradictions; and
- every old open, falsified/retired, and analogy/speculation edge remains in place.

The exact relevant parent source bytes still recompute to the hashes in the original inventory and
reproducibility manifest:

| repaired edge | actual call sites inspected | source SHA-256 | disposition |
|---|---|---|---|
| E089, `Q-PROTON-RUST` | `proton_mass.rs:304,322,397,407,464` call `skyrmion_charge_dressed` | `ac51bf389c5941b6a78369abaf498b4dc0adb8495b3b586515f9beab5a128d41` | exact computation-flow dependency |
| E090, `A-HYDROGEN-RUST` | `hydrogen.rs:253,318,385` call the dressed meter; `:395` labels the result `B=1` | `ad303df55274187036eeb374c23bf65a7f4b2d02487a5c5a96e511b3b3937fe3` | exact dependency; physical label remains unsupported |
| E091, `A-DEUTERIUM-RUST` | `deuterium.rs:286,308,353,366` call the dressed meter | `e281b9b87e08eff15b00a70a34af4b4b226f8ba773662c64984d21d8d53f08de` | exact computation-flow dependency |
| E092, `A-TRANSMUTATION-RUST` | `transmutation.rs:257,265,337,385,394` call the dressed meter | `006d182c7de24461f10575c9b3395fac1607be62b33e9764ac30299a3595d48e` | exact computation-flow dependency |
| E093, `U-RUST` | `universe.rs:314,336,381,414` call the per-site meter; `:367,410` call the dressed total | `f06a62803fe976b93b24e38a0bf7824a19a956f3938ac081d35475509866b099` | exact direct universe dependency, distinct from EM/gravity routes |

`topology.rs` itself recomputes to
`c51474f0e51ce9822240fc3f7e0b345e07ecfcffbec8f20b0d5232ea9d33e647`. Its bare/per-site formula at
lines 29--103 and dressed counterpart at lines 273--331 share the disputed atan trace construction.
Its identity test at lines 459--474 checks only finiteness while claiming in comments that the value
should tend to zero. Thus E089--E093 correctly propagate C01; they do not repair the scientific meter.

The parent mine was read-only during this review. At observation it had moved to HEAD
`d7f8d5da64816eccd2e3c360e00396fef027f21a` with tree
`e119aa756f1cdcf85d9f8e091ba6165f24d3877b` and remained dirty. The six relevant source files above
nevertheless matched their inventoried SHA-256 values. Ambient parent HEAD is not a replacement for the
recorded blob and content identities.

## Reproduced positive and adversarial negative checks

Positive command:

```text
python3 docs/PHY_NUCLEOGENESIS_GRAPH_CHECK_2026-07-18.py
```

Observed token:

```text
PHY NUCLEOGENESIS GRAPH CHECK PASS: 67 nodes, 93 edges, 23 contradictions, 5 direct charge consumers, 9 reachable Rust consumers
```

Independent in-memory mutations, each applied to a fresh copy of the immutable graph, produced at least
one fail-closed error:

| planted mutation | required rejection observed |
|---|---|
| delete E089 | count drift and missing E089/direct proton dependency |
| change E090 classification to `open` | E090 must be executable Rust implementation |
| remove `deuterium.rs:366` from E091 | exact source anchor missing |
| replace E092 caveat with `Computation only.` | computation-flow/physical-identity separation missing |
| remove E093 from C01 | fatal propagation omits E093 |
| rewrite predecessor E021 caveat in R2 | E001--E088 predecessor preservation failure |

The ordinary Foundation program gate also passed before this report was written:

```text
PROGRAM CHECK PASS: 27 claims, 10 packets, 211 events, 18 organs, 187 Lean nodes
```

No Rust binary, simulation, calibration, verdict run, or Lean physics build was launched.

## Material punches

### P1 — the graph checker is not part of the strict or CI gate

Repository search finds the checker in the packet, receipts, addendum, graph contract, and checker itself,
but not in `ci/check.sh`, the Foundation test suite, or the strict program compiler. Therefore
`./foundationctl check --strict` does **not** mean the physics dependency graph check ran. The current
candidate is acceptable because this referee executed the exact content-addressed checker and adversarial
mutations, but a successor must either wire an explicitly scoped regression into CI or require a dedicated
execution receipt. Until then, never describe this guard as Foundation-strict-enforced.

### P2 — exact anchors are frozen strings, not source-semantic verification

The checker requires line-anchor strings but does not parse Rust or recompute the parent source hashes.
This referee independently verified the hashes and calls, so the current repair survives. The parent mine
is moving and dirty, however. The topology migration packet must provenance-import the exact Rust blobs and
compile/test only a frozen source/config/toolchain cohort; it must not silently consume the ambient parent
checkout.

### P3 — the planted negatives are not a built-in checker mode

The default command exercises only the positive graph. The addendum names deletion of E089, but the checker
does not expose a self-test that automatically plants it or the stronger mutations above. Preserve these
negative cases as executable regression fixtures in the Lean-first topology-instrument packet. That packet
must also add the scientific planted positive and strongest identity/gauge-equivalent nulls; graph mutation
tests certify ledger plumbing, not topology.

These are material process punches, not hidden scientific promotions and not grounds to resurrect R1 F1.
They must be inherited by the next packet rather than erased from this audit.

## Authorization boundary

The repaired audit may close as a provenance/dependency milestone. The next falsifiable rung is the exact
finite topology-instrument contract: Lean theorem first, frozen Rust-to-independent-reference conformance,
deterministic certificate, planted positive, and identity/globally rotated/locally gauge-equivalent/smooth-
trivial nulls. A failed null returns `TOPOLOGY_INSTRUMENT_INVALID` and blocks every downstream electron,
proton, genesis, atomic, nuclear, EM, gravity, and universe claim.

Only after that instrument passes may separately certified electron and proton slices begin; atomic,
force-sector, and large-scale simulations remain later rungs. Weak/electroweak mixing and W/Z masses remain
explicitly open and absent from Rust. Existing outputs remain retrospective provenance, not preregistered
replication.

**Final referee token: `PASS-WITH-PUNCHES` — R1 F1 is repaired; preserve P1--P3 and do not run the engine.**
