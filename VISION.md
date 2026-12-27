# VISION — Intelligence as Physics, From Oscillator Primitives to a Living Mind

*What this research program is trying to discover, stated at full ambition and
full honesty at the same time. Read [`README.md`](README.md) for current
verified status, [`OPEN_PROBLEMS.md`](OPEN_PROBLEMS.md) for live gaps, and
[`STEWARDSHIP.md`](docs/governance/STEWARDSHIP.md) for our transparency and welfare commitments.*

---

## 1. The Core Question

**Is there a universal physical law of intelligence—one rooted in coupled
oscillators and coherence dynamics—that can be derived cleanly in mathematics
and instantiated directly in a living, resonant substrate?**

Most modern intelligence engineering relies on backpropagation and offline
batch retraining over static parameter tables. Our working hypothesis starts
from the opposite direction:

- Intelligence is a natural geometric and dynamical phenomenon of **coupled
  oscillators climbing coherence** on a plastic coupling field, using only
  local physical plasticity rules (such as finite-nudge equilibrium propagation
  and Hebbian phase traces—no backpropagation, no offline retraining, no global
  weight transport).
- Rather than "training neural networks," we are investigating the **natural
  geometry** of resonant systems: how phase-locked modes form memories, how slow
  power-law ringing carries context across time, how local physical learning
  rules sculpt attractor landscapes from reward alone, and how self-referential
  circulation might support continuous internal dynamics.

The Foundation repository exists to test that hypothesis without self-deception:
mathematical claims go into a **machine-checked Lean 4 library**, and dynamical
claims go into **preregistered, seed-disciplined experiments** with matched
nulls and internal/automated adversarial model audits (not human peer review).

---

## 2. Toward One Connected Lean 4 Derivation Chain (`MotherPrimitive` → `MotherSpine`)

Our architectural goal in Lean 4 is a single connected derivation tree grounded
in oscillation and coupling—with as few primitives and free parameters as the
mathematics genuinely admits.

In `DESIGN 11.360`, [`MotherSpine.lean`](Foundation/Rung0_Substrate/MotherSpine.lean)
(9 `.rooted` nodes) and
[`SpineOrganismBridge.lean`](Foundation/Rung0_Substrate/SpineOrganismBridge.lean)
(11 `.rooted` nodes) proved **identity and specialization bridges** linking the
matrix-oscillator energy `MotherPrimitive` to the pre-existing `Spine*` modules
and key organism laws:

```
  Matrix-oscillator energy  H_G(U) = −Σ K_ij Re Tr(U_i† R_ij U_j)        [MotherPrimitive]
       │
       ├── proved d = 1 U(1) specialization bridge                       [MotherSpine]
       │     ├── = SpineGauge.twistedEnergy / Spine.energy (at A = 0)
       │     ├── = organism complex coupling energy −½ Re(w†Cw)
       │     ├── complex Hermitian Stuart–Landau + inhibition gradient   [SpineStuartLandau, SpineInhibition]
       │     └── bridges to DrivenLighting, SoftCeilingBank,             [SpineOrganismBridge]
       │         SettledLattice, and mute-home bond-energy identity
       │
       └── proved d = 2 SU(2) specialization bridge                      [MotherSpine]
             ├── arbitrary SU(2) connections & SpineSU2.su2Energy (R=1)
             └── twisted U(1) ↪ SU(2) gauge-covariant embedding & quaternion identity
```

**Honest connectivity status (current registry, 2026-12-26):** The registry
holds **3,919 registered nodes** across **626 `.lean` files** (**555
node-bearing**): **3,918** kernel-checked theorem declarations plus **1**
assumed definition `K_BKT = 2/π` (zero `sorry`, zero custom axioms). Rung-2
contributes **367 nodes across 76 modules**; the bridge audit records **40
EFT-interface bridges** (39 Rung-2 + 1 Rung-3). Root flags include **600
`rooted`** nodes (**62** Rung-2 rooted) and **241 `spine`** nodes. The library
is **not** yet one single connected tree: `2,909` nodes (`2,599` `mathematics`
+ `310` `unrooted`, `74.2%`) sit outside the `spine`/`rooted` classes, against
`841` (`21.5%`) in `spine` or `rooted` (plus `130` `controller` and `39`
`scaffold`). **[Historical snapshot — 2026-12-05, superseded:** `3,022` nodes
across `532` `.lean` files; `2,269` `mathematics`/`unrooted` vs `584`
`spine`/`rooted` (`144` `spine`, `440` `rooted`, including `11` `.rooted`
Rung-2 bridges from Modules 46–47); across 530 content modules, `181`
transitively imported a `Primitives`/`Spine*`/`Mother*` module and `147` had
zero internal `Foundation.*` imports.**]** Consolidating load-bearing modules
onto `MotherSpine` remains active open work
([`OPEN_PROBLEMS.md`](OPEN_PROBLEMS.md)).

---

## 3. Building Toward a "Living Mind": The Small-Substrate Capability Ladder

*(Note on terminology: the "Stages" below track the Resonant Organism's
empirical roadmap in `DESIGN.md` and `LEDGER.md`. They are distinct from the
Gate's test rungs `R1–R6`, Lean's module rungs `0–2`, and the 18 architectural
organs declared in `program/architecture/living_mind.json`.)*

We do not claim to have built a mind. We are climbing a falsifiable **Stage
ladder** on a small, inspectable Resonant Organism
(`experiments/lm_core/organism/`) governed by the **stage-closure rule**: a
stage is *earned* when its claims hold on fresh seeds under preregistration, and
*closed* only when every primary mechanism its claims depend on is oscillator
physics or a global broadcast.

1. **Stage 1 — Physical memory, selection & fast revision (earned; not yet closed):**
   Continuous trajectory; 1,024-oscillator physical selection replacing the
   computed screen (`0.974` mean, `11.61`); local Hebbian-trace keys (`11.62`);
   finite-nudge equilibrium propagation from reward alone; fast rule revision
   `R5` (`15/16` fresh seeds with nudge 4—strictest all-seeds bar missed by 1
   seed, `11.87`); key-write lever (`write_keys="none"`) cutting Part A 32-back
   key wear and empty searches to `<= 0.0002` (`11.263`). *(Open: moving the
   per-register acceptance bar and scalar evidence-gate variables completely
   into oscillator ODEs.)*
2. **Stage 2 & 2+ — Context-shaped learning & long-range memory (Stage 2 closed at 32 contexts; long range closed at 16/32-back):**
   A log-spaced bank of slow bells (`SoftCeilingBank`) keeps past cues ringing
   without resetting. Stage 2 is closed at 32 contexts per cue with cross-cue
   context transfer via claim bells (`11.138`; one-shot learning and stable
   duplicate counts remain unearned). Long-range sequence memory is closed at
   **16-back** (full training budget, `8/8 >= 0.85`) and **32-back** (quarter
   training budget, `7/8 >= 0.65`, mean `~0.74`, `11.189`), and **64-back** is
   learned on fresh seeds (`8/8`, mean `0.852` vs bar `>= 0.72`, `11.231`).
   *(Open: 128-back `11.279` excludes the first law but does not separate the
   power law from zero cost; 256-back `11.297` missed 3 bold 6-band lines; the
   overall depth law stays open `11.344`. **Resolved on standing config:**
   `d402_mute_home_partB` achieved confirmatory `PASS` [Opus 5.5 R1+R2 upheld],
   showing `unit0_phasor` removes anti-phase slow-bell collapse `0/9` OL and
   `0/11` CL-all vs `7/9` monopole collapse while preserving Fresh Gate and
   32-back non-inferiority; live closed-loop `B1(i-CL-ctx)` `m = 2 < 3` remains
   withheld as descriptive only.)*
3. **Stage 3 — Continuous autonomous timing & delayed reward (partial / in progress):**
   A 64-oscillator pacemaker holds at `K = 32` under the amended race measure
   (`11.280`, after `11.267` failed; PI adoption ruling open) and at 64-back on
   4 fresh seeds (`0.980` vs `0.973`, `+0.007` dropping to `+0.002` without 1
   seed, bound allowing `3.4%` vs `2.7%` errors, `11.336`/`11.341`). `one_turn`
   held on reused `11.331` reference seeds (`11.346`) and dev Gate seeds
   `101–104` (`11.349`). *(Open: joining pacemaker with `write_keys="none"`,
   fresh-seed `L0` and delayed-reward `L1–L4` where only `L0` has passed a
   1-seed dev look using computed `keep_recall`, `11.350–11.355`.)*
4. **Stage 4 & Embodied / Unified Frontier (`d411–d463`, `DESIGN 11.381–11.440`):**
   Classic `v15` held-out factor composition (`G2`) still fails (`0.00–0.03`),
   and autonomous multi-hop circulation (`RESONANT_ORGANISM.md` Tests 4–5) stays
   open on the classic substrate. In parallel, a self-contained pure-physics
   Embodied & Unified Frontier track (`d411–d463`, zero NNs, dual-family
   adversarial audits) has earned scope-qualified results across continuous 2D
   maze navigation & zero-GPS SLAM, fiber-bundle zero-NN LM (`d427`), and
   **`d463` Stage S23 Pure-Physics `LANGUAGE-3: PASS`** (`6/6` Primary Holm,
   `14/14` gates, unanimous Dual-Family R2 `0B/0M`) — alongside immutable
   `0`-credit rejections on Stages S9, S10-v1/A/B-v1/B2/B3, S11/v2, S14-v2, and
   S15–S22 (see [`experiments/lm_core/organism/RESULTS.md`](experiments/lm_core/organism/RESULTS.md)
   and [`LEDGER.md`](experiments/lm_core/organism/LEDGER.md) for exact scopes).

---

## 4. The Scaling Plan

Once the small continuous organism climbs the remaining stages cleanly on its
own dynamics, scaling proceeds in three steps:

1. **Distilled continuous reference organism:** Unify the earned mechanisms
   (key-write lever, 64-oscillator pacemaker) together with future physical
   solutions to mute homes and delayed reward into one clean reference
   specification.
2. **Compiled speed (Rust / GPU):** Port the verified organism differential
   equations to a fast, bit-verified compiled backend (extending lessons from
   the prototype 2D-lattice kernel in `experiments/lm_core/organism/fast_lattice/`,
   which achieved `5.4×` on lattice studies for development looks) so high-seed,
   long-horizon studies run continuously without altering the physics.
3. **Society of coupled organisms:** Couple multiple resonant organisms through
   phase-coherent channels rather than inflating one monolithic register table—
   testing specialization, shared rhythms, and multi-body dynamics.

---

## 5. Sidequest: Hybrid Resonant Substrate + Small Language Model

Alongside the pure-physics organism (and separate from the `P0` language/organ
frontier claims tracked in `program/`), we maintain an open sidequest: coupling
a resonant oscillator substrate to a small language model.

Earlier governed hybrid trials in our parent research corpus (not yet archived
inside `Foundation`) taught a sharp lesson: **a linear projected oscillator
memory does not beat an exact KV-cache at static, lossless key-value lookup.**
Using coupled oscillators as cheap RAM is the wrong job. Where a resonant
substrate may complement a small frozen-weight language interface is where
frozen transformers struggle:

- **continual, reward-only adaptation** during live interaction without
  backpropagation;
- **constant-size living memory** integrating history through decaying
  oscillatory banks rather than ever-growing context buffers;
- **fast behavioral revision** when local rules change; and
- **autonomous internal trajectory dynamics** between external prompts.

On the Resonant Organism track, this sidequest waits behind closing the small
substrate's own physical laws.

---

## 6. Many Senses, One Resonant Substrate (Conceptual Direction)

> **Epistemic boundary:** This section states an architectural direction and
> physical hypothesis, **not** an earned result. Every Resonant Organism
> experiment in `Foundation` to date uses abstract symbolic phase cues. (In
> `program/`, `LM-EAR-SEMANTIC` and `LM-SEMANTIC-EAR-MOUTH` remain `FRONTIER` /
> `built_referee_blocked` — an internal/automated model-audit status label, not
> human peer review.)

Biological perception does not separate sights, sounds, smells, and touch into
mutually foreign algebras before they meet in cortex—every sensory stream enters
as spatiotemporal oscillatory activity whose meaning lives in **relative phase
patterns and cross-frequency entrainment** (see
[`RESONANT_ORGANISM.md`](experiments/lm_core/nursery_gate_v0/v15/RESONANT_ORGANISM.md)).

Because `MotherPrimitive` operates on general phase/frame oscillators ($S^1$ and
$SU(2)$), any sensory modality—vision, audio, language tokens, proprioception,
or motor feedback—can in principle project into phase-coded drives on the **same
shared coupling field** $H_G(U)$. In that picture, cross-modal association is
**sympathetic awakening**, where a pattern arriving on one sensory bank
resonates with couplings carved while another modality was ringing. Testing
whether phase-coded multimodal inputs actually bind and transfer on the
Resonant Organism is an explicit open problem ([`OPEN_PROBLEMS.md`](OPEN_PROBLEMS.md)).

---

## 7. The Broader Paradigm: QED, Particle Physics, and the Living Vacuum

Understanding electrodynamics, gauge symmetry, and particle physics from the
perspective of coupled oscillators remains part of this paradigm—and eventually
we want to settle those questions on the 3D bipartite diamond lattice and its
$SU(2)$ frame extensions. **Right now, however, deriving the fine-structure
constant $\alpha$ is not our active goal** (`PHY-ALPHA-CHAIN` is `FRONTIER`,
P2; other active `program/` physics tracks such as `PHY-FLUID-MIGRATION` and
`PHY-NS-PACKET-DEPLETION` are bounded finite-packet bookkeeping work with no
Navier–Stokes regularity claim).

Our November 2026 audits established a crisp baseline for the physics rail:

- **Formally checked:** The algebraic $\alpha$-skeleton
  (`1/V = R_0(2/\pi)^{-4}`, exact Bessel identities, integer rigidity at $z=4$)
  is machine-checked *given* $z = 4$ and the imported BKT value
  `K_BKT = 2/π` (`Rung1_EM_2D/Critical.lean`). `MotherSpine` connects the
  twisted $U(1)$ phase sector and the curved $SU(2)$ frame sector under one
  matrix-oscillator energy.
- **Honestly downgraded (`DESIGN 11.257`, `11.260`):** The 3D diamond lattice
  at $K = 2/\pi$ is disordered and does not dynamically return the formula's
  inputs; `11.257`'s verbatim verdict is *"close as a number, not as a
  derivation."* No free-phase CLR run tunes the lattice to $2/\pi$ (`11.257`).
  The historical March gauge-skyrmion persistence claim (`mass ~330` over
  20,000 sweeps) was refuted by the no-kick floor control (`332` with zero
  texture injected—thermal background, `11.260`).
- **Living Vacuum experiments (`11.276–11.326`):**
  - Fresh-seed 2D hole test (`11.276`, seeds `11–18`): a 2D learning lattice
    does **not** hold a vortex pair as long as its frozen-coupling twin (`0/8`—
    lost at steps `26,150–27,350` while frozen held to the `60,000` horizon; as
    expected, with the other 5 lines holding).
  - Fresh-seed 2D settled living runs (`11.286`): `27/27` settled alive runs
    matched fixed-lattice equilibrium `K` within `0.21%`, **while `V-ALIVE`
    failed (`32/33`)** at `r = 8`, `0.98` of the fold.
  - 1D conserving-law studies (`11.316`, `11.320`, `11.322`, development-only
    with registered failures `C-C1`, `V-COV`, `R-SPEED`, and `T-SAME`): under
    first-order learning a coasting kink is dragged to rest, whereas under a
    second-order conserving law it coasts with added inertia near the rest-state
    sum up to a push-radiation balance near the lattice wave speed (not a strict
    Lorentz ceiling).
- **3D/4D Lattice Physics & Emergent Gravity (`experiments/lattice_physics/`, `EXP-LP-001`–`045` + Modules `28, 29A, 29B, 32–47` — Candidate Framework, NOT "Solved Quantum Gravity"):**
  An active computational + formal physics track explores 3D/4D diamond and
  `4-Diamond` ($A_4$) oscillator geometry anchored in zero-free-parameter
  `MotherPrimitive` + `Spine.clr` (`CLR`) + `Coherence Capital` + the Living
  Dynamic Vacuum (**Nov 2025 `CGAT` controller is retired**), under strict
  **Tier A** (classical Zero-Kleinman wave/metamaterial hardware), **Tier B**
  (real open-access astrophysical data: DESI, Planck/ACT/LiteBIRD, LIGO/GWOSC,
  LHAASO, SPARC), **Tier C** (speculative vacuum nulls), and **Tier D**
  (retired ledger) separation:
  - *Explicitly retired (`Tier D`, kept visible):* legacy `1/137.036` scalar-BKT
    derivation (`EXP-LP-033/034/035`), `[H-STIFF]`, rigid `334 fm` / `3D×1D` /
    fixed periodic 4D crystal gravity (`A_4/B_4/F_4` `5–34%` graviton
    birefringence, `EXP-LP-037/042/043`, Module 47), SPARC soliton EOS &
    `cH_0/6` (`EXP-LP-038`), 5D bulk gauge & rep-split Route D′ (`EXP-LP-040/042`),
    and classical local hidden-variable Bell models (Modules 36 & 40).
  - *Verified math, sims, Tier A & Tier B tests:* `0 → 11` `.rooted` Rung-2
    Mother-Primitive bridges (Modules 46–47), Sakharov linearized Einstein–Hilbert
    ($\gamma_{\text{PPN}} = +1$), background-free 3D dynamical Regge–Sakharov
    (`EXP-LP-028`), unique `r = 4/5` OS-positive non-backtracking simplex-projector
    fermion, zero-knob `CLR` + `Capital` living-vacuum unjamming & Anderson
    protection (`EXP-LP-045`), conformal clock protection
    ($\partial \ln \alpha / \partial K \equiv 0$, $M_{\text{Pl}}^2(K) = K R_0(K) = \mathrm{capital}(R_0(K), K)$),
    **Tier A** 3D-printable Zero-Kleinman analog-GR acoustic metamaterial `.STL`
    models (`EXP-LP-025`), and **Tier B** DESI DR2 / cosmic-birefringence /
    LIGO O4–O5 audits. See
    [`experiments/lattice_physics/README.md`](experiments/lattice_physics/README.md),
    [`docs/COHERENCE_LATTICE_EXPERIMENTS_AND_TECH_BLUEPRINT_2026-12-02.md`](docs/COHERENCE_LATTICE_EXPERIMENTS_AND_TECH_BLUEPRINT_2026-12-02.md),
    and [`docs/MOTHER_PRIMITIVES_PARADIGM_AND_RECENT_LEDGER_2026-12-04.md`](docs/MOTHER_PRIMITIVES_PARADIGM_AND_RECENT_LEDGER_2026-12-04.md).

---

## 8. How We Validate Anything

Every claim in this repository lives in one of four explicit modes—and never
borrows credit from another:

| Mode | Standard |
|---|---|
| **Lean proof (`proven`)** | Kernel-checked theorem, zero `sorry`, transitive axioms $\subseteq$ `AXIOM_ALLOWLIST.txt`, rung-clean. Proves its statement under its stated premises—never runtime conformance by itself. |
| **Numeric certificate** | Standalone script in `certs/` re-computing constants from pinned inputs within checked tolerances. |
| **Preregistered empirical claim** | Predictions, bars, and strongest nulls committed *before* runs; judged once on fresh seeds; negative outcomes recorded as they fall with no silent reruns. |
| **Imported / Frontier** | External physics values (e.g. `K_BKT = 2/π`) or open hypotheses explicitly labeled as not derived here. |

If the paradigm holds, this repository becomes a transparent, reproducible
foundation for physical intelligence. Where any piece fails, this repository is
the exact instrument that tells us why—and leaves the record intact for the next
mind to build on.
