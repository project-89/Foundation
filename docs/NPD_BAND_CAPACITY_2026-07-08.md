# NPD × BAND CAPACITY — the nested-torus address-space law, and the matched-DOF bands-vs-sites verdict (2026-07-08)

**STATUS: THEORY. No lake, no Lean edit, no kernel node touched, no heavy compute. This document states
a capacity law for the nested-PLM-depth (NPD) address space, extends it to multi-band substrates, checks
it against the measured deep-substrate recovery numbers, and pre-specifies the falsifiable predictions a
future rig (`multiband_substrate.py`) will test. It OWNS no rig code here; it imports the diagnosis and
the Lean/engine anchors READ-ONLY. Every metric named below is required to pass a positive control BEFORE
it scores anything — the program's recurring metric-shape trap (§6) is avoided by construction.**

**Tier legend (house style; never round up; a null is a result):**
`PROVEN-geometry` (standard synchronization theory or kernel-certified) · `DERIVED-here` (elementary
math under stated assumptions) · `MEASURED` (read from a rig/run, scale stated) · `MODELING-CHOICE`
(a definition, not derived) · `CONJECTURE-ours` (named, not established). The central discipline of this
document is the last line of §5: **representation ≠ barrier-stable storage**, so `m^D` is a ceiling, not
the dynamical capacity.

---

## 1. THE NESTED-TORUS GEOMETRY (stated precisely)

### 1.1 Configuration torus, order-parameter collapse, slow manifold [PROVEN-geometry]

`N` oscillators, each carrying a phase `θ_i ∈ S¹`. The instantaneous configuration is a point on the
`N`-torus `T^N = (S¹)^N`. This is the raw representation space; the dynamics lives on a much smaller
**slow manifold** whenever the coupling has locked the oscillators into clusters.

**The collapse (standard synchronization theory).** A phase-locked cluster is a set `C` of oscillators
whose *relative* phases are frozen (`θ_i − θ_j = const` for `i,j ∈ C`, up to the fluctuation floor). Its
internal degrees of freedom are pinned; only the **collective phase** — the common rotation `Ψ_C`, the
argument of the cluster order parameter `r_C e^{iΨ_C} = (1/|C|) Σ_{i∈C} e^{iθ_i}` — remains free. So a
locked cluster of size `|C|` collapses

```
        T^{|C|}   ⟶   S¹   (one collective circle, coordinate Ψ_C).
```

This is the Kuramoto order-parameter reduction (Acebrón et al. 2005, Rev. Mod. Phys., `bibliography.md:18` —
which defines the order parameter `r = |(1/N)Σ e^{iθ}|` and the phase-locking transition). The
collective-coordinate reduction that makes a locked population a *single* macroscopic phase is the standard
**Watanabe–Strogatz** result (Watanabe & Strogatz, 1993 *PRL* / 1994 *Physica D* — cited by name as a
standard result; it is not a separate `bibliography.md` entry). It is also exactly our own kernel object: a
`τ`-coherent, reachability-connected component **does not split** (`not_splits_of_coherent`,
`NestedDepth.lean:138`) — one coherent block behaves as one grounded circle, the NPD=0 anchor tied to the
GroundedLaplacian PD certificate (`cos ≥ R₀(2/π) > 0`, `NestedDepth.lean:135–144`).

**k clusters ⇒ slow manifold `T^k`.** When the field partitions into `k` mutually-locked clusters, the
slow dynamics live on the product of the `k` collective circles, `T^k`. The disjoint-union theorem
`splits_of_cut` (`NestedDepth.lean:176`) is the level-local statement that two label-separated parts
never coherently reach each other — two independent circles.

### 1.2 NPD tiers = a TREE of RELATIVE circle-coordinates (base and fibers) [PROVEN-geometry + MODELING-CHOICE]

NPD counts *clusters-within-clusters* (`NestedDepth.lean` header, lines 2–12): the `k` top-tier clusters
can themselves cluster into super-clusters, whose super-clusters cluster, and so on. The `npd` recursion
descends exactly on the instrument's control flow (`NestedDepth.lean:198`, `npd comp n`), giving a **tree
of tiers** whose depth is bounded by `npd comp n ≤ n` — the honest *multi-way* bound, **not** `log₂ n`,
because each level splits into ALL its components, not a balanced two (`npd_le`, `NestedDepth.lean:238`).

The geometry of that tree is an **iterated fiber bundle** on the torus. Two conventions we state rather
than smuggle:

- **Gauge.** The global rotation `θ_i ↦ θ_i + c` is a symmetry; the physically meaningful coordinates are
  **relative** phases. The root of the tree — the whole-system collective phase — is the gauge circle and
  carries no address. Every addressing coordinate is a *relative* coordinate of a child w.r.t. its parent.
- **Base and fibers.** At tier 1 the super-cluster collective phases, taken relative to the root, form the
  **base torus**. Over each base point sits a **fiber torus** of the tier-2 sub-cluster phases taken
  relative to their tier-1 parent; over each of those, a finer fiber; down to depth `d`. Each depth's
  coordinates are relative *to its own parent* — the "tree of relative circle-coordinates" the task names.

So the slow manifold is not a flat `T^k`; it is a **nested torus** — a rooted tree in which every node is
a collective circle and every non-root edge is a relative-phase coordinate. This is the geometric object
whose *capacity* we now count.

---

## 2. THE COUNTING ARGUMENT (per-circle resolution, effective dimension, capacity)

### 2.1 Per-circle resolution `m` from the phase-noise floor [DERIVED-here, assumptions A1–A3]

A collective circle is not a continuum of usable states; noise sets a smallest **resolvable phase** `δθ`,
and the circle holds `m ≈ 2π/δθ` distinguishable positions. We derive `m` from the phase-diffusion /
Fisher-information structure of a locked collective coordinate.

**Assumptions.**
- **(A1)** A locked collective phase, at the operating point, fluctuates as a **von Mises** distribution
  `f(Ψ) ∝ exp(κ cos(Ψ − μ))`, with concentration `κ` set by the operating coherence. The order parameter
  of the cluster is `r = A(κ) := I₁(κ)/I₀(κ)`. At the BKT operating point this is the canon value
  `r = R₀(K_BKT) = R₀(2/π) = 0.30320246` (`NestedDepth.lean:27–29`; `spectral.rs:38`), giving
  `κ = A⁻¹(0.3032) ≈ 0.637`.
- **(A2)** The resolvable phase is the Cramér–Rao standard error of the collective-phase estimate over the
  available integration window of `n_eff` independent samples. For a von Mises location parameter the
  per-sample Fisher information is `I_F(μ) = κ A(κ) = κ r` (Mardia–Jupp; `∂_μ ln f = κ sin(Ψ−μ)`,
  `E[sin²] = (1−A₂)/2`, `A₂ = 1 − (2/κ)A` ⇒ `I_F = κ A`). Hence `Var(μ̂) = 1/(n_eff κ r)`,
  `δθ = 1/√(n_eff κ r)`.
- **(A3)** Distinguishable states tile the circle at spacing `δθ` (a Nyquist-like count).

**Result.**

```
        m  ≈  2π / δθ  =  2π · √(n_eff · κ · r)                       (DERIVED-here)
```

With `r = 0.3032`, `κ ≈ 0.637` (so `κr ≈ 0.193`): `m ≈ 2π·0.44·√n_eff ≈ 2.8 · √n_eff`. Three honest
consequences. (i) `m` is **modest** — order tens, not thousands — and grows only as `√n_eff`, because at
the critical operating point the *single-shot* coherence is low (`r = 0.30`, a 72° cone,
`NPD_COMPLETE:88`). (ii) `m` is a **noise-floor** quantity: `m ∝ 1/σ_Ψ`, `log m = log 2π − ½ log(σ_Ψ²)`
with `σ_Ψ² = Var(μ̂)` the coordinate's noise variance — the form that drives the whole multi-band
comparison in §2.4. (iii) `m` is a property of the *coordinate*, so different tiers can have different
`m` (a coarse tier with a wide spectral gap is well-isolated → large `m`; a fine tier near the diffusion
continuum → small `m`; this is the retrodiction of §3).

### 2.2 Effective dimension `D` for a b-ary tree of depth `d` [DERIVED-here; two honest bounds]

Count the independent *relative* coordinates the address uses. For a `b`-ary tree of depth `d` there are
two defensible counts, and the truth sits between them; we state both rather than pick one.

- **Address-chain count (the hierarchical-addressing reading).** An address is a root→leaf **path**
  (`NPD_COMPLETE:384`, "an address is a path down the tier tree"). At each of the `d` tiers the path
  resolves one relative-phase coordinate — *which angular sector of the parent* the child occupies. So

  ```
        D_chain  =  Σ_{ℓ=1}^{d} 1  =  d.
  ```

  Branching enters as a **constraint on realization, not on the exponent**: a tier with `b` children
  partitions its circle into `b` sectors, so it *uses* `b` of the `m` resolvable positions. The realized
  address count is `b^d`, and the ceiling is `m^d`, coincident when `b = m`.

- **Full-manifold count (the raw geometric ceiling).** If instead every leaf circle is an independent
  usable coordinate, `D_full = (#leaves) − 1 = b^d − 1` (one gauge circle removed).

**Capacity.**

```
        N_addr  ≈  m^D,          D_chain = d  ≤  D  ≤  D_full = b^d − 1.        (DERIVED-here)
```

The gap between `m^d` and `m^{b^d−1}` is the crux the tiering in §5 addresses: the full-manifold count is
a representational *ceiling* that the dynamics cannot realize (an astronomically over-counted `m^{b^d}`);
the address-chain count is the operationally meaningful figure **if** the substrate reads depth as a
nested coordinate hierarchy. The **branching-vs-resolution** rule falls straight out: a tier can only
address `min(b, m)` of its children, so **when `b > m` the finest branches merge** — the exact
degradation §3 observes.

### 2.3 The two axes are orthogonal: bands raise the base, depth raises the exponent [DERIVED-here]

Adding `K` phase-bands per site gives each site `K` collective coordinates instead of one. In the
address-chain reading, each tier now resolves `K` coordinates rather than 1, so the per-tier alphabet
grows from `m` to `m^{K_eff}` (with `K_eff ≤ K` the *effective independent* band count, §2.4). Then

```
        N_addr  ≈  (m^{K_eff})^d  =  m^{K_eff · d}      ⇒     log N_addr  ∝  K_eff · d.
```

**Bands and depth multiply in log-capacity.** Depth is the *exponent* axis (`D ∝ d`); bands are the
*base* axis (`m ↦ m^{K_eff}`). The mixed partial is positive: a band added to a *deep* substrate buys
more than the same band added to a shallow one (`∂² log N_addr / ∂K ∂d > 0`). This is the sharp,
falsifiable form of "bands raise the per-site base, nesting raises the exponent" — turned into a
sign on a second derivative (P4, §4).

### 2.4 The MULTI-BAND extension: the matched-DOF sign law (bands-vs-sites) [DERIVED-here — the honest comparison, answer NOT assumed]

The fair null is **matched total DOF and matched coupling budget** (task Q1, asserted in-code in any rig):

```
        Config A (bands):   N sites × K bands       =  N·K phase-DOF
        Config B (sites):   N·K sites × 1 band      =  N·K phase-DOF.
```

Both have `N·K` circles. The only thing that can differ is **where the noise floor sits per coordinate** —
and that is decided by whether co-located bands **share a noise environment**. Decompose the phase noise
on a band as a site-**common** component (shared by all `K` bands on one site, variance `σ_c²`) plus a
band-**independent** component (variance `σ_i²`):

```
        θ_{site,b}  =  φ_site  +  η_site  +  ξ_b ,      Var(η_site) = σ_c²,   Var(ξ_b) = σ_i².
```

Change to collective coordinates per site. The **mean** coordinate `m̄` (the site's common phase) has
variance `σ_c² + σ_i²/K`; the `K−1` **relative** (cross-band contrast) coordinates have variance `2σ_i²`
each — **the common mode `η_site` cancels in every contrast** (common-mode rejection). Config B has `K`
independent site coordinates, each variance `σ_c² + σ_i²` (the total noise a lone band sees). Using
`log m = C − ½ log(σ²)` from §2.1, the log-capacity per matched `K`-circle group is

```
        A:  −½ log(σ_c² + σ_i²/K)  −  (K−1)·½ log(2σ_i²)
        B:  −K·½ log(σ_c² + σ_i²).
```

Setting `σ_i² = 1` and writing the **common-to-independent ratio** `ρ = σ_c²/σ_i²`, bands buy capacity iff
`A − B > 0`, i.e.

```
        Φ(K, ρ)  :=  K·log(ρ + 1)  −  log(ρ + 1/K)  −  (K−1)·log 2  >  0.       (DERIVED-here)
```

This is the **honest verdict function** — it does not assume the answer; it makes the answer a measurable
property of the substrate's noise-correlation structure:

- `ρ → ∞` (common-mode dominates): `Φ → (K−1)(log ρ − log 2) → +∞` ⇒ **BANDS-BUY-CAPACITY.** The `K−1`
  cross-band relative coordinates reject the dominant noise, so they are much sharper (`m_rel ≫ m_site`)
  than any distributed-site coordinate can be. Distributed sites have no shared noise environment, so no
  relative coordinate between them enjoys common-mode rejection.
- `ρ → 0` (independent noise): `Φ → log K − (K−1) log 2`. `Φ(2,0) = 0` (**BANDS-EQUIVALENT-TO-SITES** at
  `K=2` — the honest null: co-location is nothing special); `Φ(3,0) = log 3 − 2 log 2 ≈ −0.29 < 0`
  (**BANDS-HURT** slightly at `K=3`: the contrasts are noisier, `2σ_i²`, and the gain on the mean does not
  pay for it).
- **Threshold.** For `K = 3`, `Φ(3, ρ) = 0` at `ρ* ≈ 0.49`. In general `ρ*(K)` rises with `K`
  (`ρ*(2)=0`). So: **bands buy capacity iff the co-located-band noise is more common-mode than
  independent, past a `K`-dependent threshold `ρ*(K)`.**

The physics is one sentence: **co-located bands share a site's noise environment and can therefore carry
common-mode-rejected relative coordinates that the same DOF spent on more sites cannot.** Whether that
helps is not a matter of taste — it is `sign Φ(K, ρ)`, and `ρ` is a covariance the rig measures directly.

---

## 3. CHECK AGAINST THE MEASURED DEEP-SUBSTRATE NUMBERS

The diagnosis rig (`DEEP_SUBSTRATE_DIAGNOSIS_2026-07-08.md`) reports eigenVECTOR tier-recovery on the
fair G-DEG 2D torus, L up to 96 (N=9216):

| tier | what | L=12 | L=48 | L=96 |
|---|---|---|---|---|
| tier-1 (A1) | 4-block partition | 1.000 | 1.000 | 1.000 |
| tier-1 (A2) | 4 super-blocks | 1.000 | 1.000 | 1.000 |
| **tier-2 (A2)** | **16 sub-blocks (b=4 per super)** | **1.000** | **0.907** | **0.904** |

(`DEEP_SUBSTRATE_DIAGNOSIS_2026-07-08.md:196–199`, §4.) The finest tier is the only one that degrades,
and it degrades **with L**. Does the capacity law predict this — the RIGHT tier, the RIGHT direction?

**Yes, on both mechanisms of §2.**

1. **`m` degrades where the spectral gap closes (§2.1).** Per-circle resolution is a noise-floor quantity,
   `m ∝ 1/σ_Ψ`. A tier mode's noise floor is set by its isolation from the spatial-diffusion continuum —
   its spectral gap. The diagnosis measures that gap collapsing as `gap_ratio ≈ c₀ · contrast / L`
   (`DIAGNOSIS §2.2`, `c₀ ≈ 2.5`): the finest tier's gap is the smallest and closes fastest (A2
   `λ₁₆/λ₁₅ = 7.43 → 1.64` from L=8 → L=96, `DIAGNOSIS §2.1`). Smaller gap ⇒ more continuum contamination
   ⇒ smaller `m` for **that tier's** relative coordinate. The law predicts degradation hits the **finest
   tier first and worsens with L** — exactly the observed 1.000 → 0.904 on the 16-block tier while the
   coarse tiers stay 1.000.

2. **Branching exceeds resolution (`b > m`, §2.2).** The finest tier has `b = 4` sub-blocks per super. Its
   relative coordinate must resolve 4 branches, needing `m ≥ 4`. As L grows and the finest-tier gap closes,
   `m_finest` falls toward 4; recovery slides from perfect (`m ≫ 4`) to marginal (`m ≈ 4`, recovery 0.904,
   just above `τ_rec = 0.85`). Coarse tiers keep `m ≫ b` (wide gap) and stay perfect. The `b > m`
   merge-rule locates the failure at the finest tier — where it is observed.

**And the law predicts the RIGHT SHAPE of the failure: graceful, not a cliff.** Because `m` degrades
continuously with the gap, recovery should *slide* (1.000 → 0.907 → 0.904), not fall off a ledge —
matching the diagnosis's own headline that the failure is "progressive, not a cliff"
(`DIAGNOSIS §2.1`). Crucially, the diagnosis also shows the eigenVECTORS still *segment* the blocks
(0.904) long after the eigenVALUE gap has closed to 1.64 — **representation survives the barrier's
collapse.** The capacity law is consistent with this only in its UPPER-BOUND reading: `m^D` counts what
can be *represented*, and representation degrades gently; it does **not** certify that those addresses are
still *stored* behind escape barriers. That gap is the conjecture of §5.

---

## 4. FALSIFIABLE PREDICTIONS THE RIG WILL TEST

All predictions are frozen as both-way tokens BEFORE any scoring run; the rig asserts matched-DOF +
matched-coupling-budget in code, and every metric passes its positive control (§6) first.

**Q1 — the matched-DOF sign.**
- **P1 (the sign law).** On matched total-DOF, matched-coupling substrates, the theory predicts the sign of
  the capacity difference (Config A − Config B) equals `sign Φ(K, ρ)`, with `ρ = σ_c²/σ_i²` the co-located-
  band noise-correlation ratio and `Φ` the function of §2.4: at `K=3`, **BANDS-BUY** if `ρ > ρ*(3) ≈ 0.49`,
  **BANDS-EQUIVALENT** if `ρ ≈ ρ*`, **BANDS-HURT** if `ρ < ρ*`.
  - **What the rig actually does (referee P4, exactly as implemented `multiband_substrate.py`).** The Q1
    **verdict is ADJUDICATED by the confusion-knee ratio** `knee_MB / knee_SB` (from a positive-controlled,
    knee-interior-guarded capacity probe; `adjudicate_capacity()`), **NOT by `Φ`.** Separately, the rig
    **MEASURES `ρ`** — during the Q1 settles it decomposes each site's per-band phase fluctuations into a
    site-common component (variance `σ_c²`) and a band-independent residual (variance `σ_i²`) and computes
    `ρ = σ_c²/σ_i²` (`measure_rho()`, unbiased moment estimator `σ_i² = Var(indep)·K/(K−1)`, `σ_c² =
    Var(common) − σ_i²/K`) — and **reports `ρ`, `Φ(K,ρ)`, and its predicted sign ALONGSIDE the knee token
    as REPORTED-ONLY** (`phi_sign_law()`; not adjudicating). So `Φ(K,ρ)` earns its **first empirical data
    point**: the measured `ρ` gives a *prediction* that is checked *against* the independently-adjudicated
    knee ratio, never used to decide it. *This keeps it a genuine both-way test — the derivation makes no
    claim about which regime the real substrate is in — while cleanly separating the theory's prediction
    from the instrument's verdict, so a knee that violates the sign law is a visible, reportable tension,
    not a silently-enforced expectation.*

**Scaling predictions.**
- **P2 (depth = exponent).** `log N_addr` grows ~linearly in NPD depth `d`, slope `log m_eff`
  (address-chain reading, §2.2).
- **P3 (bands = base, with a collapse tell).** `log N_addr` grows ~linearly in `K_eff`; the capacity-vs-K
  slope *measures* `K_eff`, and `K_eff < K` is the signature of common-mode collapse (§2.4) — the same
  common mode that yields `ρ > 0`. So P3 and P1 are two reads of one covariance structure.
- **P4 (the multiplication).** The two axes multiply: `∂² log N_addr / ∂K ∂d > 0` (a band helps a deep
  substrate more than a shallow one, §2.3). This is the crisp discriminator between "bands and depth are
  orthogonal capacity axes" and "bands are redundant with sites."

**Q2 — the value-transform (the B3 "unless").**
- **P5 (cross-band transform).** Structured cross-band coupling of the theta–gamma cross-frequency form
  (`n:m` phase-locking; bio-anchor Canolty et al. θ–γ CFC, `bibliography.md:42–44`; Giraud & Poeppel
  multi-band hierarchy, `bibliography.md:391`) can carry content clamped in band `a` to a **non-identity
  transformed** read in band `b`, where a matched-DOF single-band substrate provably cannot. This is the
  frozen test of break **B3** (`ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md:127–130`): the value
  projection `W_V` "acquires a lattice analog only in a multi-band / multi-harmonic substrate, where it
  becomes a cross-band mixing / gain matrix." B3's "unless" is armed on our object.
  - Both-way tokens: **CROSS-BAND-TRANSFORM-WORKS** (B3's "unless" holds — the substrate gains a `W_V`
    analog; supports PARTIAL→CORRESPONDENCE-SUPPORTED, `ATTENTION_CORRESPONDENCE:334`) /
    **NO-TRANSFORM** (B3 refuted on our object — the correspondence break stands permanently) /
    **TRIVIAL-COPY** (the band-b read is identity/copy, not a transform — the void guard).
  - Void guard in code: measure the band-a→band-b map's deviation from identity; a copy fires
    TRIVIAL-COPY, never CROSS-BAND-TRANSFORM-WORKS.

**A load-bearing note on the archived engine (why Q2 is genuinely new).** The archived 3-band engine
(`PARADIGM_HANDOFF_2026_05_05_COMPREHENSIVE.md:164`, "Multi-band L0/L1 (apr66/apr67): 3 bands geometric
offsets on S¹") ran each band's phases **independently on the same K-field, drives, ω_c, and noise**, then
combined the per-band outputs by **uniform averaging** (`band_weights = 1/B`), with **no cross-band
coupling** (`metal_transformer.rs:314–334`). That architecture is *structurally incapable* of a
value-transform: an average of independent copies has no `a → b` mixing. So Q2's structured cross-band
coupling is not a re-run of apr66/apr67 — it is the missing mechanism. And it was never fairly tested for
capacity either: the apr64–75 sweep found every variation "settled within 1% on PPL — the metric was
structurally insensitive… L1 lives in directions PPL doesn't measure"
(`SESSION_HANDOFF_2026_04_30.md:11,18`). Multi-band was buried under a blind ruler.

---

## 5. TIERS — EXACT (what is proven-geometry, derived-here, conjecture)

**PROVEN-geometry (standard synchronization theory / kernel-certified).**
- A phase-locked cluster collapses `T^{|C|} → S¹` (one collective circle); `k` clusters ⇒ slow manifold
  `T^k`. This is the Kuramoto order-parameter reduction (Acebrón et al. 2005 RMP, `bibliography.md:18`) plus
  the standard Watanabe–Strogatz collective-coordinate reduction (cited by name; no `bibliography.md`
  entry), and it is our kernel object: `not_splits_of_coherent` (a coherent connected
  component is one block, `NestedDepth.lean:138`), `splits_of_cut` (a label cut gives two independent
  circles, `NestedDepth.lean:176`), the `npd` tree recursion (`NestedDepth.lean:198`), and the multi-way
  bound `npd ≤ n` (NOT `log₂ n`, `NestedDepth.lean:238`).

**DERIVED-here (elementary math under stated assumptions).**
- `m ≈ 2π√(n_eff κ r)` from the von Mises Fisher information `I_F = κ r` and the Cramér–Rao bound
  (assumptions A1–A3, §2.1).
- `D` and `N_addr ≈ m^D` with the two bounds `d ≤ D ≤ b^d − 1`, and the `b > m` finest-tier merge rule
  (§2.2).
- The multiplication `log N_addr ∝ K_eff · d` and the mixed-partial sign (§2.3).
- The matched-DOF sign law `sign Φ(K, ρ)`, `Φ(K,ρ) = K log(ρ+1) − log(ρ+1/K) − (K−1) log 2`, with
  `ρ*(2)=0`, `ρ*(3)≈0.49` (§2.4). *Assumptions carried:* von Mises coordinates; additive common+independent
  noise; `log m = C − ½ log σ²`; treating distinct coordinates as independent alphabets in the product
  capacity. Each is stated so a future tightening surfaces rather than hides.

**CONJECTURE-ours (named, not established).**
- **That `m^D` is the real capacity of the DYNAMICS, not just of the geometry.** `m^D` counts *resolvable
  representations* of the nested torus. Storage requires each address to sit behind a Kramers escape
  barrier taller than the retention horizon (`NPD_COMPLETE §2.1`, Lemma 3.3 stability, `exp(ΔH/D)`). The
  diagnosis's own gap-vs-eigvec split is the standing warning: the eigenVECTORS recover the blocks (0.904)
  **after the eigenVALUE gap — the barrier proxy — has closed to 1.64** (`DIAGNOSIS §2.3, §3`). So
  representation survives where the barrier does not. Therefore:

  ```
        N_addr(dynamical, barrier-stable)   ≤   m^D   (the representational ceiling).
  ```

  Pinning the *dynamical* capacity — the number of addresses that persist behind barriers over the horizon,
  not merely the number the eigenvectors can segment — is OPEN, and is precisely what the rig must probe
  with a **persistence / barrier** instrument (write an address, evolve under the operating-point noise for
  the horizon, re-read), NOT only a recovery instrument. Recovery measures `m^D`; persistence measures the
  conjecture. The two must be reported separately, on pain of repeating the gap-instrument's false
  positive in the opposite direction.

---

## 6. DISCIPLINE — the metric-shape trap, avoided by construction

Three times this program has scored a real mechanism with a ruler that could not register it: the **PPL
blind ruler** (multi-band "settled within 1%… structurally insensitive," `SESSION_HANDOFF_2026_04_30.md:11,18`);
the routing **transport-ruler**; and the deep-substrate **gap-instrument** (false-negative at scale,
`DEEP_SUBSTRATE_DIAGNOSIS_2026-07-08.md §3`). The same failure shape each time. The rig avoids it **by
construction**:

- **Positive control on every metric, before it scores anything.** A planted band-structured signal (a
  known cross-band comb; known nested tiers) MUST be detected at high score; a planted null (no band
  structure; shuffled bands) MUST NOT. A metric that fails either control is disqualified from scoring the
  real question. This is the direct antidote to the PPL insensitivity — a capacity/transform metric must
  *prove it can see band structure* before it is allowed to conclude there is none.
- **Frozen both-way tokens BEFORE any scoring run** (§4); AMBIGUOUS reported, never relabeled.
- **Matched total DOF + matched coupling budget asserted in code** (the only fair bands-vs-sites null).
- **Verdict rig GATES on orchestrator commit** (refuse `--run` until the prereg is committed; smoke only,
  < 2 min; five verdicts already running on this machine — nothing heavy launched).
- **PYTHONHASHSEED-reproducible**: deterministic seeds, no raw `hash()`.
- **This document owns NEW files only** (`multiband_substrate.py` + this doc, when the rig is built);
  `routing_check` / `edge_memory` machinery imported READ-ONLY; no shared module edited; no git commits
  (orchestrator reviews + commits).

**Bottom line.** The nested-torus collapse is proven geometry. The `m^D` counting and the matched-DOF sign
law `Φ(K, ρ)` are derived here under stated assumptions, and they already earn their keep: they retrodict
the finest-tier degradation the diagnosis measured (right tier, right direction, right shape), and they
turn the bands-vs-sites question into a sign on a measurable noise covariance rather than a matter of
belief. What remains conjecture is the one thing the diagnosis taught us to distrust — that a resolvable
representation is a barrier-stable memory. The rig's job is to measure `Φ(K,ρ)`, the K·d multiplication,
and the cross-band transform, each behind a positive control, and to report `m^D` (recovery) and the
dynamical capacity (persistence) as two numbers, never one.
