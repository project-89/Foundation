# W2 DIAGNOSIS — WHY DOES THE SUBSTRATE NOT SEPARATE?

*Foundation empirical note, 2026-07-08 · W2-track (own new files, no lake, no git write). Probe:
`experiments/ep_kuramoto/w2_separation_diagnosis.py` (deterministic numpy `default_rng`, no raw
`hash()`; full battery 12.9 s, 3 seeds; results `w2_separation_diagnosis_results.json`). Every internal
citation was read on disk this session before being cited (INTEGRITY SCAR discipline); every number
below is produced by the run, not remembered.*

**Tiers (never rounded up):** PROVEN-KERNEL [Lean, blessed-three] · PROVEN-PAPER · DERIVED ·
MEASURED [this probe, seeded+deterministic] · CARRIED [frozen token / imported] · HYPOTHESIS · REFUTED.

---

## VERDICT (one line)

**W2 is MULTI-CAUSE, and its rank-1 cause is the INPUT MAP — the EASY fork.** Under the golden-ratio
hash the settled state carries **no** separable concept identity (held-out concept-decode `0.118` ≈
chance `0.125`); swap in a similarity-preserving distributed map (M-1) **on the same substrate** and
separation appears (`0.538`, ~4.3× chance). This is the flagged **single most consequential finding: W2
is, at rank 1, an INPUT problem, not a substrate problem.** Contraction (S2), operating-point (S3), and
capacity (S4) are all real but **subordinate** modifiers, quantified below.

> **The fork the Build phase inherits:** rank-1 **INPUT-MAP-BOUND** (fixable upstream) — but genuinely
> **MULTI-CAUSE**: the settle still compresses the drive imprint ~18× (CONTRACTION, real, second-order),
> separation needs the ORDERED phase (OPERATING-POINT), and added capacity only pays once the input
> carries meaning (CAPACITY, meaning-gated). **Build should test the M-1 similarity-preserving input map
> first**, in the ordered regime, reading as close to the drive as the architecture allows.

MEASURED (this probe, toy scale). The qualitative ranking is stable across 3 seeds; the magnitudes are
toy-scale and are **not** promoted to the real L0/L1 wire (see §7 Honest gaps).

---

## 1. The three theory tracks, synthesized

The task fed three convergent theory letters. Read together they make a **falsifiable prediction** that
this probe then tests:

- **B (bipartite/non-reciprocity → the cancellation theorem, W1).** Owns **dynamics**: directed routing
  cannot live inside `−∇H` (antisym × even = 0 on any graph). It is explicit that it **does not** own W2
  (`docs/READOUT_LEDGER_2026-07-08.md:92-93`, table row `:104`): "the invariant key is not *written into* the
  settled L1 state … orthogonal to whether the dynamics could carry an asymmetry." → **W2 is upstream of,
  and independent of, the cancellation.** So W2 is not a routing problem; it is a *representation* problem.
- **M (Mouth-as-lattice, W3).** Owns **decodability**: a *learned linear* head reads `0.979` where all
  forced readouts sit at the floor; nonlinearity contributes `Δ_nl≈0`. → **the readout must be FIT, not
  derived, and once fit it is not the bottleneck.** So if the info is present, a fair (trained-linear)
  probe finds it — which is exactly the ruler this probe uses, closing W3 by construction.
- **S2 (binding ⊥ separation).** Owns the **mechanism** of W2: the settle map `Φ: d ↦ y*(d)` has a
  drive-sensitivity `G = ‖(H_FF)⁻¹H_FS‖` (`docs/BINDING_VS_SEPARATION_2026-07-08.md` §2.2). Binding
  contracts (`λ_bind = −λ_min(H_FF)`); separation is the reciprocal `G ∝ 1/λ_min(H_FF)`. **Prediction:
  the settle is a compressor, `G<1`, and separation dies deepest in the over-bound regime** (§4 there
  reconstructs the toy `G≈0.34` vs L1 `G≈0.09`).

**Synthesis.** W1 excludes routing-dynamics as W2's cause; W3 hands us a fair ruler and says "if it's
present a trained-linear probe reads it"; S2 gives the settle-compressor mechanism and its knob
(`λ_min(H_FF)`). What none of the three fixes is **whether the meaning is even present at the drive** —
that is the M-1 gap (`V14_LANGUAGE_CAMPAIGN_2026-07-05.md:99,229`: golden hash ⇒ synonyms never
co-activate; synonym cos-gap `−0.006` vs MiniLM `+0.039`). **This probe puts the input map and the
settle-compressor on the same bench and asks which one W2 is bound by.**

---

## 2. Method (one paragraph) and the two-sided pre-cert (gated FIRST)

**Substrate** (self-contained, faithful to `rolling_ep.py:169-236`): the frozen-amplitude XY medium
`H=−Σ K_ij cos(θ_i−θ_j)`; input sites clamped (Dirichlet drive), free sites descend the *restricted*
energy (the binding atom, `Foundation/Rung0_Substrate/BindingRelaxation.lean:148`
`binding_unique_critical_of_strictMonoGrad`); `step=0.9/L` Gershgorin (`rolling_ep.py:197`). Input sites
split into **content** (carry the map) and **distractor** (per-input golden nuisance); free **readout**
sites are decoded. **Semantics:** `C=8` concepts as well-separated centroids on a sphere; each surface
token = centroid + jitter (paraphrases co-locate). **Two input maps:** the **golden-ratio hash**
(`rolling_ep.py:156-163`, meaning-destroying — depends on token id only) vs an **M-1 similarity-
preserving** random projection `R^d→phases` (nearby meaning ⇒ nearby clamp). **Ruler (scale-robust, per
the cos-overlap-dilution lesson):** *held-out concept-decode accuracy* — a ridge linear probe fit on the
settled state of **train** synonyms, scored on **disjoint test** synonyms across nuisance contexts (the
invariant-key test DG-FAILS ran, `062cd39`); secondary = binary held-out d′ (concept 0 vs 1),
directly comparable to DG's `d′≈1.0`. This is W3's verdict ("fit, not derived") built into the ruler.

**PRE-CERT (hard-gated before any scoring; the guard the program earned after four scale-sensitivity
bites — PPL-blindness, eigengap-closure, cos-overlap dilution, the n=8 below-chance artifact):** the
ruler must **DETECT** a planted concept signal that *generalizes across held-out synonyms* AND **REJECT**
a null of per-token-private codes with no cross-synonym structure (held-out generalization impossible).

| pre-cert | planted (DETECT) | null (REJECT) | gate |
|---|---|---|---|
| held-out decode | acc `0.776` (≥ chance+0.25) · d′ `3.67` | acc `0.068` (\|·−0.125\|<0.08) · d′-floor `0.481` | **PASS** |

The single held-out Fisher direction has a nonzero small-sample **d′ floor `0.48`** — recorded, and
golden's d′ is interpreted against it (not against 0). Battery aborts on any gate fail (UNCERTIFIED).

---

## 3. S1 — THE INPUT MAP (the headline): W2 is rank-1 an INPUT problem

Same substrate, same operating point (`g=0.5`), two maps. Held-out concept-decode (chance `0.125`):

| map | held-out acc | held-out d′ | drive synonym cos-gap | reading |
|---|---|---|---|---|
| **golden-ratio hash** | **0.118** (≈ chance) | 0.31 (≈ d′-floor 0.48) | **−0.056** (no meaning at drive) | separation ABSENT |
| **M-1 similarity-preserving** | **0.538** (~4.3× chance) | 0.52 | **+0.178** (meaning enters) | separation PRESENT |

Per seed the golden map is pinned at chance (`0.073 / 0.130 / 0.151`) while the M-1 map clears it every
seed (`0.714 / 0.344 / 0.557`). The **drive-level cos-gap directly reproduces V14 qualitatively**
(`−0.056` golden vs `+0.178` M-1 ≈ the `−0.006` vs `+0.039` frozen figure) — the golden hash literally
does not co-activate synonyms; the M-1 map does.

**This localizes the DG-FAILS `d′≈1.0` wall to the INPUT.** The real system fed the golden hash
(`rolling_ep.py:160`), so there was **no separable meaning for the settle to preserve** — DG's supervised
upper bound found nothing at L1 because nothing invariant was ever written in, not (only) because the
settle destroyed it. Swap the wire and the same substrate separates. **W2 is, at rank 1, an input problem,
not a substrate problem** (the task's flagged most-consequential outcome). MEASURED.

---

## 4. S2 — CONTRACTION: real second-order attenuator, does NOT annihilate

With the M-1 map (meaning present at the drive), measure separation on the free reservoir vs settle
depth, at three operating points. `drive d′` = decode from the content-clamp phases themselves (the
`d′=10.85` analog, `READOUT_LEDGER:158`); `G_emp = free_d′_converged / drive_d′` = the empirical
compression.

| operating point | drive d′ | free d′ @conv | **G_emp** | λ_min(H_FF) | conv acc |
|---|---|---|---|---|---|
| under (g=0.2) | 7.42 | 0.39 | **0.053** | 0.66 | 0.333 |
| edge (g=0.5) | 7.42 | 0.41 | **0.056** | 1.66 | 0.368 |
| stiff (g=5.0) | 7.42 | 0.43 | **0.058** | 16.6 | 0.385 |

**The settle IS a compressor — `G_emp ≈ 0.05` (~18× compression) — confirming BINDING_VS_SEPARATION §2/§4
empirically.** The drive carries d′≈7.4; the free reservoir converges to ~0.05× of it. This is the
settle-timecourse signature ("info at the drive, attenuated in the reservoir") reproduced from first
principles on a clean bench.

**But contraction does NOT annihilate**: because the M-1 drive signal is strong, the ~18×-compressed
residual **still clears chance** (S1: `0.538`; S2 conv acc `0.33–0.39`). This is the honest reconciliation
of the two frozen data points the task demanded:

- **Toy survived** (`readout_diagnosis` pre 1.000 → post 0.992; d′ 4.57→1.54, `G≈0.34`): strong drive,
  residual above the linear-decodability knee.
- **L1 died** (DG-FAILS d′≈1.0): the L1 drive was the **golden hash** — the `d′` "at the drive" was a
  supervised read of a *token-private* code, so nothing invariant survived to the reservoir regardless
  of `G`. My probe shows the missing middle: **meaning + strong drive + 18× contraction = a chance-
  clearing residual**; the killer at L1 was the *input map* removing the invariant, not contraction alone.

Two honest sub-findings that sharpen (not contradict) the S2 track:
1. **Depth curve is convergence, not monotone decay.** Free-reservoir separation sits at chance for
   depths 0–16 and jumps to its fixed-point value only at convergence (seed0 edge: `0.12→…→0.16→0.583`).
   The settle does not *progressively erase*; it converges to a fixed point whose separation is `G≈0.05×`
   the drive. "The settle is the destroyer" is true as `G<1` (compression), **false** as monotone
   depth-decay — a useful correction.
2. **`G_emp` does not track `λ_min(H_FF)`, and the linear Hessian gain over-predicts it.** As g rises,
   `λ_min` sweeps `0.66→16.6` but `G_emp` barely moves (`0.053→0.058`); and the linear content→readout
   gain `‖(H_FF)⁻¹H_FS‖_{R,C} ≈ 0.98` is ~18× **larger** than the nuisance-invariant semantic `G_emp≈0.05`.
   Reading: the settle preserves generic drive-sensitivity but **scrambles the specific semantic,
   context-invariant direction ~18× harder than the worst-case linear bound** — a measured "the medium
   scrambles the phases" (GAUGE-FAILS flavor, `f28eb39`), on top of pure contraction. MEASURED.

---

## 5. S3 — OPERATING POINT: the ORDERED phase is required; the optimum is NOT the marginal edge

An all-to-all random graph has **no clean BKT critical point**, so a genuine disordered→critical→ordered
`K`-sweep with a `2/π` comparison is **not available at this scale** (it needs a 2D XY lattice + finite-
size scaling — stated as an open, not faked). What the graph *does* give cleanly is the two **phases**:
ferromagnetic base ⇒ the free reservoir orders (`r≈0.999`); frustrated base ⇒ glassy (`r≈0.41`, and the
clamped-fixed-point Hessian is a **saddle**, `λ_min<0` — the binding-doc §2.1 "basin-jump" regime).

| phase (M-1 map) | order param r | λ_min(H_FF) | best held-out acc | reading |
|---|---|---|---|---|
| **ordered** (ferro) | 0.999 | +0.3 → +16.8 (g↑) | **0.61** (~4.9× chance) | separation lives here |
| **disordered** (frustrated) | 0.41 | **−0.3 → −8.7** (saddle) | **0.20** (~1.6× chance) | separation nearly gone |

Within the **ordered** phase, separation is **monotone-increasing in coupling and saturates deep in the
stiff regime** (seed0: `0.60→0.75` as g:0.1→5, plateau by g≈2; g\*≈3.3 mean, `λ_min≈10`). So:

**The separation-optimal operating point is DEEP ORDERED / STIFF, NOT the marginal edge `λ_min→0`.** This
**does not confirm** the S2-track's Edge-Law-from-computation optimum (separation peaks at marginality)
at this scale — here separation is *best where binding is stiffest*. Honest reconciliation, not a
refutation of the algebra: the binding-doc `G→0` over-binding cost assumes a *shared ambient field*
collapsing distinct drives onto one consensus; here every input's content clamp differs, so the
"consensus" the free sites reach **is** the input-specific imprint, and stiffer coupling *cleans* that
imprint (suppresses the nuisance/context noise faster) — the noise-suppression benefit dominates the
consensus-collapse cost at this scale. The edge-optimum may still hold in the shared-ambient / bulk limit
the doc analyzes; **this probe simply did not find it, and says so.** It is emphatically **not** `2/π`:
the ordered branch has `r≈1` (deep ordered) at every tested g, far above any transition. MEASURED + honest
scope note.

---

## 6. S4 — CAPACITY: meaning-gated, and even then fragile

Replicate the growth lever (add `N_extra=12` free hidden DOF, random-wired) under both maps; Δacc =
grown − baseline (held-out):

| map | baseline → grown (per seed) | Δacc (per seed) | Δacc mean |
|---|---|---|---|
| **golden** | 0.073→0.094 · 0.130→0.151 · 0.151→0.104 | +0.021 · +0.021 · −0.047 | **−0.002** (≈0) |
| **M-1 simprep** | 0.714→0.589 · 0.344→0.594 · 0.557→0.568 | −0.125 · +0.250 · +0.010 | **+0.045** |

**Capacity does nothing for a meaning-blind input** (golden Δ ≈ 0 every seed — you cannot manufacture an
invariant from a hash that destroyed it) and gives a **variable, mean-positive** effect once meaning is
present (M-1 Δ = −0.125 … +0.250). → **capacity is MEANING-GATED and subordinate to S1**: it is a
second-order amplifier that only pays after the input carries meaning, and even then its benefit is
**seed-fragile** (one seed *hurt* an already-good readout). This refines the historical
`GROWTH-HELPS-BUT-DOF-ONLY` (`31d108c`, +0.125 held-out, capacity-not-placement): **capacity-not-placement
AND meaning-gated AND fragile.** Growth is not a route around a meaning-blind wire. MEASURED.

---

## 7. Synthesis — W2 LOCALIZED, ranked, with the fork

| rank | suspect | verdict | decisive number | fork label |
|---|---|---|---|---|
| **1** | **S1 INPUT MAP** | **BINDING** | golden 0.118 ≈ chance vs M-1 0.538 (Δ=**+0.420**); cos-gap −0.056 vs +0.178 | **INPUT-MAP-BOUND (easy)** |
| 2 | S2 CONTRACTION | real, non-fatal | G_emp ≈ **0.05** (~18× compress) but residual clears chance | CONTRACTION (second-order) |
| 3 | S3 OPERATING POINT | phase-gated | ordered 0.61 vs disordered 0.20; optimum stiff, **not** edge, **not** 2/π | OPERATING-POINT (retunable: pick ORDERED) |
| 4 | S4 CAPACITY | meaning-gated | golden Δ≈0 vs M-1 Δ=+0.045 (fragile) | CAPACITY (subordinate to S1) |

**The mechanism, end to end.** Meaning must (a) **enter** through a similarity-preserving map — the
golden hash makes W2 unwinnable in principle (S1, rank-1); then it must (b) **survive** an ~18×
settle contraction — which it does if the drive is strong (S2), (c) in the **ordered** phase (S3), and
(d) more capacity helps only after (a) (S4). **W1 (routing) and W3 (decodability) are not W2's cause** —
consistent with track-B's own scope note and track-M's "fit-not-derived" ruler, both honored here.

**The honest fork stated as the task requires:** **MULTI-CAUSE, rank-1 INPUT-MAP-BOUND (the easy fork).**
Not purely input-map (contraction and phase are real), not contraction-bound (the residual clears chance
once meaning is present), not operating-point-bound (retunable — just stay ordered), not capacity-bound
(capacity is a gated amplifier, not the wall).

### The intervention Build should test (rank-ordered)

1. **Replace the golden-ratio hash with the M-1 similarity-preserving distributed input map**
   (`V14:99` SPEC/OPEN). This is the rank-1, upstream, easy fix; expect held-out concept separation to
   go from chance to ~4–6× chance on the *same* substrate. **Falsifier:** if a real M-1 wire (e.g. a
   frozen sentence-embedding → phase projection) does **not** lift L1 held-out concept-decode above
   chance, W2 is *not* input-map-bound at L1 and the diagnosis is wrong — run this control first.
2. **Operate in the ordered regime** (stiff coupling), not at the marginal edge — S3 says stiffer is
   cleaner here.
3. **Read as close to the drive as the architecture allows** to dodge the ~18× contraction — this is
   precisely the READOUT_LEDGER's sharpest open question ("key on L0's manifold **upstream** of the
   settle", `READOUT_LEDGER §3`). Contraction is the reason a downstream L1 read is 18× harder than an
   upstream one.
4. **Only then add capacity** (growth) as a second-order amplifier — it is inert until (1) holds.

---

## 8. Honest gaps (what this does NOT show)

- **Toy scale, synthetic meaning.** `C=8`, `N≈34`, sphere-centroid concepts with linear-ish M-1 map.
  This demonstrates the *mechanism* (golden destroys / M-1 preserves; settle compresses; ordered
  required; capacity meaning-gated). It does **not** measure the real L0/L1 wire, and the magnitudes are
  not promoted. The rank-1 claim is a *directional* result (stable across 3 seeds), to be confirmed by
  intervention #1's falsifier on the real substrate.
- **No BKT / 2/π test.** The all-to-all random graph has no critical point; S3 gives ordered-vs-disordered
  phases, not a critical `K`-sweep. Whether the separation-optimal `K` extrapolates to `2/π`
  (`R0Interval.lean:254`, `R₀(2/π)∈(0.3031,0.3033)`) under finite-size scaling on a 2D XY lattice is
  **untested here** and left as the honest S3 open (the binding-doc §3.2 measurable content).
- **The M-1 map here is a fixed random projection, not a learned/pretrained semantic encoder.** It
  preserves the *planted* geometry by construction; a real semantic map's fidelity is an empirical
  unknown (that is intervention #1's whole point).
- **Contraction's semantic-vs-linear gap (G_emp 0.05 vs Hessian 0.98) is measured, not derived.** Why the
  nuisance-invariant semantic direction contracts ~18× harder than the linear worst case is a real,
  unexplained residual — a candidate follow-up (it is the "medium scrambles the phases" quantified).
- **Kernel status.** Nothing here is Lean-blessed; the cited kernel nodes (`BindingRelaxation.lean:148`,
  `FiniteTempEP.lean:206` `finiteTempEP` — general `u`, no cosine, the architecture-agnostic anchor,
  verified on disk this session) frame the substrate; the diagnosis is **MEASURED**.

---

*Provenance. Probe + results own new files under `experiments/ep_kuramoto/`. Frozen-token citations
(`062cd39` DG-FAILS, `38d8d39` settle-timecourse, `31d108c` growth-DOF) carried from `STATE.md` /
`READOUT_LEDGER_2026-07-08.md`, not re-run. Docs read on disk this session: `READOUT_LEDGER_2026-07-08.md`,
`BINDING_VS_SEPARATION_2026-07-08.md`, `V14_LANGUAGE_CAMPAIGN_2026-07-05.md:99,229`,
`LIVING_MIND_ARCHITECTURE_2026-07-06.md:2938-2939`, `STATE.md`. Code read: `rolling_ep.py:63,156-236`,
`deep_substrate.py:302-323` (the scale-robust eigvec-recovery ruler idiom this probe's ruler mirrors),
`readout_diagnosis.py:19-22,258-281`. Lean line-existence verified this session:
`Foundation/Rung0_Substrate/BindingRelaxation.lean:148`, `.../FiniteTempEP.lean:206`,
`.../R0Interval.lean:254`.*
