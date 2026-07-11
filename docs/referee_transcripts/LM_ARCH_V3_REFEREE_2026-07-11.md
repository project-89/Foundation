# Living Mind Architecture V3 Referee — 2026-07-11

**Reviewed commit:** `1fb7bdb54b45a1a45eacbf0e95ff498fdff603e1`

**Object:** `program/architecture/living_mind.json`, packet `LM-ARCH-V3`

**Verdict:** **FATAL for promotion beyond `scout`**

**Scientific disposition:** this is a map-completeness verdict, not a verdict on the Living Mind thesis or any mechanism it inventories.

The referee did not modify repository files. This transcript records the independent review supplied to the builder after the reviewed commit.

## What survived review

V3 was a genuine improvement over V2. It contained 18 uniquely claimed and typed organs, including explicit `WORLD` and `LEARNING` nodes; 54 typed interfaces; a dependency-closed critical path and five dependency-closed capability paths; ten explicit coverage gaps; six thesis boundaries; structured experiment ladders; and an honest `scout` status. These are useful inventory properties. They do not close the runtime architecture.

## FATAL 1 — the runtime graph was not closed

The declared graph omitted causal paths required by its own organ descriptions:

- no `EAR → BODY` drive path;
- no `LEARNING → BODY` parameter-application path;
- no application of a `TEMPORAL` update to a parameter owner;
- no complete `ARCHIVE` replay and consolidation route;
- no `AGENCY` gates to `EAR`, `THOUGHT`, `ARCHIVE`, or `LEARNING`;
- two ambiguous actuator routes, `MOUTH → WORLD` and `AGENCY → WORLD`, with no arbiter or sole-writer rule.

The `trainable` fields were prose strings. That contradicted V3's own invariant that every learned parameter declare its owner, energy membership, local information set, update law, clock, bounds, and scheduler exclusions.

## FATAL 2 — exogenous signals were labels, not contracts

The exogenous channels did not identify a producer/source, payload representation, clock, tick or epoch latency, units/gauge, provenance, target port, finite budget, or legality envelope. Concrete producer holes followed:

- `THOUGHT.outcome history` had no producer;
- `AGENCY.uncertainty` had no producer;
- the `BODY` bath/noise law had no producer;
- `EX-GOAL` had no source;
- the archive writer and selection authority were absent.

The map therefore could not distinguish a permitted global signal from an undeclared oracle.

## FATAL 3 — the checker accepted the referee's mutations

Every following adversarial mutation passed the then-current `foundationctl check --strict`:

1. replace both exogenous-channel and thesis-boundary arrays with empty arrays;
2. delete `IF-LEARNING-EAR` while leaving the dependency declared;
3. append arbitrary, unproduced inputs to `THOUGHT` and `AGENCY`;
4. mark every experiment rung `complete` while deleting all rung artifacts;
5. remove `WORLD` from the continual-language and Pi capability paths;
6. remove `LM-EP-LOCAL-LEARNING` from the `LM-ARCH-V3` packet claim list;
7. replace the ten named coverage gaps with ten schema-shaped placeholders.

The schema established shape, but the executable checker did not establish semantic closure or exact identity. Promotion was therefore blocked.

## Punches required before a fresh review

- Enforce claim parity only over organ-carried claims plus separately declared cross-cutting thesis claims. `XFER-OSCILLATOR-IDENTIFICATION` depends on the external compression claim and must not acquire a fictional organ merely to satisfy bookkeeping.
- Add bounded tick/epoch latency and causal phase-ordering semantics to every interface and exogenous target.
- Encode a language-removal ablation that preserves a named nonlinguistic capability profile.
- Do not treat `STATE.md` as terminal evidence for `HOMEOSTAT-1`; the phase-map observation is synthesis that motivates an experiment.
- Update the packet's stale `next_action` after the repair, but keep the packet in `scout` until a fresh referee reviews the repaired commit.

## Disposition

`LM-ARCH-V3` remains `scout`. A future map-completeness PASS would establish only that the declared architecture is typed, producer-closed, dependency-closed, and mutation-resistant. It would not establish local continual learning, useful thought, agency, language, thermodynamic advantage, scale invariance, substrate invariance, transformer identity, resource advantage, or superintelligence.
