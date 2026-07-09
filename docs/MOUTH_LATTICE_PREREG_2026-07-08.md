# MOUTH-AS-LATTICE — PREREG (the buildable rig)

*2026-07-08 · M-track (Mouth). Pre-registration of the rig `experiments/ep_kuramoto/mouth_lattice.py`, the
Build-phase instantiation of the theory doc `docs/MOUTH_AS_LATTICE_2026-07-08.md` §6. This doc FREEZES the
both-way tokens, the config, the metric pre-cert, matched-capacity, the guards, and the gate BEFORE any
scoring run. The rig's smoke (machinery only, NOT a verdict) has been fired; the verdict grid is GATED and
is NOT fired by the build agent — it launches only after this prereg is git-committed clean and
`--confirm-verdict` is passed (by the orchestrator or a later agent). `foundation/` is a NESTED git repo —
no `git add` from the parent, no commit; the orchestrator commits. Deterministic: numpy `default_rng` only,
NO raw `hash()`. Every `file:line` below was OPENED this session before being cited (INTEGRITY SCAR — an
instance once fabricated citations; never cite unread).*

**Tiers (never rounded up).** `PROVEN-KERNEL` [Lean, blessed-three `{propext, Classical.choice,
Quot.sound}`, no `sorry`] · `PROVEN-PAPER` · `DERIVED` [algebra/analysis shown] · `MEASURED` [frozen token +
sha] · `CARRIED` · `HYPOTHESIS` [what a fired verdict would decide] · `REFUTED`.

---

## 0. The anchors and the question (the hard constraint we honor)

The frozen verdict `READOUT-LEARNED-LINEAR-CEILING` (`78863ea`, `git show`-verified this session; body read
in full):

```
Δ=1  floor=0.508  ceiling=0.979  C1=0.487 C2=0.487 C3=0.487  Δ_nl=+0.000
Δ=2  floor=0.496  ceiling=0.877  C1=0.520 C2=0.513 C3=0.537  Δ_nl=+0.028
Δ=3  floor=0.535  ceiling=0.721  C1=0.528 C2=0.527 C3=0.516  Δ_nl=−0.025   (→ UNRESOLVED-INFO-ABSENT)
```

All three FORCED/physical readouts sit at the parameter-free **floor** (`0.487–0.537 ≈ chance`) while a
**learned-linear** map reads the **ceiling** `0.979`; `Δ_nl≈0` (nonlinearity contributes nothing). *The
discriminating projection cannot be DERIVED — it must be FIT.* The three-walls decomposition
(`READOUT_LEDGER_2026-07-08.md:99–105`, verified): **W1 dynamics** = the cancellation theorem
(`ROUTING-FAILS`); **W2 representation/separation** = `DG-FAILS-INFO-ABSENT` (`062cd39`) — the **gating
wall** (W3's result is conditional on it); **W3 decodability** = `READOUT-LEARNED-LINEAR-CEILING` —
**RESOLVED-BY-CONCESSION, scoped-to-toy**: a learned-linear map reads the ceiling on a toy vehicle whose
signal was planted, so its "closure" is conditional on the substrate separating at all — which is W2
(`ERRATA_2026-07-09.md` §E5).

**The Q3 question this rig answers empirically.** The theory doc (`MOUTH_AS_LATTICE_2026-07-08.md`) proves,
by algebra + the kernel, that the "learned-linear map" is — written the other way — a native
**output-oscillator layer with learnable complex `K`**, EP-trained, WTA-decoded. The rig converts that
derivation into **MEASURED both-way tokens**: *can a lattice mouth (a) reproduce the isomorphism, (b) be
EP-trained by the substrate's own rule, (c) WTA-decode by the settle, and (d) REACH the learned-linear
ceiling while decisively beating the parameter-free floor?*

---

## 1. What the rig implements (`experiments/ep_kuramoto/mouth_lattice.py`)

Reuses (READ-ONLY, imported at HEAD, never edited) `experiments/ep_kuramoto/rolling_ep.py`
(`Grammar/Substrate/Encoder/train_arm/score_heldout/_settle_forward_traj/wrap/attach_slices/enc_of`) — the
same scaffolding the sibling ceiling rig `readout_candidates.py` imports. Same verdict config as the ceiling
rig so the numbers are directly comparable (`READOUT_CANDIDATES_PREREG_2026-07-08.md:156–163`, verified:
`A=2, D=3, N_S=6, N_R=6, N_H=16, settle_iter=12, seeds=[0,1,2], gap_sweep=[0,1,2]`, primary Δ=1).

**(i) The output-oscillator layer.** `A` output units, each with a **complex** coupling `c_{a,r} = J_{a,r}
e^{iδ_{a,r}} = w^c_{a,r} − i·w^s_{a,r}` to the `N_R` readout sites, plus a real bias `b_a` (the coupling to
a reference site pinned at phase 0). The complex local field: `z_a(θ) = Σ_r c_{a,r} e^{iθ_r} + b_a`.

**(ii) Two readout MODES, one codebook `c`.**
- **PROJECTION** (phase clamped to the reference): `logit_a = Re z_a`. By the isomorphism
  (`MOUTH_AS_LATTICE §1.2`, DERIVED) this equals the learned-linear head's logit exactly; the rig FOLDS the
  standardized ceiling ridge into `(c, b)` and confirms `Re z_a == ridge logit_a` at the **logit** level
  (max residual, not merely argmax).
- **SETTLE-WTA** (phase free + lateral inhibition `K_lat<0`, `g = −K_lat > 0`). The output oscillators
  compete to align with the common reference under `E(ψ) = −Σ_a d_a cos ψ_a + g Σ_{a<b} cos(ψ_a−ψ_b)`,
  drive `d_a = Re z_a`; **token = which basin wins** (`argmax_a cos ψ*_a` at the ω-limit). When it settles
  cleanly the winner IS `argmax_a Re z_a` = the projection = the ceiling — *"the settle IS the decode"*.
  Negative `K_lat` is legal in the cosine energy (`kuramoto_bddBelow` bounds with `|K|`,
  `Kuramoto.lean:51–62`, PROVEN-KERNEL). The rig also reports the free-magnitude readout `argmax_a |z_a|`
  (`§1.3`) as a distinct diagnostic.

**(iii) EP training of `c` (the substrate's own rule).** `finiteTempEP` (`FiniteTempEP.lean:206–211`,
verified) is stated for a GENERAL finite type `ι` (`FiniteTempEP.lean:67`, `variable {ι} [Fintype ι]
[Nonempty ι]`) and a GENERAL energy `u` with **NO cosine anywhere** (`gibbsMeanOf`, `FiniteTempEP.lean:72`).
The rig instantiates `ι =` the finite OUTPUT-TOKEN microstate set `{0..A−1}`, energy `u_a = Re z_a` (the
local-field coherence output `a` feels), and a per-token cost `L_a`. Then
`∂_c⟨L⟩_free = −∂_λ|₀⟨∂_c u⟩_nudged = β·Cov(L, ∂_c u)` — the exact loss gradient in the Mouth couplings by
the SAME two-phase (free vs loss-nudged) contrast the substrate uses (mirrors
`rolling_ep.Substrate.ep_contrast`). The rig MEASURES: (a) the closed form equals a central
finite-difference of the loss (`≤ 2e-7`, matching the repo's `grown_encoder` FD gradcheck `1.95e-7`); (b)
the physical `±λ` two-phase estimator converges to it; (c) a **constant** loss yields **exactly zero**
gradient (no phantom gradient — the null side). EP then trains `c` by gradient descent on the token-Gibbs
loss.

---

## 2. Frozen both-way tokens (pre-committed BEFORE any scoring; each fires DETECT + REJECT in the
adjudicator self-test)

**Mechanism tokens (`MOUTH_AS_LATTICE §6`):**

| Token | Fires when (DETECT) | Two-sided guard (REJECT) |
|---|---|---|
| **`MOUTH-IS-LATTICE-EXACT`** | PROJECTION reproduces the learned-linear ceiling: `\|acc − ceiling\| ≤ 0.01` AND logit residual `≤ 1e-9` at Δ=1 | shuffled labels ⇒ the fitted projection reads chance |
| **`EP-TRAINS-THE-MOUTH`** | EP closed-form grad == FD-of-loss (`≤ 2e-7`) AND `±λ` two-phase == closed form AND EP-trained acc `≥ ceiling − 0.05` | CONSTANT per-token loss ⇒ EP grad `= 0` EXACTLY (no phantom gradient) |
| **`WTA-CLEAN-WINNER`** | SETTLE-WTA at `g > h₁h₂/m` decodes the decisive-margin planted toy to the stronger drive, cleanly | a planted TIE (`m=0`) ⇒ winner is random across seeds → NOT a spurious single winner |
| **`WTA-FAILS-3WAY`** | the three `§3.3` modes each fire as their OWN mode: `g<h₁h₂/(h₁+h₂)`→NO-WINNER/consensus; `h₁h₂/(h₁+h₂)<g<h₁h₂/m`→AMBIGUOUS/MULTIPLE; `m=0`→DEGENERATE | a CLEAN case is NOT misclassified as any failure mode (modes-distinct) |
| **`Δnl-NEUTRAL`** | `\|acc(SETTLE-WTA) − acc(PROJECTION)\| < 0.05` at Δ=1 (reproduces `Δ_nl≈0`) | planted **nonlinearly-separable-only** data (correct class rotated onto the imaginary axis) ⇒ magnitude `≫` projection → the token is REJECTED (proves it is not vacuous) |

**Top-level verdict (the north-star, both-way):** using the **native** mouth accuracy = EP-trained
couplings decoded by SETTLE-WTA (`lattice_mouth_acc`), at the primary gap over seed means:

| Verdict | Fires when |
|---|---|
| **`LATTICE-MOUTH-MATCHES`** | `lattice_mouth_acc ≥ ceiling − 0.05` AND `≥ floor + 0.05` (reaches the learned-linear ceiling; Q3's dichotomy dissolves — the mouth is lattice, trained by lattice law) |
| **`LATTICE-MOUTH-PARTIAL`** | `≥ floor + 0.05` but misses the ceiling (phase-nonlinearity / fit costs) |
| **`LATTICE-MOUTH-FAILS`** | no better than the parameter-free floor |
| **`VOID`** | pre-cert fail / info-absent (`ceiling − chance < 0.30`) / guard fail / matched-capacity fail — no adjudication earned |

**Predicted outcome (HYPOTHESIS — the verdict is NOT fired):** `MOUTH-IS-LATTICE-EXACT` fires (algebraic
identity, verified at logit level in smoke: residual `2.22e-15`); `EP-TRAINS-THE-MOUTH` fires (finiteTempEP
is exact — smoke FD residual `4.5e-12`, two-phase `3.7e-11`, null grad `0.0`); `WTA-CLEAN-WINNER` fires where
the drive margin clears `§3.2` and **fails into `WTA-FAILS-3WAY` exactly where W2 fails** (`m→0` at Δ≥2, the
ceiling's own decay); `Δnl-NEUTRAL` fires at Δ=1. The top verdict is predicted `LATTICE-MOUTH-MATCHES` at
Δ=1 (the native mouth reaches the fit ceiling by construction of the isomorphism + EP training) and to
**localize the W2 boundary** as the drive margin at which `WTA-CLEAN-WINNER` flips to `DEGENERATE-COLLAPSE`
at higher Δ. The rig's *value* is the both-way freeze — it converts `§1–4`'s derivations into MEASURED
tokens.

---

## 3. Anti-PPL metric pre-cert (hard-gated FIRST, AT VERDICT SCALE — two-sided)

The program has been bitten FOUR times by metric scale-sensitivity (PPL-blindness, eigengap-closure,
cos-overlap dilution, an n=8 below-chance artifact), so the guard is built in by construction:
`precert_mouth_metric(N_R=6, A=2, n_heldout≈250)` runs at the verdict scale and must, on planted `settled ≈
μ_a + noise` with KNOWN separable output-oscillator means:
- **DETECT** — nearest-oscillator, whitened matched filter, FIT projection, AND WTA all `≥ 0.85`;
- **REJECT** — on a planted null (labels ⊥ state) all four `≤ chance + 0.10`;
- **DILUTION sub-guard** — a few clean sites carry the signal, the rest are high-variance nuisance; the
  whitened matched filter recovers a margin the raw template loses (`acc_mf ≥ acc_near + 0.05`);
- **n-guard** — `n_heldout ≥ 32` (bounded away from the n=8 below-chance artifact).

A fail **ABORTS the verdict** before any scoring run (the `readout_candidates` idiom). Smoke result:
PLANTED `1.000/1.000/1.000/1.000` → DETECT; NULL `0.468/0.476/0.484/0.484` → REJECT; DILUTION `0.845 →
1.000` → MF≥raw; PASS.

---

## 4. Matched capacity · determinism · anti-triviality guards

- **Matched capacity (asserted numerically).** PROJECTION / ceiling-ridge / EP-trained mouth all carry
  `(2N_R+1)·A` fitted DOF (`N_R` complex couplings = `2N_R` reals + 1 bias, per class); FORCED baselines
  carry `0`. Asserted `dof_mouth == dof_ridge` and `0 < dof_mouth`. A lattice mouth beating a **smaller**
  head would be unfair (`READOUT_CANDIDATES_PREREG_2026-07-08.md:136–140`, verified). (At the verdict
  `N_R=6`: `(2·6+1)·2 = 26`.)
- **Determinism.** All randomness via `np.random.default_rng(seed)`; NO raw `hash()`. Re-run seed 0
  identical to `1e-12` (smoke: verified). `PYTHONHASHSEED`-independent by construction.
- **Anti-triviality guards (per mode, every seed).** Projection fit on SHUFFLED labels reads chance;
  projection and WTA on phase-RANDOMIZED states read `≤ chance + 0.10`. A `MATCHES`/`PARTIAL` that fails a
  guard ⇒ `VOID`.
- **Held-out generalization.** `K` trained on tr (seed 1000+); codebooks/heads FIT on a disjoint fit stream
  (3000+); EVERYTHING scored on a disjoint held-out stream (5000+). The emergent floor reproduces the
  deployed `rolling_ep.score_heldout` emergent acc byte-for-byte (smoke: `0.5000 == 0.5000`).

---

## 5. The verdict grid (frozen; NOT fired here)

`make_config("verdict")`: `A=2, D=3, N_S=6, N_R=6, N_H=16` (`N=28`), `settle_iter=12`, `epochs=25`,
`train_blocks=60`, `fit_blocks=250`, `ho_blocks=250`, `beta=1.0`, `ep_epochs=500`, `ep_lr=0.5`,
`wta_iter=80`, `wta_g_mult=1.5`, `seeds=[0,1,2]`, `gap_sweep=[0,1,2]` (Δ=1,2,3), **primary gap=0 (Δ=1)** —
where the ceiling-rig strong signal lives (`lin 0.979` vs `emg 0.508`). **Measured projected runtime ≈ 0.3
min** (`1.8 s/cell × 9 cells`, smoke-measured). Leave-one-out seed stability reported. Launch (post-commit,
by the orchestrator or a later agent — NOT the build agent):

```
python3 experiments/ep_kuramoto/mouth_lattice.py --run --confirm-verdict
```

The gate refuses until this prereg is `git ls-files`-tracked AND `git diff HEAD` clean; and the verdict
re-runs the pre-cert + the adjudicator self-test and ABORTS on any failure.

---

## 6. Provenance / tier summary (every `file:line` opened this session)

| Claim | Tier | Source (verified this session) |
|---|---|---|
| Learned-linear head ≅ complex output-oscillator codebook; `Re z_a == ridge logit_a` (logit level, smoke `2.2e-15`) | **DERIVED** (algebra) + **MEASURED** | `MOUTH_AS_LATTICE_2026-07-08.md §1.2`; rig `codebook_from_ridge` / `local_field` |
| `finiteTempEP` stated for GENERAL finite `ι` + GENERAL energy `u`, NO cosine | **PROVEN-KERNEL** | `FiniteTempEP.lean:206–211, 67, 72` |
| EP two-phase == FD-of-loss (`≤2e-7`); constant loss ⇒ zero grad | **DERIVED** + **MEASURED** (smoke) | `MOUTH_AS_LATTICE §2`; rig `gradcheck_mouth` (`4.5e-12` / null `0.0`) |
| WTA = cosine energy with negative `K_lat`; negative `K` legal (`bddBelow` uses `\|K\|`) | **PROVEN-KERNEL** | `Kuramoto.lean:36, 51–62, 79` |
| Clamped WTA settle ⇒ ω-limit ⊆ joint critical set (mod `hflow`); global non-uniqueness = the symbol set | **PROVEN-KERNEL** (conditional) | `BindingRelaxation.lean:90, 148, 164` |
| Symmetry-breaking of a degenerate pair by an asymmetric drive (the WTA seed) | **PROVEN-KERNEL** | `Growth.lean:233` (`differentiation_separates`) |
| Clean-winner `g·m > h₁h₂`; energy gap `2m`; three failure modes (Hessian) — reproduced by the settle | **DERIVED** + **MEASURED** (smoke) | `MOUTH_AS_LATTICE §3.2–3.3`; rig `wta_synthetic_selftest` |
| Phase-offset `δ_{a,r}` = fixed static bond-phase field on readout edges (EP-clean by time-independence; NOT curl-free — gauge-invariant content = its `(N_R−1)(A−1)` curls) | **DERIVED** + **CARRIED** | `MOUTH_AS_LATTICE §1.2/§4b`; `READOUT_LEDGER_2026-07-08.md:81–83` |
| Cancellation theorem (asymmetric bond's antisymmetric part cancels in the cosine energy) | **DERIVED-PAPER** (carried) | `READOUT_LEDGER_2026-07-08.md:40–44` |
| Ceiling `0.979` / floor `0.508` / `Δ_nl≈0`; W3 RESOLVED-BY-CONCESSION (scoped-to-toy, conditional on W2), W2 gates | **MEASURED** (frozen) | `78863ea`; `READOUT_LEDGER_2026-07-08.md:99–105`; `ERRATA_2026-07-09.md` §E5 |
| WTA decodes by basin = attractor-decision mechanism | **CARRIED** | `READOUT_NEUROSCIENCE_2026-07-08.md:107–135` (Wang 2002/08) |
| Verdict config matches the ceiling rig; matched-capacity DOF | **CARRIED** | `READOUT_CANDIDATES_PREREG_2026-07-08.md:136–140, 156–163` |
| All §2 tokens + top verdict | **HYPOTHESIS** (verdict NOT fired) | this doc §2; rig `adjudicate` |

**Honest non-claims.** (1) No verdict was fired; every §2 token is HYPOTHESIS until launch. (2) The smoke
(`N_S=5,N_R=5,N_H=8`, one seed) proves MACHINERY only and is deliberately below the info gate
(`ceiling−chance = 0.175 < 0.30` ⇒ smoke top-verdict `VOID`) — the *geometry* transfers, absolute accuracies
do not; the verdict scale reproduces the `0.979/0.508` anchors. (3) The native SETTLE-WTA competes on the
reference-projection drive `d_a = Re z_a` (the field at the reference phase, `§1.2`); the free-magnitude
`|z_a|` readout is a DISTINCT, weaker function for a projection-trained codebook and is reported as a
diagnostic, not a token basis — the rig does NOT claim `argmax|z_a|` reaches the ceiling. (4) The EP-trained
codebook optimizes the token-Gibbs surrogate, a DIFFERENT loss from ridge; the codebooks are not required to
be equal (cosine-similarity reported as aux) — only the accuracies and the gradcheck are token-bearing. (5)
The binding-atom coverage of WTA rests on `hflow` (the standing Flow-construction frontier;
`BindingRelaxation.lean:164`). (6) The reframe closes **W3 only**; **W2/separation (`DG-FAILS-INFO-ABSENT`,
`062cd39`) is untouched** — the Mouth-as-lattice reads what the substrate separated and cannot exceed the
(W2-bounded) linear ceiling; the top verdict is expected to DECAY `MATCHES → PARTIAL/VOID` with Δ, tracking
the ceiling's own `0.979→0.877→0.721` decay. (7) Keystones (`z=4`, `K_BKT`, `R₀(2/π)=0.30320246`) appear in
NO derivation above (anti-circularity: the `§3` clean-winner condition carries no canon constant).

*One sentence: the rig freezes the both-way tokens that convert "the mouth is more lattice, trained by
lattice law" from a derivation into a MEASUREMENT — the isomorphism at the logit level, the finiteTempEP
gradient by the substrate's own two-phase contrast, the WTA decode by the settle with its three named
failure modes, and the north-star `LATTICE-MOUTH-MATCHES` verdict — all guarded by an anti-PPL two-sided
pre-cert at verdict scale, and all GATED so the build agent never fires the verdict.*
