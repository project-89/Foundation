# Synthesis: joint ascent, driven lattices, and the nursery organism (2026-09-29)

**Status:** a record, not a result. Only Lean theorems with Decisions are established. Everything else is scratch:
small lattices and 1-4 seeds, with nothing registered. Tiers are marked in each section.

## 1. Where every result lives

| Work | Status | Location |
|---|---|---|
| Joint coherence ascent (LMHYP-0044) | complete; Decision 73082ce6 | `main` (pushed at f43ecff1): `Foundation/Rung0_Substrate/JointCoherenceAscent.lean` |
| Thermal, positivity/structural, convergence (LMHYP-0045) | complete; Decision c6165b9f | `main`: `ThermalJointCoherenceAscent.lean`, `JointCoherenceAscentExtensions.lean`, `JointCoherenceConvergence*.lean` |
| Amplitude instance + driven capital balance (LMHYP-0046) | complete; Decision 9cfb7450 | `main`: `AmplitudeJointCoherenceAscent.lean` |
| Joint-ascent numerics, landscape map (traps; stable band lag > arccos(4/r)) | scratch | `main`: `experiments/lm_core/theory/joint_ascent/` (+ `landscape/`) |
| NPD instrument defect (counts non-progressing levels as depth) | scratch finding | `main`: `theory/joint_ascent/check_npd_dynamics.py`, `npd_dynamics.log` |
| Nursery v0.7 two-system | complete; Decision fcc3027b (relative G1 win only) | `main`: `experiments/lm_core/nursery_gate_v0/two_system/` |
| Nursery v0.8 dev: A1-A6 addressing, B1-B2 arbitration, C1-C5 G2 diagnosis | scratch, unregistered | branch `claude/nursery-v08` (local 1abcc0e4; origin holds only a2e8daba, pushed by mistake): `nursery_gate_v0/v08/DESIGN.md` |
| Driven lattices §1-10 | scratch, unregistered | branch `claude/driven-lattice` (local): this directory, `README.md` |
| Backups of both local branches + main | local disk only | `~/p89-backups/2026-09-29/` (bundle + MANIFEST.sha256) |

## 2. What each piece says

**PROVEN** (Lean, Decisions):
- The CLR is the natural gradient of the joint potential G.
- Free capital is non-decreasing under relaxation, and a thermal version also holds.
- Trajectories converge to the equilibrium set.
- The Stuart–Landau amplitude case is an instance.
- Driven balance: dC/dt = D − ∂ₜE.
- These are relaxation laws. Capital can exceed its relaxation bound only through drive power.

**MEASURED** (scratch; see each README or DESIGN section):
- **Driven §1–2:** the CLR seeks agreement. Under a drive it avoids the drive, and it locks onto its own rhythm.
  Coherence is cheap.
- **Driven §3:** a world-coupled EP channel stores a pattern in the couplings; a vortex becomes one flux quantum. If
  the channel forgets, the stored pattern is a dissipative structure.
- **Driven §4:** power pays to BUILD structure. Upkeep costs only the leak. Growth is bounded by novelty, not power.
- **Driven §5:** transfer ("learning to learn") appears only when items share structure. Unrelated items interfere.
- **Driven §6:**
  - A local lattice has about one item of capacity. A dense store holds about 0.08N.
  - Fast learning overwrites. Slow learning plus interleaving accumulates.
  - A shared-structure family keeps its gist and loses its individuals.
- **Driven §7:**
  - Sparse expansion on the raw cue halves within-family code overlap.
  - Combined with error-driven (or mean-subtracted) storage, it recovers individuals: identity 0.55–0.75 vs 0.12–0.55.
  - It makes Hebbian storage of unrelated items perfect at 8 of 8.
  - Separation substitutes for rehearsal.
  - It does nothing with plain Hebbian superposition.
- **Driven §9 (replay without an oracle):**
  - With separation, plain sequential learning beats every replay source the organism could have.
  - Without separation, the organism's own archive recovers most of the oracle's value.
  - EP memories are shallow, so dreaming from noise yields junk.
- **Driven §10 (growth):**
  - Collision-directed growth beats matched uniform growth in-sample.
  - It generalizes to held-out similar items ONLY in a lawful world (+0.24 identity, 8/8 seeds; null in an
    unlawful one).
- **v0.8:**
  - The θ_protect reconsolidation gate fixes addressing.
  - The vote_fam read policy fixes arbitration.
  - G2 (compositional generalization): the organism's own archive teaches lookup, while fresh balanced data learns the
    rule.
  - Coverage, cluster purity and the cold commit are not the bottleneck. Stimulus quality and early prototype fidelity
    are.

## 3. The convergence

The driven-lattice series began as a physics question: can a drive build structure that relaxation loses? It was not
aimed at the organism. Step by step, it re-derived the organism's architecture and its two open problems:

| Step | What the physics probe forced | Organism counterpart |
|---|---|---|
| §1–2 | relaxation alone seeks agreement and avoids the world | needs a world-coupled channel |
| §3 | EP stores the world's pattern in couplings | the organism learns by EP |
| §4 | building costs power; keeping costs only the leak; novelty bounds growth | curiosity / novelty drive; consolidation leak |
| §5 | transfer needs shared structure | a lawful world (W1 factor structure); the G2 test |
| §6 | fast learner overwrites; slow interleaved learner accumulates | the two-system design and sleep replay (v0.7/v0.8) |
| §6 | shared structure blurs individuals | G2's "own archive teaches lookup" and merged clusters |
| §7 | sparse expansion on the RAW cue plus error-driven storage keeps individuals | the v0.9 DG stage (canon: DG-FAILS-INFO-ABSENT says it must be on the raw cue) |
| §9 | separation makes replay nearly unnecessary; shallow EP memories cannot be dreamed | replay from the literal archive; a deepening consolidation step for free recall |
| §10 | collision-directed growth transfers only in a lawful world | neurogenesis at collisions; its payoff scales with how lawful the world is (canon PLACEMENT-UNRESOLVED, resolved in the toy) |

**Why it matters.** The same constraints shaped the hippocampal-neocortical system:
- complementary learning systems (McClelland, McNaughton & O'Reilly 1995);
- dentate-gyrus pattern separation (Marr 1971; Treves & Rolls 1992);
- sparse codes against catastrophic interference (French 1991).

When an oscillator substrate driven by coherence ascent is pushed toward accumulation and lands on the same
solutions, that is evidence the constraints are real and set by the problem. It is not evidence that our substrate is
right.

**Limits.**
- We chose the questions knowing the organism's design. The convergence is in the ANSWERS: each step had a falsifier
  that could have fired.
- Several did fire:
  - §4: no co-growth;
  - §5: unrelated items interfere;
  - §6: weak transfer for the structured family;
  - §7: plain Hebbian storage fails;
  - §9: own-archive replay no better than none with separation, and the unlearning hypothesis was not supported;
  - §10: no held-out gain in the unlawful world.

## 4. Ideas from discussion (untested; recorded so they are not lost)

- **Thermodynamics of memory.**
  - Driven balance, read physically: a drive pays for building stored structure; maintenance pays for the leak.
  - Open-ended growth is limited by the supply of novel structure in the drive.
- **"The universe as a coherence-capital learner".**
  - The proven part is a Lyapunov function for relaxation. It gives direction without teleology.
  - The driven part is the balance law.
  - The compounding part is a testable claim, not an established one. On present evidence it needs:
    - world-coupled plasticity;
    - a lawful world;
    - capacity;
    - separation;
    - slow consolidation.
- **Quantum vacuum as a drive; heat death vs life.**
  - Speculative, with no probe.
  - Standard physics: the vacuum is a ground state and yields no net work. Stellar output is fusion of finite fuel.
- **Morphic resonance analogy.**
  - Not supported by evidence: McDougall's rat results had confounds, and crystallization speed-ups are explained by
    seeding.
  - The grounded analogue is §5–7: templates stored in a shared medium make later items cheaper. There is no nonlocal
    channel.

## 5. Open threads and pending decisions

- **Next probes:**
  - §8 k/M sweep (running);
  - a deepening consolidation step so EP memories can be free-recalled (dreamed);
  - §9-10 at higher load (16+ items) and growth with EP storage;
  - v0.8 G2 n_min consolidation;
  - then register v0.8 on fresh seeds 11–15 with the P1 guards.
- **v0.9:** a DG stage on the raw cue, a growth law (nucleate/prune at the 4/r band), and register recruitment.
- **Awaiting the user:**
  - push the local branches (nursery-v08 and driven-lattice), and decide what to do with the stale origin
    `claude/nursery-v08`;
  - retire canon composite C;
  - fix the NPD instrument;
  - Codex worktree cleanup;
  - the α audit / film agent's em.rs change;
  - whether to hand the driven-lattice finding (world-coupled learned flux may hold the proton knot) to the film agent;
  - the disk is at 20 GB free on 2026-09-29, down from ~46 GB on 2026-09-28.
