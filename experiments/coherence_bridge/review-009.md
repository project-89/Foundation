---
doc_id: coherence-bridge-009-review
version: 1.0.0
last_updated: 2026-12-20
status: approved
author: Antigravity
---

# CB-009 Pre-Run Scientific Audit & Review Record

## Conceptual Summary

Before locking the CB-009 protocol and launching the sixteen-block confirmatory study, the experiment went through a full physics-and-design review followed by a bounded two-round pre-run scientific audit by an independent adversarial referee (Astra).

The central design question was whether local thermal ordering inside a living three-dimensional rotation lattice can produce repulsive light bending, cancel or invert the gravity of a real self-supporting three-dimensional knot along a chosen path, and steer a passing wave much more effectively with gentle sustained pacing than with sudden bursts — all without overclaiming thermodynamic dissipation or hiding boundary artifacts.

The design review gave **GO** to the control experiment while flagging two crucial physical discipline points before coding began: first, an alignment-energy difference computed against a flat reference measures an equilibrium distribution shift rather than ongoing non-equilibrium heat dissipation, so it must be labeled honestly as a response proxy rather than entropy production; second, the outer warming shell sits close to the embedding boundary taper, so any global no-free-lunch test must be scored on the taper-independent full periodic lattice while reporting boundary sensitivity transparently.

After building the full CB-009 stack and verifying all four decoupled integrity gates on a disjoint two-block rehearsal, Round 1 of the pre-run audit returned **CONDITIONAL GO** (`0 P0, 1 P1, 5 P2`) with independent bit-exact replays passing across every physics module and Lean proof. The single blocking finding caught that writing confirmatory output inside the tracked source tree before recording final cleanliness could falsely mark a clean run as dirty; capturing immutable pre-run provenance at launch fixed that completely, alongside five precision clarifications in the preregistration and nullable wrong-sign diagnostics. Round 2 verified every fix (`0 P0, 0 P1, 1 minor print-formatting note`) and issued a clean **GO** to lock and run.

## Technical Details & Receipts

### Review Threads
- **Design Review (`GO for control, HOLD on thermodynamic overclaim`):** [Astra physics & design review for CB-009](t3-thread://v2/ca1e0d6c-caa5-40a8-bc9c-c907a214af4f/thread:delegated-task:command%3Amcp%3A341e798c-64f4-446f-80b3-767dd59e1ddb%3Adelegate-task%3Acb009-astra-design-review-1b)
- **Round 1 Scientific Audit (`CONDITIONAL GO — 0 P0, 1 P1, 5 P2`):** [Astra R1 pre-run scientific audit for CB-009](t3-thread://v2/ca1e0d6c-caa5-40a8-bc9c-c907a214af4f/thread:delegated-task:command%3Amcp%3A323d5f94-c57b-427b-933f-9619f81a2300%3Adelegate-task%3Acb009-astra-r1-prerun-audit)
- **Round 2 Final Verification (`GO — 0 P0, 0 P1, 1 minor P2`):** [Astra R2 pre-run verification for CB-009](t3-thread://v2/ca1e0d6c-caa5-40a8-bc9c-c907a214af4f/thread:delegated-task:command%3Amcp%3A98163750-38f2-4db4-ae32-5447503bdca9%3Adelegate-task%3Acb009-astra-r2-prerun-verify)

### Complete Design -> R1 -> R2 Disposition Table

| Stage / ID | Finding | Resolution Verified in R2 |
|---|---|---|
| **Design P0** | Alignment-energy contrast weighted by post-update `K` is an equilibrium Jeffreys/KL shift, not continuing non-equilibrium entropy production. | Renamed to pre-update `K`-weighted `drive_response_proxy` (with `β_eq`), proved fixed-`K` Jeffreys identity in `ActiveGravityControl.lean`, renamed `γ = 1.00 / 1.15` to balanced modulation / excess warming shell, removed dissipation positivity from `G3`. |
| **Design P1** | Outer shell (`r_s = 9.2`) overlaps `R_CUT = 11.5` taper (`9.5..11.5`); anti-bowl `H3` should use settled center `s_center` (~`1.029`), not instantaneous peak; pacing probe truncated `700` steps to `688`. | Scored `H6` monopole on taper-independent periodic `dK_tot`, added `R_CUT ∈ {11.0, 11.5, 11.95}` sensitivity diagnostics, kept `b = 10.5` diagnostic, evaluated `H3` at production-mean `s_center`, added zero-precharge `paced_transit_L2`, partitioned all `700` steps exactly (`12×44 + 4×43`) with duration-weighted `K3_avg`. |
| **R1 P1** | `ctrl_ledger.py` recomputed pre-run provenance after writing block files, causing clean default runs inside the tree to self-dirty. | Added `capture_pre_run_provenance()` before execution in `ctrl_ledger.py` and passed it into `write_study_archive()` in `ctrl_study.py`; verified clean-Git audit pass in isolated test. |
| **R1 P2 #1** | Complete equilibrium tilt relative to flat `K_eq` includes extra `K_pre - K_eq` stiffness-change term. | Disclosed explicitly in `cb-009.md` §1 (`drive_response_proxy` motivated by rather than equal to fixed-`K` Jeffreys identity). |
| **R1 P2 #2** | Clarify per-epoch (`28` epochs in Pillar 3) vs production-mean (Pillars 1–2) retention of `drive_response_proxy`. | Explicitly documented in `cb-009.md` §1. |
| **R1 P2 #3** | Define UP/DOWN deflection direction explicitly from `D = -(Py_end - Py_0) / |Px_0|`. | Explicitly documented in `cb-009.md` §1 and §4 (`D > 0` = `ΔPy < 0` toward `-y` / heated `-y` lobe). |
| **R1 P2 #4** | Clarify `G1_antibowl` near-only `max_K/K_eq` scope, `MinKG` non-`dH` exclusion, and `wt-foundation-rung31` checkout `144194dd9`. | Updated `cb-009.md` §2 and §3 to match exact implementation. |
| **R1 P2 #5** | Wrong-sign diagnostic ratio helpers emitted `NaN` under strict `allow_nan=False` serialization. | Replaced all ratio fallbacks with `None` (`null`) in `ctrl_controls.py` and guarded `_stats_arr` + scorers cleanly in `ctrl_score.py`. |
| **R2 P2** | Progress print line in `ctrl_study.py` formatted four nullable ratios without guarding `None`. | Added `_fmt(val, spec)` rendering `None` as `"NA"` immediately prior to locking `LOCK_HEAD_009` (`7faef0781d7d9c6189d9885920cbd96c63b03cba`); zero physics, C99 kernel, Lean, or scoring logic changed (`C99_SHA256` identical). |
