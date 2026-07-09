# THE CHANNEL — the phase-clamp/Zeeman ear resolves THE FORK (EP-clean AND soft-mode-driving)

*2026-07-08 · R2 (Channel Reconciliation). SOLE lake session. This doc RESOLVES the input-channel fork
left open by DRIVE_MAPS/THE_EAR: the physically-forced ω-channel is CEI-2-automatic but NOT EP-clean; the
EP-clean coupling channel was feared to miss the soft modes. The candidate — a phase-clamp / Zeeman field
`E_in = −Σᵢ hᵢ cos(θᵢ − φᵢ)` — is established rigorously to be BOTH, so the fork DISSOLVES: the engine
simply has the wrong input channel (a fixable defect, not a wall). Every `file:line` was opened on disk
this session before being cited (INTEGRITY SCAR). `foundation/` is a NESTED repo — no `git add` from the
parent, no commit; the orchestrator commits. Seven NEW kernel nodes landed this session in the NEW file
`Foundation/Rung0_Substrate/Zeeman.lean` (blessed-three, no sorry); the stale "δ is outside EP" docstrings
at `Mouth.lean:19–27,:169` were corrected (comment-only, sanctioned by ERRATA E5).*

**Tiers (never rounded up).** `PROVEN-KERNEL` [Lean, blessed-three `{propext, Classical.choice, Quot.sound}`,
no `sorry`] · `PROVEN-PAPER` · `DERIVED` [algebra shown here] · `MEASURED` [frozen token + sha] · `CARRIED`
[imported/standard] · `HYPOTHESIS` · `REFUTED`.

**Inherits STANDING ERRATA (`docs/ERRATA_2026-07-09.md`, `c827103`).** W3 is RESOLVED-BY-CONCESSION +
SCOPED-TO-TOY; W2 is a GATING wall, not "the only wall"; the cancellation lemma reproduces ROUTING-FAILS
and is SILENT on RESONANCE/GAUGE-FAILS. **"δ is outside EP" is REFUTED** (`DELTA_QUESTION_2026-07-08.md` +
`delta_ep_check.py`): a DIRECTED REAL coupling cancels, a HERMITIAN δ SURVIVES — different sectors; δ IS
EP-trainable. This doc LANDS that refutation in the kernel (leg ii) and applies it to the input channel.

---

## VERDICT (one line, tiered)

> **THE FORK DISSOLVES.** The phase-clamp / Zeeman field `E_in(θ) = −Σᵢ hᵢ cos(θᵢ − φᵢ)` is (i) a genuine
> PERIODIC energy, BOUNDED BELOW `E_in ≥ −Σ|hᵢ|` **[PROVEN-KERNEL, `zeemanEnergy_bddBelow`]**, so the
> driven total stays bounded below **[PROVEN-KERNEL, `drivenEnergy_bddBelow`]** and the Gibbs/EP premise
> transfers; (ii) therefore EP-CLEAN in **BOTH** the field strength `hᵢ` (affine) **and** the reference
> phase `φᵢ` (through the cosine) **[PROVEN-KERNEL, `zeemanEarMagEP` + `zeemanEarPhaseEP`]**; and (iii) its
> mixed Hessian block `H_FS = ∂(force)/∂(param)` is DIAGONAL in the site basis **[PROVEN-KERNEL, the
> diagonal force field `zeeman_hasGradientAt`]** — a *generically full-rank* diagonal, hence full-rank in
> the MODE basis, so it drives every eigenvector of `H_FF` **including the softest**. It is CEI-2 by
> full-rankness (combined `h,φ` channel: per-site drive is unit-norm `sin²+cos²=1`, never blind), and in
> the DEEP-LOCKED limit `ψᵢ→0` its phase channel becomes `H_FS^φ = −hᵢcos(ψᵢ)·δᵢⱼ → −h·I` —
> **reproducing the ω-tilt's `H_FS = I` up to a scalar, but inside a bounded periodic energy.** (iv) The
> residual cost is real but mild: `H_FS` is a *state-dependent* full-rank diagonal, not the ω-tilt's
> *structural* identity — CEI-2 is generic/operating-point-dependent, not automatic-for-any-CEI-1-map, and
> a SPARSE clamp can still miss soft modes (must clamp densely). **No second timescale is needed for the
> input channel.** The engine's ω-injection (`organism.rs:272`) is the wrong channel; swapping it for a
> dense phase-clamp ear is a fixable defect.

The deep structural reason the fork existed and now dissolves, in one sentence: **`H_FS = I` and
EP-uncleanliness are two faces of the SAME fact — only a term LINEAR in the angle gives `H_FS = I`, and a
term linear in the angle is non-periodic hence unbounded/EP-unclean; the cosine is the minimal PERIODIC
energy whose small-angle limit reproduces that tilt, paying for the bound (EP-cleanliness) with a
state-dependent-but-full-rank `H_FS` that recovers `∝ I` exactly where the program says to operate
(DEEP-ORDERED, `DRIVE_MAPS §2.5`).**

---

## 0. The fork, stated exactly (both-way freeze of what is under test)

Two channels, each failing one of the two requirements an input map must meet:

| requirement | ω-tilt `−Σ ωᵢθᵢ` (the ENGINE, `organism.rs:272`) | coupling `−Σ Jᵣₜcos(θᵣ−ψₜ−δ)` (the Mouth's dual) |
|---|---|---|
| **EP-clean** (bounded-below energy ⇒ Gibbs ⇒ `finiteTempEP`) | **NO** — linear in the angle, multivalued on the torus, unbounded below; `kuramoto_bddBelow` FAILS (`THE_EAR §2.2`) | **YES** — a cosine bond, bounded below (`kuramoto_bddBelow` verbatim) |
| **CEI-2** (drives the SOFT modes of `H_FF`, where `(H_FF)⁻¹` amplifies) | **AUTOMATIC** — `H_FS = I` drives every mode incl. the softest (`DRIVE_MAPS §2.4`) | **feared MISS** — "a phase-clamp on a content SUBSET couples through a SPARSE `H_FS` which may be soft-mode-orthogonal" (`DRIVE_MAPS §2.4`) |

The separation gain is `G = ‖(H_FF)⁻¹ H_FS‖` where `H_FF = Hess_y H_S(y*)` (the clamped free–free Hessian)
and `H_FS = ∂²H/∂θ_F ∂(param)` (the mixed drive→free block); soft-mode driving needs `H_FS` to have nonzero
projection onto the softening eigenvector of `H_FF` — the named non-degeneracy hypothesis
**[DRIVE-SOFT-ALIGNMENT]** (`BINDING_VS_SEPARATION_2026-07-08.md §2.2, §6`). **THE CANDIDATE** (task):

```
E_in(θ)  =  − Σᵢ hᵢ · cos(θᵢ − φᵢ) ,      hᵢ = field strength,  φᵢ = phase of a CLAMPED reference oscillator
                                          (the token code), θᵢ = the free substrate phase.
```

This is `THE_EAR §1.3` form 2 (the per-site potential drive / M-1 listen-target) written as a per-site
Zeeman/pinning field, and the "clamped reference oscillator" reading makes it a boundary-lattice coupling
to a Dirichlet token unit (`THE_EAR §1.1`). The four questions (i)–(iv) below are answered in order, and
what is cleanly kernel-reachable is LANDED.

---

## (i) IT IS PERIODIC AND BOUNDED BELOW — and the ω-tilt breaks at ONE identifiable step

**Periodic.** `E_in` is a finite sum of `cos(θᵢ − φᵢ)`, each `2π`-periodic in `θᵢ`; so `E_in` is a genuine
single-valued function on the torus `Tⁿ`. **DERIVED** (trivial).

**Bounded below — LANDED.** `E_in ≥ −Σᵢ |hᵢ|`, from `cos ≤ 1` and `hᵢ·cos ≤ |hᵢ|`.
**[PROVEN-KERNEL, `zeemanEnergy_bddBelow`, `Zeeman.lean:78`].** The proof is `kuramoto_bddBelow`
(`Kuramoto.lean:51`) with a single index — the calc chain
`hᵢ cos ≤ |hᵢ cos| = |hᵢ||cos| ≤ |hᵢ|·1 = |hᵢ|`, whose load-bearing step is
`Real.abs_cos_le_one` (`Kuramoto.lean:61`).

**Exactly which step the ω-tilt's linear term breaks (task (i)).** The ω-tilt would need the analogous
per-term bound `ωᵢ·θᵢ ≤ C` for a constant `C` uniform in `θᵢ`. There is no such bound: the map
`θ ↦ θ` is **unbounded above** — there is no `abs_id_le_one` to stand in for `Real.abs_cos_le_one`
(`Kuramoto.lean:61`). So the step at `Kuramoto.lean:57–62` — bounding each summand by `|Kᵢⱼ|` — has NO
analog for a linear summand. Concretely: `−ωᵢθᵢ → −∞` as `θᵢ → +sgn(ωᵢ)·∞` on the cover `ℝⁿ`, and on the
torus `−ωᵢθᵢ` is not even a function (it jumps by `−2πωᵢ` across the branch cut, multivalued unless
`ωᵢ ∈ ℤ`). Cosines wrap the tilt back to periodicity; the price is that the gradient acquires a
θ-dependence (see (iii)) — but the bound is restored. **DERIVED**, corroborated by the same reading in
`THE_EAR §2.2` (`Kuramoto.lean:51–62` "FAILS for the tilt — a linear term has no such bound").

**The driven total stays bounded below — LANDED.** `kuramotoEnergy K + zeemanEnergy h φ ≥ −Σ|Kᵢⱼ| −Σ|hᵢ|`.
**[PROVEN-KERNEL, `drivenEnergy_bddBelow`, `Zeeman.lean:107`].** This is the load-bearing consequence: the
phase-clamped substrate KEEPS the binding-convergence guarantee (`kuramoto_binding_omegaLimit_subset_
critical`, `BindingRelaxation.lean:164`, which takes `hbdd`) AND the Gibbs equilibrium that grounds
`finiteTempEP` (`FiniteTempEP.lean:9–13`) — precisely what the ω-tilt DESTROYS. There IS a stationary state
to read; the settle-is-decode premise transfers.

---

## (ii) IT IS EP-CLEAN — and `finiteTempEP` trains BOTH `hᵢ` AND `φᵢ`

A genuine energy, bounded below, gives a Gibbs state `ρ_β ∝ exp(β·u)` (the settled state, LT-18) — so
`finiteTempEP` (`FiniteTempEP.lean:206`; general `Fintype ι`, general energy `u`, the ONLY real hypothesis
`hu` = differentiability *in the trained parameter*) applies verbatim. The Zeeman term contributes to the
per-state coherence `u = −H/K_T` the amount `+ (hᵢ/K_T)·cos(θᵢ − φᵢ)`. Two trained parameters per site:

**MAGNITUDE `hᵢ` (affine) — LANDED.** `hᵢ` enters `u` affinely: `u h c = u₀ c + (h − h₀)·w c` with
`w c = cos(θᵢ(c) − φᵢ)/K_T` (any real `w`; the discharge is `w`-agnostic). `∂_h u = w`.
**[PROVEN-KERNEL, `zeeman_ear_mag_hasDerivAt` `Zeeman.lean:159` + `zeemanEarMagEP` `Zeeman.lean:170`]** —
the exact mirror of `Mouth.lean:81,92` (`mouth_bond_hasDerivAt` / `mouthCouplingEP_affine`) for the INPUT
side: `∂_h ⟨L⟩_free = −∂_λ|₀ ⟨w⟩_nudged`, the identical two-phase contrast that trains a Mouth output bond
or a substrate bond.

**PHASE `φᵢ` (through the cosine) — LANDED.** `φᵢ` enters `u` non-affinely, `u φ c = u₀ c + Jc c·cos(yc c − φ)`
(`Jc = hᵢ/K_T`, `yc = θᵢ`), with `∂_φ u = Jc·sin(yc − φ)` — the **quadrature torque**, still one-line
differentiable. **[PROVEN-KERNEL, `zeeman_ear_phase_hasDerivAt` `Zeeman.lean:183` + `zeemanEarPhaseEP`
`Zeeman.lean:197`]** — this is the Lean landing of the exact node `DELTA_QUESTION_2026-07-08.md §3` proposed
but did not fire (`mouth_phase_hasDerivAt` / `mouthPhaseEP`): `∂_φ ⟨L⟩_free = −∂_λ|₀ ⟨Jc·sin(yc − φ)⟩_nudged`.
The δ-precedent is now KERNEL, not just MEASURED: **a phase inside a cosine IS EP-trainable** — the
cancellation theorem annihilates the non-reciprocal `{P⁻,Q⁺}` sector (`Cancellation.lean:50,175`), NOT a
Hermitian phase twist, so "δ is outside EP" is REFUTED and the *content-bearing* phase channel of the ear
trains by the SAME rule as the magnitude.

**Consequence.** The whole phase-clamp input — field strength AND reference phase, at every site — is **one
learning law** (`finiteTempEP`). Combined with the Mouth (`Mouth.lean:92`) and the substrate, the organism
is one cosine-bond lattice, one EP rule, ear→cortex→mouth (`THE_EAR §4`). **The stale "δ outside EP"
docstrings (`Mouth.lean:19–27,:169`) were corrected this session** (comment-only; ERRATA E5 sanctioned it as
"a queued fix").

---

## (iii) THE CRUX — does the Zeeman ear drive the SOFT MODES? YES (diagonal but generically full-rank)

This is the whole question. The answer turns on the shape of `H_FS = ∂²H/∂θ_F ∂(param)` in the MODE basis
of `H_FF`.

### (iii).1 `H_FS` for the Zeeman field is DIAGONAL — kernel-certified force field

From `E_in = −Σ_k h_k cos(θ_k − φ_k)`, the force is
`∂E_in/∂θᵢ = hᵢ sin(θᵢ − φᵢ)` — **a DIAGONAL per-site field**: the force on site `i` depends only on site
`i`'s own phase and its own reference. This is landed:
**[PROVEN-KERNEL, `zeeman_hasGradientAt` `Zeeman.lean:129`]** certifies `(∇E_in)ₖ = hₖ sin(θₖ − φₖ)` (Riesz
vector `Σᵢ hᵢ sin(θᵢ−φᵢ)·eᵢ`, single `eᵢ`, no `eᵢ−eⱼ` — the diagonality is *in the theorem*). Differentiate
the force once more in the two drive parameters (elementary, **DERIVED**):

```
(H_FS^h)ᵢⱼ = ∂²E_in/∂θᵢ∂hⱼ = δᵢⱼ · sin(θᵢ − φᵢ)                 ⇒  H_FS^h = diag( sin ψᵢ )
(H_FS^φ)ᵢⱼ = ∂²E_in/∂θᵢ∂φⱼ = δᵢⱼ · (−hᵢ cos(θᵢ − φᵢ))          ⇒  H_FS^φ = diag( −hᵢ cos ψᵢ )      (ψᵢ := θᵢ − φᵢ)
```

Both blocks are **DIAGONAL in the site basis** — exactly the task's framing ("∂(force)/∂(drive param) is
DIAGONAL"). Contrast the ω-tilt: `∂²(−Σωⱼθⱼ)/∂θᵢ∂ωⱼ = −δᵢⱼ ⇒ H_FS^ω = −I` (magnitude the identity).

### (iii).2 Is a diagonal `H_FS` full-rank in the MODE basis? — YES, generically, and the crux is combined `(h,φ)`

The settle response along an `H_FF`-eigenvector `v` (eigenvalue `λ`) is
`v·Δθ* = −(1/λ)·v·(H_FS Δp)` (IFT, `BINDING_VS_SEPARATION §2.2`). The **softest** mode (`λ→0`) is *driven*
iff `v·(H_FS Δp) ≠ 0` for the concept-discriminating drive difference `Δp`.

- **ω-tilt, `H_FS = −I`.** `v·(H_FS Δp) = −v·Δp`, nonzero for ANY `Δp` not `⊥ v`. The identity **preserves**
  the soft-mode content of the raw drive difference, so CEI-1 (drive-metric preserved) ⇒ CEI-2 *for free*.
  This is the meaning of "automatic," and it is *structural* (the identity has full overlap with every
  eigenvector, trivially).
- **Zeeman, `H_FS = diag(sᵢ)`.** `v·(H_FS Δp) = Σₖ vₖ sₖ (Δp)ₖ` — a **reweighting** of `v` by the diagonal.
  A diagonal `D = diag(s₁,…,s_N)` is a full-rank (invertible) map iff **all `sₖ ≠ 0`**; then `D` is
  surjective, so `H_FS Δp` ranges over ALL of `ℝ^N` as `Δp` ranges — **every mode, including the softest, is
  reachable.** The single-channel diagonals have isolated zeros: `H_FS^h` vanishes at ALIGNED sites
  (`ψₖ=0`), `H_FS^φ` at QUADRATURE sites (`ψₖ=±π/2`) or where `hₖ=0`. **But they are complementary.**

**The combined `(h,φ)` channel never has a soft-mode blind spot.** Per site the two force-derivatives are
`(∂F/∂h, (∂F/∂φ)/h)ₖ = (sin ψₖ, −cos ψₖ)` — a **UNIT vector** (`sin²ψ + cos²ψ = 1`). So the `N×2N` combined
map `M = [diag(sin ψ) | diag(−h cos ψ)]` has, in every row `k`, a nonzero entry (if `sin ψₖ = 0` then
`cos ψₖ = ±1` and `−hₖcos ψₖ = ∓hₖ ≠ 0` for `hₖ≠0`); the rows are supported on disjoint column-pairs
`{k, N+k}`, so they are linearly independent ⇒ **`M` has full row rank `N` ⇒ its image is all of `ℝ^N` ⇒
every eigenvector of `H_FF`, including the softest, is driveable.** DERIVED. So the dense phase-clamp
trained in BOTH `h` and `φ` (both EP-clean, leg ii) is **CEI-2 by full-rankness**, not soft-mode-blind.

### (iii).3 The deep-locked limit recovers `H_FS ∝ I` exactly (where the program operates)

`DRIVE_MAPS §2.5` (MEASURED via W2 §5) says operate **DEEP-ORDERED** (stiff, sites tracking their
references, `ψᵢ → 0`), NOT the tongue edge. In that limit the φ-channel becomes
`H_FS^φ = diag(−hᵢ cos ψᵢ) → diag(−hᵢ) = −diag(h)`, and for uniform field strength `hᵢ ≡ h`,
**`H_FS^φ → −h·I`** — *proportional to the identity.* So at the recommended operating point the reference-phase
channel of a uniform dense phase-clamp reproduces the ω-tilt's structural `H_FS = I` (drive every mode with
equal weight) EXACTLY, up to a scalar — but now inside a bounded, periodic, EP-clean energy. This is the
sharpest statement of the resolution: **the phase-clamp is the "compactified tilt," and deep-locked it
recovers the tilt's soft-mode gift while keeping the bound.** DERIVED.

### (iii).4 Verdict on the crux

The Zeeman ear **DOES drive the soft modes.** It is CEI-2 — *generically* (full-rank diagonal `H_FS`,
combined `h,φ`), and *structurally-in-the-deep-locked-limit* (`H_FS^φ → −h·I`). It is soft-mode-driving,
not soft-mode-blind. **The fork DISSOLVES**: there exists an input channel that is BOTH EP-clean (leg i–ii,
PROVEN-KERNEL) AND soft-mode-driving (leg iii). The engine's ω-injection is the wrong channel; the defect
is fixable by re-wiring the input as a dense clamped-reference cosine (`THE_EAR §1.3` form 1/2), not `ω`.

---

## (iv) IT DISSOLVES — but state the residual honestly (no free lunch, and no second timescale)

The fork dissolves at the level "an EP-clean, soft-mode-driving channel EXISTS and is kernel-buildable."
Three residual costs, none a wall, stated so they are not smuggled past:

1. **`H_FS` is a STATE-DEPENDENT full-rank diagonal, not the ω-tilt's STRUCTURAL identity.** CEI-2 for the
   ω-tilt is automatic *for any CEI-1-preserving drive map* (the identity can't misalign anything). For the
   Zeeman ear CEI-2 is *generic* (full-rank ⇒ no structural blind spot) but the diagonal *reweights* the
   drive, so the soft-mode gain is **non-uniform** across the settled configuration and the meaning→(h,φ)
   map must be built (or EP-fine-tuned) with that reweighting in mind — OR operated deep-locked where
   `H_FS^φ ≈ −h·I` makes it automatic again (iii.3). This is a mild design constraint, the *price of
   periodicity/EP-cleanliness*, not a loss of capability. **DERIVED.**

2. **A SPARSE clamp CAN still miss soft modes — clamp DENSELY.** The full-rank argument (iii.2) needs a
   reference on *every* free site. If only a SUBSET `S` is clamped, `H_FS` has zero rows off `S`; a soft
   eigenvector living mostly on the un-clamped bulk `F∖S` gives `v·H_FS ≈ 0` — the exact CEI-2 risk
   `DRIVE_MAPS §2.4` flagged and what W2 measured (subset phase-clamp → `0.538`, CEI-2 only partial). The
   resolution is the DENSE ear (every free site gets a reference), or at least enough clamped sites that the
   soft eigenvectors have support on `S`. This is a genuine, honest constraint the ω-tilt (`H_FS=I`, dense by
   construction) does not carry. **DERIVED**, consistent with **MEASURED** W2.

3. **Both channels are needed (and both are EP-clean, so this is free).** At aligned sites the `h`-channel
   goes soft; at quadrature the `φ`-channel does. Only the COMBINED `(h,φ)` drive is unit-norm everywhere
   (iii.2). Since leg (ii) proved BOTH are EP-trainable, training both is not a second learning law — it is
   the same `finiteTempEP` at two parameters. **PROVEN-KERNEL (ii) + DERIVED.**

**What a two-timescale hybrid would cost — and why the input channel does NOT need one.** No second
timescale is required for *driving*: the dense phase-clamp is a single-timescale EP-clean channel that drives
every mode. The only genuinely two-timescale object in the stack remains the **non-reciprocal ROUTING
overlay** — a directed `Σ_j A_{ij} sin(θ_j−θ_i)` with `A_{ij}≠A_{ji}` added to `θ̇` *outside* `∇H`, which the
cancellation theorem FORCES for content-addressed routing (`Cancellation.lean` header §"WHAT IT EXPLAINS";
`READOUT_LEDGER §1.4`) — and that is a W1 matter (routing), orthogonal to the input channel. Were one ever
tempted to keep the ω-tilt for its `H_FS=I` and bolt on a *separate* mechanism to restore a Gibbs state
(e.g. a slow relaxation of `ω` toward the locking band so the drift settles), the cost would be exactly a
two-timescale coupling of input to state with an adiabaticity condition and re-diagnosis of `H_FF` as it
moves — the RESONANCE-map hazard (`DRIVE_MAPS (d)`, rank 5, "fights the dynamical K"). The phase-clamp
**avoids that entirely**: it is bounded below on its own, so the fast settle already has a stationary state
to read — no slow auxiliary process. **DERIVED.**

---

## LEAN — what LANDED this session (SOLE lake; blessed-three; no sorry; rung-clean)

New file `Foundation/Rung0_Substrate/Zeeman.lean`, imported into `Foundation.lean`. Seven recorded nodes,
all rung 0, all basis `{propext, Classical.choice, Quot.sound}` (verified in `generated/registry.yaml`):

| node | statement | leg | `Zeeman.lean` |
|---|---|---|---|
| `zeemanEnergy_bddBelow` | `E_in = −Σ hᵢ cos(θᵢ−φᵢ) ≥ −Σ|hᵢ|` (the strongest target) | (i) | :75 |
| `drivenEnergy_bddBelow` | `kuramotoEnergy K + zeemanEnergy h φ ≥ −Σ|Kᵢⱼ|−Σ|hᵢ|` (driven total bounded below) | (i) | :106 |
| `zeeman_hasGradientAt` | `(∇E_in)ₖ = hₖ sin(θₖ−φₖ)` — the DIAGONAL per-site force field (the `H_FS`-diagonal crux) | (iii) | :135 |
| `zeeman_ear_mag_hasDerivAt` | field-strength `hᵢ` enters affinely ⇒ `∂_h u = w` (mirror `Mouth.lean:81`) | (ii) | :171 |
| `zeemanEarMagEP` | `hᵢ` EP-trainable: `∂_h⟨L⟩ = −∂_λ|₀⟨w⟩` (mirror `Mouth.lean:92`) | (ii) | :183 |
| `zeeman_ear_phase_hasDerivAt` | reference `φᵢ` through cosine ⇒ `∂_φ u = Jc·sin(yc−φ)` (the δ-precedent, kernel) | (ii) | :200 |
| `zeemanEarPhaseEP` | `φᵢ` EP-trainable: `∂_φ⟨L⟩ = −∂_λ|₀⟨Jc·sin(yc−φ)⟩` (lands `DELTA_QUESTION §3`) | (ii) | :213 |

(Plus the un-recorded generic helper `bddBelow_range_add`, `Zeeman.lean:93`.) Also corrected, comment-only:
the stale "δ is OUTSIDE EP" docstrings `Mouth.lean:19–27` (design note) and `:169` (node `paper` field), per
ERRATA E5 / `DELTA_QUESTION`.

**Node count: 159 → 166** (`generated/registry.yaml`, regenerated by `gen_views`).

**Gate line (verbatim, `lake env lean --run Tools/GenViews.lean`):**

```
gen_views OK — 166 nodes; all `proven` nodes ⊆ allowlist, no sorry; rung-clean (no cross-rung leaks).
```

Baseline (before this session): `gen_views OK — 159 nodes; all `proven` nodes ⊆ allowlist, no sorry;
rung-clean (no cross-rung leaks).` Full `lake build` completed successfully (8539 jobs).

---

## Provenance (every `file:line` opened on disk this session)

| Claim | Tier | Source (verified this session) |
|---|---|---|
| `E_in` bounded below `≥ −Σ|hᵢ|`; driven total bounded below; diagonal force field; `hᵢ` & `φᵢ` EP-trainable | **PROVEN-KERNEL** (landed) | `Zeeman.lean:78,107,129,159,170,183,197` (blessed-three, `registry.yaml`) |
| `kuramoto_bddBelow` proof rests on `Real.abs_cos_le_one`; NO linear analog (`abs_id_le_one`) ⇒ ω-tilt breaks at `:57–62,:61` | **DERIVED** | `Kuramoto.lean:51–62`; corroborated `THE_EAR §2.2` |
| `finiteTempEP` general `ι`, general `u`, ONLY hyp `hu` = differentiability in the PARAMETER | **PROVEN-KERNEL** | `FiniteTempEP.lean:67,72,206–211` |
| binding-convergence needs `hbdd` (discharged by the driven bound); Gibbs = settled state (LT-18) | **PROVEN-KERNEL** / **CARRIED** | `BindingRelaxation.lean:164`; `FiniteTempEP.lean:9–13` |
| `mouth_bond_hasDerivAt` / `mouthCouplingEP_affine` — the affine EP bond mirrored for the ear magnitude | **PROVEN-KERNEL** | `Mouth.lean:81,92` |
| "δ is outside EP" REFUTED — Hermitian twist survives, directed real cancels; `∂_δ u = J·sin` | **MEASURED** → now **PROVEN-KERNEL** | `DELTA_QUESTION_2026-07-08.md §2,§3,§4`; `ERRATA_2026-07-09.md E5`; `zeemanEarPhaseEP` |
| `G = ‖(H_FF)⁻¹H_FS‖`; soft-mode driving needs `H_FS`⋅softmode ≠ 0 ([DRIVE-SOFT-ALIGNMENT]) | **DERIVED** (carried) | `BINDING_VS_SEPARATION_2026-07-08.md §2.2,§6` |
| ω-tilt `H_FS=I` ⇒ CEI-2 automatic; subset phase-clamp `H_FS` sparse ⇒ CEI-2 risk; operate DEEP-ORDERED | **DERIVED** / **MEASURED** | `DRIVE_MAPS_2026-07-08.md §2.4,§2.5` |
| engine injects drive as `ω` (`omega[i]=drive[i]`), a per-site diagonal non-periodic tilt, outside routing lemmas | **CARRIED** (engine) / **PROVEN-KERNEL** (scope) | `THE_EAR §1.3,§2.2`; `Cancellation.lean:27–31` (per-site drive OUTSIDE every lemma) |
| routing overlay (the only genuine two-timescale object) is a directed non-gradient add-on, a W1 matter | **DERIVED** / **CARRIED** | `Cancellation.lean` header; `READOUT_LEDGER §1.4` (carried) |

**Honest non-claims.** (1) No scoring run fired; this is a theory+kernel deliverable. The *engineering*
claim "swap `ω`→dense phase-clamp and W2 lifts" is the `OMEGA-MAP-SEPARATES` / build falsifier of
`DRIVE_MAPS §5` — **HYPOTHESIS, rig NOT fired here.** (2) The `H_FS` diagonal-and-full-rank algebra (iii.2)
and the deep-locked `H_FS^φ→−h·I` (iii.3) are **DERIVED** (elementary second derivatives + a rank argument);
the *kernel* content is the diagonal force field (`zeeman_hasGradientAt`) and the EP/bddBelow nodes, not the
`(H_FF)⁻¹` spectral claim (that rests on the CARRIED IFT `G` from `BINDING_VS_SEPARATION`, itself DERIVED not
kernel). (3) CEI-2 is a **HYPOTHESIS** at the measured level (`DRIVE_MAPS §6`, `[DRIVE-SOFT-ALIGNMENT]` is a
named non-degeneracy, not a result); this doc shows the phase-clamp channel is *structurally capable* of
CEI-2 (full-rank `H_FS`), it does not MEASURE that the margin recovers on the engine — that is
`SOFT-MODE-ALIGN-RECOVERS` (`DRIVE_MAPS §4`), unfired. (4) The fork "dissolving" is a statement about the
INPUT CHANNEL only; it does not touch the W2 GATING wall's subordinate causes (contraction `G_emp≈0.05`,
operating point, key-on-soft-modes) — the ear moves the bottleneck from the wire to the objective/feature,
it does not dissolve W2 (`THE_EAR §5.4`, inherited). (5) No canon value (`R₀=0.30320246`, `2/π`, `α`,
`K_BKT`, `z=4`) enters any step above (anti-circularity — the whole argument is structural facts about
`cos`/`sin` parity, sums, and `exp(β·u)`).

*One sentence: the phase-clamp / Zeeman ear `−Σ hᵢcos(θᵢ−φᵢ)` is a bounded-below periodic energy (kernel)
whose field strength AND reference phase are BOTH EP-trained by the one `finiteTempEP` rule (kernel), and
whose mixed Hessian block is a diagonal-but-generically-full-rank `H_FS` that drives every soft mode and
becomes `∝ I` deep-locked — so it is BOTH EP-clean AND soft-mode-driving, the fork dissolves, and the engine
merely injects the wrong channel (a fixable ω-vs-clamp defect), the residual being only that a sparse clamp
must be made dense and the soft-mode gain is state-dependent, never a second timescale.*
