# EDGE-MEMORY TEST — VERDICT RUN (2026-07-05)

**STATUS: VERDICT RUN of the frozen pre-registration `docs/EDGE_MEMORY_PREREG_2026-07-04.md`
(gate commit `e7850dd`, verified committed AND clean before launch; the rig re-verified the gate
itself at launch — `edge_memory_test.py:prereg_committed:768`). Nothing in the prereg or the rig
was modified. The verdict below is VERBATIM from the frozen adjudicator (`adjudicate:608`,
prereg §3.4). No post-hoc reinterpretation. A NULL is a result.**

---

## 0. THE FROZEN VERDICT (verbatim)

> **NULL (exponential/fast everywhere — the tension is a LAW)**

Adjudicator trace (lattice, the PRIMARY vehicle): `n_power_marginal_beta = 0`,
`marginal_plateau_len = 0`, `n_bulk_beta = 5`, `low_beta_is_bulk = True`. The frozen NULL
condition (§3.4: NO POWER-MARGINAL β AND no plateau — the plateau definition REQUIRES ≥1
certified POWER-MARGINAL cell inside it) fired because **zero cells anywhere in the grid
certified a POWER token** under the four frozen anti-mirage teeth.

**Said plainly, as the prereg demands (§3.4): the edge-memory law is REFUTED on this substrate
at this rig's frozen certification standard; the durable-vs-differentiable tension is likely a
LAW.** This is the fourth consecutive memory-law NULL (after `BASIN_CREDIT_T_2026-07-04`,
`OMEGA_VEHICLE_TEST_2026-07-04`, and the SU(2)/skyrmion assessment) — and the first one taken
AT criticality, the regime the ω-arc explicitly left open. The last open regime has now been
probed and did not certify.

**Honest scope of the NULL (per-cell truth, reported not relabeled):** the NULL token's
parenthetical "exponential/fast everywhere" is the frozen rule's fixed wording. The per-cell
record is more structured than that wording: the disordered bulk IS exponential/fast, and the
ordered side (β ≥ 1.0) is MARGINAL (τ_e 15.6 → 1028 time-units, power-FAVOURED by ΔAIC up to
+12344) — but its SHAPE was never certified scale-free: all 17 power-favoured marginal cells
failed the DECADE-STABILITY tooth (slope drift 0.26–0.87 vs the frozen ≤ 0.25; the 18th, a
flagged under-equilibrated cell, failed it at 1.61 alongside ΔAIC), the guard built precisely
to kill stretched-exponential / crossover / lazy-log-log mirages. Under the frozen prereg a
power-law claim that cannot be certified is NOT a power law. Verdict: NULL, as frozen.

---

## 1. Gate verification (before launch)

- Prereg committed at `e7850dd` — "foundation: EDGE-MEMORY PREREG frozen + rig smoked — THE GATE
  COMMIT (verdict armed, not run)" — and `git status --porcelain` clean on both
  `docs/EDGE_MEMORY_PREREG_2026-07-04.md` and `experiments/ep_kuramoto/edge_memory_test.py`.
- The rig's own gate (`--confirm-verdict` + `prereg_committed()` git-tracked-clean check,
  `edge_memory_test.py:853-858`) passed at launch.
- No budget ladder exists in the frozen prereg; the run executed exactly as frozen
  (§3.0: L = 96, β grid of 11, seeds {42, 43, 44}, D = 1, dt = 0.01, N_BURN = 40000,
  N_RECORD = 40000, SAMPLE_EVERY = 5). Runtime 3851.2 s (64.2 min) — under projection.
- Launch provenance note: a first identical launch was killed at ~51 min by the session
  harness's background-task lifetime cap (no output written, no OOM, rig blameless); the run
  was relaunched detached with `python3 -u` (interpreter output-buffering flag only — no rig or
  prereg modification) and completed. Results: `experiments/ep_kuramoto/edge_memory_results.json`.

---

## 2. Per-β aggregated labels (frozen 2/3-majority, `adjudicate:608`)

### 2.1 Lattice (PRIMARY — 96×96 XY torus, the honest BKT geometry)

| β | agg. label | seed labels (42/43/44) |
|---|---|---|
| 0.20 | **BULK** | BULK / BULK / BULK |
| 0.35 | **BULK** | BULK / BULK / BULK |
| 0.50 | **BULK** | BULK / BULK / BULK |
| 0.63662 (=2/π) | **BULK** | BULK / BULK / BULK |
| 0.80 | **BULK** | BULK / BULK / BULK |
| 1.00 | MARGINAL-UNRESOLVED | M-U / M-U / M-U |
| 1.12 (lattice-BKT ref) | MARGINAL-UNRESOLVED | M-U / M-U / M-U |
| 1.30 | MARGINAL-UNRESOLVED | M-U / M-U / M-U |
| 1.60 | MARGINAL-UNRESOLVED | M-U / M-U / M-U |
| 2.00 | MARGINAL-UNRESOLVED | M-U / M-U / OTHER |
| 3.00 | MARGINAL-UNRESOLVED | M-U / M-U / M-U |

Zero POWER-MARGINAL β ⇒ plateau = 0 by the frozen definition ⇒ NULL. The 6-β contiguous
marginal run (1.00–3.00) does NOT count as a plateau because it contains no certified POWER cell
(`_plateau:585` requires one) — this is the frozen rule doing what it was frozen to do.

### 2.2 Generic-W control (SECONDARY — N=256 dense random-sign, spin-glass class, NOT BKT)

**BULK at all 11 β, all 3 seeds** (33/33). τ_e range 0.41–3.82 (max at β=3.00); r_mean stays
0.048–0.077 throughout (never orders at these β with D=1). The expected ORDINARY-POINT
marginality did not even appear — the generic vehicle is fast-memory EVERYWHERE on this grid.
The lattice-vs-generic contrast (wide marginal window vs none at all) is therefore consistent
with the marginal window being lattice/BKT-specific — reported as corroboration only; it cannot
rescue a shape that did not certify.

---

## 3. Per-β per-seed tokens and diagnostics (lattice, PRIMARY A(t))

Frozen teeth: POWER requires decades ≥ 2.0 ∧ ΔAIC ≥ 10 ∧ r²_pow ≥ 0.98 ∧ drift ≤ 0.25 ∧
curv_ratio ≥ 3 ∧ α ∈ (0.01, 2.0). τ_e marginal ≥ 5.0, bulk ≤ 0.5 (time units).

| β | seed | r̄ | fit token | ΔAIC(exp−pow) | r²_pow | α | drift | curv_ratio | decades | τ_e | marg | λ_lyap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 42 | 0.011 | AMBIGUOUS(unclassified) | −76 | 0.964 | 2.855 | 0.58 | 0.7 | 1.00 | 0.52 | 0 | +0.077 |
| 0.20 | 43 | 0.011 | **EXPONENTIAL** | −159 | 0.947 | 3.075 | 0.79 | 0.3 | 0.94 | 0.51 | 0 | +0.074 |
| 0.20 | 44 | 0.012 | **EXPONENTIAL** | −190 | 0.954 | 2.844 | 0.82 | 0.3 | 0.95 | 0.53 | 0 | +0.081 |
| 0.35 | 42 | 0.014 | AMBIGUOUS(unclassified) | −237 | 0.950 | 2.595 | 0.87 | 0.4 | 1.07 | 0.63 | 0 | +0.211 |
| 0.35 | 43 | 0.014 | **EXPONENTIAL** | −315 | 0.939 | 2.684 | 1.00 | 0.2 | 1.06 | 0.62 | 0 | +0.194 |
| 0.35 | 44 | 0.014 | **EXPONENTIAL** | −497 | 0.928 | 2.740 | 1.14 | 0.0 | 1.02 | 0.63 | 0 | +0.176 |
| 0.50 | 42 | 0.018 | **EXPONENTIAL** | −409 | 0.929 | 2.400 | 1.05 | 0.3 | 1.24 | 0.79 | 0 | +0.294 |
| 0.50 | 43 | 0.018 | **EXPONENTIAL** | −457 | 0.899 | 2.383 | 1.48 | 0.1 | 1.16 | 0.78 | 0 | +0.295 |
| 0.50 | 44 | 0.020 | AMBIGUOUS(unclassified) | −78 | 0.957 | 2.172 | 0.56 | 1.0 | 1.31 | 0.82 | 0 | +0.265 |
| 0.63662 | 42 | 0.025 | AMBIGUOUS(unclassified) | −280 | 0.923 | 1.848 | 1.13 | 0.5 | 1.51 | 1.05 | 0 | +0.297 |
| 0.63662 | 43 | 0.025 | **EXPONENTIAL** | −635 | 0.898 | 1.902 | 1.56 | 0.1 | 1.44 | 1.05 | 0 | +0.314 |
| 0.63662 | 44 | 0.026 | AMBIGUOUS(unclassified) | −634 | 0.921 | 1.946 | 1.28 | 0.4 | 1.55 | 1.11 | 0 | +0.295 |
| 0.80 | 42 | 0.050 | AMBIGUOUS(pow-r2=0.94) | +2824 | 0.944 | 1.434 | 0.18 | 4.5 | 2.39 | 1.98 | 0 | +0.323 |
| 0.80 | 43 | 0.049 | AMBIGUOUS(unclassified) | −2152 | 0.876 | 1.571 | 1.57 | 0.5 | 2.16 | 1.98 | 0 | +0.274 |
| 0.80 | 44 | 0.047 | AMBIGUOUS(unclassified) | −162 | 0.935 | 1.485 | 0.96 | 1.3 | 2.23 | 1.92 | 0 | +0.344 |
| 1.00 | 42 | 0.289 | AMBIGUOUS(slope-drifts(0.45),pow-r2=0.97) | +5126 | 0.974 | 0.315 | 0.45 | 3.1 | 2.57 | 15.77 | 1 | +0.216 |
| 1.00 | 43 | 0.240 | AMBIGUOUS(exp-not-worse-shape(curv_ratio=2.0),slope-drifts(0.87),pow-r2=0.96) | +1988 | 0.957 | 0.322 | 0.87 | 2.0 | 2.57 | 15.61 | 1 | +0.251 |
| 1.00 | 44 | 0.337 | AMBIGUOUS(slope-drifts(0.42)) | +7882 | 0.985 | 0.263 | 0.42 | 4.4 | 2.57 | 17.44 | 1 | +0.314 |
| 1.12 | 42 | 0.454 | AMBIGUOUS(slope-drifts(0.27)) | +7684 | 0.987 | 0.161 | 0.27 | 5.1 | 2.52 | 81.93 | 1 | +0.147 |
| 1.12 | 43 | 0.452 | AMBIGUOUS(slope-drifts(0.26)) | +12344 | 0.996 | 0.139 | 0.26 | 10.1 | 2.52 | 106.71 | 1 | +0.153 |
| 1.12 | 44 | 0.542 | AMBIGUOUS(slope-drifts(0.39)) | +8334 | 0.989 | 0.147 | 0.39 | 5.5 | 2.52 | 100.16 | 1 | +0.289 |
| 1.30 | 42 | 0.512 | AMBIGUOUS(slope-drifts(0.53),pow-r2=0.98) | +4793 | 0.980 | 0.121 | 0.53 | 3.5 | 2.45 | 250.46 | 1 | +0.042 |
| 1.30 | 43 | 0.428 | AMBIGUOUS(slope-drifts(0.47)) | +6364 | 0.987 | 0.112 | 0.47 | 4.6 | 2.45 | 267.34 | 1 | +0.132 |
| 1.30 | 44 | 0.615 | AMBIGUOUS(slope-drifts(0.57)) | +5487 | 0.983 | 0.111 | 0.57 | 4.0 | 2.45 | 281.97 | 1 | +0.242 |
| 1.60 | 42 | 0.693 | AMBIGUOUS(slope-drifts(0.61)) | +3889 | 0.981 | 0.085 | 0.61 | 3.4 | 2.36 | 566.29 | 1 | +0.261 |
| 1.60 | 43 | 0.742 | AMBIGUOUS(slope-drifts(0.39)) | +6460 | 0.992 | 0.076 | 0.39 | 6.1 | 2.36 | 668.51 | 1 | +0.140 |
| 1.60 | 44 | 0.527 | AMBIGUOUS(exp-not-worse-shape(curv_ratio=2.5),slope-drifts(0.77),pow-r2=0.97) | +2480 | 0.971 | 0.093 | 0.77 | 2.5 | 2.36 | 412.68 | 1 | +0.118 |
| 2.00 | 42 | 0.711 | AMBIGUOUS(slope-drifts(0.61)) | +3105 | 0.981 | 0.064 | 0.61 | 3.3 | 2.27 | 682.22 | 1 | +0.118 |
| 2.00 | 43 | 0.516 | AMBIGUOUS(slope-drifts(0.57)) | +3284 | 0.982 | 0.065 | 0.57 | 3.5 | 2.27 | 600.00 | 1 | +0.056 |
| 2.00 | 44 | 0.113 | AMBIGUOUS(unclassified) [flagged: under-equilibrated, §5.2] | −5304 | 0.862 | 0.351 | 1.61 | 0.3 | 2.27 | 45.86 | 1 | +0.066 |
| 3.00 | 42 | 0.864 | AMBIGUOUS(slope-drifts(0.44)) | +2923 | 0.990 | 0.038 | 0.44 | 4.5 | 2.09 | 1014.79 | 1 | +0.160 |
| 3.00 | 43 | 0.867 | AMBIGUOUS(slope-drifts(0.41)) | +3240 | 0.991 | 0.036 | 0.41 | 5.2 | 2.09 | 1028.30 | 1 | +0.007 |
| 3.00 | 44 | 0.498 | AMBIGUOUS(exp-not-worse-shape(curv_ratio=2.9),slope-drifts(0.33)) [flagged §5.2] | +1698 | 0.977 | 0.057 | 0.33 | 2.9 | 2.09 | 590.06 | 1 | +0.020 |

No τ_e was censored (A(t) crossed 1/e inside every record). Secondary corroborating
autocorrelations (global-r and bond-energy fluctuation) were AMBIGUOUS almost everywhere —
reported per prereg §2.1, not adjudicated.

### 3.1 τ_e marginality profile (median over seeds, time units)

0.52 (β=0.20) → 0.63 → 0.79 → **1.05 (β=2/π)** → 1.98 → 15.77 (β=1.00) → 100.16 (β=1.12) →
267.34 → 566.29 → 600.00 → 1014.79 (β=3.00). The marginality onset sits between β=0.80 and
β=1.00, bracketing the lattice's own BKT reference β≈1.12 — NOT at the mean-field import
β=2/π=0.63662, exactly as the prereg's same-word guard §1.4/§3.5(2) predicted (the 2/π import is
a von-Mises/mean-field connectivity coordinate; at β=2/π the 2D lattice is still in its
disordered bulk, τ_e=1.05, r̄=0.025).

### 3.2 The marginal WINDOW extent

Contiguous marginal (τ_e ≥ 5.0) run: **β = 1.00 → 3.00, all 6 grid cells, every seed** (18/18
cells marginal; the two flagged under-equilibrated cells included). This is a WINDOW, not a
point — but under the frozen rule it counts for nothing toward CONFIRMED because no cell inside
it certified POWER: the window is marginal-UNRESOLVED, loudly and verbatim.

---

## 4. Bulk controls and FSS/anti-mirage diagnostics

- **Disordered-bulk control (β ≤ 0.80): PASS as predicted.** All 15 cells non-marginal (the
  frozen BULK label, `_cell_label:566`, = not-marginal); β ≤ 0.63662 has τ_e 0.51–1.11 with the
  exponential decisively favoured (ΔAIC −76…−635) and the power fit additionally rejected by
  α > 2 out of the physical band. Precision note: the STRICT λ_mem-bulk criterion τ_e ≤ 0.5 was
  met by zero cells (the fastest was 0.51 at β=0.20) — the adjudicated BULK labels rest on
  non-marginality, per the frozen §2.5 rule. The lowest-β cell aggregates BULK
  (`low_beta_is_bulk = True`) — the CONFIRMED precondition that failed was the plateau, not the
  control.
- **Both bulks fast:** disordered side τ_e 0.51–1.11; there is no ordered-side "bulk" in the BKT
  picture (the QLRO phase IS the candidate critical phase) — the frozen design's two-control
  structure is the low-β bulk + the generic vehicle, both delivered fast/none-marginal.
- **FSS window:** frozen cap t_hi = 0.02·L²/K = 184.32/β time units (`fss_cap_time:273`).
  Fitted spans reached 2.57 decades (β=1.00) down to 2.09 (β=3.00) — the ≥2-decade requirement
  for a scale-free claim was MET on the entire marginal side (the L=96 choice did its job; this
  NULL is not an insufficient-range artifact).
- **Anti-mirage teeth, what actually fired:** on the 18 marginal cells the ΔAIC tooth passed
  17/18 (+1698…+12344; the one failure is the flagged under-equilibrated β=2.00 s44 cell at
  −5304), r²_pow ≥ 0.98 passed 13/18 (passing range 0.980–0.996), curv_ratio ≥ 3 passed 14/18
  (up to 10.1 — the exponential genuinely fails by SHAPE at the window centers), α-band passed
  18/18, decades ≥ 2 passed 18/18. **The decade-stability tooth failed 18/18** (drift
  0.26–1.61) and was the SOLE failed tooth in 12/18 cells. The verdict is single-tooth: the tail is not scale-free at this rig's
  standard — the log-log slope systematically STEEPENS (α_2nd-half > α_1st-half in all 18/18
  marginal cells; e.g. β=1.12 s43: 0.131 → 0.167; β=3.00 s43: 0.033 → 0.047).
- **Runs-z reported as diagnostic** (prereg §2.2 note): |z| ~ 35–61 on both models at n ≈
  1220–3677 lag points — as the prereg anticipated, absolute runs tests are unusable at this n;
  the curvature RATIO carried the shape adjudication.
- **λ_lyap (SECONDARY, not adjudicated):** +0.074…+0.344 across the entire lattice grid,
  DECREASING toward zero with depth (β=3.00: +0.007…+0.160). The §1.6-predicted sign crossing
  to negative (stiff bowl) did NOT appear at L=96 on this grid — plausibly because r̄ ≤ 0.87
  (vortices still present in every cell), whereas the smoke's negative reading was a 16×16
  cold patch. Reported honestly as a secondary-diagnostic miss; no adjudication weight.

---

## 5. Honest post-run observations (OBSERVATIONS, labeled; the verdict above is unchanged)

1. **[OBSERVATION — the NULL is single-tooth and directional.]** Every marginal cell failed
   certification on decade-stability alone or in combination, and the drift is universally a
   STEEPENING — the empirical decay is FASTER-than-power in the tail. Two candidate physical
   readings, deliberately left unadjudicated: (i) genuine BKT/QLRO corrections at finite L and
   finite window (log-corrections, vortex-pair contributions, and the approach to the FSS cap
   all steepen effective slopes) — under this reading a longer/larger rig might certify; (ii)
   the marginal window is a slow CROSSOVER (stretched-exponential-like), i.e. the third kind of
   memory does not exist here — under this reading the NULL is final. **This rig, as frozen,
   cannot distinguish (i) from (ii), and therefore the frozen rule correctly refused the POWER
   token.** Deciding between them requires a NEW pre-registered test (larger L / longer window /
   equilibration-hardened), NOT a rescue of this one (house rule, as in
   `HARMONIC_SECTOR_FRONTIER_2026-07-04 §8.1`).
2. **[FLAG — under-equilibration, the prereg's own §4.2 gate.]** r(β) is non-monotone for 2/3
   seeds on the ordered side (seed43 at β=1.30, 2.00; seed44 at β=1.60, 2.00 [r̄=0.113], 3.00
   [r̄=0.498]). N_BURN=40000 (400 time units) under-anneals deep-QLRO vortex pairs at L=96.
   Under-equilibrated cells superimpose coarsening on the stationary decay, which STEEPENS
   measured tails — a mechanical contributor to observation 1(i). Flagged per the prereg's own
   sanity gate; the verdict stands as frozen.
3. **[OBSERVATION — nearest miss, stated but not rounded.]** β=1.12 seed43: ΔAIC +12344,
   r²_pow 0.996, curv_ratio 10.1, 2.52 decades, α=0.139, τ_e=106.7 — drift 0.26 vs the frozen
   ≤ 0.25. The frozen rule refuses by 0.01. It stays refused. (Never round up.)
4. **[OBSERVATION — exponents track QLRO qualitatively.]** Fitted α falls continuously through
   the window, 0.32 → 0.036 (β=1.00 → 3.00), the continuously-varying-exponent signature of a
   marginal phase; magnitudes run ~1.4–2.2× the pure spin-wave η/2 = 1/(4πβ) (e.g. β=1.12:
   0.139–0.161 vs 0.071; β=3.00: 0.036–0.038 vs 0.027). EMPIRICAL; consistent with
   spin-wave-plus-corrections; not certified scale-free, hence carries no verdict weight.
5. **[OBSERVATION — the 2/π import location behaved exactly as the same-word guard predicted.]**
   The lattice's marginality onset brackets its OWN BKT (β between 0.80 and 1.12), not the
   mean-field 2/π; at β=2/π the lattice patch is disordered-bulk. This was pre-declared (§1.4)
   and is NOT evidence against the import — but it must be said plainly: **this first
   potentially-independent dynamical probe of the τ* anchor returned no corroborating
   edge-memory signature at 2/π on the honest-BKT geometry, and no certified signature anywhere
   else either.**
6. **[OBSERVATION — generic control cleaner than expected.]** The spin-glass vehicle produced no
   marginal point at all on this grid (expected ORDINARY-POINT at its own β_c^gen; its
   transition evidently lies outside/beyond this β range or is glass-suppressed). The
   BKT-specificity contrast (lattice-window vs generic-nothing) survives, attached to an
   uncertified window.

## 6. What this does to the program (stated per the prereg's stakes)

The prereg staked it: NULL ⇒ *"the edge-memory law is REFUTED on this substrate; the
durable-vs-differentiable tension is a LAW — say it."* Said: **on every substrate probed to
date — deep basin (T>0 credit), generic-ω, static-topological, and now the critical phase at
the edge — no mechanism has produced certified durable-AND-differentiable memory. The tension
is likely a LAW of this substrate class.** The constrained-ascent (KKT boundary) law candidate
(`EDGE_LAW_PINNING_2026-07-04.md`) loses its hoped-for empirical face from this test: living at
the edge, as measured here, means marginal SLOW memory (τ_e up to ~10³) whose scale-freeness
could not be certified — not the clean algebraic third-kind memory the law predicted. The
statics half (band edge = BKT line, kernel-certified) is untouched; the dynamics half remains
FRONTIER with this NULL now on its ledger.

## 7. Provenance

- Prereg: `docs/EDGE_MEMORY_PREREG_2026-07-04.md`, frozen at commit `e7850dd`, clean at launch.
- Rig: `experiments/ep_kuramoto/edge_memory_test.py` (unmodified; gate self-enforced at launch).
- Command (frozen, prereg §6): `python3 edge_memory_test.py --run --confirm-verdict`
  (relaunched with `python3 -u`, buffering flag only, after a harness kill of the first attempt).
- Results JSON: `experiments/ep_kuramoto/edge_memory_results.json` (94,090 bytes; includes
  frozen constants echo, all 66 cells, adjudication, runtime 3851.2 s).
- Run log: session scratchpad `edge_memory_verdict_run.log`.
- Verdict appended nowhere else: per the executing task's instruction ("do NOT modify the
  prereg"), the prereg §6-style below-freeze-line verdict append was deliberately NOT performed;
  this document is the verdict record. The prereg file remains byte-identical to `e7850dd`.

---

## REFEREE ERRATUM + AUDIT RESULT (adversarial pass, 2026-07-05 — appended per punch list; the frozen verdict above is UNCHANGED)

Reproduction: BIT-EXACT (two cells re-run in isolation; every float identical; gate commit verified;
prereg+rig byte-identical to e7850dd before and after). The frozen NULL stands as the recorded
outcome of this prereg. The referee's audit then establishes:

1. **READING (iii), now dominant: the sole failed tooth is INSTRUMENT-DOMINATED.** The decade-
   stability drift (the only tooth that failed, 18/18) is driven by the biased ACF normalization
   (1−t/N) plus a point-count drift split that fits α_2nd on the last ~0.3 decades where the bias
   peaks. **A pure ground-truth power law at the observed exponents FAILS the frozen tooth through
   this bias alone at every β ≥ 1.12** — the tooth was unpassable for genuine power laws in this
   regime. **Debiasing the actual re-simulated data flips both tested window cells to certified
   POWER with exponents landing on the QLRO (spin-wave) predictions**, while leaving the bulk and
   generic controls untouched.
2. **Consequence (mandated): "the durable-vs-differentiable tension is a LAW" must NOT be banked
   on this run.** Honest ledger line: *NULL as frozen; sole failed tooth shown by referee to be
   estimator-bias-dominated; v2 prereg (unbiased ACF ÷(N−t), LOG-LAG drift split, hardened
   equilibration) is MANDATORY and is predicted to certify the window.* A new prereg, not a rescue.
3. **Never-round-up corrections to this report:** r²_pow ≥ 0.98 is **12/18 raw, not 13/18**
   (β=1.30 s42 = 0.9799 was refused by the rig's own token; the 13 came from table rounding).
   λ_lyap minimum is **+0.007, not +0.074** (§4 transcription). Equilibration wording: β=3.00 s44
   (r=0.498) is a cross-seed anomaly, not an r-monotonicity violation; the true monotonicity flags
   are s43@{1.30, 2.00} and s44@{1.60, 2.00}.
4. **v2 rule fix:** pre-register a named token for a marginal-but-shape-uncertified window — the
   current NULL's fixed parenthetical ("exponential/fast everywhere") is contradicted by the
   per-cell record it summarizes (a 6-β contiguous marginal window, power-favoured to ΔAIC +12,344).
