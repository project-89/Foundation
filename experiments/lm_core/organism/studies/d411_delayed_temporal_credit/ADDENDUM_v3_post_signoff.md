# Post-Sign-Off Unlocked Addendum — Wave 6 Track 6C (`d411_delayed_temporal_credit` v3)

- **Date:** 2026-11-27
- **Status:** Unlocked interpretive & diagnostic addendum per Opus 5.5 Round-2 Sign-Off (`reviews/opus55_r2_signoff.md`, §6 items 1–3).
- **Immutability Guarantee:** ZERO locked files (`temporal_credit_tasks.py`, `oscillator_credit_engine.py`, `dev_sweep_d411.py`, `run_d411_temporal_credit.py`, `generate_report.py`, `dev_sweep_d411.json`, `AMENDMENT_v1_v2.json`), `PREREG_LOCK.json`, `results_d411.json`, or `REPORT.md` were modified after lock creation (`2026-11-27T10:04:10Z`).
- **Pre-Registered Confirmatory Cohort v3 Verdict (UNCHANGED):** **`FALSIFIED`** (`TEMPORAL-1` init gate `19/20` on fixed `beta=0.002` `rel <= 1e-3`; behavioral primary contrasts `TC1–TC4` passed `4/4` at Holm `p = 7.63e-06`). Per `reviews/opus55_r2_signoff.md` §6.4, NO rung is promoted from v3.

---

## 1. Exact Trigger of the Pre-Registered `FALSIFIED` Verdict & Seed `627` Full Record

Confirmatory Cohort v3 (`seeds 621–640`) passed all four behavioral primary contrasts (`TC1–TC4`, `20/20` positive, Holm `p = 7.63e-06` each), but failed the locked `20/20` `TEMPORAL-1` init gate on **seed `627`** alone (`19/20` passed; `free_converged = True`, `nudged_converged_all_actions = True`, `free_settle_steps = 2545`, `free_settle_grad_inf = 9.99e-12`):

- Direct cost `C_a(theta*)` centered EP vs central FD (4 actions): `cos = [0.999999999, 0.999999110, 0.999997684, 0.999999555]` (all `>= 0.9999`), `rel_err = [4.76e-05, 2.93e-03, 1.04e-02, 1.63e-03]` (exceeded `1e-3`).
- Boltzmann score `log P(a | theta*)` centered EP vs central FD (4 actions): `cos = [0.999994904, 0.999999815, 0.999999997, 0.999999710]` (all `>= 0.9999`), `rel_err = [9.28e-03, 1.03e-03, 2.31e-04, 1.42e-03]` (exceeded `1e-3`), `max_nudge_disp_rad = 0.01912 rad`.
- Production-tolerance probe (`tol = 1e-5`): `cos = 0.999922` (`PASS`).

### Exploratory Post-Sign-Off Diagnosis of Seed `627` (`exploratory_seed627_diag.json`, DOES NOT CHANGE VERDICT)

At seed `627`'s equilibrium `theta*` (converged to `9.95e-14` in `3092` steps; `max|th_25k - th_200k| = 1.50e-10`; FD `eps` stability `< 6.4e-6` across `eps in {1e-7, 1e-6, 1e-5}`), the clamped free Hessian has a soft mode `lambda_min = 0.06593` (vs `lambda_2 = 0.2570`, `lambda_max = 1.9255`), inflating the `O(beta^2)` finite-nudge cubic curvature term at fixed `beta = 0.002`. Halving `beta` confirms exact quadratic `O(beta^2)` convergence to the exact gradient:

| `beta` | Cosine (Action 0) | Relative Error | Ratio vs Previous `beta` (Exact `2^2 = 4.00`) | Max Nudge Disp (rad) |
|---:|---:|---:|---:|---:|
| `0.0040` | `0.999905814` | `0.040942` | — | `0.04331` |
| `0.0020` | `0.999994932` | `0.009239` | `4.43x` | `0.01912` |
| `0.0010` | `0.999999694` | `0.002257` | `4.09x` | `0.00908` |
| `0.0005` | `0.999999981` | `0.000561` | `4.02x` | `0.00443` |

Thus seed `627` falsifies the fixed-`beta = 0.002` uniform `1e-3` magnitude bound across arbitrary random bodies, NOT the centered EP `O(beta^2)` mathematical identity. For v4 (new seeds `641–660`), `TEMPORAL-1` should be evaluated per rung via explicit `beta^2`-scaling across `beta in {0.004, 0.002, 0.001}`.

---

## 2. Explicit Scientific Interpretation & Caveats (Addressing Round-2 N2, N3, N4, N6, M5(c), M7)

1. **`TEMPORAL-3` / `M_SR` Performance Nulls vs Critic-Level Revaluation (N3, N4):**
   - On fixed-reward Task B (`4+4` and `8+8`), all four isolating performance contrasts comparing `EP_SR` against simpler forward mechanisms are **null** (`S13: EP_SR - EP_TD_noSR = -0.0250`, `p = 0.509`; `S14: EP_SR - EP_Elig = -0.0348`, `p = 0.298`; `S16: EP_SR - EP_Elig_g1 = -0.0115`, `p = 0.805`; `S23: BL EP_SR - EP_TD_noSR = +0.0120`, `p = 0.819`; `S24: BL EP_SR - EP_Elig_g1 = +0.0155`, `p = 0.763`).
   - Thus v3 establishes **two-hop forward credit** (`TC3`, `S11`, `S12`, `S17`, `S19`, `S20`), NOT that the successor matrix `M_SR` is necessary for fixed-reward Task B performance: a 12-parameter linear TD critic (`M = I`) or zero-decay eligibility (`gamma_e = 1.0`) matches `EP_SR`.
   - `EP_SR`'s unique positive separation (`S26: +0.8538`, `S27: +0.8045`, `20/20`, `p = 1.91e-06`, flipping positive→negative on `19/20` seeds) is **strictly at the critic value-revaluation level** (note that `w_MF` is structurally unchanged at `0.0` and `M = I` is driven toward `0` on `z_1`, so `S26/S27` act as one-sample tests of `Delta V_SR(z_1) < 0` confirming `M_SR z_1` learned a policy-weighted `z_2` component; policy-level revaluation in `W` remains open for v4).
2. **`max_steps = 5000` Numerical Sensitivity (N2):**
   - On seeds `621–623`, extending the settle cap from `1200` to `5000` lowers non-convergence from `1.0–5.9%` to `0.06–0.40%` while moving individual seeds substantially (e.g., seed `621` Task B `EP_SR: 0.925 -> 0.635`; Task A `EP_Elig: 0.875 -> 0.780`).
   - Large effects vs chance controls (`TC1–TC4`, `+0.57` to `+0.68`) are robust to this sensitivity, whereas small arm-vs-arm differences (`0.01–0.04` in `S13–S16`, `S23`, `S24`) lie inside numerical settle-cap variance and must be read as **"no detectable difference"**, not equivalence. All v3 results describe the system under the `1200`-step settle cap.
3. **Trained-`W` Gradcheck Overall Count (N6):**
   - In `audit_extract.json`, the overall `temporal1_trained_summary.pass_count` is **`18/20`** (one seed missed `rel <= 1e-3` at `2.00e-03` with `cos = 0.9999993`, and a distinct seed had `cos_prod = 0.9845 < 0.99` on the perturbed non-stationary probe).
4. **Operational Lean Check Relabelled as Structural (M5(c)):**
   - Checking `0.5 * (D + D^T) == 0` for an explicitly skew-constructed `sin(theta_i - theta_j)` matrix holds identically by construction and does not exercise `_apply_bond_update_nb`; it is relabelled as a structural property rather than empirical evidence and should be removed from any v4 gate.
5. **Dev Sweep Provenance Status (M7):**
   - `dev_sweep_d411.json` (`09798736...`) was produced under the v1/v2 144-bond engine (`body_params == 144` verified) and was NOT re-run after changing Task B `EP_SR` dissipation from twice- to once-per-episode in v3; v4 should re-run the dev sweep under the locked engine with its SHA-256 recorded inside the dev JSON.
