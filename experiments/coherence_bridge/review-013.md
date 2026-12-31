# CB-013 Multi-Model Adversarial Review & Certification Ledger

- **Experiment:** `CB-013` (`version: 2.0.0`, namespace `0xCB130000`, fixed `N = 16` independent confirmatory blocks)
- **Pre-Run Locked Commit:** `4f4849340562b3bde9c3609d3b39e3825d866f5e` (`pre_run_bundle_sha256 = aa1b3dd3473d1fc1af8369a01133181d6637cb80cb60b1dafa865f13f64f4b3f`, combined C99 SHA-256 `a6ac2d7bf6909602a29c1bc29fb61d47433af4ba7de8dc26eeb38adbfbe6be79`)
- **Confirmatory Archive Commit:** `be41b7fb8e99a237fe4d151a57a2929fdb00b0f7` (`summary.json` SHA-256 `a2dd23a6e23f243aa8c7a8a47df70f84f5a5c9b96a7f34dd260382fe949a6d88`)
- **Certified Verdicts:** `G0_global = True` (`19/19`), `V1_microscopic_susceptibility = PASS`, `V2_microscopic_physical_clock = PASS`, `V3_5d_jordan_sign_test = NULL_OR_REGULATOR_SPLIT_UNESTABLISHED`

---

## 1. Pre-Run Review History (Bounded 2-Round Multi-Model Audit)

| Round | Referee | Verdict | P0 / P1 / P2 | Thread Link |
|---|---|---|---|---|
| **Pre-Run R1** | `codex / gpt-6.3-astra [xhigh]` | **`HOLD-FOR-FIXES`** | `4 P0 / 8 P1 / 3 P2` | CB-013 Pre-Run R1 Astra audit (archived audit thread) |
| **Pre-Run R1** | `claudeAgent / claude-opus-5-5 [xhigh]` | **`HOLD-FOR-FIXES`** | `1 P0 / 4 P1 / 12 P2` | CB-013 Pre-Run R1 Opus 5.5 audit (archived audit thread) |
| **Pre-Run R2** | `codex / gpt-6.3-astra [xhigh]` | **`GO`** | `0 P0 / 0 P1 / 2 P2` | CB-013 Pre-Run R2 Astra verification (archived audit thread) |
| **Pre-Run R2** | `claudeAgent / claude-opus-5-5 [xhigh]` | **`GO`** | `0 P0 / 0 P1 / 6 P2` | CB-013 Pre-Run R2 Opus 5.5 verification (archived audit thread) |

### Summary of Genuine Scientific Defects Caught in R1 & Closed in `v2.0.0` (Verified `PASS` in R2)
1. **Pillar 2 initialization bugs (Astra P0.1):** Fixed missing factor of 2 in `beta = t_o4 / (2 * K_eq)` (restoring true `t_o4 = 3.20`) and fixed site-major vs. direction-major `(3, L, L, L)` layout in `make_su2_bowl_source_dirmajor`, establishing a collapse-free operating point (`amp = 0.008, rad = 2.0`, `min_K = 1.2424 >> 0.40`).
2. **Pillar 1 independent microscopic validation & D2 closure (Astra P0.2, P1.2, P1.3; Opus P1-2):** Relabeled `D1_eff` and `D2_eff` honestly as effective-theory symplectic integrator/closure checks (flagging ZP frequencies above `omega_cut = 0.50` and `2*m_0` and classical overdamped relaxation); retained BOTH Body A and boosted Body B in `D2_eff` (`80.66%` bond momentum share, `1.24×` without $P_K$ vs. `123,441×` with $P_K$, `0.15×` frozen well); added live microscopic nonlocal two-body bond mediation (`p1_cubic_live_twobody_mediation`, ZERO bare $\kappa_K/\mu_K$, strictly disjoint `h_B === 0` exterior probe bonds, `0.0` uncoupled/frozen nulls) plus in-band `tan(phi_K)` dispersion; explicitly distinguished `kappa_K_band` vs. `kappa_K_q0` and `mu_K_cl_pair` vs. `dissipative_w2_curv`.
3. **Pillar 2 H2c consistent comparator & operational wave speed (Astra P0.3; Opus P1-1):** Added real-time symplectic Verlet wave propagation (`p2_planar_wave_speed_verlet`) averaged over `(cos, sin)` quadratures, restored consistent `c_local_lap` using frozen inertia's own operational speed (`0.99995`), and replaced the invalid comparator clause with operational dual-metric coordinate-light-slowing doubling (`2.0235` vs. exact `2.0000`).
4. **Pillar 3 unanchored normalization & Lichnerowicz proxy (Astra P0.4, P1.5; Opus P0-1):** Evaluated all three 5D normalizations side-by-side (`EP-normalized`, `P2-canonical`, `Bare-coordinate`), gated `V3`'s signed branches strictly on BOTH `V2 == PASS` AND unanimous sign agreement across all three normalizations (so the genuine `+` vs. `-` sign split returns `NULL_OR_REGULATOR_SPLIT_UNESTABLISHED`), relabeled the $\xi = 1/4, -2$ channel as Lichnerowicz scalar curvature proxy (`*_lichn`), labeled $\Omega$ sweeps quasi-static, disclosed fixed-$K_7$ bulk, and archived conformal Weyl ratios across all volumes and both HK & PV.
5. **DC convergence, living-energy matching, phase shift, distribution-free tests & provenance (Astra P1.1, P1.4, P1.6–P1.8; Opus P1-3, P1-4, P2s):** Extended DC `w = 0` warm-up to `T_trans = 100.0` (`init_dk = 0.0`) and FDT to `4000` sweeps; matched actual living source energy `2 * sum K_wall * (1 - c)` to `< 1e-13`; exercised explicit nonzero uniform phase fields with aligned `1e-10` threshold; aligned `H2b` identically on `|dln_w_rest_cav / dln_w_geod - 1| < 0.015`; switched `M = 10` Holm inference to exact distribution-free `binomtest`; bound all cached receipts to `{pre_run_bundle_sha256, mode, stages}`; auto-enforced clean Git in `--confirmatory` and `G0_global`; moved C99 `.so` cache out of the repo; removed unused `p1_fcc_langevin_quadrupole`; and preserved R1 rehearsal `receipts/cb-013-rehearsal/` untouched alongside `receipts/cb-013-rehearsal-r2/`.

---

## 2. Post-Run Certification History (Fresh-Instance Independent Audits + Bit-Exact Replay)

| Referee | Verdict | P0 / P1 / P2 | Bit-Exact Replay | Thread Link |
|---|---|---|---|---|
| `codex / gpt-6.3-astra [xhigh]` | **`PASS-WITH-NOTES`** | `0 P0 / 0 P1 / 4 P2` | `block_01`: **`0.0`** max abs diff (`204/204` floats, `0` bit mismatches, canonical SHA `895e7fa97cd82c9d...`) | CB-013 Post-Run Astra certification audit (archived audit thread) |
| `claudeAgent / claude-opus-5-5 [xhigh]` | **`PASS-WITH-NOTES`** | `0 P0 / 0 P1 / 7 P2` | `block_01` (`209` fields) AND `stage99` (`549` fields): **`0.0`** max abs diff | CB-013 Post-Run Opus 5.5 certification audit (archived audit thread) |

### Post-Run Non-Blocking P2 Dispositions (All Closed in Final `result-013.md`)
- **Astra P2.1 / Opus P2-1, P2-2:** Clarified finite-$\omega$ (`3.27%`) vs. including-DC (`4.18%`) spin susceptibility error; explicitly documented ungated FCC $\kappa_{R,\times}$ error (`+11.66%`, `1.67` anisotropy vs. `1.47`) alongside $\kappa_{R,+}$ (`-1.73%`); explicitly noted resolved systematic offsets inside tolerances for $\overline{\kappa}_K^{\mathrm{band}}$ (`+9.49%`, `0.16 SE` inside 10% bound, `~3.0 SE` above band target), mediation (`+3.97%`), clock ratio (`0.99780`), and light slowing (`2.0235`).
- **Astra P2.2, P2.3 / Opus P2-4:** Tightened opening plain-English language to `"in at least 15 of 16 simulated worlds"`, clarified that Pillar 3's 16 draws are equal-energy phase scrambles through a deterministic slab operator (with the sign split already fixed in Stage 99), distinguished ensemble coherent/mean-scrambled ratios (`2.81×–3.03×`) from individual block-channel ratios (`1.315×–11.463×`), and qualified Pillar 2 clock/wave wording against simulation time and time-averaged bowls.
- **Astra P2.4 / Opus P2-3, P2-5, P2-6, P2-7:** Rounded `max_im_over_re_ratio` to `0.0187`; explicitly stated HK-only default Weyl gating (`-3.25%` / `-3.50%`) alongside PV Weyl ratios (`10.70%` / `10.55%` default, `8.54%–10.88%` across volumes); added Opus 5.5's post-hoc exploratory warm-up test (`6.38% → 0.19%` for `tan(phi_K)` and `2.0% → 0.10%` for $\chi_K$ at `120` time units); documented all R2 P2s + harness scope + `--audit-only` scope; and archived this complete `review-013.md` ledger.
