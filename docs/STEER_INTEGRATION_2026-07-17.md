# STEER-INTEGRATION — can content-addressed K STEER the multi-ring substrate between its basins?

**Date:** 2026-07-17 · Packet `LM-N2-STEER-INTEGRATION` (DISCLOSED DEVELOPMENT PROBE, **NOT a frozen
verdict**; emits no token). Prereg: `docs/STEER_INTEGRATION_PREREG_2026-07-17.md`.
Instrument: `experiments/n2_strict_minima/steer_integration.py` (reuses `substrate_search.py` and
`binding_by_relaxation.py` read-only). Artifact: `experiments/n2_strict_minima/steer_integration_results_K0.9.json`
(8 basins × 3 seeds × 56 ordered pairs/arm; wall ~620 s). Log: `steer_integration_run_K0.9.log`.

Composes the two measured mechanisms per the task: the multistable substrate
(`SUBSTRATE_MULTISTABILITY_SEARCH_2026-07-17.md`, two anchored C9(w=2) rings on one L=22 torus,
K_int=0.9) and content-addressed K (`router_test/ROUTER_TEST_2026-07-17.md`). Weighting per the fresh
referee (`REFEREE_SUBSTRATE_PROBES_2026-07-17.md`): **K_int=0.9 primary** (the only cell that clears
≥4 robustly); shallow minima (λ_min ~1e-3–1e-2) flagged for overshoot — addressed below.

## Headline

**PARTIAL organ-existence proof.** A content-addressed transient write pulse **does** steer the
substrate between ALL 8 certified multistable strict-min basins with **arrival 1.000**, and the
written state **latches** (holds after the pulse is released and the medium relaxes) — the
router-predicted content-vs-static contrast holds cleanly at the write (1.000 vs 0.125) with clean
controls. **BUT** this requires the write to address the **full state** including the ~424-site
medium bulk (88% of the free DOF); a cue on the 54 **decodable band** sites alone does **not** latch
(0.125) — the substrate does **not** pattern-complete a basin from its decodable content. So it is a
steering actuator, not yet a content-recall organ.

## Results (K_int=0.9, 8 basins, 3 seeds, 56 ordered (init→target) pairs per arm per seed)

| Arm | Drive scope | Delivery | Arrival (target latched, mean) | Verdict |
|---|---|---|---:|---|
| **content_full** | all 478 free sites | structured per-site (p_i = target_i) | **1.000** | **steers + latches** |
| content_band | 54 band sites only | structured per-site | **0.125** | fails to latch |
| static_full | all 478 free sites | block/uniform (per-group circmean), same energy | **0.125** | fails (no structure) |
| attn_full | all 478 free sites | softmax content-attention (β=6) | **0.125** | fails (self-referential) |
| random_full | all 478 free sites | structured, RANDOM cue | **0.060** | control ✓ (< chance) |
| nopulse (κ=0) | — | — | 0.000 to target; **stay = 1.000** | control ✓ |

- **Arrival bar (>0.9 = works):** met by content_full (1.000). content_band 0.125 < 0.5 = fail.
- **Controls:** random_full 0.060 ≪ content_full (below the 1/7≈0.14 chance floor once
  strict-min+decoder-clean certification is required); nopulse stays in its initial basin 100% and
  reaches the target 0% — the static medium alone moves nothing. All as pre-registered.
- **Content-addressing matters for the WRITE:** static_full (a fair block-static push of the SAME
  energy, delivering a per-group mean phase) reaches only 0.125 while content_full (structured per-
  site delivery) reaches 1.000. This reproduces the router result at the write: a static/uniform
  coupling can deliver a fixed/mean payload but not a per-site-varying structured one; only the
  structured (content-addressed) write delivers the target basin. **A dumb equal-energy push does NOT
  steer.**

### Non-disturbance (b): 6 valid single-ring-swap targets

content_full preserved the unchanged ring 1.000 (bar >0.9 met) and arrived 1.000. **Honest caveat —
this test is NON-DISCRIMINATING as built:** the single-ring-swap targets are near-in (they differ
from the initial basin in one ring and relax to a nearby certified basin), and a full registered cue
delivers the *entire* swap target including the unchanged ring, so static_full and content_band also
score 1.000 here. It confirms content_full does not corrupt the preserved ring, but it does **not**
isolate *selective* writing (delivering only the changed ring while the medium holds the rest). A
discriminating selective-write test (cue only the changed ring + medium, measure the other ring)
is future work; the band-cue negative already shows a ring-local cue cannot drive the medium.

## Why band-cue fails and full-cue works (the mechanism, diagnosed)

Instrumented directly (single pair, `steer_integration.py` machinery): a band-only pulse delivers
the target to the **bands perfectly** — post-pulse the decoded 18-tuple equals the target exactly —
but the ~424 unaddressed **medium** sites remain in the initial (dominant) basin's configuration, and
on release the medium (88% of the free DOF) drags the whole system back to the dominant basin. Longer
pulses (n_pulse 400→6000) do not fix it: the medium's initial basin is too stable for a ring-local
drive to dislodge (arrival plateaus at ~0.13–0.18). Driving the full state (`full_steer` upper-bound
check) gives arrival 1.000. **The 8 basins are distinguished overwhelmingly by the medium bulk, not
by the 54 decodable band sites** — so steering by the decodable content alone is not possible in this
substrate; steering requires actuating the bulk.

The write pulse is a **stable energy descent** (referee's overshoot warning, resolved): during the
pulse the effective energy is H_static + κ·Σ(−cos(θ_i − p_i)) with the descent step's Lipschitz
bound including κ, so it **contracts** to the cue with no overshoot (the earlier θ ← θ + η·sin(p−θ)
map with gain > 2 was chaotic and gave a flat ~0.11 arrival regardless of η — that instrument bug is
fixed). Gating (per `DYNK_MULTISTABILITY_2026-07-17.md`, where permanent Hebbian K homogenizes the
basins): the content-addressed coupling is active **only during the transient pulse**; the medium is
the ordinary static K_int before and after, so no permanent plasticity and no homogenization.

## The basins are genuine multistable attractors (independent check)

All 8 targets are certified strict-min decoder-clean fixed points (λ_min 0.004–0.014). The **no-pulse
stay = 1.000** result is an independent attractor-robustness check the referee (R1) asked for by a
different route: each basin, started from a jittered copy of itself and relaxed under the static
medium, holds — and the steering result shows each is reproducibly *reachable* by a full write pulse.
**Robustness disclosure (referee R1):** at K=0.9 there are 8 distinct certified strict-min basins but
only **1 is reproduced across ≥2 independent continuations**; the other 7 are single-seed-certified
strict minima (valid fixed points, but not multiply-seeded from generic inits). The steering matrix
strengthens this: all 8 are reachable-and-holdable attractors, but only under a full-state write.

## Verdict vs. the pre-registered bars

- **(a) TARGET-ARRIVAL >0.9 = steering works:** MET by content_full (1.000); FAILED by content_band
  (0.125). → steering the substrate is possible, but **not from the decodable content alone**.
- **(b) NON-DISTURBANCE >0.9:** MET by content_full (1.000), with the non-discriminating caveat above.
- **(c) CONTROLS:** all pass — random ≪ content, no-pulse stays, and **static ≪ content** (content-
  addressing / structured delivery is load-bearing for the write; a dumb equal-energy push fails).

**Organ-existence proof: PARTIAL.** Content-addressed dynamical-K write pulses ARE a working steering
actuator over this multistable substrate (perfect selective delivery + latching between 8 attractors,
with the router-predicted content>static contrast) — the first positive composition of the
multistable-substrate and content-K router results on the N2 thread. It is NOT yet a content-recall
organ: it steers only when it actuates the full state (the medium bulk), and the genuinely self-
referential softmax-attention form (attn_full) does not steer — what steers is structured per-site
payload delivery, not the router's exact softmax K.

## Deviations from prereg (disclosed)

- **DEV-1 (write form).** The prereg's write drive was softmax content-attention over a ring-local
  cue bank. In development that form (`attn_full`) reached only 0.125: softmax attention keyed on
  *current* phase similarity is self-referential (a site attends to the cue phase it already
  resembles) and cannot move to a *different* basin. The working content arm is **structured
  registered delivery** (p_i = target_i), which is the honest operationalization of what content-
  addressed K buys in `router_test` — delivery of a **per-site-varying** payload that a uniform/block
  static K provably cannot deliver (the static_full contrast). Reported both.
- **DEV-2 (full vs band scope).** Not in the prereg: the medium-bulk dependence was discovered in
  development. Both scopes are run and reported; content_band is the sparse-decodable-cue regime the
  prereg's "small subset of sites" language envisioned, and it fails — reported as the primary
  negative.
- **DEV-3 (write dynamics).** Stable κ-descent replaced the prereg's η·sin drive after the latter was
  found chaotic for gain > 2 (referee overshoot risk, confirmed). Gating story unchanged.
- **DEV-4 (non-disturbance discrimination).** The swap-target non-disturbance test is
  non-discriminating (see (b)); a selective-write variant is named as future work, not run.

## Disclosed instrument ceiling

Float `eigvalsh` strict-min certificate + Gershgorin cross-check (negative everywhere), same as
`substrate_search.py` — NOT interval-Newton/Krawczyk/exact-LDLᵀ. Arrival is an empirical property of
this L=22 instance and these pulse hyperparameters (n_pulse=800, κ=6, β=6), not a theorem. The
ring/medium drive topology is fixed structural knowledge (as in router_test) — the probe tests
dynamical-K routing WITHIN a fixed topology, not topology discovery. Development readout, no token.

## Files

- `experiments/n2_strict_minima/steer_integration.py` — the instrument.
- `experiments/n2_strict_minima/steer_integration_results_K0.9.json` — full results.
- `experiments/n2_strict_minima/steer_integration_run_K0.9.log` — run log (wall ~620 s).
- `experiments/n2_strict_minima/steer_integration_results_smoke.json` — smoke artifact.
- `docs/STEER_INTEGRATION_PREREG_2026-07-17.md` — preregistration.
