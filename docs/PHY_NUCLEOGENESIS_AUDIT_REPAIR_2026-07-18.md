# PHY-NUCLEOGENESIS-AUDIT referee repair R2

Date: 2026-07-18

Packet: `PHY-NUCLEOGENESIS-AUDIT`

Predecessor graph: `docs/PHY_NUCLEOGENESIS_DEPENDENCY_GRAPH_2026-07-17.json`, SHA-256 `de08130f42036e3e0ab78b1ebe2efd1d2d12ce26e44060b0ca8e3052435e0e33`, 54,145 bytes. It remains unchanged and keeps its fatal omission visible.

Repair graph: `docs/PHY_NUCLEOGENESIS_DEPENDENCY_GRAPH_R2_2026-07-18.json`

Fail-closed checker: `docs/PHY_NUCLEOGENESIS_GRAPH_CHECK_2026-07-18.py`

## Repair adjudication

The R2 graph freezes **67 nodes, 93 edges, and 23 contradictions**. It adds exactly five direct edges, E089--E093, from the defective Rust topology instrument `T-RUST-Q` into the Rust consumers that the first graph omitted:

| edge | consumer | exact call anchors |
|---|---|---|
| E089 | `proton_mass` | 304, 322, 397, 407, 464 |
| E090 | `hydrogen` | 253, 318, 385, 395 |
| E091 | `deuterium` | 286, 308, 353, 366 |
| E092 | `transmutation` | 257, 265, 337, 385, 394 |
| E093 | `universe` | per-site 314, 336, 381, 414; total `M_sky` 367, 410 |

Every new edge is classified only as `executable Rust implementation`. It records computation flow and propagates the exact identity-null failure; it does not identify a proton, electron, atom, neutron, deuteron, isotope, physical charge, physical mass, universe, or force sector. The original E001--E088 edges remain in order and retain every open, falsified/retired, and analogy classification.

## Mechanical guard

The checker first hashes the immutable 54,145-byte predecessor. It then requires exact preservation of its nodes, E001--E088, bridge audit, ranked slices, adjudication, and every old contradiction field/reference before checking the R2 additions. It independently freezes the ten-class vocabulary, complete E001--E093 and C01--C23 sequences, counts, endpoints, source anchors, direct-edge classifications and interpretation caveats. It requires reachability from `T-RUST-Q` to the clusterer, proton, hydrogen, deuterium, transmutation, genesis, EM, gravity, and universe consumers. It also freezes all 18 open, 5 falsified/retired, and 10 analogy/speculation edges from the predecessor graph and requires the five new direct dependencies in fatal contradiction C01.

The positive command is:

```text
python3 docs/PHY_NUCLEOGENESIS_GRAPH_CHECK_2026-07-18.py
```

The in-memory negative control deletes E089 and requires the checker to return an E089 error. This is a graph-integrity test, not a simulation and not a physical verdict.

## Stopping rule

No topology-instrument slice, proton/electron slice, genesis, universe, atomic, force-sector, transmutation, or other expensive run may advance from this audit until a fresh referee reviews the immutable R2 graph, checker, and repair addendum. Weak/electroweak mixing and W/Z masses remain explicitly open and absent from Rust.
