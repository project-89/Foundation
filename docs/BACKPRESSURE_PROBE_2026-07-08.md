# TRAJECTORY BACK-PRESSURE — OFFLINE DIAGNOSTIC PROBE (T2, slate #2) — 2026-07-08

**STATUS: DIAGNOSTIC-TIER, RUN-TO-RESULT (no lake, no Lean node, no git commit; python only).**
This is NOT a frozen physics verdict. It is a cheap diagnostic on the EXISTING certified vehicles that
asks ONE question: **does the SHAPE of the settle TRAJECTORY carry paraphrase (cross-context) invariance
that the static end-of-settle SNAPSHOT does not?** The both-way tokens (§4) are frozen BELOW in this file
BEFORE the numbers were read; the results are appended below the FREEZE LINE.

**Tiers (never rounded up; a NULL is a result).** DIAGNOSTIC-EMPIRICAL (a measured in-tree number) ·
DESIGN-CHOICE (a frozen rig parameter) · IMPORTED (a reused, cited harness primitive).

---

## §0 WHERE THIS SITS

The 9 frozen static-address routing FAILs (ROUTING/RESONANCE/GAUGE/FLASH-fp/DG/L0-raw/L0-manifold-at-L1/
WINDING/grown-encoder) all keyed on an INSTANTANEOUS snapshot of a settled state and died on one of two
walls: (1) the coupled medium scrambles a stored precise address; (2) an untrained readout cannot recover
a context-invariant key across paraphrase contexts (DG d′≈1.0; L0-RAW-ONLY). The ROUTING IDEATION SWARM
(`docs/ROUTING_IDEATION_SWARM_2026-07-08.md`) surfaced a family of MOTION-based mechanisms whose common
claim is that what routes is a PROCESS continuously re-generated, not a stored value. The cheapest,
most-falsifiable member is **trajectory back-pressure** (LM-25): key on the complex EMA of the phase
trajectory (φ_traj = accumulated direction of motion, ρ_traj = its coherence), NOT on the endpoint.

The swarm cards state the exact pretest this file runs:
- miner-3 card 2 (`ROUTING_IDEATION_SWARM_2026-07-08.md:92-98`): *"implement the cos_ema/sin_ema readout
  OFFLINE… Replay two paraphrase trajectories known to terminate in the same answer basin; compute
  phi_traj at the query-end position for each; compute cosine similarity… versus a chance baseline built
  from random trajectory pairs terminating in DIFFERENT answer basins. BOTH-WAY: same-answer pairs show
  above-chance angular overlap while different-answer pairs don't = trajectory-shape invariance is real;
  overlap is chance-level in both cases = wall 2 claims another victim."*
- miner-1 card 3 (`:26-32`): the time-INTEGRAL (EMA / mean-pool) is the causal online version of the
  integrate-then-key operation WORLD_I showed recovers invariance at L0.

**The load-bearing control the swarm cards demand:** the trajectory key must be compared against the
STATIC SNAPSHOT ("the wall-2 signal static keys never had"). A trajectory result that merely equals the
snapshot's separation is NOT a win — it must EXCEED it.

**The LM-25 mechanism (verbatim, `lattice_engine/docs/canon/LM-25_trajectory_back_pressure.md:83-97`):**
complex EMA `cos_ema[i] = (1−α)·cos_ema[i] + α·cos θ_i(t)`, `sin_ema` likewise; φ_traj = atan2(sin_ema,
cos_ema), ρ_traj = √(cos_ema²+sin_ema²). Default α_bp = 0.05 (τ½ ≈ 13.5 steps). The Rust implementation is
`parallel.rs:5038-5039` (same recursion). This probe reads that EMA OFFLINE — no engine run, no training.

**Data source decision [DIAGNOSTIC-EMPIRICAL].** The existing dream-probe logs
(`lattice_engine/out/dream_probe_*`; `scripts/dream_probe_question_drive_step35k.sh`) were inspected
FIRST. They are AGGREGATE summary logs (per-20k-step cluster/NPD/PPL scalars) with EMPTY per-run output
dirs — they carry NO per-oscillator phase stream θ(t) and NO checkpoint of the settle trajectory. They are
therefore DATA-INSUFFICIENT for an offline φ_traj readout. This probe instead uses the second path the
task authorises: generate equivalent paraphrase trajectory pairs from the foundation rigs, reusing the
`l0_keyed_router` IDENTITY×STYLE paraphrase model (`experiments/ep_kuramoto/l0_keyed_router.py:102-159`)
and the recording settle (`settle_timecourse_key.settle_n_depth`, `:141-156`), both READ-ONLY.

---

## §1 THE PROBE (what runs)

**Vehicle [IMPORTED].** The certified EP/Kuramoto reservoir at the critical operating point: a 2D-XY torus
interior (`rc.make_reservoir`, `K_CRIT = 0.90`, `L_int = 15` ⇒ N_INT = 225), 12 clamped input oscillators
(6 KEY + 6 VALUE), 8 output. Settle = T=0 gradient relaxation of the FREE band with the input band
CLAMPED (`ep_vehicle.grad_theta`/`settle_n`, `:163-181`); the settle records the full step-trajectory
θ(0..N), N_SETTLE = 60. Physics faithfulness is asserted: the probe's recorder endpoint == the pristine
`ep_vehicle.settle_n` endpoint bit-for-bit (`_ORIG_SETTLE_N`).

**Genuine paraphrase [IMPORTED, calibrated].** The KEY-band drive factorises IDENTITY × STYLE:
`φ(k,s) = wrap(G_id·c_k + gain·G_st·n_s)` (`l0_keyed_router.drive_phi`). The style gain is PINNED
(`_calibrate_style_gain`) so the raw surface code's cross-context d′ ≈ 1.0 (style variation as large as
identity variation on the surface) AND the pure-surface exact-match control sits at chance — i.e. surface
matching provably CANNOT solve the task; only an identity-invariant read can. Measured pins at import:
`STYLE_GAIN = 10.9344`, raw-code d′ = 0.942, control acc = 0.118 (chance = 0.125). N_KEY_CLASSES = 24
identities, P_STYLES = 8 styles. Per-read input jitter σ_in = 0.30 rad (the anti-triviality within-key
noise η), injected exactly as `settle_n_depth`.

**Keys read off ONE recorded trajectory (all over the same sites `sel = int_idx ∪ out_idx`, rendered as a
real [Re, Im] vector, compared by cosine) [DESIGN-CHOICE]:**
- **ENDPOINT** (the STATIC snapshot; the 9-FAILs' key): `[cos θ(N), sin θ(N)]`.
- **EMA(α)** (the LM-25 φ_traj/ρ_traj readout at settle-end): complex EMA over θ(0..N), α ∈
  {0.02, 0.05, 0.10, 0.20, 0.40}. Key = `[cos_ema, sin_ema]` (carries both φ_traj and ρ_traj).
- **MEAN** (the uniform time-INTEGRAL; miner-1 card-3 / WORLD_I mean-pool analog): `(1/(N+1))Σ_t e^{iθ(t)}`.
- **RAWDRIVE** (surface control): `[cos, sin]` over the KEY band of θ(0) (the clamped drive + η).

**The four cosine conditions** (each a distribution of pairwise cosines of a given key type):
| cond | pair | role |
|---|---|---|
| C1 | same-id, same-style, two η draws | anchor positive (within-key) |
| C2 | same-style, diff-id | anchor negative (same-surface identity separation) |
| C3 | **diff-style, same-id** (paraphrase) | **cross-context positive** |
| C4 | **diff-style, diff-id** | **cross-context negative (the chance baseline)** |

**Discriminabilities (AUC = P(pos-cosine > neg-cosine), Mann-Whitney; reported with Δ = mean_pos −
mean_neg, d′, and a normal-approx p):**
- **AUC_anchor = AUC(C1 vs C2)** on the ENDPOINT key — does the substrate carry identity AT ALL when the
  surface is shared? (the gate that separates a real BOUND null from DATA-INSUFFICIENT.)
- **AUC_xctx(key) = AUC(C3 vs C4)** per key type — the paraphrase-invariance discriminability. The
  headline is **AUC_xctx(best trajectory key) vs AUC_xctx(ENDPOINT)**.
- **AUC_xctx(RAWDRIVE)** — must sit at chance (surface cannot separate identity cross-style), confirming
  genuine paraphrase.

Seeds {101, 102, 103}; every token is 2/3-seed majority at the critical operating point.

---

## §2 ANTI-SMUGGLING (asserted in code)

1. **Key = f(θ) only, never the identity id.** All key functions take θ; none takes k/s/keys (structural
   assert). The paraphrase code seed is disjoint from reservoir seeds (inherited `l0kr` anti-rig).
2. **Genuine cross-context.** C3/C4 use s1 ≠ s2 (different surface); the RAWDRIVE surface control's
   AUC_xctx must be < chance + CTRL_MAX or the "paraphrase" is secretly exact-match ⇒ DATA-INSUFFICIENT.
3. **Within-key noise present.** C1 uses two independent η draws ⇒ within-key cosine < 1 (Nz > 0); if C1
   collapses to 1.0 the read is a degenerate pass-through ⇒ DATA-INSUFFICIENT.
4. **Static baseline is mandatory.** A trajectory key only counts as INVARIANT if it EXCEEDS the ENDPOINT
   snapshot by SEP_MARGIN — a trajectory key that only ties the snapshot is BOUND.
5. **Physics untouched.** The recorder reproduces `ep_vehicle.settle_n` bit-for-bit; no shared module is
   edited (import-only); no engine, no training, no lake, no git commit.

---

## §3 FROZEN MARGINS (pinned before any number is read) [DESIGN-CHOICE]

- `ANCHOR_MARGIN = 0.10` — AUC_anchor(ENDPOINT) must be ≥ 0.60 (substrate carries identity same-surface),
  else DATA-INSUFFICIENT.
- `CTRL_MAX = 0.05` — AUC_xctx(RAWDRIVE) must be < 0.55 (surface can't separate identity cross-style),
  else DATA-INSUFFICIENT (paraphrase is trivial).
- `SEP_MARGIN = 0.05` — a trajectory key BEATS the snapshot iff AUC_xctx(traj) − AUC_xctx(ENDPOINT) ≥ 0.05.
- `SIG_MARGIN = 0.03` — the winning trajectory key must itself clear AUC_xctx ≥ 0.53 (above chance).
- `P_THRESH = 0.01` — the winning key's C3>C4 separation must be significant (Mann-Whitney p < 0.01).

---

## §4 FROZEN BOTH-WAY TOKENS (diagnostic-tier; 2/3-seed majority at critical)

- **TRAJECTORY-SHAPE-INVARIANT** — some trajectory-integral key (EMA(α) or MEAN) has
  `AUC_xctx(traj) − AUC_xctx(ENDPOINT) ≥ SEP_MARGIN`, AND `AUC_xctx(traj) ≥ 0.5 + SIG_MARGIN`, AND its
  C3>C4 separation is significant (p < P_THRESH), on ≥ 2/3 seeds, with the anchor + control gates passing.
  ⇒ trajectory SHAPE carries the cross-context signal static snapshots never had ⇒ builds the case for the
  slate #1/#2 in-medium routing rigs.
- **TRAJECTORY-SHAPE-BOUND** — the anchor + control gates pass (the setup is sound) but NO trajectory key
  beats the ENDPOINT by SEP_MARGIN (all trajectory keys track the snapshot within ±SEP_MARGIN, or none
  separate above chance), on ≥ 2/3 seeds. ⇒ trajectory shape is as context-bound as the snapshot ⇒ kills
  the back-pressure card cheaply.
- **DATA-INSUFFICIENT** — an anchor/control/degeneracy gate fails (AUC_anchor < 0.60, or
  AUC_xctx(RAWDRIVE) ≥ 0.55, or C1 within-key cosine ≈ 1.0), so the probe cannot adjudicate the two above.

---

## §5 DELIVERABLES

- `experiments/ep_kuramoto/backpressure_probe.py` — the probe (imports rc/fr/st/ev/l0kr READ-ONLY;
  builds the (id,style) trajectory table; computes the four keys; AUC_anchor / AUC_xctx per key; the §4
  adjudicator). Runs directly (`python3 backpressure_probe.py`); writes `backpressure_probe_results.json`.
- This file — frozen §0-§4 above; results appended below the freeze line.

--- FREEZE LINE (nothing above this line is edited after the first commit of results) ---

## §6 RESULTS (appended after the run — 2026-07-08)

**Run:** `python3 experiments/ep_kuramoto/backpressure_probe.py` (3.1 s). Vehicle: K_CRIT=0.90, L=15
(N_INT=225), N_SETTLE=60, 24 identities × 8 styles × 2 η-draws, seeds {101,102,103}. Recorder faithfulness
asserted **bit-exact** on every seed (`faithful=True, maxerr=0.0` — the probe's settle == the certified
`ep_vehicle.settle_n`). Structural anti-triviality PASS (no key function sees id/style). Genuine-paraphrase
pin: STYLE_GAIN=10.9344, raw-code d′=0.942, 8-way control acc=0.118 (chance 0.125).
Results: `experiments/ep_kuramoto/backpressure_probe_results.json`.

### §6.1 The AUC table (paraphrase discriminability, AUC_xctx = P(same-id-cosine > diff-id-cosine), C3 vs C4)

| key | seed101 | seed102 | seed103 | AUC_anchor (C1vsC2, endpoint reads all ≈1.0) |
|---|---|---|---|---|
| **ENDPOINT** (static snapshot) | 0.562 | 0.559 | 0.531 | 0.995 / 0.997 / 0.998 |
| MEAN (uniform integral) | 0.543 | 0.581 | 0.580 | — |
| EMA0.02 | 0.566 | 0.580 | 0.554 | — |
| EMA0.05 | 0.549 | 0.569 | **0.601** | — |
| EMA0.1 | 0.535 | 0.571 | 0.543 | — |
| EMA0.2 | **0.574** | 0.576 | 0.540 | — |
| EMA0.4 | 0.545 | **0.582** | 0.553 | — |
| **RAWDRIVE** (surface floor) | 0.556 | 0.560 | 0.550 | — |

- **The anchor gate passes hard:** the ENDPOINT snapshot's same-surface identity AUC ≈ 1.000 on all
  seeds — the substrate DOES carry identity when the surface is shared. So a BOUND null here is genuine,
  not a dead substrate.
- **The static snapshot fails cross-context:** ENDPOINT AUC_xctx ≈ 0.53–0.56 (barely above chance),
  reproducing the DG-FAILS / medium-scrambles picture — the settled fingerprint does not recover
  paraphrase-invariant identity.
- **The trajectory keys sit in the SAME 0.53–0.60 band** — indistinguishable from the snapshot AND from
  the raw input surface floor (RAWDRIVE ≈ 0.55). The whole family clusters at the surface residual.

### §6.2 The frozen §4 token, and the control-gate calibration artifact

**Literal frozen adjudicator output: `DATA-INSUFFICIENT` (2/3-seed majority)** — seed tokens
[DATA-INSUFFICIENT, DATA-INSUFFICIENT, TRAJECTORY-SHAPE-INVARIANT].

The DATA-INSUFFICIENT firing is NOT a substrate finding — it is a **metric mismatch in the frozen control
gate**, diagnosed transparently: the gate `AUC_xctx(RAWDRIVE) < 0.55` was pinned expecting the surface at
chance (0.5), because `l0kr` calibrated the surface to **chance-level 8-way retrieval** (control_acc 0.118)
and code d′≈1. But the **pairwise-rank AUC** of the surface residual is ≈0.556 — a weak per-pair bias that
does NOT win an 8-way argmax yet exceeds 0.55 on the pairwise metric. So the gate tripped on seeds 101/102.
The control's DESIGN INTENT ("surface must not SOLVE the task") in fact HOLDS (8-way acc = chance); only the
absolute pairwise threshold was mis-set. [Honest rig lesson — cited, not smuggled.]

### §6.3 POST-HOC re-analysis with the SURFACE as its own baseline (the comparison the gate proxied)

No new physics — the same per-seed AUCs, with RAWDRIVE as the floor. Question: does ANY single trajectory
key beat BOTH the SNAPSHOT and the SURFACE by SEP_MARGIN (≥0.05, p<0.01) on ≥2/3 seeds?

| key | seed101 (ΔEND/ΔRAW) | seed102 | seed103 | beats-both count |
|---|---|---|---|---|
| MEAN | −0.018 / −0.013 | +0.023 / +0.021 | +0.048 / +0.030 | 0/3 |
| EMA0.02 | +0.005 / +0.010 | +0.021 / +0.019 | +0.022 / +0.004 | 0/3 |
| EMA0.05 | −0.012 / −0.007 | +0.011 / +0.009 | **+0.070 / +0.051** | 1/3 |
| EMA0.1 | −0.027 / −0.021 | +0.012 / +0.011 | +0.012 / −0.006 | 0/3 |
| EMA0.2 | +0.013 / +0.018 | +0.018 / +0.016 | +0.008 / −0.010 | 0/3 |
| EMA0.4 | −0.017 / −0.011 | +0.023 / +0.022 | +0.022 / +0.004 | 0/3 |

- The best trajectory key is a **different α on every seed** (101: EMA0.2 +0.013; 102: EMA0.4 +0.023;
  103: EMA0.05 +0.070 over the snapshot) — **no consistent mechanism**.
- Only EMA0.05 on seed 103 clears the +0.05 double-floor margin; it does NOT reproduce (EMA0.05 is
  −0.012 vs snapshot on seed 101). No single key beats both floors on ≥2/3 seeds.
- **SUBSTANTIVE POST-HOC TOKEN: `TRAJECTORY-SHAPE-BOUND`** (anchor passes all seeds; the ≤0.05, seed-
  inconsistent, above-chance wiggle tracks the surface residual + seed noise).

### §6.4 THE HONEST READ

**TRAJECTORY-SHAPE-BOUND (substantive).** The complex-EMA φ_traj/ρ_traj readout — and the uniform time-
integral (MEAN) — carry **no paraphrase (cross-context) invariance that the static end-of-settle snapshot
lacks**. Three convergent facts:
1. The trajectory keys (0.53–0.60) do not seed-robustly exceed the ENDPOINT snapshot (0.53–0.56): the
   INVARIANT condition (≥2/3 seeds beat the snapshot by ≥0.05) is met on only **1/3 seeds**, with a
   different α each time.
2. Neither the snapshot nor any trajectory key beats the **raw input surface floor** (RAWDRIVE ≈ 0.55):
   the settle adds nothing and the integral adds nothing — the tiny above-chance signal is the surface
   residual leaking through, not a computed invariant.
3. This is exactly the outcome the swarm cards' own priors predicted (miner-1 card 3: "helps a little,
   not breaks the wall"; miner-3 card 2: "an EMA of a descriptor that already fails cross-context may
   just average garbage into smoother garbage"). **Mechanism (measured, not assumed):** the critical
   settle does NOT reach a fixed point in 60 steps — the free-band gradient stays ≈3.5–4.8 and the
   per-step displacement stays ≈0.03/step throughout (persistent critical drift, the QLRO edge). Despite
   that live motion, the EMA readouts stay tightly correlated with the endpoint (EMA↔ENDPOINT mean cosine
   0.973/0.988/0.996/0.999/1.000 for α=0.02/0.05/0.1/0.2/0.4), so they inherit the snapshot's null; and
   the MEAN integral, which genuinely DIFFERS from the endpoint (MEAN↔ENDPOINT cosine 0.958), STILL sits
   at the same ≈0.55 surface-residual AUC. So the null is not an "EMA collapses to the endpoint" artifact
   — even a trajectory descriptor that is measurably distinct from the snapshot recovers no invariant.
   Integrating the path over the medium's motion does not manufacture the paraphrase invariant the
   medium itself never computes.

**Why this is a real BOUND and not DATA-INSUFFICIENT:** the anchor gate is emphatic (same-surface identity
AUC ≈ 1.000), the paraphrase is genuine (surface 8-way retrieval at chance; code d′≈1), and within-key
noise is present (Nz>0). The substrate carries identity — it just does not make it paraphrase-invariant,
in the snapshot OR the trajectory. The literal DATA-INSUFFICIENT token is a pairwise-AUC-vs-8-way-retrieval
threshold artifact in one frozen gate, fully diagnosed above; the substrate verdict underneath is BOUND.

**Implication for the slate.** This **cheaply retires the trajectory-back-pressure card as a standalone
cross-context router** on the T=0 EP vehicle: shape is as context-bound as the snapshot here. It does NOT
speak to (a) a *continually-unfolding* (non-settling) living-mind trajectory where φ_traj integrates a
real basin-visiting stream — the regime LM-25 was actually designed for, which this offline settle cannot
emulate; (b) the K-trace / coupling-style variants (miner-4 card 2), which the repo's own physics favors
over field/θ-integral reads; (c) the winding topological-invariant card, whose carry-sweep remains the
open separation test. Those remain live; the EMA-of-a-settle-trajectory sub-mechanism is closed.

### §6.5 SCOPE / DISCIPLINE LEDGER

- **Diagnostic, not a verdict.** No lake, no Lean, no engine run, no training, no git commit. Existing
  certified vehicles only; recorder bit-exact to `ep_vehicle.settle_n`.
- **Dream-probe logs were DATA-INSUFFICIENT for the direct offline read** (aggregate summaries, no phase
  stream), so the foundation-rig paraphrase-pair path was used, as the task authorised.
- **Both-way tokens frozen before the run;** the frozen adjudicator output (DATA-INSUFFICIENT) is reported
  verbatim and its control-gate artifact diagnosed; the post-hoc surface-relative re-analysis
  (substantive BOUND) is clearly LABELLED post-hoc and does not overwrite the frozen token.
- **Citations verified in-tree at file:line** (LM-25 EMA `:83-97`; `parallel.rs:5038-5039`;
  `settle_timecourse_key.py:141-156`; `l0_keyed_router.py:102-159,:199-266`; `ep_vehicle.py:163-181`;
  `routing_check.py:294-345`; swarm cards `ROUTING_IDEATION_SWARM_2026-07-08.md:26-32,:92-98`).
- **Never rounded up; the NULL is the result.**
