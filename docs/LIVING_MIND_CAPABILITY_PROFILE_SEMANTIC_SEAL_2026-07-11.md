# LM-ARCH-V3 capability-profile semantic seal — builder follow-up

**Date:** 2026-07-11  
**Status:** builder-authored follow-up candidate; not a referee verdict  
**Predecessor verdict:** immutable `FATAL` in
`docs/referee_transcripts/LM_ARCH_V3_CAPABILITY_PROFILE_REFEREE_2026-07-11.md`  
**Packet:** `LM-ARCH-V3` remains `scout`; map remains `synthesis_only`

## Repair

The first port-closure repair correctly supplied one active source to every
live required capability-path input, but it sealed only binding shape. Allowed
source tags could hide arbitrary identities and descriptions, budget text
could become oracle prose, and a binding could change identity or select a
different target-legal clock.

`foundationctl` now owns one canonical table of all 32 binding identities. It
generates the complete expected binding record from:

- exact profile ID, binding ID, target, mode, source ID and description, and
  selected consumer clock;
- an exact mode budget contract covering quantity, finite limit, units, and
  accounting rule;
- the already sealed target input-port payload contract; and
- the exact profile controller, which determines whether the source is a
  profile-owned frozen constant or a channel owned by that external
  controller.

Each JSON source now declares that owner and one of two frozen-before-run
provenance classes. The generated full record is compared for equality with
the architecture record. In addition, the complete order-normalized profile
registry is sealed at
`86d6f09983a8ee107505af0fec13d2a3708fae2926b7b90a308f7bf90bc85528`.

## FATAL counterexamples converted to regressions

The mutation suite now rejects:

1. `AGENCY.decision` hidden under an `external_controller` tag;
2. `ARCHIVE.replay_drive` hidden under a `profile_constant` tag;
3. a source description claiming direct omitted-organ copying;
4. arbitrary budget quantity, units, or accounting prose;
5. binding-ID drift;
6. the alternate target-legal `C2/before_C2_read` decision phase;
7. a cross-profile source-record swap; and
8. whole-profile semantic drift outside the per-binding table.

## Boundary

This is a static declaration seal, not evidence that a constant or controller
trace exists, is useful, or is scientifically legitimate. Concrete values,
trace hashes, finite numerical budgets, and execution receipts still belong in
future dedicated non-synthesis experiment packets. No claim or rung moves.
