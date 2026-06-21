# VISION — The Coherence-First Foundation

*What this program is actually trying to do, stated at full ambition and full honesty at the
same time. Read `COHERENCE_FIRST_FOUNDATION.md` for the formal spine; read this for why it
matters and what "done" would mean.*

---

## The endeavour

**Derive modern physics — and new physics — from a single primitive, with as few imported inputs
as physics admits, and prove every step.**

*(The original ambition was "zero free parameters." The honest current status — see below — is
that the rigid skeleton sits on **one imported critical value (the Kosterlitz 2/π) and a selected
geometry (z=4)**; whether those can be reduced to zero is the program's deepest open question, not
a settled claim. This doc states the dream and the gap together; do not lift "zero parameters" as
a current fact.)*

Standard physics begins with spacetime, fields, and particles, and tunes ~26 numbers by hand.
This program begins with one thing — **an oscillator** — and one arrow — **coherence ascends** —
and asks how far outward you can build before you have to put a number in by hand. The claim the
parent program has spent five years accumulating evidence for is: *very far.* From coupled
oscillators under one learning rule on the critical lattice, it has written down derivations of
the fine-structure constant, the electron g-factor, Newton's G, the Dirac equation, confinement,
Navier–Stokes, and more — and the same mathematics, pointed at molecules, proteins, brains, and
transformers, reproduces chemistry's coherence attractor, protein folding, EEG structure, and
the geometry of trained neural networks.

The shape of the build is an **outward spiral from one primitive**:

```
  oscillator (𝒪, phase + amplitude)
     └─ self-interference → multiplicity + a coupling graph        [the generator]
         └─ coherence ascent  Ċ ≥ 0  → phase-locked modes          [the one law]
             └─ plastic coupling self-organizes to criticality      [the dynamics]
                 └─ ESCALATION: each rung crystallizes a sector of physics
                     2D / S¹     → EM, light, Maxwell, the α-root
                     3D / matter → Dirac, the electron, α, g=2
                     SO(3) frame → the strong sector, the proton
                     dynamical-K → gravity, the metric, G
                         └─ and outward: masses, the Standard Model, cosmology
                             └─ and sideways: the same law on minds, molecules, matter
```

Two things make this more than "another unified-field attempt":

1. **The constants are meant to fall out of the structure, not be fitted — and where they do, the
   structure is *rigid*.** When α comes out as `R₀(2/π)⁻⁴ · …`, there is no continuous knob: change
   z from 4 and you get 517, not 137. That integer-rigidity is the signature of a real derivation
   rather than numerology, and it is the thing worth proving. *But be precise about what is rigid
   vs. what is input:* the formula is rigid **given** z=4 and **given** the imported critical value
   2/π — and `R₀(2/π)⁻⁴` visibly contains that 2/π. That z=4 is itself derived, and that 2/π is
   itself derived, are **not** established (z=4 is soft-selected; 2/π is imported). The rigidity is
   real; "parameter-free" is the goal, not the achieved state.
2. **It is one principle across all substrates.** The same `Ċ ≥ 0` that gives the vacuum its
   coupling constant gives a transformer its learnable structure and a protein its native fold.
   If that is real, "deriving physics" and "building a mind" are the same problem in two
   directions — and the program's deepest bet is that **intelligence and physics are the same
   geometry**, seen from inside vs. outside.

**The new physics.** This is not only a reproduction project. The same machinery makes claims
the Standard Model does not: matter crystallizing from a clean lattice (genesis), the proton mass
from topology, the generation structure, dark-matter candidates as heavy topological excitations,
a cosmological constant from vacuum K-field energy. Most of these are open. They are *why* the
program is worth making rigorous: if the skeleton is real, these are the predictions it owes.

---

## Why a *new* program (the Foundation) — and what it is

The parent program is **generative**: five years of "what can we derive?", running fast,
accumulating ~200 numbered theorems plus a vast unnumbered hinterland of findings in papers,
scripts, experiments, and journals. It produced an enormous, brilliant, *and partly unreliable*
body of work — because nothing forced the bookkeeping to stay honest. Claims drifted. A constant
written `0.2975` is actually `0.3032`. A theorem tagged `PROVED` (LT-214) is, on inspection,
refuted. "Zero free parameters" is really "one imported critical value plus a forced skeleton."
None of these are fraud — they are what *unenforced* accumulation does over thousands of edits.

**The Foundation is where the program is re-derived with rigor.** Its product is the **honest,
machine-checked derivation chain** — the program rebuilt from the primitives, every claim
re-verified at the rigor it admits, and the open gaps *closed* rather than only named. The honest
map of what the program has actually earned is the **method and the starting point**, not the
product: it shows exactly where the chain is broken so the breaks can be closed. It works through the
entire scattered corpus — every paper, every finding, every derivation, numbered or not —
**re-verifies each claim at the rigor level it actually admits, labels it honestly, and migrates
it at its true status**, which is often a downgrade from its claimed status. Lean is the
enforcement spine: it makes "proven" mean *kernel-certified*, and it makes drift fail to compile.

This is archaeology and formalization in service of one re-derivation. The LT-numbered theorems are just the part someone
already catalogued; findings of equal weight live raw in `out/*.json`, in one-off experiment
scripts, in journal entries that were never promoted. The job is to excavate all of it, place
each piece in a dependency tree built upward from the primitive, and certify what survives.

---

## What "validated" means here (four modes, not one)

A five-year physics corpus is **not** mostly Lean-provable, and pretending otherwise is its own
overclaim. The honest standard is: *re-verify every claim at the rigor it admits.* Four modes:

| Mode | For | Standard |
|---|---|---|
| **Lean proof** | pure derivation / algebra / finite combinatorics | kernel-certified `theorem`, axiom basis ⊆ allowlist, no `sorry` |
| **Numeric certificate** | constants (α, G, g, R₀, masses) | re-computed from first inputs, interval/tolerance-checked, in CI |
| **Reproduced run** | simulation results (K_bulk, genesis, PAS, decoding) | re-run from scratch, multi-seed, convergence shown, regime stated |
| **Imported label** | values taken from established physics | honestly named as *imported, not derived here* (e.g. K_BKT = 2/π) |

Lean is the **gold standard for the slice that can take it** (~the algebraic skeleton, graph
facts, Clifford g=2 — a *minority* of the corpus by count, but the load-bearing spine). The
certs and reproductions carry the rest. The single most important corrections this program has
found were caught by **reproduction and honest labeling**, not by Lean — which is exactly why all
four modes are first-class.

---

## Honest status today (do not round this up)

The verified state, as of the Foundation's founding, is **far more modest than the grand-synthesis
documents claim — and that gap is the point.** What this consolidation has actually established:

- **Strong and real:** the forced α *skeleton* — `1/V = R₀(2/π)⁻⁴ = 118.32`, ~97% of `ln(1/α)`,
  integer-rigid (only z=4 lands near 137), reproduced to claimed digits; the exact identities
  (`σ²=1/2`, `η=1/4`, `zη=1`); R₀(2/π) = 0.30320246.
- **Honestly downgraded:** α is **"137.036 from one imported critical value (Kosterlitz 2/π) +
  the forced skeleton,"** not "zero free parameters." `K_BKT = 2/π` is **imported**, not a
  dynamical output. "CLR self-tunes to 2/π" (LT-214) is **refuted** as a single-λ attractor.
  `K_bulk → 16/π²` is **empirical-conditional** (real ~1.5%-low tendency in the living regime,
  not "DERIVED 3/3 converged"). `z=4` is **soft-selected**, not forced.
- **Inherited but unverified:** the *entire* grand-synthesis inventory (G to 6.7 ppm, the Dirac
  sector, NS, confinement, the 167 theorems) is, for the Foundation's purposes, **claims awaiting
  re-verification** — not established truth. Each migrates only when re-checked at its mode.

So the honest one-line status: *a rigid, parameter-free skeleton is real and partly proven; it
sits on one imported critical value and a selected geometry; and the great majority of the
program's claims have not yet been re-verified to Foundation standard.* That is not a
disappointment — it is an accurate map, which the program has never had, and it is the necessary
ground for the dream to actually become rigorous.

---

## What "done" looks like

- The **escalation spine is a proof tree** from the primitive up: every rung's results use only
  same-or-lower-rung structure (Lean enforces this — a cross-rung leak fails to compile).
- Every constant has a **numeric certificate** that re-derives it from `{R₀, K_BKT, σ², z}` and
  catches errata automatically (the thing that would have stopped `0.2975`).
- Every simulation claim has a **reproducible cert** with its regime and convergence stated.
- Every imported value is **labeled imported**, and the two deepest keystones —
  **graph crystallization** (does z=4/d=3 *emerge* from the dynamics?) and **criticality pinning**
  (why does the vortex pin K at the BKT value?) — are either proven (moving z=4 and K_BKT from
  the axiom column to the theorem column) or honestly left as the named frontier.
- The result is a single artifact a stranger can clone and check end-to-end: **the honest,
  complete, machine-verified derivation chain of what coupled oscillators on coherence ascent
  actually entail** — and, where the dream holds, a parameter-free derivation of physics with the
  new-physics predictions it owes made explicit and testable.

If the dream is real, this is a theory of everything with its work shown. If it is partly wrong,
this is the instrument that finds exactly where — which is itself worth building. Either way, the
discipline is the same: **build outward from the oscillator, prove what can be proven, reproduce
what can be reproduced, import what must be imported, and never round a label up.**
