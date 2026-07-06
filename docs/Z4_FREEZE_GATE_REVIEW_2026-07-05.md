# z=4 KEYSTONE — FREEZE-GATE REVIEW VERDICT (adversarial, uninvolved reviewer; 2026-07-05)

**VERDICT: FREEZE-READY-WITH-AMENDMENTS.** The protocol design of
`KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md` is adversarially sound on all four axes its own §4.6
step-1 demands. Two REQUIRED-BEFORE-FREEZE completions; the run is BLOCKED until both land.

## Sound (verified by the reviewer, with receipts)
- **B_fb repair CLEAN, knob-free**: the signed gap B_fb* = 1−λ₂(P) deterministically excludes the
  bipartite −1 parity mode (canon_metrics.py:262-267; blocked-cert JSON B_fb ∈ [9.3e-14, 1.15e-13]);
  NO free parameter; the known bias direction is ADVERSE to the hypothesis (penalizes diamond:
  0.134 < SC 0.167 < BCC 0.191) and disclosed pre-data. Precision fix: state the signed gap is
  applied UNIFORMLY on all realizations (never SLEM), replacing §4.2's loose "up to the mirror".
- **C_per_site double-/N fix CORRECT, verified numerically**: canon K̄ = zK/2N exactly (diamond
  4·2.1706/(2·216) = 0.020098 = the recorded value), so ρ is already intensive and the cert's extra
  /N was a spurious ×216/250 penalty on BCC. The prereg's Ĉ = I_φ·ρ (no further /N) is right.
- **Falsifiers genuinely both-way** (3σ_Δ symmetric; NULL migrates as an .empirical negative node).
- **Blindness lock SOUND**: the 2026-06-20 pre-leak lock stands; the leaked raw-I_φ ordering lived
  at FULL SYNC (a different regime from the verdict's partial-order point), and the SECONDARY Ĉ
  fully degenerated in the leak — entirely unseen. Recommended: operationalize "reduced evidential
  weight" as: the un-leaked secondary Ĉ carries the decisive blind weight.
- **Pre-flight §4.7 runnable**; two minor refinements (size-stability also at the D* operating
  point; define the 10× machine-noise floor operationally).

## REQUIRED-BEFORE-FREEZE (blocking)
1. **Pin τ_PLM = 0.30320246 in the frozen protocol + cert.** The cert currently runs
   `canon_metrics.compute_NPD_canon` at its stale numpy default **τ = 0.7** (canon_metrics.py:293;
   not overridden at z4_capital_cert.py:130) — neither old-canon 0.3 nor the decalibrated
   τ* = R₀(K_BKT) = 0.30320246 (LT-03; engine commit 1b46c82b). The secondary verdict Ĉ rides on
   NPD whose cluster structure materially changes with this threshold (0.3032 ⟺ Δθ ≤ 72.4° vs
   0.7 ⟺ Δθ ≤ 45.6°). A load-bearing unfrozen dial — pin it, and freeze τ_PAS = 0.5 and
   β_npd = 0.1 explicitly while there. Add to the §4.6 diff-check.
2. **Lock the z=3/5/6/hyperhoneycomb competitor coordinates from cited crystallographic sources**
   (or drop hyperhoneycomb with that reported). §4.3 / freeze-gate step-1 cannot pass otherwise.

## Nice-to-have (non-blocking)
Add as reported diagnostic columns: K_bulk = z·K_BKT² (= 16/π² at z=4; G2_SECTOR_G:48,51) and the
CLR-SCHA screening z-dependence — the week's quantitative hooks, vs Leg-3's measurements.

## Companion
`Z4_CONSTRAINED_ASCENT_2026-07-05.md` (the reformulation): z=4 as the ACTIVE-CONSTRAINT boundary of
coherence ascent over topologies — the Edge Law inversion applied to lattice selection; the
topology-space analogue of `edge_law_pinned` stated as the theorem-shape; four candidate walls with
predicted active-set signatures; z=4 stays SELECTED/IMPORTED until one candidate carries g_top.
Adds the NEW OBSERVABLE for the run: the active-set signature (which constraint is tight at the
crystallized state; is the topology-space multiplier > 0).
