# KBULK-FSS v4.1 readout (EXP-LT-218, PREREG_KBULK_FSS_v4.1)

Registered Q1 power (`out/power_table.json`, sha256 `67536fc5e05a..`, 400 noise seeds, sd 0.0055, cells 8/8/8/4 at L = 6/8/10/12, two-model agreement + misfit clause): flat: P(PASS | 1.000) = 0.34, P(FAIL | 0.977) = 0.83; +0.3/L^2: P(PASS | 1.000) = 0.24, P(FAIL | 0.977) = 0.94; +0.08/L: P(PASS | 1.000) = 0.28, P(FAIL | 0.977) = 0.79. Q1 is a live equivalence test with LOW PASS power at this budget. Section 0.6 fallback finding (stated whether or not Q2 is DISTINCT): in stage 0c the Fiedler channel is mostly the reference's disconnected-graph fallback (lambda_2 = 0, component labels as v_2; the chiral {cos > 0} bond graph is already disconnected statically at every L and pruning shatters it further), so the structural term is a uniform offset on alive bonds plus drive on bridging dead bonds, not spectral steering; Q2 tests whether that term depends on the spatial arrangement of the same bond histories. Measured (C7): A L=8: lambda_2-zero fraction 1.000, n_comp(end) 519.6, giant 0.433; C2p L=8: lambda_2-zero fraction 1.000, n_comp(end) 418.8, giant 0.186.

- Tier: DEVELOPMENT (grants no rung, claim, or packet credit)
- Analyzer: `analyze_kbulk_fss.py` sha256 `a899a048ebe210b693cf63d1c537cb925a7c9df8814854b90d46c0d23948a8ad` (analyze_kbulk_fss v4.1 (PREREG_KBULK_FSS_v4.1 section 7))
- Generated: 2026-09-03T23:13:35+00:00; runs dir `/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/13191e92-6712-4f33-ae50-f25d78a73ec8/scratchpad/wayfaring-kbulk/06_intelligence/coherence_lattice/experiments/fss/out/runs`; 69 run files loaded (Arm A 8, C2' 8); 0 unreadable
- kappa = K / (16/pi^2), 16/pi^2 = 1.6211389383; delta = 0.01; band [0.99, 1.01]; KAPPA_GEOM_INF = 0.9965 (registered), U_GEOM = 0.0012; bootstrap seed 20260903, 2000 resamples

## Terminal token: `KBULK-FSS-A-NOCONVERGE-L8`

- Q token: `KBULK-FSS-A-v4 | Q1-INCONCLUSIVE | Q2bond-INCONCLUSIVE | Q2pop-INCONCLUSIVE | flags none`
- Gate tokens: `KBULK-FSS-A-NOCONVERGE-L8`; gates pending/incomplete: none
- Flags: none

## 0. Static baseline (analyzer-computed, chiral-ring phases, r = 5.893) and the registered plateau constant

| L | n_bonds | n_geom | kappa_geom | n_zombie | n_neg | plateau |
|---|---|---|---|---|---|---|
| 6 | 864 | 240 | 0.98516 | 234 | 390 |  |
| 8 | 2048 | 554 | 1.00485 | 560 | 934 |  |
| 10 | 4000 | 1070 | 0.99572 | 1048 | 1882 |  |
| 12 | 6912 | 1838 | 0.99354 | 1868 | 3206 |  |
| 16 | 16384 | 4286 | 0.99709 | 4402 | 7684 | yes |
| 20 | 32000 | 8322 | 0.99554 | 8586 | 15084 | yes |
| 24 | 55296 | 14250 | 0.99750 | 14826 | 26208 | yes |
| 32 | 131072 | 33652 | 0.99531 | 35038 | 62336 | yes |
| 40 | 256000 | 65296 | 0.99713 | 68352 | 122266 | yes |
| 48 | 442368 | 112524 | 0.99691 | 118310 | 211410 | yes |
| 64 | 1048576 | 265620 | 0.99722 | 280126 | 502450 | yes |

- plateau L >= 16: values [0.99709, 0.99554, 0.9975, 0.99531, 0.99713, 0.99691, 0.99722]; min 0.99531, max 0.99750, **midrange 0.99641** (half-range 0.00109), mean 0.99667 +- sd 0.00087; registered KAPPA_GEOM_INF = 0.9965, U_GEOM = 0.0012; midrange - registered = -0.00009 (tol 0.002) -> **OK**; half-range <= U_GEOM: True
- (reported only) unweighted fits of the whole table: (i) c + a/L intercept 0.99818, (ii) c + a/L^2 intercept 0.99754; source: kbulk_fss.static_table_entry

## Gates (PREREG v4.1 section 5)

- Identity (L=8, seed 42, r=5.893, 3 reps each side, first-in-fresh-process): driver 1.5846991719 vs reference 1.5846991719; |d| = 0.000; sigma_rep = 0.000; tol = max(2e-3, 3 sigma_rep) = 0.002; fields exact: {'n_alive': True, 'n_bulk': True, 'converged': True, 'k_bulk_mean_bitwise': True, 'k_eq_sha256': True} -> **PASS**
  - planted-convergence pair (L=6, seed 1, tol 0.05): flag fired both = True, K_eq sha256 equal = True, |dK_bulk| = 0.000000000000 -> PASS
  - warm-cache reference rerun: warm 1.598664 vs cold 1.584699; warm - cold = 0.01397
  - Fiedler counting shim: active True, calls [1250, 1250, 1250], lambda_2-zero calls [1249, 1249, 1249], K_eq bit-exact with the reference: True, legacy_return == k_bulk_mean: True -> OK
- Anchor (16 legacy L=8 runs sequential in ONE process, seeds 1-8 x r in {5.892, 5.893} = the registered warm object): n=16/16, mean K_bulk = 1.6013 (sd 0.0093, SEM 0.0023), kappa 0.9878; window [1.588, 1.606] -> **PASS**
  - r=5.892: n=8, mean 1.5985, sd 0.0112
  - r=5.893: n=8, mean 1.6041, sd 0.0067
  - cold (fresh process each, r=5.893, the verdict object): n=8/8, mean 1.5963 (sd 0.0111, kappa 0.9847); warm8 - cold8 (paired, 8 seeds) = 0.00778; warm16 - cold8 = 0.00497; CACHE-SENSITIVE = False (threshold 0.009); Q1-Q3 and S are stated for the cold object

| pos | seed | r | cache | K_bulk | kappa_dyn | kappa_geom | n_alive | n_bulk | tier1 |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 5.892 | cold | 1.60973 | 0.99296 | 1.00440 | 803 | 372 | False |
| 1 | 1 | 5.893 | cold | 1.60872 | 0.99234 | 1.00485 | 803 | 373 | False |
| 2 | 2 | 5.892 | cold | 1.58212 | 0.97593 | 1.00440 | 814 | 380 | False |
| 3 | 2 | 5.893 | cold | 1.60179 | 0.98807 | 1.00485 | 799 | 375 | False |
| 4 | 3 | 5.892 | cold | 1.59749 | 0.98541 | 1.00440 | 798 | 375 | False |
| 5 | 3 | 5.893 | cold | 1.61843 | 0.99833 | 1.00485 | 801 | 365 | False |
| 6 | 4 | 5.892 | cold | 1.60398 | 0.98942 | 1.00440 | 811 | 372 | False |
| 7 | 4 | 5.893 | cold | 1.60422 | 0.98956 | 1.00485 | 809 | 375 | False |
| 8 | 5 | 5.892 | cold | 1.58339 | 0.97672 | 1.00440 | 808 | 381 | False |
| 9 | 5 | 5.893 | cold | 1.59864 | 0.98612 | 1.00485 | 800 | 374 | False |
| 10 | 6 | 5.892 | cold | 1.60814 | 0.99198 | 1.00440 | 802 | 372 | False |
| 11 | 6 | 5.893 | cold | 1.60251 | 0.98851 | 1.00485 | 801 | 373 | False |
| 12 | 7 | 5.892 | cold | 1.60879 | 0.99238 | 1.00440 | 821 | 370 | False |
| 13 | 7 | 5.893 | cold | 1.59932 | 0.98654 | 1.00485 | 805 | 376 | False |
| 14 | 8 | 5.892 | cold | 1.59424 | 0.98341 | 1.00440 | 799 | 376 | False |
| 15 | 8 | 5.893 | cold | 1.59917 | 0.98645 | 1.00485 | 809 | 372 | False |

| cold seed | cache | K_bulk | kappa_dyn | n_alive | n_bulk |
|---|---|---|---|---|---|
| 1 | cold | 1.58962 | 0.98056 | 811 | 380 |
| 2 | cold | 1.59930 | 0.98653 | 811 | 371 |
| 3 | cold | 1.60985 | 0.99304 | 794 | 372 |
| 4 | cold | 1.59464 | 0.98366 | 803 | 375 |
| 5 | cold | 1.60390 | 0.98937 | 798 | 374 |
| 6 | cold | 1.58999 | 0.98078 | 801 | 377 |
| 7 | cold | 1.60721 | 0.99141 | 798 | 372 |
| 8 | cold | 1.57609 | 0.97221 | 811 | 380 |

- gate8 (verdict mode L=8 Arm A, seeds 1-8, cold 8/8): n=8/8, verdict-converged 0 (seeds []), f_A(8) = 0.000 (need >= 0.75); tier-1 fired 0, wall-capped 0 -> **FAIL**

## Per-(arm, L) table (verdict-converged runs; all-runs final-step means in brackets)

### Arm A

| L | n | n_conv | f | fit? | kappa_dyn +- SEM [all] | kappa_geom | delta +- SEM | delta_bond +- SEM [all] | delta_pop +- SEM [all] | n_dyn | n_geom | both/dyn_only/geom_only | pct5/50/95 (K) | n_killed | n_zombie | tier2 | wall_cap | collapsed | C5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 8 | 0 | 0.00 | n | - +- - [0.9862] | - | - +- - | - +- - [-0.1912] | - +- - [0.1726] | - | - | -/-/- | -/-/- | 1030.0 | 560.0 | 0 | 0 | 0 | - |

### Arm C2p

| L | n | n_conv | f | fit? | kappa_dyn +- SEM [all] | kappa_geom | delta +- SEM | delta_bond +- SEM [all] | delta_pop +- SEM [all] | n_dyn | n_geom | both/dyn_only/geom_only | pct5/50/95 (K) | n_killed | n_zombie | tier2 | wall_cap | collapsed | C5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 8 | 0 | 0.00 | n | - +- - [0.9334] | - | - +- - | - +- - [-0.2610] | - +- - [0.1896] | - | - | -/-/- | -/-/- | 1030.0 | 560.0 | 1 | 0 | 0 | - |

## C7 graph-channel state per (arm, L) (all runs of the cell)

| arm | L | n | f | n_comp(end) | n_comp_live(end) | lambda_2-zero call fraction | giant fraction (end) | n_pruned | relabel_jumps (>= 70k) | relabel (all windows) | Fiedler calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 8 | 8 | 0.00 | 519.6 | 50.1 | 0.9999 | 0.4326 | 934.0 | 23941.75 | 26924.50 | 7500 |
| C2p | 8 | 8 | 0.00 | 418.8 | 121.5 | 0.9999 | 0.1857 | 934.0 | 22787.62 | 25648.12 | 7500 |

## Fits (Arm A; cells with >= 4 verdict-converged runs; L=16 only if all its runs converged)

- delta: not fittable (fewer than 2 cells with >= 4 verdict-converged runs); excluded cells {8: 'n_conv=0/8'}
- kappa_dyn: not fittable (fewer than 2 cells with >= 4 verdict-converged runs); excluded cells {8: 'n_conv=0/8'}
- delta_bond: not fittable (fewer than 2 cells with >= 4 verdict-converged runs); excluded cells {8: 'n_conv=0/8'}
- delta_pop: not fittable (fewer than 2 cells with >= 4 verdict-converged runs); excluded cells {8: 'n_conv=0/8'}

## S (L=8, cold verdict-converged Arm A runs, paired by run)

- S on kbulk_at_100k_legacy_return (the reference's 100k return; PRIMARY definition): not available (needs >= 2 pairs)
- S on the K_arr snapshot kbulk_at_100k (reported alongside): not available (needs >= 2 pairs)
- H_pin needs S >= +0.015; H_dyn predicts |S| < 0.005; excluded runs: {'not_cold': 0, 'no_legacy_return': 0, 'no_snapshot_at_100k': 0}

## Decisions (PREREG v4.1 section 7)

- **Q1-INCONCLUSIVE**: insufficient verdict-converged Arm A runs: L=6: n_conv=0<4; L=8: n_conv=0<4; L=10: n_conv=0<4; L=12: n_conv=0<4; delta fit not fittable: fewer than 2 cells with >= 4 verdict-converged runs
  - named systematic |kappa_inf(i) - kappa_inf(ii)| = -
- **Q2bond-INCONCLUSIVE**: only 0 qualifying sizes (need >= 3)
  - L=6: not qualifying (n_conv A=0, C2p=0 (need >= 4 in both))
  - L=8: not qualifying (n_conv A=0, C2p=0 (need >= 4 in both))
  - L=10: not qualifying (n_conv A=0, C2p=0 (need >= 4 in both))
  - L=12: not qualifying (n_conv A=0, C2p=0 (need >= 4 in both))
- **Q2pop-INCONCLUSIVE**: only 0 qualifying sizes (need >= 3)
  - L=6: not qualifying (n_conv A=0, C2p=0 (need >= 4 in both))
  - L=8: not qualifying (n_conv A=0, C2p=0 (need >= 4 in both))
  - L=10: not qualifying (n_conv A=0, C2p=0 (need >= 4 in both))
  - L=12: not qualifying (n_conv A=0, C2p=0 (need >= 4 in both))
- **Q3 (reported only, no token)**:
  - delta_bond: bounded variation not available (needs >= 4 verdict-converged runs at L=6 and L=12 (have 0 and 0))
  - delta_pop: bounded variation not available (needs >= 4 verdict-converged runs at L=6 and L=12 (have 0 and 0))
  - delta: bounded variation not available (needs >= 4 verdict-converged runs at L=6 and L=12 (have 0 and 0))
  - detectability: drift 0.000 L/16 -> P(CI excludes 0) = 0.130, drift -0.020 L/16 -> P(CI excludes 0) = 0.728, drift -0.040 L/16 -> P(CI excludes 0) = 0.990 (the prereg text registers ~50 % for -0.04 L/16; the power table is the measured value)
- L=16 cell: not run

## Controls

- C3 static check: 20 runs compared to the analyzer static computation (tol 1e-06), 0 mismatches -> OK; C2' kappa_geom == Arm A bitwise per L: True ({'8': True})
  - solve_clr vs bisection on 200 sampled bonds (L=8): max |d| = 7.55e-15 (tol 1e-09) -> OK
- C6 decomposition identity: 52 runs, 0 failures, max |residual| = 3.61e-16; three-way split bookkeeping failures: none -> OK
- C4 ring topology: recorded per run (collapsed counts in the cell tables); not a gate
- C5 final-step vs converged: flags listed above (per L and quantity) when |mean_conv - mean_all| > 2 SEM
- C7 graph-channel state: table above

## Secondary (reported, no verdict)

- Arm A r = 5.905 (L=8, seeds 1-4): n=4, verdict-converged 0; kappa_dyn - +- - [all 0.9899], kappa_geom - +- - [all 1.0103], delta_bond - +- - [all -0.1916], delta_pop - +- - [all 0.1712], delta - +- - [all -0.0204]

| L | seed | r | init | K_bulk | kappa_dyn | kappa_geom | delta_bond | delta_pop | n_bulk | n_geom | n_pruned | n_zombie | relabel | tier1 | verdict_conv | steps |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 1 | 5.905 | vortex | 1.6110 | 0.9938 | 1.0103 | -0.1894 | 0.1728 | 373 | 554 | 934 | 556 | 23759 | False | False | 600000 |
| 8 | 2 | 5.905 | vortex | 1.6072 | 0.9914 | 1.0103 | -0.1911 | 0.1721 | 374 | 554 | 934 | 556 | 24071 | False | False | 600000 |
| 8 | 3 | 5.905 | vortex | 1.6034 | 0.9890 | 1.0103 | -0.1932 | 0.1720 | 377 | 554 | 934 | 556 | 23983 | False | False | 600000 |
| 8 | 4 | 5.905 | vortex | 1.5975 | 0.9854 | 1.0103 | -0.1928 | 0.1680 | 378 | 554 | 934 | 556 | 23694 | False | False | 600000 |

- uniform-random-phase C2 (L=8, seeds 1-4): n=4, verdict-converged 0; kappa_dyn - +- - [all 0.9593], kappa_geom - +- - [all 1.0017], delta_bond - +- - [all -0.2223], delta_pop - +- - [all 0.1798], delta - +- - [all -0.0424]

| L | seed | r | init | K_bulk | kappa_dyn | kappa_geom | delta_bond | delta_pop | n_bulk | n_geom | n_pruned | n_zombie | relabel | tier1 | verdict_conv | steps |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 1 | 5.893 | random-phase | 1.6052 | 0.9902 | 1.0126 | -0.1905 | 0.1681 | 366 | 535 | 985 | 528 | 13914 | False | False | 600000 |
| 8 | 2 | 5.893 | random-phase | 1.5645 | 0.9650 | 1.0046 | -0.2283 | 0.1888 | 331 | 514 | 1036 | 497 | 11797 | False | False | 600000 |
| 8 | 3 | 5.893 | random-phase | 1.5139 | 0.9338 | 1.0039 | -0.2383 | 0.1682 | 339 | 504 | 1032 | 509 | 15246 | False | False | 600000 |
| 8 | 4 | 5.893 | random-phase | 1.5369 | 0.9480 | 0.9857 | -0.2320 | 0.1943 | 339 | 532 | 1053 | 462 | 15606 | False | False | 600000 |

- Arm B da1 co-evolution: n=12

| L | n | K_bulk mean | sd | kappa | n_converged |
|---|---|---|---|---|---|
| 6 | 4 | 2.0754 | 0.0000 | 1.2802 | 4 |
| 8 | 4 | 1.2684 | 0.0000 | 0.7824 | 4 |
| 10 | 4 | 1.9432 | 0.0000 | 1.1986 | 4 |

- tier-2 fraction per (arm, L): A L=8: 0.00; C2p L=8: 0.12
- dt at flip per (arm, L): A L=8: []; C2p L=8: []

## Identity-stage run files

| file | arm | L | seed | tol | K_bulk | n_alive | n_bulk | tier1 | cache | pos | lambda2-zero frac | n_comp(end) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| identity_driver_rep1.json | A | 8 | 42 | 0.005 | 1.5846991719 | 798 | 379 | False | cold | 0 | 0.9992 | 502 |
| identity_driver_rep2.json | A | 8 | 42 | 0.005 | 1.5846991719 | 798 | 379 | False | cold | 0 | 0.9992 | 502 |
| identity_driver_rep3.json | A | 8 | 42 | 0.005 | 1.5846991719 | 798 | 379 | False | cold | 0 | 0.9992 | 502 |
| identity_planted_driver.json | A | 6 | 1 | 0.05 | 1.5623256699 | 331 | 144 | True | cold | 0 | 0.9953 | 202 |
| identity_planted_reference.json | REF | 6 | 1 | None | 1.5623256699 | 331 | 144 | True | cold | 0 | - | None |
| identity_reference_rep1.json | REF | 8 | 42 | None | 1.5846991719 | 798 | 379 | False | cold | 0 | - | None |
| identity_reference_rep1_warm.json | REF | 8 | 42 | None | 1.5986643750 | 803 | 373 | False | cold | 1 | - | None |
| identity_reference_rep2.json | REF | 8 | 42 | None | 1.5846991719 | 798 | 379 | False | cold | 0 | - | None |
| identity_reference_rep3.json | REF | 8 | 42 | None | 1.5846991719 | 798 | 379 | False | cold | 0 | - | None |

## All runs (69)

| file | stage | arm | L | r | seed | init | legacy | steps | tier1 | verdict_conv | tier2 | K_bulk | kappa_dyn | kappa_geom | delta_bond | delta_pop | n_alive | n_bulk | n_geom | both/dyn_only/geom_only | killed | zombie | pruned | K@100k | K@100k legacy | n_comp | giant | l2zero | relabel | flip | confirm | dt_flip | collapsed | wall_cap | decomp_ok | cache/pos | elapsed (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| anchor_L8_r5.892_s1_vortex.json | anchor | A | 8 | 5.892 | 1 | vortex | True | 100000 | False | None | False | 1.6097 | 0.9930 | 1.0044 | -0.1881 | 0.1767 | 803 | 372 | 554 | 372/0/182 | 1030 | 560 | 934 | 1.5825 | 1.6097 | 516 | 0.438 | 0.999 | 1401 | None | None | - | False | False | True | cold/0 | 193 |
| anchor_L8_r5.892_s2_vortex.json | anchor | A | 8 | 5.892 | 2 | vortex | True | 100000 | False | None | False | 1.5821 | 0.9759 | 1.0044 | -0.1957 | 0.1672 | 814 | 380 | 554 | 380/0/174 | 1030 | 560 | 934 | 1.5684 | 1.5821 | 512 | 0.437 | 0.999 | 1311 | None | None | - | False | False | True | cold/2 | 130 |
| anchor_L8_r5.892_s3_vortex.json | anchor | A | 8 | 5.892 | 3 | vortex | True | 100000 | False | None | False | 1.5975 | 0.9854 | 1.0044 | -0.1912 | 0.1722 | 798 | 375 | 554 | 375/0/179 | 1030 | 560 | 934 | 1.5870 | 1.5975 | 518 | 0.425 | 0.999 | 1356 | None | None | - | False | False | True | cold/4 | 119 |
| anchor_L8_r5.892_s4_vortex.json | anchor | A | 8 | 5.892 | 4 | vortex | True | 100000 | False | None | False | 1.6040 | 0.9894 | 1.0044 | -0.1900 | 0.1751 | 811 | 372 | 554 | 372/0/182 | 1030 | 560 | 934 | 1.5846 | 1.6040 | 511 | 0.439 | 0.999 | 1434 | None | None | - | False | False | True | cold/6 | 120 |
| anchor_L8_r5.892_s5_vortex.json | anchor | A | 8 | 5.892 | 5 | vortex | True | 100000 | False | None | False | 1.5834 | 0.9767 | 1.0044 | -0.1953 | 0.1676 | 808 | 381 | 554 | 381/0/173 | 1030 | 560 | 934 | 1.5740 | 1.5834 | 508 | 0.438 | 0.999 | 1338 | None | None | - | False | False | True | cold/8 | 122 |
| anchor_L8_r5.892_s6_vortex.json | anchor | A | 8 | 5.892 | 6 | vortex | True | 100000 | False | None | False | 1.6081 | 0.9920 | 1.0044 | -0.1873 | 0.1749 | 802 | 372 | 554 | 372/0/182 | 1030 | 560 | 934 | 1.5996 | 1.6081 | 512 | 0.436 | 0.999 | 1274 | None | None | - | False | False | True | cold/10 | 132 |
| anchor_L8_r5.892_s7_vortex.json | anchor | A | 8 | 5.892 | 7 | vortex | True | 100000 | False | None | False | 1.6088 | 0.9924 | 1.0044 | -0.1862 | 0.1742 | 821 | 370 | 554 | 369/1/185 | 1030 | 560 | 934 | 1.5959 | 1.6088 | 505 | 0.450 | 0.999 | 1380 | None | None | - | False | False | True | cold/12 | 132 |
| anchor_L8_r5.892_s8_vortex.json | anchor | A | 8 | 5.892 | 8 | vortex | True | 100000 | False | None | False | 1.5942 | 0.9834 | 1.0044 | -0.1931 | 0.1721 | 799 | 376 | 554 | 376/0/178 | 1030 | 560 | 934 | 1.5630 | 1.5942 | 500 | 0.458 | 0.999 | 1344 | None | None | - | False | False | True | cold/14 | 114 |
| anchor_L8_r5.893_s1_vortex.json | anchor | A | 8 | 5.893 | 1 | vortex | True | 100000 | False | None | False | 1.6087 | 0.9923 | 1.0049 | -0.1890 | 0.1765 | 803 | 373 | 554 | 373/0/181 | 1030 | 560 | 934 | 1.5853 | 1.6087 | 508 | 0.433 | 0.999 | 1345 | None | None | - | False | False | True | cold/1 | 118 |
| anchor_L8_r5.893_s2_vortex.json | anchor | A | 8 | 5.893 | 2 | vortex | True | 100000 | False | None | False | 1.6018 | 0.9881 | 1.0049 | -0.1911 | 0.1743 | 799 | 375 | 554 | 375/0/179 | 1030 | 560 | 934 | 1.5910 | 1.6018 | 512 | 0.447 | 0.999 | 1365 | None | None | - | False | False | True | cold/3 | 121 |
| anchor_L8_r5.893_s3_vortex.json | anchor | A | 8 | 5.893 | 3 | vortex | True | 100000 | False | None | False | 1.6184 | 0.9983 | 1.0049 | -0.1839 | 0.1774 | 801 | 365 | 554 | 365/0/189 | 1030 | 560 | 934 | 1.5945 | 1.6184 | 509 | 0.456 | 0.999 | 1408 | None | None | - | False | False | True | cold/5 | 119 |
| anchor_L8_r5.893_s4_vortex.json | anchor | A | 8 | 5.893 | 4 | vortex | True | 100000 | False | None | False | 1.6042 | 0.9896 | 1.0049 | -0.1892 | 0.1739 | 809 | 375 | 554 | 375/0/179 | 1030 | 560 | 934 | 1.5887 | 1.6042 | 527 | 0.426 | 0.999 | 1373 | None | None | - | False | False | True | cold/7 | 121 |
| anchor_L8_r5.893_s5_vortex.json | anchor | A | 8 | 5.893 | 5 | vortex | True | 100000 | False | None | False | 1.5986 | 0.9861 | 1.0049 | -0.1923 | 0.1736 | 800 | 374 | 554 | 374/0/180 | 1030 | 560 | 934 | 1.5909 | 1.5986 | 521 | 0.425 | 0.999 | 1303 | None | None | - | False | False | True | cold/9 | 122 |
| anchor_L8_r5.893_s6_vortex.json | anchor | A | 8 | 5.893 | 6 | vortex | True | 100000 | False | None | False | 1.6025 | 0.9885 | 1.0049 | -0.1886 | 0.1723 | 801 | 373 | 554 | 373/0/181 | 1030 | 560 | 934 | 1.5988 | 1.6025 | 517 | 0.438 | 0.999 | 1306 | None | None | - | False | False | True | cold/11 | 127 |
| anchor_L8_r5.893_s7_vortex.json | anchor | A | 8 | 5.893 | 7 | vortex | True | 100000 | False | None | False | 1.5993 | 0.9865 | 1.0049 | -0.1909 | 0.1726 | 805 | 376 | 554 | 376/0/178 | 1030 | 560 | 934 | 1.5925 | 1.5993 | 517 | 0.426 | 0.999 | 1332 | None | None | - | False | False | True | cold/13 | 130 |
| anchor_L8_r5.893_s8_vortex.json | anchor | A | 8 | 5.893 | 8 | vortex | True | 100000 | False | None | False | 1.5992 | 0.9864 | 1.0049 | -0.1906 | 0.1722 | 809 | 372 | 554 | 372/0/182 | 1030 | 560 | 934 | 1.5950 | 1.5992 | 509 | 0.446 | 0.999 | 1340 | None | None | - | False | False | True | cold/15 | 142 |
| anchor_cold_L8_r5.893_s1_vortex.json | anchor_cold | A | 8 | 5.893 | 1 | vortex | True | 100000 | False | None | False | 1.5896 | 0.9806 | 1.0049 | -0.1919 | 0.1676 | 811 | 380 | 554 | 379/1/175 | 1030 | 560 | 934 | 1.6003 | 1.5896 | 520 | 0.437 | 0.999 | 1336 | None | None | - | False | False | True | cold/0 | 181 |
| anchor_cold_L8_r5.893_s2_vortex.json | anchor_cold | A | 8 | 5.893 | 2 | vortex | True | 100000 | False | None | False | 1.5993 | 0.9865 | 1.0049 | -0.1908 | 0.1725 | 811 | 371 | 554 | 371/0/183 | 1030 | 560 | 934 | 1.6086 | 1.5993 | 509 | 0.446 | 0.999 | 1414 | None | None | - | False | False | True | cold/0 | 180 |
| anchor_cold_L8_r5.893_s3_vortex.json | anchor_cold | A | 8 | 5.893 | 3 | vortex | True | 100000 | False | None | False | 1.6099 | 0.9930 | 1.0049 | -0.1880 | 0.1762 | 794 | 372 | 554 | 372/0/182 | 1030 | 560 | 934 | 1.5919 | 1.6099 | 515 | 0.441 | 0.999 | 1343 | None | None | - | False | False | True | cold/0 | 196 |
| anchor_cold_L8_r5.893_s4_vortex.json | anchor_cold | A | 8 | 5.893 | 4 | vortex | True | 100000 | False | None | False | 1.5946 | 0.9837 | 1.0049 | -0.1919 | 0.1707 | 803 | 375 | 554 | 375/0/179 | 1030 | 560 | 934 | 1.5826 | 1.5946 | 517 | 0.447 | 0.999 | 1335 | None | None | - | False | False | True | cold/0 | 180 |
| anchor_cold_L8_r5.893_s5_vortex.json | anchor_cold | A | 8 | 5.893 | 5 | vortex | True | 100000 | False | None | False | 1.6039 | 0.9894 | 1.0049 | -0.1912 | 0.1758 | 798 | 374 | 554 | 374/0/180 | 1030 | 560 | 934 | 1.5971 | 1.6039 | 514 | 0.438 | 0.999 | 1311 | None | None | - | False | False | True | cold/0 | 198 |
| anchor_cold_L8_r5.893_s6_vortex.json | anchor_cold | A | 8 | 5.893 | 6 | vortex | True | 100000 | False | None | False | 1.5900 | 0.9808 | 1.0049 | -0.1953 | 0.1712 | 801 | 377 | 554 | 377/0/177 | 1030 | 560 | 934 | 1.5867 | 1.5900 | 521 | 0.438 | 0.999 | 1368 | None | None | - | False | False | True | cold/0 | 193 |
| anchor_cold_L8_r5.893_s7_vortex.json | anchor_cold | A | 8 | 5.893 | 7 | vortex | True | 100000 | False | None | False | 1.6072 | 0.9914 | 1.0049 | -0.1879 | 0.1745 | 798 | 372 | 554 | 372/0/182 | 1030 | 560 | 934 | 1.5832 | 1.6072 | 524 | 0.427 | 0.999 | 1323 | None | None | - | False | False | True | cold/0 | 189 |
| anchor_cold_L8_r5.893_s8_vortex.json | anchor_cold | A | 8 | 5.893 | 8 | vortex | True | 100000 | False | None | False | 1.5761 | 0.9722 | 1.0049 | -0.1991 | 0.1665 | 811 | 380 | 554 | 380/0/174 | 1030 | 560 | 934 | 1.5906 | 1.5761 | 525 | 0.439 | 0.999 | 1348 | None | None | - | False | False | True | cold/0 | 196 |
| armb_L6_r5.893_s1_coevolve.json | armb | B | 6 | 5.893 | 1 | coevolve | False | 8001 | True | None | None | 2.0754 | 1.2802 | - | - | - | 864 | 864 | None | None/None/None | None | None | None | - | - | None | - | - | None | None | None | - | None | False | None | None/None | 6 |
| armb_L6_r5.893_s2_coevolve.json | armb | B | 6 | 5.893 | 2 | coevolve | False | 8001 | True | None | None | 2.0754 | 1.2802 | - | - | - | 864 | 864 | None | None/None/None | None | None | None | - | - | None | - | - | None | None | None | - | None | False | None | None/None | 5 |
| armb_L6_r5.893_s3_coevolve.json | armb | B | 6 | 5.893 | 3 | coevolve | False | 8001 | True | None | None | 2.0754 | 1.2802 | - | - | - | 864 | 864 | None | None/None/None | None | None | None | - | - | None | - | - | None | None | None | - | None | False | None | None/None | 4 |
| armb_L6_r5.893_s4_coevolve.json | armb | B | 6 | 5.893 | 4 | coevolve | False | 8001 | True | None | None | 2.0754 | 1.2802 | - | - | - | 864 | 864 | None | None/None/None | None | None | None | - | - | None | - | - | None | None | None | - | None | False | None | None/None | 4 |
| armb_L8_r5.893_s1_coevolve.json | armb | B | 8 | 5.893 | 1 | coevolve | False | 16001 | True | None | None | 1.2684 | 0.7824 | - | - | - | 1778 | 1240 | None | None/None/None | None | None | None | - | - | None | - | - | None | None | None | - | None | False | None | None/None | 19 |
| armb_L8_r5.893_s2_coevolve.json | armb | B | 8 | 5.893 | 2 | coevolve | False | 16001 | True | None | None | 1.2684 | 0.7824 | - | - | - | 1778 | 1240 | None | None/None/None | None | None | None | - | - | None | - | - | None | None | None | - | None | False | None | None/None | 19 |
| armb_L8_r5.893_s3_coevolve.json | armb | B | 8 | 5.893 | 3 | coevolve | False | 16001 | True | None | None | 1.2684 | 0.7824 | - | - | - | 1778 | 1240 | None | None/None/None | None | None | None | - | - | None | - | - | None | None | None | - | None | False | None | None/None | 19 |
| armb_L8_r5.893_s4_coevolve.json | armb | B | 8 | 5.893 | 4 | coevolve | False | 16001 | True | None | None | 1.2684 | 0.7824 | - | - | - | 1778 | 1240 | None | None/None/None | None | None | None | - | - | None | - | - | None | None | None | - | None | False | None | None/None | 17 |
| armb_L10_r5.893_s1_coevolve.json | armb | B | 10 | 5.893 | 1 | coevolve | False | 26001 | True | None | None | 1.9432 | 1.1986 | - | - | - | 1160 | 1159 | None | None/None/None | None | None | None | - | - | None | - | - | None | None | None | - | None | False | None | None/None | 23 |
| armb_L10_r5.893_s2_coevolve.json | armb | B | 10 | 5.893 | 2 | coevolve | False | 26001 | True | None | None | 1.9432 | 1.1986 | - | - | - | 1160 | 1159 | None | None/None/None | None | None | None | - | - | None | - | - | None | None | None | - | None | False | None | None/None | 22 |
| armb_L10_r5.893_s3_coevolve.json | armb | B | 10 | 5.893 | 3 | coevolve | False | 26001 | True | None | None | 1.9432 | 1.1986 | - | - | - | 1160 | 1159 | None | None/None/None | None | None | None | - | - | None | - | - | None | None | None | - | None | False | None | None/None | 23 |
| armb_L10_r5.893_s4_coevolve.json | armb | B | 10 | 5.893 | 4 | coevolve | False | 26001 | True | None | None | 1.9432 | 1.1986 | - | - | - | 1160 | 1159 | None | None/None/None | None | None | None | - | - | None | - | - | None | None | None | - | None | False | None | None/None | 24 |
| gate8_L8_r5.893_s1_vortex.json | gate8 | A | 8 | 5.893 | 1 | vortex | False | 600000 | False | False | False | 1.6002 | 0.9871 | 1.0049 | -0.1904 | 0.1726 | 801 | 373 | 554 | 373/0/181 | 1030 | 560 | 934 | 1.5815 | 1.6066 | 526 | 0.416 | 1.000 | 23899 | None | None | - | False | False | True | cold/0 | 240 |
| gate8_L8_r5.893_s2_vortex.json | gate8 | A | 8 | 5.893 | 2 | vortex | False | 600000 | False | False | False | 1.5964 | 0.9848 | 1.0049 | -0.1919 | 0.1718 | 810 | 372 | 554 | 372/0/182 | 1030 | 560 | 934 | 1.6086 | 1.5993 | 520 | 0.430 | 1.000 | 24173 | None | None | - | False | False | True | cold/0 | 239 |
| gate8_L8_r5.893_s3_vortex.json | gate8 | A | 8 | 5.893 | 3 | vortex | False | 600000 | False | False | False | 1.6051 | 0.9901 | 1.0049 | -0.1898 | 0.1751 | 792 | 373 | 554 | 373/0/181 | 1030 | 560 | 934 | 1.5919 | 1.6099 | 527 | 0.419 | 1.000 | 24009 | None | None | - | False | False | True | cold/0 | 258 |
| gate8_L8_r5.893_s4_vortex.json | gate8 | A | 8 | 5.893 | 4 | vortex | False | 600000 | False | False | False | 1.6018 | 0.9881 | 1.0049 | -0.1886 | 0.1718 | 795 | 374 | 554 | 374/0/180 | 1030 | 560 | 934 | 1.5826 | 1.5946 | 518 | 0.437 | 1.000 | 23648 | None | None | - | False | False | True | cold/0 | 234 |
| gate8_L8_r5.893_s5_vortex.json | gate8 | A | 8 | 5.893 | 5 | vortex | False | 600000 | False | False | False | 1.6010 | 0.9876 | 1.0049 | -0.1913 | 0.1741 | 800 | 375 | 554 | 375/0/179 | 1030 | 560 | 934 | 1.5971 | 1.6039 | 505 | 0.447 | 1.000 | 23876 | None | None | - | False | False | True | cold/0 | 216 |
| gate8_L8_r5.893_s6_vortex.json | gate8 | A | 8 | 5.893 | 6 | vortex | False | 600000 | False | False | False | 1.5887 | 0.9800 | 1.0049 | -0.1936 | 0.1687 | 802 | 378 | 554 | 378/0/176 | 1030 | 560 | 934 | 1.5867 | 1.5900 | 527 | 0.430 | 1.000 | 24088 | None | None | - | False | False | True | cold/0 | 208 |
| gate8_L8_r5.893_s7_vortex.json | gate8 | A | 8 | 5.893 | 7 | vortex | False | 600000 | False | False | False | 1.6064 | 0.9909 | 1.0049 | -0.1892 | 0.1752 | 804 | 372 | 554 | 372/0/182 | 1030 | 560 | 934 | 1.5832 | 1.6072 | 509 | 0.448 | 1.000 | 23883 | None | None | - | False | False | True | cold/0 | 190 |
| gate8_L8_r5.893_s8_vortex.json | gate8 | A | 8 | 5.893 | 8 | vortex | False | 600000 | False | False | False | 1.5907 | 0.9812 | 1.0049 | -0.1947 | 0.1711 | 796 | 377 | 554 | 377/0/177 | 1030 | 560 | 934 | 1.5906 | 1.5761 | 525 | 0.435 | 1.000 | 23958 | None | None | - | False | False | True | cold/0 | 194 |
| gate8_L8_r5.893_s1_shuffled-cos.json | gate8 | C2p | 8 | 5.893 | 1 | shuffled-cos | False | 600000 | False | False | False | 1.5431 | 0.9518 | 1.0049 | -0.2372 | 0.1841 | 775 | 350 | 554 | 349/1/205 | 1030 | 560 | 934 | 1.5017 | 1.5297 | 398 | 0.245 | 1.000 | 23657 | None | None | - | False | False | True | cold/0 | 306 |
| gate8_L8_r5.893_s2_shuffled-cos.json | gate8 | C2p | 8 | 5.893 | 2 | shuffled-cos | False | 600000 | False | False | False | 1.5563 | 0.9600 | 1.0049 | -0.2297 | 0.1849 | 761 | 353 | 554 | 353/0/201 | 1030 | 560 | 934 | 1.5192 | 1.5563 | 411 | 0.102 | 1.000 | 22681 | None | None | - | False | False | True | cold/0 | 329 |
| gate8_L8_r5.893_s3_shuffled-cos.json | gate8 | C2p | 8 | 5.893 | 3 | shuffled-cos | False | 600000 | False | False | False | 1.5003 | 0.9254 | 1.0049 | -0.2786 | 0.1992 | 743 | 333 | 554 | 333/0/221 | 1030 | 560 | 934 | 1.4622 | 1.4957 | 416 | 0.264 | 1.000 | 22593 | None | None | - | False | False | True | cold/0 | 308 |
| gate8_L8_r5.893_s4_shuffled-cos.json | gate8 | C2p | 8 | 5.893 | 4 | shuffled-cos | False | 600000 | False | False | False | 1.4971 | 0.9235 | 1.0049 | -0.2689 | 0.1875 | 761 | 346 | 554 | 346/0/208 | 1030 | 560 | 934 | 1.4667 | 1.5050 | 411 | 0.136 | 1.000 | 23864 | None | None | - | False | False | True | cold/0 | 307 |
| gate8_L8_r5.893_s5_shuffled-cos.json | gate8 | C2p | 8 | 5.893 | 5 | shuffled-cos | False | 600000 | False | False | False | 1.5104 | 0.9317 | 1.0049 | -0.2648 | 0.1917 | 729 | 345 | 554 | 345/0/209 | 1030 | 560 | 934 | 1.4884 | 1.5297 | 450 | 0.137 | 1.000 | 21738 | None | None | - | False | False | True | cold/0 | 299 |
| gate8_L8_r5.893_s6_shuffled-cos.json | gate8 | C2p | 8 | 5.893 | 6 | shuffled-cos | False | 600000 | False | False | False | 1.4893 | 0.9186 | 1.0049 | -0.2705 | 0.1843 | 743 | 348 | 554 | 347/1/207 | 1030 | 560 | 934 | 1.4586 | 1.5124 | 439 | 0.144 | 1.000 | 23156 | None | None | - | False | False | True | cold/0 | 245 |
| gate8_L8_r5.893_s7_shuffled-cos.json | gate8 | C2p | 8 | 5.893 | 7 | shuffled-cos | False | 600000 | False | False | False | 1.5071 | 0.9297 | 1.0049 | -0.2672 | 0.1920 | 765 | 338 | 554 | 338/0/216 | 1030 | 560 | 934 | 1.4860 | 1.5316 | 398 | 0.200 | 1.000 | 22961 | None | None | - | False | False | True | cold/0 | 256 |
| gate8_L8_r5.893_s8_shuffled-cos.json | gate8 | C2p | 8 | 5.893 | 8 | shuffled-cos | False | 600000 | False | False | True | 1.5017 | 0.9263 | 1.0049 | -0.2713 | 0.1928 | 736 | 338 | 554 | 338/0/216 | 1030 | 560 | 934 | 1.4755 | 1.4806 | 427 | 0.259 | 1.000 | 21651 | None | None | - | False | False | True | cold/0 | 230 |
| identity_planted_driver.json | identity | A | 6 | 5.893 | 1 | vortex | True | 17000 | True | None | False | 1.5623 | 0.9637 | 0.9852 | -0.2306 | 0.2092 | 331 | 144 | 240 | 144/0/96 | 444 | 234 | 390 | 1.5627 | 1.5623 | 202 | 0.456 | 0.995 | 0 | None | None | - | False | False | True | cold/0 | 116 |
| identity_driver_rep1.json | identity | A | 8 | 5.893 | 42 | vortex | True | 100000 | False | None | False | 1.5847 | 0.9775 | 1.0049 | -0.1949 | 0.1675 | 798 | 379 | 554 | 379/0/175 | 1030 | 560 | 934 | 1.5803 | 1.5847 | 502 | 0.455 | 0.999 | 1322 | None | None | - | False | False | True | cold/0 | 173 |
| identity_driver_rep2.json | identity | A | 8 | 5.893 | 42 | vortex | True | 100000 | False | None | False | 1.5847 | 0.9775 | 1.0049 | -0.1949 | 0.1675 | 798 | 379 | 554 | 379/0/175 | 1030 | 560 | 934 | 1.5803 | 1.5847 | 502 | 0.455 | 0.999 | 1322 | None | None | - | False | False | True | cold/0 | 171 |
| identity_driver_rep3.json | identity | A | 8 | 5.893 | 42 | vortex | True | 100000 | False | None | False | 1.5847 | 0.9775 | 1.0049 | -0.1949 | 0.1675 | 798 | 379 | 554 | 379/0/175 | 1030 | 560 | 934 | 1.5803 | 1.5847 | 502 | 0.455 | 0.999 | 1322 | None | None | - | False | False | True | cold/0 | 172 |
| identity_planted_reference.json | identity | REF | 6 | 5.893 | 1 | vortex | True | None | True | None | None | 1.5623 | 0.9637 | - | - | - | 331 | 144 | None | None/None/None | None | None | None | - | - | None | - | - | None | None | None | - | None | None | None | cold/0 | 111 |
| identity_reference_rep1.json | identity | REF | 8 | 5.893 | 42 | vortex | True | None | False | None | None | 1.5847 | 0.9775 | - | - | - | 798 | 379 | None | None/None/None | None | None | None | - | - | None | - | - | None | None | None | - | None | None | None | cold/0 | 168 |
| identity_reference_rep1_warm.json | identity | REF | 8 | 5.893 | 42 | vortex | True | None | False | None | None | 1.5987 | 0.9861 | - | - | - | 803 | 373 | None | None/None/None | None | None | None | - | - | None | - | - | None | None | None | - | None | None | None | cold/1 | 121 |
| identity_reference_rep2.json | identity | REF | 8 | 5.893 | 42 | vortex | True | None | False | None | None | 1.5847 | 0.9775 | - | - | - | 798 | 379 | None | None/None/None | None | None | None | - | - | None | - | - | None | None | None | - | None | None | None | cold/0 | 169 |
| identity_reference_rep3.json | identity | REF | 8 | 5.893 | 42 | vortex | True | None | False | None | None | 1.5847 | 0.9775 | - | - | - | 798 | 379 | None | None/None/None | None | None | None | - | - | None | - | - | None | None | None | - | None | None | None | cold/0 | 173 |
| secondary_L8_r5.905_s1_vortex.json | secondary | A | 8 | 5.905 | 1 | vortex | False | 600000 | False | False | False | 1.6110 | 0.9938 | 1.0103 | -0.1894 | 0.1728 | 809 | 373 | 554 | 373/0/181 | 1030 | 556 | 934 | 1.6203 | 1.6219 | 515 | 0.425 | 1.000 | 23759 | None | None | - | False | False | True | cold/0 | 200 |
| secondary_L8_r5.905_s2_vortex.json | secondary | A | 8 | 5.905 | 2 | vortex | False | 600000 | False | False | False | 1.6072 | 0.9914 | 1.0103 | -0.1911 | 0.1721 | 807 | 374 | 554 | 374/0/180 | 1030 | 556 | 934 | 1.6011 | 1.6126 | 509 | 0.455 | 1.000 | 24071 | None | None | - | False | False | True | cold/0 | 196 |
| secondary_L8_r5.905_s3_vortex.json | secondary | A | 8 | 5.905 | 3 | vortex | False | 600000 | False | False | False | 1.6034 | 0.9890 | 1.0103 | -0.1932 | 0.1720 | 804 | 377 | 554 | 377/0/177 | 1030 | 556 | 934 | 1.5930 | 1.6119 | 504 | 0.457 | 1.000 | 23983 | None | None | - | False | False | True | cold/0 | 205 |
| secondary_L8_r5.905_s4_vortex.json | secondary | A | 8 | 5.905 | 4 | vortex | False | 600000 | False | False | False | 1.5975 | 0.9854 | 1.0103 | -0.1928 | 0.1680 | 803 | 378 | 554 | 378/0/176 | 1030 | 556 | 934 | 1.5948 | 1.6107 | 521 | 0.433 | 1.000 | 23694 | None | None | - | False | False | True | cold/0 | 189 |
| secondary_L8_r5.893_s1_random-phase.json | secondary | C2 | 8 | 5.893 | 1 | random-phase | False | 600000 | False | False | False | 1.6052 | 0.9902 | 1.0126 | -0.1905 | 0.1681 | 619 | 366 | 535 | 366/0/169 | 985 | 528 | 985 | 1.5726 | 1.5928 | 485 | 0.071 | 1.000 | 13914 | None | None | - | False | False | True | cold/0 | 137 |
| secondary_L8_r5.893_s2_random-phase.json | secondary | C2 | 8 | 5.893 | 2 | random-phase | False | 600000 | False | False | False | 1.5645 | 0.9650 | 1.0046 | -0.2283 | 0.1888 | 559 | 331 | 514 | 331/0/183 | 1036 | 497 | 1036 | 1.5447 | 1.5551 | 536 | 0.052 | 1.000 | 11797 | None | None | - | False | False | True | cold/0 | 133 |
| secondary_L8_r5.893_s3_random-phase.json | secondary | C2 | 8 | 5.893 | 3 | random-phase | False | 600000 | False | False | False | 1.5139 | 0.9338 | 1.0039 | -0.2383 | 0.1682 | 633 | 339 | 504 | 338/1/166 | 1032 | 509 | 1032 | 1.5236 | 1.5185 | 487 | 0.073 | 1.000 | 15246 | None | None | - | False | False | True | cold/0 | 138 |
| secondary_L8_r5.893_s4_random-phase.json | secondary | C2 | 8 | 5.893 | 4 | random-phase | False | 600000 | False | False | True | 1.5369 | 0.9480 | 0.9857 | -0.2320 | 0.1943 | 637 | 339 | 532 | 339/0/193 | 1053 | 462 | 1053 | 1.5012 | 1.5439 | 494 | 0.125 | 1.000 | 15606 | None | None | - | False | False | True | cold/0 | 141 |
