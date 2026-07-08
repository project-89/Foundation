# THE McBRYAN–SPENCER BOUND IN LEAN — the finite-volume complex-translation upper bound (item-4, Link C's "no true LRO / at-most-power-law" half; 2026-07-07)

**STATUS: DERIVATION + LEAN FORMALIZATION (uses lake; new kernel nodes in
`Foundation/Rung0_Substrate/McBryanSpencer.lean`; NO sorry; blessed-three axiom basis).** This note
derives the McBryan–Spencer (MS) complex-translation upper bound on the finite-volume 2D-XY two-point
function, in an honestly-scoped form, and formalizes its kernelizable CORE. It is the tractable half of
item-4's *transition character*: the rigorous-mathematical-physics statement that the low-temperature
XY correlations **have NO true long-range order — at most power-law** (Link C's upper-bound half). It
does **not** claim the full BKT transition; it lands the MS upper bound (the "at-most-power-law" side),
states precisely what stays paper-level, and maps the model scope so the same-value/wrong-object trap is
avoided.

**Tier legend (never rounded up; a NULL is a result):**
**KERNEL** (Lean-certified, no sorry, blessed-three axioms `[propext, Classical.choice, Quot.sound]`) ·
**DERIVED** (composed here from labelled in-tree inputs) · **CARRIED** (a standard step used as-is, its
scope named) · **STANDARD** (textbook rigorous stat-mech) · **IMPORTED** (external result taken) ·
**FRONTIER / mathlib-gap** (named open, cannot be stated in current mathlib).

---

## 0. HEADLINE — what lands, capped at the evidence

> **The MS per-configuration core is KERNEL; the finite-volume two-point bound is KERNEL conditional on
> the contour-shift (Cauchy/analyticity) identity, which is supplied as a named hypothesis (STANDARD,
> in the same style as `edge_law_pinned`'s cert-supplied `hf'`).** The Green-profile choice and the
> discrete-Green log-asymptotics (which convert the bond-sum bound into the explicit power law with
> exponent `1/(2πK)`) stay **CARRIED / paper-level** — mathlib has no discrete lattice Green's-function
> machinery nor its log-asymptotics. So the kernel now owns the *mechanism* of MS (the analyticity of the
> complex-shifted Gibbs weight, the cosh domination, and the finite-dimensional integral assembly down to
> `exp(−(a₀−a_x) + K·Σ_bonds(cosh(a_i−a_j)−1))`); the *explicit exponent* is one carried Green-asymptotics
> step away.

**Model scope (the paramount trap, stated up front).** Everything here is for the **cosine XY model**
`H = −K·Σ_⟨i,j⟩ cos(θ_i − θ_j)` on a **finite** graph, with the a-priori (Lebesgue/Haar) product measure.
It is **NOT** the Villain model, **NOT** an integer-valued height function, **NOT** the Coulomb gas. MS is
the ONE classical BKT-adjacent theorem that is *natively about the cosine XY model* (that is exactly why
we can formalize it without a universality-transfer carry). The transfer to the CLR-dressed substrate
lattice is a SEPARATE carry (see §6) and is NOT claimed by these nodes.

---

## 1. THE MATHEMATICS (verified against the original)

**Citation (web-verified 2026-07-07, Wikipedia BKT page quotes it exactly; search-confirmed method):**
> O. McBryan, T. Spencer, *"On the decay of correlations in SO(n)-symmetric ferromagnets"*,
> **Commun. Math. Phys. 53 (3), 299–302 (1977).**

**Method (web-verified):** a Mermin–Wagner-type argument in which quadratic control of the error is
obtained by a **complex change of variables** `θ_j ↦ θ_j + i·a_j` applied to the integrals defining the
pair correlation; the bound is expressed via the **Dirichlet / lattice Green function** and partition-
function ratios, with **cosh terms in the exponent**, giving **power-law decay at low temperature**
(and the companion exponential decay at high temperature). *(Sources: Wikipedia "Berezinskii–Kosterlitz–
Thouless transition"; Friedli–Velenik, "Statistical Mechanics of Lattice Systems" §9; Peled–Spinka,
"Lectures on the Spin and Loop O(n) Models", arXiv:1708.00058; the McBryan–Spencer–Koma–Tasaki theorem,
arXiv:1612.02478.)*

### 1.1 The finite-volume setup

Finite vertex set `V`, finite bond set `E ⊆ V×V`. Configuration `θ : V → ℝ` (or `𝕋`). A-priori product
measure `dμ₀ = ∏_j dθ_j` (finite: on `𝕋^V`). Boltzmann weight (coupling `K = β > 0`):
```
        w(θ) = exp( K · Σ_{⟨i,j⟩∈E} cos(θ_i − θ_j) )  ≥ 0 ,      Z = ∫ w dμ₀ .
```
Two-point observable (source), `|s(θ)| = 1`:
```
        s(θ) = e^{ i(θ_0 − θ_x) } ,      ⟨s⟩ = Z^{-1} ∫ s·w dμ₀ .
```

### 1.2 The complex translation (the MS move)

Fix a **real** field `a : V → ℝ` (the shift profile). Substitute `θ_j → θ_j + i·a_j`. The a-priori measure
is translation-invariant, and the integrand is entire and `2π`-periodic in each `θ_j`, so by Cauchy's
theorem the contour shift leaves the integral unchanged:
```
        ∫ s·w dμ₀  =  ∫ s(θ+ia)·w(θ+ia) dμ₀ .                       (†) — the CONTOUR-SHIFT IDENTITY
```
The source picks up a **constant** factor (only the endpoints `0, x` matter):
```
        s(θ+ia) = e^{ i((θ_0+ia_0) − (θ_x+ia_x)) } = e^{ −(a_0 − a_x) } · s(θ) .
```
So with `bdry := a_0 − a_x`,
```
        ∫ s·w dμ₀  =  e^{ −bdry } · ∫ s(θ)·w(θ+ia) dμ₀ .            (†′)
```

### 1.3 The modulus of the shifted weight (analyticity → cosh)

Per bond, `cos(θ_i − θ_j + i(a_i − a_j))` has real part
```
        Re cos(u + i v) = cos u · cosh v .                          (identity A)
```
Since `w(θ+ia) = exp(K Σ cos(Δθ + iΔa))` and `|e^z| = e^{Re z}`,
```
        |w(θ+ia)| = exp( K · Σ_{⟨i,j⟩} cos(θ_i−θ_j)·cosh(a_i−a_j) ) .   (modulus identity)
```

### 1.4 Pulling the constant out (cos ≤ 1 → the cosh bond bound)

Because `cos u ≤ 1` and `cosh v − 1 ≥ 0` and `K ≥ 0`,
```
        K·cos u·cosh v  =  K·cos u + K·cos u·(cosh v − 1)
                        ≤  K·cos u + K·(cosh v − 1) .                (identity B — the BOND BOUND)
```
(The gap is `K·(1−cos u)(cosh v − 1) ≥ 0`.) Summed over bonds and exponentiated:
```
        |w(θ+ia)|  ≤  w(θ) · exp( K · Σ_{⟨i,j⟩} (cosh(a_i−a_j) − 1) ) .   (POINTWISE core)
```
The second factor is **θ-independent** — this is the whole point: it factors out of the integral.

### 1.5 Assembly → the MS two-point bound

With `C := exp(K Σ_bonds (cosh(a_i−a_j) − 1))` (a constant), and `|s| = 1`:
```
   | ∫ s·w dμ₀ |  =  e^{−bdry} · | ∫ s·w(·+ia) dμ₀ |          (by †′)
                 ≤  e^{−bdry} · ∫ |s|·|w(·+ia)| dμ₀           (|∫| ≤ ∫|·|)
                 ≤  e^{−bdry} · ∫ w · C dμ₀  =  e^{−bdry}·C·Z .   (pointwise core + normalize)
```
Divide by `Z`:
```
   ┌─────────────────────────────────────────────────────────────────────────────┐
   │  |⟨e^{i(θ_0−θ_x)}⟩|  ≤  exp( −(a_0−a_x) + K·Σ_{⟨i,j⟩} (cosh(a_i−a_j) − 1) )   │   (MS BOUND)
   └─────────────────────────────────────────────────────────────────────────────┘
```
valid for **every** real profile `a`. *(Sign note: the task statement writes the boundary term as
`+(a_0−a_x)`; the sign is a pure convention — `a` ranges over ALL real profiles, so `a ↦ −a` flips it. Our
form `−(a_0−a_x)` is the one for which the optimal Green profile makes the bound DECAY; it is the standard
form. The bound is minimized over `a`.)*

### 1.6 The Green-profile choice → the power law (the CARRIED half)

Optimize the exponent over `a`. In the small-gradient regime `cosh(t) − 1 = t²/2 + O(t⁴)`, the exponent
is dominated by the Dirichlet form `−(a_0−a_x) + (K/2)·Σ_bonds (a_i−a_j)²`, a quadratic in `a`. Its
minimizer solves the **discrete Poisson equation** `K·(−Δ)a = δ_0 − δ_x`, i.e.
```
        a_j = (1/K)·[ G(j,0) − G(j,x) ] ,      G = (−Δ)^{-1} the lattice Green function.
```
Back-substitution gives the minimal exponent `−(1/K)·[G(0,0) − G(0,x)]`, and the 2D discrete-Green
log-asymptotics `G(0,0) − G(0,x) = (1/2π)·ln|x| + O(1)` yield
```
        |⟨e^{i(θ_0−θ_x)}⟩|  ≤  C'·|x|^{ −1/(2πK) } ,      η = 1/(2πK) .    (POWER LAW)
```
(At `K = 2/π`: `η = 1/(2π·2/π) = 1/4` — the Nelson–Kosterlitz value. MS gives the UPPER bound `η ≥ 1/(2πK)`
in the sense of an at-most-power-law; the matching lower bound / true equality is Fröhlich–Spencer, out of
scope.) **This §1.6 is the CARRIED / paper-level half — see §5 for why it does not kernelize.**

---

## 2. WHAT LANDS IN THE KERNEL (`McBryanSpencer.lean`, Rung 0)

Five `proven` nodes, blessed-three basis, no sorry. `K` is a free real throughout (**no `2/π` is
assumed anywhere** — these are the general MS inequalities, `2/π` enters only via the value one later
plugs into `η = 1/(2πK)`).

| node | statement | tier | which §1 step |
|---|---|---|---|
| `mcbryan_spencer_shift_re` | `Re cos(θ + iφ) = cos θ · cosh φ` | KERNEL | identity A |
| `mcbryan_spencer_shift_modulus` | `‖exp(K·cos(θ+iφ))‖ = exp(K·cos θ·cosh φ)` | KERNEL | modulus identity (per bond) |
| `mcbryan_spencer_bond_bound` | `0≤K → K·cos θ·cosh φ ≤ K·cos θ + K·(cosh φ − 1)` | KERNEL | identity B (bond bound) |
| `mcbryan_spencer_pointwise` | `‖exp(K·Σ_E cos(Δθ+iΔa))‖ ≤ exp(K·Σ_E cos Δθ)·exp(K·Σ_E(cosh Δa−1))` | KERNEL | §1.4 POINTWISE core |
| `mcbryan_spencer_two_point_bound` | `‖(∫ s·w)/Z‖ ≤ exp(−bdry + K·Σ_E(cosh Δa−1))`, conditional on the contour-shift identity (†′) as a hypothesis | KERNEL (conditional) | §1.5 MS BOUND |

**The load-bearing chain is real:** `two_point_bound` *invokes* `pointwise` (to discharge the per-config
`‖F ω‖ ≤ w ω·C` bound), which invokes `shift_re` (the analyticity identity), which is the honest content
of the complex translation. The finite-dimensional integral assembly (`|∫|≤∫|·|`,
`MeasureTheory.integral_mono`, `integral_mul_const`, normalize by `Z>0`) is all done in-kernel.

### 2.1 The one named hypothesis of `two_point_bound` (the honest carry, in-kernel-as-hypothesis)

`two_point_bound` takes the **contour-shift identity (†′)** — `∫ s·w = e^{−bdry}·∫ s·w(·+ia)` — as an
explicit hypothesis `hshift`. This is the genuinely-Cauchy step (analytic continuation of the periodic
finite-dimensional Gibbs integral). It is **STANDARD** (Cauchy's theorem for an entire periodic integrand;
the shift of a translation-invariant measure) and is supplied the same way `edge_law_pinned` takes its
nonvanishing-gradient fact from a cert: as a named, honestly-labelled hypothesis, not smuggled. Integrability
of the weight and the shifted integrand are likewise taken as hypotheses (true on `𝕋^V`; proving them is
orthogonal measure-theory bookkeeping). **Everything downstream of `hshift` is proved in-kernel.**

---

## 3. THE MODEL-SCOPE MAP (anti same-value/wrong-object, discipline #9)

| object | what MS / these nodes cover | transfer status to our substrate |
|---|---|---|
| **cosine XY** `H=−KΣcos(Δθ)`, finite graph, Lebesgue a-priori | **YES — natively.** All five nodes are literally about this model. | — (this IS the target model of MS) |
| Villain model / height function / Coulomb gas | **NO.** Not touched. MS does not need duality. | n/a (MS is duality-free — an asset here) |
| CLR-dressed substrate lattice (frozen-J, K_eff) | **NO.** | SEPARATE carry: universality/[H-STIFF] (`ALPHA_2PI_ROLE_AUDIT_2026-07-05`). NOT claimed by these nodes. |
| the exponent value `η=1/(2πK)` | bound FORM `exp(−bdry+KΣ(cosh−1))` is kernel; exponent is `Green`-carried (§1.6) | CARRIED (discrete-Green asymptotics, §5) |

**Why MS is the *right* theorem to formalize for item-4's Link C.** Link C is "unbinding ⇒ QLRO
destroyed", whose *upper-bound half* ("at low T, correlations are AT MOST power-law — no true LRO") is
exactly the MS statement. MS is duality-free and native to the cosine XY model, so it carries **no Villain
/ height-function scope error**. It is the tractable, trap-free half. The *lower*-bound half (correlations
are AT LEAST power-law, i.e. QLRO genuinely persists below `K_c` — Fröhlich–Spencer 1981) and the
transition *location* (Links A+B) remain CARRIED/IMPORTED, as adjudicated in
`MARGINALITY_TRANSITION_LOGIC_2026-07-07.md`.

---

## 4. WHAT THIS DOES AND DOES NOT MOVE FOR item-4

- **Does NOT** relabel `2/π` (still IMPORTED) or close item-4. The MS bound is the *character* of the
  ordered phase (at-most-power-law), not the *location* of the transition (Links A+B, still carried).
- **Does** upgrade **Link C's upper-bound half** from "DERIVED-paper" lore to a **KERNEL** statement (the
  finite-volume MS bound, conditional on the one STANDARD Cauchy identity). Previously the only Link-C
  kernel content was `qlro_amplitude` (the Gaussian/Debye–Waller amplitude identity ONLY); the MS nodes
  add the *decay mechanism* (analyticity ⇒ cosh domination ⇒ bond-sum bound) that turns the amplitude
  into an at-most-power-law bound — the piece the `qlro_amplitude` docstring explicitly deferred.
- **Precisely names** the remaining Link-C gap: the discrete-Green log-asymptotics (§5), a mathlib-gap.

---

## 5. THE CARRIED REMAINDER — why §1.6 does not kernelize (mathlib gaps, named)

1. **Discrete lattice Green's function.** mathlib has no `(−Δ)^{-1}` on a finite/infinite graph as a named
   object with the required properties (existence on the finite graph modulo constants; the infinite-volume
   `ℤ²` Green function). Building it is a real construction, not a lemma.
2. **The 2D discrete-Green log-asymptotics** `G(0,0) − G(0,x) = (1/2π)ln|x| + O(1)`. This is a genuine
   analytic-number-theory / lattice-asymptotics result (Fourier/`∫ (1−cos)/(⋯)`), unformalized. It is the
   single step that produces the explicit exponent `1/(2πK)`. **CARRIED (STANDARD).**
3. **The quadratic control** `Σ(cosh(a_i−a_j)−1) = (1+o(1))·(1/2)Σ(a_i−a_j)²` in the small-gradient regime
   of the Green profile. Elementary (`cosh t − 1 = 2 sinh²(t/2) ≤ (t²/2)cosh²(t/2)`), but only meaningful
   once (1)–(2) exist; carried with them.

**None of (1)–(3) is a value question** — they convert the KERNEL bond-sum bound into the explicit power
law. They are the honest paper-level corollary the task anticipated.

---

## 6. STATUS LEDGER

| claim | tier | anchor |
|---|---|---|
| `Re cos(θ+iφ) = cos θ cosh φ` | **KERNEL** | `mcbryan_spencer_shift_re` |
| shifted-weight modulus `‖exp(K cos(θ+iφ))‖ = exp(K cos θ cosh φ)` | **KERNEL** | `mcbryan_spencer_shift_modulus` |
| cosh bond bound (constant extraction) | **KERNEL** | `mcbryan_spencer_bond_bound` |
| pointwise MS core (Finset assembly) | **KERNEL** | `mcbryan_spencer_pointwise` |
| finite-volume MS two-point bound `exp(−bdry+KΣ(cosh−1))` | **KERNEL, conditional on the Cauchy shift identity (†′) as hypothesis** | `mcbryan_spencer_two_point_bound` |
| contour-shift identity (†′) itself | **STANDARD / CARRIED-as-hypothesis** | Cauchy for periodic Gibbs integral (in-kernel hypothesis `hshift`) |
| Green-profile choice + `η=1/(2πK)` power law | **CARRIED / mathlib-gap** | §1.6, §5 |
| model scope = cosine XY (not Villain/height/Coulomb) | **stated** | §3 |
| transfer to CLR substrate | **SEPARATE carry, NOT claimed** | `ALPHA_2PI_ROLE_AUDIT_2026-07-05` |
| item-4 status | **unchanged: Link C upper-half now KERNEL; Links A+B carried; `2/π` IMPORTED** | `MARGINALITY_TRANSITION_LOGIC_2026-07-07.md` |

**One-line verdict.** The McBryan–Spencer complex-translation upper bound — the "no true LRO / at-most-
power-law" character of the 2D-XY ordered phase (item-4 Link C's upper half) — now lives in the kernel as
a finite-volume statement: its analyticity mechanism and finite-dimensional integral assembly are KERNEL,
conditional only on the one STANDARD Cauchy shift identity (a named hypothesis); the explicit `1/(2πK)`
exponent stays one carried discrete-Green-asymptotics step away, a precisely-named mathlib gap. `2/π`
stays IMPORTED; item-4 does not close; the same-value/wrong-object trap is avoided by native cosine-XY
scope (no Villain/height/Coulomb transfer).

---

*Sources (verified 2026-07-07): McBryan & Spencer, Commun. Math. Phys. 53, 299 (1977) [citation
web-verified via Wikipedia BKT page; method web-verified: complex translation θ→θ+ia, cosh-in-exponent,
Dirichlet/Green function, power-law decay]. Friedli–Velenik §9; Peled–Spinka arXiv:1708.00058;
McBryan–Spencer–Koma–Tasaki arXiv:1612.02478. In-tree: `Foundation/Rung0_Substrate/VortexMarginality.lean`
(`qlro_amplitude:175`, the prior Link-C kernel content; `two_over_pi_balance:264`),
`docs/MARGINALITY_TRANSITION_LOGIC_2026-07-07.md` (item-4 adjudication, Links A/B/C),
`docs/TWO_OVER_PI_FINAL_STATUS_2026-07-07.md` (`2/π` ledger),
`docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md` ([H-STIFF] transfer). mathlib: `Complex.norm_exp`,
`Complex.cos_add`, `Complex.cos_mul_I`, `Complex.sin_mul_I`, `Complex.re_sum`, `Real.one_le_cosh`,
`Real.cos_le_one`, `MeasureTheory.norm_integral_le_integral_norm`, `MeasureTheory.integral_mono`,
`MeasureTheory.integral_mul_const`. NO `2/π` assumed in any node; NO git commit (orchestrator commits).*
