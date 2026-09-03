# PREREG v3 — Addendum A: process-history dependence of the reference protocol (registered before any verdict-scale run)

Discovered by the v1 rig identity check (`scratchpad/rig_scratch/identity/identity_check.json`, 2026-09-03), which ran the reference `kbulk_at_crossing.run_birth(8, 5.893, 42)` twice in one process:

| Call | Fiedler cache at start | k_bulk_mean | n_alive | n_bulk |
|---|---|---|---|---|
| rep 1 | cold (fresh process) | 1.5847 | 798 | 379 |
| rep 2 | warm (LOBPCG warm start carried from rep 1) | 1.5987 | 803 | 373 |

The difference, 0.014, exceeds the anchor's own scatter (sd 0.009) and comes from the module-global `_fiedler_cache` (`184b:328`), which is invalidated only on graph disconnection. The saved 24-run anchor (`out/kbulk_at_crossing_L8.json`) was produced sequentially in one process (`kbulk_at_crossing.py` main: seeds outer, r inner), so all but its first run were warm. The new driver reproduces the reference bit-exactly when both are first-in-process (|Δ| = 0.0).

Consequences, adopted into the frozen object:

1. **The anchor gate (§5) compares like with like.** Stage S1 runs its 16 runs sequentially in one process in the reference's loop order, recording `process_position`. That set is what must land within 1.597 ± 0.009.
2. **The cold object is measured alongside.** S1 additionally runs 8 fresh-process (cold) runs at r = 5.893, seeds 1–8. The warm − cold difference is reported. If |warm − cold| > 0.009 the summary carries the flag `CACHE-SENSITIVE`; this is a registered nuisance, not a stop token.
3. **Verdict runs are the cold object.** Every gate8/verdict/secondary run is first-in-its-own-process, so it is deterministic and independent of ordering. The readout states that this differs from the anchor's process-history-dependent object; Q1–Q3 are stated for the cold object.
4. **Every run JSON records `fiedler_cache_state_at_start` and `process_position`.**
5. **Registered expectation:** the cold L=8 mean is expected near 1.585 (κ ≈ 0.977), i.e. the anchor's 1.597 partly reflects warm-start bias. If so, the α-chain's "K_bulk ≈ 16/π² at L=8, −1.5%" was itself −2.2% on the deterministic object. This is reported regardless of the verdict.

This addendum is hashed into `FREEZE.json` together with `PREREG_KBULK_FSS_v3.md`.
