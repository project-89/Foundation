## Scope and method

Read-only audit of every place the CLR ratio r = eta/lambda was swept, targeted, or fixed, from the LT-75 phase diagram (2026-02-19) through the foundation audits of 2026-07. Dates come from git (`git log --follow`), file mtimes for untracked `out/` artifacts, and journal headers. A 373-file summary of the LT-191 branch-map JSONs is in `scratchpad/r_audit/branchmap_table.tsv`. Numeric sanity checks (Bessel fixed points) were run in the scratchpad only.

## Timeline

**2026-02-19/20, LT-75.** r is an analytic crossing: r_BKT = 2K_BKT/R0(K_BKT) = 4.1993 (80:258-262; out/lt75 json). Sweeps in {4.1..20} only illustrate confinement above r_BKT (80:238,546). Imports K_BKT = 2/pi; nothing else.

**2026-02-23, LT-105 / LT-106.** LT-105 hard-codes r_BKT = 4.18 (108:555,718,898,1117) and finds a *different* r* by v_D^2 = 1/3: 5.377 at L=8, with FSS 5.889 (L=6) -> 4.949 (L=12) (json results[6]; registry 2175-2177). LT-106 root-finds r where R0(K*(r))^4 = 1/137.036 -> r_alpha = 4.184 (110:576-615; 110c:223-233; json), i.e. 137 is explicitly the target. 110c then corrects r_BKT to 4.1993 and notes 4.18 is *below* BKT (110c:252-258; journal lt106:62). No document reconciles 4.18/4.184/4.1993 as "the" r_BKT.

**2026-02-26 to 03-01, LT-183.** r_clr = 6.0 fixed, no criterion ("zero free parameters beyond r_clr=6.0", 184:20,1724; 184b:1958). Registry 3402-3405 motivates sweeping r_clr so alpha_D -> 1/137 near r ~ 4.18.

**2026-03-01, first r sweep.** 184b run at r = 5.5, 5.7, 5.8, 5.9, 6.0 and then 5.81..5.89 (out/lt183b_r*_bscan.log). The master derivation doc reports the da1 sign change at r = 5.82 by linear interpolation between 5.8 (+11.1) and 5.9 (-40.0), giving K_cross = 0.806 vs 8/pi^2 (master.md:65-72, 368-371; journal 03-01:50,123). The fine logs contradict this: da1 = +18..+29 at every r from 5.81 to 5.89 and -40 at 5.90 (e.g. r5.89 log:70, r5.9 log:70). The 5.82 value survives as the 191 script default (191:1011). Same day, emergent_clr.md derives r* = K_BKT/R0(K_BKT)^2 = 6.92 and r_cross = 5.76, and states "r_clr = 6.0 lies between" (emergent_clr.md:55-79; lt188:22-24).

**2026-03-02 to 03-06, LT-191.** 373 branch-map runs, r in 5.891-5.898 (grids in run_lt191_overnight_full.sh:38-45), chiral, FD-only, L=8 mostly. Per-file linear zero-cross of da1_fd (191:988-1006): L=8 median 5.89285, range 5.891-5.898; L=10 has a cross in 5/118 files. Aggregators give: dense DeltaOmega root 5.892721, occupancy 5.892608 (overnight_report:10-13; files=136, pure points=1157); branch-pure crossings 5.89186/5.89206/5.89354 (branch_pure_summary.json:104-141); paired-local model 5.893138 with CI [5.8914, 5.8955], and this model reports K* against target_K = 8/pi^2 (derivation_model report:2,21-24). The value 5.892665, adopted 2026-03-03 as "LT-191 exact coexistence calibration" (lt195 journal:34; coupled_vortex_skyrmion.py:53), matches no reported root.

**2026-03-06, reconciliation.** da1_vs_kbulk_L8.log (r = 5.893 fixed) prints six da1 = 0 crossings in K_bulk (1.17, 1.26, 1.43, 1.65, 1.80, 1.96; log:154-176); the journal retains only the 1.14 one (03-06:48). kbulk_at_crossing.py sweeps r in {5.891..5.894} x 6 seeds with target = 16/pi^2 hard-coded (script:109) and reports K_bulk = 1.597 +- 0.009 (full.log:45-46); journal:41 calls this consistent with "the paper's L=8 value 1.594".

**2026-03-07/08, derived r.** With K_bulk = 16/pi^2 and cos_eff = 2/3, r = 3K_bulk/R0_c(K_bulk) = 5.885; "code uses 5.893 (0.14%)" (path-b:114-118; theorem doc:99-103,308; kbulk_maxent_derivation.py:481). cos_eff_vs_L (r = 5.893 fixed) gives K_bulk(L=8) = 1.638 (cos_eff_vs_L.log:20).

**2026-03-13.** VP e-fold matching targets CODATA 137.035999 explicitly (journal:10-16) but does not touch r.

**2026-03-14/15/30, alpha paper.** Commit 48a537b05 adds r* = 5.8927 +- 0.0001 "136 branch-pure runs, 6 seeds, 4 r-values, L-independent at L=6,8,10" (paper.tex:655) and a K_bulk-vs-r table 1.636-1.639 (1484-1487). Commit 306a099c4 adds a second r*: bisect r until <K>_bulk = 16/pi^2 on the static chiral profile -> 5.954/5.882/5.907/5.905 for L = 6/8/12/16, "within 0.2% of r*_da1 = 5.893" (778-788; steps 12 at 597, 618). No script or artifact producing this table exists in the repo (searched scripts, out, alpha scripts dir). The same day r_star_first_principles.py (L=6) found no da1 sign change in [5.85, 5.95] (r_star_L6_s42.log:28-33), yet the paper keeps "confirmed at L=6". Commit b4877e5ae (03-30) states K_eq = 2.112 "at r = r* = 5.905" (748), while every production script runs at 5.893.

**2026-04-03/04, SOC paper.** r = r* ~ 5.9 in text (soc paper.tex:150), 5.893 in its scripts, 6.0 for the 2D test (581). The "2.73" is the unconstrained K well at r = 6.92 (UNIFIED_FUNCTIONAL:262; l2_precheck.py:34), not an r.

**2026-05-30 to 07-06, foundation.** COHERENCE_FIRST_FOUNDATION.md:397-407 verifies the overnight report, juxtaposes 5.892721 (spectral, no pi-target) with 5.905 (16/pi^2 target), and proposes a lambda-independence control that was never run (no artifacts; grep empty). EXP_KBULK_FSS_SPEC (05-31) plans an r*(L) flatness test vs 5.8927; no kbulk_fss outputs exist. LT-214 downgraded to HYPOTHESIS 2026-06-20 (registry:4228,4246). ep_kuramoto scripts (07-05) label both r* = 5.905 and r* = 6.92 as [IMPORTED] (l1_direct_check.py:56,96; l2_precheck.py:52-53).

## Conflicts (same purpose, different r)

1. da1 = 0 crossing: 5.82 (master.md:70) vs 5.8927 (paper:655) vs 5.893 (paper:788, skeleton:329) vs 5.892721 vs 5.892665 vs 5.893138 vs per-file 5.8954 (coarse log:36).
2. "r* derived from 16/pi^2": 5.885 (path-b:116) vs 5.905 (paper:785) vs 5.893 "code".
3. Marginality theorem part (i) uses r* = 5.905 (paper:748); every measurement behind parts (ii)-(iii) is at 5.893.
4. r_BKT: 4.18 (108, 110, lt105 journal) vs 4.1993 (80, 110c, lt75 json); r_alpha 4.184 (137-targeted).
5. Emergent r* = 6.92 (LT-188) vs 5.905/5.893, both later carried as imports.
6. r_min/r_c: 5.90 (paper:186) vs 4 (108:157) vs 6.0 (rg journal:17) vs 2.0 (rg_r_eff_flow.py:30); paper:186's "max R0/K = 0.339 at K = 0.97" is false (R0/K = 0.449 there; 0.339 is at K = 2.112).
7. K_bulk(L=8, r ~ 5.893): 1.597 (kbulk_at_crossing) vs 1.638 (cos_eff_vs_L; paper:701; theorem doc:97) vs 1.636-1.639 (paper:1484-1487).
8. Provenance of paper:655 ("136 runs, 6 seeds, 4 r") matches the kbulk run's 6x4 design, not the overnight sweep (24 seeds, 29 r, 136 files); L=6/L=10 "confirmation" contradicted by r_star_L6 log and the 5/118 L=10 crosses.

## Target imports

Every route that *derives* r imports a target: 137.036 (LT-106, 110c), 8/pi^2 (2026-03-01 K_cross check; derive_lt191_saddle_model), 16/pi^2 (kbulk_at_crossing, da1_vs_kbulk_direct, cos_eff_vs_L, path-b r = 5.885, paper's 5.905 bisection, r_star_first_principles). Only the raw LT-191 da1_fd/DeltaOmega zero-crosses and the LT-75/LT-188 Bessel identities (which import K_BKT = 2/pi) are target-free, and those give 5.8917-5.8955 and 4.199/6.92 respectively.