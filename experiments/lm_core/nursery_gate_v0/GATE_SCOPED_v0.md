# Nursery Growth Gate — scoped draft v0 (for Michael to edit)

Drafted 2026-09-25 from `experiments/lm_core/intake/NURSERY_GROWTH_GATE_PROPOSAL_2026-08-10.md`
(LMINTAKE-0001, `queued_for_human_scoping`).

This is a scoping proposal. It is not a registration or a preregistration, and it grants no credit.
Anything marked **[DECIDE]** is Michael's call.

---

## 0. Threshold, in your words

> The Living Mind becomes capable of growth at the first point where experience leaves a persistent,
> useful, self-owned change that improves what it can do later.

**Earned sentence if rungs 1–4 pass:**
> "The organism acquires and retains experience, and learns new things without destroying old ones."

**If rungs 5–6 also pass:**
> "…and revises and combines what it has learned. It is capable of cumulative growth."

**Two different questions, kept apart:**
1. *Can this organism grow?* This is the Gate. Pass or fail is judged against the organism's own
   ablations: frozen plasticity, reset memory, shuffled outcomes.
2. *Is the oscillator substrate better than alternatives at growing?* This is the comparison arms
   (§5). They are reported beside the Gate but are not part of its pass/fail.

This separation keeps "a key-value store would do better" from blocking a real capability result.
It also keeps a capability result from being read as a substrate-advantage claim.

---

## 1. The organism under test: Nursery organism v0

There is one versioned codebase, housed in the lm_core rig's organ/port structure. Each organ is a
module with a contract naming its Lean declarations, its inputs and outputs, and its clock. The
rig's per-step trace ceremony is optional for development runs.

| Organ | v0 module | Source (reuse, don't rebuild) |
|---|---|---|
| BODY | Kuramoto phase body with Langevin noise; slow couplings K_slow | rig `u1_body` seam (reviewed, pinned to Foundation energy) + nursery commit's Langevin integrator |
| EAR | soft Zeeman clamp of sensory oscillators to cue phases | nursery commit / negloop (EP-legal: `Zeeman.lean:107`) |
| LEARNING | **one swappable slot** (§4) | candidates below |
| RETENTION | address-separated fast coupling blocks + transactional commit and checkpoint store | nursery commit `transaction.py` (abort/restart byte-exact) |
| MOUTH | phase readout of motor oscillators → discrete action | B15 Rust phase reader (Lean-bounded readout error) |
| WORLD | consequence world W0 (§2), evaluator truth kept outside organism state | new, small; truth isolation per the rig's rule |
| instruments | heat/work ledger, bits metrics, fair-selection runner | negloop (validated σ̇, symmetric selection) |

**Checkpoint = the complete physical state:** phases, K_slow, fast blocks, RNG state and clocks.
Serialize it, kill the process, restart from bytes. The nursery commit already does this
byte-exactly.

---

## 2. The world W0: learning through consequences, no answer labels

The organism never receives the correct answer. It acts, and the world returns a **consequence**.

- **Cues.** Phase patterns on the sensory oscillators. Every presentation is **noisy and partially
  masked**, so exact-match lookup is not optimal. This is the stage-1 lesson.
- **Actions.** Read from the motor oscillators through MOUTH as one of 4 actions.
- **Consequences.**
  - The world returns an outcome: the observed consequence pattern, plus success or failure.
  - The learning signal must be derived from the consequence, never from a clamped answer.
- **Formal constraint on the learning channel (corrected wording).**
  - `NullBroadcast.lean:107` proves this: when a *bond-symmetric* signal, such as one global scalar,
    multiplies a *bond-antisymmetric* eligibility trace, such as a phase-velocity or directed trace,
    the update has zero projection onto the trainable reciprocal couplings.
  - `NullBroadcast.lean:135` shows that a per-site *differenced* signal survives.
  - A scalar reward that gates a *symmetric* coherence-contrast (EP) update is **not** ruled out.
  - Design rule: a consequence enters either as a per-site clamp of the observed consequence pattern,
    or as a reward gating a symmetric contrast. Never as a broadcast times an antisymmetric trace.

**Distinction sets** **[DECIDE sizes]**:
- **Set A:** 6 cues → the consequence each action produces (cue × action → outcome).
- **Set B:** 6 new cues.
- **Revision:** change the consequence rule for 1 of the A cues.
- **Recombination** (transfer by chaining):
  - A teaches cue x → outcome o.
  - B teaches outcome-state o → preferred action a.
  - The test presents x and scores whether the organism acts a.
  - x → a is never trained directly, so success requires both A and B.

---

## 2b. No oracle addressing (added after reading the seed organism)

The seed `nursery_ep_associative_commit_v1` reached retention 1.0 partly by **selecting the coupling
matrix by the cue's true identity** at query time (`matrices[str(source)]`). That is a key-value store
of matrices with oracle keys.

- **In v0 the organism must select its own memory block from the noisy cue.** This is the SEPARATION
  organ: for example, energy competition among blocks, or the block with the lowest settled energy
  wins.
- **The shared-matrix body is the honest native baseline.** The seed kept 0.925 at 5 labels.
- **Oracle addressing may run only as a diagnostic arm, and it never counts toward a rung.**

## 3. Rungs and pass criteria

**Defaults chosen 2026-09-25 (Michael delegated), all 5 seeds must pass:**
- R2: ≥ 0.70 held-out success (chance 0.25) and ≥ +0.20 over both frozen and shuffled.
- R3: ≥ 90% of the gain retained through delay plus kill-and-restart.
- R4: B meets R2, and A keeps ≥ 80% of its gain.
- R5: flip within 10 episodes; the other rules move < 10%; no resurrection.
- R6: chained success ≥ 0.50 and ≥ +0.15 over A-only and B-only.
- W0: ~32 oscillators (16 sensory, 16 motor/outcome), 4 actions, A and B of 6 cues each, cue noise
  von Mises κ = 4, one third masked.
- NPD-gated writes are deferred to v1, pending one canonical, validated NPD instrument (Michael to
  define it operationally).

Thresholds marked **[DECIDE]** get numbers before any run. Margins are over the named controls,
with paired statistics across ≥ 5 seeds. The unit is the seed, not the item (a stage-1 lesson).

| Rung | Test | Pass if | Controls that must fail |
|---|---|---|---|
| **R1 Adaptation** | Within one episode, does the internal state carry cue information? | Decodable cue information in the state > shuffled-cue null | shuffled cue |
| **R2 Learning** | After set A experience, action success on **held-out noisy presentations** of A cues | ≥ [DECIDE] above chance, and > frozen-plasticity and outcome-shuffled by [DECIDE] | plasticity frozen; outcome shuffled; answer-leak corruption (must not help) |
| **R3 Retention** | Delay (idle noisy dynamics for T), then save, terminate and restart from bytes; retest A | Retained ≥ [DECIDE, e.g. 90%] of the post-learning gain | memory reset; restart from pre-learning checkpoint; maintenance disabled |
| **R4 Cumulative** | Learn B; retest A and B | B passes R2's criterion. A keeps ≥ [DECIDE] of its gain. **Forgetting is normalized by the amount learned** (stage-1 lesson: raw forgetting rewards not learning) | relevant carrier ablated (A's blocks); memory reset |
| **R5 Revision** | Change one A rule | The changed rule flips within [DECIDE] episodes; the other A and B rules move < [DECIDE]; no resurrection after delay and restart | plasticity frozen (must not revise) |
| **R6 Transfer** | Chained recombination x → a | Success > chance and > each single-phase-only organism (A-only, B-only) | A-reset; B-reset |
| R7 Self-directed | Detects a gap, seeks experience, evaluates its own learning | Later; not scoped in v0 | — |

**Causal attribution on every rung:** the improvement must vanish when *the organism's own update
channel* is ablated. This is the proposal's first pass requirement.

---

## 4. The LEARNING slot: candidates compete on the same Gate

| Candidate | What it is | Why it's in |
|---|---|---|
| L-scaffold | Digital projected-delta learner (B13/B14), explicitly labelled non-native | Strong reference; tells us what the body and readout support at all |
| L-EP-commit | Centered-EP local write into address-separated fast blocks (nursery commit) | The one native learner that has worked (fidelity 1.0, retention 1.0) |
| L-contrast | Coherence-contrast rule on K (stage-1 A1; proven exact KL gradient, F1) | The principled local rule; weak on its own in stage 1 |
| L-fast/slow | K_fast Hebbian contrast with per-address separation, plus slow consolidation into K_slow | Your two-timescale design; the natural fix for shared-coupling interference |
| **[DECIDE]** | Any mechanism you consider core (e.g. NPD-depth-gated writes) | So the Gate tests *your* substrate, not only what I've seen |

**How each candidate is reported:** a row in the growth-curve table showing the highest rung passed
and the per-rung numbers. The organism version increments whenever a module changes.

---

## 5. Comparison arms (substrate value; reported, not part of pass/fail)

- **KV organism:** the same world, with an exact store of experienced (cue, action, outcome) at
  equal memory bytes.
- **Non-oscillator local learner:** a Gaussian-twin body with the same learning rule.
- **Backprop-trained oscillator network** (AKOrN-style): an upper bound on what the physics can
  represent.
- **Heat accounting** for oscillator arms: report bits gained per unit dissipated, *after
  subtracting frozen-body data-injection heat* (a stage-1 lesson).

---

## 6. Formal hooks: what Lean constrains or would certify

| Lean result | Role in the Gate |
|---|---|
| `NullBroadcast` (no-go for broadcast reward; the differenced signal works) | Rules out the scalar-reward design; §2 |
| F1 `CoherenceContrastKL` (candidate) | L-contrast is exact gradient descent on the KL for finite state spaces |
| `Zeeman` clamp legality | EAR is EP-legal |
| `ApproximateProtectedRetention`, addressed-bank retention | Retention bounds for address-separated storage (linear banks today) |
| **Missing: G1 basin theorem** (uniform strong-convexity basin + forward invariance) | Would certify that R3/R4 retention holds for the oscillator memories themselves. Highest-value formal target alongside the Gate. |

---

## 7. Process: light lane

- **Prereg once, then run every version.** Freeze this Gate once, including the §3 thresholds. After
  that, every organism version just runs it.
- **Development runs need no custody ceremony.** Results append to the growth-curve table.
- **Rung closure is the credit point.** When a rung is claimed for credit, a fresh reviewer replays it
  and the Foundation Decision records it.
- **No new carrier per experiment.** Mechanisms enter as modules of the organism.

---

## 8. Decisions for Michael

1. Accept or edit the capability-versus-substrate-value split (§0).
2. The W0 sizes, and whether chaining is the right transfer test (§2).
3. Numbers for every [DECIDE] threshold (§3).
4. The LEARNING candidates. Add the mechanisms you consider core (§4).
5. Where this lives: Foundation `experiments/lm_core/nursery_gate_v0/`, registered through
   `researchctl` as the scoping of LMINTAKE-0001.
