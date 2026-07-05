# THE L1 LEMMA — FROZEN PRE-REGISTRATION: does Υ = K_eff_all·(1 − x_sw − x_vortex) + O(higher) hold, with two terms PREDICTED in advance (x_sw, x_core); x_para EMPIRICAL-ANCHORED (its size-scaling is the tested prediction)? (2026-07-05)

**STATUS: THEORY (§0-2, labeled per claim) + FROZEN PRE-REGISTRATION (§3-7, never edited below the freeze
line after this commit). NO VERDICT RUN in this document — the test is registered, not executed. A
machinery SMOKE (§8) was run: the deterministic frozen-profile predictions reproduce the frozen table, the
rig reproduces the scha `ρ_aa` import-faithfully, the flat control recovers `x_sw`, and the adjudicator
mechanically returns a token. The verdict grid is GATED (twice): on THIS file AND the rig being
git-committed clean BEFORE launch (`l1_lemma_check.py:prereg_committed` refuses `--run` until then), and
the run requires `--confirm-verdict`.**

**This is NOT a rescue of `L1_DIRECT_CHECK_PREREG_2026-07-05.md`.** That prereg's token
`H-STIFF-VIOLATED` (`l1_direct_check_results.json:259`; `ρ_ANNEAL=0.9752` vs a band centered on `ρ=1`)
STANDS in the record. This is a NEW prereg for a NEW object: the QUANTITATIVE L1-LEMMA
(`L1_LEMMA_2026-07-05.md`), whose band is centered on the PREDICTION `1 − x_sw − x_vortex − x_para`, not on
`1`. The bare hypothesis was falsified; the lemma is the corrected identity that must now be tested on its
own terms. **CANON status of L1 is unchanged: E1(L1) stays HYPOTHESIS** (`CANON_LOCK_2026-07-05.md:66`).

**Label discipline** (house style): STANDARD / DERIVED / EMPIRICAL / IMPORTED / DESIGN-CHOICE /
CONJECTURAL / **HYPOTHESIS**. Never round up. A NULL is a result. **SAME-VALUE-WRONG-OBJECT discipline**
(`CANON_LOCK_2026-07-05.md:76-77`): the three couplings that all approach `2/π` cold are kept distinct
(`l1_lemma_check.py:16-33`). **DISCIPLINE (T1):** a correction TERM is PREDICTED (value + L-scaling stated
in §2 BELOW, frozen) — never fitted post-hoc; `x_para` (the least-derived term) is labelled CONJECTURAL and
its uncertainty is folded into the band, not hidden.

---

## 0. What this document establishes

1. **[the lemma under test]** `L1_LEMMA_2026-07-05.md §0`:
   `Υ(frozen CLR state) = K_eff_all·(1 − x_sw(D) − x_vortex(core)) + O(higher)`. The claim is that the
   three DERIVED terms `x_sw`, `x_vortex(core)`, `x_para` (the named `O(higher)` at cold-D) EXHAUST the
   bare↔renormalized gap — no unexplained residual survives. The old prereg's bare `ρ=1` was the wrong
   object (surviving-bond mean, mismatched denominator); this measures `ρ = Υ_meas/K_eff_all` against the
   prediction-centered band.

2. **[what each term contributes]** `x_sw = D/(4K)` (spin-wave, flat-control validated); `x_vortex(core) =
   1 − diamag0/K_eff_all` (deterministic-profile geometric deficit, `A·ln(L/2)/L²`); `x_para` (SCHA-missed
   vortex paramagnetic soft-mode, anchored `C·ln(L/2)/L²`). All values are frozen in §2.

### 0.1 SAME-VALUE-WRONG-OBJECT LEDGER (mandatory, up front)

| tag | object | in the rig | what it is in BKT physics |
|---|---|---|---|
| **[BARE]** | un-dressed drive `(r/2)cosΔθ*` | `scha_check.py:four_objects` `BARE` | bare geometric coupling ("J" of SCHA) |
| **[K_eff_all]** | mean CLR field over the helicity's OWN (alive-x) bond set | `obj["K_CLR"]` (`= 2.086` at L=32) | the apples-to-apples operating coupling the α proof plugs into `F(R)` |
| **[Υ_meas]** | measured helicity of the SAME frozen state, alive-x, `/n_alive_x` | `measure_helicity_aa → K_R_aa` | the renormalized stiffness the NK jump `2/π` is about |

**Ratio under test: `ρ := Υ_meas/K_eff_all`. The lemma predicts `ρ = 1 − x_sw − x_vortex(core) − x_para`
(NOT `ρ=1`).**

---

## 1. THEORY — what a prediction-centered band tests (labeled per claim)

**[DERIVED, `L1_LEMMA_2026-07-05.md §2-4`]** Using `K_eff_all` (same bond set as the numerator) removes the
denominator mismatch the old prereg carried as a "floor" (`L1_DIRECT_CHECK_PREREG_2026-07-05.md:240-243`).
The remaining gap `1 − ρ` decomposes into `x_sw` (spin-wave, `D`-dependent), `x_vortex(core)` (geometric,
`D`-independent, deterministic), and `x_para` (vortex soft-mode, `D`-dependent, SCHA-missed). Each is
independently measurable (§4): `x_sw` by the flat vortex-free control, `x_vortex(core)` by the `D=0`
diamagnetic sum, `x_para` by the vortex paramagnetic term. **The lemma is FALSIFIED if the assembled
prediction misses `ρ`, or if any term fails its independent check — i.e. if a residual survives beyond the
three named terms.**

**Why the arms discriminate:** CONSOLIDATE (`D=0`) → `ρ = 1 − x_vortex(core)` exactly (tests the L-scaling
of the geometric term); ANNEAL (`D=0.05`) → the full three-term prediction (the decisive arm); NOISE
(`D=1.5`) → the vortex UNBINDS (`wind_p→0`), the lemma's object is destroyed, `ρ` departs BY DESIGN (not a
lemma test, an object-specificity control); CONTROL (frozen-J thermal β=2/π) → `ρ≈0` (estimator reads full
renormalization).

---

## 2. THE FROZEN PREDICTIONS — values + L-scaling, stated BEFORE the run (`l1_lemma_check.py`)

**These numbers are frozen. `x_vortex(core)` and `K_eff_all` are EXACT deterministic properties of the
imprinted profile (no RNG; recomputed and asserted at runtime as a receipt). `x_sw` is `D/(4K_eff_all)`.
`x_para` is the anchored `C·ln(L/2)/L²` (`C_PARA=4.6553`, fixing the scha L=32 aa anchor `0.01261`).**

| L | `K_eff_all` | `x_sw(0.05)` | **`x_vortex(core)`** | `A=x_v·L²/ln(L/2)` | **`x_para(0.05)`** |
|---|---|---|---|---|---|
| 16 | 2.04168 | 0.006122 | **0.015559** | 1.9155 | **0.03781** |
| 24 | 2.07247 | 0.006031 | **0.008844** | 2.0500 | **0.02008** |
| 32 | 2.08646 | 0.005991 | **0.005781** | 2.1351 | **0.01261** |
| 48 | 2.09859 | 0.005956 | **0.003091** | 2.2411 | **0.00642** |

**Assembled predicted ρ per arm (the band centers on these, `l1_lemma_check.py:rho_pred`):**

| L | `ρ_CONSOLIDATE` (=1−x_vortex) | `ρ_ANNEAL` (=1−x_sw−x_vortex−x_para) | ANNEAL band ± | CONSOLIDATE band ± |
|---|---|---|---|---|
| 16 | **0.98444** | **0.94050** | 0.01860 | 0.003 |
| 24 | **0.99116** | **0.96504** | 0.00833 | 0.003 |
| 32 | **0.99422** | **0.97562** | 0.00600 | 0.003 |
| 48 | **0.99691** | **0.98453** | 0.00682 | 0.003 |

The bare hypothesis `ρ=1` is OUTSIDE every ANNEAL band (e.g. L=32 `[0.9696, 0.9816]`), so the band
discriminates lemma-vs-bare-hypothesis at every size.

---

<a name="freeze-line"></a>
## ════════ FREEZE LINE — nothing below is edited after the git-commit of this file ════════

## 3. THE RIG (`experiments/ep_kuramoto/l1_lemma_check.py`) — DELIBERATE NON-FORK

Imports `build_frozen_vortex`, `R0`, the Langevin sampler, geometry and the git gate from
`l1_direct_check.py`; the apples-to-apples helicity (`measure_helicity_aa`), the four SCHA objects
(`four_objects`), and the flat control (`measure_flat_control`) from `scha_check.py`. The ONLY additions
are (a) the per-arm PREDICTED ρ with the correction terms applied (`rho_pred`), (b) the per-term
independent checks, and (c) the L-scaling of `x_vortex(core)` / `x_para`. Cross-checked to REPRODUCE the
scha `ρ_aa` (§8 smoke 3, import-faithful).

## 4. THE MEASUREMENT — each x-term checked INDEPENDENTLY (not just the product)

- **`K_eff_all`** = `four_objects[K_CLR]` = mean alive-x `K*` (the helicity's own bond set).
- **`Υ_meas`, `ρ`** = `measure_helicity_aa → K_R_aa / K_eff_all` (apples-to-apples, alive-x, `/n_alive_x`;
  G2: single short relaxation at `D_eval`, `K` FROZEN; G5 split-half stationarity in the imported estimator).
- **`x_sw` (independent)** = `1 − flat_rho` from the vortex-free uniform-`K` control (`measure_flat_control`).
  Check: `|x_sw_meas − D/(4K_eff_all)| ≤ 0.002` (`TERM_TOL_XSW`).
- **`x_vortex(core)` (independent)** = `1 − ρ_CONSOLIDATE` (the `D=0` diamagnetic deficit). Check:
  `|x_vortex_meas − PRED_XVORTEX[L]| ≤ 0.0015` (`TERM_TOL_XVORTEX`); FORM: `A(L) ∈ [1.90, 2.30]` all L.
- **`x_para` (independent)** = `param_aa/K_eff_all` (the vortex paramagnetic soft-mode). Check:
  `|x_para_meas − C·ln(L/2)/L²| ≤ 0.008` (`TERM_TOL_XPARA`; loose — `x_para` is CONJECTURAL).

## 5. FROZEN adjudication thresholds (`l1_lemma_check.py:BAND_FLOOR ...`) — the both-way falsifier

| symbol | value | meaning |
|---|---|---|
| `CONSOL_BAND` | 0.003 | CONSOLIDATE band `|ρ_C − (1−x_vortex)| ≤ 0.003` (deterministic; covers numerics) |
| `BAND_FLOOR` | 0.006 | ANNEAL band floor (x_sw slack + x_vortex numerics + seed scatter) |
| ANNEAL half-width | `BAND_FLOOR + x_para_spread(L)` | wider where `x_para` is least constrained (L=16); tight L≥24 |
| `TERM_TOL_XSW` | 0.002 | independent `x_sw` check tolerance |
| `TERM_TOL_XVORTEX` | 0.0015 | independent `x_vortex(core)` check tolerance |
| `TERM_TOL_XPARA` | 0.008 | independent `x_para` check tolerance (loose; CONJECTURAL term) |
| `NOISE_BREAK_MAX` | 0.85 | `ρ_NOISE ≤ 0.85` ⇒ vortex unbinds (object destroyed) |
| `CONTROL_RENORM_MAX` | 0.80 | `ρ_control ≤ 0.80` ⇒ estimator DETECTS renormalization |

## 6. THE FROZEN BOTH-WAY TOKENS (frozen BEFORE any run — `adjudicate`)

Aggregate over `SEEDS = {201,202,203}`, sizes `L ∈ {16,24,32,48}`.

| token | condition | reading |
|---|---|---|
| **L1-LEMMA-VERIFIED** | `ρ` in the prediction-centered band in BOTH cold arms at ALL sizes ∧ every x-term passes its independent check ∧ NOISE breaks (`ρ_N≤0.85`) ∧ control renormalizes (`ρ_C≤0.80`) | The bare↔renormalized gap IS the sum of the derived terms `x_sw + x_vortex(core) + x_para`. **H-STIFF's `ρ≠1` is now EXPLAINED and QUANTIFIED, not violated.** The α part-(iii) `K_eff = renormalized-Υ` identification holds as a CORRECTED IDENTITY, not a bare equality. |
| **L1-LEMMA-VIOLATED** | `¬band_ok ∨ ¬terms_ok` | `ρ` misses the prediction-centered band, or an x-term fails its independent check: an UNEXPLAINED residual survives beyond the three named terms. **The lemma is INCOMPLETE — a term is missing or mis-derived.** Said plainly. A NULL is a result. |
| **UNRESOLVED** | otherwise | bands + terms OK but the object/control criteria are not both met (`noise_breaks`, `control_renormalizes` — recorded). |

**Interpretation guard (frozen):** a VERIFIED token licenses only "the derived terms EXHAUST the gap to
within the band across `L∈{16,24,32,48}`." It does NOT promote `x_para` to first-principles-derived (its
link to the KT `4π³y²` screening stays the open frontier, `CLR_SCHA_RENORMALIZATION_2026-07-05.md:314`),
does NOT locate the NK jump at `2/π` (Column B / v3), and does NOT bleed `2/π`-universality into
α-universality (`ALPHA_2PI_ROLE_AUDIT_2026-07-05.md:62-64`). A VIOLATED token is a genuine NULL for the
lemma and is reported as such.

## 7. GATE (twice) — how the verdict is licensed

1. This file + `experiments/ep_kuramoto/l1_lemma_check.py` git-committed clean BEFORE launch
   (`prereg_committed`; verified with `git ls-files` + `git diff HEAD` on BOTH paths).
2. `--run --confirm-verdict`. Missing either ⇒ `sys.exit(2)` with no rows.

---

## 8. SMOKE (machinery only — NOT the verdict; `l1_lemma_check_results_smoke.json`)

Run `python3 l1_lemma_check.py --smoke` (1.3 s). **ALL machinery checks PASS:**

1. **DETERMINISTIC predictions** — recomputed `x_vortex(core)` at L∈{16,24,32,48} matches the frozen §2
   table to `<1e-4`; the form `A(L) = x_vortex·L²/ln(L/2) ∈ [1.90, 2.30]` at all sizes (1.92 → 2.24).
   **PASS.**
2. **Frozen per-arm PREDICTION table** — §2 reproduced (the band centers on these). **PASS.**
3. **REPRODUCE scha `ρ_aa`** (L=32 seed201, short budget) — CONSOLIDATE `0.9942` (`= 1 − x_vortex(det)`
   exactly), ANNEAL `0.9769` (short-budget; scha full-budget = `0.9761`), `x_para_meas = 0.01169` vs pred
   `0.01261`. Import-faithful. **PASS.**
4. **FLAT control isolates `x_sw`** (L=16 short) — `1 − flat_rho = 0.00636` vs `D/(4K) = 0.00612`. **PASS.**
5. **Adjudicator returns a token** — mechanically returns `L1-LEMMA-VERIFIED` on the tiny-L short-budget
   numbers (NOT a verdict). **PASS.**
6. **Gate CLOSED** — `prereg_committed=False` (this file not yet committed). Correct. **PASS.**

**PREDICTED-vs-SMOKE spot table (L=32, short budget — NOT the verdict):**

| quantity | predicted | smoke | note |
|---|---|---|---|
| `ρ_CONSOLIDATE` | 0.99422 | 0.9942 | = `1 − x_vortex(det)` exactly (deterministic) |
| `ρ_ANNEAL` | 0.97562 | 0.9769 | short-budget; in band `[0.9696, 0.9816]` (scha full = 0.9761) |
| `x_sw` (L=16 flat) | 0.00612 | 0.00636 | short-budget tol 0.004 |
| `x_para` (ANNEAL) | 0.01261 | 0.01169 | short-budget; tol 0.008 |

**Runtime projection** (`project_runtime`, micro-benchmark × frozen verdict budget): **1.89 min**
(`sec/step(L=32) ≈ 4.2e-5`; 3 seeds; L∈{16,24,32,48}; ANNEAL+NOISE dynamic per seed, CONSOLIDATE D=0 free,
flat + control seed0) — well under the 10-min target.

**LAUNCH COMMAND** (after git-committing this prereg + the rig):
```
cd foundation/experiments/ep_kuramoto
python3 l1_lemma_check.py --run --confirm-verdict
```
Projected runtime: **< 2 min** (target < 10 min). Output: `l1_lemma_check_results.json` + a frozen
`PRIMARY_TOKEN` (L1-LEMMA-VERIFIED / L1-LEMMA-VIOLATED / UNRESOLVED) + the per-term independent-check table.

---

*Sources (file:line, load-bearing): `foundation/docs/L1_LEMMA_2026-07-05.md` (the lemma + per-term
derivation) · `foundation/docs/L1_DIRECT_CHECK_PREREG_2026-07-05.md:240-243,259` (the VIOLATED token that
STANDS; the pre-disclosed floor) · `foundation/docs/CLR_SCHA_RENORMALIZATION_2026-07-05.md:85-91,213,221-245,314`
(SCHA misses vortices; vortex_ΔP; floor NOT the miss; the y² frontier) ·
`foundation/docs/L1_STIFFNESS_SCOPING_2026-07-05.md:48-64,122-138` (`x_sw=D/(4K)`; operating-D dressing) ·
`foundation/docs/CANON_LOCK_2026-07-05.md:66,76-77` (E1(L1) HYPOTHESIS; same-value-wrong-object guard) ·
`foundation/docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md:62-64` (universality guard) ·
`foundation/experiments/ep_kuramoto/l1_lemma_check.py` (this rig), `l1_direct_check.py:200-271`
(deterministic construction), `scha_check.py:110-138,201-304` (four objects, aa helicity, flat control) ·
`l1_direct_check_results.json:size_robustness` (committed FSS anchor), `l1_lemma_check_results_smoke.json`
(this smoke). IMPORTS carried: `r*=5.905`; `K_BKT=2/π` (NK jump); BZ integral `½`. NO lake, NO Lean node
touched. This document changes no CANON tier.*

---
**REFEREE CAVEATS (pre-gate, 2026-07-05):** x_para is EMPIRICAL-ANCHORED (fitted at bench sizes),
not derived — the prereg's genuine predictions are x_sw and x_core plus x_para's SIZE-SCALING at
the fresh L=48 arm (an anchored constant cannot fit a size trend). The ANNEAL L=16 band includes
the x_para_spread (ln-vs-1/L² ambiguity, ±0.0126) — disclosed, not silent. Verdict tokens read
accordingly: L1-LEMMA-VERIFIED means the two derived terms + the anchored term's scaling all hold.
