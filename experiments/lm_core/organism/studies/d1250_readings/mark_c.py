"""mark_c.py ROOT: mark the canon product C = I_phi * rho as retired in the Foundation's documents (DESIGN 11.242,
recorded in 11.250). Marks and status cells only: the spine document's Definition and Theorem L are NOT reworded
(that restates the headline law and waits for Michael). Lean header comments are NOT touched here: Capital.lean is
imported by 119 files, so they wait for the next Lean integration. Every replacement must match exactly once."""
import os
import sys

ROOT = sys.argv[1]
MARK = ("**Retired 2026-11-11 (v15 DESIGN 11.242).** The product $C = I_\\varphi\\cdot\\rho$ is not the program's capital "
        "of record, and no new claim rests on it. The capital of record is free capital "
        "(`JointCoherenceAscent.freeCapital`; on the spine `SpineCoherenceAscent.freeCapital_eq_spine`; thermal form "
        "`thermalCapital`), whose ascent is proved (`joint_coherence_ascent`, `coherence_ascent_on_spine`, "
        "`thermal_joint_coherence_ascent`).")
LAB = "experiments/lm_core/nursery_gate_v0/lab/web/"
R = {
 "docs/COHERENCE_FIRST_FOUNDATION.md": [
  ("descent, noise bound), $\\dfrac{dC}{dt} \\geq 0$, and legal trajectories converge to\n**phase-locked modes (PLMs)** — the attractors.\n",
   "descent, noise bound), $\\dfrac{dC}{dt} \\geq 0$, and legal trajectories converge to\n**phase-locked modes (PLMs)** — the attractors.\n\n"
   + MARK + " The Definition and Theorem L above are kept as the canon states them; the status bullets below say what is proved.\n"),
  ("| **OPEN** — the 2024 proof is circular (A10.2) |",
   "| **RETIRED 2026-11-11** (not the capital of record; not pursued; the 2024 proof is circular, A10.2) |"),
  ("the Fiedler channel and a gradient of the canon composite remain **open**",
   "the Fiedler channel remains **open**; a gradient of the retired canon composite is not pursued"),
 ],
 "docs/OPEN_DERIVATIONS.md": [
  ("- **The ascent law `dC/dt ≥ 0`** (Theorem L / LT-01 Thm 7.1) — PROVEN-CONDITIONAL on A1–A10 + S1 +\n"
   "  near-synchrony, and Lean-gated on **LaSalle** (not yet in mathlib). The unconditional version is a\n"
   "  frontier. *This is why `Capital.lean` proves only the algebra and leaves the ascent law frontier.*",
   "- **The ascent law `dC/dt ≥ 0`.** For the canon product (LT-01 Thm 7.1) the 2024 proof is CIRCULAR\n"
   "  (A10.2 assumes it), and the product is RETIRED as capital of record (2026-11-11, v15 DESIGN 11.242).\n"
   "  For free capital it is PROVEN in Lean (`joint_coherence_ascent`, `coherence_ascent_on_spine`,\n"
   "  `thermal_joint_coherence_ascent`); LaSalle is built in-tree (`LaSalle.lean`)."),
 ],
 "docs/LT_MAP.md": [
  ("| LT-01 | ◐ | MIG | PROVED | **Coherence Capital Product Theorem (master chain)** |",
   "| LT-01 | ◐ | MIG | PROVED | **Coherence Capital Product Theorem (master chain)** — product retired as capital of record 2026-11-11; Thm 7.1 ascent circular |"),
 ],
 "docs/MIGRATION_PLAN.md": [
  ("| N-THM-L — Theorem L: `dC/dt≥0 → PLMs` | 2 | frontier | proven-on-paper | ⏳ (Lean-gated on LaSalle→mathlib) |",
   "| N-THM-L — Theorem L: `dC/dt≥0 → PLMs` | 2 | frontier | proven-on-paper | RETIRED 2026-11-11 for the product (Thm 7.1 circular); free-capital form PROVEN: `joint_coherence_ascent` |"),
  ("| N-LT01-ASCENT — Thm 7.1 composite ascent | 2 | frontier | **proven-CONDITIONAL** on A1–A10 | ⏳ (budgeted ascent, not pointwise) |",
   "| N-LT01-ASCENT — Thm 7.1 composite ascent | 2 | frontier | **proven-CONDITIONAL** on A1–A10 | RETIRED 2026-11-11 for the product (Thm 7.1 circular); free-capital form PROVEN: `joint_coherence_ascent` |"),
 ],
 "docs/LEAN_ATLAS_2026-11-07.md": [
  ("**capital** (`Capital`: C = I_φ·ρ;", "**capital** (`Capital`: C = I_φ·ρ, retired as capital of record 2026-11-11;"),
  ("| C = I_φ·ρ | a definition; header dated 2026-07-02 |",
   "| C = I_φ·ρ | a definition; retired as capital of record 2026-11-11 (DESIGN 11.242) |"),
 ],
 "docs/ROOTING_STATUS_2026-10-14.md": [
  ("| rootable after capital C = I_φ·ρ is stated over `State` |",
   "| product capital retired 2026-11-11 (DESIGN 11.242): rooting of the product family is not owed; CoherenceCapitalThermodynamics (capital-agnostic) stays rootable |"),
 ],
 "docs/LEAN_OUTSTANDING_2026-10-15.md": [
  ("(it also unlocks the canon capital C = I_phi * rho)",
   "(the canon product C = I_phi * rho it would also unlock is retired, 2026-11-11)"),
 ],
 "docs/living_mind_paper/02_substrate_physics.md": [
  ("# Part 2 — The Substrate: An Oscillator Lattice as a Physical Medium\n",
   "# Part 2 — The Substrate: An Oscillator Lattice as a Physical Medium\n\n> " + MARK + " This draft predates the retirement; the paper pass will reword it.\n"),
 ],
 "docs/living_mind_paper/03_theorem_stack.md": [
  ("# Part 3 — The Certified Theorem Stack\n",
   "# Part 3 — The Certified Theorem Stack\n\n> " + MARK + " This draft predates the retirement; the paper pass will reword it.\n"),
 ],
 "README.md": [
  ("oscillator, coupling, capital C, CLR, coherence ascent", "oscillator, coupling, free capital (product C retired), CLR, coherence ascent"),
 ],
 "ARCHITECTURE.md": [
  ("oscillator, coupling, capital C, CLR (A_K), Coherence Theorem (L)",
   "oscillator, coupling, free capital (product C retired), CLR (A_K), Coherence Theorem (L)"),
 ],
 LAB + "js/views/physics.js": [
  ('["C = I_phase · ρ", c.full_C, "coherence capital"]', '["C = I_phase · ρ", c.full_C, "canon product (retired as capital of record)"]'),
 ],
 LAB + "js/explain.js": [
  ("and <strong>capital C = I_phase · ρ</strong> (the product rule is proven; β = 0.1 is a postulate)",
   "and the canon's product <strong>C = I_phase · ρ</strong> (retired as the capital of record on 2026-11-11; the product rule is proven; β = 0.1 is a postulate)"),
 ],
 LAB + "learn/07-clr.md": [
  ("- the capital C = I_phase · ρ.",
   "- the canon's product C = I_phase · ρ (retired as the capital of record on 2026-11-11; the program's capital is free capital, Σ K cos Δθ − Σ U(K))."),
 ],
}
todo = []
for f, pairs in R.items():
    s = open(os.path.join(ROOT, f)).read()
    for old, new in pairs:
        if s.count(old) != 1:
            print(f"NO MATCH ({s.count(old)}) in {f}: {old[:70]!r}")
            sys.exit(1)
        s = s.replace(old, new)
    todo.append((f, s, len(pairs)))
for f, s, n in todo:
    open(os.path.join(ROOT, f), "w").write(s)
    print(f, n)
