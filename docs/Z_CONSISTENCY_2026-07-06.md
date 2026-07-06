# Z_CONSISTENCY — the coupled SCHA/marginality/variance/K_bulk system over z ∈ {3,4,5,6} (2026-07-06)

**STATUS: EXPLORATORY-DIAGNOSTIC. Does NOT touch the frozen keystone protocol
(`KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md`); it feeds that run's *interpretation*, it is not the run.
NOTHING NEW PROVEN. z=4 is NOT claimed derived; CANON_LOCK E4 stays OPEN. This resolves the one
discriminating arithmetic the reformulation's §4d posed — solve the four constraints simultaneously
over z — and reports which candidate wall (4a/4b/4c/4d, `Z4_CONSTRAINED_ASCENT_2026-07-05.md §4`) the
arithmetic selects, with the active-set signature per constraint.**

Binary: `foundation/experiments/ep_kuramoto/z_consistency_check.py`
(`--smoke` reproduces the doc tables + canon R₀; the run writes `z_consistency_check_results.json`).
Every number below is reproduced by that file and cross-checks the `Z4_CONSTRAINED_ASCENT §4a/§4d`
inline tables to ≤ 6e-3.

**Tiers (never rounded up):** **IMPORTED** (external constant taken) · **PROVEN-KERNEL** (Lean/α-paper
`[PROVEN]`) · **DERIVED** (composed here from labelled inputs) · **CONSISTENT** (numbers line up, link
not derived) · **FRONTIER** (open). This file computes **DERIVED** arithmetic on IMPORTED / PROVEN-KERNEL
inputs.

---

## 0. The frozen question (fixed BEFORE computing, verbatim from the task)

> Solve the coupled system {(C1) per-bond SCHA fixed point `K = (r/2)·cos_eff·R₀(K)`; (C2)
> vortex-marginality on the z-lattice cross-section; (C3) variance-ratio `base = π/z`; (C4)
> `K_bulk = 2z·K_BKT/π`} **simultaneously** over z ∈ {3,4,5,6}. **Is z=4 the unique value where the
> dressed bulk fixed point is CONSISTENT with the marginality boundary + the Dirac/bipartite constraint
> — and WHICH constraint binds** (the active-set signature the reformulation predicts)? Report the
> per-z consistency table + which candidate wall (4a/4b/4c/4d) the arithmetic selects, or NONE honestly.

**Pre-committed both-way logic.** If the four *equalities* pin a unique z → the SCHA/marginality/variance
system *selects* z (would upgrade candidate 4d from NULL). If they are z-*degenerate* (a free knob
absorbs) → 4d is the NULL the reformulation predicts, and the only selector left is an *inequality* —
report which one binds and at which z. The d=2 honeycomb cross-check (⌈π⌉=4 vs d+1=3 *diverge*)
discriminates 4a (variance floor, dimension-independent) from 4b (Dirac floor, dimension-dependent).

---

## 1. The imports (pinned with provenance)

| symbol | value | tier | source |
|---|---|---|---|
| `K_BKT = 2/π` | 0.6366198 | IMPORTED | Kosterlitz vortex-marginality; `EDGE_LAW_PINNING §6.1` |
| `R₀(K) = I₁(K)/I₀(K)` | — | PROVEN-KERNEL | von Mises order parameter, `paper.tex:779` |
| `R₀(2/π)` | 0.30320246 | PROVEN-KERNEL | LT-03; engine commit 1b46c82b; erratum 2026-05-29 |
| `cos_eff = (d−1)/d` | 2/3 (d=3) | PROVEN | `paper.tex:1352` |
| `cos_eff` (measured) | 0.892 | IMPORTED | paper cos-weighting over surviving bonds; `Z4_CONSTRAINED_ASCENT §4d` |
| `r* ` | 5.905 | IMPORTED | CLR self-consistency, `paper.tex:597` item 12 |
| `base = π/z = K_BKT/K_cross = 2·K_BKT/K_bulk` | — | PROVEN | `paper.tex:594,714-720` |
| `K_bulk = 2z·K_BKT/π = z·K_BKT²` | — | PROVEN | `paper.tex:712-715` |
| Dirac/Bravais floor `z ≥ d+1` | — | PROVEN-KERNEL | `BravaisBound.lean:32,42`; `Dirac.lean:30` |
| SCHA existence `c = (r/2)cos_eff > 2` | — | PROVEN-KERNEL | `ProjectedAscent.lean:252` `scha_fixed_point_exists` |

---

## 2. The structural collapse (DERIVED — the load-bearing step)

The four constraints are **not four independent equations**. Using the α-paper identity
`base = π/z = K_BKT/K_cross = 2·K_BKT/K_bulk` (`paper.tex:714`, PROVEN):

- **(C4)** ⟹ `K_bulk = z·K_BKT²`, and bipartite halving (the fixed factor-2 in the identity) ⟹
  `K_cross = K_bulk/2 = z·K_BKT²/2 = 2z/π²`.
- **(C2) reduced.** A vortex line's transverse cross-section is a 2D point-vortex (`paper.tex:751-758`).
  It supports a *stable, marginal* isolated vortex iff the bare cross coupling is **super-marginal**
  `K_cross ≥ K_BKT` — then `(πK_eff−2) > 0` (confining/binding, `paper.tex:758-761`) and a
  **contractive** RG (`base < 1`) flows it *down* to the marginal `2/π`. If `K_cross < K_BKT` the bare
  cross is sub-marginal `(πK_eff−2) < 0` → vortex–antivortex **proliferation** → matter does **not**
  persist (`paper.tex:762-763`).
- **(C3).** `base = π/z < 1` (coherent RG fraction) is the *same* inequality:

  > `K_cross ≥ K_BKT  ⟺  2z/π² ≥ 2/π  ⟺  z ≥ π  ⟺  base = π/z ≤ 1`   (verified identically in code).

**So C2 + C3 + C4 collapse to the single wall `z ≥ π` — candidate 4a.** The floor binds at the first
integer above π: `z = ⌈π⌉ = 4`.

**(C1) is separate — and z-degenerate.** At the SCHA fixed point `(r/2)cos_eff = K_bulk/R₀(K_bulk) =: c*`,
so cos_eff **cancels** and the existence number `c*` is a function of `K_bulk` alone; `r = 2c*/cos_eff`
merely rescales to realize it. Since `R₀(K) < K/2` strictly (`R₀ = K/2 − K³/16 + …`), `c* = K/R₀(K)`
is **strictly > 2 for all K > 0**, strictly increasing, with limit exactly 2 as K→0⁺ (verified on a
400-point grid: min = 2.000000, all > 2, monotone). **A SCHA fixed point exists at every z** — the
equality carries **no z-selectivity**. This is candidate **4d = NULL** (r absorbs), matching the doc's
§4d spot-check and G2's "Shannon/Fiedler channels are not the bulk-value selector".

---

## 3. Per-z consistency table (d=3)

`c* = K_bulk/R₀(K_bulk)` is the SCHA existence number (>2 ⟹ fixed point exists). `K_cross = K_bulk/2`.
Marginality-consistency ⟺ `K_cross ≥ K_BKT = 0.6366` ⟺ `z ≥ π` ⟺ `base ≤ 1`.

| z | base=π/z | K_bulk=z·K_BKT² | K_cross | c*=K_b/R₀ | SCHA exists? | **4a** var/cross | **4b** Dirac (d+1=4) | **4d** SCHA | feasible? | active boundary? |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 1.0472 | 1.2159 | 0.6079 | 2.349 | ✓ | **INFEASIBLE** (base>1; K_cross<K_BKT → proliferation) | **INFEASIBLE** (z<d+1) | SLACK | **NO** | no |
| **4** | **0.7854** | **1.6211** | **0.8106** | **2.595** | ✓ | **TIGHT** (z=⌈π⌉) | **TIGHT** (z=d+1, saturated simplex) | SLACK | **YES** | **YES** |
| 5 | 0.6283 | 2.0264 | 1.0132 | 2.886 | ✓ | SLACK (overshoots) | SLACK (z>d+1) | SLACK | YES | no |
| 6 | 0.5236 | 2.4317 | 1.2159 | 3.211 | ✓ | SLACK | SLACK | SLACK | YES | no |

`r` to realize the C1 fixed point (both cos_eff): at z=4, `r = 5.819` (cos=0.892) / `7.785` (cos=2/3);
the paper's `r* = 5.905` corresponds to `cos_eff = 0.879` at z=4 (verified) — i.e. `r` is *tuned* to
land `K_bulk = 16/π²` at z=4, it does not *select* it.

**Reading.** z=4 is **not** the unique *feasible* value — `z ∈ {4,5,6,…}` are all feasible. z=4 **is**
the unique **active-constraint boundary**: the first integer above π where the 4a floor is TIGHT and,
at d=3, coincident with the 4b Dirac floor SATURATED at z=d+1. z=3 is genuinely **INFEASIBLE** (both
floors violated: sub-marginal cross-section → proliferation → matter not persistent, *and* base>1 →
non-contractive RG). This is exactly the reformulation's picture: z=4 is a **boundary, not an interior
optimum** (`Z4_CONSTRAINED_ASCENT §2,§4e`).

---

## 4. The d=2 divergence — which floor is *fundamental* (the discriminator)

⌈π⌉ = d+1 = 4 **only at d=3** (because π ∈ (3,4)) — the SAME-VALUE-WRONG-OBJECT accident (§6 of the
reformulation, guard `STATE.md:174`). The two floors DIVERGE off d=3:

| d | 4a floor ⌈π⌉ (dimension-**independent**) | 4b floor d+1 (dimension-**dependent**) | coincide? |
|---|---|---|---|
| 2 | 4 | 3 | **NO** |
| 3 | 4 | 4 | yes (accident) |
| 4 | 4 | 5 | **NO** |

**The falsifier (CONSISTENT).** The **honeycomb / graphene** (d=2, z=3) is real, persistent Dirac
matter, yet `base = π/3 = 1.047 > 1` — the variance floor 4a would **forbid** it, while the Dirac floor
`z = d+1 = 3` is satisfied. **Real matter exists where 4a fails ⟹ 4a is a d=3-sector CONSISTENCY, not
the universal matter wall; 4b (Dirac/Bravais `z ≥ d+1`) is the dimension-correct fundamental wall.**
The arithmetic in §3 cannot see this at d=3 (4a and 4b coincide at 4); the d=2 divergence is what
identifies 4b as fundamental — matching `Z4_CONSTRAINED_ASCENT §4b/§6`.

---

## 5. α-landing (CONSISTENT column ONLY — kept OFF the selector ledger)

`1/α ≈ R₀(2/π)^(−z) · base^(−n_eff)`, `n_eff = 1/√e`: z=3 → 34.9, **z=4 → 137.0**, z=5 → 517.3,
z=6 → 1905.6. Only z=4 lands near the empirical 137 (matching `ALPHA_RIGOR_INVESTIGATION_HANDOFF:15`,
"z=5 → 517"). This is **CONSISTENT-with-measured-α, NOT z-derived** — α is an external empirical anchor,
not an objective the ascent optimizes; reading it as a *selection* is the retired circular
propagator-matching route (`KEYSTONE_Z4_PREREG §1.1`). Reported to keep it in the CONSISTENT column.

---

## 6. Verdict — which wall the arithmetic selects (active-set signature)

**TOKEN: `EQUALITIES-DEGENERATE / INEQUALITY-4a-BINDS / DIRECTION-FRONTIER`.**

- **z=4 unique?** Not as the unique *feasible* value (z≥4 all feasible). **YES** as the unique
  *active-constraint boundary* — the tight integer where the floor binds.
- **Do the equalities select z?** **NO.** C1/SCHA is z-degenerate (`c* > 2 ∀z`, r absorbs) → candidate
  **4d = NULL**.
- **Which constraint binds?** The collapsed inequality **C2 ≡ C3 (with C4)** = candidate **4a**
  (variance / cross-section-marginality floor `base ≤ 1 ⟺ z ≥ π`), **TIGHT at z = ⌈π⌉ = 4**.
- **But 4a is a CONSISTENCY, not the fundamental selector.** At d=3 it is indistinguishable from the
  fundamental **4b** (Dirac/Bravais `z ≥ d+1`, TIGHT/saturated at z=4) by the ⌈π⌉=d+1=4 accident; the
  d=2 honeycomb divergence (§4) identifies **4b** as fundamental and 4a as its d=3 image.
- **Candidate 4c (G2 fourth form)** contributes **no independent wall** in the arithmetic — it is the
  *mechanism* (vortex-density regulation) by which the ascent presses the 4b floor (`§4c`).

**The wall the arithmetic selects: 4a (binding inequality), imaging the fundamental 4b (Dirac floor).
The SCHA equalities (4d) are the confirmed NULL. z=3 INFEASIBLE, z=5/6 feasible-but-slack, z=4 the
unique tight boundary.**

**What the arithmetic CANNOT decide (FRONTIER, unchanged).** Feasibility and *which floor is TIGHT* are
settled here; the **DIRECTION** `sign(∂C/∂z)` at z=4 — hence whether the floor is **ACTIVE**
(`μ_top > 0`, the ascent presses it) versus a slack boundary the ascent never reaches — is **not
decidable from arithmetic**. That is precisely the discriminating measurement the reformulation's §5/§7
reserves for the keystone run (the active-set-signature observable), and it stays FRONTIER
(`Z4_CONSTRAINED_ASCENT §8`).

---

## 7. Honest tier ledger + relation to the freeze gate

**PROVEN-KERNEL (used, not produced):** `z ≥ d+1` Dirac/Bravais floor + saturation; `scha_fixed_point_exists`
(c>2); `R₀(2/π)`; `base = π/z`, `K_bulk = z·K_BKT²`.

**DERIVED (this file):** the C2+C3+C4 → `z ≥ π` collapse (§2); the r-absorption / z-degeneracy of C1
(§2, `c* > 2 ∀z`); the per-z active-set table (§3); the reading of z=3 as INFEASIBLE (proliferation)
and z=4 as the unique tight boundary; the d=2 divergence as the 4a-vs-4b discriminator (§4).

**CONSISTENT (numbers line up, link not derived):** 4a variance floor and the α-landing z=4 are d=3-sector
consistencies, not selectors (§4, §5).

**FRONTIER (open — unchanged):** the DIRECTION `sign(∂C/∂z)` / `μ_top > 0` (the arithmetic gives
feasibility + tightness, never activity); the coupled topology-ascent theorem lift
(`ProjectedAscent.lean:401` decoupled done, coupled-through-cos_eff + integer-⌈·⌉ open); **z=4 stays
SELECTED/IMPORTED, not DERIVED** — CANON_LOCK E4 OPEN.

**Relation to `Z4_FREEZE_GATE_REVIEW_2026-07-05` (FREEZE-READY-WITH-AMENDMENTS).** This diagnostic does
**not** modify the frozen protocol and does not discharge either blocker (pin `τ_PLM = 0.30320246`;
lock the z=3/5/6/hyperhoneycomb competitor coordinates from cited crystallographic sources) — those
remain REQUIRED-BEFORE-FREEZE and are the orchestrator's gate. It *does* supply the freeze-gate's
"nice-to-have" quantitative hooks as arithmetic (the `K_bulk = z·K_BKT²` column and the CLR-SCHA
z-dependence), and it sharpens the run's *interpretation*: the keystone should read z=4 as the
**active-constraint boundary** (measure `sign(∂C/∂z)` and `μ_top`), not as an interior maximiser — and
a diamond-first `I_φ` result must be read through the active-set signature, not as a peak.

---

## 8. One-line honest headline

*The four constraints collapse: the SCHA equality (C1) is z-degenerate (`c* = K_bulk/R₀(K_bulk) > 2` for
every z, `r` absorbs — candidate 4d NULL), and the cross-section-marginality + variance + K_bulk
constraints (C2+C3+C4) are ONE inequality `base = π/z ≤ 1 ⟺ z ≥ π` (candidate 4a), binding at
`z = ⌈π⌉ = 4`. z=4 is the unique **active-constraint boundary** (not the unique feasible value): z=3
INFEASIBLE (proliferation + non-contractive RG), z=5/6 feasible-but-slack. The arithmetic selects wall
**4a**, but 4a is the d=3-sector consistency of the fundamental **4b (Dirac `z ≥ d+1`)** — coincident at
d=3 by the ⌈π⌉=d+1=4 accident, separated by the d=2 honeycomb (real matter at base>1). The DIRECTION
that would make the floor ACTIVE (`μ_top > 0`) is not arithmetic — it stays FRONTIER for the keystone
run. z=4 NOT derived; CANON_LOCK E4 OPEN.*

---

*Sources (file:line, verified on disk 2026-07-06):
**α paper** — `papers/publication/coherence_lattice_alpha/paper.tex:594` (`base=π/z` `[PROVEN]`),
`:712-720` (`K_bulk = 2z·K_BKT/π = z·K_BKT²`, variance ratio, bipartite halving), `:751-769`
(vortex-marginality theorem, cross-section point-vortex, three regimes), `:779` (`R₀`, CLR fixed point),
`:1352` (`cos_eff=(d−1)/d`) · `ALPHA_RIGOR_INVESTIGATION_HANDOFF.md:15` (z=5→517).
**Kernel** — `Foundation/Rung0_Substrate/VortexMarginality.lean:69` (`vortex_marginality`) ·
`Foundation/Rung0_Substrate/ProjectedAscent.lean:252` (`scha_fixed_point_exists`), `:401`
(`product_saturated_ascent_tendsto_wall`, decoupled) · `Foundation/Rung2_Matter_3D/BravaisBound.lean:32,42`
(`bravais_rank_bound`, `diamond_z_ge_four`) · `Foundation/Rung2_Matter_3D/Dirac.lean:30` (`chiral_anticomm`).
**Docs** — `docs/Z4_CONSTRAINED_ASCENT_2026-07-05.md §4a,§4b,§4c,§4d,§4e,§5,§6,§8` (the four candidate
walls; the r-absorption spot-check; the active-set observable; the same-value-wrong-object guard) ·
`docs/Z4_FREEZE_GATE_REVIEW_2026-07-05.md` (FREEZE-READY-WITH-AMENDMENTS; the two blockers; the K_bulk
hook) · `docs/KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md §1.1,§4.5` (the interior-optimum prereg; z=4
hand-fed) · `docs/EDGE_LAW_PINNING_2026-07-04.md §6.1` (K_BKT=2/π import) ·
`docs/G2_SECTOR_G_2026-07-05.md §3-4` (fourth form = coherence-field wall) · `STATE.md:174`
(same-value-wrong-object guard) · `CANON_LOCK_2026-07-05.md:69` (E4 OPEN).
**Cert** — `certs/lt03_decalibration/` (R₀(2/π)=0.30320246).
**This session** — `experiments/ep_kuramoto/z_consistency_check.py` (EXPLORATORY-DIAGNOSTIC;
`--smoke` reproduces the §4a/§4d tables + canon R₀ + α-landing; verdict token
`EQUALITIES-DEGENERATE / INEQUALITY-4a-BINDS / DIRECTION-FRONTIER`). IMPORTS carried: K_BKT=2/π
(Kosterlitz); base=π/z, K_bulk=z·K_BKT² (α algebra given marginality); cos_eff=(d−1)/d (simplex).
Discipline: no tier promoted; z=4 NOT claimed derived; ⌈π⌉ / d+1 / ⌈α-landing⌉ held as three distinct
objects; the frozen keystone protocol untouched.*
