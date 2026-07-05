# HELICITY V3 PRE-REGISTRATION (2026-07-05) — certify or kill the universal jump AT the reference lattice's own edge

**Read this before the rig.** This is the pre-registration for the SINGLE remaining measurement of the
edge-memory arc's Column B (`CANON_LOCK_2026-07-05.md` row D5): the Nelson–Kosterlitz universal jump
`K_R(T_c⁻)=2/π` located by helicity finite-size scaling on the 2D-XY reference lattice. v2 left this
**SUGGESTED, not certified** (`EDGE_MEMORY_V2_VERDICT_2026-07-05.md` Column B): the per-L universal-line
crossings `β*(L)` marched onto the lattice's own `β_c≈1.12`, but the frozen pair-crossing adjudicator
returned **JUMP-ELSEWHERE** off an under-equilibrated helicity leg. v3 hardens equilibration, frees the
(now-settled) memory budget entirely into helicity, and replaces the fragile analysis with a robust one.
Both-way falsifier tokens are frozen BELOW, before the run. The rig (`experiments/ep_kuramoto/helicity_v3.py`)
**REFUSES `--run` until this file is git-committed clean** (the v2 gate mechanism, copied verbatim).

**This rig IMPORTS the frozen v2 primitives** (`edge_memory_v2.py`: `lattice_neighbors`, `x_bonds`,
`grad_H_bonds`, `bond_energy`, `run_helicity_cell`, `_interp_cross`, the K-reduced Υ̃ estimator formula,
and the constants `K_BKT=2/π`, `D_FIXED=1`, `DT=0.01`, `BETA_BKT_LATTICE_REF=1.12`). **It does not fork
them.** The estimator arithmetic in v3 (`Υ̃ = e₁ − β·Var(Iₓ)/N`) is asserted identical to
`edge_memory_v2.py:583–587` by a smoke unit-check.

---

## TAXONOMY (never rounded up — `CANON_LOCK_2026-07-05.md`)
**PROVEN** (Lean kernel) · **DERIVED** (composed on paper from labelled inputs) · **EMPIRICAL**
(measured, prereg/cert-enforced) · **SUGGESTED** (an observation in the data, not adjudicated) ·
**HYPOTHESIS** (a named open link) · **IMPORTED** (external constant, not derived).
A NULL / honest-failure is a result. **Same-value-wrong-object discipline is in force** (§0).

---

## 0. THREE NAMED COUPLINGS — the same-value-wrong-object guard, front-loaded

This measurement lives entirely inside the program's fourth "SAME VALUE, WRONG OBJECT" trap
(`CANON_LOCK §The standing guard`; `L1_STIFFNESS_SCOPING_2026-07-05.md §0`): `2/π` imported into the
wrong ROLE. Every number below is tagged with WHICH object it is.

| tag | object | what it is here |
|---|---|---|
| **[BARE-K]** | bare per-bond coupling `β = K/D` (D=1 ⟹ K=β) | the CONTROL knob of the rig. Its BKT point is **geometry-dependent**: square lattice bare `β_c ≈ 1.12` (Hasenbusch 2005; `BETA_BKT_LATTICE_REF`). **IMPORTED** |
| **[RENORM-Υ]** | renormalized stiffness / helicity modulus `Υ`; dimensionless `K_R := Υ/D` | **the object BKT marginality is REALLY about.** MEASURED here by helicity FSS. The universal jump `K_R(T_c⁻)=2/π` is a statement about THIS object — geometry-INDEPENDENT |
| **[UNIV-2/π]** | `2/π = 0.63662…` | the Nelson–Kosterlitz **universal jump value** of `[RENORM-Υ]` at criticality — NOT a bare coupling. **IMPORTED** (Nelson–Kosterlitz 1977; `CANON_LOCK` A9) |

**The v3 question, said in these names:** does `[RENORM-Υ]` (measured) jump through `[UNIV-2/π]`
(imported) exactly at the lattice's own `[BARE-K] β_c ≈ 1.12` (imported)? A YES is the RG-bridge
vindication — the geometry-independent renormalized column landing on the geometry-dependent bare edge.
The estimator delivers `β·Υ̃ = Υ/D = K_R` (the K-reduced Υ̃, `edge_memory_v2.py:549–555`), so the frozen
universal line is `g := β·Υ̃ = 2/π`. **`g` is `[RENORM-Υ]`, never `[BARE-K]`.**

**Scope guard.** This certifies/kills ONLY the jump LOCATION on the reference 2D-XY lattice. It is the
statics half of the RG bridge that stands under both τ* (`CANON_LOCK` A-block) and α (`paper.tex:741–765`,
`[H-STIFF]` remark `:773`). It does NOT prove `[H-STIFF]` (`[EFF-K_eff]=[RENORM-Υ]/D`, HYPOTHESIS, E1) —
that is the separate L1 bench check (`L1_STIFFNESS_SCOPING §4.4`). "2/π universal" does NOT bleed to
"α universal" (`L1_STIFFNESS_SCOPING §5`).

---

## 1. WHAT v2 MEASURED, AND WHY IT WAS ONLY SUGGESTED (diagnose before fixing)

Source: `EDGE_MEMORY_V2_VERDICT_2026-07-05.md` Column B; `edge_memory_v2_results.json` `helicity`/`jump_verdict`.

**The under-equilibration (the failure).** The v2 helicity leg annealed a HOT random start UP in coupling
(`edge_memory_v2.py:218–228 anneal_lattice`, `K:0.30→β`) + a β-scaled burn (≤41.5k). On the ordered side
at `L≥64` this leaves the equilibrium vortex gas unreached — the hot start's over-dense vortices are
annihilated only over `O(L²)` time. The fingerprints in the frozen data:
- `L=64, β=1.05, seed101`: **Υ̃ = −0.3915** — a NEGATIVE helicity modulus (a trapped vortex), physically
  impossible for an equilibrated ordered/critical cell.
- `L=64, β=1.20`: both seeds collapse to `β·Υ̃ ≈ 0.167` (below the `β=1.12` value 0.62–0.70) — non-monotone.
- `L=96, β=1.55`: `β·Υ̃ ≈ 0.88–0.98` — BELOW the `β=1.35` value (1.013); ordered-side stiffness under-shot.
- `r_mean` on ordered-side `L=96` scatters 0.06–0.66 where an equilibrated ordered cell is `r≈0.75`.
- Only **2 seeds** — no majority to reject a single bad cell.

**The analysis choke (the wrong adjudicator).** v2's frozen token came from the PAIRWISE adjacent-L
curve-crossing leg (`edge_memory_v2.py:650–661,672–682`): it found "crossings" of adjacent-L g-curves at
`β≈1.01` with `g_cross≈0.22–0.24` — down in disordered-side noise, an implausible jump value — and the
per-L extrapolation `β*_inf` (linear in 1/ln L) choked to **1.56**, dragged by the under-equilibrated
`L=96 β*=1.209` outlier. Both are noise artifacts of adjacent-curve differencing / a single bad size, not
physics. **Reproduced here:** running v2's own leg-1 linear-in-1/lnL extrapolation on its dirty data gives
`β*_inf = 1.5625` (= v2's reported `beta_c_inf≈1.56`), while a Weber–Minnhagen self-consistency fit on the
SAME dirty data already recovers `β_c ≈ 1.137` — the WM form down-weights the finite-size drift the linear
extrapolation amplifies. **The robust analysis was available; v2 used the fragile one.**

**What v2's per-L crossings nonetheless showed (the SUGGESTED signal to certify or kill):**
`β*(L) = 1.080 / 1.098 / 1.117 / 1.209` for `L = 32/48/64/96`, marching onto `β_c ≈ 1.12`; raw cells at
`β=1.12` gave `β·Υ̃ = 0.61–0.70`, straddling `2/π = 0.637`. **This is the observation v3 adjudicates.**

---

## 2. THE FIXES (both frozen)

### 2.1 EQUILIBRATION HARDENING (fix the physics)

| # | v2 | **v3** | why |
|---|---|---|---|
| E1 | HOT random θ, anneal K **up** 0.30→β | **ORDERED-START annealed init**: `θ≡0` (deep order, ZERO vortices), ramp K **down** from `K_DEEP=4.0` to β over `N_ANNEAL_ORDER=15000` | starting ordered reaches the equilibrium dilute vortex gas by gentle thermal creation, never by `O(L²)` annihilation of a hot-start soup — the ordered/QLRO side is the standard use-case for cold-start annealing |
| E2 | fixed β-scaled burn (≤41.5k) | **adaptive burn**, `N_BURN_MIN=20000 … N_BURN_MAX=60000`; a **measured r-plateau** (windowed r-trend `≤ R_PLATEAU_ABS` over `R_PLATEAU_WIN` blocks) only **SIZES the burn (early stop)** — it is NOT a censor | burn sized by a diagnostic, not a guess; r-plateau is an early-stop optimization, correctness carried by E3 |
| E3 | — | **Υ running-mean STATIONARITY GATE per cell (the censor)**: split the sampling stream in half; **`CENSOR ⟺ NOT( |Υ̃₂−Υ̃₁| ≤ UPS_STAT_TOL AND Υ̃ ≥ −UPS_NEG_FLOOR )`** — the two legs of the v2-failure signature (a drifting AND/OR NEGATIVE helicity from a trapped vortex). **A censored cell is dropped, not used.** (r-plateau and r-sampling-stationarity are RECORDED diagnostics, not censor criteria.) | direct catch for the v2 failure mode; the trapped-vortex `L=64 β=1.05 Υ̃=−0.39` cell is removed, not fed to the fit |
| E4 | 2 seeds | **3 seeds** `{101,102,103}` (mandate floor) | a majority so a single censored/bad cell does not kill a grid point |
| E5 | memory + generic + lyapunov + helicity in one run | **helicity ONLY** — the memory grid is settled (`CANON_LOCK` D1 CONFIRMED); its entire budget is freed into helicity | more sizes-per-β, denser β, longer burns for the same wall-clock |

**Frozen equilibration constants** (`helicity_v3.py` header): `K_DEEP=4.0`, `N_ANNEAL_ORDER=15000`,
`N_BURN_MIN=20000`, `N_BURN_MAX=60000`, `BURN_BLOCK=2000`, `R_PLATEAU_ABS=0.01`, `R_PLATEAU_WIN=4`,
`N_SAMPLES=3000`, `SAMPLE_EVERY=10`, `UPS_STAT_TOL=0.10`, `UPS_NEG_FLOOR=0.05` (`R_STAT_TOL=0.03` recorded,
not gated). Estimator + physics constants IMPORTED from v2 unchanged.

**`UPS_STAT_TOL` calibration (pre-freeze, 2026-07-05).** `UPS_STAT_TOL=0.10` and the censor rule are set
from a pre-registration calibration probe (ordered-start, `N_SAMPLES=3000`, the frozen defaults), NOT tuned
to any verdict: at the full sample count the K-reduced `Υ̃` estimator has intrinsic critical variance, so
an EQUILIBRATED near-crossing cell (`β∈[1.00,1.20]`, `L∈{64,96}`) drifts up to `|Υ̃₂−Υ̃₁| ≈ 0.088`, while a
grossly UNDER-equilibrated hot-start cell drifts `≥ 0.114` and/or goes NEGATIVE. `0.10` passes the
equilibrated critical cells (the calibration showed 15/15 crossing-region cells survive with seed-consistent
`β·Υ̃`, e.g. `L=96 β=1.12 → 0.700/0.698/0.681`) and censors the gross failures. A tighter `0.05`/`0.08`
would over-censor equilibrated critical cells and manufacture a false `NO-CLEAN-JUMP`; the r-plateau HARD
censor of an earlier draft did exactly that (it dropped a perfectly-stationary `β=1.35` cell) and was
demoted to an early-stop. This calibration is design-fixing; it is frozen here BEFORE the verdict run.

**Frozen grid.** `L ∈ {32, 48, 64, 96}` (mandate); seeds `{101,102,103}`;
`β ∈ {0.90, 0.95, 1.00, 1.05, 1.08, 1.10, 1.12, 1.14, 1.16, 1.18, 1.20, 1.25, 1.35, 1.50}`
(14 β, dense in 1.00–1.25 to resolve the crossing at every L; 0.90–0.95 anchor the disordered floor;
1.35, 1.50 anchor the ordered ceiling). `4 × 14 × 3 = 168` cells.

### 2.2 ANALYSIS HARDENING (fix the adjudicator) — the frozen jump adjudicator

Computed on **CENSORED, seed-averaged** curves only. Let `g_L(β) := mean over surviving seeds of β·Υ̃(β,L)`
(a grid point with `< MIN_SEEDS_PER_CELL=2` surviving seeds is NaN = censored).

**Step A — per-L universal-line crossing (leg 1, corroborating).**
`β*(L)` = interpolated β where `g_L(β)` first crosses `2/π` upward (`_interp_cross`, imported). Report the
sequence and the linear-in-`1/ln L` extrapolation `β*_inf` (v2's leg — kept for corroboration, KNOWN
fragile to a single bad size, so NOT the primary location).

**Step B — CENSORING GATE.** `usable_L` = sizes with a valid `β*(L)` on censored data.
**If `usable_L < MIN_USABLE_L = 3` ⟹ token `NO-CLEAN-JUMP`** (reason: stationarity censoring left too few
usable sizes — the honest-failure branch). STOP.

**Step C — Weber–Minnhagen finite-size location (leg 2, PRIMARY).**
The BKT finite-size helicity modulus at `β_c` carries the known logarithmic correction (Weber–Minnhagen
1988; Nelson–Kosterlitz jump form):
> `g(β_c, L) = (2/π)·[ 1 + 1/(2 ln L + c) ]`,  `c = −2 ln L₀` a single non-universal constant.
So the finite-size `g` at `β_c` sits ABOVE `2/π` and → `2/π` as `L→∞`. For each candidate `c` on a fine
grid `C_SCAN = linspace(−1, 40, 821)`, set `target_L(c) = (2/π)(1 + 1/(2 ln L + c))` and
`β_c^WM(L;c)` = crossing of `g_L` with `target_L(c)` (requires `target_L(c)` inside each usable-L range).
Choose `c* = argmin_c Var_L{β_c^WM(L;c)}` (WM self-consistency: `β_c` must be L-independent);
`β_c^WM := mean_L β_c^WM(L; c*)`, `wm_spread := std_L β_c^WM(L; c*)`.

**Step D — universal-value cross-check.** At `β = β_c^WM`, evaluate `g_L(β_c^WM)` for each usable L; these
must sit at/above `2/π` (the WM approach from above — under-equilibration would push them below). Extrapolate
`g_L(β_c^WM)` linearly in `1/ln L` → `g_inf`.

**Step E — FROZEN BOTH-WAY TOKENS.** With frozen tolerances
`BETA_C_LATTICE = 1.12` [IMPORTED], `BETA_C_TOL = 0.06`, `LEG_AGREE_TOL = 0.05`, `JUMP_G_TOL = 0.05`
(on g, ~8% of 2/π), `JUMP_G_SLACK = 0.06`, `WM_SPREAD_TOL = 0.04`, `SANE_C = (−1, 40)`:

```
legs_agree = |β*_inf − β_c^WM| ≤ LEG_AGREE_TOL
wm_ok      = (c* strictly interior to SANE_C) AND (wm_spread ≤ WM_SPREAD_TOL)
univ_ok    = (g_L(β_c^WM) ≥ 2/π − JUMP_G_SLACK for every usable L) AND (|g_inf − 2/π| ≤ JUMP_G_TOL)
clean      = legs_agree AND wm_ok AND univ_ok
at_edge    = |β_c^WM − BETA_C_LATTICE| ≤ BETA_C_TOL
```

| condition | **frozen token** | meaning |
|---|---|---|
| `usable_L < 3` | **NO-CLEAN-JUMP** | stationarity censoring left too few cells — honest failure, the measurement did not resolve |
| `clean AND at_edge` | **JUMP-AT-EDGE-CONFIRMED** | `β_c^WM` consistent with the lattice `β_c≈1.12` AND `β·Υ̃` at the crossing consistent with `2/π` — the Nelson–Kosterlitz jump lands on the reference lattice's own edge. The RG-bridge statics vindicated. |
| `clean AND NOT at_edge` | **JUMP-ELSEWHERE** | a clean universal jump exists (`g→2/π`, WM self-consistent) but at a coupling ≠ 1.12 — the jump is real but not at the bare edge |
| `NOT clean` (legs disagree / WM not self-consistent / g not universal) | **NO-CLEAN-JUMP** | the crossings are inconsistent — did not resolve a single clean jump |

**No leg is promoted.** `β_c^WM` (leg 2) is PRIMARY; `β*_inf` (leg 1) corroborates via `legs_agree`.
Censoring cleans the input to BOTH legs before either fit.

---

## 3. PREDICTIONS (the HYPOTHESIS — NOT read into the tokens)

**[HYPOTHESIS, from v2's SUGGESTED signal + the RG bridge]** With clean equilibration the per-L crossings
`β*(L)` flatten (the `L=96→1.209` under-shoot lifts back toward ~1.12), leg-1 and leg-2 agree near 1.12,
and the token is **JUMP-AT-EDGE-CONFIRMED**. This is the prediction the rig is built to be able to REFUTE:
if censoring bites hard ⟹ **NO-CLEAN-JUMP**; if the clean jump lands away from 1.12 ⟹ **JUMP-ELSEWHERE**.
The prediction is stated here so it is on record and OUTSIDE the frozen adjudicator, which reads only the
measured curves. Fresh-runs discipline: this section is never an input to §2.2.

---

## 4. RUN DISCIPLINE (copied from v2, `EDGE_MEMORY_V2_PREREG §gate`)

1. **Git gate.** `helicity_v3.py --run` calls `prereg_committed()`: it refuses to launch unless THIS file
   is git-tracked with no uncommitted diff vs HEAD. Freeze the prereg by commit BEFORE launch.
2. **`--confirm-verdict` required** in addition to the git gate.
3. **Tokens frozen above, before the run.** The rig writes them verbatim from the measured curves.
4. **Smoke proves machinery only** (`--smoke`, default): the stationarity gate CATCHES a deliberately
   under-burned cell AND PASSES the ordered-start fix at the same (L,β); small-L estimator sanity (imported
   v2 estimator rises through 2/π, monotone); estimator-identity unit-check vs `edge_memory_v2.py:583–587`;
   honest runtime projection (< 90 min). Smoke is NOT a verdict.
5. **Budget.** Frozen grid worst-case (every cell hits `N_BURN_MAX=60000`) projects **≈ 45 min** at the
   measured `sec/site-step ≈ 3.7e-8` (`4×14×3=168` cells, `Σ_L L² = 16640`, `≤105k` steps/cell); typical
   ≈ 36 min, and the calibration shows the r-plateau early-stop fires at burn `≈ 20–36k` for most cells, so
   realized typical is lower still. Reported by the smoke; must print `< 90 min` or the design is retuned
   before commit.

---

## 5. STATUS LEDGER (entering v3)

| claim | object | tier entering v3 | what v3 moves it to |
|---|---|---|---|
| algebraic memory in a marginal critical phase (Column A) | — | **EMPIRICAL / CONFIRMED** (`CANON_LOCK` D1) | untouched (settled; budget freed) |
| bare-wall placement of 2/π (β=2/π is bulk) | `[BARE-K]` vs `[RENORM-Υ]` | **EMPIRICAL / CONFIRMED** (`CANON_LOCK` D4) | untouched |
| **universal jump AT the true edge** (`β*(L)→1.12`, `β·Υ̃≈2/π`) | `[RENORM-Υ]` at `[BARE-K] β_c` | **SUGGESTED** (`CANON_LOCK` D5) | → **JUMP-AT-EDGE-CONFIRMED** / **JUMP-ELSEWHERE** / **NO-CLEAN-JUMP** (this rig) |
| `2/π` itself | `[UNIV-2/π]` | **IMPORTED** (Nelson–Kosterlitz; `CANON_LOCK` A9) | untouched — located, never derived |
| `[H-STIFF]` `[EFF-K_eff]=[RENORM-Υ]/D` | L1 link | **HYPOTHESIS** (`CANON_LOCK` E1) | untouched — separate bench check (`L1_STIFFNESS §4.4`) |

**One-line frame.** v3 measures `[RENORM-Υ]` (the renormalized stiffness) by clean, censored helicity FSS
and asks whether it jumps through the IMPORTED universal `2/π` at the IMPORTED bare lattice edge `1.12`.
That single crossing is the statics link the RG bridge (`β=K/D` tracks the renormalized stiffness) rests on
— the one link standing under BOTH τ* and α. CONFIRM it, place it elsewhere, or fail honestly.

---

*Sources (file:line, load-bearing): `experiments/ep_kuramoto/edge_memory_v2.py:218–228`
(hot-start anneal — the v2 flaw), `:543–592` (K-reduced Υ̃ estimator, imported), `:595–687` (v2 adjudicator —
the fragile leg replaced here), `:1093–1110` (git gate, copied) · `edge_memory_v2_results.json` `helicity`
(the under-equilibrated cells: `L64 β1.05 Υ̃=−0.39`; `L96 β1.55 < β1.35`) · `docs/EDGE_MEMORY_V2_VERDICT_2026-07-05.md`
Column B (SUGGESTED; per-L `β*(L)=1.080/1.098/1.117/1.209`) · `docs/CANON_LOCK_2026-07-05.md` D5/A9/E1 ·
`docs/L1_STIFFNESS_SCOPING_2026-07-05.md §0,§4.4,§5` (three objects; L1 bench; universality guard) ·
`papers/publication/coherence_lattice_alpha/paper.tex:741–765,773` (α-side argument; `[H-STIFF]`).
IMPORTS carried: `K_BKT = 2/π` (Nelson–Kosterlitz universal jump, `[UNIV-2/π]`/`[RENORM-Υ]`);
`β_c^latt = 1.12` (Hasenbusch 2005 square-lattice bare BKT, `[BARE-K]`); `β = K/D` effective coupling.*
