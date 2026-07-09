# READOUT-CANDIDATES PREREG — does a FORCED/PHYSICAL readout match the info-presence ceiling? (2026-07-08)

**STATUS: PRE-REGISTRATION (BUILD + SMOKE + GATE).** The rig `experiments/ep_kuramoto/readout_candidates.py`
is built and smoke-passes; the **verdict is GATED and NOT fired by this agent** (`--run` refuses until this
file is git-committed clean). This doc freezes the both-way tokens, margins, the metric pre-cert, and the
guards **before** any scoring run, per program discipline (the metric has been bitten three times by
scale-sensitivity — PPL-blindness, eigengap-closure, cos-overlap dilution — so the guard is built in by
construction and certified AT VERDICT SCALE).

**Own NEW files only** (no lake, no engine, no git write; the orchestrator commits — `foundation/` is a
nested repo, never `git add` from the parent):
- `experiments/ep_kuramoto/readout_candidates.py`
- `docs/READOUT_CANDIDATES_PREREG_2026-07-08.md` (this file)

**Collision honored.** `experiments/ep_kuramoto/rolling_ep.py` and `docs/ROLLING_EP_PREREG_2026-07-08.md`
are a live agent's — treated **READ-ONLY**, imported never edited. The rig reuses `rolling_ep`'s
`Grammar / Substrate / Encoder / train_arm / score_heldout / decode_verb / MLPHead /
_settle_forward_traj / wrap / attach_slices / enc_of` (same pattern the sibling `readout_diagnosis.py`
uses). No lake track is claimed here (a live track owns lake; kernel HEAD `e9b33aa`).

**Tiers (never rounded up; a NULL is a result):** `PROVEN-KERNEL` [Lean, blessed-three
`{propext, Classical.choice, Quot.sound}`, no sorry] · `PROVEN-PAPER` · `DERIVED` · `MEASURED` [fired
rig, scale + caveat stated] · `CARRIED` · `HYPOTHESIS` [what the verdict tests] · `REFUTED`. **INTEGRITY
SCAR honored:** every `file:line` below was opened and read this session; nothing is cited unread.

---

## 0. The question, in one line

The diagnosis decided the fork: **LINEAR-PRESENT-WRONG-MAP** — the token-discriminating info is *linearly
present* in the settled readout phases (`[cosθ_R,sinθ_R]`); a **learned linear** head reads it (0.977 at
Δ=1), the naive **emergent/physical** readout sits at chance (0.508), and a nonlinear MLP adds nothing
(`Δ_nl=0`). The settle applies a general linear remap `settled(R) ≈ M·c_v`; the emergent decode templates
the **input** codeword `c_v` (wrong) instead of its **settle-image** `M·c_v`
(`READOUT_DIAGNOSIS_2026-07-08.md:19-34,151-163`, MEASURED).

The slate proved `M` is the **linear response of the clamped relaxation** — a kernel law
(`BindingRelaxation.lean:90` `restrictedEnergy_hasGradientAt`; `:148`
`binding_unique_critical_of_strictMonoGrad`; `:164` `kuramoto_binding_omegaLimit_subset_critical`, all
PROVEN-KERNEL) — so `M·c_v = settle(c_v)` is **computable from the law with zero trained parameters**
(`READOUT_CANDIDATE_SLATE_2026-07-08.md:98-120,222-247`).

> **This rig fires the decisive experiment the slate names (§4.1):** does a **FORCED** readout — template
> the settled state against the dictionary run through the substrate's OWN clamped relaxation — reach the
> learned-linear ceiling with **zero trained parameters**? If yes, the mouth is a **law**, not an
> engineering choice.

---

## 1. The readouts under test

Led by the fork the diagnosis indicates (matched-filter / nearest-codeword against the **settle-propagated**
codebook, slate rank 1 + 1f + 2). All three FORCED candidates share **one** law-propagated codebook
`{ĉ_v = settle(SUBJ_v … CUE)}` and carry **zero fitted class-direction parameters**.

| id | readout | forced? | slate rank | what it is |
|---|---|---|---|---|
| **C1** | FORCED nearest-codeword | **FORCED** | 1 (hard) | `argmin_v Σ_r (1−cos(θ_r − ĉ_{v,r}))` vs the LAW-propagated templates |
| **C2** | FORCED matched-filter | **FORCED** (Σ = measured observable) | 1f (soft/optimal) | Mahalanobis-nearest to `ĉ_v` in the within-class noise metric `Σ` — NP-optimal, cures cos-overlap dilution |
| **C3** | FORCED eigen-template | **PARTIALLY FORCED** | 2 | C1 with a forced Fiedler-mode (coupling-Laplacian, DC dropped) front-end |
| B_floor | naive emergent | physical (failing) | DEAD | `decode_verb`: nearest **INPUT** codeword — templates the pre-settle codeword |
| B_ceil_lin | learned-linear | **CHOSEN** (oracle) | 3 | ridge on `[cosθ_R,sinθ_R,1]` — the info-presence ceiling |
| B_ceil_mlp | MLP | **CHOSEN** (oracle) | — | 1-hidden head; measures `Δ_nl` → is the ceiling LINEAR or NONLINEAR |
| aux | centroid (labeled) | not forced (ref) | — | class-conditional empirical-mean templates — the M-stationarity probe (forced-vs-empirical gap) |

**The FORCED codebook** (`build_forced_templates`): for each class `v`, synthesize the minimal generative
context `[SUBJ_v, (gap distractors), CUE]` **from the exogenous dictionary** (the same alphabet the writer
uses — the alphabet is always exogenous, `SLATE:38-53`; it is the state→token **map** that must be a law),
roll it through the substrate's own settle (trained `K`, same `step_size(K)`/`n_iter` as scoring), and take
the settled readout phase at the CUE step as `ĉ_v`. Marginalize the random distractors + init by
circular-averaging over `templ_fillings × templ_inits` deterministic rolls. **Ingredients: trained K (the
law in context), the dictionary, the settle operator. No held-out labels, no fitted weights.** This is the
F1-exact grade (`SLATE:117-120`); it is the class-conditional settled mean `μ_v = M·c_v` by construction.

---

## 2. FROZEN both-way tokens (pre-committed; applied verbatim to the seed means at the primary gap)

Frozen margins (constants in the rig; never rounded mid-run): `MARGIN_SOLVED=0.05`, `MARGIN_FLOOR=0.05`,
`MARGIN_CHANCE=0.06`, `MARGIN_NL=0.05`, `INFO_GATE=0.30`, `TEMPL_MIN_DIST=0.30 rad`. `ceiling = max(learned-linear, MLP)`; `floor = naive-emergent`; `chance = 1/A`.

**Per forced candidate** (`adjudicate_candidate`):

| token | condition | meaning |
|---|---|---|
| **READOUT-SOLVED** | `acc ≥ ceiling − 0.05` **and guard passes** | the mouth works, **by a principle** — a forced readout matches the info-presence ceiling |
| **READOUT-PARTIAL** | `acc ≥ floor + 0.05` and `< ceiling − 0.05`, guard passes | beats the failing physical readout, misses the ceiling — a real frontier |
| **READOUT-FLOOR-BOUND** | `acc < floor + 0.05` | no lift over the naive emergent readout |
| **TRIVIAL-REJECTED** | would be SOLVED/PARTIAL **but the guard fails** | a spurious win (leakage / degenerate template) — not counted |
| **UNRESOLVED-INFO-ABSENT** | `ceiling − chance < 0.30` | the oracle cannot read it either — nothing to test at this scale |

**Architecture verdict** (over guard-passing forced candidates + `Δ_nl`, `architecture_verdict`):

| token | condition | meaning |
|---|---|---|
| **FORCED-READOUT-EXISTS** | best guard-passing forced = SOLVED | a law reads the mind — the north-star result |
| **FORCED-READOUT-PARTIAL** | best guard-passing forced = PARTIAL | forced readout beats the floor, misses the ceiling — frontier |
| **READOUT-NONLINEAR-CEILING** | all forced FLOOR-BOUND **and** `Δ_nl ≥ 0.05` | only a trained **deep** head reads it — the info is genuinely nonlinear (reshapes the architecture) |
| **READOUT-LEARNED-LINEAR-CEILING** | all forced FLOOR-BOUND **and** `Δ_nl < 0.05` | a trained **linear** head reads it but no forced one does — honest split the diagnosis's `Δ_nl=0` demands |

(The task names three tokens — SOLVED / PARTIAL / NONLINEAR-CEILING. LEARNED-LINEAR-CEILING is the honest
fourth the diagnosis forces: at `Δ_nl=0` the ceiling is linear-but-learned, *softer* than "nonlinear.")

**ANTI-TRIVIALITY GUARD** (per candidate, `run_seed_gap`; must hold **every seed**):
1. **label-shuffle** → chance: with held-out labels permuted independent of the state, `|acc − chance| ≤ 0.06`.
2. **phase-random settle** → chance: with the settled state replaced by uniform phases, `acc ≤ chance + 0.06`.
3. **templates DISTINCT**: min pairwise ring-distance `> 0.30 rad` (no degenerate codebook collapse).
4. **zero fitted class-direction DOF** (asserted `== 0`).

The adjudicator self-test (`adjudicator_selftest`) fires **all** tokens both-way on hand-crafted synthetics
before any real run (smoke-verified PASS).

---

## 3. ANTI-PPL METRIC PRE-CERT (hard-gated FIRST, AT VERDICT SCALE)

`precert_readout_metric(N_R, n_heldout, A)` runs at the **verdict's** `N_R=6` and held-out CUE count
(`ho_blocks=250`) — the cos-overlap-dilution lesson: certify the readout metric AT the scale the verdict
scores, not at a toy scale. It ABORTS the verdict on failure.

| sub-guard | requirement | smoke-verified (verdict scale) |
|---|---|---|
| **PLANTED detected** | on `settled ≈ μ_v + noise` (known separable means), nearest **and** matched-filter `≥ 0.85` | nearest **1.000**, MF **1.000** → DETECT |
| **NULL rejected** | on labels ⊥ state, both at chance (`|acc−chance| < 0.10`) | nearest **0.480**, MF **0.484** → REJECT |
| **DILUTION cured** | clean sites + high-variance nuisance sites: whitened MF `≥` raw nearest `+ 0.05` | nearest **0.943**, MF **1.000** → whitening recovers |

The dilution sub-guard mirrors the diagnosis physics (`READOUT_DIAGNOSIS:123-130`): a handful of sites carry
the signal, the rest are washed-out high-variance modes; the raw `1−cos` sum weights all sites equally
(diluted), the within-class-whitened matched filter down-weights the nuisance and recovers — the cure for
the cos-overlap dilution bite (`READOUT_PHYSICS_2026-07-08.md:149-156`, CARRIED).

---

## 4. Matched capacity, held-out generalization, determinism, gate

- **Matched capacity.** Every readout's fitted-class-direction DOF is reported. Forced candidates carry
  **0**; the oracle carries `lin_dof=(2N_R+1)A=22`, `mlp_dof=210`. Asserted `0 < lin_dof, mlp_dof`
  (`matched_capacity_ok`). A physical readout beating a bigger MLP is fair **because** it uses zero fitted
  class directions. **`Σ` caveat (honest):** C2's within-class noise covariance is a *measured observable*
  (label-informed via the fit stream, but carries **no class geometry** — the class directions come only
  from the law-propagated templates). If `Σ` had to be re-estimated per context it would drift toward CHOSEN
  (`SLATE:135-137`); kept as one settled-state fluctuation covariance, it stays a forced observable.
- **Held-out generalization.** `K` trained on `tr` (seed 1000+); oracle heads + `Σ` fit on a **disjoint**
  fit stream (3000+); forced templates from LAW-generated probes (no held-out labels); **everything scored
  on a disjoint held-out stream (5000+).** Oracle train-vs-held-out reported (memorization check).
- **Byte-faithfulness.** The rollout mirrors `score_heldout` exactly (`seed+999` carry init,
  `_settle_forward_traj` at `step_size(K)`, fixed `n_iter`); `faithful_emergent` asserts my naive-emergent
  reproduces the deployed emergent acc to `< 1e-9` (smoke: `0.5000 == 0.5000`, True).
- **Determinism.** numpy `default_rng` only, no raw `hash()`; re-run seed 0 identical to 1e-12
  (smoke-verified).
- **Gate.** `--run` refuses unless `--confirm-verdict` **and** this file is git-committed clean
  (`prereg_committed`, the `flash_routing`/`rolling_ep` idiom). Verified: both refuse today (exit 1).

---

## 5. The verdict grid (frozen; NOT fired here)

`make_config("verdict")`: `A=2, D=3, N_S=6, N_R=6, N_H=16` (N=28, matching the diagnosis rig), `settle_iter=12`,
`epochs=25`, `train_blocks=60`, `fit_blocks=250`, `ho_blocks=250`, `templ_fillings=6`, `templ_inits=4`,
`mlp_hidden=24`, `eigen_k=4`, `seeds=[0,1,2]`, `gap_sweep=[0,1,2]` (Δ=1,2,3), **primary gap=0 (Δ=1)** —
where the diagnosis strong signal lives (lin 0.977 vs emg 0.508). **Measured projected runtime ≈ 0.3 min**
(2.3 s/cell × 9 cells). Leave-one-out seed stability reported. Launch (post-commit, by the orchestrator or a
later agent — NOT this one):

```
python3 experiments/ep_kuramoto/readout_candidates.py --run --confirm-verdict
```

---

## 6. Smoke result (machinery only — NOT a verdict)

`python3 readout_candidates.py --smoke` → **ALL PASS in 3.0 s** (CPU, low-priority). At the smoke scale
(N=18, 40 CUE) the oracle reads only 0.675 (< chance+0.30), so the rig correctly emits
**UNRESOLVED-INFO-ABSENT** — it refuses to claim a readout when the substrate has not written the signal.
This is the intended honest behavior; the verdict scale (N=28) is where the info is present. Smoke checks
green: pre-cert PASS · faithful True · matched-capacity True · all 3 forced candidates + guards fire ·
every frozen token fires both-way · determinism True · gate refuses (uncommitted).

---

## 7. What the verdict will decide (HYPOTHESIS — the forced readout has NEVER fired)

- If **C1 or C2 reaches `ceiling − 0.05` at Δ=1 with guard-pass** → **FORCED-READOUT-EXISTS**: the mouth is
  a law (the slate's north-star, `SLATE:222-247`).
- If forced lands strictly between floor and ceiling → **FORCED-READOUT-PARTIAL**; the `aux` forced-vs-
  empirical-template gap localizes whether the shortfall is `M`-nonstationarity (F2 vs F1, `SLATE:260-262`).
- If all forced are FLOOR-BOUND → **READOUT-LEARNED-LINEAR-CEILING** (if `Δ_nl≈0`, the diagnosis's case) or
  **READOUT-NONLINEAR-CEILING** (if `Δ_nl≥0.05`) — a hard honest finding that reshapes the architecture.

---

## 8. Honest gaps / non-claims

- **The verdict is NOT fired.** All forced-candidate outcomes are HYPOTHESIS. Only the machinery, the
  pre-cert (at verdict scale), the guards, the byte-faithfulness, and determinism are MEASURED.
- **Toy scale (N=28, A=2, numpy — not the engine).** The *geometry* transfers (linear-present, wrong-map,
  low-dim, high-variance modes); absolute accuracies do not. The port target is the engine Mouth on the
  info-PRESENT rolling task (`READOUT_DIAGNOSIS:213-217`).
- **C2's `Σ` is label-informed** (fit-stream within-class covariance) — a measured observable, flagged;
  the fully-`Σ`-free grade is C1. If C2 ≫ C1 the readout's forced-ness leans on the observable-`Σ`
  allowance (`SLATE:135-137`), reported as such.
- **The forced codebook uses the trained `K`** (the law *in context*), consistent with the slate's
  `settle_S` (`SLATE:114-120`). K is dynamical — this is a quenched-K readout of a settled state, labelled so.
- **Keystones untouched.** `z=4`, `K_BKT`, `R₀(2/π)=0.30320246` (`R0Interval.lean:248`, PROVEN-KERNEL) are
  cited only at their proven tier.

---

## 9. Provenance (every row read on disk this session, or cited through the doc that quotes it)

| Claim | Tier | Source (verified this session) |
|---|---|---|
| settle = clamped relaxation; restricted-energy gradient; unique on convex branch | PROVEN-KERNEL | `Foundation/Rung0_Substrate/BindingRelaxation.lean:90,148,164` |
| `R₀(2/π)=0.30320246` | PROVEN-KERNEL | `Foundation/Rung0_Substrate/R0Interval.lean:248` |
| LINEAR-PRESENT-WRONG-MAP: emg 0.508, lin 0.977, `Δ_nl=0`, gauge lift +0.019, PR≈4 | MEASURED | `READOUT_DIAGNOSIS_2026-07-08.md:19-34,91,106-136,151-163` |
| four two-sided metric guards pre-certified in the diagnosis | MEASURED | `READOUT_DIAGNOSIS_2026-07-08.md:63-77` |
| forced propagated-template = rank 1 (a+f+e-done-right); north-star; `M`=linear response of the law | DERIVED + HYPOTHESIS | `READOUT_CANDIDATE_SLATE_2026-07-08.md:98-151,213-247` |
| Σ = measured observable allowance; drifts to CHOSEN if re-estimated per context | DERIVED | `READOUT_CANDIDATE_SLATE_2026-07-08.md:135-137` |
| cos-overlap dilution = the program's 3rd metric bite; matched filter cures it | CARRIED | `READOUT_CANDIDATE_SLATE_2026-07-08.md:126-134`; `READOUT_PHYSICS_2026-07-08.md:149-156` (via slate) |
| Fiedler basis forced (coupling spectrum); DC mode dropped; PLM-fingerprint invariant | PROVEN-KERNEL (basis) + DERIVED | `READOUT_CANDIDATE_SLATE_2026-07-08.md:153-173` |
| emergent decode templates the INPUT codeword `enc.codeword(v)` (the failing floor) | DERIVED (read) | `rolling_ep.py:242-248` (READ-ONLY) |
| learned-linear head = ridge on `[cos,sin,1]` (the info-oracle ceiling) | DERIVED (read) | `rolling_ep.py:422-444` (READ-ONLY) |
| deployed Mouth = magnitude-only `|Δθ|`; restore `[cosθ,sinθ]` first | HYPOTHESIS/DESIGN | `LIVING_MIND_ARCHITECTURE_2026-07-06.md:130` (via `READOUT_DIAGNOSIS:165-168`) |

*One sentence: the readout the program keeps failing with — the emergent coordinate of the settle — is one
propagation operator from being FORCED; this rig templates the settled state against the dictionary run
through the substrate's own clamped relaxation, freezes both-way tokens and a verdict-scale metric guard,
and asks — with zero trained parameters — whether the mind can speak by a law. The verdict is armed and
GATED; this agent does not fire it.*
