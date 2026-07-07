# PRE-REGISTRATION — THE NUMERICAL ATTRACTOR TEST: does the coupled CLR-ascent + LT-219-noise loop converge EMERGENTLY to K/D = 2/π? (2026-07-07)

**STATUS: EXPERIMENT PRE-REGISTRATION (no lake, no Lean node touched). This freezes — BEFORE any
verdict run — the coupled dynamics, the diverse-init spread, the anti-smuggling guard, the both-way
tokens, and the adjudicator thresholds for `experiments/ep_kuramoto/attractor_2pi.py`. The verdict run
is GATED: `attractor_2pi.py --run` REFUSES to execute unless THIS file is git-committed CLEAN
(`prereg_committed()`, copied from `edge_memory_v2.py:1093`). The orchestrator fires the verdict; this
note + the code are the frozen contract.**

**Tiers (never rounded up; a NULL is a result):** **KERNEL** (Lean node, blessed-three axiom basis, no
sorry) · **PROVEN-PAPER** · **DERIVED** (composed from labelled inputs) · **STANDARD** (textbook) ·
**IMPORTED** (external constant/result) · **EMPIRICAL** (measured) · **DESIGN-CHOICE** (a frozen rig
parameter) · **HYPOTHESIS / FRONTIER** (open) · **SPECULATIVE-GROUNDED** (a pre-run expectation reasoned
from in-tree facts, explicitly NOT asserted — the verdict decides).

---

## 0. THE QUESTION (frozen)

> **Does the coupled `(CLR coherence-ascent) ∩ (LT-219-derived-noise A9′)` loop converge EMERGENTLY to
> the effective coupling `β = K/D = 2/π = 0.63662` from a SPREAD of diverse initial couplings — with
> `2/π` NOWHERE hard-coded in the dynamics?**

This is the **L2 / T-PD dynamics** question (`TWO_OVER_PI_FINAL_STATUS_2026-07-07.md §2.5`), the last open
gap of the `K_c = 2/π` chain, in its **anti-smuggling** form. Prior rigs (`l2_precheck.py`) enforced the
ceiling with an **explicit** wall `g = K_eff − 2/π` (DUAL dual-ascent / PROJECT bang-bang) — the `2/π`
was TOLD to the homeostat, so a landing at `2/π` there proves nothing about EMERGENCE. This rig removes
the explicit wall entirely and asks whether the **derived noise law alone** lands the dynamics at `2/π`.

**Why it matters (the reframe, `TWO_OVER_PI_FINAL_STATUS §0`).** For a DRIVEN LEARNING substrate the
operating point is where the DYNAMICS lands, not the equilibrium BKT transition. `2/π` is already
**KERNEL** as single-vortex marginality (`F = (πK−2)ln(R/a) = 0 ⟺ K = 2/π`,
`VortexMarginality.lean:69`) and as the legality band-edge **locus** (`R₀(K/D) = τ* ⟺ K/D = 2/π`,
`BandEdge.lean`, KERNEL — where `τ* := R₀(2/π) = 0.30320246`, the standing import). The **only** gap
(L2) is proving the full CLR+A9′ loop CONVERGES to that boundary. **Closing L2 ⇒ `2/π` is DERIVED AS
THE DYNAMICS ATTRACTOR**, which would RETIRE item-4 (marginality = equilibrium-transition, the BKT
import) as UNNECESSARY for the operating-point claim. This rig does **not** prove L2 — it MEASURES, with
a pre-committed both-way adjudicator, whether the antecedent is even TRUE at bench scale.

**The standing prohibition is in force.** While the marginality import (item-4) stands, "`2/π` closed"
is FORBIDDEN. This rig cannot close it; a positive token would be **numerical support** for the L2
antecedent, not a proof (the proof needs the two-timescale controlled-Markov-noise SA machinery cited
in §7).

---

## 1. THE LOOP (frozen objects, each NAMED and tiered)

**Three couplings kept distinct** (same-value-wrong-object guard, `L1_STIFFNESS_SCOPING_2026-07-05.md`):
`[BARE-K]` the coupling field `K`; `[EFF-K_eff] = K/D = β` the OPERATING coupling this rig lands on;
`[RENORM-Υ]` the renormalized stiffness — **NOT** measured here (that is L1). The rig lands on `β`, and
the identification `β = 2/π ⟺ [RENORM-Υ] = 2/π` is L1 / `[H-STIFF]`, out of scope.

**The coupled dynamics** (frozen), integrated per slow step:

```
fast   (rate a):  a REAL stochastic sampler at fixed (K, D) → measures the coherence  I_φ
slow   (rate b):  CLR coherence-ASCENT on K :  K̇ = η [ R₀(K)·I_φ − 2K/r ]                    (NO 2/π)
A9′    (LT-219):  D relaxes toward   D_target = D_base + π·K·max(0, (I_φ − R₀_thr)/(1 − R₀_thr))  (NO 2/π)
observable     :  β(t) = K/D   (tracked; the fixed point measured)
```

| object | statement | tier | anchor |
|---|---|---|---|
| CLR ascent `K̇ = η[R₀(K)·c − 2K/r]` | gradient ASCENT of the certified CLR potential `V(K)=η[−c·log I₀(K)+K²/r]` | **KERNEL** | `CLR.lean` N-CLR-GRAD; `l2_precheck.py:204`; `EDGE_LAW_PINNING §0` |
| the well `K*(r) ≈ 2.72` (`r = 6.92`) | the unconstrained ascent attractor — `≫ 2/π`, INFEASIBLE | **IMPORTED (cert)** | `certs/clr_repulsion/repel_cert.py`; `l2_precheck.py:118` |
| LT-219 noise `D = π·K·max(0,(I_φ−R₀)/(1−R₀))` | derived BKT noise law, zero free parameters in the `π·K·Φ` term | **DERIVED** | `LT_MAP.md:243`; `MIGRATION_STRATEGY.md:55`; a9.rs:333 |
| `R₀(K) = I₁(K)/I₀(K)` | Bessel coherence ratio | **STANDARD** | `l2_precheck.R0`; `Bessel.lean` |
| cold baseline `D_base = 0.05` | the A9′ ANNEAL baseline noise the topological term rides on | **DESIGN / IMPORTED** | `RG_BRIDGE_IDENTITY §2.2`; `LT_1_20_REVIEW.md:22` |
| the DERIVED prefactor `π` | angular integral `½·2π` — the LEGAL structure (NOT `2/π`) | **DERIVED + NUMERIC** | `TWO_OVER_PI_FINAL_STATUS §2.1` |

**Vehicles (the fast layer).**
- **PRIMARY = `plm` (von Mises PLM ensemble).** `M` overdamped-Langevin oscillators in a unit mean
  field, `dθ = −K sinθ·dt + √(2D·dt)·ξ` (the imported EM convention). The stationary law is von Mises
  `∝ exp((K/D)cosθ)`, so the **measured** coherence `⟨cosθ⟩ → R₀(K/D) = R₀(β)` **EXACTLY** — this is the
  object `BandEdge.lean` is literally about (the per-bond von Mises order parameter), and the reduced-
  collective form the T-PD theorem itself proves (`TPD_THEOREM_2026-07-05.md`). The coherence EMERGES
  from the SDE; it is not a closed-form target. **DESIGN-CHOICE** (vehicle) riding a **KERNEL** object.
- **ROBUSTNESS = `lattice` (2D-XY).** The FROZEN `l2_precheck.fast_relax_and_measure_c` on the
  `edge_memory_v2` torus, reused **VERBATIM**. Here the nearest-neighbour bond coherence `⟨cos Δθ⟩` is
  collective-boosted ABOVE the two-body `R₀(β)`; this arm asks whether the primary reading survives that
  correction.

**Reuse discipline.** `attractor_2pi.py` imports `edge_memory_v2` (geometry, `DT`) and `l2_precheck`
(`R0`, `R0_scalar`, `fast_relax_and_measure_c`, the CLR drive) — **no fork of the physics**. The ONLY
new object is the LT-219 **noise homeostat** replacing `l2_precheck`'s explicit-`2/π` ceiling.

---

## 2. THE DIVERSE-INIT SPREAD (frozen)

`β_init ∈ {0.30, 0.50, 0.63662, 0.80, 1.20}` — the mandate spread: **well below**, **below**, **at**,
**above**, **well above** `2/π`. Set by `D0 = K0/β_init` (`K0 = 0.40`), so each init genuinely starts the
loop at a distinct operating point. `0.63662` starts AT `2/π` (a basin-stay probe); it is an INITIAL
CONDITION, **not** a target — the grep-guard scans the dynamics path, which never sees the init list.
The both-sides span (an init `< 2/π` AND an init `> 2/π`) is what makes ATTRACTOR-AT-2/π falsifiable as
a two-sided **basin**, not a lucky one-sided approach. Seeds `{401, 402, 403}` (fresh).

---

## 3. THE PARAMOUNT ANTI-SMUGGLING GUARD (frozen; the referee hunts exactly this)

`2/π` must **EMERGE** from `(coherence-ascent-up) ∩ (derived-noise-homeostat)` — it must NOT be a target.
The guard is **in code** and **bidirectional** (`grep_guard()`):

1. **DYNAMICS-PATH CLEAN.** `inspect.getsource` of the running dynamics — the agnostic homeostat, the
   scrambled homeostat, the CLR ascent, the coupled stepper, the von Mises fast layer — is scanned with
   **COMMENT and STRING/docstring tokens removed** (via `tokenize`), so a real smuggle (a NUMBER literal
   `0.6366`/`0.3032`, a `2.0/math.pi` expression, or a `K_BKT`/`tau_star` NAME **in the running code**)
   is still caught, while explanatory prose is exempt. It asserts NONE of `{2/pi, 0.6366, 0.63662,
   0.3032, K_BKT, R0(2.., tau_star, band_edge, band_target, TWO_OVER_PI}` appears. **Bare `π` is LEGAL**
   (the LT-219 prefactor = the DERIVED angular integral); only the composite `2/π` and its numeric
   shadows are FORBIDDEN.
2. **DETECTION TRIPS ON THE PLANTED CONTROL.** The guard asserts it FINDS the forbidden literal in the
   PLANTED positive-control path (`_planted_tau_star()`, `a9_noise_homeostat_planted()`) — proving the
   scan is not vacuous.

**The three homeostat arms:**
- **AGNOSTIC (PRIMARY, the verdict).** Threshold `R₀_thr = R₀(K_eff)` — the mean-field coherence the
  BARE coupling itself supports, a running function of `K` with NO reference to `2/π`, `τ*`, or any band
  target. **This arm's token is the verdict.**
- **SCRAMBLED-π (structure control — the mandated "run the 2/π-agnostic form; confirm the fixed point is
  NOT planted").** Identical agnostic threshold, but the DERIVED `π` prefactor swapped for `λ ∈ {2, 4}`.
  If the landing `β*` **MOVES** with `λ`, the fixed point TRACKS the derived structure — a planted `β*`
  would sit at `2/π` regardless of `λ`. (Pre-run spot-check, MEASURED: `λ=2 → 0.947`, `π → 0.919`,
  `λ=5 → 0.878` under a floored variant — `β*` moves monotonically with `λ`.)
- **PLANTED (positive control / smuggle demonstrator).** Threshold `τ* = R₀(2/π)` — the DEPLOYED
  band-target (`g2_sector_check.py:24`; a9.rs:333). Kept to arm the guard and to make explicit the
  finding of §5 (even TARGETING `τ*`, the noise-only law does not pin `2/π`).

---

## 4. THE FROZEN BOTH-WAY TOKENS + ADJUDICATOR (frozen BEFORE launch)

Per homeostat arm, over the diverse-init ensemble (mean over 3 seeds per init):

| token | condition | reading |
|---|---|---|
| **ATTRACTOR-AT-2/π** | ALL inits settled AND init-independent (β* spread ≤ `0.05`) AND `\|β* − 2/π\| ≤ 0.03` AND both-sides basin (an init `<2/π` and an init `>2/π` both reach the common β*) | `2/π` is the dynamics' attractor ⇒ **L2 empirically supported** at bench scale ⇒ item-4 retirement on the table |
| **ATTRACTOR-ELSEWHERE** | ALL settled AND init-independent AND `\|β* − 2/π\| > 0.03` | a single operating point, but **NOT** the marginality boundary — a MAJOR finding |
| **NO-ATTRACTOR** | not all settled, OR init-DEPENDENT finals (spread > `0.05`) | no single operating point |

**Settle criterion** (`extract_convergence`): on the last `TAIL_FRAC = 0.25` of `β(t)`, both the linear
tail **drift** `≤ SETTLE_DRIFT_TOL = 0.03` (a plateau, not a ramp) AND the tail **std** `≤
SETTLE_STD_TOL = 0.06` (the fast-layer coherence-noise floor in `β`). A run whose `K` collapses to
`K_FLOOR` is a **collapse-to-disorder** reading (visible in `K_final`) and adjudicates as
ATTRACTOR-ELSEWHERE at `β ≈ 0` if init-independent.

**Frozen constants** (`frozen_constants()` in code — the authoritative copy):
`K0 = 0.40`, `K_FLOOR = 1e-3`, `K_CAP = 20.0`, `η = 0.030`, `ρ_D = 0.040`, `D_base = 0.05`,
`D_LOW = 1e-3`, `N_SLOW = 1200`, `M_PLM = 768`, `n_fast_burn = 60`, `n_fast_sample = 100`,
`FAST_EVERY = 3`, `L_lattice = 16`, `r = R_STAR = 6.92`, `TOL_2PI = 0.03`, `BASIN_SPREAD_TOL = 0.05`,
`SETTLE_DRIFT_TOL = 0.03`, `SETTLE_STD_TOL = 0.06`, `SCRAMBLE_PREFACTORS = {2.0, 4.0}`,
`SEEDS = {401,402,403}`.

---

## 5. THE PRE-RUN EXPECTATION — SPECULATIVE-GROUNDED (explicitly NOT asserted; the verdict decides)

A pre-registered expectation, reasoned from in-tree facts and pre-run spot-checks, tiered
**SPECULATIVE-GROUNDED** — recorded so the run cannot be back-fit, **never** asserted as the result:

> **The AGNOSTIC (and even the PLANTED) noise-only law is expected NOT to land at `2/π`.** Analytic
> reason: with `D = D_base + π·K·Φ`, the LT-219 excess `Φ = max(0,(I_φ − R₀_thr)/(1 − R₀_thr))` is
> **zero** exactly at the edge (`I_φ = R₀_thr`), so the topological noise turns **OFF** there — whereas
> the band edge `D_high = π·K/2` (`BandEdge.lean`, `band_edge_D_high`) needs `Φ = 1/2`. That factor-of-2
> mismatch makes LT-219 a **proportional** controller with a steady-state **offset**: it regulates
> coherence toward `R₀_thr` but rests OFF the edge, so `β* ≠ 2/π`. (Pre-run spot-checks: the planted
> analytic fixed point of `π·β·Φ(β) = 1` is `β* ≈ 1.15`, not `0.637`; the von Mises agnostic arm
> collapses order to disorder; the lattice agnostic arm holds a live `β ≈ 0.71`.) If borne out, the
> verdict is **ATTRACTOR-ELSEWHERE** (or **NO-ATTRACTOR**), which is itself decisive: **`2/π` is NOT the
> emergent attractor of the noise law alone** — the explicit legality projection (which DOES reference
> `2/π`, i.e. item-4) is load-bearing. A surprise **ATTRACTOR-AT-2/π** would be the stronger, and more
> consequential, result. Both are pre-committed as MAJOR findings.**

This expectation binds nothing: the frozen adjudicator reads the actual `β(t)` and emits the token.

---

## 6. HONEST SCOPE — what this does and does NOT do

- **DOES:** measure, with a pre-committed both-way adjudicator and an in-code bidirectional
  anti-smuggling guard, where the coupled ascent+noise dynamics lands `β = K/D` from diverse inits,
  with `2/π` nowhere in the dynamics path.
- **DOES NOT:** prove T-PD / L2 (that is the Karmakar–Bhatnagar two-timescale SA theorem, §7, FRONTIER);
  derive `2/π` (KERNEL upstream; import is item-4); measure `[RENORM-Υ]` (L1); or license "`2/π`
  closed" (FORBIDDEN while item-4 stands). A positive token = **numerical support** for the L2
  antecedent at bench scale, tier **EMPIRICAL**, not a proof.

---

## 7. THE PROOF-SIDE TOOL (verified literature — cited, not used here)

The theorem this rig's antecedent feeds is three-timescale a.s. convergence under **controlled Markov
noise** (the fast von Mises chain carries memory, so the martingale-difference Borkar template does not
apply verbatim; `TPD_THEOREM §0`, gap G3-i). The available machinery:

> **Karmakar, P. & Bhatnagar, S. (2018).** *Two Time-Scale Stochastic Approximation with Controlled
> Markov Noise and Off-Policy Temporal-Difference Learning.* **Mathematics of Operations Research
> 43(1): 130–151.** DOI `10.1287/moor.2017.0855`; arXiv:1503.09105 (2015). **Thm 2.6 + Cor 1** — the
> two-timescale controlled-Markov-noise limiting-differential-inclusion result. **[IMPORTED — verified
> via web 2026-07-07: title, MOR vol 43 issue 1, pp. 130–151, DOI, and arXiv id all confirmed.]**

This is cited for the T-PD proof (a separate workflow); it is **not** invoked by this numerical rig.

---

## 8. THE GATE + LAUNCH PROTOCOL (frozen)

- **Smoke (ungated):** `python3 attractor_2pi.py --smoke` — machinery-real (von Mises `⟨cos⟩=R₀(β)`
  exact + a real loop moves β), grep-guard both-ways, extractor+adjudicator fire all three tokens on
  synthetics (both-way reachable), all arms + both vehicles integrate finitely. Writes
  `attractor_2pi_results_smoke.json`.
- **Verdict (GATED):** `python3 attractor_2pi.py --run --confirm-verdict` — REFUSES unless (i)
  `--confirm-verdict` is passed AND (ii) THIS prereg is git-committed CLEAN (`prereg_committed()`), AND
  (iii) the grep-guard passes at rig start (else abort, NO rows). Writes `attractor_2pi_results.json`.
  **The orchestrator fires the verdict. No git commits from the rig.**

---

*Sources (file:line, verified on disk 2026-07-07):*
`experiments/ep_kuramoto/attractor_2pi.py` (this rig), `edge_memory_v2.py:1093` (`prereg_committed`),
`edge_memory_v2.py:160` (`lattice_neighbors`), `l2_precheck.py:125,157,204` (`R0`,
`fast_relax_and_measure_c`, CLR drive), `g2_sector_check.py:24,299–312` (deployed A9′ `d_topology =
πKΦ(PAS)`, `Φ` with `τ*=R₀(2/π)`) · `Foundation/Rung0_Substrate/BandEdge.lean` (`band_edge_is_KBKT`,
`band_edge_D_high` — KERNEL: `R₀(K/D)=τ* ⟺ β=2/π`, `D_high=πK/2`), `VortexMarginality.lean:69`
(`vortex_marginality`, KERNEL), `CLR.lean` (N-CLR-GRAD) · docs: `TWO_OVER_PI_FINAL_STATUS_2026-07-07.md`
(§0 reframe, §2.1 the DERIVED π, §2.5 L2), `EDGE_LAW_PINNING_2026-07-04.md` (the constrained-ascent
statics, `r`-budget, repel cert), `TPD_THEOREM_2026-07-05.md` (reduced-collective T-PD, gap G3),
`RG_BRIDGE_IDENTITY_2026-07-05.md §2.2, §4.1–4.4` (A9′ noise, the T-PD needs, the cheap PRE-CHECK spec),
`LT_MAP.md:243` (LT-219), `MIGRATION_STRATEGY.md:55` (LT-219 formula), `L2_PRECHECK_2026-07-05.md`
(the explicit-wall precursor rig) · LITERATURE (web-verified): Karmakar & Bhatnagar 2018, *Math. of Op.
Research* 43(1):130–151, DOI 10.1287/moor.2017.0855, arXiv:1503.09105. This note touched no Lean node and
ran no lake. `2/π` stays IMPORTED; "closed" stays FORBIDDEN. No git commits.*
