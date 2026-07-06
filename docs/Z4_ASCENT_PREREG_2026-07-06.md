# A1 — THE TOPOLOGY-ASCENT PRE-REGISTRATION: does the frozen coherence-capital ascent, run over graph topologies with the physical legality walls LIVE, HALT at z=4 with a constraint tight and μ>0? (2026-07-06)

**STATUS: PRE-REGISTRATION (theory + numeric spot-checks; NO lake). This is the both-way-frozen
design + hand-worked constraint arithmetic that MUST be banked before the topology-ascent run. Nothing
new is proven kernel-side; z=4 is NOT claimed derived; CANON_LOCK E4 stays OPEN. What is delivered:
(i) the experiment — coherence-capital ascent IN TOPOLOGY SPACE, with the FROZEN capital observable
`Ĉ` (`certs/z4_capital/z4_capital_cert.py`, reused verbatim as the objective) ascended by edge
birth/death, under the candidate physical constraints running LIVE as move-legality rules; (ii) THE
PRE-DERIVATION — each candidate wall's arithmetic worked BY HAND with numeric spot-checks, deriving
each from in-tree physics with NO z=4 reference, honestly reporting at what z each binds; (iii) the
frozen observables; (iv) the frozen both-way tokens (RUNS-AWAY as reportable as the win); (v) the
anti-smuggling audit; (vi) the honest tier ledger.**

**Binary (this session, reproducible, in-tree):**
`foundation/experiments/ep_kuramoto/z4_ascent_spotcheck.py` — every numeric table below is reproduced
by that file; it reproduces the frozen cert's `R₀(K_bulk)` column (`z4_capital_result.json:58,107,156,205`)
to <1e-4 and G2's `cos_eff(r=5.905)` (`G2_SECTOR_G_2026-07-05.md:66`) to 3 decimals. It contains **no
literal 4** — the wall integers emerge from `⌈π⌉` and `d+1` arithmetic on imported constants.

---

## THE ANTI-SMUGGLING RULE (paramount, stated first)

> **The constraints in the dynamics must be PHYSICS — derived from in-tree results (the band, vortex
> marginality, bipartite/Dirac preservation, SCHA self-consistency) — and must NEVER be a term that
> mentions z=4 or "diamond". If z=4 emerges, it must emerge from constraint arithmetic that nowhere
> contains a 4. The referee hunts exactly this.**

Two named smuggles this design forbids outright (extending `KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md §6.1`):
a per-node **degree cap at 4** (begs the question); a coherence ceiling set at **cos_eff ≤ 0.865/0.87**
(that value IS the z=4 bulk `K_bulk = 16/π²` in disguise — `G2_SECTOR_G:66`, circular). The honest
cold-edge bound is the **hard** `cos_eff ≤ 1` (a cosine bound, z-free) or an independently-set escape
edge — never the z=4 bulk value. Every legality rule in §4 is audited against this in §7.

**Tiers (never rounded up):** **PROVEN-KERNEL** (Lean node, blessed-three, no sorry) · **DERIVED**
(composed here on paper from labelled inputs) · **EMPIRICAL** (measured, provenance cited) ·
**IMPORTED** (external constant taken) · **CONSISTENT** (numbers line up, link not derived) ·
**FRONTIER** (open). The **SAME-VALUE-WRONG-OBJECT** guard (`STATE.md:174`) is enforced: `⌈π⌉`, `d+1`,
`⌈α-landing⌉` all equal 4 at d=3 by accident — held as three distinct objects throughout (§3.6).

---

## 0. Imports vs asked, up front

- **IMPORTED, unchanged:** `K_BKT = 2/π = 0.6366198` (Kosterlitz vortex-marginality, the program's one
  import, `EDGE_LAW_PINNING §6.1`); `R₀(2/π) = τ* = 0.30320246` (LT-03 decalibration, engine commit
  1b46c82b); `β = K/D` effective coupling (LT-18); the α-paper algebra `K_bulk = 2z·K_BKT/π = z·K_BKT²`
  and `base = π/z` (PROVEN-algebraic GIVEN marginality, `paper.tex:594,712-720`); the CLR budget `r`
  (`r* ≈ 5.905`, `paper.tex:597`; the cert's operating `r = 6.0`, `z4_capital_cert.py:157,212`).
- **FROZEN OBSERVABLE, reused verbatim:** `Ĉ = I_φ · ρ` — `compute_coherence_capital(Iφ, ρ)`,
  `z4_capital_cert.py:194`, with the pinned `τ_PLM = 0.30320246`, `τ_PAS = 0.5`, `β_npd = 0.1`,
  signed-gap `B_fb*`, `Chat = I_φ·ρ` with NO further `/N` (`z4_capital_cert.py:78-113,183-201`). This
  is the SAME observable that measured monotone-in-z (`Z4_KEYSTONE_VERDICT_2026-07-06.md`). No new
  objective is invented — the ascent climbs exactly `Ĉ`.
- **PROVEN-KERNEL, unchanged, and NOT the selection:** the STRUCTURAL floor `z ≥ d+1` + saturation +
  codim-2 + chiral + simplex (`BravaisBound.lean:32,42,55,77`; `CodimTwo.lean:39,55`; `Dirac.lean:30`;
  `Simplex.lean:28`). These prove z **cannot be < 4** and that 4 is **achievable** — explicitly NOT
  "z = 4 is *selected by the dynamics*" (`BravaisBound.lean:116-118` honest-scope).
- **ASKED (this prereg):** run the coherence-capital ascent over TOPOLOGIES with the candidate walls
  LIVE, and measure the **active-set signature** at halt — where the ascent stops (final z̄), WHICH
  constraint is tight, the **multiplier sign** (does `∇Ĉ` point INTO the forbidden region — the KKT
  `μ > 0` signature), and the trajectory. This is the discriminator the interior-optimum keystone
  (`KEYSTONE_Z4_PREREG §4.5`) structurally cannot run (it never varies a constraint or measures a
  gradient sign, `Z4_CONSTRAINED_ASCENT §7`).

---

## 1. Why this experiment exists — the reframe, in one paragraph

The capital-max form is REFUTED as posed: `Ĉ = I_φ·ρ` is **monotone-INCREASING in z**
(`sign(∂Ĉ/∂z) = +1` at every step; `srs.024 < diamond.089 < sc.167 < bcc.311`; bcc z=8 tops both
panels by ~100σ — `Z4_KEYSTONE_VERDICT_2026-07-06.md`). So z=4 is NOT an interior optimum. The live
hypothesis (`Z4_CONSTRAINED_ASCENT_2026-07-05.md`, banked BEFORE that verdict) inverts the shape: z=4
is the **active-constraint BOUNDARY** of coherence ascent over topologies — the ascent WANTS more
coordination (now measured), a physical constraint WALLS it, z=4 is where it binds — with a strictly
positive topology-space multiplier `μ_top > 0`, the exact analogue of the coupling-space Edge Law
(`edge_law_pinned`, `VortexMarginality.lean:146`; the K-space wall is a **ceiling** at `K = K_BKT` that
holds the loop off the dead over-ordered state `K* = 2.72`, `cos ≈ 0.9995` — `EDGE_LAW_PINNING §5,
lines 82-94`). This experiment tests that inversion directly: not the capital maximum (refuted), but
the active-set signature at the crystallised state.

---

## 2. The experiment — coherence-capital ascent IN TOPOLOGY SPACE

**Objects.** A living graph `T` (nodes carry Kuramoto phase `θ`, edges carry CLR coupling `K`), with
the phase+CLR dynamics ported VERBATIM from the frozen cert (`run_dynamics`, `z4_capital_cert.py:157-181`:
Kuramoto flow + Shannon-CLR `K̇ = η[R₀(K)·cosΔθ − 2K/r]`, noise 0.2, r as the conserved budget). On
top of the cert's fixed-graph dynamics we add the ONE thing `lattice_engine/src/graph.rs` lacks
(`KEYSTONE_Z4_PREREG §6.1`: `SparseGraph` is construction-static, bonds die but never are born):

- **Slow topology move.** At a slow cadence, propose an edge BIRTH or DEATH. The proposal must be
  **embedding-free** (the graph is prior to space): a 2-hop Hebbian-closure proposer (`KEYSTONE_Z4_PREREG §6.1`
  item 1) — propose (i,k) when windowed pairwise PLV through common neighbours exceeds a threshold;
  edge death when a bond's `K → 0` under CLR. `O(N·z²)` candidates, not `O(N²)`.
- **Objective = the FROZEN `Ĉ`.** A proposed move is SCORED by `ΔĈ`, `Ĉ` computed verbatim by the
  cert's `measure()` (`z4_capital_cert.py:183-201`). The ascent ACCEPTS `ΔĈ > 0` moves (greedy /
  Metropolis-at-low-T on `Ĉ`). This is the ascent of the same observable that measured monotone-in-z.
- **The candidate physical constraints run LIVE as move-legality rules (§4).** A proposed edge-add
  that VIOLATES a legality rule is REJECTED (or pays a barrier multiplier). The rules are PHYSICS
  (marginality, Dirac/bipartite, SCHA self-consistency), never "z=4".
- **A strict conserved coupling budget** (`KEYSTONE_Z4_PREREG §6.1` item 2: global ΣK conservation /
  Fiedler budget-neutrality ΣS_ij = 0, spine:97-99). THIS IS LOAD-BEARING: it is what turns the
  SCHA cold edge (§3.4/§4c) from a free-r degeneracy into a genuine ceiling — see §3.

**Why topology moves are COUPLED (the theorem gap this inherits).** An edge birth changes every
incident bond's drive through the shared `cos_eff` field (G2's whole point, `G2_SECTOR_G §4`). So the
topology lift of `saturated_ascent_tendsto_wall` (`ProjectedAscent.lean:106`) is the **coupled**
N-body case; the decoupled/product case is done (`product_saturated_ascent_tendsto_wall`,
`ProjectedAscent.lean:401`) but the coupled-through-`cos_eff`, integer-`⌈·⌉` topology flow is NOT
(`Z4_CONSTRAINED_ASCENT §3`, FRONTIER). This experiment is the numerical stand-in for that unproven
theorem: it MEASURES whether the coupled flow lands on a boundary with μ>0.

---

## 3. THE PRE-DERIVATION (the paper half) — work each wall BY HAND, before any run

**Discipline (stated before the arithmetic).** For each candidate I (a) derive the legality condition
from its named in-tree object, (b) reduce it to a condition on z using ONLY imported constants, (c)
report at what z it binds AND its **direction** (FLOOR = binds only against a DOWNward ascent; CEILING
= binds only against an UPward ascent), and (d) numeric-spot-check it. The direction is decisive
because the ascent's direction is already measured: `∂Ĉ/∂z > 0` (§1) ⇒ the ascent presses UPward ⇒
**only a CEILING can halt it; a FLOOR at z=4 cannot** (`Z4_CONSTRAINED_ASCENT §5`, the pre-committed
discriminator). All numbers below are reproduced by `z4_ascent_spotcheck.py` and cross-checked against
the frozen cert result and G2.

### 3.1 The master table (spot-checked; `z4_ascent_spotcheck.py`)

`base = π/z`; `K_bulk = z·K_BKT²`; `K_cross = K_bulk/2`; `c* = K_bulk/R₀(K_bulk)`;
`cos_eff(r) = 2c*/r` (the CLR/SCHA fixed-point coherence at conserved budget r).

| z | base=π/z | K_bulk=z·K_BKT² | K_cross | R₀(K_bulk) | c*=K_bulk/R₀ | cos_eff(r=6) | cos_eff(r=5.905) |
|---|---|---|---|---|---|---|---|
| 2 | 1.5708 | 0.8106 | 0.4053 | 0.3753 | 2.1599 | 0.7200 | 0.7316 |
| 3 | 1.0472 | 1.2159 | 0.6079 | 0.5177 | 2.3487 | 0.7829 | 0.7955 |
| **4** | **0.7854** | **1.6211** | **0.8106** | **0.6247** | **2.5951** | **0.8650** | **0.8790** |
| 5 | 0.6283 | 2.0264 | 1.0132 | 0.7021 | 2.8864 | 0.9621 | 0.9776 |
| 6 | 0.5236 | 2.4317 | 1.2159 | 0.7574 | 3.2108 | **1.0703** | **1.0875** |
| 7 | 0.4488 | 2.8370 | 1.4185 | 0.7972 | 3.5588 | 1.1863 | 1.2054 |
| 8 | 0.3927 | 3.2423 | 1.6211 | 0.8264 | 3.9233 | 1.3078 | 1.3288 |

Cross-checks (frozen provenance): `R₀(K_bulk)` column reproduces `z4_capital_result.json` (z4=0.6247,
z3=0.5177, z6=0.7574, z8=0.8264) — the ascent objective's own diagnostic column. `cos_eff(r=5.905)`
at z=4 = 0.879 reproduces `G2_SECTOR_G:66` (bulk `16/π²` ↦ cos_eff 0.8790). α-landing (§3.6) z=4 =
137.0 reproduces `ALPHA_RIGOR_INVESTIGATION_HANDOFF:15`.

### 3.2 (4a) VORTEX MARGINALITY / confinement — a FLOOR at z = ⌈π⌉

**Object (PROVEN-KERNEL).** The vortex-pair free energy `F(R) = (πK_eff − 2)·log(R/a)`
(`vortex_marginality`, `VortexMarginality.lean:69`): `K_eff > 2/π` confined, `< 2/π` proliferating,
`= 2/π` marginal — 2/π is the UNIQUE marginal coupling. z enters via the cross-section coupling: a
vortex LINE's transverse cross-section is a 2D point vortex (`paper.tex:751-758`) with bare coupling
`K_cross = K_bulk/2 = z·K_BKT²/2 = 2z/π²`.

**The arithmetic (DERIVED, NO 4 written).** Persistent matter needs the cross-section confining/marginal,
`K_cross ≥ K_BKT`:
> `K_cross ≥ K_BKT  ⟺  2z/π² ≥ 2/π  ⟺  z ≥ π`.  Equivalently `base = π/z ≤ 1` (the RG coherent-fraction
> requirement). Binding integer: `z = ⌈π⌉`.

**Spot-check:** z=3 → K_cross=0.6079 < 0.6366 → **sub-marginal → proliferation** (base=1.047>1,
non-contractive RG); z=4 → K_cross=0.8106 ≥ 0.6366 → confining. `⌈π⌉ = 4` (π=3.14159). So the integer
lands on 4 — **but this is a FLOOR** (`z ≥ π`). It forbids edge-DEATHS that would take z below π; it
NEVER forbids edge-births. **Direction: FLOOR. It cannot halt an upward ascent.** Tier: DERIVED
(algebraic on PROVEN `base=π/z`); honest counter — d=2 honeycomb (real Dirac matter) has z=3,
base=π/3>1, so 4a is a d=3-sector CONSISTENCY, not the universal matter wall (§3.6).

### 3.3 (4b) DIRAC / bipartite / codim-2 — a FLOOR at z = d+1, plus a parity legality

**Object (PROVEN-KERNEL).** Persistent matter needs codim-2 defects that cannot annihilate: d=3 gives
a nodal LINE (persists), protected by the chiral/bipartite grading `{Γ,H}=0` (`codim_two_nodal_line`,
`CodimTwo.lean:55`; `chiral_anticomm`, `Dirac.lean:30`), which REQUIRES two-sublattice (bipartite)
structure. A bipartite 2-site cell whose NN bonds span ℝ^d forces `z ≥ d+1` (`bravais_rank_bound`,
`diamond_z_ge_four`, `BravaisBound.lean:32,42`), saturated by the simplex (`bravais_bound_tight`,
`diamond_tetrahedron_spans`, `:55,77`). For d=3: **z ≥ 4, achieved by the tetrahedron.**

**Which z-growth moves does bipartite-preservation forbid?** (answering the task directly). Edge-births
that create an ODD cycle break `{Γ,H}=0` → **ILLEGAL**. Edge-deaths that drop the NN-bond set below
ℝ³-spanning (z̄ < d+1) → ILLEGAL. **But bipartiteness does NOT cap z from above:** complete-bipartite
`K_{n,n}` is bipartite with z=n arbitrary. So 4b forbids odd-cycle births (a legality on WHICH edges,
not HOW MANY) and floors z at d+1 — it does **not** wall z-growth. **Direction: FLOOR + parity
legality.** Tier: floor + saturation PROVEN-KERNEL; that this floor is the ACTIVE wall of the ascent
(μ_top>0) is FRONTIER. This is the strongest FLOOR candidate (dimension-correct where 4a fails), but a
FLOOR cannot halt an upward ascent.

### 3.4 (4c) SCHA self-consistency — the ONLY candidate that supplies a CEILING; it binds at z=5 (r≈6)

**Object (PROVEN-KERNEL existence).** The dressed CLR/SCHA bulk fixed point `K_bulk = (r/2)·cos_eff·R₀(K_bulk)`
exists for `c = (r/2)cos_eff > 2` (`scha_fixed_point_exists`, `ProjectedAscent.lean:252`). Rearranged,
the coherence the fixed point REQUIRES is `cos_eff = 2·K_bulk/(r·R₀(K_bulk)) = 2c*/r`, `c* = K_bulk/R₀(K_bulk)`.

**The self-consistency CAP (DERIVED; the honest z-free cold edge).** A coherence is physical only if
`cos_eff ≤ 1` (a cosine bound — z-FREE, NOT the smuggled 0.87). At a **conserved** budget r, this caps
z: `cos_eff = 2c*(z)/r ≤ 1  ⟺  c*(z·K_BKT²) ≤ r/2`. Since `c*` is strictly increasing in z, there is a
**MAXIMUM feasible z** — a CEILING.

**Spot-check (the decisive numbers):**
- at the cert's operating budget **r = 6.0** (`z4_capital_cert.py:212`): z=4 → cos_eff=0.865 ✓,
  z=5 → 0.962 ✓, **z=6 → 1.070 ✗ INFEASIBLE**. **z_max = 5.**
- at the α-paper budget **r* = 5.905** (`paper.tex:597`): z=5 → 0.978 ✓, z=6 → 1.088 ✗. **z_max = 5.**
- the "dead over-ordered" runaway endpoint (`cos_eff = 1`, `EDGE_LAW_PINNING:93` K*=2.72 analogue):
  `z_dead = K*(r)/K_BKT²` = 5.21 (r=5.905) / 5.36 (r=6) — i.e. the fixed-budget over-coherence dead
  state sits at **z ≈ 5.2–5.4**, capping the integer ceiling at **z = 5**.

**Direction: CEILING** (binds against an UPward ascent — the right direction to halt `∂Ĉ/∂z > 0`).
**But it binds at z = 5, NOT z = 4, for every physical budget.** To land the ceiling at z=4 you would
need `r/2 ∈ [c*(4), c*(5)) = [2.595, 2.886)`, i.e. **r ∈ [5.19, 5.77)** (spot-checked). The physical
budgets (r=6, r*=5.905) are ABOVE this window. **Landing the ceiling at 4 requires TUNING r into
[5.19,5.77) — and r is exactly the knob the α-paper already tunes to hit `K_bulk=16/π²` at z=4
(`Z_CONSISTENCY §3` "r is tuned … it does not select it"). Tuning r to put the ceiling at 4 is
SMUGGLING (§7).** Tier: existence PROVEN-KERNEL; the cos_eff≤1 cap is DERIVED; the ceiling LOCATION is
budget-dependent (r∈[5.19,5.77)→4, r≈6→5) — this is the crux the run must resolve honestly.

### 3.5 (4d) SCHA EQUALITIES with FREE budget — z-degenerate (the confirmed NULL)

If the budget r is FREE (not conserved), it absorbs: `c* = K_bulk/R₀(K_bulk) > 2` for every z (min
2.000 as K→0, monotone; `Z_CONSISTENCY §2`), so `r = 2c*/cos_eff` merely rescales and a SCHA fixed
point exists at every z. **The equalities carry NO z-selectivity — candidate 4d = NULL.** This is why
the conserved budget (§2) is load-bearing: WITHOUT it, 4c collapses to 4d and there is no ceiling at
all → pure RUNS-AWAY. Tier: DERIVED (clean null).

### 3.6 SAME-VALUE-WRONG-OBJECT audit (mandatory, `STATE.md:174`)

| object | d=2 | d=3 | d=4 | what it is | in this design |
|---|---|---|---|---|---|
| `⌈π⌉` (4a variance floor) | 4 | **4** | 4 | RG-contraction integer (d-independent) | FLOOR (wrong direction) |
| `d+1` (4b Dirac floor) | 3 | **4** | 5 | codim-2 bipartite spanning | FLOOR (wrong direction) |
| `⌈α-landing⌉` | — | **4** | — | which z makes 1/α≈137 | CONSISTENT-only, OFF the selector ledger |

They coincide at d=3 by the accident `⌈π⌉ = d+1 = 4` (π∈(3,4)). At d=2 they DIVERGE (honeycomb z=3,
base>1). The α-landing (z=3→34.9, **z=4→137.0**, z=5→517, z=6→1906; `z4_ascent_spotcheck.py`) is
CONSISTENT-with-measured-α, NOT a selector — α is an EXTERNAL anchor; reading it as a selection is the
retired circular route (`KEYSTONE_Z4_PREREG §1.1`). None of these three is a CEILING; blurring them
into "z=4 because ⌈π⌉ and d+1 and α" is the exact guard violation.

### 3.7 THE PRE-DERIVATION HEADLINE (state the assumptions loudly)

Worked by hand, with no 4 in the arithmetic, the candidate walls are:

> **Two FLOORS land on z=4 (4a `⌈π⌉`, 4b `d+1`) — but a floor binds only against a DOWNward ascent,
> and the ascent's direction is already measured UPward (`∂Ĉ/∂z > 0`). One genuine CEILING exists
> (4c, fixed-budget SCHA `cos_eff ≤ 1`) — the right direction — but at every PHYSICAL budget (r=6,
> r*=5.905) it binds at z = 5, not z = 4. Landing that ceiling at 4 requires tuning r into
> [5.19, 5.77), which smuggles the answer. The free-budget SCHA (4d) is z-degenerate (no wall).**
>
> **Therefore the hand-arithmetic does NOT put a wall at z=4 in the direction the measured ascent
> needs. The pre-registered arithmetic FAVORITE is HALTS-ELSEWHERE at z≈5 (conserved budget) or
> RUNS-AWAY (free budget) — NOT halt-at-4.** A clean HALTS-AT-Z4-TIGHT would be a result the crystal
> arithmetic did NOT predict, and would demand the §7 smuggling audit (budget-tuning or a smuggled
> cos_max=0.87).

Does one land on 4 analytically? **The two FLOORS do (`⌈π⌉=d+1=4`) — and this IS the honest structural
headline: z ≥ 4 is proven and saturated.** But NO CEILING lands on 4 without a tuned budget. So the
experiment tests whether the DYNAMICS finds a halt-at-4 mechanism the static arithmetic missed —
plausibly (the honest opening for a win): (a) a NOISE-limited cold edge `cos_max < 1` (noise=0.2 gives
an effective `cos_max` below 1; IF it lands the ceiling at 4 that is a dynamical fact, not arithmetic —
but it is fragile and must be checked for hidden tuning of the noise, §7); (b) the COUPLED `cos_eff`
feedback (adding an edge lowers incident bonds' coherence — G2 §4) self-limiting the ascent below the
naive cap; (c) under the conserved budget, `∂Ĉ/∂z` itself changing SIGN (the static panel froze
K=K_BKT per bond, so its `ρ` grew trivially with bond count; a diluting budget can reverse it, making
an INTERIOR turnover — which would return to the refuted interior shape, not the boundary one).

---

## 4. The move-legality rules (derived from physics; NO z=4 anywhere)

Each rule is a predicate on a proposed edge move, derived in §3, with its smuggling audit in §7.

- **(4a) MARGINALITY legality.** A move is legal iff the post-move cross-section stays confining:
  `K_cross = z̄·K_BKT²/2 ≥ K_BKT` (`vortex_marginality`, `VortexMarginality.lean:69`). Forbids
  edge-DEATHS below `z̄ = π`; never forbids births. FLOOR. Contains `K_BKT`, `π` — no 4.
- **(4b) DIRAC/BIPARTITE legality.** A move is legal iff it preserves the bipartite two-sublattice
  grading (no odd cycle; `chiral_anticomm`, `Dirac.lean:30`) AND the NN-bond set spans ℝ³
  (`bravais_rank_bound`, `BravaisBound.lean:32`). Forbids odd-cycle births and sub-spanning deaths.
  FLOOR + parity. Contains `d+1` (d=3 substrate dim, imported) — no literal 4.
- **(4c) SCHA legality (the ceiling).** A move is legal iff the dressed fixed point exists
  (`c=(r/2)cos_eff>2`, `scha_fixed_point_exists`, `ProjectedAscent.lean:252`) AND the required
  coherence is physical: `cos_eff = 2·c*(z̄·K_BKT²)/r ≤ 1`, with **r the conserved budget set by an
  INDEPENDENT principle, never tuned to land at 4**. Forbids over-coherent births. CEILING. Contains
  `r, K_BKT, R₀` — no 4; binds at `z_max(r)` (=5 for r≈6).
- **(reject vs barrier).** Default: an illegal move is REJECTED. Variant (for μ measurement): an
  illegal move pays a barrier multiplier `exp(−μ·g_top)` so `∇Ĉ` pressing into the forbidden region
  registers as a positive Lagrange multiplier — the KKT `μ_top > 0` observable (§5).

The objective is the FROZEN `Ĉ` (§0). The legality rules NEVER enter the objective — they only gate
moves. This is the constrained-ascent structure: ascend `Ĉ`, projected to `{g_top ≤ 0}`.

---

## 5. THE OBSERVABLES (frozen)

Committed before the run; the verdict reads these literally.

1. **Where the ascent HALTS — the final `z̄` distribution** (mean, variance, per-seed histogram). Report
   the whole distribution, not a point.
2. **WHICH constraint is ACTIVE at halt** — for each rule (4a/4b/4c), the slack `g_top` at the halted
   graph; a rule is "tight" iff `|g_top| < tol` (tol frozen: `|K_cross−K_BKT| < 0.02·K_BKT` for 4a;
   bipartite-fraction=1 ∧ spanning for 4b; `1 − cos_eff < 0.02` for 4c). Exactly which is tight is the
   discriminator.
3. **The MULTIPLIER SIGN** — does `∇Ĉ` at the halt point out of the feasible set (into the forbidden
   region), i.e. is the KKT `μ_top > 0`? Measured as: the `ΔĈ` of the best REJECTED (illegal) move at
   halt. `μ_top > 0` ⟺ the best move at halt is one the legality rule forbade (the ascent is pressing
   the wall). `μ_top ≈ 0` ⟺ no forbidden move improves `Ĉ` (interior rest, refuted shape).
4. **The trajectory** — `z̄(t)`, `Ĉ(t)`, `cos_eff(t)`, `bipartite-fraction(t)`, and which rule (if any)
   started rejecting moves and when (the wall-contact time).
5. **Native structure readouts** (`KEYSTONE_Z4_PREREG §6.1` item 3): z-histogram concentration;
   spectral dimension `d_s` (walk-return); girth/hexagon-fraction. Reported, not gating.

Robustness (for the DEGENERATE token): repeat across ≥8 seeds × ≥3 initial graphs (sparse random,
dense random, ring) × the conserved-budget r AND a free-budget arm. Halt-z must be init/path-independent
to count as a selection.

---

## 6. THE FROZEN BOTH-WAY TOKENS (committed BEFORE the run)

> **HALTS-AT-Z4-CONSTRAINT-TIGHT** — z̄ → 4 (within [3.8, 4.2], variance below a locked bound) with a
> NAMED constraint tight (obs 2) AND `μ_top > 0` (obs 3) AND init/path-independent (§5 robustness).
> ⇒ **the constrained-ascent form is CONFIRMED: dynamical selection exists and is constraint-pinning.**
> MANDATORY §7 smuggling audit before this token is honoured — because the pre-derivation (§3.7) says
> the arithmetic does NOT predict a ceiling at 4; a halt-at-4 must name the z-free mechanism (noise
> cold edge / coupled feedback / budget) and prove it contains no 4 and no tuned-to-4 budget.

> **RUNS-AWAY** — no constraint binds; z̄ grows to the graph cap (or, under conserved budget, to the
> SCHA cold edge with the tight constraint at z ≫ 4). ⇒ **NO dynamical selection in this dynamics — the
> honest null, structural-floor-only.** z=4 remains the PROVEN structural floor (`z ≥ d+1`) but is NOT
> dynamically selected. **This token is the pre-derivation FAVORITE (§3.7) and is AS REPORTABLE AS THE
> WIN** — CANON_LOCK E4 would stand OPEN with the constrained-ascent form recorded as unconfirmed-in-
> this-dynamics, exactly as the capital-max form was recorded REFUTED, verbatim (§8).

> **HALTS-ELSEWHERE** — a constraint binds at z ≠ 4 (the pre-derivation predicts z≈5, the conserved-
> budget SCHA cold edge). ⇒ **the constraint SET is right (a real ceiling exists) but z=4 is NOT where
> it binds — the form is right, the value is wrong; OR the constraint identity is wrong.** Report WHICH
> constraint (4c expected) and WHERE (z≈5 expected). This is a partial: dynamical selection EXISTS but
> does not select 4; z=4 survives only as the structural floor.

> **DEGENERATE** — halt-z depends on init/path/seed (§5 robustness fails). ⇒ **not a selection.** No
> token honoured; the dynamics does not pin z.

**Pre-committed reading (both-way, `KEYSTONE_Z4_PREREG §4.5` style).** RUNS-AWAY and HALTS-ELSEWHERE
are NOT failures to bury — they are the honest outcomes the pre-derivation makes MOST likely, and they
sharpen exactly which z=4 statement survives (the structural floor, proven; never the dynamical
selection). HALTS-AT-Z4 is the least-expected outcome and therefore the most scrutinised — it is
honoured only through the §7 audit. This asymmetry is pre-registered so a halt-at-4 cannot be
rationalised post-hoc and a runaway cannot be quietly dropped.

---

## 7. ANTI-SMUGGLING AUDIT (run BEFORE any token is honoured)

The design risk is that z=4 enters covertly. Checklist, each item pre-committed:

1. **No literal 4 as a WALL THRESHOLD, no "diamond", in any legality rule or the objective.** `Ĉ` is
   the frozen cert observable (no z reference). Rules 4a/4b/4c contain only `K_BKT, π, d+1(d=3), r, R₀,
   cos_eff≤1` — the 4b Dirac floor is coded `z ≥ d+1` with `d=3` the substrate dimension, never a
   literal 4. The only literal 4s permitted anywhere are SCANNED z-VALUES in report/analysis loops (we
   scan z to find where a wall binds — that is not a smuggle). Audit: grep the run code for `diamond`,
   `0.87`, `0.865`, `16/π²`, degree-cap-at-4, and for any literal `4` used as a THRESHOLD (not a scanned
   value). VERIFIED in `z4_ascent_spotcheck.py`: the smuggle terms are absent; the literal 4s that
   appear are all scanned z-values (`for z in [...]`), the 4b threshold is `D_SUBSTRATE+1`.
2. **The cold edge is z-free.** cos_max = 1 (hard cosine bound) or an independently-derived escape edge
   (`noise_band_cert.py` Boltzmann/Kramers D_low, `BAND_INTERSECTION:96-108`) — NEVER cos_max = 0.865/
   0.87 (= the z=4 bulk `16/π²`, `G2_SECTOR_G:66`). Using the z=4 bulk value as the ceiling is the
   headline smuggle; forbidden.
3. **The budget r is set by an INDEPENDENT principle, not tuned to 4.** The pre-derivation (§3.4) shows
   ceiling-at-4 requires r ∈ [5.19, 5.77). If a halt-at-4 occurs, report r and prove it was set BEFORE
   the run by a z-free rule (e.g. r=6 round number, or the Fiedler budget-neutrality total), NOT chosen
   to land at 4. The α-paper r*=5.905 is itself tuned to `K_bulk=16/π²`-at-z=4 (`Z_CONSISTENCY §3`), so
   r*=5.905 is a TAINTED budget for this test — use it only as a labelled contrast, never as the
   headline. (Reassuringly, r*=5.905 lands the ceiling at 5, not 4 — so even the tainted budget does
   not deliver 4.)
4. **The proposer is embedding-free and does not penalise triangles** (that smuggles bipartiteness,
   `KEYSTONE_Z4_PREREG §6.1`). The 2-hop Hebbian closure is PLV-native. Bipartite legality (4b) is a
   DECLARED physical rule (Dirac), audited as such — it is legitimate to impose matter-persistence as a
   physical wall; it is NOT legitimate to smuggle it through a triangle penalty in the proposer.
5. **If HALTS-AT-Z4 fires, the active constraint must be NAMED and z-free.** A halt-at-4 with 4c (SCHA
   ceiling) tight is only honoured if the ceiling location came from a z-free cos_max and an untuned r.
   A halt-at-4 with only 4a/4b (floors) tight is INCOHERENT (floors cannot halt an upward ascent) →
   re-audit for a hidden ceiling or a sign-flip in `∂Ĉ/∂z` (which would be the interior shape, not the
   boundary claim).

---

## 8. DISCIPLINE

- **RUNS-AWAY is as reportable as the win (§6).** The verdict records whichever token fires VERBATIM,
  not relabelled — the standard the capital-max verdict already met (`Z4_KEYSTONE_VERDICT_2026-07-06.md`:
  "FROZEN VERDICT: FAIL. Recorded verbatim, not relabeled"). Given §3.7, RUNS-AWAY / HALTS-ELSEWHERE is
  the expected outcome; it must not be buried.
- **Verdict rig gated on the orchestrator commit.** The run executes the frozen `Ĉ` (`z4_capital_cert.py`
  at its gate commit) as the objective and the §4 legality rules at a NAMED orchestrator commit; the
  verdict code implements §6 literally and is diffed against this prereg before the first verdict is
  read (`KEYSTONE_Z4_PREREG §5.2` adversarial-blind protocol). No token is read before the rig is gated.
- **No git commits** in this session. This prereg + the spot-check binary are written to the tree
  (`docs/Z4_ASCENT_PREREG_2026-07-06.md`, `experiments/ep_kuramoto/z4_ascent_spotcheck.py`) but NOT
  committed; committing is the orchestrator's gate.
- **Tiers, file:line, honest gaps** throughout; no tier promoted; z=4 NOT claimed derived.

---

## 9. HONEST TIER LEDGER + gaps

**PROVEN-KERNEL (used, not produced):** vortex marginality + `2/π` uniqueness (`VortexMarginality.lean:69`);
`edge_law_pinned` boundary-pin μ>0 (`:146`); `scha_fixed_point_exists` c>2 (`ProjectedAscent.lean:252`);
`saturated_ascent_tendsto_wall` (`:106`) + decoupled `product_saturated_ascent_tendsto_wall` (`:401`);
band-edge = BKT line `β_edge=2/π`, `D_high=πK/2` (`BandEdge.lean:52,67`); the `z≥d+1` floor + saturation
+ codim-2 + chiral + simplex (`BravaisBound.lean:32,42,55,77`, `CodimTwo.lean:39,55`, `Dirac.lean:30`,
`Simplex.lean:28`).

**IMPORTED:** `K_BKT=2/π`; `R₀(2/π)=0.30320246`; `base=π/z`, `K_bulk=z·K_BKT²` (α algebra given
marginality, `paper.tex:594,712-720`); `β=K/D` (LT-18); the CLR budget r (5.905 / 6.0).

**DERIVED (this prereg):** the topology-ascent design (§2); the direction test as wall-selector (§3);
`K_cross ≥ K_BKT ⟺ z ≥ π` floor (§3.2); bipartite-preservation forbids odd-cycle births but does NOT
cap z (§3.3); the fixed-budget SCHA `cos_eff≤1` CEILING and its z_max(r) — **binds at 5 for r≈6, at 4
only for r∈[5.19,5.77)** (§3.4); the free-budget z-degeneracy (§3.5); the three both-way tokens and the
smuggling audit (§6, §7); the pre-derivation headline (§3.7).

**CONSISTENT (numbers line up, link not derived):** 4a variance floor and the α-landing z=4 are d=3-sector
consistencies, NOT selectors (§3.2, §3.6).

**FRONTIER (open — this prereg specifies, does not close):**
1. **The DIRECTION at the conserved-budget operating point is unmeasured.** `sign(∂Ĉ/∂z)` under a
   diluting budget (not the static panel) is the fact that decides floor-vs-ceiling-vs-interior; §3.7's
   three dynamical possibilities are stated, not run.
2. **The COUPLED topology-ascent theorem is unproven** (`ProjectedAscent.lean:401` decoupled done;
   coupled-through-`cos_eff` + integer-`⌈·⌉` open, `Z4_CONSTRAINED_ASCENT §3`). This run is its
   numerical stand-in.
3. **No CEILING lands on z=4 without a tuned budget (the honest gap).** The arithmetic FAVORS
   halt-at-5 / runaway; a win requires the dynamics to supply a z-free ceiling at 4 (noise cold edge /
   coupled feedback) that the static arithmetic cannot see. Whether it does is the open empirical
   question this prereg exists to pose — with the RUNS-AWAY null pre-committed as the likely, reportable
   outcome.
4. **z=4 stays SELECTED/IMPORTED, not DERIVED.** CANON_LOCK E4 (`CANON_LOCK_2026-07-05.md:69`) stays
   OPEN regardless of token; only HALTS-AT-Z4 (through §7) would upgrade the constrained-ascent form
   from "named live hypothesis" to "confirmed dynamical selection", and even then z=4 = boundary-pinned
   value, not first-principles-derived.

**One-line honest headline.** *Worked by hand with no 4 in the arithmetic, the coherence-ascent walls
are two FLOORS at z=4 (⌈π⌉, d+1 — the proven structural floor, wrong direction for the measured upward
ascent) and one genuine CEILING (fixed-budget SCHA cos_eff≤1) that binds at z=5 for every physical
budget and would need a tuned r∈[5.19,5.77) to land at 4. So the pre-registered arithmetic FAVOURITE is
RUNS-AWAY (free budget) or HALTS-AT-≈5 (conserved budget), NOT halt-at-4; a clean HALTS-AT-Z4-TIGHT
would be a dynamical result the static arithmetic did not predict, honoured only through the smuggling
audit. The experiment tests whether the coupled, budget-conserved, noisy DYNAMICS finds a z-free ceiling
at 4 that the crystal arithmetic missed — and pre-commits the honest null as fully as the win.*

---

## ⚠ AMENDMENT (2026-07-06, PRE-GATE, REFEREE-MANDATED) — the four rig blockers, fixed before the gate opens

**STATUS OF THIS AMENDMENT.** This prereg (and its rig `certs/z4_capital/z4_ascent_rig.py`) is *committed*
(`4ab2904`) but **the verdict gate has NOT opened** — no verdict run has fired. A referee audit of the
staged rig found it **biased toward BINDS: the honest RUNS-AWAY null was mechanically unreachable** (the
rig emitted a spurious BINDS at z≈6–7 on every smoke seed). The four fixes below are **pre-gate** — they
repair the *machinery* so the pre-registered both-way tokens (§6) are genuinely both-way; they change
**no** frozen observable, **no** objective, **no** wall arithmetic, and pre-commit **nothing** about which
token the verdict will emit. They are mandated by the referee and banked here **before** the run.

### §7.5 — THE INCOHERENCE GUARD (new anti-smuggling clause; blocker 1)

Extends §7 item 5 into an enforced adjudication rule. **A `BINDS` token requires a DIRECTION-RELEVANT
wall pressing**, where the ascent's *measured* direction `sign(∂Ĉ/∂z)` at halt selects which wall can halt
it:

> **BINDS ⟺ ( direction UP ∧ a CEILING tight ) ∨ ( direction DOWN ∧ a FLOOR tight ), with `μ_top>0`.**

A **FLOOR** (4a `⌈π⌉`, or 4b's `d+1` / bipartite-parity clause) **alone can NEVER emit BINDS** — a floor
binds only *against a downward ascent*. Under the measured UP ascent (`∂Ĉ/∂z>0`, the FAIL result) a tight
floor is **RUNS-AWAY, not BINDS**. Symmetrically, a ceiling tight under a DOWN ascent cannot BINDS. This is
the §3.7 pre-derivation ("a floor cannot halt an upward ascent") promoted from prose to a hard branch in the
adjudicator (`ascent()` token logic). A run in which a physics wall is tight at halt but **none is
direction-relevant** is flagged (`incoherence_guard_fired`) and read as RUNS-AWAY/AMBIGUOUS — never BINDS.

### §7.6 — THE μ_top KKT PROXY IS DIRECTION-FILTERED (blocker 2)

The KKT multiplier proxy `μ_top` (§5 obs 3) previously took the best positive `ΔĈ` among **all** rejected
moves. But a rejected **same-color (bipartite-parity) edge-add** carries positive `ΔĈ` *always* (more
coordination ⇒ more capital), and connectivity/`null` rejections likewise — so `μ_top>0` was *manufactured*
by structural rejections, latching every run away from RUNS-AWAY. **Fix:** `μ_top` now counts **only
rejections by the direction-relevant wall type** — CEILING-reason rejections when ascending, FLOOR-reason
rejections when descending. Parity, connectivity, and `null` (4d) rejections, and wrong-direction
floor/ceiling rejections, are **excluded**. Consequently **RUNS-AWAY fires when z̄ grows to the move-locality
cap with no direction-relevant wall pressing** — exactly the honest null the referee found unreachable.

### §7.7 — RECONCILED PREDICTION ⇄ TOKEN LOGIC; LOCALITY-SENSITIVITY ARM (blocker 3)

With §7.5+§7.6 the rig's token logic now **matches** this prereg's §3.7/§6 pre-commit: the **floors-only
DEFAULT config** (4a + 4b + struct, 4c DISABLED) **actually emits RUNS-AWAY** on the smoke seeds (the
referee's spurious-BINDS-at-z≈6–7 case is now clean — smoke ARM b), and the 4c-enabled positive control
**BINDS at z≈5** on the genuine ceiling (smoke ARM c), validating the BINDS channel fires *when it should*.

**Locality-sensitivity arm (added to the verdict grid).** The referee noted the halt-z is **move-set-locality
dependent** (tunable through §4 via `r_local` / box). A halt-z is a physical selection only if it survives
locality variation. **Amendment:** the verdict grid gains an `r_local ∈ {3, 5, 8}` arm (2–3 values); **a
z=4 halt must be LOCALITY-STABLE across `r_local` to count** as a selection (per the §7 smuggling
discipline — a locality-tuned halt is a smuggle). A locality-unstable halt maps to **AMBIGUOUS/DEGENERATE**
(§6). This is documented in the rig's `_launch_block()` (`--r-local 3,5,8`).

### §7.8 — THE LIVE-TWIST BUDGET-CONSERVING ARM IS FIRST-CLASS (blocker 4)

§9-FRONTIER-1 and §3.7(c) named the honest gap: **`sign(∂Ĉ/∂z)` under the *conserved diluting budget* is
unmeasured** — the static panel froze K=K_BKT per bond so ρ grew trivially with bond count. The rig now
implements a **budget-conserving mode** (`FrozenObjective(conserve_budget=True)`): the total coupling budget
`ΣK` is held fixed at the seed (`budget = K_BKT · E_seed`, z-free — no literal 4), so **per-bond
`K = budget/E` DILUTES as z grows**. The ascent **measures and logs `∂Ĉ/∂z` per step** (slope of `ΔĈ` vs
`Δz` over the proposed degree moves). **If the direction flips DOWNWARD**, the z=4 FLOORS (`⌈π⌉`, `d+1`)
become the **live walls**, and the adjudicator's **(direction DOWN ∧ floor tight ∧ `μ_floor>0`) branch is
the honest halt-at-4 channel** — the boundary form, now reachable rather than mechanically excluded. The
verdict grid runs **both** `--budget-mode static,conserve`; smoke ARM d confirms the mode runs and the
direction is logged every step. (This does *not* pre-commit a DOWN flip; whether it occurs is the open
empirical question, exactly as §9-FRONTIER-3 states.)

### Amendment discipline

No frozen observable, objective, or wall arithmetic changed; the anti-smuggling grep-assert (no literal 4 /
no "diamond" in any constraint body) still passes; z=4 is **not** claimed derived; CANON_LOCK E4 stays OPEN.
These are **machinery repairs that make the null reachable**, banked pre-gate. The four both-way tokens (§6)
and the §7 audit are otherwise untouched. No git commits in this session — committing the amendment + the
repaired rig is the orchestrator's gate.

---

*Sources (file:line, load-bearing, verified on disk 2026-07-06):
**Frozen observable / cert** — `foundation/certs/z4_capital/z4_capital_cert.py:78-113` (frozen params +
signed-gap B_fb*), `:157-181` (run_dynamics: Kuramoto+Shannon-CLR, r budget), `:183-201` (measure(),
Ĉ=I_φ·ρ, K_bulk diagnostic col), `:194` (compute_coherence_capital) · `z4_capital_result.json:58,107,156,205`
(R₀(K_bulk) column reproduced by the spot-check) · `competitor_coordinates.json` (locked coords).
**Verdict / hypothesis / arithmetic** — `docs/Z4_KEYSTONE_VERDICT_2026-07-06.md` (capital-max REFUTED;
monotone-in-z; srs<dia<sc<bcc) · `docs/Z4_CONSTRAINED_ASCENT_2026-07-05.md §2,§4a-e,§5,§7,§8` (the
inversion; four candidate walls; direction discriminator; active-set observable) · `docs/Z_CONSISTENCY_2026-07-06.md
§2-4,§6` (C2+C3+C4→z≥π collapse; r-absorption; z=3 infeasible / z=5-6 slack; d=2 divergence).
**Kernel** — `Foundation/Rung0_Substrate/VortexMarginality.lean:69` (`vortex_marginality`), `:146`
(`edge_law_pinned`) · `Foundation/Rung0_Substrate/ProjectedAscent.lean:106` (`saturated_ascent_tendsto_wall`),
`:252` (`scha_fixed_point_exists`), `:401` (`product_saturated_ascent_tendsto_wall`, DECOUPLED) ·
`Foundation/Rung0_Substrate/BandEdge.lean:52,67` (`band_edge_is_KBKT`, `band_edge_D_high`) ·
`Foundation/Rung0_Substrate/KKT.lean:72` (`kkt_stationarity_1d`) ·
`Foundation/Rung2_Matter_3D/BravaisBound.lean:32,42,55,77` (`bravais_rank_bound`, `diamond_z_ge_four`,
`bravais_bound_tight`, `diamond_tetrahedron_spans`; honest scope `:116-118`) ·
`Foundation/Rung2_Matter_3D/CodimTwo.lean:39,55` (`codim_two_kernel`, `codim_two_nodal_line`) ·
`Foundation/Rung2_Matter_3D/Dirac.lean:30` (`chiral_anticomm`) · `Foundation/Rung2_Matter_3D/Simplex.lean:28`
(`equiangular_zero_sum_inner`).
**Docs** — `docs/EDGE_LAW_PINNING_2026-07-04.md §5, lines 82-94` (K-space wall is a CEILING K≤K_BKT off
the dead over-ordered state K*=2.72) · `docs/G2_SECTOR_G_2026-07-05.md §0,66` (cos_eff↦K well; bulk
16/π²↦0.865/0.879 — the smuggle to avoid) · `docs/BAND_INTERSECTION_2026-07-04.md:96-108` (legality band
edges; z-free Boltzmann cold edge) · `docs/KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md §4.5,§6.1-6.4` (the
interior-optimum prereg; edge-birth machinery lacking; conserved-budget requirement; smuggling audit;
crystallisation criteria) · `docs/CANON_LOCK_2026-07-05.md:69` (E4 OPEN) · `STATE.md:143,174` (open
frontiers; same-value-wrong-object guard).
**α paper** — `papers/publication/coherence_lattice_alpha/paper.tex:594` (`base=π/z` PROVEN), `:712-720`
(`K_bulk=z·K_BKT²`), `:751-759` (vortex cross-section), `:597` (r*≈5.905) ·
`ALPHA_RIGOR_INVESTIGATION_HANDOFF.md:15` (z=5→517).
**This session** — `foundation/experiments/ep_kuramoto/z4_ascent_spotcheck.py` (EXPLORATORY-DIAGNOSTIC:
the master table; the 4a floor z≥π; the 4c cos_eff≤1 ceiling z_max(r); the r∈[5.19,5.77) window;
z_dead; the α-landing — reproduces the cert R₀(K_bulk) column and G2 cos_eff(r=5.905); NO literal 4).
IMPORTS carried: K_BKT=2/π (Kosterlitz); base=π/z, K_bulk=z·K_BKT² (α algebra given marginality); r
budget. Discipline: no tier promoted; z=4 NOT claimed derived; ⌈π⌉ / d+1 / ⌈α-landing⌉ held as three
distinct objects; the frozen keystone protocol untouched; no git commits.*
