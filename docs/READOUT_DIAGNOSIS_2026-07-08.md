# READOUT DIAGNOSIS — the bottleneck LOCALIZED with numbers

*Foundation diagnosis note, 2026-07-08. Runs the R6 probe battery
(`docs/READOUT_INFOGEOMETRY_2026-07-08.md` §3–4) as cheap, two-sided-guarded probes on the
rolling-EP settled state to localize **why** the learned head beats the emergent/physical readout.*

**Own new file:** `experiments/ep_kuramoto/readout_diagnosis.py`. Imports
`experiments/ep_kuramoto/rolling_ep.py` **READ-ONLY** (`Grammar`, `Substrate`, `Encoder`,
`train_arm`, `score_heldout`, `decode_verb`, `MLPHead`, `_settle_forward_traj`, `wrap`). No edits to
`rolling_ep.py` or `docs/ROLLING_EP_PREREG_2026-07-08.md` (live-agent collision). No engine, no lake, no
git write. Deterministic (numpy `default_rng` only; re-run identical to 4 d.p.). Rig imported at HEAD
`e9b33aa`. Results JSON: `readout_diagnosis_results_gap{0,1,2,3}.json`.

**Tiers:** PROVEN-KERNEL / PROVEN-PAPER / DERIVED / MEASURED[this run, deterministic + pre-cert-gated] /
CARRIED / HYPOTHESIS / REFUTED. Every cited number was read on disk or produced by the committed script.

---

## 0. TL;DR — the honest fork is decided

**LINEAR-PRESENT-WRONG-MAP (the EASY fork).** The token-discriminating information is **linearly
present** in the settled readout-site phases `[cosθ_R, sinθ_R]`; a learned linear head reads it at
**0.977** (Δ=1) while the emergent/physical fixed-template readout sits **at chance (0.508)**. A
nonlinear MLP on the *same* features adds **nothing** (`Δ_nl = 0.000`). Gauge-fixing does **not** rescue
the fixed template (`lift ≈ 0`). So the bottleneck is **neither** nonlinearity (hard), **nor** a
recoverable global-gauge twist (medium): it is that the physical readout is the **wrong linear map** — it
templates the settled state against the *input verb codeword*, but the settle transforms that codeword
into a different, still-linearly-separable attractor pattern. **Fix: a learned/aligned linear readout on
`[cosθ_R, sinθ_R]`, no hidden layer** (R6's predicted outcome; R2's matched-filter/eigenVECTOR class).

This **confirms** R6's top line (H-B nonlinear and H-D high-dim disfavored) but **revises** R6's *leading
sub-hypothesis*: H-C (absolute-vs-gauge) is **not** the mechanism — see §2 and the smoke-artifact
correction in §1.3.

---

## 1. Reframe — three facts that set up the diagnosis

### 1.1 Both readouts are linear on the first harmonic (only the weights differ) — CONFIRMED
`decode_verb` (`rolling_ep.py:242-248`) returns `argmin_v Σ_r (1−cos(θ_r−c_{v,r}))` =
`argmax_v ⟨[cosθ_R,sinθ_R], [cos c_v, sin c_v]⟩` — a **fixed-weight** linear classifier whose class
directions are **pinned to the input codeword**. `MLPHead` (`rolling_ep.py:423-444`) reads the *same*
`[cosθ_R, sinθ_R, 1]` and returns `argmax_v (φ·W)_v` with `W` ridge-**learned** and **no hidden layer**.
[DERIVED, re-read this session — matches R6 §1.1.] So the emergent→"MLP" gap is a **learned-vs-fixed
class-direction** gap *inside one linear family*; the diagnosis is: *what remaps the class direction?*

### 1.2 The battery is faithful to the deployed scorer — CERTIFIED
`readout_diagnosis.collect` mirrors `score_heldout`'s rollout (same `seed+999`, same fixed-`n_iter`
settle via `_settle_forward_traj` at `step_size(K)`). Cross-check: my emergent decode reproduces
`score_heldout`'s emergent accuracy **byte-for-byte on every seed/gap** (`my_emergent_reproduce ==
deployed_emergent`, e.g. gap0 seed0 `0.472==0.472`). [MEASURED, this run.]

### 1.3 The smoke "emergent 0.125 (below chance)" was an n=8 small-sample artifact — CORRECTION
R6 §1.2 read the committed smoke `emergent=0.125 < 0.5` as the fingerprint of a *coherent gauge
mis-alignment*. But smoke scores on **8** held-out CUE positions (`ho_blocks=8`); `0.125 = 1/8`. Scored
on **250** CUE positions, the emergent readout sits **at chance (0.496–0.539)** at every gap — **not
below** (table §3). The below-chance number is not real, and with it goes the specific gauge-twist
inference. The bottleneck is *chance-level*, not *anti-aligned*. [MEASURED, this run; corrects a
build-time read.]

---

## 2. Metric pre-certification (hard-gated FIRST) — ALL PASS

Every probe's own metric was gated on a two-sided synthetic guard **before** it scored any real state
(planted signal of the probe's own type DETECTED **and** planted null REJECTED at the probe's scale). The
program has been bitten three times by scale-sensitivity; the guard is built in by construction.

| Metric | planted-positive → detects | planted-null → rejects | verdict |
|---|---|---|---|
| classifier accuracy | linear signal **0.953** (≥0.80) | i.i.d. **0.515** (≈0.5) | **PASS** |
| nonlinearity `Δ_nl` | XOR **+0.318** (≥0.15) | linear **−0.027** (≈0) | **PASS** |
| gauge discriminator | inject global rot: abs 0.505→gauge **1.000**, tmpl 0.51→gaugeINV **1.00** | no-rot: |gauge−abs|=**0.00** | **PASS** |
| d′ (best-1D) | planted **3.93** (≥1.5) | null **0.30** (<0.5) | **PASS** |

[MEASURED, this run — `readout_diagnosis.precert_*`.] A probe whose guard failed would be scored
UNCERTIFIED and dropped; none did.

---

## 3. The battery — cross-gap verdict surface (3 seeds each, 250 held-out CUE positions)

Δ = dependency length = gap+1 (subject→CUE distance). `emg`=emergent fixed template; `lin`=learned-linear
probe on `[cosθ_R,sinθ_R]`; `nlMLP`=1-hidden-layer ReLU MLP (hidden=24, **362 dof vs lin's 26** — generous);
`Δ_nl`=nlMLP−lin; `OP`=order-parameter/mean-field decode (2 features); `gLift`=gauge-invariant template −
absolute template; `PR`=participation ratio of the learned discriminant (of 12 dims); `d′pre/post`=best-1D
d′ before/after the CUE settle; `fullPre/Post`=learned-linear on the **whole** state (incl. hidden H).

| gap/Δ | emg | lin | nlMLP | Δ_nl | OP | perSite | gLift | PR/12 | d′pre | d′post | fullPre | fullPost |
|------:|----:|----:|------:|-----:|---:|-------:|------:|------:|------:|-------:|--------:|---------:|
| 0 / 1 | **0.508** | **0.977** | 0.977 | **+0.000** | 0.777 | 0.977 | +0.019 | 4.41 | 4.57 | 1.54 | 1.000 | 0.992 |
| 1 / 2 | 0.496 | 0.845 | 0.887 | +0.041 | 0.587 | 0.845 | −0.015 | 4.65 | 0.68 | 0.56 | 0.988 | 0.979 |
| 2 / 3 | 0.535 | 0.721 | 0.711 | −0.011 | 0.551 | 0.721 | −0.040 | 2.90 | 0.49 | 0.40 | 0.935 | 0.927 |
| 3 / 4 | 0.539 | 0.624 | 0.600 | −0.024 | 0.528 | 0.624 | −0.039 | 4.55 | 0.31 | 0.30 | 0.724 | 0.695 |

Chance = 0.500 throughout. [MEASURED, this run.]

**Reading, one line:** at every gap the emergent readout is **at chance**; a learned **linear** head is
well above and **tracks the substrate's own working-memory decay** with Δ (0.98→0.62 as the subject moves
further back); a **nonlinear** head never helps.

---

## 4. Per-probe localization

### P1 — LINEAR vs NONLINEAR (task probe 1 / H-B): **info is LINEAR. Hard-negative REJECTED.**
`Δ_nl = 0.000` at Δ=1 (both 0.977) and ≤|0.04| at every gap; the one `+0.041` (gap1) is a single
under-written seed (the two well-written seeds are `−0.016`, `+0.016`). The MLP has **14×** the linear
head's parameters and 250 fit samples and still ties it. → **The discriminating information is linearly
present; nonlinearity is not the bottleneck.** This is the single most important result: it forecloses the
*hard* fork. [MEASURED + guard-certified (§2 row 2).]

### P2 — ABSOLUTE vs RELATIVE / GAUGE (task probe 2 / H-C): **gauge is NOT the mechanism.**
Learned-linear on absolute `[cosθ,sinθ]` = **0.977**, gauge-fixed (subtract per-example circular mean) =
0.980, relative-to-anchor = 0.981 — **identical**: a learned linear head already absorbs any global
rotation, so the info is equally reachable with or without gauge-fixing. Decisively, gauge-fixing the
**fixed template** lifts it only **+0.019** (0.508→0.527, still chance); the per-example global phase ψ
does **not** predict the label (0.51–0.64 ≈ chance). → **The fixed template's failure is not a recoverable
global U(1) twist.** The remap from codeword→settled-attractor is a *general* linear map, not a gauge
rotation. This **overturns R6's leading H-C** (which the now-corrected smoke artifact, §1.3, had inflated).
[MEASURED + guard-certified (§2 row 3).]

### P3 — PER-BAND / MEAN-FIELD (task probe 3 / H-A): **partial dilution, but signal is in HIGH-variance modes.**
Order-parameter (DC/mean-field, 2 features) decodes **0.777** at Δ=1 vs per-site **0.977** — mean-field
averaging **dilutes ~0.20** but does *not* destroy the signal (it is *not* a pure fluctuation-mode code).
The learned discriminant's energy in the **bottom-half-variance** PCs is ≈0 (`u_lowvar_energy=0.004`), and
ablating the **top** 3 PCs collapses accuracy (0.95→0.69). → the signal lives in the **dominant / high-
variance** modes, so **H-A's specific "low-variance high-frequency cancellation" is REJECTED**; the
mean-field readout is merely *lossy* because it keeps only the single uniform mode. Actionable: the fix
must keep the **top few** coupling modes, not collapse to `R_0`. [MEASURED + guard-certified (§2 row 1).]

### P4 — EFFECTIVE DIMENSION (task probe 4 / H-D): **low-dimensional; H-D disfavored.**
Participation ratio of the learned discriminant ≈ **3–5 of 12** quadratures; accuracy-vs-sites saturates
by ~**3–4** readout sites (Δ=1: 1 site 0.55–0.78, 2 sites 0.80–0.98, plateau by 4). → the token signal is
carried by a **handful of directions**, not smeared across a high-dimensional reservoir. A wide projection
is **not** what buys the learned head's gain; it sizes the fix as **small**. [MEASURED.]

### P5 — SETTLE HELP-OR-HURT (task probe 5): **the settle COMPRESSES d′ (reservoir washout), reconciling settle-timecourse.**
At Δ=1 accuracy is essentially flat across the settle (pre-R 0.988 → post-R 0.977), but **d′ collapses
through the relaxation: 4.57 → 1.54** (per seed up to **6.4 → 1.6**). The clamped settle squashes a
sharply-separated drive imprint down toward the attractor manifold — high-d′ information at the *drive*
becoming low-d′ in the *reservoir*, the exact shape of `SETTLE-TIMECOURSE` (`38d8d39`, d′=10.85 at the L0
drive absent in the L1 reservoir, `HANDOFF_JUDGMENT_2026-07-06.md:249` line 7), reproduced here in-rig. It
still leaves a *linearly decodable* residue (why the learned head wins), but the settle is **not** adding
readout value — it **erodes margin**. At longer Δ the full-state advantage over R appears (Δ=4: fullPre
0.724 > post-R 0.624): the memory is richer in the hidden sites and partly lost by the settle + restriction
to R. [MEASURED + d′ guard-certified (§2 row 4).]

---

## 5. The bottleneck, LOCALIZED

The rolling-EP substrate **does** write a **linear, low-dimensional, high-variance-mode**, class-
discriminating pattern onto the settled readout sites (learned-linear 0.98 at Δ=1, decaying with Δ exactly
as working memory should). The physical/emergent readout misses it for **one** reason, now isolated against
all four alternatives:

> **It is the wrong linear map.** The emergent decode templates θ_R against the **input verb codeword**
> `c_v`; the T=0 settle transforms `c_v` into a *different* fixed-point pattern on R. That transformation is
> **not** nonlinear (P1: Δ_nl=0), **not** a global gauge rotation (P2: gauge-fix doesn't rescue), **not** a
> low-variance/high-frequency hide (P3: signal is in the top modes), and **not** high-dimensional (P4:
> PR≈4, saturates at ~4 sites). It is a plain **general linear remap**, which a learned linear head — the
> same first-harmonic family — recovers, and a codeword-pinned template cannot.

Ancillary, deployable finding (P5 + R6 §1.3): the deployed engine Mouth reads `last_phase_delta` =
magnitude-only `|Δθ|` (`phase_momentum.rs`, `LIVING_MIND_ARCHITECTURE_2026-07-06.md:2113`), one rung
**below** even the fixed template — it discards the ring's phase before any head sees it. Restoring the
`F1 = [cosθ, sinθ]` rung (`LIVING_MIND_ARCHITECTURE:2115`) is a prerequisite of *any* of the above.

---

## 6. The honest fork — stated and decided

| Fork | Difficulty | Evidence | Verdict |
|---|---|---|---|
| **linear-present, wrong map** | **EASY** (learn/align a linear head) | P1 Δ_nl=0, lin=0.98≫emg=0.51; P4 low-dim | **THIS ONE** |
| gauge-relative | MEDIUM (derivable: quotient U(1)) | P2 gauge-fix lift ≈0; ψ⊥label | **REJECTED** |
| nonlinear-genuine (real ceiling) | HARD (needs a computing Mouth) | P1 Δ_nl=0 at matched-or-generous capacity | **REJECTED** |

No hard ceiling. The fix is a *readout*-side change, cheap and physical.

---

## 7. Ranked implication — which readout candidate is the fix (R2/R6 taxonomy)

1. **Learned / Fisher-aligned linear head on `[cosθ_R, sinθ_R]`** — the direct fix. R6's predicted outcome
   (§4: "a small learned/gauge-fixed linear head, no hidden layer") and R2's matched-filter-with-a-
   non-diluting-decode (`READOUT_PHYSICS_2026-07-08.md:130,170`, *Promise: medium*, conditional on "a
   learned or Fisher-weighted decode rule that does not dilute" — exactly what P3 demands). **Expected
   gain: +0.47 at Δ=1 (0.51→0.98).** Hidden-layer-free, consistent with the kernel's order-parameter
   machinery.
2. **eigenVECTOR projection onto the coupling-derived (Fiedler) modes** — R2 candidate (d),
   `READOUT_PHYSICS:230,269-270` (*Promise: **high***). P3 shows the signal is in the **top few** modes and
   is diluted by collapsing to the single uniform mode; projecting onto the low-λ coupling eigenvectors is
   the *principled physical basis* for the learned linear map (and coincides with the WORLD_I manifold
   coordinate). Use it to keep the top modes and discard the DC-only collapse.
3. **basin-selection readout** — R2 candidate (e), `READOUT_PHYSICS:275,318` (*Promise: **highest***, most
   cancellation-immune): the settled state's discrete attractor label. P4's low effective dimension is
   consistent with a small basin tree; the honest caveat is basin *richness* at this toy scale is untested.
4. **Do NOT** invest in: a nonlinear/hidden-layer Mouth (P1 rejects H-B), a gauge-invariant matched filter
   as the *primary* fix (P2 rejects H-C — it does not rescue the template), or a wide high-dimensional
   projection (P4 rejects H-D). And restore phase first: the deployed magnitude-only Mouth is below the
   whole family (§5, R6 §1.3).

R2's cancellation theorem (`LIVING_MIND_ARCHITECTURE:2209-2241`) does **not** forbid this: it kills only the
*directed-routing/write* corner (info-ABSENT regime) and the naive global-average readout; a **passive,
symmetric, learned linear read** of an info-PRESENT settle is exactly the class it leaves standing
(R2, `READOUT_PHYSICS:83-92`).

---

## 8. Honest gaps / caveats

- **Toy scale.** N=28 oscillators, A=2 classes, numpy — not the engine. The *geometry* conclusion
  (linear-present, wrong map, low-dim, high-variance modes, settle compresses d′) is what transfers; the
  absolute accuracies do not. The next step is to port the **learned-linear-head** and **eigenVECTOR**
  readouts into the engine Mouth and re-measure on the info-PRESENT rolling task.
- **Regime dependence.** The phenomenon is sharp where the substrate actually writes the target (Δ=1: lin
  0.98). At Δ≥3 the substrate under-writes (lin 0.62–0.72); the readout verdict is unchanged but the margin
  shrinks — which is *working-memory decay*, a substrate property, not a readout property (P5).
- **Corrects R6 §1.2 / H-C.** The below-chance emergent number was an n=8 artifact (§1.3); H-C (gauge) is
  rejected by P2. R6's *top-line* (H-B/H-D out, linear alignment gap) stands; its leading *sub*-hypothesis
  does not.
- **`Δ_nl=+0.041` at Δ=2** is a single under-written seed, not robust nonlinearity — flagged, not hidden.
- This is a **diagnosis** (localization), not a pre-registered verdict; the two-sided metric guards (§2)
  are the certification, and every probe is deterministic and re-runnable.

---

## 9. Provenance (every row read on disk or produced by the committed script)

| Claim | Tier | Source |
|---|---|---|
| emergent + MLPHead both linear-on-first-harmonic; head has no hidden layer | DERIVED | `rolling_ep.py:242-248` vs `:423-444` |
| collect() faithful to score_heldout (my_emergent==deployed) | MEASURED | `readout_diagnosis.py:collect`; results JSON |
| smoke emergent 0.125 = 1/8 (n=8), well-sampled emergent at chance | MEASURED | `rolling_ep_results_smoke.json`; table §3 |
| P1 Δ_nl=0.000 at Δ=1 (linear present; H-B rejected) | MEASURED | `readout_diagnosis_results_gap0.json` `means.P1_*` |
| P2 gauge-fix lift +0.019, ψ⊥label (H-C rejected) | MEASURED | `..._gap0.json` `means.P2_*` |
| P3 order-param 0.777 vs per-site 0.977; u_lowvar≈0; top-PC ablation drops (H-A rejected) | MEASURED | `..._gap0.json` `seeds[*].P3_meanfield` |
| P4 PR≈4/12, saturates ~4 sites (H-D disfavored) | MEASURED | `..._gap0.json` `seeds[*].P4_effdim` |
| P5 d′ 4.57→1.54 through settle (reservoir washout) | MEASURED | `..._gap0.json` `seeds[*].P5_settle` |
| all four metric guards pass (two-sided) | MEASURED | `..._gap0.json` `precert` |
| cancellation theorem = write-side only; passive symmetric read allowed | DERIVED | `LIVING_MIND_ARCHITECTURE_2026-07-06.md:2209-2241`; `READOUT_PHYSICS_2026-07-08.md:83-92` |
| matched-filter/manifold readout (fix cand. 1), Promise medium | HYPOTHESIS | `READOUT_PHYSICS_2026-07-08.md:130,170` |
| eigenVECTOR-on-coupling-modes (fix cand. 2), Promise high | MEASURED-adjacent + HYPOTHESIS | `READOUT_PHYSICS_2026-07-08.md:230,269-270` |
| basin selection (fix cand. 3), Promise highest | HYPOTHESIS | `READOUT_PHYSICS_2026-07-08.md:275,318` |
| deployed Mouth = magnitude-only \|Δθ\|; F1=[cosθ,sinθ] rung | MEASURED / DESIGN | `LIVING_MIND_ARCHITECTURE_2026-07-06.md:2113,2115` |
| SETTLE-TIMECOURSE d′=10.85 at drive, absent in reservoir | MEASURED | `38d8d39`; `HANDOFF_JUDGMENT_2026-07-06.md:249` (line 7) |
| readout = Mouth = 2-layer MLP on last_phase_delta, indicted bottleneck | HYPOTHESIS | `LIVING_MIND_ARCHITECTURE_2026-07-06.md:130` |

*Rig imported at HEAD `e9b33aa`. Diagnosis script + result JSONs live in `experiments/ep_kuramoto/`.*
