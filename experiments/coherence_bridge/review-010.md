---
doc_id: coherence-bridge-010-review
version: 1.0.0
last_updated: 2026-12-20
status: approved
author: Antigravity
---

# CB-010 Pre-Run Scientific Audit & Review Record

## Conceptual Summary

Before locking the CB-010 protocol and launching the sixteen-block confirmatory study, the experiment went through a full independent physics-and-design review followed by a bounded two-round pre-run scientific audit by an independent adversarial referee (Astra).

The central scientific question was whether our living three-dimensional rotation lattice can carry both gravitational-wave stretch-and-squeeze shapes cleanly on a twelve-neighbor crystal, transmit them as causal nonlinear waves that pull the average background stiffness downward strictly through curvature of the living restoring curve, and unify background gravity, an unpinned three-dimensional topological knot, and a traveling wave inside one single rotation field — without conflating strong-force scattering with gravity or overclaiming massless general-relativistic gravity.

The design review approved moving forward across all three pillars while catching critical measurement flaws in our early exploratory prototypes before production coding began: three normalization/sign errors in the exploratory susceptibility estimator, odd-sublattice zeros in the prototype measuring rod alongside the exact continuum ray-velocity law, periodic wraparound collisions in the short traveling-wave chain (resolved by tripling chain length so detectors sit strictly inside a clean first-passage window), and the need to pair a conditional mathematical proof of negative trace with explicit numerical convexity verification across the realized oscillation range.

After implementing the full production CB-010 stack, proving all nineteen Lean 4 theorems, and running a clean disjoint two-block rehearsal, Round 1 of the pre-run audit returned **FIX-THEN-R2** (`1 P0, 6 P1, P2 notes`) — catching a genuine scoring flaw where clamping a tiny or negative scalar stiffness denominator could turn a failed observation into a false pass, a subtle mismatch between matched perturbation momentum and full-field momentum in the co-propagating knot-plus-wave arm, a periodic-boundary wrap bug in the auxiliary centroid diagnostic, alignment between documented and computed wave speeds and instantaneous slowness readouts, full trajectory coverage in the safety gates, and provenance-bound resumption checks. Every finding was resolved cleanly, verified on a fresh disjoint two-block rehearsal, and independently confirmed in Round 2 (`0 P0, 0 P1`, **GO for clean pre-run lock**). Notably, during the subsequent sixteen-block confirmatory run, the Round 1 negative-denominator guard genuinely triggered on Block 05 and scored it honestly as a failed observation — directly validating the value of the pre-run audit.

## Technical Details & Receipts

### Review Threads (Verbatim Links)
- **Design Review (`Mixed — proceed after correcting measurement design`):** [Astra physics & design review for CB-010](t3-thread://v2/ca1e0d6c-caa5-40a8-bc9c-c907a214af4f/thread:delegated-task:command%3Amcp%3Aca22f331-ab16-4717-bd74-5eea1bab2a29%3Adelegate-task%3Acb010-astra-design-review-1)
- **Round 1 Scientific Audit (`FIX-THEN-R2 — 1 P0, 6 P1, P2 notes`):** [Astra R1 pre-run scientific audit for CB-010](t3-thread://v2/ca1e0d6c-caa5-40a8-bc9c-c907a214af4f/thread:delegated-task:command%3Amcp%3Ab41862cd-f056-4fbe-88e1-c42f36e08bfb%3Adelegate-task%3Acb010-astra-r1-prerun-audit)
- **Round 2 Final Verification (`GO for clean pre-run lock — 0 P0, 0 P1`):** [Astra R2 pre-run verification for CB-010](t3-thread://v2/ca1e0d6c-caa5-40a8-bc9c-c907a214af4f/thread:delegated-task:command%3Amcp%3Af4dbd344-3223-46dc-8aea-996f79dd310c%3Adelegate-task%3Acb010-astra-r2-prerun-verify)

### Complete Design -> R1 -> R2 Disposition Table

| Stage / ID | Finding | Resolution Verified in R2 |
|---|---|---|
| **Design P0 (P1)** | Exploratory FCC susceptibility used `F` instead of `F'`, `β/(MN)` instead of `2β/(MN)`, and `+0.5j q·δ` instead of `-0.5j q·δ`. | Fixed all three in production `spin2_study.py`; switched to single connected even-parity FCC crystal (`L = 20, N_act = 4000`) with 4-color independent-set updates, CRN-paired `±` drives, and explicit odd/even thermal trace decomposition. |
| **Design P1 (P1)** | Prototype Yukawa rods sampled forbidden odd-parity sites; continuum cancellation for arbitrary direction `n` requires ray velocity `1/√(M nᵀ G⁻¹ n)`, and transverse area is preserved only to first order (`√(1 - h²) < 1`). | Restricted rods strictly to reachable even-parity sites (`L_rod = 48, m0 = 0.25`); proved exact `ligo_ray_ruler_universal_c_local_one` and `ligo_transverse_area_lt_one` in `Spin2SingleField.lean`. |
| **Design P0 (P2)** | Short `Lz = 48` chain allowed periodic collision at `z = 24`; negative-trace Lean theorem is conditional on averaged force balance and local convexity. | Tripled chain length to `Lz = 144` with compact `C¹` raised-cosine burst (`t <= 12`) and strictly pre-return detector window (`t <= 62`, wraparound `t ~ 100`); added 17-point numerical `F''_{12}(K) > 0` check across realized `[K_min, K_max]` in `G2` and narrowed scope explicitly in `cb-010.md`. |
| **Design P1 (P3)** | Co-propagating Skyrmion+Wave must isolate pure living inertia `Δ_inertia = D(s, 1/s, q_s) - D(s, 1, q_s)` at identical Skyrmion shape `q_s`. | Implemented exact `Δ_inertia` isolation across `sky`, `cloak`, and `overcool`, plus separate stiffness+shape, co-relaxation sensitivity, strong anisotropy, simultaneous `SU(2)` rotation, and full canonical 3-way Strang closure `H(q, p, K, Π)`. |
| **R1 P0.1** | Clamping `D_tr(0)` to `1e-12` turned nonpositive `D_tr(0) <= 0` samples into giant false-positive `H1d` ratios. | Removed clamp; required `D_tr(0) > 0` explicitly, recording `D_tr_q2_over_q0 = null` and failing `H1d` for any nonpositive denominator while preserving signed raw `D_tr(0)`. **Validated live in confirmatory Block 05 (`D_tr(0) = -0.02831 -> null -> FAIL`).** |
| **R1 P1.1** | Arm 3B mixed initial-reference perturbation gradient with separately evolved sky-only subtraction; full-field canonical momentum has opposite sign due to Skyrmion recoil. | Defined primary Arm 3B momentum strictly from matched evolved differences `(δq, δv) = (q_sw - q_so, v_sw - v_so)` and reported full-field canonical momentum separately. |
| **R1 P1.2** | Outgoing centroid cross-check averaged signed coordinates across a periodic boundary (`5.62` on flat null). | Replaced with periodic circular centroid on matched wave-perturbation kinetic density (`0.0` on flat null, `+1.615e-5` on sky bowl), documented explicitly as an auxiliary diagnostic. |
| **R1 P1.3** | `cb-010.md` named peak-arrival velocity while engine computed squared-strain centroid velocity. | Aligned `cb-010.md` and `spin2_engine.py` with squared-strain centroid velocity `v_gw` as primary and peak velocity `v_peak` as explicit diagnostic. |
| **R1 P1.4** | Clarify Pillar 2 detector readout scope as instantaneous unit-arm slowness response at `z2 = 24`. | Scoped explicitly in `cb-010.md` §1 and verified exact zero orthogonal crosstalk (`0.0`) and `v_gw` matching in R2. |
| **R1 P1.5** | `G0` / `G3` omitted norm, energy, and sector-specific topology checks on matched wave-free `Sky_only` and vacuum control trajectories. | Expanded `G0` and `G3` to enforce norm, energy, and sector-specific topology (`B = 0` vacuum, `B = -1 → -1` Sky+Wave and Sky-only) across every trajectory (all 82 rehearsal trajectories verified in R2). |
| **R1 P1.6** | Resumption did not reject bundle/revision/mode/cleanliness mismatches, and `metric_engine.py` was missing from `pre_run_bundle_sha256`. | Added `metric_engine.py` to the 9-file bundle hash (`c39e427b...`) and bound block resumption strictly to matching `pre_run_bundle_sha256`, `git_head`, `mode`, and `stages`. |
| **R1 P2** | Minor preregistration wording, retained diagnostics, and aggregate audit alignment. | Resolved across `cb-010.md` and `spin2_study.py`; confirmed `0 P0 / 0 P1` in R2 GO. |

### Post-Lock Confirmatory & Replay Verification Receipts
- **Locked Commit:** `2aca9ace8032f3df0f89e45242e7139ce405202d` (`git_dirty = False`, `pre_run_bundle_sha256 = c39e427b79855419b25b2c8741b4860dfe55b7bd4bfdabd823cd43451b9ebf34`).
- **Confirmatory Execution & Clean-Git Audit:** `python3 experiments/physics/coherence_bridge/spin2_study.py --confirmatory --workers 4 --require-clean-git` -> archived in local commit `996e3245db88b7487b6d7e06f041750879f89155` -> `spin2_study.py --audit-only --out-dir receipts/cb-010 --require-clean-git` -> **`CB010_AUDIT_OK`** (`G0=G1=G2=G3=True`, `V1=V2=V3=PASS`, `OVERALL=PASS`).
- **Independent 16-Block Detached Bit-Exact Replay (`receipts/replay-010.log`):** **`CB010_BIT_EXACT_REPLAY_OK`** from clean detached checkout of `2aca9ace8032f3df0f89e45242e7139ce405202d` (`--workers 8`, `571.3s`): `CB010_AUDIT_OK`, `summary.json BYTE_IDENTICAL` (`99a8d0fb569929b0363436114dd166bdbccd1b6392d8ace86a588b0698549e68`), `block_01_traces.npz BYTE_IDENTICAL` (`17fcb658f1c682671bea03275f574fc60e5687c5c0ecc29c36cb86fe00338699`), `16/16` blocks bit-exact across all scientific fields.
