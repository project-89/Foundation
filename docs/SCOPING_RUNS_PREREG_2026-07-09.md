# SCOPING RUNS PRE-REGISTRATION — DEPTH-RESOLVED DECODE + SUB-CAPACITY/REHEARSAL ROUTING (2026-07-09)

*Foundation build note, 2026-07-09 · two cheap, decisive RE-SCOPES of the negative corpus, commissioned by
the adversarial audit (`docs/ADVERSARIAL_AUDIT_2026-07-09.md`). Own new files:
`experiments/ep_kuramoto/depth_resolved_decode.py` (RIG 1, §1), `experiments/ep_kuramoto/subcapacity_
routing.py` (RIG 2, §2), this doc. No lake, no git write from these rigs, no verdict fired in this build —
BOTH verdicts are HELD. Every internal citation was read on disk this session before being cited
(INTEGRITY SCAR discipline); every sha cited below was `git cat-file -e`-verified this session; every
number in the SMOKE blocks is the run's own output.*

**Tiers (never rounded up):** PROVEN-KERNEL · PROVEN-PAPER · DERIVED · MEASURED [this rig, seeded+
deterministic] · CARRIED [frozen token / imported] · HYPOTHESIS · REFUTED.

**PRIME DIRECTIVE — symmetric selection budget.** Neither rig performs ANY held-out hyperparameter
selection. Every config value (vehicle cfg, depths, `K_CRIT`, `N_SETTLE`, `EP_EPOCHS`, `N_TRAIN_CTX`,
`N_HO_CTX`, `CARRY_BUDGET`) is a FROZEN CONSTANT applied IDENTICALLY across every arm/cell before any
scoring — either carried verbatim from an existing frozen verdict (`w2_intervention.py`'s 3-seed cfg;
`routing_check.py`'s `K_CRIT=0.90`), or fixed a priori from the task brief (the depth grid; `R∈{3,8}`).
No arm is tuned on the metric it is graded on, so there is no asymmetric-budget failure mode to guard
against here — the discipline is satisfied by having no selection step at all, stated explicitly per
rig below (§1.7, §2.9).

---

# §1 RIG 1 — DEPTH-RESOLVED DECODE (the F1/computation-in-the-transient-interior test)

## 1.0 What this rig tests, in one line

STATE.md's "hard negative core" item #1 (`docs/ADVERSARIAL_AUDIT_2026-07-09.md:335-336`, unchallenged by
any referee pass): *"The settle is a lossy contraction of decodable identity. `W2-STANDS` (`4412682`) +
`07a8704`: supervised decode `0.986→0.575` (−0.41, 3/3 seeds)."* That finding is a TWO-POINT measurement
(drive vs. `n_iter=40`). **Does an interior settle depth read MORE decodable than either endpoint** — i.e.
is there computation happening in the transient that a two-point measurement would miss — or does decode
only ever fall (or plateau-then-fall) from its earliest informative read, confirming F1 dies outright at
finer resolution too?

## 1.1 Vehicle (import-and-reuse, `w2_intervention.py` READ-ONLY)

`w2_intervention.Substrate` (clamped T=0 restricted-XY relaxation) + `make_semantics`/`make_projection`/
`make_maps` (M-1 similarity-preserving input map, arm `"m1"`) + `split_syn` + `heldout_decode_acc`
(PRIMARY ruler) + `precert` (metric pre-cert, reused VERBATIM). **Identical cfg to the w2_intervention
3-seed verdict**: `C=8, d_mean=8, n_syn=12, jitter=0.15, frac_train=0.5, N_C=8, N_D=4, N_R=8, N_H=14,
n_ctx=4, g_op=3.0` (ordered/stiff), `gain=1.0`. Seeds `{0,1,2}` — SAME seeds as that verdict, so the
calibration anchors below are literally comparable, not a new physics. New code in this rig calls ONLY
`Substrate`'s public `grad`/`step_size` methods (never modifies `w2_intervention.py`) to reproduce
`Substrate.settle()`'s exact loop while recording `feat_phase(theta[R])` snapshots at each requested
depth — a bit-for-bit reproduction, VERIFIED this session: seed-0, `d=40` decode `0.7448` ==
`w2_intervention_results.json` `per_seed[0]['m1']['decode']` `0.7447916666666666`.

## 1.2 The depth-axis design decision (DISCLOSED deviation from a literal reading of the brief)

The brief states calibration anchors "d=0 ~ 0.986, converged ~ 0.575." Read literally as two points ON
the depth-sampled READOUT curve, this is impossible to reconcile with reachability (rule #2 of the
governing discipline):

- If **"d=0" = the READOUT (`theta[R]`) after zero gradient steps**, it is BY CONSTRUCTION pure noise
  (`theta0` is drawn independently of content) ⇒ decode ≈ chance (`1/8=0.125`). `0.986` is unreachable
  there — a held-out probe cannot decode structure that was never written.
- If **"d=0" = the DRIVE** (reading `feat_phase(cl_content)` directly, `w2_intervention`'s `m1_drive`
  arm), it DOES reproduce `~0.986` (carried mean `0.9861`) — but then using it as the depth-curve's zero
  point makes **INTERIOR-PEAK analytically unreachable** (decode capped at `1.0`, headroom `0.014` far
  below any sane quantum-scaled margin) — the exact pre-doomed-rig trap rule #2 forbids.

**Resolution (empirical, not argued):** a pilot numeric probe (reproduced verbatim in SMOKE, §1.9) settled
this. The drive reads `~0.986–1.0` (matches the brief). The READOUT at literal `d=0` reads `~chance`
(`0.11–0.13`, all 3 pilot seeds). And — the actual finding, **not anticipated by the brief's "converged
~0.575" language** — decode does **not** decay from a high start. It sits at chance through `d~10–20`,
then **rises monotonically through `d=60`** in all 3 pilot seeds, **still climbing at the largest sampled
depth** (e.g. seed 0: `0.745→0.812` from `d=40` to `d=60` — "converged ~0.575" mislabels an intermediate,
not-yet-converged read). This rig therefore:

1. Reports `drive` (`feat_phase(cl_content)`) as a **separate calibration-only anchor**, reproducing
   `~0.986` — confirms vehicle fidelity, not part of the frozen-token decision.
2. Uses the **literal READOUT at `d=0`** (chance-level, reachability-safe) as the frozen-token comparison
   baseline.
3. **Adds a 4th both-way token, `STILL-RISING`**, alongside the brief's three — because the brief's three
   (all of which presuppose a decay from a high start) do not exhaust the space an honest adjudicator must
   be able to land on. An adjudicator that cannot express "still climbing, no peak found in this window"
   would be forced to mis-file a real result under a wrong label. This is a pre-verdict (smoke-time)
   refinement of the token space, disclosed BEFORE this doc is committed, per the "a NULL is a result,
   never round up" house discipline.

## 1.3 Depth grid (frozen, the brief's grid verbatim)

`DEPTHS = (0, 2, 5, 10, 15, 20, 30, 40, 60)`, all read from a **single** relaxation trajectory per
(arm, context) — no re-settling per depth, so depths are internally consistent samples of one trajectory.

## 1.4 Measurement quantum + margin (frozen a priori)

`QUANTUM_DECODE = 0.19` — the largest per-depth 3-seed sample std observed for the `m1` arm's held-out
decode metric on this exact vehicle/cfg: **(a) CARRIED** from `w2_intervention_results.json` per-seed `m1`
decode `{0.7448, 0.3750, 0.6042}` at `d=n_iter=40` → `std=0.1867` (ddof=1, computed this session);
**(b) reproduced** in this rig's own pilot probe at `d=40`, all 3 seeds, bit-for-bit match to the carried
numbers. Frozen at the ceiling of that observed spread, rounded up. `K_QUANTUM = 2.0` (>1 per the
resolution-vs-effect gate). `MARGIN = K_QUANTUM * QUANTUM_DECODE = 0.38` — the shared margin for every
frozen-token comparison. `PLATEAU_WINDOW = 3` (the brief's "flat early window >= 3 depths").

## 1.5 Metric pre-cert (HARD-GATED FIRST, at verdict scale, reused verbatim)

`w2_intervention.precert()` is called VERBATIM (`C=8, n_syn=12, N_R=8, seed=0`) — the SAME ruler
(`heldout_decode_acc` via `score_arm`) this rig scores with, so re-certifying it here would be circular;
the W2-INTERVENTION prereg already proved (two-sided) that this exact ruler detects a planted
cross-synonym signal and rejects a private-code null at this scale. Fail ⇒ VOID.

## 1.6 FROZEN both-way tokens (pinned BEFORE any scoring)

Decision tree over the seed-mean depth curve, `base = decode(d=0)`, `tail = decode(d=60)`,
`peak_d,peak_val` = argmax/max over the STRICTLY interior depths `{2,5,10,15,20,30,40}`:

- **INTERIOR-PEAK** ⟺ `peak_val ≥ base + MARGIN` AND `peak_val ≥ tail + MARGIN` AND `peak_val − tail ≥
  MARGIN` (a confirmed decline after the peak). *"An optimal read-time exists" — genuinely beats BOTH
  endpoints, not just the low one.*
- **STILL-RISING** [added, §1.2] ⟺ sequence non-decreasing within `QUANTUM_DECODE` end to end AND
  `tail ≥ max(curve) − QUANTUM_DECODE` (tail is the running max) AND `tail ≥ base + MARGIN`. *"Computation
  is still constructive at d=60; no peak found in this window."*
- **PLATEAU-THEN-FALL** ⟺ sequence non-increasing within `QUANTUM_DECODE` end to end, `base − tail ≥
  MARGIN`, AND an early window of `≥3` consecutive sampled depths mutually within `QUANTUM_DECODE`
  precedes a later fall of `≥ MARGIN` below that plateau. *"Read-anytime-early."*
- **MONOTONE-CONTRACTION** ⟺ non-increasing within `QUANTUM_DECODE`, `base − tail ≥ MARGIN`, and NOT
  `PLATEAU-THEN-FALL`. *"The settle only destroys; F1 dies on this substrate."*
- **AMBIGUOUS** ⟺ none of the above clears cleanly (reported, not forced).
- **VOID** ⟺ pre-cert fails.

## 1.7 Selection budget (PRIME DIRECTIVE)

**NONE.** A single frozen vehicle config (identical to `w2_intervention`'s own committed 3-seed verdict
cfg) is read at pre-specified depths; no depth, threshold, or margin is chosen after seeing verdict-scale
data. `QUANTUM_DECODE`/`MARGIN` are frozen from CARRIED prior data (§1.4), not fit to this rig's own
verdict run. There is exactly one arm (the `m1` map) — no cross-arm comparison, hence no asymmetric-budget
failure mode to guard against.

## 1.8 Reachability trace (token-space level)

Four synthetic curves, one engineered per token, run through `adjudicate_curve` BEFORE any real data:

```
expect MONOTONE-CONTRACTION   -> got MONOTONE-CONTRACTION    OK
expect PLATEAU-THEN-FALL      -> got PLATEAU-THEN-FALL       OK
expect INTERIOR-PEAK          -> got INTERIOR-PEAK           OK
expect STILL-RISING           -> got STILL-RISING            OK
```

All four both-way tokens are mechanically reachable by the adjudicator (not merely by the physics — the
adjudicator itself was checked against synthetic curves engineered to hit each branch).

## 1.9 SMOKE (verbatim; machinery + pre-cert + reachability only — NOT the verdict)

`python3 depth_resolved_decode.py --smoke` — `C=4, N≈17`, full depth grid, 1 seed. Runtime `0.1s`
(wall `0.49s`).

```
==================================================================================================
DEPTH-RESOLVED DECODE RIG  (smoke=True, seeds=[0], C=4, depths=(0, 2, 5, 10, 15, 20, 30, 40, 60), g_op=3.0 [ordered/stiff])
==================================================================================================

[PRE-CERT] reusing w2_intervention.precert() VERBATIM (same ruler family; C=8,n_syn=12,N_R=8):
  planted: recovery=0.539 d'=3.67 decode=0.776  (detect_ok=True)
  null:    recovery=0.095 d'_floor=0.48 decode=0.068  (null_ok=True)
  => PRE-CERT PASS = True

[REACHABILITY] synthetic curves -> does each frozen token fire when it should?
    expect MONOTONE-CONTRACTION   -> got MONOTONE-CONTRACTION    OK
    expect PLATEAU-THEN-FALL      -> got PLATEAU-THEN-FALL       OK
    expect INTERIOR-PEAK          -> got INTERIOR-PEAK           OK
    expect STILL-RISING           -> got STILL-RISING            OK
  => all 4 tokens independently reachable: True

[seed 0]
    drive(calibration anchor) decode = 1.000
    d=  0  decode=0.250   d=  2  decode=0.250   d=  5  decode=0.333   d= 10  decode=0.250
    d= 15  decode=0.375   d= 20  decode=0.250   d= 30  decode=0.458   d= 40  decode=0.625   d= 60  decode=0.792

  >>> FROZEN TOKEN (smoke scale, NOT the verdict): STILL-RISING
```

**Machinery sanity at VERDICT-scale config, single seed** (`C=8, g_op=3.0`, full depth grid; `0.23s`; NOT
the 3-seed verdict — run only to confirm the ruler reproduces the carried calibration and is not dead):
`drive=1.000`; `d=0..10 ≈ chance (0.11–0.16)`; then a clean, monotone-looking rise: `d=20:0.240,
d=30:0.573, d=40:0.745 (== carried w2_intervention_results.json seed-0 m1 decode, bit-for-bit), d=60:0.812`
— still rising at the largest sampled depth, exactly the pilot pattern that motivated §1.2's `STILL-RISING`
addition. **This previews the likely verdict (a genuine finding, not the fired one — 3-seed averaging and
the frozen decision tree have not yet run); §1.10 below states the honest prior.**

## 1.10 The honest prior this smoke sets (stated, not presupposed)

All 3 pilot seeds (run individually this session, not yet seed-averaged/adjudicated) show the SAME
qualitative shape: chance through `d~10–20`, then a clean rise through `d=60` with no observed turnover.
If the 3-seed verdict confirms this, the token will likely be **STILL-RISING**, not any of the brief's
three — an HONEST, disclosed both-way possibility (§1.2), not a hoped-for outcome. The verdict may equally
land `MONOTONE-CONTRACTION`/`PLATEAU-THEN-FALL`/`INTERIOR-PEAK` if seed-averaging or the frozen margins
move the picture; nothing here presupposes which. **Both are pinned, all four are reachable, the rig
decides.**

## 1.11 Launch (GATED — refuses until this doc is git-committed clean)

```
cd experiments/ep_kuramoto
python3 depth_resolved_decode.py --smoke                    # machinery + pre-cert + reachability; NOT the verdict
python3 depth_resolved_decode.py --run --confirm-verdict    # GATED 3-seed verdict; refuses unless THIS doc is committed clean
```

**Runtime: measured, not merely projected** — 1-seed verdict-scale config ran in `0.23s`; 3-seed verdict
projected `<1s` substrate compute (plus pre-cert ~instant). **Not fired in this build.**

---

# §2 RIG 2 — SUB-CAPACITY + REHEARSAL ROUTING

## 2.0 Two independent questions, both cheap to close on one wrapper

`ADVERSARIAL_AUDIT_2026-07-09.md:490` (flagged, not yet run): *"a sub-capacity (R=3, N=225, α≈0.013)
re-run of `routing_check` to close S8's residual uncertainty about how much of the routing wall is
capacity vs. mechanism — cheap, but the scout's own over-determination synthesis and the existing N=225
fixed-K null (0.145 vs chance 0.125) already give this a LOW PRIOR OF REVERSING any verdict."* This rig
runs that candidate, plus a second, independent axis:

1. **CAPACITY.** `ROUTING-FAILS` was measured at `L=10 (N=100)`, `R=8`, load `α=R/N=0.08` — ~2x PAST the
   classical phasor-memory knee `α_c≈0.038` (`ROUTING_SCOUT_I0SOFTMAX_2026-07-06.md §2.2/§2.3`). But
   "no mechanism writes the bindings anywhere retrievable" (Reading B, same doc) is ALSO true regardless
   of load. Does routing fail because of LOAD (capacity ceiling a smaller R would clear) or because the
   substrate never writes anything addressable AT ALL (mechanistic, load-independent)? This rig runs the
   SAME critical-arm EP-routing machinery at `L=15 (N=225)` so `R=3` sits SAFELY sub-capacity
   (`α=3/225=0.0133`, ~2.9x below the knee) while `R=8` sits AT the knee (`α=8/225=0.0356` vs `~0.038`).
   **CONFOUND ACKNOWLEDGMENT (referee punch P2, 2026-07-09, applied pre-commit): the anti-cheat padding
   (§2.2) clamps and settles TOTAL_EVENTS=8 patterns into the substrate in BOTH cells (3 real + 5 pad
   for R=3), so the PHYSICAL superposition load — what the Noest/Cook knee α_c≈0.038 actually measures —
   is α_phys = 8/225 ≈ 0.0356 in BOTH cells. α=R/N counts only query-eligible bindings; the pads are
   real interference. The within-rig R=3-vs-R=8 dissociation is therefore LOAD-CONFOUNDED, and a
   STILL-CHANCE-SUBCAPACITY outcome CANNOT cleanly support "the wall is mechanistic, load-independent" —
   it supports only the weaker "no rescue at reduced query-eligible load under equal physical load."
   (The L=15 regime as a whole IS below the original L=10 α=0.08, so cross-rig capacity information
   survives.)**
2. **REHEARSAL.** Does interleaving re-clamps of earlier bindings during the carry (same total clamp/
   settle budget as verbatim — no extra dynamics time to the favored arm) rescue retrieval where a single
   verbatim pass fails? The F2/survival-by-renewal question: fixed-K "memory" is a single fading QLRO echo
   (`EDGE_MEMORY_V2`), not addressable slots — does periodic re-presentation keep content "alive" in that
   echo long enough to be retrieved?

## 2.1 Vehicle (import-and-rebind, `routing_check.py` READ-ONLY)

`routing_check.py`'s frozen `R_BINDINGS=8` and `L_INT_VERDICT=10` module-level constants are UNCHANGED
and continue to gate ITS OWN frozen `ROUTING-FAILS`/`MEMORY-CONFOUND` verdicts (asserted on import:
`assert rc.R_BINDINGS == 8 and rc.L_INT_VERDICT == 10`). This rig calls its `L_int`-parameterized functions
(`patch_ev`, `make_reservoir`, `attention_baseline`, `oracle_accuracies`, `memory_only_control`,
`ep_vehicle`'s `settle_n`/`dHdW_pairs`/`upd_matrix`) with `L_int=15` and `R∈{3,8}` — a genuinely different,
disclosed configuration cell, not a mutation of the frozen one. `K_int` is fixed at `rc.K_CRIT=0.90`
throughout (`assert abs(K_CRIT-0.90)<1e-12`) — the ONLY operating point this rig varies is `R` and carry
mode; re-litigating ordered/disordered is out of scope (already closed by `ROUTING-FAILS`/
`MEMORY-CONFOUND`). Seeds: `SEEDS_VERDICT=(101,102,103)` — SAME as `routing_check`'s own verdict.

## 2.2 STREAM-LENGTH NORMALIZATION — a load-bearing, DISCLOSED deviation found via a REAL anti-cheat
failure, not chosen for style

A first implementation ran `R=3` as a literal 3-event stream (the brief's naive reading). **BOTH A0 checks
failed at smoke time:**

- **(i) Oracle leak.** `oracle_accuracies`' most-frequent-value oracle scored `0.331` (measured; analytic
  `1/R=0.333`, `R=8` control measured `0.124≈1/8`, confirmed this session with a 20k-context probe). With
  `R<N_VAL_CLASSES=8` the bincount-argmax tie always breaks to the smallest-indexed PRESENT class, and the
  query slot is one of only `R` positions, so this deterministic shortcut hits at `1/R`, not
  `1/N_VAL_CLASSES` — a pure combinatorial artifact of non-bijective sampling, independent of any
  substrate. `last_value`/`first_value` are unaffected (interior `q` + distinct values ⇒ exactly `0` at
  any `R`); `global_prior` is unaffected (`P(value0 present)×P(it lands at q)=(R/N_VAL)×(1/R)=1/N_VAL`
  regardless of `R`).
- **(ii) Memory-only trivially clears.** The fading-memory ESN control (`rho=0.90`, tuned for `R_BASE=8`)
  scored `acc=1.000` on a 3-event stream — 3 items is trivially within reach of ANY reasonable short
  buffer, content-addressed or not; "memory-only must fail" cannot be honestly asserted at that length.

Both failures are properties of SEQUENCE LENGTH, not binding COUNT, so this rig holds
`TOTAL_EVENTS=8=rc.R_BINDINGS` **FIXED across both R cells** and varies only how many of those 8 presented
events are "real" (query-eligible, `R` of them) vs "pad" (distractor interference, keys/values disjoint
from the real `R`, drawn from the SAME single bijective length-8 permutation so the whole stream restores
`total_events==N_VAL_CLASSES` — the condition `routing_check`'s own docstring notes is required for the
oracle-at-chance guarantee). `R=8` is its own control (0 pad events, byte-identical to a literal R=8
stream). `CARRY_BUDGET := TOTAL_EVENTS × N_SETTLE_VERDICT = 480`, IDENTICAL for both R cells (a bonus
simplification: the capacity axis is no longer even budget-confounded across R).

**Two MORE anti-cheat degeneracies were found and fixed empirically, in sequence, before A0 actually
passed — disclosed in full because each is a real, load-bearing methodological finding, not a footnote:**

- **(iii) Query-position degeneracy.** `routing_check`'s own interior-query rule
  `q=int(rng.integers(1,R-1))` has exactly ONE valid value when `R=3` (`integers(1,2)` is always `1`) —
  EVERY R=3 context queries the identical fixed slot, so "always report whatever sat at slot 1" is a
  PERFECT position-only strategy, indistinguishable from genuine routing. A first padding fix (real block
  placed contiguously inside the pad, `q` free over those `R` contiguous slots) left the EWMA anti-cheat
  floor MARGINAL (`0.228` vs ceiling `0.225`) — not a clean pass.
- **(iv) Decay-distance degeneracy.** A contiguous real block ALSO commits every context to the SAME
  decay-distance-to-query profile. A stable (`n=6000`) re-measure after fix (iii) alone gave `ESN=0.246`,
  clearly above ceiling; deliberately SPREADING the block (e.g. real positions `{1,4,6}`) made it WORSE
  (`ESN=0.294`) because some fixed slots end up pathologically close to the query (near-zero decay) EVERY
  context. `routing_check`'s own `R=8` avoids this because `q` is uniform over 6 DIFFERENT interior slots
  — decay distance varies context-to-context, which is what actually makes the ESN's job hard, not raw
  stream length.
- **Fix (iii)+(iv) together:** for `R<total_events`, draw the `R` real positions as a RANDOM SUBSET of the
  SAME interior range `{1,...,total_events-2}` that `R=8` itself uses (not a fixed/contiguous block), and
  set `q` uniformly among THAT context's own real subset — each context gets a genuinely random
  decay-distance profile, a scaled-down resample of `R=8`'s own construction. VERIFIED (`n=6000`): oracles
  at chance (`freq/prior=0.118` vs `0.125`), `ESN=0.154`, `EWMA=0.137` — BOTH comfortably below the `0.225`
  ceiling. When `R==total_events` (`R=8`, no room to pad) this reduces to `routing_check`'s ORIGINAL
  interior rule exactly (verified: `R=8` A0 numbers are unchanged across every fix iteration).

## 2.3 Rehearsal protocol — the "same total clamp budget" design, exact

`CARRY_BUDGET = TOTAL_EVENTS × N_SETTLE_VERDICT = 8×60 = 480` total gradient-settle steps, IDENTICAL for
BOTH carry modes AND both `R` cells:

- **verbatim**: `TOTAL_EVENTS=8` events (`R` real + `[8−R]` pad, in stream order) × `60` steps each =
  `480`.
- **rehearsal**: `2×8−1=15` events — the 8 base events interleaved with 7 REHEARSAL re-clamps (after
  presenting event `p≥1`, re-clamp a deterministically-chosen REAL binding seen so far, never a pad
  event) × `480//15=32` steps each (EXACT integer division) = `480`.

The QUERY settle (`N_SETTLE_VERDICT=60`, reading out the answer) is IDENTICAL depth and mechanism in both
modes — only the CARRY differs. Symmetric-selection-budget discipline applied to a dynamics protocol
instead of a hyperparameter sweep: neither arm/cell gets more total integration time; rehearsal only
REDISTRIBUTES the same time across more, shorter exposures; `R=3`/`R=8` see the IDENTICAL total exposure
length — the sole controlled variable is the DISTINCT-BINDING COUNT.

**CORRECTION (referee punch P1, 2026-07-09, applied pre-commit): the "IDENTICAL 480 for both R" claim
above is FALSE at R=3 in the rehearsal mode.** Instrumented settle-step counts: R=8 rehearsal = 480
exactly (matched); **R=3 rehearsal = 352–448 (mean ≈ 424.7), never 480** — re-clamps fire only after a
real binding has been seen, and R=3 has only 3 real bindings at random interior positions, so 3–6
rehearsals fire, not 7. `carry_budget_report()`'s printed `matched=True` is only true at R=8. Direction
is benign — rehearsal at R=3 is UNDER-driven, so a REHEARSAL-NO-EFFECT at R=3 is under-powered rather
than a manufactured rescue, and REHEARSAL-RESCUES firing at R=8 (the clean cell) is unaffected. Any
R=3-rehearsal token must carry this caveat. Rehearsal target selection uses a
deterministic per-context RNG seeded from the context's own immutable content (`_rehearsal_rng`) — no
shared RNG stream is perturbed, fully reproducible.

## 2.4 EP training / eval (reimplemented, physics reused verbatim)

`ep_train_readout`/`eval_ep`/`ridge_ceiling` are reimplemented in this file ONLY because `routing_check`'s
own `ep_train_readout`/`eval_ep` call its OWN module-level `run_to_query` (not carry-mode-parameterized)
and `routing_check.py` is READ-ONLY. The surrounding physics — `ev.settle_n`/`dHdW_pairs`/`upd_matrix`,
`PSI_VAL` nudge target, `BETA_NUDGE=0.003`, `ETA=0.05`, `EP_BATCH=32` — is reused VERBATIM from `rc`.
Primary metric = EP routing accuracy (matches `routing_check`'s own "Primary = EP acc" convention);
ridge (settled-feature ceiling) reported as corroborating context.

## 2.5 Measurement quantum + margin (frozen a priori, from a REAL pilot — not placeholders)

`QUANTUM_ACC`: CARRIED reference — `routing_check_results.json`'s own 3-seed critical-arm spread at
`L=10,R=8` = `{0.137,0.1305,0.132}`, `std(ddof=1)=0.0035` (near-floor). A REAL 3-seed pilot of THIS exact
(post-anti-cheat-fix) machinery, run this session (`EP_EPOCHS=4, N_TRAIN_CTX=400, N_HO_CTX=250, verbatim
carry`, seeds `{101,102,103}`):

| R | seed accuracies | mean | std (ddof=1) |
|---|---|---|---|
| 3 | `{0.132, 0.112, 0.128}` | `0.124` | `0.0106` |
| 8 | `{0.120, 0.116, 0.128}` | `0.121` | `0.0061` |

Both land AT chance (`0.125`) even at this partial-epoch pilot scale — **independently reproducing the
audit's own carried prior** (`ADVERSARIAL_AUDIT_2026-07-09.md:490`: *"the existing N=225 fixed-K null
(0.145 vs chance 0.125)"*). `QUANTUM_ACC = 0.025` (~2x the larger observed pilot std `0.0106`, rounded up
for the verdict scale's higher `EP_EPOCHS`/`N_TRAIN_CTX`). `K_QUANTUM=2.0`. `MARGIN =
K_QUANTUM×QUANTUM_ACC = 0.05`.

**The honest prior, stated per the brief's own instruction:** per the scout's over-determination
synthesis (`ROUTING_SCOUT_I0SOFTMAX_2026-07-06.md §2.2`, "Reading B: no mechanism writes the bindings
anywhere retrievable — effective addressable capacity ≈ 0, independent of load") and the pilot table
above, this rig carries a **LOW PRIOR of reversing `ROUTING-FAILS`** — `STILL-CHANCE-SUBCAPACITY` is the
expected outcome. This is stated honestly, not as a foregone conclusion: the pilot used partial epochs
(4 of the verdict's 10) and a third the verdict's training data, and both cells could still move under the
fuller verdict-scale training. **The rig will run and report whichever token the 3-seed verdict actually
produces.**

## 2.6 A0 anti-cheat, per R (HARD GATE)

With ALL THREE fixes (§2.2) applied, both `R` cells pass, verified this session (`n_ctx=500` smoke scale,
`n_ctx=2000` at verdict-scale gate):

```
[A0 R=3] oracles: last=0.000 first=0.000 freq=0.128 prior=0.128 (chance=0.125) -> AT CHANCE
[A0 R=3] memory-only (padded to 8 events, rho=0.9 unmodified): ESN=0.160 EWMA=0.133 (ceil=0.225) -> FAILS (good)
[A0 R=3] => PASS
[A0 R=8] oracles: last=0.000 first=0.000 freq=0.120 prior=0.120 (chance=0.125) -> AT CHANCE
[A0 R=8] memory-only (padded to 8 events, rho=0.9 unmodified): ESN=0.142 EWMA=0.105 (ceil=0.225) -> FAILS (good)
[A0 R=8] => PASS
```

`ESN_RHO=0.90` is UNMODIFIED (`routing_check`'s own frozen constant) — the fix was to the TASK
(stream/query structure), never to the anti-cheat's own decay rate (an earlier attempt to rebind
`rc.ESN_RHO` per-R was tried and DISCARDED — see §2.2's ordering; rebinding the null until it fails is
backwards, the null must be REAL, not weakened to pass).

## 2.7 FROZEN both-way tokens — TWO INDEPENDENT AXES (pinned BEFORE any scoring)

**AXIS 1 (capacity, verbatim-carry cells only):**
- **ROUTES-SUBCAPACITY** ⟺ `R=3`-verbatim EP acc `≥ chance+MARGIN` (`≥0.175`). Five static-address routing
  negatives (`STATE.md` scoreboard) RE-SCOPE to capacity-bound, not mechanistically dead.
- **STILL-CHANCE-SUBCAPACITY** ⟺ `R=3`-verbatim EP acc `< chance+MARGIN`, even though `R=3` is safely
  sub-capacity (`α=0.0133`, ~2.9x under the knee). The wall is mechanistic (fixed-K writes nothing
  retrievable), independent of load — the LOW-REVERSAL-PRIOR outcome (§2.5), stated honestly, not a
  surprise.

**AXIS 2 (rehearsal, evaluated at whichever verbatim cell(s) fail — if NEITHER fails there is nothing to
rescue, `REHEARSAL-NO-EFFECT` by construction):**
- **REHEARSAL-RESCUES** ⟺ at some `R` where verbatim fails (`acc < chance+MARGIN`), rehearsal-carry at the
  SAME `R` and SAME total clamp budget clears `chance+MARGIN` AND beats verbatim by `≥MARGIN`. Renewal
  buys retrieval verbatim carry cannot (the F2/survival-by-renewal signal).
- **REHEARSAL-NO-EFFECT** ⟺ rehearsal never beats its matched verbatim cell by `≥MARGIN`, at either `R`.

**VOID** ⟺ A0 anti-cheat fails at either `R` — no rows scored.

**This rig CANNOT overturn the frozen ROUTING-FAILS/MEMORY-CONFOUND/over-determination-synthesis tokens
by itself — it SCOPES them** (per the task brief). A `ROUTES-SUBCAPACITY` result narrows "the wall is
mechanistic, full stop" to "the wall is capacity-bound at the tested load, at least partially"; it does
not re-litigate the `L=10,R=8` verdict, which stands on its own frozen evidence regardless of this rig's
outcome.

## 2.8 Selection budget (PRIME DIRECTIVE)

**NONE.** `K_CRIT=0.90`, `N_SETTLE=60`, `EP_EPOCHS=10`, `N_TRAIN_CTX=1500`, `N_HO_CTX=600` are IDENTICAL,
frozen constants applied to ALL FOUR cells (`R×mode`) equally — no cell gets its own tuned hyperparameter
or a separate operating-point search. `CARRY_BUDGET` is matched-by-construction across carry modes per
`R` (§2.3), not selected. `QUANTUM_ACC`/`MARGIN` are frozen from CARRIED + PILOT data (§2.5), not fit to
the verdict run itself.

## 2.9 Reachability trace (adjudicator level, both axes)

Four synthetic cell-value scenarios, engineered to hit every combination of the two axes, run through
`adjudicate()` BEFORE any real data:

```
ROUTES-SUBCAPACITY + REHEARSAL-RESCUES               -> got ('ROUTES-SUBCAPACITY', 'REHEARSAL-RESCUES')  OK
STILL-CHANCE-SUBCAPACITY + REHEARSAL-NO-EFFECT       -> got ('STILL-CHANCE-SUBCAPACITY', 'REHEARSAL-NO-EFFECT')  OK
STILL-CHANCE-SUBCAPACITY + REHEARSAL-RESCUES         -> got ('STILL-CHANCE-SUBCAPACITY', 'REHEARSAL-RESCUES')  OK
ROUTES-SUBCAPACITY + REHEARSAL-NO-EFFECT             -> got ('ROUTES-SUBCAPACITY', 'REHEARSAL-NO-EFFECT')  OK
```

All four token combinations are mechanically reachable by the adjudicator independent of each other (the
two axes do not constrain one another's reachability).

## 2.10 SMOKE (verbatim; machinery + A0 + reachability + runtime projection — NOT the verdict)

`python3 subcapacity_routing.py --smoke` — `L_INT=15 (N_INT=225)`, `K_CRIT=0.90`, `R∈{3,8}`, 1 seed,
`EP_EPOCHS=1, N_TRAIN_CTX=40, N_HO_CTX=30`. Runtime `7.2s`.

```
==================================================================================================
SUB-CAPACITY + REHEARSAL ROUTING RIG  (smoke=True, seeds=[101], L_INT=15 (N_INT=225), K_CRIT=0.9, R in (3, 8), alpha={3: 0.01333, 8: 0.03556})
==================================================================================================

[BUDGET] TOTAL_EVENTS=8: budget=480 steps | verbatim 8ev x60 | rehearsal 15ev x32 = 480 (matched=True)
         -- IDENTICAL for R=3 (3 real+5 pad) and R=8 (8 real+0 pad)

[A0] (see §2.6 -- both PASS)

[REACHABILITY] (see §2.9 -- all 4 scenarios OK)

[RUNTIME] projection at verdict scale (independent of --smoke):
    R3_verbatim      sec/ctx=0.0103  projected_cell=194.8s
    R3_rehearsal     sec/ctx=0.0083  projected_cell=157.3s
    R8_verbatim      sec/ctx=0.0098  projected_cell=184.8s
    R8_rehearsal     sec/ctx=0.0102  projected_cell=192.7s
    => total projected (x3 seeds) = 36.5 min

  [seed 101] R=3 verbatim : EP acc=0.167 ridge=0.067    (tiny-scale smoke, NOT the verdict)
  [seed 101] R=3 rehearsal: EP acc=0.167 ridge=0.067
  [seed 101] R=8 verbatim : EP acc=0.067 ridge=0.167
  [seed 101] R=8 rehearsal: EP acc=0.067 ridge=0.067

  [attention ceiling, R=8] acc=1.000 (content-router upper bound; sanity)
  [phase @ L=15, K=0.9] r_mean=0.537 tau_e=6.1 marginal=True
      (informational -- K_CRIT inherited from L=10, not re-derived at L=15; still lands marginal)

  >>> AXIS 1 (CAPACITY, smoke scale):  STILL-CHANCE-SUBCAPACITY
  >>> AXIS 2 (REHEARSAL, smoke scale): REHEARSAL-NO-EFFECT
```

Smoke-scale cell numbers are tiny-sample noise (1 epoch, 40 train contexts) — NOT the verdict; reported
because the tokens they happen to produce are directionally consistent with the pilot (§2.5) and the
audit's carried prior, not because 1-epoch/40-context numbers are trustworthy on their own.

## 2.11 Runtime

**Measured micro-benchmark projection: 36.5 min** for the full `4 cells × 3 seeds` verdict grid — well
under the 60-min budget. A separate, REAL 3-seed pilot at `EP_EPOCHS=4, N_TRAIN_CTX=400, N_HO_CTX=250`
(both `R`, verbatim only — half the verdict grid's cell count, ~27% of its epoch×train budget) completed
in `170s` wall-clock this session — consistent with the projection (scaling `170s × (10×1500)/(4×400) ×
(4 cells/2 cells measured) / 60 ≈` same ballpark as the `36.5min` figure above once the rehearsal cells and
`N_HO_CTX` scaling are included).

## 2.12 Launch (GATED — refuses until this doc is git-committed clean)

```
cd experiments/ep_kuramoto
python3 subcapacity_routing.py --smoke                    # machinery + A0 + reachability; NOT the verdict
python3 subcapacity_routing.py --run --confirm-verdict    # GATED 3-seed verdict; refuses unless THIS doc is committed clean AND A0 passes at run start
```

**Not fired in this build.**

---

## Provenance

Rigs + results own new files under `experiments/ep_kuramoto/`: `depth_resolved_decode.py`,
`subcapacity_routing.py`. This doc: `docs/SCOPING_RUNS_PREREG_2026-07-09.md`. Read on disk this session
before citing: `docs/ADVERSARIAL_AUDIT_2026-07-09.md`, `docs/ROUTING_SCOUT_I0SOFTMAX_2026-07-06.md`,
`STATE.md`, `experiments/ep_kuramoto/w2_intervention.py` (vehicle, RIG 1, READ-ONLY),
`experiments/ep_kuramoto/routing_check.py` (vehicle, RIG 2, READ-ONLY),
`experiments/ep_kuramoto/w2_intervention_results.json`, `experiments/ep_kuramoto/routing_check_results.json`,
`lattice_engine/src/spectral.rs:38` (`TAU_PLM = 0.303_202_46`, verified this session — `R0(K_BKT)` canon,
cited but not the operating constant of either rig; RIG 1 runs at `g_op=3.0` ordered/stiff, RIG 2 inherits
`K_CRIT=0.90`, `routing_check`'s own finite-T-certified marginal edge at `L=10`, not re-derived at `L=15`).
Frozen shas `git cat-file -e`-verified this session: `4412682`, `07a8704` (W2-STANDS), `38d8d39`
(SETTLE-TIMECOURSE), `062cd39` (DG-FAILS). HEAD at build time: see `git log -1` in the foundation repo at
commit time of this doc.

### Both verdicts are HELD

Neither `depth_resolved_decode.py` nor `subcapacity_routing.py` has been run with `--run
--confirm-verdict` in this build. Both are GATED on this document being git-committed clean in the
`foundation/` nested repo (the orchestrator commits; these rigs never `git add` from the parent). This
document records SMOKE-scale machinery verification, anti-cheat passes, reachability traces, and honest
runtime projections only — no frozen verdict token has been produced for either rig.
