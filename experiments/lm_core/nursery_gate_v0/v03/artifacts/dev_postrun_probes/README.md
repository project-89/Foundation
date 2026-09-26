# Post-run probes for v0.3 (unregistered, creditless, 2026-09-26)

Two exploratory probes, run after the registered v0.3 Gate run
(`lmw2-9ffaf12f8d0f7ddd53129401dd541bac`) had completed. They use development seeds 101–103 only. They
select nothing, feed nothing back into the registered run, and carry no credit. The code ran from a scratch
copy of this folder; the only source change is `routing_probe.patch`.

## Probe 1: are module meta-oscillators becoming addresses? (`addr_probe.py` → `addr_result.json`)

**Setup.** modular-herm and dense-herm were trained on A and then B exactly as in the Gate (eta 0.05, init
scale 0.1, 96 episodes per cue). At pre, after A and after B, held-out noisy masked presentations of all 12
cues were settled.

**Decoding.**
- *Method:* nearest centroid, with an even/odd split of 24 repeats per cue.
- *Targets:* the 12-way cue identity (chance 0.083) and the 4-way outcome class (chance 0.25).
- *META features:* the 4 module resultant phasors, rotated so module 0 sits at phase 0.
- *L features:* the 16 output phasors, rotated the same way.

Mean over 3 dev seeds:

| body / role | META cue: pre → A → B | META outcome: pre → A → B | L cue: pre → A → B |
|---|---|---|---|
| modular-herm native | 0.19 → **0.32** → 0.28 | 0.33 → **0.50** → 0.53 | 0.14 → 0.38 → 0.34 |
| modular-herm shuffled | 0.19 → 0.21 → 0.19 | 0.33 → 0.34 → 0.35 | 0.14 → 0.10 → 0.11 |
| modular-herm frozen | 0.19 → 0.16 → 0.19 | 0.33 → 0.31 → 0.35 | 0.14 → 0.09 → 0.09 |
| dense-herm native (same index groups) | 0.10 → 0.23 → 0.21 | 0.25 → 0.42 → 0.45 | 0.11 → 0.30 → 0.29 |

**Reading.**
- Learning raises the cue and outcome information carried by just 4 module meta-phases. The controls do
  not show this rise.
- Modular groups carry more than the same index groups in a dense body.
- The effect is modest and comes from 3 dev seeds. It is an indication, not a result.

## Probe 2: does forcing routing through the hidden population help retention? (`routing_probe.patch` → `routing_result.json`)

**Setup.** Two variants remove every direct sensory–output bond: modular-herm-nopl and dense-herm-nopl.
They were compared with modular-herm on the full R1–R4 Gate, dev seeds 101–103, each with frozen and
shuffled controls.

| body | A | B | A after B | fraction of A-gain kept | P–H / H–L coupling at end |
|---|---|---|---|---|---|
| modular-herm | 0.817 | 0.731 | 0.403 | 0.28 | 0.067 / 0.065 |
| modular-herm-nopl | 0.458 | 0.528 | 0.352 | 0.59 (of a much smaller gain) | 0.075 / 0.070 |
| dense-herm-nopl | 0.495 | 0.468 | 0.317 | 0.16 | 0.080 / 0.073 |

**Reading.**
- Without the direct pathway, learning is much weaker.
- The couplings into and out of the hidden population barely move from their initial scale (about 0.08
  mean magnitude). At this operating point the EP signal reaching hidden oscillators is too weak to recruit
  them.
- The main bottleneck for hidden-population learning is therefore the learning signal, not the structure.
