# READOUT DERIVATION — the cancellation theorem, re-derived, and the readout that escapes it

*Foundation theory note, 2026-07-08. Companion to `docs/READOUT_DIAGNOSIS_2026-07-08.md` (which
localized the bottleneck with numbers) and to R2's `docs/READOUT_PHYSICS_2026-07-08.md` (the readout
taxonomy). This note (a) re-derives the cancellation theorem cleanly at honest tier — stating exactly
**which readout class provably cancels and by what mechanism** — and (b) **derives** the
physically-forced readout that avoids the cancellation, guided by the fork the diagnosis decided.*

**No scoring run.** This is a derivation. Every empirical number is **CARRIED** from the pre-cert-gated
diagnosis (`READOUT_DIAGNOSIS_2026-07-08.md`, deterministic, two-sided-guarded) or read on disk; nothing
here re-scores the substrate, so no frozen-token gate applies. No lake build is claimed (a live track
owns lake; kernel HEAD `e9b33aa`). Kernel nodes are cited from files **read this session**; nodes carried
through R2's doc are marked **CARRIED**. Integrity discipline: every `file:line` below was opened and read
before it was cited.

**Tiers:** PROVEN-KERNEL / PROVEN-PAPER / DERIVED / MEASURED / CARRIED / HYPOTHESIS / REFUTED.

---

## 0. TL;DR

1. **The cancellation theorem has two faces, one algebra.** The write-side face (S2,
   `LIVING_MIND_ARCHITECTURE_2026-07-06.md:2209-2241`, DERIVED): the *antisymmetric* part of any coupling
   cancels from an energy-gradient force. The readout-side face (`READOUT_PHYSICS_2026-07-08.md:86-92`,
   DERIVED): the *structured* (non-uniform) part of the settled state cancels from a **global-average /
   symmetry-invariant** readout. Both are the same statement — *projection onto an invariant annihilates
   the part transverse to it* — one rung apart.

2. **Re-derived cleanly (§2):** a fixed-template decoder `d(θ)=argmax_v⟨F(θ_R),t_v⟩` cancels to chance
   whenever the substrate's transfer operator `T` maps the class-discriminating direction so the template
   Gram `G_{uv}=⟨T c_v, t_u⟩` is not diagonally dominant. Three provably-cancelling sub-classes, in
   descending strength: **(A)** mean-field/DC averaging over a zero-mean direction (symmetry-forced exact
   zero, tied to `fiedler_sum_zero`), **(B)** absolute-phase averaging over a residual U(1) gauge orbit
   (symmetry-forced), **(C)** a *general linear remap* misaligning a codeword-pinned template (not
   symmetry-forced — a mere misrotation; **information survives**).

3. **The diagnosis put the rolling-EP rig in class (C)** — LINEAR-PRESENT-WRONG-MAP, the recoverable
   corner (`READOUT_DIAGNOSIS §5-6`: `lin 0.977 ≫ emg 0.508` at Δ=1, `Δ_nl=0`, gauge-lift≈0, PR≈4).

4. **The forced escape (§3), derived:** because the settle is a **fixed linear image** `μ_v = T c_v` of
   the drive, the readout must template against the **settled class means `μ_v`**, not the input
   codewords `c_v`. The Bayes-optimal decoder for that model is a **whitened/Fisher linear head on
   `F(θ_R)=[cosθ_R,sinθ_R]`, no hidden layer** (DERIVED), whose **physically-forced basis** is the
   **low-λ coupling-Laplacian (Fiedler) eigenvectors** — the WORLD_I coupling-manifold coordinate
   (DERIVED + MEASURED-adjacent). Its cancellation-immune limit is the **discrete basin label** (PROVEN-
   KERNEL structure + HYPOTHESIS on depth).

5. **Contingency forks, derived for completeness** (§4): the **gauge-invariant / bond-variable** readout
   for fork (B) (connected to the SU(2)/frame sector and the winding — REJECTED-here but derived), and the
   **separation-property unit-count** for the high-dim fork (D) (`m*=PR≈4` here — REFUTED-here, derived).

---

## 1. Setup — the substrate, the settle operator, the readout

**The medium (from the rig, read on disk).** `N` phase oscillators with a *symmetric* coupling `K`,
energy `H(θ) = −½ Σ_{ij} K_ij cos(θ_i−θ_j)` (`rolling_ep.py:171-173`). Sites split into input `S`,
readout `R`, hidden `H`. A token is applied by **clamping** `S` to a phase codeword `c[S]` (Dirichlet
boundary), then the free sites `F=R∪H` **settle** by clamped `T=0` gradient flow to a critical point
(`settle`, `rolling_ep.py:210-225`). This is the **binding atom**, kernel-certified:

- Clamping commutes with the gradient — the free sites descend the *restricted* energy `H_S(y)=H(ι y)`
  with gradient `L†∇H` (`restrictedEnergy_hasGradientAt`, `BindingRelaxation.lean:90`, **PROVEN-KERNEL**).
- The clamped flow converges to the joint critical set `{∇H_S=0}` on the real Kuramoto energy
  (`kuramoto_binding_omegaLimit_subset_critical`, `BindingRelaxation.lean:164`, **PROVEN-KERNEL**, only
  the standing `hflow` Flow-construction frontier open).
- On the aligned (convex) branch the clamped fixed point is **unique**
  (`binding_unique_critical_of_strictMonoGrad`, `BindingRelaxation.lean:148`, **PROVEN-KERNEL**,
  conditional on the convex binder).

**The first-harmonic embedding.** Lift each readout phase to its phasor `F(θ_R) = [cosθ_R, sinθ_R] ∈
ℝ^{2|R|}`. Both deployed readouts are **linear functionals of `F`** (`READOUT_DIAGNOSIS §1.1`, DERIVED,
re-verified here):
- emergent decode `d(θ)=argmin_v Σ_r(1−cos(θ_r−c_{v,r})) = argmax_v ⟨F(θ_R), F(c_v[R])⟩`
  (`rolling_ep.py:242-248`) — a **fixed-weight** classifier with class directions pinned to the codeword
  `c_v[R]`;
- the bolted head `argmax_v (F·W)_v` with `W` ridge-**learned**, **no hidden layer** (`MLPHead`,
  `rolling_ep.py:423-444`).
So emergent-vs-head is a **fixed-vs-learned class-direction** gap *inside one linear family*. The
diagnostic question is: *what remaps the class direction between codeword and settle?*

**The settle transfer operator `T` (DERIVED — the leading linear model).** Linearize the clamped
relaxation on the aligned branch. The rig's own settle-Hessian is
`J_{il} = −K_{il}cos(θ_i−θ_l)` off-diagonal, `J_{ii}=Σ_l K_{il}cos(θ_i−θ_l)` (`rolling_ep.py:366-368`) —
i.e. the **weighted graph Laplacian `L(K)`** evaluated at the fixed point, `L→L(K)` as `cos(Δθ)→1` on the
coherent branch. The fixed-point condition `∇_F H_S=0` is then the Laplacian **Dirichlet problem**

> `L_FF θ_F = −L_FS θ_S ⇒ θ_F* = −L_FF^{-1} L_FS θ_S =: P θ_S`  (harmonic extension / Schur complement),

so the settled readout phase is `θ_R* = [P θ_S]_R = P_R c[S]` (plus a linear carry term from `θ_carry`):
a **fixed linear operator** `P_R`, a function of `K` alone, applied to the clamped codeword. The exact
settle is nonlinear; this linear image is the **leading model**, and the diagnosis corroborates it
directly — a nonlinear head with 14× the parameters adds **nothing** (`Δ_nl=0.000` at Δ=1,
`READOUT_DIAGNOSIS §4 P1`, MEASURED). **Tier: DERIVED** (linearization of the kernel-certified fixed
point) **+ MEASURED-supported** (`Δ_nl≈0`). *Honest boundary:* if a future rig shows `Δ_nl>0` at scale,
the linear model breaks and the hard fork reopens (§5).

**The independence that sets up the cancellation.** The encoder is a golden-ratio low-discrepancy
codebook `φ[t,s]=wrap(2π·frac((t+1)(s+1)φ_gold))` (`rolling_ep.py:160`): the codeword on the input block
`c_v[S]` and on the readout block `c_v[R]` are **independent coordinates** — no built-in relation. So
a-priori `P_R c_v[S]` has **no alignment** with `c_v[R]`. Training (EP nudging `K` toward `target_R =
c_{next}[R]`, `rolling_ep.py:284`) *steers* the settled readout mean toward `c_{verb}[R]`, but only
partially: what the readout actually receives is the **settled class mean**

> `μ_v := E[F(θ_R*) | class v] = T c_v`,  `T` = (harmonic extension `P_R`) ∘ (trained `K`) ∘ (carry),

a fixed linear map that training only *partly* rotates toward "identity on the verb block."

---

## 2. The cancellation theorem — re-derived at honest tier

### 2.1 The write-side face (S2), stated for reference — DERIVED

Attention's affinity is an **asymmetric** outer product `A_ij=φ(q_i)·φ(k_j)`, `A_ij≠A_ji`. Put it in a
cosine energy `H_A=−Σ A_ij cos(θ_i−θ_j)` and differentiate:

> `f_i = −∂H_A/∂θ_i = Σ_j (A_ij + A_ji) sin(θ_j − θ_i)`.

**The force keeps only the symmetric part `A_ij+A_ji`; the antisymmetric part `A⁻=(A−Aᵀ)/2` cancels
identically** (`LIVING_MIND_ARCHITECTURE_2026-07-06.md:2217-2220`, **DERIVED**). A directed (query≠key)
association cannot **act** through any energy — the asymmetry that makes it attention is exactly the
non-reciprocity EP forbids.

### 2.2 The readout-side face — the object of this note

The write-side face lives in the *force*; the readout-side face lives in the *measurement of the fixed
point*. They are the **same algebra one rung up** (`READOUT_PHYSICS_2026-07-08.md:86-92`): *projection
onto an invariant subspace annihilates everything transverse to it.* On the force the invariant is the
symmetric part; on a global readout the invariant is the uniform mode. Make it precise.

**Theorem (readout cancellation, general form) — DERIVED.**
Let a decoder be `d(θ)=argmax_v ⟨F(θ_R), t_v⟩` with a **fixed** template family `{t_v}`. Model the
settled feature as `F(θ_R*) | class v ~ (μ_v, Σ)` with class means `μ_v = T c_v` (T the fixed linear
transfer operator, §1) and within-class scatter `Σ`. Define the **template Gram** `G_{uv} = ⟨μ_v, t_u⟩`.
Then the decoder recovers the class label iff `G` is **diagonally dominant** (`argmax_u G_{uv}=v ∀v`).
It **cancels to chance** whenever `T` carries the discriminating direction into a subspace on which `G`
loses diagonal dominance — in particular whenever the template lives in a subspace that `T` has
**annihilated** (`⟨μ_v,t_u⟩` class-independent) **or merely rotated away from** (`argmax` off-diagonal).
*Proof:* the decision is `argmax_u ⟨μ_v,t_u⟩ = argmax_u G_{uv}`; correctness ⇔ the column-`v` max sits on
the diagonal. ∎

Three sub-classes make "cancels" concrete, in **descending strength**:

**Corollary A — mean-field / DC averaging (symmetry-forced EXACT zero). REFUTED-as-readout.**
If the decoder reads only the **order parameter** (uniform mode), `t_v ∝ Π_DC` with `Π_DC` the projection
onto the all-ones mode, then `G_{uv}` depends only on the **per-class scalar mean** of `μ_v`. For
**balanced/zero-mean codewords** (`Σ_v c_v[R] = const`) the class means collapse onto one point and `G`
is rank-deficient → **exactly chance**. This is the `A≡0` global-average corner: with no content-offset
the settle "relaxes to the sum of all values — the global average — which under distinct/bijective values
carries no single value ⇒ chance" (`LIVING_MIND_ARCHITECTURE:2274-2277`, **DERIVED**). It is *forced* by
the kernel: the structural (Fiedler) channel is **mean-centered**, `Σ_i (g_i−⟨g⟩)=0` (`fiedler_sum_zero`,
`Fiedler.lean:26`, **PROVEN-KERNEL**) — a mean-field readout provably discards **everything the structural
channel writes**, keeping only the scalar coherence dial `R₀=I₁/I₀` (a 1-D "how coherent," never "which
content"; `READOUT_PHYSICS:110-122`). This is the "averaging over a zero-mean discriminating direction"
mechanism. *In the rolling-EP rig* the codewords are **not** balanced, so mean-field decodes `0.777` at
Δ=1 (`READOUT_DIAGNOSIS §4 P3`, MEASURED) — diluted `~0.20` but not the exact zero: the rig sits **near**
this corner, and pure H-A is **rejected** there (signal is in the top modes, `u_lowvar≈0`).

**Corollary B — absolute-phase averaging over a U(1) gauge orbit (symmetry-forced). REJECTED-here.**
If the readout is a function of **absolute** phase and the settle leaves a residual **global-U(1)**
freedom (`θ→θ+c` leaves `H` invariant — the same shift that leaves the mode fingerprint invariant,
`plmFingerprint_phase_shift`, `ModeMap.lean:76`, **PROVEN-KERNEL**), then any template whose orbit-mean
`∫dc t_v(θ+c)` is zero **averages to zero** under gauge uncertainty. This is the "gauge-symmetric
averaging" mechanism. *In the rolling-EP rig* it is **not** operative: gauge-fixing lifts the fixed
template only `+0.019` (still chance) and the per-example global phase `ψ⊥label` (`READOUT_DIAGNOSIS §4
P2`, MEASURED) — the clamp already pins the gauge, so no recoverable global twist remains.

**Corollary C — general linear-remap misalignment (NOT symmetry-forced; the OPERATIVE one).**
If the template is **pinned to the input codeword**, `t_v=F(c_v[R])`, but the settle delivers
`μ_v=T c_v ≠ c_v[R]` with `T` a **general non-scalar** linear map, then `G_{uv}=⟨T c_v, c_u[R]⟩` need not
be diagonally dominant **even though the `{μ_v}` are perfectly linearly separable**. No symmetry
annihilates the signal — the template is simply the **wrong linear map**, mis-rotated/mis-scaled off the
settled class means. *This is where the diagnosis put the rig* (`READOUT_DIAGNOSIS §5`): `lin 0.977 ≫ emg
0.508` at Δ=1, `Δ_nl=0` (not nonlinear), gauge-lift≈0 (not gauge), signal in top modes / `PR≈4` (not
low-variance, not high-dim). **The information survives the settle; only the template is wrong.**

### 2.3 The strength hierarchy — why the corner matters

Corollaries **A** and **B** are **symmetry-forced exact zeros**: the discriminating direction is
*destroyed before any template sees it*, so **no re-weighting inside the decoder class can recover it** —
the fix must change the *observable* (read the structure, not the average; read relative, not absolute).
Corollary **C** is a **misalignment**: the discriminating direction is intact in `μ_v`; only the
*template* points wrong, so the fix is a **re-alignment inside the same linear-first-harmonic family**.
The diagnosis certifies **C** — the cheap, recoverable corner. The escape below is dictated by that.

> **Cancellation theorem, one line.** A fixed-template readout cancels when the substrate's transfer
> operator sends the discriminating direction into the template's blind spot; that blind spot is
> *symmetry-forced* (a zero) for a mean-field or absolute-phase readout, and *merely a misrotation* (a
> recoverable wrong-map) for a codeword-pinned matched filter. The rolling-EP readout is the second kind.

---

## 3. The escape readout — DERIVED from the decided fork (C)

The fork is **C**: the settle is a fixed **linear image** `μ_v=T c_v` and the emergent template is pinned
to the wrong vector `c_v[R]`. The escape is forced in two parts — **the decision rule** (invert the
remap) and **the basis** (the physically-preferred coordinates in which the remap is diagonal and
low-dimensional).

### 3.1 The decision rule: whitened / Fisher linear head — DERIVED (Bayes-optimal), MEASURED (0.977)

Under the linear-remap + Gaussian-scatter model `F(θ_R*)|v ~ N(μ_v, Σ)`, `μ_v=T c_v`, the **Bayes-optimal
decoder** is the linear discriminant

> `d(θ) = argmax_v [ ⟨Σ^{-1}μ_v, F(θ_R)⟩ − ½⟨μ_v, Σ^{-1}μ_v⟩ ]`,

and for the binary verb task (A=2) a single **Fisher direction** `w = Σ^{-1}(μ_1−μ_0)`. Two facts make
this the *forced* readout, not a chosen one:

1. **It templates against the SETTLED class means `μ_v=T c_v`, not the input codewords `c_v[R]`** — it
   *estimates* the substrate's transfer operator instead of assuming `T=I` on the verb block. `T` is a
   property of the **substrate** (harmonic extension `P_R` ∘ trained `K` ∘ carry); the readout has no way
   to know it a-priori, so it must be **measured/learned**. The codeword-pinned template makes the wrong
   assumption `T=I`; the Fisher head makes none.
2. **No hidden layer** — because the remap is **linear** (`Δ_nl=0`, `READOUT_DIAGNOSIS §4 P1`), a linear
   inverse is *sufficient and necessary*; a hidden layer is provably wasted. This forecloses the hard
   fork by construction.

The whitening `Σ^{-1}` is exactly R2's **"a decode rule that does not dilute — a learned or whitened
metric, not raw summed `1−cos`"** (`READOUT_PHYSICS_2026-07-08.md:170`). The raw cos-overlap emergent
decode is the doubly-wrong special case `Σ=I` **and** `μ_v→c_v[R]`: unwhitened **and** wrong-mean.
This decoder **is** the rig's ridge head (`MLPHead.fit`, `G=XᵀX+ridge·I`, `rolling_ep.py:436-441`),
**MEASURED at 0.977** (Δ=1), decaying with dependency length exactly as working memory should
(`0.977→0.845→0.721→0.624` over Δ=1..4, `READOUT_DIAGNOSIS §3`). **Expected gain +0.47 at Δ=1** over the
emergent readout. **Tier: DERIVED** (Bayes-optimal for the model) **+ MEASURED** (CARRIED from diagnosis).

### 3.2 The physical basis: low-λ coupling-Laplacian eigenvectors — DERIVED + MEASURED-adjacent

The Fisher head has `2|R|` free weights but the signal lives in `PR≈4` of them (`READOUT_DIAGNOSIS §4 P4`,
MEASURED). The **principled** basis that captures those few directions is forced by the same physics that
built the remap: because `T` is built from `P_R=−[L_FF^{-1}L_FS]_R` (§1), the operator that **diagonalizes
the settle's linear action is the coupling Laplacian `L(K)`**. Its **low-λ eigenvectors** are the Fiedler
soft modes; projecting `F(θ_R)` onto them puts `T` in near-diagonal form and the class means separate
along the **top few coupling modes**. This is not a new object:

- It is R2 candidate **(d) eigenVECTOR projection**, **Promise HIGH** (`READOUT_PHYSICS:268-271`) — "a
  linear measurement of the settled fixed point along the coupling-derived modes."
- On a *learned/irregular* graph it **coincides** with the WORLD_I **coupling-manifold coordinate** and
  with R2 candidate (b)-manifold: "eigenvectors of the coupling Laplacian = the manifold's principal
  directions" (`READOUT_PHYSICS:263-264`, DERIVED).
- The diagnosis **prescribes exactly this**: the signal is in the **top / high-variance** modes and is
  diluted `0.977→0.777` by collapsing to the single DC mode (`READOUT_DIAGNOSIS §4 P3`) — so **keep the
  top-few coupling modes, discard the DC-only collapse**. Eigenvector projection is that operation.
- MEASURED-adjacent support: on an imprinted nested-tier substrate the eigenVECTOR partition recovers the
  block structure at **1.000** at `L=12,48,96` while the eigenVALUE-gap is fooled at scale
  (`READOUT_PHYSICS:251-258`, CARRIED). *The information is present and robustly readable by the
  eigenvectors.*

**Honest boundary (DERIVED note).** On a *homogeneous* torus the low-Laplacian eigenvectors **are** the
low Fourier modes (`F5≈F2`) and the projection **collapses toward mean-field** (Corollary A) — it earns
its keep **only** on the learned/irregular graph where Fiedler modes follow content
(`READOUT_PHYSICS:264-266`). The rolling-EP `K` is trained (irregular), so it holds here; a fresh `K₀`
would not benefit. **Tier: DERIVED** (basis diagonalizes the linearized `T`) **+ MEASURED-adjacent**
(eigenvector recovery on imprinted structure) **+ needs-measurement** (that trained-`K` Fiedler modes
carry the verb class *in the rolling-EP rig specifically* — untested; the direct next probe).

### 3.3 The cancellation-immune limit: the discrete basin label — PROVEN-KERNEL structure + HYPOTHESIS

The Fisher head reads a **continuous** coordinate of one basin. Its native, most cancellation-immune
limit is the **discrete basin label** — *which* attractor the clamped relaxation fell into (R2 candidate
**(e)**, **Promise HIGHEST**, `READOUT_PHYSICS:275-320`). The kernel already certifies the structure:
the clamped joint fixed point is **unique on the convex branch** (`binding_unique_critical_of_strictMonoGrad`,
`BindingRelaxation.lean:148`, **PROVEN-KERNEL**); a discriminating spawn gives two collided nodes
**strictly distinct** fixed points (`differentiation_separates`, `Growth.lean:233`, **PROVEN-KERNEL**,
CARRIED via R2); and the native address space is the **NPD basin tree** (`NestedDepth.lean`, CARRIED).
The linear head is the **small-signal (single-basin, low-NPD) shadow** of the basin readout: at `NPD≈1`
there is one basin class and the only signal is *where inside it* (the Fisher coordinate); as growth
deepens the tree, the escape readout should **migrate** from "Fisher direction inside one basin" to
"which basin" — the fully native, cancellation-immune address. **Tier: PROVEN-KERNEL** (basin structure)
**+ HYPOTHESIS** (that the running substrate carries enough distinguishable basins — the NPD-depth bet,
addressable by growth; not yet measured on the rolling-EP rig).

---

## 4. Contingency forks — the other branches, derived for completeness

The diagnosis rejected these for *this* rig; they are derived because they are the forced escape for a
*different* diagnosis outcome or substrate, and the task asks each branch be laid down ready to formalize.

### 4.1 If gauge-relative (fork B) → gauge-invariant / bond-variable readout — REJECTED-here, DERIVED

Were the mechanism Corollary **B** (a recoverable global-U(1) twist), the forced readout would be built
on **gauge invariants** rather than absolute phase:

- **Relative phases / bond variables** `Δ_ij=θ_i−θ_j` — the U(1)-invariant coordinates; a matched filter
  on bond variables is immune to the global rotation.
- **The PLM mode fingerprint** `c_k(Φ)=(1/m(m−1))Σ_{α≠β} e^{ik(Φ_α−Φ_β)}` — **gauge-invariant**
  (`plmFingerprint_phase_shift`, `ModeMap.lean:76`), **relabel-invariant** (`plmFingerprint_perm`,
  `ModeMap.lean:88`), and **Lipschitz-stable** (`plmFingerprint_lipschitz`, `ModeMap.lean:101`), all
  **PROVEN-KERNEL**. A matched filter on a certified gauge-and-permutation-invariant feature is exactly
  the measurement robust to torus gauge degeneracy.
- **Connection to the SU(2)/frame sector + winding.** The minimal-coupling form
  `H_A=−Σ K_ij cos(θ_j−θ_i−A_ij)` makes the **bond offset `A_ij`** the gauge-covariant content variable
  (`LIVING_MIND_ARCHITECTURE:2253-2258`, DERIVED; the force is a gradient iff `A_ji=−A_ij`, the
  antisymmetric-offset convention the engine's `em.rs::gauge_potential` already carries). The
  gauge-invariant address of a configuration of offsets is the **holonomy / winding**
  `w=(1/2π)Σ wrap(Δθ)∈{−1,0,+1}` — a discrete `π₁` invariant a smooth flow cannot change.
- **Double caveat (why this fork is not-now).** (i) The diagnosis **rejects B** for the rolling-EP rig
  (gauge-fix lift ≈0, `READOUT_DIAGNOSIS §4 P2`). (ii) The winding readout is **separately REFUTED at the
  QLRO operating point** — the routing rigs ran on a flat `NPD≈1` torus with **no native vortices to
  read** (`READOUT_PHYSICS:218-226`, `NO-SEPARATION-WINDOW`). So the gauge/topological readout is the
  forced escape only for a substrate carrying a genuine global twist *and* native windings; held in
  reserve, **not** the rolling-EP fix. **Tier: DERIVED** (the invariant readout) **+ REJECTED-here**
  (mechanism) **+ REFUTED-at-operating-point** (winding).

### 4.2 If high-dim (fork D) → separation-property unit count — REFUTED-here, DERIVED bound

Were the mechanism Corollary **D** (a low-margin direction smeared over **many** sites — the liquid-state
/ reservoir **separation property**), the forced quantity is *how many readout units*. The
separation-property bound: to linearly separate the `A` class-trajectories the readout dimension must
satisfy `m ≥ effective-rank({μ_v})`, and the operational estimator is the **participation ratio of the
Fisher direction**, `m* = PR(ŵ) = (Σ w_i²)²/Σ w_i⁴`. H-D would demand `A_lin(m)` rise steadily and
plateau only at **large** `m` with **large** `PR` (`READOUT_INFOGEOMETRY_2026-07-08.md:246-263`). The
diagnosis MEASURES the opposite: `PR≈4/12` and accuracy saturates by `~4` readout sites
(`READOUT_DIAGNOSIS §4 P4`) — so `m*≈4`, a **small** readout, and H-D is **REFUTED** here. The bound
still sizes the fix (a handful of quadratures), and for a *rich* substrate `m*` grows with **NPD depth**
(the basin count of §3.3) — the same knob. **Tier: DERIVED** (separation bound) **+ MEASURED** (`m*≈PR≈4`,
CARRIED) **+ REFUTED-here** (high-dim mechanism).

---

## 5. Tier ledger, honest gaps, and the ready-to-test claim

| Object | Tier | Basis |
|---|---|---|
| Write-side cancellation (antisym cancels from force) | DERIVED | `LIVING_MIND_ARCHITECTURE:2217-2220` |
| Readout-side cancellation, general form (§2.2) | DERIVED | this note; `READOUT_PHYSICS:86-92` |
| Corollary A (mean-field/DC exact zero) | DERIVED + PROVEN-KERNEL support | `LIVING_MIND_ARCHITECTURE:2274-2277`; `fiedler_sum_zero` `Fiedler.lean:26` |
| Corollary B (gauge-orbit averaging) | DERIVED; REJECTED-for-this-rig | `ModeMap.lean:76`; `READOUT_DIAGNOSIS §4 P2` |
| Corollary C (linear-remap misalignment) = operative | DERIVED + MEASURED | this note; `READOUT_DIAGNOSIS §5-6` |
| Settle = fixed linear image `μ_v=T c_v` (harmonic extension) | DERIVED + MEASURED-supported | `rolling_ep.py:366-368`; `Δ_nl=0` `READOUT_DIAGNOSIS §4 P1` |
| Escape rule: whitened/Fisher linear head, no hidden layer | DERIVED (Bayes) + MEASURED (0.977) | this note; `MLPHead` `rolling_ep.py:436-441`; `READOUT_DIAGNOSIS §3` |
| Escape basis: low-λ coupling-Laplacian (Fiedler) eigenvectors | DERIVED + MEASURED-adjacent | `READOUT_PHYSICS:263-271`; needs rolling-EP measurement |
| Cancellation-immune limit: discrete basin label | PROVEN-KERNEL struct + HYPOTHESIS | `BindingRelaxation.lean:148`; `Growth.lean:233` (CARRIED) |
| Gauge-invariant readout (fork B contingency) | DERIVED; REFUTED-at-operating-point | `ModeMap.lean:76,88,101`; `READOUT_PHYSICS:218-226` |
| Separation-property unit count `m*≈PR≈4` (fork D) | DERIVED bound; REFUTED-here | `READOUT_INFOGEOMETRY:246-263`; `READOUT_DIAGNOSIS §4 P4` |

**Honest gaps.**
1. **Linearity is a leading-order model, not a theorem.** The exact settle is nonlinear; `Δ_nl=0` is
   MEASURED at toy scale (N=28, A=2). At larger `N`/`V` a genuine `Δ_nl>0` would reopen the hard fork
   (§2.3) and demand a *computing* Mouth. Named, not hidden.
2. **The eigenvector basis is derived under the linearization** (`T` built from `L(K)`); that trained-`K`
   Fiedler modes carry the *verb class in the rolling-EP rig* is **untested** — the single most direct
   next probe (project settled `F(θ_R)` onto low-λ `L(K)` modes, re-score; two-sided guard on the
   projection first).
3. **Toy scale.** The *geometry* transfers (linear-present, wrong map, low-dim, top-mode, settle
   compresses d′ `4.57→1.54`, `READOUT_DIAGNOSIS §4 P5`); absolute accuracies do not. The engine port
   (Mouth reading `[cosθ,sinθ]` with a whitened head on the Fiedler modes) is the deployment step, and
   **restore phase first** — the deployed Mouth reads magnitude-only `|Δθ|`, one rung below even the fixed
   template (`READOUT_DIAGNOSIS §5`).
4. **Basin depth is a bet.** The cancellation-immune endpoint (§3.3) needs `NPD>1`; every routing rig to
   date ran on `NPD≈1`. Growth is the named, kernel-sound path, not yet exercised on this rig.

**The ready-to-formalize claim.** *The rolling-EP readout fails by Corollary C — a general linear remap
of the codeword by the substrate's transfer operator misaligns a codeword-pinned matched filter, while
leaving the class linearly separable. The forced escape is the Bayes/Fisher whitened linear head on
`[cosθ_R,sinθ_R]` (no hidden layer), read in the low-λ coupling-Laplacian eigenbasis (the WORLD_I
manifold coordinate), whose discrete limit is the basin label.* This is a **readout-side** change — cheap,
physical, hidden-layer-free — and it does **not** touch the write-side cancellation (S2): a passive,
symmetric, learned linear read of an info-PRESENT settle is exactly the class the theorem leaves standing
(`READOUT_PHYSICS:82-85`).

---

## 6. Provenance (every row opened and read before citing — integrity scar respected)

| Claim | Tier | Source (read this session) |
|---|---|---|
| binding = clamped relaxation, gradient/convergence/uniqueness | PROVEN-KERNEL | `Foundation/Rung0_Substrate/BindingRelaxation.lean:90,164,148` |
| structural channel mean-centered `Σ(g_i−⟨g⟩)=0` | PROVEN-KERNEL | `Foundation/Rung0_Substrate/Fiedler.lean:26` |
| mode fingerprint gauge/relabel-invariant + Lipschitz | PROVEN-KERNEL | `Foundation/Rung0_Substrate/ModeMap.lean:76,88,101` |
| energy, settle, decode_verb, MLPHead, Hessian, encoder | DERIVED (read) | `experiments/ep_kuramoto/rolling_ep.py:160,171-173,242-248,366-368,436-441` |
| S2 write-side cancellation; A≡0 global-average; gauge minimal-coupling | DERIVED | `docs/LIVING_MIND_ARCHITECTURE_2026-07-06.md:2217-2220,2274-2277,2253-2258` |
| readout taxonomy: mean-field REFUTED, matched-filter dilutes, eigenVECTOR HIGH, basin HIGHEST | DERIVED/MEASURED/CARRIED | `docs/READOUT_PHYSICS_2026-07-08.md:82-127,130-172,230-271,275-320` |
| fork geometry H-A/B/C/D + separation property + predicted fix | DERIVED | `docs/READOUT_INFOGEOMETRY_2026-07-08.md:149-301` |
| operative fork = LINEAR-PRESENT-WRONG-MAP; all probe numbers | MEASURED (CARRIED) | `docs/READOUT_DIAGNOSIS_2026-07-08.md:19-34,89-96,106-147,151-208` |
| Growth basin separation (fork-e / basin limit) | PROVEN-KERNEL (CARRIED via R2) | `READOUT_PHYSICS:289-292` citing `Growth.lean:233,275` |

*Kernel HEAD `e9b33aa`. No lake build, no scoring run, no git write performed by this note.*
