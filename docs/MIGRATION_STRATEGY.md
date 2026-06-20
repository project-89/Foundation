# Migration Strategy — how to import 189 LTs into the Lean foundation, logically

*Classification 2026-06-20 (citation-verified workflow `wf_ad2a1d2b`, 8 mappers over the registry +
synthesis). The companion to the inventory `LT_MAP.md`: that lists what exists; this says **how each
imports and in what order.** Honest status, not the registry's drifted `claim_label`.*

## The one idea that makes 189 tractable

**189 LTs is not 189 proofs. They split five ways, and only one way is Lean.**

| Mode | Count | What it becomes | Where |
|---|---|---|---|
| **lean** | ~48 (25%) | a kernel-certified `theorem` (◐ if only the core lands) | `Foundation/` |
| **numeric-cert** | ~13 | a standalone recompute, interval-checked, wired into `ci/check.sh` | `certs/` |
| **empirical-script** | ~96 (51%) | reproduced-run *provenance* (registry note + script path) — **NOT** a foundation node | registry only |
| **imported-label** | 1 | a tagged constant used as hypothesis (`K_BKT=2/π`) | `Foundation/` (assumed) |
| **frontier** | ~25 | `sorry`-permitted stub / honest open note | `Foundation/Frontier/` |
| **refuted** | 6 | recorded as a negative, **never migrated as positive** | cert / registry |

So the *Lean* obligation is a **minority backbone (~48)** — and most of those are **hard** (Borel
summability, OS reconstruction, Peter-Weyl, Fenichel) whose uniqueness rests on **imported** theorems
(Stone–von Neumann, Nevanlinna–Sokal). **Only ~10 are easy/medium AND ready now** — that is the
actionable queue. The empirical *majority* (~96) never enters Lean; it lives as reproduced
provenance, and a large fraction are honest **negatives**. The *headline physics* (every famous
number — α, G, Koide, m_p/m_e, the noise law) is **~13 certs**, not proofs.

## The actionable Lean queue — next ~10, ready now (deps satisfied)

Do these in roughly this order (no-deps / easiest first). These are the realistic near-term import.

1. **LT-02** [medium] — Lyapunov `dH/dt ≤ 0` identity (the defect-repaired pure-math core; no deps). *Flagship.*
2. **LT-18** [medium] — Gibbs entropy monotonicity `dE/dβ = −Var(E) ≤ 0` (the noise/annealing keystone; no deps). *Top pick.*
3. **LT-03** [easy] — spectral-constant thresholds (`D_low/D_high`) as Bessel/Gibbs functions.
4. **LT-13** [easy] — tightened constants (rides LT-03).
5. **LT-71** [medium] — Furry/trilinear obstruction (Z₂ charge-conjugation vanishing; finite group action).
6. **LT-12** [medium] — Bloom/Doom threshold inequality (stochastic, under stated budget).
7. **LT-57** [medium] — Entropy–Spectrum identities `m=−log C`, `χ` recursion (rides the Bessel `R₀` already in `foundation/`).
8. **LT-04** [medium] — NPD weighted-Laplacian PSD + eigenvalue tiering (growth-law stays conditional).
9. **LT-07** [medium] — A9 structure-adapted `I_φ` + spectral boundary (PAS algebra).
10. **LT-80** [medium] — extend g=2 Clifford + Gordon `F1=1,F2=0` (already partly in `foundation/`).

## The full Lean queue (bottom-up), in bands

- **Rung-0 substrate** (mostly DONE): LT-01◐ · LT-21◐ · Bessel/BesselDeriv · LT-174◐. Next deps-ready: LT-02, 18, 03, 13, 12, 04, 07.
- **Bessel / entropy ridge** (rides the `R₀` primitives already present): LT-57 → 58 → 59 → **60(done)** → 61 → 64 → 67 → 62 → 65 → 68 (`m=−log C`, `χ=dR₀/dK`, von Mises channel capacity, Rényi-2, double-well).
- **EM / Dirac matter sector** (Rung-1/2): LT-77 (Bloch→Dirac cone) → **80(done)** → **89(done)** → 95 → 97 → 100 → 101 (`g=2` from `{σ,σ}`, exact Cliff(4,0), `v_D²=1/3`).
- **Finite-group / rep-theory** (ride mathlib Peter-Weyl / character tables): LT-87 (A_d Cartan), 109 (S₄), 116 (2O double group), 118 (su(2) `f^{abc}=ε^{abc}`).
- **Deep QFT back-half** (hard; kernels lean-able, uniqueness IMPORTED): LT-41/43/44/46/47/48/50–54 — do the clean kernels (`Σcsc²(πq/N)=(N²−1)/3` LT-47, RP/Bochner positivity LT-44, entire+factorial Borel LT-50), but import Stone–von Neumann, Nevanlinna–Sokal, OS-reconstruction as **named external theorems**, not re-proofs.

## Cert bucket (~13) — the headline constants (recompute, NOT proof)

- **α / fine-structure**: LT-106 (`R₀⁴=0.00845`), LT-187 (`137.032`, 0.003% — *done as `certs/alpha_readout`*), LT-199 (VP-crossover, −0.005 ppm), LT-186 (`K_cross=8/π²`).
- **gravity**: LT-200 (`α_G`, G to 6.7 ppm; 3 open derivation gaps).
- **Koide / mass**: LT-216 (Q to 46 ppm — *deps on refuted LT-214/215; j-values open*), LT-218 (`m_p/m_e=1836.16`, 4.9 ppm).
- **noise / FDT**: LT-219 (the BKT noise law `D=πK·max(0,(I_φ−R₀)/(1−R₀))` — lean-easy algebraic), LT-105 (per-bond equilibrium).
- **Bessel-ratio roots** (ride their lean parents): LT-60 `r_c=1.528`, LT-61, LT-66, LT-97 `C_v`.

## Frontier (~25) — honestly open

- **Hard PDE beyond mathlib**: LT-14 (Fenichel slow manifold), LT-16 (continuum→harmonic-map heat flow), LT-17/55/203–206 (NS / Beltrami — explicitly NOT Millennium, validations unimplemented).
- **Cover/selection conjectures**: LT-45 (SU(2) cover), LT-09/11/20.
- **PLANNED, unexecuted** (registry overclaims): LT-88/90/91/92/108, LT-163/164, LT-183/184/185, LT-189/190/191.
- **Speculative neural/BCI + chemistry**: LT-201, LT-207–213, LT-221.

## Refuted (6) — record, do not migrate as positive

LT-214 (CLR self-tunes to K_BKT — *recorded as `certs/clr_repulsion`, the disproof*) · LT-215 (Koide
cross-section, FALSIFIED) · LT-159, LT-160 (K-halo / Dirac-sea — ARTIFACT_RISK, polaron collapse) ·
LT-188 (emergent r* — K_BKT is repelling) · LT-194 (vortex-skyrmion seagull — destabilizes).
*Plus many falsified sub-results inside empirical nodes (LT-76, 95, 150–158, 161–169, 179, 93) —
record the negative, never migrate as positive.*

## The "how" — the import procedure

1. **Route by mode** (table above). A `lean` node proves the algebraic *kernel* under explicit
   `NodeMeta` assumptions; land the clean kernel as `proven`, mark the conditional remainder
   **◐ conditional** (the LT-01/21/58/174 pattern). A `numeric-cert` is a script under `certs/<theme>/`
   wired into `ci/check.sh` — **no Lean obligation, the value is the deliverable**. `empirical-script`
   is NOT migrated — recorded as reproduced-run provenance with its script path. `imported-label` is
   one tagged constant. `frontier` is `sorry`-permitted + honest. `refuted` is recorded as a negative.
2. **Order bottom-up** by `key_deps`, rung by rung — deps-ready nodes first (the next-10 above).
3. **Gate with `gen_views`**: every node carries `NodeMeta(kind)`; a `proven` node containing `sorry`
   turns the gate RED (`ci/negative_test.sh`). Keep overclaimed registry labels OUT — migrate at
   honest status only. This is what stops the drift from re-entering.

**Bottom line:** treat the corpus as *one small Lean spine + a large parallel cert layer + honest
frontier/refuted labels*. The Lean climb is finite (~48, ~10 ready now); the certs are independent
(knock them out in any order); the empirical bulk stays as provenance. That is the whole map.
