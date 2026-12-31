---
doc_id: coherence-bridge-008-review
version: 1.0.0
last_updated: 2026-12-19
status: approved
author: Antigravity
---

# CB-008 Pre-Run Scientific Audit & Review Record

## Conceptual Summary

Before locking the CB-008 protocol and launching the 16-block confirmatory study, the experiment went through a design review and a bounded two-round pre-run scientific audit by an independent adversarial referee (Astra).

The core question was whether a single self-adjusting `SU(2)` lattice could pass every mathematical, numerical, and causal check needed to test all four pillars honestly: living substrate amplification, wave bending, an unpinned self-bound 3D Skyrmion carving its own gravitational well, and closed momentum exchange between waves and living bonds.

The first pre-run audit returned a **HOLD** after catching real, reproducible control flaws: the high-frequency pulse in the bath test wrapped around the lattice cutoff and broke instantaneous momentum balance, the deliberately aliased failure test was too symmetric to carry momentum, the point-star bending probe partially overlapped the six central source bonds, the two-packet recoil displacement flipped sign depending on whether packet position or live binding-shifted energy density was tracked, and several integrity checks needed exact alignment with the written protocol.

All five substantive findings and all four minor precision notes were repaired, verified in a fresh disjoint two-block rehearsal (`cb008_rehearsal_v5`, with the earlier R1 rehearsal preserved intact), and independently re-verified in Round 2. Round 2 returned **0 P0, 0 P1, GO**, clearing CB-008 for clean commit locking and full confirmatory execution.

## Technical Details & Receipts

### Review Threads
- **Design Review:** [Astra physics & design review for CB-008](t3-thread://v2/ca1e0d6c-caa5-40a8-bc9c-c907a214af4f/thread:delegated-task:command%3Amcp%3Aa704db56-ddd2-40f0-8eba-a87317b978c7%3Adelegate-task%3Acb008-astra-design-review-1)
- **Round 1 Scientific Audit (`HOLD — 1 P0, 4 P1, 4 P2`):** [Astra R1 pre-run scientific audit for CB-008](t3-thread://v2/ca1e0d6c-caa5-40a8-bc9c-c907a214af4f/thread:delegated-task:command%3Amcp%3Aa704db56-ddd2-40f0-8eba-a87317b978c7%3Adelegate-task%3Acb008-astra-r1-prerun-audit)
- **Round 2 Final Verification (`GO — 0 P0, 0 P1, 2 wording-only P2`):** [Astra R2 final pre-run verification for CB-008](t3-thread://v2/ca1e0d6c-caa5-40a8-bc9c-c907a214af4f/thread:delegated-task:command%3Amcp%3A06430453-b1fc-4498-aa4b-b40fc657a845%3Adelegate-task%3Acb008-astra-r2-prerun-verify)

### Complete R1 -> R2 Disposition Table

| ID | R1 Finding | Resolution Verified in R2 (`cb008_rehearsal_v5`) |
|---|---|---|
| **P0.1** | `G9` omitted `H8`, whose `m_y ∈ {3, 4}` pulse aliased at `8 + 4 = 12 = L/2` (`pdot_rel = 0.0013–0.0082`). | Replaced `H8` with non-aliasing `m_y ∈ {2, 3}` pulse, `|m_a| <= 1` bath, `{2, 3, 4}` band (max cubic beat `9 < 12`) and gated BOTH `H7` (`4.61e-6`) and all 4 dynamical `H8` preps (`1.27e-5`) `< 1e-4` in `G9`; `H8` gain `2.03e7×`. |
| **P1.1** | `G9` aliasing fixture was reflection-symmetric (`dP_mat = 1.4e-15` roundoff). | Replaced with reflection-asymmetric high-k wave (`dP_mat = 0.06037 >> 1e-5`, `nyq = 0.7319`, `gain = 0.8573`); gated `max_dP_mat > 1e-5` in `G9`. |
| **P1.2** | `H2` point-star probe had `30.7%–35.2%` overlap with the 6 origin-star source bonds. | Added mandatory per-block strict 6-source-bond-excluded vacuum-exterior control (`ext6_liv/frz = 1.731×`, `ext6_cub/minkg = 1.816×`, both required `> 1.50` in `V2`) and updated `cb-008.md` accurately. |
| **P1.3** | `H7` live-Hamiltonian energy centroid reverses sign vs flat-reference packet centroid. | Added `eval_su2_live_energy_centroid` in `su2_engine.py`; explicitly preregistered flat-ref packet-position (`+7.93e-7 / -3.97e-7`, ratio `2.0006`) and canonical `p/E_0` (`1.9998`) while reporting instantaneous live-energy centroid (`-5.64e-7 / +2.82e-7`, ratio `2.0019`) alongside. |
| **P1.4** | Six gate/doc discrepancies across `G1, G2, G3, G5, G6, G7`. | Tightened `G1` all 4 null+massive tangent FDs `< 1e-6` (`4.31e-7`); extended `G2` stationarity & tail-step guards across all 6 bowls; added cubic AFM stiffness slope into `G3` (`5.22e-5`); covered all 16 per-block nonlinear flights in `G5`; gated all 3 taper/box ratios in `G6` (`0.43%`, `3.5e-13`, `0.27%`); gated analytic `cosh` ruler (`1.08e-5 < 1e-3`) and `|L32 - L24|` (`2.85e-12 < 1e-6`) in `G7`. |
| **P2.1** | Slice root diagnostic mixed log-density residual and coordinate width. | `solve_slice_root_exact` stops strictly on certified coordinate width `(hi - lo) <= 1e-13` (maximum observed `9.99895e-14`). |
| **P2.2** | `G5` `n_iter_cap` and auxiliary bowl slice counters omitted from global tally. | Aggregated every slice call globally (`2,752,362,816` rehearsal calls: `0` bad brackets, `0` caps). |
| **P2.3** | `su2_study.py` clean-Git and `N = 16` checks optional. | Confirmatory CLI enforces clean Git and locked `N = 16` by default; `manifest.json` & `su2_audit.py` also record/verify the 4 shared committed modules. |
| **P2.4** | Minor Lean scope wording overclaim in `cb-008.md`. | Tightened `cb-008.md` §2 to exact Lean theorem statements; `UnifiedSU2Substrate.lean` & `receipts/lean-008.log` (`26/26` theorems, `0` sorry) unchanged since R1. |

### Post-R2 Wording Cleanup Before Lock
Both non-blocking R2 wording notes (`cb-008.md` §4 `-12 <= dx, dy, dz < 12` embedding convention and `su2_controls.py` module docstring description of Pillar II) were updated immediately prior to creating the clean pre-run lock commit (`LOCK_HEAD_008`). Zero physics, C99 kernel, or scoring logic changed after R2 GO (`c99_sha256` identical: `9f099ca0299809ebcc619ee9d72630b97f2d2d0334ff8b2158012419cd3424bb`).
