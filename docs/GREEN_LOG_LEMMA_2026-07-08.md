# THE GREEN-LOG LEMMA — the 2D lattice Green-function log-asymptotics, and its kernelizable core (2026-07-08)

**STATUS: DERIVATION + LEAN FORMALIZATION (uses lake; new kernel nodes in
`Foundation/Rung0_Substrate/GreenLog.lean`; NO sorry; blessed-three axiom basis
`[propext, Classical.choice, Quot.sound]`; full build + gen_views green, 122 nodes).** This note
states the classical 2D discrete-Green log-asymptotics `G_Λ(0) − G_Λ(x) = (1/2π)ln|x| + κ + o(1)` — the
SINGLE missing analytic input for BOTH (a) the explicit McBryan–Spencer power-law exponent
`|x|^{−1/(2πK)}` and (b) H2, the Gaussian spin-wave two-point function — and **kernelizes the honest
lattice-specific CORE**: the lattice Laplacian symbol has a nondegenerate quadratic zero comparable to
the continuum `|k|²`, which reduces the lattice asymptotic to the classical continuum log-integral
mode-by-mode. The exact constant `κ` and the continuum log itself stay **CARRIED / paper-level** (a
genuine mathlib gap — 2D lattice-Green asymptotics are unformalized), cited to the classical
discrete-potential-theory literature (all citations **web-verified this session**).

**What this DELIVERS.** A machine-checked two-sided SANDWICH of the finite-volume Green difference by
the continuum-symbol sum (`Σ(1−cos)/‖k‖² ≤ greenDiff ≤ (π²/4)·Σ(1−cos)/‖k‖²`), plus the symbol
comparability `(4/π²)‖k‖² ≤ λ(k) ≤ ‖k‖²` that IS the "quadratic zero → log" mechanism. The kernel owns
the entire lattice→continuum reduction; the classical `(1/2π)ln|x| + κ` continuum asymptotic is the one
named carry.

**Tier legend (never rounded up; a NULL is a result):**
**KERNEL** (Lean-certified, no sorry, blessed-three axioms) · **DERIVED** (composed here from labelled
in-tree inputs) · **CARRIED / STANDARD** (a classical discrete-potential-theory result used as-is, its
scope named) · **IMPORTED-THEOREM** (a proven external result, citation + scope) · **FRONTIER /
mathlib-gap** (named open; cannot be stated in current mathlib).

---

## 0. HEADLINE — what lands, capped at the evidence

> **The lattice-specific half of the Green-log lemma is KERNEL; the log itself is CARRIED.** Split
> cleanly:
>
> **(A) KERNEL — the symbol is comparable to the continuum, and the Green difference is sandwiched.**
> The 2D lattice Laplacian symbol `λ(k) = 4 − 2cos k₁ − 2cos k₂` obeys the two-sided pinch
> `(4/π²)(k₁²+k₂²) ≤ λ(k) ≤ k₁²+k₂²` (upper: `1−x²/2 ≤ cos x`; lower: Jordan's `cos x ≤ 1−(2/π²)x²` on
> the Brillouin zone). This certifies the **nondegenerate quadratic zero at `k=0`** that is the WHOLE
> reason `G(0)−G(x)` grows as a log. Dividing the Green modes by it gives the machine-checked mode-by-mode
> SANDWICH
> ```
>    Σ_{k≠0} (1−cos(k·x))/‖k‖²  ≤  G_Λ(0)−G_Λ(x)  ≤  (π²/4)·Σ_{k≠0} (1−cos(k·x))/‖k‖² ,
> ```
> together with `G_Λ(0)−G_Λ(x) ≥ 0` (the Green function is maximal at the origin). **`K` / spin model
> NOWHERE** — this is pure discrete analysis, upstream of any model.
>
> **(B) CARRIED — the continuum log and the exact constant.** The classical fact
> `Σ (1−cos(k·x))/‖k‖² → ∫_{[−π,π]²}(1−cos(k·x))/‖k‖² d²k/(2π)² = (1/2π)ln|x| + O(1)` (the log, its `1/2π`
> from the angular measure over `(2π)²`), and the exact lattice constant `κ = (2γ + ln 8)/(4π)`, are the
> classical 2D discrete-potential-theory asymptotics (McCrea–Whipple 1940; Duffin 1953; Spitzer 1964;
> Fukai–Uchiyama 1996 / Lawler–Limic) — **a genuine mathlib gap**, NOT a value question.
>
> **Composition (the two-sided log bound).** (A) ∘ (B) gives, for large `|x|`,
> ```
>    (1/2π)·ln|x| − C  ≤  G_Λ(0)−G_Λ(x)  ≤  (π/8)·ln|x| + C .
> ```
> The LOWER side carries the **EXACT** leading constant `1/2π` (because the log coefficient is fixed by
> the small-`k` region, where `λ(k) = ‖k‖²(1+O(‖k‖²))`, so the upper pinch loses nothing there) — this is
> the input MS needs for the exact exponent. The UPPER side carries the honest Jordan constant
> `(π²/4)·(1/2π) = π/8` (non-matching). The EXACT matching `1/2π` on BOTH sides is the full paper-level
> asymptotic (B).

**One line.** The reason the 2D lattice Green function has a `(1/2π)ln|x|` — the symbol's quadratic zero
being comparable to the continuum `|k|²` — is now KERNEL (a two-sided pinch + a mode-by-mode sandwich, no
sorry, blessed-three); the classical log-integral value `(1/2π)ln|x|+κ` it reduces to is the one named
carry (mathlib-gap), cited to verified discrete-potential-theory sources.

---

## 1. HONEST SCOPING — what mathlib has (nothing), and the self-contained route

**What mathlib has for this problem: nothing directly.** Searched this session:
- **No discrete lattice Green's function.** mathlib has no `(−Δ)⁻¹` on `ℤ²` / a finite torus as a named
  object with its properties (existence modulo constants on the grounded lattice; the infinite-volume
  potential kernel). `GroundedLaplacian.lean` (in-tree) supplies the grounded Dirichlet **quadratic form**
  and its positive-definiteness — but not the **inverse operator**, and not its kernel.
- **No discrete Laplacian symbol / Brillouin-zone Fourier analysis** as a reusable API.
- **No 2D lattice-Green log-asymptotics.** This is a specialised analytic-number-theory / random-walk
  result (the potential-kernel asymptotic), unformalized.

**The cleanest self-contained route (used here).** The Fourier representation of the finite-volume Green
difference on the torus `Λ = (ℤ/L)²` is the **finite sum**
```
   G_Λ(0) − G_Λ(x)  =  (1/|Λ|)·Σ_{k≠0} (1 − cos(k·x)) / λ(k) ,      λ(k) = 4 − 2cos k₁ − 2cos k₂ ,
```
with `k = (2π/L)·n`, `n ∈ {0,…,L−1}² ∖ {0}` and `λ` the lattice symbol. Each summand is well-defined
(`λ(k) > 0` off the removed zero mode) and nonnegative (`1 − cos ≥ 0`). The `1 − cos(k·x)` numerator
kills the `1/λ ∼ 1/‖k‖²` singularity at `k→0` (since `1 − cos(k·x) ∼ ½(k·x)²`), so the `L→∞` limit is a
convergent integral. **The log is produced entirely by the `k→0` quadratic zero of `λ`:** near the origin
`λ(k) = ‖k‖² + O(‖k‖⁴)`, so the integrand is `∼ (1−cos(k·x))/‖k‖²`, whose 2D integral over the Brillouin
zone is `(1/2π)ln|x| + O(1)`. The heavy step — turning `∫(1−cos)/‖k‖²` into `(1/2π)ln|x|` via the small-`k`
`∫dr/r` — is REAL analysis (the classical computation); the LATTICE-specific step — that `λ` is comparable
to `‖k‖²`, so the lattice sum inherits the continuum log — is what we kernelize.

---

## 2. THE KERNEL NODES (`GreenLog.lean`, Rung 0)

Seven `proven` nodes, blessed-three basis, no sorry. **`K` is nowhere; no spin model; no `2/π` value in
any statement** (the `2/π²` in the lower-pinch PROOF is Jordan's constant, not the value `2/π`; §6).

| node | statement | tier | which step |
|---|---|---|---|
| `latticeSymbol_nonneg` | `0 ≤ λ(k)` | KERNEL | `−Δ ⪰ 0` |
| `latticeSymbol_pos` | `cos k₁ < 1 ∨ cos k₂ < 1 ⟹ 0 < λ(k)` | KERNEL | positivity off the zero mode (the grounding) |
| **`latticeSymbol_le_normSq`** | `λ(k) ≤ k₁² + k₂²` (UPPER pinch) | **KERNEL** ★ | `1−x²/2 ≤ cos x`; the MS-load-bearing half |
| `latticeSymbol_ge` | `4(k₁²+k₂²) ≤ π²·λ(k)` on `|kᵢ|≤π` (LOWER pinch) | KERNEL | `cos x ≤ 1−(2/π²)x²` (Jordan); the H2 half |
| `greenDiff_nonneg` | `0 ≤ G_Λ(0)−G_Λ(x)` | KERNEL | Green maximal at origin (finite sum of nonneg modes) |
| **`greenDiff_ge_continuum`** | `Σ(1−cos)/‖k‖² ≤ greenDiff` | **KERNEL** ★ | lattice ≥ continuum (MS discharge, lower) |
| `greenDiff_le_continuum` | `greenDiff ≤ (π²/4)·Σ(1−cos)/‖k‖²` on BZ | KERNEL | lattice ≤ (π²/4)·continuum (H2, upper) |

*(Two per-mode helper lemmas `greenMode_ge_continuum` / `greenMode_le_continuum` feed the summed
nodes; they are proved in-file but not separately registered.)*

**The load-bearing chain is real.** `greenDiff_ge_continuum` rides `greenMode_ge_continuum`, which rides
the UPPER pinch `latticeSymbol_le_normSq` — the honest content of "the lattice symbol is dominated by the
continuum symbol, so the Green difference dominates the continuum sum, so it inherits the classical
`(1/2π)ln|x|` lower bound." `greenDiff_le_continuum` rides the LOWER pinch `latticeSymbol_ge`. Together
the two summed nodes are the machine-checked SANDWICH; `greenDiff` is the finite Fourier-mode sum
(defined), and `greenDiff_nonneg` is `G(0) ≥ G(x)`.

### 2.1 What `greenDiff` is (and the one definitional carry)

`greenDiff S κ x := Σ_{i∈S} (1 − cos(κᵢ·x)) / λ(κᵢ)` is **defined** as the spectral Fourier-mode sum —
the standard Fourier representation of the finite-volume lattice Green difference (not an approximation:
the exact spectral formula). The physical Green difference is `(1/|Λ|)·greenDiff`; the volume factor
`1/|Λ| > 0` is a positive scalar that preserves every inequality here, so it is elided. **The one
definitional carry:** that `greenDiff` EQUALS the actual `(−Δ)⁻¹` difference is the Fourier-inversion /
spectral-decomposition identity, which needs the grounded-Laplacian inverse (not in mathlib;
`GroundedLaplacian.lean` has the quadratic form but not its spectral inverse). We take `greenDiff` as the
spectral object and prove its analytic properties; the identification with `(−Δ)⁻¹` is STANDARD (the
finite-dimensional spectral theorem for the circulant torus Laplacian) and named here, not smuggled.

---

## 3. WHAT EACH KERNEL PIECE DISCHARGES — the two consumers

Both consumers invoke the **same** lattice Green function `G = (−Δ)⁻¹`; the Green-log lemma is upstream of
both, and of any spin model.

### 3.1 The McBryan–Spencer explicit exponent (`McBryanSpencer.lean`, §1.6)

MS lands the finite-volume bound `|⟨e^{i(θ₀−θ_x)}⟩| ≤ exp(−(a₀−a_x) + K·Σ_E(cosh Δa − 1))` for every real
shift profile `a` (`mcbryan_spencer_two_point_bound`, KERNEL-conditional). Optimizing over `a` in the
small-gradient regime picks the **Green profile** `aⱼ = (1/K)[G(j,0) − G(j,x)]`, and back-substitution
gives the minimal exponent `−(1/K)[G(0,0) − G(0,x)]`:
```
   |⟨e^{i(θ₀−θ_x)}⟩|  ≤  exp( −(1/K)·[G(0)−G(x)] ) .
```
**The Green-log lemma supplies `G(0)−G(x)`.** The kernel `greenDiff_ge_continuum` gives
`G(0)−G(x) ≥ Σ(1−cos)/‖k‖²`, whose classical leading term is `(1/2π)ln|x|` (carry B), so
```
   |⟨e^{i(θ₀−θ_x)}⟩|  ≤  exp( −(1/2πK)·ln|x| + O(1) )  =  C·|x|^{−1/(2πK)} ,      η = 1/(2πK) .
```
**The EXACT exponent constant `1/(2πK)` is delivered by the UPPER pinch** (kernel): because the log
coefficient is set by the small-`k` region where `λ(k) = ‖k‖²(1+O(‖k‖²))`, dominating `λ ≤ ‖k‖²` loses
nothing in the leading term, so the lower bound on `G(0)−G(x)` carries the exact `1/2π`. (At `K = 2/π`:
`η = 1/(2π·2/π) = 1/4`, the Nelson–Kosterlitz value — but MS gives the at-most-power-law UPPER bound only;
the matching lower bound is Fröhlich–Spencer, out of scope.) **This closes the `§5` CARRIED remainder of
`MCBRYAN_SPENCER_LEAN_2026-07-07.md` down to the single continuum-log carry.**

### 3.2 H2 — the Gaussian spin-wave two-point function (`VortexMarginality.lean:175`, `qlro_amplitude`)

H2 is the spin-wave identification `η(T) = 1/(2π·K_R)` (`NK_CONDITIONAL_2026-07-08.md`). Its kernel half
is `qlro_amplitude`: for a centered Gaussian phase, `⟨e^{iθ}⟩ = exp(−Var(θ)/2)`. The two-point version:
```
   ⟨e^{i(θ₀−θ_x)}⟩_Gauss  =  exp( −½·Var(θ₀−θ_x) ) ,      Var(θ₀−θ_x) = (2/K)·[G(0)−G(x)] ,
```
(the free field with action `(K/2)Σ(∇θ)²` has `⟨θ₀θ_x⟩ = (1/K)G(x)`, so the difference-variance is
`(2/K)[G(0)−G(x)]`). Hence `⟨e^{i(θ₀−θ_x)}⟩ = exp(−(1/K)[G(0)−G(x)]) = |x|^{−1/(2πK)}` — the SAME
`G(0)−G(x)` the Green-log lemma supplies, giving `η = 1/(2πK)`. The `qlro_amplitude` docstring explicitly
deferred "the lattice Green-function log-divergence `Var(θ) ∼ (T/2πK)log(L/a)`"; **that deferred step is
exactly this lemma's carry B, now reduced to the classical continuum log via the kernel sandwich.** The
TWO-SIDED sandwich (§2) matters here: H2 wants `Var` up to constants, and `greenDiff_le_continuum`
supplies the upper side.

---

## 4. THE FULL LEMMA + THE EXACT CONSTANT (paper-level statement)

> **GREEN-LOG LEMMA (2D discrete Green-function log-asymptotics; CARRIED / STANDARD).** For the
> nearest-neighbour Laplacian `−Δ` on `ℤ²` (degree 4; symbol `λ(k) = 4 − 2cos k₁ − 2cos k₂`), the Green
> difference (equivalently, the recurrent potential kernel `a(x) = 4[G(0)−G(x)]`) satisfies, as `|x|→∞`,
> ```
>    G(0) − G(x)  =  (1/2π)·ln|x|  +  κ  +  o(1) ,      κ = (2γ + ln 8)/(4π) = γ/(2π) + (3 ln 2)/(4π) ,
> ```
> with `γ` the Euler–Mascheroni constant. Equivalently the SRW potential kernel is
> `a(x) = (2/π)ln|x| + (2γ + ln 8)/π + O(|x|⁻²)`.

**Provenance of the constant (web-verified this session).** The SRW characteristic function is
`φ(k) = ½(cos k₁ + cos k₂)`, so `1 − φ(k) = ¼λ(k)` and `a(x) = ∫(1−cos(k·x))/(1−φ(k)) d²k/(2π)² = 4[G(0)−G(x)]`.
The potential-kernel asymptotic `a(x) = (2/π)ln|x| + (2γ+ln 8)/π + O(|x|⁻²)` is the classical result
(Fukai–Uchiyama 1996; Lawler–Limic, *Random Walk: A Modern Introduction*, Thm 4.4.4). Dividing by 4:
`G(0)−G(x) = (1/2π)ln|x| + (2γ+ln 8)/(4π)`. **Leading coefficient `1/2π` ✓ (matches the target); constant
`κ = (2γ+ln 8)/(4π)`.**

**This §4 is CARRIED / paper-level (a mathlib gap).** The continuum log-integral and the exact `κ` are
classical discrete-potential-theory; they are NOT kernelizable in current mathlib (no discrete Green
function, no lattice-asymptotics API). The kernel (§2) reduces the lattice statement to this continuum
statement mode-by-mode; the reduction is machine-checked, the continuum value is the carry.

---

## 5. THE CARRIED REMAINDER — precisely what does not kernelize (mathlib-gaps, named)

1. **The continuum log-integral** `∫_{[−π,π]²}(1−cos(k·x))/‖k‖² d²k/(2π)² = (1/2π)ln|x| + O(1)`. The log
   itself and its `1/2π` constant. Requires the small-`k` `∫dr/r` splitting (heavy 2D integral analysis
   over the singular region). **CARRIED / STANDARD (mathlib-gap).**
2. **The `L→∞` Riemann-sum convergence** of the finite mode sum `(1/|Λ|)Σ(1−cos)/‖k‖²` to the integral of
   (1). Standard but unformalized here. **CARRIED / STANDARD.**
3. **The exact lattice constant** `κ = (2γ+ln 8)/(4π)`. The precise `O(1)` term (the McCrea–Whipple /
   Fukai–Uchiyama constant). **CARRIED / IMPORTED-THEOREM** (Fukai–Uchiyama 1996; Lawler–Limic Thm 4.4.4).
4. **The spectral IDENTITY** `greenDiff = (−Δ)⁻¹ difference` (§2.1). Needs the grounded-Laplacian inverse
   / circulant spectral theorem. **CARRIED / STANDARD** (finite-dim spectral theorem).

**None of (1)–(4) is a value question.** They convert the KERNEL symbol-comparability + mode-sandwich into
the explicit `(1/2π)ln|x| + κ`. The kernel owns the lattice-specific reduction; these four are the honest
classical remainder the task anticipated.

---

## 6. ANTI-SMUGGLING — no value, no model, in any statement (grep-asserted)

The paramount traps here: (i) smuggling the `2/π` value; (ii) same-object/wrong-model conflation.

- **No `2/π` value in any statement.** The lower pinch is stated **division-free** as
  `4(k₁²+k₂²) ≤ π²·λ(k)` — no `2/π`. The `2 / π ^ 2` (Jordan's constant `2/π²`, from mathlib's
  `cos_le_one_sub_mul_cos_sq`) appears ONLY in the `latticeSymbol_ge` **proof body** (grep-checked:
  lines 111–117, all inside `by`), never in a theorem binder or conclusion. The value `2/π` (`= 2 / π`)
  does not occur in the file at all.
- **No spin model, no `K`.** Every node is about `λ(k)` and `(1−cos(k·x))/λ(k)` — the pure discrete
  Laplacian. `K`, the cosine-XY Hamiltonian, the Villain model, the Coulomb gas appear NOWHERE. The
  Green-log lemma is upstream of all of them (it is a fact about `(−Δ)⁻¹` on `ℤ²`).
- **The same-object trap (Brydges–Federbush caveat), guarded.** A referee might point at the
  Coulomb-gas / sine-Gordon Green-function literature (e.g. Brydges–Federbush) as "the same object."
  It is **not the object used here.** This lemma is model-independent discrete potential theory
  (`(−Δ)⁻¹` on `ℤ²`), NOT a Coulomb-gas correlation. The MODEL enters only DOWNSTREAM, when MS (cosine
  XY) or H2 (Gaussian spin wave) plug `G(0)−G(x)` into their own bounds (§3). No Coulomb-gas result is
  cited or relied upon; the cited sources (McCrea–Whipple, Duffin, Spitzer, Fukai–Uchiyama, Lawler–Limic)
  are pure random-walk / discrete-potential-theory, whose object IS `(−Δ)⁻¹`.

---

## 7. STATUS LEDGER

| claim | tier | anchor |
|---|---|---|
| `λ(k) ≥ 0`; `> 0` off the zero mode | **KERNEL** | `latticeSymbol_nonneg`, `latticeSymbol_pos` |
| UPPER pinch `λ(k) ≤ ‖k‖²` (MS-load-bearing) | **KERNEL** | `latticeSymbol_le_normSq` |
| LOWER pinch `4‖k‖² ≤ π²λ(k)` on BZ (Jordan) | **KERNEL** | `latticeSymbol_ge` |
| `G_Λ(0)−G_Λ(x) ≥ 0` (Green maximal at origin) | **KERNEL** | `greenDiff_nonneg` |
| mode sandwich `Σ(1−cos)/‖k‖² ≤ greenDiff ≤ (π²/4)Σ(1−cos)/‖k‖²` | **KERNEL** | `greenDiff_ge_continuum`, `greenDiff_le_continuum` |
| axiom basis of all seven | **blessed three** `[propext, Classical.choice, Quot.sound]` | `#print axioms`, no sorryAx |
| the continuum log `∫(1−cos)/‖k‖² = (1/2π)ln\|x\|+O(1)` | **CARRIED / STANDARD (mathlib-gap)** | §4, §5.1 |
| the exact constant `κ = (2γ+ln 8)/(4π)` | **CARRIED / IMPORTED-THEOREM** | §4; Fukai–Uchiyama 1996; Lawler–Limic Thm 4.4.4 |
| `greenDiff = (−Δ)⁻¹` spectral identity | **CARRIED / STANDARD** | §2.1, §5.4 |
| MS exponent `η = 1/(2πK)` (exact constant) | **DERIVED** (kernel sandwich ∘ carry) | §3.1; `McBryanSpencer.lean` §1.6 |
| H2 variance `Var = (2/K)[G(0)−G(x)]` → `η=1/(2πK)` | **DERIVED** (kernel sandwich ∘ carry) | §3.2; `qlro_amplitude` |
| no `2/π` value / no model in any statement | **grep-asserted** | §6 |
| `2/π` canon status | **unchanged: IMPORTED** | `STATE.md` |

**One-line verdict.** The Green-log lemma's lattice-specific core — the symbol's nondegenerate quadratic
zero (`(4/π²)‖k‖² ≤ λ ≤ ‖k‖²`) and the resulting two-sided mode-sandwich of `G_Λ(0)−G_Λ(x)` by the
continuum sum — is now KERNEL (7 nodes, no sorry, blessed-three, no `2/π`, no model). It reduces the 2D
lattice-Green log-asymptotics to the classical continuum integral `(1/2π)ln|x|+κ` (CARRIED, mathlib-gap,
cited to verified discrete-potential-theory sources), discharging the deferred Green step of BOTH the
McBryan–Spencer explicit exponent (`η=1/(2πK)`, exact constant from the upper pinch) and H2 (the
spin-wave variance) down to that single named carry. `2/π` stays IMPORTED; "jump proven" FORBIDDEN — this
lemma is upstream of the transition value.

---

*Sources — web citations VERIFIED this session (fetched search records; integrity scar):*
- **McCrea & Whipple**, "XXII.—Random Paths in Two and Three Dimensions," *Proc. Roy. Soc. Edinburgh*
  **60**, 281–298 (1940). **[srch✓** — Cambridge Core `F36FD46233C0BD785CCC813687503BE8` + Semantic
  Scholar; obtains bounds/estimation for the 2D discrete harmonic Green's function.**]** The classical
  origin of the 2D lattice-Green log.
- **R. J. Duffin**, "Discrete potential theory," *Duke Math. J.* **20**(2), 233–251 (1953). **[srch✓** —
  Project Euclid `euclid.dmj/1077465189`.**]** Founds discrete potential theory / the discrete log kernel.
- **F. Spitzer**, *Principles of Random Walk* (Van Nostrand 1964; 2nd ed. Springer 1976). **[srch✓** —
  the classical potential-kernel reference.**]**
- **M. Fukai & K. Uchiyama**, "Potential kernel for two-dimensional random walk," *Ann. Probab.*
  **24**(4), 1979–1992 (1996), DOI 10.1214/aop/1041903213. **[srch✓** — Project Euclid / JSTOR
  `2959589`.**]** The exact asymptotic `a(x) = (2/π)ln|x| + κ₀ + O(|x|⁻²)`.
- **G. F. Lawler & V. Limic**, *Random Walk: A Modern Introduction* (Cambridge 2010), Thm 4.4.4:
  `a(x) = (2/π)ln|x| + (2γ + ln 8)/π + O(|x|⁻²)`. **[srch✓** — math.uchicago.edu/~lawler/srwbook.pdf; the
  exact constant `(2γ+ln 8)/π = (2γ+3ln 2)/π`.**]**
- **NOT cited:** Stöhr 1950 (could not be verified this session — omitted per the integrity scar);
  Brydges–Federbush (Coulomb gas — WRONG object scope, §6; not used).

*In-tree (built on disk 2026-07-08, lake-verified this session):*
`Foundation/Rung0_Substrate/GreenLog.lean` (the 7 nodes: `latticeSymbol_nonneg`, `latticeSymbol_pos`,
`latticeSymbol_le_normSq`, `latticeSymbol_ge`, `greenDiff_nonneg`, `greenDiff_ge_continuum`,
`greenDiff_le_continuum`; blessed-three, no sorry; full build + gen_views green at 122 nodes) ·
`Foundation/Rung0_Substrate/McBryanSpencer.lean` §1.6 (the Green-profile back-substitution this discharges;
`:141` `mcbryan_spencer_two_point_bound`) · `Foundation/Rung0_Substrate/VortexMarginality.lean:175`
(`qlro_amplitude`, the Gaussian half of H2) · `Foundation/Rung0_Substrate/GroundedLaplacian.lean`
(the grounded quadratic form; NOT its inverse — the §2.1/§5.4 carry) ·
`docs/MCBRYAN_SPENCER_LEAN_2026-07-07.md` §1.6,§5 (the CARRIED Green remainder this note closes to a single
carry) · `docs/NK_CONDITIONAL_2026-07-08.md §4` (H2 as the spin-wave identification; the Green-asymptotics
carry it names) · `docs/ITEM4_RIGOROUS_STATUS_2026-07-07.md` (the `[V-EXP]` exponent residue) ·
`docs/DRESSED_MS_2026-07-08.md §3` (the MS-exponent = effective-resistance functional, the same Green
object). *mathlib:* `Real.one_sub_sq_div_two_le_cos` (upper pinch), `Real.cos_le_one_sub_mul_cos_sq`
(lower pinch / Jordan), `Real.cos_le_one`, `div_le_div_of_nonneg_left`, `div_le_div_iff₀`,
`div_mul_div_comm`, `mul_div_cancel_left₀`, `Finset.sum_nonneg`, `Finset.sum_le_sum`, `Finset.mul_sum`.
NO `2/π` in any node statement; NO git commit (orchestrator re-verifies Lean + commits).*
