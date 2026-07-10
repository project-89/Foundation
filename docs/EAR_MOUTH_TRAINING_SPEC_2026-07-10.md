# EAR+MOUTH TRAINING RIG — DESIGN SPEC (2026-07-10)

**Status: SPEC ONLY. Nothing below has been built or run.** This document is the sole output of a design
pass. It fixes the task, the pipeline, the control battery, the frozen both-way tokens, the symmetric
selection protocol, and the reuse map, so a build agent can implement the rig without re-deriving any of
these decisions. Every claim below is labeled PROVEN-KERNEL / DERIVED / CARRIED / HYPOTHESIS / DESIGN-CHOICE
per house discipline; nothing here is asserted at a higher tier than what was actually read on disk.

**Why this rig.** No prior experiment in this program fixed all five pipeline stages (ear, channel, settle
depth, mouth, training rule) at once and pitted the result against a control battery that could actually
kill it. Wave-1 (2026-07-09/10) adjudicated each stage in isolation — STILL-RISING (settle constructs
decodable structure, still rising at the deepest sampled depth), CHANNELS-EQUIVALENT (the golden-hash input
MAP is the killer, not the channel), MOUTH-INERT (the *deployed* mouth reads a magnitude-only,
phase-blind scalar — `last_phase_delta` = |Δθ| — and is chance in every arm including mouth-off),
READOUT-LEARNED-LINEAR-CEILING (no physically-forced readout matches the trained-linear ceiling; the
nonlinearity gap is zero), BINDING-SURVIVES-RESERVOIR (structure buys the joint-relaxation property under a
matched-capacity reservoir null, the program's first clean positive). None of these five findings has ever
been tested *together*, on one substrate, one training rule, one held-out task. This rig is that test.

---

## 0. READ RECEIPTS — what the certified law actually licenses (verified on disk this session)

### 0.1 `Foundation/Rung0_Substrate/FiniteTempEP.lean` (`finiteTempEP` at `:206`)

**PROVEN-KERNEL, exact, finite ensemble.** For an arbitrary finite inhabited config type `ι`, an arbitrary
energy `u : ℝ → ι → ℝ` differentiable in the trained parameter `K` (hypothesis `hu`, the *only* real
hypothesis), and any `K`-independent loss `L : ι → ℝ`:

```
∂_K ⟨L⟩_free  =  −(∂_λ)|₀ ⟨∂_K u⟩_{u−λL}
```

— the K-gradient of the expected loss under the free Gibbs ensemble equals the negated nudge-response of
the thermal average of `∂_K u`. This is proven by composing two independently-proven faces
(`gibbsTilt_hasDerivAt`, `gibbsLossGrad_hasDerivAt`) via covariance symmetry (`gibbsCov_symm`) — pure
algebra once both derivative identities are in hand. No sorry, no small-λ approximation: it is a genuine
derivative identity, so the two-phase finite-nudge estimator is exact **in the λ→0 limit by definition**.

**CARRIED, NOT proven here** (file docstring `:47-53`, verified verbatim):
- **Zero-temperature EP** (the Scellier–Bengio envelope-theorem form, a settled-minimum statement) is the
  `β→∞` limit of this statement. It is **carried physics**, not re-derived. Every T=0 relaxation-to-a-fixed-
  point rig in this program (rolling_ep, w2_intervention, end_to_end, and this rig) is implicitly working in
  this carried limit, not the literal finite-`β` Gibbs-ensemble statement — **except** where a genuinely
  finite `ι` is used, which happens exactly once in the existing corpus: the Mouth's output alphabet (§0.2).
- **The continuum/Langevin version** (Gibbs measure on `T^N`, stochastic settling) — carried, not proven.
- **GAP 3 of the EP ledger** (free-phase convergence to an isolated minimum) is untouched: `finiteTempEP`
  takes the settled Gibbs state as given by hypothesis. Nothing in this file depends on fixed-point
  nondegeneracy or uniqueness — but nothing in this file *proves* it either.

### 0.2 `Foundation/Rung0_Substrate/Mouth.lean` — the readout-layer instantiation

**PROVEN-KERNEL** (`mouthCouplingEP` `:74`, `mouth_bond_hasDerivAt` `:86`, `mouthCouplingEP_affine` `:97`):
a single output bond `J` entering the joint energy **affinely** (`u J c = u₀ c + (J−J₀)·w c`) is EP-trainable
with `hu` auto-discharged, `∂_J u = w`. This is the exact object `end_to_end.py`'s `ep_grad_closed` /
`mouth_lattice.py` already implement: `ι := JointCfg` is instantiated as the **finite output-class alphabet**
(the `A` next-token classes), the Gibbs distribution is `softmax(β·u)` over those `A` classes, and the mouth
weights `(wc, ws, b)` enter `u` affinely. **This is the one place in the whole existing corpus where the
literal finite-`ι` `finiteTempEP` theorem is invoked exactly as stated, not just its T=0 carried limit** —
confirmed by the gradcheck in `end_to_end.py` (`fd_residual` ≈ 1.7e-11 against a 5-point finite difference,
`ep_toy_results.json`/`end_to_end_results_smoke.json`).

Also proven, **T3, static leg only**: the WTA (winner-take-all) output layer is a bona-fide gradient system
(`wta_hess_det`, `wta_clean_winner_iff`, `wta_energy_gap`, `wta_nowinner_det`) — pure `ring`-algebra on the
2-output Hessian. **HONEST SCOPE** (file `:43-48`, `:127-134`): this proves the winner basin *exists and is
deepest* under the margin condition `h₁h₂ < g(h₁−h₂)`; it does **not** prove the settle *reaches* that basin
— that is the OPEN Flow/GAP-3 trajectory question, deliberately not claimed. **This rig does not use a WTA
output layer** (it uses the affine linear mouth of `mouthCouplingEP_affine`, matching `end_to_end.py`), so
T3 is read-and-noted, not load-bearing here.

**HONEST SCOPE** (Mouth.lean `:19-27`, verified): the EP-cleanliness result is **free at the Gibbs-average
level** for a single bond — it is **not** a proof the mouth trains end-to-end for free. Both the magnitude
`J` and the phase-offset `δ` are EP-trainable (the δ-outside-EP claim was REFUTED, `cc2df87`, ERRATA E5) —
**directly relevant**: it licenses treating a *phase* parameter (not just a magnitude) as an EP-trainable
coupling, which is exactly what the EAR's reference-phase `φ` needs (§0.3). The carried caveat shared by `J`
and `δ`: the two-phase estimator's validity rides the OPEN GAP-3 trajectory question.

### 0.3 `Foundation/Rung0_Substrate/Zeeman.lean` — the ear channel (THE load-bearing file for this rig)

**PROVEN-KERNEL**, four results, all verified on disk:

1. **`zeemanEnergy_bddBelow` (`:78`)**: `E_in(θ) = −Σᵢ hᵢ·cos(θᵢ−φᵢ) ≥ −Σᵢ|hᵢ|`. This is the step the
   engine's deployed ω-tilt (`organism.rs:272`, `−Σωᵢθᵢ`) **cannot take** — a linear-in-angle energy is
   unbounded below on the cover (no `abs_id_le_one`), so `kuramoto_bddBelow` fails for it and no Gibbs
   equilibrium exists. The phase-clamp energy is periodic and bounded below by construction.
2. **`drivenEnergy_bddBelow` (`:107`)**: `kuramotoEnergy K θ + zeemanEnergy h φ θ ≥ −Σ|Kᵢⱼ| − Σ|hᵢ|`. **This
   is the theorem that licenses this rig's SETTLE architecture** (§2.3): the substrate's own bonds plus a
   per-site Zeeman drive stay bounded below as ONE energy, so the LaSalle/Gibbs machinery that grounds
   `finiteTempEP` transfers to the *combined, driven* system.
3. **`zeeman_hasGradientAt` (`:129`)**: `(∇E_in)ₖ = hₖ·sin(θₖ−φₖ)` — a **diagonal** per-site force (site `k`'s
   force depends only on its own phase and its own clamped reference). This is what makes the Zeeman ear a
   soft-coupling channel, architecturally distinct from a hard Dirichlet clamp (§2.1).
4. **`zeemanEarMagEP`/`zeeman_ear_mag_hasDerivAt` (`:170`/`:159`)** and **`zeemanEarPhaseEP`/
   `zeeman_ear_phase_hasDerivAt` (`:197`/`:183`)**: BOTH the field strength `hᵢ` (affine discharge,
   `∂_h u = w = cos(θᵢ−φᵢ)`) and the reference phase `φᵢ` (through-cosine discharge, `∂_φ u = hᵢ·sin(θᵢ−φᵢ)`,
   the "quadrature torque") are EP-trainable by the identical `finiteTempEP` identity, mirroring the Mouth's
   `J`/`δ` pattern exactly. **This licenses training BOTH ear parameters by the same two-settle contrast
   that trains the mouth.**

**HONEST SCOPE, verified against the file (`:40-45`)**: "the phase-clamp's `H_FS` is a state-dependent
DIAGONAL, not the ω-tilt's pristine `H_FS = I`, so soft-mode driving is 'automatic' only in the combined
`(h,φ)` sense and uniform only near the deep-locked operating point." This is a *soft-mode-driving* caveat
about the engine's routing question, not a caveat on EP-trainability — it does not weaken anything this rig
needs.

**Tier-honesty note carried into §2.2 below**: `zeemanEarMagEP`/`zeemanEarPhaseEP` are proven for a
**single** bond/parameter's `hu` discharge at a fixed background. Training `V×N_E` simultaneous `(h,φ)` pairs
by finite-difference two-settle contrast is the same **standard-practice, no-new-theorem** extension that
`rolling_ep.py`'s `ep_contrast` already applies to 175 simultaneous `K`-bond parameters (see §4 disclosed
deviations) — consistent with existing corpus practice, not a new risk, but not itself a kernel node.

### 0.4 The single biggest design consequence of §0.1–0.3

**The existing vehicle (`w2_intervention.Substrate`, `end_to_end.Substrate`, `rolling_ep.Substrate`) encodes
the input by a HARD DIRICHLET CLAMP**: `theta[S] = clamp_val; grad[S] = 0`. This is **not** the object
Zeeman.lean proves EP-clean. Zeeman.lean's ear is a **soft coupling** — a FREE oscillator pulled toward a
clamped *reference* by a tunable `(h, φ)` bond, with the free oscillator's own phase still obeying the full
gradient flow (`zeeman_hasGradientAt` gives a nonzero force on the free site, not a zeroed one). A hard
Dirichlet clamp is the `h→∞` degenerate limit of this, and critically: **you cannot EP-train `h` or `φ` of a
site whose gradient is zeroed by construction** — the ear parameters would have zero effect on the settled
free-site trajectory by definition of "clamped." So to genuinely test EAR-LEARNS under the certified law,
**this rig's SETTLE stage must be new code**: no `S`/clamp split; ear sites are FREE and softly driven. This
is disclosed as **Deviation D1** (§4) — it is a necessary consequence of matching the rig to what Zeeman.lean
actually proves, not an arbitrary choice, and it is buildable cheaply (§2.3, §6).

---

## 1. TASK — reuse `rolling_ep.Grammar`, unchanged

**Reuse, not reinvent.** `experiments/ep_kuramoto/rolling_ep.py`'s `Grammar` class (`:87-150`) is already
the smallest token-sequence task with genuine long-range structure in the corpus, already has a working
oracle and an exact-gradient (BPTT) ceiling, and is already cheap (measured: `rolling_ep` smoke completes in
well under a second; `readout_candidates.py`'s own per-cell timing on a nearly-identical substrate was
1.8s/cell). **Import it read-only** (`Grammar`, `Encoder` machinery is superseded per §2.1 but the
`make_stream`/`oracle_score_from_state` logic is not).

**The grammar** (vocabulary layout, verbatim from `rolling_ep.py:74-85`):
```
SUBJ_a : a in 0..A-1   sets agreement feature a         -> ids [0, A)
VERB_a : a in 0..A-1   correct continuation matches a    -> ids [A, 2A)
CUE                    signals "verb comes next"          -> id   2A
DIST_d : d in 0..D-1   distractors, carry NO agreement   -> ids [2A+1, 2A+1+D)
```
A block is `SUBJ_a, (gap × DIST), CUE, VERB_a`. The correct next token after `CUE` is `VERB_a`, where `a`
was set `gap+1 = Δ` steps back. **This is why it is not unigram-solvable**: `CUE` is a single fixed token id
for every occurrence; its correct continuation varies with which `SUBJ_a` occurred `Δ` steps earlier, which
is invisible to any predictor conditioned only on the current token (or any fixed context window shorter
than `Δ`). A table `P(next | current token)` fit on the train stream and scored at `CUE` positions is
therefore **exactly at chance** (`1/A`, since `a ~ Uniform(A)` in the grammar) — this *is* the unigram-cache
control (§3.2), and it is provably unbeatable by construction unless the predictor carries state across the
gap.

**Recommended sizing** (DESIGN-CHOICE, sized for cheapness + margin headroom, not frozen until the build-time
pilot in §5):
- `A = 4` (chance = 0.25 — enough headroom for `k·quantum` margins without needing huge held-out counts),
  `D = 6`, `gap = 2` (`Δ = 3`: genuinely long-range — 3 steps is well beyond any single-step Markov memory —
  but still cheap). `V = 2·4+1+6 = 15`, inside the requested 12–24 range.
- Optional diagnostic-only extension (not gating): sweep `gap ∈ {1, 2, 4}` exactly as `rolling_ep`'s own
  `gap_sweep` convention, to see whether EAR-LEARNS/MOUTH-TRAINS margins shrink with dependency length — not
  required for the headline verdict, cheap to add since it reuses the same generator.

**(a) Not unigram-solvable**: proven above by construction; empirically confirmed in-rig by scoring the
unigram-cache control (§3.2) and requiring it to sit within `MARGIN_CHANCE` of `1/A`, exactly mirroring
`rolling_ep.metric_precert`'s own "iid-null subject-recall oracle must read at baseline" gate.

**(b) Oracle/attention upper bound exists**: TWO ceilings, both already implemented and reused read-only:
- `rolling_ep.oracle_score_from_state` (`:494-509`) — a subject-recall oracle that reads the true `SUBJ_a`
  token from the stream state directly (no substrate): reads **1.0** on the real grammar, chance on the
  `iid_null` grammar variant. This is the information-theoretic ceiling (does the *dependency itself* exist
  and is it recoverable in principle).
- `rolling_ep.train_bptt` (`:329-391`) — exact backprop-through-time on the SAME unrolled settle-and-carry
  loop, the "honest ceiling" for what *this specific architecture* (medium + carry, no attention) can reach
  under exact gradients. `rolling_ep.py`'s own build-time note (`:569-580`) records this ceiling at ~0.5–0.95
  depending on config, i.e. informative but architecture-limited — exactly the comparator this rig's
  EP-trained arms should be judged against for architectural informativeness (the `informative` gate,
  mirroring `rolling_ep.adjudicate`'s `(means["bptt"] − chance) >= 0.35` gate verbatim).

**(c) Cheap (<90 min)**: grounded empirically, not asserted — see §6.

---

## 2. THE FULL PIPELINE — all five stages fixed

### 2.1 EAR — three variants, matched capacity, symmetrically selected (DESIGN-CHOICE, licensed by §0.3/§0.4)

No token-input site is hard-clamped (Deviation D1, §0.4/§4). Each token `tok` instead sets a per-site Zeeman
drive `(h(tok), φ(tok))` on a designated **ear subset** `E ⊂ [N]` of the substrate's free oscillators
(`|E| = N_E`, sized identically to the old `N_S` in the corpus's existing convention — e.g. `N_E=6`). Three
ear maps, **matched in DOF where the axis under test allows** (frozen vs. learned is exactly the DOF
asymmetry under test, so DOF-matching applies only *within* the two frozen arms and is reported, not forced,
for the learned arm — same discipline as `w2_intervention`'s `matched_capacity_ok` assertion, applied to the
axis it's actually testing):

- **EAR-HASH** (anchor/control, mirrors the deployed engine defect #2, STATE.md): `φᵢ(tok) =
  wrap(2π·frac((tok+1)(i+1)·φ_golden))` (golden-ratio hash, `rolling_ep.Encoder`'s exact formula, frozen,
  zero trained params), `hᵢ(tok) = h₀` constant for all `i, tok`. Meaning-blind by construction: `SUBJ_a` and
  `VERB_a` of the *same* class `a` get uncorrelated reference phases.
- **EAR-M1** (frozen, similarity-preserving control, mirrors `w2_intervention.make_maps["m1"]`): each of the
  `A` agreement classes gets a fixed random unit "meaning" vector `m_a ∈ R^d` (drawn once, frozen); `SUBJ_a`
  and `VERB_a` both derive their reference phase from `wrap(gain · (P m_a)_i)` for a fixed random dense
  projection `P` (frozen, matched shape to the learned ear's `W_in`, zero trained params); `CUE` and
  `DIST_d` get private frozen random vectors (no class). `hᵢ = h₀` constant, as EAR-HASH. This isolates
  whether *class-consistent* (not token-id-consistent) coding helps **without any training at all** — the
  frozen-similarity-map question, mirrored from the already-adjudicated W2 program (`W2-STANDS`,
  `4412682`), now asked of a genuinely sequential task instead of an isolated-classification one.
- **EAR-LEARNED** (the object under test): `hᵢ(tok)` and `φᵢ(tok)` are free parameters — a `V×N_E` magnitude
  matrix `H` and a `V×N_E` phase matrix `Φ` (or a low-rank factorization, build-time choice, DOF disclosed
  either way), trained by the two-settle EP contrast (§2.5) via `zeemanEarMagEP`/`zeemanEarPhaseEP`.

All three ears feed the **same** substrate physics (§2.3) and the **same** mouth (§2.4); only the map
`tok → (h, φ)` differs. This isolates the ear question exactly the way `w2_intervention` isolated the input
map from the settle physics.

### 2.2 CHANNEL — Zeeman phase-clamp, forced by EP-legality, not a free choice

**Channel = the phase-clamp of §0.3, not the engine's deployed ω-tilt natural-frequency injection.** This is
not a free design parameter: `zeemanEnergy_bddBelow` (§0.3.1) is the *only* channel in the certified law with
a bounded-below energy, hence the only one with a Gibbs equilibrium for `finiteTempEP` to differentiate.
CHANNELS-EQUIVALENT (wave-1, STATE.md) found that the ω-tilt transmits *information* about as well as the
clamp at fair gain (0.736 vs 0.742) — but that measured **information throughput**, not **EP-legality of the
learning rule**, and STATE.md's own "Standing Engineering Defects" §1 explicitly re-scopes the ω-tilt gap as
"an EP-LEGALITY-of-LEARNING formality" still unresolved. Since this rig's entire point is testing whether the
certified two-settle rule *trains* an ear and a mouth, the channel choice is forced to the clamp. Porting the
result to the live engine (which still uses ω) is out of scope for this rig and already flagged as
STATE.md NEXT ACTIONS #2 ("clamp-channel engine port").

### 2.3 SETTLE — free (no hard clamp) relaxation under the combined energy, read at a certified deep depth

**Energy** (new code, licensed by `drivenEnergy_bddBelow`, Zeeman.lean `:107`):
```
H(θ) = −Σ_{i,j free} K_ij·cos(θ_i − θ_j)      [kuramotoEnergy, Kuramoto.lean, PROVEN-KERNEL]
       + Σ_{i in E} h_i(tok)·cos(θ_i − φ_i(tok))   [zeemanEnergy targeting ear sites only, PROVEN-KERNEL]
```
All `N = N_E + N_R + N_H` oscillators are free; gradient descent (Gershgorin step size, exactly the
`step_size` idiom used identically in `w2_intervention.Substrate`/`rolling_ep.Substrate`/
`end_to_end.Substrate`) to a T=0 fixed point `θ*`. The `E-E` bond block, zeroed in the existing clamp-based
`Substrate` classes ("input-input bonds carry no gradient" — true only because those sites *were* clamped),
must be **un-zeroed** here since ear sites are now free (a concrete, disclosed departure from the reused
`Substrate.__init__` convention, §4 D2). Persist `θ*` across steps as the carry (the "medium=memory-not-wire"
convention already used identically in `rolling_ep`'s rolling loop) — no attention, no context window; the
medium's own state plus its bonds are the only carriers of the past, exactly as `rolling_ep.py`'s docstring
states (`:9-18`).

**Read depth, justified by STILL-RISING (`depth_resolved_decode.py`, verified on disk):** the frozen
depth-resolved-decode verdict measured decode rising **monotonically** on this exact substrate family:
`0.116 (d=0) → 0.575 (d=40) → 0.752 (d=60, still climbing, no interior peak found in the sampled window)`.
Reading at `d=0` or at the old `n_iter=40` convention (used by `w2_intervention`/`end_to_end`'s smoke config)
is therefore **demonstrably premature** — the settle is still constructing decodable structure at those
depths. This rig sets the **read-depth floor at `d=60`** (the deepest STILL-RISING-certified point) and
recommends **extending the depth ladder** as a cheap add-on: since `depth_resolved_decode.settle_snapshots`
(`:130-146`) already shows that snapshotting many depths from **one** relaxation trajectory is free (the
settle is run once; extra snapshots cost nothing beyond a dict write), this rig should snapshot at
`{40, 60, 90, 120}` and let the depth actually **used for the graded score** be chosen by the symmetric
selection protocol of §5 (a SELECT-split decision, never the held-out score itself) — simultaneously
answering STATE.md NEXT ACTIONS #3 ("STILL-RISING extension: depth ladder past d=60"). Because the settle
architecture here (§2.3) is new code (no hard clamp), `settle_snapshots` cannot be imported verbatim — it
must be re-derived from the same trajectory-snapshot idiom, generalized to the driven-free gradient loop.

### 2.4 MOUTH — learned linear readout on settled phase + amplitude features, not `last_phase_delta`

**Features**: `F(θ*) = [cos θ*_R, sin θ*_R, r_R]` where `r_R = |mean_{r∈R} exp(iθ*_r)|` is the Kuramoto
order-parameter (synchrony) amplitude of the readout band — a scalar already used natively throughout this
corpus (`r_mean`/`r_series`, `edge_memory_v2.py`, `binding_by_relaxation.py`). This directly answers the
task brief's "sin/cos of settled theta, +/- amplitude — NOT last_phase_delta": `cos`/`sin` are the
in-phase/quadrature (unit-amplitude) components already used by `end_to_end.py`'s `feat_cs`; `r_R` supplies
a genuine amplitude/coherence degree of freedom that a bare `[cos,sin]` per-site embedding does not carry
(a population-level synchrony read, orthogonal to any single site's phase) — **DESIGN-CHOICE, disclosed**:
the substrate is pure-phase (no per-oscillator amplitude DOF in the Kuramoto/Zeeman energy), so "amplitude"
is read off the *population*, not a per-site state variable; the alternative literal reading of the task
brief ("±amplitude" as a signed magnitude feature) is subsumed since `r_R ∈ [0,1]` combined with the signed
`cos`/`sin` components already lets the linear mouth reconstruct any signed combination. This is the fix for
MOUTH-INERT's diagnosed root cause: the deployed engine mouth reads `last_phase_delta = |Δθ|`, a **single,
magnitude-only, phase-blind scalar per node** (`READOUT_INFOGEOMETRY_2026-07-08.md:88`, verified) — the
[cos,sin,r] feature set restores both the phase's sign/identity and adds a genuine amplitude channel the old
mouth never had.

**Readout law**: `u_a(F) = wc_a·cosθ*_R + ws_a·sinθ*_R + w_r,a·r_R + b_a` — an **affine** map from features to
per-class logits, exactly the object `mouthCouplingEP_affine` proves EP-clean (§0.2), extended by one more
affine feature block (`r_R`); the affine-in-parameter proof structure is unaffected by adding features (the
`hu` discharge is per-parameter and `w`-agnostic, Mouth.lean `:81-90`, so a third feature block changes
nothing about EP-legality). Decode: `argmax_a u_a` (equivalently `argmax_a Re z_a` under the finite Gibbs
ensemble at `β`, `mouth_lattice.py` convention).

### 2.5 TRAIN — one two-settle EP contrast, updating ear AND mouth by the certified identity

**Exact update, per training example (token step `k` at a `CUE` position with observed next token `y`):**

1. **Free settle**: relax `θ` (all `N` sites, carried state as init) under `H` above with the current
   token's ear drive `(h(tok_k), φ(tok_k))` → `θ*_free`, `F_free = F(θ*_free)`.
2. **±β nudge**: apply the Gibbs finite-alphabet task cost (`token_cost`, `mouth_lattice.py`/`end_to_end.py`
   convention: `L_a = 1{a≠y}`) as a β-scaled force on the READOUT sites only (`sin(θ_r − target_r)`-style
   tilt exactly as `rolling_ep.Substrate.grad`'s `beta≠0` branch, or the Gibbs-softmax coefficient
   `β·p_a(L_a−L̄)` fed back as an effective target — build-time equivalence to confirm, both are standard EP
   nudge constructions), re-settle from `θ*_free` (warm start) to `θ*_{+β}` and `θ*_{−β}`.
3. **Mouth gradient (literal `finiteTempEP` instantiation, `ι` = the finite output alphabet `A`)**: closed
   form, byte-identical to `end_to_end.ep_grad_closed` — `∂wc, ∂ws, ∂w_r, ∂b = β·p_a·(L_a − L̄)`-weighted
   sums of the settled features. **No finite-difference needed here**: this is the literal Gibbs-softmax
   form, already gradchecked to `1.7e-11` against 5-point FD in the existing corpus.
4. **Ear gradient (two-settle finite-difference contrast, generalizing `rolling_ep.Substrate.ep_contrast`
   from bonds to Zeeman parameters)**: for each ear site `i` driven by the active token,
   `∂h_i = [cos(θ*_{+β,i} − φ_i) − cos(θ*_{−β,i} − φ_i)] / (2β)`,
   `∂φ_i = h_i·[sin(θ*_{+β,i} − φ_i) − sin(θ*_{−β,i} − φ_i)] / (2β)`
   — the exact `w` terms `zeeman_ear_mag_hasDerivAt`/`zeeman_ear_phase_hasDerivAt` name, evaluated at both
   nudged settles and differenced, mirroring `dH_dW_pairs`'s pattern in `rolling_ep.py:227-236` line for
   line but substituting the Zeeman bond's `w` for the substrate bond's `w = −cos(θ_i−θ_j)`.
5. Accumulate/average over a stream epoch (mirrors `rolling_ep.train_arm`'s `full`-arm slow, stream-averaged
   update — **recommended over the `carry`/`within` per-step-update arms** because the informative
   comparator here is "does the certified rule train a working ear+mouth at all," not the temporal-credit
   question `rolling_ep` already separately answered), descend `K` (if selected as trainable, §2.6), `H`,
   `Φ`, `wc, ws, w_r, b` by the SAME accumulated contrast, one optimizer step per epoch.

**Both ear and mouth are trained by ONE shared ±β nudge pair per step** — a single settle-triple
(free, +β, −β) supplies both gradients, since both live in the same joint energy and the same task-cost tilt
propagates to every site through the settle, not just the readout (this propagation-without-backprop is
exactly EP's content, and exactly what `rolling_ep.ep_contrast` already demonstrates for the bond matrix).

### 2.6 MEDIUM K — fixed, symmetrically selected from a frozen grid; CLR left out of scope (recommendation + why)

**Recommend: fixed K, chosen from the existing frozen grid `K_INT_GRID = [0.30, 0.90, 1.50, 3.00]`
(`binding_by_relaxation.py:1303`, reused verbatim — no new free constant introduced) via the SAME
inner/outer symmetric selection discipline as §5, applied independently to every ear variant and every
medium arm** (not pinned once and reused). **Why not CLR-dynamical K in this rig**: the wave-1 synthesis
(STATE.md `:147-150`, verified) states "different functions live in different phases... learning@cold,
separation@ordered" — i.e. the multi-phase map's own current-best read is that *learning* and *separation*
may want **different** operating points, an open tension this rig is not equipped to resolve in the same
pass as the ear/mouth question. Letting `K` co-train via CLR would confound "does the certified two-settle
rule train a working ear+mouth" (this rig's question) with "does CLR's own K-dynamics help" (a different,
already-programmatically-tracked question, EDGE LAW v2 in STATE.md NEXT ACTIONS #1). Sweeping a small frozen
K-grid with proper symmetric selection is the cheapest way to avoid **pinning at the wrong phase** (the exact
`passive_kernel.py:477` mistake STATE.md's methodology warning names — "N0 was PINNED at a constant
calibrated for a different substrate") without paying for full CLR dynamics. If a K-value near the low/cold
end of the grid turns out to win the selection, that is itself a finding worth reporting (a live test of the
"learning@cold" synthesis line) — the sweep is designed to let the data say which regime wins, not to assume
one.

---

## 3. THE CONTROL BATTERY

All controls are computed on **exactly the same trained ear+medium+depth** as the arm they control for
(never separately re-optimized against their own score — the PRIME DIRECTIVE symmetry requirement, STATE.md
`:56-59`). Every ear variant (HASH, M1, LEARNED) and every medium arm (structured, reservoir) runs the full
control battery independently; nothing is computed once and reused across arms unless the control is
architecture-invariant by construction (unigram-cache is one such case, computed once per stream since it
does not depend on the substrate at all).

| Control | Construction | Status |
|---|---|---|
| **mouth-off** (MOUTH-INERT reproduction) | Freeze the mouth `(wc,ws,w_r,b)` at its untrained random initialization (never EP-updated) while ear+medium train/settle normally; decode off these frozen logits. | **ACCEPTANCE GATE** |
| **unigram-cache** | `argmax` next-token frequency conditioned on the current token id, fit on the train stream, scored at held-out CUE positions. Provably chance at CUE by construction (§1). | **ACCEPTANCE GATE** |
| **phase-shuffle** | Permute the **site index** labels of the settled feature vector `[cosθ*_R, sinθ*_R]` (per held-out example, an independent random permutation of the `R`-index) before scoring the (already-trained, frozen) mouth. Kills which-site-carries-what while preserving the marginal per-feature distribution. | **ACCEPTANCE GATE** |
| **read-at-d0** | Score the same trained mouth off the `d=0` snapshot instead of the certified deep depth (§2.3), reusing the one-trajectory multi-snapshot trick. | **ACCEPTANCE GATE** (the DEPTH axis) |
| **hash-ear / M1-ear / learned-ear** | §2.1, all three run through the identical pipeline. | **DIAGNOSTIC** (its own frozen axis, §4 — not something the mouth must "beat") |
| **structured-medium / random-reservoir** | Reuse `binding_by_relaxation.build_medium_bonds_structured`/`build_medium_bonds_reservoir` verbatim (matched spectral radius `ρ=4K`, `RHO_GRID` convention already frozen at `binding_by_relaxation.py:1304`) as a drop-in replacement for the torus/random-graph coupling `K`. | **DIAGNOSTIC** (mechanism robustness, its own token — mirrors `BINDING-SURVIVES-RESERVOIR`) |

**Why these four are gates and the other two are diagnostics**: the four gate controls each attack a
*specific, previously-observed failure mode* of this exact program (MOUTH-INERT's literal reproduction;
CUE-conditioned unigram chance by construction; site-identity content vs. marginal-only; STILL-RISING's own
depth axis) — the headline MOUTH-TRAINS token is only earned if the trained pipeline clears **all four**,
mirroring `end_to_end.py`'s `pipeline_beats_floor`/`settle_contributes` conjunction and
`readout_candidates.py`'s anti-triviality guard (shuffle/rand-phase/matched-capacity) exactly. The ear and
medium comparisons are **separate research questions** (does *which* ear matters; does *genuine lattice
structure* matter) with their own frozen tokens (§4) — folding them into the mouth's gate battery would
conflate three different axes into one pass/fail, exactly the mistake `end_to_end.py`'s design deliberately
avoids by keeping `beats_golden`/`beats_scramble`/`settle_contributes` as separate named checks.

---

## 4. FROZEN BOTH-WAY TOKENS

Three independent axes, computed on the SAME run, combined into one joint label. Each axis has its own
margin and its own reachability self-test (§5.3); **12 combinations total**, not all equally likely to occur,
but every one must be demonstrated reachable on hand-crafted synthetic arm-means before the verdict fires
(mirrors `end_to_end.adjudicator_selftest`, `depth_resolved_decode.reachability_trace`,
`readout_candidates.adjudicator_selftest` — copy the idiom, do not re-derive it).

**AXIS 1 — MOUTH** (primary headline; the readout-training question):
- **MOUTH-TRAINS**: the best-ear arm's held-out decode beats **all four** acceptance-gate controls
  (mouth-off, unigram-cache, phase-shuffle, d0) by `≥ MARGIN_MOUTH`.
- **PARTIAL**: beats the floor controls (mouth-off, unigram, shuffle) but does not clear the depth margin
  (ties/loses to d0) — mirrors `end_to_end.py`'s `PIPELINE-WORKS-BUT-SETTLE-IS-INERT`.
- **MOUTH-INERT-AGAIN**: fails to clear `MARGIN_MOUTH` over mouth-off/unigram/shuffle — reproduces the
  historical finding on the new task.
- **VOID**: pre-cert fails, or the BPTT/oracle ceiling itself does not clear the informativeness gate
  (`(BPTT_ceiling − chance) ≥ 0.35`, `rolling_ep.adjudicate`'s own convention, reused verbatim) — bench
  broken, no arm trustworthy.

**AXIS 2 — EAR** (does a *learned* ear beat both frozen ears?):
- **EAR-LEARNS**: EAR-LEARNED's held-out decode (same mouth, same depth, same medium-selection protocol)
  beats **both** EAR-HASH and EAR-M1 by `≥ MARGIN_EAR`.
- **EAR-NEUTRAL**: does not clear that margin over the better of the two frozen ears — mirrors
  `W2-STANDS`/`CHANNELS-EQUIVALENT`'s "the ear doesn't matter, only what's already there gets read" pattern.

**AXIS 3 — DEPTH** (does the certified-deep read beat `d=0` under a *trained*, not merely probed, readout?):
- **DEPTH-HELPS**: certified-deep decode beats `d=0` decode by `≥ MARGIN_DEPTH`, for the best-ear arm.
- **DEPTH-NEUTRAL**: ties/loses — mirrors `end_to_end.py`'s settle-inert branch, now under a genuinely
  trained mouth rather than the ridge probe STILL-RISING used.

**Margins and quantum (PROVISIONAL, to be pinned from a build-time pilot — never invented after seeing the
graded score):**

Rule (frozen now, values calibrated later): `MARGIN_X = k · quantum_X`, `k = 2`, `quantum_X` = the observed
standard deviation of the relevant decode metric across `≥5` pilot seeds at the SELECTED (§5) configuration,
measured **before** the held-out verdict stream is ever scored — exactly the `depth_resolved_decode.py`
precedent (`QUANTUM_DECODE` measured from carried per-seed spread, `:110-115`, frozen at the ceiling of the
observed spread, rounded up). **Provisional anchors from comparable existing rulers in this corpus** (same
family of metric — held-out classification/decode accuracy on a small-`N` substrate), to sanity-check the
pilot's number against, not to substitute for it:
- `depth_resolved_decode.py`'s `QUANTUM_DECODE = 0.19` (3-seed decode-accuracy spread, `C=8`, comparable
  substrate scale) → provisional `MARGIN_MOUTH ≈ MARGIN_DEPTH ≈ 0.38` at `k=2`, i.e. `MARGIN_MOUTH = 0.15`
  (matching the corpus-standard `LIFT_MARGIN` convention used throughout `w2_intervention.py`/
  `end_to_end.py`) is likely **too tight** relative to this rig's smaller `A=4`/smaller-sample scale and
  should be re-derived, not assumed.
- `binding_by_relaxation.py`'s `RESERVOIR_QUANTUM = 1/200` (a 200-trial binomial ruler) is the right order of
  magnitude for the structured-vs-reservoir diagnostic if that comparison is pooled over enough held-out
  CUE positions; scale to this rig's actual held-out CUE count at build time.
- `MARGIN_EAR ≈ 0.10` (matches the corpus-standard `CTRL_MARGIN` convention) is a reasonable prior for the
  ear-vs-ear axis, again pending pilot confirmation.

**Do not freeze a numeric margin in the prereg without first running the pilot** — this spec fixes the
*rule* (`k=2`, pilot-measured quantum, no post-hoc rounding up), not final numbers.

---

## 5. SYMMETRIC SELECTION (the PRIME DIRECTIVE, operationalized)

**Three-way disjoint stream split** (extends the existing TRAIN/HELD-OUT two-way split by one more axis,
matching `w2_intervention`'s `train`/`fit`/`held-out` three-way convention already used for oracle-head
fitting):
- **TRAIN** stream: fit `K` (if trainable), `H`, `Φ`, `wc, ws, w_r, b` for a given `(ear, K-grid-point,
  depth-candidate)` cell, via the two-settle EP contrast (§2.5).
- **SELECT** stream (disjoint seed): choose the `K`-grid-point and the settle-depth from their frozen
  candidate sets by inner-fold decode accuracy on THIS stream — **never the graded held-out stream**. Apply
  identically to every ear variant and every medium arm (no arm is exempted from the sweep, no arm is
  pinned at a value chosen for a different arm — the exact discipline `binding_by_relaxation`'s `nested_cv_lift`
  already implements for its own two arms, adapted here from a joint-satisfaction ruler to a decode-accuracy
  ruler).
- **HELD-OUT** stream (disjoint seed): the graded score. Computed exactly once per `(ear, medium)` cell, at
  the SELECT-chosen `K`/depth, never touched during selection.

**What is fixed identically across every arm (not swept, not selected differently per arm — asserted, not
just claimed, mirroring `end_to_end.assert_matched_capacity`)**:
- EP epoch budget and learning rate (one shared value for ear+mouth+K updates, all arms).
- Feature set (`[cos,sin,r_R]` — fixed, not a tunable knob; sweeping the feature set would introduce a
  look-elsewhere effect this spec deliberately avoids).
- `K`-grid candidate set and depth candidate set (identical menus offered to every arm; only the SELECTED
  point may differ).
- Mouth architecture (affine, `mouthCouplingEP_affine` form) — identical for every ear/medium arm.

**What legitimately differs by construction (the axis under test, not a symmetry violation)**: EAR-LEARNED
has trainable `(H, Φ)` DOF that EAR-HASH/EAR-M1 do not — this asymmetry **is** Axis 2's question and must be
reported (DOF count per arm, mirroring `w2_intervention`'s `matched_capacity_ok` assertion pattern, applied
honestly: report that the frozen ears carry zero trained ear-DOF, the learned ear carries `2·V·N_E`, and note
this rather than pretend the arms are DOF-matched on the axis actually under test).

**Reachability self-test (mandatory before any real number is scored, per the discipline)**: craft
hand-built synthetic arm-mean dictionaries that must independently fire **each of the 12 axis combinations**
(3 MOUTH × 2 EAR × 2 DEPTH) through the adjudicator, exactly the `adjudicator_selftest`/`reachability_trace`
pattern used in `end_to_end.py:575-601`, `depth_resolved_decode.py:267-283`, `readout_candidates.py:546-587`.
Report pass/fail for all 12 before the verdict stream is touched.

---

## 6. RUNTIME ESTIMATE + REUSE MAP

### 6.1 Runtime — grounded in measured comparable rigs, not invented

No rig in this family has ever been slow. Measured real-verdict runtimes on directly comparable substrates
(same order of magnitude `N`, same numpy-only stack, no engine/lake):

| Rig | Measured runtime | Notes |
|---|---|---|
| `depth_resolved_decode.py` (real verdict) | **0.8s** | 3 seeds × 9 depths × supervised ridge decode, `N_R=8` |
| `w2_intervention.py` (real verdict) | **2.6s** | 3 seeds × 5 arms, INCLUDING spectral-clustering eigvec-recovery (heavier than anything this rig needs) |
| `readout_candidates.py` (smoke → projected verdict) | **1.8s/cell measured → 0.27 min projected** for a 9-cell grid | Directly comparable substrate + EP-adjacent settle loop |
| `binding_reservoir_null_results.json` (real, heaviest comparator: nested-CV × 2 media × many grid points) | **178s ≈ 3 min** | The single most expensive comparable rig in the corpus, and it clears in 3 minutes |

This rig's grid: 3 ear variants × 4 `K_INT_GRID` points (inner selection, cheap — same settle loop, different
scalar) × up to 4 depth candidates (**free** per the one-trajectory-multi-snapshot trick, §2.3) × 2 media
(structured/reservoir) × `≥3` seeds for the headline cells, **plus** a near-free control battery (mouth-off/
unigram/shuffle/d0 are all computed from already-settled features, no extra settles). Order of magnitude:
`3 ear × 4 K × 2 media × 3 seed ≈ 72` EP-training cells, each an EP loop over a few hundred training epochs on
a `N≈20`-oscillator substrate — the same order of magnitude as `end_to_end.py`'s smoke cell (150 EP epochs,
**0.1s measured**) and well below `readout_candidates.py`'s per-cell cost. Even at a generous 10× scale-up
per cell for the added Zeeman ear-gradient bookkeeping (§2.5 step 4), `72 × 1–3s ≈ 1–4 minutes`; at a very
conservative 100× scale-up, `≈ 15–20 minutes`. **Recommended build-time discipline** (copy
`readout_candidates.py`'s own method, `:713-723`): time ONE real verdict-scale cell first, multiply by the
grid size, and only then commit to the full sweep — do not trust this estimate blindly, but there is no
empirical reason in this corpus's own measured history to expect this rig to approach the 90-minute budget;
`3–20` minutes is the realistic range.

### 6.2 Reuse map

| Component | Source (read-only import or idiom-copy) | Reuse type |
|---|---|---|
| Grammar/task generator, oracle, BPTT ceiling | `rolling_ep.py`: `Grammar`, `make_stream`, `oracle_score_from_state`, `train_bptt`, `metric_precert` | **Literal import, read-only** |
| Golden-hash ear map | `rolling_ep.Encoder` formula / `w2_intervention.golden_clamp` | **Literal formula reuse** |
| M-1 frozen similarity map | `w2_intervention.make_projection`/`make_maps["m1"]` pattern | **Literal formula reuse**, retargeted from concept-classification tokens to grammar tokens |
| Mouth: affine EP-Gibbs readout, closed-form gradient, gradcheck | `end_to_end.py`: `mouth_u`, `gibbs_p`, `token_cost`, `ep_grad_closed`, `train_mouth_ep`, `gradcheck_mouth` | **Literal import, read-only** (extend feature dim by one for `r_R`) |
| Two-settle bond contrast idiom (the pattern to generalize to Zeeman params) | `rolling_ep.Substrate.ep_contrast`/`dH_dW_pairs` | **Idiom copy, generalized** (not a literal import — new parameter type) |
| Depth-snapshot-in-one-trajectory trick | `depth_resolved_decode.settle_snapshots` | **Idiom copy, generalized** to the free (no-clamp) settle loop — cannot import verbatim since the clamp-based settle signature differs (§0.4) |
| Eigvec-recovery diagnostic (optional, unsupervised-alongside reading) | `w2_intervention.eigvec_recovery_acc`/`end_to_end.py`'s reuse of it | **Literal import, read-only**, reported alongside per `end_to_end.py`'s own precedent (report the W2-STANDS-style unsupervised number next to the trained-decode number, never substitute one for the other) |
| Structured/reservoir medium, matched spectral radius | `binding_by_relaxation.build_medium_bonds_structured`/`build_medium_bonds_reservoir`, `K_INT_GRID`/`RHO_GRID` constants | **Literal import, read-only** |
| Symmetric nested selection discipline | `binding_by_relaxation.nested_cv_lift` | **Idiom copy, re-ruled** (decode accuracy instead of joint-satisfaction lift — the fold-split/inner-select/outer-score STRUCTURE is reused, the scored quantity is not) |
| Prereg-commit gate | Any of `w2_intervention.py:531-547` / `depth_resolved_decode.py:289-305` / `end_to_end.py:607-623` / `readout_candidates.py:593-609` / `binding_by_relaxation.py` | **Idiom copy, verbatim function body**, retarget `PREREG` to `docs/EAR_MOUTH_TRAINING_PREREG_2026-07-10.md` (to be authored by the build agent from this spec) |
| Reachability self-test / adjudicator both-way self-test pattern | `end_to_end.adjudicator_selftest`, `depth_resolved_decode.reachability_trace`, `readout_candidates.adjudicator_selftest` | **Idiom copy** |
| SETTLE energy + gradient (Kuramoto + Zeeman, no clamp) | `Kuramoto.lean` (`kuramotoGrad`, PROVEN-KERNEL) + `Zeeman.lean` (`zeemanGrad`, PROVEN-KERNEL) as the LICENSE; the Python gradient-descent loop itself | **NEW CODE**, licensed by `drivenEnergy_bddBelow` but not a literal import of any existing Python `Substrate.settle` (all existing ones hard-clamp) |

---

## 7. DISCLOSED DEVIATIONS FROM A NAIVE READING OF THE MACHINERY LIST

- **D1 (architectural, load-bearing, §0.4)**: no hard Dirichlet clamp. The existing `Substrate` classes in
  `w2_intervention.py`/`end_to_end.py`/`rolling_ep.py` all clamp input sites; this rig cannot reuse their
  `settle()` verbatim because a clamped site's `(h,φ)` would have zero effect on the free trajectory by
  construction, which would make "EAR-LEARNS" untestable. The settle loop is new code, licensed by
  `drivenEnergy_bddBelow` (Zeeman.lean `:107`) but not literally imported from any existing file.
- **D2 (mechanical consequence of D1)**: the `E-E` (ear-ear) bond block, zeroed in every existing `Substrate`
  constructor because those sites were clamped, must be **un-zeroed** here since ear sites are free.
- **D3 (tier-honesty on the ear training rule, §0.3 tail)**: `zeemanEarMagEP`/`zeemanEarPhaseEP` are kernel-
  proven for a single bond's `hu` discharge; training `V×N_E` simultaneous pairs via finite-difference
  two-settle contrast is standard-practice extension identical in kind to what `rolling_ep.ep_contrast`
  already does for 175 simultaneous `K`-bond parameters — consistent with existing corpus practice, but not
  itself a new kernel node, and not a literal "N-simultaneous-parameter" theorem.
- **D4 (task generator retargeting)**: the M-1 frozen-similarity ear (§2.1) reuses `w2_intervention`'s
  *formula* but not its *task* — `w2_intervention`'s synonym/centroid semantics do not exist in
  `rolling_ep.Grammar` (tokens are atomic, no synonym groups); the M-1 analog here keys the shared "meaning"
  vector on the grammar's own natural class structure (`SUBJ_a`/`VERB_a` share class `a`), which is the
  closest faithful transplant, disclosed as a retargeting, not a literal reuse.
- **D5 (CLR/medium-K left out of scope, §2.6)**: a recommendation with a stated reason (avoiding a
  learning-vs-separation confound), not a finding — flagged explicitly as an open question this rig's own
  results (which `K`-grid point wins the selection) should inform, not resolve.
- **D6 (channel scope, §2.2)**: this rig says nothing about the live engine's ω-tilt channel; CHANNELS-
  EQUIVALENT's information-throughput finding is a different question from this rig's EP-legality question,
  and conflating them would misstate what either result licenses.

---

## 8. WHAT THIS SPEC DOES NOT DO

Per the task's framing, this document does not build, run, or estimate real numbers for anything beyond the
runtime projection in §6.1 (which is grounded in already-measured comparable rigs, not fabricated). No prereg
document has been written or committed; no rig `.py` file exists yet; no smoke has been run; no margins are
final. The build agent's first steps should be, in order: (1) author
`docs/EAR_MOUTH_TRAINING_PREREG_2026-07-10.md` formalizing §1–§5 of this spec into the frozen-token/margin
format the corpus's `prereg_committed()` gate expects; (2) implement the new free (no-clamp) `Substrate`
(§2.3, D1/D2) and verify `drivenEnergy_bddBelow`'s bound holds numerically as a smoke check; (3) implement
the two-settle ear+mouth contrast (§2.5) and gradcheck it against finite differences exactly as
`end_to_end.gradcheck_mouth` does, extended to the ear parameters, before trusting any trained number; (4)
run the pilot to pin `quantum`/`MARGIN` values (§4); (5) run the reachability self-test (§5); (6) time one
real cell and project the grid (§6.1); (7) commit the prereg clean and only then fire `--run --confirm-verdict`.
