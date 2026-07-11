# LM-ARCH-V3 capability-profile port closure — fresh hostile referee — 2026-07-11

**Verdict: FATAL.**

The candidate repairs the concrete orphan-port defect, but the validator does
not yet enforce the candidate's own typed-source and accounted-budget claims.
Material source, budget, identity, and timing drift passes
`architecture_validation_errors` with zero errors. `LM-ARCH-V3` must remain
`scout`, the map must remain `synthesis_only`, and this review promotes no
claim, rung, mechanism, capability, autonomy result, or scientific evidence.

## Independence and exact candidate

I reviewed in a fresh worktree as packet referee
`fresh-lm-arch-v3-referee`. I did not author the repair and performed no
scientific compute. The audited integration base was
`8e2900b074c9583df888cb2396fbc17ee33d1dd7`. The builder's source commit was
`6d3b77be7234a5cca71548e00fed8e362d7521f9`; its relevant candidate blobs are
byte-identical in the integration base. The integrated repair commit is
`51e4f80e1242608170debf449d49475122d71efb`.

| Reviewed object | Git blob at `8e2900b` | SHA-256 |
|---|---|---|
| `program/architecture/living_mind.json` | `0211059ea628706d855e4a0268e2ff2783f124ea` | `839f985a85e0707b7b8f799ed23f2fe0ca1bf9441ec33e641974905f8c4713b8` |
| `program/schema/architecture.schema.json` | `2a05c800c9f80b72ae57887a936049c6d4314802` | `492bd88e6b30af9ea2f4faf4d1189bfcd3f6e3d7b37e1a2a274e5aba152152ed` |
| `foundationctl` | `956131b75733335fc0c27b7c6a49dd91c53dbd5a` | `8359e8b49640b028ad5a1b3c040f9eef905130924ec5dffbed73aa103f71ff6d` |
| `tests/test_foundationctl.py` | `d9842f3017ff54635c18ed9a4b509d99a9dbee5b` | `ce2d6d792796b61b160bf17d88ef431189e07a6dbd6312d30df5e82c4c60d5b0` |
| `docs/LIVING_MIND_CAPABILITY_PROFILE_REPAIR_2026-07-11.md` | `5b84e12f4656fdd083e04a894292be8be680fbf4` | `4f7a84ba9bb8e1afce03dbdbea88bc6d47f3c92650d9e28b36edad9b4a0c5208` |
| `program/packets/LM-ARCH-V3.json` | `7381b2ca7a7a4dfa58a9b3b62cc717087122d256` | `60442bb0d12f67d6d47a843bda66ebb5524eaa7d49dfd55232a12f8839286c8a` |
| `program/events/20260711T203844Z-LM-ARCH-V3-handoff-e12d4d27ec95.json` | `ecad199db7a265a2d10d0b223582a9702064bf8e` | `3bcb555c90bfb5476827651ce5f61b478bea88f9ba1ba55f56d6d849399f1f81` |

The handoff names the same builder commit and honestly says the packet remains
at scout. The packet names this independent referee role, remains `scout` with
`work_kind: synthesis`, and makes first-rung closure a separate future
non-synthesis lifecycle.

## What the repair gets right

I independently reconstructed each profile from organ input contracts,
included nodes, active included interfaces, allowed exogenous channels,
organ-port source availability, and the named ablation. Before profile
bindings, the exact orphan counts are:

| capability path | orphaned live required inputs |
|---|---:|
| `PATH-MINIMAL-ADAPTIVE` | 9 |
| `PATH-CONTINUAL-LANGUAGE` | 7 |
| `PATH-AUTONOMOUS-MIND` | 0 |
| `PATH-PI-PRODUCT` | 7 |
| `PATH-ANALOG` | 9 |

The orphan identities also match the binding targets. After applying the
candidate profiles, all 32 / 56 / 74 / 57 / 22 live required inputs,
respectively, have exactly one active source. Interfaces from omitted organs
are inactive, as they must be.

The autonomous profile is the only zero-binding profile. It includes `AGENCY`
and retains the active routes `IF-AGENCY-MOUTH`,
`IF-AGENCY-MOUTH-DECISION`, and `IF-MOUTH-WORLD`. All four other profiles are
explicitly `non_autonomous_external_controller`; every profile and binding has
`counts_as_autonomy_evidence=false`. The Pi path asks only for
`externally_scripted_grounded_loop`, and its purpose and controller both say
that the workload is externally scripted. These are real declaration-level
improvements, not evidence that any capability works.

## Fatal findings

### F1 — source identity is user-asserted, not fail-closed

The validator checks `source.kind`, but it neither registers nor seals binding
source identities. Two hostile mutations pass with **zero validation errors**:

1. Change `BIND-MINIMAL-MOUTH-DECISION.source.id` from
   `minimal-decision-script` to `AGENCY.decision` while retaining the allowed
   `external_controller` tag.
2. Change `BIND-MINIMAL-EAR-REPLAY-OFF.source.id` from
   `minimal-replay-off` to `ARCHIVE.replay_drive` while retaining the allowed
   `profile_constant` tag.

Changing a source description to say that it directly copies an omitted organ
also passes. The literal `organ_port` enum mutation is rejected, but the same
organ identity survives behind an allowed tag. Therefore the builder note's
rule that a binding cannot name an organ producer is not enforced; the tag is
the declaration under review, so checking only that tag is circular.

### F2 — the claimed accounted budget has unvalidated semantics

`budget.limit` is constrained by mode, but `budget.quantity`, `budget.units`,
and `budget.accounting` are arbitrary nonempty strings. Independently changing
those fields to `unbounded_oracle_bits`, `oracle answers per action`, and
`not actually accounted` each passes with **zero validation errors**. The
shape is typed, but the information/work budget is not semantically bound to
the mode, source, target, or reviewed profile contract. This permits an oracle
budget to wear an accepted string-shaped costume.

### F3 — the reviewed profile registry is not sealed

The validator seals ports, interfaces, exogenous channels, gaps, and ladder
contracts, but not the complete capability-profile registry. Renaming
`BIND-MINIMAL-MOUTH-DECISION` passes. More materially, moving its consumer from
`C5/before_C5_read` to the other port-allowed clock
`C2/before_C2_read` passes with zero errors, changing the external decision's
execution phase. The current target sets and a few scalar profile fields are
hard-coded, but exact binding IDs, source identities, source descriptions,
budget semantics, and selected legal clocks are not. A strict check can thus
accept a materially different execution profile without a fresh review.

F1 and F2 are independently fatal because exact source identity and accounted
budget are explicit success criteria of this repair. F3 is the mechanism that
allows both defects to survive future strict validation.

## Hostile mutation matrix

| Mutation | Result |
|---|---|
| allowed exogenous retargeted to overlap a profile binding | rejected; one-source check reports two active sources |
| required autonomous port added to the disabled set | rejected by the exact ablation contract |
| profile/path link drift | rejected |
| literal `organ_port` source-kind smuggling | rejected |
| organ identity hidden behind an allowed source-kind tag | **accepted with zero errors** |
| `NaN`, infinity, or negative numeric `budget.limit` | rejected by schema and mode contract |
| arbitrary budget quantity, units, or accounting text | **accepted with zero errors** |
| external-input binding added to autonomous profile | rejected by exact targets, one-source closure, and autonomy guard |
| binding ID or selected alternate legal consumer clock changed | **accepted with zero errors** |

## Required repair before rereview

1. Seal a canonical, order-normalized semantic registry for every capability
   profile and binding, analogous to the existing port/interface/exogenous
   registry seals. The candidate registry currently hashes to
   `e0999b248cac5108ad0789a8ad62a91deafbbda5559271cb61fe9bb51312ee54`
   under `foundationctl.record_sha256` after sorting profiles by ID.
2. Register each source identity and its owner/class. Reject organ-shaped or
   undeclared source IDs, and require external-input bindings to reference a
   declared channel of the profile's exact external controller. Constants must
   reference a declared frozen value, not a free-form identity.
3. Extend the binding mode contract to exact budget quantity, units, limit,
   and accounting policy (or a registered budget-policy ID), and pin the exact
   chosen consumer clock/phase.
4. Add fail-closed tests for the accepted mutations above. A fresh referee must
   rerun both the pre-binding census and post-binding one-source closure on the
   repaired exact blobs.

## Commands and results

```text
./foundationctl check --strict
  PASS — 26 claims, 9 packets, 98 events, 18 organs, 186 Lean nodes

./foundationctl render --check
  PASS — PROGRAM VIEWS CURRENT

python3 -m unittest -v tests.test_foundationctl
  PASS — 27/27

python3 -m unittest -v \
  tests.test_foundationctl_integration.ControlPlaneIntegrationTests.test_strict_referee_event_requires_exact_reviewed_commit_blob
  PASS — 1/1

python3 -m unittest -v \
  tests.test_foundationctl_integration.ControlPlaneIntegrationTests.test_referee_report_must_be_exactly_committed_at_head
  PASS — 1/1

git diff --check
  PASS before the referee report was added
```

## Decision

Return `FATAL` for the exact capability-profile repair candidate. Preserve its
useful port-closure work, but do not treat the source and budget declarations
as machine-checked until the semantic profile registry is sealed and the
accepted mutations fail closed. Keep `LM-ARCH-V3` at `scout` and
`living_mind.json` at `synthesis_only`; no claim or experiment rung moves.
