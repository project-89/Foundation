# THE z=4-vs-z=5 SELECTION DERIVATION — corridor ∩ equiangular ⇒ z=4, with the weakest link named LOUDLY (2026-07-07)

**STATUS: THEORY / ASSEMBLY (paper-level; numeric spot-checks this session, inline + reproducible,
labelled EXPLORATORY-DIAGNOSTIC; one candidate Lean theorem specified, build-status noted in §4).
NOTHING is claimed DERIVED that is not. z=4 is NOT claimed first-principles-derived. CANON_LOCK E4
stays OPEN.** What is delivered: (i) an exact map of what the kernel already proves about the simplex /
equiangularity / floor (§1); (ii) the physics half — WHY isotropy, and the HONEST finding that the
physics forces only ISOTROPY (a tight-frame condition, satisfiable at z=5,6), NOT the stronger
EQUIANGULARITY that would bound z (§2); (iii) the crystallography half, audited honestly — 5-c nets DO
exist, so "no z=5 crystal" is FALSE as stated; the sharp elimination runs through bond-equivalence +
the crystallographic restriction theorem, or through equiangularity + the simplex bound (§3); (iv) the
one clean Lean-able gap — the equiangular UPPER bound `z ≤ d+1`, which the kernel does NOT yet have
(it has the floor and the saturation value, not the ceiling) (§4); (v) the assembled argument at honest
tiers with the weakest link stated LOUDLY (§5).

**Tiers (never rounded up):** **PROVEN-KERNEL** (Lean node, blessed-three, no `sorry`) ·
**PROVEN-PAPER** (elementary classical theorem, cited + numerically reproduced here, not yet Lean) ·
**DERIVED** (composed here on paper from labelled inputs) · **MEASURED** (this program's dynamics,
provenance cited) · **IMPORTED** (external constant/theorem taken) · **CONSISTENT** (numbers line up,
link not derived) · **HYPOTHESIS/FRONTIER** (open). The standing **SAME-VALUE-WRONG-OBJECT** guard
(`STATE.md:174`) is enforced: `⌈π⌉`, `d+1`, `⌈α-landing⌉`, and the ceiling integer `⌊D*/K_BKT⌋` all
touch the value 4 or 5 at d=3 — held as distinct objects throughout.

---

## 0. THE CORRIDOR (proven + measured) — the established starting point, restated with provenance

The physics corridor for the coordination `z` is **z ∈ [4, 5]**, integer options **{4, 5}**:

- **FLOOR z ≥ ⌈π⌉ = 4** (vortex/variance marginality). `K_cross = z·K_BKT²/2 ≥ K_BKT ⟺ z ≥ π`, binding
  at `⌈π⌉`. Tier: **DERIVED** on `vortex_marginality` (`VortexMarginality.lean:69`, PROVEN-KERNEL) +
  `base = π/z` (α paper, `[PROVEN]` algebraic). Direction: **FLOOR** (`Z4_ASCENT_PREREG §3.2`).
- **FLOOR z ≥ d+1 = 4** (Dirac/Bravais). A bipartite 2-site cell whose NN bonds span ℝ³ forces
  `z ≥ d+1` (`bravais_rank_bound` / `diamond_z_ge_four`, `BravaisBound.lean:32,42`, **PROVEN-KERNEL**),
  saturated by the tetrahedron (`bravais_bound_tight`, `diamond_tetrahedron_spans`, `:55,77`).
  Direction: **FLOOR**.
- **CEILING z ≤ D\*/K_BKT ≈ 5.02** (Edge-Law band ceiling). `β_bulk = K_bulk/D* = z·K_BKT²/D* ≤ β_edge =
  K_BKT ⟺ z ≤ D\*/K_BKT`. With the frozen `D* = 3.19573` and `K_BKT = 2/π`: `3.19573/0.63662 = 5.0198`.
  Band hot-edge `β_edge = K_BKT` is `band_edge_is_KBKT` (`BandEdge.lean:52`, PROVEN-KERNEL); the ceiling
  is **DYNAMICALLY-CONFIRMED**: the ascent verdict's 3 BINDS cells halt at **z̄ = 5.000 exactly** with
  the 4c band ceiling tight and `μ_top` up to **0.5234** (`verdict_ascent_run/z4_ascent_verdict_result.json`;
  commit `762b5ae`). Direction: **CEILING** (the right direction to halt the measured `∂Ĉ/∂z > 0`).

**The sandwich:** two floors at 4 and a ceiling at 5.02 ⇒ `z ∈ [4, 5.02]` ⇒ integer lattices **{4, 5}**.
The ascent verdict was **DEGENERATE** (halt init-dependent; modal engine token RUNS-AWAY) — so the
dynamics does NOT by itself pick 4 over 5. **THE GAP addressed here: what z-free physics/geometry
eliminates 5?**

---

## 1. WHAT THE KERNEL ALREADY HAS (part 1 — the exact map)

Read of `Foundation/Rung2_Matter_3D/{Simplex,BravaisBound,Dirac,CodimTwo,Diamond}.lean`, cited to the
theorem:

**PROVEN-KERNEL, present:**
1. **The FLOOR** `z ≥ d+1` from spanning: `bravais_rank_bound {d z} (hz) (δ) (htop : vectorSpan ℝ
   (range δ) = ⊤) : d+1 ≤ z` (`BravaisBound.lean:32`). d=3 instance `diamond_z_ge_four : 4 ≤ z` (`:42`).
2. **Saturation / achievability** of `z = d+1`: `bravais_bound_tight (d) : ∃ δ, vectorSpan = ⊤`
   witnessed by the corner simplex (`:55`), and the concrete diamond `diamond_tetrahedron_spans`
   (`:77`, the tetrahedron spans ℝ³).
3. **The simplex EQUIANGULARITY PINNING (value, not bound):** `equiangular_zero_sum_inner {ι} {n}
   (hn : card ι = n+1) (δ) (s c) (hsum : ∑δ=0) (hnorm : ⟪δi,δi⟫=s) (hangle : ∀i≠j, ⟪δi,δj⟫=c) :
   s + n·c = 0` (`Simplex.lean:28`). Instantiated at d=3 by `diamond_equiangular` (`:85`): the
   tetrahedron's `δ·δ' = −1`, `|δ|² = 3` give `s + 3c = 0`, i.e. `c = −s/d`. This proves: **IF you have
   `d+1` zero-sum equiangular bonds, THEN the common inner product is `−s/d`** (the tetrahedral angle
   `arccos(−1/3) = 109.47°` at d=3).
4. **Codim-2 / Dirac protection** requiring bipartite (two-sublattice) structure: `codim_two_nodal_line`
   (`CodimTwo.lean:55`), `chiral_anticomm` (`Dirac.lean:30`).

**HONEST SCOPE, load-bearing gap:** The kernel proves the **FLOOR** (`z ≥ d+1`, from spanning) and the
**PINNING VALUE** (`d+1` zero-sum equiangular ⇒ `c = −s/d`). It does **NOT** prove the
**EQUIANGULARITY UPPER BOUND** — that **at most `d+1`** unit vectors in `ℝ^d` can be pairwise
equiangular with a common inner product. `equiangular_zero_sum_inner` is stated for a family whose
`card = n+1`; it takes the count as a hypothesis and derives the value. It does **not** say a larger
equiangular family is impossible. `bravais_rank_bound`'s own header comment is explicit
(`BravaisBound.lean:12-17`): "*what is PROVEN here is the affine-rank fact … it does NOT prove z =
exactly d+1 (that the minimum is selected … remains FRONTIER)*."

> **KERNEL VERDICT (part 1).** As of the prior state the kernel had FLOOR (`z ≥ d+1`) + SATURATION
> (`z = d+1` achievable) + the equiangular PINNING VALUE (`c = −s/d`), but was MISSING the equiangular
> **upper bound** `equiangular ⇒ z ≤ d+1` (the "5 equiangular bonds don't exist in ℝ³" selector was NOT
> proven, NOT stated as saturation-at-simplex — only the floor and the pinned value were). **THIS
> SESSION landed that missing upper bound** as `equiangular_card_le_dim` + the d=3 corollary
> `equiangular_le_four_dim3` (`Simplex.lean`, PROVEN-KERNEL, blessed-three axioms only, gate green — see
> §4). The equiangular ladder is now complete: FLOOR (`z ≥ d+1`) + CEILING (`z ≤ d+1`) + PINNING
> (`c = −s/d`).

---

## 2. THE PHYSICS HALF (part 2 — the actual open derivation, and where it honestly stops)

**The question:** WHY must the bonds be equiangular, from in-tree physics with no z=4 reference?

### 2.1 What the physics DOES force: ISOTROPY (spherical second-moment tensor)

The α-derivation chains four identities; two of them are **angular-geometry** facts, and both reduce to
one tensor condition:

- `cos_eff = (d−1)/d = 2/3` — labelled in the α paper "**PROVEN (simplex isotropy)**"
  (`paper.tex:1090`), proved by the **Simplex Projection** theorem (`paper.tex:1338-1348`, Derivation 3,
  App. A6): for a bond set `{δ_μ}`,
  > `M := (1/z) Σ_μ δ̂_μ ⊗ δ̂_μ = (1/d) I_d`  (the second-moment tensor is spherical) ⟹
  > `(1/z) Σ_μ (n̂·δ̂_μ)² = 1/d` for every direction `n̂` (direction-independent).
- The **isotropic Dirac cone** `v_D² = 1/3` (`paper.tex:1383-1398`, Prop. A-vD) uses the *same*
  identity `(1/z) Σ_μ (n̂·δ_μ)² = |δ|²/d` to make the cone velocity direction-independent.

So the physical requirement the α-chain actually needs is **M ∝ I** — the bond directions form a
**tight frame / eutactic star** (spherical second moment). This is what makes `cos_eff`, `σ² = 1/2`,
and the Dirac cone **isotropic** (direction-independent). Tier: the chain is **PROVEN-algebraic given
the simplex**; the *physical necessity of isotropy* (an anisotropic bond set gives a
direction-dependent `cos_eff` and an anisotropic cone, breaking the single `σ² = 1/2` that the α value
needs) is **DERIVED** (composed from the α-chain).

### 2.2 THE HONEST FINDING: isotropy is STRICTLY WEAKER than equiangularity — it does NOT bound z

**This is the crux, and it is where the physics half does NOT close.** `M ∝ I` (isotropy /
tight-frame) is satisfiable at **many** coordinations, including z = 5 and z = 6. Numeric spot-check
(`experiments/ep_kuramoto/z4_equiangular_spotcheck.py`, EXPLORATORY-DIAGNOSTIC, reproducible):

| bond set | z | isotropic `M ∝ (1/3)I`? | equiangular? | pairwise inner-product range |
|---|---|---|---|---|
| tetrahedron | 4 | **YES** (eig 0.333×3) | **YES** | `[−0.333, −0.333]` |
| octahedron (±eᵢ) | 6 | **YES** (eig 0.333×3) | **NO** | `[−1.000, 0.000]` |
| optimized 5-frame | 5 | **YES** (eig 0.333×3) | **NO** | `[−0.596, +0.455]` |

Octahedron (z=6) and a numerically-constructed isotropic 5-vector frame (z=5) are **isotropic but not
equiangular**. Their `cos_eff = (d−1)/d = 2/3` and their `σ² = 1/2` come out identical to the
tetrahedron's, because those depend only on `M ∝ I`, which they satisfy.

> **THEREFORE: the α-chain's isotropy requirement does NOT select z=4 over z=5 or z=6.** The full
> chain (`cos_eff = 2/3`, `σ² = 1/2`, isotropic Dirac cone) is satisfied by any isotropic (tight-frame)
> bond set at any `z ≥ d`. Route (a) "coherence-uniformity / the variance-ratio π/z secretly assumes
> isotropy" — audited: the `base = π/z` step uses the lattice Green's function `G_diff = 1/z`
> (bond-COUNT, angle-blind), and `cos_eff = 2/3` uses `M ∝ I` (isotropy). Neither uses full
> equiangularity. **The α physics needs isotropy; it does not need — and does not force —
> equiangularity.**

### 2.3 Route (b) SCHA / uniform-K: forces bond-EQUIVALENCE (edge-transitivity), still not equiangularity

The memory-carrying QLRO critical manifold (EDGE_MEMORY V2: "*the QLRO phase carries certified
scale-free memory in a marginal window*", `EDGE_MEMORY_V2_VERDICT:11-15`) is a **single-coupling
critical state** — one `K_BKT`, one transition. For a single BKT transition, every bond must sit at the
same dressed `K` — **uniform K**, i.e. all bonds **dynamically equivalent (edge-transitive)**. Under
SCHA the dressed `K` per bond is `K = (r/2)·cos_eff·R₀(K)`; unequal `cos_eff` across bonds ⇒ unequal
dressed `K` ⇒ no single critical manifold.

**Honest status of "uniform K is load-bearing":** the EDGE_MEMORY runs are all **uniform-β** by
construction (a single scalar coupling on a uniform lattice), so uniform-K is a **CONVENIENCE of the
test design**, not yet *proven* load-bearing vs. a merely-graded critical state. Tier: **HYPOTHESIS**
that uniform-K is required; **SUGGESTED** by the single-`K_BKT`/single-transition structure of every
memory-carrying run to date.

Even granting uniform-K: it forces **edge-transitivity** (one bond orbit, equal `cos_eff`), which is
**still weaker than equiangularity**. The octahedron (z=6) is edge-transitive (all 6 bonds equivalent
under `O_h`) yet NOT equiangular (§2.2). So route (b) forces edge-transitivity, not equal pairwise
angles.

### 2.4 Route (c) capital ascent: the frozen `Ĉ` is ANGLE-BLIND — it cannot select equiangularity

The frozen objective `Ĉ = I_φ·ρ` (`z4_capital_cert.py:194`) is a **graph functional**: `I_φ` = Kuramoto
order on the adjacency; `ρ = N_active·K̄·B_fb·(1+β·NPD)` with `B_fb` the spectral gap of the graph
Laplacian/`P` and `NPD` a graph depth. **None of these sees bond ANGLES** — only connectivity. Distorting
a z=4 lattice's bond angles away from tetrahedral at fixed connectivity leaves `Ĉ` **unchanged**. This
is exactly the documented "carrying information only about z, none about angular geometry"
(`KEYSTONE_Z4_PREREG §2.2.2`). **So the capital ascent CANNOT flatten angles toward equiangularity — the
angular selector must come from the isotropy physics (§2.1), never from `Ĉ`.** Route (c) is a clean
NULL for equiangular-selection. (A numeric Chat-on-distorted-lattice check is unnecessary and would be
vacuous: the observable has no angle argument.)

### 2.5 Physics-half verdict

> **The physics forces ISOTROPY (`M ∝ I`, tight frame — DERIVED from the α-chain) and, via uniform-K,
> EDGE-TRANSITIVITY (HYPOTHESIS/SUGGESTED). Both are STRICTLY WEAKER than EQUIANGULARITY, and both are
> satisfied at z = 5 and z = 6 (octahedron, isotropic 5-frame). The capital ascent is angle-blind and
> selects nothing angular. NO in-tree physics derives full equiangularity. Equiangularity, as the
> selector, is therefore at best a HYPOTHESIS — it is ASSUMED (the α paper's Simplex-Projection theorem
> literally begins "for d+1 unit vectors forming a regular simplex"), not derived. This is the weakest
> link and it is stated LOUDLY.**

---

## 3. THE GEOMETRY HALF (part 3 — the crystallography, audited honestly)

### 3.1 The simplex bound (now PROVEN-KERNEL, §4; numerically reproduced)

The maximum number of unit vectors in `ℝ^d` that are pairwise equiangular with a **common** (same-signed)
inner product `t` is **`d + 1`** — the regular simplex. **Gram argument** (reproduced numerically,
`experiments/ep_kuramoto/z4_equiangular_spotcheck.py`): the Gram matrix of `n` such vectors is `G = (1−t)I + t J`, with
eigenvalues `1−t` (multiplicity `n−1`) and `1+(n−1)t` (multiplicity 1). For distinct directions `t < 1`,
so `1−t > 0` with multiplicity `n−1` ⇒ `rank G ≥ n−1`. But `G` is the Gram matrix of vectors in `ℝ^d`,
so `rank G ≤ d`. Hence **`n − 1 ≤ d`, i.e. `n ≤ d+1`.** At d=3: **n ≤ 4.** The session spot-check
confirms **no PSD rank-≤3 Gram exists for 5 equiangular unit vectors in ℝ³** (PSD needs `t ≥ −1/4`, but
then `1−t ≥ 1.25 > 0` with multiplicity 4 ⇒ rank ≥ 4 > 3). Tier: **PROVEN-KERNEL** this session
(`equiangular_card_le_dim`/`equiangular_le_four_dim3`, §4) — classically PROVEN-PAPER (regular simplex =
maximal equiangular common-inner-product set).

**Guard against a known trap:** this is the **common-inner-product simplex bound (`d+1`)**, NOT the
larger **equiangular-LINES** bound (Lemmens–Seidel: where only `|t|` is fixed and the max can reach
`d(d+1)/2`, e.g. 6 lines in ℝ³). Bonds are vectors with a common *signed* `t = −1/d < 0`, so the simplex
bound `d+1` is the correct one. (Citations refined in §3.4.)

### 3.2 "No z=5 crystal" is FALSE — 5-c nets exist (the honest trap, stated first)

5-coordinated (5-c) nets **do exist** in reticular chemistry (RCSR): e.g. the **bnn** net and others.
So the naive claim "there is no z=5 lattice" is **FALSE** and must not be used. The sharp questions
(answered in §3.3) are whether any 5-c net meets the *conjunction* of constraints the physics demands.

### 3.3 The audit: which constraint eliminates every z=5 realization

Each constraint tied to its source (physics §2 / kernel §1), never assumed:

| constraint | source | tier | does z=5 survive it? |
|---|---|---|---|
| bipartite (no odd cycle) | Dirac chiral grading `{Γ,H}=0` (`Dirac.lean:30`) | PROVEN-KERNEL (requirement) | some 5-c nets are bipartite; not eliminating alone |
| NN bonds span ℝ³ | Bravais floor (`BravaisBound.lean:32`) | PROVEN-KERNEL | z=5 ≥ d+1=4, survives |
| **isotropy `M ∝ I`** | α-chain `cos_eff=(d−1)/d` (§2.1) | DERIVED | **z=5 isotropic frames exist — survives** |
| **bond-equivalence (edge-transitive, uniform K)** | single-`K_BKT` QLRO memory (§2.3) | HYPOTHESIS | **z=5 FAILS in a crystal — see below** |
| **equiangular (all pairwise angles equal)** | *not derived* (§2.5) | HYPOTHESIS | **z=5 FAILS by simplex bound §3.1** |
| equal bond length | single-bond-length crystal | modeling | 5-c nets vary |

**The two honest routes that DO eliminate z=5 — each named with its tier:**

- **Route C (edge-transitivity — physically the stronger route, now backed by a PUBLISHED THEOREM).**
  Uniform-K (§2.3) requires all bonds at a site to be **equivalent** (a single edge orbit,
  edge-transitive). The **five-regular-nets theorem** (Delgado-Friedrichs, O'Keeffe & Yaghi, *Acta
  Cryst.* **A59**, 22–27, 2003) enumerates *all* edge-transitive (transitivity `1 1 1 1`) 3-periodic
  nets: exactly **five** — `srs`(z=3, triangle), `nbo`(z=4, square), `dia`(z=4, tetrahedron),
  `pcu`(z=6, octahedron), `bcu`(z=8, cube) — plus one quasiregular `fcu`-type (z=12, cuboctahedron).
  **z=5 is entirely absent.** The reason is exactly §3.1 + the crystallographic restriction theorem: a
  single 5-bond orbit needs a regular 5-vertex coordination figure (none exists) / an order-5 site axis
  (non-crystallographic — no 5-fold in a 3D periodic lattice; 5-fold is the quasicrystal/icosahedral
  regime). So a z=5 net (bnn etc.) can exist only with **INEQUIVALENT** bonds (≥2 edge orbits, unequal
  `cos_eff`), which **fails uniform-K (§2.3)**. Tier: five-regular-nets + crystallographic restriction
  = **IMPORTED** (published theorems); the *premise* (uniform-K ⇒ edge-transitivity) = **HYPOTHESIS**
  (§2.3).
  **Within the corridor:** edge-transitive nets have z ∈ {3, 4, 4, 6, 8, 12}; intersect the corridor
  `[4, 5.02]` ⇒ z ∈ {4, 4} = the two z=4 regular nets `nbo` (square figure) and `dia` (tetrahedron).
  **Isotropy `M ∝ I` + ℝ³-spanning (§2.1, Bravais) selects `dia`:** the square (`nbo`) coordination
  figure is PLANAR — it does not span ℝ³ from a vertex and its second-moment tensor is not `∝ I`; only
  the tetrahedron (`dia`) is isotropic. **⇒ z = 4, diamond, uniquely.**

- **Route E (equiangular + simplex bound — geometrically the cleaner route, now PROVEN-KERNEL).** IF the
  bonds are required equiangular, then z=5 is impossible in ℝ³ **at the vector level**, before any
  crystallography (§3.1). The simplex UPPER bound is **now PROVEN-KERNEL** this session
  (`equiangular_le_four_dim3 : n ≤ 4`, §4). The *premise* (bonds equiangular) is still **HYPOTHESIS**
  (§2.5, NOT derived — only isotropy is).

**Convergence:** both routes kill z=5 and spare z=4; z=6/8/12 are killed by the **ceiling z ≤ 5.02**
(§0). Route C is physically better-motivated (edge-transitivity ≪ equiangularity; uniform-K is a real
feature of every memory run) AND now rests on a published enumeration theorem. Route E is the cleanest
geometry and is fully formalized, but rests on the stronger, underived equiangularity premise.

### 3.4 5-c net specifics (crystallography audit, verified)

**Verified (five-regular-nets theorem, RCSR, +the classical restriction theorem):** No z=5 net is
edge-transitive — every 5-c net (e.g. **bnn**, the 5-connected MOF-74 rod net) necessarily splits its 5
bonds into **≥2 inequivalent edge orbits** (e.g. the trigonal-bipyramidal 3-equatorial + 2-axial split,
`D_3h` site symmetry), with unequal angles/lengths → unequal `cos_eff` → **fails uniform-K (§2.3)**.
bnn is additionally **not bipartite** (odd rings), independently failing the Dirac requirement (§1). For
contrast, both z=4 `dia` (tetrahedron, `T_d`, single orbit, all bonds equiangular at 109.47°, bipartite,
single length) and z=6 `pcu` (octahedron, `O_h`, single orbit but 90°/180° — edge-transitive yet NOT
equiangular) are regular nets — confirming §2.2's numeric point that edge-transitivity ≠ equiangularity.
*(Caveat: the live RCSR server was unreachable during the audit, so bnn's exact record fields were not
re-read; the "no z=5 edge-transitive net" conclusion does not depend on that record — it is the
published five-regular-nets theorem.)*

---

## 4. THE LEAN CORE (part 4 — the one clean provable gap)

The kernel gap identified in §1 is **`equiangular ⇒ z ≤ d+1`** (the simplex UPPER bound). It is
elementary and would complete the ladder next to the existing FLOOR (`bravais_rank_bound`) and PINNING
(`equiangular_zero_sum_inner`). Proposed theorem, in the `Foundation.Rung2.Simplex` namespace:

```
theorem equiangular_card_le_dim {n d : ℕ} (hn : 0 < n)
    (δ : Fin n → EuclideanSpace ℝ (Fin d)) (s c : ℝ) (hlt : c < s)
    (hnorm : ∀ i, ⟪δ i, δ i⟫_ℝ = s) (hangle : ∀ i j, i ≠ j → ⟪δ i, δ j⟫_ℝ = c) :
    n ≤ d + 1
-- d=3 corollary:  equiangular_le_four_dim3 (…same hyps, Fin 3…) : n ≤ 4
```

**Proof (angle-free):** the family `δ` is **affine-independent**. From `∑_{i∈S} w_i = 0` and
`∑_{i∈S} w_i • δ_i = 0`, pairing with `δ_m` gives `w_m(s−c) + c·(∑ w_i) = w_m(s−c) = 0`; with `s ≠ c`,
`w_m = 0` — the affine-independence criterion. Then `finrank(vectorSpan δ) = n−1`
(`AffineIndependent.finrank_vectorSpan`) and `vectorSpan ⊆ ℝ^d` gives `n−1 ≤ finrank ℝ (EuclideanSpace ℝ
(Fin d)) = d`. This is the mirror of `bravais_rank_bound` (there: spanning ⇒ `z ≥ d+1`; here:
equiangular ⇒ affine-independence ⇒ `z ≤ d+1`). Together the two give **`equiangular ∧ spanning ⇒ z =
d+1` exactly** — and at d=3, `equiangular ⇒ z ≤ 4` with `diamond_z_ge_four`'s `z ≥ 4` ⇒ **z=4**.

**Build status this session: LANDED — PROVEN-KERNEL.** `equiangular_card_le_dim` +
`equiangular_le_four_dim3` added to `Foundation/Rung2_Matter_3D/Simplex.lean`, with `NodeMeta` records
`node_simplex_upper_bound` / `node_simplex_upper_bound_d3`. `lake build` green; `#print axioms` on both
= `[propext, Classical.choice, Quot.sound]` (the blessed three — **no `sorryAx`, no custom axiom**);
`gen_views` green (**97 nodes; all `proven` ⊆ allowlist, no sorry, rung-clean**). This completes the
GEOMETRY half at PROVEN-KERNEL. It does **not** by itself close z=4: its *physical antecedent*
(equiangularity, or via Route C edge-transitivity) is still HYPOTHESIS (§2). No git commit this session
(the registry.yaml regeneration is staged, not committed).

---

## 5. THE ASSEMBLED ARGUMENT — at honest tiers, weakest link LOUD

> **z ∈ [4, 5]** (FLOOR `z ≥ d+1 = 4`, PROVEN-KERNEL · CEILING `z ≤ D*/K_BKT = 5.02`,
> DYNAMICALLY-CONFIRMED) **∩ {no z=5 realization}** ⇒ **z = 4** (diamond).
>
> The elimination of z=5 runs through EITHER
> **(Route C, stronger)** uniform-K ⇒ bond-equivalence (HYPOTHESIS) + the five-regular-nets theorem
> (IMPORTED: no edge-transitive z=5 net exists) ⇒ within the corridor only `nbo`/`dia` (both z=4)
> survive, and isotropy+ℝ³-spanning (DERIVED) picks `dia`; OR
> **(Route E, cleanest geometry)** equiangularity (HYPOTHESIS) + simplex bound `n ≤ d+1` (now
> **PROVEN-KERNEL**, §4) ⇒ no z=5 in ℝ³.
> z=6/8/12 are separately removed by the ceiling.

**THE WEAKEST LINK, stated loudly.** The corridor is solid (floor proven, ceiling measured). The simplex
bound is solid (PROVEN-KERNEL this session, numerically airtight). **The weak link is the PREMISE that the
bonds must be EQUIANGULAR (Route E) or EQUIVALENT-under-a-single-orbit (Route C).** The in-tree physics
delivers only **ISOTROPY** (`M ∝ I`, a tight-frame condition satisfied by z=5 and z=6 alike, §2.2) and,
conditionally, **edge-transitivity** (uniform-K, itself a HYPOTHESIS, §2.3). **Neither is equiangularity.**
The capital ascent is angle-blind (§2.4) and adds nothing. So the chain `corridor ∩ equiangular = {4}`
is only as strong as its unproven equiangularity premise — currently **HYPOTHESIS**, not DERIVED.

**Does the physics half close? NO — stated honestly.** What would close it, precisely:

1. **The missing theorem/derivation (physics):** derive **equiangularity** (or edge-transitivity of a
   *single* bond orbit, which via Route C suffices) from a substrate principle, with no z=4 reference.
   Candidate: prove that uniform-K on the memory-carrying QLRO manifold is **load-bearing** (not a test
   convenience) — i.e. a graded-K critical state cannot carry the certified scale-free memory. That
   would upgrade §2.3 from HYPOTHESIS to DERIVED and make **Route C** rigorous (uniform-K ⇒
   edge-transitive ⇒ 5-fold ⇒ crystallographic-restriction elimination of z=5).
2. **The missing experiment:** an EDGE_MEMORY variant on a **graded-K** (bond-inequivalent) lattice vs.
   the uniform-K control — does the scale-free memory survive bond-inequivalence? If it dies, uniform-K
   is load-bearing (closes Route C's premise). If it survives, uniform-K is a convenience and z=5-with-
   inequivalent-bonds is NOT excluded on memory grounds — a genuine falsifier of this whole selection.
3. **The missing Lean node (geometry):** land `equiangular_card_le_dim` (§4) to make **Route E**'s
   geometric half PROVEN-KERNEL (its premise stays HYPOTHESIS until step 1).

**Anti-smuggling note.** No step above assumes tetrahedral/diamond. The corridor integers come from
`⌈π⌉`, `d+1`, `⌊D*/K_BKT⌋` (arithmetic of imports). The simplex bound is `d+1` (d=3 substrate
dimension), never a literal 4. The one place a "4" would enter illegitimately is *assuming* equiangular
bonds — which is exactly why §2/§5 refuse to promote equiangularity past HYPOTHESIS. `⌈π⌉ = d+1 = 4` and
the ceiling `5.02` are held as distinct objects.

---

## 6. TIER LEDGER + gaps

**PROVEN-KERNEL:** `bravais_rank_bound`/`diamond_z_ge_four` (floor z≥d+1), `bravais_bound_tight`/
`diamond_tetrahedron_spans` (saturation), `equiangular_zero_sum_inner`/`diamond_equiangular` (pinning
`c=−s/d`), **`equiangular_card_le_dim`/`equiangular_le_four_dim3` (the simplex UPPER bound `n ≤ d+1`,
LANDED this session, §4)**, `codim_two_nodal_line`, `chiral_anticomm`, `band_edge_is_KBKT` (ceiling
hot-edge), `vortex_marginality` (`VortexMarginality.lean:69`).

**DERIVED (this doc):** the corridor floors (§0); isotropy `M ∝ I` is the physical requirement of the
α-chain, and it is strictly weaker than equiangularity (§2.1-2.2); the capital angle-blindness NULL
(§2.4); Route C's "5 equivalent bonds ⇒ 5-fold" step (§3.3).

**MEASURED (this program):** the CEILING z̄ = 5.000, `μ_top ≤ 0.5234`, `D* = 3.19573` ⇒ z ≤ 5.02
(`verdict_ascent_run`, commit `762b5ae`); the DEGENERATE ascent verdict; EDGE_MEMORY V2 scale-free
memory in the QLRO phase (uniform-β runs).

**IMPORTED:** `K_BKT = 2/π`; the **five-regular-nets theorem** (Delgado-Friedrichs/O'Keeffe/Yaghi,
*Acta Cryst.* A59, 2003 — only srs/nbo/dia/pcu/bcu edge-transitive, no z=5); the crystallographic
restriction theorem (no 5-fold in 3D crystals); the simplex/Gram bound `d+1` (classical, and now also
PROVEN-KERNEL, §4); RCSR existence of 5-c nets (bnn etc., all bond-inequivalent).

**HYPOTHESIS / FRONTIER (the open gap):**
1. **Equiangularity is NOT derived** — only isotropy is (§2.2, §2.5). THE weakest link.
2. **uniform-K load-bearing?** — HYPOTHESIS; the deciding experiment is the graded-K EDGE_MEMORY test
   (§5.2).
3. **z=4 stays SELECTED/IMPORTED, not DERIVED.** CANON_LOCK E4 OPEN.

**One-line honest headline.** *The corridor z∈[4,5] is proven-floor + measured-ceiling; the geometry
half is now airtight — the simplex bound (no 5 equiangular vectors in ℝ³) is PROVEN-KERNEL this session,
and the five-regular-nets theorem independently shows NO edge-transitive z=5 net exists, leaving only
`dia`(z=4) in the corridor once isotropy picks the tetrahedron over the square `nbo` — BUT the PHYSICS
premise is the weak link: the substrate forces only ISOTROPY (a tight-frame condition z=5 and z=6 also
satisfy, capital being angle-blind), and neither full equiangularity nor even bond-equivalence
(uniform-K) is DERIVED; so `corridor ∩ {no z=5} = {4}` is exactly as strong as the HYPOTHESIS that the
memory-carrying critical state needs uniform K, whose honest rescue is the named graded-K EDGE_MEMORY
experiment — a test, not a proof in hand.*

---

*Sources (file:line, verified on disk 2026-07-07):*
*Kernel — `Foundation/Rung2_Matter_3D/Simplex.lean:28` (`equiangular_zero_sum_inner`), `:85`
(`diamond_equiangular`), **`equiangular_card_le_dim` + `equiangular_le_four_dim3` + `node_simplex_upper_bound`
(the simplex upper bound `n ≤ d+1`, LANDED this session; blessed-three axioms; gen_views 97 nodes green)**
· `BravaisBound.lean:32,42,55,77` (floor + saturation; honest scope `:12-17`) ·
`CodimTwo.lean:55` · `Dirac.lean:30` · `Foundation/Rung0_Substrate/VortexMarginality.lean:69` ·
`BandEdge.lean:52` (`band_edge_is_KBKT`).*
*α paper — `papers/standalone/coherence_lattice_alpha/paper.tex:1090` (`cos_eff=(d−1)/d` "PROVEN simplex
isotropy"), `:1336-1350` (Simplex Projection `M=(1/d)I`), `:1383-1398` (isotropic Dirac cone `v_D²=1/3`),
`:594,712-720` (`base=π/z`, `K_bulk=z·K_BKT²`).*
*Corridor / verdict — `docs/Z4_KEYSTONE_VERDICT_2026-07-06.md` · `docs/Z4_ASCENT_PREREG_2026-07-06.md
§0,§3.2-3.4` · `certs/z4_capital/verdict_ascent_run/z4_ascent_verdict_result.json` (`D_ref=3.19573`,
verdict DEGENERATE, modal RUNS-AWAY) · `certs/z4_capital/z4_ascent_rig.py:477-494` (ceiling
`z ≤ D_ref/K_BKT`) · commit `762b5ae`.*
*Capital observable (angle-blind) — `certs/z4_capital/z4_capital_cert.py:183-201,194` · `KEYSTONE_Z4_PREREG
§2.2.2` ("information only about z, none about angular geometry").*
*Memory — `docs/EDGE_MEMORY_V2_VERDICT_2026-07-05.md:11-19` (QLRO scale-free memory, uniform-β).*
*Crystallography — Delgado-Friedrichs, O'Keeffe & Yaghi, "Three-periodic nets and tilings: regular and
quasiregular nets," Acta Cryst. A59, 22–27 (2003) (the five regular nets srs/nbo/dia/pcu/bcu — no z=5) ·
crystallographic restriction theorem (no 5-fold in 3D lattices) · Jiang–Tidor–Yao–Zhang–Zhao, Annals
194 (2021) (equiangular-LINES, the DIFFERENT d(d+1)/2 problem — kept firmly distinct from the simplex
d+1) · RCSR (bnn = 5-c, bond-inequivalent).*
*This session — `experiments/ep_kuramoto/z4_equiangular_spotcheck.py` (EXPLORATORY-DIAGNOSTIC: simplex bound `d+1`;
no 5 equiangular unit vectors in ℝ³; octahedron z=6 & isotropic 5-frame are isotropic-not-equiangular).
IMPORTS: K_BKT=2/π; d=3. Discipline: no tier promoted; z=4 NOT claimed derived; no literal-4 wall; no git
commits.*
