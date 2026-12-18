# Foundation · The search for a law of intelligence

**What changes in a physical system when it learns something it can use tomorrow?**

Imagine teaching a machine to recognize a bird by its call. The bird goes quiet. The machine returns to rest. What has to stay different inside it for the next call to mean something? And can you carry that experience to another computer without starting over?

Our aim is a machine that learns throughout your life, runs on hardware you own and leaves you in control of what it remembers. Foundation is where we work out the mathematics, build experiments and keep the record of what happened, including the ideas we had to give up.

[Mission](https://coherence.greenloom.org/mission/) · [Try an experiment](#teach-an-oscillator-network) · [Check a proof](#check-a-proof) · [Find an open question](OPEN_PROBLEMS.md) · [Contribute](CONTRIBUTING.md)

## The conjecture

**HYPOTHESIS** · The same physical principles that organize matter might help explain how a mind acquires, preserves and revises knowledge. We call this the [Intelligence Conjecture](https://coherence.greenloom.org/INTELLIGENCE_CONJECTURE.md).

We start with oscillators, like the hands of clocks, connected by bonds. Each clock influences how its neighbors turn. Their relative timing changes the strengths of the bonds, which then shape the next movement. This feedback is what we mean by a **living lattice**. The models use physical dynamics without neural networks in the substrate. Freezing the bonds gives us a control for testing what their motion contributes.

Our proposed principle is **Coherence Ascent**. A connection can help neighbors move together, but maintaining it costs something. Under specific conditions we can prove that the network's weighted agreement, after subtracting that cost, never decreases. Whether a change helps the system answer a new question is a separate experiment. A roomful of clocks can agree and all tell the wrong time.

## Geometry of Number · Riemann and Euler

**Can perfect agreement hide a difference?** Give each number a clock and represent multiplication by adding turns. When every hand points to midnight, every correct product fits. Every wrong answer fits too.

Riemann asks whether changing bonds can retain a trace after the hands return to the same position, and which nudge could reveal it. Euler asks which missing products would distinguish two possible inventories. Could a symbol that seems to be a basic ingredient be another symbol's square?

The [Platonic Manifolds project](https://github.com/project-89/platonic-manifolds) explores related geometry. Here you can inspect the [bond energy](Foundation/Rung0_Substrate/MotherPrimitive.lean), its [connection to phase models](Foundation/Rung0_Substrate/MotherSpine.lean) and the [living bond law](Foundation/Rung0_Substrate/Spine.lean). The [Foundation registry](generated/registry.yaml) identifies exactly which results are included in this checkout.

## Check a proof

**PROVEN (Lean 4)** · In [joint_coherence_ascent](Foundation/Rung0_Substrate/JointCoherenceAscent.lean#L222), the phases move while the bonds strengthen or weaken. The proof gives each kind of motion its own nonnegative contribution to the rate of change of free coherence capital.

The theorem concerns a finite graph of unit-amplitude oscillators with the same natural frequency, positive bonds and the specified deterministic phase and bond laws. It does not establish that a noisy machine learns, that a simulation with large time steps is stable, or that intelligence follows from increasing capital.

- **Read it** · Start with [the two primitives](Foundation/Rung0_Substrate/Primitives.lean), follow the [joint calculation](Foundation/Rung0_Substrate/JointCoherenceAscent.lean), then inspect [how the graph energy matches the underlying model](Foundation/Rung0_Substrate/SpineCoherenceAscent.lean).
- **Explore it** · The [interactive proof explorer](https://coherence.greenloom.org/lean/) offers another route through the mathematics. Its published snapshot may differ from your checkout.
- **Verify it** · Follow the [Lean build instructions](CONTRIBUTING.md#verify-the-mathematics). The [compiled registry](generated/registry.yaml) records each declaration, status and axiom basis. The [bridge audit](generated/BRIDGE_AUDIT.md) describes its relationship to the underlying laws.

The registry at revision `24ef3d367` records **3,638 entries**, including **3,637 proven** and [one imported value](Foundation/Rung1_EM_2D/Critical.lean). The registry reports zero proof placeholders and only the [allowlisted axioms](AXIOM_ALLOWLIST.txt). Use the registry at your revision for current totals.

## Teach an oscillator network

Give the [Resonant Organism](experiments/lm_core/organism/README.md) a noisy cue, let it choose an action, then tell it only whether that action earned a reward. After training, switch learning off and ask again. Can the network answer on a new presentation of each cue?

Run this from the repository root with Python, NumPy and Numba. [Set up an environment](CONTRIBUTING.md#run-a-small-replication) if needed.

```sh
python3 - <<'PY'
import sys

sys.path[:0] = ["experiments", "experiments/lm_core/nursery_gate_v0"]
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
PY
```

Compare `answered` with `correct`. With these seeds, the reference run matched all six cues. This demonstration uses a computed ranking to select a memory register. It tests familiar cues with new noise and one training seed. For a harder question, compare the [physical selection and key-writing controls](experiments/lm_core/organism/README.md#choices-you-can-make) using the same cues and tuning budget.

## Read the research record

A result that changes our minds is worth preserving. In [study d313](experiments/lm_core/organism/RESULTS.md#3-selected-preregistered--registered-failures-recorded-as-they-fell), the organism passed its task tests, but a shuffled control scored too well. The team withheld the claim. You can trace the decision through the [design log](experiments/lm_core/nursery_gate_v0/v15/DESIGN.md) and [chronological ledger](experiments/lm_core/organism/LEDGER.md).

| Question | Where to look |
| --- | --- |
| What follows from the equations? | [Lean library](Foundation.lean) · [Clifford formulation](Foundation/Rung0_Substrate/CliffordMotherPrimitive.lean) · [Architecture](docs/architecture/ARCHITECTURE.md) |
| What can an organism learn? | [Living Mind](docs/research/LIVING_MIND.md) · [Results and failures](experiments/lm_core/organism/RESULTS.md) · [Experiments](experiments/README.md) |
| How far do the models reach in physics? | [Lattice physics](experiments/lattice_physics/README.md) · [A geometry theorem](Foundation/Rung2_Matter_3D/LivingStiefelManifoldPeriodicTableAndCouplingAtlas.lean) · [Its separate simulation](experiments/lattice_physics/exp_lp095_periodic_table_stiefel_settling.py) · [Recorded output](experiments/lattice_physics/results/exp_lp095_results.json) |
| What changed, and why? | [Research decisions](program/events/) · [Work in progress](generated/program_status.md) · [Corrections](docs/ERRATA_2026-07-09.md) · [Document index](docs/INDEX.md) |

**PROVEN (Lean 4)** and **ALGEBRAIC IDENTITY** describe mathematical evidence. **MEASURED (Audited)** and **PRELIMINARY / EXPLORATORY** distinguish kinds of experimental evidence. **HYPOTHESIS** marks a proposal. **FALSIFIED / RETIRED** keeps rejected ideas visible. Historical notes describe the state of knowledge when written. Check the linked evidence and later corrections before citing a claim.

## Find your way around

| If you want to… | Start here |
| --- | --- |
| Understand the research direction | [Vision](VISION.md) · [Roadmap](docs/roadmap/ROADMAP_BEGINNING_TO_MIND.md) · [Open problems](OPEN_PROBLEMS.md) |
| See what is established today | [Proof registry](generated/registry.yaml) · [Program status](generated/program_status.md) · [Living Mind status](generated/living_mind_status.md) |
| Find a study, control or failed run | [Search experiments](experiments/README.md#search-the-registry) · [Experiment registry](experiments/registry.json) · [Agent guide](AGENTS.md) |
| Reproduce or challenge a result | [Experiments](experiments/README.md) · [Numerical checks](certs/) · [Papers](papers/) · [Contributing](CONTRIBUTING.md) |
| Follow a review | [Research decisions](program/events/) · [Review collections](docs/reviews/) · [Wave 30 transcripts](reviews/) |

The [June scaffold ledger](docs/archive/SCAFFOLD_STATUS.md) and [July synthesis](docs/archive/STATE.md)
are historical snapshots from 2026. Older research records link to these paths.
For current counts, use the generated reports above, including when an older
guide quotes a different total.

## Take part

Bring a proof, a failed reproduction, a question or a clearer explanation. [Open an issue](https://github.com/project-89/Foundation/issues/new) or [submit a change](CONTRIBUTING.md). To find collaborators across projects, visit [Coherence Lattice](https://coherence.greenloom.org/contribute/).

[Research methods](docs/METHODOLOGY.md) · [Stewardship](docs/governance/STEWARDSHIP.md) · [Agent guide](AGENTS.md) · [Licenses](LICENSE) · [Cite Foundation](CITATION.cff)
