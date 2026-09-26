# Development pilot for v0.3 (unregistered, creditless)

This pilot was run on 2026-09-26 with `pilot.py`, on development seeds 101–102 only. The registered seeds
(1–5) were not touched. Settings: native learner, A only, 96 episodes per cue.

**Selection rule, fixed before running:** choose the (eta, init_scale) pair with the highest mean final A
accuracy over all six bodies and both dev seeds. The flat bodies do not depend on init_scale.

**Selected: eta = 0.05, init_scale = 0.1** (score 0.715; runner-up 0.642). This pair is frozen into
`research_manifest_v03.json`.

Mean A accuracy over both dev seeds (chance 0.25):

| body | e.05/s.1 | e.05/s.25 | e.05/s.5 | e.2/s.1 | e.2/s.25 | e.2/s.5 | e.5/s.1 | e.5/s.25 | e.5/s.5 |
|---|---|---|---|---|---|---|---|---|---|
| flat-real | 0.608 | = | = | 0.552 | = | = | 0.507 | = | = |
| flat-herm | 0.812 | = | = | 0.788 | = | = | 0.642 | = | = |
| dense-real | 0.649 | 0.545 | 0.330 | 0.486 | 0.521 | 0.535 | 0.556 | 0.455 | 0.573 |
| dense-herm | 0.715 | 0.608 | 0.434 | 0.715 | 0.566 | 0.510 | 0.552 | 0.538 | 0.361 |
| modular-real | 0.715 | 0.587 | 0.337 | 0.583 | 0.615 | 0.590 | 0.375 | 0.559 | 0.441 |
| modular-herm | 0.792 | 0.691 | 0.368 | 0.656 | 0.625 | 0.660 | 0.438 | 0.385 | 0.472 |

(`=` means the flat body does not depend on init_scale, so the value repeats.)

These observations are from dev seeds only. They carry no credit, and the registered run decides:

- **Bond phase offsets helped in every body.** Hermitian beat real in each body.
- **Larger learning rates hurt.** The v0.2 learner was not merely slow.
- **A large hidden initial coupling hurts.** At scale 0.5, cue-independent hidden drive swamps the outputs.

Raw rows: `pilot.json`.
