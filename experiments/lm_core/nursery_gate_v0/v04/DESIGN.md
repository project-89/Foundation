# Nursery organism v0.4: gated writes against sequential interference

v0.4 grows the same organism. The world, cues, decoder, Hermitian modular body (16 P + 16 L + 32 hidden in 4
modules of 8), EP rule family, operating point and Gate thresholds are inherited from v0.3. The v0.3 files
stay unchanged, so its registered run remains reproducible at HEAD.

## Why (v0.3 results and the mechanism harvest)

- **v0.3 failed R4 in every body.** Learning B pulled A from about 0.8 down to about 0.4.
- **The learner barely recruited the hidden oscillators.** Couplings into and out of H stayed near their
  initial values, and removing the direct P–L bonds collapsed learning (dev probe).
- **The modules carried some cue information.** After learning A, module meta-phases decoded cue identity at
  0.32 against chance 0.08 (dev probe).
- **The harvest points to the same fix** (`docs/reviews/mechanism_harvest_2026-09-26/`):
  - In one shared coupling with overlapping codes, perfect retention forces zero plasticity
    (`RetentionPlasticity.lean retention_forces_zero_plasticity`). The escape is a segregated write
    direction (`segregated_escape`).
  - Interference is exactly address overlap × gain × pre-write error (`NonorthogonalAddressedLearning.lean`).
  - Port- and mismatch-gated writes preserve an untouched task's answer law exactly
    (`ContinualAssociationControls.lean B_preserves_A_fresh_law`).
  - The B13 projected learner kept 784/784 facts; a matched delta rule lost 122.
  - A bond with a zero address component cannot move (`CLRCouplingFieldDynamics.lean`).
  - CLR is an exact local gradient flow (`CLR.lean`) that descends task loss
    (`OscillatorLearningRealizationBridge.lean`).

## What grows

| Organ | v0.3 | v0.4 |
|---|---|---|
| BODY | direct P–L bonds present | an option removes every direct P–L bond, so memories must live in the hidden modules |
| WRITE GATE | none: EP writes every bond | **address:** the organism picks one module per episode from its own physics, namely the module whose members receive the best-matched sensory field in the free phase (normalized competitive selection). **Mismatch:** it writes only when its own free-phase answer differs from the observed consequence. **Scope:** only bonds between the addressed module and P, L or itself; weight decay is scoped the same way |
| RECRUITMENT (arm) | none | CLR on the magnitudes of the addressed bonds, \|C\| += η_c(⟨cos(θ_j − θ_i + arg C)⟩ R0(\|C\|) − 2\|C\|/r), using consequence-nudged samples. For a real bond this is exactly the CLR per-bond law (smoke-tested); for a Hermitian bond it is the same law applied to the bond's own energy (a declared extension) |
| INSTRUMENT | canonical capital, NPD, meta readout | adds canonical NPD on the **hidden population only** (interface layers excluded; declared) and each module's lock radius (the error term of `ApproximateLockedQuotient.lean`). It also logs every cue's address and write history, and per-cue A accuracy after A and after B, so that forgetting can be tested against B writes landing in the cue's module |

## Arms (registered run)

All arms share one operating point.

| Arm | Body | Learner | Role in the comparison |
|---|---|---|---|
| baseline-v03 | modular-herm, direct P–L | v0.3 ungated EP | reference |
| gated | modular-herm, no P–L | native address + mismatch | **the v0.4 organism** |
| gated-clr | as gated | + CLR recruitment | does CLR help recruit hidden oscillators? |
| address-only | as gated | native address, no mismatch | what the mismatch gate adds |
| oracle-address | as gated | address = cue // 3, plus mismatch | **diagnostic only**: the ceiling of perfect A/B segregation; never earns a rung |

Every arm has its own frozen and shuffled controls grown from the same initial body.

**Reading the comparisons:**

- **gated vs baseline:** does gating fix R4?
- **gated vs oracle:** is native addressing the bottleneck, or is storage within a module?
- **gated vs gated-clr:** does CLR recruit the hidden population?

## Gate

- **Rungs:** unchanged from v0.3.
- **R3:** tests restart fidelity only (Decision 5399aaf3, P2). v0.4 adds no idle process.

## Operating point

- **Inherited:** dt, β, clamp, cap, EP phase lengths, query length, decay 0.01, 4 chains, init scale 0.1, and
  96 episodes per cue for A and for B.
- **Chosen by the development pilot** (dev seeds 101–102; rule fixed before running): the nudge ν, the
  learning rate η, and the CLR parameters η_c and r. See `artifacts/dev_pilot/`.

## Not in v0.4

- Readout gating: all modules stay coupled to L at query time.
- Growth of the number of modules.
- Idle consolidation.
- CLR on phase offsets.
- Capacity beyond 12 associations.

## Status, 2026-09-26: the development pilot rejected this design; it was not registered

- See `artifacts/dev_diagnostics/README.md`.
- **Rigid modules store one pattern.** A rigidly locked module is a single meta-oscillator and stores one
  output pattern.
- **Write gating cannot learn or retain here.** Module-scoped write gating fails even with oracle addressing,
  because every module takes part in every read in a phase-only substrate.
- **Read-side gating is the missing organ.** Engineered read+write gating (diagnostic only) does retain A
  through learning B.
- **Next organ: native read gating,** most naturally the amplitude dynamics the canon already defines.
