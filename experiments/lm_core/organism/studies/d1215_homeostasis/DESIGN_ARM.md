# d1215: answer homeostasis, the closure arm for stage 2 (DRAFT, not frozen)

Status: SUPERSEDED by DESIGN 11.215 (the preregistration) and PRIOR_ART.md (the sweep). In particular, the
physics analogy below (ENTRY_CAP) is corrected there: v14's catalogue classes ENTRY_CAP as scaffold (B14); the
precedents are the context rows' bound (_gain_write) and the keys' normalization (the Hebbian trace).

Status: a DRAFT for the prior-art sweep (RESEARCH_AGENT_GUIDE step 1b). Nothing here is preregistered. The frozen
preregistration will be a DESIGN entry (11.215) after the sweep, the smoke and C2's reading.

Michael chose this arm on 2026-11-08 (~19:35): build the answer cap as a physical, local rule; screen it (smoke, twin,
Gate, guards); then a new preregistered ladder and the 64-back prediction (C64d, then C64f) on it.

## Why

DESIGN 11.214 (the scaling-law ladder, arm FCXP0K) found the late erosion's mechanism and its cause:

- **The mechanism** (recall trace, 9e2a49ce6). Filler items come (D - 1)/16 times per trial, so their slots' answer
  couplings (C[mouth, slot], Hermitian) grow without bound: rank-one blocks of norm 5-11.6 at P208, against about 1-1.8
  for target slots. In the 800-step recall, the mouth and unlit same-action filler slots amplify each other below the
  lit threshold. Then one filler lights, takes over the mouth, and lit-only inhibition puts the winner out. The stored
  target answers stay intact: the loss is at the read.
- **The cause** (C1, 27d6d0752, preregistered in 8b388f42b). Capping every slot's answer block at Frobenius norm 3
  from the P160 state (an experiment-imposed scaffold, scratchpad cont/run_probe.py "anscap") lifts L16 106's final
  evaluation 0.810 -> 0.997. The owners' late slip goes 0.116 -> 0.000, and target writes with a filler lit go
  0.886 -> 0.000.
- **The certificate** (Foundation/Rung0_Substrate/MouthCapture.lean, merged e3134f509). A unit whose answer column is
  capped at kappa, with key current at most H_k and the mouth's norm at most M, stays at or below the switching
  amplitude r_th = 0.5257 when H_k + kappa M <= r_th * 8 (P - LIT), with P the lit winner's power and LIT = 0.553.
  Nothing in the bound depends on the training length or the depth.
  - At C1's measured numbers (winner power >= 7.35 in 95% of recalls, mouth norm <= 11.92, key current <= 4),
    `organism_held_out` certifies a unit-column cap of 2.

As built, the arm cannot be certified to scale, because nothing bounds the filler columns. A bound held by each unit
can be.

## The rule (option `answer_bound`, default None = off, bit-identical)

ANSWER HOMEOSTASIS. Each hidden unit k holds one budget kappa on its total coupling to the mouth:
||C[mouth, k]||_2 <= kappa, over the W mouth units.
- **Where it acts.** After any write that changes unit k's couplings (Organism._write, the equilibrium-propagation
  learning write, after body.py's coupling rules), unit k checks its column. If ||C[mouth, k]|| > kappa, it scales the
  column (and, by Hermitian symmetry, its row C[k, mouth]) by kappa / ||C[mouth, k]||.
- **What it keeps and changes.** The direction is kept: which action the unit stores, and its phase. Only the strength
  saturates. This is multiplicative synaptic scaling.
- **Why only after writes.** The failure cuts (weaken_answer "directional": A <- (I - cut c c^H) A, with cut in [0, 1])
  never raise a column's norm. Neither do the key writes: dynamics.py, filing.py and keys.py change only the sensory
  columns [0, width). So the learning write is the only place the bound can be crossed.
- **Local.** It reads one unit's own couplings and one constant shared by every unit. There is no address, no outcome,
  and no per-memory decision.
- **Physical reading.** A per-unit coupling resource. It works the same way as the per-entry saturation the coupling
  rules already impose after every write (body.py ENTRY_CAP = 6, rule 3), but at the level of the unit.
- **kappa = 2.0, derived, not tuned.** This is MouthCapture's certified unit-column bound at C1's measured inputs:
  (r_th * 8 (7.35 - 0.553) - 4) / 12 = 2.05. C1's scaffold cap (block 3, columns 2.12) sat 6% above it and held in
  practice.
  - Target homes' columns stay near 0.76 (block median 1.08 under C1's cap), so the bound touches only over-trained
    slots.
- **Arm name.** FCXP0KH = FCXP0K (11.214's arm, unchanged) + answer_bound 2.0.

## Planned screens (to be frozen in DESIGN 11.215)

1. **Smoke.** At the twin's setting (D4, 16 per combination, seed 105), FCXP0K against FCXP0KH:
   - the bound acts (counter answer_bounds > 0), and the runs differ (not a null arm);
   - every unit's mouth column is <= kappa + 1e-12 at the end, and C stays Hermitian.
2. **Twin.** With the option off, the build is bit-identical (test_twin.py, test_harness_twin.py).
3. **C2** (running, prereg bdb73f432): the scaffold cap from a fresh organism must not read as slowing early learning.
4. **Stage A, on development seeds, paired with FCXP0K's existing runs:**
   - the Gate: R1-R5 on 101-104, every rung FCXP0K passes;
   - K = 32 on 105-108: target >= FCXP0K's - 0.05, nulls <= 0.40, contexts >= 0.95, <= 16 memories per target;
   - deep context: the new ladder's D32 runs first (105-106 x noise tags 0-2), against the as-built ladder's L32 runs.
5. **The new ladder.** 11.214's design with FCXP0KH: D16/24/32 x 105-106 x tags 0-2 to P256, checkpoints
   24/48/96/160, CV pairs, judge_1214's law, and the certificate's inputs measured on each run's final organism.
   Then C64d at the fitted P_c (interval committed first), then C64f on fresh 1301-1308.

## Questions for the sweep

- Has the program built, tested or rejected a norm bound, normalization or homeostatic scaling on couplings (answer or
  key couplings, rows or columns) before? With what result?
- Is there Lean on bounded couplings, coupling budgets, saturation or normalization: invariants under writes, or
  capacity costs of a bound?
- Do earlier results show that weakening or bounding answers hurts revision, the Gate's rungs, or K = 32? For example,
  ANSWER_WEAKENING, clear_when_open, or "answers starve at 4.4 homes per class" (11.207).
- Has frequent-item (filler) dominance of the read been seen before, and how was it handled (11.173, 11.174)?
- Any LEDGER ruling on whether a computed normalization counts as physics?
