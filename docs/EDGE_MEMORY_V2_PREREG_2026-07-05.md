# THE EDGE-MEMORY TEST — V2 — algebraic critical memory measured with an UNBIASED instrument, on
# FRESH runs, with the BKT universal jump located by helicity FSS + FROZEN pre-registration (2026-07-05)

**STATUS: THEORY (§1-2, labeled per claim) + FROZEN PRE-REGISTRATION (§3-5, never edited above the
freeze line after this commit). NO VERDICT RUN in this document — the test is registered, not
executed. A machinery + calibration SMOKE (§7) was run to prove the rig works and the estimator is
certified in BOTH directions. The verdict grid is GATED (twice): on this file being git-committed
BEFORE launch (`experiments/ep_kuramoto/edge_memory_v2.py:prereg_committed:1093` refuses `--run`
until then) AND on the G2 calibration battery passing at run start
(`edge_memory_v2.py:run_verdict:1113` aborts with NO rows if it fails).**

**This is a NEW pre-registration, NOT a rescue of v1.** v1's rig (`edge_memory_test.py`) and v1's
prereg (`EDGE_MEMORY_PREREG_2026-07-04.md`) stay FROZEN and byte-identical. v1's frozen verdict was
**NULL** (`EDGE_MEMORY_TEST_2026-07-05.md §0`); the **referee erratum** (`ibid.` §REFEREE ERRATUM,
reproduced BIT-EXACT) then established that the sole failed anti-mirage tooth (decade-stability
drift, 18/18 marginal cells) was **estimator-bias-dominated**: the biased `(1−t/N)` ACF
normalization plus a LINEAR-lag drift split fit the second-half slope on the last ~0.3 decades where
the bias droop peaks, so **a true power law fails the frozen tooth at every β ≥ 1.12 through the bias
alone**, and debiasing v1's frozen data flips the tested window cells to certified POWER at QLRO
exponents. That debiased re-read is v2's **HYPOTHESIS** (§1.2), not v2's evidence.

**The instrument can lie in BOTH directions (this is the sharpest point).** The biased ACF
manufactured a FALSE NEGATIVE; the symmetric danger is that the unbiased `÷(N−t)` estimator (higher
variance at large lag) manufactures a FALSE POSITIVE — a marginal non-power-law reading as
scale-free. So v2's headline guard is a **bidirectional calibration battery** that HARD-GATES the
run (§3.2 / G2). We are swapping a false-negative instrument for a possibly-false-positive one, and
the battery is the proof that the swap is licensed.

**Label discipline** (house style): STANDARD / DERIVED / EMPIRICAL / DESIGN-CHOICE / CONJECTURAL /
**HYPOTHESIS**. Never round up. A NULL is a result. **SAME-VALUE-WRONG-OBJECT discipline** (the
named program-level failure mode, `EDGE_ADJUDICATION_SPLIT_2026-07-05.md §ADJUDICATION`): name WHICH
OBJECT every imported number is (§0.1).

---

## 0. What this document establishes

1. **[DERIVED — the identity that makes this the edge]** The legality band's hot edge is DEFINED by
   `R₀(K/D_high) = τ* = R₀(K_BKT)` ⇒ `K/D_high = K_BKT = 2/π` ⇒ `D_high = πK/2` — the band edge IS the
   BKT line in (K,D), `β_edge = K/D = 2/π` exactly (`certs/lt03_decalibration/decalibration_cert.py:13-16,102-107`,
   inherited verbatim from v1 §0.1). "Tune the vehicle to the edge" = set `β = K/D` to the target
   regime; the rig FIXES `D = 1`, `K = β` (`edge_memory_v2.py:D_FIXED:71`).

2. **[G1-G5 = five HARD DESIGN GATES]** frozen in §3; each is burned into a specific v1 lesson or the
   referee's mandate, and each is enforced in the rig (cited file:line). No verdict wording can
   contradict its own cells (G5's `MARGINAL-UNCERTIFIED` token exists exactly to prevent v1's
   `NULL ("exponential/fast everywhere")` from contradicting its own 6-β marginal window).

### 0.1 SAME-VALUE-WRONG-OBJECT LEDGER (name which object every number is — mandatory, up front)

| number | value | WHICH OBJECT it is | role here |
|---|---|---|---|
| `β = K/D` | swept | the **BARE local control coupling** (D=1 ⇒ K=β) | the vehicle knob (`:71`) |
| `β_BKT^latt` | ≈ 1.12 | the **BARE square-lattice BKT coupling** (Hasenbusch 2005, T_BKT≈0.893J) | measured-edge reference (`:65`) |
| `2/π` | 0.63662 | the **Nelson–Kosterlitz UNIVERSAL JUMP** = the RENORMALIZED stiffness `K_R(T_c⁻)=2/π`, NOT a bare coupling | located by helicity FSS in G3, in the object it actually is |
| `α` (memory) | measured | the **QLRO spin-wave decay exponent** of A(t)~t^{−α}; `α = η/2 = 1/(4πβ)` | the memory-law observable + the HYPOTHESIS anchor (§1.2) |
| `β·Υ̃` (helicity) | measured | the **reduced stiffness Υ/T** (K-reduced helicity, so the universal line is `β·Υ̃ = 2/π`) | the jump observable (G3) |

The v1 Column-B result (a frozen-J lattice's marginal window EXCLUDES 2/π; its bare edge ≈1.12) does
NOT contradict the α program: the α derivation uses 2/π in the **marginality/universal-jump role**,
applied to CLR-frozen DYNAMICAL couplings (`ALPHA_2PI_ROLE_AUDIT_2026-07-05.md §1`, `paper.tex:753-765`);
a frozen-J lattice has nothing driving its couplings. G3 measures 2/π **in its true object** (the
renormalized jump) — the one route by which the arc gets STRONGER (`EDGE_ADJUDICATION_SPLIT §4`).

---

## 1. The prediction under test + the HYPOTHESIS (kept separate, on purpose)

### 1.1 The edge-memory LAW (the prediction, unchanged from v1 §1.3) [DERIVED-STANDARD]

In the 2D-XY quasi-ordered (QLRO / spin-wave) critical PHASE the single-site global-phase-subtracted
autocorrelation is ALGEBRAIC, `A(t) ~ t^{−η/2}`, `η = D/(2πK)` varying **continuously** through the
phase (a marginal PHASE, not a knife-edge point); above the lattice BKT, vortices unbind and
`A(t) ~ exp(−t/τ)` (a gapped bulk). The edge-memory law: a contiguous marginal WINDOW of POWER-law
forgetting on the ordered side, EXPONENTIAL/fast in the disordered bulk — the *third kind* of memory.

### 1.2 THE HYPOTHESIS (G1 — frozen, and NEVER read into the v2 rows)

**[HYPOTHESIS]** The referee's debiased re-read of v1's FROZEN data (unbiased ACF `÷(N−t)` + a
LOG-LAG drift split) is predicted to certify POWER through the ordered-side window, at exponents in
the QLRO / spin-wave band. The pure spin-wave prediction is `α_sw = η/2 = 1/(4πβ)` (D=1):

| β | 0.80 | 1.00 | 1.12 | 1.30 | 1.60 | 2.00 | 3.00 |
|---|---|---|---|---|---|---|---|
| `α_sw = 1/(4πβ)` | 0.0995 | 0.0796 | 0.0711 | 0.0612 | 0.0497 | 0.0398 | 0.0265 |

v1's biased fit reported α running ~1.4–2.2× this line (e.g. β=1.12: 0.139–0.161 vs 0.071;
`EDGE_MEMORY_TEST_2026-07-05.md §5 obs 4`). **Part of that inflation IS the very `(1−t/N)` bias v2
removes** (the bias adds an apparent `+t/N` slope that STEEPENS the tail), so the v2 debiased
exponents are predicted to sit LOWER and CLOSER to the spin-wave line than v1's — but continuously
varying and small (α ≲ 0.16 across the window). **This prediction is a HYPOTHESIS. It is written here
so it is committed BEFORE the rows, and it is NOT part of the frozen adjudication rule (§4): the v2
rows are adjudicated by the frozen tokens alone, never scored against this re-read's cleanness
(G1).** The v2 rig also reports the BIASED token per cell as a WITHIN-RUN instrument comparison
(`edge_memory_v2.py:phase_two_time_acf_biased:330`) — this is a live re-measurement, not a reading of
v1's specific debiased numbers.

---

## 2. FROZEN METRICS

### 2.1 PRIMARY observable A(t), UNBIASED (G2) [DERIVED-STANDARD + the referee's fix]

`A(t) = ⟨cos(φ_i(t₀+t) − φ_i(t₀))⟩`, `φ_i = θ_i − θ̄`, `θ̄ = arg Σ_j e^{iθ_j}` (global-phase
subtracted / co-rotating; the zero-mode guard, unchanged from v1 §1.2). Computed by per-site complex
FFT autocorrelation, site-averaged, with the **UNBIASED normalization**: the lag-t autocovariance is
divided by its OWN term count `(N−t)` not by `N`, i.e. `A_unbiased[t] = A_biased[t]·N/(N−t)`
(`edge_memory_v2.py:phase_two_time_acf_unbiased:317`). This removes the `(1−t/N)` Bartlett droop that
(in v1) manufactured the universal tail steepening and killed a true power law. Unit-modulus ⇒ no
mean subtraction (the co-rotating trajectory has zero mean by construction; the estimator does not
subtract one). SECONDARY: global-r and bond-energy autocorrelations (reported, NOT adjudicated).

### 2.2 THE FROZEN FITTER — exp vs power model comparison + anti-mirage guard (`fit_memory:407`)

Fit both models on `[t_lo, t_hi]` in log space by OLS. Window (frozen): `t_lo = 0.5` time-units
(skip the ballistic head); `t_hi` = min( noise-floor crossing `C_FLOOR=1e-3`, lattice FSS cap
`0.02·L²/K`, **and the G2 VARIANCE CAP `FIT_MAX_FRAC·N_RECORD = 0.10·40000 = 4000` samples**
`:93,:429`). The variance cap bounds the unbiased factor `N/(N−t) ≤ 1/(1−0.10) = 1.111` over the
WHOLE fit window — the referee's false-positive danger (unbiased tail variance) is controlled by
construction, while ≥2 decades of lag are still retained (log10(4000/10)=2.60).

The four TEETH (INHERITED verbatim from v1 §2.2, thresholds unchanged): (1) decisive AIC
`ΔAIC ≥ 10`; (2) `R²_pow ≥ 0.98`; (3) **DECADE-STABLE slope `drift ≤ 0.25`, computed on a LOG-LAG
split** (G2 FIX, `:443`): the window is partitioned at the geometric midpoint in **log-lag** so both
halves span EQUAL decades — v1 split by POINT INDEX (linear lag), putting the 2nd half in the last
~0.3 decades where the biased droop peaks and manufacturing a spurious "steepening"; (4) the
EXPONENTIAL FAILS by curvature `curv_ratio = bow_exp/bow_pow ≥ 3`. Plus `α ∈ (0.01, 2.0)` and
`≥ 2` decades for a POWER verdict. Tokens per cell (loud, never relabeled): POWER / EXPONENTIAL /
AMBIGUOUS(<reason>). `λ_mem`: `τ_e` = 1/e-crossing lag; MARGINAL iff `τ_e ≥ 5.0`, BULK iff `≤ 0.5`.
`λ_lyap`: Benettin FTLE, SECONDARY stiffness diagnostic (NOT the marginality axis; same-word guard,
v1 §1.6). **The frozen certification standard is UNCHANGED from v1; only the ESTIMATOR (unbiased) and
the drift SPLIT (log-lag) change — the two objects the referee identified as bias-dominated.**

### 2.3 HELICITY MODULUS + WEBER–MINNHAGEN FSS (G3, `run_helicity_cell:545`, `adjudicate_jump:621`)

K-reduced helicity, sampled at equilibrium by the Langevin sampler (G4 annealed init):

  `Υ̃(β,L) = (1/N)⟨Σ_x cos(Δθ)⟩ − β·(1/N)·Var(Σ_x sin(Δθ))`   (x-bonds only; Var = connected)

so that `β·Υ̃ = Υ/T → 2/π` at the Nelson–Kosterlitz jump (derivation in `:545` docstring:
`Υ/T = β·e1 − β²·varI/N = β·(e1 − β·varI/N) = β·Υ̃`, with `β = J/T = K/D`, `D=1`). **The jump is
located by a MULTI-SIZE crossing, NOT a single-size shoulder** (the adjudication's mandated FSS,
`EDGE_ADJUDICATION_SPLIT §THREE GUARDS 3`): measured at `L ∈ {32,48,64,96}`, adjacent-L curves
`g(β,L)=β·Υ̃(β,L)` are crossed pairwise (WM: `g_cross → 2/π` from ABOVE as L grows), and the per-L
crossing of the line 2/π is extrapolated `β_c(L→∞)` linearly in `1/ln L`. Frozen tolerance
`|g_cross(largest pair) − 2/π| ≤ 0.05` (`JUMP_TOL:134`).

---

## 3. THE FIVE HARD DESIGN GATES (frozen)

### G1 — FRESH-RUNS DISCIPLINE (`SEEDS:141`)

New seeds `{101, 102, 103}` — NOT v1's `{42, 43, 44}`. The debiased re-read is the HYPOTHESIS
(§1.2), not the confirmation; the frozen adjudication (§4) is committed BEFORE the rows and does not
reference the re-read's cleanness. The within-run biased-vs-unbiased token comparison (§1.2) is a
live re-measurement, permitted; reading v1's specific debiased α values into a v2 verdict is NOT.

### G2 — BIDIRECTIONAL ESTIMATOR CALIBRATION (the sharpest guard; `calibration_battery:755`)

A battery that runs at rig start and **HARD-GATES** the verdict (fail ⇒ abort, NO rows,
`run_verdict:1113`). The synthetics are PHYSICALLY FAITHFUL: unit-modulus complex phase trajectories
`Z=e^{iφ}`, so `A(t)=exp(−½⟨Δφ²⟩)` is EXACTLY the QLRO relation and carries no mean subtraction — the
ground-truth SHAPE is set by the phase structure function (`synth_phase_acf:730`; a 1/f phase gives
`⟨Δφ²⟩~ln t ⇒ A=t^{−α}`; a random-walk phase gives an exponential; 1/f^1.5 a stretched-exp; 1/f^1.18
a running-exponent / log-corrected form; 1/f+random-walk a crossover). This avoids the finite-window
floor of direct long-range-ACF synthesis (a shallow power ACF stays high across the window and cannot
be embedded faithfully) — so the POWER leg is faithful (no artificial steepening that could HIDE the
debias) and the decoy legs are faithful (no artifact that could HIDE a false positive). The battery
must:

- **(a) PASS** ground-truth power laws at `α ∈ {0.04, 0.07, 0.10, 0.16, 0.25}` (the relevant QLRO
  band, INCLUDING the hard shallow α=0.04) — certify POWER **and recover the exponent** within
  `|α_fit−α_true| ≤ 0.02 + 0.50·α_true` (`CAL_ALPHA_TOL/RELTOL:714`).
- **(b) REJECT** (must NOT read POWER) ground-truth exponential, stretched-exponential (the v1
  decoy), log-corrected (running-exponent), AND crossover forms.
- **(c) STAY CLEAN** on a short REAL spin-glass control (generic-W at β=3.0, N=128): if the unbiased
  estimator certifies POWER there it is a FALSE POSITIVE and the rig refuses the verdict.

### G3 — HELICITY / UNIVERSAL JUMP with WEBER–MINNHAGEN FSS (§2.3)

Multi-size `{32,48,64,96}` crossing analysis against `β·Υ̃ = 2/π`. Frozen metrics: `β_c(L→∞)`
crossing estimate + whether `β·Υ̃` at the crossing → 2/π within tol. Both-way tokens (§4).

### G4 — EQUILIBRATION HARDENING (`anneal_lattice:218`, `n_burn_beta:213`)

v1's `N_BURN=40000` under-annealed at L=96 (r(β) non-monotone for 2/3 seeds on the ordered side,
`EDGE_MEMORY_TEST_2026-07-05.md §5 flag 2`). v2: (i) **annealed init** — a coupling ramp `K:
0.30→β` over `N_ANNEAL=30000` steps, reaching the equilibrium dilute vortex gas by INJECTION rather
than by slow annihilation of an over-vortexed hot start; (ii) **β-dependent burn**
`N_BURN_BASE·clip(β/1.12, 1, 2.5)` = 40k (β≤1.12) up to 100k (deep QLRO). The r-monotonicity gate is
KEPT (`run_verdict` r-monotonicity flags, `:1113`), reported per seed on the ordered side.

### G5 — NEW NAMED TOKEN `MARGINAL-UNCERTIFIED` (`adjudicate_memory:862`)

A marginal, power-FAVOURED window whose scale-free SHAPE is NOT certified. It exists so no verdict
wording can contradict its own cells (v1's `NULL ("exponential/fast everywhere")` was contradicted by
its own 6-β marginal window). Frozen MEMORY tokens: **CONFIRMED / MARGINAL-UNCERTIFIED /
ORDINARY-POINT / NULL**.

---

## 4. FROZEN ADJUDICATION (committed BEFORE the rows; `adjudicate_memory:862`, `adjudicate_jump:621`)

Aggregate each β over the 3 seeds by 2/3-majority. Per-cell label: **POWER-MARGINAL** (certified
POWER ∧ marginal) / **MARGINAL-UNRESOLVED** (marginal ∧ power-favoured, shape not certified) / **BULK**
(not marginal) / OTHER. Let `plateau_power` = longest contiguous run of {POWER-MARGINAL ∪
MARGINAL-UNRESOLVED} containing ≥1 POWER-MARGINAL; `marg_window` = longest such run regardless of
POWER; `n_pm` = number of POWER-MARGINAL β.

**MEMORY (Column A) tokens:**
- **CONFIRMED** iff `plateau_power ≥ 3` ∧ lowest-β cell is BULK. *The tension is DISSOLVED at
  criticality: algebraic memory lives in a marginal critical PHASE.*
- **ORDINARY-POINT** iff `n_pm > 0` ∧ `plateau_power ≤ 1` (certified only at a point, not a PHASE).
- **MARGINAL-UNCERTIFIED** iff `n_pm = 0` ∧ `marg_window ≥ 3` (a marginal power-favoured PHASE whose
  scale-free shape is not certified — the honest G5 middle; this is where v1 actually landed).
- **NULL** iff `n_pm = 0` ∧ `marg_window = 0` (exponential/fast everywhere — the tension is a LAW).
- **PARTIAL** otherwise (loud, never relabeled).

**JUMP / τ* (Column B) tokens (`adjudicate_jump:621`):**
- **JUMP-AT-2PI-CONFIRMED** iff every L crosses 2/π ∧ `|g_cross(largest pair) − 2/π| ≤ 0.05`.
- **JUMP-ELSEWHERE** iff consistent curve-crossings exist but `g_cross(largest pair)` is NOT within
  tol of 2/π (a jump at a non-universal value).
- **NO-CLEAN-JUMP** iff no consistent crossing structure.

**Both columns are read; both were pre-committed here BEFORE the rows** (the split of
`EDGE_ADJUDICATION_SPLIT_2026-07-05.md`, honoured). The generic-W vehicle is the ordinary-point /
false-positive control: any generic POWER-MARGINAL cell is reported loudly (it would undercut
BKT-specificity AND flag an estimator false positive that the G2 battery missed).

---

## 5. Honest gaps carried forward (labeled)

1. **[HYPOTHESIS not evidence]** §1.2 predicts CONFIRMED; the referee's debias check is on v1's frozen
   data. v2 is fresh; the rows decide. A NULL / MARGINAL-UNCERTIFIED remains a live outcome.
2. **[G2 calibration scope, stated plainly]** The battery certifies the ESTIMATOR + FITTER on
   ground-truth SHAPES (faithful phase processes); it does NOT assert that the XY dynamics produce a
   pure power law — that separation is the point (G1). The `CAL_POWER_K=0.0926` constant
   (`:706`) sets the synthetic EXPONENT via the phase amplitude; the power-law SHAPE is intrinsic to
   the 1/f construction, not tuned.
3. **[FSS still finite]** the universal jump is sharp only as L→∞; `L ∈ {32,48,64,96}` is
   budget-bounded. WM log-corrections mean each finite-L `g` at the transition EXCEEDS 2/π; the
   crossing analysis (`:621`) accounts for this by extrapolation, but a NO-CLEAN-JUMP at these L is a
   real (range-limited) outcome, not a refutation.
4. **[mean-field vs lattice edge, §1.4 of v1]** the memory window location is a measured output;
   `β=2/π` is the RENORMALIZED jump (G3's object), not the bare lattice edge (~1.12). Column A and
   Column B are scored separately.
5. **[single lattice / finite N]** EMPIRICAL, this geometry. No transfer to the deployed Living-Mind
   readout without re-derivation. Usefulness (learnability of critical memory) is CONJECTURAL and
   downstream — not touched here.

---

## 6. Status ledger

| claim | label |
|---|---|
| band edge = BKT line, β_edge = 2/π exactly | DERIVED (inherited, `decalibration_cert.py:13-16`) |
| 2/π is the RENORMALIZED universal jump (NOT a bare coupling); located by helicity FSS | STANDARD-IMPORT + DERIVED-metric (G3) |
| A(t) unbiased estimator `÷(N−t)`; log-lag drift split | FROZEN PREREG (§2.1-2.2, the referee's two fixes) |
| power laws (incl α=0.04) certify; exp/stretched/logcorr/crossover/spin-glass reject | FROZEN PREREG + SMOKE-VERIFIED (§7, G2) |
| helicity `β·Υ̃=2/π` jump by Weber–Minnhagen multi-size crossing | FROZEN PREREG (§2.3, G3) |
| annealed init + β-dep burn; r-monotonicity gate | FROZEN PREREG (§3 G4) |
| tokens CONFIRMED / MARGINAL-UNCERTIFIED / ORDINARY-POINT / NULL + JUMP tokens | FROZEN PREREG (§4, G5) |
| debiased re-read ⇒ predicted CONFIRMED at QLRO exponents | **HYPOTHESIS** (§1.2, NOT read into rows) |
| edge law (KKT boundary / constrained ascent) this feeds | CONJECTURAL (`EDGE_LAW_PINNING_2026-07-04.md`) — not tested here |

---

*(§7 SMOKE RECORD is appended below the freeze line; nothing above it changes. The verdict run is
GATED on this file being git-committed BEFORE launch AND the G2 battery passing at run start. NO
VERDICT RUN was performed in producing this document.)*

---

## 7. SMOKE RECORD (machinery + calibration proof, appended 2026-07-05 — NOT the verdict)

Rig `experiments/ep_kuramoto/edge_memory_v2.py --smoke` (numpy only, ~15 s). Results
`experiments/ep_kuramoto/edge_memory_v2_results_smoke.json`. **The smoke proves the machinery + the
bidirectional estimator calibration; it is NOT interpreted as a result.** ALL PASS:

- **[G2 — the battery, BOTH directions demonstrated]**
  - PASS leg: power `α ∈ {0.04,0.07,0.10,0.16,0.25}` → all **POWER**, recovered exponents
    `{0.040, 0.073, 0.101, 0.164, 0.246}` (all `rec=Y`, drift 0.01–0.05, curv_ratio 29–324).
  - **The swap demonstrated:** on the SAME series the BIASED estimator FAILS the shallow ones
    (α=0.04 → AMBIGUOUS(slope-drifts 0.52); α=0.07 → drift 0.40; α=0.10 → drift 0.30) — the exact
    false-negative the referee found — and only recovers POWER at steeper α (0.16, 0.25) where the
    `(1−t/N)` droop is subdominant. Unbiased fixes all five.
  - REJECT leg: exp / stretched / logcorr / crossover → all **NOT POWER** (logcorr caught by
    slope-drifts 0.57 + curvature — the running-exponent / marginal form correctly refused).
  - SPIN-GLASS control (real generic-W, β=3.0): **NOT POWER** (AMBIGUOUS, pow-r²=0.89) — no false
    positive.
  - `battery: power-pass=True reject-nonpower=True spinglass-clean=True ⇒ PASS`.
- **[tiny-lattice LOCK]** 16×16 torus: r_mean 0.077 (β=0.2) → 0.186 (β=2/π) → **0.866 (β=2)**;
  r_cold>0.6 ∧ >2×r_hot. PASS.
- **[G3 helicity SANE at small L]** 24×24: `β·Υ̃` = +0.023 (β=0.5, disordered) → +0.263 (β=1.0) →
  **+1.282 (β=1.6, ordered)** — rises monotonically THROUGH the universal line 2/π=0.637. PASS.
- **[end-to-end machinery]** a short L=24 β=1.30 run computes unbiased+biased A(t), the fit token,
  and λ_mem (τ_e=400, marginal) — machinery runs (AMBIGUOUS(insufficient-range) at L=24 as expected;
  NOT a verdict).
- **[GATE self-check]** the rig reports `prereg committed-clean = False` while this file is
  uncommitted — the verdict gate correctly REFUSES.

### 7.1 Projected verdict runtime (micro-benchmark × frozen step budget, `project_runtime:922`)

Measured `4.12e-8 s / site-step (L=96)` on this host, times the frozen step budget:

| component | projected |
|---|---|
| memory lattice (L=96, annealed + β-dep burn, 11 β × 3 seeds) | 58.6 min |
| helicity FSS ({32,48,64,96} × 7 β × 2 seeds) | 12.5 min |
| λ_lyap (11 β × 3 seeds) | 1.3 min |
| generic-W spin-glass control (11 β × 3 seeds) | 2.2 min |
| **TOTAL** | **≈ 74.5 min** |

Hardware-dependent (single-core numpy); budget ~75–120 min on slower hosts. v1's comparable grid ran
64 min and was once killed by a background-task lifetime cap at 51 min — **run detached with
`python3 -u`** (buffering flag only).

### 7.2 THE EXACT VERDICT LAUNCH COMMAND (GATED — commit THIS file first)

```
cd foundation/experiments/ep_kuramoto
python3 -u edge_memory_v2.py --run --confirm-verdict
```

Refuses to run until `docs/EDGE_MEMORY_V2_PREREG_2026-07-05.md` is git-tracked AND clean
(`prereg_committed:1093`) AND the G2 calibration battery passes at run start (`run_verdict:1113`
aborts with no rows otherwise). Results → `experiments/ep_kuramoto/edge_memory_v2_results.json`.
