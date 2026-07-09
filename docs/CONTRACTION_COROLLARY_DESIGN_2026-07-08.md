# THE CONTRACTION COROLLARY — design (2026-07-08)

**STATUS: DESIGN / SCOPING. NO lake, no kernel edit, no registry touched, no build contended, no git
commit.** A read-only design note: it states the "contraction corollary" of
`binding_unique_critical_of_strictMonoGrad` precisely in Lean, tiers it honestly, gives the proof
skeleton with mathlib lemma names, and states plainly what it does and does **not** say about the
routing wall W2. Every Lean object it leans on was opened on disk this session and is cited to
`file:line` (integrity scar: nothing attributed to an unread source). Kernel at **143 nodes**, HEAD
`234cf4e`.

**Label discipline (house style; never round a tier up; a null is a result):**
`PROVEN-KERNEL` (in the Lean kernel now, blessed-three basis {propext, Classical.choice, Quot.sound},
no sorry) · `FREE` (a pure composition/instantiation of existing kernel theorems — no new theorem, no
new axiom) · `CHEAP` (elementary new Lean on existing machinery, signature given) · `CONDITIONAL`
(true only under a named hypothesis binder, stated, never hidden) · `DERIVED-NEEDED` (real new work
flagged) · `MEASURED` (an in-tree number/verdict) · `REFUTED-BY-ANALYSIS` (a claim shown false, with
the counterexample). **A rhyme is not a theorem.**

---

## §0 THE TARGET, THE ANCHORS, AND THE MEASURED RESULT IT ADDRESSES

**The seed theorem (verified on disk, `BindingRelaxation.lean:148`).** Leg (iii) of binding-by-
relaxation:

```lean
def StrictMonoGradOn (gS : F → F) (C : Set F) : Prop :=            -- BindingRelaxation.lean:137
  ∀ ⦃y₁ : F⦄, y₁ ∈ C → ∀ ⦃y₂ : F⦄, y₂ ∈ C → y₁ ≠ y₂ → 0 < ⟪gS y₁ - gS y₂, y₁ - y₂⟫

theorem binding_unique_critical_of_strictMonoGrad                 -- BindingRelaxation.lean:148
    (gS : F → F) (C : Set F) (hmono : StrictMonoGradOn gS C)
    {y₁ y₂ : F} (h1 : y₁ ∈ C) (h2 : y₂ ∈ C)
    (hc1 : gS y₁ = 0) (hc2 : gS y₂ = 0) : y₁ = y₂
```

Read plainly: on a convex region `C` where the restricted gradient is strictly monotone (the C¹
signature of strict convexity of `H_S` on the aligned/high-K basin — a **named** hypothesis binder,
never global; the XY energy is non-convex globally, header `BindingRelaxation.lean:37-43`), the
clamped relaxation has **at most one** critical point inside `C`.

**The corollary I was asked to verify or refute (Michael's, restated):** for a *fixed* clamp, the
settled free-state is **independent of the free-sites' initial condition** — any two trajectories
that settle to critical points inside `C` settle to the *same* point; the settle **erases the free-
sites' initial state**. And the settle does **not** erase the clamp: distinct clamps give distinct
restricted energies `H_S`, and — *in general* — distinct fixed points.

**The measured result it is meant to explain `[MEASURED]`.** The `SETTLE-TIMECOURSE` verdict (sha
`38d8d39`; `settle_timecourse_key_results.json` VERDICT). Cited on disk:
`L0_KEYED_ROUTER_PREREG_2026-07-07.md:28,53`, `HANDOFF_JUDGMENT_2026-07-06.md:249`,
`READOUT_INFOGEOMETRY_2026-07-08.md:39,318`, `READOUT_ML_2026-07-08.md:26`. The rig itself is
`SETTLE_TIMECOURSE_KEY_PREREG_2026-07-06.md`. The token, **MIXED (winner = RAW):**

> discriminative key information is **robustly present and routable AT THE INPUT DRIVE (L0)** — the
> RAW-DRIVE anchor routes `acc = 0.9997`, `d′ = 10.85`, even under injected `σ_in = 0.30` input noise
> — but is **ABSENT from the reservoir at every settle depth** (RAW & FP both ≤ chance, "faintly
> building, not decaying"). Verdict language (`L0_KEYED_ROUTER_PREREG:28`): *"NOT washout, NOT
> primarily fingerprint. The L0→L1 (drive→reservoir) coupling does not transfer content-
> discrimination into L1."*

(The smoke figure I actually read in the prereg is `d′ ≈ 10.6` at `σ_in = 0.30`,
`SETTLE_TIMECOURSE_KEY_PREREG:49`; the `10.85` is the verdict-scale number carried in the four docs
above. Both are cited so provenance is transparent.)

**The anchors this design composes (all verified on disk):**

| object | file:line | role |
|---|---|---|
| `restrictedEnergy` / `restrictedGrad` / `clampEmbed` | `BindingRelaxation.lean:74, 81, 69` | the clamp = affine embed `ι(y)=e₀+Ly`; `gS(y)=L†(g(ι y))` |
| leg (i) `restrictedEnergy_hasGradientAt` | `BindingRelaxation.lean:90` | clamping commutes with the gradient (PROVEN-KERNEL) |
| leg (ii) `binding_omegaLimit_subset_critical` | `BindingRelaxation.lean:120` | clamped flow ⇒ ω-limit ⊆ {gS = 0}; carries `hflow`, `hbdd` |
| leg (ii)-Kuramoto `kuramoto_binding_omegaLimit_subset_critical` | `BindingRelaxation.lean:164` | same on the real energy; `hbdd` AUTOMATIC, **only `hflow` frontier** |
| leg (iii) `binding_unique_critical_of_strictMonoGrad` | `BindingRelaxation.lean:148` | the seed: unique critical point in `C` |
| `kuramoto_bddBelow` | `Kuramoto.lean:51` | `H ≥ −∑\|K\|` — makes `hbdd` automatic |
| full-energy flow `kuramotoFlow` / `kuramoto_converges_to_PLMs` | `KuramotoFlowGlobal.lean:310, 338` | the `hflow` frontier is DISCHARGED **for the FULL energy** (Picard–Lindelöf); NOT for the clamped energy |
| Cancellation scope note (W1 ≠ W2/W3; DRIVE outside the hypothesis) | `Cancellation.lean:27-31` | the discipline this note mirrors |

---

## §1 (a) THE CLEAN COROLLARY — THE SETTLE ERASES THE FREE-SITES' INITIAL STATE

The corollary is a **composition** of leg (ii) (ω-limit points are critical) with leg (iii)
(criticals in `C` are unique). Three forms, increasing in what they assume.

### 1.1 Pointwise form (the atom — literally leg (iii), re-read as erasure)

The set-theoretic heart needs nothing new: two settled fixed points in `C` coincide **regardless of
which initial condition produced them**, because leg (iii) never sees the initial condition.

```lean
-- FREE: identical proof term to leg (iii); the "erasure" reading is that y₁,y₂ may come from
-- ARBITRARY, DIFFERENT initial conditions — the conclusion does not depend on them.
theorem binding_settle_erases_init_pointwise
    (gS : F → F) (C : Set F) (hmono : StrictMonoGradOn gS C)
    {y₁ y₂ : F} (h1 : y₁ ∈ C) (h2 : y₂ ∈ C)
    (hc1 : gS y₁ = 0) (hc2 : gS y₂ = 0) : y₁ = y₂ :=
  binding_unique_critical_of_strictMonoGrad gS C hmono h1 h2 hc1 hc2
```

**Verdict: VERIFIED, but this alone is only leg (iii).** It is a corollary in *reading* only — the
`init`-independence is carried entirely by "leg (iii) has no `x` in it." The genuine new content is
§1.2, which supplies the *criticality* of ω-limit points of **two distinct trajectories**.

### 1.2 ω-limit form (the actual corollary — two trajectories, one flow)

```lean
-- FREE composition of PROVEN-KERNEL leg (ii) + leg (iii). No new axiom.
theorem binding_omegaLimit_indep_of_init
    (H : E → ℝ) (g : E → E) (e₀ : E) (L : F →L[ℝ] E)
    (hH : Continuous H) (hgrad : ∀ z, HasGradientAt H (g z) z)
    (ϕ : Flow ℝ F) (x₁ x₂ : F)                                        -- ONE flow, TWO initial conditions
    (hflow : ∀ z, HasDerivAt (fun s => ϕ s z) (-(restrictedGrad g e₀ L z)) 0)
    (hbdd₁ : BddBelow (Set.range fun t => restrictedEnergy H e₀ L (ϕ t x₁)))
    (hbdd₂ : BddBelow (Set.range fun t => restrictedEnergy H e₀ L (ϕ t x₂)))
    (C : Set F) (hmono : StrictMonoGradOn (restrictedGrad g e₀ L) C)
    {y₁ y₂ : F}
    (hy₁ : y₁ ∈ omegaLimit atTop ϕ {x₁}) (hy₂ : y₂ ∈ omegaLimit atTop ϕ {x₂})
    (hC₁ : y₁ ∈ C) (hC₂ : y₂ ∈ C) :                                  -- ← the INTO-C hypothesis (see below)
    y₁ = y₂ := by
  have hcrit₁ := binding_omegaLimit_subset_critical H g e₀ L hH hgrad ϕ x₁ hflow hbdd₁ y₁ hy₁
  have hcrit₂ := binding_omegaLimit_subset_critical H g e₀ L hH hgrad ϕ x₂ hflow hbdd₂ y₂ hy₂
  exact binding_unique_critical_of_strictMonoGrad (restrictedGrad g e₀ L) C hmono hC₁ hC₂ hcrit₁ hcrit₂
```

**What must honestly be assumed (stated, not hidden):**

1. **`hflow` — the clamped Flow construction.** The genuine frontier. Note carefully: the full-energy
   flow is DISCHARGED (`kuramotoFlow`, `KuramotoFlowGlobal.lean:310` — Picard–Lindelöf), but the
   **clamped/restricted** flow is **not**: `kuramoto_binding_omegaLimit_subset_critical`
   (`BindingRelaxation.lean:164,168`) still takes `hflow` as an explicit hypothesis. So for the *real*
   clamped Kuramoto energy the corollary rides an explicit `hflow` today. Discharging it is a
   **CHEAP-DERIVED** obligation, not open math: the restricted field `gS(y)=L†(∇H(e₀+Ly))` is
   `ContDiff` and globally bounded (`L†∘∇H` composed with an affine map; `∇H` bounded by
   `kuramoto_bddBelow`'s companion sin-bound), so the *same* Picard–Lindelöf/group-law construction as
   `KuramotoFlowGlobal.lean` builds a `Flow ℝ F` for `gS`. It is a mirror node, not yet written.

2. **`hbdd₁`, `hbdd₂` — bounded below along each trajectory.** For the real Kuramoto energy these are
   **AUTOMATIC**: `H_S` values are values of `H`, and `H ≥ −∑|K|` globally (`kuramoto_bddBelow`,
   `Kuramoto.lean:51`; discharged in `kuramoto_binding_omegaLimit_subset_critical:172-175`). So on the
   physical energy these vanish as hypotheses.

3. **`hmono` — `StrictMonoGradOn gS C`.** Leg (iii)'s named convex-branch binder. Carried verbatim;
   asserted on the aligned basin `C`, never globally. Anti-circularity trivially clean (a purely
   abstract monotonicity of the field; carries no canon constant — see §4).

4. **`hC₁, hC₂` — the ω-limit points lie in `C` (the INTO-C hypothesis).** **This is the honest
   crux, and the task's question "convergence INTO C — which rides the `hflow` frontier?" has a
   precise answer: it does NOT ride `hflow`.** `hflow` gives *existence of the flow* and (through leg
   ii) convergence to the critical **set**; it says nothing about *where* in `F` that set sits. That
   the trajectories accumulate **inside the convex branch `C`** is a **separate, independent** named
   hypothesis — a basin-of-attraction / forward-invariance ("trapping region") condition on `C`. It is
   NOT proven here and NOT implied by `hflow`, `hbdd`, or `hmono`. Honest tier: **CONDITIONAL on the
   into-C binder.** (Physically: the high-K aligned basin must attract the trajectory; that is exactly
   the "high-coherence branch" the whole leg-(iii) story is scoped to.)

**Verdict: VERIFIED as a FREE composition, CONDITIONAL on {`hflow` (clamped), `hmono`, into-C}; `hbdd`
automatic on the real energy.** This is the machine-checkable content of "the settle erases the free-
sites' initial state": on the aligned branch, the ω-limit of the clamped flow is *initial-condition-
independent*.

### 1.3 Set-equality upgrade (the settled STATE is a single point) — needs precompactness

To say the settled *state* (not just "any two limit points agree") is a well-defined single point, and
that the whole ω-limit is init-independent, add ω-limit **nonemptiness** (a precompact forward orbit)
and that the **whole** ω-limit sits in `C`:

```lean
-- CHEAP given the extra hypotheses; the new content is Subsingleton→singleton + the cross-init equality.
theorem binding_settledState_indep_of_init
    (H : E → ℝ) (g : E → E) (e₀ : E) (L : F →L[ℝ] E)
    (hH : Continuous H) (hgrad : ∀ z, HasGradientAt H (g z) z)
    (ϕ : Flow ℝ F) (x₁ x₂ : F)
    (hflow : ∀ z, HasDerivAt (fun s => ϕ s z) (-(restrictedGrad g e₀ L z)) 0)
    (hbdd₁ : BddBelow (Set.range fun t => restrictedEnergy H e₀ L (ϕ t x₁)))
    (hbdd₂ : BddBelow (Set.range fun t => restrictedEnergy H e₀ L (ϕ t x₂)))
    (C : Set F) (hmono : StrictMonoGradOn (restrictedGrad g e₀ L) C)
    (hsub₁ : omegaLimit atTop ϕ {x₁} ⊆ C) (hsub₂ : omegaLimit atTop ϕ {x₂} ⊆ C)   -- whole ω-limit in C
    (hne₁ : (omegaLimit atTop ϕ {x₁}).Nonempty)                                     -- precompactness
    (hne₂ : (omegaLimit atTop ϕ {x₂}).Nonempty) :
    omegaLimit atTop ϕ {x₁} = omegaLimit atTop ϕ {x₂}
```

**Honest tier: CONDITIONAL, and heavier.** `hne₁, hne₂` (ω-limit nonempty) are the genuine extra
cost: on the **non-compact** phase space `F` (phases live on ℝ^{#free}, and Kuramoto phases can drift
unboundedly), ω-nonemptiness is **not** automatic — it requires a precompact forward orbit
(`nonempty_omegaLimit` in mathlib's `Dynamics/OmegaLimit` needs the trajectory eventually in a compact
set). On the physical torus it holds; on the ℝ-lift it is a stated hypothesis. **I flag this rather
than assume it** — claiming "the trajectory converges to a point" without it would be an overclaim.

---

## §2 (b) THE "CLAMP PRESERVED" HALF — IS DISTINCTNESS OF FIXED POINTS PROVABLE?

**No — not unconditionally. The task's warning is correct: a constant map `clamp ↦ fixedpoint` is a
genuine counterexample, and it exists.** The honest statement needs a named non-degeneracy hypothesis.

### 2.1 The unconditional claim is REFUTED-BY-ANALYSIS

**Counterexample (decoupled clamp).** Take `E = ℝ²`, clamp site 1 (so `F = ℝ`, `L` = inclusion of
coordinate 2, `e₀ = (c, 0)` for the clamped value `c`), and the *decoupled* energy `H(x₁,x₂) = ½x₂²`
(no bond between the clamped and free site). Then `∇H = (0, x₂)`, so
`gS(y) = L†(∇H(c, y)) = y` — **independent of the clamp value `c`.** Every clamp `c` yields the same
restricted gradient, hence the same unique fixed point `y* = 0`. The map `clamp ↦ fixedpoint` is the
constant map `c ↦ 0`. **Distinct clamps, identical fixed point.** So "distinct clamps ⇒ distinct fixed
points" is **FALSE in general.** A false "clamps are always separated" would be exactly the serious
error the task warns against; it is refuted here.

**The mechanism, made precise.** For two clamps sharing `L` but differing in the offset (`e₀ᴬ ≠ e₀ᴮ`),
linearity of the adjoint gives (a `map_sub` one-liner):

```
gSᴮ(y) − gSᴬ(y) = L†(g(e₀ᴮ + Ly)) − L†(g(e₀ᴬ + Ly)) = L†( g(ιᴮ y) − g(ιᴬ y) ).
```

The two clamps separate at `y` **iff `L†(g(ιᴮ y) − g(ιᴬ y)) ≠ 0`** — iff the change of clamp changes
the *free-projected* gradient at `y`. When the clamped block is decoupled from the free block, the
difference `g(ιᴮ y) − g(ιᴬ y)` lives only in the clamped coordinates and `L†` (projection onto free
coords) annihilates it → same fixed point. **Physically: separation requires the clamp to COUPLE to
the free reservoir through `g`.** This is the same "the coupling that carries information is the
coupling that must be non-trivial" content, now as a clean algebraic condition.

### 2.2 The honest statement (CONDITIONAL on a non-degeneracy witness — and then TRIVIAL)

Given the witness, separation is a one-liner that does not even need `C`, `hmono`, or the strict-
monotonicity — it is pure logic:

```lean
-- CONDITIONAL on the non-degeneracy witness hnd; then trivially PROVEN-KERNEL (blessed-three).
theorem fixedpoints_ne_of_nondegen
    (gSA gSB : F → F) {yA yB : F}
    (hA : gSA yA = 0) (hB : gSB yB = 0)
    (hnd : gSB yA ≠ 0) :                       -- clamp B's restricted force does NOT vanish at clamp A's fixed point
    yA ≠ yB := by
  intro h; rw [h] at hnd; exact hnd hB
```

And the clamp-difference form of the witness, exposing the "clamp couples to free" content:

```lean
-- CHEAP: map_sub on the adjoint. Makes the witness explicit as a free-projected gradient difference.
theorem restrictedGrad_sub_offset (g : E → E) (e₀A e₀B : E) (L : F →L[ℝ] E) (y : F) :
    restrictedGrad g e₀B L y - restrictedGrad g e₀A L y
      = ContinuousLinearMap.adjoint L (g (clampEmbed e₀B L y) - g (clampEmbed e₀A L y)) := by
  simp [restrictedGrad, map_sub]
-- corollary: if gSA yA = 0, then the witness `gSB yA ≠ 0` ⟺ `L†(g(ιB yA) − g(ιA yA)) ≠ 0`.
```

**Verdict: the clamp-preserved half is PROVABLE only CONDITIONALLY**, on the named non-degeneracy
hypothesis `gSᴮ(yᴬ) ≠ 0` ("clamp B's free-projected force is nonzero at clamp A's fixed point" =
"the clamp change couples to the free reservoir"). Given the witness it is trivial (one line, no `C`,
no convexity). Without it, it is **false** (§2.1). This is the honest form the task predicted:
*"if two clamps yield DIFFERENT restricted-energy gradients at a common point, their fixed points
differ."* The witness is **not** derivable from mere distinctness of clamps.

### 2.3 Combining with uniqueness (the strongest true statement)

If one additionally wants "clamp A's fixed point `yᴬ` differs from clamp B's *unique-in-`C`* fixed
point `yᴮ`", the same witness suffices and uniqueness is not even needed for the *inequality* —
uniqueness only guarantees `yᴮ` is well-defined:

```lean
theorem clamps_separate_of_nondegen
    (gSA gSB : F → F) (C : Set F) (hmonoB : StrictMonoGradOn gSB C)
    {yA yB : F} (hCA : yA ∈ C) (hCB : yB ∈ C)
    (hA : gSA yA = 0) (hB : gSB yB = 0) (hnd : gSB yA ≠ 0) : yA ≠ yB :=
  fixedpoints_ne_of_nondegen gSA gSB hA hB hnd     -- hmonoB, hCA, hCB, hA all unused for the inequality
```

(`hmonoB`, `hCA`, `hCB` are carried only to *name* `yᴮ` as "the settled state of clamp B"; the
inequality itself rides only `hnd`.)

---

## §3 (c) PROOF SKELETON + MATHLIB LEMMAS

**Free-state erasure (§1.2).** Pure composition; no tactic beyond `have`/`exact`.
- `binding_omegaLimit_subset_critical` (`BindingRelaxation.lean:120`) — twice, at `x₁`, `x₂`.
- `binding_unique_critical_of_strictMonoGrad` (`BindingRelaxation.lean:148`) — once.
- No mathlib lemma beyond what those two already consume (`lasalle_gradientFlow_omegaLimit_subset_
  critical_of_bddBelow` internally; `inner_zero_left`, `lt_irrefl` inside leg iii). **No new axioms.**

**Set-equality upgrade (§1.3).** New steps and their mathlib lemmas:
- `(ω(xᵢ) ∩ C)` (or `ω(xᵢ)` under `hsubᵢ`) is `Set.Subsingleton`: from leg (ii) every point is
  critical, then leg (iii) gives pairwise equality. Lemma shape: build `Set.Subsingleton` directly
  (`fun a ha b hb => binding_unique_critical_of_strictMonoGrad …`).
- `Set.Subsingleton.eq_empty_or_singleton` + `Set.Nonempty` (`hneᵢ`) ⇒ `∃ y*, ω(xᵢ) = {y*}`.
- cross-init equality of the two representatives via §1.2 (`binding_omegaLimit_indep_of_init`).
- `Set.eq_singleton_iff_unique_mem` to conclude the set equality.
- ω-nonemptiness source (flagged, NOT discharged): mathlib `nonempty_omegaLimit` in
  `Dynamics/OmegaLimit` (needs eventual-in-compact).

**Clamp separation (§2).** `fixedpoints_ne_of_nondegen`: `intro h; rw [h] at hnd; exact hnd hB` —
three tactics, blessed-three. `restrictedGrad_sub_offset`: `simp [restrictedGrad, map_sub]`
(`ContinuousLinearMap.adjoint` is linear ⇒ `map_sub`).

**Placement (rung-clean).** All Rung 0. Extend `Foundation/Rung0_Substrate/BindingRelaxation.lean`
directly (the four new theorems + their `NodeMeta` records), or add a rung-clean sibling
`BindingContraction.lean` importing `BindingRelaxation`. Either is rung-clean; extending
`BindingRelaxation.lean` keeps the binding atom in one file.

---

## §4 (d) THE TIERING — WHICH HALF IS CLEAN, WHICH NEEDS A NAMED HYPOTHESIS

| claim | tier | rides | honest cost |
|---|---|---|---|
| **§1.1 pointwise erasure** | **FREE** (= leg iii re-read) | leg (iii) | none new; the `init`-independence is a *reading* |
| **§1.2 ω-limit erasure** (the real corollary) | **FREE composition**, **CONDITIONAL** | leg (ii)+(iii) | `hflow` (clamped, CHEAP-DERIVED mirror not yet written), `hmono`, **into-C** (a named basin hypothesis, does NOT ride `hflow`); `hbdd` AUTOMATIC on real energy |
| **§1.3 settled-state single point** | **CHEAP**, **CONDITIONAL (heavier)** | §1.2 + Subsingleton API | additionally ω-**nonemptiness** (precompact orbit — NOT automatic on non-compact `F`) |
| **§2.2 clamp separation** | **CONDITIONAL** (then trivial) | pure logic | the non-degeneracy witness `gSᴮ(yᴬ) ≠ 0`; **unconditional version REFUTED-BY-ANALYSIS (§2.1)** |
| **§2 unconditional "clamps always separate"** | **REFUTED** | — | constant-map / decoupled-clamp counterexample (§2.1) |

**Which half is a clean corollary:** the **free-state-erasure** half (§1.1/§1.2). It is a clean
composition of two PROVEN-KERNEL theorems, conditional only on the *same* binders leg (ii)+(iii)
already carry (`hflow`, `hmono`) plus the honest **into-C** basin hypothesis, with `hbdd` automatic on
the physical energy.

**Which half needs a named hypothesis:** the **clamp-preserved** half (§2). "Distinct clamps ⇒
distinct fixed points" is **false** in general and true only under the named non-degeneracy witness
`gSᴮ(yᴬ) ≠ 0` (= the clamp couples to the free reservoir). Do **not** state it unconditionally.

**Anti-circularity GREP (a derived VALUE must appear in NO hypothesis binder).** Every new hypothesis
— `StrictMonoGradOn gS C`, `hflow`, `hbdd`, into-C (`y ∈ C`), non-degeneracy (`gSᴮ yᴬ ≠ 0`) — is a
purely abstract statement about an *arbitrary* field `gS`/energy `H` on an *arbitrary* Hilbert space.
**No canon value (`2/π`, `R₀ = 0.30320246`, `K_BKT`, `α`) appears in any binder.** The corollary is
value-free by construction (like leg iii's own binder, `BindingRelaxation.lean:42`). Clean.

**Blessed-three / no sorry / rung-clean.** Every proof term above is a composition of existing kernel
theorems + `intro`/`rw`/`exact`/`simp [map_sub]` + the `Set.Subsingleton` API. Instantiating and
composing universally-quantified theorems introduces **no axiom** beyond {propext, Classical.choice,
Quot.sound}. No `sorry`. All Rung 0.

---

## §5 (e) WHAT IT DOES — AND DOES NOT — SAY ABOUT W2 (the same-value / wrong-object guard)

**W2 = "info-absence at L1" (the reservoir readout)** — the wall the settle-timecourse null lives on
(`Cancellation.lean:28-29` names W1/W2/W3; the cancellation lemma is scoped to W1 and *explicitly*
disclaims W2). The measured token (§0) is a W2 phenomenon: the drive separates key classes
(`d′ = 10.85`) but the reservoir does not (`d′ ≤ chance` at every depth).

**What the corollary DOES say.**
- **(Free-state erasure — proven-in-C.)** For a fixed clamp on the aligned branch, the settled
  reservoir state is a **function of the drive alone**; the free-sites' *own prior state* leaves no
  trace. This is the physics reading of survival-by-renewal — *the reservoir stores nothing of its own
  history* — now machine-checkable (conditional on §4's binders). It is consistent with the token's
  "faintly building, not decaying" shape: there is **no reservoir-carried signal to wash out**; the
  reservoir is a pure function of the drive from the first settle step.
- **(A diagnostic FORK, not a verdict.)** The clamp-preserved half supplies the *exact* fork the
  measurement must fall into. Write `settled_reservoir = φ(drive)` (well-defined by erasure). Then:
  - **branch (i) — non-degenerate coupling:** if `L†(g(ι_drive y) − g(ι_drive' y)) ≠ 0` across drive
    classes, then `φ` is **injective** on those drives → distinct drives → **distinct** fixed points.
    A low reservoir `d′` under branch (i) would be a **metric/readout** fact (distinct-but-not-
    separable images; a contraction folding the classes below the noise floor), **not** a substrate
    fact.
  - **branch (ii) — degenerate coupling:** if `L†(g(ι_drive y) − g(ι_drive' y)) = 0` (the drive→free
    projection collapses drive classes), then distinct drives share a fixed point → `φ` is **many-to-
    one** → the reservoir **genuinely cannot** carry the discrimination. The verdict's own language —
    *"the L0→L1 (drive→reservoir) coupling does not transfer content-discrimination into L1"*
    (`L0_KEYED_ROUTER_PREREG:28`) — **is branch (ii).** The corollary *names* this branch and gives
    its algebraic signature; it does **not** prove the coupling is degenerate — the **measurement**
    selects the branch.

**What the corollary DOES NOT say (the trap, stated plainly).**
- It does **NOT** say "the substrate cannot separate DRIVES." That is a **different object** from what
  is proven. The corollary proves the settle erases **free-STATE memory**; drive-inseparability is a
  claim about `φ`'s injectivity/metric-separability, which the corollary leaves **open** (branch (i)
  vs (ii)). Its clamp-preserved half, read naïvely, points the *opposite* way (non-degenerate drives
  → distinct fixed points). Asserting "erasure ⇒ the substrate can't separate drives" would conflate
  **free-state-memory-erasure (proven)** with **drive-inseparability (measured, and NOT what the
  theorem states)** — the **same-value / wrong-object** trap verbatim. I do not make that step.
- It does **NOT** resolve W2. Like the cancellation lemma (a W1 statement, `Cancellation.lean:27-31`),
  this is a statement about the **dynamics' fixed-point structure**. Whether drive-discrimination is
  **recoverable at the L1 readout** (W2) is exactly the question the corollary hands to measurement
  via the branch-(i)/(ii) fork — it is not decided by the fixed-point uniqueness alone.
- "Distinct fixed points" ≠ "`d′`-separable fixed points." Set-theoretic distinctness (what leg iii /
  §2 deliver) says nothing about the readout metric `S/Nz`. A contraction can keep images distinct yet
  push inter-class separation below intra-class noise. The corollary is **silent** on the metric.

**Honest bottom line for W2.** The contraction corollary is a machine-checkable **framing** of the
settle-timecourse result — it proves the reservoir is drive-conditional (own-history erased) and it
supplies the coupling-degeneracy fork whose branch (ii) matches the verdict's language — but it is
**not** an explanation of the reservoir `d′` null, and it must not be sold as "the substrate cannot
separate drives." That conflation is the trap; the corollary's value is precisely in keeping the two
objects apart.

---

## §6 HONEST GAPS / NON-CLAIMS / PROVENANCE

- **Gaps (flagged, not hidden):** (1) the **clamped** `hflow` is not discharged — the full-energy
  `kuramotoFlow` exists (`KuramotoFlowGlobal.lean:310`) but the restricted-field flow is a not-yet-
  written CHEAP-DERIVED mirror; (2) the **into-C** hypothesis (basin/trapping) is a genuine named
  assumption, independent of `hflow`; (3) **ω-nonemptiness** (§1.3) is not automatic on the non-
  compact phase space; (4) the non-degeneracy witness (§2) is a named hypothesis — the unconditional
  clamp-separation is **false** (counterexample §2.1).
- **Non-claims:** nothing here is claimed proven beyond a *composition of existing kernel theorems*.
  No lake was run; no `.lean` edited; no registry touched; no git commit. The four proposed nodes
  (`binding_settle_erases_init_pointwise`, `binding_omegaLimit_indep_of_init`,
  `fixedpoints_ne_of_nondegen`, `restrictedGrad_sub_offset`) are DESIGNED, not yet in the kernel.
- **Provenance log (every anchor opened on disk this session):**

| citation | file:line | claim used | verified |
|---|---|---|---|
| leg (iii) seed | `BindingRelaxation.lean:148` | unique critical point in `C` under `StrictMonoGradOn` | ✓ read |
| `StrictMonoGradOn` def | `BindingRelaxation.lean:137` | the convex-branch binder | ✓ read |
| leg (ii) | `BindingRelaxation.lean:120` | clamped flow ⇒ ω-limit ⊆ {gS=0}; carries `hflow`,`hbdd` | ✓ read |
| leg (ii)-Kuramoto | `BindingRelaxation.lean:164,168,172-175` | `hbdd` AUTOMATIC, only `hflow` frontier | ✓ read |
| leg (i) / defs | `BindingRelaxation.lean:90, 69, 74, 81` | `gS(y)=L†(∇H(ι y))`, clamp = affine embed | ✓ read |
| `kuramoto_bddBelow` | `Kuramoto.lean:51` | `H ≥ −∑\|K\|` | ✓ read |
| full-energy flow / unconditional PLMs | `KuramotoFlowGlobal.lean:310, 327, 338` | `hflow` discharged for FULL energy (Picard–Lindelöf), NOT clamped | ✓ read |
| LaSalle capstone (hardened) | `LaSalle.lean:149` | the machinery leg (ii) rides | ✓ read |
| W1≠W2/W3 scope discipline | `Cancellation.lean:27-31` | dynamics statement ≠ W2 (info-absence at L1) | ✓ read |
| settle-timecourse verdict `d′=10.85` | `L0_KEYED_ROUTER_PREREG_2026-07-07.md:28,53`; `HANDOFF_JUDGMENT_2026-07-06.md:249`; `READOUT_INFOGEOMETRY_2026-07-08.md:39,318`; `READOUT_ML_2026-07-08.md:26` | drive routable / reservoir absent; "drive→reservoir coupling does not transfer discrimination" | ✓ read |
| settle-timecourse rig / smoke `d′≈10.6` | `SETTLE_TIMECOURSE_KEY_PREREG_2026-07-06.md:49` | the rig; drive-vs-reservoir metric | ✓ read |
| generation = binding iterated (frame) | `GENERATION_AS_ROLLING_RELAXATION_2026-07-08.md §3` | survival-by-renewal reading | ✓ read |

*Nothing above is claimed proven or measured beyond the cited kernel nodes and the cited MEASURED
verdict. The corollary's free-state-erasure half is a FREE composition (CONDITIONAL on `hflow`/`hmono`/
into-C); the clamp-preserved half is CONDITIONAL on a non-degeneracy witness and its unconditional form
is REFUTED. No lake, no kernel edit, no git commit.*
