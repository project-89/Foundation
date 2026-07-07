# THE 2/π DERIVATION FROM PRIMITIVES — the honest dependency graph of `K_c = 2/π` (2026-07-06)

**STATUS: THEORY / DERIVATION (paper-level; python spot-checks; NO lake, NO Lean node touched).** This note
attacks the *irreducibility* of the program's one remaining import — `K_BKT = 2/π`, "the imported Kosterlitz
vortex-marginality value" (`papers/publication/coherence_lattice_alpha/paper.tex:49`). It does **not** relabel
canon: `2/π` stays IMPORTED in the registry until the two open links below (dressing L1, selection d=3) close.
What it *does* is decompose the import: it shows that the two **coefficients** `π` and `2` of the marginality
free energy — which `VortexMarginality.lean` and `paper.tex:753` take as GIVEN in the form `F=(πK−2)ln(R/a)` —
are each tied to an in-tree primitive (the Kuramoto energy; the codim-2 winding) or honestly carried, and that
the residual import reduces to a single geometric fact (d=3 / z=4) that is *already* the z=4 keystone's target.

**Rigor labels, per claim (never rounded up; a NULL is a result):**
**KERNEL** (Lean-certified, no sorry) · **DERIVED** (composed here from labelled in-tree inputs) ·
**STANDARD** (textbook 2D-XY / BKT, carried) · **NUMERIC** (spot-checked here, script cited) ·
**CARRIED** (a standard step used as-is, its in-tree reconstruction shown) · **IMPORTED** (external constant/
form taken, not derived) · **HYPOTHESIS** (named open link).

**Numeric backing:** `foundation/experiments/ep_kuramoto/two_over_pi_energy_entropy.py`
(output frozen in `two_over_pi_energy_entropy_results.txt`). numpy/scipy only.

---

## 0. HEADLINE — the decomposition, and what it buys

> **CLAIM.** `K_c = 2/π = d_⊥ / (angular integral) = 2 / (½·∮dφ)`. The vortex-marginality free energy is
> ```
>     F(R) = E − T·S = ( π·K_cont − 2 )·ln(R/a)       [program units, T = D absorbed: K ≡ β = K/D]
> ```
> with **`E = π·K_cont·ln(R/a)`** (THE π = the angular integral `∮dφ = 2π`, ×½) and
> **`S = 2·ln(R/a)`** (THE 2 = the transverse cross-section dimension `d_⊥` = the vortex codimension).
> `F = 0` has the UNIQUE root `K_cont = 2/π` (`VortexMarginality.lean:69` `vortex_marginality`, KERNEL).

**What each ingredient is tied to (the one-line dependency graph):**

| ingredient | value | tied to | tier |
|---|---|---|---|
| THE ENERGY `E = πK ln(R/a)` | the vortex energy | the program's own `kuramotoEnergy` `H=−ΣK cos(Δθ)` (`Kuramoto.lean:36`) | **DERIVED + NUMERIC** |
| THE π (its coefficient) | `π = ½·∮dφ = ½·2π` | the angular integral; NUMERIC: reduced log-slope → π on 3 lattices | **DERIVED + NUMERIC** |
| the lattice→continuum carry | `K_cont = K·z·a²/(4·A_cell)` | the SAME 2nd-moment / Green machinery as `⟨Δθ²⟩=1/(zK)` (`paper.tex:722`, Thm greens) | **DERIVED + NUMERIC** |
| THE ENTROPY `S = 2 ln(R/a)` | placement counting | site count on the cross-section; NUMERIC exponent → 2 | **DERIVED + NUMERIC** |
| THE 2 (its coefficient) | `2 = d_⊥ = codim` | codim-2 of the U(1) winding (`CodimTwo.lean`, KERNEL); `= d−1` in d=3 | **KERNEL (value) + CARRIED (role)** |
| THE UNITS | `K ≡ β = K/D`, `T→1` | LT-18 "noise IS inverse temperature" (`LT_1_20_REVIEW.md:7`) | **DERIVED (convention)** |
| THE BALANCE (uniqueness) | `F=0 ⟺ K=2/π` | `vortex_marginality` (`VortexMarginality.lean:69`) | **KERNEL** |
| THE DRESSING (which stiffness) | condition on the **renormalized** `K_R` | universal-jump role (`ALPHA_2PI_ROLE_AUDIT`); bare↔dressed = L1 | **HYPOTHESIS (L1 open)** |
| ~~THE SELECTION~~ | ~~`d=3 / z=4` (so `d_⊥ = 2`)~~ | ~~z=4 keystone~~ | **RETRACTED — see correction below** |

> **⚠ CORRECTION (2026-07-07, same-value/wrong-object catch #8 — surfaced by Michael).** The
> "SELECTION" row above conflated two *different* objects that both equal 2 in d=3:
> **(a) codim-2** = the transverse dimension of the U(1) winding = **2 in *every* d** (`CodimTwo.lean`:
> *"codimension 2 — independent of d"*; `finrank_ℝ ℂ = 2`), the KERNEL-proven object that carries the
> physics; and **(b) `d_⊥ = d−1`** = 2 *only* in d=3, a dimension-*dependent* reading. The discriminator
> is **d=2**: 2D XY has the universal jump 2/π, and there codim-2 = 2 (correct) while d−1 = 1 (wrong). So
> the load-bearing coefficient is **codim-2, dimension-INDEPENDENT** — 2/π does **NOT** reduce to d=3, and
> does **NOT** depend on z=4. The two are SIBLINGS (both children of the U(1)-coherent substrate), not
> parent/child; in α they enter as ORTHOGONAL inputs — `α = R₀(2/π)^z` with base `2/π` (coherence value)
> and exponent `z=4` (coordination). The `d±1` register at d=3 (floor `d+1`, codim `2`) is a *convergence
> of separate facts at our rung*, not a duality (the floor scales with d; codim does not).

**Net (corrected).** The *coefficients* `π` and `2` are no longer bare imports: `π` is the angular integral
(DERIVED, numerically universal), `2` is the codim-2 winding (KERNEL, dimension-independent). What remains
genuinely open is **not the value** `2/π` and **not d=3/z=4**, but **which object `2/π` is a condition on** —
the bare-vs-renormalized stiffness, **link L1 / [H-STIFF]**. That single open link, not the keystone, is
what 2/π waits on. 2/π and z=4 close on independent tracks.

---

## 1. THE SHAPE — what has to be derived, and the trap

The standard BKT single-vortex argument is: a free vortex costs energy `E=πK ln(R/a)`, gains entropy
`S=2 ln(R/a)` from placement freedom, and unbinds when `F=E−TS` changes sign; the crossover `F=0` is the
transition. `VortexMarginality.lean` formalizes the **consequences** of the form `F=(πK−2)ln(R/a)` (the three
regimes + uniqueness) but takes the **coefficients** `π` and `2` as given (`vortexFreeEnergy` at `:54`). The α
paper likewise writes `F(R)=(πK_eff−2)ln(R/a)` at `paper.tex:753` citing Kosterlitz/Nelson–Kosterlitz.

**THE IMPORT-LAUNDERING TRAP (named, and the discipline of this note).** It is trivial to "derive `2/π` from
primitives" by silently importing the continuum-XY vortex free-energy form — i.e. by *assuming* `E=πK ln` and
`S=2 ln` and then solving `πK=2`. That launders the import into the coefficients. So every step below either
(a) reconstructs the coefficient from an in-tree object and CHECKS it numerically, or (b) is flagged CARRIED
with its in-tree anchor named. The two coefficients are attacked separately in §2 (the π) and §3 (the 2).

---

## 2. THE ENERGY — deriving the `π` as the angular integral (not assuming it)

### 2.1 The continuum statement and where π comes from

The program's substrate energy is the frozen-amplitude Kuramoto/XY energy
`H(φ) = −Σ_{ij} K_ij cos(φ_i−φ_j)` — this is a KERNEL object, `kuramotoEnergy` (`Kuramoto.lean:36`; corpus
LT-02). Its small-gradient (spin-wave) limit is `H ≈ (K/2)Σ_bonds (Δθ)² → (K_cont/2)∫|∇θ|² d²r` (the continuum
stiffness `K_cont` is derived in §2.2). For a **unit vortex**, single-valuedness of `e^{iθ}` forces
`∮∇θ·dl = 2π` around any loop; the minimal (harmonic) solution is `θ=atan2(y,x)`, `|∇θ| = 1/r`, purely
azimuthal. Then

```
   E = (K_cont/2) ∫_a^R ∫_0^{2π} (1/r²)·r dr dφ = (K_cont/2)·(∮dφ)·(∫_a^R dr/r) = (K_cont/2)·(2π)·ln(R/a)
     = π·K_cont·ln(R/a).
```

**THE π IS THE ANGULAR INTEGRAL** `∮dφ = 2π`, halved by the `½` of the quadratic energy: `π = ½·2π`. It is a
property of the circle the phase lives on, not of any lattice number. **[DERIVED]** The single carried physics
step is that the relevant excitation is the *unit vortex* with `∮∇θ=2π` — this is the U(1) winding
`π₁(S¹)=ℤ` (`paper.tex:451`), the same topological input `CodimTwo.lean` uses in §3.

### 2.2 The lattice carry — quantified with the Green machinery (not hand-waved)

The continuum step `Σ_bonds(Δθ)² → K_cont∫|∇θ|²` is where a referee hunts for laundering: the discrete sum's
coefficient is **lattice-dependent**, and only the *reduced* coefficient is π. Expanding
`H=(K/2)·½·Σ_sites Σ_δ(δ·∇θ)²` (the `½` de-double-counts bonds) with the nn-vector second-moment
`Σ_δ δ_a δ_b = (za²/2)δ_ab` (2D isotropy) and site density `1/A_cell`:

> **`K_cont = K · z a² / (4 A_cell)`**   (leading continuum stiffness).  **[DERIVED]**

This `Σ_δ δ⊗δ` **is** the small-k expansion of the graph Laplacian — the *same* second-moment object as
Theorem greens (`paper.tex:1224`), whose nn Green-function difference gives `⟨Δθ²⟩_nn = Ĝ_diff/K = 1/(zK)`
(`paper.tex:722`). The `z` in `K_cont` and the `z` in `⟨Δθ²⟩=1/(zK)` are the SAME lattice coordination; both
are the lattice discretization of the one continuum angular integral. (§2.4 verifies `Ĝ_diff→1/z` numerically.)

**Check (predicted, before the run):** `K_cont/K = z a²/(4A_cell)` = **1** (square, `z=4`, `A_cell=a²`),
**1/√3 = 0.5774** (honeycomb, `z=3`), **√3 = 1.7321** (triangular, `z=6`).

### 2.3 NUMERIC spot-check A — the discrete vortex energy on the ACTUAL cross-section lattices

**Which lattice is "the diamond cross-section"?** A straight vortex line ∥ [001] has a z-independent phase, so
axial bonds carry zero energy and only the transverse projection counts. The four tetrahedral diamond bonds
`(±,±,±)/4` (even # of minus signs) project along [001] to the four in-plane vectors `(±¼,±¼)`: **a SQUARE
net, z=4** (verified in-code, results.txt §"DIAMOND BOND PROJECTION"). Along [111] the projection is the
**HONEYCOMB net, z=3**. Both are the actual diamond cross-section; triangular (z=6) is a control. The π must be
the same on all three.

Rig (`two_over_pi_energy_entropy.py`, `K=1`): imprint `θ*=atan2(y,x)` on a disk of radius `R_max=170`,
compute `E(R)=Σ_{bonds<R}[1−cos(wrap Δθ*)]` (wrapping kills the atan2 branch cut — the vortex is smooth mod
2π), fit the log-coefficient `dE/d ln R` over an outer window, and **reduce by the measured `K_cont`**. Result:

| cross-section | `K_cont/K` (measured) | RAW `dE/dlnR` | **REDUCED = (dE/dlnR)/K_cont** | vs π |
|---|---|---|---|---|
| **square (diamond[001], z=4)** | 1.00014 | 3.16067 | **3.16023** | +0.59% |
| **honeycomb (diamond[111], z=3)** | 0.57732 | 1.82399 | **3.15940** | +0.57% |
| triangular (control, z=6) | 1.73104 | 5.47355 | **3.16200** | +0.65% |

The RAW slopes span `1.82 … 5.47` (wildly lattice-dependent); the REDUCED coefficients agree with **each other
to within 0.08%** and sit `~0.6%` above π. Mutual agreement across three geometries is the signature of a
continuum angular integral — **the π is lattice-independent** — exactly what "the π is the angular integral,
not a lattice number" requires. **[NUMERIC]**

**Convergence in R/a.** The `~0.6%` residual is a finite-R discretization tail, not a floor. Far-field octave
slopes `[E(2R)−E(R)]/(K_cont·ln2)` march down toward π (square): `R=15→30: 3.220`, `R=30→60: 3.144` (**0.07%
from π**), consistent with an `O((a/R)²)` Euler–Maclaurin correction to the coefficient. All three lattices
converge from above toward π. **[NUMERIC]**

### 2.4 NUMERIC spot-check C — Theorem greens on the cross-section (the z is the same z)

Direct inversion of the periodic `L×L` square graph Laplacian (zero mode projected out) gives the nn
Green-function difference `Ĝ_diff = G(0,0)−G(0,nn)`: `0.24609 (L=8) → 0.24826 (L=12) → 0.24902 (L=16) →
0.24957 (L=24) → 1/z = 0.25` (finite-size convergence). This reproduces Thm greens (`paper.tex:1224`,
`Ĝ_diff=1/z`) on the diamond[001] cross-section and confirms that the `z=4` setting `K_cont` in §2.2 is the
same `z` carrying `⟨Δθ²⟩_nn=1/(zK)` — one lattice second-moment, two roles. **[NUMERIC, confirms KERNEL/paper]**

---

## 3. THE ENTROPY — deriving the `2` as the transverse cross-section dimension

### 3.1 Placement counting

A vortex core is a point in the transverse plane; it can sit at any of the `N ≈ ρ·π R²` lattice sites within
radius `R`, so its entropy (with `k_B=1`) is
```
   S = ln N(R) = ln[(R/a)^{d_⊥}] + const = d_⊥·ln(R/a) + const,   d_⊥ = 2   ⇒   S = 2 ln(R/a).
```
**THE 2 IS `d_⊥`, the spatial dimension of the transverse cross-section** — the placement count scales as
`(R/a)^{d_⊥}`. This coefficient carries **no** lattice-stiffness factor (unlike the energy): it is pure
dimension. **[DERIVED]**

### 3.2 NUMERIC spot-check B — site count on the ACTUAL cross-section lattices

Counting sites within `R` on the same three lattices and fitting `ln N = p·ln R + c`:

| cross-section | fit exponent `p` | site density `ρ` |
|---|---|---|
| square (diamond[001]) | **1.99769** | 1.008/a² |
| honeycomb (diamond[111]) | **2.00214** | 0.763/a² |
| triangular (control) | **2.00942** | 1.114/a² |

All three give `p → 2` (running `d lnN/dlnR` settles on 2.00 at large R). The density `ρ` is lattice-dependent
(and folds into the core cutoff `a`), but the **exponent is universally 2** = `d_⊥`. **[NUMERIC]**

### 3.3 The `2` is the codim-2 winding — KERNEL, and dimension-independent

Here the "which object?" discipline (STATE.md standing failure mode) pays out. The transverse plane is 2D not
by accident of d=3 but because the order parameter is **U(1)**: the winding is detected by the ℂ-valued
structure factor `f(k)=Σ_j e^{ik·δ_j}`, and `f=0` is **two** real conditions `{Re f=0, Im f=0}`, so a vortex
is **codim-2 for every d** — `CodimTwo.lean` (Rung 2), the rigorous core `dim ker(df)=d−2` from
`finrank_ℝ ℂ = 2`, **KERNEL**. The BKT placement plane is this 2D codimension space. Therefore:

- **`d_⊥ = codim = 2 = finrank_ℝ ℂ`** — the real dimension of the phase's target circle's tangent ℂ. KERNEL,
  and **independent of d**. The `2` is *not* a fragile d=3 import; it is the U(1) winding's codimension.
- In **d=3 (diamond)** the codim-2 defect is realized as a **line** (dim `d−2=1`, `CodimTwo.lean` d=3 case),
  whose transverse cross-section is exactly this 2-plane — so here `2 = d−1` coincides with `2 = codim`. This
  is the α paper's framing (`paper.tex:751`, "a vortex is a line defect… transverse cross-section"). **[CARRIED
  role; KERNEL value]**

---

## 4. THE UNITS — β = K/D makes `F=(πK−2)ln(R/a)` exact in program units

The BKT balance `F=E−TS` mixes an energy (`∝K`) and a `T·entropy` term. In the standard XY statement with
explicit temperature, `F = (πJ − 2k_BT)ln(R/a)` and the transition is `J/(k_BT) = 2/π`. **In program units the
temperature is the noise `D`** (LT-18 §2.4, "noise IS inverse temperature": the Gibbs weight is `e^{−H/D}`, so
`β = K/D`, `LT_1_20_REVIEW.md:7`, `ADIABATIC_SPEEDLIMIT_2026-07-04.md:84`; the finite-ensemble Gibbs machinery
is KERNEL, registry LT-18 nodes). Setting `k_B=1` and absorbing `T=D`, the coupling that enters the free energy
is the **dimensionless stiffness `K ≡ β = K/D`**, and

> `F = (π·β − 2)·ln(R/a)`   is EXACT with `T→1`;   `F=0 ⟺ β = 2/π`.   **[DERIVED convention]**

This is precisely why `VortexMarginality.lean:54` writes `vortexFreeEnergy K R a = (π*K − 2)*log(R/a)` with no
explicit `T` — the `K` there is the dimensionless `β=K/D`. **This derivation now SUPPLIES the coefficients that
that F-form takes as given:** the `π` from §2 (angular integral × continuum stiffness in β-units) and the `2`
from §3 (codim-2), with `T→1` the LT-18 convention.

---

## 5. THE BALANCE — uniqueness at `2/π` is already KERNEL

Given the F-form, the balance is `vortex_marginality` (`VortexMarginality.lean:69`, **KERNEL**, no sorry):
for `0<a<R`, `F>0 ⟺ K>2/π` (confined), `F<0 ⟺ K<2/π` (proliferating), `F=0 ⟺ K=2/π` (marginal, ∀R), and the
root is **unique** (`F=0 ↔ K=2/π`, since `log(R/a)≠0`). So once §2–§4 supply `π`, `2`, and the units, the
selection of `2/π` as the unique marginal stiffness is machine-checked. `d_⊥/(angular integral) = 2/π`. **[KERNEL]**

---

## 6. THE DRESSING — which stiffness `2/π` is a condition on (bare vs renormalized)

The referee's sharpest question: the `K` in `F=(πK−2)ln` is, in the source physics, the **renormalized**
(spin-wave- and pair-dressed) stiffness `K_R`; my §2 numeric computed the **bare** harmonic-vortex energy on
the imprinted profile. Are these the same object? The role-audit answers cleanly
(`ALPHA_2PI_ROLE_AUDIT_2026-07-05.md`): **`2/π` enters in the MARGINALITY / universal-jump role — a condition
on the renormalized stiffness `K_R`** (the Nelson–Kosterlitz universal jump `K_R→2/π`), NOT a bare-lattice
critical coupling (a frozen-J lattice's bare edge is `β_c≈1.12≠2/π`, measured, `EDGE_MEMORY_TEST_2026-07-05`).

**Where this derivation lives on that ladder — the same-object discipline applied to my own π:**

- The **π is dressing-INVARIANT.** It is the angular integral — pure geometry of the winding — and multiplies
  *whichever* stiffness the energy is expressed in. Renormalization rescales `K_cont → K_R` (it screens the
  stiffness); it does **not** touch the `∮dφ=2π`. So §2 supplies the `π` of the F-form at **both** the bare and
  the dressed tier. **[DERIVED — invariant under dressing]**
- The **2 is dressing-INVARIANT** — it is codim (§3.3), a topological count, untouched by stiffness
  renormalization. **[KERNEL — invariant]**
- Therefore this derivation fixes the **coefficients** `π, 2` unambiguously, and the marginality condition
  `π·K_R = 2` is a statement about the **DRESSED** stiffness `K_R` — the correct universal-jump tier. **What it
  does NOT do** is prove the CLR-frozen local coupling *equals* `K_R` at the operating point: that is **link
  L1** (`[H-STIFF]`, `paper.tex:773`), a HYPOTHESIS. The L1 lemma (`L1_LEMMA_2026-07-05.md`) supplies the
  quantitative bridge `K_R = K_eff·(1 − x_sw − x_vortex − x_para)` with the first two terms derived, the last
  anchored — but it stays HYPOTHESIS canon-side (`CANON_LOCK_2026-07-05.md`). **[HYPOTHESIS — L1 open]**

So `2/π` is a condition on `K_R` (dressed); this note contributes the `π` and `2` of that condition and confines
the entire open question to the single link L1 (bare↔dressed identification), which is *not about the value
`2/π`* but about *which coupling of the substrate realizes it*.

---

## 7. THE d=3 CONNECTION — the residual import reduces to the keystone's own target

`2/π = d_⊥ / (angular integral)`. The angular integral (π) is geometry (§2). The `d_⊥ = 2` is codim-2 (§3.3).
Two framings of the `2`, honestly distinguished:

1. **Paper framing (`paper.tex:751`):** the vortex is a **line** in d=3, cross-section dimension `d−1 = 2`. On
   this reading `2` is tied to **d=3**, so `2/π = (d−1)/π` and — *if the z=4 keystone derives d=3/z=4* — the
   `2` is no longer an independent import: it follows from the same dimensional fact that selects the lattice.
   **The two remaining imports (the lattice skeleton z=4/d=3, and the `2` of the cross-section) then reduce to
   ONE geometric fact.** [CARRIED, gated on the z=4 keystone — `KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md`]
2. **Codim framing (`CodimTwo.lean`, KERNEL):** the `2` is `finrank_ℝ ℂ`, the codimension of *any* U(1) vortex,
   **independent of d**. On this — stronger — reading the `2` is **not a d=3 import at all**; it is
   kernel-certified from the phase being circle-valued. The `d−1=2` coincidence in framing (1) is a *consequence*
   of realizing that codim-2 defect as a line in d=3.

**Honest joint claim.** The keystone's job is to derive **d=3 / z=4** (soft-selected → derived). *Conditional on
the keystone*, the α skeleton's `z=4` and the entropy's `2` are the **same** dimensional input (framing 1), so
`2/π`'s geometric content collapses to that one fact. Independently, framing (2) shows the `2` is already
kernel-grounded (codim-2) whether or not the keystone closes — so the *fragile* part of `2/π` is neither the
`π` nor the `2` but **(a)** the dressing identification L1 (§6) and **(b)** the d=3 selection itself. The value
`2/π` is not the frontier; the object it conditions and the substrate that realizes it are.

---

## 8. IMPORT-LAUNDERING AUDIT — what is derived here, what is carried, what is still imported

The trap (§1) was: assume `E=πK ln` and `S=2 ln` and "solve" `πK=2`. Ledger of how this note avoids it:

| step | not laundered because | residual honesty flag |
|---|---|---|
| `E = πK_cont ln(R/a)` | computed from the in-tree `kuramotoEnergy` `H=−ΣK cos(Δθ)`, NUMERIC on the real lattice; π emerges, not assumed | continuum limit CARRIED (small-gradient), but the coefficient is measured (§2.3) |
| the π = angular integral | shown lattice-INDEPENDENT (3 lattices agree 0.08%; → π in far field) — the hallmark of a continuum integral | `~0.6%` finite-R tail (→0, octave check) |
| `K_cont` lattice carry | derived from `Σ_δδ⊗δ` = the Thm-greens second moment; z verified (§2.4) | `K_cont` is LEADING-order; higher-k corrections don't touch the log coefficient |
| `S = 2 ln(R/a)` | site count NUMERIC exponent → 2; the `2` = codim-2 KERNEL (`CodimTwo.lean`) | none for the coefficient (pure dimension/topology) |
| units `T→1`, `β=K/D` | LT-18 program convention, not an XY import | LT-18 §7.3 LSI is CANON-sketch elsewhere; irrelevant to statics here |
| uniqueness `F=0⟺K=2/π` | `vortex_marginality` KERNEL | — |
| the *excitation* is a unit vortex whose marginality sets the transition | the KT single-vortex logic — CARRIED; but it is the SAME logic already in `VortexMarginality.lean` + `paper.tex:753-765` + the Edge-Law statics (`EDGE_LAW_PINNING`) | STANDARD BKT; the *dynamics half* (CLR presses to marginality) is the Edge Law statics + open T-PD (L2) |
| `2/π` conditions the **renormalized** `K_R` | role-audit; π,2 shown dressing-invariant | bare↔dressed = **L1 HYPOTHESIS** |
| `d_⊥=2` from **d=3** | paper framing; or codim-2 KERNEL (d-independent) | d=3 selection = **keystone HYPOTHESIS** |

**What is genuinely still imported/open after this note:**
1. **L1 (`[H-STIFF]`)** — that the CLR-frozen coupling *is* the renormalized stiffness at the operating point.
   HYPOTHESIS. (Not about the value `2/π`; about which object realizes it.)
2. **d=3 / z=4 selection** — the keystone. HYPOTHESIS. (Framing-1's route to grounding the `2`; framing-2 shows
   the `2` survives as codim-2 regardless.)
3. **The KT single-vortex marginality *logic*** — CARRIED (standard, and already twice-encoded in the program:
   `VortexMarginality.lean` and the Edge Law). Its *dynamics* half (that CLR equilibrium sits ON the marginality
   boundary) is the Edge-Law statics (KERNEL) + the open T-PD convergence (L2).

**No coefficient is imported.** The `π` and the `2` — the two numbers `VortexMarginality.lean` and `paper.tex`
previously took as given — are now each tied to an in-tree primitive and numerically confirmed.

---

## 9. THE DEPENDENCY GRAPH (tiered) and status ledger

```
  K_c = 2/π
   │
   ├── = d_⊥ / (angular integral)          [the whole claim: DERIVED shape, §0–§5]
   │
   ├── angular integral = π = ½·∮dφ = ½·2π
   │      ├── unit vortex ∮∇θ=2π  ......... U(1) winding π₁(S¹)=ℤ   [CARRIED topo; paper.tex:451]
   │      ├── E=(K/2)∫|∇θ|² ............... kuramotoEnergy H=−ΣKcos  [KERNEL object; Kuramoto.lean:36]
   │      ├── coefficient π ............... lattice-independent      [DERIVED+NUMERIC §2.3: 3 lattices→π]
   │      └── lattice carry K_cont=Kza²/4A . 2nd-moment=Thm greens   [DERIVED+NUMERIC §2.2/2.4: Ĝ_diff→1/z]
   │
   ├── d_⊥ = 2
   │      ├── placement count N~(R/a)² ..... site count exponent→2   [DERIVED+NUMERIC §3.2]
   │      └── = codim of U(1) vortex ...... finrank_ℝℂ=2 = d−2 ker  [KERNEL: CodimTwo.lean §3.3]
   │             └── (=d−1 in d=3) ........ vortex LINE cross-section [CARRIED; gated on z=4 keystone §7]
   │
   ├── units T→1, K≡β=K/D .................. LT-18 noise=temperature  [DERIVED convention §4]
   │
   ├── uniqueness F=0 ⟺ K=2/π ............. vortex_marginality       [KERNEL: VortexMarginality.lean:69]
   │
   └── OBJECT of the condition: renormalized K_R (not bare)
          ├── π,2 dressing-invariant ...... §6                       [DERIVED]
          └── K_frozen = K_R? ............. link L1 [H-STIFF]         [HYPOTHESIS: paper.tex:773; L1_LEMMA]
```

| item | tier | anchor |
|---|---|---|
| F-form `(πK−2)ln(R/a)` structure | DERIVED (this note supplies π,2) | §2–§4 |
| the π (angular integral) | DERIVED + NUMERIC (universal across 3 lattices) | §2.3, results.txt (A) |
| lattice→continuum `K_cont`, the z | DERIVED + NUMERIC (= Thm greens 2nd moment) | §2.2/2.4, results.txt (C) |
| the 2 (transverse dimension) | KERNEL value (codim-2) + NUMERIC (exponent→2) | `CodimTwo.lean`, §3.2 |
| units `β=K/D`, `T→1` | DERIVED convention | LT-18, §4 |
| uniqueness `F=0⟺K=2/π` | KERNEL | `VortexMarginality.lean:69` |
| `2/π` conditions the DRESSED `K_R` | correct role (role-audit); π,2 shown invariant | §6, `ALPHA_2PI_ROLE_AUDIT` |
| bare↔dressed identification (L1) | **HYPOTHESIS** | `paper.tex:773`, `L1_LEMMA_2026-07-05` |
| d=3 / z=4 selection | **HYPOTHESIS (keystone)** | `KEYSTONE_Z4_PREREG_DRAFT_2026-06-24` |
| canon status of `2/π` | **unchanged: IMPORTED** (until L1 + keystone close) | `paper.tex:49`, STATE.md |

**One-line verdict.** `2/π = 2/(½·2π) = d_⊥/(angular integral)`: the `π` is the angular integral (DERIVED from
the program's own Kuramoto energy, numerically lattice-independent → π), the `2` is the codim-2 of the U(1)
winding (KERNEL, `CodimTwo.lean`), the units are LT-18's `β=K/D`, and the uniqueness is `vortex_marginality`
(KERNEL). No coefficient is imported. The residual — *which* stiffness `2/π` conditions (dressed `K_R`, link L1)
and *why* d=3 (the keystone) — is not the value `2/π` but the object and the substrate, and it reduces to the
program's two already-named PRIMARY frontiers. `2/π`'s irreducibility, as a *value*, does not survive this
decomposition; its two open *links* do.

---

*Sources (file:line, load-bearing, all verified to exist):*
`foundation/Foundation/Rung0_Substrate/Kuramoto.lean:36` (`kuramotoEnergy`, KERNEL) ·
`foundation/Foundation/Rung0_Substrate/VortexMarginality.lean:54,69` (`vortexFreeEnergy` form, `vortex_marginality`
uniqueness, KERNEL) · `foundation/Foundation/Rung2_Matter_3D/CodimTwo.lean:1-30` (codim-2 = `finrank_ℝ ℂ`, KERNEL) ·
`papers/publication/coherence_lattice_alpha/paper.tex:49` (import caveat), `:451` (winding π₁(S¹)=ℤ), `:722` (⟨Δθ²⟩=1/(zK),
Thm greens variance), `:751-765` (vortex-line cross-section + F-form + regimes), `:773` (named [H-STIFF]), `:1224` (Thm
greens Ĝ_diff=1/z) · `foundation/docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md` (universal-jump role; `:62-64` universality guard) ·
`foundation/docs/L1_LEMMA_2026-07-05.md` (bare↔dressed bridge, HYPOTHESIS) ·
`foundation/docs/LT_1_20_REVIEW.md:7` + `foundation/docs/ADIABATIC_SPEEDLIMIT_2026-07-04.md:84` (β=K/D, noise=temperature) ·
`foundation/docs/KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md` (z=4/d=3 selection, open) · `foundation/STATE.md` (keystones;
same-value-wrong-object discipline) · `papers/publication/coherence_lattice_alpha/ALPHA_RIGOR_INVESTIGATION_HANDOFF.md:55`
(Coulomb-gas dielectric reproduces K_R→2/π). NUMERIC: `foundation/experiments/ep_kuramoto/two_over_pi_energy_entropy.py`
(+ `_results.txt`). IMPORTS carried: the KT single-vortex marginality logic (STANDARD); the leading continuum limit.
NO lake, NO Lean node touched.*
