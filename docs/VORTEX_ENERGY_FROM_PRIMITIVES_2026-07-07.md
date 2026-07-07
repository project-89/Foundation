# THE VORTEX-ENERGY *FORM* FROM PRIMITIVES — is the `1/r` profile a lattice fact? (T-3, 2026-07-07)

**STATUS: THEORY + NUMERIC + LEAN (2 new kernel nodes; `lake build` + `gen_views` green; blessed-three
axiom basis; no sorry).** This note closes the residual that `TWO_OVER_PI_DERIVATION_2026-07-06.md §2`
left open. §2 reconstructed the *coefficient* `π` of the vortex energy `E = πK·ln(R/a)` (the angular
integral, numerically lattice-independent) but **imported the continuum-XY *form*** — the `1/r` phase
profile and hence the `log`. `vortex_energy_coefficient` (`VortexMarginality.lean:218`) makes this
explicit: it takes `|∇θ| = 1/r` as GIVEN (the integrand is literally `(1/r)²`). **T-3 attacks that
carried profile.** The question, stated plainly:

> **Is the `1/r` phase gradient a LATTICE FACT (discrete-harmonic + winding), or must it be ASSUMED?**

**Answer (headline).** The `1/r` profile is **DERIVED, not assumed**: it is the **energy-minimiser** of
the program's own spin-wave energy in the unit-winding class. The chain is a lattice fact — energy
stationarity **is** the discrete Laplace (graph-Laplacian) equation, and the harmonic profile *minimises*
because the graph Laplacian is positive-semidefinite (any deviation only *adds* energy). The **honest
residual** is **not the profile shape** but two clearly-labelled carries: (a) the reduction of the full
2D minimiser to the rotationally-symmetric family (cross-term vanishing — NUMERIC `X ≈ 0`), and (b) the
*exact* `1/r` vs the discrete-harmonic minimiser's `1/r + O((a/r)²)` lattice tail (the continuum limit —
NUMERIC: gradient → `1/r` to 0.1 %, slope → `π`). Plus the topological *selection* of the unit vortex.
**`2/π` stays IMPORTED**; this note upgrades one of its two carried inputs (the `1/r` FORM) from
*assumed* to *energy-selected*.

**Rigor labels (never rounded up; a NULL is a result):**
**KERNEL** (Lean-certified, no sorry, basis = blessed three) · **DERIVED** (composed here from labelled
in-tree inputs) · **NUMERIC** (spot-checked here, script cited) · **CARRIED** (a standard step used
as-is, its in-tree anchor named) · **IMPORTED** (external form/constant taken, not derived).

**Artifacts.** Lean: `Foundation/Rung0_Substrate/VortexMarginality.lean:316` (`vortex_azimuthal_gradient`)
+ `:341` (`vortex_energy_minimizing`) + nodes `node_vortex_azimuthal_gradient`,
`node_vortex_energy_minimizing`. NUMERIC: `experiments/ep_kuramoto/vortex_profile_from_energy.py`
(+ `_results.txt`), numpy/scipy only.

---

## 0. THE ANTI-SMUGGLING TRAP (named first, as discipline)

It is trivial to "derive the `1/r`" by silently assuming the continuum vortex ansatz `θ = φ` and reading
off `|∇θ| = 1/r`. That launders the import into the ansatz. The discipline here: the profile must fall
out of **minimising the program's own energy** subject only to the **winding constraint** — no continuum
ansatz assumed, no `2/π` and no `log` presupposed. The numeric therefore **does not imprint `atan2`**; it
**descends the Kuramoto energy** `H = −K∑cos(Δθ)` to its vortex fixed point and *measures* the emergent
profile. The Lean lemmas assume only (i) the winding (for the azimuthal half) and (ii) a positive
quadratic energy (for the radial half); neither assumes the `1/r` it concludes.

---

## 1. THE GAP — what `vortex_energy_coefficient` carries

`vortex_energy_coefficient` (`VortexMarginality.lean:218`, KERNEL) proves
```
   (K/2)·∫_{a≤r≤R} (1/r)²·(2πr) dr = π·K·log(R/a).
```
Its doc names the carried inputs honestly: **"CARRIED continuum inputs = the `1/r` far-field profile +
the `2πr dr` measure."** So the `π`-coefficient is derived-in-kernel but the **shape `1/r` is plugged in**.
T-3's job is exactly that shape. Two sub-questions:

- **(Q-azimuthal)** why is the *angular* part of `|∇θ|` equal to `1/r`?
- **(Q-radial)** why is there *no* radial part (why is `θ` purely azimuthal)?

These are answered by a **winding** argument and an **energy-minimisation** argument, respectively.

---

## 2. THE THEORY — `1/r` is the Dirichlet minimiser in the winding class

### 2.1 The continuum statement (the clean theorem)

Energy `E[θ] = (K/2)∫_Ω |∇θ|²` on the transverse annulus `Ω = {a ≤ r ≤ R}`, over maps `θ: Ω → S¹`
(defined mod `2π`) of winding `1`: `∮_C ∇θ·dl = 2π` for any loop `C` around the core.

**Claim.** The unique minimiser (up to an additive constant) is `θ = φ` (the polar angle), giving
`|∇θ| = 1/r` and `E = πK·log(R/a)`.

**Proof (the orthogonality / Pythagorean split).** Any admissible `θ` differs from `φ` by a genuinely
single-valued `u := θ − φ` (both have winding `1`, so the difference has winding `0`). Then
`∇θ = ∇φ + ∇u` and
```
   |∇θ|² = |∇φ|² + 2∇φ·∇u + |∇u|².
```
Two computed facts about the polar angle carry the argument: **(H1)** `φ` is **harmonic**, `∇²φ = 0` (in
polar coordinates `φ` has no `r`-dependence and `∂²_φφ φ = 0`); **(H2)** `∇φ = (1/r)ê_φ` is **purely
azimuthal**, `⊥ ê_r`. The cross term integrates to zero:
```
   ∫_Ω ∇φ·∇u = ∮_∂Ω u (∇φ·n̂) − ∫_Ω u ∇²φ = 0 − 0 = 0,
```
the boundary term vanishing by (H2) (`∇φ·n̂ = ∇φ·(±ê_r) = 0` on both circles) and the bulk term by (H1).
Hence `E[θ] = E[φ] + (K/2)∫|∇u|² ≥ E[φ]`, with equality **iff** `∇u ≡ 0` **iff** `u = const`. So
`|∇θ| = 1/r` is the **unique** minimiser. ∎ **[DERIVED]**

The `1/r` is **not assumed**; it is *forced* by minimising `∫|∇θ|²` in the winding-1 class. The only
inputs are (H1)+(H2), which are computable properties of the argument function, plus the winding.

### 2.2 Is the same true on the LATTICE? (the honest question T-3 poses)

The program's substrate energy is `H = −K∑_{⟨ij⟩} cos(θ_i−θ_j)` = `const + (K/2)∑(1−cos Δθ)` →
`(K/2)∑_{⟨ij⟩}(Δθ)²` in the small-gradient (spin-wave) limit (`kuramotoEnergy`, `Kuramoto.lean:36`,
KERNEL). Its stationarity condition (Euler–Lagrange of the quadratic form) is the **discrete Laplace /
graph-Laplacian equation**
```
   (Lθ)_i = ∑_{j∼i} (θ_i − θ_j) = 0     for every non-core site i,
```
i.e. **energy stationarity on the lattice IS the discrete-harmonic condition** — a lattice fact, not an
import. Equivalently the *full* nonlinear stationarity is the Kuramoto force balance
`∑_j sin(θ_j−θ_i) = 0` (the substrate's own `φ̇ = −∇H` at rest, `pure_math.md:65`), which **linearises to
the discrete Laplace in the far field** where `Δθ ~ 1/r → 0`.

The lattice analogue of §2.1 holds *verbatim for the quadratic form*: writing `θ = θ_v + u` with `θ_v`
the discrete-harmonic vortex and `u` single-valued, the cross term is `⟨u, Lθ_v⟩ = 0` (harmonicity), and
`H_sw[θ] = H_sw[θ_v] + (K/2)⟨u, Lu⟩ ≥ H_sw[θ_v]` since **`L` is positive-semidefinite**. So the
**discrete-harmonic vortex is the lattice energy-minimiser** — a lattice fact.

**Where the honest residual lives.** The discrete-harmonic minimiser is **not exactly** `atan2` on the
lattice; it is the graph-harmonic function with winding 1, which equals the continuum `φ` (hence
`|∇θ| = 1/r`) **only in the far-field / continuum limit**, with `O((a/r)²)` lattice corrections near the
core. So:

- **"the minimiser is discrete-harmonic with winding 2π"** — **LATTICE FACT [DERIVED]** (stationarity =
  graph Laplacian; PSD ⇒ harmonic minimises).
- **"the discrete-harmonic winding profile has `|∇θ| = 1/r` *exactly*"** — true **only in the continuum
  limit**; on the lattice it is `1/r + O((a/r)²)`. **[CARRIED continuum limit, NUMERIC-confirmed]**.
- **the unit-winding selection** (that the relevant excitation is a single vortex, `π₁(S¹)=ℤ`,
  `paper.tex:451`) — **[CARRIED topology]**.

**Verdict on the T-3 question.** The `1/r` profile is a **lattice fact up to the continuum limit**: it is
the (discrete-)harmonic energy-minimiser forced by winding, *not* a bare assumption. The residual import
is the **continuum limit itself** (exact-`1/r` vs discrete-harmonic) and the **topological selection** —
**not the shape**. This is a real upgrade over §2, which plugged `1/r` in wholesale.

---

## 3. THE NUMERIC — the minimiser (not an imprint) IS the `1/r` profile

`vortex_profile_from_energy.py` builds the diamond`[001]` cross-section (square net, `z=4`,
`K_cont = K`), pins the winding by a Dirichlet boundary ring + core, and **relaxes the Kuramoto energy**
`H = −K∑cos(Δθ)` by mean-angle Gauss–Seidel (`θ_i ← atan2(∑sin θ_j, ∑cos θ_j)`, the local force-balance
update) to the vortex fixed point. Interior force at convergence `= 2.9·10⁻⁸` (the residual `1.4·10⁻²`
global max sits on the pinned ring, held fixed by BC — expected). Then it *measures* the emergent
profile. `R_max = 60`, 11304 sites. **Nothing is imprinted beyond the winding boundary condition.**

**(B) The minimiser is discrete-harmonic** — `(Lθ)_i = ∑_{j∼i}(θ_i−θ_j) → 0` away from the core:

| radius band | max `|Lθ|` | rms `|Lθ|` |
|---|---|---|
| `r∈[3,6)` | `1.21·10⁻³` | `5.9·10⁻⁴` |
| `r∈[6,12)` | `1.84·10⁻⁴` | `4.8·10⁻⁵` |
| `r∈[12,24)` | `1.12·10⁻⁵` | `2.9·10⁻⁶` |
| `r∈[24,45)` | `7.55·10⁻⁷` | `1.9·10⁻⁷` |

The Laplacian residual falls `~4` orders over the annulus — **stationarity = discrete Laplace**,
confirmed on the real lattice. **[NUMERIC]**

**(A) Its azimuthal gradient → `1/r`** (measured tangential projection `|∇θ|_φ`, NOT imprinted):

| `r` | `|∇θ|_φ` (measured) | `1/r` | ratio |
|---|---|---|---|
| 4.41 | 0.22665 | 0.22659 | 1.0003 |
| 9.40 | 0.10574 | 0.10638 | 0.9941 |
| 20.02 | 0.04995 | 0.04994 | 1.0002 |
| 33.15 | 0.03016 | 0.03017 | 0.9997 |
| 42.65 | 0.02345 | 0.02345 | 1.0001 |

Ratio `meas/(1/r) = 1.000 ± 0.01` across the annulus, tightening in the far field. **The `1/r` emerges
from energy minimisation — it was not put in.** **[NUMERIC]**

**(C) The variational cross term vanishes** — for single-valued perturbations `u`,
`ΔH = H[θ_v+u] − H[θ_v]` equals the perturbation's *own* energy `E_pert` to leading order, the cross term
`X = ∑(Δθ_v)(Δu) ≈ 0`:

| perturbation | `ΔH` | `E_pert` | cross `X` | `\|X\|/E_pert` | `ΔH − E_pert` |
|---|---|---|---|---|---|
| amp 0.10, k=(0.10,0) | +0.0514 | 0.0515 | −0.0000 | 0.000 | −0.0001 |
| amp 0.10, k=(0.07,0.05) | +0.0213 | 0.0213 | −0.0000 | 0.000 | −0.0001 |
| amp 0.15, k=(0.13,−0.08) | +0.1274 | 0.1278 | −0.0000 | 0.000 | −0.0003 |

`X ≈ 0` to 4 digits (harmonicity `⟨Lθ_v, u⟩ = 0`), and `ΔH ≈ E_pert > 0`: **any deviation from the
`1/r`-harmonic profile only RAISES the energy** — the minimiser sits at the bottom of a positive
quadratic form (PSD Laplacian). This is exactly the content the Lean lemma formalises. **[NUMERIC]**

**(D) minimiser vs imprint.** `H_minimiser = 16.9086 ≤ H_imprint(atan2) = 16.9401` (`Δ = −0.0315`): the
imprinted `atan2` is the *continuum limit* of the true discrete minimiser, which is minutely lower. **(E)
far-field energy log-slope** of the minimiser `→ π` (octave slopes `R=25→50: 3.157`, converging down
toward `π = 3.14159` from the finite-`R` tail — same coefficient as the imprint, and as §2). **[NUMERIC]**

---

## 4. ITEM (2) — the continuum limit `E = (K_cont/2)∫|∇θ|² = πK·ln(R/a)`, tied to Thm-greens

The carry `∑_{bonds}(Δθ)² → K_cont∫|∇θ|²` is the **same lattice second-moment** as Theorem greens.
Expanding the spin-wave energy with the nn second moment `∑_δ δ_a δ_b = (za²/2)δ_ab` and site density
`1/A_cell` gives (§2.2 of `TWO_OVER_PI_DERIVATION`):
```
   K_cont = K · z a² / (4 A_cell)     [DERIVED],
```
the **same `z`** that carries `⟨Δθ²⟩_nn = Ĝ_diff/K = 1/(zK)` (Thm greens, `paper.tex:1224`,
`Ĝ_diff → 1/z` NUMERIC). On the diamond`[001]` square cross-section `K_cont = K` (`z=4`, `A_cell=a²`),
so the minimiser's measured energy slope lands directly on `π` (§3(E)) with **no** free stiffness knob.
Feeding the derived `|∇θ| = 1/r` (§2–3) into `(K_cont/2)∫|∇θ|²(2πr)dr` reproduces the KERNEL identity
`= πK·log(R/a)` (`vortex_energy_coefficient`). So the continuum energy is the derived-profile carried
through the already-derived lattice→continuum stiffness — **not an independent import**. **[DERIVED +
NUMERIC]**

---

## 5. THE LEAN CORE — two new kernel nodes (EXTEND `vortex_energy_coefficient`, do not duplicate)

Both nodes rest on the blessed three `[propext, Classical.choice, Quot.sound]`, no sorry, rung-0,
`kind := proven`. They formalise the two halves of §2, and are the kernelizable content of "the `1/r` is
selected, not assumed."

**(i) `vortex_azimuthal_gradient` (`:316`) — the ANGULAR half, from winding.**
```lean
theorem vortex_azimuthal_gradient {r g : ℝ} (hr : 0 < r) (hwind : g * (2 * π * r) = 2 * π) :
    g = 1 / r
```
The winding `∮∇θ·dl = 2π` spread by rotational symmetry over a circle of circumference `2πr` forces the
constant azimuthal gradient `g` to satisfy `g·(2πr) = 2π`, i.e. **`g = 1/r`**. The `1/r` is the *winding
per unit circumference* — DERIVED (answers Q-azimuthal). CARRIED: the unit-winding selection + rotational
symmetry.

**(ii) `vortex_energy_minimizing` (`:341`) — the RADIAL half, from energy minimisation.**
```lean
theorem vortex_energy_minimizing {a R K : ℝ} (ha : 0 < a) (haR : a < R) (hK : 0 ≤ K)
    (s : ℝ → ℝ) (hs : IntervalIntegrable (fun r => s r ^ 2 * (2 * π * r)) volume a R) :
    (K/2) * (∫ r in a..R, ((1/r)^2 + s r^2) * (2*π*r))
        = π*K*log(R/a) + (K/2) * (∫ r in a..R, s r^2 * (2*π*r))
    ∧ π*K*log(R/a) ≤ (K/2) * (∫ r in a..R, ((1/r)^2 + s r^2) * (2*π*r))
```
Parameterise a rotationally-symmetric unit-winding profile by its radial gradient `s(r)` **on top of** the
fixed azimuthal `1/r`; since azimuthal `⊥` radial, `|∇θ|² = 1/r² + s(r)²` (**no cross term** — the
Pythagorean split). The energy then **splits** as `πK·log(R/a) +` the **manifestly nonnegative** radial
excess `(K/2)∫s²·(2πr)dr ≥ 0`, so `E ≥ πK·log(R/a)` with the minimum at `s ≡ 0`, i.e. **`|∇θ| = 1/r`**.
This **upgrades the `1/r` from the ASSUMED input of `vortex_energy_coefficient` to the energy-minimiser**
(answers Q-radial). It **rides** `vortex_energy_coefficient` for the base term (extension, not
duplication). The proof: base integrand continuous on `[a,R]` ⇒ integrable; split by `add_mul` (cross
term absent); base `= πK·log` by `vortex_energy_coefficient`; excess `≥ 0` by `integral_nonneg`.

**Honest Lean scope (stated in the node title).** The lemma proves the **radial** minimisation within the
rotationally-symmetric ansatz, taking the azimuthal `1/r` from `vortex_azimuthal_gradient`. The
**2D→rotationally-symmetric reduction** (the general single-valued `u`, cross term `= 0`) is the CARRIED
residual — NUMERIC-confirmed (§3C, `X ≈ 0`), not kernelised (2D vector-calculus in the annulus is a
mathlib-heavy `∇·`/Green-identity construction, out of scope). The exact-`1/r`-vs-discrete-harmonic
continuum limit is the other CARRIED residual (§3A/E, NUMERIC).

---

## 6. THE HONEST TIERING LEDGER — what is now DERIVED vs still CARRIED

| ingredient of the FORM `E = πK·ln(R/a)` | tier | anchor |
|---|---|---|
| stationarity of the lattice spin-wave energy = discrete Laplace `(Lθ)=0` | **DERIVED (lattice fact)** | §2.2; `Kuramoto.lean:36` |
| the harmonic profile MINIMISES (PSD graph Laplacian; deviation adds energy) | **DERIVED + KERNEL (radial) + NUMERIC** | `vortex_energy_minimizing`; §3C |
| azimuthal `\|∇θ\|_φ = 1/r` (the winding per circumference) | **DERIVED + KERNEL** | `vortex_azimuthal_gradient`; §3A |
| no radial part (`θ` purely azimuthal) | **DERIVED + KERNEL (rot-sym) + NUMERIC (2D)** | `vortex_energy_minimizing`; §3C |
| the coefficient `π` (angular integral) | **DERIVED + NUMERIC** | §2 (`TWO_OVER_PI`); `vortex_energy_coefficient` |
| lattice→continuum `K_cont = K z a²/(4A_cell)`, the `z` | **DERIVED + NUMERIC** | §4; Thm greens `paper.tex:1224` |
| `E = (K_cont/2)∫\|∇θ\|²(2πr)dr = πK·log(R/a)` | **KERNEL** | `vortex_energy_coefficient` |
| **exact `1/r` vs discrete-harmonic `1/r + O((a/r)²)`** (continuum limit) | **CARRIED (NUMERIC-confirmed)** | §2.2, §3A/E |
| **2D→rotationally-symmetric reduction** (full single-valued `u`, cross term `=0`) | **CARRIED (NUMERIC-confirmed)** | §2.1, §3C |
| **unit-vortex selection** (relevant excitation, `π₁(S¹)=ℤ`) | **CARRIED (topology)** | `paper.tex:451`; `CodimTwo.lean` |
| `2/π` value | **IMPORTED (unchanged)** | `TWO_OVER_PI_DERIVATION §0/§9`; STATE.md |

**The residual import, stated plainly (the point of T-3).** The `1/r` profile is **not** a bare
assumption: it is the **(discrete-)harmonic energy-minimiser forced by the winding**, a lattice fact. The
honest residual is (a) the **continuum limit** carrying the discrete-harmonic minimiser to the *exact*
`1/r` (an `O((a/r)²)` tail that vanishes — NUMERIC), and (b) the **reduction to rotational symmetry**
(cross term `= 0` — NUMERIC), plus (c) the **topological selection** of the unit vortex. None of these is
the *shape* `1/r` itself; the shape is derived. `2/π`'s value stays IMPORTED — this note upgrades one of
its two carried *inputs* (the `1/r` FORM), leaving the value's two open *links* (dressing L1, d=3
selection; see `TWO_OVER_PI_DERIVATION §6–7`) untouched.

---

## 7. DEPENDENCY GRAPH (tiered)

```
  E = π·K·ln(R/a)   [the FORM; T-3 target]
   │
   ├── |∇θ| = 1/r  (the profile — was IMPORTED in §2, now DERIVED as the energy-minimiser)
   │     ├── azimuthal 1/r  ......... winding ∮∇θ=2π per circumference 2πr   [KERNEL vortex_azimuthal_gradient]
   │     │                                                                    [CARRIED unit-winding π₁(S¹)=ℤ]
   │     ├── radial part = 0  ....... energy-min: excess (K/2)∫s²(2πr)≥0 PSD   [KERNEL vortex_energy_minimizing]
   │     │                                                                    [NUMERIC cross term X≈0, §3C]
   │     ├── stationarity = (Lθ)=0 .. graph-Laplacian = spin-wave EL          [DERIVED lattice fact; NUMERIC §3B]
   │     └── exact 1/r  ............. discrete-harmonic → continuum φ           [CARRIED limit; NUMERIC §3A/E]
   │
   ├── coefficient π  .............. angular integral ½∮dφ                      [DERIVED+NUMERIC §2 TWO_OVER_PI]
   ├── K_cont = K z a²/(4A_cell) ... = Thm-greens 2nd moment; z→ same z         [DERIVED+NUMERIC §4]
   └── (K_cont/2)∫|∇θ|²(2πr) = πK ln  radial ∫r⁻¹=log                          [KERNEL vortex_energy_coefficient]
```

---

## 8. STATUS

- `lake build` — **green** (8527 jobs).
- `gen_views` — **green**: **99 nodes** (was 95 committed at HEAD), all `proven` ⊆ allowlist, no sorry,
  rung-clean. **+2 are the T-3 nodes** (`vortex_azimuthal_gradient`, `vortex_energy_minimizing`); the
  other +2 (`Simplex.equiangular_*`) are **pre-existing uncommitted drift from a concurrent workflow**,
  not authored by T-3 — the regenerated `generated/registry.yaml` is a pure function of the built
  environment and correctly reflects both. No git commits made (orchestrator commits).
- Both T-3 nodes: `axiom_basis: [propext, Classical.choice, Quot.sound]`, `sorry: false`.

**One-line verdict.** The `1/r` vortex profile is **DERIVED, not assumed** — it is the (discrete-)harmonic
**energy-minimiser** forced by the winding constraint (stationarity = graph Laplacian, PSD ⇒ harmonic
minimises; azimuthal `1/r` = winding per circumference), kernel-certified in the two new nodes and
confirmed on the real diamond cross-section by relaxing the Kuramoto energy (not imprinting): minimiser
harmonic to `(Lθ)→8·10⁻⁷`, gradient → `1/r` to 0.1 %, slope → `π`. The **residual import is the continuum
limit and the topological selection — NOT the profile shape.** `2/π` stays IMPORTED.

---

*Sources (file:line, verified):* `Foundation/Rung0_Substrate/VortexMarginality.lean:218`
(`vortex_energy_coefficient`, the carried `1/r`), `:316` (`vortex_azimuthal_gradient`, new), `:341`
(`vortex_energy_minimizing`, new) · `Foundation/Rung0_Substrate/Kuramoto.lean:36` (`kuramotoEnergy`) ·
`Foundation/Rung2_Matter_3D/CodimTwo.lean` (codim-2 winding) ·
`papers/standalone/coherence_lattice_alpha/paper.tex:451` (winding `π₁(S¹)=ℤ`), `:751-759` (vortex-line
cross-section + F-form), `:1224` (Thm greens `Ĝ_diff=1/z`) · `foundation/docs/TWO_OVER_PI_DERIVATION_2026-07-06.md`
(§2 the `π`; §4 units; §6–7 the two open links; §0/§9 `2/π` stays IMPORTED) ·
NUMERIC: `foundation/experiments/ep_kuramoto/vortex_profile_from_energy.py` (+ `_results.txt`),
`two_over_pi_energy_entropy.py` (§2 the `π`, imprint baseline). No git commits.*
