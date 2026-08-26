# Coherence-First Foundation

> **Living Mind:** begin at [`LIVING_MIND.md`](LIVING_MIND.md). It is the stable
> doorway to the architecture, formal registry, evidence ledger, executable
> rig, generated views, and all-ref audit; do not reconstruct status from this
> README.

> **Running an experiment:** begin at the concise
> [`Research agent guide`](experiments/lm_core/RESEARCH_AGENT_GUIDE.md) and use
> `researchctl`. The long control-plane documents are specialist references,
> not prerequisites for a toy, engineering, or focused formal experiment.

*A machine-checked, drift-resistant derivation chain for the Coherence Lattice
program—one substrate (oscillators + plastic coupling), one law (coherence ascent),
and an escalation grid from which physics (EM, matter/α, the strong sector, gravity)
is meant to crystallize. Lean is the court for formal nodes and their axiom basis.
Validated architecture, evidence, claim, packet, and event records govern non-formal
program authority; standalone certificates and empirical artifacts carry only their
declared scope. CI checks that these layers remain distinct and mutually consistent.*

**Current status is generated, not narrated here.** Read
[`LIVING_MIND.md`](LIVING_MIND.md) for the canonical program doorway,
[`generated/registry.yaml`](generated/registry.yaml) for compiled formal status,
and [`generated/program_status.md`](generated/program_status.md) plus
[`generated/living_mind_status.md`](generated/living_mind_status.md) for current
machine-rendered views. Counts and completion claims in prose are non-authoritative;
nothing is "done" that the build and validated program records do not certify.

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

- For the **formal node registry and dependency graph**, the compiled Lean project is
  the source of truth. For program authority, validated architecture, evidence, claim,
  packet, and immutable event records are the sources of truth. `generated/` contains
  disposable views of those sources; CI regenerates them and fails on any diff.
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
python3 ci/lean_workspace.py migrate            # once: acquire/verify and atomically share dependencies
python3 ci/lean_workspace.py link               # each additional worktree; no dependency copy
python3 ci/lean_workspace.py lake --no-cache build
python3 ci/lean_workspace.py lake env lean --run Tools/GenViews.lean
git diff --exit-code generated/                 # registry matches the build
```

Only `.lake/packages` is shared. Every worktree retains its own `.lake/build`,
so branch-local OLean files cannot overwrite one another. The shared entry
lives below the Git common directory, is keyed by the exact `lean-toolchain`
and `lake-manifest.json` bytes, and serializes every repository gate or wrapped
Lake command. Registered formal runs link the same dependencies and hold this
lock around their exact command while retaining a fresh worktree-local build
directory. Their registered argv therefore stays bare (`lake ...`); nesting the
workspace helper inside a formal command is rejected. `migrate` uses a
same-filesystem rename, not a copy; it refuses to
hide a populated cache. For an old worktree that already has a duplicate, use
`link --quarantine-local`: the duplicate is moved aside under
`.lake/unshared-dependency-caches/` and is never deleted automatically.

Focused and ordinary gates never acquire dependencies implicitly: run the
one-time `migrate`, or explicitly restore and run `ci/lean_cache.py acquire`,
first. `verify` and `acquire --offline` run only Lake's
`--rehash --no-build --no-cache` preflight, so a missing artifact fails instead
of downloading or compiling. CI transports only Mathlib `.ltar` payloads under
an OS/architecture key whose remaining digest binds the exact
`lean-toolchain` and `lake-manifest.json` bytes; executable cache-directory
siblings are excluded. A deliberately cache-free source rebuild runs only in
the weekly, release, or manual `foundation-forensic` workflow; local forensic
runs require a fresh checkout and
`FOUNDATION_LEAN_BUILD_MODE=forensic-rebuild bash ci/check.sh`.

---

*This is consciousness-and-physics research stated as a falsifiable, machine-checked chain.
It is intentionally honest about what is proven vs assumed vs open — that honesty is the
point, and the compiler is what keeps it honest.*
