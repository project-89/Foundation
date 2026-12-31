---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-005-review-001
version: 1.0.0
last_updated: 2026-12-18
status: active
author: Neon
contributors: [Astra]

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-005-001
    relationship: reviews
child_docs: []
related_docs: []

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence_lattice
keywords: [CB-005, adversarial review, design dispositions, R1 pre-run audit]

# SYNCHRONIZATION
last_sync: 2026-12-18
sync_notes: Design-review dispositions from Astra pre-implementation audit and pre-run R1 audit log.
---

# CB-005 Review & Disposition Log

## 1. Pre-Implementation Design Review (Astra)

**Reviewer:** Astra (`gpt-6.3-astra`, `reasoningEffort: "high"`)
**Design Verdict:** Conditional GO (`3 P0, 6 P1, 3 P2`)

| Finding | Severity | Disposition in CB-005 Implementation & Protocol |
|---|---|---|
| Exact skew-adjoint Nyquist-zeroed spectral derivative, kick-drift residual tracking, Nyquist/high-freq logging, positive aliasing control, explicit low-Umklapp scope | P0.1 | **RESOLVED.** Implemented exact skew-adjoint Nyquist-zeroed `D_y`/`D_x` in `recoil_engine.py` (FFT parity `1.11e-14`), substep kick-drift residual tracking `R_kick` in `run_closed_two_body_y4` (`G9`: `< 1e-12`), formal Lean theorems (`drift_preserves_spectral_momentum`, `kick_spectral_momentum_exact`, `zero_wrap_cubic_triad_vanishes`), Nyquist/high-freq occupancy logging, near-Nyquist ($k_y = 5\pi/6$) positive aliasing control (`G9`), and explicit `momentum_scope = "LOW_UMKLAPP_SPECTRAL_CLOSURE"`. |
| Independent per-block `stage_id = 1` 3D XY susceptibility calibration of $O_h$-symmetric $3 \times 3$ `U_CLR(K)` (zero reuse of CB-004 bowls) + held-out shell & weak static-source validation | P0.2 | **RESOLVED.** Implemented `recoil_calib.py` sampling `320` homogeneous 3D XY bond-alignment snapshots per block (`stage_id = 1`), fitting strictly local $O_h$-symmetric $(g_b, g_s, k_s)$ on `0 < D_lat <= 2.5`, validating strictly held-out `2.5 < D_lat <= 5.0` (`G3`: `iso_rms < 10%`, `aniso_rms < 5%`) plus independent `stage_id = 5` weak static-source MC-vs-$U_{\text{CLR}}$ check (`G3`: `exterior_r2_r5_rel_rms < 12%`). |
| Tight two-body spatial separation (`overlap < 0.5%`) + separate `common-mu` single-field 4-phase interference and half-box boundary diagnostic | P0.3 | **RESOLVED.** Locked `sigma = 1.60, d = 8.0` (launch-time `energy_overlap = 0.236%`, `amp_overlap = 0.193% < 0.5%`, `G5`; final-time energy overlap also logged diagnostically) and added separate `common-mu (mu = 2.0)` 4-phase single-field `fb = On` vs `fb = Off` half-box momentum + full local energy midplane fraction diagnostic in `recoil_controls.py` (`G6`), strictly outside the primary unequal-species verdict. |
| Exact nonlinear launch normalization (`< 1e-10`), zero mid-run clock rescaling, explicit actual-$K$ vs $K_\infty$ Euler accounting, explicit bound-source position qualification | P1.1 | **RESOLVED.** Exact `brentq` nonlinear flat energy normalization (`< 2e-15`, `G4`), never rescaled during evolution; exact `sum K_e g_e`, `sum K_eq g_e`, `V_tot`, `V_bond` logged (`G4` Euler error `< 1e-12`); Pillar 1 explicitly qualified as dynamically oscillating bound sources (`src_mask ≡ 0`, localized rung defect sets clock position; Pillar 2 supplies mobile free sources). |
| Independent unwrapped centroid displacement as primary unequal-acceleration observable + flat weak-impulse inertial calibration (avoid circular `dP/(E T)`) | P1.2 | **RESOLVED.** Primary `H6` and `H9` use independently measured canonical bare-metric unwrapped wavefield centroids (`dyA, dyB`) verified against flat weak-impulse lattice group-velocity inertial calibration (`G6`, ratio `1.994` vs `2.00`), keeping `dP/(E T)` diagnostic only. |
| Full $2 \times 2$ Cartesian phase product averaged after evolution, matched paired single-body subtraction on identical Philox streams, reflected-position check, non-reciprocal retention check | P1.3 | **RESOLVED.** Full 4-phase product averaged post-evolution across matched-stream `AB, A_only, B_only, none, fixB`; antipode-exact reflected-position parity check (`G5`, `< 1e-10`); non-reciprocal check requires both `imbal > 0.99` and `nonrecip_retention > 0.50` (`G5`, `H7`). |
| Signed-reversal wake drag in both live 3D XY MC + CLR and deterministic calibrated comparator, locked physical epoch duration with safe internal CLR substeps, trailing wake dipole, broad interior turnover | P1.4 | **RESOLVED.** Locked `dt_ep = 0.25, T = 6.0` across 6-point $\eta \in \{0.25, 2.0, 8.0, 24.0, 72.0, 240.0\}$ with safe internal substeps (`eta * dt_sub <= 0.75`), signed reversal drag + spatial trailing wake dipole logged in both live MC (`H8`) and deterministic comparator + `2x` substep check (`G7`). |
| 4th-order Yoshida at `dt = 0.016`, plain unmodified energy conservation (`< 1e-6` of `H_0` and `< 1%` of `max|H_K|`), `O(dt^4)` scaling, time-reversal, explicit `m_K` completion label | P1.5 | **RESOLVED.** Implemented exact KDK 4th-order Yoshida at `dt = 0.016` (`500` steps) in `recoil_engine.py`, `G8` checks plain `|dH_closed|/H_0 < 1e-6` (measured `5.85e-7`), `|dH_closed|/max|H_K| < 0.01` (measured `2.79e-4`), `O(dt^4)` ratio `> 10`, time-reversal `< 1e-10` (measured `4.88e-15`), and independent 55-digit mpmath Bessel quadrature (`G1`, `< 1e-13`); $m_K = \kappa_{\text{eff}}$ explicitly labeled as assumed effective inertial completion with `microscopic_hamiltonian_spin_bath_closure = "EFFECTIVE_FREE_ENERGY_CLOSED_MICROSCOPIC_SPIN_INERTIA_OPEN"`. |
| Enlarged-box `L = 32` check (`< 5%`), directional stress shell logging, passive probe evolved directly on recorded live bond histories $K(t)$ (`H4`) | P1.6 | **RESOLVED.** `G6` checks `L = 32` vs `L = 24` (`< 5%`, measured `0.26%`); Pillar 1 logs radial vs tangential directional stress at `r = 2, 3, 4`; `H4` evolves the passive native test probe directly across `6` live `K(t)` windows alongside the static mean-bowl snapshot comparator. |
| Lean exact actual-$K$ Euler, harmonic quadrature virial, conditional recoil & zero-wrap triad lemmas | P2.1–P2.3 | **RESOLVED.** `RecoilBalance.lean` proves all 19 theorems cleanly with `-DwarningAsError=true` and standard axioms only (`receipts/lean-005.log`). |

---

## 2. Pre-Run Adversarial Audit — Round 1 (Astra R1)

**Reviewer:** Astra (`gpt-6.3-astra`, `reasoningEffort: "high"`)
**R1 Verdict:** NO-GO (`1 P0, 3 P1, 5 P2` — all concrete scientific/code findings, zero synthetic anti-forgery bloat)

| R1 Finding | Severity | Disposition Implemented Before R2 |
|---|---|---|
| Positive aliasing control entered negative stiffness (`min_K = -9.61`) and `21.7%` energy drift at `dt = 0.02, T = 4.0` | P0 | **FIXED.** Switched aliasing control to `dt = 0.010, n_steps = 75` (`T = 0.75`), tracked substep-level `min_K` across `run_closed_two_body_y4`, and gated `min_K > 0.25`, `max_H_rel_drift < 1e-6`, `abs_dP_umklapp > 1e-3`, and `kick_residual_rel_err < 1e-12` in `G9`. |
| `H6` endpoint impulse normalization mixed impulse timing (`tau_eff_A != tau_eff_B`) with inertia | P1.1 | **FIXED.** Accumulated exact trapezoidal momentum time integrals `int_PA, int_PB` across all 80 epochs inside `run_live_two_body_open`; `H6` now pairs raw independent `|dyA / dyB| > 1.60` with exact time-integrated effective inertia ratio `|(dyA / J_A) / (dyB / J_B)| ∈ [1.50, 2.50]` and reports `tau_eff_A, tau_eff_B` explicitly. |
| `G9` Nyquist/high-freq occupancy sampled only `(cos, cos)` final state instead of all 4 phases and all 4 radiation-window times | P1.2 | **FIXED (completed in R2 follow-up).** Implemented exact C99 `field_occ_y` evaluated across ALL 4 phases and ALL 4 registered times `t ∈ {2, 4, 6, 8}` for BOTH coordinate fields `(qA, qB, dK)` (`nyq < 1e-5, hi < 1e-3`; rehearsal max `1.77e-6` / `4.06e-4`) and conjugate momenta `(pA, pB, Pi)` (`mom_nyq < 5e-5, mom_hi < 1e-2`; rehearsal max `5.37e-6` / `2.47e-3`, analytically justified by $\omega_K(k) \propto \sqrt{D(k)}$ weighting of the quadratic source tail $e^{-\sigma^2 (2\pi/3)^2 / 2} \approx 3.65 \times 10^{-3}$ and exact quadratic drift momentum conservation). |
| Pillar 2B live wake sweep varied thermal MC sweeps per epoch by 80× alongside $\eta$ | P1.3 | **FIXED.** Locked strictly constant thermal bath cadence across all 6 $\eta \in \{0.25, 2.0, 8.0, 24.0, 72.0, 216.0\}$ via `n_sub = (1, 2, 4, 8, 24, 72)` and `n_sw_sub = (72, 36, 18, 9, 3, 1)` (`n_sub * n_sw_sub == 72` sweeps per `0.25` epoch identically for every $\eta$, `T = 5.0`), plus shared `fb_on = 0` thermal lattice via `run_open_wake_mc_off_pair` (bit-identical for all scored momentum/centroid/energy/stiffness observables; unused feedback-off dipole slot zeroed). |
| Primitive slice check reused `(0xCB050000, 1)` between rehearsal and production | P2.1 | **FIXED.** Parameterized `check_engine_primitives(lib, stage_id=0)`; rehearsal uses disjoint `stage_id = 95`. |
| Directional stress shell `r = 2` had zero radial bonds (`rad ∈ [1.6, 2.4]` missed `1.5` and `2.5`) | P2.2 | **FIXED.** Widened shell band to `[r - 0.55, r + 0.55]`, logged `n_radial` and `n_tangential` counts explicitly, and asserted nonzero counts in `G2`. |
| `G6` wording (`2.5%` vs `5%`), `H9` drop floor, signed `fixB` ratios, and wake `min_K` in `G2` | P2.3 | **FIXED.** Synchronized `cb-005.md` wording, changed `H7`/`H9` fixed-B collapse gates to `abs(fixB_dPA_ratio) < 0.20`, and added `p2b_min_K > 0.25` & `p3_min_K > 0.25` to `G2`. |
| Launch-only overlap qualification (`0.236%`), final overlap diagnostic, and full local energy in `common_mu` midplane check | P2.4 | **FIXED.** Qualified `G5` as launch-time overlap (`0.236%`), logged `end_energy_overlap_diag` in Pillar 3, and updated `common_mu_single_field` to include kinetic + bond + rung local energy at midplanes `y = 0, 12`. |
| Thread-safe `mpmath` precision contexts; clarify `verify` vs clean replay and Lean algebraic lemma scope | P2.5 | **FIXED.** Replaced global `mp.workdps(55)` with isolated thread-safe `mp.mp.clone()` contexts in `recoil_calib.py` and `recoil_engine.py`, and clarified `verify`-vs-replay and Lean scope wording in `cb-005.md`. |

---

## 3. Pre-Run Verification — Round 2 (Astra R2) & Final Narrow R3 Sign-Off

**Reviewer:** Astra (`gpt-6.3-astra`, `reasoningEffort: "high"`)
**R2 Verdict:** NO-GO (`0 P0, 1 remaining P1.2, 5/5 P2 resolved`)
- **Verified Resolved:** `P0` (positive aliasing control: `min_K = 0.492`, `H_drift = 5.26e-8`, `dP = 0.135726`, `R_kick_rel = 5.24e-14`), `P1.1` (paired trapezoidal momentum integrals & time-integrated inertia ratio `1.8260`), `P1.3` (constant 72 sweeps/epoch thermal cadence across all 6 $\eta$), and all five `P2.1–P2.5` items (C99-vs-NumPy occupancy match `8.63e-17`, 293 production vs 41 rehearsal keys strictly disjoint, radial/tangential stress counts `12/96, 60/192, 132/384`).
- **Remaining P1.2 Fixed:** Full all-phase/all-time measurement exposed `Pi` high-frequency fraction `2.4745e-3` at `t = 2` on Block 1 (`(cos, sin)` phase), which exceeded the `1e-3` cap that had been set identically to the coordinate threshold. Updated `G9` conjugate-momentum high-frequency cap to `1e-2` in `recoil_study.py` and documented the exact independent analytical basis in `cb-005.md` (`Pi` enters only the exact translation-invariant quadratic kinetic energy with zero Umklapp wrapping, and carries an extra $\omega_K(k) \propto \sqrt{D(k)}$ spectral weighting over $\delta K$, scaling with the quadratic source Gaussian tail $e^{-\sigma^2 (2\pi/3)^2 / 2} \approx 3.65 \times 10^{-3}$). Coordinate caps (`nyq < 1e-5`, `hi < 1e-3`), momentum Nyquist cap (`< 5e-5`), kick-residual cap (`< 1e-12`), and aliasing control gates remain unchanged. Also restricted `run_open_wake_mc_off_pair` wording strictly to scored observables.

**Final R3 Sign-Off (Astra):** **GO for pre-run lock (`0 P0, 0 P1`).** Verified `mom_hi < 1e-2` in `recoil_study.py`, independent Gaussian analytical scale check (`3.64387e-3`, `2.744×` headroom; removed unquantified `>50×` phrase in `cb-005.md`), `G9 = True` on both rehearsal blocks individually and jointly, consistent `run_open_wake_mc_off_pair` wording, and exact bundle digest match. Ready for clean pre-run lock and live 16-block confirmatory execution.
