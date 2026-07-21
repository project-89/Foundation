# LM-HELLO — PRE-REGISTRATION

*The hello-world of the living mind: the minimal end-to-end existence proof that a resonance substrate can
acquire task competence from a frozen transformer teacher through a physics-legal learning channel.*

*Rig: `experiments/lm_hello/lm_hello.py` (OWN NEW file). Packet `LM-HELLO`; claim `LM-HELLO-EXISTENCE`.
2026-07-18 · EP-Kuramoto / living-mind track. numpy + torch (teacher only); NO lake, NO engine, NO git
write from the rig. `foundation/` is a NESTED repo — no `git add` from the rig; the orchestrator commits.
The rig REFUSES the frozen verdict unless this file is git-committed clean (`prereg_committed()`, the
`w2_intervention.py:531-547` / `ear_mouth_training.py` idiom, copied verbatim). READ-ONLY reuse:
`ear_mouth_training.py` (`FreeSubstrate`, `feat_full`, `mouth_u`, `gibbs_p`, `token_cost`, `expected_loss`,
`ep_grad_closed`, `init_mouth`, `nudge_force_R`, `gradcheck_mouth`); the certified EP objects it descends
from are `Foundation/Rung0_Substrate/{FiniteTempEP,Zeeman,Kuramoto,Mouth}.lean`.*

**Tiers (never rounded up).** `MEASURED` [frozen token + numbers on disk] · `CARRIED` [imported/published] ·
`DERIVED` [algebra shown] · `PROVEN-KERNEL` [Lean, no `sorry`] · `HYPOTHESIS` [what this rig tests] ·
`DESIGN-CHOICE` [a disclosed build-time decision] · `REFUTED`.

**Status at authoring: SMOKE-BUILD + DEVELOPMENT prereg.** The margins are PINNED AS A RULE
(`MARGIN = 2·quantum`); the numeric anchors are measured by a pilot (≥5 seeds at the SELECTED config)
BEFORE the held-out verdict stream is scored, and REPLACE any provisional number, then this file is
re-committed before `--run --confirm-verdict` passes the gate. **The authoring agent runs `--smoke`,
`--calibrate` and `--dev` only (HOLD the frozen verdict); a FROZEN verdict requires separately-assigned
fresh referees per protocol and is NOT self-supplied.**

---

## 0. The question, and the walls it is designed around

The certified finite-temperature EP identity (`FiniteTempEP.lean:206`) is **target-origin-agnostic**: it
proves `∂_K⟨L⟩_free = β·Cov_free(L, ∂_K u)` for *any* loss `L`. So a bare "the lattice can compute the
gradient" demo adds nothing new (`GIT_ROADMAP_2026-07-17.md` RANK-3 caveat). The novelty this rig puts
downstream is a **teacher-derived target on a LEARNABLE vehicle**, with controls built to answer one
minimal question:

> Does a resonance substrate acquire **reliable, above-controls** M-way task competence from a frozen
> transformer teacher, where the ONLY supervision reaching the lattice couplings is the certified
> symmetric two-phase EP contrast (a `±β` nudge toward the teacher's decision on the readout band)?

Every known wall is designed around (CARRIED verdicts):

- **MOUTH-INERT** (`HANDOFF_JUDGMENT_2026-07-06.md:719`; the engine mouth reads a single magnitude-only,
  phase-blind scalar and is at chance): the readout here is a **trained linear/affine decoder** on
  `F = [cos θ*_R, sin θ*_R, r_R]` (`r_R` = Kuramoto order-parameter amplitude), NOT the engine mouth.
- **CHANNELS-EQUIVALENT / the input MAP is the killer** (`drive_maps_verdict_results.json`; `hash→ω` has
  no semantic operator, `SUBJ_a`/`VERB_a` get uncorrelated phases): the ear is **embedding-driven** — the
  teacher's own frozen token embeddings, unit-normalized, enter as a **soft Zeeman external field** through
  a frozen JL projection (the similarity-preserving M1 map that WON W2), never the meaning-blind golden hash.
- **EAR/MOUTH VEHICLE-INFEASIBLE** (`HANDOFF_JUDGMENT:748-755`; the certified law genuinely trained ear+mouth,
  but the `rolling_ep` grammar at A=4/n=40 was unlearnable even by backprop → the whole verdict VOIDed): the
  task here is **backprop-feasible by construction**, and is **GATED first** on a BPTT informativeness ceiling
  `≥ chance + MARGIN_FEAS` measured BEFORE any EP scoring; a failure of that gate is **VOID-INFEASIBLE**, a
  statement about the task, not a negative about the substrate.
- **hard-clamp has zero gradient** (`EAR_MOUTH_TRAINING_PREREG:68-74`): all oscillators are **free**; ear and
  readout sites are *pulled* by a soft driven field, never Dirichlet-pinned (`FreeSubstrate`,
  `drivenEnergy_bddBelow`, `Zeeman.lean:107`).

## 1. Task — compositional lookup (DESIGN-CHOICE, calibrated & disclosed)

Vocabulary: `n_filler` filler ids, `C` head ids (head-classes), `n_mod` modifier ids. Each length-`seq_len`
sequence is filler with exactly one head token and one modifier token placed at random positions. The label
is `y = LUT[headclass(head), mod]`, `LUT` a **fixed random `M`-valued table**. `LUT` is a genuine 2-way
interaction: neither the head-class marginal nor the mod marginal is informative, so a **linear readout of
mean-pooled per-token embeddings is confounded** (it cannot represent the head×mod interaction), while a
transformer (via attention) — or a nonlinear settle that BINDS the two tokens — can. VERDICT sizing:
`C=n_mod=M=4`, `seq_len=8` (chance `1/M = 0.25`). SMOKE sizing: `C=n_mod=M=3`, `seq_len=5`.

**Why this task and not `rolling_ep`:** `rolling_ep` requires long-range agreement memory and was proven
backprop-infeasible at verdict scale. Compositional lookup needs only **binding two co-present tokens** in a
short window — the minimal nonlinearity a linear-pooled probe lacks — which the BPTT ceiling clears
(calibration §7). This is the "learnable vehicle" the EAR/MOUTH VOID demanded.

## 2. Teacher — a small frozen transformer (`CARRIED` instrument)

A purpose-trained 2-layer `TransformerEncoder` (`d_model=32`, mean-pool + linear head), trained to
near-perfect on the task, then **frozen**. It supplies exactly two signals, and nothing else:
1. its **token embedding table** → the semantic ear drive (§3, EAR);
2. its **per-example argmax decision** → the `±β` nudge target (§3, TRAIN). (A SmolLM2-135M/360M teacher is a
   drop-in alternative; the purpose-trained tiny teacher is chosen for determinism and zero-download
   reproducibility. The teacher decision, not the ground-truth label, is the target the student receives —
   a genuine teacher→student transfer; teacher accuracy is reported so any teacher-error contribution is
   visible.)

## 3. Student pipeline — what is trained, and HOW (the EP-legality accounting)

`FreeSubstrate` with `N = N_E + N_R + N_H` free oscillators (`N=64` at verdict: `16+24+24`), dense symmetric
coupling `K`, ear band `E`, readout band `R`. A sequence is processed by carrying `θ` across token steps
(within-sequence recurrence); the terminal settled state's readout band is the sequence feature.

| Element | Trained? | Update law | EP-legality argument |
|---|---|---|---|
| **Couplings `K_ij`** (the RECEIVE/LEARN element; the thing arm-b freezes) | YES (arm a/c/e) | certified symmetric two-settle contrast `ΔK_ij = −η·(⟨cos(θ_i−θ_j)⟩_{−β} − ⟨cos(θ_i−θ_j)⟩_{+β})/(2β)`, `∂_K u = cos(θ_i−θ_j)` (`ep_vehicle.py:229,273-283`; N2 K2 form) | **EP-legal**: per-edge difference of two locally-computed thermal averages of `∂_K u` at the free and `±β` equilibria; **no backprop through the settle**; symmetric `±β` cancels `O(β)` bias; `K` re-symmetrized + zero-diagonal each epoch (stays symmetric). |
| **Readout `wc, ws, wr, b`** (`u_a = wc·cosθ*_R + ws·sinθ*_R + wr·r_R + b`) | YES (all arms) | mouth EP closed form `ep_grad_closed = β·Cov(L, ∂u)` — a **local delta rule** (features × Gibbs error, averaged over examples) | **EP-legal**: affine-in-parameter (`mouthCouplingEP_affine`, `Mouth.lean`); the closed form equals the two-settle mouth contrast; local, no lattice backprop. |
| **Ear fields `(h, φ)`** | NO (frozen JL-of-embedding) | — | Frozen to **isolate the coupling-learning claim** (arm-a − arm-b is then purely `K`-learning). Ear training is a disclosed v2 extension, not this hello-world. |

The `±β` nudge is a **soft cosine field on the readout band `R` only**, constructed as the gradient of the
mouth's Gibbs task cost `C(θ_R) = Σ_a p_a·L_a` toward the teacher target `y` (`nudge_force_R`,
`ear_mouth_training.py:351`). One free settle → `±β` re-settles warm-started from it → the mouth closed form
and the `K`-contrast read the SAME settle-triple. `β` is small enough to stay in the free basin
(warm-start continuation; verdict `β=0.02`, the `ep_vehicle` `β~0.003` regime scaled to this substrate;
disclosed).

**DESIGN-CHOICE (disclosed):** one EP contrast **per sequence**, taken at the **terminal equilibrium** (free
→ `±β` re-settle, holding the last token's ear field, the carried state encoding the sequence). This is the
standard free/nudged equilibrium pair; it does not attempt per-token temporal credit (blocked on
`LM-TEMPORAL-CREDIT`, out of scope — this is a STATIC per-example transfer, the first rung of
`XFER-TEACHER-LATTICE`).

## 4. Arms (ALL pre-registered)

- **(a) FULL** — `K` trained by teacher-nudged EP contrast + readout trained by the delta rule.
- **(b) FROZEN-K** — `K` frozen at random init (a fixed **reservoir**); readout trained by the delta rule.
  *Does the lattice's coupling learning add anything beyond a random reservoir + trained readout?*
- **(c) SHUFFLE-NUDGE** — `K` trained by EP but with the nudge targets **shuffled** (decoupled from inputs);
  readout trained normally. *Learning must depend on the input-target pairing.*
- **(d) BPTT-CEILING** — backprop (autograd through the fixed-iteration settle) trains `K` + readout on the
  SAME substrate. *Vehicle feasibility — the check the EAR/MOUTH VOID taught us to include.*
- **(e) CRITIC-GATED** (optional) — arm (a), but the `±β` nudge is applied only on episodes a **label-free
  resonant critic** (terminal readout-band order-parameter amplitude; compression `STATIC_VS_LATTICE`
  "lattice reads stream quality label-free") scores above its median. *Does gating help?*

All arms share the identical substrate seed, ear, feature set `[cos,sin,r]`, epoch budget, learning rates,
and settle depth; they differ ONLY in the axis under test (what is trained, and on what target pairing).

## 5. Bars (frozen RULE; numeric anchors from the pilot)

`chance = 1/M`. `MARGIN = 2·quantum`, `quantum` = the observed std of held-out accuracy across the `≥5`
verdict seeds at the SELECTED config (measured BEFORE adjudication). `MARGIN_FEAS = 0.15` (frozen).

- **VOID-INFEASIBLE** — `arm(d) BPTT-ceiling < chance + MARGIN_FEAS`. The task is unlearnable at this
  capacity; NO EP result is interpretable (this is the EAR/MOUTH lesson, gated FIRST).
- **LM-HELLO-CONFIRMED** (the minimal existence claim) — `arm(a) > chance + MARGIN` **AND**
  `arm(a) > arm(b) + MARGIN` **AND** `arm(a) > arm(c) + MARGIN`, across `≥5` seeds with CI.
- **PARTIAL-RESERVOIR-SUFFICIENT** — `arm(a) > chance + MARGIN` and `> arm(c) + MARGIN`, but ties arm(b):
  the substrate carries competence but a random reservoir already suffices — coupling learning is redundant
  (a real, diagnostic result).
- **FAIL-PAIRING-INDEPENDENT** — `arm(a) > chance` but ties arm(c): "learning" does not depend on the
  input-target pairing (a leak or a triviality).
- **FAIL-NO-COMPETENCE** — `arm(a)` does not clear `chance + MARGIN`.

The existence claim is **minimal**: ANY reliable above-controls competence acquired through the EP-legal
channel. A positive is unimpeachable (beats reservoir AND shuffle AND chance, feasibility-gated); a negative
is diagnostic — **which arm failed says what is missing** (b-tie → reservoir suffices; c-tie → pairing leak;
d-fail → vehicle infeasible; a-fail → no competence).

## 6. Symmetric selection (PRIME DIRECTIVE §0)

Three disjoint stream splits: **TRAIN** (fit `K`/readout), **SELECT** (disjoint seed; choose `settle_iter`,
`lr`, `β` by inner-fold held-out-of-TRAIN accuracy; the identical menu offered to every arm), **HELD-OUT**
(disjoint seed; graded once per arm at the SELECT-chosen config). No arm tunes on the graded score. Both the
treated arm (a) and every control (b/c/d) receive the identical selection budget and the identical readout
supervision.

## 7. Calibration (mechanism, disclosed — NOT a verdict)

Run BEFORE the verdict and reported alongside it:
- **teacher accuracy** — the task is transformer-learnable (must be high);
- **linear probe on mean-pooled raw embeddings** — must be **LOW** (`teacher > probe + 0.15`): the lattice
  has room to add value (the interaction is not in the bag-of-embeddings);
- **BPTT ceiling** — the frozen feasibility gate (`> chance + MARGIN_FEAS`).

## 8. Metric pre-cert (HARD-GATED FIRST)

- **Mouth gradcheck** (`gradcheck_mouth`, reused): planted task loss → EP closed form == FD (`cos > 0.999`,
  residual `< 2e-4`); null constant cost → EP grad `== 0` exactly. **PROVEN-exact.**
- **K gradcheck** (`gradcheck_k`, N2 G0 style): the two-settle `K`-contrast vs central FD of the held loss
  w.r.t. `K_ij` on probed edges, `cos ≥ 0.85` with stable sign at the operating depth. **DERIVED-approximate**
  (EP is an approximate estimator; `cos` is depth-dependent — report the operating-depth value and the
  depth curve, not a best-foot number).
- **Reachability selftest** — hand-built synthetic arm dictionaries independently fire each of the 5 verdict
  tokens through the adjudicator.

Any pre-cert fail → VOID before any arm is scored.

## 9. Gate

`prereg_committed()`: refuses `--run`/`--confirm-verdict` unless THIS file is git-tracked and clean. Idiom
copied verbatim from `w2_intervention.py:531-547` / `ear_mouth_training.py`.

## 10. Pre-registered honest outcomes (both-way)

This rig is built to return any of: CONFIRMED (first end-to-end teacher→lattice existence proof through the
physics-legal channel), PARTIAL (substrate competent but reservoir-sufficient), FAIL (pairing leak or no
competence), or VOID (vehicle infeasible). All four are worth having. A FROZEN verdict awaits
separately-assigned fresh referees who can return FATAL; the authoring agent supplies only DEVELOPMENT-tier
readouts.

## 11. Disclosed deviations / caveats

- **D1** ear frozen (isolates the coupling claim; ear-training is v2).
- **D2** one EP contrast per sequence at the terminal equilibrium (no per-token temporal credit; static rung).
- **D3** target = teacher decision, not ground truth (teacher accuracy reported; genuine teacher→student).
- **D4** the K-contrast sign is empirically confirmed against FD (`+est` aligns with `+dL/dK`, `K −= η·est`
  descends; `cos(+est, FD) ≈ +0.92` at the operating depth in smoke) — a bookkeeping confirmation, not an
  outcome-fudge; the depth curve is reported (peak near `settle_iter≈20`, degrades by `≈80`).
- **D5** CLR / dynamical-K medium selection out of scope (fixed learned `K`).
- **D6** (found in calibration, disclosed) the finiteTempEP mouth gradient carries an explicit `β`
  temperature factor (`coef = β·p·(L−Lbar)`); the delta-rule STEP SIZE is set `β`-independent (`grad /= β`)
  so the learning rate is not confounded with the softmax temperature. The descent DIRECTION is exactly the
  certified covariance; only the step scale is normalized. Applied identically to every arm.
- **D7** (found in calibration, disclosed, load-bearing) the physical `±β` nudge is applied EXACTLY ONCE,
  via `lam=±β` in the settle; the cost-gradient force passed to the settle is the RAW `∂C/∂θ_R`
  (`coef = p·(L−Lbar)`), NOT `emt.nudge_force_R`'s `β`-scaled mouth gradient. Passing the `β`-scaled force
  double-counts `β` (effective nudge `∼ β²`), the nudged equilibrium collapses onto the free one, and the
  `K`-contrast vanishes (`|ΔK| = 0` exactly — the first-cut bug). With the single-`β` nudge, `K` moves and
  the two-settle contrast is non-degenerate (`nudge_force_R_raw`).

## 12. DEVELOPMENT-tier readout (2026-07-18, NOT a frozen verdict; 2 seeds, ungated `--dev`)

`chance=0.25`; calibration teacher `0.999`, mean-pool linear probe `0.573`, BPTT feasibility ceiling `0.530`
(> `chance+0.15` → feasible; a fresh oracle logistic probe on the terminal lattice features also reaches
`0.53`, confirming the sequence information IS present in the settled state — not washed out). Arms
(held-out): **full `0.418`** [seeds `0.313, 0.523`], **frozen_k `0.338`** [`0.313, 0.363`],
**shuffle `0.408`** [`0.313, 0.503`]. Verdict token **FAIL** at this scale.

Diagnosis (this is why the negative is diagnostic): (i) the physics-legal `K`-learning CAN drive the
substrate to the feature-decodability ceiling — on seed 1, full `0.523 ≈` the `0.53` oracle/BPTT ceiling,
beating the readout-only reservoir `0.363` by `+0.16`; (ii) but the benefit is **pairing-independent** —
shuffle (`0.503`) ties full, so the `K`-update's effect is a generic feature-conditioning / readout-enabling
effect, NOT teacher-decision-specific acquisition (the shuffle control catches it); (iii) it is seed-fragile
(seed 0 flat at `0.313`). The 2-seed `quantum` inflates `MARGIN` to `0.21`, so nothing clears the bar — this
is precisely why the frozen verdict needs `≥5` seeds and fresh referees. **What's missing for a positive:**
a `K`-update with genuine target selectivity (the terminal single-contrast is dominated by target-independent
de-synchronization) — e.g. per-token/trajectory credit (`LM-TEMPORAL-CREDIT`) — and/or a task/substrate
regime where a random reservoir does NOT already reach the ceiling (the substrate-expressivity frontier).
The oracle-probe control also shows the lattice features (`0.53`) do not beat the static pooled probe
(`0.573`) here, so the substrate adds no value over static extraction on THIS task. All honest, all
diagnostic; no frozen token emitted.
