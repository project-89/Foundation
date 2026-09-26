# v0.4 development diagnostics (unregistered, creditless, 2026-09-26)

These diagnostics cover dev seeds 101–102 only; the registered seeds were never touched. Every run uses the
Hermitian, modular body: 4 modules of 8 hidden oscillators. Accuracies are means over the two seeds; chance
is 0.25.

## The finding, in order

**1. A rigid module stores only one output pattern** (`../dev_pilot/pilot_v1_aborted.log`).

- The intra-module seed coupling of 1.0 locks each module into one meta-oscillator.
- The MOUTH decoder ignores global phase, so a module moving as one phase can drive only one output pattern.
- The oracle arm had perfect A/B segregation and 3 cues per module. It sat at A 0.27–0.31, against a
  one-pattern ceiling of 1/3.
- Lesson: information must live in the phase relations *within* and *between* meta-oscillators. A fully
  locked cluster is a single degree of freedom.

**2. Softening the modules or raising the nudge did not rescue gated learning**
(`../dev_pilot/pilot_v2.log`, `pilot.json`).

- The pilot varied the intra-module seed over {1, 0.2, 0} and ν over {0.1, 0.3, 1}. The gated arm reached
  0.31–0.38 and the oracle arm 0.22–0.31.
- Adding CLR at η_c 0.005–0.02 and r of 6 or 12 gave 0.30–0.37. At this operating point, CLR decays weak,
  misaligned bonds.

**3. The hidden route learns only with a strong random input→hidden projection and ungated writes**
(`v04_diag.py`, `v04_diag2.py`; A only, 96 episodes per cue). All rows below use the no-direct-P–L body.

| Configuration | A |
|---|---|
| oracle-gated, ν 3 or 10 | 0.25–0.30 |
| oracle-gated, random P–H at 1.0, ν 0.1–3 | 0.21–0.37 |
| **ungated, random P–H at 1.0** | **0.56–0.73, still climbing** |
| ungated + mismatch gate | 0.48–0.64 |
| native address, one module only | 0.48–0.51 |
| oracle address, one module only | 0.23–0.44 |

**4. Silent-start readout, larger steps and output attractors did not rescue module-scoped writes**
(`v04_diag3.py`, `v04_diag4.py`; A then B, H–L starting at 0).

| Configuration | A | A after B |
|---|---|---|
| ungated, η 0.05 | 0.57–0.74 | 0.26–0.35 (forgets, as in v0.3) |
| gated, native or oracle, η 0.05–0.5, with or without L–L writes | 0.28–0.57 | poor |

**5. Engineered read+write gating retains A** (`v04_diag5.py`).

This diagnostic uses oracle addressing and is not native. For each cue, only the addressed module is coupled
to L, in training and at query.

| Setting | A | B | A after B | A after B if the read is ungated |
|---|---|---|---|---|
| η 0.05 | 0.53 / 0.62 | 0.54 / 0.60 | **0.52 / 0.60** | 0.42 / 0.48 |
| η 0.2 | 0.48 / 0.55 | 0.63 / 0.65 | **0.56 / 0.60** | 0.38 / 0.38 |

(Each cell gives seed 101 / seed 102.)

## Conclusion

- **Write gating alone cannot protect memories in a phase-only substrate.** Every module takes part in every
  read, so modules trained on other cues inject crosstalk into the outputs.
- **Gating both read and write does retain A**, which agrees with the harvested mechanisms: port-gated
  learning and segregated consolidation both address the read.
- **The missing organ is a native way for modules to go silent.** The canon already carries oscillator
  amplitudes (N_active = Σσ(a_i) in LT-01 Def 1.1 and 1.10), so amplitude dynamics are the canon-consistent
  route to engagement gating.
- **Learning within a gated module is still modest** (about 0.5–0.6 at 96 episodes per cue).

The gated v0.4 design was therefore not registered.
