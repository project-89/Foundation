# LM-ARCH-V3 capability-profile port closure — builder repair note

**Date:** 2026-07-11  
**Status:** builder-authored candidate repair; not a referee verdict  
**Packet:** `LM-ARCH-V3` remains `scout`  
**Map status:** `synthesis_only`

## Defect

The whole-map producer check did not establish that a named capability path
could execute after omitted organs and an ablation were applied. Interfaces
from omitted organs were silently unavailable, but the path records supplied
no typed replacement. A path could therefore be dependency-closed while its
live required input ports were orphaned.

The pre-repair census was recomputed from the organ input contracts, included
interface endpoints, applicable exogenous targets, and the language-removal
ablation. It found:

| path | orphaned required inputs |
|---|---:|
| `PATH-MINIMAL-ADAPTIVE` | 9 |
| `PATH-CONTINUAL-LANGUAGE` | 7 |
| `PATH-AUTONOMOUS-MIND` | 0 |
| `PATH-PI-PRODUCT` | 7 |
| `PATH-ANALOG` | 9 |

## Candidate invariant

For each capability path, apply its named ablation, remove disabled nodes and
ports, and activate only interfaces whose producers and consumers are both
included. Activate only the execution profile's allowed exogenous channels;
an organ-port exogenous source is active only when its source organ and port
remain included. Then every live required input port of every included organ
must have exactly one active source from this disjoint union:

1. an included interface;
2. an allowed exogenous channel; or
3. an explicit typed profile binding.

Every binding names its target, semantic mode and binding type, exact payload
representation/units/gauge, consumer clock and phase, source identity,
accounted budget, and `counts_as_autonomy_evidence=false`. Constants cover the
frozen schedule, zero wire, replay-off, and frozen `ALLOW` gate. External
bindings cover scripted decisions, write events, observations, and temporal
signals. No binding can name an organ producer; included organ production must
travel through a declared interface.

The four externally controlled profiles are labelled
`non_autonomous_external_controller`. The autonomous candidate has no profile
bindings and must retain the active `AGENCY -> MOUTH -> WORLD` gate, decision,
and actuation route. The Pi profile formerly named an externally scripted loop
`grounded_world_loop`; it now says `externally_scripted_grounded_loop` and
claims no autonomy.

## Hostile checks prepared

The focused mutation suite rejects a missing binding, duplicate producer,
omitted-organ producer smuggling, unknown target port, payload mismatch, clock
mismatch, and autonomy inflation. A positive test seals the current binding
counts as `9 / 7 / 0 / 7 / 9` and checks that every profile and binding is
excluded from autonomy evidence.

## Scientific boundary

This repair proves only declaration-level port closure under the typed profile
model. It does not implement any binding, demonstrate that any organ works,
validate continual learning or language, establish agency, or promote a claim
or experiment rung. External scripted traces, frozen constants, schedules, and
budgets must still be instantiated and frozen in the relevant non-synthesis
experiment packet before execution.
