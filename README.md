# Coherence-First Foundation

**Seeking a universal law of intelligence as physics: building toward a clean
Lean 4 derivation chain from core oscillator primitives alongside a small,
continuous Resonant Organism that learns and acts in phase dynamics.**

## Geometry of Number · Riemann and Euler

**Can perfect agreement hide a difference?** Give each number a clock and
represent multiplication by adding turns. With every hand at midnight, every
true product fits, but so does every wrong answer.

**HYPOTHESIS** · Riemann asks how bonds that strengthen and weaken can retain
history after the hands reset, and which nudges reveal it. Euler asks which
products distinguish inventories that agree on every fact shown so far.
Could a symbol that looks like a basic ingredient be another symbol's square?

**PROVEN (Lean 4)** · In a finite example, asking for a square can distinguish
two such inventories. The local proofs are conditional and await Foundation
integration. Which histories we can recover with limited, noisy probes remains open.

Start with the [bond energy](Foundation/Rung0_Substrate/MotherPrimitive.lean),
its [connection to phase dynamics](Foundation/Rung0_Substrate/MotherSpine.lean)
and the [living bond law](Foundation/Rung0_Substrate/Spine.lean). From the
Coherence Lattice root, see `docs/GEOMETRY_OF_NUMBER.md` and the notebook,
proof inventory and research plan in `platonic-manifolds/docs/geometry_of_number/`
(`README.md`, `LEAN.md`, `PROGRAM.md`).

## Foundation at a glance

This repository holds three coupled lines of pure-physics, math, and geometry work
("No AI, No Neural Networks, All Physics, Math & Geometry") under one anti-drift
discipline:

1. **A Lean 4 formal library (`Foundation/`):** **3,022 registered nodes** across
   **532 `.lean` files** (**3,021** kernel-proven, **1** explicitly marked `.assumed`
   definition `K_BKT = 2/π` in `Rung1_EM_2D/Critical.lean`, zero `sorry`; all 3,021
   proven nodes use only Lean's standard three axioms `propext`, `Classical.choice`,
   `Quot.sound`, with zero custom axioms). `MotherPrimitive`, `MotherSpine`,
   `SpineOrganismBridge`, and Rung-2 Modules 46–47 (`MotherPrimitivePhysicsBridges`,
   `SimplexProjectorAndLiquidCrystalGravity`) connect one matrix-oscillator energy
   $H_G(U)$ to the twisted $U(1)$ phase/organism sector, curved $SU(2)$ frames,
   acoustic oscillator synthesis, Platonic/Lohe/FoldCore geometry, Geometry of
   Consciousness (GoC) & BCI invariants, and 3D/4D lattice physics.
   *(Connectivity status below: 181/530 content modules now transitively reach a
   `Primitives`/`Spine*`/`Mother*` module, while 147 zero-import math islands remain.)*
2. **A small, continuous Resonant Organism (`experiments/lm_core/organism/`):**
   a reward-only cognitive substrate made of coupled Stuart–Landau oscillators
   whose memories live in phase couplings, tested under preregistration, matched
   nulls, seed discipline, and dual-family adversarial review (through `DESIGN 11.440`
   / `d463`, including `d402_mute_home_partB` confirmatory `PASS` and scope-qualified
   `LANGUAGE-3: PASS` alongside immutable negative custody on rejected stages).
3. **3D/4D Lattice Physics & Emergent Quantum Gravity (`experiments/lattice_physics/` — Candidate Framework, NOT "Solved Quantum Gravity"):**
   the `EXP-LP-001`–`045` computational physics suite (paired with causal
   Minkowski Modules `28, 29A` in Rung 0 and Rung-2 Modules `29B, 32–47`, all
   Referee `PASS`, moving Rung 2 from `0 → 11` `.rooted` Mother-Primitive
   bridges), anchored strictly in zero-free-parameter `MotherPrimitive` +
   `Spine.clr` (`CLR`) + `Coherence Capital` + the Living Dynamic Vacuum
   (**Nov 2025 `CGAT` controller is RETIRED**). Ships 4 core engines, JSON
   receipts in `results/kz_pilot_2026-12-01/`, 53 figures (`fig1`–`fig53`), 4
   watertight 3D-printable `.STL` Zero-Kleinman analog-GR acoustic metamaterial
   models (`EXP-LP-025`), and 3 zero-CDN interactive viewers — strictly separated
   into **Tier A** (classical wave/metamaterial hardware), **Tier B** (real
   DESI, Planck/ACT/LiteBIRD, LIGO/GWOSC, LHAASO, SPARC data), **Tier C**
   (speculative vacuum nulls), and **Tier D** (retired ledger).

> **Authority rule:** Prose never grants credit. Compiled Lean status lives in
> [`generated/registry.yaml`](generated/registry.yaml), machine program status
> in [`generated/program_status.md`](generated/program_status.md) and
> [`generated/living_mind_status.md`](generated/living_mind_status.md), the
> chronological Resonant Organism & Living Vacuum lab record in
> [`experiments/lm_core/nursery_gate_v0/v15/DESIGN.md`](experiments/lm_core/nursery_gate_v0/v15/DESIGN.md)
> (summarized in [`experiments/lm_core/organism/RESULTS.md`](experiments/lm_core/organism/RESULTS.md)),
> and the Lattice Physics ledger in
> [`experiments/lattice_physics/README.md`](experiments/lattice_physics/README.md).
> Note that the 31 claims in `program/` track the broader Foundation control
> graph (including fluid dynamics, semantic ear/mouth, and compression-transfer
> frontiers). When prose disagrees with compiled or event-sourced records, the
> records win.
>
> **For agents and new contributors:** start at [`AGENTS.md`](AGENTS.md) (1-page
> orientation) and [`AGENT.md`](AGENT.md) (full governance & Directive #0).

---

## Try It in Two Minutes

### 1. Run the small Resonant Organism (Python + NumPy)

This example runs the twin-locked `v15` baseline configuration
(`selection="screen"`—a computed ranking—and `write_keys="all"`; verified
locally at `6/6` in `1.44s`), learning 6 cues from noisy phase patterns by
**reward alone** (no target labels, no backpropagation, one continuous
oscillator trajectory). See
[`experiments/lm_core/organism/README.md`](experiments/lm_core/organism/README.md)
for the physical-selection (`selection="physical"`), Hebbian-key
(`tuning="hebbian"`), and key-write lever (`write_keys="none"`) options.

```python
import sys; sys.path[:0] = ["experiments", "experiments/lm_core/nursery_gate_v0"]
import numpy as np
from lm_core.organism import Organism
from world1 import make_bandit_world

world = make_bandit_world(241)
organism = Organism(world.action_codes, seed=241, selection="screen", beat=True)

rng = np.random.default_rng(7)
order = [c for c in world.cues("A") for _ in range(48)]
rng.shuffle(order)
for c in order:
    cue, mask = world.present(c, rng, 1)
    organism.learn_from_reward(cue[0], mask[0], lambda a: world.reward(c, a))

ev = np.random.default_rng(8)
for c in world.cues("A"):
    cue, mask = world.present(c, ev, 1)
    r = organism.respond(cue[0], mask[0], learn=False, rng=ev)
    print(f"cue {c}: answered {r.action}, correct {world.rule[c]}, home {r.register}")
```

### 2. Verify the Lean 4 Library & Anti-Drift Gates

```sh
elan toolchain install $(cat lean-toolchain)
python3 ci/lean_cache.py acquire          # fetch pinned Mathlib cache
python3 ci/lean_cache.py verify           # offline rehash preflight
lake --no-cache build                     # compile Foundation/, Foundation.lean, and Tools/
lake --no-cache exe gen_views && git diff --exit-code generated/registry.yaml
./foundationctl check --strict
```

---

## What Is Earned vs. What Is Open

We state what has **not** been shown as plainly as what **has**.

| Area | Earned / Verified | Honestly Open, Development-Only, or Downgraded |
|---|---|---|
| **Lean 4 Library** | **3,022 registered nodes** across **532** `Foundation/` files (**3,021** kernel-proven, **1** `.assumed` definition `K_BKT = 2/π`, zero `sorry`, zero custom axioms, rung-clean, root-flag checked). By rung: Rung 0 = `2,836`, Rung 1 = `2`, Rung 2 = `184` (no longer isolated: **`0 → 11` `.rooted` Mother-Primitive bridges** via **Module 46 `MotherPrimitivePhysicsBridges.lean`** [8 `.rooted`] & **Module 47 `SimplexProjectorAndLiquidCrystalGravity.lean`** [3 `.rooted` + 1 `.mathematics`, zero free parameters]). By root: `144` `spine`, `440` `rooted` (`584` = `19.3%`), `130` `controller`, `39` `scaffold`, `1,959` `mathematics`, `310` `unrooted` (`2,269` = `75.1%`). Covers `MotherPrimitive`/`MotherSpine`, acoustic oscillator synthesis (9 modules), Platonic/Zero-NN/Lohe/FoldCore (Modules 1–31), GoC & BCI invariants, runtime-bridge Tier-2 contracts, Resonant Organism Waves, and Modules `28, 29A, 29B, 32–47` physics tower. | **Partial graph connectivity:** **181/530** content modules transitively reach a `Primitives`/`Spine*`/`Mother*` module, leaving **147** zero-import mathematics/exploratory islands. Rust sparse/float32 engine trace refinement (`FND-LEAN-MIND-BRIDGES`) remains open. |
| **Small Resonant Organism & Embodied/Language Frontier** | **Classic v15/organism fresh-seed claims:** physical selection replaces screen at 1,024 oscillators (`0.974` mean, `11.61`); local Hebbian keys (`11.62`); fast revision `R5` (`15/16`, `11.87`); **Stage 2 closed** at 32 contexts/cue + shared context transfer (`11.138`); **long range closed** at 16- and 32-back (`11.189`); **64-back** (`0.852`, `11.231`); **key-write lever** (`write_keys="none"`, `11.263`); **64-oscillator pacemaker** (`11.280`, `11.336`/`11.341`); **mute-home confirmatory `PASS`** (`d402_mute_home_partB`: `unit0_phasor` removes monopole collapse `0/9` OL & `0/11` CL-all vs `7/9` monopole collapse, Fresh Gate `n=16`, Opus 5.5 R1+R2 upheld). **Embodied & Unified Frontier (`d411–d463`):** scope-qualified confirmations across delayed credit, continuous 2D maze/SLAM, fiber-bundle LM (`d427` `71.97` vs `KN3 76.37`), Stages S0–S13 scoped deliverables (`d431–d452`), and **`d463` Stage S23 Pure-Physics `LANGUAGE-3: PASS`** (`6/6` Primary Holm, `14/14` gates, unanimous Dual-Family R2 `0B/0M`). | **Classic organism open walls:** lever + pacemaker not yet joined; `one_turn` non-fresh (`11.346`, `11.349`); `d402` live closed-loop `B1(i-CL-ctx)` `m=2 < 3` withheld as descriptive only; 128/256-back depth law open (`11.279`, `11.297`, `11.344`); classic `v15` `L0–L4` delayed reward & `G2` composition open. **Embodied/Unified candid negatives & rejections (immutable custody):** Stages S9 (`d440`), S10-v1 (`d441`), S10-A (`d442`), S10-B-v1 (`d443`), S10-B2 (`d445`), S11 (`d446`), S10-B3 (`d447`), S11-v2 (`d451`), S14-v2 (`d454`), and S15–S22 (`d455–d462`) recorded `0` confirmatory credit; `d463` `LANGUAGE-3` emits grounded telegraphic continuations (`G14 = 0.457`), not fluent prose, and trails unconstrained `128D` vector EMA / `ArgmaxKNN` where disclosed. |
| **3D/4D Lattice Physics & Emergent Gravity (`experiments/lattice_physics/`)** | **Candidate Framework (NOT "Solved Quantum Gravity") — Verified Math, Sims, Tier A & Tier B (`EXP-LP-001`–`045` + Modules `28, 29A, 29B, 32–47`):** Emergent Sakharov linearized Einstein–Hilbert ($\gamma_{\text{PPN}} = +1$); background-free 3D dynamical Regge–Sakharov (`EXP-LP-028`); unique `r = 4/5` OS-positive non-backtracking simplex-projector fermion (`Tr(H^{1..5}) \equiv 0`, chair-hex trace `-1024/125`, exact 4D inversion); single-shell rank-6 graviton birefringence no-go (`A_4/B_4/F_4` vs. 120-vertex `600-cell` `2I` exact 2/4/6-design); zero-knob pure `CLR` + `Capital` living-vacuum unjamming & Anderson-localization protection (`EXP-LP-045`, **Nov 2025 `CGAT` retired**); conformal clock protection ($\partial \ln \alpha / \partial K \equiv 0$ with $M_{\text{Pl}}^2(K) = K R_0(K) = \mathrm{capital}(R_0(K), K)$); **Tier A Hardware 1** (`EXP-LP-025`: 4 watertight 3D-printable `.STL` Zero-Kleinman analog-GR acoustic metamaterials + BOM + viewer); **Tier B Real Astrophysical Data** (DESI DR2 $F(K)R$, `E=12, N=0` cosmic birefringence + LiteBIRD `0.61–0.63`, LIGO O4/O5 `11.8%` Boltzmann echo window). | **Explicitly Retired (`Tier D`, kept visible):** Legacy `1/137.036` scalar-BKT derivation (`11.257`, `EXP-LP-033/034/035`), `[H-STIFF]`, rigid `334 fm` / `3D×1D` / fixed periodic 4D crystal gravity (`A_4/B_4/F_4`, `EXP-LP-037/042/043`), SPARC soliton EOS & `cH_0/6` (`EXP-LP-038`), 5D bulk gauge & rep-split Route D′ (`EXP-LP-040/042`), classical local hidden-variable Bell models (Modules 36 & 40), March skyrmion thermal-floor claim (`11.260`), and 2D/1D living-vacuum registered failures (`11.276`, `11.286`, `11.316–11.322`). **Open Emergent-Gravity Problems (`OPEN_PROBLEMS.md` §4):** non-perturbative 4D dynamical triangulations phase transition, nonlinear spin-2 diffeomorphism Ward identity at $\Lambda a \sim 1$, Lorentzian 4D path integral / black-hole entropy, and SM $\mathrm{Str}[1] = -62$ / gauge-coupling split (`PHY-ALPHA-CHAIN` remains `FRONTIER`). |
| **Scaling, Hardware & Multimodal Direction** | Pure-Rust zero-crate edge core prototype (`d449` `living_mind_pi_rs/`, `19.11 µs/tick` @ `M=64`, `<= 6.44e-15` float parity vs Python; honestly `~7×` slower than 1-step compiled Hopfield) and analog readiness spec (`d449`, `HARDWARE-FRONTIER OPEN`). | Compiled GPU/society-of-organisms scaling, hybrid small-LLM continual adaptation, physical fabrication of `EXP-LP-025` acoustic metamaterials, and multimodal Resonant Organism sensing (`LM-EAR-SEMANTIC`, `LM-SEMANTIC-EAR-MOUTH` remain `FRONTIER` / `built_referee_blocked`) are open frontiers. |

---

## Other Active Tracks in `program/`

Beyond the Resonant Organism (`DESIGN.md`) and Lattice Physics (`experiments/lattice_physics/`),
the machine-checked program graph in [`generated/program_status.md`](generated/program_status.md)
tracks 31 formal and empirical claims—almost all `FRONTIER`—including:
- **Fluid dynamics (`PHY-WEIGHTED-VORTICITY-GRADIENT`, `PHY-FLUID-MIGRATION`, `PHY-NS-PACKET-DEPLETION`):** bounded finite-packet bookkeeping theorems only; **no Navier–Stokes regularity or PDE claim is made.**
- **Living Mind V3 organs (`LM-*`, 18 organs, 54 open rungs):** `LM-BODY-RECIPROCAL` and `LM-EP-LOCAL-LEARNING` are `PROVEN` mathematically (runtime Rust refinement open); `LM-BINDING-JOINT` and `LM-RETENTION-CRITICAL` are `EMPIRICAL`; `LM-EAR-SEMANTIC`, `LM-MOUTH-LEARNED`, `LM-SEPARATION-SEMANTIC`, and `LM-LANGUAGE-CONTINUAL` remain `FRONTIER`.
- **Transfer & scale (`XFER-*`, `FND-SCALE-SUBSTRATE-INVARIANCE`) and control integrity (`OPS-CONTROL-INTEGRITY`):** all `FRONTIER` (note the local coordination bus is a cooperative local transport, not an authenticated network service).

---

## Where to Read Next

| Document | Purpose |
|---|---|
| [`AGENTS.md`](AGENTS.md) | **Start here (1-page agent & collaborator front door):** core paradigm, authority rule, live counts, track map, essential commands, and guardrails. |
| [`AGENT.md`](AGENT.md) | Full Foundation governance handbook: Directive #0 (symmetric selection budgets & nulls), errata E1–E11, and control-plane discipline. |
| [`VISION.md`](VISION.md) | Research program: intelligence as physics, `MotherPrimitive` → `MotherSpine`, small-substrate ladder, scaling, and the oscillator physics paradigm. |
| [`OPEN_PROBLEMS.md`](OPEN_PROBLEMS.md) | Concrete, falsifiable frontiers where outside researchers and agents can contribute immediately. |
| [`STEWARDSHIP.md`](STEWARDSHIP.md) | Ethics, transparency, and consciousness stewardship: honest baseline today, why observability and AGPL transparency norms belong in the design before scaling. |
| [`experiments/README.md`](experiments/README.md) | Directory guide indexing all 7 experimental tracks (active Resonant Organism & Lattice Physics vs. specialized/historical tracks). |
| [`experiments/lm_core/organism/README.md`](experiments/lm_core/organism/README.md) | Plain-English guide to the Resonant Organism code, worlds, and Gate battery. |
| [`experiments/lm_core/organism/RESULTS.md`](experiments/lm_core/organism/RESULTS.md) & [`LEDGER.md`](experiments/lm_core/organism/LEDGER.md) | Selected ledger of fresh-seed claims, non-fresh confirmations, rejections, and mechanism-by-mechanism physics vs. computed audit (full record in `DESIGN.md`). |
| [`experiments/lattice_physics/README.md`](experiments/lattice_physics/README.md) | Complete 3D/4D Lattice Physics guide (`EXP-LP-001`–`045`), Tier A/B/C/D adjudication, hardware STLs, and WebGPU/WebGL2 viewers. |
| [`docs/INDEX.md`](docs/INDEX.md) | Categorized index of the 300 indexed top-level files and 14 subdirectories in `docs/` (including [`MOTHER_PRIMITIVES_PARADIGM_AND_RECENT_LEDGER_2026-12-04.md`](docs/MOTHER_PRIMITIVES_PARADIGM_AND_RECENT_LEDGER_2026-12-04.md) and [`LEAN_ATLAS_2026-11-07.md`](docs/LEAN_ATLAS_2026-11-07.md)). |
| [`LIVING_MIND.md`](LIVING_MIND.md) | Canonical doorway for the formal program graph (`program/`, `foundationctl`, `researchctl`). |
| [`ARCHITECTURE.md`](ARCHITECTURE.md) | Design of the anti-drift Lean + certificate architecture and rung-leak gate. |
| [`STATE.md`](STATE.md) & [`SCAFFOLD_STATUS.md`](SCAFFOLD_STATUS.md) | **Historical archives** (July 2026 synthesis snapshot & June 2026 scaffold honesty ledger; kept at root for `program/` reference integrity — never live status). |
| [`LICENSE`](LICENSE) & [`CITATION.cff`](CITATION.cff) | Split license (`Apache-2.0` Lean, `CC-BY-4.0` prose/records, `AGPL-3.0-only` executable code) and citation metadata. |

---

## Repository Layout

```
AGENTS.md / CLAUDE.md    Concise agent front door & harness pointer
AGENT.md                 Full governance handbook, Directive #0, and errata E1–E11
Foundation/              Lean 4 formal library (532 files, 3,022 registered nodes)
  Meta.lean                NodeMeta taxonomy & root-flag declarations
  FrozenRootFlags.lean     Frozen root-flag registry (imported last in Foundation.lean)
  Rung0_Substrate/         499 files, 2,836 nodes — MotherPrimitive/Spine, CLR, Bessel, EP, runtime bridge, Acoustic, Platonic/Lohe/FoldCore, GoC/BCI, Organism Waves
  Rung1_EM_2D/             1 file (Critical.lean), 2 nodes — imported K_BKT = 2/π (.assumed) & marginality identity
  Rung2_Matter_3D/         28 files, 184 nodes — Diamond, Dirac, Simplex + Modules 32–47 (incl. 11 .rooted Mother-Primitive bridges)
  Upstream/                2 files — QuaternionSU2, SphereGradient
  (Rungs 3 and 4 currently hold 0 registered nodes.)
Foundation.lean          Umbrella import file (all 532 Foundation/ modules imported)
Tools/GenViews.lean      Regenerates generated/registry.yaml and enforces axiom, rung, and root-flag gates
experiments/             All empirical tracks (see experiments/README.md)
  lm_core/organism/        Resonant Organism package, Gate battery, pacemaker, studies (d264–d463)
  lm_core/nursery_gate_v0/ Frozen historical v15 baseline, RESONANT_ORGANISM.md, and DESIGN.md (11.1–11.440)
  lattice_physics/         EXP-LP-001..045 physics suite, Phase-3 STL hardware kit, WebGPU/WebGL2 viewers
  ep_kuramoto/, ep_vehicle/, lm_hello/, n2_strict_minima/, attention_correspondence/   Historical & specialized tracks
certs/                   15 standalone numeric and empirical certificates (Python/NumPy)
program/                 Machine-validated claims, work packets, architecture graph, append-only event records
generated/               Auto-generated views from Lean and program/ — never hand-edited
docs/                    300 indexed top-level theory/audit/prereg files + 14 subdirs (see docs/INDEX.md)
ci/                      Anti-drift verification scripts and offline Mathlib cache management
LICENSES/                Full canonical texts of Apache-2.0, AGPL-3.0-only, and CC-BY-4.0
```

---

*Built as an open, falsifiable scientific instrument. Negative results, downgrades,
and refutations are preserved on the same footing as positive results; Lean's
kernel checks formal proofs, while preregistration logs and adversarial reviews
discipline empirical work.*
