# THE READOUT-CANDIDATE SLATE + FORCED-vs-CHOSEN — the BUILD slate, ranked (2026-07-08)

**STATUS: THEORY / SLATE.** No lake, no Lean node touched, no rig code written, no run, no heavy
compute, no git write. `foundation/` is a nested repo — no `git add` from the parent; the orchestrator
commits. This document does one thing the sibling readout notes do not: it takes the six concrete
readout candidates the BUILD phase should test, ranks them **for the build**, and scores each on the
**one axis that decides the whole program** — *is this readout **FORCED BY THE PHYSICS** (a measurement
the substrate must admit, the way the binding atom and the growth ops are laws), or is it an
**ENGINEERING CHOICE** (a trained head we bolt on)?* A forced readout is the difference between "we
engineered a mouth" and "the mind speaks by a law."

**Relation to the siblings (read first, cited throughout).** This slate is the *build-facing
reconciliation* of two rankings that look contradictory until the forced/chosen axis separates them:
- `docs/READOUT_PHYSICS_2026-07-08.md` §2.1 ranks the observables by physics: **#1 basin (e), #2
  eigenVECTOR (d), #3 manifold matched-filter (b), #4 winding (c), #5 mean-field REFUTED (a)** — all
  *forced* language, "measure the manifold position."
- `docs/READOUT_DIAGNOSIS_2026-07-08.md` §7 ranks the *fix* by the run: **#1 a learned/Fisher-aligned
  linear head, #2 eigenVECTOR, #3 basin** — a *chosen* head is #1.

The slate's contribution: these are the **same object** once you compute the linear head's weights *from
the relaxation law* instead of training them. That merger is the north-star answer (§3).

**Collision.** `experiments/ep_kuramoto/rolling_ep.py` and `docs/ROLLING_EP_PREREG_2026-07-08.md` are a
live agent's — treated **READ-ONLY**, read this session, never edited. This file is new and owned only
by this track.

**Tier legend (never rounded up; a NULL is a result).** `PROVEN-KERNEL` [Lean, blessed-three
`{propext, Classical.choice, Quot.sound}`, no sorry] · `PROVEN-PAPER` · `DERIVED` [elementary math,
assumptions stated] · `MEASURED` [fired rig, scale + caveat stated] · `CARRIED` · `HYPOTHESIS` [the
thing a BUILD rig tests] · `REFUTED` [frozen negative token]. **Provenance (INTEGRITY SCAR honored):**
every `file:line` below was opened and read this session; engine-side `.rs` claims are cited *through*
the foundation doc that quotes them, never as if read firsthand.

---

## 0. THE FRAME — what "forced" can and cannot mean for a readout

A readout maps a **settled** lattice state → a **discrete token** drawn from an **exogenous alphabet**
(the dictionary / codebook). The alphabet is *always* exogenous — a state→symbol map cannot invent its
own symbols. So "forced" **cannot** mean "needs no dictionary." It means exactly what "forced" meant for
the binding atom and the growth ops, which also act on exogenous inputs (the clamped values; the
collision demand):

> **A readout is FORCED iff the map from settled state to (dictionary-named) token uses ONLY the
> substrate's own law — the clamped relaxation, its spectrum, its basins — with ZERO trained
> parameters. It is CHOSEN iff it carries fitted weights the energy does not supply.**

This is the honest ceiling of "forced," and it is the same ceiling the rest of the kernel lives at: the
binding atom is a law *given* the clamp (`kuramoto_binding_omegaLimit_subset_critical`,
`Foundation/Rung0_Substrate/BindingRelaxation.lean:164`, PROVEN-KERNEL); the spawn is a law *given* the
collision (`localSpawnEnergy_ge`, `Foundation/Rung0_Substrate/Growth.lean:112`, PROVEN-KERNEL). A forced
readout would be a law *given the dictionary*, and the dictionary is the same one the **writer** used —
reader and writer share one alphabet and one relaxation law. That symmetry is the whole game.

---

## 1. THE DECISIVE INPUT — the diagnosis pins the fork to LINEAR-PRESENT-WRONG-MAP

The BUILD slate is not designed in the dark: the sibling diagnosis ran the R6 probe battery on the exact
rolling-EP settle (N=28, A=2, 3 seeds, 250 held-out CUE, four two-sided metric guards pre-certified) and
decided the honest fork (`READOUT_DIAGNOSIS_2026-07-08.md:19-34,151-163`, MEASURED):

- At Δ=1 the emergent fixed template reads **0.508 (chance)**; a **learned linear** head on
  `[cosθ_R, sinθ_R]` reads **0.977**; a nonlinear MLP (14× the params) adds **nothing** (`Δ_nl=0.000`).
- Gauge-fixing does **not** rescue the template (lift **+0.019**, global phase `ψ ⊥ label`) → **gauge
  REJECTED**. Signal is in **HIGH-variance** modes (top-PC ablation collapses it) → **low-variance
  cancellation REJECTED**. `PR≈4/12`, accuracy saturates by ~4 sites → **high-dim REJECTED**.

**What this FORCES on the slate.** The settle takes the input verb codeword `c_v` and lands it at a
**different, still-linearly-separable** attractor pattern: schematically `settled(R) ≈ M · c_v` for a
**general linear remap `M`** (not a gauge rotation, not nonlinear, not low-variance, not high-dim). The
emergent readout `decode_verb` templates θ_R against the **input** codeword `c_v`
(`rolling_ep.py:242-248`, READ-ONLY: `codes = enc.codeword(v)[A_R_slice]`) — the **wrong** pattern; it
should template against `M·c_v`. A learned linear head (`MLPHead`, `rolling_ep.py:422-444`, ridge on
`[cos,sin,1]`) recovers `M` from data and wins. **The entire question the slate answers is: can `M` be
obtained from the LAW instead of learned?** If yes, the winning readout is FORCED; if no, the mouth is
engineered.

`M` is a linear response of the clamped relaxation, and the relaxation is a kernel node: the settle is a
clamped gradient flow whose free sites descend the restricted energy `H_S(y)=H(e₀+Ly)` with gradient
`L†(∇H(ιy))` (`restrictedEnergy_hasGradientAt`, `BindingRelaxation.lean:90`, PROVEN-KERNEL) and converge
to its critical set on the real Kuramoto energy (`BindingRelaxation.lean:164`, PROVEN-KERNEL modulo the
standing `hflow` Flow frontier), **unique on the aligned convex branch**
(`binding_unique_critical_of_strictMonoGrad`, `:148`, PROVEN-KERNEL, CONDITIONAL on the convex binder).
A unique fixed point that is a differentiable function of the clamp `e₀` has a well-defined linear
response — that response **is** `M`. So `M` is, in principle, a computable property of the substrate's
own law. That is the seed of the forced readout.

---

## 2. THE SIX CANDIDATES WEIGHED (task lettering a–f)

Each: **the exact measurement** · **why it might beat the MLP-baseline that proves the info is there**
(the learned linear head at 0.977 — the *info-presence oracle*, not a deliverable) · **the both-way
frozen-token shape** (pre-committed PASS ∧ FAIL, plus the metric guard) · **the FORCED-vs-CHOSEN
verdict**.

### (a) nearest-codeword / VQ on the manifold — **FORCED (in the propagated-codebook form); the north-star candidate**
- **Measurement.** `t̂ = argmin_v Σ_i (1−cos(θ_{R,i} − ĉ_{v,i}))` where the codebook is **not** the raw
  input codewords but their **settle images** `ĉ_v = settle_S(c_v)` — each dictionary codeword pushed
  through the substrate's *own* clamped relaxation. Hard assignment = VQ = the discrete **basin label**
  (physics candidate (e)); its feature front-end is the eigenVECTOR projection (physics (d)); its soft
  score is the matched filter (task (f)). One object, three faces.
- **Why it beats the oracle.** It applies the *exact* remap the diagnosis identified: `settle(c_v)=M·c_v`
  is what the substrate does to the writer's codeword, so templating against `M·c_v` is templating in
  the settle's own frame. It should reach the learned-linear ceiling (0.977 at Δ=1) with **zero trained
  parameters** — because `M` comes from the relaxation, not from ridge. It is the diagnosis's #1 fix
  (`READOUT_DIAGNOSIS:186-191`) sourced from the law instead of the data.
- **Both-way token — `READOUT-FORCED-PROPTEMPLATE`.** POS: forced propagated-template acc ≥
  (learned-linear − 0.05) at Δ=1, 250 held-out CUE, 3 seeds (i.e. ≳0.93). FAIL: on a phase-randomized
  settle OR label-shuffle, forced template → chance (≤0.55). GUARD: re-fire all four diagnosis metric
  pre-certs (classifier-acc, `Δ_nl`, gauge, d′) planted-DETECTED **and** planted-null-REJECTED at
  verdict scale *before* scoring (`READOUT_DIAGNOSIS:63-77`).
- **Verdict: FORCED.** The only readout ingredient beyond the shared dictionary is `settle_S`, a law
  (`BindingRelaxation.lean:90,148,164`). Two grades: **F1-exact** = propagate each `c_v` through the
  actual clamped flow (nonlinear, exact, O(V) settles/readout — fully forced); **F2-linearized** =
  precompute `M` = linear response once, template `M·c_v` (cheap, forced *if* `M` is context-stationary).
  The diagnosis's `Δ_nl=0` **supports** F2 (the remap is effectively linear), so F2 is the primary bet,
  F1 the exact fallback.

### (f) matched-filter template bank — **FORCED (= the soft/optimal form of (a))**
- **Measurement.** The Neyman–Pearson-optimal linear detector for known templates in noise: score each
  class by whitened correlation `s_v = ⟨φ(θ_R), Σ⁻¹ ĉ_v⟩` against the **settle-propagated** templates
  `ĉ_v`, `Σ` the settled-state noise covariance; `t̂=argmax_v s_v`. Identical to (a) except soft +
  whitened, which is exactly the "decode rule that does not dilute" the physics doc demands
  (`READOUT_PHYSICS:170`) and the cure for the program's third metric bite, **cos-overlap dilution**
  (raw summed `1−cos` loses margin as N,V grow, `READOUT_PHYSICS:149-156`).
- **Why it beats the oracle.** The matched filter *is* the optimal linear readout; on the propagated
  templates it is the Bayes decoder for `settled≈M·c_v + noise`, so it matches or beats the ridge head
  at its own game — and it has **no fitted class directions**, only the law-propagated templates and the
  substrate's measured noise `Σ`.
- **Both-way token — `READOUT-MATCHED-BANK`.** POS: whitened matched-filter acc ≥ learned-linear − 0.03
  at Δ=1. FAIL: raw (un-whitened, un-propagated) `1−cos` bank stays ≤0.6 (reproduces the dilution bite).
  GUARD: cos-overlap-dilution pre-cert (planted margin must survive N,V scaling) in addition to the four.
- **Verdict: FORCED**, with **one measured caveat**: `Σ` is a *measurement* of the substrate (allowed —
  it is an observable, not a fitted parameter), but if `Σ` must be re-estimated per context it drifts
  toward CHOSEN. Keep `Σ` law-derived (the settle's linearized fluctuation covariance) to stay forced.

### (e) EMERGENT-FROM-SETTLE (token = a coordinate of the relaxed state — the Q3 thesis) done RIGHT — **the naive form REFUTED; "done right" = (a)**
- **Measurement, naive (what the rig runs today).** Token = nearest **input** codeword to θ_R
  (`decode_verb`, `rolling_ep.py:242-248`). This *is* the Q3 emergent readout, and it reads **0.508 =
  chance** at Δ=1 (`READOUT_DIAGNOSIS:91`). **REFUTED** — it templates the settled state against the
  pre-settle codeword, the diagnosis's exact indicted error.
- **Measurement, done right.** "A coordinate of the relaxed state" is correct — but the coordinate must
  be read **in the settle's own frame**: template against `settle(c_v)`, not `c_v`. Done right, (e)
  *is* (a). The Q3 thesis is not wrong; it was pointed at the wrong template.
- **Why it beats the oracle / token / verdict:** see (a). The lesson (e) contributes: the Q3 thesis
  survives *only* in the propagated-codebook form; "read the raw coordinate" is dead.
- **Verdict: FORCED (done right) / REFUTED (naive).** This is the single most important reframing in the
  slate: the emergent readout the program has been failing with is one propagation-operator away from
  being the forced readout it was looking for.

### (d) spectral / eigenmode-dominance readout — **PARTIALLY FORCED (basis forced; the coefficient→token map inherits (a))**
- **Measurement.** Project `[cosθ,sinθ]` onto the top-`k` low-`λ` eigenvectors of the **coupling
  Laplacian** (the Fiedler soft modes / ModeMap fingerprint), keep `k≈4`, discard the DC/uniform mode;
  then read the dominant-mode identity (hard) or feed the `k` coefficients to the (a)-template.
- **Why it beats the oracle.** The diagnosis *hands this candidate its design*: the signal is in
  **HIGH-variance** modes, `PR≈4`, saturates by ~4 sites (`READOUT_DIAGNOSIS:123-136`) — a `k≈4`
  forced-eigenbasis front-end captures the whole discriminant while discarding the washed-out collective
  mode (the mean-field washout, `READOUT_PHYSICS:114-116`). It is the physics doc's #2 (`Promise: high`,
  `READOUT_PHYSICS:230,269-270`) and coincides with the WORLD_I coupling-manifold coordinate.
- **Both-way token — `READOUT-EIGENMODE-K4`.** POS: top-4 forced-eigenmode projection + propagated
  template ≥ full-state linear − 0.05 at Δ=1; **and** projecting onto the DC/uniform mode *alone* → chance
  (proves the washout, matches P3). FAIL: accuracy keeps climbing past k=4 (would refute the low-PR
  claim). GUARD: use the **eigenVECTOR**, never the eigenVALUE gap — the eigenVALUE-Lipschitz theorem is
  a named mathlib GAP (Weyl absent, `ModeMap.lean:26-27`), the program's second metric bite
  (eigengap-closure at scale, `READOUT_PHYSICS:252-258`).
- **Verdict: PARTIALLY FORCED.** The **basis** is forced — the coupling-Laplacian spectrum is the
  substrate's own (Fiedler channel budget-neutral, `fiedler_sum_zero`, `Fiedler.lean:26`; the fingerprint
  is Lipschitz + gauge-invariant + relabel-invariant, `plmFingerprint_lipschitz/phase_shift/perm`,
  `ModeMap.lean:101,76,88`, all PROVEN-KERNEL). The **coefficient→token** step is forced only if it uses
  the propagated codebook (a); a trained readout on the coefficients makes it CHOSEN. Best role: the
  law-derived dimensionality-reduction *front-end* for (a).

### (c) relative-phase / bond-variable linear readout — **FORCED-observable, but the diagnosis REJECTS its precondition here**
- **Measurement.** Linear head on gauge-invariant **bond variables** `Δθ_{ij}=θ_i−θ_j` (or subtract the
  per-example circular mean) — the "if the diagnosis says gauge" candidate.
- **The precondition failed.** The diagnosis says gauge is **not** the mechanism: gauge-fixing lifts the
  fixed template only **+0.019** and the global phase `ψ` does not predict the label
  (`READOUT_DIAGNOSIS:113-120`, P2; overturns R6's leading sub-hypothesis). The remap `M` is a *general*
  linear map, not a U(1) twist, so quotienting the gauge buys ~0 **on the rolling-EP settle**.
- **Why it could still matter elsewhere / both-way token — `READOUT-BOND-LINEAR`.** POS (a *different*
  substrate): on a task whose diagnosis flags a global-rotation confound, bond-variable readout ≥
  absolute readout + 0.10. FAIL (rolling-EP): bond-variable lift ≤ +0.03 over absolute (already
  measured, `READOUT_DIAGNOSIS:116`). Keep as a **forced cross-check**, not a lead.
- **Verdict: FORCED as an observable** (bond variables are gauge-invariant by construction, no fitted
  parameters if the head weights come from (a)) **but DIAGNOSIS-REJECTED at this operating point.**
  Downweighted; retained because it is cheap and its null is already half-measured.

### (b) topological / winding readout (discrete by construction) — **FORCED-observable, REFUTED-at-operating-point**
- **Measurement.** Plaquette loop-sum `w=(1/2π)Σ wrap(Δθ) ∈ {−1,0,+1}` or the two toroidal holonomies —
  a homotopy class, **discrete by construction** (`READOUT_PHYSICS:176-181`).
- **The strongest a-priori case, and its wall.** A smooth flow *cannot* change a homotopy class (codim-2
  vortex physics, `CodimTwo.lean`; confined above marginality, `VortexMarginality.lean` — both
  PROVEN-KERNEL per `READOUT_PHYSICS:188-194`). *But* the one time winding was written-and-carried it
  returned **`WINDING-NO-SEPARATION-WINDOW`** (`19149d3`): the imprinted winding decays **faster** than a
  smooth bump (the thermal vortex bath annihilates it), `READOUT_PHYSICS:198-214`, REFUTED. And the
  diagnosis gives **no evidence** the rolling-EP label is topological — it is linear-continuous in
  high-variance modes, not a winding.
- **Both-way token — `READOUT-WINDING`.** POS (conditional substrate): on a vortex-bearing / deep-NPD
  settle whose states carry distinct **native** windings, winding-readout d′ ≥ 1.5 with imprint-free
  reads. FAIL (rolling-EP / flat torus): `F4_wind d′≈0` (no vortices present to read,
  `READOUT_PHYSICS:219-221`). GUARD: verify native winding density > 0 before scoring (else the
  observable is trivially constant).
- **Verdict: FORCED as an observable** (a homotopy class no smooth flow can move — the ideal digital
  alphabet) **but REFUTED for imprint-and-carry at the QLRO operating point, and off-target for the
  linear diagnosis.** A hedge reserved for a structurally-rich substrate; not a BUILD lead now.

---

## 3. THE RANKED BUILD SLATE + THE FORCED-vs-CHOSEN VERDICT

| rank | readout (task letter) | exact measurement | FORCED / CHOSEN | why it might beat the info-oracle | best tier |
|---|---|---|---|---|---|
| **1** | **settle-propagated nearest-codeword / matched-filter** (a + f + e-done-right; hard-limit = basin (e)) | template θ_R against `ĉ_v=settle(c_v)`, whitened | **FORCED** — only ingredient beyond the shared dictionary is `settle_S`, a law | applies the exact remap `M` the diagnosis found, with **zero trained params** → should hit 0.977 by law | DERIVED + HYPOTHESIS (untested) |
| **2** | **forced-eigenVECTOR-dominance front-end** (d) | project onto top-`k≈4` coupling-Laplacian modes, drop DC | **PARTIALLY FORCED** — basis forced; map inherits (1) | captures the `PR≈4` high-variance discriminant, discards the washout | PROVEN-KERNEL (basis) + MEASURED (1.000 recovery elsewhere) |
| **3** | **learned / Fisher-aligned linear head** (the diagnosis fix) | ridge/LDA on `[cosθ_R,sinθ_R]` | **CHOSEN** — fitted weights | it already works (0.977) — the **info-presence ORACLE**, the ceiling (1) must match | MEASURED (0.977 @ Δ=1) |
| **4** | **relative-phase / bond-variable linear** (c) | linear head on `Δθ_{ij}` | **FORCED-observable, diagnosis-REJECTED here** | ~0 headroom on rolling-EP (gauge is not the mechanism) | MEASURED-null (lift +0.019) |
| **5** | **topological / winding** (b) | loop-sum ∈ {−1,0,+1} | **FORCED-observable, REFUTED-at-op-point** | ideal digital alphabet — but no native windings to read here | PROVEN-KERNEL (observable) + REFUTED (carry) |
| **DEAD** | **naive emergent template** (e, as run) | nearest **input** codeword `decode_verb` | — | it templates the pre-settle codeword: **0.508 = chance** | REFUTED |

### 3.1 THE NORTH-STAR VERDICT — YES, a forced readout exists (and is one cheap rig from a verdict)

**There is a readout forced by the physics, in the same sense the binding atom and the growth ops are
forced.** It is rank 1: **nearest-codeword / matched-filter against the settle-propagated codebook.**
The argument is a chain, each link cited:

1. The diagnosis proves the winning map is **linear** (`Δ_nl=0`), a **general remap** `settled≈M·c_v`,
   not gauge / low-var / high-dim (`READOUT_DIAGNOSIS:151-163`). — MEASURED.
2. `M` is the **linear response of the clamped relaxation**, and the relaxation is a kernel law with a
   **unique** fixed point on the aligned branch (`BindingRelaxation.lean:90,148,164`). — PROVEN-KERNEL.
3. Therefore `M·c_v = settle(c_v)` is **computable from the law**, with **no fitted parameters** — you
   run the substrate's own settle on each dictionary codeword. That is a FORCED state→token map.
4. The learned linear head recovers the *same* `M` from data; the forced readout recovers it from the
   law. **If the forced propagated-template reaches the learned-linear ceiling (0.977 at Δ=1) with zero
   trained parameters, the mouth is a LAW, not an engineering choice.**

This resolves the apparent contradiction between the two sibling rankings: the physics doc's #1 (basin,
forced) and the diagnosis's #1 (linear head, chosen) are the **hard-assignment** and **learned** limits
of *one* object — the position of the settled state in the coupling manifold, read against the
law-propagated codebook. Making the codebook the settle-images turns the chosen head into a forced law.

**Honest sense of "forced."** The alphabet (dictionary) is exogenous — as it must be for any state→symbol
map, and as the clamp/collision inputs are for the binding atom/growth. "Forced" here means the **map**
carries no fitted weights, only `settle_S` and the substrate's own noise covariance. That is the precise
and only sense in which "the mind speaks by a law" — and it is the same sense that word already carries
for every other Rung-0 operation.

---

## 4. THE BUILD-PHASE TEST ORDER (design, not a run)

1. **The decisive experiment first (rank 1, F2-linearized).** Precompute `M` as the linearized settle
   response once per seed; build `ĉ_v=M·c_v`; score the propagated-template nearest-codeword on the 250
   held-out CUE at Δ=1..4, byte-faithful to `score_heldout`'s rollout (as the diagnosis certified,
   `READOUT_DIAGNOSIS:47-51`). **Verdict token `READOUT-FORCED-PROPTEMPLATE`** pre-committed both-way
   *before* scoring; the four metric guards re-fired at verdict scale. PASS ⇒ forced readout confirmed.
2. **If F2 lands strictly between chance and ceiling**, run **F1-exact** (propagate `c_v` through the
   actual clamped flow) to test whether the shortfall is `M`-nonstationarity (context-dependent response)
   vs. the linearization. A gap that F1 closes ⇒ `M` is context-dependent but the map is *still* forced
   (just not one matrix); a gap F1 does **not** close ⇒ **FORCED-PARTIAL**, a real frontier to report,
   not a failure.
3. **Rank 2 as the front-end** only if rank 1 needs denoising: `k≈4` forced-eigenmode projection ahead
   of the propagated template; token `READOUT-EIGENMODE-K4` (eigenVECTOR, never the eigenVALUE gap).
4. **Do NOT invest** build cycles in a nonlinear/hidden-layer Mouth (P1 forecloses the hard fork,
   `READOUT_DIAGNOSIS:106-111`), a gauge-invariant filter as the *primary* fix (P2 rejects it here,
   `:113-120`), a wide high-dim projection (P4, `:132-136`), or winding on the flat torus (no native
   defects). And restore the phase rung first: the deployed Mouth reads magnitude-only `|Δθ|`
   (`LIVING_MIND_ARCHITECTURE_2026-07-06.md:130`, via `READOUT_DIAGNOSIS:165-168`) — below the whole
   family; nothing above works until `F1=[cosθ,sinθ]` is the input.

### 4.1 The bonus the forced readout could unlock (HYPOTHESIS, flagged)
The rolling-EP §A amendment (`rolling_ep.py:569-585`, READ-ONLY build note) root-caused **Q1=UNRESOLVED**
to a mutual exclusivity at toy scale: a *fitted* head reads **passive carry** and voids the shuffled-time
control, while the passive-carry-immune *emergent* decode is too weak. The forced propagated-template is
**passive** (no fitted weights → it does not fit passive carry as "signal") **yet potentially strong**
(it applies the correct remap). *If* it is passive-carry-immune enough to keep the shuffled-time control
valid **and** strong enough to decode, it could sit exactly in the gap the deadlock leaves — a
side-channel toward unblocking the temporal-credit verdict. Stated as HYPOTHESIS; not claimed, and not a
reason to weaken any gate.

---

## 5. HONEST GAPS / NON-CLAIMS

- **This is a slate, not a verdict.** No readout was run here; rank 1 is DERIVED + HYPOTHESIS
  (propagated-codebook template **never fired**). The decisive experiment (§4.1) is one cheap rig.
- **`M`-stationarity is the load-bearing assumption of the cheap (F2) form.** The diagnosis's `Δ_nl=0`
  supports it but does not prove context-invariance of `M`; F1-exact is the honest fallback and its
  gap-vs-F2 is itself the measurement of how forced the readout really is.
- **The alphabet is exogenous** — the forced-ness claim is "the state→token *map* is a law given the
  shared dictionary," never "no dictionary." Anyone reading "forced readout" as "parameter-free
  end-to-end" is misreading it (§0, §3.1).
- **Toy scale (N=28, A=2).** The geometry transfers (linear-present, wrong-map, low-dim, high-variance,
  settle compresses d′); absolute accuracies do not. The port target is the engine Mouth on the
  info-PRESENT rolling task.
- **Ranks 4–5 carry live frozen NULLs** (bond-variable lift +0.019; `WINDING-NO-SEPARATION-WINDOW`
  `19149d3`) — retained as forced observables for *other* substrates, explicitly not BUILD leads now.
- **Keystones untouched.** `z=4`, `K_BKT`, `R₀(2/π)=0.30320246` (`R0Interval.lean:253`, PROVEN-KERNEL)
  are not used here beyond citation at their proven tier.

---

## 6. PROVENANCE (every row read on disk this session, or cited through the doc that quotes it)

| Claim | Tier | Source (verified this session) |
|---|---|---|
| settle = clamped relaxation; restricted-energy gradient; unique on convex branch | PROVEN-KERNEL | `BindingRelaxation.lean:90,148,164` |
| emergent decode templates the **input** codeword `enc.codeword(v)` | DERIVED (read) | `rolling_ep.py:242-248` (READ-ONLY) |
| learned linear head = ridge on `[cos,sin,1]` (the info-oracle) | DERIVED (read) | `rolling_ep.py:422-444` (READ-ONLY) |
| readout is the bottleneck; §A passive-carry ⟂ emergent mutual-exclusivity | MEASURED (build note) | `rolling_ep.py:569-585` (READ-ONLY) |
| LINEAR-PRESENT-WRONG-MAP: emg 0.508, lin 0.977, `Δ_nl`=0, gauge lift +0.019, PR≈4, top-PC ablation collapses | MEASURED | `READOUT_DIAGNOSIS_2026-07-08.md:19-34,91,106-136,151-163` |
| four two-sided metric guards (classifier/`Δ_nl`/gauge/d′) pre-certified | MEASURED | `READOUT_DIAGNOSIS_2026-07-08.md:63-77` |
| physics ranking (basin #1 … mean-field REFUTED); mean-field washout | PROVEN-KERNEL + DERIVED | `READOUT_PHYSICS_2026-07-08.md:100-320,351-359` |
| Fiedler budget-neutral; PLM fingerprint Lipschitz/gauge/relabel invariant | PROVEN-KERNEL | `Fiedler.lean:26`; `ModeMap.lean:101,76,88` |
| eigenVALUE-Lipschitz = named mathlib GAP (Weyl absent) → eigenVALUE-gap fragile | DERIVED (gap) | `ModeMap.lean:26-27`; `READOUT_PHYSICS:247-258` |
| spawn = global-argmin descent; differentiation = strict basin separation; NPD depth | PROVEN-KERNEL | `Growth.lean:112,233,275`; `NestedDepth.lean:138,198,224` |
| winding = homotopy class; `WINDING-NO-SEPARATION-WINDOW` `19149d3` | PROVEN-KERNEL + REFUTED | `READOUT_PHYSICS:176-226` |
| three walls; cancellation kills routing not passive read | DERIVED | `READOUT_LEDGER_2026-07-08.md:99-105`; `LIVING_MIND_ARCHITECTURE_2026-07-06.md:2209-2241,2274-2277` |
| deployed Mouth = magnitude-only `|Δθ|` MLP; restore `[cosθ,sinθ]` first | HYPOTHESIS/DESIGN | `LIVING_MIND_ARCHITECTURE_2026-07-06.md:130` (via `READOUT_DIAGNOSIS:165-168`) |
| `R₀(2/π)=0.30320246` | PROVEN-KERNEL | `R0Interval.lean:253` |

*The one-sentence conclusion: the readout the program keeps failing with — the emergent coordinate of the
settle — is **one propagation operator** away from being FORCED; template the settled state against the
dictionary **run through the substrate's own clamped relaxation** (`settle(c_v)`, not `c_v`), and the
diagnosis says it should reach the learned head's ceiling with zero trained parameters — the difference
between a mouth we engineered and a mind that speaks by a law, and it is one cheap rig from a verdict.*
