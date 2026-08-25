# Open Derivations — where the program is NOT derived, and what it would take

*The honest ledger of gaps. Every constant/claim that is currently a cert, a label, a conditional,
or a frontier — sorted by WHAT IT WOULD TAKE to promote it. Companion to `MIGRATION_STRATEGY.md`
(how things import) and `LT_MAP.md` (what exists). The discipline: never let a gap hide behind a
`PROVED` label; flag it here.*

## The one distinction that organizes everything

"Derive a constant" means two completely different things:

- **Kind A — a FORMALIZATION gap (definite evaluation).** The number is *fully determined* by the
  stated model inputs and formula; it may still lack a tight kernel enclosure (the cert uses
  floating-point; promotion means bounding the same model number by **interval arithmetic** in
  Lean). This closes a mathematical evaluation gap, not the separate question of whether the
  formula and its inputs describe nature. e.g. the tight R₀(2/π) and conditional-alpha intervals.
- **Kind B — a PHYSICS gap (dynamical emergent).** The number is *what the dynamics settle to* — a
  fixed point, an L→∞ extrapolation, a Monte-Carlo average. There is no closed form to bound; to
  "derive" it you must **prove the dynamical theorem** (convergence / the mechanism). Promotion is
  *research*, and sometimes it's **refuted** (the mechanism doesn't hold). e.g. K_bulk→16/π².

> **α is the microcosm of all of it.** The displayed self-consistent map now has a kernel-proven
> unique fixed point in `[0,1]`; the **inputs** `2/π` (imported), `z=4` (selected), and the shell and
> exponent factors (modeled) remain explicit. The **conditional value 137.032** is still kind A at
> tight-interval level; identifying that fixed point with physical alpha is a separate physics gap.
> The last **137.032→137.036** also needs a VP/LCE coefficient that is kind B, OPEN.

---

## Kind A — formalization gaps (derivable in Lean; pending interval arithmetic)

These are *not* open physics. The value is determined; the gap is that we recompute it in scipy,
not in the kernel. Promotion = build interval/series bounds in Lean.

| Constant | Status | What it takes |
|---|---|---|
| **R₀(2/π) = 0.30320246** | **PARTIAL KERNEL** (`R0_two_div_pi_bound`) | The integral/Taylor machinery and coarse interval `0.3031 < R₀(2/π) < 0.3033` are kernel-proven. The former `10⁻⁹` target is **not** yet met; tighten the rational enclosure if all printed digits are to be promoted. |
| **conditional readout reciprocal ≈ 137.032** | **ANALYTIC SKELETON KERNEL; interval OPEN** (`AlphaReadout.lean`, `certs/alpha_readout`) | Strict decrease gives global fixed-point uniqueness, and endpoint brackets give a unique fixed point in `[0,1]`. Remaining kind-A work: certify tight rational endpoint brackets and reciprocal bounds. Separate physics work must justify the map and identify its fixed point with physical alpha. |
| ratios `K_cross=8/π²`, `K_cross/K_BKT=4/π`, `R₀(K_cross)=3/8` (LT-186) | cert | mostly rational/π arithmetic (`norm_num`); the R₀(K_cross) piece rides the R₀ machinery. Easy once R₀ lands. |
| Bessel roots `r_c=1.528` (LT-60), `K*=0.97` (LT-61), `K_eff_max` (LT-66) | cert | root-existence + interval bracketing of a Bessel-ratio equation (IVT + monotonicity + interval eval). Medium, rides R₀/R₀′ (both already in Lean). |
| `1/R₀⁴ = 118.32` skeleton, `V=R₀⁴` (LT-106) | **KERNEL (coarse)** (`inv_R0_pow4_skeleton`) | Kernel interval `118.1 < 1/R₀(2/π)^4 < 118.6`; tighter printed digits remain an interval-refinement task. |

**Net:** The coarse R₀ enclosure and conditional alpha fixed-point structure have landed. The next
high-value formalization task is directed `rpow` interval arithmetic tight enough to enclose the
conditional reciprocal near `137.032`, without promoting the separate physical identification.

---

## Kind B — physics gaps (need a DERIVATION / DYNAMIC THEOREM, not formalization)

These cannot be interval-bounded because there's no closed form — the value emerges from running the
dynamics. To "derive" them you must prove the mechanism. **Several are the program's deepest open
problems; some attempts were refuted.**

| Claim | Status | The dynamic theorem needed (and where it stands) |
|---|---|---|
| **K_bulk → 16/π²** | EMPIRICAL-conditional (~1.5% low, `converged:false` @ L=8) | prove the CLR flow *converges* to 16/π². The simple single-λ self-tuning was **REFUTED** (LT-214: bulk flow repels from 2/π, essential-singularity → zero pinning). What survives: a *constrained operating point* (CLR drive ∧ marginality cap). **OPEN** — needs the two-channel constrained-mean mechanism or a tight multi-seed FSS. |
| **noise band `D_low, D_high`** (LT-03/07) | mixed (analytic skeleton + *empirical calibration*) | the edges are Gibbs-derived in form but the tight constants are calibrated (R_crit theory 1.5 vs empirical 2.5). Needs the tight-constant derivation; the *form* is Lean-able (kind A), the *constants* are kind B. |
| **NPD growth / deep NPD** (LT-04/05/06) | empirical (LT-06 had a 100× noise bug; theory revised post-hoc) | prove NPD≥k is *forced*, not just observed. Currently transient clusters, no permanent spectral gap. OPEN. |
| **r\*** (the CLR parameter, LT-188) | NEGATIVE_RESULT | K_BKT is a *repelling* fixed point (dK̇/dK>0); the simple R₀² mechanism is insufficient. Refuted in its simple form. |
| **g−2 Schwinger value** (LT-107, the LT-110–169 saga) | OPEN (first number 7.03e-5 = 6% of Schwinger, over-screened) | the full magnetic-moment derivation; many routes ruled out (LT-150–158). OPEN chain. |
| **proton mass, Koide Q** (LT-218/216) | cert with *open inputs* | the j-values `(1/2,3/2,5)` and the Casimir addition rule are *topological inputs*, not derived; Koide deps on refuted LT-214/215. Need the derivation of the inputs. |

---

## The two keystones (the deepest kind-B gaps — "the whole game")

1. **Graph crystallization.** Does `d=3 / z=4 / the diamond` *emerge* from coherence ascent, or is it
   hand-fed? Today: **soft-selected**, `genesis.rs` hard-codes the diamond in 100% of runs. The
   decisive never-run experiment: CLR on an amorphous initial graph → does z→4 crystallize?
   (Conjecture S; spine §5,§9.) Until closed, `z=4` is a permanent INPUT.
2. **Criticality pinning.** Why does the vortex pin K at exactly `K_BKT=2/π`? Bulk CLR provably
   *repels*; single-λ self-tuning **REFUTED**. Needs: derive the vortex free-energy cost from the
   Kosterlitz RG with `2/π` as a one-λ functional minimum — or accept `2/π` is irreducibly
   **imported**. (spine §3,§8,§9.)

---

## Imported, not derived (honest inputs — promotion would mean removing the input)

- **`K_BKT = 2/π`** — the Kosterlitz 2D-XY vortex-marginality value. Taken from established physics.
  (Removing it = closing keystone 2.)
- **`z = 4`** — selected coordination. (Removing it = closing keystone 1.)
- **QFT uniqueness theorems** the deep-Lean tower would *cite* rather than re-prove: Stone–von Neumann
  (CCR uniqueness, LT-48), Osterwalder–Schrader reconstruction (LT-44–54), Nevanlinna–Sokal /
  Borel summability (LT-50–54). These are established mathematics, imported as named theorems.

## Conditional, not unconditional (proven only under stated assumptions)

- **The ascent law `dC/dt ≥ 0`** (Theorem L / LT-01 Thm 7.1) — PROVEN-CONDITIONAL on A1–A10 + S1 +
  near-synchrony, and Lean-gated on **LaSalle** (not yet in mathlib). The unconditional version is a
  frontier. *This is why `Capital.lean` proves only the algebra and leaves the ascent law frontier.*
- The **LT-1–20 conditional band** — 11 registry `PROVED` tags overclaim vs conditional/empirical
  reality (`LT_1_20_REVIEW.md` drift flags).

## Refuted / closed negatives (do NOT migrate as positive — record the disproof)

LT-214 (CLR self-tunes to K_BKT — disproof lives as `certs/clr_repulsion`) · LT-215 (Koide
cross-section, FALSIFIED) · LT-159/160 (K-halo / Dirac-sea, ARTIFACT_RISK) · LT-188 (emergent r*) ·
LT-194 (vortex-skyrmion seagull). Plus falsified sub-results inside empirical nodes (LT-76, 95,
150–158, 161–169, 179, 93).

---

## How to read this ledger when migrating

- A **kind-A** node → migrate the structure as a `lean` theorem now; carry the value as a cert; the
  *value-as-Lean-theorem* is a separately-flagged interval-arithmetic task (start with R₀).
- A **kind-B** node → it stays `empirical`/`frontier` until the dynamic theorem is proven; do NOT
  dress it as derived. Promotion is a research task, tracked as a keystone/frontier.
- An **imported** value → label it; promotion means closing a keystone.
- A **refuted** claim → record the negative; never migrate as positive.
