# LM-HELLO v3 — PRE-REGISTRATION (read the flux + give the substrate memory)

*The third run of the transformer-teaches-lattice loop: can a resonance substrate acquire task competence
from a frozen transformer teacher through physics-legal learning, when we READ THE FLUX (a time-resolved
response-trajectory readout) and give the substrate MEMORY (the anchored winding-ring latch structure)?*

*Rig: `experiments/lm_hello/lm_hello_v3.py` (OWN NEW file; v1/v2 files untouched and read-only). Packet
`LM-HELLO-V3` (scout — the active-WIP cap is saturated; scout-entry per the LM-HELLO-V2 precedent, flagged
for the orchestrator). Claims `LM-HELLO-EXISTENCE`, `LM-EP-LOCAL-LEARNING`, `LM-TEMPORAL-CREDIT`
(conditional branch only). numpy + torch (teacher + BPTT control only); NO lake, NO engine, NO git write
from the rig; the authoring agent commits (foundation is a nested repo). The rig REFUSES `--run
--confirm-verdict` unless THIS file is git-committed clean (`prereg_committed()`, the
`w2_intervention.py:531-547` idiom carried through v1/v2). Authoring date 2026-07-19; filename keeps the
arc's 07-18 date stamp per the orchestrator's task assignment.*

**Tiers (never rounded up).** `MEASURED` · `CARRIED` · `DERIVED` · `PROVEN-KERNEL` · `HYPOTHESIS` ·
`DESIGN-CHOICE` · `REFUTED`.

**Status at authoring: SMOKE-BUILD + DEVELOPMENT prereg.** Bars are pinned AS RULES (§7); the numeric
anchors (`majority`, `pooled`, `bptt_ceiling`, `reservoir-with-flux`) are measured by the calibration
pilot BEFORE any arm is scored and frozen into §8, then this file is re-committed before the arms run.
**The authoring agent runs `--smoke`, `--calibrate`, `--dev` only (HOLD the frozen verdict); a FROZEN
≥5-seed verdict requires separately-assigned fresh referees per protocol and is NOT self-supplied.**

---

## 0. Why v3 exists — three vehicle deaths and one counterexample (all CARRIED, all read before design)

1. **v1** (`docs/LM_HELLO_PREREG_2026-07-18.md` §12; rig `experiments/lm_hello/lm_hello.py`): the loop ran
   end-to-end but the vehicle was degenerate — a 53%-majority task scored against `chance = 1/M`; every
   arm collapsed to majority-class prediction. The fresh referee (`docs/REFEREE_LM_HELLO_2026-07-18.md`,
   commit `886f1d1`) refuted the diagnosis and mandated repairs R1–R7 (balanced labels; empirical-majority
   floor + majority-class control arm; feature-collapse guard; imbalance-proof feasibility gate; the
   lattice must beat the static pooled probe; gradchecks at the VERDICT config). **All seven are inherited
   here (§6).**
2. **v2** (`docs/LM_HELLO_V2_PREREG_2026-07-18.md` §7/§12; rig `experiments/lm_hello/lm_hello_v2.py`): on
   the repaired balanced vehicle, **VOID-INFEASIBLE** — even BPTT (0.382) failed the majority+0.15 gate
   (0.503), and all four EP arms collapsed identically to a single-class readout at 0.326 (`pred_max
   1.000`, `feat_std 0.021`). THE WALL, named: **the carried vector-Kuramoto settle with a TERMINAL-STATE
   readout has no usable sequence memory** (BPTT capped 0.39–0.44 across every substrate size swept).
   Third independent death of this vehicle class (with rolling_ep's EAR/MOUTH VEHICLE-INFEASIBLE,
   `HANDOFF_JUDGMENT_2026-07-06.md:748-755`).
3. **The counterexample that designs v3** (receivability line, compression repo): the SAME substrate
   family extracts temporal structure almost perfectly when you read its **response trajectory** instead
   of an equilibrium endpoint. `coherence-lattice-compression/docs/analysis/STATIC_VS_LATTICE_2026-07-18.md`:
   the equilibrium-lattice trajectory read is **LATTICE-NECESSARY on 3/3 hard cells** (+0.062/+0.202/+0.064
   CONFIRMED) while every static readout fails; `LOHE_DRIVEN_R2_2026-07-18.md`: driven, criticality-held
   arms CONFIRMED (+0.148/+0.146, 5-seed CI, confound-hardened) while the equilibrium-endpoint arm FAILED.
   The feature machinery is `scripts/analysis/lohe_driven_r2.py:78-82` (`BASE_FEATURES`/`FLOW_FEATURES`)
   and `run_lohe` (`:140-221`) — order parameters, alignment-to-drive, energy/dissipation, settle timing,
   time-series asymmetry, computed ACROSS the drive. **Equilibrium endpoints lose; flux wins. v1/v2 read
   only the endpoint.**
4. **The memory substrate** (`docs/SUBSTRATE_MULTISTABILITY_SEARCH_2026-07-17.md` +
   `docs/REFEREE_SUBSTRATE_PROBES_2026-07-17.md` U3): the two-ring anchored substrate holds ≥4 ROBUST
   decoder-distinct basins at `K_int=0.9` (7/9 robust — the referee-narrowed cell; K=0.3's raw 7 is 3
   robust, below bar), and content-addressed write pulses latch it (`docs/STEER_INTEGRATION_2026-07-17.md`:
   full-state content write arrival 1.000 + latches; **band-only cue fails to latch, 0.125** — carried
   here as a design warning, §3). The single-ring branch set is Lean-certified:
   `Foundation/Rung0_Substrate/CycleWinding.lean:128` (`c9StrictBranches = {-1, 0, 1, 2}`) and the
   capstone `c9Principal_cos_pos_iff_mem` (`:209`). **Latches ARE memory.**
5. **The conditional eligibility rung** (`docs/OVERLAY_LEARNING_LAW_2026-07-10.md` §2.1/§3; v2's drafted
   eligibility machinery, `lm_hello_v2.py:294-311,589-617`): held CONDITIONAL — run and interpreted ONLY
   if the repaired static rung shows genuine (non-collapse, above-floors) pairing-INdependence (§7).

## 1. The question

> On a vehicle whose READOUT consumes the time-resolved response trajectory (the flux) and whose SUBSTRATE
> carries discrete persistent latch traces (the winding rings), does the **certified two-settle EP
> contrast on couplings** — the static rung, per the v2 conditional structure — acquire **reliable,
> non-collapse, above-floor, pairing-dependent** M-way competence from a frozen transformer teacher,
> beating a frozen-K reservoir READ THE SAME WAY? LEARNING must add; the flux readout alone must not be
> the whole story.

## 2. Task — balanced constant-bag "gappair" (DESIGN-CHOICE, calibrated & disclosed)

v2's tailpair, generalized with a memory gap. Vocabulary: `n_filler` filler ids + `C` value-token ids
(value-token `j` carries value `j`). Each length-`T` sequence: an **ordered value pair** `(a, b)`, `a ≠ b`,
with `a` at position `T−2−g` and `b` at position `T−1` (`g` filler tokens between them); the remaining
`C−2` value tokens at random earlier positions, so the **bag of values is CONSTANT** (all `C` present
exactly once). Label `y = LUT[a, b]`, with v2's **balanced non-symmetric LUT** (`lm_hello_v2.py:137-152`,
copied with citation): uniform label marginal (majority ≈ chance, R1/R2) and `LUT[a,b] ≠ LUT[b,a]` (order
fully load-bearing). A mean-pooled probe on raw embeddings is at chance BY CONSTRUCTION (constant bag).

- `g = 0` reduces exactly to v2's tailpair. `g ≥ 1` makes the `a`-trace survive `g` intervening filler
  settles before the binding window — **memory is the knob**. The calibration (§8) sweeps `g` and selects.
- Fixed tail placement is a DESIGN-CHOICE: the flux decoder's features are position-indexed, so fixed
  positions keep the linear decoder's job honest (interaction, not alignment); the scattered remaining
  value tokens randomize the early windows.
- **Why the interaction is the load-bearing nonlinearity for a FLUX readout:** with per-window features, a
  linear decoder can read WHICH token drove window `t` directly — but `y = LUT[a,b]` is a 2-way
  interaction, and a linear map on concatenated per-window features cannot represent a product of window
  `t_a` and window `t_b` identities. The ONLY way the label becomes linearly decodable is if the
  substrate's response in the `b`-window (and after) is **jointly** shaped by the carried/latched trace of
  `a` — binding through the dynamics. That is exactly the claim under test, and it is what the latch rings
  are for.

VERDICT/DEV sizing: `C = M = 3` (chance 1/3), `T` and `g` frozen by calibration (§8). Teacher: v2's
purpose-trained 2-layer transformer (`lm_hello_v2.py:211-254`, copied with citation), frozen; supplies
embeddings (ear) + per-example argmax decisions (nudge targets; teacher accuracy reported — D3 carried).

## 3. Substrate — driven region + latch rings (the memory-bearing vehicle)

*[AMENDED by D-V3-10(iv), pre-arm: the latch probes came back dead (rings unwritable at window scale,
κ_w up to 6) and the latch-ON cell failed the K-gradcheck pre-cert — the ring element is DROPPED from
the verdict vehicle by its own gates; §8 history. The memory that operates in the verdict vehicle is
the carried driven-region state, read time-resolved through the flux. The text below is the original
pre-registered design, kept for the record.]*

`N = N_E + N_R + N_H + 2·n_ring` free oscillators. Bands: ear `E`, readout `R`, hidden `H` (dense
learnable symmetric `K`, v1's `FreeSubstrate` construction, `ear_mouth_training.py:67-135`), PLUS two
**anchored frustrated winding rings** (n_ring=9, w=2, M=5) as latch sectors:

- **Ring structure (FIXED, not learned):** nearest-neighbour bonds at `K_CONS = 2.0` with a twisted
  closing bond (offset `δ = 2π·w/M = 4π/5`), implemented as an antisymmetric phase-offset matrix so the
  energy stays a well-defined symmetric cosine energy `H = −Σ_{i<j} K_ij cos(θ_i − θ_j − δ_ij)`
  (`δ_ji = −δ_ij`; the twisted-XY form of the parent corpus). One site per ring is soft-pinned by a Zeeman
  field (`h_pin = 2.0`) — the FREE-substrate analog of the certified anchor (no hard clamps; the
  hard-clamp-zero-gradient wall, v1 prereg §0). Branch structure: winding `q ∈ {−1, 0, 1, 2}` with
  per-bond residual `(2πq − 4π/5)/9`, positive cosine curvature — exactly `CycleWinding.lean:128/:209`.
  **Scope honesty:** the Lean result certifies the isolated anchored ring's branch set; the rings COUPLED
  to a driven medium is a new configuration whose latch behavior is measured, not assumed (§8 latch probe).
- **Learnable coupling `K` (the RECEIVE/LEARN element):** dense symmetric on `(E ∪ R ∪ H)²` (E–E
  un-zeroed, v1 D2) plus cross-bonds `ring ↔ (R ∪ H)` (init `N(0, 0.15)` — small enough that latch
  structure survives at init; measured in the latch probe). EXCLUDED from learning: ring-internal bonds,
  ring↔ring cross-sector bonds, ring↔E bonds (rings are latch anatomy and independent sectors; the ear
  reaches them through the medium). One boolean mask defines the learnable edge set; the SAME mask governs
  the EP update and the BPTT arm.
- **Settle:** T=0 gradient relaxation with the Lipschitz-bounded step (v1 `FreeSubstrate.settle`,
  extended with the offset matrix and the pin; licensed by `drivenEnergy_bddBelow`, `Zeeman.lean:107`, and
  `zeeman_hasGradientAt`, `Zeeman.lean:129` — the pin and ear are both Zeeman terms). θ carried across
  token windows (within-sequence recurrence), as in v1/v2.

**Does the drive write latches naturally, or is a write mechanism needed? (resolved honestly, per the
mandate.)** The STEER result warns that a band-local cue could not flip medium-carried basins (0.125
arrival). Here the geometry differs — the basins ARE the rings (no 424-site bulk carries them), and the
question is whether ear-driven forces through the learnable cross-bonds flip ring windings
content-dependently. The §8 **latch probe** measures, BEFORE any arm: (i) per-window flip rate of each
ring's winding; (ii) content dependence (does the flip distribution differ by driving token?); (iii)
persistence (does an early-window winding survive `g` filler windows?). **Pre-registered decision rule:**
if natural writing shows content-dependent flips with persistence, run with no write mechanism; if flips
are dead or content-blind, enable the **token-keyed transient write pulse** (DERIVED from the measured
STEER mechanism, `STEER_INTEGRATION_2026-07-17.md` DEV-1/DEV-3): during the first `n_pulse` iterations of
each token window, an additional transient Zeeman drive on ring sites toward token-keyed phases
`p_i(tok) = wrap(G @ u_tok)` (`G` a fixed random projection of the teacher embedding, like the ear's JL
map), strength `κ_w`, OFF thereafter — forward, local, input-channel-only (no learned parameters, no
backprop), identical in every arm and in free AND nudged settles. Whichever branch the probe selects is
frozen into §8 and disclosed.

## 4. Readout — THE FLUX (time-resolved trajectory features + an EP-exact affine decoder)

*[AMENDED by D-V3-10(i), pre-arm: the verdict feature family is the SUMMARY family — per window
`[R_R, R_H, R_E, align_E, q̂_1, q̂_2, disp, settle_frac]`, plus the per-site `cos θ_R, sin θ_R` block
at the TERMINAL window only. Round 1 measured the table below's per-site-per-window family as an
echo-state readout (reservoir oracle 0.91–1.00) — no room for the learning question. §8 history.]*

Per token window `t` (T windows), from the window's settle trajectory and terminal state `θ*_t`
(lohe_driven_r2 feature family, transplanted to bands):

| # | feature | of what | smooth? | in nudge? |
|---|---|---|---|---|
| 1 | `cos θ*_R`, `sin θ*_R` (per-site, 2·N_R) | window equilibrium | yes | **YES** |
| 2 | `R_R` (readout-band order amplitude) | window equilibrium | yes | **YES** |
| 3 | `R_H`, `R_E` (band order amplitudes) | window equilibrium | yes | no |
| 4 | `align_E` (mean cos(θ_E − φ_ear(tok_t))) | window equilibrium | yes | no |
| 5 | `q̂_1, q̂_2` (ring windings, Σ wrapped diffs / 2π) | window equilibrium | **π₀ (locally constant)** | no (zero a.e. gradient) |
| 6 | `disp_t` (mean per-iter mean \|wrap Δθ\|) | window PATH | path stat | no (not an equilibrium observable) |
| 7 | `settle_frac_t` (fraction of iters to quiescence) | window PATH | path stat | no |

Sequence feature vector `F = concat_t f_t` (dim `D = T·(2·N_R + 7)`). **Decoder (the mouth):**
`u_a = Σ_d W_da F_d + b_a`, Gibbs `p = softmax(β·u)`, task cost `C = Σ_a p_a L_a` — affine-in-parameters,
so the certified mouth EP closed form applies verbatim with one flat feature block:
`∂⟨L⟩/∂W_da = β·E[F_d · p_a·(L_a − L̄)]`, `∂⟨L⟩/∂b_a = β·E[p_a·(L_a − L̄)]` — the same algebra as
`ear_mouth_training.ep_grad_closed` (`:255-270`; `mouthCouplingEP_affine`, `Mouth.lean`), generalized from
the `[cos,sin,r]` block structure to a generic feature vector. **This generalization is gradchecked
EXACTLY (cos > 0.999, residual < 2e-4, null ≡ 0) at the verdict config before any arm runs (§9).** The
step size stays β-normalized (v1 D6, applied identically to every arm).

## 5. Learning — per-window certified EP contrasts (the nudge-placement resolution)

*[AMENDED by D-V3-10(ii), pre-arm: the window-t nudge cost C̃_t now spans ALL smooth equilibrium
features of window t's block (R_R, R_H, R_E, align_E, + terminal cos/sin) — forces on the R, H, E
bands; truncation T2 below is thereby CLOSED; T1 (carry) and T3 (π₀/path) remain and are measured by
the §8 config gradcheck (0.649).]*

**The design tension, resolved explicitly.** The certified contrast (`FiniteTempEP.lean:206`:
`∂_K⟨L⟩ = β·Cov_free(L, ∂_K u)`, estimated by the symmetric `±β` two-settle) is an EQUILIBRIUM statement;
the flux loss depends on T window equilibria plus path statistics. Resolution — the **ep_window idiom**
(`ep_vehicle.py:273-283`: free settle from carried state; symmetric ±β nudges warm-started from the free
endpoint; only the free state is carried):

1. **Free pass** over the whole sequence (θ carried; latch pulses if enabled), recording every window's
   equilibrium `θ*_t`, ear field, and features. Compute the Gibbs coefficients ONCE from the full free
   feature vector.
2. **Per-window nudged pair:** for each window `t`, re-settle from `θ*_t` (holding window `t`'s ear
   field; pulse already off at the window end — disclosed) under `lam = ±β` with the nudge force
   `∂C̃_t/∂θ_R`, where `C̃_t(θ)` is the Gibbs task cost as a function of window `t`'s R-band smooth
   features (rows #1–2 of §4) with every OTHER window's features FROZEN at their free values. The force is
   state-dependent (p recomputed along the nudged descent — the exact augmented energy `H ± β·C̃_t`), RAW
   single-β (v1 D7: `coef = p·(L−L̄)`, no β factor in the force; the physical nudge enters once via
   `lam=±β`).
3. **Per-window contrast** on learnable edges: `m_t = (dHdW(θ_p,t) − dHdW(θ_m,t))/(2β)` with
   `dHdW_ij = −cos(θ_i − θ_j)` (`ep_vehicle.py:228`; offsets are zero on learnable edges), symmetrized,
   masked to the learnable set. **Update:** `K ← K − lr_k · mean_t m_t` per example batch, re-symmetrized,
   masked.

**Disclosed truncations (what the estimator does NOT capture), and how their aggregate cost is measured:**
- **T1 — carry credit.** `m_t` estimates the loss gradient THROUGH window `t`'s equilibrium only; the
  dependence of later windows on `K` through the carried state is dropped. This is exactly the e-prop
  truncation (`OVERLAY_LEARNING_LAW_2026-07-10.md` §2.1: bias grows with temporal depth) — forward, local,
  no backward pass.
- **T2 — non-R smooth features** (`R_H`, `R_E`, `align_E`): consumed by the decoder, not nudged (the
  certified pattern nudges the readout band only; v1 §3).
- **T3 — π₀ and path features** (`q̂`, `disp`, `settle_frac`): readable but not creditable — winding is
  locally constant (the known π₀ credit wall, `OVERLAY_LEARNING_LAW` §1.3) and path stats are not
  equilibrium observables.

The aggregate direction quality of the truncated estimator is measured by **`gradcheck_k` AT the verdict
config** (R6): central FD of the TOTAL held loss w.r.t. probed learnable edges vs the summed per-window
contrast, ≥4 sequences, operating-depth value reported honestly (gate `cos ≥ 0.5`, direction-only;
DERIVED-approximate).

### EP-legality accounting (mandatory)

| Element | Trained? | Update law | Status |
|---|---|---|---|
| Learnable `K` (dense block + ring cross-bonds) | YES (arms a/c) | per-window symmetric two-settle contrast, summed over windows | **CERTIFIED estimator per window** (`FiniteTempEP.lean:206`); window-sum = **DERIVED-approximate** (T1–T3 truncations, gradchecked at config) |
| Decoder `W, b` on flux features | YES (all arms) | generalized affine EP closed form (delta rule) | **PROVEN-exact algebra** (affine-in-parameter; gradchecked exact at config) |
| Ring bonds, twist offsets, pins | NO (structural) | — | FIXED substrate anatomy (CARRIED from the certified multistable family; coupled-config behavior MEASURED §8) |
| Ear `(h, φ)` (embedding JL Zeeman) | NO (frozen) | — | CARRIED (v1 D1; isolates the coupling-learning claim) |
| Write pulse (if enabled) | NO (input protocol) | — | DERIVED mechanism (STEER-measured); forward/local; identical across arms and settle phases |
| BPTT (arm d) | control only | autograd through the unrolled settle+features | **EXCLUDED-AS-ILLEGAL** for the claim; feasibility control only |
| Any per-edge backward signal / reverse costate | — | — | FORBIDDEN (adjoint trap, `OVERLAY_LEARNING_LAW` §1.1) |

## 6. Inherited referee repairs (R1–R7, all live)

R1 balanced LUT (v2 `_balanced_lut`); R2 empirical majority floor + majority-class control arm; R3
feature-collapse guard (`pred_max > 0.85` on a majority of seeds ⇒ `collapsed`, cannot read as
competence); R4 imbalance-proof feasibility gate (`bptt_ceiling ≥ majority + 0.15`); R5
`floor = max(majority, pooled)` — the treated arm must beat the static pooled probe; R6 gradchecks at the
ACTUAL config over ≥4 sequences; R7 report only emitted tokens, no narrative promotion.

## 7. Arms and bars (frozen RULES; anchors from §8)

**Arms** (identical substrate seed, ear, feature set, epoch budget, learning rates, settle depth,
selection budget; they differ ONLY in the axis under test):

- **(a) FULL** — `K` by per-window EP contrasts (teacher-paired nudges); decoder by the delta rule.
- **(b) FROZEN-K + FLUX** — `K` frozen at init (reservoir); decoder trained. *The strong control the
  mandate names: flux features on a random substrate may be potent; CONFIRMED requires beating it.*
- **(c) SHUFFLE** — as (a) with nudge targets shuffled (pairing broken); decoder trained normally.
- **(d) BPTT-CEIL** — backprop through settle+features trains `K` (same mask) + decoder. Feasibility.
- **(e) MAJORITY** — the trivial argmax-marginal predictor (R2), from calibration.
- **(f) ELIG** — v2's eligibility-gated rule (trace `ê` gating the per-window modulators, norm-matched),
  RUN AND INTERPRETED ONLY under `V3-PAIRING-INDEPENDENT` (the v2 conditional, referee-mandated).

**Bars.** `floor = max(majority, pooled)`; `MARGIN = 2·quantum` (quantum = observed held-out std across
seeds, ≥1e-3, measured before adjudication); `MARGIN_FEAS = 0.15`; collapse per R3. Dev tier: ≥3 seeds.

- **VOID-INFEASIBLE** — `bptt_ceiling < majority + MARGIN_FEAS`. No EP result interpretable. If NO
  configuration in the §8 calibration budget is feasible, that is the decisive reportable finding about
  the substrate family (pre-registered honest outcome) and the arms do not run.
- **V3-COLLAPSE** — arm (a) collapses (R3) on the balanced vehicle.
- **V3-NO-COMPETENCE** — arm (a) non-collapse but `≤ floor + MARGIN`.
- **V3-PAIRING-INDEPENDENT** — `a > floor + MARGIN`, non-collapse, but `≤ shuffle + MARGIN`. Triggers
  arm (f) interpretation (the ONLY branch that does).
- **V3-RESERVOIR-SUFFICIENT** — `a > floor + MARGIN`, `> shuffle + MARGIN`, non-collapse, but
  `≤ frozen_k + MARGIN`: the flux readout is the story; learning adds nothing (a real, diagnostic result).
- **V3-CONFIRMED** — `a > floor + MARGIN` AND `a > frozen_k + MARGIN` AND `a > shuffle + MARGIN`,
  non-collapse. The first evidence that a resonance substrate can be TAUGHT by a transformer through
  certified physics: learning adds, over the strongest readout control, pairing-dependently, above every
  floor.

Eligibility branch (only under V3-PAIRING-INDEPENDENT): `ELIG-CONFIRMED` (`f` beats floor, b, c, AND
`a + MARGIN`, non-collapse) / `ELIG-NEUTRAL` / `ELIG-NOT-TRIGGERED` — v2 §6 semantics.

**Symmetric selection.** Hyperparameters (`lr_k`, `lr_mouth`, epochs, `β`, settle_iter, pulse params) are
frozen HERE from the calibration pilot (which uses BPTT/reservoir/latch probes and non-verdict seeds, not
the EP arms' held-out scores); every arm receives the identical frozen config; no arm tunes on the graded
split. TRAIN (seed 100), HELD-OUT (seed 300) disjoint streams; task instance `Task(seed=0)` with the
held-out marginal verified ≈ uniform (R1 check).

## 8. Calibration (mechanism, disclosed — NOT a verdict; anchors frozen here before arms)

The BPTT-feasibility search is **mechanism-not-statistics** and its full grid is disclosed: task gap
`g ∈ {0, 1, 2}` × latch rings {on, off} × write pulse {off, on-if-probe-demands}; plus the latch probe
(flip rate / content dependence / persistence) that decides the write mechanism per §3. Selection rule,
pre-registered: choose the config with `bptt_ceiling ≥ majority + 0.15` that maximizes first `g`
(memory load), then the reservoir gap (`bptt_ceiling − reservoir_flux_ceiling`); prefer latch-on iff it
does not reduce feasibility. If no cell is feasible → VOID-INFEASIBLE, arms do not run, and the negative
is reported with the full grid.

**THE DISCLOSED CALIBRATION HISTORY (D-V3-10 — mechanism-not-statistics; every round on disk; no arm
had been scored when any of this was decided).** Round 1 (pre-registered grid, per-site-per-window
features, settle 10): every latch probe DEAD (rings never flip, MI 0.000, at κ_w up to 2.0); the
frozen-reservoir ORACLE saturates the task (0.91–1.00) — the per-site flux family is an echo-state
readout and leaves learning no room; BPTT arm under-optimized (0.35–0.60 < oracle). Round 2
(feature family amended to the receivability line's own SUMMARY family — per-window `[R_R, R_H, R_E,
align_E, q̂, disp, sfrac]` + per-site cos/sin at the TERMINAL window only; settle 20; BPTT repaired
with frozen standardization + head-lr; grid extended by `C=4`): all C=3 cells FEASIBLE (BPTT
0.79–0.94 ≫ majority+0.15) — **the v2 wall is broken by the flux readout** — but reservoir room ≈ 0
everywhere and K-gradcheck at config 0.22 (R-band-only nudge left most of the loss's θ-dependence
uncredited). Round 2b (estimator repairs, both PRE-ARM): the nudge extended to ALL smooth equilibrium
features of the window block (`H ± β·C̃_t` with C̃_t any smooth function — the theorem's own scope;
T2 truncation closed), and the settle deepened to 60 (toward the certified contrast's equilibrium
premise; depth curve cos 0.35@40 → 0.66@60, reproducing v1's depth pattern). Latch probe round 2
(κ_w up to 6, n_pulse 12, settle 20): rings STILL never flip — **window-scale drives cannot write
ring latches** (third member of the STEER band-cue-negative family); the latch-ON cell also FAILS
the K-gradcheck pre-cert (0.348 < 0.5). By the pre-registered gates the ring-latch element is
DROPPED from the verdict vehicle: the memory that works is the carried driven-region state read
through the flux. Full artifacts: `lm_hello_v3_calib_round1.json`, `lm_hello_v3_calib.json`,
`gradcheck_decomp.json`, `gradcheck_depth.json`, `gradcheck_selected.json`, `gradcheck_g1latch0.json`,
`depth60_grid.json` + logs.

**FROZEN ANCHORS (measured; committed BEFORE any arm is scored):**

```
selected config           = C=M=3, T=8, g=1, gappair, latch=OFF, pulse=OFF, settle_iter=60,
                            beta=0.02, N=(N_E,N_R,N_H)=(10,10,12), feature family = round-2 summary
chance                    = 0.333
majority-class rate       = 0.380   (held-out n=300 empirical marginal; balanced LUT, +1.7sigma sample)
teacher accuracy          = 0.999
pooled linear probe       = 0.363   (constant bag: ~chance by construction — R5 floor is beatable)
floor = max(maj, pooled)  = 0.380
BPTT ceiling              = 0.993   (depth-60, seed 0; >= majority + 0.15 = 0.530 -> FEASIBLE)
reservoir-with-flux ceil  = 0.993   (frozen-K + ORACLE logistic probe on the SAME flux features)
latch probe               = 0 flips / MI 0.000 bits at kappa_w in {0, 4, 6} -> rings unwritable; latch
                            dropped by gates (see history above)
mouth gradcheck (flux)    = EXACT: cos 1.000000, resid 1.3e-11–1.5e-11, null <= 1.5e-19 (all configs)
K gradcheck @ config      = cos_mean 0.649 over 6 seqs [0.846, 0.522, 0.826, 0.380, 0.663, 0.658]
                            (>= 0.5 gate PASSES; honest operating-depth value, direction-only)
```

**ROOM DISCLOSURE (load-bearing for reading any positive):** at every feasible cell the reservoir
ORACLE ties or beats BPTT (selected cell: 0.993 vs 0.993) — with a perfect readout, a frozen random
substrate already solves this task family from the flux. The pre-registered existence question is
therefore the MATCHED-BUDGET one (§7): does EP coupling-learning add over the frozen reservoir when
both use the identical EP-legal delta-rule readout? A V3-CONFIRMED here is scoped to that budget
(CLEAN_RIG rule 10) and the oracle numbers are reported alongside, always.

Calibration health targets (pre-registered): teacher high ✓ (0.999); pooled ≈ chance ✓ (0.363);
majority ≈ chance ✓ (0.380); `bptt_ceiling > majority + 0.15` ✓ (0.993); `reservoir_flux <
bptt_ceiling − 0.10` ✗ — NOT met anywhere in the budget (disclosed above; the claim is scoped
accordingly); K-gradcheck ≥ 0.5 at config ✓ (0.649).

## 9. Metric pre-cert (HARD-GATED FIRST; any fail → VOID before any arm)

- **Generalized mouth gradcheck** (flux feature block): planted → closed form == FD on a probed parameter
  subset + all biases (`cos > 0.999`, resid `< 2e-4`); null constant cost → grad ≡ 0 exactly.
- **K gradcheck at the verdict config** (R6): ≥4 sequences, operating depth, `cos ≥ 0.5`, honest value
  reported (never the smoke number).
- **Latch probe** (§3/§8): mechanism report; decides pulse branch BEFORE arms.
- **Reachability selftest**: synthetic arm dictionaries fire every verdict token through the adjudicator.
- **Collapse guard live** in every scored arm (R3).

## 10. Pre-registered honest outcomes (both-way)

Any of: **V3-CONFIRMED** (first teacher→lattice existence proof through the certified channel on a
measurement-endorsed vehicle); **V3-RESERVOIR-SUFFICIENT** (the flux readout, not learning, is the story —
scopes the receivability result into the tutelage program); **V3-PAIRING-INDEPENDENT** (→ eligibility
branch, the only path that licenses `LM-TEMPORAL-CREDIT` work); **V3-NO-COMPETENCE** / **V3-COLLAPSE**
(the EP rule cannot use a vehicle even BPTT can — the sharpest possible localization of the wall to the
LEARNING RULE, since the readout and substrate are now measurement-endorsed); **VOID-INFEASIBLE** (no
feasible configuration exists in budget — a decisive statement about the substrate family, reported with
the full grid). All are worth having. A FROZEN verdict awaits separately-assigned fresh referees who can
return FATAL.

## 11. Disclosed deviations / caveats

- **D-V3-1** Filename keeps the 07-18 arc date per the task assignment; authored 2026-07-19.
- **D-V3-2** The per-window contrast drops carry credit (T1) and non-R/π₀/path credit (T2/T3) — the
  aggregate cost is measured by the config gradcheck, not assumed away.
- **D-V3-3** Path features (`disp`, `settle_frac`) and winding features are consumed by the decoder in
  EVERY arm identically; their K-dependence is invisible to the EP update (disclosed; BPTT sees it
  through `disp`; winding/settle_frac are zero-gradient a.e. for BPTT too).
- **D-V3-4** The nudged re-settle holds the window's ear field with the pulse OFF (the pulse is transient
  and has ended by the window's free equilibrium; free and nudged phases share the identical drive
  protocol from that state).
- **D-V3-5** Ring-coupled-to-medium latch behavior is measured (latch probe), not certified; the Lean
  branch set covers the isolated anchored ring.
- **D-V3-6/D6/D7** carried from v1: β-independent mouth step; single-β raw nudge force; the `1/(2β)`
  contrast scale is a direction-preserving rescale absorbed into `lr_k` (v1 referee note) — only the
  descent DIRECTION is claimed, verified by the config gradcheck.
- **D-V3-7** Task instance fixed (`Task(seed=0)`) across seeds (substrate init varies); balanced LUT +
  uniform-marginal check make this safe (v1 referee (b) addressed); disclosed.
- **D-V3-8** The eligibility arm (f) reuses v2's drafted machinery adapted to per-window modulators; it
  is DERIVED-not-certified and runs only under its trigger.
- **D-V3-9** CLR / dynamical-K medium selection out of scope (fixed learned `K`); the content-K
  Laplacian-normalized form (`CONTENT_K_ENERGY_THEORY_2026-07-17.md`) is available but NOT used here.
- **D-V3-10** (calibration-driven design iteration, ALL pre-arm, fully disclosed in §8): (i) feature
  family amended from per-site-per-window to the receivability line's summary family + terminal
  per-site block, after round 1 showed the per-site family saturates the reservoir oracle; (ii) the
  per-window nudge extended from the R band to ALL smooth equilibrium features of the window block
  (closing truncation T2; the certified two-phase structure covers any smooth C̃(θ)); (iii)
  settle_iter deepened 10→60 toward the contrast's equilibrium premise (depth curve measured); (iv)
  the latch-ring element dropped from the verdict vehicle by its own pre-registered gates (probe dead
  + pre-cert fail); (v) selection rule restated as feasibility → max reservoir room → max g (round 1
  showed room, not g, is the scarce resource). No bar, floor, margin, seed, or arm definition was
  changed at any point; no arm statistic existed when these decisions were made.

## 12. CLEAN_RIG_STANDARD checklist (lattice_engine/docs/CLEAN_RIG_STANDARD.md)

1 held-out split: disjoint TRAIN/HELD-OUT streams (seeds 100/300), split before training. 2 causal
masking: n/a as bidirectional-leak (the label is a function of the input sequence only; no future-content
prediction — the settle may be bidirectional in SPACE, which is its physics, not a target leak). 3
leakage gate: the shuffle arm (c) is the pairing-leak gate; majority arm (e) is the ignorant baseline.
4 cross-distribution: out of scope for an existence proof (single generator; scoped claim). 5 confound
ablations: majority arm + pooled probe (frequency/lexical analogs for this task family); frozen-K arm
isolates the mechanism. 6 live regime at probe time: the flux features ARE the regime probe (per-window
R, disp reported); collapse guard live. 7 measure the intermediate: per-window features + latch probe +
reservoir oracle probe localize failures (readout vs substrate vs rule). 8 pre-registered decision rule:
§7, falsifying branches included. Rules 9/10: every citation in this file was read this session;
verdict-scope sentences name their gate.

## 13. DEVELOPMENT-tier readout (2026-07-19; 3 seeds; NOT a frozen verdict; ALL runs disclosed)

**Instrument-iteration trail (dev runs 1–4, every artifact on disk):** run 1 — all arms collapse at
0.298 because the delta-rule readout trained on RAW features (signal std ~0.02 on ~0.9 offsets) while
every probe standardizes; fix D-V3-11 (frozen epoch-0 train-set standardization + inner mouth steps,
identical across arms; affine reparametrization — the certified algebra is basis-independent; the
K-nudge receives the exactly-equivalent raw-space weights). Run 2 — frozen_k healthy (0.657/0.580) but
the K-arms EXPLODE (feat_std up to 7078): the sd floor was 1e-6, so a near-constant feature (settle_frac
≡ 1) produced ~1e6 raw-space nudge weights; plus no trust region on the K step. Fixes: dead-feature sd
floor; per-epoch trust region `‖ΔK‖_F ≤ 0.02·‖K_random‖_F`; nudge-force safety clip. Run 3 (cap 0.02)
and run 4 (cap 0.005) — STABLE and IDENTICAL in pattern. Artifacts: `dev_v3_run{1,2,3}*.log/json`,
`v3_ckpt_run{1,2,3}/`, `randk_control.json`.

**The run-4 table** (`lm_hello_v3_results_dev.json`; anchors §8: majority 0.380, pooled 0.363, floor
0.380, reservoir ORACLE 0.993; quantum 0.047, MARGIN 0.094):

| arm | mean (3 seeds) | vals | pred_max | collapsed? |
|---|---|---|---|---|
| **full** (a) | **0.350** | `[0.350, 0.350, 0.350]` | 1.00 | **YES** |
| frozen_k (b) | **0.646** | `[0.657, 0.583, 0.697]` | 0.38–0.46 | no |
| shuffle (c) | 0.350 | `[0.350, 0.350, 0.350]` | 1.00 | YES |
| bptt_ceil (d) | 0.712 | `[0.993, 0.430]` | — | — (gate: 0.712 ≥ 0.530 ✓ FEASIBLE) |
| majority (e) | 0.380 | — | — | — |
| **randk** (post-hoc localization control, NOT pre-registered) | **0.400** | `[0.350, 0.500, 0.350]` | 0.75–1.00 | YES (2/3 seeds) |

**STATIC TOKEN: `V3-COLLAPSE`. ELIG: `ELIG-NOT-TRIGGERED`.** Identical at cap 0.02 and cap 0.005.

**What the measurements actually say (the mechanism, named):**

1. **The vehicle is REPAIRED — the first LM-HELLO vehicle to pass every calibration gate.** Reading
   the flux breaks v2's wall: BPTT reaches 0.993 (seed 0) where v2's terminal readout capped at 0.382;
   the frozen-K arm reads 0.646 under the EP-legal delta rule (non-collapse, +0.27 over the floor);
   teacher 0.999; floors honest; mouth-EP exact; K-gradcheck 0.649 at config. The receivability
   counterexample transplanted successfully: **flux reading is the repair for the terminal-readout
   starvation that killed v1/v2.**
2. **But the same flux readout SATURATES and FRAGILIZES.** The reservoir oracle (0.993) ties BPTT —
   a frozen random substrate already solves the task from its flux (echo-state sufficiency; no room).
   And the randk control shows the reservoir's competence is **knife-edge fragile to ANY K motion**:
   norm-matched RANDOM drift collapses the readout exactly like the EP-directed and shuffled updates
   do (0.350–0.500 vs frozen 0.646), at both trust-region sizes. Even exact-gradient BPTT is
   seed-brittle here (0.993 vs 0.430).
3. **Therefore the V3-COLLAPSE token is localized by its own control: it is NOT evidence about EP's
   direction quality.** Every training walk of this magnitude — certified-EP, pairing-broken, or pure
   noise — exits the narrow K-neighborhood the flux competence lives in. The coupling-learning
   existence question is ILL-POSED on this vehicle: nothing for slow K-learning to add (reservoir
   sufficient), everything for it to break (drift fragility).
4. **The three-run arc now pins the tutelage wall precisely.** v2: terminal readouts STARVE (no
   feasibility, even for BPTT). v3: flux readouts SATURATE + FRAGILIZE (no room, no robustness). The
   existence proof needs a regime that is simultaneously (i) BPTT-feasible, (ii)
   reservoir-INSUFFICIENT, and (iii) robust to K-motion of learning magnitude — and that regime was
   not found anywhere in this disclosed budget (24 calibration cells + 4 instrument iterations). That
   is the decisive, mechanism-named reportable finding the mandate asked for if it came out this way.
5. **For the tutelage program:** the next stake is NOT a better credit rule (eligibility remains
   doubly untriggered) but a vehicle in the intermediate regime — e.g. task families where the flux
   of a random substrate is provably insufficient (higher-order compositions; C=4 was BPTT-infeasible
   here — the feasible/insufficient bands may not overlap for this substrate family at this size) or
   substrates whose flux read is invariant under K-drift (normalized/gauge-fixed readouts). A frozen
   ≥5-seed run of THIS config would only re-measure the fragility; it needs fresh referees to decide
   whether that is worth freezing as the negative token.

No frozen token; a frozen verdict requires separately-assigned fresh referees who can return FATAL.
