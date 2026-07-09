# THE PHYSICS OF STATE→SYMBOL — a physical-readout taxonomy, tiered and ranked (2026-07-08)

**STATUS: THEORY / TAXONOMY.** No lake, no Lean node touched, no rig code, no run, no heavy compute,
no git commit. `foundation/` is a nested repo — no `git add` from the parent; the orchestrator
commits. This document does one thing: it asks *what a readout IS, physically*, frames the five
candidate readouts as **measurements / observables** on the settled coherence field, and ranks them
by promise against the physics we already have — kernel nodes, certs, and frozen tokens, each verified
on disk and cited `file:line`.

**Provenance discipline (INTEGRITY SCAR honored).** Every `file:line` below was opened and read this
session. Where a claim rests on an engine-side `.rs` file I did not open directly, it is cited *through*
the foundation doc that quotes it (named as such), never as if read firsthand. Kernel state at read
time: `generated/registry.yaml` (the running ledger); the nodes cited are the ones in the files read.

**Collision note.** `experiments/ep_kuramoto/rolling_ep.py` and `docs/ROLLING_EP_PREREG_2026-07-08.md`
were treated **READ-ONLY** (a live agent owns them); nothing here edits them. This file is new and
owned only by this track.

**Tier legend (never rounded up; a NULL is a result).**
`PROVEN-KERNEL` (a named Lean theorem, blessed-three axiom basis `{propext, Classical.choice,
Quot.sound}`, no sorry) · `PROVEN-PAPER` · `DERIVED` (elementary math under stated assumptions) ·
`MEASURED` (read from a fired rig, scale + caveat stated) · `CARRIED` (used, not derived) ·
`HYPOTHESIS` (the thing a future rig would test) · `REFUTED` (a frozen negative token).

---

## 0. WHAT A READOUT IS, PHYSICALLY

The Mouth maps a **settled** lattice state — phases `θ ∈ [−π,π)^N` on a torus, or equivalently the
position of that state in the coupling manifold `K` selects — to a **discrete token** `t ∈ {1..V}`.
Physically this is a **measurement**: a projection of a continuous, gauge-degenerate configuration
onto a finite symbol alphabet. Every candidate below is one choice of **observable**. The question
that decides them is not "is the information *present*" — the program has shown twice it can be
(`SETTLE_TIMECOURSE`, `DEEP_SUBSTRATE_DIAGNOSIS`) — but **which observable of the settled state carries
the content-distinguishing, paraphrase-invariant part without being erased by the collective mode.**

Three physical facts frame the whole taxonomy; each is load-bearing and cited below in place:

1. **The settle is a clamped relaxation (the binding atom).** A token step is: clamp a subset `S`,
   let the free sites `F = Sᶜ` descend the *restricted* energy `H_S(y) = H(e₀ + Ly)`, gradient
   `L†(∇H(ι y))` — `restrictedEnergy_hasGradientAt` (`Foundation/Rung0_Substrate/BindingRelaxation.lean:90`,
   **PROVEN-KERNEL**); the clamped flow converges to the joint critical set
   (`kuramoto_binding_omegaLimit_subset_critical`, `BindingRelaxation.lean:164`, **PROVEN-KERNEL** modulo
   the standing `hflow` Flow frontier). **The readout reads a fixed point of a symmetric,
   EP-clean gradient flow.** This is why the cancellation theorem (below) does *not* automatically kill
   a *passive* readout the way it kills content-*routing*.

2. **The collective QLRO mode dominates the fully-settled state.** At criticality
   (`K_CRIT = 0.90`, the finite-size QLRO edge), a raw fingerprint read of the reservoir at *full*
   settle depth carries `d′ ≈ 1.0` — one distinguishable mode-class — while the *same* content read at
   the L0 **drive** carries `d′ ≈ 10.6` (`SETTLE_TIMECOURSE_KEY_PREREG_2026-07-06.md:21,49,90,143`;
   frozen token `settle-timecourse MIXED, winner=RAW`, `STATE.md:69`). The settle **washes** the
   per-site content into the global order parameter. Any readout that reads a *global average* inherits
   this washout.

3. **The invariant meaning is in the coupling MANIFOLD, not the surface histogram (WORLD_I).** The
   coupling manifold holds paraphrase-invariant structure (distinct facts near-orthogonal, paraphrases
   `cos 0.6–0.72`) but the histogram/PLM *key* discards it, collapsing cross-context to `d′ → 1`
   (`DG_KEY_ENCODER_PREREG_2026-07-06.md:31–34,102–113`; frozen token `DG-FAILS-INFO-ABSENT`
   `062cd39`, `STATE.md:67`). **The invariance problem is a WRONG-READOUT problem** (their words,
   `DG_KEY:112`) — a measurement pointed at the wrong observable.

### 0.1 The evidence the readout IS the bottleneck (verified on disk)

| # | evidence | token / tier | anchor |
|---|---|---|---|
| 1 | deployed Mouth = 2-layer MLP on `last_phase_delta` (a single `|Δθ|` per node — magnitude-only, phase-blind); 0.510 win-rate, ~10% PPL | HYPOTHESIS (bottleneck), indicted | `LIVING_MIND_ARCHITECTURE_2026-07-06.md:130`; the input object per `WINDING_READOUT_DESIGN_2026-07-05.md:34,117` (cites `phase_momentum.rs:2-10`, `living_mind.rs:72`) |
| 2 | best structured readout of a STATIC settle misses margin (`Δ+0.036 ≪ 0.15`) | `SUBSTRATE-NOT-READOUT` `9b9b6d9` | `STATE.md:78`; design `WINDING_READOUT_DESIGN_2026-07-05.md §5.3` |
| 3 | even the SUPERVISED (LDA) upper bound cannot lift `d′` off ~1.0 at the L1 readout | `DG-FAILS-INFO-ABSENT` `062cd39` | `STATE.md:67`; `DG_KEY_ENCODER_PREREG_2026-07-06.md:25,173` |
| 4 | substrate CARRIES the signal (MLP head 0.825 at gap Δ=1) but the emergent **codeword-decode** reads only 0.70; exact-BPTT ceiling ~0.6–0.7 *because of* this readout | build-time disclosure (not a frozen verdict) | `experiments/ep_kuramoto/rolling_ep.py:572-578` (READ-ONLY) |
| 5 | engine precedent: bp-off learning moved PPL −46% then **regressed at the readout** | MEASURED | per `ROLLING_EP_PREREG_2026-07-08.md:169-173` (cites `l0_clr.rs:11-12`) |

### 0.2 The load-bearing existing theory — the cancellation theorem, read for the READOUT

The cancellation theorem (`LIVING_MIND_ARCHITECTURE_2026-07-06.md:2209-2241`, **DERIVED**) is stated for
*routing*: an asymmetric affinity `A_ij` entering the cosine energy produces a force
`f_i = Σ_j (A_ij + A_ji) sin(θ_j − θ_i)` that depends **only on the symmetric part** `A_ij + A_ji`; the
antisymmetric part **cancels identically** (`:2219-2220`). Query≠key asymmetry — the thing that makes
attention *route* — cannot live inside any energy. **This is a statement about the DYNAMICS force, not
the passive readout.** Its bearing on the readout is precise and two-sided:

- **It does NOT forbid a passive readout.** A readout is a measurement of a *fixed point* of the
  symmetric flow (fact 1), not an asymmetric force injected into the flow. So a matched-filter,
  eigenmode, topological, or basin readout is *not* killed by S2 — none of them asks the energy to
  carry an antisymmetric coupling.
- **It DOES kill the naive order-parameter readout, by the same algebra one level up.** The `A ≡ 0`
  corner of the gauge scout is analytically the order-parameter/mean-field readout: with no
  content-offset the output "relaxes to the sum of *all* values — the global average — which under
  distinct/bijective values carries no single value ⇒ chance. **This reproduces ROUTING-FAILS
  analytically**" (`LIVING_MIND_ARCHITECTURE_2026-07-06.md:2274-2277`, **DERIVED**). The per-site
  content cancels into a 2-DOF global order parameter exactly as the antisymmetric coupling cancels
  into the force. **Candidate (a) below is this corner.**

So the taxonomy splits cleanly: **(a) is the corner the cancellation kills; (b)–(e) are passive
observables it leaves standing, and they are ranked by how much of the *structure the settle preserves*
each one actually reads.**

---

## 1. THE FIVE CANDIDATE READOUTS AS OBSERVABLES

### (a) Order-parameter / mean-field projection — **REFUTED (the corner the cancellation kills)**

**What is measured.** The global order parameter `R e^{iψ} = (1/N) Σ_j e^{iθ_j}`, or a linear
projection of the mean field; token = argmax of a linear map on `(R cosψ, R sinψ)` (and its low-`|k|`
generalisation `F2`, the phase-field slow modes).

**Why it fails — three convergent reasons, each cited.**
1. **Dimensional.** The mean field is a single complex number: **2 real DOF**. It cannot separate `V`
   distinct tokens for `V > 2`. The order parameter is a *dial*, not an *address* — it is exactly
   `R₀(K) = I₁/I₀`, the monotone coherence scalar (`R0_two_div_pi_bound`,
   `Foundation/Rung0_Substrate/R0Interval.lean:253`, **PROVEN-KERNEL**, value `0.30320246` at `K=2/π`).
   A one-dimensional dial reads *how* coherent, never *which* content.
2. **The washout (fact 2).** At full settle the collective QLRO mode dominates; the reservoir
   mean-field read is the `d′ ≈ 1.0` floor (`SETTLE_TIMECOURSE:90` "the collective QLRO mode dominates;
   the DG-tested washed floor `d′≈1.0`"). Averaging *is* the washout.
3. **The cancellation (§0.2).** The mean-field readout is the `A ≡ 0` global-average corner, proven to
   carry no single value ⇒ chance (`LIVING_MIND_ARCHITECTURE:2274-2277`). And the structural
   (Fiedler) channel that *could* have moved content around the mean is **budget-neutral**:
   `Σ_i (g_i − ⟨g⟩) = 0` (`fiedler_sum_zero`, `Foundation/Rung0_Substrate/Fiedler.lean:26`,
   **PROVEN-KERNEL**) — it redistributes but cannot change the scalar mean. The mean-field observable is
   the one the physics most sharply forbids.

**Tier: REFUTED** as a content readout (naive mean field / global order parameter). It survives only
as a **coherence gate / homeostat sensor** — reading *whether* the state is at the edge (`R₀`, the E1
certificate), which is its correct job, not token emission.

---

### (b) Matched-filter / template-overlap — nearest codeword on the manifold — **DERIVED-ADMISSIBLE + MEASURED-under-decodes; the manifold variant is the untested lead**

**What is measured.** `t̂ = argmin_v Σ_i (1 − cos(θ_{R,i} − code_{v,i}))` — the nearest phase-codeword on
the readout ring, a pure function of the settled state and a fixed codebook. **This is exactly the
rolling-EP *emergent* readout** `decode_verb` (`experiments/ep_kuramoto/rolling_ep.py:242`, READ-ONLY:
"nearest verb-codeword on R (ring distance) … carries NO parameters beyond the fixed codebook"). The
matched-filter *template* can be the raw phase, the **PLM mode fingerprint**, or the coupling-manifold
coordinate.

**Why it might avoid the cancellation.** It reads a fixed point of the symmetric settle (fact 1); no
asymmetric coupling is injected. The natural template — the PLM mode fingerprint
`c_k(Φ) = (1/m(m−1)) Σ_{α≠β} e^{ik(Φ_α−Φ_β)}` — is a **certified-stable** readout object:
**Lipschitz** in the cluster phases (`plmFingerprint_lipschitz`, `Foundation/Rung0_Substrate/ModeMap.lean:101`,
**PROVEN-KERNEL**: `‖c_k(Φ)−c_k(Φ')‖ ≤ k·2·δ`), **gauge-invariant** under global phase rotation
(`plmFingerprint_phase_shift`, `ModeMap.lean:76`), and **relabeling-invariant**
(`plmFingerprint_perm`, `ModeMap.lean:88`). A matched filter on a Lipschitz, gauge-and-permutation-
invariant feature is exactly the kind of measurement that *should* be robust to the gauge degeneracy of
the torus.

**Why it might not — two measured cautions, both scale-sensitivity bites the program has already felt.**
1. **The raw nearest-codeword *under-decodes*.** At the toy scale the emergent cos-overlap decode reads
   **0.70** where a learned MLP head reads **0.825** on the same settled state (gap Δ=1;
   `rolling_ep.py:572-578`, READ-ONLY build-time note); the smoke json records emergent `0.125` vs MLP
   `0.75` at a still smaller scale (`rolling_ep_results_smoke.json`). The cos-overlap template **dilutes**
   — this is the program's third named metric bite (**cos-overlap dilution**): summed
   `1 − cos` distances lose margin as `N` and `V` grow because every codeword contributes noise to
   every comparison.
2. **On the WRONG feature it collapses cross-context.** The *histogram/PLM* template is the exact object
   that scored the `0.088` floor with `d′ → 1` under even the supervised bound
   (`DG_KEY_ENCODER_PREREG_2026-07-06.md:25`; `DG-FAILS-INFO-ABSENT`). The fingerprint discriminates
   *in-context* but collapses *cross-context* — WORLD_I again: **the histogram key discards the manifold
   structure** (`DG_KEY:31-34`).

**The lead this leaves standing (HYPOTHESIS).** Matched-filter on the **coupling-manifold coordinate** —
the mean-pooled / rank-`k` coupling-manifold position, not the surface histogram — is the WORLD_I
readout, explicitly pre-scoped and **never fired** (`DG_KEY:102-113`, MANIFOLD-KEY, `HYPOTHESIS`). It is
the same object as (d)'s eigenvector projection (see §2).

**Tier: DERIVED** (admissible — the cancellation does not forbid it; the template is a PROVEN-KERNEL
stable feature) **+ MEASURED** (raw cos-overlap on surface features under-decodes / collapses
cross-context) **+ HYPOTHESIS** (manifold-coordinate template untested). Promise: **medium** — conditional
on reading the coupling-manifold coordinate and on a decode rule that does not dilute (a learned or
whitened metric, not raw summed `1−cos`).

---

### (c) Topological readout — winding number / defect charge / homotopy class — **PROVEN-KERNEL discrete-by-construction, but REFUTED-at-operating-point for imprint-and-carry**

**What is measured.** The plaquette loop-sum `w = (1/2π) Σ wrap(Δθ) ∈ {−1,0,+1}` (net enclosed vortex
charge by lattice Stokes), or the two non-contractible toroidal holonomies — a **homotopy class,
discrete BY CONSTRUCTION** (`WINDING_READOUT_DESIGN_2026-07-05.md §2 F4`; `WINDING_ADDRESS_PREREG:120-152`,
loop-sum a "pure function of θ", tier STANDARD, cites `topology.rs:29,340,372`).

**Why it is robust to continuous noise — the strongest *a-priori* case in the taxonomy.** A smooth flow
**cannot change a homotopy class**: to erase an imprinted `+1` vortex the field must *tear its core*
(vortex/antivortex annihilation or a core hop) — a non-smooth event. This is not a hope; it is the
codim-2 winding physics, kernel-certified. The band-touching / vortex condition is `f(k) = 0` for
ℂ-valued `f` — **two** real conditions, so **codimension 2, independent of `d`**
(`codim_two_kernel`, `Foundation/Rung2_Matter_3D/CodimTwo.lean:39`, **PROVEN-KERNEL**; `d=3` ⇒ a
persistent nodal *line* that cannot annihilate pointwise, `codim_two_nodal_line`, `CodimTwo.lean:55`).
The winding IS the topological charge: the far-field `1/r` profile is **the winding per unit
circumference**, `g·(2πr) = 2π ⇒ g = 1/r` (`vortex_azimuthal_gradient`,
`Foundation/Rung0_Substrate/VortexMarginality.lean:316`, **PROVEN-KERNEL**), and above the marginal
coupling a free vortex is **confined** — `F(R) = (πK−2)log(R/a) > 0`, strictly increasing in `R`
(`vortex_marginality` / `vortex_free_energy_binding`, `VortexMarginality.lean:69,117`, **PROVEN-KERNEL**).
A confined, integer, gauge-invariant charge is the ideal *digital* readout: no cancellation dilution,
no gauge degeneracy, a hard `{−1,0,+1}` alphabet.

**Why it does not help *here* — the frozen negative, stated at full strength.** The one time winding was
*written* as an address and carried through the settle, it returned **`NO-SEPARATION-WINDOW`** (`19149d3`,
`STATE.md:70`; `WINDING_ADDRESS_PREREG_2026-07-07.md` AMENDMENT + §5b). The carry-sweep (3 seeds,
`L=16`) measured, for both the winding and a matched Gaussian bump, the retained fidelity vs carry
length:

| carry `N_SETTLE` | winding fidelity | continuous fidelity | separated? |
|---|---|---|---|
| 60 | 0.917 | 0.808 | no |
| 200 | 0.528 | 0.557 | no (they cross) |
| 600 | 0.101 | 0.259 | no |

The imprinted winding **decays FASTER** than the smooth bump (they cross at carry ≈ 200), because at
criticality the substrate's own **equilibrium vortex density** (`EDGE_MEMORY_V2`) annihilates or
core-hops the imprinted pair out of the readout loop faster than diffusion spreads the bump.
**Topological protection buys nothing at this operating point** — a real physics finding about vortex
lifetime vs. diffusive spreading, not a coding bug (the write is clean; the *carry* kills it).

**The honest reading for the READOUT (vs the address).** Winding fails as an *imprinted address*, but
that is a statement about *writing* a winding and *carrying* it against the thermal vortex bath. As a
*readout* of structure the substrate produces **natively**, the observable is still discrete-by-
construction and noise-robust. The blocker is structural: the routing rigs ran on a **flat `NPD ≈ 1`
torus with no vortices present to read** (`F4_wind d′ ≈ 0`, `WINDING_ADDRESS_PREREG:108`). Winding-
readout is only useful on a substrate whose settled states carry distinct native windings.

**Tier: PROVEN-KERNEL** (the observable is a homotopy class a smooth flow cannot change) **+ REFUTED**
(imprint-and-carry at the QLRO operating point, `NO-SEPARATION-WINDOW`). Promise: **low at the current
operating point, conditionally high** on a vortex-bearing / deep substrate where windings arise
natively rather than being imprinted against the thermal bath.

---

### (d) Spectral / eigenmode projection — which slow eigenmode / which eigenVECTOR partition — **PROVEN-KERNEL objects + MEASURED (eigenVECTOR robust, eigenVALUE-gap fragile)**

**What is measured.** Two very different observables share this name, and **the program has been bitten
by conflating them**:
- **eigenVECTOR projection** — project `[cosθ, sinθ]` onto the low-`λ` eigenvectors of the graph
  Laplacian (the Fiedler soft modes), or read *which nested tier-partition the lowest eigenvectors
  recover*. This is a *linear measurement of the settled state along the coupling-derived modes.*
- **eigenVALUE-gap counting** — read the spectral gaps to count tiers/modes (`ModeMap` frequency side;
  `measure_npd_spec_v3`, cited from `lattice_engine/src/npd.rs:223-234`, whose header records the
  historical `.min(5)` clamp scar).

**The physics we have.** The spectral objects are kernel-certified. The **mode fingerprint** is the
gauge/relabel-invariant, Lipschitz feature (`ModeMap.lean:101,76,88`, as in (b)). The **mass gap** IS
minus-log-coherence: `m = log(I₀/I₁) = −log R₀` (`massGap_eq_neg_log_R0`,
`Foundation/Rung0_Substrate/EntropySpectrum.lean:105`, **PROVEN-KERNEL**), with `C = e^{−m}`
(`EntropySpectrum.lean:114`) and zero-point energy accumulating the coherence deficit
`ZPE(β) = ∫₀^β (1 − C)` (`zpe_eq_integral`, `EntropySpectrum.lean:219`). The Fiedler channel is the
structural, budget-neutral one (`Fiedler.lean:26`). **Weyl's eigenvalue-perturbation bound is a named
mathlib GAP** (`ModeMap.lean:27-29,168`): the frequency/eigenVALUE Lipschitz theorem is *not* kernel-
provable, which is the formal shadow of the empirical fragility below.

**The decisive measured result — WHICH spectral observable matters.** On an imprinted nested-tier
(NPD) substrate, the **eigenVECTOR** tier-recovery reads the imprinted block partition with accuracy
**1.000 at L=12, L=48, AND L=96**, while the frozen **eigenVALUE-gap** gate is *fooled at scale* — it
falsely reports `NPD = 1` because the tier eigenvalues merge into the 2D-torus band and cross the
`1e-3·λ_max` floor (`DEEP_SUBSTRATE_DIAGNOSIS_2026-07-08.md:104-108,148-162`). The fix switched the
instrument from gap-count to eigenVECTOR recovery (`:177-186`). **The depth is fully present and
robustly readable by the eigenVECTORS; the eigenVALUE gap is the fragile observable** — the program's
second named metric bite (**eigengap-closure**).

**Why it might avoid the cancellation.** Eigenvector projection is a linear measurement of the settled
fixed point along the coupling-derived modes — no asymmetric force. On the *learned/irregular* L1 graph
the Fiedler modes follow the coupling structure, so this is precisely the **coupling-manifold
coordinate** of (b)'s manifold-key lead (they coincide: eigenvectors of the coupling Laplacian = the
manifold's principal directions). **Why it might not** — on the *homogeneous* torus the low-Laplacian
eigenvectors ARE the low Fourier modes, so `F5 ≈ F2` and the readout collapses toward (a); it earns its
separate keep only on the learned graph (`WINDING_READOUT_DESIGN_2026-07-05.md §2 F5`, DERIVED note).

**Tier: PROVEN-KERNEL** (the spectral objects; the invariant mode fingerprint) **+ MEASURED**
(eigenVECTOR partition recovery `1.000`; eigenVALUE-gap fragile-at-scale). Promise: **high for
eigenVECTOR projection onto the coupling-derived modes** (it *is* the WORLD_I manifold coordinate, and it
robustly reads imprinted structure); **low for eigenVALUE-gap counting** (a refuted-fragile instrument).

---

### (e) Symmetry-breaking selection — which basin the settle fell into — **PROVEN-KERNEL structure + HYPOTHESIS (rich enough basin tree); the most cancellation-immune, most substrate-native**

**What is measured.** The discrete label of **which attractor basin / phase-locked mode** the clamped
relaxation settled into — a `π₀` (connected-components) quantity, discrete by construction and read from
the *identity* of the fixed point, not a coordinate of it.

**Why the physics favours it.**
1. **Basin selection is the OUTPUT of the symmetric EP-clean settle** (fact 1) — a property of the
   fixed-point *structure*, untouched by the cancellation theorem (which forbids only an antisymmetric
   *force*). It is the one readout that needs nothing the energy cannot supply.
2. **The basin is well-defined and separable — kernel-certified.** On the aligned convex branch the
   clamped joint fixed point is **UNIQUE** (`binding_unique_critical_of_strictMonoGrad`,
   `BindingRelaxation.lean:148`, **PROVEN-KERNEL**, CONDITIONAL on the convex binder). A spawned node
   lands at the consensus `x⋆ = arg Σ_j K_j e^{iθ_j}`, the **global argmin** of its local energy
   (`localSpawnEnergy_ge`, `Foundation/Rung0_Substrate/Growth.lean:112`, **PROVEN-KERNEL**) — basin
   *selection* is descent. And a discriminating spawn gives two collided nodes **strictly distinct**
   fixed points, `0 < x₁⋆ < π` (`differentiation_separates`, `Growth.lean:233`; the collision is
   destabilised, `differentiation_energy`, `Growth.lean:275`, **PROVEN-KERNEL**) — basin *separation* is
   a proven operation.
3. **It matches the credit route the substrate actually uses.** The bridge test located the real carry
   memory in a **discrete basin flip** — a `π₀`-like attractor-selection quantity, *not* a smooth `π₁`
   holonomy (`ROLLING_EP_PREREG_2026-07-08.md:248-255`, quoting `EP_GAP_LEDGER:157-171`). The substrate
   remembers by *which basin*, so the natural readout is *which basin*.
4. **The address space is a native NPD tree.** Nested-PLM-Depth is the coherence-gated, connected-
   component recursive coarse-graining depth — a **tree of distinguishable basins**, a native
   hierarchical address space arising from STRUCTURE, not an encoder (`NestedDepth.lean` header;
   `npd`, `Foundation/Rung0_Substrate/NestedDepth.lean:198`; a coherent block does not split —
   `not_splits_of_coherent`, `:138`; `npd = 0 ⟺ top level does not split`, `npd_eq_zero_iff`, `:224`;
   all **PROVEN-KERNEL**). Depth `0`/`d′ ≈ 1` literally *is* "one distinguishable basin class" — the flat
   substrate has no address space to read.

**Why it might not help — the honest blocker (HYPOTHESIS, not refutation).** A readout is only as rich
as the number of **distinguishable** basins, which is a STRUCTURAL property. Every routing rig to date
ran on a flat `NPD ≈ 1` substrate (`d′ ≈ 1.0`) — one basin class, nothing to select among. Whether a
substrate carries a deep-enough basin tree for a rich readout is the open bet. The strongest evidence it
*can*: the imprinted NPD block partition is recovered at **1.000** accuracy by the eigenvectors at
`L=96` (`DEEP_SUBSTRATE_DIAGNOSIS:104-108`) — the basins are real and readable **when the structure is
present**; and Growth (spawn/prune/differentiate, `Growth.lean`) is the proven, demand-driven mechanism
that *builds* the basin tree where collisions demand it. **The bottleneck for (e) is structural
(NPD depth), and it has a named, kernel-sound path to being closed (growth), not a physical refutation.**

**Tier: PROVEN-KERNEL** (binding uniqueness on the convex branch; spawn = argmin descent; differentiation
= strict basin separation; NPD depth objects) **+ HYPOTHESIS** (that the running substrate carries enough
distinguishable basins — the NPD-address-space bet, addressable by growth). Promise: **highest** — most
substrate-native, cancellation-immune, matches the measured discrete-basin credit route; the one blocker
is structural depth, which is exactly what growth is for.

---

## 2. THE SYNTHESIS — three views of one object, and the one thing the readout must not be

The five candidates are not five guesses; they fall into two classes the physics separates cleanly.

**The refuted / diluting class reads a GLOBAL, COLLAPSED observable.** (a) the mean field, the
histogram-template inside (b), and the eigenVALUE-gap inside (d) all read a quantity that the collective
QLRO mode washes to the `d′ ≈ 1.0` floor (fact 2) and/or that the summed cos-overlap dilutes (metric
bite 3) and/or that the eigengap closes at scale (metric bite 2). These are the three ways the program
has been bitten by metric scale-sensitivity, and they are the same three ways a readout fails: **do not
read a global average, a surface histogram, or an eigenvalue gap.**

**The promising class reads the STRUCTURE the settle PRESERVES.** (b)-manifold, (d)-eigenVECTOR, and
(e)-basin are **three views of one object**: the position of the settled state in the coupling
manifold's basin/mode structure. The eigenvectors of the coupling Laplacian *are* the manifold's
principal directions; the basin label is *which* discrete cell of that manifold the fixed point sits in;
the manifold-coordinate template is the continuous read of the same position. This is exactly the
WORLD_I invariant-meaning object the histogram discards (`DG_KEY:31-34,112`) — and it is exactly what
the eigenVECTOR partition recovers at `1.000` (`DEEP_SUBSTRATE_DIAGNOSIS:104-108`). **The information is
present and robustly readable; the deployed Mouth (a single `|Δθ|` per node → MLP) points the
measurement at none of it.**

**The (c)-topological readout is the digital limit of (e).** A winding number is a discrete `π₁`
invariant of the same field; it is the ideal noise-robust alphabet, but at the QLRO operating point the
thermal vortex bath erases an *imprinted* one (`NO-SEPARATION-WINDOW`). Its promise is conditional on a
substrate that carries windings **natively** — i.e. a deep/structured substrate, the same precondition
(e) needs. So (c) and (e) share one gate: **structural richness (NPD depth / native defects)**.

### 2.1 The ranking (by promise, most-promising first)

| rank | readout | observable | best tier | promise | the one gate |
|---|---|---|---|---|---|
| **1** | **(e) basin / symmetry-breaking selection** | `π₀` fixed-point identity | PROVEN-KERNEL + HYPOTHESIS | **highest** — cancellation-immune, matches the measured discrete-basin credit route | NPD depth (structural; growth closes it) |
| **2** | **(d) eigenVECTOR projection** | linear read along coupling-Laplacian modes | PROVEN-KERNEL + MEASURED (recovery 1.000) | **high** — robustly reads imprinted structure; = WORLD_I manifold coordinate | needs the *learned* graph (on the torus ≈ (a)); read VECTORS not the gap |
| **3** | **(b) matched-filter on the MANIFOLD coordinate** | nearest-codeword on the coupling-manifold position | DERIVED + HYPOTHESIS | **medium** — admissible, WORLD_I lead, never fired | must read the manifold not the histogram; a non-diluting metric |
| **4** | **(c) topological / winding** | `π₁` loop-sum ∈ {−1,0,+1} | PROVEN-KERNEL + REFUTED-at-op-point | **conditional** — ideal digital alphabet, but the thermal bath erases imprints | native windings (deep/defect-bearing substrate) |
| **5** | **(a) order-parameter / mean field** | global `R e^{iψ}` | REFUTED | **none** (as content) — reserved for the coherence gate / homeostat | — (it is a dial, not an address) |

### 2.2 What this taxonomy tells the next readout rig (design implications, not a run)

- **Read the manifold position, three convergent ways.** The next Mouth should read **(e) the basin
  label** primarily, with **(d) the eigenVECTOR projection** as its continuous embedding and **(b) a
  non-diluting matched filter on the manifold coordinate** as the decode — all one object. Retire the
  mean-field / histogram / eigenvalue-gap reads (the refuted/diluting class).
- **The blocker is structural, not a readout trick.** (e) and (c) both gate on NPD depth; the flat
  `d′ ≈ 1.0` substrate has one basin class. This points the program at **growing the basin tree**
  (`Growth.lean`, demand-driven spawn/differentiate) as the *upstream* fix — consistent with the
  measured fact that the readout is downstream-marginal only *because* the substrate it reads is flat.
- **Build the metric guard in by construction.** Any readout scoring rig must PRE-CERTIFY against all
  three scale-sensitivity bites at verdict scale — **PPL-blindness, eigengap-closure
  (`DEEP_SUBSTRATE_DIAGNOSIS`), cos-overlap dilution (`rolling_ep.py:572-578`)** — with a planted-signal
  DETECTED + planted-null REJECTED gate (the `ROLLING_EP_PREREG §6` metric-pre-cert idiom), because each
  bite has already turned a readout observable from robust to fragile once.

---

## 3. HONEST SCOPE / NON-CLAIMS

This is a **taxonomy and ranking**, not a verdict. No readout was run here; the rankings are arguments
from the cited kernel nodes, certs, and frozen tokens, not new measurements. The MANIFOLD-KEY (b/d) and
the basin-readout (e) are **HYPOTHESIS** — pre-scoped, never fired. The topological readout is
**PROVEN-KERNEL as an observable** but carries a **REFUTED** frozen token for the imprint-and-carry
address (`NO-SEPARATION-WINDOW` `19149d3`); its readout promise is conditional and stated as such. The
order-parameter readout is **REFUTED** as content (kept only as the homeostat's coherence sensor). Every
`file:line` was opened this session; the two collision files (`rolling_ep.py`,
`ROLLING_EP_PREREG_2026-07-08.md`) were read-only and are cited, never altered. The two keystones
(`z=4`, `K_BKT` value) are untouched by this document; the `2/π` and `R₀ = 0.30320246` values used above
are cited at their proven tier (`R0Interval.lean:253`) and their IMPORTED status is unchanged.

*The one-sentence conclusion: a readout is a measurement, and the physics says to measure the
**position of the settled state in the coupling manifold's basin/mode structure** — the discrete basin
(e), its eigenVECTOR embedding (d), or a manifold-coordinate matched filter (b) — never the global order
parameter, the surface histogram, or the eigenvalue gap; and the binding constraint on all three is
**structural NPD depth**, the thing growth exists to build.*
