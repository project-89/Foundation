Thinking through this from first principles.

---

## 1. The missing principle: **recurrent content-addressing through L→P**

The system is functionally feedforward despite Hermitian couplings. Encoding mode severs L↔H during routing; nothing carries L's settled pattern back to P within the physics. The harness "hop" proves the pathway works—it just doesn't exist inside the organism.

A memory system that chains, revises, and generalizes needs **output to become input** through continuous dynamics, not external copy. The substrate supports this (Hermitian C already gives P→H→P resonance). The missing piece is **L→P coupling**—either direct, or via H with L↔H left ON during settling.

---

## 2. Why register-slot architecture fails

The design treats H as a **filing cabinet** (16 drawers, 1 memory each), but the lead's intuition—Chladni modes—describes a **holographic** system where memories are distributed patterns, not localized slots.

Consequences:

| Failure | Structural cause |
|---------|------------------|
| R5 (revision) | Old slot persists. Protection and rewriting conflict because the slot IS the memory. Can't revise without collision. |
| R6 (chaining) | Feedforward: L settles, then nothing. No pathway carries the answer back as a query. |
| G2 (anti-generalization) | Per-slot filing. Novel input retrieves nearest slot's answer—no blending, no composition. |
| R4 partial | Slot collisions when 6+6 exceeds effective capacity under incumbency. |
| Capacity ceiling | Hard slot count. Distributed memory can superimpose; slots can't. |

The harness compensates by doing cognition externally (familiar/new test, resets, merges, evidence gate, encoding mode). Strip it away and the oscillator system is a lookup table with dynamical dress.

---

## 3. Concrete mechanism

**Add C[L,P] couplings**, Hermitian (so also C[P,L] = C[L,P]†). Initialize small. Train with EP during chaining phase A' (when outcome o is shown on L after cue x on P): nudge toward/away from the observed L pattern, apply correlation contrast to L↔P bonds.

**Remove encoding mode** for chaining trials. Leave L↔H active during settling.

Now after L settles:
- L's pattern → P via C[L,P]
- P's pattern → H via C[H,P]
- H's pattern → L via C[L,H]
- ...recurrent fixed point.

Chaining is a single extended settle. The harness hop becomes physics.

For **revision**, weaken the evidence gate: let failures immediately suppress the winning register (reduce its μ temporarily) and re-race. The physics explores alternatives; the strongest response survives.

---

## 4. First experiment

**Test:** Add C[L,P] (Hermitian, EP-trained), disable encoding mode on chaining trials, run R6.

**Prediction:** R6 passes on ≥6/8 seeds without harness hop. The settle time increases (recurrence adds loops), but the action on x converges to a(o(x)).

**Falsification:** If accuracy stays near chance (~0.25), the problem isn't the missing pathway but information loss at each hop—phase noise or amplitude death kills the chain. That would require strengthening drive or reducing T.

---

## 5. Leap (probably wrong, changes everything if right)

**Registers shouldn't be hardwired; basins should emerge.**

Replace the 16 fixed bistable registers with a single 32-unit hidden layer whose attractor landscape is *learned*. Initialize with random symmetric C[H,H]; let EP shape it. Memories form basins; capacity is the number of stable fixed points, which can grow, merge, or split as experience demands.

This destroys the slot ceiling, allows natural revision (basins deform continuously), and enables compositional generalization (novel inputs land in interpolated regions, producing blended outputs).

Why it's probably wrong: attractor chaos—small coupling changes can destroy old basins catastrophically. But if stability can be maintained (e.g., slow learning rate, regularization toward basin-preserving updates), you'd have a true holographic memory in this substrate.
