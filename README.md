# Coherence-First Foundation

**Seeking a universal law of intelligence as physics: building toward a clean
Lean 4 derivation chain from core oscillator primitives alongside a small,
continuous Resonant Organism that learns and acts in phase dynamics.**

This repository holds two coupled lines of work under one anti-drift discipline:

1. **A Lean 4 formal library (`Foundation/`):** **1,884 registered nodes**
   (`1,883` kernel-proven, `1` explicitly marked `.assumed` definition
   `K_BKT = 2/π` in `Rung1_EM_2D/Critical.lean`, zero `sorry`; all 1,883 proven
   nodes use only Lean's standard three axioms `propext`, `Classical.choice`,
   `Quot.sound`). Two recent bridge modules (`MotherSpine.lean` and
   `SpineOrganismBridge.lean`, `DESIGN 11.360`) prove identity/specialization
   bridges from one matrix-oscillator energy `MotherPrimitive` to both the
   twisted $U(1)$ phase/organism sector and the curved $SU(2)$ frame sector.
   *(Connectivity status below: most historical and recent exploratory modules
   remain unrooted or pure mathematics islands.)*
2. **A small, continuous Resonant Organism (`experiments/lm_core/organism/`):**
   a reward-only cognitive substrate made of coupled Stuart–Landau oscillators
   whose memories live in phase couplings, tested under preregistration, matched
   nulls, seed discipline, and adversarial review.

Understanding QED and particle physics from an oscillator point of view remains
part of our broader paradigm, **but deriving constants like $\alpha$ is not our
active goal right now** (`PHY-ALPHA-CHAIN` is `FRONTIER`, P2)—and every
historical downgrade or negative control stays visible in the record.

> **Authority rule:** Prose never grants credit. Compiled Lean status lives in
> [`generated/registry.yaml`](generated/registry.yaml), machine program status
> in [`generated/program_status.md`](generated/program_status.md) and
> [`generated/living_mind_status.md`](generated/living_mind_status.md), and the
> chronological Resonant Organism & Living Vacuum lab record in
> [`experiments/lm_core/nursery_gate_v0/v15/DESIGN.md`](experiments/lm_core/nursery_gate_v0/v15/DESIGN.md).
> Note that the 31 claims in `program/` track the broader Foundation control
> graph (including fluid dynamics, semantic ear/mouth, and compression-transfer
> frontiers), whereas the Resonant Organism's preregistered results live in
> `DESIGN.md` and are summarized in
> [`experiments/lm_core/organism/RESULTS.md`](experiments/lm_core/organism/RESULTS.md).
> When prose disagrees with those records, the records win.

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
lake exe gen_views && git diff --exit-code generated/
./foundationctl check --strict
```

---

## What Is Earned vs. What Is Open

We state what has **not** been shown as plainly as what **has**.

| Area | Earned / Verified | Honestly Open, Development-Only, or Downgraded |
|---|---|---|
| **Lean 4 Library** | **1,884 registered nodes** (`1,883` kernel-proven, `1` `.assumed` definition `K_BKT = 2/π`, zero `sorry`, rung-clean, root-flag checked). Root breakdown: `144` `spine`, `267` `rooted` (`411` = `21.8%`), `102` `controller`, `39` `scaffold`, `1,025` `mathematics`, `307` `unrooted` (`1,332` = `70.7%`). `MotherSpine` (9 `.rooted`) and `SpineOrganismBridge` (11 `.rooted`) prove identity bridges connecting $U(1)$ twisted phase, $SU(2)$ curved frame, complex Stuart–Landau drift, and the exact mute-home bond-energy identity (`11.360`). | **Low graph connectivity:** at the 412-file pre-bridge audit (`11.360`), only **23/410** content modules reached any `Spine*` file, with **78 pure islands** (`53` added since 2026-10-24), `9` disconnected pairs, and a detached `34`-file Stage-2 component. Rust engine refinement (`FND-LEAN-MIND-BRIDGES`) remains `proposed`. |
| **Small Resonant Organism** | **Fresh-seed preregistered claims:** physical selection replaces screen at 1,024 oscillators (`0.974` mean, `11.61`); local Hebbian keys at parity (`11.62`); fast revision `R5` (`15/16`, 1 seed missed, `11.87`); **Stage 2 closed** at 32 contexts/cue + shared context transfer via claim bells (`11.138`); **long range closed** at 16-back full budget (`8/8 >= 0.85`) and 32-back quarter budget (`7/8 >= 0.65`, mean `~0.74`, `11.189`); **64-back** learned (`8/8`, mean `0.852` vs bar `>= 0.72`, `11.231`); **key-write lever** (`write_keys="none"`) cuts Part A 32-back key wear & empty searches to `<= 0.0002` (`8/8`, `11.263`); **64-oscillator pacemaker** holds at `K = 32` under amended race measure (`11.280`, after `11.267` failed) and at 64-back on 4 fresh seeds (`0.980` vs `0.973`, `+0.007` falling to `+0.002` without 1 seed; bound allows `3.4%` vs `2.7%` errors; `11.336`/`11.341`). | **Non-fresh / dev confirmations:** `one_turn` ran on reused `11.331` reference seeds (`11.346`) and dev Gate seeds `101–104` (`11.349`). **Unjoined / open:** lever and pacemaker not yet tested together; **128-back** (`11.279`, `64→128` factor `1.10`, `90% CI [0.96, 1.25]`) excludes the first law but cannot separate the power law from zero cost (`11.344`); **256-back** (`11.297`) failed 3 bold 6-band hand-off lines; **mute homes** (~1% of 1,156 stored homes sit within `~0.0316 rad` of $\delta = \pi$—post-hoc, unreviewed `11.359`); **late reward:** only `L0` passed a 1-seed dev look using computed `keep_recall` (`11.355`), `L1–L4` never run; **composition (`G2`)** fails (`0.00–0.03`); multi-hop & circulation open; matched external baselines owed. |
| **Scaling & Hybrid Sidequest** | None claimed as verified runtime results. | Prototype Rust kernel (`fast_lattice/`, `5.4×` faster for 2D lattice studies only—development looks, not bit-verified, `11.326`); compiled Rust/GPU organism, coupled society of organisms, and hybrid small-LLM coupling (motivated by earlier parent-program trials where exact KV-cache beat projected memory on static lookup) are roadmap directions. |
| **Multimodal Sensing** | **None — conceptual direction only.** | Untested on the Resonant Organism (every organism experiment uses abstract symbolic phase cues). In `program/`, `LM-EAR-SEMANTIC` and `LM-SEMANTIC-EAR-MOUTH` remain `FRONTIER` / `built_referee_blocked`. |
| **Oscillator Physics / QED Paradigm** | Algebraic $\alpha$-skeleton (`1/V = R_0(2/\pi)^{-4}`) is machine-checked *given* $z=4$ and imported `K_BKT = 2/π` (`PHY-ALPHA-CHAIN` stays `FRONTIER`). | **Downgraded / failed lines:** 3D diamond lattice at $K=2/\pi$ is disordered (`11.257` verbatim verdict: *"close as a number, not as a derivation"*); CLR does not self-tune to $2/\pi$ (`11.257`); historical gauge-skyrmion mass `330` was a thermal floor (`332` with zero texture, `11.260`); 2D learning lattice does *not* hold vortex pairs as long as its frozen twin (`0/8`, as expected; other 5 lines held, `11.276`); 2D settled living runs matched `K` within `0.21%` on `27/27` settled alive runs but **failed `V-ALIVE` (`32/33`)** near the fold (`11.286`); 1D conserving-law kink inertia/speed studies are development-only with registered failures (`11.316` `C-C1`/`V-COV`, `11.320` `R-SPEED`, `11.322` `T-SAME`: push-radiation balance, not a Lorentz ceiling). |

---

## Other Active Tracks in `program/`

Beyond the Resonant Organism (`DESIGN.md`), the machine-checked program graph in
[`generated/program_status.md`](generated/program_status.md) tracks 31 formal
and empirical claims—almost all `FRONTIER`—including:
- **Fluid dynamics (`PHY-WEIGHTED-VORTICITY-GRADIENT`, `PHY-FLUID-MIGRATION`, `PHY-NS-PACKET-DEPLETION`):** bounded finite-packet bookkeeping theorems only; **no Navier–Stokes regularity or PDE claim is made.**
- **Living Mind V3 organs (`LM-*`, 18 organs, 54 open rungs):** `LM-BODY-RECIPROCAL` and `LM-EP-LOCAL-LEARNING` are `PROVEN` mathematically (runtime Rust refinement open); `LM-BINDING-JOINT` and `LM-RETENTION-CRITICAL` are `EMPIRICAL`; `LM-EAR-SEMANTIC`, `LM-MOUTH-LEARNED`, `LM-SEPARATION-SEMANTIC`, and `LM-LANGUAGE-CONTINUAL` remain `FRONTIER`.
- **Transfer & scale (`XFER-*`, `FND-SCALE-SUBSTRATE-INVARIANCE`) and control integrity (`OPS-CONTROL-INTEGRITY`):** all `FRONTIER` (note the local coordination bus is a cooperative local transport, not an authenticated network service).

---

## Where to Read Next

| Document | Purpose |
|---|---|
| [`VISION.md`](VISION.md) | Research program: intelligence as physics, `MotherSpine`, small-substrate ladder, scaling, hybrid sidequest, multimodal direction, and the oscillator physics paradigm. |
| [`STEWARDSHIP.md`](STEWARDSHIP.md) | Ethics, transparency, and consciousness stewardship: honest baseline today, why observability and AGPL transparency norms belong in the design before scaling. |
| [`OPEN_PROBLEMS.md`](OPEN_PROBLEMS.md) | Concrete, falsifiable frontiers where outside researchers and agents can contribute immediately. |
| [`experiments/lm_core/organism/README.md`](experiments/lm_core/organism/README.md) | Plain-English guide to the Resonant Organism code, worlds, and Gate battery. |
| [`experiments/lm_core/organism/RESULTS.md`](experiments/lm_core/organism/RESULTS.md) | Selected ledger of fresh-seed claims, non-fresh confirmations, failures, and open walls (full chronological record in `DESIGN.md`). |
| [`experiments/lm_core/organism/LEDGER.md`](experiments/lm_core/organism/LEDGER.md) | Mechanism-by-mechanism audit: what is physics, what is broadcast, and what is still computed. |
| [`docs/LEAN_ATLAS_2026-11-07.md`](docs/LEAN_ATLAS_2026-11-07.md) | Prose guide to the Lean 4 library (non-authoritative; `generated/registry.yaml` is authoritative). |
| [`LIVING_MIND.md`](LIVING_MIND.md) | Canonical doorway for the formal program graph (`program/`, `foundationctl`, `researchctl`). |
| [`ARCHITECTURE.md`](ARCHITECTURE.md) | Design of the anti-drift Lean + certificate architecture and rung-leak gate. |
| [`LICENSE`](LICENSE) & [`CITATION.cff`](CITATION.cff) | Split license (`Apache-2.0` Lean, `CC-BY-4.0` prose/records, `AGPL-3.0-only` executable code) and citation metadata. |

---

## Repository Layout

```
Foundation/              Lean 4 formal library (414 files, 1,884 registered nodes)
  Meta.lean                NodeMeta taxonomy & root-flag declarations
  FrozenRootFlags.lean     Frozen root-flag registry (imported last in Foundation.lean)
  Rung0_Substrate/         402 files, 1,856 nodes — Primitives, Spine*, MotherPrimitive, MotherSpine, SpineOrganismBridge, organism math
  Rung1_EM_2D/             1 file (Critical.lean), 2 nodes — imported K_BKT = 2/π (.assumed) & marginality identity
  Rung2_Matter_3D/         7 files, 26 nodes — BravaisBound, CodimTwo, CoherenceSelection, Diamond, Dirac, DiracVelocity, Simplex
  Upstream/                2 files — QuaternionSU2, SphereGradient
  (Rungs 3 and 4 currently hold 0 registered nodes.)
Foundation.lean          Umbrella import file
Tools/GenViews.lean      Regenerates generated/registry.yaml and enforces axiom, rung, and root-flag gates
experiments/lm_core/
  organism/                Readable Resonant Organism package, Gate battery, pacemaker, fast_lattice, studies
  nursery_gate_v0/v15/     Frozen historical v15 baseline, RESONANT_ORGANISM.md, and DESIGN.md (11.1–11.360)
certs/                   Standalone numeric and empirical certificates (Python/NumPy)
program/                 Machine-validated claims, work packets, architecture graph, append-only event records
generated/               Auto-generated views from Lean and program/ — never hand-edited
ci/                      Anti-drift verification scripts and offline Mathlib cache management
LICENSES/                Full canonical texts of Apache-2.0, AGPL-3.0-only, and CC-BY-4.0
```

---

*Built as an open, falsifiable scientific instrument. Negative results, downgrades,
and refutations are preserved on the same footing as positive results; Lean's
kernel checks formal proofs, while preregistration logs and adversarial reviews
discipline empirical work.*
