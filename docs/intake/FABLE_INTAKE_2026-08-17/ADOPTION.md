# FABLE INTAKE — adoption kit (2026-08-18)

Prepared by claude-fable on branch fable/intake-20260818 under lead clearance
(Michael, in-session 2026-08-18). This branch is CHECK-GREEN: the kit lives
entirely under docs/intake/ (unvalidated surface) because in-band creation is
mechanically impossible today — session-start requires a green registry, events
require a bound session, and NO LIVE PACKET's write_scope covers
program/packets/ (OPS-CONTROL-PLANE, which did, is retired). This is the G11
bootstrap gap of HARNESS_SCALING_DESIGN_REVIEW demonstrated at mechanism level.

## For the operator (one leased session):
1. Create or revive an orchestration packet with program/ scope (the missing
   rung), or use your existing session authority.
2. Move packets/*.json -> program/packets/, claims/PHY-ALPHA-CHAIN.json ->
   program/claims/. Mint packet-created decision events bound to YOUR session
   (recipe: sha256 over stable_json(event core), id = <ts>-<packet>-decision-
   <hash12>); wire event_id into each history[0].
3. Renumber hypotheses/LMHYP-0017..0021 against the live spine; recompute
   their self-declared definition digests; place in experiments/lm_core/
   hypotheses/.
4. Register manifests/ via researchctl at HEAD (the two promoted lanes are
   formal-A: EP-ALTERNATION, formal-B: ENDPOINT-ARROW-BLIND; both need the
   bounded source-staging lane first).
5. ./foundationctl check --strict; adjudicate; merge is yours, not ours.

Validation state: every JSON here passed its schema at pin 27d9ebd. The two
failed in-band attempts (orphaned commits 2a7ffc1/b9ca420f) are preserved in
reflog as the bootstrap-gap evidence; nothing was forced.
