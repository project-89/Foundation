# Coherence-First Foundation

> **Living Mind:** begin at [`LIVING_MIND.md`](LIVING_MIND.md). It is the stable
> doorway to the architecture, formal registry, evidence ledger, executable
> rig, generated views, and all-ref audit; do not reconstruct status from this
> README.

*A machine-checked, drift-proof derivation chain for the Coherence Lattice program —
one substrate (oscillators + plastic coupling), one law (coherence ascent), and an
escalation grid from which physics (EM, matter/α, the strong sector, gravity) is meant
to crystallize. This repository is the **certified record**: every claim is either a
real Lean proof, an honest axiom, or an empirical/numeric result with a self-contained
reproduction — and the Lean compiler enforces that the labels stay true.*

**Status: early scaffold.** The pipeline is proven end-to-end on a seed node; the bulk of
the ~200-theorem ladder is not yet imported. See `SCAFFOLD_STATUS.md` for the exact,
compiler-confirmed state. Nothing here is "done" that the build does not certify.

---

## Why this repository exists

The research lives in a large, fast-moving tree where thousands of agent-edits over months
have caused **drift**: prose and a hand-maintained YAML registry claimed results the math
did not support (e.g. a constant written `0.2975` that actually evaluates to `0.3032`; a
"PROVED" tag on a theorem whose own body says "HYPOTHESIS"). Documents have no immune system.

This repo's premise is architectural: **the ordering structure lives in an artifact that
fails loudly when it drifts.** A Lean build compiles or it does not. The dependency graph,
the rigor labels, and the registry are all *generated from the compiled Lean environment* —
never hand-edited. **If it drifts, it doesn't compile.**

## The anti-drift invariant

- The **Lean project is the single source of truth.** `generated/` (registry, dependency
  graph, ledger) is a pure function of the build; CI regenerates it and fails on any diff.
- A dependency is a **typed Lean reference** — deleting/renaming a node breaks every
  dependent's compile. "X cites Y but Y was never established" becomes a *compile error*.
- Every node is tagged **proven / assumed / empirical / numeric / frontier**, and CI uses
  Lean's `#print axioms` to verify a `proven` node's transitive axiom basis is ⊆ the
  allowlist with no `sorry`. The kernel certifies the label; humans don't have to trust it.

## What runs where (the proofs-vs-scripts decision)

- **Proofs → Lean** (mathlib-only spine; pinned in `lake-manifest.json`). Self-contained.
- **Numeric/empirical certs → standalone scripts** in `certs/` (Python/numpy), reproducible
  by a stranger with only this repo + a toolchain. No dependency on the research engine.
- **The Rust `lattice_engine` is a research instrument, never a verification dependency.**
  Where a result needs engine-scale compute, the engine is pinned at a recorded commit *and*
  a standalone (possibly smaller-scale) reproduction is shipped so the repo self-verifies.
  This is what keeps the repository openable and reproducible.

## Layout

```
ARCHITECTURE.md          design + the anti-drift invariant (read this first)
SCAFFOLD_STATUS.md       the honest, compiler-confirmed state ledger
lean-toolchain           pinned Lean (v4.31.0-rc1)
lakefile.toml            mathlib-only spine
lake-manifest.json       the drift-proof pin (exact mathlib rev) — COMMITTED
Foundation/              the nodes, by escalation rung:
  Meta.lean                NodeMeta / node taxonomy
  Rung0_Substrate/         oscillator, coupling, capital C, CLR, coherence ascent
  Rung1_EM_2D/             BKT (K=2/π), photon, Maxwell, Coulomb — the α-root
  Rung2_Matter_3D/         vortex-line persistence, Dirac, z=4, α, g=2
  Rung3_Strong_Frame/      S¹→SO(3), Yang-Mills, Skyrmion, Koide
  Rung4_Gravity_DynK/      K as dynamical field, metric, G
  Frontier/                honestly-open keystones (graph crystallization; K_BKT attractor)
Tools/GenViews.lean      regenerates generated/* from the build
certs/                   self-contained numeric/empirical reproduction scripts
generated/               AUTO-GENERATED — do not edit
ci/                      anti-drift CI gates
docs/                    the axiomatic spine + migrated papers (incoming)
```

## Reproducing

```sh
elan toolchain install $(cat lean-toolchain)   # pinned Lean
lake exe cache get                              # mathlib prebuilt
lake build                                      # all proofs must be green
lake exe gen_views && git diff --exit-code generated/   # registry matches the build
```

---

*This is consciousness-and-physics research stated as a falsifiable, machine-checked chain.
It is intentionally honest about what is proven vs assumed vs open — that honesty is the
point, and the compiler is what keeps it honest.*
