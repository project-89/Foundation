# Z1 — z=4 AS CONSTRAINED ASCENT: the Edge-Law inversion applied to lattice selection (2026-07-05)

**STATUS: THEORY / REFORMULATION (paper-level; no lake; one numeric spot-check run this session,
inline + reproducible, labelled EXPLORATORY-DIAGNOSTIC). NOTHING NEW PROVEN KERNEL-SIDE. z=4 is NOT
claimed derived. What is delivered is (i) the reformulated keystone claim, (ii) the theorem-SHAPE it
needs (the topology-space analogue of `edge_law_pinned`), (iii) the four candidate walls each derived
from its named corpus object with its predicted active-set signature, (iv) the one discriminating
computation the reformulation adds — the ACTIVE-SET SIGNATURE observable — and (v) the honest tier of
every step.**

**The move, in one sentence.** Every prior *dynamical-selection* attempt sought z=4 as an INTERIOR
optimum of some coherence objective over graph topologies; the week refuted exactly that shape for
K_BKT (interior self-tuning FALSE — 2/π is a repeller, `V′(2/π) = −0.1192·η ≠ 0`; the truth is the
KKT boundary with μ > 0, `EDGE_LAW_PINNING_2026-07-04.md §2,4`). This note transposes the inversion
from COUPLING space to TOPOLOGY space: z=4 is reformulated as the **active-constraint boundary of the
coherence ascent over topologies**, with a strictly positive topology-space multiplier μ_top > 0 — not
the argmax of any smooth objective.

**Tiers (never rounded up):** **PROVEN-KERNEL** (Lean node, blessed-three, no sorry) · **DERIVED**
(composed on paper from labelled inputs) · **EMPIRICAL** (measured this session, provenance cited) ·
**IMPORTED** (external constant taken) · **CONSISTENT** (numbers line up, link not derived) ·
**FRONTIER** (open). The standing **SAME-VALUE-WRONG-OBJECT** guard (STATE.md:174) is enforced
throughout: ⌈π⌉ = d+1 = ⌈α-landing⌉ = 4 at d=3 are THREE DIFFERENT OBJECTS that collapse to one value
only here (§6).

---

## 0. What is imported vs asked, up front

- **IMPORTED, unchanged:** `K_BKT = 2/π` (Kosterlitz vortex-marginality, the program's one import,
  `EDGE_LAW_PINNING §6.1`); `β = K/D` as effective coupling (LT-18); the α-paper algebra
  `K_bulk = 2z·K_BKT/π = z·K_BKT²` and `base = π/z` (proven-algebraic GIVEN marginality,
  `paper.tex:712-720,594`).
- **PROVEN-KERNEL, unchanged, and NOT the selection:** the STRUCTURAL floor `z ≥ d+1` with saturation
  and the codim-2 / chiral / simplex ladder (`BravaisBound.lean:32,42,55,77`; `CodimTwo.lean:39,55`;
  `Dirac.lean:30`; `Simplex.lean:28`). These prove z **cannot be less than** 4 and that 4 is
  **achievable** — explicitly NOT "z = exactly 4 is *selected by the dynamics*"
  (`BravaisBound.lean:116-118`, honest-scope comment).
- **ASKED (this note):** re-pose the OPEN dynamical-selection question (CANON_LOCK E4:69, STATE.md:143)
  in the constrained-ascent shape, and specify the computation that would discriminate WHICH wall is
  active — i.e. turn "find the objective whose interior max is z=4" (the refuted shape) into "measure
  the sign of the ascent gradient and the active constraint's multiplier at the crystallized state."

---

## 1. Why the INTERIOR-OPTIMUM framing is the already-refuted shape — for z exactly as for K

### 1.1 The K lesson (proven statics), stated as a shape

`edge_law_pinned` (`VortexMarginality.lean:146`, PROVEN-KERNEL): a KKT point of objective `f` on the
feasible set `{g ≤ 0}` with a **NONVANISHING objective gradient** `deriv f Kstar ≠ 0` is
BOUNDARY-pinned — `g(Kstar) = 0` AND `∃ μ > 0` strictly. The interior branch (which forces
`deriv f = 0`) is logically excluded by the nonvanishing gradient. The nonvanishing gradient is the
repel cert `V′(K_BKT) = −0.1192·η ≠ 0` (`certs/clr_repulsion/repel_cert.py:44-62`, CERT). The lesson
in one line: **the pin is `μ > 0`, not `f′ = 0`; the search for a one-λ functional whose interior
minimum is 2/π is looking for an object the KKT algebra forbids** (`EDGE_LAW_PINNING §5.1`).

### 1.2 The z keystone-prereg carries the SAME refuted shape — and its two "traps" are the tell

The standing keystone prereg (`KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md §1.2`) poses the local form as:
does the z=4 simplex **strictly MAXIMIZE** native coherence capital over the competitor set? That is an
INTERIOR-optimum question in topology space — the exact shape refuted for K. The prereg then documents,
as obstacles to be engineered around, two "traps" (`§2.2`):

1. **degenerate-identical:** `B_fb = 1 − μ₂(P) ≡ 0` on every bipartite competitor (−1 ∈ spec(P)
   exactly; verified fresh to 2e-15, `§2.1`);
2. **monotone-trivial:** raw `I_φ` (and energy) is monotone-increasing in z in the documented MC
   regime (`I_φ(dia z=4)=0.905 < SC z=6 0.941 < BCC z=8 0.956`, LT-82 §8) — "carrying information only
   about z, none about angular geometry."

**The reframe (this note).** These are not nuisances to be repaired away — they are the *fingerprint of
a boundary optimum*, precisely the pattern the K-inversion predicts. Monotone-triviality means the
coherence observable has **NO interior stationary point at z=4** (`∂C/∂z ≠ 0` there) — which under the
Edge-Law algebra is exactly what forces the pin to be BOUNDARY, `μ_top > 0`, not `∂C/∂z = 0`. And
`B_fb ≡ 0` on the whole admissible set is what an **active EQUALITY constraint** looks like: an
observable that vanishes identically on the feasible manifold is the *indicator function of that
manifold being tight*, not a coherence-capital objective (§4b). The prereg's instinct to *repair* both
traps (signed spectral gap for B_fb, matched budgets to kill the z-monotonicity) is the instinct to
restore an interior contest — i.e. to keep testing the refuted shape. The inversion says: **stop
repairing the monotonicity; measure its sign and its wall.**

---

## 2. The reformulated keystone claim

> **REFORMULATED KEYSTONE (Z1).** The living configuration `z = 4, d = 3` is the **active-constraint
> boundary of the coherence-capital ascent over topologies**, not the interior maximiser of any smooth
> topology functional. Let `T` range over admissible coupling graphs and let the slow flow be
> coherence ascent (CLR on K + edge-birth/death), with coherence capital `C(T) = I_φ · ρ`
> (Conjecture S's objective, `COHERENCE_FIRST_FOUNDATION.md §5`). Then at the crystallised state the
> topology-space gradient does **NOT** vanish (`∇_T C ≠ 0`, the analogue of the repel cert), an
> inequality constraint `g_top(T) ≤ 0` is **active** (`g_top = 0`), and its KKT multiplier is
> **strictly positive** `μ_top > 0`. z=4 is where the ascent PRESSES the matter-persistence wall, not
> where `C` peaks.

The claim is deliberately split into a part that is settled and a part that is the frontier:

- **SETTLED (PROVEN-KERNEL):** the wall's LOCUS admits z=4 and z=4 saturates it — `z ≥ d+1`
  (`bravais_rank_bound`), achievability of `z = d+1` (`bravais_bound_tight`, `diamond_tetrahedron_spans`).
- **FRONTIER (this note specifies, does not close):** (i) that the ascent gradient is nonvanishing at
  z=4 and (ii) its SIGN — which decides whether the active wall is a FLOOR (§4b) or a CEILING (§4a/d),
  and hence WHICH candidate constraint carries `g_top`. z=4 stays **SELECTED/IMPORTED, not DERIVED**
  (CANON_LOCK E4; `OPEN_DERIVATIONS.md:81`).

---

## 3. The theorem-shape it needs — the topology-space analogue of `edge_law_pinned`

The reformulation is not vague: it names the exact kernel statement whose topology-space lift would
close it. The 1-D coupling version already exists twice over:

- statics: `edge_law_pinned` (`VortexMarginality.lean:146`) — nonvanishing-gradient KKT point ⇒
  boundary-pinned, μ > 0;
- dynamics (reduced): `saturated_ascent_tendsto_wall` (`ProjectedAscent.lean:106`) — a monotone,
  wall-bounded, interior-fixed-point-free ascent converges to the wall; and its composition
  `reduced_l2_converges_and_pinned` (`:423`) ties `K(t) → w` to `μ = v(w) > 0`.

The needed lift is the **multi-/high-dimensional COUPLED** version over topology moves:

> **THEOREM-SHAPE (Z-EDGE-LAW, FRONTIER).** Let `T(t)` be a projected coherence ascent over
> topologies — a monotone-in-`C` flow (edge-birth/death + CLR) constrained to the matter-persistence
> feasible set `{g_top ≤ 0}`, with `∇C` nowhere vanishing on the feasible interior below the wall.
> Then `T(t)` converges to a KKT point on the boundary `g_top = 0`, with multiplier `μ_top > 0`.
> Reduced to the scalar order parameter z (coordination), the boundary is `z = z_*` where `g_top`
> first binds.

Two honest facts about this shape, both from the corpus:

1. **The DECOUPLED lift is done; the COUPLED lift is the gap.**
   `product_saturated_ascent_tendsto_wall` (`ProjectedAscent.lean:401`) proves the product/decoupled
   case (each coordinate its own wall, NO cross-coupling), and its node title states plainly that "the
   coupled N-body T-PD flow (drive on Kᵢ depends on the whole vector) is NOT this and stays CARRIED
   FRONTIER." Topology moves are intrinsically COUPLED (an edge birth changes every incident bond's
   drive through the shared `cos_eff` field — G2's whole point, `G2_SECTOR_G §4`), so the topology lift
   inherits exactly the coupled-N-body gap, PLUS the discreteness of edge moves (z is integer-valued —
   the wall is a *lattice* boundary, `⌈·⌉`, not a smooth one).

2. **The wall's collective form must be sector-correct.** `edge_law_pinned` needs a single scalar
   constraint `g`. Which `g_top` (which candidate, §4) carries the topology wall is the same open
   question as G2's "which collective object is the wall" — restated one level up (§4c). The statics
   result is robust to this (it needs only `∇C ≠ 0`, sector-independent, exactly as
   `EDGE_LAW_PINNING §6.4` notes for the coupling case); the *identity* of `g_top` is the frontier.

---

## 4. The four candidate walls — derived, with predicted active-set signature

Each candidate below is derived from its named corpus object, given its predicted **active-set
signature** (at the crystallised state: which constraint is tight; is `μ_top > 0`; what geometry the
tight set has), and tiered. The signature is the discriminating observable (§7).

### 4a. VORTEX MARGINALITY / variance-floor `g_top : base = π/z ≤ 1` (⇒ z > π ⇒ z ≥ ⌈π⌉ = 4)

**Object.** The vortex free energy `F(R) = (πK_eff − 2)ln(R/a)` (`vortex_marginality`,
`VortexMarginality.lean:69`, PROVEN-KERNEL) has NO explicit z — it is a function of `K_eff` only, marginal
at `K_eff = 2/π`. z enters through the RELATION between the bulk coupling the CLR sets and the marginal
core value, via the α-paper variance ratio

> `base = ⟨Δθ²⟩_lattice / ⟨Δθ²⟩_RG = [1/(zK)] / [1/(πK)] = π/z`  (`paper.tex:718-720`, K cancels,
> `[PROVEN]` algebraic `:594`), and `K_bulk = 2z·K_BKT/π = z·K_BKT²` (`paper.tex:712-715`).

`base = π/z` is "the fraction of one RG e-folding captured per lattice step" (`paper.tex:886`). For the
lattice to be a genuine coarse-graining of the continuum — for the Debye–Waller intensity
`n(l) = base^(…)` to be a **coherent fraction ∈ (0,1)** (a decay, not a growth) — one needs
`base < 1`, i.e. **`z > π`**. This is a genuine INEQUALITY (a wall), not a tunable equality.

**Spot-check (this session, `z4_spotcheck.py`, EXPLORATORY-DIAGNOSTIC):**

| z | `base = π/z` | `base < 1`? | `K_bulk = z·K_BKT²` | note |
|---|---|---|---|---|
| 3 | 1.0472 | **NO** | 1.2159 | RG non-contractive; `base^n > 1` (unphysical coherent fraction) |
| **4** | **0.7854** | **YES** | 1.6211 | first integer above the wall `z = ⌈π⌉` |
| 5 | 0.6283 | YES | 2.0264 | admissible but overshoots the floor |
| 6 | 0.5236 | YES | 2.4317 | |

**What it predicts (active-set signature).** The variance wall is a **FLOOR** at `z > π`, binding at the
first integer `⌈π⌉ = 4`. Tight set: the whole ordered bulk (the constraint is on the coarse-graining
map, diffuse). `μ_top > 0` would mean the RG-contraction requirement is what stops the ascent from
going to sparser z. **Direction required:** this is a FLOOR, so it can only be *active* if the ascent
pushes DOWN (toward sparser z, `∂C/∂z < 0`).

**Verdict / tier.** `base < 1 ⇔ z > π` is **DERIVED** (algebraic, from `[PROVEN]` `base = π/z`). BUT this
floor is **NOT the fundamental matter constraint** — a decisive counter: the d=2 honeycomb (graphene,
real persistent Dirac matter) has z=3, `base = π/3 = 1.047 > 1` (spot-check). Matter demonstrably exists
where the variance-contraction FAILS. So `base < 1` is a **QLRO/α-matching consistency of the d=3
diamond sector, not a universal matter-existence wall** (CONSISTENT, §6). It coincides with the real
wall at d=3 by the accident `⌈π⌉ = d+1 = 4`, and DIVERGES from it at other d — the same-value trap
(§6). **Candidate 4a is a consistency, not the selector.**

### 4b. DIRAC / CHIRAL matter-persistence `g_top : (d+1) − z ≤ 0` — and B_fb ≡ 0 IS this constraint

**Object.** Persistent matter requires codimension-2 defects that cannot annihilate pointwise: `d = 2`
gives Dirac POINTS (annihilate by diffusion → matter doesn't persist), `d = 3` gives a nodal LINE
(persists) — `codim_two_kernel`/`codim_two_nodal_line` (`CodimTwo.lean:39,55`, PROVEN-KERNEL). The nodal
structure is protected by the chiral/bipartite grading `{Γ, H} = 0` (`chiral_anticomm`, `Dirac.lean:30`,
PROVEN-KERNEL), which REQUIRES the two-sublattice (bipartite) structure. And a bipartite 2-site cell
whose NN bonds span ℝ^d forces `z ≥ d+1` (`bravais_rank_bound`, `diamond_z_ge_four`,
`BravaisBound.lean:32,42`, PROVEN-KERNEL), saturated by the simplex (`bravais_bound_tight`,
`diamond_tetrahedron_spans`, `:55,77`). For d=3: **z ≥ 4, achieved by the tetrahedron.**

**The blocker IS the constraint (answering the task's question directly).** The keystone prereg's own
degeneracy — `B_fb = 1 − μ₂(P) ≡ 0` on *every* admissible competitor because they are all bipartite
(`−1 ∈ spec(P)` exactly, `KEYSTONE_Z4_PREREG §2.1`) — is not a broken observable. It is the **active
equality constraint made visible**: bipartiteness is the Dirac requirement (`node_chiral_grading`), and
`B_fb ≡ 0` is precisely the statement `−1 ∈ spec(P)`, i.e. the indicator that the whole competitor set
lives ON the chiral-constraint manifold `h_Dirac(T) := μ_min(P) + 1 = 0`. An observable that vanishes
identically on the feasible set is what an ACTIVE constraint looks like — it carries no *objective*
variation because it is a *constraint*, tight everywhere on the admissible set. The prereg treated
`B_fb ≡ 0` as a nuisance to repair (signed spectral gap); the inversion reads it as the constraint
surface. **YES — the B_fb blocker is the Dirac constraint in disguise.**

**What it predicts (active-set signature).** Matter-persistence is the pair
`{ h_Dirac = 0 (bipartite, B_fb ≡ 0, tight everywhere) ∧ g_top = (d+1) − z ≤ 0 (Bravais floor) }`.
The active-set signature at the crystallised state: the Bravais inequality is **tight and saturated** —
`z = d+1 = 4`, the simplex is the MINIMAL spanning bond set (no redundant bond; drop one and the bonds
no longer span ℝ³). Tight set geometry: a **corner/vertex of the feasible polytope** (a saturated
codimension-(d) constraint), NOT a smooth peak. `μ_top > 0` ⟺ removing matter-persistence (permitting
point defects / non-spanning graphs) would let the ascent move z off 4. **Direction required:** this is
a FLOOR, active only if the ascent pushes DOWN (`∂C/∂z < 0`, sparser-favoring).

**Verdict / tier.** The floor + saturation + codim-2 + chiral grading are **PROVEN-KERNEL**. That this
floor is the *active* wall of the ascent (that `∂C/∂z < 0` and `μ_top > 0`) is **FRONTIER** — the
missing dynamical clause. This is the **strongest candidate for the real selector**: unlike 4a it is
dimension-correct (honeycomb d=2 z=3 satisfies `z = d+1` with real matter, where 4a's `base < 1` fails),
and it is the only candidate whose constraint the prereg's degeneracy already *exhibits*.

### 4c. G2 FOURTH FORM — the coherence-field / vortex-density wall; z-selection = fourth-form hunt

**Object.** G2 (`G2_SECTOR_G_2026-07-05.md §3-4`, EXPLORATORY-DIAGNOSTIC) found that NONE of the three
K-wall candidates (per-core-bond, Fiedler, vortex-count) reproduces the α bulk/core split; the real
collective object is a constraint on the **COHERENCE field / vortex density** (the A9′ channel
`d_topology = π·K·Φ(PAS)`, `a9.rs:333`), which holds `cos_eff` in the band `[0.70, 0.87]` and thereby
sets the whole K-profile from `2/π` (core) to `16/π²` (bulk) through ONE Shannon well. Its active set is
"diffuse / bulk-wide" (the over-coherent set), NOT a per-bond K ceiling.

**Is z-selection the same question as the fourth-form hunt?** Partly YES, and that is the useful content.
The fourth form pins the K-PROFILE **given the topology**; z-selection asks which topology makes that
coherence-field constraint self-consistent with *marginal, persistent* matter. They meet at the
codim-2 object: the fourth-form's regulator holds `cos_eff` at marginality by injecting vortices
(`Φ(PAS)`-keyed noise); for those vortices to be persistent codim-2 LINES (not annihilating points)
you need d ≥ 3 ⇒ z ≥ 4 (candidate 4b). And the analytic `cos_eff = (d−1)/d = 2/3` (`paper.tex:1352`) is
a *topology* functional: the coherence the fourth form must hold is itself set by d. So **the collective
coherence-field constraint IS a topology functional**, and its self-consistency (hold `cos_eff` in band
∧ vortices persistent ∧ bulk at the Shannon well) is a candidate `g_top`. But G2's own verdict is that
the fourth form is a constraint on the coherence FIELD, not on K — so in topology space it does not add
an *independent* wall; it re-expresses the matter-persistence wall (4b) in coherence-field language and
supplies the *mechanism* (vortex-density regulation) by which the ascent presses against it.

**What it predicts (active-set signature).** Diffuse/bulk-wide tight set (the over-coherent nodes), a
`cos_eff` held in `[0.70, 0.87]`, and — the topology-space add — a **vortex-line density** consistent
with codim-2 persistence only at z ≥ d+1. `μ_top > 0` ⟺ the vortex-density regulation is what the
ascent is pressing against. **Tier:** the reduction "fourth-form = coherence-field form of the
matter-persistence wall" is **CONSISTENT** (G2's numeric supports the coherence-field object; the
topology-functional self-consistency that would PIN z is not computed — FRONTIER). Its value here is
naming the MECHANISM (vortex-density) that realises 4b's wall dynamically.

### 4d. SCHA z-CONSISTENCY — solve the three conditions simultaneously over z ∈ {3,4,5,6}

**The system (as posed by the task).** For each z, simultaneously impose: (1) the CLR/SCHA bulk fixed
point `K_bulk = (r/2)·cos_eff·R₀(K_bulk)` (`scha_fixed_point_exists`, `ProjectedAscent.lean:252`,
PROVEN-KERNEL existence for `c = (r/2)cos > 2`); (2) marginality `K_core = 2/π`; (3) the variance
relation `K_bulk = z·K_BKT²`. Is z=4 the unique consistent/boundary value, and which constraint makes it
so?

**Spot-check verdict (this session, `z4_spotcheck.py`):** the equalities alone do **NOT** select z.
Fixing `K_bulk` by (3) and solving (1) for the CLR budget `r` gives, for BOTH `cos_eff = 2/3` (analytic)
and `cos_eff = 0.892` (paper-measured), a valid `c = (r/2)cos > 2` (a well exists,
`scha_fixed_point_exists` applies) at **every** z:

| z | `K_bulk = z·K_BKT²` | `R₀(K_bulk)` | `r` (cos_eff=0.892) | `c = (r/2)cos > 2`? |
|---|---|---|---|---|
| 3 | 1.2159 | 0.5177 | 5.266 | 2.35 ✓ |
| **4** | **1.6211** | 0.6247 | **5.819** | 2.60 ✓ |
| 5 | 2.0264 | 0.7021 | 6.472 | 2.89 ✓ |
| 6 | 2.4317 | 0.7574 | 7.199 | 3.21 ✓ |

**`r` absorbs.** Every z admits a consistent `(K_bulk, r)` SCHA fixed point coexisting with a marginal
core — because `r` (the coupling budget) is free and rescales. The paper's `r* ≈ 5.905` lands near z=4
only because it is *tuned* to hit `K_bulk = 16/π²` at z=4 (my 5.82 vs paper 5.905; the gap is the
cos-weighting over surviving bonds, `paper.tex` remark). So **the SCHA/marginality/variance EQUALITIES
are z-degenerate** — matching G2's finding that the Shannon and Fiedler channels are not the bulk-value
selector, and the prereg's finding that the metastable band has no z-selectivity (`§1.1`).

**What DOES pick out z=4 in this system** is the one INEQUALITY hiding among the three equalities:
`base = π/z < 1` (RG contraction, from condition 3 read as a coherent-fraction requirement, §4a),
binding at the integer `⌈π⌉ = 4`. So candidate 4d's honest answer: **z=4 is the boundary value not
because SCHA/marginality/variance SELECT it (they do not — `r` absorbs), but because the variance
relation, read as an inequality on the coherence transfer, becomes ACTIVE exactly at `z = ⌈π⌉ = 4`** —
which is candidate 4a, and coincides with 4b's Dirac floor at d=3 (§6). **Tier: DERIVED (the
z-degeneracy of the equalities is a clean spot-check result); the selecting inequality is 4a's, itself
CONSISTENT-not-fundamental.**

### 4e. Summary — the candidates collapse toward one object, one open direction

| candidate | `g_top` | active-set signature | direction | tier of "it is the selector" |
|---|---|---|---|---|
| 4a variance | `base = π/z ≤ 1` | diffuse bulk; floor at `z=⌈π⌉` | FLOOR | CONSISTENT (d=2 counter: honeycomb) |
| **4b Dirac** | `(d+1) − z ≤ 0` + bipartite | **corner/saturated simplex; B_fb≡0 tight** | **FLOOR** | **FRONTIER (strongest)** |
| 4c G2 4th form | `cos_eff ∈ [0.70,0.87]` via vortex density | diffuse over-coherent set | — (mechanism) | CONSISTENT (re-expresses 4b) |
| 4d SCHA | equalities z-degenerate; inequality = 4a | `r` absorbs | — (not selective) | DERIVED (null: not the selector) |

The four are **not independent walls**; they converge on ONE object — **persistent codim-2 vortex
matter at marginality** — forcing `z ≥ d+1 = 4` via Dirac/Bravais spanning (4b), with 4a/4d the
variance/SCHA *consistencies* of the d=3 sector and 4c the coherence-field *mechanism* that presses the
ascent against it. **The single open discriminator is the DIRECTION (§5).**

---

## 5. The direction question (floor vs ceiling) IS the discriminating physics

A FLOOR (`z ≥ z_*`) can be *active* only if the ascent presses DOWN (`∂C/∂z < 0`, sparser-favoring). A
CEILING (`z ≤ z_*`) only if it presses UP (`∂C/∂z > 0`, denser-favoring). The corpus gives BOTH signs
in different terms of `C = I_φ · ρ` (`KEYSTONE_Z4_PREREG §2.2.2`):

- `I_φ` (raw sync) ↑ in z → wants MORE z;
- repaired `B_fb` (mixing gap) ↑ in z (0.134/0.167/0.191) → wants MORE z;
- `NPD` (structural depth, "sparser graph = deeper NPD", LT-82:241) ↓ in z → wants LESS z.

So `sign(∂C/∂z)` at z=4 is **the balance the prereg says "must be frozen blind"** — and the inversion
makes precise WHY it is decisive: it is not a tie-breaker inside an interior contest, it is the
**selector of which wall is active**:

> **DISCRIMINATOR.** If `∂C/∂z < 0` at z=4 (sustainable/NPD-depth dominated): the active wall is the
> Dirac/Bravais matter FLOOR (4b) — the ascent drives toward sparser graphs and is stopped at
> `z = d+1` where matter would cease to persist. If `∂C/∂z > 0` (raw-sync dominated): the active wall
> must be a CEILING at z=4 — but NO candidate supplies a ceiling at exactly 4 (4a/4b are floors;
> `K_bulk = z·K_BKT²` grows with z without capping it). Hence a measured `∂C/∂z > 0` **FALSIFIES** the
> constrained-ascent-against-a-matter-floor picture (no ceiling ⇒ overshoot to large z, not observed).
> A measured `∂C/∂z ≈ 0` returns to the refuted interior shape.

This is a genuine, both-way falsifier and it is the reformulation's central prediction:
**z=4 is boundary-pinned by the matter floor ⟺ `∂C/∂z < 0` AND `μ_top > 0` at the crystallised state.**

---

## 6. SAME-VALUE-WRONG-OBJECT audit (mandatory guard, STATE.md:174)

Three DISTINCT objects evaluate to 4 at d=3 and must not be blurred:

| object | value at d=3 | value at d=2 | value at d=4 | what it is |
|---|---|---|---|---|
| `⌈π⌉` (variance floor, 4a) | 4 | 4 | 4 | RG-contraction integer (d-independent!) |
| `d+1` (Dirac floor, 4b) | **4** | 3 | 5 | codim-2 bipartite spanning |
| `⌈α-landing⌉` (§below) | 4 | — | — | which z makes 1/α ≈ 137 |

They coincide at d=3 **by accident** (`⌈π⌉ = d+1 = 4` only because π ≈ 3.14 sits between 3 and 4). At
d=2 they DIVERGE: honeycomb has z = d+1 = 3 (real Dirac matter) with `base = π/3 > 1` (variance floor
would forbid it). **This divergence is the discriminating computation between 4a and 4b:** the Dirac
floor is dimension-correct where the variance floor is not, so 4b is the matter selector and 4a is a
d=3-sector consistency. Blurring them ("z=4 because base<1 and because z≥d+1") would be the exact
same-value-wrong-object error the guard forbids — a fourth instance beyond the four logged.

**The α-landing is a THIRD, still-different object — a CONSISTENCY anchor, not a selector.** Spot-check
`1/α ≈ R₀(2/π)^(−z) · base^(−n_eff)`, `n_eff = 1/√e`: z=3 → 34.9, **z=4 → 137.0**, z=5 → 517, z=6 →
1906. "Only z=4 lands near 137" (matching the handoff cross-check `ALPHA_RIGOR_INVESTIGATION_HANDOFF:15`,
"z=5 → 517") is `z`-CONSISTENT-with-the-measured-α, **NOT** z-derived: the α value is an EXTERNAL
empirical anchor, not a dynamical objective the ascent optimises. Reading the α-landing as a *selection*
would be selecting z from the answer — the circular "propagator matching" route the prereg already
retired (`KEYSTONE_Z4_PREREG §1.1`). It belongs in the CONSISTENT column only.

---

## 7. What the existing prereg tests vs what this reformulation ADDS

The keystone prereg (`KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md §4.5`) is engineered to answer an
INTERIOR-optimum question: over a FIXED admissible (all-bipartite, all-matter-legal) competitor set,
does `C(z=4)` STRICTLY EXCEED every competitor by `> 3σ` on both primary (I_φ) and secondary (Ĉ). It
holds the matter-persistence constraint FIXED (every competitor already satisfies it) and ranks the
objective inside the feasible set. **It cannot see whether z=4 is a boundary or an interior point,
because it never varies the constraint and never measures the gradient's sign or the multiplier.**

The reformulation ADDS one observable — the **ACTIVE-SET SIGNATURE** — with three concrete, falsifiable
measurements the prereg does not make:

1. **Sign and nonvanishing of `∂C/∂z` at z=4** (the analogue of the repel cert `V′ ≠ 0`). Measure the
   coherence-capital gradient across the competitor coordinations at the pooled-blind operating point.
   `∂C/∂z ≈ 0` ⇒ interior (refuted shape); `∂C/∂z < 0` ⇒ floor-active (4b); `∂C/∂z > 0` ⇒ no ceiling
   ⇒ FALSIFIED (§5). This *uses* the monotonicity the prereg tries to normalise away — the sign is the
   result, not the nuisance.
2. **Which constraint's `μ_top > 0` — the constraint-relaxation test.** Extend the competitor set
   OFF the constraint surface: admit a non-bipartite (odd-cycle) competitor and a non-spanning
   (locally-planar z=3-in-3D) competitor. If the crystallised z MOVES off 4 when matter-persistence is
   relaxed, the Dirac constraint was ACTIVE (`μ_top > 0`, 4b confirmed); if z stays at 4, the constraint
   was slack (`μ = 0`) and z=4 is interior after all. This is the ONE test that distinguishes
   boundary-pin from interior-max, and the prereg's fixed-admissible-set design structurally cannot run
   it. (Note: `B_fb` on the non-bipartite competitor is `> 0` "for free" — the prereg flags this as a
   systematic bias to *avoid* (`§3`); the reformulation turns it into the *signal*: `B_fb` jumping off 0
   is the constraint going slack.)
3. **Corner vs peak geometry.** At z=4, is the tight bond set the MINIMAL spanning simplex (a saturated
   corner — drop one bond and ℝ³-spanning fails), consistent with the Bravais floor being tight
   (`bravais_bound_tight`)? A saturated-corner signature is boundary-pin; a locally-quadratic peak is
   interior.

For the **global form** (amorphous-graph, `KEYSTONE_Z4_PREREG §6`), the add sharpens the
crystallisation criteria and the smuggling audit: crystallisation should be declared not merely by
`z̄ ∈ [3.8,4.2]` but by the active-set signature at the crystallised graph (Bravais/Dirac tight,
`μ_top > 0`, `∂C/∂z < 0`); and a proposal rule that imposes *matter-persistence* (bipartite + spanning
— the physical constraint) while letting C-ascent run is a LEGITIMATE test of the constrained-ascent
claim, whereas a bare degree-cap-at-4 smuggles the answer (`§6.1` smuggling audit) — the reformulation
draws that line precisely: constrain by *physics* (the wall), never by the *value* (z=4).

---

## 8. Honest tier ledger + gaps

**PROVEN-KERNEL (unchanged, and NOT the selection):** `z ≥ d+1` floor + saturation + codim-2 + chiral +
simplex (`BravaisBound.lean:32,42,55,77`, `CodimTwo.lean:39,55`, `Dirac.lean:30`, `Simplex.lean:28`);
`edge_law_pinned`, `saturated_ascent_tendsto_wall`, `product_saturated_ascent_tendsto_wall`,
`scha_fixed_point_exists` (`VortexMarginality.lean:146`, `ProjectedAscent.lean:106,401,252`).

**IMPORTED:** `K_BKT = 2/π`; `base = π/z`, `K_bulk = z·K_BKT²` (proven-algebraic given marginality,
`paper.tex:594,712-720`); `β = K/D` (LT-18).

**DERIVED (this note):** the interior→boundary reframe of the z keystone (§1-2); the reading of the two
prereg "traps" as boundary-optimum fingerprints (§1.2); `base < 1 ⇔ z > π` (§4a); the z-degeneracy of
the SCHA/marginality/variance equalities — `r` absorbs (§4d spot-check); the direction discriminator
`sign(∂C/∂z)` selects floor-vs-ceiling and hence the candidate (§5); the three same-value-different-
objects (§6); the active-set-signature observable and constraint-relaxation test (§7).

**CONSISTENT (numbers line up, link not derived):** 4a variance-floor and the α-landing z=4 are
consistencies of the d=3 sector, NOT selectors (§4a, §6); 4c's fourth-form = coherence-field form of 4b
(§4c).

**FRONTIER (open — this note specifies, does not close):**
1. **The direction is unmeasured.** `sign(∂C/∂z)` and `∇_T C ≠ 0` at z=4 are the missing facts; §5's
   falsifier is stated, not run. Without the sign, floor-vs-ceiling — hence WHICH candidate is `g_top`
   — is undetermined.
2. **The COUPLED topology lift of `saturated_ascent_tendsto_wall` is the theorem gap** (§3): the decoupled
   product case is done (`ProjectedAscent.lean:401`); the coupled-through-`cos_eff`, integer-valued
   (`⌈·⌉`) topology flow is not — it inherits the coupled-N-body T-PD gap PLUS discreteness.
3. **z=4 stays SELECTED/IMPORTED, not DERIVED.** The reformulation changes the SHAPE of the open question
   (from "find the interior-max objective" — which the K-lesson forbids — to "measure the ascent
   gradient's sign and the active constraint's multiplier"), and identifies 4b (Dirac/Bravais matter
   floor) as the strongest candidate wall. It does not derive z=4. CANON_LOCK E4 stays OPEN.
4. **The wall's sector-correct form** (which single `g_top`) is the topology-space image of G2's open
   frontier (§4c); until it is a single scalar constraint, the `edge_law_pinned` lift has no `g`.

**The one-line honest headline.** *z=4 is very plausibly the active-constraint boundary of the coherence
ascent over topologies — the matter-persistence (Dirac/Bravais codim-2) FLOOR, saturated by the simplex,
with `μ_top > 0` — and the prereg's two "traps" are that boundary's fingerprint; but the DIRECTION
(`sign ∂C/∂z`) that would confirm the floor is active is unmeasured, the coupled topology-ascent theorem
is unproven, and z=4 remains selected, not derived. The argument-FORM is identified; the discriminating
computation (§5, §7) is specified.*

---

*Sources (file:line, load-bearing, verified on disk 2026-07-05):
**Kernel** — `Foundation/Rung0_Substrate/VortexMarginality.lean:69` (`vortex_marginality`), `:146`
(`edge_law_pinned`) · `Foundation/Rung0_Substrate/KKT.lean:72` (`kkt_stationarity_1d`) ·
`Foundation/Rung0_Substrate/ProjectedAscent.lean:106` (`saturated_ascent_tendsto_wall`), `:252`
(`scha_fixed_point_exists`), `:401` (`product_saturated_ascent_tendsto_wall`, DECOUPLED), `:423`
(`reduced_l2_converges_and_pinned`) · `Foundation/Rung0_Substrate/BandEdge.lean:52`
(`band_edge_is_KBKT`) · `Foundation/Rung0_Substrate/Fiedler.lean:26` (`fiedler_sum_zero`) ·
`Foundation/Rung2_Matter_3D/BravaisBound.lean:32,42,55,77` (`bravais_rank_bound`, `diamond_z_ge_four`,
`bravais_bound_tight`, `diamond_tetrahedron_spans`; honest scope `:116-118`) ·
`Foundation/Rung2_Matter_3D/CodimTwo.lean:39,55` (`codim_two_kernel`, `codim_two_nodal_line`) ·
`Foundation/Rung2_Matter_3D/Dirac.lean:30` (`chiral_anticomm`) ·
`Foundation/Rung2_Matter_3D/Simplex.lean:28` (`equiangular_zero_sum_inner`).
**Docs** — `docs/EDGE_LAW_PINNING_2026-07-04.md §2,4,5,6` (the K-inversion; interior-refuted) ·
`docs/KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md §1.1-1.2,2.1-2.2,3,4.5,6` (the interior-optimum prereg;
B_fb≡0; two traps; smuggling audit) · `docs/G2_SECTOR_G_2026-07-05.md §3-4` (the fourth form) ·
`docs/CLR_SCHA_RENORMALIZATION_2026-07-05.md` (CLR=SCHA; von-Mises factor-2) ·
`docs/COHERENCE_FIRST_FOUNDATION.md §5` (Conjecture S; C = I_φ·ρ) · `docs/CANON_LOCK_2026-07-05.md:69`
(E4 OPEN) · `STATE.md:143,174` (open frontiers; same-value-wrong-object guard).
**α paper** — `papers/publication/coherence_lattice_alpha/paper.tex:594` (`base = π/z` PROVEN), `:712-720`
(`K_bulk = 2z·K_BKT/π = z·K_BKT²`; variance ratio), `:751-769` (vortex-marginality theorem, part iii),
`:1352` (`cos_eff = (d−1)/d`), `:1097-1098` (base, σ² proven) ·
`papers/publication/coherence_lattice_alpha/ALPHA_RIGOR_INVESTIGATION_HANDOFF.md:15` (z=5→517).
**Cert** — `certs/clr_repulsion/repel_cert.py:44-62` (V′(2/π)=−0.1192η≠0) · `certs/z4_capital/`
(B_fb blocked run).
**This session** — `z4_spotcheck.py` (EXPLORATORY-DIAGNOSTIC: base=π/z table; SCHA r-absorption over
z∈{3,4,5,6}; α-landing cross-check; all inline numbers reproduced). IMPORTS carried: K_BKT=2/π
(Kosterlitz); base=π/z, K_bulk=z·K_BKT² (α algebra given marginality); β=K/D (LT-18). Discipline: no
tier promoted; z=4 NOT claimed derived; ⌈π⌉ / d+1 / ⌈α-landing⌉ held as three distinct objects (§6).*
