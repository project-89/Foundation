# LM-ARCH-V3 capability-profile semantic seal — fresh hostile rereferee — 2026-07-11

**Verdict: PASS, for the static declaration seal only.**

The repair closes all three material findings in the immutable predecessor
`FATAL`. Source identity, ownership, provenance, description, budget semantics,
binding identity, and the selected consumer phase now fail closed on the exact
candidate. The complete order-normalized capability-profile registry is also
sealed. This does not implement a controller or constant, execute a capability,
or supply autonomy evidence. `LM-ARCH-V3` must remain `scout` and
`living_mind.json` must remain `synthesis_only`; this review promotes no claim,
rung, mechanism, capability, or scientific result.

A review finding nothing would be a failed review. This review found and
preserves the remaining declaration/runtime boundary below, but found no
material weakness inside the repaired static semantic contract.

## Independence and exact candidate

I reviewed in a fresh isolated worktree as packet referee
`fresh-lm-arch-v3-referee`. I did not author the candidate and performed no
scientific compute. The audited integration base was
`d2c5c96a64c581e44396ba53cdc6740ab753caf9`; the repair entered through
`76b67ae89e6728aa4aee044ce3f881b21eab60a0`, and the following handoff changed
only generated views plus its own event. The immutable predecessor report was
read before the repaired validator was tested.

| Reviewed object | Git blob at `d2c5c96` | SHA-256 | bytes |
|---|---|---:|---:|
| `docs/referee_transcripts/LM_ARCH_V3_CAPABILITY_PROFILE_REFEREE_2026-07-11.md` | `59ee174e8b5378ca8189f548923d42bdffa0bd46` | `3eb2fb42614d07f9fb7c5603d894e8ec2093b7008c9aa64c56ac97e074f97b3f` | 9,203 |
| `program/architecture/living_mind.json` | `b58d752cabd814add187fc45d2c06a008cc4a099` | `19762f8f4c655ec931e9823bf7ffdd89b89b981d46cc48dfea5c3599a6e418d9` | 245,384 |
| `program/schema/architecture.schema.json` | `da7ce1fae2f77e1d7069e7ef2ce0221ed8eec51b` | `91c2f7022501d12c438c8bf3851aff18cc2f0b9389ed05ebd685d7008cbe9d30` | 26,941 |
| `foundationctl` | `b34a47b4c4cf9015823ff9bfd96923abbda4d44f` | `afc92b29269401eb683a7b9156db50543ee742e3aa86e1704166ac944b3a8895` | 217,332 |
| `tests/test_foundationctl.py` | `64ba3832283f8980041d58ae36aeb86261b1d001` | `1fa063da9f83a9073d9e7733c28b3ae9e7a6ed1da64558e7dbfafb687b8e4300` | 63,820 |
| `docs/LIVING_MIND_CAPABILITY_PROFILE_SEMANTIC_SEAL_2026-07-11.md` | `8dd5301302780b9b5fcb6f3f13b42bb53a3fdb63` | `c033d81ecb189709e79182c444184e07b4fa74095da9b200dc39abd28ad94871` | 2,424 |
| `program/packets/LM-ARCH-V3.json` | `176027ffa6a7abf8cab11ff6ebdbe4bb8ef3f013` | `fb876b22d64863a0983cf5a7e89ed7fddfb28ce66433c614cae2e51cd5866ae2` | 5,136 |
| `program/events/20260711T210354Z-LM-ARCH-V3-handoff-abb361145b4d.json` | `0c34b740f9357672d2adb9169aff3ffa9466c399` | `888b5a7f6aed81efe188338bce1d1dc6f43aa0afe25ef57e02c13cfb1d44b7eb` | 1,808 |

## Independent closure reconstruction

I reconstructed every profile from raw organ input contracts, capability-path
nodes, the named ablation, included interfaces, allowed exogenous channels, and
profile bindings. I did not use the candidate's expected-count table for this
census.

| capability path | live required inputs | pre-binding orphans | post-profile non-unit sources |
|---|---:|---:|---:|
| `PATH-MINIMAL-ADAPTIVE` | 32 | 9 | 0 |
| `PATH-CONTINUAL-LANGUAGE` | 56 | 7 | 0 |
| `PATH-AUTONOMOUS-MIND` | 74 | 0 | 0 |
| `PATH-PI-PRODUCT` | 57 | 7 | 0 |
| `PATH-ANALOG` | 22 | 9 | 0 |

The orphan identities also reproduce exactly:

- Minimal adaptive: `BODY.directed_force`, `BODY.homeostatic_schedule`,
  `EAR.agency_gate`, `EAR.archive_replay`, `LEARNING.agency_gate`,
  `MOUTH.agency_decision`, `MOUTH.agency_gate`, `RETENTION.write_event`, and
  `TEMPORAL.agency_gate`.
- Continual language and Pi product: `EAR.agency_gate`, `EAR.archive_replay`,
  `LEARNING.agency_gate`, `MOUTH.agency_decision`, `MOUTH.agency_gate`,
  `RETENTION.write_event`, and `TEMPORAL.agency_gate`.
- Analog: `BODY.directed_force`, `BODY.homeostatic_schedule`,
  `EAR.agency_gate`, `EAR.archive_replay`, `EAR.world_observation`,
  `LEARNING.agency_gate`, `LEARNING.temporal_credit`,
  `MOUTH.agency_decision`, and `MOUTH.agency_gate`.

The profile bindings cover exactly 32 distinct global binding IDs, partitioned
`9 / 7 / 0 / 7 / 9`. After they are applied, every live required input has
exactly one active source.

## Closure of the predecessor FATAL

### F1 — source identity now fails closed

`CANONICAL_CAPABILITY_BINDING_SPECS` owns every reviewed source ID and
description. `canonical_capability_binding_contracts` derives the exact owner
and provenance class from the profile controller and binding type, then the
validator compares each full observed binding record for equality. The whole
profile record is independently covered by the registry seal.

The following mutations all produced validation errors:

- external source ID changed to `AGENCY.decision`;
- constant source ID changed to `ARCHIVE.replay_drive`;
- description changed to claim direct omitted-`ARCHIVE` copying;
- external source owner changed to `AGENCY`; and
- provenance changed from the external-controller class to the profile-constant
  class.

The first three, which previously passed with zero errors, now fail both the
full semantic record comparison and the registry hash. Owner and provenance
drift additionally trigger their dedicated checks.

### F2 — budget semantics now fail closed

Each mode maps to one exact quantity, limit, unit, and accounting record in
`PROFILE_BINDING_BUDGET_CONTRACTS`; both the full-record equality and a direct
budget comparison enforce it. The former accepted mutations
`unbounded_oracle_bits`, `oracle answers per action`, and
`not actually accounted` now each fail. An unrecognized `unbounded` limit also
fails the schema enum, the mode tuple, the budget comparison, and the registry
seal.

### F3 — profile identity and timing are now sealed

Every canonical binding ID, target, mode, source, selected clock and phase is
exact. Renaming `BIND-MINIMAL-MOUTH-DECISION` fails the exact-ID set check. The
otherwise target-legal `C2/before_C2_read` timing mutation fails the full
semantic record and profile seal. Swapping source records between the minimal
and continual profiles fails the full-record comparison, owner check, and
registry seal.

I independently serialized the complete profile registry with sorted JSON
object keys, profiles sorted by ID, bindings sorted by ID, and
`allowed_exogenous` sorted as a set-like field. Its SHA-256 is exactly:

```text
86d6f09983a8ee107505af0fec13d2a3708fae2926b7b90a308f7bf90bc85528
```

This equals `REQUIRED_CAPABILITY_PROFILE_REGISTRY_SHA256`. Reversing profile
order, binding order, or allowed-exogenous order remains valid, as it should.
Duplicating a profile, binding, or allowed-exogenous entry fails through the
seal plus the applicable duplicate/schema/one-source checks.

## Autonomy route

The autonomous nonlinguistic profile has zero profile bindings and zero
external-input bindings. Its controller is the included `AGENCY` organ, and the
three required routes are active after the language-removal ablation:

| interface | route | active |
|---|---|---|
| `IF-AGENCY-MOUTH` | `AGENCY.decision_gate -> MOUTH.agency_gate` | yes |
| `IF-AGENCY-MOUTH-DECISION` | `AGENCY.decision -> MOUTH.agency_decision` | yes |
| `IF-MOUTH-WORLD` | `MOUTH.action -> WORLD.action` | yes |

Removing the decision interface produces the explicit inactive-route error as
well as producer, ablation, and interface-seal failures. Adding an external
decision binding to the autonomous profile produces the explicit
`autonomous loop contains external controller bindings` error plus exact
binding-target, binding-ID, profile-seal, and duplicate-source failures.

## Remaining scope — not waived by PASS

1. The registry declares source identities and frozen-before-run provenance;
   it does not contain the future controller trace bytes, schedule values, or
   execution receipts. A dedicated non-synthesis packet must freeze those
   objects before execution.
2. `packet-frozen finite trace` is a static budget policy, not a concrete
   numerical event/bit/work limit. The executing packet must instantiate and
   account its exact finite budget; this review does not approve any such
   budget.
3. One-source closure is structural declaration consistency. It does not show
   that a producer is useful, that an organ works, that a trace is causal, or
   that a capability can run.
4. The seal is bound to these exact reviewed code and architecture blobs.
   Updating the canonical table or expected hash is a new candidate requiring
   a new review; a future self-consistent edit cannot borrow this PASS.

These limits are explicit in the candidate and are compatible with its
`scout` / `synthesis_only` status. Any attempt to treat this review as runtime,
capability, autonomy, or scientific evidence is outside its verdict.

## Commands and results

```text
./foundationctl check --strict
  PASS — 26 claims, 9 packets, 101 events, 18 organs, 186 Lean nodes

./foundationctl render --check
  PASS — PROGRAM VIEWS CURRENT

python3 -m unittest -q tests.test_foundationctl
  PASS — 27/27

independent in-memory census and hostile mutation probe
  PASS — exact 9/7/0/7/9 pre-binding orphans
  PASS — 32/56/74/57/22 live inputs, zero post-profile non-unit sources
  PASS — 32/32 distinct bindings and exact registry hash
  PASS — all predecessor mutations rejected
  PASS — order-only permutations accepted; duplicates rejected
  PASS — autonomy route present; route removal and external-decision injection rejected

git diff --check
  PASS before this report was added
```

## Decision

Return `PASS` for the exact capability-profile **static semantic seal** while
preserving the predecessor `FATAL` as immutable history. Do not transition the
packet. Keep `LM-ARCH-V3` at `scout`, keep the map `synthesis_only`, and require
a separately authored and reviewed non-synthesis packet before any rung or
capability can claim evidence.
