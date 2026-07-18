# PHY-NUCLEOGENESIS-AUDIT adversarial artifact referee — 2026-07-17

**Verdict:** `FATAL`

**Referee:** `codex-phy-audit-referee`  
**Session:** `20260717T233157Z-codex-phy-audit-referee-15636561`  
**Role:** packet referee, distinct from the author  
**Immutable author artifact commit reviewed:** `bba692fd529d132ee42ecd957d34dc743d2ab966`  
**Author handoff commit:** `9cbed19`  
**Independence:** fresh-context procedural separation; not an independent scientific replication

## Outcome

The inventory, report, and reproducibility manifest are unusually candid, and the graph is mechanically
well formed. The packet nevertheless fails its central machine-addressable dependency-ledger criterion.
The graph omits the direct executable dependencies from the already-falsified Rust charge instrument into
five Rust consumers that actually call it. Four particle/nuclear sketch nodes are therefore not reachable
from `T-RUST-Q` at all. `U-RUST` is reachable only through its electromagnetic and gravitational diagnostic
branches; the graph does not encode the universe binary's own reported `M_sky` dependency.

This is not clerical dust. The report selects the topology instrument as the first vertical slice precisely
because it is "upstream of every particle, EM, gravity, and nucleogenesis output." The prose remembers the
load-bearing wire while the machine graph drops it. A consumer of the declared dependency artifact would
therefore under-propagate the instrument's falsified identity null into the proton, hydrogen, deuterium,
transmutation, and universe sketches.

No successor vertical-slice packet, expensive run, or physics promotion is authorized from this candidate.
Repair the graph, commit a new immutable audit candidate, and submit it to a fresh adversarial referee.

## Exact reviewed bytes

The four author artifacts at `bba692f` recompute to the packet-bound identities below.

| artifact | SHA-256 |
|---|---|
| `docs/PHY_NUCLEOGENESIS_AUDIT_INVENTORY_2026-07-17.md` | `10f3751534cfcad7eabad803302dc30b419a9b7108c2f23631f5117c4218f7a8` |
| `docs/PHY_NUCLEOGENESIS_DEPENDENCY_GRAPH_2026-07-17.json` | `de08130f42036e3e0ab78b1ebe2efd1d2d12ce26e44060b0ca8e3052435e0e33` |
| `docs/PHY_NUCLEOGENESIS_AUDIT_REPORT_2026-07-17.md` | `ba15372eea15b520c717d1953c26709cc203f9dd9a5dbcd00d5e72fddfc00bb0` |
| `docs/PHY_NUCLEOGENESIS_REPRO_MANIFEST_2026-07-17.json` | `82d9c2762cc218591db9328332425831b150b5e9328174c29326d5d47b8fa1f4` |

The handoff changes no author artifact byte relative to `bba692f`; it adds only the durable author-handoff
event.

## F1 — FATAL: the machine graph severs the failed topology instrument from five actual Rust consumers

The graph declares 67 nodes and 88 singly classified edges. Its outgoing `T-RUST-Q` targets are only:

- `T-RUST-CLUSTER` (`E023`);
- `A-GENESIS-RUST` (`E052`);
- `F-EM-RUST` (`E057`); and
- `F-GRAV-RUST` (`E068`).

There is no direct `T-RUST-Q` edge to any of:

- `Q-PROTON-RUST`;
- `A-HYDROGEN-RUST`;
- `A-DEUTERIUM-RUST`;
- `A-TRANSMUTATION-RUST`; or
- `U-RUST` for its `M_sky` output.

This is not an inference from filenames. The exact parent source bytes named by the manifest make the calls:

| consumer | exact call evidence | source SHA-256 |
|---|---|---|
| `proton_mass.rs` | `skyrmion_charge_dressed` at lines 304, 322, 397, 407, and 464; its outputs are printed and used in the advertised comparison | `ac51bf389c5941b6a78369abaf498b4dc0adb8495b3b586515f9beab5a128d41` |
| `hydrogen.rs` | calls at lines 253, 318, and 385; line 395 labels the value `B=1 Skyrmion charge` | `ad303df55274187036eeb374c23bf65a7f4b2d02487a5c5a96e511b3b3937fe3` |
| `deuterium.rs` | calls at lines 286, 308, 353, and 366; the measured proxy drives the printed deuterium alternatives | `e281b9b87e08eff15b00a70a34af4b4b226f8ba773662c64984d21d8d53f08de` |
| `transmutation.rs` | calls at lines 257, 265, 337, 385, and 394; initial/final values form the reported `M_sky` ratio | `006d182c7de24461f10575c9b3395fac1607be62b33e9764ac30299a3595d48e` |
| `universe.rs` | calls at lines 367 and 410, with per-site topology calls at 314, 336, 381, and 414; line 372 prints `M_sky` | `f06a62803fe976b93b24e38a0bf7824a19a956f3938ac081d35475509866b099` |

The `topology.rs` source SHA-256 is
`c51474f0e51ce9822240fc3f7e0b345e07ecfcffbec8f20b0d5232ea9d33e647`, matching the manifest.

A graph-closure check from `T-RUST-Q` returns `false` for `Q-PROTON-RUST`, `A-HYDROGEN-RUST`,
`A-DEUTERIUM-RUST`, and `A-TRANSMUTATION-RUST`. `U-RUST` returns `true` only because the graph carries
`T-RUST-Q -> F-EM-RUST -> U-RUST` and `T-RUST-Q -> F-GRAV-RUST -> U-RUST`. Those paths encode force
diagnostics, not the independently printed `M_sky` measurement, and cannot substitute for the missing edge.

The existing `T-SKYRMION -> Q-PROTON-RUST` edge also does not cure the defect. `T-SKYRMION` is an abstract
modeled-object node, and there is no graph path from the failed Rust estimator to it. The graph consequently
allows the proton sketch to borrow an unconnected "Skyrmion-like texture" while hiding the exact disputed
meter that the executable calls.

### Why F1 is fatal

The packet's objective and success criteria require every dependency actually used by the audited artifacts
to be machine-addressable and separately classified. This omission lands on the very dependency whose null
failure determined the ranked proof ladder. It therefore breaks both dependency completeness and honest
failure propagation. A prose caveat cannot repair a missing machine edge.

### Required repair

1. Add five explicit edges from `T-RUST-Q` to the five Rust consumer nodes above. Each must carry the single
   classification `executable Rust implementation`, exact source anchors, and a caveat that the edge records
   computation flow rather than physical identity.
2. Add a fail-closed graph check that requires these source-to-consumer dependencies and proves reachability
   from `T-RUST-Q` to every Rust particle/nuclear consumer named by the audit.
3. Update graph counts and any prose that freezes them. Do not rewrite or erase the existing failed-null,
   open-bridge, analogy, or retired-route edges.
4. Commit the repair as a new candidate and obtain a fresh referee verdict. This referee report remains an
   immutable FATAL record.

## Checks that survived the attack

The FATAL is narrow. These checks passed on the immutable candidate:

- all four audit artifact hashes match the packet-bound bytes;
- the graph contains exactly 67 unique node IDs and 88 unique edge IDs;
- every edge endpoint names an existing node;
- the ten required classification strings are unique, and every edge carries exactly one vocabulary member;
- the report's identity-null arithmetic agrees with direct substitution into `topology.rs:29-103`: an
  identity degree-four site contributes six copies of `atan(-0.1)/(4*pi)`, not zero;
- the author did not claim a rerun, preregistered replication, Standard Model, physical particle identity,
  or vacuum creation; and
- no author artifact changed between `bba692f` and the handoff commit.

These surviving properties do not average away F1. Machine-addressable provenance is a chain: one missing
load-bearing link is enough to make downstream failure propagation lie by omission.

## Review boundary and validation

This referee inspected immutable text/JSON and the exact cited parent source bytes. It did not edit the four
author artifacts or the claim; did not touch the parent mine; did not build or run Rust; did not launch a
simulation, calibration, or verdict; and did not work on N2.

Read-only validations used:

- SHA-256 recomputation for all four author artifacts and the six cited Rust source files;
- `jq` uniqueness, vocabulary, endpoint, direct-edge, and transitive-closure checks over the graph at
  `bba692f`;
- exact source-anchor inspection for all five missing dependencies; and
- `./foundationctl check --strict` on the clean author handoff before writing this report.

**Final referee token: `FATAL` — repair F1 and re-referee; do not advance the slice or run the engine.**
