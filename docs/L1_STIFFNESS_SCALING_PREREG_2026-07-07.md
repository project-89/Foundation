# THE L1 STIFFNESS-SCALING TEST — FROZEN PRE-REGISTRATION: does x_para(L) follow the DERIVED `ln(L/2)/L²` law across a size ladder, i.e. is x_para PREDICTED (not just anchored)? (2026-07-07)

**STATUS: THEORY (§0-2, labeled per claim) + FROZEN PRE-REGISTRATION (§3-7, never edited below the freeze
line after this commit). NO VERDICT RUN in this document — the test is registered, not executed. A machinery
SMOKE (§8) was run: the single-size measurement reproduces the L1-lemma numbers, the multi-size loop extracts
`x_para(L)` per size, and the scaling adjudicator fires the correct both-way token on synthetic laws. The
verdict is GATED (twice): on THIS file AND the rig being git-committed clean BEFORE launch
(`l1_stiffness_scaling.py:prereg_committed` refuses `--run` until then), and the run requires
`--confirm-verdict`. It PROVES nothing kernel-side. CANON status of L1 is unchanged: E1(L1) stays HYPOTHESIS
(`CANON_LOCK_2026-07-05.md:66`); `2/π` stays IMPORTED.**

**Why this is the cheapest closable piece of the 2/π ledger.** The `2/π` value is essentially closed
(`TWO_OVER_PI_DERIVATION_2026-07-06.md`: the balance `F=0⟺K=2/π` is KERNEL, the `2` is codim-2
KERNEL/dimension-independent, the `π` is the DERIVED+NUMERIC angular integral). The one bench-level residual
on the L1 span is that the L1-lemma's `Υ = K_eff_all·(1 − x_sw − x_vortex − x_para)` carries ONE
EMPIRICAL-ANCHORED term: `x_para`, the SCHA-missed vortex paramagnetic soft-mode. Its FORM `C·ln(L/2)/L²` is
DERIVED (`L1_LEMMA_2026-07-05.md §4.2`), but its coefficient `C_PARA=4.6553` is fixed by a SINGLE size (the
scha L=32 aa anchor `x_para(32)=0.01261`). **A single-anchored constant is a fit, not a prediction.** The
ONLY way `x_para` becomes PREDICTED is its SIZE-SCALING: measure it INDEPENDENTLY at a ladder of sizes and
test whether the DERIVED shape holds without re-anchoring at each size. This rig does exactly that, reusing
`l1_lemma_check.py` verbatim.

**Label discipline** (house style): STANDARD / DERIVED / EMPIRICAL / IMPORTED / DESIGN-CHOICE / CONJECTURAL /
**HYPOTHESIS**. Never round up. A NULL is a result. **ANTI-SMUGGLING (the program's rule):** no step of this
test assumes `2/π` or the continuum vortex form it feeds — it tests only the SIZE-SCALING of an already-named
correction term of a DECOMPOSITION. **SAME-VALUE-WRONG-OBJECT discipline** (`CANON_LOCK_2026-07-05.md:76-77`):
the measured object is `x_para := param_aa/K_eff_all` (the vortex paramagnetic soft-mode), kept distinct from
`x_vortex(core)` (the geometric diamagnetic deficit) and `x_sw` (spin-wave dressing).

---

## 0. What this document establishes

1. **[the object under test]** `x_para(L) := param_aa(L)/K_eff_all(L)` measured at the cold ANNEAL point
   `D=0.05` (`x_para(D=0)=0` EXACTLY, so ANNEAL is the correct read point). This is the SAME estimator the
   L1 lemma uses at L=32 (`l1_lemma_check.py:measure_arm → x_para_measured`), now swept across a ladder.

2. **[the frozen prediction]** The DERIVED form `x_para(L) = C·ln(L/2)/L²` (`L1_LEMMA_2026-07-05.md §4.2`:
   the vortex-pair log over `L²` bonds, the SAME family as `x_vortex(core)`). The test is whether the
   MEASURED `x_para(L)` follows this SHAPE across the ladder **without re-anchoring at each size**.

3. **[what CONFIRMED buys and does not buy]** CONFIRMED means the SHAPE — not just the one anchor point — is
   right, so `x_para`'s size-scaling is PREDICTED and the L1 link `[H-STIFF]` closes to DERIVED-form. It does
   NOT derive the COEFFICIENT `C_PARA` from first principles (that stays anchored; its link to the KT `4π³y²`
   screening remains the open frontier, `CLR_SCHA_RENORMALIZATION_2026-07-05.md:314`), does NOT locate the NK
   jump at `2/π` (Column B / v3), and does NOT bleed `2/π`-universality into α-universality
   (`ALPHA_2PI_ROLE_AUDIT_2026-07-05.md:62-64`).

### 0.1 SAME-VALUE-WRONG-OBJECT LEDGER (the three x-terms kept distinct)

| tag | object | in the rig | tier |
|---|---|---|---|
| **[x_sw]** | spin-wave Debye–Waller dressing `D/(4K)` | `1 − flat_rho` (vortex-free control) | DERIVED + STANDARD |
| **[x_vortex(core)]** | geometric diamagnetic deficit `1 − diamag0/K_eff_all` | `1 − ρ_CONSOLIDATE` (deterministic) | DERIVED-form / exact-from-profile |
| **[x_para]** | vortex paramagnetic soft-mode `param_aa/K_eff_all` (SCHA-missed) | `measure_arm('ANNEAL')['x_para_measured']` | **EMPIRICAL-ANCHORED → tested here** |

---

## 1. THEORY — why the SIZE-SCALING (not a point value) is the discriminating test (labeled per claim)

**[DERIVED, `L1_LEMMA_2026-07-05.md §3.2, §4.2`]** Away from a vortex core at distance `r`, `Δθ* ~ a/r`, so
the paramagnetic soft-mode density falls as `~1/r²`; summed over an annulus (`~2πr dr/a²` bonds) with the
v/av pair at separation `d = L/2`, the diamagnetic/paramagnetic vortex sum acquires a leading vortex-pair log
`~ln(L/2)`, over `~L²` x-bonds — hence `x_para(L) ≈ C·ln(L/2)/L²`, the SAME `ln(L/2)/L²` family the geometric
`x_vortex(core)` term follows (`A·ln(L/2)/L²`, `A≈2.1`, form-verified `A(L)∈[1.90,2.30]` across
`L∈{16,24,32,48}`). **The FORM is DERIVED; only the coefficient `C_PARA=4.6553` is EMPIRICAL-ANCHORED (one
size).**

**Why one anchor cannot be a prediction, but the ladder can.** At a single size, `C_PARA` is a free scale —
it can absorb any value of `x_para(32)`. Across a ladder, the SHAPE is over-determined: a one-parameter
amplitude cannot simultaneously fit six independent `x_para(L)` unless the `ln(L/2)/L²` shape is genuinely
right. So the SHAPE (not the scale) is the falsifiable content. Two anchor-free signatures test it:

- **(sig-1) compensated `B(L) := x_para_meas(L)·L²/ln(L/2)` is CONSTANT across `L`.** This is exactly how
  `x_vortex`'s form is checked (`l1_lemma_check.py:XVORTEX_FORM_A_LO/HI`). It tests the LOG too: a pure `1/L²`
  (no log) makes `B = C/ln(L/2)` DECREASE ~2× over the ladder; a constant `x_para` makes `B ∝ L²/ln(L/2)`
  EXPLODE upward ~14×.
- **(sig-2) the free log-log slope `p_fit ≈ −1.61`** (the DERIVED form's effective slope over `{12..64}`;
  NOT `−2` — the `ln(L/2)` numerator lifts it, computed §2). A flat `x_para` gives `~0`.

**Finite-L drift is EXPECTED and does not break the test.** The subleading core-cutoff correction makes the
compensated coefficient drift mildly UPWARD with `L` (`x_vortex`'s `A: 1.92→2.24`, `+17%` over `{16..48}`).
So a true DERIVED `x_para` has `B` flat-or-rising (`s_B ≥ 0`), comfortably inside the CONFIRMED cut `s_B ≥
−0.20`; a pure `1/L²` has `s_B ≈ −0.39`, outside it.

---

## 2. THE FROZEN PREDICTIONS — values + statistics, stated BEFORE the run (`l1_stiffness_scaling.py`)

**These numbers are frozen. The ladder is `L ∈ {12,16,24,32,48,64}` (L=8 EXCLUDED: cores cramped —
`alive_frac=0.86`, `x_para~0.10` non-perturbative, `ln/L²` far from asymptote, slope `8→12 = −1.37`). Seeds
`{201,202,203,204,205}`. The anchor `C_PARA=4.6553` supplies the REFERENCE table only; the ADJUDICATION is
anchor-FREE.**

| L | `x_para_pred = C_PARA·ln(L/2)/L²` | `B = x·L²/ln(L/2)` (by construction) | effective local slope |
|---|---|---|---|
| 12 | 0.057925 | 4.6553 | — |
| 16 | 0.037814 | 4.6553 | −1.482 (12→16) |
| 24 | 0.020083 | 4.6553 | −1.561 (16→24) |
| 32 | 0.012605 (anchor) | 4.6553 | −1.619 (24→32) |
| 48 | 0.006421 | 4.6553 | −1.663 (32→48) |
| 64 | 0.003939 | 4.6553 | −1.699 (48→64) |

**DERIVED-form global log-log slope over the ladder = `−1.6085`** (OLS of `ln f` vs `ln L`; frozen reference
`P_DERIVED_REF = −1.609`, `l1_stiffness_scaling.py:P_DERIVED_REF`). Competing laws (anchored at L=32):
pure `1/L²` (no log) → slope `−2.0`, `s_B = −0.394`, `B_spread = 0.672`; constant → slope `0.0`, `s_B =
+1.376`, `B_spread = 2.437`; steeper `L^−2.5` → slope `−2.5`, `s_B = −0.855`, `B_spread = 1.475`.

**Monte-Carlo calibration of the cuts (pre-registered robustness receipt, `l1_stiffness_scaling.py` MC design
reproduced by the orchestrator).** At a realistic 6% per-point SEM (5-seed full budget): TRUE-DERIVED (flat or
with the `+17%`-style upward drift) → **100% CONFIRMED**; TRUE pure-`1/L²` → **100% WRONG-LAW**; TRUE constant
→ **100% NO-SCALING**; TRUE `L^−2.5` → **100% WRONG-LAW**. Even at a pessimistic 12% SEM: DERIVED → 97.9%
CONFIRMED, pure-`1/L²` → 98.9% WRONG-LAW. The cuts separate the hypotheses cleanly.

---

<a name="freeze-line"></a>
## ════════ FREEZE LINE — nothing below is edited after the git-commit of this file ════════

## 3. THE RIG (`experiments/ep_kuramoto/l1_stiffness_scaling.py`) — DELIBERATE NON-FORK

Imports `measure_arm` (the per-arm apples-to-apples helicity + `x_para_measured` extractor), `x_para_pred`,
`C_PARA`, `ARM_D`, and the measurement budgets from `l1_lemma_check.py`; uses `build_frozen_vortex`
(`l1_direct_check.py`) and `four_objects` / `measure_flat_control` (`scha_check.py`) exactly as
`l1_lemma_check` does. **The ONLY additions are (a) the L-ladder loop, (b) three frozen scaling statistics
(`loglog_slope`, `sB_normalized`, `B_spread`), and (c) the both-way token (`adjudicate`).** The single-size
measurement reproduces the L1-lemma numbers (§8 smoke [2], import-faithful).

## 4. THE MEASUREMENT — `x_para(L)` per size, two independent routes

- **PRIMARY (direct)** `x_para_meas(L) = param_aa/K_eff_all` at ANNEAL (`measure_arm(...,'ANNEAL')`), averaged
  over 5 seeds → `x_para_mean(L) ± SEM(L)`. This is the object the adjudicator tests.
- **SECONDARY (FSS cross-check, REPORTED not adjudicated)** `x_para_FSS(L) = (ρ_C − ρ_A) − x_sw`, using
  `ρ_C` (CONSOLIDATE, `D=0`, free/deterministic), `ρ_A` (ANNEAL), and `x_sw = 1 − flat_rho` (vortex-free
  control) — the denominator and core-deficit cancel between the two arms (`L1_LEMMA_2026-07-05.md §4.2`).
  The two routes agreeing is a consistency receipt, reported alongside.

## 5. THE FROZEN SCALING STATISTICS + CUTS (`l1_stiffness_scaling.py`) — the both-way falsifier

| symbol | value | meaning |
|---|---|---|
| `p_fit` | (measured) | free log-log exponent, `1/SEM²`-weighted OLS of `ln x_para` vs `ln L` |
| `s_B` | (measured) | normalized OLS slope of `B(L)=x_para·L²/ln(L/2)` vs `ln(L/2)`, ÷ mean(B) |
| `B_spread` | (measured) | `(max B − min B)/mean B` |
| `P_MIN_SCALE` | **0.80** | `|p_fit| ≥ 0.80` ⇒ x_para SCALES (else NO-SCALING). DERIVED `|p|=1.61` |
| `SB_MIN` | **−0.20** | `s_B ≥ −0.20` ⇒ the `ln(L/2)` log is present (not pure `1/L²`, whose `s_B=−0.39`) |
| `SPREAD_MAX` | **0.60** | `B_spread ≤ 0.60` ⇒ no constant-style explosion (const `B_spread=2.44`) |

## 6. THE FROZEN BOTH-WAY TOKENS (frozen BEFORE any run — `adjudicate`)

Aggregate over `SEEDS={201..205}`, ladder `L∈{12,16,24,32,48,64}`.

| token | condition | reading |
|---|---|---|
| **L1-SCALING-CONFIRMED** | `|p_fit| ≥ 0.80` ∧ `s_B ≥ −0.20` ∧ `B_spread ≤ 0.60` | x_para SCALES and follows the DERIVED `ln(L/2)/L²` FORM: `B` neither decreases (the vortex-pair LOG is present, ruling out pure `1/L²`) nor explodes (ruling out a constant). **The SHAPE — not just one anchor point — is right ⇒ x_para's size-scaling is PREDICTED, not fitted ⇒ the last EMPIRICAL-ANCHORED term of `[H-STIFF]` closes to DERIVED-form.** (Coefficient `C_PARA` stays anchored.) |
| **L1-SCALING-WRONG-LAW** | `|p_fit| ≥ 0.80` ∧ (`s_B < −0.20` ∨ `B_spread > 0.60`) | x_para SCALES but NOT as `ln(L/2)/L²`: the log is weaker/absent (`~1/L²`) or the form is not a clean single power. **The L1-LEMMA decomposition is INCOMPLETE — a term is missing or the log is mis-derived.** Report the empirical exponent `p_fit`. A NULL is a result. |
| **L1-NO-SCALING** | `|p_fit| < 0.80` | x_para does not resolve a size trend (`~const`/noise). **Still FITTED; the link stays EMPIRICAL-ANCHORED.** A NULL is a result. |

**Interpretation guard (frozen):** a CONFIRMED token licenses only "the DERIVED `ln(L/2)/L²` SHAPE of
`x_para` holds across `L∈{12..64}`." It does NOT derive `C_PARA` from first principles, does NOT locate the
NK jump at `2/π`, and does NOT bleed `2/π` into α-universality. A WRONG-LAW or NO-SCALING token is a genuine
NULL and is reported as such.

## 7. GATE (twice) — how the verdict is licensed

1. This file + `experiments/ep_kuramoto/l1_stiffness_scaling.py` git-committed clean BEFORE launch
   (`prereg_committed`; verified with `git ls-files` + `git diff HEAD` on BOTH paths).
2. `--run --confirm-verdict`. Missing either ⇒ `sys.exit(2)` with no rows.

---

## 8. SMOKE (machinery only — NOT the verdict; `l1_stiffness_scaling_results_smoke.json`)

Run `python3 l1_stiffness_scaling.py --smoke` (3.4 s). **ALL machinery checks PASS:**

1. **FROZEN reference table** — `x_para_pred` and `B` reproduced; DERIVED-form log-log slope recomputed
   `−1.6085` (matches frozen ref `−1.609`). **PASS.**
2. **SINGLE-SIZE reproduces the L1-lemma** (L=32 seed201, short budget) — CONSOLIDATE `ρ_aa=0.9942` = `1 −
   x_vortex(det)` to 4 digits; ANNEAL `ρ_aa=0.9769`, `x_para_meas=0.01169` vs pred `0.01260`. Import-faithful.
   **PASS.**
3. **MULTI-SIZE loop runs tiny** (`{16,32}` × 2 seeds, short budget) — a finite `x_para(L)` extracted per
   size (`L=16: 0.04282±0.00021`; `L=32: 0.01157±0.00011`). **PASS.**
4. **SYNTHETIC adjudicator fires correctly** — feeding idealized laws returns: DERIVED →
   `L1-SCALING-CONFIRMED` (`p=−1.609, s_B=0, spread=0`); pure `1/L²` → `L1-SCALING-WRONG-LAW`
   (`p=−2.000, s_B=−0.394, spread=0.672`); constant → `L1-NO-SCALING` (`p=0`); `L^−2.5` →
   `L1-SCALING-WRONG-LAW` (`p=−2.500`). **PASS.**
5. **Gate CLOSED** — `prereg_committed=False` (this file not yet committed). Correct. **PASS.**

**Runtime projection** (`project_runtime`, micro-benchmark × frozen verdict budget): **2.32 min**
(`sec/step(L=32) ≈ 4.15e-5`; 5 seeds; ladder `{12,16,24,32,48,64}`; ANNEAL per seed + flat control seed0,
CONSOLIDATE `D=0` free) — well under the 10-min target.

**LAUNCH COMMAND** (after git-committing this prereg + the rig):
```
cd foundation/experiments/ep_kuramoto
python3 l1_stiffness_scaling.py --run --confirm-verdict
```
Projected runtime: **~2.3 min** (target < 10 min). Output: `l1_stiffness_scaling_results.json` + a frozen
`PRIMARY_TOKEN` (L1-SCALING-CONFIRMED / L1-SCALING-WRONG-LAW / L1-NO-SCALING), the per-L `x_para` table (direct
+ FSS routes), the three scaling statistics, and a REPORTED (non-adjudicating) reduced-χ² model comparison
(DERIVED `ln/L²` vs pure `1/L²` vs constant).

---

*Sources (file:line, load-bearing): `foundation/docs/L1_LEMMA_2026-07-05.md §3.2,§4.2` (the `ln(L/2)/L²`
form; `x_para` anchored `C·ln(L/2)/L²`, `C_PARA=4.6553`) · `foundation/docs/L1_LEMMA_PREREG_2026-07-05.md:76,
214-218` (x_para EMPIRICAL-ANCHORED; the size-scaling is the genuine prediction) ·
`foundation/docs/TWO_OVER_PI_DERIVATION_2026-07-06.md` (+ 2026-07-07 correction: `2` codim-2 dimension-
independent; the ledger this closes) · `foundation/docs/CLR_SCHA_RENORMALIZATION_2026-07-05.md:314` (the KT
`4π³y²` screening frontier — the coefficient, NOT closed here) ·
`foundation/docs/CANON_LOCK_2026-07-05.md:66,76-77` (E1(L1) HYPOTHESIS; same-value-wrong-object) ·
`foundation/docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md:62-64` (universality guard) ·
`foundation/experiments/ep_kuramoto/l1_stiffness_scaling.py` (this rig) ·
`l1_lemma_check.py:measure_arm,x_para_pred,C_PARA` (reused verbatim), `l1_direct_check.py:200-271`
(deterministic construction), `scha_check.py:110-138,201-304` (four objects, aa helicity, flat control) ·
`l1_stiffness_scaling_results_smoke.json` (this smoke). IMPORTS carried: `r*=5.905`; `K_BKT=2/π` (NK jump,
NOT assumed anywhere in this test); BZ integral `½`. NO lake, NO Lean node touched. This document changes no
CANON tier.*
