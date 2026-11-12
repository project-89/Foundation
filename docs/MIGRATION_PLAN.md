# Migration Plan — the primitives → CLR → capital → geometry chain (Rung 0–3)

*Grounded 2026-06-20 by a citation-verified corpus sweep (capital/LT-01 · Shannon CLR ·
gauge-dressed CLR · primitives/diamond-emergence). Every node below was mapped from artifacts that
were actually opened and read. This is the bottom-up backlog for the migration; statuses are
**honest** (the discipline), not rounded up. Update node status as each lands.*

The chain the program must exhibit: **two primitives (oscillator + coupling) → generator (Axiom G)
→ substrate axioms + the CLR → coherence capital (the quantity ascended) → the dimensional ladder
→ the emergent geometry + gauge sector.** As much **Lean** as each link admits; **certs** for the
numeric/empirical; honest **labels** for imported/refuted/frontier.

## Node DAG (bottom-up dependency order)

| Node | Rung | Mode | Honest status | State |
|---|---|---|---|---|
| P-OSC — oscillator `O=(φ∈S¹, a≥0)` | 0 | lean | definition | ✅ **DONE** (`Rung0_Substrate/Primitives.lean`) |
| P-CPL — coupling `K≥0` pairwise | 0 | lean | definition | ✅ **DONE** (Primitives.lean) |
| AX-G — Axiom G (self-interference → multiplicity) | 0 | label | axiom | ⏳ (emergence sub-claim = Conjecture S, OPEN) |
| AX-SUB — A_H / A_φ / A_a / A_bound | 1 | label | axiom | ⏳ |
| AX-K-shannon — A_K bulk rule `K̇=η[R₀cosΔφ−2λK]` | 1 | label | axiom | ⏳ |
| IMP-KBKT — `K_BKT=2/π`; `R₀(2/π)=0.30320246` | 1 | label+cert | **imported** | ✅ **DONE** — `Rung1_EM_2D/Critical.lean` (`K_BKT=2/π` imported label + `π·K_BKT=2` proven); value cert `certs/R0_value/r0_cert.py` (the 0.2975 guard, matches to 1.7e-9) |
| Bessel `R₀=I₁/I₀`, `d/dK log I₀ = R₀` | 0 | lean | **proven** | ✅ **DONE, NO AXIOM** (`Rung0_Substrate/Bessel.lean`: I₀,I₁ via von Mises integral, I₀′=I₁ by diff-under-integral; axioms ⊆ allowlist) |
| N-CLR-GRAD — bulk Shannon CLR **is** `−∇_K V` | 0 | lean | **proven** | ✅ **DONE** (`Rung0_Substrate/CLR.lean`: `clrDrift = −∇_K V`, axioms ⊆ allowlist; built on the Bessel identity, no axiom in the chain) |
| N-CLR-FIEDLER — Fiedler channel `Σ S_ij = 0` | 0 | lean | **proven** | ✅ **DONE** (`Rung0_Substrate/Fiedler.lean`: `Σ_i (g_i−⟨g⟩)=0`; axioms ⊆ allowlist) |
| Bessel `R₀′ = 1−R₀²−R₀/K` | 0 | lean | **proven** | ✅ **DONE, NO AXIOM** (`Rung0_Substrate/BesselDeriv.lean`: `I₁′=I₀−I₁/K` via integration-by-parts, then quotient rule; axioms ⊆ allowlist) |
| N-CLR-REPEL — bulk CLR **repels** from `2/π` | 1 | cert + lean | **proven** | ✅ **DONE** — cert `certs/clr_repulsion/repel_cert.py` (`d K̇/dK = +0.143 > 0` at 2/π); the analytic `R₀′` it relies on is now Lean-proven (above). The *value* at the transcendental `2/π` stays cert (interval arithmetic). |
| N-CAP-DEF — `C = I_φ·ρ` | 0 | lean | definition | ✅ **DONE** (`Rung0_Substrate/Capital.lean`) |
| N-CAP-BOTHREQ — `I_φ=0 ∨ ρ=0 ⇒ C=0` | 0 | lean | **proven** | ✅ **DONE** (`capital_both_required`, axioms ⊆ allowlist) |
| N-CAP-PRODRULE — `dC/dt = I_φ'·ρ + I_φ·ρ'` | 0 | lean | **proven** | ✅ **DONE** (`capital_deriv`, `deriv_mul`) |
| N-CAP-SAT — `C ≤ I_max·ρ_max` (Thm 5.3) | 0 | lean | **proven** | ✅ **DONE** (`capital_le_of_le`) |
| N-THM-L — Theorem L: `dC/dt≥0 → PLMs` | 2 | frontier | proven-on-paper | RETIRED 2026-11-11 for the product (Thm 7.1 circular); free-capital form PROVEN: `joint_coherence_ascent` |
| N-LT01-ASCENT — Thm 7.1 composite ascent | 2 | frontier | **proven-CONDITIONAL** on A1–A10 | RETIRED 2026-11-11 for the product (Thm 7.1 circular); free-capital form PROVEN: `joint_coherence_ascent` |
| N-DIAMOND-SIMPLEX — static tetrahedral simplex | 2 | lean | proven | ✅ DONE (`Rung2_Matter_3D/Diamond.lean`) |
| N-LT82-ZBOUND — `z ≥ 4` (3D bipartite spanning) | 2 | lean | proven (lower bound) | ⏳ (gives z≥4, NOT z=4; energy favors FCC) |
| N-LADDER — "matter doesn't persist in 2D" → 3D | 2 | empirical | empirical/physical-argument | ⏳ (not a closed theorem) |
| N-GAUGE-DRESS — gauge-dressed CLR (SU(2) links) | 3 | empirical | **mixed** | ⏳ (geom lemmas DERIVED; "preserves α" ASSERTED/deferred) |
| N-CONJ-S — Conjecture S (geometry emerges) | 3 | frontier | **OPEN KEYSTONE** | ⏳ (decisive crystallization experiment never run) |

## The honest seams (do not let the migration overclaim these)
- **`K_BKT=2/π` is IMPORTED** (Kosterlitz vortex-marginality), not a CLR output. The bulk Shannon
  CLR provably **repels** from it. `R₀(2/π)=0.30320246` is an *evaluation* of the import.
- **LT-214** (CLR self-tunes to `K_BKT`) — single-λ autonomous attractor **REFUTED**; downgraded
  PROVED→HYPOTHESIS (2026-06-20). Survives: vortex *necessity* (proven); `K_bulk≈16/π²`
  (empirical-conditional, ~1.5% low, `converged:false`).
- **z=4 / diamond is soft-selected, emergence-pending** (Conjecture S). Every experiment hard-feeds
  the diamond (`genesis.rs:90`). `z≥4` is a derivable lower bound; z=4 uniquely is not (energy
  favors FCC z=12). The "Diamond selection PROVED" registry label (LT-82) is a known erratum.
- **Gauge-dressed CLR**: geometric lemmas are real; but "preserves K_bulk and the α derivation" is
  a single asserted sentence deferred to an unwritten companion paper, in tension with
  `cos^dressed_bulk = 2/3 ≠ 1`. It **inherits** α's imported `2/π`; it adds no independent α rigor.
- **The two CLR formalizations must not be conflated**: the von-Mises form `K̇=η[R₀cosΔφ−2λK]`
  carries the proven gradient-flow label (N-CLR-GRAD); LT-21's covariance/eligibility form carries
  the separate score-identity SGD proof (Borkar SA — **not** Lean-tractable).

## Open questions for the human (from the grounding synthesis)
1. **Bessel API gap — RESOLVED 2026-06-20 by building it, not axiomatizing.** `Rung0_Substrate/Bessel.lean`
   defines `I₀,I₁` by the von Mises integral and proves `d/dK log I₀ = R₀` (kernel-certified, no
   axiom). **The companion `R₀′ = 1 − R₀² − R₀/K` is also now proven** (`BesselDeriv.lean`: `I₁′=I₀−I₁/K`
   via integration-by-parts, then quotient rule; no axiom). The "axiomatize" default was rejected per
   the program's prove-don't-axiom ethos — the whole Bessel→CLR→repulsion chain is axiom-free.
2. **Theorem L / LaSalle** — N-THM-L and N-LT01-ASCENT are proven-on-paper but Lean-gated on
   LaSalle not being in mathlib. Gate as `frontier` now, or invest in a mathlib LaSalle PR?
3. **A1–A10 encoding** — as explicit hypotheses on the ascent theorem, or a `legality` structure?
   Do not silently assume them when emitting the budget-arithmetic cert.
4. **LT-82 erratum** — fix the "Diamond selection PROVED" registry label in this migration, or
   defer (different erratum family: graph-crystallization)?
5. **Conjecture S decisive experiment** — is running the never-run crystallization test (CLR on an
   amorphous graph → does z→4 emerge? / does the tetrahedron strictly maximize native capital?) in
   scope, or strictly future work? Until it runs, every emergence node stays `frontier`.

## Done this session (2026-06-20)
First real Lean lap landed and verified: `Rung0_Substrate/Primitives.lean` (both primitives) +
`Rung0_Substrate/Capital.lean` (capital def + 3 proven theorems). `lake build` green (8498 jobs);
`#print axioms` on all three = `[propext, Classical.choice, Quot.sound]`, no `sorryAx`. The LT-01
capital algebra is now kernel-certified at honest status (the conditional ascent law is N-LT01-ASCENT,
left frontier). Next lap: N-CLR-GRAD (with the Bessel `axiom`), the R₀ cert, the imported/empirical
labels.
