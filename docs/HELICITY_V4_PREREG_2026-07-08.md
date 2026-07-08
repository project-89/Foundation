# HELICITY V4 PRE-REGISTRATION (2026-07-08) — the sharpest numerical certification of the universal jump VALUE on OUR lattice

**Read this before the rig.** V3 (`docs/HELICITY_V3_PREREG_2026-07-05.md`) certified the jump LOCATION:
**JUMP-AT-EDGE-CONFIRMED**, `β_c^WM = 1.109` (on the reference lattice edge `β_c ≈ 1.12`), with the
renormalized stiffness at the crossing `g = β·Υ̃` extrapolating (linear-in-`1/ln L`, sizes `L≤96`) to
`g_∞ = 0.668` — **~5% ABOVE the Nelson–Kosterlitz value `2/π = 0.63662`.** V3 confirmed *a* jump lands on
the edge; it did NOT sharply pin the jump VALUE, because (i) the ladder topped at `L=96` and (ii) the value
was read by a **linear** extrapolation of a form that is **not linear** in `1/ln L`.

**V4 is the value certification.** It (1) extends the ladder to `L=256` (v3 machinery reused, verified
bit-identical), (2) replaces the linear read with the **Weber–Minnhagen finite-size FORM fit** — free
amplitude `g_∞`, free log-correction `c`, honest **seed-bootstrap** error bars — and asks the single frozen
question: **does the fitted `g_∞` converge onto `2/π` as the ladder extends (v3's 0.668 should drop)?**,
and (3) reports **`η(β_c)` via an INDEPENDENT correlation route** as a cross-check (`η → 1/4` is the same
statement `β_c Υ_R = 2/π` read through a different observable — `ITEM4_RESIDUAL_CONJECTURE_2026-07-07.md:113`).

This is the empirical anchor of **[V-JUMP]** and the strengthener of **[V-TRANSFER]** in the item-4 residue
(`docs/ITEM4_RIGOROUS_STATUS_2026-07-07.md`; `docs/ITEM4_RESIDUAL_CONJECTURE_2026-07-07.md` **Conjecture F1**:
the exact universal jump value `2/π` for the cosine XY is **RIGOROUS-OPEN**, numerically confirmed by
Weber–Minnhagen 1988 *PRB* **37**). The field holds a qualitative jump-exists theorem (T4/T5) but **no value
theorem** (T7). V4 does not close T7 — it produces the **sharpest numerical anchor on OUR object** that our
lattice exhibits the NK jump **at the NK value**, or refutes it (JUMP-ELSEWHERE ⇒ our object is not in the XY
class ⇒ **[V-TRANSFER] fails** — a large result), or fails to resolve (NO-CONVERGENCE).

The rig (`experiments/ep_kuramoto/helicity_v4.py`) **REFUSES `--run` until THIS file is git-committed clean**
(the v3 gate mechanism, copied verbatim). **"jump proven" is FORBIDDEN** — the ceiling is a frozen numerical
verdict on OUR lattice, tiered EMPIRICAL, with the value theorem (T7/F1) left OPEN.

---

## TAXONOMY (never rounded up — `CANON_LOCK_2026-07-05.md`)
**PROVEN** (Lean kernel) · **DERIVED** (composed on paper from labelled inputs) · **EMPIRICAL** (measured,
prereg/cert-enforced) · **SUGGESTED** (an observation, not adjudicated) · **HYPOTHESIS** (a named open link)
· **IMPORTED** (external constant, not derived). A NULL / honest-failure is a result.
**Same-value-wrong-object discipline is in force** (§0).

---

## 0. THREE NAMED COUPLINGS + ONE INDEPENDENT EXPONENT — the same-value-wrong-object guard, front-loaded

Inherited verbatim from `HELICITY_V3_PREREG §0`. Every number below is tagged with WHICH object it is.

| tag | object | what it is here |
|---|---|---|
| **[BARE-K]** | bare per-bond coupling `β = K/D` (`D=1 ⟹ K=β`) | the CONTROL knob. Geometry-dependent BKT point, square-lattice bare `β_c ≈ 1.12` (Hasenbusch 2005; `BETA_BKT_LATTICE_REF`). **IMPORTED** |
| **[RENORM-Υ]** | renormalized stiffness / helicity modulus `Υ`; `K_R := Υ/D` | **the object the jump is about.** MEASURED by helicity FSS. `g := β·Υ̃ = Υ/D = K_R`. Geometry-INDEPENDENT |
| **[UNIV-2/π]** | `2/π = 0.6366197…` | the Nelson–Kosterlitz **universal jump VALUE** of `[RENORM-Υ]` at `β_c`. **IMPORTED** (NK 1977; Conjecture F1, RIGOROUS-OPEN). **Enters ONLY the adjudication comparison — never the fit.** |
| **[η-CORR]** | `η(β_c)` from the spin correlation `C(r) ~ r^{-η}` | the anomalous dimension MEASURED by an **independent** route (correlation decay, NOT the stiffness). `η(β_c) = 1/(2π·β_c Υ_R)`; `η → 1/4 ⟺ [RENORM-Υ] → 2/π` (`ITEM4_RESIDUAL_CONJECTURE:113`). A cross-check, not the primary token. |

**The v4 question, said in these names:** does the free-amplitude WM-form fit of `[RENORM-Υ]` at `β_c`
converge, as `L→256`, onto **[UNIV-2/π]** — with **[UNIV-2/π]** appearing NOWHERE in the fit, only in the
final comparison? And does the INDEPENDENT **[η-CORR]** land at `1/4`, the same statement read a second way?

**Anti-smuggling (PARAMOUNT).** Two channels are closed:
1. **The amplitude is FREE.** The WM FSS fit is `g(L) = g_∞·(1 + 1/(2 ln L + c))` with **both `g_∞` and `c`
   free parameters** of the joint surface fit (§2.2). `2/π` is not the fit target, not a prior, not a bound.
   It appears exclusively in the final adjudication (`is 2/π inside the bootstrap CI of the fitted g_∞?`).
   The smoke PROVES this by fitting synthetic data with a planted `g_∞ = 0.80`: the fitter must return ≈0.83
   and the token must be **JUMP-ELSEWHERE**, never snap to `2/π`.
2. **The LOCATION `β_c` is amplitude-free.** `β_c` is a **simultaneous free parameter of the joint fit**
   alongside `g_∞` (§2.2), NOT the WM-`2/π` self-consistency locator (which assumes `2/π` — a pre-freeze
   probe showed it SMUGGLES: fed planted `g_∞=0.70` it relocates `β_c` and the free fit snaps back to `2/π`;
   it is kept only as a reported corroborating leg). Because `g_∞` is fit jointly with `β_c`, the fit has no
   incentive to move `β_c` to force the amplitude onto `2/π`, so no `2/π` leaks into the value via location.

**Scope guard.** V4 certifies/kills ONLY the jump VALUE on the reference 2D-XY lattice, EMPIRICALLY. It does
NOT prove Conjecture F1 / T7 (the value theorem — RIGOROUS-OPEN for every model), and does NOT prove
`[H-STIFF]` (the L1 `K_eff=Υ/D` bench link, HYPOTHESIS). "2/π universal" does not bleed to "α universal"
(`L1_STIFFNESS_SCOPING §5`).

---

## 1. WHAT V3 SETTLED, AND THE V4 RESIDUE (diagnose before extending)

Source: `helicity_v3_results.json` (`jump_verdict`); `HELICITY_V3_PREREG §2`.

V3 VERDICT: **JUMP-AT-EDGE-CONFIRMED** — `β_c^WM = 1.1090`, `β*_inf = 1.1501`, `wm_c* = 7.5`,
`wm_spread = 0.0019`, `usable_L = {32,48,64,96}`, `20/168` cells censored, runtime `1898 s`. The per-L
`g_L(β_c^WM)`: `0.6805 / 0.6717 / 0.6836 / 0.6745` for `L = 32/48/64/96` — a value band `0.672–0.684`,
extrapolating **linearly in `1/ln L`** to `g_∞ = 0.6676`.

**The two residues V4 attacks:**

- **R1 — the ladder is too short for the WM lever arm.** The WM correction `1/(2 ln L + c)` decays
  *logarithmically*: with `c ≈ 7.5`, `g(L)/g_∞ = 1 + 1/(2 ln L + c)` is `1.069` at `L=32` and still `1.060`
  at `L=96` — a total variation of only ~0.9% across the whole v3 ladder, smaller than the per-`L` seed
  scatter (`≈ ±0.006`). The signal was buried in the noise; the ladder must lengthen to open the lever arm.
- **R2 — the value was read with the WRONG functional form.** V3 Step D extrapolated `g_L(β_c)` **linearly
  in `1/ln L`**. But the WM form is `g_∞(1 + 1/(2 ln L + c))`, which is **convex** in `1/ln L` (the `+c`
  curvature). A linear read of a convex law over a short lever arm systematically **over-estimates** the
  intercept — exactly the direction of the 0.668 vs 0.637 gap. V4 fits the **true form**.

Neither residue is a defect in the physics; both are read-out limitations. V4 fixes read-out (form + ladder)
and reports honest error bars so the answer is either resolved or honestly declared unresolved.

---

## 2. THE V4 DESIGN (all frozen)

### 2.1 THE LADDER (fix R1) — `L ∈ {32, 48, 64, 96, 128, 192, 256}`

Seven sizes; the max is `256` (v3 topped at `96` — the lever arm in `2 ln L` widens from `[6.93, 9.13]` to
`[6.93, 11.09]`, +43%). **v3 machinery reused VERBATIM** — the per-cell equilibration (`anneal_from_order`,
ordered-start ramp), the K-reduced estimator (`estimator_from_moments`), and the Υ-stationarity + non-negative
CENSOR are imported from `helicity_v3.py` and are **bit-identical** (a smoke unit-check runs one cell through
the v4 runner with v3's exact schedule and asserts the returned `Υ̃` equals `run_helicity_cell_v3`'s to
`< 1e-12`; the C(r) accumulation reads `θ` but consumes zero RNG, so the trajectory is unchanged).

**Per-`L` schedule** (frozen; big-`L` equilibration scaled ~linearly in `L`; the r-plateau early-stop sizes
the realized burn, the Υ-stationarity gate CENSORS whatever did not equilibrate — under-equilibration is a
SAFE failure, never a silent bias):

| `L` | `β` grid | seeds | anneal | burn min–max | samples | sample stride |
|---|---|---|---|---|---|---|
| 32, 48, 64, 96 | **`BG_SMALL` (14, v3 verbatim)** | `{101,102,103}` | 15 000 | 20 000–60 000 | 3 000 | 10 |
| 128 | `BG_BIG6` (6) | `{101,102,103,104}` | 30 000 | 40 000–80 000 | 3 000 | 12 |
| 192 | `BG_BIG6` (6) | `{101,102,103,104}` | 45 000 | 50 000–100 000 | 3 000 | 14 |
| 256 | `BG_BIG5` (5) | `{101,102,103,104}` | 55 000 | 55 000–105 000 | 3 000 | 16 |

`BG_SMALL = {0.90, 0.95, 1.00, 1.05, 1.08, 1.10, 1.12, 1.14, 1.16, 1.18, 1.20, 1.25, 1.35, 1.50}` (v3's grid
verbatim — this makes the small-`L` rung a **faithful v3 reproduction** as well as a ladder anchor).
`BG_BIG6 = {1.02, 1.06, 1.09, 1.12, 1.15, 1.20}`; `BG_BIG5 = {1.04, 1.08, 1.11, 1.14, 1.18}` — focused around
the v3-established crossing (`β* ≈ 1.09`, `β_c ≈ 1.11`) so the big-`L` compute buys the WM lever arm rather
than far-anchor points that do not constrain the fit. Big-`L` gets a 4th seed (`104`) so a censored cell
still leaves a `≥2`-seed majority (`MIN_SEEDS_PER_CELL = 2`, v3).

**Cell count** = `4·14·3 + 2·6·4 + 1·5·4 = 168 + 48 + 20 = 236`.

**Budget (frozen; reported by the smoke from an on-machine micro-benchmark).** At the measured
`sec/site-step ≈ 3.6e-8` (on-machine smoke measurement), worst-case (every cell burns to `burn_max`) projects
**≈ 5.8 h**; the r-plateau early-stop makes typical **≈ 5.0 h**; realized (v3: realized ≈ 0.7·worst)
**≈ 4–4.5 h**. The smoke re-measures on the run machine and prints worst/typ; **`BUDGET_HOURS = 7.0`** is the
ceiling (smoke must print worst `< 7.0 h` or the design is retuned before commit). This is the `~4–6 h` the
mandate affords.

### 2.2 THE JOINT WM-SURFACE VALUE FIT (fix R2) — the frozen `g_∞` estimator with honest error bars

Computed on **CENSORED, seed-averaged** curves only. `g_L(β) := mean over surviving seeds of β·Υ̃(β,L)`; a
grid point with `< MIN_SEEDS_PER_CELL = 2` survivors is NaN (censored).

**Why a JOINT fit, not locate-then-evaluate (a pre-freeze finding, recorded).** The obvious two-step
(locate `β_c` amplitude-free by curve-crossing, then fit `g_L(β_c)` to the WM form) is **degenerate**: the
crossing point is exactly where the curves are EQUAL, so `g_L(β_c^cross)` is `L`-flat and the WM lift
vanishes; and the crossing location is itself catastrophically noise-sensitive (a pre-freeze probe: at
seed-noise `0.006` the extrapolated crossing scattered `g_∞` over `[0.6, 0.9]`). Conversely v3's WM-`2/π`
self-consistency locator **smuggles**: fed a synthetic with planted `g_∞ = 0.70` it relocates `β_c` to where
`g` hits the `2/π` line, and a subsequent free fit there returns `0.6366` — the answer snapped to `2/π`. Both
one-legged routes fail. The fix is a **single joint nonlinear fit of the whole critical-window surface** with
`g_∞` AND `β_c` as **simultaneous free parameters**, so neither is smuggled and neither is degenerate.

**The frozen joint model (PRIMARY).** Fit every censored, seed-averaged surface point `(L, β, g_L(β))` with
`L ∈ FIT_L = {32,48,64,96,128,192,256}` and `β ∈ FIT_WIN = [1.02, 1.20]` to
> **`g(L, β) = g_∞·(1 + 1/(2 ln L + c)) + S·(β − β_c) + Q·(β − β_c)²`**

with **`g_∞, c, β_c, S, Q` ALL FREE**, by bounded nonlinear least squares (`scipy.curve_fit`; init
`(0.64, 7.0, 1.11, 1.6, 0)`; physical bounds `g_∞∈[0.45,0.85]`, `c∈SANE_C_FIT=(−1,60)`, `β_c∈[1.05,1.18]`,
`S∈[0.3,3.5]`, `Q∈[−4,4]`). **At `β = β_c` the β-terms vanish and `g(L, β_c) = g_∞·(1 + 1/(2 ln L + c))` — the
exact Weber–Minnhagen finite-size FORM.** So `g_∞` is the `L→∞` WM amplitude and `β_c` is located
**simultaneously and amplitude-free** (because `g_∞` is a separate free parameter, the fit has no incentive to
move `β_c` to make the amplitude equal `2/π`). **`2/π` appears NOWHERE in this fit** — the anti-smuggling
guarantee, proven in the smoke by the planted-`0.80` synthetic recovering `≈0.83`, not `2/π`. The bounds
prevent noise-driven blow-up (a pre-freeze finding: unbounded, noise sends `g_∞ → O(10)` via the
`g_∞`↔`c` degeneracy). `β_c` from the fit is the location the value + η read use.

**Corroborating WM-`2/π` location (reported only).** `β_c^WM` from `adjudicate_jump_v3` (imported verbatim,
v3's self-consistency locator). Reported for comparison (`loc_agree := |β_c^fit − β_c^WM| ≤ LOC_AGREE_TOL`);
**NOT used in the value channel** (it assumes `2/π`, shown above to smuggle).

**HONEST ERROR BARS (seed bootstrap).** `B_BOOT = 1000` replicas: in each, resample the surviving seeds
**with replacement** within every `(L,β)` cell, rebuild the surface, and **re-run the entire joint fit**.
Collect the `g_∞` distribution ⟹ `g_∞_ci = [pct 2.5, pct 97.5]`, `g_∞_se = std`. Replicas whose fit fails or
whose `c` hits the bound are dropped; the dropped fraction `boot_fail_frac` gates convergence. The bootstrap
folds BOTH seed noise AND the `β_c`-location + `g_∞`↔`c` covariance into the CI — the honest width.

**The independent `η(β_c)` cross-check.** At each cell the sampling stream also accumulates the axis spin
correlation `C_L(r) = ⟨cos(θ(0) − θ(r))⟩` (FFT structure-factor route: `C = Re IFFT2(|FFT2(e^{iθ})|²)/N`,
axis-averaged; consumes ZERO RNG — trajectory unchanged, verified in smoke). Seed-average `C_L(r)`;
`η(β,L) = −slope of log C_L(r) vs log r` over `r ∈ [ETA_R_MIN, L·ETA_R_FRAC]` (`ETA_R_MIN = 2`,
`ETA_R_FRAC = 0.25`). Interpolate `η_L(β_c^fit)` per `L`; `eta_at_bc := mean_L`, `eta_spread := std_L`. This
route uses `C(r)` decay ONLY — it does not touch `Υ`/`K_R`, so it is an independent read of the same
criticality (`η → 1/4 ⟺ [RENORM-Υ] → 2/π`, `ITEM4_RESIDUAL_CONJECTURE:113`).

### 2.3 THE FROZEN BOTH-WAY TOKENS (the value verdict)

Frozen tolerances:
`TWO_OVER_PI = 0.63662` [IMPORTED] · `MIN_FIT_L = 5` (distinct sizes with in-window points, for a stable
5-parameter fit + CI) · `SANE_C_FIT = (−1.0, 60.0)` (WM `c` interior) · `G_INF_BOUNDS = (0.45, 0.85)` ·
`CI_MAX_WIDTH = 0.26` (95% CI full-width ceiling for a *resolved* fit — see the resolution note below) ·
`BOOT_FAIL_MAX = 0.10` · `BETA_C_LATTICE = 1.12` [IMPORTED] · `BETA_C_TOL = 0.06` · `LOC_AGREE_TOL = 0.05` ·
`ETA_TARGET = 0.25` [IMPORTED] · `ETA_TOL = 0.06`.

```
fit_ok    = (fit_n_L >= MIN_FIT_L) AND (SANE_C_FIT[0] < c_fit < SANE_C_FIT[1])
            AND joint_fit_converged AND (boot_fail_frac <= BOOT_FAIL_MAX)
ci_lo, ci_hi = g_inf 95% bootstrap percentiles
resolved  = fit_ok AND ((ci_hi - ci_lo) <= CI_MAX_WIDTH)      # the ladder said SOMETHING about g_inf
within    = ci_lo <= TWO_OVER_PI <= ci_hi                     # 2/pi inside the CI  (2/pi enters ONLY here)
at_edge   = |beta_c^fit - BETA_C_LATTICE| <= BETA_C_TOL       # reported corroboration
eta_ok    = |eta_at_bc - ETA_TARGET| <= ETA_TOL               # reported corroboration (independent route)
```

**Resolution note (why `CI_MAX_WIDTH = 0.26`, frozen from the intrinsic resolution — NOT tuned to a verdict).**
The WM log-correction `c` trades against `g_∞` (`g_∞/(2 ln L + c)` is nearly `L`-flat for large `c`), so
`g_∞` is intrinsically **under-determined at accessible `L`**: even a clean, low-noise synthetic bootstrap
spreads `g_∞` by `≈0.20` (the `g_∞` prior range is `0.40`). `CI_MAX_WIDTH = 0.26` therefore calls a `≤0.26`
CI **"resolved (weak)"** and a wider one (data ≈ flat within the prior) **NO-CONVERGENCE**. A **CONVERGES here
is by INCLUSION** — `2/π` lies inside a WIDE CI, i.e. *consistent-with / not-excluded*, **not** a razor-sharp
pin. This is the honest ceiling the frozen tokens sit under.

| condition | **frozen token** | meaning |
|---|---|---|
| `NOT resolved` (`fit_n_L < 5`, `c` at boundary, joint fit / bootstrap failed, or 95% CI wider than `CI_MAX_WIDTH`) | **NO-CONVERGENCE** | the ladder did not resolve the value — honest failure. Report the CI and STOP. (v3's 4-size data hits this: `fit_n_L = 4 < 5` — exactly residue R1.) |
| `resolved AND within` | **JUMP-CONVERGES-TO-2/π** | the free-amplitude joint-WM fit's `g_∞` carries `2/π` INSIDE its 95% CI — **OUR object is CONSISTENT with the NK jump at the NK value** (the sharpest available empirical anchor; inclusion, not a tight pin). `at_edge` + `eta_ok` are corroborating fingerprints (independent routes agreeing). |
| `resolved AND NOT within` | **JUMP-ELSEWHERE** | `g_∞` is resolved and `2/π` is OUTSIDE its 95% CI — either **OUR object is NOT in the XY class (`[V-TRANSFER]` FAILS — a large result)** or the WM form is wrong at these sizes. Report `g_∞`, the CI, and which side. |

**No leg is promoted.** The token reads the FREE-FIT `g_∞` CI vs `2/π`. `β_c^fit` (amplitude-free, from the
joint fit) locates; `β_c^WM` (v3) and `η(β_c)` (independent) are reported fingerprints, not token inputs — so
a single fragile leg cannot flip the value verdict.

---

## 3. PREDICTIONS (the HYPOTHESIS — NOT read into the tokens)

**[HYPOTHESIS, from the RG bridge + R2]** Fitting the true convex WM form (instead of v3's linear read) over
the extended ladder pulls `g_∞` **down** from v3's 0.668 toward `2/π`, and the honest CI is WIDE (the WM
convergence is logarithmically slow, so even `L=256` cannot pin `g_∞` to a few-per-mil — `g(256)/g_∞ ≈ 1.054`
still). The most likely honest outcome is therefore **JUMP-CONVERGES-TO-2/π** by *inclusion* (`2/π` inside a
moderate-to-wide CI) rather than by a razor-sharp point estimate — with `β_c^fit ≈ 1.11` and `η(β_c) ≈ 1/4`
corroborating. The rig is built to REFUTE this: if the fit resolves `g_∞` tightly ABOVE `2/π` ⟹
**JUMP-ELSEWHERE** (the XY-class / WM-form alarm); if the CI blows past `CI_MAX_WIDTH` ⟹ **NO-CONVERGENCE**.
This section is on record and OUTSIDE §2.3, which reads only the measured curves. Fresh-runs discipline.

---

## 4. RUN DISCIPLINE (copied from v3)

1. **Git gate.** `helicity_v4.py --run` calls `prereg_committed()`: refuses to launch unless THIS file is
   git-tracked with no uncommitted diff vs HEAD. **Freeze the prereg by commit BEFORE launch.**
2. **`--confirm-verdict` required** in addition to the git gate.
3. **Tokens frozen above, before the run.** The rig writes them verbatim from the measured curves.
4. **Smoke proves machinery only** (`--smoke`, default; NOT a verdict): (a) **v3 bit-reproduction** — the v4
   cell runner with v3's schedule returns v3's `Υ̃` to `<1e-12`; (b) **v3-data reproduction (FITTER-TRUST on
   the KNOWN case)** — the fitter must **RECOVER v3's published region** on `helicity_v3_results.json`'s
   stored 4-size cells: `β_c` pinned to v3's own amplitude-free location (`adjudicate_jump_v3` reproduces
   `β_c^WM = 1.109`), then the **WM FORM `g(L)=g_∞·(1+1/(2 ln L + c))` fit with `g_∞` AND `c` BOTH FREE** of
   the seed-averaged `g_L(β_c)` band returns `g_∞ ≈ 0.649` (the convex WM form pulls **below** v3's linear
   read — exactly residue R2), cross-checked by v3's own linear-in-`1/ln L` intercept reproducing `0.6676`;
   with a seed-bootstrap CI. **Both reads land in `0.668 ± 0.03`, `β_c` in `1.109 ± 0.02`, and `g_∞ > 2/π`
   (no snap — 2/π appears NOWHERE in this fit).** This is a REPRODUCTION of a KNOWN result, reported only,
   NEVER fed into the production value channel. *(Rationale: the production 5-free-param joint fit is
   under-constrained at v3's 4 sizes — `MIN_FIT_L = 5`; a free fit there collapses to the parameter bounds
   — so this leg profiles the degenerate direction. The full free `g_∞` fit stays production-only on the
   L=256 ladder — residue R1 = why V4 extends the ladder.)* (c) **the
   ladder runs tiny** — the v4 cell runner (with C(r) + η) executes end-to-end at small L/short steps, censor
   + η-fit fire; (d) **the FSS fitter + adjudicator fire on synthetics** — planted `g_∞=2/π` ⟹
   JUMP-CONVERGES-TO-2/π, planted `g_∞=0.80` ⟹ JUMP-ELSEWHERE with `g_∞≈0.83` (**anti-smuggling proof: the
   fit does NOT snap to 2/π**), 3-size subset ⟹ NO-CONVERGENCE; (e) **runtime projection** `< BUDGET_HOURS`.
   Smoke is NOT a verdict.
5. **No git commits by the rig or by this agent.** The orchestrator re-verifies and commits, then fires `--run`.

---

## 5. STATUS LEDGER (entering v4)

| claim | object | tier entering v4 | what v4 moves it to |
|---|---|---|---|
| jump LOCATION at the true edge | `[RENORM-Υ]` at `[BARE-K] β_c` | **EMPIRICAL / CONFIRMED** (v3, JUMP-AT-EDGE) | re-anchored amplitude-free (`β_c^fit`, joint); reported |
| **jump VALUE `= 2/π`** on OUR lattice | `[RENORM-Υ]` `g_∞` | **SUGGESTED** (v3 linear read `0.668`, 5% high) | → **JUMP-CONVERGES-TO-2/π** / **JUMP-ELSEWHERE** / **NO-CONVERGENCE** (this rig) |
| `η(β_c) = 1/4` (independent route) | `[η-CORR]` | not yet measured on OUR lattice | → EMPIRICAL cross-check (`eta_ok`); reported, not a token input |
| `2/π` itself (T7 / Conjecture F1) | `[UNIV-2/π]` | **IMPORTED / RIGOROUS-OPEN** (NK 1977; WM 1988) | untouched — located & value-anchored, never derived; **"jump proven" FORBIDDEN** |
| `[H-STIFF]` `K_eff=Υ/D` | L1 link | **HYPOTHESIS** | untouched — separate bench check |

**One-line frame.** V4 fits the true Weber–Minnhagen finite-size FORM (free amplitude, bootstrap CI) of the
renormalized stiffness `[RENORM-Υ]` across a ladder to `L=256`, and asks whether its `L→∞` value `g_∞`
carries `2/π` inside its 95% CI — with `2/π` appearing ONLY in that final comparison and an INDEPENDENT
`η(β_c)→1/4` corroborating. CONFIRM the value on OUR object, place it elsewhere (XY-class alarm), or fail
honestly. **The value theorem (T7/F1) stays OPEN; this is its sharpest numerical anchor, not its proof.**

---

*Sources (file:line, load-bearing): `experiments/ep_kuramoto/helicity_v3.py` (`run_helicity_cell_v3`,
`estimator_from_moments`, `anneal_from_order`, `adjudicate_jump_v3`, the Υ-stationarity censor — imported
verbatim) · `helicity_v3_results.json` (`jump_verdict`: `beta_c_WM=1.1090`, `g_inf_at_betaWM=0.6676`,
per-L `g` band `0.672–0.684`) · `docs/HELICITY_V3_PREREG_2026-07-05.md §0,§2` (three couplings; WM FSS form)
· `docs/ITEM4_RESIDUAL_CONJECTURE_2026-07-07.md:87,106–123,300–339` (T7/Conjecture F1 RIGOROUS-OPEN; the
`β_c Υ_R = 2/π ⟺ η(β_c)=1/4` identity at :113) · `docs/ITEM4_RIGOROUS_STATUS_2026-07-07.md` ([V-JUMP]/
[V-TRANSFER]) · `docs/L1_STIFFNESS_SCALING_PREREG_2026-07-07.md` (bare↔renormalized dressing). IMPORTS:
`K_BKT = 2/π` (Nelson–Kosterlitz universal jump value, `[UNIV-2/π]`); `β_c^latt = 1.12` (Hasenbusch 2005,
`[BARE-K]`); `η(β_c)=1/4` (NK, `[η-CORR]` target); WM finite-size form (Weber–Minnhagen 1988 *PRB* **37**).*
