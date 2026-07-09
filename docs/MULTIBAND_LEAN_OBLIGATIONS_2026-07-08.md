# MULTI-BAND LEAN OBLIGATIONS — the tiered kernel map (FREE / CHEAP / DEEP), 2026-07-08

**STATUS: THEORY / SCOPING. NO lake, no kernel edit, no registry touched, no build contended.** This
document is a READ-ONLY map: what a multi-band substrate would require of the Lean kernel, tiered so
it is ready the moment tonight's verdict (`MULTIBAND_PREREG_2026-07-08.md`) makes multi-band
load-bearing. It states, for each tier, the exact Lean signature where the obligation is cheap and an
honest "real work" flag where it is deep. Every Lean object it leans on was opened on disk this
session and is cited to `file:line`; per the integrity scar, nothing is attributed to a source not
read. Kernel is at **124 nodes** (`generated/registry.yaml`, gate green, `HEAD ~ef9a11d`).

**Tier legend (house style; never round up; a null is a result):**
`PROVEN-KERNEL` (in the Lean kernel now, blessed-three basis {propext, Classical.choice, Quot.sound},
no sorry) · `FREE` (a pure instantiation of an existing kernel theorem — no new theorem, no new axiom)
· `CHEAP` (elementary new Lean on existing mathlib machinery, signature given) · `DERIVED-NEEDED`
(real new math before Lean — flagged, not costed as cheap) · `IMPORT-NEEDED` (standard physics that
must be brought in with proper citation, not yet on disk).

---

## §0 REGISTER CROSS-CHECK — does any existing LT touch multi-band? **NO.**

Checked against `research_registry/theorem_registry.yaml` (189 entries) and
`docs/REGISTER_TRIAGE_2026-07-08.md` (the 189-LT triage). Findings, each verified on disk:

- **No theorem-registry entry is about multi-band substrates.** `grep -niE "multi-?band|phase-?band"`
  over `theorem_registry.yaml` returns only `LT-185` — and **LT-185 is "Finite-Size Scaling from
  Coherence Capital"** (`theorem_registry.yaml:3410-3432`, `claim_label: HYPOTHESIS`, `status: draft`),
  a 1/L finite-size-scaling conjecture with **nothing to do with per-oscillator phase bands.**
- **The "multi-band" tag in the engine is code drift, not a theorem.** The archived engine comment
  `metal_transformer.rs:314` reads *"Multi-band phase representation (LT-185 Tier 2 / EXP-103 canon)"*
  (cited in `MULTIBAND_PREREG_2026-07-08.md:44-48`) — this pins the multi-band **implementation** to
  an LT id (`LT-185`) whose registered content is finite-size scaling. The tag is a mislabel; there is
  no theorem behind the engine's 3-band code.
- **The triage's `band` hits are unrelated** (`REGISTER_TRIAGE:36` LT-13 "noise-band"; `:48` LT-07
  "annealing-band") — spectral/annealing bands, not phase bands.

**Verdict: multi-band is virgin kernel territory.** The three obligations below would be the FIRST
multi-band objects the kernel carries. This is a clean slate — no prior LT to migrate, no stale
multi-band claim to demote. (The engine's `LT-185 Tier 2` comment should be flagged as a drift tag in
any future engine cleanup, but that is not a kernel obligation.)

---

## §1 FREE — EP IS BAND-AGNOSTIC (no new theorem, no new axiom)

### 1.1 VERIFICATION — `finiteTempEP` quantifies over a GENERAL energy/config type with NO cosine

Read `Foundation/Rung0_Substrate/FiniteTempEP.lean` directly. The finite-temperature
equilibrium-propagation capstone is:

```lean
-- FiniteTempEP.lean:67  (the section variable, governs every theorem in the file)
variable {ι : Type*} [Fintype ι] [Nonempty ι]

-- FiniteTempEP.lean:206  (the capstone)
theorem finiteTempEP (β : ℝ) (u : ℝ → ι → ℝ) (u' L : ι → ℝ) (K₀ : ℝ)
    (hu : ∀ i, HasDerivAt (fun K => u K i) (u' i) K₀) :
    HasDerivAt (fun K => gibbsMeanOf β (u K) L)
      (-(deriv (fun lam => gibbsMeanOf β (fun i => u K₀ i - lam * L i) u') 0)) K₀
```

**Confirmation of the three things the tier turns on:**

1. **What is the config type `ι`?** An **arbitrary** `Type*` carrying only `[Fintype ι] [Nonempty ι]`
   (`FiniteTempEP.lean:67`). It is *finite and inhabited* and nothing else — no lattice, no graph, no
   band structure, no dimension. The **same** general `ι` governs `gibbsMeanOf` (`:72`), `gibbsCov`
   (`:82`), `gibbsCov_symm` (`:89`), the EP engine `gibbsTilt_hasDerivAt` (`:103`), the score identity
   `gibbsLossGrad_hasDerivAt` (`:150`), and the capstone (`:206`).

2. **What is the energy — is it fully general?** **Yes.** The per-state coherence is `u : ι → ℝ`
   (in the capstone, a `K`-parametrized family `u : ℝ → ι → ℝ`), an **arbitrary real function on the
   config index.** The Gibbs weight is `exp(β · u i)` (`gibbsMeanOf`, `:72-73`). **There is NO XY
   cosine anywhere in the file** — `grep -c "cos" FiniteTempEP.lean` = 0. The header says it plainly:
   `u = −H/K` is *the* per-state coherence "exactly the convention of `GibbsEntropy.lean`"
   (`FiniteTempEP.lean:9`), where `H` is *whatever* energy the substrate has. The cosine XY energy is
   one instance of `H`; the theorem never sees it.

3. **The proof uses only general machinery.** `gibbsTilt_hasDerivAt` is a quotient-rule derivative in
   `λ` on `(∑ A·e^{β(u−λL)})/(∑ e^{β(u−λL)})` (`:103-141`); `gibbsCov_symm` is `ring`
   (`:89-94`); the capstone is `gibbsCov_symm` + the two derivative lemmas (`:210-211`). No property
   of the energy beyond "it is a real function on a finite ensemble" is touched.

**So EP is band-agnostic by construction.** `GibbsEntropy.lean` shares the identical signature
(`variable {ι : Type*} [Fintype ι] [Nonempty ι] (u : ι → ℝ)`, `GibbsEntropy.lean:46`) — the whole
finite-T EP layer is stated on an abstract finite ensemble.

### 1.2 THE ONE-NODE INSTANTIATION — "the multi-band substrate learns by EP"

Because `ι` and `u` are general, the multi-band EP statement is **a specialization of `finiteTempEP`,
not a new theorem.** Take the config index to be band × site and the energy to be the multi-band
coherence. The instantiation has this signature (the multi-band energy `u_mb` is *just another term of
the general type* `ℝ → ι → ℝ`):

```lean
-- SCOPING SIGNATURE (not yet in kernel; a pure instantiation, no new axioms).
-- Config index: K bands over a site set V (both finite, inhabited).
example
    {K V : Type*} [Fintype K] [Fintype V] [Nonempty K] [Nonempty V]
    (β : ℝ)
    (u_mb  : ℝ → (K × V) → ℝ)          -- multi-band per-state coherence u = −H_mb/K_coupling
    (u_mb' L : (K × V) → ℝ) (K₀ : ℝ)
    (hu : ∀ i, HasDerivAt (fun c => u_mb c i) (u_mb' i) K₀) :
    HasDerivAt (fun c => gibbsMeanOf β (u_mb c) L)
      (-(deriv (fun lam => gibbsMeanOf β (fun i => u_mb K₀ i - lam * L i) u_mb') 0)) K₀ :=
  finiteTempEP β u_mb u_mb' L K₀ hu    -- ← literally the general theorem, `ι := K × V`
```

The proof term is `finiteTempEP` applied at `ι := K × V` (mathlib provides `Fintype (K × V)`,
`Nonempty (K × V)` from the factors automatically). **The multi-band substrate learns by EP the moment
you write down its energy `u_mb`** — the two-phase contrast of local thermal averages is the exact loss
gradient, with `∂_K u_mb` in place of `∂_K u`.

**No new axioms.** The instantiation adds nothing to `Lean.collectAxioms` beyond `finiteTempEP`'s own
blessed-three basis: instantiating a universally-quantified theorem at a concrete type introduces no
axiom. `Fintype (K × V)` / `Nonempty (K × V)` are `instance`s (constructive), not axioms.

**Honest scope boundary (inherited verbatim from the parent).** This is *finite-ensemble, exact*.
The multi-band energy `u_mb = −H_mb/K` still presupposes the settled Gibbs state (LT-18 grounds it,
`FiniteTempEP.lean:52-53`); zero-T (β→∞ envelope) and continuum/Langevin remain CARRIED, exactly as
for the single-band statement (`FiniteTempEP.lean:47-53, 203-205`). Multi-band inherits the parent's
scope with no new debt.

**Tier: FREE.** No new theorem, no new axiom. The only thing a real node would add over the `example`
above is a `NodeMeta` record and (if wanted) fixing `H_mb` to the concrete multi-band energy of §2 so
`u_mb` is not left abstract — that concretization is the CHEAP tier's job, and even then the EP node
rides §2 for free.

---

## §2 CHEAP — THE K-UNCOUPLED-BANDS PRODUCT-LIFT (K non-interacting bands = a product of K single-band lattices)

### 2.1 The structural insight: uncoupled multi-band IS `kuramotoEnergy` with a BLOCK-DIAGONAL coupling

The single-band coherence energy is (`Kuramoto.lean:36-37`):

```lean
noncomputable def kuramotoEnergy (φ : EuclideanSpace ℝ (Fin n)) : ℝ :=
  - ∑ i : Fin n, ∑ j : Fin n, K i j * Real.cos (φ i - φ j)
```

for an **arbitrary** coupling `K : Fin n → Fin n → ℝ` (`Kuramoto.lean:31`). Now put `K` bands over a
site set and index configs by band × site. **A coupling that is zero across bands makes the double sum
collapse to a sum over bands of per-band energies** — because every cross-band term carries coefficient
`0·cos(...) = 0`. In symbols, with block-diagonal coupling

```
        K̃((b,i),(b',j)) := if b = b' then K_b i j else 0
        H̃(φ) = −∑_{(b,i),(b',j)} K̃ · cos(φ_{b,i} − φ_{b',j})
              = −∑_b ∑_{i,j} K_b i j · cos(φ_{b,i} − φ_{b,j})
              = ∑_b  H_b(φ^{(b)}).
```

**So the K-uncoupled multi-band substrate is not a new energy — it is `kuramotoEnergy` evaluated at a
block-diagonal coupling matrix.** This is the cheapest possible product-lift: everything proven for
`kuramotoEnergy` at *arbitrary* `K` applies to `K̃` verbatim.

**FREE riders (arbitrary-`K` theorems, so they hold at `K̃` with ZERO new Lean):**

| kernel theorem | file:line | what it gives the uncoupled multi-band substrate |
|---|---|---|
| `kuramoto_continuous` | `Kuramoto.lean:41` | `H̃` continuous |
| `kuramoto_bddBelow` | `Kuramoto.lean:51` | `H̃ ≥ −∑\|K̃\|` — convergence hypothesis automatic |
| `kuramoto_hasGradientAt` | `Kuramoto.lean:79` | `∇H̃ = ∑ K̃ sin(Δφ)(e−e)` at every point |
| `kuramoto_gradientFlow_descent` | `Kuramoto.lean:110` | `dH̃/dt ≤ 0` on the flow |
| `kuramoto_converges_to_PLMs` | `KuramotoFlowGlobal.lean:338` | **UNCONDITIONAL: every ω-limit point of the multi-band flow is phase-locked (`∇H̃ = 0`)** |

The base convergence is the strongest free rider (`KuramotoFlowGlobal.lean:338`, no hypotheses):
`kuramoto_converges_to_PLMs (x) : ∀ y ∈ omegaLimit atTop (kuramotoFlow K) {x}, kuramotoGrad K y = 0`.
Instantiate at `K := K̃`, done.

### 2.2 THE ONE REAL (SMALL) COST — generalize the index from `Fin n` to an arbitrary `Fintype`

**The honest catch.** `kuramotoEnergy` is stated on `EuclideanSpace ℝ (Fin n)` with coupling
`K : Fin n → Fin n → ℝ` (`Kuramoto.lean:31, 36`). The block-diagonal insight wants the index to be
`K_bands × V` (band × site), not `Fin n`. Two cheap routes, pick one:

- **Route A (reindex, no refactor).** Transport through the mathlib bijection
  `finProdFinEquiv : Fin m × Fin n ≃ Fin (m*n)` and the induced `LinearIsometryEquiv` on
  `EuclideanSpace`, taking `n := K·|V|`. Every §2.1 theorem transports along the isometry. Cost: a
  transport lemma per theorem (mechanical; `LinearIsometryEquiv` conjugation preserves gradient/flow).
- **Route B (generalize the index — cleaner, rung-clean).** Generalize `kuramotoEnergy`'s index from
  `Fin n` to an arbitrary `[Fintype V] [DecidableEq V]`:

  ```lean
  -- CHEAP generalization (proposed rung-clean sibling of Kuramoto.lean).
  variable {V : Type*} [Fintype V] [DecidableEq V] (K : V → V → ℝ)
  noncomputable def kuramotoEnergyOn (φ : EuclideanSpace ℝ V) : ℝ :=
    - ∑ i : V, ∑ j : V, K i j * Real.cos (φ i - φ j)
  ```

  Every proof in `Kuramoto.lean` uses only `Fintype`-generic facts — `Finset.sum` lemmas,
  `Real.continuous_cos`, `Real.abs_cos_le_one`, `PiLp.hasFDerivAt_apply`, `EuclideanSpace.proj`,
  `EuclideanSpace.single` (`Kuramoto.lean:43-45, 56-62, 88-98`) — **none of which is `Fin n`-specific**
  (they hold for `EuclideanSpace ℝ V` at any `Fintype V` with `DecidableEq`). The Flow-construction
  chain in `KuramotoFlowGlobal.lean` (global existence via Picard–Lindelöf, group law) is the part
  most likely to name `Fin n` in its ODE plumbing — **flag: audit `KuramotoFlowGlobal.lean` for
  `Fin n`-specific instances before committing to Route B for the *convergence* rider**; the energy /
  gradient / descent riders (`Kuramoto.lean`) generalize cleanly.

**mathlib product machinery for the block-diagonal instantiation:**
`Fintype.sum_prod_type` / `Finset.sum_product` (split `∑_{(b,i),(b',j)}` into band-diagonal + cross);
`Finset.sum_eq_zero` (the cross terms vanish, `K̃ = 0`); `Fintype (K × V)` / `Nonempty (K × V)` instances
(free); `EuclideanSpace ℝ (K × V)` as the product torus; `finProdFinEquiv` + `LinearIsometryEquiv`
(Route A) or the `Fintype V` generalization (Route B).

### 2.3 THE PRODUCT-LIFT LEMMA SHAPE — energy = sum over bands, each factor inherits its theorem

The lemma that *states* the product structure (the thing worth a node, over and above the free riders)
is the **factorization** `H̃ = ∑_b H_b`, plus its two immediate corollaries — critical-set and
Gibbs-measure factorization. Signatures (on `kuramotoEnergyOn`, Route B; `bandProj b` restricts a
`K×V`-config to band `b`'s `V`-config):

```lean
-- (L1) ENERGY FACTORIZATION — the core product-lift.
theorem kuramotoEnergyOn_blockDiag_eq_sum
    {Kb : Kbands → V → V → ℝ} (φ : EuclideanSpace ℝ (Kbands × V)) :
    kuramotoEnergyOn (blockDiag Kb) φ = ∑ b : Kbands, kuramotoEnergyOn (Kb b) (bandProj b φ)
-- proof: Fintype.sum_prod_type + Finset.sum_eq_zero on the off-diagonal (b ≠ b') terms.  CHEAP.

-- (L2) CRITICAL-SET FACTORIZATION — PLMs of the product = product of per-band PLMs.
theorem kuramotoGradOn_blockDiag_eq_zero_iff
    {Kb : Kbands → V → V → ℝ} (φ : EuclideanSpace ℝ (Kbands × V)) :
    kuramotoGradOn (blockDiag Kb) φ = 0 ↔ ∀ b, kuramotoGradOn (Kb b) (bandProj b φ) = 0
-- proof: ∇ of a sum-over-blocks is block-diagonal (each e_{(b,i)} component sees only band b).  CHEAP.

-- (L3) GIBBS-MEASURE / QLRO PRODUCT-LIFT — the statistical factorization.
--   The uncoupled Gibbs measure factorizes across bands (energy is a sum ⇒ weight is a product),
--   so each band's two-point function equals the single-band one, and the McBryan–Spencer QLRO
--   upper bound (McBryanSpencer.lean:mcbryan_spencer_two_point_bound) applies PER BAND unchanged.
--   In kernel terms: apply the single-band MS bound to band b's own finite bond set E_b.
```

**Why each single-band theorem inherits componentwise.** This is the content of "K non-interacting
bands = a product of K single-band lattices":

- **QLRO (McBryan–Spencer).** `McBryanSpencer.lean` proves the finite-volume XY two-point bound for the
  cosine model `H = −K·Σ_E cos(Δθ)` on **any finite bond set `E`, `K` a free real** (`McBryanSpencer.lean`
  header, model-scope paragraph: *"`K` is a FREE real throughout: no `2/π` is assumed anywhere"*). For
  uncoupled bands the a-priori product (Haar) measure factorizes across bands, so band `b`'s two-point
  function is *exactly* the single-band object on `E_b`; the MS bound applies to `E_b` **by instantiation
  — no product machinery, no re-proof.** The lift is: run the existing theorem on each band's bond set.
- **Criticality / R₀ per band.** `R0_two_div_pi_bound` (`R0Interval.lean`, node `node_R0_value`,
  `R0Interval.lean:319-324`) pins `R₀(2/π) = 0.30320246` as a *value bound* independent of any lattice —
  it is a statement about the Bessel mean-resultant at the imported jump value. For uncoupled bands each
  band is at its own operating point `K_b`; band `b`'s critical coherence is `R₀(K_b)` componentwise,
  the single-band value applied per band. Nothing couples the bands' stiffnesses, so the per-band R₀ is
  the single-band R₀ verbatim.
- **NPD / addressing.** `splits_of_cut` (`NestedDepth.lean:176`) already delivers the multi-band tier-0
  statement for free: **band membership is a two-part (K-part) label that no uncoupled bond crosses**
  (`hcut : ∀ i j, adj i j → (P i ↔ P j)` with `P := "in band b"`), so *the coherence graph splits along
  band boundaries at every τ* — the uncoupled bands are exactly the disjoint-union case
  `NestedDepth.lean:171-186`. The NPD instrument sees K uncoupled bands as K separate components at the
  top level; no new Lean.

**Cost estimate (CHEAP, honest).** L1 is `Fintype.sum_prod_type` + `Finset.sum_eq_zero` (a few lines).
L2 is the gradient block-decomposition (rides `kuramoto_hasGradientAt`'s structure). L3 is *instantiation
of MS per band* plus (if the joint measure-factorization statement is wanted as a node) a product-measure
lemma. The index generalization (§2.2) is the one genuine refactor; on Route B it is mechanical for the
energy/gradient/descent riders and needs a `Fin n`-instance audit for the Flow rider. **No new axioms**
— all rides the blessed three. **Net new nodes: ~2–4** (energy factorization, critical-set factorization,
the per-band QLRO instantiation, and optionally the generalized `kuramotoEnergyOn`).

---

## §3 DEEP — WHAT CROSS-BAND COUPLING BREAKS (the energy is no longer a product)

With genuine cross-band terms the block-diagonal structure is gone and the product-lift **fails at the
factorization step**. Two sub-cases, tiered separately because they differ sharply.

### 3.1 The 1:1 cross-band case (`cos(φ_{b,i} − φ_{b',j})`) — still `kuramotoEnergy`, convergence SURVIVES

If the cross-band coupling is an ordinary **phase-difference** cosine `−K_x cos(φ_{b,i} − φ_{b',j})`
(coefficient 1:1, e.g. a cross-band bond in the prereg's *bond-graph* M2 flattening,
`MULTIBAND_PREREG_2026-07-08.md:193-209`), then the FULL coupled energy is *still* `kuramotoEnergy` with
a coupling matrix that now has **nonzero off-diagonal (cross-band) entries**. So:

- **SURVIVES verbatim:** `kuramoto_continuous`, `kuramoto_bddBelow`, `kuramoto_hasGradientAt`,
  `kuramoto_gradientFlow_descent`, `kuramoto_converges_to_PLMs` — all are arbitrary-`K` theorems and do
  not care whether `K` is block-diagonal. **Convergence-to-PLMs holds for 1:1-coupled multi-band with
  zero new Lean.** (Tier: FREE, same as §2.1 — the coupling matrix is just less sparse.)
- **BREAKS:** the *product-lift* L1–L3 (§2.3). The energy is no longer `∑_b H_b`; the Gibbs measure no
  longer factorizes; per-band QLRO/R₀ are **not** the single-band objects (the bands' stiffnesses are
  now coupled). See §3.3.

### 3.2 The n:m CFC case (`cos(n·φ_b − m·φ_{b'} − ψ)`) — a NEW energy; convergence is DERIVED-NEEDED (bounded work)

The prereg's *value-transform* channel (Q2) uses the theta–gamma **cross-frequency** form
`K_x·cos(n·θ^{(a)} − m·θ^{(b)} − φ)` with `(n,m)=(2,1)` (`MULTIBAND_PREREG_2026-07-08.md:113-120,
216-221`). This is **NOT** `kuramotoEnergy`: the argument is `n·θ − m·θ′ − ψ`, a *harmonic* combination,
not a phase difference `θ_i − θ_j`. Consequences for the kernel:

- **`kuramotoEnergy` does NOT cover it.** `kuramotoEnergy` is specifically `∑ K_ij cos(φ_i − φ_j)`
  (`Kuramoto.lean:37`). The n:m term is a different function of the phases; the whole `Kuramoto.lean`
  layer must be **re-derived for the harmonic energy** `H_nm = −∑ K_x cos(n φ_b − m φ_{b'} − ψ)`.
- **What is still cheap:** `bddBelow` stays automatic (`cos ≤ 1` gives `H_nm ≥ −∑|K_x|`, the same
  argument as `Kuramoto.lean:51-62`); continuity is trivial (same shape as `:41-45`). The abstract
  LaSalle machinery (`Ascent.lean` + `LaSalle.lean`) is stated for **any** Lyapunov `H`
  (`Kuramoto.lean:6-8` header: *"gradient flow ⇒ ω-limit ⊆ {∇H=0} for ANY Lyapunov H"*), so it fires the
  moment `H_nm` gets its three discharge lemmas.
- **What is real work:** `hasGradientAt` for `H_nm`. The gradient of the n:m term is
  `(∇H_nm)_{(b,i)} = n·K_x sin(n φ_{b,i} − m φ_{b',i} − ψ)` (and `−m·K_x sin(...)` on the `b'` component)
  — a **new** derivative computation (the `HasFDerivAt` chain must carry the `n·`/`m·` chain-rule
  factors, unlike the clean `e_i − e_j` of `Kuramoto.lean:69-104`). Plus the Flow construction for the
  new field. **Tier: DERIVED-NEEDED, but bounded** — it is "redo `Kuramoto.lean`'s three lemmas +
  `KuramotoFlowGlobal`'s Flow for a harmonic energy," a known-shape effort, not open mathematics. Est.:
  a focused rung-clean file, on the order of the original Kuramoto instantiation.
- **The degeneracy caveat is physical, not Lean:** the `m>1` sub-harmonic `m`-fold degeneracy (the
  prereg picks `m=1` to avoid it, `MULTIBAND_PREREG_2026-07-08.md:220`) means the critical set of `H_nm`
  is *larger* (m distinct minima per bond) — the kernel would faithfully report `∇H_nm = 0` on all of
  them; interpreting them is the physics layer's job.

### 3.3 THE PRODUCT-LIFT'S DEATH — which single-band theorems DO NOT survive coupling (DERIVATION-NEEDED / IMPORT-NEEDED)

This is the honest heart of the DEEP tier. With any genuine cross-band coupling (1:1 §3.1 or n:m §3.2)
the energy is **not a product**, so the statistical factorization L3 fails and the per-band universality
statements are no longer the single-band ones:

| single-band theorem | survives coupling? | why |
|---|---|---|
| convergence-to-PLMs (`kuramoto_converges_to_PLMs`) | **YES** (1:1 verbatim; n:m after re-derivation §3.2) | it is a statement about `∇H=0` for the *joint* energy; makes no product assumption |
| `bddBelow`, `continuous` | **YES** | `cos ≤ 1` and continuity hold for the joint energy |
| energy factorization (L1) | **NO** | `H ≠ ∑_b H_b` once cross terms are nonzero |
| critical-set factorization (L2) | **NO** | joint PLMs couple the bands' phases |
| **QLRO per band (McBryan–Spencer, L3)** | **NO — DERIVATION-NEEDED** | MS's complex-translation contour shift is native to the single-band cosine measure (`McBryanSpencer.lean` header); the coupled Gibbs measure does not factorize, so band `b`'s two-point function is not the single-band object and MS does not apply per band. A **joint** contour shift over the coupled measure is new math. |
| **R₀ / universal jump per band** | **NO — DERIVATION-NEEDED** | the cross-coupling *renormalizes the effective stiffness*; the two bands' BKT transitions can **merge**, and the per-band jump value is no longer `R₀(K_b)`. The Nelson–Kosterlitz `K_R(T_c)=2/π` (already CONDITIONAL/IMPORTED in the kernel, `NelsonKosterlitz`) is a single-stiffness statement; a two-stiffness version is not in hand. |

**The physics class, cited honestly (IMPORT-NEEDED, not on disk).** Two XY/clock copies coupled by a
cross term is the **Ashkin–Teller universality class** (two coupled Ising/XY copies with a four-spin /
cross-band interaction). Its established phenomenology — a **line of critical points with continuously
varying exponents**, and the two per-copy BKT transitions that can **split or merge** as the cross
coupling grows — is standard statistical-mechanics knowledge, but it is **NOT yet imported into this
repo with a verified citation**, and I will not attribute it to any on-disk file I have not read (the
integrity scar). The kernel obligation it names is concrete:

> **THE COUPLED-BAND PHASE-DIAGRAM / EDGE-LAW-ON-TWO-STIFFNESSES OBLIGATION (DERIVATION-NEEDED).**
> The single-band Edge Law pins one stiffness at one BKT point (`R₀(2/π)`). The coupled two-band
> substrate has **two** stiffnesses `(K_b, K_x)` and a two-parameter phase diagram; the obligation is
> (i) the coupled-band **BKT-merge criterion** (when do the two per-band transitions become one), and
> (ii) the **Edge Law on two stiffnesses** — the coupled analog of `R₀(K)` giving the joint critical
> manifold. Both require importing the Ashkin–Teller / coupled-XY renormalization-group treatment with
> a proper literature citation, then a foundation-grade derivation. **This is real, open work — not a
> cheap lift.**

**Contact with the live prereg.** The prereg's Q2 (`CROSS-BAND-TRANSFORM-WORKS` / `NO-TRANSFORM` /
`TRIVIAL-COPY`, `MULTIBAND_PREREG_2026-07-08.md:124-126`) tests exactly the n:m channel of §3.2, and its
reported-only `Φ(K,ρ)` sign law (`§4`, `NPD_BAND_CAPACITY_2026-07-08.md §2.4`) is a *derived-here*
statistical model of the coupled-noise structure — **not** a kernel theorem, and it should stay tiered
`DERIVED / CONJECTURE-ours` until the coupled-band derivation above lands. A Q2 `WORKS` verdict tonight
would make §3.2 (the harmonic-energy convergence re-derivation) and §3.3 (the coupled phase diagram)
the load-bearing next kernel targets; a `NO-TRANSFORM` verdict leaves the DEEP tier dormant and only
§1–§2 (FREE + CHEAP) standing.

---

## §4 THE TIERED CHECKLIST (ready to pull the trigger on)

| # | obligation | tier | Lean signature / cost | new axioms? |
|---|---|---|---|---|
| **F1** | multi-band substrate learns by EP | **FREE** | `finiteTempEP` at `ι := K × V` (the `example` in §1.2); a pure instantiation | **none** |
| **C1** | generalize `kuramotoEnergy` index `Fin n → Fintype V` | **CHEAP** | `kuramotoEnergyOn` (§2.2 Route B); mechanical for energy/grad/descent; **audit `KuramotoFlowGlobal` for `Fin n` instances** before generalizing the Flow rider | none |
| **C2** | uncoupled multi-band convergence-to-PLMs | **FREE** (rides C1 or reindex) | `kuramoto_converges_to_PLMs` at `K := blockDiag Kb` (`KuramotoFlowGlobal.lean:338`) | none |
| **C3** | energy factorization `H̃ = ∑_b H_b` | **CHEAP** | `kuramotoEnergyOn_blockDiag_eq_sum` (§2.3 L1); `Fintype.sum_prod_type` + `Finset.sum_eq_zero` | none |
| **C4** | critical-set factorization (PLMs factor) | **CHEAP** | `kuramotoGradOn_blockDiag_eq_zero_iff` (§2.3 L2) | none |
| **C5** | QLRO per band (MS applied per band) | **CHEAP** (instantiation) | run `mcbryan_spencer_two_point_bound` on each band's bond set `E_b`; L3 measure-factorization if the joint node is wanted | none |
| **C6** | NPD splits along band boundaries | **FREE** | `splits_of_cut` with `P := "in band b"` (`NestedDepth.lean:176`) | none |
| **D1** | n:m cross-band energy convergence | **DERIVED-NEEDED** (bounded) | re-derive `Kuramoto.lean`'s 3 lemmas + Flow for `H_nm = −∑ K_x cos(nφ−mφ′−ψ)`; `bddBelow`/continuity cheap, `hasGradientAt` (chain-rule `n·`,`m·`) + Flow are real work | none (rides blessed-three once written) |
| **D2** | QLRO / R₀ under cross-coupling | **DERIVATION-NEEDED** | joint contour shift for MS; per-band jump renormalized — no single-band lift | — |
| **D3** | coupled-band phase diagram / Edge-Law-on-two-stiffnesses | **DERIVATION-NEEDED + IMPORT-NEEDED** | Ashkin–Teller / coupled-XY RG (BKT-merge criterion + two-stiffness critical manifold); import with proper citation, then derive | — |

**Bottom line.** FREE tier (F1, C2, C6): multi-band EP + uncoupled convergence + band-boundary NPD are
**already in the kernel by instantiation** — no new theorem, no new axiom. CHEAP tier (C1, C3–C5): the
product-lift is a handful of elementary nodes on `Fintype.sum_prod_type` + the arbitrary-`K` Kuramoto
theorems + per-band MS, the one real cost being the mechanical `Fin n → Fintype V` generalization (with
a Flow-instance audit). DEEP tier (D1–D3): cross-band coupling **breaks the product** — 1:1 keeps
convergence free but n:m needs a bounded energy re-derivation (D1), and QLRO/R₀/phase-diagram are
genuinely open (D2, D3), the Ashkin–Teller obligation that must be imported and derived, not lifted.
The register cross-check (§0) confirms none of this exists yet: multi-band is a clean kernel slate.

---

## §5 PROVENANCE / CITATION-VERIFICATION LOG (every Lean/doc anchor opened on disk this session)

| citation | file:line | claim used | verified |
|---|---|---|---|
| general config type `ι`, no cosine | `FiniteTempEP.lean:67` (variable), `:206` (capstone), `grep cos`=0 | EP quantifies over arbitrary `[Fintype ι][Nonempty ι]`, energy `u:ι→ℝ` fully general | ✓ read |
| EP engine / score / capstone | `FiniteTempEP.lean:103, 150, 206` | the three EP faces on general `ι` | ✓ read |
| GibbsEntropy general ensemble | `GibbsEntropy.lean:46` | `variable {ι}[Fintype][Nonempty](u:ι→ℝ)` | ✓ read |
| single-band energy, arbitrary `K` | `Kuramoto.lean:31, 36-37` | `kuramotoEnergy = −∑ K_ij cos(φ_i−φ_j)`, `K` arbitrary | ✓ read |
| continuity / bddBelow / gradient / descent | `Kuramoto.lean:41, 51, 79, 110` | the four arbitrary-`K` riders | ✓ read |
| unconditional convergence-to-PLMs | `KuramotoFlowGlobal.lean:338` | `∀ y ∈ ω-limit, kuramotoGrad K y = 0`, no hypotheses | ✓ read |
| NPD disjoint-union / band-cut | `NestedDepth.lean:176` (`splits_of_cut`), `:138` (`not_splits_of_coherent`) | uncrossed two-part label ⇒ splits at every τ | ✓ read |
| MS QLRO, cosine model, `K` free real | `McBryanSpencer.lean` header (model-scope ¶) | finite-volume XY two-point bound, no `2/π` assumed, per finite bond set | ✓ read |
| R₀ value bound | `R0Interval.lean:319-324` (`node_R0_value`, `R0_two_div_pi_bound`) | `R₀(2/π)=0.30320246` value bound, lattice-independent | ✓ read |
| register: no multi-band LT | `theorem_registry.yaml:3410-3432` (LT-185 = finite-size scaling); `REGISTER_TRIAGE:36,48` (band = noise/annealing) | multi-band absent from the registry | ✓ read |
| engine multi-band tag (drift) | `MULTIBAND_PREREG_2026-07-08.md:44-48` (cites `metal_transformer.rs:314`) | "Multi-band … LT-185 Tier 2" — mislabel | ✓ read |
| prereg Q1/Q2, n:m CFC form | `MULTIBAND_PREREG_2026-07-08.md:71-126, 193-221` | matched-DOF capacity + `cos(nθ−mθ′−ψ)` value-transform | ✓ read |
| Φ(K,ρ) sign law (DERIVED-here, not kernel) | `NPD_BAND_CAPACITY_2026-07-08.md §2.4` | matched-DOF sign law, tiered DERIVED/CONJECTURE | ✓ read |
| generation = binding iterated (frame) | `GENERATION_AS_ROLLING_RELAXATION_2026-07-08.md §3` | rolling clamped relaxation context | ✓ read |
| node count | `generated/registry.yaml` (124) | kernel at 124 nodes, gate green | ✓ read |

*Nothing above is claimed proven beyond what the cited kernel nodes already carry. F1/C2/C6 are pure
instantiations of existing PROVEN-KERNEL theorems; C1/C3–C5 are CHEAP new Lean flagged with signatures;
D1–D3 are honestly flagged DERIVED/DERIVATION-NEEDED/IMPORT-NEEDED real work. No lake was run, no kernel
file edited, no registry touched, no git commit made — this document is scoping only.*
