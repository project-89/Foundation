---
doc_id: coherence-bridge-011-review
version: 1.0.0
last_updated: 2026-12-20
status: approved
author: Antigravity
---

# CB-011 Pre-Run Scientific Audit & Review Record

## Conceptual Summary

Before locking CB-011 and running the sixteen-block confirmatory study, the experiment underwent an independent physics-and-design review followed by a bounded two-round pre-run scientific audit by an independent adversarial referee (Astra).

The central scientific question was whether our unified three-dimensional living rotation lattice can push a completely unpinned topological knot across a thermally grown stiffness hill, close the equal-and-opposite mechanical recoil inside the surrounding bond field, and account honestly for the microscopic heat current and entropy cost inside a real two-reservoir non-equilibrium heat engine.

The design review approved moving forward while highlighting the key architectural improvements needed before production coding: running all three pillars on one shared box so the free knot and closed recoil interact directly with the thermally grown living fields, rebuilding the moving-wave integrator around a fresh midpoint with explicit external-work convergence, testing continuum spatial refinement on closed spectral momentum closure rather than claiming exact discrete conservation, splitting living bond growth cleanly from fixed-background two-reservoir calorimetry, verifying the microscopic spin sampler directly against exact analytic moments, isolating a true non-touching exterior shell alongside a non-living feed-forward control, and normalizing living leverage against steady-state heat transport so arbitrary clock scales cancel out.

After building the full production stack, verifying all nineteen Lean 4 theorems, and running a clean disjoint two-block rehearsal, Round 1 of the pre-run audit returned **HOLD-FOR-FIXES** (`1 P0, 5 P1, 4 P2`) — uncovering a genuine, high-impact physical finding: at our initial near-critical operating point, heating the core by six percent pushed the living feedback across the spinodal collapse boundary after roughly one hundred fifty epochs, masking non-stationary drift behind a short sixty-epoch preparation window and an absolute-stiffness drift check. Moving the operating point slightly above that edge and extending preparation to two hundred sixty epochs settled every single arm — including heating and the knotted source — into a stationary, collapse-free state verified independently by Astra out to `1,280` epochs (`-0.47%` cooling drift, `+0.71%` heating drift). Round 1 also caught inconsistent continuum scaling in the refined-grid spatial test, a mismatch between paired and raw filtered backgrounds in the grown-field recoil arm, overstated finite-burn-in unbiasedness language on paired excess currents, lack of per-block stochasticity on the frozen-bond kill-switch, and incomplete checkpoint coverage on mechanical extrema and deterministic trajectories.

Every single Round 1 blocker was resolved cleanly, verified on a fresh disjoint two-block rehearsal, and independently confirmed in Round 2 (`0 P0, 0 P1`, **GO for clean local Git lock**), with one final non-blocking prose tightening applied to describe the operating point honestly as empirically collapse-free over the tested windows.

## Technical Details & Receipts

### Review Threads (Verbatim Links)
- **Design Review (`PROCEED AFTER FIXES`):** [Astra physics & design review for CB-011](t3-thread://v2/ca1e0d6c-caa5-40a8-bc9c-c907a214af4f/thread:delegated-task:command%3Amcp%3Ad8dc6d6e-50d2-4496-9c8a-4fc07bec245d%3Adelegate-task%3Acb011-astra-design-review-1)
- **Round 1 Scientific Audit (`HOLD-FOR-FIXES — 1 P0, 5 P1, 4 P2`):** [Astra R1 pre-run scientific audit for CB-011](t3-thread://v2/ca1e0d6c-caa5-40a8-bc9c-c907a214af4f/thread:delegated-task:command%3Amcp%3A55ab6bb4-ee52-4ba2-80fa-cbb7ba3e49ea%3Adelegate-task%3Acb011-astra-r1-prerun-audit)
- **Round 2 Final Verification (`GO — 0 P0, 0 P1, 3 P2`):** [Astra R2 pre-run verification for CB-011](t3-thread://v2/ca1e0d6c-caa5-40a8-bc9c-c907a214af4f/thread:delegated-task:command%3Amcp%3A1ca8cc34-3b54-4b1d-95f4-c620ff1acff6%3Adelegate-task%3Acb011-astra-r2-prerun-verify)

### Complete Design -> R1 -> R2 Disposition Table

| Stage / ID | Finding | Resolution Verified in R2 |
|---|---|---|
| **Design (P1–P3)** | Unify `L = 24` geometry across Pillars 1–3; midpoint-corrected traveling wave with `W_drive` `O(dt²)`; paired `DiD_inertia` + weak-ramp rigid-soliton check; approximate continuum spectral momentum with Nyquist zeroing & `L = 24 vs 32`; Wood (1994) `S³` Gibbs unit test; Stage 3A/3B split; disjoint exterior shell + feed-forward control; transport-normalized leverage. | All implemented in `surf_engine.py`, `surf_study.py`, `cb-011.md`, and `SurfingThermodynamics.lean` (`19/19` verified with `-DwarningAsError=true`, zero `sorryAx`, standard axioms only). |
| **R1 P0.1** | Stage 3A (`t_near = 2.90`, `LIVE_EQ_EP = 60`) had not reached stationarity; heating `δ = -0.06` crossed the spinodal collapse boundary at longer epochs while the gate checked only absolute `K_core` drift. | Moved `T_NEAR = 3.20` with `CLR_ETA = 0.45`, `LIVE_CYC_PER_EP = 1`, `LIVE_EQ_EP = 260`, `LIVE_PROD_EP = 80`, added `K_h1_out`, and gated **paired equilibrium-subtracted** half-window drifts across all 6 key contrasts plus calorimetry current & energy stationarity. Independently verified by Astra out to `1,280` epochs (`-0.47%` cool, `+0.71%` heat, zero collapses). |
| **R1 P1.1** | `L = 32` spatial refinement had inconsistent dynamical scaling (`κ_K` scaled by `λ²`, `V_CLR` unscaled, mismatched `T_phys = 3.0` vs `4.0`, loose `sky_32` gradient `1.4e-5`). | Added `v_clr_scale` (`= a² = 0.5625` at `L = 32`), kept `μ_K, κ_K` unchanged, matched exact `T_phys = 4.80` (`480` steps at `L = 24`, `640` at `L = 32`), and tightened `sky_32` (`grad = 2.29e-11`, gated `< 2e-6`). `L = 32` beats `L = 24` by `36.16×` (`2,066,583×` closure). |
| **R1 P1.2** | `H2d` initialized from `1 + LP((K_+0.06 - K_0)/K_eq)` instead of registered `LP(K_+0.06)`. | Switched `H2d` directly to `lowpass_filter_s3(L, near_p6["K_ness"] / Kn_eq, k_mode_cut=3)`, matching `cb-011.md` verbatim. |
| **R1 P1.3** | Overstated exact finite-burn-in and ratio unbiasedness of `J_Q^cv` and TUR variance calibration. | Extended `CAL_EQ_CYC = 120`, reworded `J_Q^cv` honestly as a CRN-paired excess-current estimator (asymptotically unbiased in the stationary limit), removed exact TUR variance claims, and documented `0.35/√n` and `0.60/√n` as preregistered empirical tolerances. |
| **R1 P1.4** | `H2c` froze an identical analytic dipole in every block (no stochastic replication across blocks). | Switched `H2c` to freeze each block's own `LP(K_+0.06)` field as a genuinely stochastic paired kill-switch against `H2d` (`P_sky ∈ [2.592, 4.773]` across confirmatory blocks, `P_K = 0`, closure `1.000000`). |
| **R1 P1.5** | Closed extrema sampled at 20 checkpoints; `H2b` omitted negative-dipole closure; `G0` omitted several deterministic trajectories; `H1d` omitted same-block Heavy dipole direction. | Upgraded `run_closed_recoil_cb11` to every-step extrema (zero checkpoint aliasing), gated both dipole polarities in `H2b`, added all `20` deterministic trajectories to `G0` norm & topology checks, and enforced same-block Heavy direction in `H1d`. |
| **R1 P2.1–P2.4** | Stage 3A `clausius_err` omitted `W_K`; log raw `proto_dy2_over_Prev`; add 95% Student-t CIs; run locked confirmatory into an external out-dir for clean-Git auditing. | All resolved (`stage3a` `clausius_err` adjusted for `W_K` -> `~1e-11`, both raw and CV secondary ratios logged, 95% Student-t CIs in `_stats()`, locked confirmatory executed into `/tmp/cb11-confirmatory-out` with `--require-clean-git`). |
| **R2 P2.5** | Non-blocking prose qualification: `β_C K_core` on heated blocks sits at `2.68–2.70`, so describe `t_near = 3.20` as empirically collapse-free over tested windows rather than asserting a permanent spinodal mechanism. | Applied 1-line prose tightening in `cb-011.md` line 22 prior to locking `LOCK_HEAD_011`. |

### Post-Lock Confirmatory & Replay Verification Receipts
- **Locked Commit (`LOCK_HEAD_011`):** `2bcfb14db13fd1a77a28d44c822e29b737f4a05a` (`git_dirty = False`, `pre_run_bundle_sha256 = d0d9849160dae8105e8050ed097c7be887590e9c7a5b2e32a3993e78876ba030`).
- **Confirmatory Execution & Clean-Git Audit:** `python3 experiments/physics/coherence_bridge/surf_study.py --confirmatory --workers 8 --require-clean-git --out-dir /tmp/cb11-confirmatory-out` -> archived locally in commit `77b42eaeed4351ecb4210c24f6318b8dcce2eb49` -> `surf_study.py --audit-only --out-dir receipts/cb-011 --require-clean-git` -> **`CB011_AUDIT_OK`** (`G0=G1=G2=G3=True`, `V1=FAIL [4/5]`, `V2=PASS [5/5]`, `V3=PASS [5/5]`, `OVERALL=FAIL [14/15]`).
- **Independent 16-Block Detached Bit-Exact Replay (`receipts/replay-011.log`):** **`CB011_BIT_EXACT_REPLAY_OK`** from clean detached checkout of `2bcfb14db13fd1a77a28d44c822e29b737f4a05a` (`--workers 8 --require-clean-git`, `1013.5s`): `summary.json BYTE_IDENTICAL` (`b6de217cf6b7954f01e5f37553b21b5a35baa682cc50e5f2179b48854d5e44f5`), `deterministic.json` bit-exact excl. `wall_seconds`, `16/16` `block_XX.json` bit-exact excl. `wall_seconds`.
