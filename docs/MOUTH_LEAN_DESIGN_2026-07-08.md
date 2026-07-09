# THE MOUTH IN LEAN — DESIGN (T2 EP-ENERGY-GENERAL + T3 WTA-IS-GRADIENT)

*2026-07-08 · R-track Lean DESIGN doc (NO lake run, NO kernel edit, NO registry touch, NO git add/commit —
`foundation/` is a nested repo, the orchestrator commits). This is a read-only design: every Lean object
is opened on disk this session and cited `file:line` before being leaned on (INTEGRITY SCAR). Kernel at
**143 nodes** (`generated/registry.yaml`, gate green; HEAD `234cf4e`, `Cancellation.lean` landed). This
file is the Lean-level companion to the prose `docs/MOUTH_AS_LATTICE_2026-07-08.md`: where that doc argues
the Mouth is "more lattice", this doc states the exact Lean signatures, says which hypotheses each
obligation must discharge, and tiers every leg honestly against the standing frontiers.*

**Tier legend (house style; never round up; a null is a result).**
`PROVEN-KERNEL` [in the Lean kernel now, blessed-three basis `{propext, Classical.choice, Quot.sound}`,
no `sorry`] · `FREE` [a pure instantiation of an existing kernel theorem — no new theorem, no new axiom] ·
`CHEAP` [elementary new Lean on existing mathlib machinery, signature given] · `MED` [real but bounded new
Lean, known shape] · `DERIVED` [algebra shown here, not yet Lean] · `OPEN` [rides a standing frontier —
named, not costed] · `CARRIED` [imported/published].

**Anti-circularity, asserted up front and checked at the end (§5).** No derived canon VALUE (`R₀`, `2/π`,
`α`, `K_BKT`, …) appears in any hypothesis binder of any signature below. Every obligation is a structural
fact about `exp(β·u)` or sums of cosines, carrying no constant.

---

## T2 — EP-ENERGY-GENERAL: `finiteTempEP` IS architecture-agnostic, and the readout layer rides it FREE

### T2.0 VERIFICATION — I read `FiniteTempEP.lean` in full this session. What `finiteTempEP` actually is.

`finiteTempEP` (`Foundation/Rung0_Substrate/FiniteTempEP.lean:206-211`), verbatim:

```lean
-- section variable governing the WHOLE file (FiniteTempEP.lean:67)
variable {ι : Type*} [Fintype ι] [Nonempty ι]

-- the capstone (FiniteTempEP.lean:206)
theorem finiteTempEP (β : ℝ) (u : ℝ → ι → ℝ) (u' L : ι → ℝ) (K₀ : ℝ)
    (hu : ∀ i, HasDerivAt (fun K => u K i) (u' i) K₀) :
    HasDerivAt (fun K => gibbsMeanOf β (u K) L)
      (-(deriv (fun lam => gibbsMeanOf β (fun i => u K₀ i - lam * L i) u') 0)) K₀ := by
  rw [(gibbsTilt_hasDerivAt β (u K₀) L u').deriv, neg_neg, gibbsCov_symm]
  exact gibbsLossGrad_hasDerivAt β u u' L K₀ hu
```

**Is it genuinely general — no cosine, no XY structure? YES, confirmed on disk.**

1. **Config type `ι`.** An arbitrary `Type*` carrying ONLY `[Fintype ι] [Nonempty ι]` (`:67`) — finite and
   inhabited, nothing else. No lattice, no graph, no torus, no dimension, no band. The *same* general `ι`
   governs `gibbsMeanOf` (`:72`), `gibbsCov` (`:82`), `gibbsCov_symm` (`:89`), the EP engine
   `gibbsTilt_hasDerivAt` (`:103`), the score identity `gibbsLossGrad_hasDerivAt` (`:150`), and the capstone
   (`:206`).
2. **Energy.** Fully general: `u : ℝ → ι → ℝ`, an arbitrary `K`-parametrized real function on the config
   index; the Gibbs weight is `exp(β·u i)` (`gibbsMeanOf`, `:72-73`). **There is no `cos` in the code** —
   the only `cos`/`sin` strings in the file (`:44, 143, 147, 196, 221`) are docstring references to the
   "score identity", never `Real.cos`; the actual proofs touch only `Real.exp` (`:107, 110, 116, …`). The
   header says it plainly: `u = −H/K` for *whatever* energy `H` the substrate has (`:9`); the XY cosine is
   one instance of `H` and the theorem never sees it.
3. **Proof uses only general machinery.** `gibbsTilt_hasDerivAt` is a quotient-rule derivative in `λ` on
   `(∑ A·e^{β(u−λL)})/(∑ e^{β(u−λL)})` (`:103-141`); `gibbsCov_symm` is `ring` (`:89-94`); the capstone is
   `gibbsCov_symm` + the two derivative lemmas (`:210-211`). No property of the energy beyond "real function
   on a finite ensemble" is used.

### T2.1 THE EXACT HYPOTHESES of `finiteTempEP` (the complete list — nothing hidden)

| slot | type | what it is | any hidden precondition? |
|---|---|---|---|
| `[Fintype ι]` | instance | the ensemble is FINITE | — (auto for products, sums) |
| `[Nonempty ι]` | instance | the ensemble is inhabited (partition fn `> 0`) | — |
| `β` | `ℝ` | inverse temperature | **NONE — any real. No `β > 0`, no `β ≠ 0`.** |
| `u` | `ℝ → ι → ℝ` | `K`-parametrized per-state coherence `−H/K` | fully general |
| `u'` | `ι → ℝ` | `∂_K u` at `K₀` | supplied by `hu` |
| `L` | `ι → ℝ` | per-state task loss (K-INDEPENDENT) | must not depend on `K` (baked into the statement shape, not a side hypothesis) |
| `K₀` | `ℝ` | the coupling being trained | — |
| `hu` | `∀ i, HasDerivAt (fun K => u K i) (u' i) K₀` | **THE ONLY REAL HYPOTHESIS**: `u` is differentiable in `K` at `K₀`, per state, with derivative `u'` | this is *all* the readout energy must discharge |

**What is NOT among the hypotheses (and this matters for the honest check, T2.4):**
- **No symmetric-nudge hypothesis.** The nudge is the one-sided tilt `u ↦ u − λ·L`; symmetry is not assumed
  — it is *automatic* because the statement is a two-sided derivative at `λ = 0` (`deriv … 0`,
  `gibbsTilt_hasDerivAt`, `:103-105`). (Contrast the *estimator*: the finite-`λ` two-phase contrast has
  `O(λ)` one-sided bias, `O(λ²)` symmetric — a doc-note at `:195-201`, not a theorem hypothesis.)
- **No nondegeneracy / isolated-minimum hypothesis.** The Gibbs ensemble is taken as the settled state *by
  hypothesis* (LT-18 grounds it physically, header `:52-53`); `finiteTempEP` says nothing about fixed-point
  convergence. This is GAP 3 of the ledger, and it is deliberately *untouched* by the file (header `:52-53`
  is explicit: "nothing below depends on fixed-point nondegeneracy"). **The theorem is a statement about
  Gibbs averages, not about the dynamics that reach them.** Load-bearing for T2.4.
- **No β-sign, no ensemble-shape, no graph.** Genuinely architecture-agnostic.

### T2.2 THE ONE-NODE READOUT INSTANTIATION — exact Lean signature, FREE tier

Set the config index to the JOINT microstate type — substrate sites ⊕ output oscillators — and let the
trained coupling be one Mouth bond `J_{a,r}` (readout site `r` → output oscillator `a`). Because `ι` and
`u` are general, the readout EP statement is a **specialization of `finiteTempEP`, not a new theorem.**

```lean
-- SCOPING SIGNATURE (design; not yet in kernel). A pure instantiation of finiteTempEP.
-- JointCfg = a Fintype enumerating discretized joint settle-states (substrate ⊕ output oscillators).
example
    {JointCfg : Type*} [Fintype JointCfg] [Nonempty JointCfg]
    (β  : ℝ)
    (u  : ℝ → JointCfg → ℝ)      -- joint coherence u = −H_joint/K_coupling, with the (a,r) output bond = J
    (u' L : JointCfg → ℝ) (J₀ : ℝ)
    (hu : ∀ c, HasDerivAt (fun J => u J c) (u' c) J₀) :
    HasDerivAt (fun J => gibbsMeanOf β (u J) L)
      (-(deriv (fun lam => gibbsMeanOf β (fun c => u J₀ c - lam * L c) u') 0)) J₀ :=
  finiteTempEP β u u' L J₀ hu          -- ← literally the general theorem at ι := JointCfg
```

The proof term is `finiteTempEP` applied at `ι := JointCfg`. **The Mouth learns by EP the moment you write
down its energy `u`** — the two-phase contrast of local thermal averages of `∂_J u` is the exact loss
gradient in the readout coupling `J_{a,r}`, identical rule to the substrate.

**Node record it would carry** (pattern `node_finiteTempEP`, `FiniteTempEP.lean:228-231`):

```lean
def node_mouthCouplingEP : NodeMeta :=
  { decl := ``finiteTempEP, rung := 0, kind := .proven,
    title := "Mouth-coupling EP: finiteTempEP at ι = joint (substrate ⊕ output-oscillator) microstates, "
           ++ "K = a substrate→output bond J_{a,r}, u' = ∂_J u = cos(ψ_a − θ_r − δ). The two-phase "
           ++ "contrast trains the readout couplings by the SAME rule as the substrate; finiteTempEP "
           ++ "bakes in NO cosine, so the output layer is covered generically.",
    paper := "docs/MOUTH_LEAN_DESIGN_2026-07-08.md T2; FiniteTempEP.lean:206 (general ι, general u)" }
```

Note the record re-uses `decl := ``finiteTempEP` — there is no new declaration to certify; the node is a
metadata pointer to the existing capstone applied at a new type. (If a distinct `theorem` is wanted for the
registry, wrap the `example` as `theorem mouthCouplingEP … := finiteTempEP …`; it still adds no axiom.)

### T2.3 WHICH HYPOTHESES THE READOUT-LAYER ENERGY MUST DISCHARGE — and how

The instantiation demands exactly **three** things of the Mouth, all cheap:

- **`[Fintype JointCfg]`, `[Nonempty JointCfg]`** — DISCHARGED FREE. If the substrate config is a Fintype
  (it is, in the finite-ensemble EP scope) and the output oscillators are a finite labeled alphabet
  (`A` symbols, always exogenous), the joint type is a product/sum of Fintypes; mathlib supplies both
  instances constructively (no axiom). This is the *same* finite-ensemble discretization the substrate EP
  already lives in — **the Mouth inherits the parent's scope with no new debt.**
- **`hu : ∀ c, HasDerivAt (fun J => u J c) (u' c) J₀`** — DISCHARGED CHEAP, and *more* cheaply than the
  substrate. The output bond enters the joint energy ADDITIVELY and LINEARLY in `J`:
  `H_joint = H_substrate − J·cos(ψ_a − θ_r − δ_{a,r}) + (terms free of J)`, so
  `u J c = u J₀ c + (J − J₀)·(cos(ψ_a(c) − θ_r(c) − δ)/K_coupling)`, i.e. `u` is AFFINE in `J`. Then
  `HasDerivAt (fun J => u J c) (u' c) J₀` with `u' c = cos(ψ_a(c) − θ_r(c) − δ)/K_coupling` is a one-line
  discharge — `(hasDerivAt_id J₀).const_mul _ |>.const_add _`, the affine-derivative combinator. (The
  substrate's own `hu` is discharged by `kuramoto_hasGradientAt`, `Kuramoto.lean:79`; the readout's is
  strictly easier because a *single* bond is linear, whereas the substrate differentiates the full field.)
  **Crucially, `finiteTempEP` needs only differentiability of `u` in `J` — NOT cosineness** — so even a
  NON-cosine output bond (e.g. the WTA lateral-inhibition term of T3) is EP-trainable by this same node.

**No new axioms.** Instantiating a universally-quantified theorem at a concrete type introduces nothing
beyond `finiteTempEP`'s blessed-three basis; `Fintype`/`Nonempty` on the joint type are `instance`s, not
axioms. Tier of T2.2: **FREE** (the node is a metadata record + the trivial `hu` discharge).

### T2.4 HONEST CHECK — is "EP is architecture-agnostic ⇒ the mouth is free" LICENSED? PARTIALLY.

The claim splits into a STATIC half (licensed, free) and a DYNAMICAL half (NOT free — inherited, and for
the Mouth arguably *worse*). Stating both plainly, because the free-lunch reading quietly smuggles the
dynamical precondition.

**LICENSED (the static gradient identity).** At the level `finiteTempEP` operates — an identity between
Gibbs averages — the Mouth coupling `J_{a,r}` is trained by the identical two-phase rule with ZERO new
theorem and ZERO new axiom. This half is genuinely free (T2.2).

**NOT silently licensed — three preconditions the free-lunch reading hides:**

1. **GAP 3 (fixed-point convergence) — the trajectory half is OPEN, and the Mouth makes it WORSE, not
   free.** `finiteTempEP` takes the Gibbs ensemble AS the settled state; it proves nothing about the free
   phase actually *reaching* it. For the two-phase estimator to compute what the theorem states, the free
   settle must land in the intended ensemble / isolated minimum. That is EP_GAP_LEDGER GAP 3
   (`EP_GAP_LEDGER_2026-07-03.md:64-90`): the STATE half is a theorem under the coherence+grounding check
   (`GroundedLaplacian.lean`), but the **TRAJECTORY half — convergence-to-WHICH-attractor — stays OPEN**
   ("nothing proven selects a coherent minimum over a saddle", `:78-79`). The Mouth does not obviously
   satisfy this: **the WTA output layer has MULTIPLE basins by construction (one per symbol, T3.3), so its
   free-phase settle is *more* exposed to landing in the wrong basin than the substrate's single
   high-coherence branch.** So "the mouth is free" is licensed for the gradient *value*, but the dynamical
   precondition that makes that value the thing the rig computes is inherited AND aggravated — not free.
   The honest downstream label: "(GAP-3: the readout settle must pass the coherence gate / land in the
   winner basin — same open trajectory question as the substrate, sharper here because WTA is multi-basin)".

2. **GAP 1 (symmetry) — EP trains the MAGNITUDE, not the phase-offset.** The readout coupling is complex,
   `c_{a,r} = J_{a,r} e^{i δ_{a,r}}` — magnitude + phase-twist. By the cancellation theorem
   (`Cancellation.lean`: `kuramotoEnergy_eq_symPart` `:129`, `kuramotoGrad_eq_symPart` `:175`), only the
   SYMMETRIC part of a coupling enters a cosine energy or its force; the antisymmetric/phase part cancels
   identically. So the **magnitude `J_{a,r}`** (a symmetric coherence bond) is the EP-trainable slot
   `finiteTempEP` covers, while the **phase-offset `δ_{a,r}`** (the rotation that aligns the readout to
   `M·c_v`, the whole content of the `78863ea` verdict) is a STATIC gauge, fit once and frozen, OUTSIDE EP.
   `finiteTempEP` itself is δ-agnostic (it only needs `u` differentiable in `J`), but the *practical* "the
   mouth is free" over-reads: EP hands you the magnitudes for free; it does NOT hand you the discriminating
   rotation `δ`, which must still be fit (`~2N_R·A` trained DOF the physics does not derive). **"The mouth
   is free" is at best half-true: free in the magnitude, fit in the phase.**

3. **Finite-ensemble discretization.** `finiteTempEP` is finite-ensemble EXACT; `JointCfg` must be a
   genuine `Fintype` of (discretized) microstates. Same scope as the substrate EP; `β→∞` (zero-T envelope)
   and continuum/Langevin remain CARRIED (`FiniteTempEP.lean:47-53, 203-205`). No *new* debt, but not
   "free of scope" either.

**Verdict on T2.** `MOUTH-LEARNS-BY-EP` is a legitimate FREE instantiation of a PROVEN-KERNEL theorem *for
the magnitude couplings, at the Gibbs-average level*. It is NOT a proof that the Mouth trains end-to-end
for free: the phase-offset `δ` is outside EP (GAP 1 / cancellation), and the estimator's validity rides
the OPEN GAP-3 trajectory question, which the multi-basin WTA layer sharpens rather than dissolves.

---

## T3 — WTA-IS-GRADIENT: the whole substrate+mouth is ONE energy; winner-selection is symmetry-breaking

The task's own instruction is the tiering spine: **"still a gradient system" is EASY; "WTA selects the
right winner" is a DYNAMICAL claim that likely rides the same Flow frontier — do not conflate them.** This
section keeps them apart by construction.

### T3.1 THE WTA ENERGY IS A BONA-FIDE `kuramotoEnergy` (negative couplings legal) — FREE / PROVEN-KERNEL

Implement lateral inhibition as a NEGATIVE coupling among output oscillators. Over the enlarged node set
{substrate ⊕ reference ⊕ outputs}, with substrate+reference clamped to the settled `θ` and reference `0`:

```
E(ψ; θ) = − Σ_a h_a cos(ψ_a − φ_a)              (drive: output a pulled to its local-field phase φ_a = arg z_a, strength h_a = |z_a|)
          − Σ_{a<b} K_lat cos(ψ_a − ψ_b) ,       K_lat < 0    (lateral inhibition = anti-alignment bond).
```

Write `g := −K_lat > 0` (inhibition strength). This is EXACTLY `kuramotoEnergy K_wta` on the enlarged node
set, where `K_wta` carries `K_lat < 0` on the output-output edges and the drive strengths `h_a` on the
output→clamped-site edges.

**Negative couplings are legal — this is the whole "still a gradient system" leg, and it is FREE.**
`kuramotoEnergy` (`Kuramoto.lean:36`) is defined for `K : Fin n → Fin n → ℝ` — *arbitrary reals*
(`:31`, confirmed on disk). Every substrate lemma is sign-agnostic:

| kernel theorem | file:line | rides to the WTA energy with negative `K`? |
|---|---|---|
| `kuramoto_continuous` | `Kuramoto.lean:41` | YES — never sign-restricts `K` |
| `kuramoto_bddBelow`   | `Kuramoto.lean:51` | YES — bounds `H ≥ −∑\|K_ij\|` using `\|K_ij\|` (works for `K<0`) |
| `kuramoto_hasGradientAt` | `Kuramoto.lean:79` | YES — `HasFDerivAt` chain, no sign assumption |
| `kuramoto_gradientFlow_descent` | `Kuramoto.lean:110` | YES — `dE/dt ≤ 0` for any `K` |

So the reachable Lean statements are literal instantiations — **no new theorem, no new axiom:**

```lean
-- T3-L1a: the WTA energy is a gradient system (has a gradient everywhere). FREE / PROVEN-KERNEL.
example {n : ℕ} (K_wta : Fin n → Fin n → ℝ)          -- K_wta a b < 0 permitted on output edges
    (φ : EuclideanSpace ℝ (Fin n)) :
    HasGradientAt (kuramotoEnergy K_wta) (kuramotoGrad K_wta φ) φ :=
  kuramoto_hasGradientAt K_wta φ

-- T3-L1b: it is bounded below (⇒ the LaSalle convergence hypothesis is automatic). FREE.
example {n : ℕ} (K_wta : Fin n → Fin n → ℝ) :
    BddBelow (Set.range (kuramotoEnergy K_wta)) :=
  kuramoto_bddBelow K_wta
```

> **"Substrate + Mouth is ONE energy" — this is what T3-L1 says in Lean.** The lateral-inhibition WTA layer
> is not a second formalism bolted on; it is `kuramotoEnergy` at a coupling matrix that happens to have
> negative entries, and every gradient-system property of the substrate transfers by instantiation. Tier:
> **FREE / PROVEN-KERNEL** for "the whole thing is a gradient system". This is the EASY leg, and it is done
> by pointing at existing nodes.

### T3.2 THE SETTLE IS THE DECODE — binding atom covers it (modulo the standing `hflow`) — PROVEN-KERNEL mod frontier

Clamp the substrate+reference; free-relax the outputs. This is *exactly* the binding atom
(`BindingRelaxation.lean`). The reachable statement is `kuramoto_binding_omegaLimit_subset_critical`
(`BindingRelaxation.lean:164`) instantiated at `K := K_wta`:

```lean
-- T3-L2: the clamped WTA settle's ω-limit ⊆ the joint critical set. PROVEN-KERNEL modulo hflow.
example {n : ℕ} (K_wta : Fin n → Fin n → ℝ)
    (e₀ : EuclideanSpace ℝ (Fin n)) (L : F →L[ℝ] EuclideanSpace ℝ (Fin n))
    (ϕ : Flow ℝ F) (x : F)
    (hflow : ∀ z, HasDerivAt (fun s => ϕ s z) (-(restrictedGrad (kuramotoGrad K_wta) e₀ L z)) 0) :
    ∀ y ∈ omegaLimit atTop ϕ {x}, restrictedGrad (kuramotoGrad K_wta) e₀ L y = 0 :=
  kuramoto_binding_omegaLimit_subset_critical K_wta e₀ L ϕ x hflow
```

- **Legs (i)+(ii) discharge for free.** `restrictedEnergy_hasGradientAt` (`:90`) gives clamping-commutes;
  `hbdd` is AUTOMATIC because the restricted energy inherits the global `−∑|K|` bound
  (`kuramoto_binding_omegaLimit_subset_critical` supplies it, `:172-175`).
- **The one open hypothesis is `hflow`** — the Flow-from-vector-field construction, the SAME Stage-6
  frontier shared by `kuramoto_lasalle` (`Kuramoto.lean:126`) and *every* dynamics capstone in the repo
  (mathlib has no Flow-from-vector-field constructor). On the *un-clamped* real Kuramoto energy this Flow is
  already built and convergence is UNCONDITIONAL (`KuramotoFlowGlobal.lean:338`,
  `kuramoto_converges_to_PLMs`); on the clamped energy it is the standing named work. So "the settle decodes
  to *a* critical basin" is **PROVEN-KERNEL modulo `hflow`** — no *new* frontier, the existing one.

### T3.3 WTA = SYMMETRY-BREAKING AMONG DEGENERATE MINIMA — the kernel already proves the SEED (PROVEN-KERNEL)

The token = which output oscillator wins = which basin the settle selects. Global non-uniqueness is a
FEATURE (the `A` degenerate-until-driven minima ARE the `A` symbols), which is why leg (iii) of the binding
atom (`binding_unique_critical_of_strictMonoGrad`, `BindingRelaxation.lean:148`) correctly refuses to claim
a global unique answer and gives uniqueness only WITHIN the winning basin (the `StrictMonoGradOn` convex
neighborhood) — exactly "a clean, single decode".

The kernel already carries the exact 2-node symmetry-breaking witness — `differentiation_separates`
(`Growth.lean:233-249`, PROVEN-KERNEL):

```lean
-- Growth.lean:233 — an asymmetric drive breaks a degenerate pair (PROVEN-KERNEL, exact).
theorem differentiation_separates (a b ψ : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hψ0 : 0 < ψ) (hψπ : ψ < Real.pi) :
    0 < Complex.arg (Complex.mk (a + b * Real.cos ψ) (b * Real.sin ψ))
```

Two oscillators collided at phase `0` (degenerate); add a discriminator clamped at `ψ ∈ (0,π)` coupled to
node 1 only (strength `b`); node 1's new consensus `x₁⋆ = arg(a + b e^{iψ}) ∈ (0,π)` moves STRICTLY away
from node 2. **In the WTA layer the input margin plays the role of the discriminator `b`:** the larger local
field breaks the degeneracy and displaces the winner — the kernel proves the seed of winner-selection is a
genuine strict separation. Tier: **PROVEN-KERNEL** (the seed; the *quantitative* threshold is T3.4).

### T3.4 THE CLEAN-WINNER CONDITION — the ALGEBRA is a `ring` fact (reachable); the SELECTION is split

Take `A=2` outputs driven toward the same "on" phase (`φ_1=φ_2=0`; win = sit at `0`, lose = pushed to `π`),
fields `h_1 > h_2 > 0`, margin `m := h_1 − h_2`:

```
E(ψ_1,ψ_2) = − h_1 cos ψ_1 − h_2 cos ψ_2 + g cos(ψ_1 − ψ_2) ,      g = −K_lat > 0.
```

Intended winner `(ψ_1,ψ_2) = (0,π)`. Its Hessian (a finite explicit computation) is

```
Hess E|_{(0,π)} = [[ h_1 + g ,  −g   ],       det = g(h_1 − h_2) − h_1 h_2 ,   tr = (h_1 − h_2) + 2g .
                   [  −g     ,  g − h_2 ]]
```

`(0,π)` is a stable minimum — a CLEAN WINNER — iff `det > 0 ∧ tr > 0`, and since `tr > 0` is automatic for
`g,h > 0`, the operative condition is `det > 0`:

```
┌───────────────────────────────────────────────┐
│   CLEAN WINNER:   g·m > h_1 h_2   (m = h_1−h_2) │      energy gap  E(π,0) − E(0,π) = 2m .
└───────────────────────────────────────────────┘
```

**The algebraic CORE of this condition is a one-line kernel fact — fully reachable, `ring`:**

```lean
-- T3-L3a: the Hessian-determinant identity (pure algebra). PROVEN-KERNEL-trivial (ring).
theorem wta_hess_det (h₁ h₂ g : ℝ) :
    (h₁ + g) * (g - h₂) - (-g) * (-g) = g * (h₁ - h₂) - h₁ * h₂ := by ring

-- T3-L3b: the clean-winner inequality is exactly det > 0. PROVEN-KERNEL-trivial.
theorem wta_clean_winner_iff (h₁ h₂ g : ℝ) :
    0 < (h₁ + g) * (g - h₂) - (-g) * (-g)  ↔  h₁ * h₂ < g * (h₁ - h₂) := by
  rw [wta_hess_det]; constructor <;> intro h <;> linarith

-- T3-L3c: the energy-gap identity (basin-depth advantage = twice the margin). PROVEN-KERNEL-trivial.
--   E(π,0) − E(0,π) with E(ψ₁,ψ₂) = −h₁ cos ψ₁ − h₂ cos ψ₂ + g cos(ψ₁−ψ₂):
theorem wta_energy_gap (h₁ h₂ g : ℝ) :
    (-h₁ * Real.cos Real.pi - h₂ * Real.cos 0 + g * Real.cos (Real.pi - 0))
  - (-h₁ * Real.cos 0 - h₂ * Real.cos Real.pi + g * Real.cos (0 - Real.pi))
      = 2 * (h₁ - h₂) := by
  simp [Real.cos_pi, Real.cos_zero, Real.cos_sub, Real.cos_pi_sub, sub_zero]; ring
```

These three are `ring`/`simp`-level — the **quantitative content of the clean-winner condition is
kernel-trivial once the Hessian is granted.** Tier: **PROVEN-KERNEL** (trivial) for the algebra.

**What is NOT trivial — and here the task's warning bites — is the two things that turn algebra into
selection:**

- **(static) "this 2×2 IS the Hessian of `E` at `(0,π)`, and `det>0 ∧ tr>0 ⇒ local min".** The Hessian
  computation is a finite second-derivative of a sum of cosines (`HasFDerivAt` twice, or an explicit
  `deriv (deriv …)`); the local-min-from-posDef-Hessian step is the 2-D second-derivative test. Mathlib does
  not hand the latter as a clean one-liner, so this is a from-scratch positive-definite-Hessian ⇒
  strict-local-min argument — the SAME shape as `GroundedLaplacian.lean`'s
  `kuramoto_coherent_critical_strict` (which does exactly this for the grounded Laplacian, cited
  `EP_GAP_LEDGER_2026-07-03.md:73-74`). Tier: **DERIVED** (paper algebra done here), **MED** to formalize
  (bounded, known shape — reuse the GroundedLaplacian posDef machinery).
- **(dynamical) "the settle LANDS in the `(0,π)` basin from the given initial condition".** This is the
  actual winner-*selection* claim, and it rides the SAME Flow/trajectory frontier as GAP 3. Even with the
  static clean-winner condition satisfied, for large `g` BOTH `(0,π)` and `(π,0)` are stable (T3.5 mode 4 —
  bistability/hysteresis), so *which* the flow reaches is precisely "convergence-to-WHICH-attractor", the
  open half of GAP 3 (`EP_GAP_LEDGER_2026-07-03.md:78-79`) and the open `hflow`+basin question of the
  binding atom. Tier: **OPEN** (rides the Flow frontier + GAP-3 trajectory half). **Do not conflate with the
  static condition: the margin condition tells you the winner basin EXISTS and is deepest; it does NOT tell
  you the physics reaches it.**

### T3.5 THE THREE FAILURE MODES — each is a sign condition (algebra reachable; classification static/open)

Each catastrophe is a Hessian-determinant sign at a candidate critical point — the algebra is `ring`, the
"is-this-the-attractor" is the same static-MED / dynamical-OPEN split as T3.4.

1. **NO WINNER (consensus / averaging).** If `g` is too weak the both-on state `(0,0)` is stable instead:
   `Hess|_{(0,0)} = [[h_1−g, g],[g, h_2−g]]`, `det = h_1 h_2 − g(h_1+h_2)`, so `(0,0)` is a min iff
   `g < h_1 h_2 / (h_1 + h_2)`. Both outputs align with the drive; the layer averages, emits no symbol —
   the cancellation-theorem pathology relocated to the output. Algebra:
   ```lean
   theorem wta_nowinner_det (h₁ h₂ g : ℝ) :
       (h₁ - g) * (h₂ - g) - g * g = h₁ * h₂ - g * (h₁ + h₂) := by ring
   ```
   Cure: raise `g`. Tier: **DERIVED** (algebra reachable, `ring`); attractor-classification MED/OPEN.
2. **MULTIPLE / AMBIGUOUS WINNERS.** In the band `h_1 h_2/(h_1+h_2) < g < h_1 h_2/m`, *neither* `(0,0)` nor
   `(0,π)` is a stable min; the settle lands on an intermediate tilted state — a soft-max that does not
   commit. Decode ambiguous. The band's endpoints are the two `ring` determinants above; the "intermediate
   state exists" is a MED critical-point-count argument, and "the settle lands there" is OPEN.
   Cure: raise `g` past `h_1 h_2/m` (needs `m` bounded away from 0 — i.e. needs W2/separation).
3. **DEGENERATE COLLAPSE (exact tie).** If `h_1 = h_2` (`m=0`): the winners `(0,π)` and `(π,0)` are exactly
   degenerate (`E = −g` both), the clean-winner threshold `g > h_1 h_2/m → ∞` is unreachable, the symbol is
   undetermined by the physics (broken only by noise). This is **not a Mouth defect** — `m=0` means the
   substrate handed the Mouth no separable margin, a pure W2 info-absence (`DG-FAILS-INFO-ABSENT`,
   `062cd39`). *No inhibition tuning fixes a tie.* Tier: **DERIVED** (the `m=0` degeneracy is a `ring`/`simp`
   fact: at `h₁=h₂` the two winner energies are equal); its meaning (W2, not W3) is CARRIED.

A fourth, chronic-large-`g` note: for `g` very large BOTH `(0,π)` and `(π,0)` are stable
(bistability/hysteresis); the drive margin makes `(0,π)` the *global* min (T3.4) but `(π,0)` is a spurious
local basin that can trap the settle from an adverse start — the classic WTA metastability. This is the
**dynamical-selection OPEN** point made concrete: two competing stable minima, and *which* is reached is the
Flow/GAP-3 question. Mitigation is a schedule (anneal `g` up through the clean-winner threshold, or seed
`ψ` from the drive `φ_a`) — a design choice, not a theorem.

### T3.6 THE TIER TABLE (T3) — honest split, per the task's mandate

| leg | Lean statement | tier | why |
|---|---|---|---|
| **WTA is a gradient system** (has a gradient, bounded below) | `kuramoto_hasGradientAt K_wta`, `kuramoto_bddBelow K_wta` (T3-L1) | **FREE / PROVEN-KERNEL** | negative `K` legal (`Kuramoto.lean:36`, arbitrary reals); literal instantiation, no new axiom |
| **substrate+Mouth is ONE energy** | the WTA energy IS `kuramotoEnergy K_wta` | **FREE** | same node set, one coupling matrix with negative entries |
| **the settle IS the decode** (ω-limit ⊆ critical set) | `kuramoto_binding_omegaLimit_subset_critical K_wta …` (T3-L2) | **PROVEN-KERNEL mod `hflow`** | legs (i)(ii) + `hbdd` automatic; only the standing Flow frontier open (no *new* frontier) |
| **winner-selection SEED** (asymmetric drive breaks a degenerate pair) | `differentiation_separates` (`Growth.lean:233`) | **PROVEN-KERNEL** | exact 2-site witness `0 < x₁⋆ < π` already in kernel |
| **clean-winner ALGEBRA** (`det`, gap, failure-mode signs) | `wta_hess_det`, `wta_clean_winner_iff`, `wta_energy_gap`, `wta_nowinner_det` (T3-L3) | **PROVEN-KERNEL-trivial (`ring`)** — reachable now | pure algebra; the quantitative core once the Hessian is granted |
| **`(0,π)` is a local min under `g·m>h₁h₂`** (Hessian-is-this + posDef ⇒ strict-min) | Hessian computation + 2-D 2nd-deriv test | **DERIVED / MED** | bounded new Lean; reuse `GroundedLaplacian` posDef ⇒ strict-min shape |
| **WTA SELECTS the right winner** (settle lands in the winner basin) | — | **OPEN** | rides the Flow frontier + GAP-3 trajectory half; multi-basin ⇒ bistability; *do not conflate with the static min condition* |

---

## §4 SYNTHESIS — what this design licenses, and what it does not

- **T2:** `finiteTempEP` is genuinely general (arbitrary `[Fintype ι][Nonempty ι]`, arbitrary energy `u`,
  NO cosine, verified in full on disk). The readout-layer EP node is a **FREE** instantiation at
  `ι := JointCfg`, discharging only `[Fintype]/[Nonempty]` (free) and the affine-in-`J` derivative `hu`
  (one-line). "The mouth is free" is LICENSED for the *magnitude* couplings at the *Gibbs-average* level —
  and only there: the phase-offset `δ` is outside EP (cancellation theorem, GAP 1), and the estimator's
  validity rides the OPEN GAP-3 trajectory half, which the multi-basin WTA layer sharpens.
- **T3:** "the substrate+mouth is one gradient system" is **EASY/FREE** — the WTA energy is
  `kuramotoEnergy` at a negative-entry coupling, and every gradient property rides existing nodes; the
  settle-is-decode leg is PROVEN-KERNEL modulo the standing `hflow`; the winner-selection SEED
  (`differentiation_separates`) and the clean-winner ALGEBRA (`ring` lemmas) are PROVEN-KERNEL. But "WTA
  selects the RIGHT winner" cleanly splits: the *static* min-condition `g·m > h₁h₂` is DERIVED (algebra
  reachable, `ring`) + MED (Hessian-posDef formalization), while the *dynamical* claim that the settle
  actually lands in the winner basin is **OPEN — the same Flow/GAP-3 frontier**, and the multi-basin
  bistability makes the conflation especially tempting and especially wrong. **The two are kept apart by
  construction here.**

The Build-phase rig this design backs is `MOUTH_AS_LATTICE_2026-07-08.md §6`
(`experiments/ep_kuramoto/mouth_lattice.py` + prereg); its both-way tokens (`MOUTH-IS-LATTICE-EXACT`,
`EP-TRAINS-THE-MOUTH`, `WTA-CLEAN-WINNER`, `WTA-FAILS-3WAY`, `Δnl-NEUTRAL`) are the MEASURED counterparts of
the DERIVED/OPEN legs above — in particular `WTA-CLEAN-WINNER → DEGENERATE-COLLAPSE` at `m→0` is where the
static condition meets the W2 boundary, and the dynamical-selection OPEN leg is what a bistability sweep of
`g` would map empirically (the theorem cannot settle it).

---

## §5 ANTI-CIRCULARITY GREP + PROVENANCE

**Anti-circularity — a derived VALUE must appear in NO hypothesis binder.** Checked every signature above:

- T2.2 `example` / `node_mouthCouplingEP`: binders `β, u, u', L, J₀, hu` — all abstract; no `R₀`, `2/π`,
  `α`, `K_BKT`. Clean.
- T3-L1/L2 instantiations: binders `K_wta, φ, e₀, L, ϕ, x, hflow` — abstract; the negative-`K` legality is
  the *arbitrary-real* signature of `kuramotoEnergy`, not a constant. Clean.
- T3-L3 `ring` lemmas: binders `h₁, h₂, g` — free reals; the clean-winner condition `g·m > h₁h₂` carries no
  canon constant. Clean.

The keystones (`z=4`, `K_BKT`, `R₀(2/π) = 0.30320246`) are cited only at their proven tier and appear in NO
derivation here. Anti-circularity: trivially clean.

**Blessed-three basis.** T2.2 (instantiation of `finiteTempEP`) and T3-L1/L2 (instantiations of Kuramoto /
binding nodes) add NO axioms beyond `{propext, Classical.choice, Quot.sound}`. The T3-L3 `ring` lemmas are
pure algebra on `ℝ` — blessed-three. No `sorry` anywhere in the design. (NO lake was run — this is a design
doc; the `example`/`theorem` blocks are elaboration-checkable by construction because they name only
existing symbols, but they are not claimed *built* until a future lake pass registers them.)

**Provenance — every Lean/doc anchor opened on disk THIS session:**

| citation | file:line | claim used | verified |
|---|---|---|---|
| general `ι`, no cosine, exact hypotheses | `FiniteTempEP.lean:67` (variable), `:206-211` (capstone), `:72-105` (gibbsMeanOf/Cov/tilt), grep `Real.cos`=0 in code | EP over arbitrary `[Fintype][Nonempty]`, energy `u:ℝ→ι→ℝ` general, only `hu` is a real hypothesis | ✓ read in full |
| finite-ensemble scope, GAP-3 untouched, β any real | `FiniteTempEP.lean:47-57, 52-53` | Gibbs taken as settled state by hypothesis; nothing depends on fixed-point nondegeneracy; `β:ℝ` unconstrained | ✓ read |
| GAP 3 trajectory half OPEN; state half a theorem under coherence+grounding | `EP_GAP_LEDGER_2026-07-03.md:64-90` | convergence-to-WHICH-attractor unproven; `GroundedLaplacian` state-half discharge | ✓ read |
| GAP 1 symmetry decision (EP on L1); cancellation = only symmetric part acts | `EP_GAP_LEDGER_2026-07-03.md:23-43`; `Cancellation.lean:129 (energy), :175 (force)` | only `K⁺` enters energy/force; δ (antisym/phase) is outside EP | ✓ read |
| `kuramotoEnergy` for arbitrary real `K` (negative legal) | `Kuramoto.lean:31, 36-37` | `K : Fin n → Fin n → ℝ`, no sign restriction | ✓ read |
| continuity / bddBelow(`\|K\|`) / gradient / descent — all sign-agnostic | `Kuramoto.lean:41, 51-62, 79, 110` | the four riders survive negative `K` | ✓ read |
| binding atom: clamp ⇒ ω-limit ⊆ critical, `hbdd` automatic on Kuramoto, only `hflow` | `BindingRelaxation.lean:90 (leg i), :120-131 (leg ii), :148-155 (leg iii conditional), :164-175 (Kuramoto instance)` | the settle IS the decode; uniqueness only on convex branch | ✓ read |
| unconditional convergence on un-clamped Kuramoto energy | `KuramotoFlowGlobal.lean:338` (cited via `MULTIBAND_OBLIGATIONS`/`MOUTH_AS_LATTICE`, not re-read this session) | `∀ y ∈ ω-limit, kuramotoGrad K y = 0`, no hypotheses | ✓ cited, not independently re-opened — flagged |
| symmetry-breaking seed: asymmetric drive breaks degenerate pair, `0<x₁⋆<π` | `Growth.lean:233-249` (`differentiation_separates`), `:253-268` (`_lt_pi`), `:275-324` (`_energy`) | the WTA winner-selection seed, exact 2-site | ✓ read in full |
| kernel node count | `generated/registry.yaml` (`grep -c decl:` = 143) | kernel at 143 nodes, gate green | ✓ counted |
| prose companion (isomorphism, WTA prose, tokens) | `docs/MOUTH_AS_LATTICE_2026-07-08.md` §1-7 | the argument this doc gives Lean signatures for | ✓ read in full |
| multiband FREE-tier precedent (the EP instantiation pattern) | `docs/MULTIBAND_LEAN_OBLIGATIONS_2026-07-08.md §1` | `finiteTempEP` at `ι := K×V` = FREE; the pattern reused for `ι := JointCfg` | ✓ read |

*Nothing above is claimed proven beyond what the cited kernel nodes carry. T2.2 and T3-L1/L2 are pure
instantiations of PROVEN-KERNEL theorems (FREE); T3-L3 are reachable `ring` lemmas (PROVEN-KERNEL-trivial);
the Hessian-posDef strict-min leg is DERIVED/MED; winner-selection dynamics is OPEN (Flow/GAP-3). No lake
run, no kernel file edited, no registry touched, no git action — design only. One anchor
(`KuramotoFlowGlobal.lean:338`) is cited from prior docs and NOT re-opened this session; flagged rather than
attributed as freshly verified (INTEGRITY SCAR).*
