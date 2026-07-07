# THE CONTINUUM LIMIT — is the lattice correction to `E = πK·ln(R/a)` ADDITIVE or MULTIPLICATIVE? (item-3 residual, 2026-07-07)

**STATUS: THEORY + NUMERIC + LEAN (2 new kernel nodes; `lake build` green 8527 jobs; `gen_views`
green — **101 nodes**, all `proven` ⊆ allowlist, no sorry, rung-clean; blessed-three axiom basis).**
This note attacks the CONTINUUM-LIMIT residual that `VORTEX_ENERGY_FROM_PRIMITIVES_2026-07-07.md §6`
and `TWO_OVER_PI_DERIVATION_2026-07-06.md §8` left CARRIED. The vortex-energy FORM
`E = πK_cont·log(R/a)` is KERNEL within the rotationally-symmetric ansatz
(`VortexMarginality.lean:218` `vortex_energy_coefficient` + `:341` `vortex_energy_minimizing`). What
was CARRIED is the *limit itself*: **(a)** the discrete-harmonic minimiser's `|∇θ| = 1/r + O((a/r)²)`
tail vs the exact continuum `1/r`, and **(b)** the coarse-graining
`−Σ K cos(Δθ) → (K_cont/2)∫|∇θ|²` leaving only SUB-LOG corrections to the stiffness (asserted, not
proven). The question, stated sharply:

> **Does the lattice correction touch the LOG COEFFICIENT — a MULTIPLICATIVE `πK → πK·(1+ε)` that
> would renormalise the slope — or only the CORE CONSTANT — an ADDITIVE `C(R)` that drops from the
> slope? The log slope is what feeds `πK` in the marginality free energy `F = (πK − 2)ln(R/a)` and,
> equivalently, the vortex-fugacity scaling dimension `(2 − πK)` of the KT flow.**

**Answer (headline).** The correction is **ADDITIVE, not multiplicative.** The leading `1/r` energy
density coefficient is **topologically pinned** (`= winding² · π · K_cont`, and the winding is an
integer *exact on the lattice* — `vortex_azimuthal_gradient`), so every lattice correction is
strictly *subleading* (decays faster than `1/r`), hence *integrable*, hence contributes a
**bounded / convergent additive constant** that **DROPS from the log-slope**. The log coefficient
stays **EXACTLY `πK_cont`**. The pure-analysis core of "additive ⟹ coefficient exact" is now **two
kernel nodes**; the physics input "the corrections ARE additive" is DERIVED + NUMERIC, decisively
confirmed on the real diamond cross-section (`continuum_limit_tail.py`: reduced log-slope `→ π`,
**universal** across square/honeycomb/triangular, with a **lattice-dependent** additive constant, and
a synthetic multiplicative control that FAILS every additive signature).

**What this does NOT do (the discipline of this note).** It does **not** close `2/π`. It upgrades one
CARRIED input of `2/π`'s FORM — the continuum limit of the energy log-slope — from *asserted* to
*derived-and-kernel-isolated*. The **marginality import** (item-4: that vortex marginality **is** the
transition — the Nelson–Kosterlitz universal jump) STANDS, unattempted; re-deriving it *is*
re-deriving BKT. `2/π` stays **IMPORTED**.

**Rigor labels (never rounded up; a NULL is a result):**
**KERNEL** (Lean-certified, no sorry, basis = blessed three) · **DERIVED** (composed here from
labelled in-tree inputs) · **NUMERIC** (spot-checked here, script cited) · **STANDARD** (textbook
lattice field theory / 2D-XY, carried) · **CARRIED** (a standard step used as-is, its in-tree anchor
named) · **IMPORTED** (external form/constant taken, not derived).

**Artifacts.** Lean: `Foundation/Rung0_Substrate/VortexMarginality.lean:414`
(`vortex_log_slope_pinned`) + `:451` (`vortex_octave_slope_tail`) + nodes
`node_vortex_log_slope_pinned`, `node_vortex_octave_slope_tail`. NUMERIC:
`experiments/ep_kuramoto/continuum_limit_tail.py` (+ `_results.txt`), numpy/scipy only.

---

## 0. THE ANTI-SMUGGLING TRAP (named first, as discipline)

It is trivial to "prove the continuum limit is clean" by *assuming* the vortex energy already equals
`πK·log(R/a) + (bounded core)` and reading off the slope. That launders the whole question into the
assumed decomposition. The discipline here has two halves:

- **The Lean lemmas prove only the LOGICAL step** "*IF* the energy is `πK·log(R/a) + C(R)` with `C`
  bounded/decaying, *THEN* the log-slope is exactly `πK`, additive-suppressed." They take `K` as a
  **free real** — **no step assumes `2/π` or the value of `πK`.** The lemma cannot be used to
  manufacture a coefficient; it can only *propagate* one that the physics supplies.
- **The physics that the decomposition HOLDS with a decaying tail** is argued from primitives (§2–§4:
  the winding pins the leading coefficient exactly; the profile and dispersion corrections are
  strictly subleading) and then **measured, not imprinted-and-declared** (§6: the numeric *fits* the
  slope and the tail exponent on the real lattice, and runs a **both-way** synthetic multiplicative
  control that must — and does — fail the additive signatures).

So the split is honest: the kernel owns "additive ⟹ exact coefficient"; the theory+numeric own "the
corrections are additive." Neither smuggles `2/π`.

---

## 1. THE GAP — what `vortex_energy_coefficient` and `vortex_energy_minimizing` CARRY

`vortex_energy_coefficient` (`VortexMarginality.lean:218`, KERNEL) proves, in the continuum,
```
   (K/2)·∫_{a≤r≤R} (1/r)²·(2πr) dr = π·K·log(R/a),
```
and `vortex_energy_minimizing` (`:341`, KERNEL) proves the `1/r` is the energy-*minimiser* within the
rotationally-symmetric unit-winding family. Both take the **continuum** profile `|∇θ| = 1/r` and the
**continuum** measure `2πr dr`. The T-3 note (`VORTEX_ENERGY_FROM_PRIMITIVES_2026-07-07.md`) upgraded
the *shape* `1/r` from *assumed* to *energy-selected on the lattice* (stationarity = graph Laplacian,
PSD ⇒ harmonic minimises), but left two continuum-limit carries explicit (its §6 ledger):

- **(a) the profile tail**: the discrete-harmonic minimiser is `1/r + O((a/r)²)`, not exact `1/r`;
- **(b) the sub-log stiffness control**: the coarse-graining `Σ(Δθ)² → K_cont∫|∇θ|²` keeps only the
  leading `K_cont`; higher-`k` dispersion dresses it by `O((ka)²)`.

Both were labelled "NUMERIC-confirmed, not kernelised." **This note settles the load-bearing question
about them** — whether they enter the LOG coefficient (bad: would renormalise `πK`) or the CORE
constant (fine: drops from the slope) — and kernelises the isolation.

---

## 2. THEORY (a) — the discrete-harmonic profile tail is SUBLEADING, hence ADDITIVE

The imprinted continuum profile `φ = atan2(y,x)` and the true lattice minimiser `θ_v` (the
graph-harmonic winding-1 function) differ by a single-valued `δ := θ_v − φ` (both have winding 1, so
`δ` has winding 0). On the square net the discrete Laplacian symbol is
```
   λ(k) = 4 − 2cos k_x − 2cos k_y = k² − (k_x⁴ + k_y⁴)/12 + O(k⁶)      [STANDARD lattice field theory]
```
so the lattice breaks continuous rotation to `C₄`; the leading anisotropy is the `k⁴` term. Its
real-space effect on the harmonic winding function is a `C₄` correction whose gradient decays as
`|∇δ| = O(a²/r³)` — a **relative** `O((a/r)²)` on `|∇θ| = 1/r`. Hence the energy density
```
   (K/2)|∇θ|²·(2πr) = (πK/r)·[1 + O((a/r)²)]      [DERIVED from λ(k), STANDARD]
```
carries a **relative** `O((a/r)²)` correction, i.e. an **absolute** `O(a²/r³)` excess in `dE/dr`.
The key arithmetic fact: `∫^R O(a²/r³) dr = const − O(a²/R²)` **converges**. A density correction that
decays *faster than `1/r`* integrates to a **bounded, convergent additive constant** — it cannot
change the coefficient of the `log`. The `1/r` tail of the *profile* is real, but it is **subleading**
and therefore **additive** in the energy. **[DERIVED; NUMERIC-confirmed §6]**

*(The T-3 relaxation already saw this as a constant: `H_minimiser − H_imprint = −0.0315`,
R-independent — `vortex_profile_from_energy.py` §D. The profile correction is a fixed core offset, not
a slope change.)*

---

## 3. THEORY (b) — the sub-log stiffness control: higher-`k` dispersion is SUBLEADING too

The lattice→continuum carry `Σ_bonds(Δθ)² → K_cont∫|∇θ|²` with
`K_cont = K·z a²/(4 A_cell)` (`TWO_OVER_PI_DERIVATION §2.2`, DERIVED) uses the `k→0` stiffness — the
same lattice second moment `Σ_δ δ⊗δ = (za²/2)δ_ab` that carries `⟨Δθ²⟩_nn = 1/(zK)` (Thm greens,
`paper.tex:1224`, verified `Ĝ_diff → 1/z` NUMERIC). The referee's residual: at finite `r` the vortex
excites wavevectors `k ~ 1/r`, where the true stiffness is not `K_cont` but
```
   K(k) = K_cont·(1 + O((ka)²)) = K_cont·(1 + O((a/r)²))      [from λ(k) = K_cont k²(1 + O((ka)²))]
```
The dispersion correction to the *stiffness* is therefore **relative** `O((a/r)²)` at radius `r` —
the **same order** as the profile tail (a), and by the **same integrability argument** it enters the
energy density as `(πK/r)·O((a/r)²) = O(a²/r³)`, integrable, **additive**. The `k→0` limit `K_cont`
(the log coefficient's stiffness) is **exact**; the higher-`k` dressing lives entirely in the
**convergent additive core**. This is the "sub-log control" §8 of `TWO_OVER_PI_DERIVATION` asserted —
now argued from `λ(k)` and confirmed numerically. **[DERIVED; NUMERIC-confirmed §6]**

---

## 4. THE UNIFYING PRINCIPLE — why the LOG coefficient is topologically protected

Both corrections (a) and (b) are *subleading*. The reason they *must* be is topological, and it is
already kernel-certified:

> **The leading `1/r` energy-density coefficient is `winding² · π · K_cont`, and the winding is an
> integer that is EXACT on the lattice.** `vortex_azimuthal_gradient` (`VortexMarginality.lean:316`,
> KERNEL) proves `g·(2πr) = 2π ⇒ g = 1/r`: the azimuthal gradient is the *winding per circumference*,
> and the winding `∮∇θ·dl = 2πn` is a sum of wrapped phase differences around a plaquette-enclosing
> loop that equals `2π·(integer)` **identically on the discrete lattice** (no continuum limit needed —
> it is `π₁(S¹)=ℤ`, `paper.tex:451`, `CodimTwo.lean:39` `finrank_ℝ ℂ = 2`). So the coefficient of the
> `1/r` in `|∇θ|` is pinned to `n = 1` exactly, and the leading density to `π·K_cont` exactly.

The **only** way the lattice could renormalise the log coefficient would be a **marginal** correction
— a piece of the energy density that stays `∝ 1/r` at large `r`. The winding forbids it: the marginal
`1/r` coefficient is a topological integer, unchanged by discretisation. Everything the lattice *can*
touch is strictly subleading (`O((a/r)²)` bulk, and — as the numeric finds — an `O(a/R)`
counting-cutoff boundary layer, §6), all of which decay faster than `1/r` and integrate to an
**additive constant**. This is the mechanism behind "additive not multiplicative." **[DERIVED,
riding KERNEL `vortex_azimuthal_gradient` + `CodimTwo.lean`]**

---

## 5. THE LEAN CORE — two kernel nodes: "additive ⟹ the log coefficient is EXACTLY `πK`"

Both nodes rest on the blessed three `[propext, Classical.choice, Quot.sound]`, no sorry, rung-0,
`kind := proven`. They kernelise the logical step of §2–§4: a bounded/convergent additive correction
to a `πK·log`-leading energy cannot masquerade as a change in the log coefficient. **`K` is a free
real — no `2/π`, no value of `πK`, is assumed.**

**(i) `vortex_log_slope_pinned` (`:414`) — a BOUNDED additive tail is `1/log(window)`-suppressed.**
```lean
theorem vortex_log_slope_pinned {a K B R₁ R₂ : ℝ} (C E : ℝ → ℝ)
    (hE : ∀ x, E x = π * K * Real.log (x / a) + C x) (hB : ∀ x, |C x| ≤ B)
    (ha : 0 < a) (h1 : a < R₁) (h12 : R₁ < R₂) :
    |(E R₂ - E R₁) / Real.log (R₂ / R₁) - π * K| ≤ 2 * B / Real.log (R₂ / R₁)
```
Any windowed log-slope `[E R₂ − E R₁]/log(R₂/R₁)` equals `πK` up to `≤ 2B/log(R₂/R₁)`. A bounded core
correction `C` (however large `B`) contributes only a `1/log(window)` offset — it **vanishes as the
window widens** (`R₂/R₁ → ∞`) and can never renormalise the coefficient. Proof: `E R₂ − E R₁ = πK·
log(R₂/R₁) + (C R₂ − C R₁)` (the `log(R₂/a) − log(R₁/a) = log(R₂/R₁)` collapse), so the slope minus
`πK` is `(C R₂ − C R₁)/log(R₂/R₁)`, bounded by `2B/log(R₂/R₁)` via `|C R₂ − C R₁| ≤ |C R₂| + |C R₁| ≤
2B`. **This is "additive, not multiplicative" as a theorem**: a genuine coefficient change `πK → πK'`
would give slope `→ πK'` with *no* `1/log` suppression.

**(ii) `vortex_octave_slope_tail` (`:451`) — a CONVERGENT tail drives the octave slope to `πK`.**
```lean
theorem vortex_octave_slope_tail {a K Cinf R t₁ t₂ : ℝ} (C E : ℝ → ℝ)
    (hE : ∀ x, E x = π * K * Real.log (x / a) + C x) (ha : 0 < a) (hR : a < R)
    (h1 : |C R - Cinf| ≤ t₁) (h2 : |C (2 * R) - Cinf| ≤ t₂) :
    |(E (2 * R) - E R) / Real.log 2 - π * K| ≤ (t₁ + t₂) / Real.log 2
```
If `C` converges to `C_∞` with tail bounds `t₁, t₂` at the two octave scales, the octave log-slope
`[E(2R) − E R]/log 2` equals `πK` up to `(t₁ + t₂)/log 2`. So a **decaying** additive tail
(`t → 0` — the NUMERIC `t ∼ (a/R)^q`, `q ≈ 1`, §6) drives the octave slope to the **EXACT `πK`** at
the tail rate. The continuum limit *converges* to `πK`; the entire lattice correction lives in the
vanishing additive tail. Proof: `E(2R) − E R = πK·log 2 + (C(2R) − C R)` (the `log(2R/a) − log(R/a) =
log 2` collapse), and `|C(2R) − C R| ≤ |C(2R) − C_∞| + |C R − C_∞| ≤ t₁ + t₂`.

**Honest Lean scope (stated in the node titles).** The lemmas prove the *isolation* — that a
bounded/decaying additive correction leaves the log coefficient exactly `πK`. They take the
*decomposition and the bound* as hypotheses; those are the DERIVED+NUMERIC content (§2–§4, §6), not
kernelised (the 2D discrete-harmonic Green's-function asymptotics + the Euler–Maclaurin / `λ(k)`
expansion that *establish* the `O((a/r)²)` bulk bound are mathlib-heavy — out of scope, and carried at
DERIVED-paper + NUMERIC). The kernel owns the implication; the doc owns the premise.

---

## 6. THE NUMERIC — the decisive ADDITIVE-vs-MULTIPLICATIVE test on the real diamond cross-section

`continuum_limit_tail.py` imprints the exact continuum profile `θ* = atan2(y,x)` (isolating the
**discretisation** tail; the profile tail (a) is the separate, R-independent core offset already
measured in T-3), computes `E(R) = Σ_{bonds, max r < R}[1 − cos(wrap Δθ*)]`, reduces by the measured
`K_cont`, and asks whether `E(R)/K_cont − π·ln R` **flattens** (additive) or **diverges**
(multiplicative). Square = diamond`[001]` (z=4) reached to `R = 360` (analytic bonds, 407k sites);
honeycomb = diamond`[111]` (z=3) and triangular (control, z=6) to `R = 170`. **[NUMERIC]**

**(1) The log-slope CONVERGES to `π` (receding window).** Fitting `Ê = m·ln R + C` over `[R_lo, R_hi]`
with `R_lo` increasing (square):

| window `[R_lo, R_hi]` | `m` (mult. coeff) | `C` (add. const) | `m − π` |
|---|---|---|---|
| `[15, 270]` | 3.155302 | 4.011621 | +0.013709 |
| `[30, 270]` | 3.150104 | 4.036335 | +0.008512 |
| `[60, 270]` | 3.147038 | 4.051559 | +0.005446 |
| `[120, 270]` | 3.144855 | 4.062822 | +0.003262 |
| `[200, 270]` | 3.142678 | 4.074530 | **+0.001085** |

`m` marches **monotonically to `π`** (`m − π → 0.001`), while `C` drifts mildly (the tail feeding the
additive core). The slope does **not** converge to `π·(1+ε)` — it converges to `π`. **[NUMERIC]**

**(2) The residual `D(R) = Ê − π·ln R` FLATTENS.** Its last-octave change is `+0.00270` (square) and
shrinking — `D → C_∞`, the additive core. A multiplicative tail would make `D` grow linearly in `ln R`
without bound. **[NUMERIC]**

**(3) MULTIPLICATIVE part UNIVERSAL, ADDITIVE part LATTICE-DEPENDENT — the crisp signature.**

| cross-section | far-window `m` (multiplicative) | far-window `C` (additive) |
|---|---|---|
| square (diamond[001], z=4) | **3.14268** (`m−π = +0.0011`) | **+4.07453** |
| honeycomb (diamond[111], z=3) | **3.14827** (`m−π = +0.0067`) | **+4.12321** |
| triangular (control, z=6) | **3.14851** (`m−π = +0.0069`) | **+4.23434** |

The **log coefficient is `π` on all three** (universal — the multiplicative part is lattice-*independent*);
the **additive constant differs** (`4.07 / 4.12 / 4.23` — lattice-*dependent*). **The lattice
correction lives in the additive constant, not the coefficient. That IS "additive not
multiplicative."** **[NUMERIC]**

**(4) The tail decays (`q > 0`, bounded away from the multiplicative `q = 0`).** The octave-slope
excess `ε(R) = [Ê(2R) − Ê(R)]/ln 2 − π ∼ R^{−q}` fits `q ≈ 1.06 / 1.07 / 0.94` (square / honeycomb /
triangular). **Honest reading:** the measured `q ≈ 1` reflects the **counting-cutoff boundary layer**
— defining `E(R)` by "max endpoint radius `< R`" places the discrete cut `~O(a)` off the continuum
radius, an `O(a/R)` **additive-vanishing definition artifact**, not the `O((a/r)²)` bulk dispersion
of §2–§3 (which is *even more strongly* additive). Either way `q > 0`: the tail is a **convergent
additive** correction, decisively distinct from the marginal `q = 0`. **[NUMERIC]**

**(5) The both-way falsifier — a synthetic MULTIPLICATIVE control FAILS every additive signature.**
Feeding `Ê = 1.03·π·ln R + C₀` through the same pipeline: the receding-window `m → 3.23584 = 1.03π`
(**not** `π`), the residual `D` **diverges** (`dD/d ln R = +0.09425 = ε·π`, constant per octave), and
the tail exponent `q = 0.00`. **The discriminator has teeth**: a real `3%` coefficient shift is caught,
and the real lattice looks nothing like it. **[NUMERIC]**

---

## 7. THE HONEST TIERING LEDGER — what item-3 now IS

| ingredient of the continuum limit | tier | anchor |
|---|---|---|
| "additive correction ⟹ log-slope exactly `πK`, `1/log`-suppressed" | **KERNEL** | `vortex_log_slope_pinned:414` |
| "convergent tail ⟹ octave slope `→ πK` at the tail rate" | **KERNEL** | `vortex_octave_slope_tail:451` |
| leading `1/r` coefficient is topologically pinned (`winding² π K_cont`, winding exact on lattice) | **DERIVED (rides KERNEL)** | §4; `vortex_azimuthal_gradient:316`, `CodimTwo.lean:39` |
| profile tail (a): discrete-harmonic `= 1/r + O((a/r)²)`, relative | **DERIVED-paper + NUMERIC** | §2; `λ(k)` expansion; `continuum_limit_tail.py` |
| stiffness dressing (b): higher-`k` dispersion `K(k)=K_cont(1+O((a/r)²))` | **DERIVED-paper + NUMERIC** | §3; Thm greens 2nd moment |
| **the corrections ARE additive** (slope `→ π`, universal; constant lattice-dependent; `q≈1>0`; mult. control fails) | **NUMERIC (decisive, both-way)** | §6 |
| exact analytic `O((a/r)²)` bulk bound (discrete-Green asymptotics) | **CARRIED (standard, not kernelised)** | §2–§3, §5 scope |
| unit-vortex topological SELECTION (relevant excitation) | **CARRIED (topology)** | `paper.tex:451`; `CodimTwo.lean` |
| `2/π` value | **IMPORTED (unchanged)** | `TWO_OVER_PI_DERIVATION §0/§9`; STATE.md |

**What item-3 now is.** The continuum-limit residual is **resolved on its load-bearing question**: the
lattice correction to the vortex-energy log-slope is **ADDITIVE** — the log coefficient is **exactly
`πK_cont`**, topologically protected, and the lattice tail is a bounded/convergent additive core
constant that drops from the slope. The *logical* step is KERNEL (two nodes); the *premise* (the
corrections are additive) is DERIVED-from-`λ(k)` and **decisively NUMERIC** (universal coefficient,
lattice-dependent constant, both-way multiplicative control). The **honest residual within item-3** is
that the exact analytic `O((a/r)²)` bulk bound is CARRIED (standard lattice field theory, not
kernelised — the 2D discrete-Green asymptotics are mathlib-out-of-scope), and the **unit-vortex
selection** stays CARRIED (topology).

---

## 8. WHAT STAYS IMPORTED / CARRIED — and the final verdict (NOT overclaimed)

This note touches **one** of `2/π`'s carried inputs. The following stand, unchanged:

1. **The MARGINALITY IMPORT (item-4) — the standing BKT import.** That vortex *marginality* IS the
   *transition* — the Nelson–Kosterlitz universal jump `K_R → 2/π` — is **NOT attempted here**;
   re-deriving it *is* re-deriving BKT. The KT recursion (Kosterlitz 1974, *J. Phys. C* **7**, 1046),
   in stiffness `K` and vortex fugacity `y`,
   ```
     dy/dl = (2 − πK)·y + O(y³),        d(K⁻¹)/dl = 4π³·y² + O(y⁴),
   ```
   is marginal on the line `πK = 2`, i.e. `K = 2/π` (web-verified against the standard 2D-Coulomb-gas
   RG literature). **This note's relevance to that flow:** the `πK` appearing in the fugacity scaling
   dimension `(2 − πK)` is precisely the vortex-energy **log-slope** — and item-3 now guarantees that
   log-slope is the *clean continuum `πK`*, not a lattice-renormalised `πK·(1+ε)`. So it makes the
   `(2 − πK)` eigenvalue lattice-independent at leading order — a *precondition* for the marginality
   argument, **not** a derivation of it. The transition ⟺ marginality identification remains the
   **STANDING import**. **[IMPORTED, carried]**
2. **The dressing link L1 / `[H-STIFF]`** — that the CLR-frozen coupling *is* the renormalised
   stiffness `K_R` the marginality conditions. Post-2026-07-07 it is **DERIVED-FORM** (the `x_para ∼
   ln(L)/L²` scaling CONFIRMED across `L∈{12..64}`, `L1_STIFFNESS_SCALING_PREREG_2026-07-07.md` +
   the `L1-SCALING-CONFIRMED` verdict), with the **residual** that the coefficient `C_PARA ≈ 4.6553`
   stays **ANCHORED** — its first-principles link to the KT `4π³y²` screening (the very
   `d(K⁻¹)/dl = 4π³y²` above) is a **NAMED FRONTIER** (`CLR_SCHA_RENORMALIZATION_2026-07-05.md:314`).
   **[DERIVED-FORM; coefficient a frontier]**
3. **The unit-vortex topological selection** — CARRIED (§7).

**One-line verdict (calibrated, not rounded up).** The **continuum-limit residual (item-3) is
resolved on its decisive question**: the lattice correction to `E = πK_cont·log(R/a)` is **ADDITIVE,
not multiplicative** — the log coefficient is **exactly `πK_cont`** (topologically pinned by the
lattice-exact winding), the lattice tail a bounded/convergent additive core constant that drops from
the slope; the "additive ⟹ exact coefficient" step is **KERNEL** (`vortex_log_slope_pinned`,
`vortex_octave_slope_tail`), and the premise is DERIVED-from-`λ(k)` + **decisively NUMERIC** (slope
`→ π` universal across three lattices, additive constant lattice-dependent, a `3%`-multiplicative
control cleanly rejected). **This does NOT close `2/π`.** `2/π`'s value stays **IMPORTED**, and its
standing frontier — that vortex marginality **is** the transition (the NK universal jump, item-4) —
is untouched: re-deriving *that* is re-deriving BKT, and is honestly carried, not claimed. **"2/π
closed" remains forbidden while the marginality import stands.**

---

*Sources (file:line, verified to exist):*
`Foundation/Rung0_Substrate/VortexMarginality.lean:218` (`vortex_energy_coefficient`, the carried
continuum `1/r`+measure), `:316` (`vortex_azimuthal_gradient`, winding-exact leading coefficient),
`:341` (`vortex_energy_minimizing`), `:414` (`vortex_log_slope_pinned`, NEW),
`:451` (`vortex_octave_slope_tail`, NEW) · `Foundation/Rung0_Substrate/Kuramoto.lean:36`
(`kuramotoEnergy` `H=−ΣK cos(Δθ)`) · `Foundation/Rung2_Matter_3D/CodimTwo.lean:39`
(`codim_two_kernel`, `finrank_ℝ ℂ = 2`, winding codim-2 independent of `d`) ·
`papers/publication/coherence_lattice_alpha/paper.tex:451` (winding `π₁(S¹)=ℤ`), `:751-759`
(vortex-line transverse cross-section + `F`-form), `:753` (`F=(πK−2)ln(R/a)`), `:1224` (Thm greens
`Ĝ_diff=1/z`) · `foundation/docs/TWO_OVER_PI_DERIVATION_2026-07-06.md` (§2.2 `K_cont`; §8 sub-log
control asserted — now argued; the 2026-07-07 correction: `2` codim-2, dimension-independent) ·
`foundation/docs/VORTEX_ENERGY_FROM_PRIMITIVES_2026-07-07.md` (§6 the two carried continuum-limit
inputs; §D the R-independent profile offset) · `foundation/docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md`
(universal-jump role; §62-64 universality guard) ·
`foundation/docs/L1_STIFFNESS_SCALING_PREREG_2026-07-07.md` (+ `L1-SCALING-CONFIRMED`: `x_para` scaling
DERIVED-form, `C_PARA` anchored) · `foundation/docs/L1_LEMMA_2026-07-05.md` (the `Υ=K_eff_all(1−x_sw
−x_vortex−x_para)` decomposition) · `foundation/docs/CLR_SCHA_RENORMALIZATION_2026-07-05.md:314`
(the KT `4π³y²` screening frontier) ·
NUMERIC: `foundation/experiments/ep_kuramoto/continuum_limit_tail.py` (+ `_results.txt`),
`vortex_profile_from_energy.py` (§D the constant profile offset), `two_over_pi_energy_entropy.py`
(the octave-slope baseline). LITERATURE (web-verified): Kosterlitz 1974, *J. Phys. C: Solid State
Phys.* **7**, 1046 — the KT recursion `dy/dl=(2−πK)y`, `d(K⁻¹)/dl=4π³y²`, marginal at `πK=2`
(standard 2D-Coulomb-gas / BKT RG; e.g. the 2D-XY reviews returned by the search). IMPORTS carried:
the KT single-vortex marginality logic (STANDARD); the exact analytic `O((a/r)²)` bulk bound
(STANDARD lattice field theory). `2/π` stays IMPORTED. No git commits (orchestrator commits).*
