# Nursery organism v0 + Growth Gate milestone 1

This is a development scaffold on branch `claude/nursery-gate-v0`. It is creditless: no scientific,
rung or capability credit. The scoped Gate is in `GATE_SCOPED_v0.md`, which scopes LMINTAKE-0001.

**The rule:** one organism, grown rather than rebuilt. New mechanisms enter as modules of this
organism (a new LEARNING candidate, a new organ), never as a new carrier. Every organism version
reruns the Gate, and the results form a growth curve.

## Organ contracts (milestone 1)

| Organ | Module | Contract | Formal anchor |
|---|---|---|---|
| BODY | `organism.langevin`, `organism.drift` | 32 phase oscillators; overdamped Langevin on H = −Σ_{i<j} K_ij cos(θ_i − θ_j); dt 0.01, β 20 | Kuramoto gradient flow (`KuramotoFlowGlobal`); `smoke_test.py` checks drift = −∂H/∂θ |
| EAR | clamp term in `langevin` | soft Zeeman clamp, strength 6, on the unmasked sensory sites only | `Zeeman.lean` (clamp energy bounded below, EP-legal) |
| MOUTH | `organism.decode` | best-matching output phase code (global-phase invariant) | B15 phase reader to replace it in v0.2 |
| RETENTION | `Organism.checkpoint_bytes` | the complete physical state (couplings, blocks, RNG) as exact bytes; restart reproduces answers exactly | nursery commit transaction semantics |
| LEARNING | `learners.py` (swappable slot) | one episode = (noisy cue, mask, observed consequence), never an answer label for an action | F1 `CoherenceContrastKL` (contrast = exact KL gradient, finite case) |
| WORLD | `world.py` | milestone 1: predict consequences of noisy, masked cues. Truth lives only in the world. | — |

## LEARNING candidates in milestone 1

| Arm | Status |
|---|---|
| **L-EP-shared** | The native arm: centered EP (coherence contrast) on one shared coupling matrix. The organism must separate memories itself. |
| L-EP-oracle | **Diagnostic only.** One block per *true* cue identity, as in the seed organism. Never counts toward a rung. |
| L-scaffold | A digital online softmax learner. Non-native; a reference for what the task supports. |
| control: plasticity-frozen | No learning. |
| control: outcome-shuffled | Learns toward a random consequence. |

**Sign convention:** we use ΔK = +η(⟨cos⟩_toward − ⟨cos⟩_away)/(2ν), the F1/Boltzmann gradient sign.
The seed `two_slot_delay_covariance_v4/model.py::ep_update` used the opposite sign. It still passed
because its decoder ignores a global phase: it learned anti-phase mappings.

## Run

```bash
python3 smoke_test.py      # invariants; about 15 s
python3 gate.py --seeds 5 --out results/gate_m1.json
```

## Not in milestone 1

- **Consequence-by-action** (reward-gated contrast), R5 revision and R6 chained transfer: milestone 2.
- **Fast/slow two-timescale learner, native address selection (SEPARATION) and the B15 reader.**
- **NPD-gated writes,** which wait for one canonical NPD instrument.

## Organism v0.3 (`v03/`)

v0.3 grows this organism by an optional hidden oscillator population (dense or modular) and an optional
Hermitian bond phase offset. It also adds a coherence-capital instrument (C, I_phase, rho, NPD, plus a
meta-oscillator readout) measured along learning.

- The design and its rationale are in `v03/DESIGN.md`.
- The v0.2 files above are unchanged, so the milestone-1 registered run stays reproducible at HEAD.

Run it:

```bash
experiments/lm_core/run_exact_python.sh experiments/lm_core/nursery_gate_v0/v03/smoke_test.py
experiments/lm_core/run_exact_python.sh experiments/lm_core/nursery_gate_v0/v03/gate.py --help
```
