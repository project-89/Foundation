# THE NUMERIC SQUEEZE PRE-TEST — pre-registration (FROZEN) (2026-07-08)

**STATUS: PRE-REGISTRATION for the falsifiable numeric pre-test of the H3 SQUEEZE
(`docs/H3_SQUEEZE_2026-07-08.md §8`). This doc FREEZES the rig, the grid, the observables, the
adjudicator, and the both-way verdict tokens BEFORE any verdict run. The rig
(`experiments/ep_kuramoto/squeeze_pretest.py`) REFUSES `--run` until this file is git-committed clean
(the helicity_v3 / edge_memory_v2 git-gate mechanism, copied verbatim). NUMERIC tier — a finite lattice
can NEVER establish "up to the boundary"; this is a falsifiable CONSISTENCY check of the squeeze picture
on OUR object, NOT a proof of [A-SHARP]/[B-SHARP]. It does NOT relabel canon; `2/π` stays IMPORTED.**

---

## 0. THE PREDICTION UNDER TEST (from H3_SQUEEZE §8)

The squeeze picture (`docs/H3_SQUEEZE_2026-07-08.md`) reduces H3 ("the transition = the single-vortex
`F=0` point") to two sharp-up-to-the-boundary extensions [A-SHARP] (QLRO for every `K_R>2/π`) and
[B-SHARP] (exponential decay for every `K_R<2/π`). On a finite lattice this makes ONE sharp, falsifiable
prediction:

> **The decay-CHARACTER flip (power-law ↔ exponential two-point decay) must COINCIDE with the
> `K_R = 2/π` crossing (the `F=0` point).**

i.e. the coupling `β_x` at which the two-point function `g(r) = ⟨cos(θ_r − θ_0)⟩` flips from
power-law (QLRO, `F>0` side) to exponential (screened, `F<0` side) must equal the coupling `β_c` at
which the MEASURED renormalized stiffness `K_R(β) = β·Υ̃(β)` crosses `2/π`. **No `2/π` is fed into the
character test** — `K_R(β)` is MEASURED by helicity; `β_c` is the OBSERVED crossing; `β_x` is the
OBSERVED character flip. The squeeze predicts `β_x = β_c`.

The kernel side of this test is the two-sided pin `nk_squeeze` (`Foundation/Rung0_Substrate/
NelsonKosterlitz.lean`), which proves `[A-SHARP] ∧ [B-SHARP] ⟹ K_c^R = 2/π` riding both legs of
`vortex_marginality`. This numeric pre-test asks whether the two legs actually meet at `F=0` on the
CLR-class 2D-XY cross-section our program uses.

---

## 1. THE RIG (reuses the frozen helicity_v3 / edge_memory machinery — NO new physics)

- **Lattice + Langevin** (FROZEN, imported): `lattice_neighbors`, `x_bonds`, `grad_H_bonds` from
  `edge_memory_v2.py`; `D=1`, `dt=0.01` (`D_FIXED`, `DT`). 4-NN periodic `L×L` torus, relaxational
  gradient flow `dθ = −∇H dt + √(2D dt)·ξ` (NO ω — the same object helicity_v3 pinned).
- **Equilibration** (FROZEN, imported): ordered-start annealed init `anneal_from_order` from
  `helicity_v3.py` (θ=0 deep order → ramp `K` down `K_DEEP=4.0 → β` over `N_ANNEAL=15000` steps → the
  equilibrium dilute vortex gas by gentle creation, never hot-start annihilation), then a burn of
  `N_BURN=30000` steps. This is the EQUILIBRIUM ensemble (screening is a fluctuation/ensemble effect,
  D2, `DRESSED_MS §4`) — NOT the frozen imprint.
- **Helicity leg** (FROZEN, imported): the K-reduced `Υ̃ = e1 − β·Var(I_x)/N` estimator
  (`estimator_from_moments`, identical to `edge_memory_v2.py:583-587`); `K_R(β) := β·Υ̃(β)` is the
  reduced stiffness whose Nelson–Kosterlitz value is `2/π` — this pins `K_R(β)` and hence `β_c`, exactly
  as helicity_v3 (`HELICITY_V3_PREREG_2026-07-05`).
- **Character leg** (the new observable): the SPATIAL two-point function `g(r) = ⟨cos(θ_{x} − θ_{x+r})⟩`
  averaged over both lattice axes, all origins, and all sampled equilibrium configs, for `r = 1 … L//2`.
- **The discriminator** (FROZEN, reuses `edge_memory_test.py` primitives): power-law `g ~ r^{−η}` vs
  exponential `g ~ e^{−r/ξ}` model comparison via the SAME frozen fit machinery — `_ols_loglog`
  (log-log), `_ols_loglin` (semilog), `_aic` (Gaussian AIC), `_bow` (systematic-curvature anti-mirage
  guard). Spatial-adapted thresholds (§3) because a finite lattice cannot span the temporal fitter's
  2-decade scale-free floor.

Both legs are measured in the SAME sampling loop over the SAME equilibrium configs, so `β_x` and `β_c`
are read off the identical ensemble.

---

## 2. THE FROZEN GRID

- **Sizes (FSS ladder, §8):** `L ∈ {16, 24, 32, 48}` — to separate finite-size rounding of the
  character crossover from a true displacement.
- **Seeds:** `{101, 102, 103}` (3, the helicity floor).
- **β ladder straddling `β_c` (§8):** `{0.90, 1.00, 1.05, 1.09, 1.11, 1.13, 1.15, 1.20, 1.30}` — spans
  `K_R<2/π` (below, exponential-predicted) through `K_R>2/π` (above, power-predicted), dense in the
  transition window `1.05–1.20` where `β_c ≈ 1.1` (helicity_v3 `β_c^WM ≈ 1.109`). The `2/π` crossing is
  OBSERVED from measured `K_R(β)`, never fed in.
- **Sampling:** `N_SAMPLES=2000` equilibrium configs, stride `SAMPLE_EVERY=10`, after `N_ANNEAL=15000`
  anneal + `N_BURN=30000` burn.

---

## 3. THE DISCRIMINATOR — spatial-adapted thresholds (FROZEN)

Fit window = the **decreasing envelope** `r ∈ [R_LO=1, …]`: positive (`g(r) > G_FLOOR=1e-3`) AND still
falling (stop at the plateau onset, first `r` with `g` rising `> DECR_SLACK=5%` above the previous). The
torus makes `g(r)` plateau (QLRO: `g(L/2) ~ (L/2)^{−η}`; disordered: `g → m² ~ r_mean²`); fitting INTO
the plateau flattens BOTH shapes → AMBIGUOUS, so the window is restricted to the falling prefix — the
QLRO curve is monotone to `L/2` (full window, clean power), the disordered curve decays before its
plateau onset (clean exp). This is the honest, unbiased way to give both pure models a fair fit with the
imported LINEAR OLS primitives. Per (L, β, seed):

The character is the **FSS box-saturation** signature (H3_SQUEEZE §8: "the `ξ ~ L` saturation flags
QLRO"), NOT a per-cell power-vs-exp AIC token. **WHY:** near `β_c` the disordered correlation length `ξ`
diverges (BKT essential singularity `ξ ~ exp(b/√(β_c−β))`), so a large-`ξ` disordered curve with
`ξ ≳ box` is indistinguishable from a power law on a small box — a per-cell AIC token misreads it as
POWER. The FSS-honest question is whether the fitted `ξ` is **box-limited** (`ξ ≳ SAT_FRAC·L/2` ⇒
QLRO/power, `ξ→∞` as `L→∞`) or **confined** (`ξ < SAT_FRAC·L/2` ⇒ exponential, a finite `ξ_∞`):

- `ξ = −1/b_e` from the semilog fit; `ξ_ratio = ξ / (L//2)`.
- **POWER (QLRO)** iff `ξ_ratio ≥ SAT_FRAC=0.5` AND power-fit `r² ≥ R2_FLOOR_SP=0.90` AND `η ∈ (0.01, 2.5)`.
- **EXPONENTIAL** iff `ξ_ratio < SAT_FRAC` AND exp-fit `r² ≥ R2_FLOOR_SP`.
- **AMBIGUOUS** otherwise (poor fit either way, or `< MIN_POINTS_SP=6` points).
- `dAIC = AIC_exp − AIC_pow`, the residual-curvature `bow` ratio, and the runs-`z` are RECORDED as
  diagnostics from the imported `edge_memory_test` discriminator, but the box-saturation `ξ_ratio` is the
  character (the imported linear OLS fits cannot fit an additive-constant plateau, and on a short spatial
  range the AIC alone over-calls POWER near `β_c`).

**These thresholds are LOOSER than the temporal fitter (no 2-decade scale-free floor) BECAUSE the test
is box-saturation, not a scale-free certification** — the honest cost of the short spatial range
(`L//2 ≤ 24`). This is a NUMERIC-tier limitation, stated not hidden.

---

## 4. THE ADJUDICATOR (FROZEN)

- **`β_c` (the `F=0` crossing):** per `L`, the seed-averaged universal line `g_univ(β) = β·Υ̃(β)`
  crossing `2/π` (`_interp_cross`, imported); aggregate `β_c = median_L`. Cells failing the helicity
  stationarity gate (`ups_stationary AND non_negative`, the helicity_v3 censor) are dropped.
- **`β_x` (the character crossover):** per `L`, as β increases the seed-majority character flips
  EXPONENTIAL → POWER; `β_x(L)` = the midpoint between the highest majority-EXPONENTIAL β and the lowest
  majority-POWER β (single clean flip; a size with no clean flip is dropped). The box-saturation flip
  DRIFTS with `L` (small boxes over-call QLRO because `ξ ≳ box`), converging as `L→∞`; the aggregate
  `β_x` is taken at the **LARGEST resolved `L`** (the FSS-honest box), and the per-`L` drift is reported.
- **Usable-size floor:** `MIN_USABLE_L=3` sizes must yield a `β_c` crossing AND ≥ 2 sizes a `β_x` flip
  (2 sizes needed to measure the FSS drift).

**FROZEN both-way verdict tokens** (never rounded up; a NULL is a result):

| token | condition |
|---|---|
| **CROSSOVER-COINCIDES** | `|β_x − β_c| < BX_TOL=0.06` AND the crossover is FSS-CONVERGED (`β_x` drift over sizes `< DRIFT_TOL=0.06`) ⇒ the squeeze picture HOLDS on our object; [V-TRANSFER] strengthened (the two legs DO meet at `F=0`). |
| **CROSSOVER-DISPLACED** | `|β_x − β_c| ≥ BX_TOL` AND FSS-CONVERGED (drift `< DRIFT_TOL`) ⇒ the squeeze picture FAILS on our lattice — power-law persisting into `F<0` or exponential intruding into `F>0`; a MAJOR honest negative that re-opens item-4's Link B, not just [V-JUMP]. |
| **UNRESOLVED** | `β_c` on `< MIN_USABLE_L` sizes OR `β_x` on `< 2` sizes OR the crossover has NOT FSS-converged (`β_x` drift `≥ DRIFT_TOL` — the BKT `ξ`-divergence leaves the near-`β_c` disordered side unresolvable on `L≤48`; a larger-`L` run is needed) — an honest null, NOT a pass, and NOT a finite-size-artifact DISPLACED. |

`BX_TOL=DRIFT_TOL=0.06` matches helicity_v3's `BETA_C_TOL` (the β-grid resolution near the transition).
The DRIFT guard is the disciplined handling of the ξ-divergence: a crossover still drifting across sizes
CANNOT be called coincident or displaced — only "not yet converged".

---

## 5. TIER + DISCIPLINE

- **NUMERIC pre-test** — a falsifiable consistency check of the squeeze on the CLR-class 2D-XY
  cross-section; a finite lattice can NEVER establish [A-SHARP]/[B-SHARP] "up to the boundary" (those
  stay RIGOROUS-OPEN, `H3_SQUEEZE §7`). CROSSOVER-COINCIDES does NOT prove the jump; CROSSOVER-DISPLACED
  IS a genuine refutation of the squeeze picture on our object.
- **No `2/π` fed into the character test** — `K_R(β)`, `β_c`, `β_x` are all MEASURED/OBSERVED.
- **Both-way frozen** BEFORE the run; the rig gates on THIS doc being git-committed clean.
- `2/π` stays IMPORTED; "H3 closed" / "jump proven" remain FORBIDDEN; no canon tier changes.

*In-tree anchors:* `experiments/ep_kuramoto/helicity_v3.py` (K_R(β), β_c, equilibration),
`edge_memory_v2.py` (lattice + Langevin + helicity estimator), `edge_memory_test.py` (the frozen
exp-vs-power discriminator primitives), `docs/H3_SQUEEZE_2026-07-08.md §8` (the pre-test spec),
`Foundation/Rung0_Substrate/NelsonKosterlitz.lean` (`nk_squeeze`, the kernel side).
