# ROUTING RE-SCORE UNDER THE RELAXATION LENS (RS track) — 2026-07-08

**Track:** RS (RE-SCORE). This RUNS: it re-analyzes the *frozen* result JSONs of the 9
routing-fail tokens + T1 (question-drive) + T2 (back-pressure) under a **relaxation** ruler
instead of the **transport / retrieval-accuracy** ruler they were originally scored with.

**This is a DIAGNOSTIC, not a new physics verdict.** No new dynamics were run; no shared
module was edited; no git commit. Every number below is read out of an existing
`experiments/ep_kuramoto/*_results.json` and recomputed only by re-aggregating stored
per-seed / per-distance / per-depth fields. Tiers are on the *reading*, not on the substrate.

**The question (verbatim from the RS charge):** *did we mis-measure a relaxational process
with a transport-shaped ruler?* i.e. for each token where the raw data permits, is there a
stored quantity that reads CONSTRAINT-SATISFACTION / PARTIAL-COMPLETION / MOVEMENT-TOWARD
the answer — a relaxational signal the retrieval token scored as a flat fail — **or** does the
token fail even under the relaxation ruler (the reframe won't save it)?

---

## 0. The two rulers, and what "relaxation-native" means here

**Transport ruler (original).** Routing accuracy = argmax over the 8 value-classes of a
readout of the settled state, matched against the queried key's bound value, compared to
chance (0.125), to a memory-only baseline (ESN ridge 0.139), and to the attention ceiling
(1.0). Binary, thresholded, "did the exact packet get delivered."

**Relaxation ruler (this re-score).** Did the settled/relaxing state MOVE TOWARD the answer,
or PARTIALLY satisfy the constraint, even if it did not deliver the exact packet? The stored
relaxation-native quantities I could re-score:

| quantity | where stored | what it reads |
|---|---|---|
| `accd[dist]` — accuracy vs query→answer **distance** | routing_check.py:399, keyed by `ctx["dist"]=(R-1)-q` (routing_check.py:190) | LOCAL vs distal (transport-required) satisfaction |
| `margin_mean` / `frac_margin_pos` | dg_key_encoder.py:404, settle grid | how far the correct value's score sits from the decision boundary (movement-toward) |
| `accd` vs **settle depth** [0,2,4,8,16,30,45,60] | settle_timecourse grid | movement-toward as a function of **relaxation TIME** |
| `energy_certificate.energy_monotone` | gauge per_seed | did the state actually **relax** (energy descend to a fixed point) |
| `locking.frac_locked`, `ftle` | resonance per_seed | did the state **contract / entrain** (relaxation happened) |
| `completion_lift = mp − r_para`, `mean_plv_star`, `distractor_plv` | question_drive T1 (q_d_d_a.py:438) | how much the **coupling relaxation** pulls the state toward the target beyond the drive alone |
| `auc_xctx_traj` vs `auc_xctx_endpoint` | backpressure T2 (backpressure_probe.py:317-319) | does the **shape of the relaxation trajectory** out-carry the settled **endpoint** |

**Key structural fact that makes the re-score possible.** `accd` is not a per-symbol
decomposition — it is keyed by the query→answer **sequence distance** `dist = (R-1)-q`,
i.e. the number of distractor bindings the bound content must survive to reach the readout
(routing_check.py:176,190; `_partial_decay` uses near=min-dist, far=max-dist,
routing_check.py:566). So `accd[1]` = the *adjacent / most-recent* binding (a LOCAL
constraint a coupled medium can satisfy without transport) and `accd[6]` = the *farthest*
binding (pure transport). This is exactly the transport-vs-relaxation axis, already in the
frozen data.

---

## 1. The unified finding: NEAR (local) vs FAR (transport), cross-seed, at criticality

Mean over 3 seeds (101/102/103), critical phase (K=0.9), chance = 0.125:

| token / family | overall acc | **near (d=1)** | **far (d=6)** | reading |
|---|---|---|---|---|
| flash `F1_raw` | 0.088 | **0.555** | 0.000 | strong LOCAL lift (4.4× chance), transport dead |
| settle_timecourse `RAW` @depth60 | 0.080 | **0.497** | 0.000 | strong LOCAL lift, **rises with settle time** |
| dg `LEARNED` (supervised UB) | 0.092 | **0.296** | 0.009 | LOCAL lift 2.4× chance, transport dead |
| dg `MANIFOLD` | 0.039 | 0.245 | 0.000 | LOCAL lift |
| settle_timecourse `FP` @depth60 | 0.016 | 0.101 | 0.000 | weak local (≈chance) |
| dg `DGPROXY` (unsupervised) | 0.025 | 0.150 | 0.000 | weakest local (≈chance) |
| l0 content cells @depth60 | ~0.03 | ~0.08–0.20 | 0.000 | LOCAL lift, dissociated from mem-ctrl (flat) |
| **routing_check** `EP` (fixed-K) | 0.133 | 0.149 | 0.138 | **FLAT at chance — no locality** |
| **gauge** (headline) | 0.137 | ~flat | ~flat | **FLAT at chance** |
| **resonance** (freq) | 0.134 | ~flat | ~flat | **FLAT at chance** |
| winding (winding key) | 0.287 | 0.275 | 0.276 | above chance but **FLAT** (imprint artifact) |
| winding (cont. control) | 0.987 | 0.997 | 0.981 | continuous key ALSO routes → no separation window |

Two facts jump out:

1. **A real relaxational signal was discarded by the transport metric — for the key-match
   readouts.** flash, settle_timecourse, dg (and l0) were each scored a clean below-chance
   fail on *overall* accuracy (0.02–0.09), but that number is the average of a strong LOCAL
   component (near-binding **0.30–0.56**, 2.4–4.4× chance) with a dead distal component
   (≈0). The transport ruler averaged the local signal into the noise floor and threw it away.

2. **The signal is purely LOCAL. Transport across distance ≥2 is dead in every single token
   (far ≈ 0 or ≈ chance).** There is no token where the reframe converts a chance-level fail
   into "routes." The relaxation ruler relabels the failure — from "flat chance" to
   "local-only, stalls below threshold, transport dead" — it does not overturn it.

### The relaxation TIME-COURSE (settle_timecourse `RAW`, seed-mean, critical)

This is the flagship — it is the one token that stored accuracy as a function of relaxation
time (settle depth), so "movement toward the answer as the state relaxes" is directly visible:

```
settle depth:   0     2     4     8     16    30    45     60
near(d=1) acc:  .000  .000  .000  .000  .000  .001  .165   .497
margin_mean:   -.204 -.201 -.198 -.192 -.181 -.164 -.149  -.135
```

The local binding is **invisible until ~45–60 relaxation steps, then emerges sharply** to
~0.50, and the mean margin toward the correct value **rises monotonically** with relaxation
time (−0.204 → −0.135). This is precisely a relaxational readout: the constraint gets
satisfied *by settling*, and the movement-toward is monotone in relaxation time. **But the
margin stays NEGATIVE at every depth** — the state moves toward joint consistency and never
crosses the decision boundary. Movement is real; arrival does not happen.

---

## 2. Per-token re-analysis

### (1) routing_check — ROUTING-FAILS (fixed-K, trained EP/ridge readout)
- Transport: acc_ep 0.133 @crit ≈ chance; the frozen fail stands.
- Relaxation: `accd_ep` is **flat at chance across all distances** (near 0.149, far 0.138).
  No locality, no partial-completion, no margin structure a linear decoder can find.
- **Verdict: REFRAME DOES NOT SAVE.** Fails flat-at-chance under both rulers. The trained
  decoder on the fixed-K settled state cannot even read the local binding.

### (2) flash_routing — FLASH-ROUTES-BUT-TRIVIAL
- Transport: fp_route crit 0.088 (below fixed-K baseline 0.145); ID ceiling 1.0; d′≈1.0
  cross-context → the frozen "routes only trivially" stands.
- Relaxation: `F1_raw` near(d=1) = **0.555** (4.4× chance), far = 0. `F4_wind` near 0.296.
  `margin_mean` −0.147 (rises toward 0 with the near component). The transport metric buried
  a strong LOCAL signal.
- **Verdict: FRAME-SWAP CHANGES THE READING (local), NOT THE PASS/FAIL.** The fp-key readout
  recovers the most-recent binding well above chance; it cannot transport past distance 1.

### (3) dg_key_encoder — DG-FAILS-INFO-ABSENT
- Transport: LEARNED (supervised contrastive **upper bound**) overall 0.092 @crit, floor
  acc 0.016 — "info absent" stands on the exact-retrieval read.
- Relaxation: LEARNED near = **0.296** (2.4× chance) with `margin_mean ≈ −0.0002`
  (the mean margin sits *right at the boundary*), MANIFOLD near 0.245, DGPROXY near 0.150.
  The **ordering** LEARNED > MANIFOLD > DGPROXY at the near binding is the important part:
  a supervised encoder lifts the local marginal above the unsupervised proxy, so the local
  signal is **content-specific, not pure recency** (a recency reader would be family-flat).
- **Verdict: FRAME-SWAP CHANGES THE READING.** Cross-context info is *not* wholly absent — it
  is present for the LOCAL binding (up to 0.30, margin driven to ≈0) and absent for distal
  ones. "Info-absent" is true for transport, false for local relaxation.

### (4) l0_keyed_router — L0-RAW-ONLY
- Transport: content cells at/below chance overall; anchor (drive) control 0.99; frozen
  "L0 raw only" stands.
- Relaxation: content cells show near > far (near up to ~0.20 @depth60, far 0), while the
  **memory-control cells are flat at chance (0.126, near≈far)** — so the near lift is
  dissociated from position/recency at the cell level. Same local-only signature as dg/flash.
- **Verdict: FRAME-SWAP CHANGES THE READING (local), NOT THE PASS/FAIL.**

### (5) winding_address — WINDING NO-SEPARATION-WINDOW
- Transport: winding-key routing **0.287** @crit (max seed 0.315) — the program's only
  above-chance in-medium routing number — but the *continuous* control also routes at
  **0.987** at the same carry → no separation window; frozen null stands.
- Relaxation: winding routing is **FLAT across distance** (near 0.275 ≈ far 0.276), and
  `margin_mean` is negative (−0.24 to −0.31, frac_margin_pos 0.23–0.26). The above-chance
  is a uniform carry-**imprint** readout, not the near>>far locality signature the genuinely
  relaxational tokens show.
- **Verdict: REFRAME ADDS NOTHING.** Winding's above-chance was already credited and already
  explained away (imprint carry). It is not a relaxation-locality signal.

### (6) resonance_routing — RESONANCE-FAILS
- Transport: freq-channel 0.134 @crit ≈ chance across ALL 8 readout families
  (delta/theta/field/fp/wind/fied/all/mlp), all flat. Frozen fail stands.
- Relaxation (native): the state DOES relax — `ftle` mean = **−0.359** (contractive,
  non-chaotic) — but `locking.frac_locked = 0.125` (= chance): the frequency clusters do not
  entrain to the target. The relaxation *happens* and lands answer-free.
- **Verdict: REFRAME DOES NOT SAVE.** Contraction without content. Fails under both rulers.

### (7) gauge_routing — GAUGE-FAILS
- Transport: gauge headline 0.137 @crit ≈ chance; flat across all families and all distances
  (gauge_accd 0.10–0.15). Frozen fail stands.
- Relaxation (native): `energy_certificate.energy_monotone = True`,
  `worst_step_energy_increase = 0.0` — the state performs a **clean monotone gradient
  descent to a fixed point.** The relaxation genuinely completes; the fixed point simply does
  not encode the routing answer (accd flat at chance).
- **Verdict: REFRAME DOES NOT SAVE — and this is the sharpest such case.** The substrate
  *does* relax to a fixed point; the fixed point is answer-free. "Movement" ≠ "movement toward
  the answer." Fails under both rulers.

### (8) settle_timecourse_key — MIXED
- Transport: FP/RAW key families below chance overall; anchor (drive0) 1.0.
- Relaxation: **the clearest positive of the re-score.** RAW near(d=1) rises 0 → 0.165 → 0.497
  across settle depths 30/45/60, margin_mean rises monotonically −0.204 → −0.135 (§1). Local
  binding satisfaction is an emergent function of relaxation TIME.
- **Verdict: FRAME-SWAP CHANGES THE READING MOST HERE.** A monotone-in-relaxation-time
  movement-toward-the-answer that the depth-60 binary accuracy scored as ~0. But margin never
  crosses 0 and far stays dead — local-only, stalls below threshold.

### (9) grown_encoder — VOID
- The run is **VOID**: style-gain calibration leaked (control_acc 0.288 > ceiling 0.165),
  so the paraphrase control is not clean and the cells are uninterpretable as a fail.
- **Verdict: DATA-COMPROMISED — cannot re-score.** One informative side-note that survives the
  VOID: the `seen_seen` cell (trained encoder, content+style both seen) reads **flat across
  distance at 0.88** (accd 0.86–0.93). This proves the near>>far collapse in the RAW/FP
  families is a **raw-readout** limitation, not a hard substrate wall — a trained encoder can
  read distal bindings; it fails instead on cross-context invariance (unseen_unseen d′→0.97).

### (T1) question_drive_dual_anchor — PARTIAL/AMBIGUOUS (leans exact-match-only)
This is a genuinely relaxation-native mechanism (a continuously re-asserted drive completed by
coupling), and it is the reframe's best in-tree support. sigma = paraphrase distance of the
anchor; `completion_lift = mean_PLV*(target) − drive-only alignment`:

```
sigma:            0.0    0.3    0.6    0.8    1.0    1.2
lock_frac(>0.95): 1.00   1.00   0.25   0.00   0.00   0.00     <- the "retrieval" token
mean_PLV*(target):0.969  0.964  0.942  0.906  0.876  0.775     <- state's PLV to the ANSWER
completion_lift: +0.014 +0.051 +0.179 +0.321 +0.431 +0.462     <- coupling completion
distractor_PLV:   0.252  0.254  0.261  0.278  0.301  0.326     <- stays low (right target)
```
- The binary `lock_frac` (the retrieval token) collapses to 0 beyond sigma 0.3. But the
  relaxational reads show the state sitting at **PLV 0.78–0.94 with the CORRECT target**
  (distractor PLV stays 0.25–0.33), and `completion_lift` **rises monotonically to +0.46** —
  the coupling relaxation increasingly rescues the binding the drive alone would miss.
- **Verdict: FRAME-SWAP CHANGES THE READING.** The lock threshold scored as fail a state that
  had measurably, correctly moved most of the way to the answer. Honest caveats: (a) it never
  *arrives* (PLV < 0.95); (b) it is SINGLE-target completion (θ* supplied directly), not
  cross-context key recovery; (c) part of the rising lift is arithmetic — the subtracted
  drive-only baseline collapses faster than mean_PLV*. Real partial-completion, sub-threshold.

### (T2) backpressure_probe — DATA-INSUFFICIENT (post-hoc TRAJECTORY-SHAPE-BOUND)
Tests the reframe's exact prediction: does the **shape** of the relaxation trajectory
(complex-EMA / MEAN over the settle, LM-25 style) out-carry the settled **endpoint**?
- anchor AUC ≈ 0.995 (control), rawdrive AUC ≈ 0.55 (anti-triviality OK), endpoint xctx
  AUC ≈ 0.53–0.56 (≈ chance 0.5).
- trajectory-shape beats endpoint in **all 3 seeds**: best_traj − endpoint = **+0.013 /
  +0.023 / +0.070** AUC. Direction is exactly the reframe's: motion-shape > snapshot.
- But the magnitude is a whisper (AUC 0.55–0.60 vs 0.5 chance vs 0.995 ceiling), significant
  on only 1/3 seeds (seed103 EMA0.05, p≈1.5e-10) → frozen token DATA-INSUFFICIENT.
- **Verdict: DIRECTION CONFIRMS THE REFRAME, MAGNITUDE FAR TOO SMALL TO ROUTE.** The
  trajectory carries marginally more cross-context invariant signal than the endpoint — the
  reframe points the right way — but it is nowhere near retrieval-grade.

---

## 3. The gap the re-score CANNOT close: JOINTNESS (the paramount guard)

The genuine reframe requires scoring **joint constraint satisfaction** across **≥2
simultaneous** partial constraints (coreference + agreement together), with the answer sites
FREE and only some sites clamped. **No stored experiment among the 11 has this structure.**
Every rig retrieves exactly ONE binding per trial and decomposes by single-binding distance
or single-target PLV. So:

- The near-binding signal recovered in §1 is **single-constraint local satisfaction** — which
  is exactly the "trivial single binding" the guard flags as insufficient.
- **DATA-INSUFFICIENT for the reframe's core claim across ALL 11 tokens.** There is no frozen
  quantity anywhere that reads "did one settled fixed point satisfy ≥2 clamped constraints at
  once." The re-score can say the transport ruler discarded a real *local* movement signal; it
  **cannot** say whether the substrate does binding-by-joint-relaxation, because nothing tested
  jointness. That claim needs a NEW rig (clamp ≥2 partial patterns, relax once, read whether
  the free sites complete to a globally-consistent fixed point, with a reachable WALL token).

---

## 4. VERDICT — does the frame-swap change any reading?

**Partially, and diagnostically — yes; decisively, for pass/fail — no.**

**A. The reframe's diagnostic premise is PARTIALLY VINDICATED.** For the key-match /
raw-state readouts (flash, settle_timecourse, dg, l0) and for the drive mechanism (T1), the
transport ruler *did* throw away a genuine relaxational signal: a **LOCAL / most-recent
binding satisfied 0.30–0.56 (2.4–4.4× chance)**, a **margin and near-accuracy that rise
monotonically with relaxation TIME** (settle_timecourse), and a **completion-lift that rises
to +0.46 toward the correct target while the binary lock scored 0** (T1). "We measured a
relaxational process with a transport-shaped ruler" is a fair charge *here*. `[TIER:
HYPOTHESIS-PARTIAL — real, above-chance, correct-direction, but local/single-constraint]`

**B. The reframe does NOT rescue routing.** Under the relaxation ruler the failure is
relabeled, not overturned:
  - **Far/transport is dead in every token** (far ≈ 0). The signal is local-only.
  - **Movement stalls below the boundary** (margin_mean negative at every settle depth; T1
    PLV plateaus at 0.78–0.94, never 0.95).
  - **Jointness — the reframe's actual claim — is untested everywhere** (DATA-INSUFFICIENT, §3).
  - **Part of the local lift is plausibly recency** (near = most-recent binding), only
    partially controlled (positional oracles = 0; mem-control cells flat; LEARNED>DGPROXY
    ordering argues for *some* content-specificity — but the data cannot fully separate them).

**C. For the pure-substrate tokens the frame-swap changes NOTHING.** routing_check, gauge,
resonance (and winding) fail flat-at-chance under both rulers. gauge is the decisive case:
the state performs a **clean monotone energy descent to a fixed point** (it genuinely relaxes)
and that fixed point is **answer-free**. resonance contracts (ftle −0.36) and does not lock
(frac_locked = chance). Here "relaxation happened" is *confirmed* and the answer still is not
there — the relaxation ruler kills the reframe's escape hatch for these three.

**Bottom line.** The re-score converts the honest description of the 9 fails from
*"flat at chance"* to a two-tier reading: **(local relaxation) the substrate satisfies the
adjacent/most-recent constraint above chance and moves monotonically toward it in relaxation
time — a signal the retrieval metric discarded; (transport & jointness) it cannot carry a
binding across distance, cannot cross the decision boundary, and was never tested for the
≥2-constraint joint completion the reframe actually claims.** The frame-swap earns the reframe
a real, live, *local* foothold and a genuine WALL (transport-distance + untested jointness) —
it does not turn any of the 9 into a route, and it must be adjudicated by a new joint-relaxation
rig, not on this frozen data.

---

## 5. Honesty ledger
- **DATA-INSUFFICIENT (jointness):** all 11 tokens — no multi-constraint experiment exists.
- **DATA-COMPROMISED (VOID):** grown_encoder — calibration leak, uninterpretable.
- **DATA-INSUFFICIENT (T2):** trajectory>endpoint significant 1/3 seeds only.
- **Confound not fully separable:** near-binding lift vs pure recency (partially controlled).
- **Arithmetic caveat (T1):** rising completion_lift is partly a collapsing subtracted baseline.
- **No new dynamics run; no shared module edited; no git commit.** All numbers re-aggregated
  from frozen `experiments/ep_kuramoto/*_results.json`; extraction scripts were scratch-only.
- **Convention:** K is dynamical; every fixed-K number above is a quenched (fixed-K)
  approximation, as in the source rigs. Chance = 0.125 (8 value classes).
