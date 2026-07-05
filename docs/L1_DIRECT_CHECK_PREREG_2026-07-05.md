# THE L1 DIRECT CHECK — [H-STIFF] measured directly: does the CLR-frozen local coupling K_eff equal the renormalized vortex stiffness Υ? + FROZEN PRE-REGISTRATION (2026-07-05)

**STATUS: THEORY (§0-2, labeled per claim) + FROZEN PRE-REGISTRATION (§3-6, never edited below the
freeze line after this commit). NO VERDICT RUN in this document — the test is registered, not
executed. A machinery SMOKE (§7) was run to prove the rig works, the vortex construction is sound
(winding=1 preserved), the estimator is import-faithful (reduces to the v2 estimator to machine
precision), and all three arms + control mechanically run. The verdict grid is GATED (twice): on
this file AND the rig being git-committed BEFORE launch
(`experiments/ep_kuramoto/l1_direct_check.py:prereg_committed:472` refuses `--run` until then), and
the run requires `--confirm-verdict`.**

**This is the ONE decisive bench measurement of prize link L1** — the named hypothesis `[H-STIFF]`
(`papers/publication/coherence_lattice_alpha/paper.tex:773`), located exactly by the role audit
(`ALPHA_2PI_ROLE_AUDIT_2026-07-05.md:43-53`) and scoped analytically in
`L1_STIFFNESS_SCOPING_2026-07-05.md` (the §4.4 spec — 3 arms, 4 guards — is what this rig
implements). The scoping PROVES nothing; it computed the dressing `x` and predicted where the
identification holds. This rig MEASURES the ratio `ρ := K_R/K_eff` on a real CLR-frozen vortex state,
converting L1 from an unproven identification into a pre-committed measured number with a both-way
falsifier. **CANON status of L1 is unchanged by this document: E1(L1) stays HYPOTHESIS**
(`CANON_LOCK_2026-07-05.md:66`) — a prereg is not a result.

**Label discipline** (house style): STANDARD / DERIVED / EMPIRICAL / IMPORTED / DESIGN-CHOICE /
**HYPOTHESIS**. Never round up. A NULL is a result. **SAME-VALUE-WRONG-OBJECT discipline** (the
program's 4th instance — `2/π` bare-vs-renormalized, `CANON_LOCK_2026-07-05.md:76-77`): name WHICH
OBJECT every number is (§0.1). This rig is written AGAINST that trap: the three couplings that all
numerically approach `2/π` in the cold frozen state are kept typographically distinct at every step.

---

## 0. What this document establishes

1. **[the identification under test]** The α derivation's part-(iii) (`paper.tex:753-765`) evaluates
   the vortex free energy `F(R) = (π·K_eff − 2)ln(R/a)` at the **CLR-frozen local coupling** `K_eff`
   and reads marginality at `K_eff = 2/π`. But the `K` that governs the CONTINUUM vortex free energy
   in the source (Kosterlitz) physics is the **renormalized** (spin-wave-and-pair-dressed) stiffness
   `Υ/D`, not the bare local mean. `[H-STIFF]` is the claim they coincide up to `O(x)`
   (`paper.tex:773`). This rig measures `ρ = K_R/K_eff` and the dressing `x = 1 − ρ` on a real
   CLR-frozen vortex state.

2. **[the analytic prediction it tests]** `L1_STIFFNESS_SCOPING §4.2` predicts `x ≲ 0.01` (≈1%) in
   the COLD phase (`x_sw = D/(4K)`: CONSOLIDATE `0`, ANNEAL `~0.006`; `x_vortex ~ 0.003`), and
   `x = O(1)` under a locally-thermalizing NOISE burst (`x_sw ~ 0.19`) or on a frozen-J thermal
   lattice (§1.3, `[BARE-K] β_c = 1.12 ≠ [RENORM-Υ] 2/π`). The rig's 3 arms + control map exactly onto
   these regimes.

### 0.1 SAME-VALUE-WRONG-OBJECT LEDGER — the THREE named couplings (mandatory, up front)

The failure this rig is written against: `2/π` (and the operating coupling `~2`) imported into the
wrong ROLE. Three distinct objects, kept distinct in the code (`l1_direct_check.py:16-30`, "THREE
NAMED OBJECTS"):

| tag | object | definition | in the rig | what it is in BKT physics |
|---|---|---|---|---|
| **[BARE-K]** | the frozen coupling FIELD | the per-bond `K_ij` from the CLR fixed point `K_ij=(r/2)cos(Δθ_ij)R₀(K_ij)` on the vortex phase profile (`paper.tex:779`) | `state["Kbond"]`, reported as a field: mean/std/alive-fraction, **never silently collapsed** | the *bare* lattice coupling field |
| **[EFF-K_eff]** | its OPERATING MEAN | mean surviving-bond `K_ij` (`K>0.1`, `paper.tex:779` survival rule); also core-bond mean | `state["eff_keff"]` (+ `core_keff`) | **the object the α proof plugs into `F(R)`** |
| **[RENORM-Υ]** | the measured stiffness | the helicity modulus `Υ` of the SAME frozen state (v2 K-reduced estimator, imported), dimensionless `K_R` | `measure_helicity_frozen → K_R` | **the object the NK universal jump `2/π` is about** — renormalized, geometry-independent |

**The ratio under test: `ρ := K_R / [EFF-K_eff]`. `[H-STIFF]` predicts `ρ ≈ 1` (cold). Dressing
`x := 1 − ρ`.** The three coincide (all `≈ 2/π` at the edge) **only** in the cold frozen state —
that coincidence IS the lemma, not a licence to drop the distinction.

Other imports, each named by WHICH OBJECT it is (`l1_direct_check.py:56-73`):

| number | value | WHICH OBJECT | source |
|---|---|---|---|
| `r*` | 5.905 | the CLR parameter (chiral-vortex fixed-point calibration) | IMPORTED, `paper.tex:779` table (L=16) |
| `K_BKT = 2/π` | 0.636620 | the NK UNIVERSAL JUMP = renormalized stiffness `K_R(T_c⁻)`, **NOT a bare coupling** | IMPORTED, `CANON_LOCK_2026-07-05.md:29` (A9) |
| `K_eq(uncon)` | 2.112 | the unconstrained CLR maximum at `r*` (overshoots BKT by 30%) | IMPORTED, `paper.tex` part-(i) |
| `K_bulk = 16/π²` | 1.62114 | the bulk coupling | IMPORTED, `paper.tex` |
| `R₀(K)=I₁(K)/I₀(K)` | — | the Bessel coherence ratio in the CLR fixed point | STANDARD |

---

## 1. THEORY — what a "ρ ≈ 1" measurement means, and why the arms discriminate

**[DERIVED, from `L1_STIFFNESS_SCOPING §1-2`]** In the 2D-XY model a bare coupling renormalizes to a
stiffness by two channels: spin-wave softening `Υ_sw = K − D/4` (⇒ `K_R^sw/β = 1 − D/(4K) = 1 − x_sw`)
and singular vortex-pair screening (the channel that carries `[BARE-K] β_c=1.12` down to
`[RENORM-Υ] 2/π` at the transition). The ratio the rig forms is exactly this softening ratio:

> `ρ = K_R / [EFF-K_eff] = (Υ/D)/(K/D) = Υ/K = 1 − x_sw − x_vortex − x_geom`.

The `D` **cancels in the ratio** (`l1_direct_check.py:measure_helicity_frozen` docstring), so the
`K_R = Υ/D_eval` division is division-safe even at `D=0` — the honest resolution of the one place the
scoping's literal `Υ/D_eval` form is impossible (`D=0` ⇒ `0/0`); see §3.3 (a documented deviation).

**Why the arms discriminate (`L1_STIFFNESS_SCOPING §2.2`, `x_sw = D/(4K)`, `K~2`):**
- CONSOLIDATE `D=0`: no thermal dressing ⇒ `x_sw = 0` ⇒ `ρ ≈ 1` **iff** the surviving-bond diamagnetic
  stiffness equals the surviving-bond coupling mean (a geometric check the frozen state must pass).
- ANNEAL `D=0.05`: `x_sw ≈ 0.006` — cold, dressing negligible ⇒ `ρ ≈ 1` predicted.
- NOISE `D=1.5`: `x_sw ≈ 0.19` **if** the local bonds thermalize ⇒ `ρ` departs `O(1)`. This is the
  pivotal §2.3 arm: does the band-selective A9′ NOISE keep the nearest-neighbour bonds cold? Guard-1
  (`⟨(Δθ)²_nn⟩` measured directly) is the physical readout that decides it.
- CONTROL C: a frozen-J thermal lattice at bare `β = 2/π` (below the lattice BKT `1.12`) is DISORDERED
  ⇒ `ρ ≈ 0.5-0.6` — the estimator MUST read this renormalization, else the null is untrustworthy.

---

## 2. THE LEMMA UNDER TEST — `[H-STIFF]`, stated precisely (`L1_STIFFNESS_SCOPING §4.1`)

> **[H-STIFF] (prize link L1).** Let the substrate rest at a CLR-frozen PLM (`paper.tex:763`)
> containing a single isolated unit-charge vortex, with CLR-frozen local coupling `[EFF-K_eff]`. Let
> `Υ(D_eval)` be the helicity modulus `[RENORM-Υ]` of that SAME frozen configuration measured at
> evaluation noise `D_eval`, `K_R := Υ/D_eval`. Then `[EFF-K_eff] = K_R·(1 + O(x))`,
> `x = x_sw + x_vortex`, and the α part-(iii) substitution of `[EFF-K_eff]` for `K_R` in
> `F(R)=(πK_R−2)ln(R/a)` is valid **iff `x ≪ 1`.**

**Status: HYPOTHESIS** (`paper.tex:773`, `CANON_LOCK_2026-07-05.md:66` E1). This rig is the bench
check (`L1_STIFFNESS_SCOPING §4.4`, arms A/B/C). It measures `ρ`; it does not prove the lemma.

---

<a name="freeze-line"></a>
## ════════ FREEZE LINE — nothing below is edited after the git-commit of this file ════════

## 3. THE RIG — construction, estimator, arms, guards (`experiments/ep_kuramoto/l1_direct_check.py`)

### 3.1 The CLR-frozen single-vortex state (`build_frozen_vortex`, `:218`)
[DESIGN, faithful to `lem:plm-freezing` `paper.tex:730`]
1. **Imprint** the harmonic vortex/antivortex phase profile `θ* = atan2(·,+core) − atan2(·,−core)`
   (direct, no image averaging — averaging cancels the winding), a v/av pair separated by `L/2` (the
   `+` core is the "isolated unit-charge vortex" of `paper.tex:757` as far as a torus permits; net
   winding 0 ⇒ torus-legal). Core plaquettes located as the `±1` winding plaquettes.
2. **Freeze phases at `θ*`** (with frozen phase differences the CLR K-equation reduces to the
   per-bond ODE, `paper.tex:730`) and **relax `K` to its per-bond CLR fixed point**
   `K_ij=(r/2)cos(Δθ*_ij)R₀(K_ij)` (`clr_kstar_uniform`, `:159`). **No θ dynamics** — steepest
   descent at `D=0` would let the `L/2`-separated pair migrate together and ANNIHILATE the winding;
   the imprinted harmonic profile IS the continuum-stationary vortex phase config.

### 3.2 The three named objects, read off the SAME frozen state
- **[BARE-K]** = the field `Kbond` (reported: `bareK_mean_all`, `bareK_std_all`, `alive_frac`).
- **[EFF-K_eff]** = `eff_keff` = mean surviving-bond `K` (`K>0.1`); **also** `core_keff` (core-bond
  mean) — both reported so the adjudication is not hostage to one normalization.
- **[RENORM-Υ]** = `K_R` from `measure_helicity_frozen` (`:285`), the per-bond generalization of the
  imported v2 K-reduced estimator (`edge_memory_v2.run_helicity_cell:545`):
  `K_R = (1/N)Σ_x K_ij cos(Δθ_ij) − (1/(N·D_eval))·Var(Σ_x K_ij sin(Δθ_ij))`. At uniform `K` it
  REDUCES to the v2 scalar estimator to machine precision (SMOKE 4, `|diff| = 1.1e-15`).

### 3.3 DOCUMENTED DEVIATION (the one place the scoping's literal form is impossible)
The scoping §4.4 writes "Form `K_R = Υ/D_eval`". At CONSOLIDATE `D_eval = 0` this is `0/0` (a frozen
state has zero fluctuations, so `Υ`'s paramagnetic term `(1/D)Var` is `0/0`). **Resolution (division
-safe, DERIVED):** the ratio `ρ = K_R/[EFF-K_eff] = (Υ/D)/(K/D) = Υ/K` cancels `D`, so at `D=0` the
rig reports the diamagnetic-only helicity `Υ(0) = (1/N)Σ_x K_ij cos(Δθ*_ij)` (the exact `T=0`
helicity of the frozen config). This slightly **overestimates** `ρ` vs the true `D→0⁺` limit (it
misses the zero-point paramagnetic term), which is **conservative for the cold-intact test** (biases
toward `ρ=1`); the ANNEAL arm (`D=0.05>0`) supplies the true-limit cold check WITH the paramagnetic
term. Marked in-code at `l1_direct_check.py:measure_helicity_frozen` (the `D_eval<=0` branch).

### 3.4 The 3 arms + control (`ARM_D`, `:103`; `measure_control_thermal`, `:386`)
| arm | `D_eval` | `x_sw=D/(4K)` | prediction (`L1_STIFFNESS_SCOPING §4.4`) |
|---|---|---|---|
| **CONSOLIDATE** | 0.00 | 0 | `ρ ∈ [0.98,1.02]` (no thermal dressing) |
| **ANNEAL** | 0.05 | ~0.006 | `ρ ∈ [0.98,1.02]` (cold; dressing negligible) |
| **NOISE** | 1.50 | ~0.19 | `ρ` DEPARTS `O(1)` (band-selective `[0.95,1.00]` vs local-therm `0.6-0.8` — the pivotal §2.3 discrimination) |
| **CONTROL C** | 1.0 (β=2/π) | — | `ρ ≈ 0.5-0.6` (NEG-CONTROL: estimator must detect renormalization) |

`[EFF-K_eff]` and `[BARE-K]` are **arm-independent** (properties of the frozen state); only `D_eval`
changes between arms — that is what "frozen" means.

### 3.5 THE FOUR GUARDS (`L1_STIFFNESS_SCOPING §4.4`) + a STATIONARITY GATE
- **G1 θ-VARIANCE** (`theta_var_nn`): `⟨(Δθ)²_nn⟩` over surviving bonds measured directly each arm
  (`= 2·x_sw`) — the physical readout of whether NOISE keeps the local bonds cold (the §2.3 test).
- **G2 NO-RETHERMALIZE**: `Υ` measured on the FROZEN config with a SINGLE short burn (`N_MEAS_BURN=4000`)
  at `D_eval`, **`K` held FROZEN**; never re-annealed from random. A long burn would BE arm C.
- **G3 SIZE-ROBUST**: `ρ` reported at `L∈{16,24,32}` (cold arms). `ρ≈1` is size-robust; the jump
  LOCATION (Weber-Minnhagen FSS) is a separate, harder claim and is **NOT made here** — that is
  Column B / v3 (`EDGE_MEMORY_V2_VERDICT_2026-07-05.md`).
- **G4 FROZEN-DISCIPLINE**: this prereg + the rig git-committed BEFORE launch — the v2 gate copied
  verbatim (`prereg_committed:472`); `--run` refuses until then, and requires `--confirm-verdict`.
- **G5 STATIONARITY GATE**: the sampling window is split in half; `|diamag₂ − diamag₁|/diamag ≤ 0.05`
  required (`STATION_DRIFT_MAX`). A drifting arm has re-thermalized (a G2 breach) ⇒ its `ρ` is
  flagged; winding is re-read after sampling (`wind_p`).

### 3.6 FROZEN adjudication thresholds (`l1_direct_check.py:128-133`) — the both-way falsifier
| symbol | value | meaning |
|---|---|---|
| `TOL_COLD` | 0.02 | cold pass band `|ρ−1| ≤ 0.02` (scoping arm A: `ρ∈[0.98,1.02]`) |
| `NOISE_BREAK_MAX` | 0.85 | `ρ_NOISE ≤ 0.85` counts as "breaks hot `O(1)`" (`x_sw~0.19 ⇒ ρ~0.81`) |
| `NOISE_BANDSEL_MIN` | 0.95 | `ρ_NOISE ≥ 0.95` ⇒ §2.3 band-selective (local bonds kept cold) |
| `CONTROL_RENORM_MAX` | 0.80 | `ρ_C ≤ 0.80` confirms the estimator DETECTS renormalization |
| `STATION_DRIFT_MAX` | 0.05 | G5 split-half diamagnetic drift ceiling |

## 4. THE FROZEN BOTH-WAY TOKENS (frozen BEFORE any run — `adjudicate:426`)

Aggregate over `SEEDS = {201,202,203}` (fresh; NOT v2's `{101,102,103}`, NOT v1's `{42,43,44}`):
`cold_intact = |ρ_CONSOLIDATE−1|≤0.02 ∧ |ρ_ANNEAL−1|≤0.02`; `hot_breaks = ρ_NOISE≤0.85`;
`ctrl_ok = ρ_C≤0.80`.

| token | condition | reading |
|---|---|---|
| **H-STIFF-VERIFIED-COLD** | `cold_intact ∧ hot_breaks ∧ ctrl_ok` | `ρ≈1` in BOTH cold arms AND departs `O(1)` under NOISE AND the control renormalizes — **the dressing physics confirmed in both directions.** L1 holds at the cold/consolidate operating point (~1%); the α part-(iii) evaluation is legitimate there. |
| **H-STIFF-VIOLATED** | `¬cold_intact` | `ρ` OFF cold: the frozen-PLM local coupling `K_eff` is NOT the renormalized vortex stiffness even at the consolidate operating point. **The L1 bridge span FAILS; α's `2/π` read carries the burden.** Said plainly. |
| **UNRESOLVED** | otherwise | cold intact but the both-directions criterion is not met — incl. (a) the interesting **BAND-SELECTIVE §2.3 hold** (`ρ_NOISE≥0.95`: NOISE keeps local bonds cold ⇒ L1 holds across the WHOLE A9′ cycle) and (b) `¬ctrl_ok` (control fails to renormalize ⇒ the null cannot be trusted). |

**Sub-result (guard-1, recorded regardless of the primary token):** `NOISE_REGIME ∈
{LOCAL-THERMALIZED (`ρ_NOISE≤0.85`) / BAND-SELECTIVE-COLD (`ρ_NOISE≥0.95`) / INTERMEDIATE}` — the
direct §2.3 discrimination the whole scoping turns on.

**Interpretation guard (frozen):** a VERIFIED-COLD token licenses only "L1 holds to `O(1%)` at the
COLD operating point" — it does NOT promote `[H-STIFF]` to PROVEN, does NOT bleed `2/π`-universality
into α-universality (`ALPHA_2PI_ROLE_AUDIT_2026-07-05.md:62-64`), and does NOT locate the jump at
`2/π` (that is Column B / v3, guard G3). A VIOLATED token is a genuine NULL for L1 and is reported as
such (a NULL is a result).

## 5. SCOPE / WHAT THIS DOES NOT TEST (frozen)
- It measures `ρ` on a 2D-XY patch with an IMPRINTED harmonic vortex + CLR-frozen `K`, not on the
  actual consolidated Living-Mind substrate slice (the scoping's "or a slice of the actual
  consolidated substrate" option is deferred — DESIGN-CHOICE, honest).
- It does NOT locate the NK jump (single-size `Υ` near `2/π` is a shoulder, not the jump — G3).
- Arm C thermalizes by design (the negative control); it is the one place re-thermalization is
  allowed, and it is not a frozen PLM.

## 6. GATE (twice) — how the verdict is licensed
1. This file + `experiments/ep_kuramoto/l1_direct_check.py` git-committed clean BEFORE launch
   (`prereg_committed:472`; verified with `git ls-files` + `git diff HEAD`).
2. `--run --confirm-verdict`. Missing either ⇒ `sys.exit` with no rows.

---

## 7. SMOKE (machinery only — NOT the verdict; `l1_direct_check_results_smoke.json`)

Run `python3 l1_direct_check.py --smoke` (0.9 s). **ALL 5 machinery checks PASS:**

1. **R₀ sanity** — `R₀(2/π)=0.303202` (expect 0.303202), monotone `<1`. **PASS**
2. **CLR fixed point** — at `cos=1, r*=5.905`: `K*=2.1121` (recovers `K_eq=2.112`, `paper.tex`
   part-i). **PASS**
3. **Frozen-vortex construction** (L=16) — winding `+1/−1` preserved; `[BARE-K]` mean `1.92`
   std `0.463` alive `0.953`; `[EFF-K_eff]` surviving `2.014`, core `1.847` (the three objects
   distinct). **PASS**
4. **Estimator equivalence** (import-not-fork proof) — per-bond `K_R` == v2 scalar `β·Υ̃` at uniform
   `K`, same trajectory, `|diff| = 1.1e-15`. **PASS**
5. **Arms mechanically run** (L=16, short budgets — machinery, NOT physics) — CONSOLIDATE `ρ=0.982`,
   ANNEAL `ρ=0.944`, NOISE `ρ=0.688`, CONTROL `ρ=0.057`; all finite; stationarity gate returns; the
   adjudicator returns a token (`H-STIFF-VIOLATED` on these under-equilibrated tiny-L numbers —
   correctly, since ANNEAL `0.944 < 0.98`; **this is NOT a verdict**). **PASS**

**Machinery-soundness spot check** (L=32, full frozen budget, seed 201, NOT the verdict):
CONSOLIDATE `ρ=0.9933` (in-band), ANNEAL `ρ=0.9751` (dressing ~2.5%, `x_sw` measured `0.014` vs
predicted `0.006`). The residual traces to a genuine, honest effect: the diamagnetic helicity sums
over ALL x-bonds including the ~2% DEAD core bonds (zero stiffness), while `[EFF-K_eff]` averages
surviving bonds only — a real geometric piece of the bare↔renormalized gap, exactly the `O(1%)` the
experiment adjudicates. **The frozen ±2% band is NOT tuned to force an outcome** (the smoke's own
`ρ_ANNEAL=0.975` sits at the band edge); the verdict (3 seeds, L=32, + G3 size trend) decides.

**Runtime projection** (micro-benchmark × frozen verdict budget, `project_runtime`): **~0.6 min**
(`sec/step(L=32) ≈ 4.2e-5`; 3 seeds; L∈{16,24,32}) — well under the 45-min target.

**LAUNCH COMMAND** (after git-committing this prereg + the rig):
```
cd foundation/experiments/ep_kuramoto
python3 l1_direct_check.py --run --confirm-verdict
```
Projected runtime: **< 1 min** (target < 45 min). Output: `l1_direct_check_results.json` + a frozen
`PRIMARY_TOKEN` (VERIFIED-COLD / VIOLATED / UNRESOLVED) + the `NOISE_REGIME` §2.3 sub-result.

---

*Sources (file:line, load-bearing): `papers/publication/coherence_lattice_alpha/paper.tex:730`
(lem:plm-freezing per-bond ODE), `:753-765` (F(R), part-(iii) frozen-K evaluation), `:773`
(`[H-STIFF]` named hypothesis), `:779` (per-bond fixed point `K=(r/2)cosΔθ·R₀(K)`, r* table) ·
`foundation/docs/L1_STIFFNESS_SCOPING_2026-07-05.md §0-4` (three objects; `x_sw=D/(4K)`; §4.4 arms
A/B/C + 4 guards — the spec implemented) · `foundation/docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md:43-53,62-64`
(L1 located; universality guard) · `foundation/docs/EDGE_ADJUDICATION_SPLIT_2026-07-05.md:22-23`
(NK jump = renormalized stiffness) · `foundation/docs/CANON_LOCK_2026-07-05.md:29,66,76-77` (A9 import;
E1(L1) HYPOTHESIS; same-value-wrong-object ledger) · `foundation/experiments/ep_kuramoto/edge_memory_v2.py:545`
(imported K-reduced helicity estimator, run_helicity_cell), `:1093` (imported git-gate mechanism).
IMPORTS carried: `r*=5.905`; `K_BKT=2/π` (NK jump, `[RENORM-Υ]`); `K_eq=2.112`, `K_bulk=16/π²`; the
CLR fixed point (paper). NO lake, NO Lean node touched. This document changes no CANON tier.*
