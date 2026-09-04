# PREREG — K_bulk finite-size scaling and the L-dependence of the da₁ = 0 crossing, v5 (repair draft)

**STATUS: DRAFT. NOT RUN. NOT FROZEN.** Registers nothing until a fresh FATAL-capable referee passes it and it is hashed into a new `FREEZE.json`. No frozen file and no reference physics script was modified; no seed re-rolled. Intake `docs/intake/KBULK_FSS_2026-09-03/`, creditless, DEVELOPMENT tier, `EXP-LT-218`; Claude Fable 5.1, `prereg` workstream, on `R_SELECTION_AUDIT.md` §6.3 and `READOUT.md` §8.1. Repairs the 3 fatal / 5 major / 4 minor items of `referee/PREREG_REFEREE_v5_DRAFT.md`, marked **[Rn]**; *measured* numbers recomputed here (`scratchpad/opus_prereg/`).

**Why v5 exists.** v4.1's per-bond max-norm flag never fired at 600,000 steps in 16/16 runs — ~100 alive unprunable bonds flicker across the 1e-12 seeding threshold every window — so Q1–Q3 went undecided while the quantity of interest was stationary from ≈13k steps. v5 gates on that quantity (§2), runs the L-sweep under it (§3), adds the r-audit's discriminating test (§4).

## 1. Object identity

**Object I — Shannon-CLR K-relaxation**: v4.1 §1 unchanged — frozen driver `kbulk_fss.py` on the frozen 184b module, chiral vortex ring at **R_ring = nn_dist·L/4** (`:637,699`), verdict mode, cold, exact κ_dyn − κ_geom = Δ_bond + Δ_pop decomposition, three-way bulk-set split, per-window graph-channel state. Only §2's criterion changes.

**Object II — LT-191 da₁ calibration**: `191_lt191_clr_kernel_da1_calibration.py`, unmodified, as `run_lt191_overnight_full.sh` invokes it — `--fd_only --no_mass_window --continuity_guard --guard_min_overlap 0.70 --guard_max_dE 0.08 --n_b 7 --b_max 1e-3 --downfold_alpha_so π` **plus `--fast_lobpcg` and `--spec_interval 80`**, which come from the shell's defaults, not the script's (`:1046,1048`), and change the CLR equilibrium K field and hence da₁ **[R6]**; they reach stage 0a (`:349`), the birth steps (`:383`) and the living-scan relaxations (`:610`), while `:323` and `:413` force `use_lobpcg=True`. Per (r, L, seed, direction): acoustic equilibration → 30 birth steps → chiral equilibration → dense `eigh` of an N×N complex Hamiltonian (N = 2L³) at B = 0, then 15-point frozen and 14-point living Peierls scans, continuity-guarded; da₁_fd = a₁(living) − a₁(frozen).

**Ring radius, named once [R1].** Object II hard-codes **R_ring = L·nn_dist/3** (`:284`) with no CLI flag, so moving Q4 to L/4 would mean editing a frozen script. **Crossing and consequence therefore both live on L/3**; Object I keeps L/4 and its v4.1 pin; neither may choose afterwards. *Measured* static plateau (κ_geom over L = 16–48; midrange ± half-range) at r = 5.8927: **0.9963 ± 0.0011 (L/4)**, reproducing v4.1's pin 0.9965 ± 0.0012, and **0.9935 ± 0.0032 (L/3)**. u_geom = 0.0012 stays Object I's constant; Object II is widened by the r-local L/3 half-range, *measured* 0.0023–0.0061 over r ∈ [5.867, 5.960] **[R11]**.

## 2. Convergence criterion: bulk-mean stationarity

m_w is the 2000-step window average of K_bulk over the K > 0.1 set (`windows[].k_bulk_window`), B_w its trailing N-window block mean. Registered: **N = 10**, **N_c = 3**, earliest fire w = 41 (step 84,999). **Verdict-converged** at the first window where four conditions hold for N_c consecutive w: (1) |B_w − B_{w−N}| ≤ τ_arm; (2) |B_w − B_{w−3N}| ≤ τ_long,arm; (3) |n̄_bulk(w) − n̄_bulk(w−N)| ≤ max(1%, 2 bonds); (4) **Σdt ≥ 40 − 1e-6** across the trailing 4N windows.

**On (4) [R4].** *Measured* over all 8,507 recorded windows in `results/runs/*.json`: `sum_dt == 40.0` holds **0 times** (recorded 40.000000000000654), so a v4-style equality reproduces `NOCONVERGE` by floating point, while `dt_end == 0.02` in all 8,507, so the "dt sat at dt_max" gloss never bites. The 37 windows below 40 − 1e-6 are all at w = 0 (min 32.210): the guard is **untested outside w = 0**.

**On τ — symmetric by construction [R3, R9, R12].** τ_arm = 0.90·s_arm(N), τ_long,arm = 0.90·s_arm(3N), with s_arm(k) the *measured* sd of B_w − B_{w−k} in **calibration stage S0c**: seeds 101–108 per arm per L, 300,000 steps, disjoint from verdict seeds, excluded from every fit, frozen before any verdict run. No constant crosses arms (AGENT §0 Prime Directive). Magnitudes on the frozen gate8 set at L = 8: per-run window sd 0.0060 (A, lag-1 autocorrelation +0.264) and 0.0109 (C2′, +0.155), so **s_A(10) = 0.00344, s_A(30) = 0.00354, s_C2′(10) = 0.00566, s_C2′(30) = 0.00564** → τ_A = 0.0031, τ_long,A = 0.0032, τ_C2′ = τ_long,C2′ = 0.0051. v4's "0.003 ≈ 1.1 sd" was wrong by ~25%: 0.003 is 0.87 s_A.

**Audit tail, registered.** Each run continues 50 windows (100,000 steps) past the fire step; the OLS slope of m over that tail must satisfy |slope| ≤ 0.010 per 100,000 steps, one extension allowed; failing twice makes the run `DRIFT-SUSPECT`, excluded from fits and counted against f(L), with κ over all runs and over survivors both reported, a > 2·SEM difference flagged **[R10]**. **Per-run value:** the four metrics on the K_arr snapshot at the **end of the tail** — a fixed 100,000 steps downstream of the stopping decision, so not selected on the flatness that stopped the run — with K_bulk(run) the tail mean of m.

**Firing table** — the rule applied post hoc to the 16 frozen gate8 runs (L = 8, r = 5.893), τ from those same runs: a demonstration, not the calibration, which comes from S0c. **Fires 16/16.**

```
run      fire step (w)   B_fire   diff vs 600k   tail slope/100k
A  s1    196,999 (97)    1.6053      +0.0055         -0.0018
A  s2    114,999 (56)    1.6067      -0.0023         -0.0022
A  s3     92,999 (45)    1.6057      +0.0011         +0.0041
A  s4     88,999 (43)    1.5969      -0.0037         +0.0009
A  s5    100,999 (49)    1.5995      -0.0022         -0.0020
A  s6    192,999 (95)    1.6056      +0.0056         -0.0024
A  s7     98,999 (48)    1.6078      +0.0032         +0.0013
A  s8     92,999 (45)    1.6060      +0.0030         +0.0005
C2' s1    96,999 (47)    1.5528      -0.0007         -0.0022
C2' s2    88,999 (43)    1.5596      -0.0057         +0.0002
C2' s3    90,999 (44)    1.5084      +0.0024         +0.0041
C2' s4    88,999 (43)    1.5042      -0.0040         -0.0022
C2' s5    88,999 (43)    1.5296      +0.0035         -0.0020
C2' s6   100,999 (49)    1.5074      -0.0092         -0.0051
C2' s7    94,999 (46)    1.5171      -0.0073         -0.0011
C2' s8   112,999 (55)    1.4997      -0.0035         +0.0072
```

A median 99,999 (88,999–196,999); C2′ median 92,999 (88,999–112,999); tail flags 0/16.

**Systematics, registered as disclosure [R3, R10, R12].** Against a 300,000-step late reference (m over w ≥ 150) rather than the noisy last-10-window mean, the *measured* stopping bias in κ is +0.0008 (A) and −0.0004 (C2′) for B_fire, +0.0005 / −0.0005 for the tail-mean estimator; the A − C2′ **differential is +0.0011 κ**, spanning **+0.0006…+0.0021** over c_τ ∈ [0.6, 1.5] while A's median stop moves 90,999 → 148,999 and C2′'s 88,999 → 120,999 — the value is robust, the stop time is not. Symmetrising τ does not remove the differential, so **u_stop = 0.0021** is registered as a named systematic on the Q2 margin. Composite response (fire ∧ |tail slope| ≤ 0.010) under planted drift: 16/16 pass at zero, 15/16 at −0.005, **8/16 at −0.010, 0/16 at −0.015** (fires 12/16), 0/16 at −0.020 and −0.030; a drift ≥ 0.015/100k therefore yields f(L) = 0 and `KBULK-FSS-DRIFT-L{n}`, not a verdict. **The flicker population is reported, not gated:** per (arm, L) the max-norm delta, 1e-12 crossings, relabel jumps, n_pruned/alive/zombie, dt and the v4 C7 table.

## 3. The L-sweep (Q1, Q2) under the new criterion

Arms A and C2′ at **L ∈ {6, 8, 10, 12}**, seeds 1–8 at L = 6, 8, 10 and 1–4 at L = 12; **L = 16, seeds 1–4, conditional** on f_A(12) ≥ 0.75 and median L = 12 wall inside the stage cap, entering a fit only if all four converge. Verdict mode, cold, r = 5.893 on Object I's L/4 vortex, max_steps 600,000, wall cap 5,400 s. Reported per (arm, L): κ_dyn, κ_geom, Δ_bond, Δ_pop, Δ, f(L), three-way split, C7.

v4.1 §7 carries over verbatim: per-run Δ fitted on Δ∞ + a/L and Δ∞ + a/L² under **two-model agreement**, the **misfit clause** h_boot × sqrt(χ²/dof), widening by u_geom = 0.0012 onto κ_dyn,∞ = Δ∞ + 0.9965, **δ = 0.010**, ≥ 4 verdict-converged runs per cell, |κ∞(i) − κ∞(ii)| as a named systematic, Q2 per component with **DISTINCT before INDISTINCT** at ≥ 3 sizes, Q3 reported-only. **New:** Q2's INDISTINCT window widens to ±(δ + u_stop) = ±0.0121 and DISTINCT requires the CI to exclude 0 by more than u_stop — the stopping bias points toward DISTINCT, the program prior, so it is paid for on that side. S keeps its v4.1 definition but is weak here: §2 stops near the reference's own 100k return, so H_pin's +0.015 cannot be inherited. A **power table is required before freeze** from `--power` at the measured per-run sd over shapes {flat, +0.3/L², +0.08/L}: P(PASS/FAIL/INCONCLUSIVE) for κ_dyn,∞ ∈ {0.975, 0.985, 0.995, 1.000, 1.005} and P(Q2-DISTINCT) for offsets {0, 0.005, 0.010, 0.015}; disclosure only, quoted in the readout's first paragraph.

## 4. Q4 — does the da₁ = 0 crossing plateau in L?

`paper.tex:655` gives r*_da₁ = 5.8927 ± 0.0001 and calls the crossing "L-independent: confirmed at L = 6, 8, and 10". The record does not support the parenthesis, and the LT-105 analogue — a *different* observable (v_D² = 1/3 crossover, `vortex_clr_equilibrium_theorem.md:120-127`, no surviving JSON) — drifts 5.889 → 5.377 → 5.103 → 4.949 over L = 6–12, all `converged:false`.

**Design.** L ∈ {6, 8, 10, 12}: **8 seeds at L = 6, 8; 6 at L = 10; 4 at L = 12** **[R8c]**, both sweep directions (a registered factor, not a nuisance). Grid, in order: **coarse** {5.60, 5.65, …, 6.10} (Δr = 0.05, 11 pts); **symmetric extension** {4.80…5.55} and {6.15…6.90} (Δr = 0.10, 8 + 8 pts) only if the coarse window brackets no sign change, so upward drift is not undetectable by construction **[R8b]**; **fine** Δr = 0.005 across the bracket (11 pts).

**Root rule — multiplicity is a result, not an operator's choice [R2].** The frozen `estimate_zero_cross` (`:988-1006`) returns the **first** sign change in list order and never looks for another; the directions feed r in opposite order, so with ≥ 2 crossings r*_up and r*_down are different roots and a midpoint would average them. Registered instead: the analyzer re-sorts each sweep into **ascending r** and enumerates **all** sign changes in the fine window; more than one at any sweep at an L ⇒ `Q4-MULTICROSS-L{n}`, **no verdict at that L**, all roots reported. A midpoint forms only if up and down **bracket the same interval**, else the seed is dropped and counted; on single-crossing branch-pure sweeps the analyzer must match `estimate_zero_cross` to 1e-12 (C5). **Branch purity:** a sweep enters only if ≥ 6 of its 11 fine points are branch-pure with the sign change between two of them; fewer than half the sweeps qualifying drops that L (`Q4-NOPURE-L{n}`).

**Interval estimator [R8c].** Percentile and BCa bootstraps under-cover at these n — *measured* coverage 0.787 and 0.799 at n = 4, half-width 0.76–0.78 sd against t's 1.45 sd — and PLATEAU is an *equivalence* test on that interval, so under-coverage favours the program prior. Registered: a **Welch t 95% interval** on the per-seed midpoints, widened in quadrature by h_hyst(L) = mean over seeds of ½|r*_up − r*_down|; bootstrap reported as disclosure.

**δ_r is measured, not asserted [R7].** The only scatter in the record (crossings 5.891–5.898 at L = 8) is exactly the reference grid span [5.8910, 5.8980] (`run_lt191_overnight_full.sh:38-45`), censored at both edges. **S0r** — verdict-excluded, at L = 6 with 8 seeds × 2 directions on the fine grid — measures σ̂, the per-seed midpoint sd; **δ_r = max(0.010, 2σ̂)**, frozen before the verdict stage; if 2σ̂ > 0.040, half the L/3 band width, Q4 returns `Q4-UNPOWERED`.

**Decision, DRIFT first [R8a].** CI is the widened t-interval of r*(12) − r*(8). (1) h_hyst > δ_r at any L ⇒ INCONCLUSIVE, the hysteresis width being the result; (2) **DRIFT** iff CI excludes 0 **and** |r*(12) − r*(6)| > δ_r; (3) **PLATEAU** iff not DRIFT, CI ⊆ [−δ_r, +δ_r] **and** |r*(12) − r*(6)| ≤ δ_r — the monotone veto closing the joint-satisfiability gap; (4) else INCONCLUSIVE. Under `Q4-NO-L12` the rule runs on r*(10) − r*(6) with δ_r rescaled by the L-lever ratio (1/6 − 1/10)/(1/8 − 1/12) = **1.600** **[R8d]**. Registered power (2,000 trials per cell, n = 8/8/6/4, δ_r = max(0.010, 2σ)), regenerated at the S0r-measured σ before freeze:

```
sigma  delta_r  h_true   P(PLATEAU|plateau)  P(DRIFT|LT-105)  P(DRIFT|0.02 per dL=4)
0.002   0.010    0             1.000              1.000               1.000
0.005   0.010    0             0.847              1.000               1.000
0.010   0.020    0             0.832              1.000               0.914
0.010   0.020   0.010          0.588              0.998                 -
0.020   0.040   0.030          0.191              0.856                 -
```

**The consequence, registered in advance.** Conditional on PLATEAU with value r̄*, r̄* goes into the **static** κ_geom(r) table — per-bond fixed point K = (r/2)cos(Δθ)R₀(K) on the **L/3** chiral profile, mean over K > 0.1, no dynamics, **no bisection** — at L = 16–48. Prediction: the **whole plateau interval** [min_L κ, max_L κ] lies inside [0.990, 1.010]. *Measured*, that band is **r̄* ∈ [5.892, 5.941]**; at r = 5.8927 the interval is [0.9903, 0.9966], inside by 0.0003, so the reference value sits on the band's lower lip and a plateau at 5.885 falsifies the prediction. Verdicts: CONSISTENT (whole r̄* CI inside), INCONSISTENT (outside), EDGE (straddles). On L/4, **reported only**, the band is [5.869, 5.941]; the lower edges differ by 0.023 ≈ 0.8 δ_r, registered here so the radius cannot be chosen after r̄* is known. The L/3 slope dκ/dr = 0.255 maps δ_r = 0.030 to Δκ = 0.0077, 77% of the band: the consequence is never sharper than one band width. DRIFT carries the audit's conclusion — no target-free operating point, r a third import beside z = 4 and K_BKT = 2/π; INCONCLUSIVE leaves `paper.tex:655` unsupported.

## 5. Controls

**C1 analyzer self-tests**, 100% of 20 noise seeds, before freeze; v4.1 §6 cases (a)–(h) unchanged. New Q4 cases: (i) constant r* + N(0, σ̂) at the **S0r-measured** σ̂ → PLATEAU, replanted at σ = δ_r/2 where it must not always pass **[R7]**; (j) LT-105 shape → DRIFT; (k) h_hyst = 2δ_r → INCONCLUSIVE; (l) r*(12) − r*(8) = 1.5δ_r, tight CI → not PLATEAU; (m) two planted crossings at L = 8 → `Q4-MULTICROSS-L8`; (n) disjoint up/down brackets → seed dropped; (o) r*(6, 8, 12) = 5.95/5.92/5.895 → DRIFT, never PLATEAU. **C2** planted-convergence pair: the driver rule against an independent reimplementation on a synthetic windows record, agreeing on fire step and B_fire to 1e-12, including one with `sum_dt = 39.999999` that must **not** fire. **C3 shuffled-cos null on Object II** (L = 8, 4 seeds, both directions, fine grid): the C2′ bond-index permutation applied to the cos array before the da₁ scans — a crossing near 5.89 without spatial structure would make it a property of the per-bond cos distribution, not of the vortex. Reported, no token. **C4** analyzer κ_geom against driver to 1e-6, both radii. **C5** root-estimator equality. **C6** decomposition identity and three-way split to 1e-12, final-step against end-of-tail. **C7** graph-channel table per (arm, L).

## 6. Honesty gates and registered priors

Reported whatever the outcome, in the readout's first two paragraphs: the v4.1 structural finding; §2's drift blindness below ≈0.010/100k and u_stop; the L/3-versus-L/4 discrepancy with both bands pre-quoted; the Q1 and Q4 power tables; and all six findings of v4.1 §0 — r chosen by the target on both routes, static geometry alone giving κ ≈ 0.9965, K_BKT entering nowhere, the Fiedler channel being the disconnected-graph fallback in 99.99% of calls. No seed re-rolled; a crash gets one rerun at the same seed; analyzer, grid and prereg hashed together before the first frozen-stage launch. **Priors.** *Program:* Q1 PASS, Q2 DISTINCT, Q4 PLATEAU near 5.893 and CONSISTENT. *Author:* Q1 FAIL (P ≈ 0.9 if Δ ≈ −0.02 persists), S ≈ 0; Q2 DISTINCT for Δ_pop, uncertain for Δ_bond; **Q4 P(PLATEAU) ≈ 0.25, P(DRIFT) ≈ 0.30, P(INCONCLUSIVE) ≈ 0.45**, driven by branch purity, hysteresis and multiplicity at L ≥ 10; given PLATEAU, P(CONSISTENT) ≈ 0.5, the band's lower lip being 0.0003 from the reference value.

## 7. Compute and staged budget with stop rules [R5]

*Measured* single-threaded and uncontended: `eigh` on a complex Hermitian N×N takes 0.091 s (N = 432), 2.00 s (1024), 16.79 s (2000), local exponents 3.57 and 3.18, projecting 87–96 s at N = 3456; `equilibrate_clr` at `spec_interval = 80` with LOBPCG runs 13,449 / 5,182 / 4,027 steps/s at L = 6 / 8 / 10. A **complete warm r point** is 30 `eigh` calls **plus 200,000 CLR steps** — 60,000 in the r-continuation (`:312`) and 14 × 10,000 in the living scan (`:604`), the half the first v5 draft omitted — and each invocation's first r is cold, adding ≈670,000 more (`:337,367,397`). Per warm point: **17.6 s (L = 6), 99 s (8), 554 s (10), ≈2,800 s (12)**; a Q4 cell of seeds × 2 directions × 22 points costs **≈2.0 / 10.3 / 41.5 / 139 core-h**. Object I under §2 stops at ≈190,000 steps including the tail, so the 56-run §3 grid is ≈9 core-h against v4.1's 19.

**S0, required before any stage at that L launches:** time **one complete cold and one complete warm r point**, both directions, at each L — not an `eigh` call — and record σ̂ (S0r) and s_arm (S0c). **Stop rule:** a stage whose projected cost from those timings exceeds its cap does not launch (`Q4-BUDGET-L{n}`); one exceeding its cap mid-flight is stopped and reported as stopped. **Gated accelerator, L = 12 only:** shift-invert Lanczos (`eigsh(sigma = E_prev, k = 8)`) in a new analysis-side script, never an edit to the frozen one, admitted only if on a registered 20-point subset at L = 6 and L = 8 it reproduces full-`eigh` da₁_fd to 1e-9, agrees on branch purity everywhere and never loses the tracked state; else L = 12 is dropped (`Q4-NO-L12`). Stage caps (core-h): S0 ≤ 2; §3 ≤ 12; Q4-L6 ≤ 3; Q4-L8 ≤ 14; Q4-L10 ≤ 50; Q4-L12 ≤ 60 **and only via the accelerator**; C3 ≤ 4. Total ≤ 145 core-h, ≈15 h wall on 10 cores.

## 8. What this cannot establish

**That the dynamics selects 16/π².** Static geometry at r ≈ 5.9 already supplies κ ≈ 1 at every L on both radii, r was chosen by the target on both documented routes, and K_BKT enters nowhere. A Q1 PASS is what "the dynamics does nothing" also returns.

**A derivation of r.** Even PLATEAU + CONSISTENT leaves r an empirical operating point with no theorem behind it: no kernel-checked statement derives r, the Lean layer has r as a universally quantified real whose only relation to a coupling is a hypothesis binder, and the spine axioms are not Lean declarations at all. Nor is it a plateau at the sizes that matter: Q4 measures r*(L) at L ≤ 12 and feeds a static table at L = 16–48, and the LT-105 analogue was still moving at L = 12.

**Equilibration.** §2 is a stationarity test on one scalar, blind to drifts below ≈0.010 per 100,000 steps and carrying the measured stopping bias above. `verdict-converged` means the bulk mean and population were stationary at the registered tolerance over 80,000 steps and did not drift measurably over the next 100,000 — not that the microscopic state has equilibrated. The flicker population shows it has not, and the Σdt guard has never been exercised.

**Anything outside the two named objects.** Statements hold for the frozen Shannon-CLR relaxation at radius L/4, or the LT-191 da₁ machinery at radius L/3 with `--fast_lobpcg --spec_interval 80`, each on the 3-diamond chiral vortex profile. They transfer to neither the co-evolving `da1_spontaneous_vortex.py` protocol (v4.1 Arm B, erratic in L) nor to each other: **Q4's r̄* is not a prediction for Object I's κ**, the two vortices differing. Nothing speaks to spectral steering on a connected graph, and Q3 stays reported-only, since corr(1/L, L) = −0.98 over L = 6–12. DRIFT or INCONCLUSIVE would not show the crossing is meaningless — only that it does not supply an L-stable operating point.
