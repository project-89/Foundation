# C_PARA FROM THE KT VORTEX-PAIR SCREENING — is the finite-size amplitude `C_PARA≈4.6553` a `4π³y²` object, or a single-pair polarizability? (2026-07-07)

**STATUS: THEORY + NUMERIC (paper-level; numpy/scipy spot-checks; BKT literature verified via web;
NO lake, NO Lean node touched). This note attacks the *last EMPIRICAL-ANCHORED coefficient* on the 2/π
ledger: `C_PARA=4.6553`, the amplitude of the L1-lemma's paramagnetic soft-mode
`x_para(L)=C_PARA·ln(L/2)/L²` (`l1_lemma_check.py:111`). The `x_para` FORM is DERIVED and its size-scaling
is now CONFIRMED (`L1_STIFFNESS_SCALING_PREREG_2026-07-07.md`, verdict `L1-SCALING-CONFIRMED`, commit
50ca299); the coefficient `C_PARA` stayed anchored to a single size, its first-principles link to the KT
`4π³y²` screening a NAMED FRONTIER (`CLR_SCHA_RENORMALIZATION_2026-07-05.md:314` item 3;
`l1_lemma_check.py:110`). This note works that link. It PROVES nothing kernel-side and changes NO canon
tier: `E1(L1)` stays HYPOTHESIS (`CANON_LOCK_2026-07-05.md:66`); **`2/π` stays IMPORTED** (the marginality
import — the Nelson–Kosterlitz universal jump — is NOT re-derived here and is honestly carried).**

**Rigor labels, per claim (never rounded up; a NULL is a result):**
**KERNEL** (Lean-certified, no sorry) · **STANDARD** (textbook 2D-XY / BKT, carried) ·
**DERIVED** (composed here from labelled in-tree inputs) · **NUMERIC** (spot-checked here, script cited) ·
**CARRIED** (a standard step used as-is, its anchor named) · **IMPORTED** (external constant/form taken) ·
**EMPIRICAL-ANCHORED** (fixed by a measurement, not derived) · **HYPOTHESIS** (named open link).

**ANTI-SMUGGLING (the program's rule, applied to THIS task).** The task is a *real derivation of 4.6553
from primitives*, not a fit relabeled. So the discipline: a candidate reconstruction counts only if it
(a) lands on `4.6553` to the measured precision (`±~0.1`, the ladder spread) using in-tree constants with
**no** free multiplier, AND (b) is the SAME OBJECT (matches the confirmed `ln(L/2)/L²` finite-size
scaling, not the opposite `+ln L` bulk scaling). A number that only matches after inserting a fitted
`O(10⁴)` "geometric factor," or that has the wrong `L`-dependence, is import-laundering and is reported as
a NULL.

**Numeric backing (this note, scratch — reproduced inline):** the anchor arithmetic, the `4π³y²`
magnitude/scaling adjudication, the **faithful single-pair harmonic reconstruction of the measured
`x_para` on the real CLR-frozen state** (the positive result), and the closed-form basket. All numbers
below are from those runs. Ground-truth measured `x_para(L)` = the CONFIRMED verdict run
`l1_stiffness_scaling_results.json` (5 seeds, ladder `{12,16,24,32,48,64}`).

---

## 0. HEADLINE — the answer, tiered

> **NO — `C_PARA=4.6553` does NOT follow from `4π³·y₀²` (girth-6 fugacity `y₀=R₀(2/π)⁶`), nor from any
> clean in-tree `4π³·(…)` combination.** The naive identification is off by **`6.2×10⁴`**
> (`4π³y₀² = 7.49×10⁻⁵`), has the **OPPOSITE finite-size scaling** (the KT thermal-gas screening grows as
> `+ln(L/a)`; `x_para` decays as `ln(L/2)/L²`), and applies in a regime the substrate is not in (the bulk
> stiffness is DEEP confined, `πK_eff=6.55≫2`, where the `y²` pair-screening integral converges to zero).
> **[NUMERIC, decisive NULL].**
>
> **What DID land (the positive result):** `x_para` is the paramagnetic current-fluctuation of a SINGLE
> *imprinted* vortex–antivortex pair — **not** a `y²`-suppressed thermal gas of virtual pairs. Its
> harmonic-order estimator `x_para = bᵀL_w⁺b/(n_x·K_eff)` (derived §3) **reproduces the Langevin-measured
> `x_para(L)` to within `~5–14%` across the whole ladder with NO free parameter**, using only the real
> CLR-frozen `θ*` and `K*_ij` fields. So the MECHANISM behind `C_PARA` is DERIVED: it is the single-pair
> polarizability of the CLR-dressed frozen state. But its VALUE is a **lattice-core-structure O(1)
> amplitude** (set by the dead-core `K*→0` dressing), not the universal KT screening constant `4π³y²`.
> **[DERIVED mechanism + NUMERIC].**
>
> **Verdict:** `C_PARA` **stays an EMPIRICAL-ANCHORED finite-size amplitude.** Its derivation is upgraded
> from "unknown link to `4π³y²`" to "the single-imprinted-pair polarizability quadratic form
> `bᵀL_w⁺b`, numerically reproduced from the frozen fields" — a *mechanism*, not a closed form. The
> honest residual is stated in §6. **The `4π³y²` frontier is CLOSED as a NULL: it was the WRONG object**
> (thermal-gas screening vs single-pair polarizability — the program's own same-value/wrong-object trap,
> here a same-*log*/wrong-object trap).

---

## 1. THE TWO CANDIDATE OBJECTS — the trap, named first

`x_para` and the KT screening SHARE a vortex-pair logarithm, and that shared `ln` is exactly the bait. The
discipline is to keep them distinct:

| | **[A] KT thermal-gas screening** | **[B] `x_para` (the L1-lemma object)** |
|---|---|---|
| physical content | dielectric response of the **thermal ensemble** of virtual v/av pairs | paramagnetic soft-mode of **one imprinted** v/av pair, `d=L/2` |
| fugacity order | `∝ y²` (a pair must be thermally excited: two core-energy costs) | `∝ y⁰` (the pair is present by construction, probability 1) |
| the log | `∫dr/r` over pair separations at marginality → `ln(L/a)` | `∫2πr dr/r²` annulus sum over the imprinted pair → `ln(L/2)` |
| normalization | **intensive** (per bond already; a bulk stiffness correction) | **one pair / `L²` bonds** (helicity summed over `L²`, then `÷L²`) |
| `L`-scaling | `Δ(1/K) = 4π³y²·ln(L/a)` — **INCREASES** with `L` | `x_para = C·ln(L/2)/L²` — **DECREASES** with `L` |
| coefficient | `4π³` (universal, KERNEL of the RG) × `y²` | `C_PARA` (O(1), lattice-core-structure) |

**The trap [named].** "Both have a vortex-pair `ln`, and the KT screening's coefficient is the clean
`4π³` — so `C_PARA = 4π³·y²·(geometry)`." This launders a thermal-gas constant onto a single-pair
amplitude by hiding the mismatch in an unnamed "geometry" factor. §2 shows that factor is `6.2×10⁴` and
that the two objects scale OPPOSITELY in `L` — decisively different objects. §3 identifies the correct
one.

---

## 2. THE KT RECURSION AND THE THERMAL-GAS SCREENING — verified, then ruled out (three ways)

### 2.1 The recursion (literature-verified)

The Kosterlitz–Thouless renormalization-group flow for the 2D Coulomb gas / 2D XY model
(Kosterlitz 1974; standard form, **verified via web against the RG review literature**, e.g.
[Kosterlitz-Thouless RG review, cond-mat/9711040](https://arxiv.org/abs/cond-mat/9711040) and the FRG
re-derivation [PRE 96, 042107 (2017), arXiv:1707.01098](https://arxiv.org/abs/1707.01098), which states
`dρ_s⁻¹/dl = 4π³ y² + O(y⁴)`, `dy/dl = [2 − πρ_s]y + O(y³)`):

```
   d(1/K)/dl = 4π³ y²  + O(y⁴)        [stiffness / inverse-dielectric flow]
   dy/dl     = (2 − πK) y + O(y³)     [fugacity flow]        (K_c = 2/π: πK_c = 2)
```

**[STANDARD, VERIFIED].** `K` is the dimensionless stiffness, `y=e^{−βμ_c}` the vortex fugacity (`μ_c` =
core energy), `l=ln(scale)`, transition at `πK=2` i.e. `K=2/π` (the same marginality `vortex_marginality`
`VortexMarginality.lean:69` KERNEL-certifies). The `4π³` is the pair-polarizability coefficient the task
names.

### 2.2 The bulk stiffness renormalization it implies

Integrating the flow, the renormalized inverse stiffness picks up the pair screening
```
   K_R⁻¹ − K⁻¹ = 4π³ ∫₀^{ln(L/a)} y(l)² dl = 4π³ y₀² ∫_a^L (dr/r)(r/a)^{2(2−πK)} .
```
**At marginality (`πK=2`)** the integrand is `dr/r` and this is the marginal log
`= 4π³ y₀²·ln(L/a)` **[STANDARD]** — a bulk correction that **grows** with system size and is
`y²`-suppressed.

### 2.3 Ruling it out — magnitude, scaling, phase

**(i) Magnitude — off by `6.2×10⁴`.** The program's in-tree fugacity is the girth-6 hexagon loop
`y₀ = R₀(2/π)⁶` (`ALPHA_RIGOR`: the forced leading vacuum-polarization loop). With
`R₀(2/π)=0.303202` (`l1_direct_check_results.json:R0_2overpi`; `repel_cert.py`):
```
   y₀ = R₀(2/π)⁶ = 7.7696×10⁻⁴ ,  y₀² = 6.037×10⁻⁷ ,  4π³ y₀² = 7.487×10⁻⁵ .
   C_PARA / (4π³ y₀²) = 4.6553 / 7.487×10⁻⁵ = 62179 .
```
The "geometric factor" needed to rescue the identification is `~6.2×10⁴` — **not** a clean in-tree number
(`2/y₀² = 3.3×10⁶`, `1/y₀² = 1.7×10⁶`, no power of `π/R₀/(2/π)` lands there). **[NUMERIC — NULL].**
Equivalently: the fugacity that *would* give `C_PARA=4π³y_eff²` is `y_eff=0.1937`, which is not
`R₀^n` for any integer `n` (`−ln y_eff/ln R₀ = 1.375`, non-integer). **[NUMERIC — NULL].**

**(ii) Scaling — opposite sign of `L`-dependence.** The KT screening `Δ(1/K)=4π³y²·ln(L/a)` **increases**
with `L`; the measured `x_para=C·ln(L/2)/L²` **decreases** with `L` (`x_para`: `0.058→0.0037` over
`L=12→64`, CONFIRMED `L1-SCALING`). No geometric prefactor converts `+ln L` into `ln L / L²`. These are
different objects. **[NUMERIC/STANDARD — NULL].**

**(iii) Phase — the substrate is not near marginality where the screening lives.** The screening log
appears only AT `πK=2`. The bulk operating stiffness is `K_eff≈2.086` → `πK_eff=6.55≫2`: **deep in the
confined/QLRO phase.** There the integrand exponent `2(2−πK)=−9.1` (equivalently the pair-density
integrand `r^{3−2πK}=r^{−10.1}`) makes `∫y²dl` converge instantly — **the bulk `4π³y²` screening is
`≈0`.** (The `2/π` marginality is a CORE-sector condition, `CLR_SCHA_RENORMALIZATION_2026-07-05.md:262-268`
§3.4-(1); the bulk mean `2.086` is nowhere near it.) So even the RIGHT-object thermal screening does not
produce an `O(1)` amplitude here. **[STANDARD/NUMERIC — NULL].**

> **§2 verdict.** `C_PARA` is NOT `4π³y₀²·(geometry)`: `6.2×10⁴×` off, opposite `L`-scaling, and the
> screening vanishes at the operating point. The `4π³y²` is the thermal-gas coefficient; `x_para` is a
> single explicit pair. **Same log, wrong object.**

---

## 3. THE CORRECT OBJECT — the single-imprinted-pair polarizability (the positive result)

### 3.1 The exact harmonic-order estimator (DERIVED from the rig's own definition)

The rig measures (`scha_check.py:257`, `measure_helicity_aa`)
```
   param_aa = Var(I) / (n_x · D_eval) ,   I = Σ_{x-bonds} K*_ij sin(Δθ_ij) ,
```
i.e. the paramagnetic term `β·Var(I)/n_x` of the helicity modulus (the `D_eval` cancels `Var(I)∝D_eval`,
so `param_aa` is a temperature-independent stiffness object — `x_para(D=0)=0` is only the zero-sample
limit, not a `D`-scaling). Linearising the frozen state `θ=θ*+ψ` (spin wave `ψ` on the frozen vortex):
```
   δI = Σ_{x-bonds} w_ij (ψ_i − ψ_j) = bᵀψ ,   w_ij = K*_ij cos(Δθ*_ij) ,   b_i = (∂_x w)_i ,
   ⟨ψψᵀ⟩ = D · L_w⁺  (Gibbs, weighted graph Laplacian L_w, weights w_ij) ,
   ⟹  param_aa = Var(δI)/(n_x D) = bᵀ L_w⁺ b / n_x ,   x_para = param_aa/K_eff_all .
```
**[DERIVED].** `b = ∂_x w` is the x-divergence of the diamagnetic bond-weight field — localised where the
vortex profile bends `w` away from 1 (i.e. at/near the cores). `L_w⁺` is the frozen spin-wave Green
function. This is the single-pair polarizability, exact at harmonic order — **no fugacity, no `y²`** (the
pair is imprinted, present with probability 1).

### 3.2 NUMERIC — the estimator reproduces the measured `x_para` with NO free parameter

Building the REAL CLR-frozen state (`l1_direct_check.build_frozen_vortex`: imprint `θ*`, relax
`K*_ij=(r/2)cos(Δθ*)R₀(K*)` with dead cores) and evaluating `bᵀL_w⁺b/(n_x K_eff)` by a sparse CG solve of
the weighted Laplacian:

| L | `x_para` **harmonic** (this estimator, no fit) | `x_para` **measured** (Langevin) | harm/meas | `C_harm` | `C_meas` |
|---|---|---|---|---|---|
| 12 | 0.06634 | 0.05808 | 1.14 | 5.33 | 4.67 |
| 16 | 0.04218 | 0.04167 | 1.01 | 5.19 | 5.13 |
| 24 | 0.02110 | 0.02237 | 0.94 | 4.89 | 5.19 |
| 32 | 0.01253 | 0.01308 | 0.96 | 4.63 | 4.83 |
| 48 | 0.00584 | 0.00614 | 0.95 | 4.23 | 4.45 |
| 64 | 0.00335 | 0.00366 | 0.92 | 3.96 | 4.33 |

**The harmonic single-pair estimator matches the full Langevin measurement to `~5–14%` across the entire
ladder, with NO adjustable parameter.** (`C_harm := x_para·L²/ln(L/2)`.) So `x_para` IS the single-pair
paramagnetic polarizability of the CLR-frozen state — the mechanism is DERIVED and NUMERIC-confirmed.
The residual `~5–14%` is the anharmonic (finite-`D`, core-translational) part the harmonic estimator
drops; it does not change the object. **[DERIVED + NUMERIC].**

### 3.3 Where the `ln(L/2)` comes from — the CLR core dressing, not the smooth far field

A control that keeps `b=∂_x cos(Δθ*)` from the actual pair but uses a UNIFORM (undressed) Laplacian gives
`x_para = 5.3/L²` — a **pure `1/L²`, NO log** (`C` drifts `2.32→1.27 = 5.3/ln(L/2)` over `L=16→128`). The
confirmed `ln(L/2)` enhancement appears ONLY when the **weighted** `L_w` with the dead-core `K*→0` bonds
is used (§3.2). So the vortex-pair log in `x_para` is carried by the **CLR-frozen core structure** — the
dead cores enhance the near-core Green function — exactly the "vortex-pair log over `L²` bonds" the
lemma named (`L1_LEMMA_2026-07-05.md §4.2`), and manifestly a **lattice/dressing** object, not the
continuum `4π³y²`. **[NUMERIC].**

---

## 4. THE ANATOMY OF `C_PARA` — why it is O(1) lattice-structure, not `4π³y²`

`C_PARA = lim_L bᵀL_w⁺b · L² / (n_x · K_eff · ln(L/2))`. Three facts fix its character:

- **It is `y⁰`, not `y²`.** The pair is imprinted; there is no core-energy Boltzmann suppression. So the
  `4π³y²` fugacity structure is absent by construction. **[DERIVED].**
- **Its scale is set by the dead-core dressing.** The smooth far-field profile alone gives the convergent
  `5.3/L²` (§3.3, no log). The measured amplitude (`C_harm~4.6`, `+log`) is generated by the near-zero
  weight bonds at the cores. `C_PARA` therefore depends on the CLR fixed-point core profile
  (`r*=5.905`, `R₀(K*)`, `SURVIVE_THRESH`) — it is not universal. **[NUMERIC].**
- **Its numeric neighbours are coincidences, not derivations.** Basket vs `4.6553` (measured precision
  `±~0.1`): `3π/2=4.712` (`+1.2%`), `π+3/2=4.642` (`−0.29%`), `π²/2=4.935` (`+6.0%`), `2π=6.283`
  (`+35%`). None is a *derivation* — `π+3/2` has no mechanism behind it and sits inside the ladder
  spread by accident. The ratio to the diamagnetic-deficit amplitude `C_PARA/A_xvortex ≈ 4.66/2.135 =
  2.18` is likewise not a clean constant. **[NUMERIC — NULL on closed form].**

So `C_PARA` is an **anchored finite-size amplitude**: mechanism DERIVED (single-pair harmonic
polarizability), value a lattice-core-structure `O(1)` number reproduced from the frozen fields, with no
first-principles closed form and no `4π³y²` content.

---

## 5. IMPORT-LAUNDERING AUDIT — what this note derived, carried, ruled out

| step | status | note |
|---|---|---|
| KT recursion `d(1/K)/dl=4π³y²`, `dy/dl=(2−πK)y`, `K_c=2/π` | STANDARD, VERIFIED | web-verified against RG literature (cited) |
| `C_PARA = 4π³y₀²·(geometry)`, `y₀=R₀(2/π)⁶` | **NULL** | `6.2×10⁴×` off; opposite `L`-scaling; screening≈0 at `πK=6.55` |
| `x_para` = single-imprinted-pair paramagnetic polarizability | **DERIVED + NUMERIC** | harmonic `bᵀL_w⁺b/(n_x K_eff)` reproduces measured to `~5–14%`, no fit |
| the `ln(L/2)` in `x_para` | DERIVED (lattice) | carried by the CLR dead-core dressing (§3.3), not `4π³y²` |
| `C_PARA` closed form | **EMPIRICAL-ANCHORED (unchanged)** | no clean in-tree combination lands (§4) |
| `2/π` value / marginality import | **IMPORTED (unchanged)** | NK universal jump not re-derived; honestly carried |

**No coefficient was laundered into `C_PARA`.** The `4π³` route was tested honestly and returned a
decisive NULL; the alternative (single-pair polarizability) was DERIVED and numerically validated, and its
amplitude is reported as anchored, not as a fitted `4π³` in disguise.

---

## 6. THE HONEST RESIDUAL — what a first-principles `C_PARA` would need

`C_PARA` is now located as `lim_L bᵀL_w⁺b·L²/(n_x K_eff ln(L/2))` on the CLR-frozen pair. A closed-form
derivation would require, in order:

1. **The continuum single-pair polarizability integral with the CORRECT core weight.** Evaluate
   `∫d²r (∂_x w)(r) G(r,r') (∂_x w)(r')` for `w(r)=K cos(Δθ*)` with the CLR core profile (not the bare
   `cos`), extracting the `ln(L/2)` coefficient analytically. The smooth part gives the convergent
   `5.3/L²` (§3.3, computable); the log coefficient needs the dead-core boundary-layer contribution.
2. **The core cutoff from the CLR fixed point.** The dead-core radius (where `K*→0` under
   `SURVIVE_THRESH`) sets the inner limit of the annulus sum and hence the amplitude. This ties `C_PARA`
   to `r*=5.905` and `R₀(K*)` — in-tree, but through the core structure, not a universal constant.
3. **The v/av + periodic-image geometry at `d=L/2`.** `VAV_FRAC=0.25` fixes the pair at half-box; the
   image sum modifies the `ln(L/2)` prefactor at the same order.

None of these is a bare import; all are in-tree lattice/CLR objects. But the result is a **lattice-cutoff
amplitude**, expected to be an `O(1)` number with no simple `π`-closed form — like the diamagnetic-deficit
amplitude `A_xvortex≈2.1` (`L1_LEMMA_2026-07-05.md §3.3`), which is likewise DERIVED-form /
EMPIRICAL-coefficient. **The most this closes to is DERIVED-form with an amplitude computed from the
frozen fields — which §3.2 already achieves numerically to `~5–14%`.** It does not close to a
`4π³y²`-style universal coefficient, because the object is not the thermal-gas screening.

---

## 7. STATUS LEDGER + VERDICT

| item | tier | anchor |
|---|---|---|
| `x_para(L)` FORM `C·ln(L/2)/L²` | DERIVED-form + CONFIRMED-scaling | `L1_LEMMA §4.2`; `L1_STIFFNESS_SCALING` verdict `L1-SCALING-CONFIRMED` |
| `x_para` = single-pair paramagnetic polarizability | **DERIVED + NUMERIC** (this note §3) | `bᵀL_w⁺b/(n_x K_eff)` reproduces measured to `~5–14%` |
| `C_PARA = 4π³y₀²·(geometry)` | **NULL** (this note §2) | `6.2×10⁴×` off; opposite `L`-scaling; screening≈0 |
| `C_PARA` closed form (any clean in-tree) | **NULL** (this note §4) | no combination at measured precision |
| `C_PARA` value | **EMPIRICAL-ANCHORED (unchanged)** | lattice-core-structure amplitude |
| KT recursion `4π³`, `K_c=2/π` | STANDARD, VERIFIED | Kosterlitz 1974; RG review (web-cited) |
| `2/π` value / marginality import | **IMPORTED (unchanged)** | NK jump carried, not re-derived |
| canon status of `E1(L1)`, `2/π` | **unchanged** | `CANON_LOCK_2026-07-05.md:66`; `paper.tex:49` |

**One-line verdict.** `C_PARA=4.6553` does **NOT** derive from the KT `4π³y²` vortex-pair screening: that
is the coefficient of the **thermal-gas** stiffness renormalization (`∝y²`, `∝+ln(L/a)`, active only at
marginality), whereas `x_para` is the `y⁰` polarizability of **one imprinted** pair (`∝ln(L/2)/L²`) — the
numbers miss by `6.2×10⁴`, scale oppositely in `L`, and the screening vanishes at the operating stiffness.
The positive result: `x_para` IS the single-pair paramagnetic current-fluctuation quadratic form
`bᵀL_w⁺b/(n_x·K_eff)`, which **reproduces the measured `x_para(L)` to `~5–14%` across the ladder with no
free parameter** — so the *mechanism* is DERIVED, but `C_PARA` remains an **EMPIRICAL-ANCHORED
finite-size amplitude** set by the CLR-dressed core structure, with no `4π³y²` content and no clean
closed form. **The `4π³y²` link (`CLR_SCHA §4.2 item 3`) is closed as a NULL — the WRONG object — and
`C_PARA`'s honest ceiling is DERIVED-form with a frozen-field-computed amplitude, NOT
DERIVED-with-universal-coefficient.** `2/π` stays IMPORTED; nothing here touches that.

---

*Sources (file:line, verified on disk / web 2026-07-07):*
`foundation/experiments/ep_kuramoto/l1_lemma_check.py:110-111` (`C_PARA=4.6553`, KT-`y²` frontier named),
`:147-150` (`x_para_pred=C·ln(L/2)/L²`), `:186` (L=32 anchor `param_aa/K_CLR=0.0263/2.0865=0.01261`) ·
`scha_check.py:257` (`param_aa=Var(I)/(n_x·D_eval)`), `:212-218` (per-arm helicity, `vortex_ΔP`) ·
`l1_direct_check.py:110` (`VAV_FRAC=0.25`, pair `d=L/2`), `:200-215` (imprint `θ*`), `:218-266`
(`build_frozen_vortex`: `K*=(r/2)cos R₀`, dead cores), `l1_direct_check_results.json:R0_2overpi=0.303202` ·
`l1_stiffness_scaling_results.json` (CONFIRMED verdict: `L1-SCALING-CONFIRMED`, `p_fit=−1.79`,
`s_B=−0.073`, `B_spread=0.18`, best-fit `C=4.764`; measured `x_para(L)` ground truth) ·
`foundation/docs/L1_STIFFNESS_SCALING_PREREG_2026-07-07.md` (the confirmed FORM; `C_PARA` residual named) ·
`foundation/docs/L1_LEMMA_2026-07-05.md §3.2,§3.3,§4.2` (the `ln(L/2)/L²` family; `A_xvortex≈2.1`;
`x_para` anchor) · `foundation/docs/CLR_SCHA_RENORMALIZATION_2026-07-05.md:314` (item 3, the `4π³y²`
frontier this note closes as NULL), `:262-268` (2/π is CORE-sector, bulk mean `2.086` far from it) ·
`foundation/docs/TWO_OVER_PI_DERIVATION_2026-07-06.md` (+2026-07-07 correction: `2/π` value closed as
balance-KERNEL / codim-2 / DERIVED-π, INDEPENDENT of z=4) ·
`foundation/docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md:44-53` ([H-STIFF] located; universality guard) ·
`foundation/Foundation/Rung0_Substrate/VortexMarginality.lean:54,69` (`vortexFreeEnergy`,
`vortex_marginality` uniqueness `F=0⟺K=2/π`, KERNEL) · `certs/clr_repulsion/repel_cert.py`
(`R₀(2/π)=0.30320`) · `papers/publication/coherence_lattice_alpha/paper.tex:49` (2/π IMPORTED caveat).
BKT literature (web-verified): Kosterlitz, J. Phys. C 7, 1046 (1974) — recursion `dy/dl=(2−πK)y`,
`d(1/K)/dl=4π³y²`; RG review [arXiv:cond-mat/9711040](https://arxiv.org/abs/cond-mat/9711040); FRG
re-derivation [arXiv:1707.01098, PRE 96, 042107 (2017)](https://arxiv.org/abs/1707.01098) (states
`dρ_s⁻¹/dl=4π³y²+O(y⁴)`, `dy/dl=[2−πρ_s]y+O(y³)`). IMPORTS carried: `2/π` (NK universal jump); `r*=5.905`.
NO lake, NO Lean node touched. This document changes no CANON tier.*
