# Review — theorem registry LT-1..20 (the noise / annealing / lattice-fundamentals band)

*Survey 2026-06-20 (citation-verified workflow `wf_b5ec4b65`). Honest status, not the registry's
`claim_label` (which has drifted). Feeds the migration backlog — see `MIGRATION_PLAN.md`.*

**Bottom line.** LT-1..20 is the program's foundational band and it is **one stack**: nearly every
entry consumes a single object — the **Gibbs measure** at β = K/D on the phase torus, and its
**metastable noise band `[D_low, D_high]`** (LT-03) — driven by the **A9′ NOISE→CONSOLIDATE→ANNEAL**
cycle (LT-05/06/07/08). Honest reality is far more *conditional* than the registry's eleven `PROVED`
tags suggest: only **LT-18** (Gibbs entropy monotonicity) and **LT-15** (mode-map continuity) are
cleanly proven within scope; LT-06 is frankly EMPIRICAL (a numerical sweep with a corrected noise
bug + a wrong-then-revised prediction); LT-20 is a status-map mislabeled as a theorem.

## The landscape, by theme (honest status)

| LT | Theme | registry → honest | What it actually is |
|---|---|---|---|
| 01 | capital | PROVED → **mixed** | `C=I_φ·ρ` master chain. Algebra MIGRATED (Lean); ascent law conditional (frontier). |
| 02 | lattice-fundamental | PROVED → **mixed** | Pure-math core: Kuramoto/XY on a graph, global existence (Grönwall), exact energy-balance identity. Most honest doc in the band. |
| 03 | **noise** | PROVED → **mixed** | **Keystone:** derives `D_low/D_high` from the Gibbs measure. Analytic skeleton + *empirical calibration* (R_crit 1.5 vs 2.5; EXP-103: D_low IS the live frozen-inference noise floor). |
| 04 | spectral | PROVED → **mixed** | NPD spectral-tier growth; conditional on the A9′ noise-clustering mechanism (constants open). |
| 05 | **annealing** | PROVED → **mixed** | **Core annealing doc:** the A9′ controller (T_noise=300/consolidate=600/anneal=300; D=1.5/0/0.05). Self-labels "CLOSED (conditional)". |
| 06 | **annealing** | PROVED → **EMPIRICAL** | Deep NPD≥2 — a numerical sweep (6/7 topologies); a 100× Euler-Maruyama noise bug was the original blocker; transient clusters, no permanent spectral gap. |
| 07 | **annealing** | PROVED → **mixed** | A9 formal closure: the `[D_low,D_high]` band non-empty for sparse graphs, collapses for expanders. Self-labels "CLOSED (conditional)". |
| 08 | **noise** | PROVED → **mixed** | **Core noise theorem:** deterministic recruitment paths proven NEGATIVE; only Langevin noise in the band creates the initial multi-cluster PLMs. Regime-conditional, empirically validated. |
| 09 | annealing | EMPIR_SUPP → mixed | Closes recruitment PAS-dip / heat-kernel NPD proxy obligations. |
| 10 | lattice-fundamental | EMPIR_SUPP → **empirical** | CRS winding: explore (noise pulse) winds more than baseline (p=0.000, 12 seeds). Clean empirical-cert target. |
| 11 | **noise** | EMPIR_SUPP → **empirical** | Conditional universal winding law (U1–U8); Thm 6.1 proof-sketch only. |
| 12 | annealing | PROVED → **mixed** | Bloom-vs-doom: `p_doom ~ exp(-N·Γ)`. Kramers on a 1D projection; duty-cycle assumed (A10). |
| 13 | lattice-fundamental | PROVED → **mixed** | Six loose ends; "100% closure" overstates (R_amp≤0 on general graphs still conditional). |
| 14 | geometry | PROVED → **mixed** | PLM slow manifold via Fenichel; "Universal" only partly proved (mesoscale; substrate-independence open). |
| 15 | spectral | PROVED → **proven** | Mode map `(φ,a,K)→(n_m,Ω_m)`: continuity/Lipschitz + identifiability/injectivity. **Cleanly proven.** |
| 16 | lattice-fundamental | PROVED → **mixed** | Continuum limit → harmonic-map heat flow (O(h²), Sobolev) — rigorous; the SPDE extension is conditional (N1–N3). |
| 17 | other | PROVED → **mixed** | NS / Beltrami bridge; near-Beltrami closure conditional on a C⁰ bound, universal R_c numerical only. |
| 18 | **annealing** | PROVED → **proven** | **Gibbs entropy–order monotonicity:** `dS_G/dβ<0`, `dE[I_φ]/dβ>0`, from the Kuramoto/XY Gibbs measure. **Cleanly proven (classical thermodynamics).** |
| 19 | geometry | EMPIR_SUPP → **empirical** | SE(3) extension (rigid motions, frame/position channels). |
| 20 | other | PROVED → **mixed** | A *status-map* document (mislabeled as a theorem); ~31% partially-proved, ~19% speculative. |

## Migration candidates (ranked) — what to climb next from this band

1. **LT-18 [lean]** — Gibbs entropy–order monotonicity. The cleanest genuinely-proven entry AND a
   noise/annealing keystone. `dE/dβ = −Var(E) ≤ 0` is classical thermodynamics — Lean-provable on a
   finite ensemble. *Top pick: it makes the noise-band physics honest and is self-contained.*
2. **LT-15 [lean]** — mode-map continuity/identifiability (Lipschitz + injectivity). Clean.
3. **LT-16 [numeric-cert]** — continuum-limit convergence (O(h²)); has a verification script.
4. **LT-02 [lean]** — the pure-math core under LT-01: global existence (Grönwall) + the exact
   energy-balance identity. Migrate the *unconditional* core; carry the M/R/N/E-conditional
   dynamics-control theorems as flagged frontier.
5. **LT-03 [numeric-cert]** — the noise-band keystone `D_low/D_high`, with live empirical teeth
   (EXP-103). Migrate as a *calibration* cert, NOT parameter-free (R_crit 1.5 vs 2.5).
6. **LT-10 [empirical-script]** — winding empirical closure (cleanest empirical target).

## Drift flags (registry `claim_label` overclaims — to fix in a registry errata pass)

Eleven `PROVED` tags round up over conditional/empirical reality: **LT-04, LT-05, LT-07, LT-12,
LT-13, LT-14, LT-16, LT-17** (PROVED → conditional); **LT-06** (PROVED → EMPIRICAL); **LT-20**
(PROVED → a status-map, not a theorem); **LT-01** (PROVED rounds up the LaSalle-gated ascent law).
*By contrast the registry's `EMPIRICALLY_SUPPORTED` entries (LT-09/10/11/19) are honestly labeled.*
These join the standing errata backlog (the LT-214 / α / R₀ family is already fixed) — a future
registry-honesty pass, not done here.
