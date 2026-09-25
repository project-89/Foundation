# Gap map: the LANGUAGE group (MOUTH, WIRE, N2, TEMPORAL, LANGUAGE)

Date: 2026-09-22. This was a read-only pass over `foundation-main` at `d6ce82b5`. No `lake build` was run and no
Lean was executed: every statement cited below was read directly from source.

**The question tested.** The owner believes: *"we had in Lean most of the mechanisms we needed for learning
etc and for our language mind."* This map tests that belief for the five organs of this group, their 16
experiment-ladder rungs, the 36 interfaces that touch them, and the language-specific cross-cutting items: the
language-as-removable-interface invariant, token/symbol grounding, the semantic ear/mouth v1.4 packet,
cross-settle temporal credit, and sequence memory.

**Path abbreviations.**

| Abbreviation | Path |
|---|---|
| `LM` | `/Users/parzival/workspace/foundation-main/program/architecture/living_mind.json` (the authority for what the mind needs) |
| `F/` | `/Users/parzival/workspace/foundation-main/` |
| `R0/` | `F/Foundation/Rung0_Substrate/` |
| `ST` | `F/generated/living_mind_status.md` |
| `SP/` | `/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/89541405-bcd3-4b07-922d-bb4d6b4daa5d/scratchpad/` |

"UNBUILT" marks a file that is not in the import closure of `Foundation.lean`. Such a file is not checked by CI and
has no registry node (`SP/inventory/L2_foundation_lib.md:238-258`).

**Formal status key.**

- **PROVED-GENERAL:** the theorem applies to the actual oscillator dynamics.
- **PROVED-TOY:** the theorem holds on a finite or tiny instance. Here that is mostly 2 cells with phases in {0, π}, integer couplings, and lifetimes of at most 8–18 ticks.
- **CONDITIONAL:** the hard premise is a supplied structure or certificate that is never constructed.
- **IDENTITY-ONLY:** a correct identity, usually a gradient formula, that says nothing about whether the mechanism performs.
- **ABSENT:** nothing relevant exists.

**Empirical status key.**

- **DEMONSTRATED-VS-NULL:** the mechanism beat its strongest matched null.
- **RUNS-BUT-LOSES:** it ran and lost to a null or baseline.
- **NOT-RUN:** it has not been run.

---

## 1. Bottom line for this group

**What the Lean really has.** Five kinds of content deserve credit.

1. **Exact EP gradient identities for every in-energy parameter in the group.** These cover the mouth bond
   (`R0/Mouth.lean:74,97`) and the reciprocal two-slot successor carrier (`R0/ReciprocalTwoSlotSuccessorRepresentation.lean:302`).
   All are instantiations of `R0/FiniteTempEP.lean:206`. A new scratch candidate (`SP/negentropy_loop/lean/CoherenceContrastKL.lean:283,506`)
   adds the exact KL gradient of a visible marginal on a finite phase grid. This is the Boltzmann-machine rule.
2. **General legality and no-go theorems that force this group's architecture.**
   - The antisymmetric part of K cancels from the reciprocal force (`R0/Cancellation.lean:178`).
   - A directed flow has no scalar potential (`R0/NonreciprocalFlow.lean:174`).
   - A global scalar times the XY eligibility trace is exactly null on reciprocal couplings (`R0/NullBroadcast.lean:107,123`).
   - The one-step settle Jacobian is symmetric, which is the GDU *precondition* (`R0/GduPrecondition.lean:95`).

   These are the reason the program separates WIRE from BODY, and N2 from WIRE.
3. **End-to-end probabilistic learning theorems with no success premises, but only on toys.** Each runs on 2 cells with binary phases:
   - successor acquisition (`R0/ObservedSuccessorAssociationLearning.lean:226`);
   - a physical hop readout (`R0/BoundedSuccessorActuation.lean:265`);
   - delayed eligibility and reward-only credit, tested against wrong-event and shuffled nulls
     (`R0/DelayedSuccessorEligibility.lean:126,152`; `R0/RewardCreditControls.lean:186,300`);
   - continual learning A → B → revise A (`R0/ContinualAssociationControls.lean:1026`).

   These files are honest: they prove that their own lookup baseline wins (`:783`) and that direct supervision beats reward
   (`R0/RewardCreditControls.lean:312`).
4. **Conditional contracts.**
   - The grounded-symbol contract C1–C5 (`R0/GroundedSymbolContract.lean:63,118,178,249,288`) includes the
     removable-surface theorem. Its five premise structures are instantiated nowhere; the file is their only user.
   - The N2/C9 constraint skeleton and barrier logic (`R0/CycleWinding.lean:43-427`; `R0/CycleBarrier.lean:77`).
     Its own header says it "constructs no concrete `Fin 9` phase vector and proves no critical point"
     (`R0/CycleWinding.lean:17-23`).
5. **A toy WIRE actuator.** `R0/BoundedSuccessorActuation.lean:324,326,340` has toy analogues of each of the three WIRE-2 nulls
   (g = 0, reversed, symmetric), but on a scalar servo rather than a Kuramoto separatrix.

**What is not there.** No theorem, at the generality of the actual dynamics, shows that any mechanism in this group
*performs*.

- **MOUTH.** Nothing shows that an EP-trained readout reads anything. There is no held-out-loss theorem. Winner-selection
  dynamics are declared OPEN at `R0/Mouth.lean:29-30`. There is no calibration theorem, and no mixing or ergodic result
  that would let a running body supply the Gibbs averages the identity needs.
- **TEMPORAL.** There is **no cross-settle credit theorem at all.** A grep of `Foundation/` finds no trajectory EP, RHEL,
  GDU theorem or delay line. This is the wall that killed the EP recurrent vehicle (EP 0.637 against BPTT 0.720,
  with two-thirds of the gap in the carry; `F/docs/EP_VEHICLE_VERDICT_2026-07-04.md:23,61-65`) and every language vehicle after it.
- **WIRE.** There is no actuation theorem on the Kuramoto flow, no trajectory-level no-leak result (`EPAlternation` is
  pointwise and UNBUILT), and no learning law for an out-of-energy directional parameter.
- **N2.** No certified vehicle exists: no full-energy strict minima, enclosures or barriers. Every N2 vehicle was VOID, FATAL
  or retired.
- **LANGUAGE.** There is no sequence or grammar learning theorem. No linked declaration exists:
  `F/program/claims/LM-LANGUAGE-CONTINUAL.json` lists `lean_decls: []`.

**Empirically, nothing in this group has beaten its strongest matched null.** Three narrow items did beat a
null: gradient parity for MOUTH-1 and TEMPORAL-1, and one *written* (not learned) sequence-order store (LMEV-0050). Every
language-facing hybrid lost to lookup, KV or context-only baselines.

**Verdict on the belief, for this group.** It is true in one sense: the Lean has the *gradient formulas and the
constraints* these mechanisms must satisfy, and some of those constraints are genuinely useful no-go theorems. It is
false in another: the Lean does not show that the mechanisms *work*. The single largest hole is a cross-settle
temporal-credit theorem, and most of the other gaps depend on it:

- LANGUAGE needs sequence learning;
- N2 needs to learn a transition kernel;
- WIRE-3 needs directional learning.

**Status counts across the 44 rows.**

- Formal: ABSENT 13, CONDITIONAL 12, PROVED-TOY 9, IDENTITY-ONLY 8, PROVED-GENERAL 2.
- Empirical: NOT-RUN 25, RUNS-BUT-LOSES 16, DEMONSTRATED-VS-NULL 3.

The only two PROVED-GENERAL rows are legality statements (WIRE-1 and IF-WIRE-BODY), not mechanisms that perform.

---

## 2. What is missing, in priority order

1. **Cross-settle temporal-credit theorem** (criticality 5). Two ways to get it:
   - The GDU theorem, built on `R0/GduPrecondition.lean:95`: finite-horizon EP updates equal BPTT gradients step by step
     for the symmetric settle map. The file calls this "candidate B, specced not authored" (`:22-23`). It is
     finite-dimensional and discrete-time, so it is within reach.
   - A Lagrangian or RHEL forward-only trajectory-gradient theorem for the damped Kuramoto flow.

   This one theorem unblocks TEMPORAL-1→3, LANGUAGE-1 and the N2 predictor.
2. **An informative learned-mouth run** (MOUTH-3 / `LM-SEMANTIC-EAR-MOUTH`; criticality 5). This is blocked on
   process, not on Lean: the v1.4 calibration FATAL, then the v1.5 and v1.6 FATALs.
3. **A mouth performance theorem** (criticality 5). Instantiate `finiteTempEP` on the actual `kuramotoEnergy` plus mouth
   bond, and add a descent statement for the sampled finite-nudge estimator. This needs a mixing, ergodicity or
   concentration result for the fixed-K chain; none exists repo-wide (`SP/inventory/L2_foundation_lib.md:341-345`).
4. **Lift SH-04 to the TEMPORAL-2 specification** (criticality 5). That means delays of 16 and 64 (the Lean lifetimes are
   `Fin 9` and `Fin 19`), a BPTT null, and a physical eligibility carrier in place of a typed Bool token.
5. **A WIRE actuation theorem on the gain-controlled Kuramoto field** (criticality 4). It should say that a fixed gain
   window moves basin A into basin B, while the g = 0, symmetric and reversed wires do not. Two prerequisites:
   - build and register `EPAlternation`;
   - prove a trajectory-level no-leak result.
6. **A certified N2 vehicle** (criticality 3–4). Supply the Hessian enclosures and barrier radii as Lean-checkable
   certificates on actual full-energy roots. This discharges the premises of `R0/CycleBarrier.lean:77` and
   `R0/StrongPLMBasin.lean:151`.
7. **A sequence form of F1** (criticality 4, and cheap). Clamp the context and leave the next symbol free, then prove the
   clamped-minus-free contrast is the gradient of the conditional log-likelihood. This is a small extension of
   `CoherenceContrastKL.lean:283`. It makes the static Boltzmann rule a next-token rule; it does not solve carry credit.
8. **Instantiate `GroundedSymbolContract` on a real carrier, especially C1 and C5, and run the model-swap
   ablation** (LMWORK-0019; criticality 4). As written, C5's conclusion is just the `surface_invariant` field
   (`R0/GroundedSymbolContract.lean:281-284`).
9. **A permitted-global-modulator contract** (GAP-VALUE-MODULATOR; criticality 4). It should say which global
   scalars may gate which local statistics. The no-go and active halves already exist (`R0/NullBroadcast.lean:107,135`).
10. **A directional learning law with a guarantee** (WIRE-3; criticality 3). For example, learn T in the two-slot carrier by
    EP, and prove that the typed-port readout then equals the observed successor map. That would connect
    `R0/ReciprocalTwoSlotSuccessorRepresentation.lean:302` to `:94`.

---

## 3. Summary table

| # | item | kind | formal | empirical | crit |
|---|---|---|---|---|---|
| 1 | MOUTH (organ) | organ | IDENTITY-ONLY | NOT-RUN | 5 |
| 2 | MOUTH-1 | rung | IDENTITY-ONLY | DEMONSTRATED-VS-NULL | 3 |
| 3 | MOUTH-2 | rung | ABSENT | RUNS-BUT-LOSES | 1 |
| 4 | MOUTH-3 | rung | IDENTITY-ONLY | NOT-RUN | 5 |
| 5 | WIRE (organ) | organ | PROVED-TOY | RUNS-BUT-LOSES | 4 |
| 6 | WIRE-1 | rung | PROVED-GENERAL | NOT-RUN | 2 |
| 7 | WIRE-2 | rung | PROVED-TOY | NOT-RUN | 4 |
| 8 | WIRE-3 | rung | ABSENT | RUNS-BUT-LOSES | 3 |
| 9 | N2 (organ) | organ | CONDITIONAL | RUNS-BUT-LOSES | 3 |
| 10 | N2-1 | rung | ABSENT | RUNS-BUT-LOSES | 1 |
| 11 | N2-2 | rung | CONDITIONAL | RUNS-BUT-LOSES | 1 |
| 12 | N2-3 | rung | CONDITIONAL | RUNS-BUT-LOSES | 4 |
| 13 | N2-4 | rung | PROVED-TOY | NOT-RUN | 3 |
| 14 | TEMPORAL (organ) | organ | PROVED-TOY | RUNS-BUT-LOSES | 5 |
| 15 | TEMPORAL-1 | rung | IDENTITY-ONLY | DEMONSTRATED-VS-NULL | 3 |
| 16 | TEMPORAL-2 | rung | PROVED-TOY | NOT-RUN | 5 |
| 17 | TEMPORAL-3 | rung | ABSENT | NOT-RUN | 4 |
| 18 | LANGUAGE (organ) | organ | CONDITIONAL | RUNS-BUT-LOSES | 3 |
| 19 | LANGUAGE-1 | rung | ABSENT | RUNS-BUT-LOSES | 4 |
| 20 | LANGUAGE-2 | rung | CONDITIONAL | RUNS-BUT-LOSES | 3 |
| 21 | LANGUAGE-3 | rung | ABSENT | NOT-RUN | 3 |
| 22 | IF-MOUTH-WORLD | interface | ABSENT | NOT-RUN | 4 |
| 23 | IF-AGENCY-MOUTH / IF-AGENCY-MOUTH-DECISION | interface | ABSENT | NOT-RUN | 2 |
| 24 | IF-BODY-MOUTH + IF-LEARNING-MOUTH | interface | IDENTITY-ONLY | NOT-RUN | 5 |
| 25 | IF-MOUTH-N2 / IF-MOUTH-THOUGHT / IF-MOUTH-AGENCY | interface | CONDITIONAL | NOT-RUN | 2 |
| 26 | IF-MOUTH-LANGUAGE | interface | CONDITIONAL | NOT-RUN | 3 |
| 27 | IF-MOUTH-ANALOG | interface | PROVED-TOY | RUNS-BUT-LOSES | 1 |
| 28 | IF-WIRE-BODY | interface | PROVED-GENERAL | NOT-RUN | 3 |
| 29 | IF-N2-WIRE | interface | IDENTITY-ONLY | NOT-RUN | 4 |
| 30 | IF-BODY-WIRE / IF-SEPARATION-WIRE / IF-LEARNING-WIRE | interface | CONDITIONAL | RUNS-BUT-LOSES | 3 |
| 31 | IF-N2-THOUGHT / IF-N2-LANGUAGE / IF-WIRE-N2 | interface | ABSENT | NOT-RUN | 2 |
| 32 | IF-BODY-N2 / IF-BINDING-N2 / IF-EAR-N2 / IF-SEPARATION-N2 / IF-LEARNING-N2 | interface | IDENTITY-ONLY | RUNS-BUT-LOSES | 3 |
| 33 | IF-TEMPORAL-LEARNING | interface | PROVED-TOY | NOT-RUN | 5 |
| 34 | IF-LEARNING-TEMPORAL / IF-LEARNING-TEMPORAL-PARAM / IF-RETENTION-TEMPORAL / IF-AGENCY-TEMPORAL | interface | PROVED-TOY | NOT-RUN | 4 |
| 35 | IF-TEMPORAL-ARCHIVE / IF-TEMPORAL-THOUGHT / IF-TEMPORAL-LANGUAGE | interface | ABSENT | NOT-RUN | 2 |
| 36 | IF-EAR-LANGUAGE / IF-BINDING-LANGUAGE / IF-SEPARATION-LANGUAGE / IF-HOMEOSTAT-LANGUAGE | interface | ABSENT | NOT-RUN | 2 |
| 37 | IF-LANGUAGE-PI | interface | ABSENT | NOT-RUN | 1 |
| 38 | ABLATION-LANGUAGE-REMOVABLE (language-as-removable-interface invariant) | invariant | CONDITIONAL | NOT-RUN | 4 |
| 39 | Token/symbol grounding | cross-cutting | CONDITIONAL | NOT-RUN | 4 |
| 40 | LM-SEMANTIC-EAR-MOUTH v1.4 packet (semantic ear/mouth) | packet | IDENTITY-ONLY | NOT-RUN | 5 |
| 41 | Cross-settle temporal credit mechanisms (trajectory EP, RHEL, GDU, delay lines) | cross-cutting | ABSENT | RUNS-BUT-LOSES | 5 |
| 42 | Sequence memory (order storage and non-enumerative reading) | cross-cutting | CONDITIONAL | DEMONSTRATED-VS-NULL | 4 |
| 43 | GAP-WORKING-CONTEXT | coverage_gap | CONDITIONAL | RUNS-BUT-LOSES | 4 |
| 44 | GAP-VALUE-MODULATOR | coverage_gap | PROVED-TOY | NOT-RUN | 4 |

---

## 4. Rows in detail

### 1. MOUTH (organ) (organ)

**Formal:** IDENTITY-ONLY. **Empirical:** NOT-RUN. **Criticality:** 5/5.

- **Mechanism needed:** LM:1202-1420. 'Learned physical mouth and actuator'. Reads the settled body phase vector (port body_state, U(1) quotient, C0/C2), emits the sole world action (C5), a confidence/feasibility port with a calibration receipt, a language render and a device readout. One trainable parameter, mouth_periodic_readout (LM:1382): in_energy, owner-scoped centered-contrast delta at C1. Claim LM-MOUTH-LEARNED (F/program/claims/LM-MOUTH-LEARNED.json): 'A local EP-trained output oscillator/readout converts settled internal state into held-out task symbols and contributes beyond mouth-off, unigram and shuffled controls.'
- **Lean coverage:** R0/Mouth.lean:74 mouthCouplingEP. This is finiteTempEP at a joint (substrate + output) finite state type; the proof term is finiteTempEP itself. R0/Mouth.lean:86 mouth_bond_hasDerivAt: d/dJ[(J-J0)w] = w. R0/Mouth.lean:97 mouthCouplingEP_affine: the EP identity for an affine readout bond. R0/Mouth.lean:131 wta_clean_winner_iff, :138 wta_energy_gap and :148 wta_nowinner_det are 2-output winner-take-all Hessian algebra proved by ring. The file header (:29-30, :45-48) says winner-selection dynamics is OPEN. Underlying identity: R0/FiniteTempEP.lean:206 finiteTempEP (lambda->0 derivative identity over a finite ensemble). Toy decoders: R0/BoundedSuccessorActuation.lean:43 label_is_cosine_sign and :265 learned_physical_error_improves (Fin-2 cells, binary phases); R0/NoisyOscillatorCueReadout.lean:66 sense_cue (a fixed two-class sine sensor, not learned). Readout margins: R0/TopOneMarginStability.lean:47 (the winner is stable when a margin of 2*delta is supplied). UNBUILT: R0/CueWithdrawalRecall.lean:142 (decoder-margin recall under a supplied CueEntryReceipt and a supplied StrongPLMBasin). Outside the library: F/experiments/lm_core/substrate_hybrid/rr03_b15_oscillator_readout_v1/PhaseReadoutBridge.lean:111,116,127. One dual-rail oscillator: equilibrium at arctan(z/128), decoder 128*tan, negative linearization. No convergence theorem. Scratch candidate: SP/negentropy_loop/lean/CoherenceContrastKL.lean:283 crossEntropy_hasDerivAt (clamped-minus-free contrast is the exact gradient of KL(data||visible marginal) on a finite grid).
- **Empirical evidence:** No valid learned-mouth test has ever fired. LMEV-0035 (ST:820): the EP ear-mouth rig was VOID. Its BPTT ceiling of 0.2333 was below chance (0.25), and mouth-off (0.2917) beat the trained mouth (0.2417) on an uninformative vehicle. LMEV-0036 (ST:821): the semantic ear-mouth packet drew two built-rig FATALs and produced no result. LMEV-0033 (ST:818): physically forced readouts (template, matched filter, eigen) sit at the shuffle-null level, while an externally learned linear map reaches 0.952-1.000. LMEV-0017 (ST:802): a structured winding/PLM/Fiedler readout does not beat raw theta. Credit: the mouth gradcheck is exact, cos 1.0 / 7e-12 (F/docs/HANDOFF_JUDGMENT_2026-07-06.md:746-748). Stage 1 (SP/negentropy_loop/results/analysis/STAGE1_RESULTS.md:81-94): a fixed reservoir with a trained readout (E) was the best oscillator arm (T3 0.427 bits). A trained external readout works. A locally learned mouth was never tested.
- **Missing:** (1) A theorem that the EP-trained readout lowers held-out readout loss on the settled body. This needs finiteTempEP instantiated on the actual kuramotoEnergy + mouth bond (torus, or grid with transfer), and a descent statement for the sampled finite-nudge estimator. No mixing or ergodic theorem exists repo-wide (SP/inventory/L2_foundation_lib.md:341-345). (2) A WTA dynamical winner-selection theorem, i.e. that the settle lands in the (0,pi) basin. This is declared OPEN at Mouth.lean:29-30,45-48. (3) A calibration theorem for the confidence port. (4) Empirically: fire an oracle/BPTT-informative MOUTH-3 vehicle against mouth-off, untrained, phase-shuffle, unigram and BPTT.

### 2. MOUTH-1 (rung)

**Formal:** IDENTITY-ONLY. **Empirical:** DEMONSTRATED-VS-NULL. **Criticality:** 3/5.

- **Mechanism needed:** LM:1228. 'Mouth parameters are legal EP energy parameters and pass finite differences.' Nulls: sign mutation, mouth-off. Gate: 'Lean trainability theorem and gradcheck pass.'
- **Lean coverage:** R0/Mouth.lean:97 mouthCouplingEP_affine, :74 mouthCouplingEP and :86 mouth_bond_hasDerivAt. These are the three declarations linked to LM-MOUTH-LEARNED in F/experiments/lm_core/reconciliation/formal_map/formal_declaration_map.json. They hold for any finite joint state type. They are exactly the finite-ensemble EP identity, which is all this rung's Lean clause asks for.
- **Empirical evidence:** Parity only. The mouth gradcheck is exact, cos 1.0 / 7e-12 (F/docs/HANDOFF_JUDGMENT_2026-07-06.md:746-748), and a sign mutation would give cos -1. This is not rung-credited: the rung is 'open' with no artifacts (LM:1228-1240; ST:664).
- **Missing:** Custody only. Bind the existing gradcheck artifact and a sign-mutation/mouth-off run to the rung. Parity says nothing about readout utility; that is MOUTH-3.

### 3. MOUTH-2 (rung)

**Formal:** ABSENT. **Empirical:** RUNS-BUT-LOSES. **Criticality:** 1/5.

- **Mechanism needed:** LM:1241. 'The old rolling-grammar vehicle can adjudicate learned readout.' Null: BPTT oracle. Gate text: 'VOID: oracle ceiling failed informativeness.'
- **Lean coverage:** Nothing specific to this rung; it asks whether a vehicle is feasible. Only the Mouth.lean identities (:74, :97) bear on it.
- **Empirical evidence:** The vehicle failed its own informativeness gate: BPTT reached 0.233, below chance at 0.25 (LMEV-0035, ST:820). This was the same wall as ROLLING-EP VEHICLE-INFEASIBLE, commit 043ad39 (F/docs/HANDOFF_JUDGMENT_2026-07-06.md:750-752).
- **Missing:** Nothing to prove; retire the rung. The lesson to carry forward is to prove or check a vehicle-informativeness precondition (oracle/BPTT ceiling margin) before any mouth verdict.

### 4. MOUTH-3 (rung)

**Formal:** IDENTITY-ONLY. **Empirical:** NOT-RUN. **Criticality:** 5/5.

- **Mechanism needed:** LM:1253. 'A learned mouth contributes on a fresh oracle-learnable vehicle.' Nulls: mouth-off, untrained, phase shuffle, unigram, BPTT. Gate: 'Held-out action utility clears all controls.' Packet: LM-SEMANTIC-EAR-MOUTH.
- **Lean coverage:** Only the gradient identities (R0/Mouth.lean:74, :97). No declaration concerns held-out utility, generalization or readout accuracy.
- **Empirical evidence:** From F/program/packets/LM-SEMANTIC-EAR-MOUTH.json history. v1.4 went ready_to_fire (2026-07-12) and began its calibration, then a zero-science preflight incident was ruled FATAL. The v1.5 preregistrations drew FATALs. The v1.6 build drew a FATAL on 2026-07-19. Current stage: built_referee_blocked. LMEV-0036 (ST:821).
- **Missing:** A run. The formal complement, a held-out-loss or generalization statement for the EP-trained readout, is absent. The block today is process and vehicle, not Lean.

### 5. WIRE (organ) (organ)

**Formal:** PROVED-TOY. **Empirical:** RUNS-BUT-LOSES. **Criticality:** 4/5.

- **Mechanism needed:** LM:1422-1600. 'Directional actuation wire'. An out-of-energy directed force: C2 only, hard-off during C1. It moves the body from a certified root toward the target root predicted by N2, across a separatrix. Inputs: root_identity, semantic_target, predictive_target. Trainable parameter wire_directional_law (LM:1568): out_of_energy, status frontier. Global invariants LM:9-10: the reciprocal body and the directional wire are distinct, and the overlay is hard-off during EP. Claim LM-ROUTING-DIRECTIONAL.
- **Lean coverage:** Legality and no-go results, PROVED-GENERAL: R0/Cancellation.lean:178 kuramotoGrad_eq_symPart (for any n and any K, the force sees only K+) and :122 kuramotoEnergy_antisym_eq_zero. R0/NonreciprocalFlow.lean:110 (the direct flow equals -1/2 grad H plus an antisymmetric residual); :174 (if K_ij != K_ji there is no global C2 scalar potential); :476 gainControlledNonreciprocalFlow. R0/NullBroadcast.lean:107,123: a scalar broadcast times a sin-trace has zero symmetric part. Toy witnesses: R0/BondTwistAlgebra.lean:108 twistedTwist_active (Fin-2 witness: an antisymmetric twist inside the cosine is active) and R0/BondQuadrature.lean:124 twist_eq_neg_force (per bond). UNBUILT: R0/EPAlternation.lean:71 ep_premises_of_inert and :114 alternation_no_leak (pointwise only). Actuation, PROVED-TOY: R0/BoundedSuccessorActuation.lean:324 drive_off_identity, :326 reversed_command, :340 symmetric_midpoint_no_margin and :357 bulk_destination_ties. This is a scalar two-step servo; its header (:1-4) says 'Not an autonomous Kuramoto flow, basin-selection theorem'.
- **Empirical evidence:** State-derived routing is negative. LMEV-0018 ROUTING-FAILS (ST:803): +0.0148 against a 0.15 bar. LMEV-0025 and LMEV-0026 (ST:810-811): substrate-derived keys fail. LMEV-0054 (ST:839): router synthesis fails, and the in-loop router scores 0/4, including S5_ROUTER_HARMFUL. The positives use supplied keys or fixed wiring. LMEV-0024 FLASH-ROUTES-BUT-TRIVIAL (ST:809) routes at 1.000 only with clean identity keys. LMEV-0045 (ST:830) is a same-commit toy: content-addressed K at 1.000 against static K at 0.360. In the LM-HELLO v4 ring-gate, a fixed symmetric twist-ladder reaches 1.000 on the group sum from ground-truth inputs (F/STATE.md:485-487). This matches the claim's own falsifier (F/program/claims/LM-ROUTING-DIRECTIONAL.json).
- **Missing:** (1) A theorem that a bounded out-of-energy force, switched on at C2, carries the body from a certified root across a certified barrier into the target basin, where the body then settles. This needs the N2/C9 certified roots and enclosures plus a hybrid-flow reachability argument. (2) A trajectory-level no-leak result. EPAlternation is pointwise and unbuilt. (3) A local learning law, with a descent or consistency guarantee, for the out-of-energy directional parameter. EP cannot train it (LMEV-0040, ST:825), and a scalar broadcast is null (NullBroadcast.lean:107). (4) Work and entropy accounting for the current (F/experiments/lm_core/formalization/LIVING_SYSTEM_ROOTING_FRONTIER_2026-08-10.md:131-132).

### 6. WIRE-1 (rung)

**Formal:** PROVED-GENERAL. **Empirical:** NOT-RUN. **Criticality:** 2/5.

- **Mechanism needed:** LM:1444. 'Only the symmetric part of in-energy K affects the reciprocal gradient.' Null: antisymmetric K mutation. Gate: 'Lean cancellation theorem compiles.'
- **Lean coverage:** R0/Cancellation.lean:178 kuramotoGrad_eq_symPart and :122 kuramotoEnergy_antisym_eq_zero, for any n and any real K. Also R0/NullBroadcast.lean:159 broadcast_kuramotoGrad_null. Registry-linked to WIRE (formal_declaration_map.json).
- **Empirical evidence:** The gate is formal only. Status: 'work_complete_no_slot_credit' (ST:754). No dedicated antisymmetric-mutation run is recorded. ROUTING-FAILS (LMEV-0018, ST:803) is consistent with the theorem.
- **Missing:** Nothing mathematical is missing. One caveat: the theorem is a property of putting K inside an even-pair energy. The non-gradient flow does see K- (R0/NonreciprocalFlow.lean:110; SP/review/C_learning.md:78-80). What remains is rung bookkeeping.

### 7. WIRE-2 (rung)

**Formal:** PROVED-TOY. **Empirical:** NOT-RUN. **Criticality:** 4/5.

- **Mechanism needed:** LM:1456. 'The corrected fixed wire crosses a planted separatrix without changing drive-off identity.' Nulls: old-sign wire, symmetric wire, g=0. Gate: 'Continuous-root arrival and both-way mutation gates pass.'
- **Lean coverage:** R0/BoundedSuccessorActuation.lean has a toy analogue of each null. :324 drive_off_identity is the g=0 null (drive false = identity, by rfl). :326 reversed_command covers the old-sign case: a reversed command reads out the opposite label. :340 symmetric_midpoint_no_margin is the symmetric-wire null (zero margin). :330 causal_movement and :98 actuation_margin complete it. All of this is a scalar servo with |error| <= 1/32, not a Kuramoto separatrix. For the barrier half, R0/CycleBarrier.lean:77 positiveLowerEscapeBarrier_of_ballQuadraticLower: every continuous escape path meets a gap of at least m r^2/2, given a supplied quadratic enclosure.
- **Empirical evidence:** Not run as specified. LMEV-0045 (ST:830) is a same-commit toy with a mixed disposition. LMEV-0054 (ST:839) is negative. LMEV-0056 (ST:841) marks the off-main WIRE cohort as imported custody only, reviewed_fatal.
- **Missing:** A theorem on the gain-controlled Kuramoto field (NonreciprocalFlow.lean:476). Given two certified strict minima separated by a certified barrier, a fixed wire whose gain lies in a stated window should move basin A into basin B in finite time, while the g=0, symmetric and reversed wires should not. In short, lift the servo toy to the actual flow. This needs certified C9 roots and enclosures, which do not exist.

### 8. WIRE-3 (rung)

**Formal:** ABSENT. **Empirical:** RUNS-BUT-LOSES. **Criticality:** 3/5.

- **Mechanism needed:** LM:1470. 'A local successor law learns useful directionality.' Nulls: untrained wire, matrix predictor, random transition. Gate: 'Held-out multihop steering survives matched nulls.'
- **Lean coverage:** No positive learning theorem exists. No-go results: R0/NullBroadcast.lean:123 traceLaw_globalScalar_null and R0/RewardCreditAlignment.lean:131 null_broadcast_preserved. Identities: R0/BondQuadrature.lean:124 twist_eq_neg_force (the local signal an in-energy twist law would read); R0/ReciprocalTwoSlotSuccessorRepresentation.lean:94, where a SUPPLIED directed map T rides a reciprocal two-slot carrier ('proves realization, not learning of T'); and :302 reciprocalTwoSlot_finiteTempEP, the EP identity for one scalar parameter of that carrier.
- **Empirical evidence:** LMEV-0054 (ST:839): router synthesis is falsified at its bar, and the in-loop router is harmful (0/4).
- **Missing:** A learning law for directionality, with a guarantee. Either (a) learn T in the two-slot carrier by EP and prove that the typed-port readout then equals the observed successor map, connecting :302 to :94; or (b) a trace/twist law with a descent theorem. The trace law's alignment was only measured, at cos_S = +0.344 (R0/NullBroadcast.lean:25-27). Then held-out multihop steering against the matrix predictor.

### 9. N2 (organ) (organ)

**Formal:** CONDITIONAL. **Empirical:** RUNS-BUT-LOSES. **Criticality:** 3/5.

- **Mechanism needed:** LM:1609-1855. A candidate predictive-control implementation. A reciprocal N2 learns, locally, the distribution of next target roots from the body root, binding and semantic state (n2_reciprocal_predictor, LM:1815: in_energy, C1), and drives the fixed WIRE. Assumptions: converged strict N1 minima, a predictable driven kernel, usable certified barriers, an expressive fixed wire. Claim LM-N2-STEERING.
- **Lean coverage:** A CONDITIONAL constraint skeleton; the 18 registry-linked declarations include: R0/CycleWinding.lean:43 windingResidual_closure; :80 anchoredUniformCycleHessian_posDef; :144 c9StrictBranches_card = 4 (rfl); :221 c9ConstraintBranchHessian_posDef; :396 c9ZeroMediumHessian_not_injective (a negative); :427 isolationBoundary_of_globalQuadraticLower. R0/CycleBarrier.lean:77: a barrier given a supplied enclosure. The CycleWinding.lean header (:17-23) says: 'constructs no concrete Fin 9 phase vector and proves no critical point'. Predictor side: R0/ReciprocalTwoSlotSuccessorRepresentation.lean:94 (supplied T) and :171 (swapping a single port destroys the oriented readout); R0/AddressedTransitionBank.lean:22 (a supplied successor table). PROVED-TOY learning: R0/ObservedSuccessorAssociationLearning.lean:226, with probability >= 15/16 of an improvement >= 1/2048, on Fin-2 cells with binary phases. UNBUILT: R0/StrongPLMBasin.lean:151 omegaLimit_eq_singleton (given uniform strong monotonicity) and R0/CueWithdrawalRecall.lean:77.
- **Empirical evidence:** N2-1 v2.4 is VOID (F/program/packets/LM-N2-V24.json). The N2-2 short cycle was FATAL (LM-N2-V3-CYCLE, retired). The C9 continuation found fewer than 4 basins and was retired on 2026-07-21 (LM-N2-C9-CONTINUATION.json). LMEV-0037 and LMEV-0038 (ST:822-823): a single ring yields 2-4 noisy basins, and adaptive Hebbian K yields 0. LMEV-0039 (ST:824): steering reaches all 8 basins only when the write covers about 88% of the free degrees of freedom; a cue-only write scores 0.125. LM-HELLO v4, 'N2 reads N1': all six arms N2GATE-FAIL-INFEASIBLE (F/STATE.md:454). In the ring-gate, BPTT reached 0.907, but the certified EP learner scored 0.200 against 0.215 for frozen, i.e. chance (F/STATE.md:479-499).
- **Missing:** (1) A certified full-energy vehicle: at least 4 strict minima of the actual N1 energy, with validated Hessian enclosures and barrier radii. These are the premises of CycleBarrier.lean:77 and StrongPLMBasin.lean:151, delivered as interval or continuation certificates that Lean can check. (2) A theorem that EP on the reciprocal predictor learns the transition kernel, e.g. consistency for an exponential-family kernel. (3) The composition prediction -> wire -> arrival (see WIRE-2). (4) Empirically: beat the matched one-step matrix predictor.

### 10. N2-1 (rung)

**Formal:** ABSENT. **Empirical:** RUNS-BUT-LOSES. **Criticality:** 1/5.

- **Mechanism needed:** LM:1638. 'The chain vehicle has at least four certified labels.' Null: 16x census oversampling. Gate: 'VOID: maximum median B was 3.'
- **Lean coverage:** No theorem addresses the chain vehicle.
- **Empirical evidence:** VOID: the maximum median B was 3. The packet LM-N2-V24 is in stage 'void' (VEHICLE-INFEASIBLE-MULTISTABILITY).
- **Missing:** Nothing; the rung is retired. The packet says never to rerun or reopen it.

### 11. N2-2 (rung)

**Formal:** CONDITIONAL. **Empirical:** RUNS-BUT-LOSES. **Criticality:** 1/5.

- **Mechanism needed:** LM:1650. 'The proposed short cycle supplies strict minima.' Nulls: gradient extension, free-Hessian, continuous twist sharing. Gate: 'FATAL: finite-depth labels included transients and saddles.'
- **Lean coverage:** The analytic successor is R0/CycleWinding.lean:43, :80 and :221, for the constraint subsystem only.
- **Empirical evidence:** Round-5 FATAL; LM-N2-V3-CYCLE is retired, and its B=5-7 labels 'are not basin evidence'.
- **Missing:** A strict-minimum certificate for the full energy: a positive-definite Hessian at an actual critical point, which CycleWinding explicitly does not construct.

### 12. N2-3 (rung)

**Formal:** CONDITIONAL. **Empirical:** RUNS-BUT-LOSES. **Criticality:** 4/5.

- **Mechanism needed:** LM:1664. 'An analytically grounded strict-minimum vehicle supports one-step prediction and steering.' Nulls: untrained predictor, matrix predictor, cycle-cut ablation. Gate: 'Validated roots, barriers, oracle reachability and held-out prediction all pass.'
- **Lean coverage:** R0/CycleWinding.lean:80 and :221, and R0/CycleBarrier.lean:77. All are conditional on supplied roots and enclosures. Prediction toys: R0/ObservedSuccessorAssociationLearning.lean:226 and R0/ReciprocalTwoSlotSuccessorRepresentation.lean:94.
- **Empirical evidence:** The C9 development continuation found fewer than 4 basins and was retired (LM-N2-C9-CONTINUATION). LMEV-0037 (ST:822) is mixed. LM-N2-C9-THEORY is held at 'scout'.
- **Missing:** The certified roots and barriers of the N2 organ row, plus a non-singular homotopy/completeness rule covering the 64 disclosed zero-medium products (F/program/claims/LM-N2-STEERING.json, next_obligation). Then a learned predictor that beats the matrix predictor on held-out transitions.

### 13. N2-4 (rung)

**Formal:** PROVED-TOY. **Empirical:** NOT-RUN. **Criticality:** 3/5.

- **Mechanism needed:** LM:1678. 'Predictive control composes over goals, counterfactual actions and multiple hops.' Nulls: one-step lookup, open-loop replay. Gate: 'Discounted multihop and intervention gates pass.'
- **Lean coverage:** PROVED-TOY: R0/FiniteSuccessorTrajectories.lean:258 learned_actual_path_bound. It bounds goal-blind, frozen-K following at (1025/2048)^n, against (1/2)^n untrained (:265), on Fin-2 cells. CONDITIONAL plan return: R0/GroundedSymbolContract.lean:118. Nothing about goals or counterfactuals.
- **Empirical evidence:** Not run for N2. In an adjacent hybrid, SH-06 had zero fully correct final eight-hop trajectories (F/experiments/lm_core/reconciliation/v2_receipts/lmw2-1b9640b533bbea6f86a7cb16a5259325/SH06_FINITE_RESULT_DECISION_2026-09-13.md:3).
- **Missing:** A goal-conditioned or counterfactual control theorem (value or planning). Also multihop error composition better than the (1025/2048)^n product, which is 0.39% at n = 8.

### 14. TEMPORAL (organ) (organ)

**Formal:** PROVED-TOY. **Empirical:** RUNS-BUT-LOSES. **Criticality:** 5/5.

- **Mechanism needed:** LM:1856-2060. 'Temporal credit'. Local, forward-time credit across successive settles to the event that caused a later outcome, 'without a reverse graph traversal' (claim LM-TEMPORAL-CREDIT). Inputs: eligibility/successor trace, retained trace, outcome, agency gate. Outputs: credit_signal to LEARNING at C1, consolidation to ARCHIVE at C3, temporal_state. temporal_trace_parameters (LM:2032) are out_of_energy. State: 'open-negative-prior'.
- **Lean coverage:** Within one settle: R0/FiniteTempEP.lean:206. This is the only declaration linked to TEMPORAL in formal_declaration_map.json, and it is not a temporal theorem. Toy delayed credit (2 cells, binary phases, integer K, explicit eligibility token): R0/DelayedSuccessorEligibility.lean:126 (delay < lifetime <= 8; improvement >= 1/2048 with probability >= 31/32), :152 delayed_beats_one_step and :198 shuffled_delayed_zero_mean_write; R0/RewardCreditControls.lean:186 (delay <= 8; probability >= 7/8), :300 treatment_beats_strongest_null (wrong-event and shuffled nulls) and :312 direct_supervision_beats_reward; R0/RewardCreditAlignment.lean:61 ideal_bptt_diagnostic. No-go: R0/NullBroadcast.lean:123 and R0/DelayedSuccessorEligibility.lean:226. Precondition only: R0/GduPrecondition.lean:95, a symmetric one-step settle Jacobian. Its header (:20-22) says it 'does NOT prove the GDU theorem itself'. Horizons: R0/PowerLawMemoryHorizon.lean:86; R0/SpatialTemporalMemoryBridge.lean:186 is conditional on three receipts that are never instantiated. A grep of Foundation/ for RHEL, Lagrangian EP, trajectory EP or delay line finds nothing.
- **Empirical evidence:** EP vehicle verdict (F/docs/EP_VEHICLE_VERDICT_2026-07-04.md:21-33,59-72): on a 12-token grammar, EP scored 0.637 against 0.720 for BPTT. Two-thirds of the deficit is the recurrent carry: the gap shrinks from 0.083 to 0.028 when the carry is reset. Rolling-EP was VEHICLE-INFEASIBLE (F/docs/HANDOFF_JUDGMENT_2026-07-06.md:752). No TEMPORAL rung has an artifact (ST:631, 674-676), and TEMPORAL-2 is blocked (ST:749).
- **Missing:** (1) A cross-settle credit theorem for the actual flow. Candidates are a trajectory/Lagrangian EP or RHEL statement, or the GDU theorem (finite-horizon EP equals BPTT step by step) built on GduPrecondition.lean:95. The literature is in SP/inventory/H_history.md:235,288. (2) A bias bound on the eligibility trace relative to RTRL. Alignment was only measured, at cos_S = +0.344 (NullBroadcast.lean:25-27). (3) A permitted-global-modulator contract (GAP-VALUE-MODULATOR). (4) Scaling of SH-04 beyond Fin-2 cells and lifetimes of at most 8-18 ticks. (5) Empirically: a commit-slot vehicle against passive carry, wrong-event eligibility and BPTT at delays 1/4/16/64.

### 15. TEMPORAL-1 (rung)

**Formal:** IDENTITY-ONLY. **Empirical:** DEMONSTRATED-VS-NULL. **Criticality:** 3/5.

- **Mechanism needed:** LM:1882. 'Within one settle, centered EP matches the local gradient.' Null: sign mutation. Gate: 'Gradient parity passes.'
- **Lean coverage:** R0/FiniteTempEP.lean:206 finiteTempEP, the exact finite-ensemble identity. R0/EngineRuntimeBridge.lean:164 centeredFiniteEP_decomposition: the residuals are defined as differences, so this is ring. R0/EngineRuntimeBridge.lean:183 centeredSettleError_abs_le: the triangle inequality over supplied errors.
- **Empirical evidence:** Parity only: cos(g_EP settled, g_implicit) = 1.0000000 to ten digits on all three seeds (F/docs/EP_VEHICLE_VERDICT_2026-07-04.md:52-55). The Rust port confirmed parity at cos 0.99987 (SP/inventory/H_history.md:158). The rung itself remains open.
- **Missing:** Bind the parity artifact to the rung. A finite-nudge O(lambda^2) bias bound and a finite-settle error bound are both absent. The existing 'bounds' only add up supplied residuals.

### 16. TEMPORAL-2 (rung)

**Formal:** PROVED-TOY. **Empirical:** NOT-RUN. **Criticality:** 5/5.

- **Mechanism needed:** LM:1894. 'A commit-slot event receives credit from a delayed consequence.' Nulls: passive carry, wrong-event eligibility, BPTT. Gate: 'Delay 1/4/16/64 causal interventions pass.'
- **Lean coverage:** R0/DelayedSuccessorEligibility.lean:126 and :152 cover delays below 9. The passive null is passiveArm (:137), one_step_control_expires is at :147, and the wrong-event null is wrong_event_address_witness (:167). R0/RewardCreditControls.lean:300 adds wrong-event and shuffled-consequence nulls at delay <= 8. All on Fin-2 cells. The eligibility token is a typed Bool port: 'not proof of causal ownership' (DelayedSuccessorEligibility.lean:16).
- **Empirical evidence:** Blocked on the organism build and consequence contracts, LMWORK-0016/0030/0031/0035/0036/0037 (ST:749). No run.
- **Missing:** Delays of 16 and 64 (the Lean lifetimes are Fin 9 / Fin 19). A BPTT comparison. A physical carrier for the eligibility trace, in place of a discrete servo token. The general cross-settle theorem from the TEMPORAL organ row.

### 17. TEMPORAL-3 (rung)

**Formal:** ABSENT. **Empirical:** NOT-RUN. **Criticality:** 4/5.

- **Mechanism needed:** LM:1908. 'Credit composes over multiple hops without reverse traversal.' Nulls: one-step eligibility, open-loop replay. Gate: 'Held-out multihop tasks pass.'
- **Lean coverage:** None. Reward credit covers one conjunctive two-event return (R0/RewardGatedSuccessorCredit.lean:1-5), and the trajectory results only follow a frozen K (R0/FiniteSuccessorTrajectories.lean:258).
- **Empirical evidence:** No run, no artifact (ST:676).
- **Missing:** A multihop credit theorem under a no-reverse-traversal constraint, e.g. a successor-representation/TD-style or trajectory-EP result.

### 18. LANGUAGE (organ) (organ)

**Formal:** CONDITIONAL. **Empirical:** RUNS-BUT-LOSES. **Criticality:** 3/5.

- **Mechanism needed:** LM:3069-3230. A composite continual language interface. It consumes ear semantics, binding, semantic margins, the N2 target, the mouth render, the temporal state and the homeostatic schedule, and outputs a validated continual-language workload. It has no trainable parameters of its own. State: 'blocked-on-organs'. Claim LM-LANGUAGE-CONTINUAL: 'learns and generates held-out language continually without backpropagation while retaining prior competence.' Also blocked by GAP-STABILITY-PLASTICITY (LM:6490) and GAP-WORKING-CONTEXT (LM:6560).
- **Lean coverage:** No linked declarations: the claim file lists lean_decls = []. CONDITIONAL: R0/GroundedSymbolContract.lean has five theorems. :63 C1: exact fibers give an injective symbol quotient. :118 C2: plan return is class-invariant. :178 C3: ordered compositions are distinct. :249 C4: revision preserves the protected classes. :288 C5: surface replacement is transparent. The five structures are constructed nowhere; this file is their only user. PROVED-TOY: R0/ContinualAssociationControls.lean:1026 (A -> B -> revise A over 14 boundaries, joint success >= 87/256), :702 collision_cannot_both_learn and :783 lookup_strictly_beats_final_sampled. Scratch and creditless: SP/negentropy_loop/lean/CoherenceContrastKL.lean:283 and :506, the exact KL gradient for a STATIC visible distribution on a finite phase grid. No sequence, no time.
- **Empirical evidence:** SH-06 (SmolLM2 hybrid): treatment 48.71%, below context-only (50%) and lookup (100%), with zero transformer advantage (F/experiments/lm_core/reconciliation/v2_receipts/lmw2-1b9640b533bbea6f86a7cb16a5259325/SH06_FINITE_RESULT_DECISION_2026-09-13.md:3). RR03 bank against exact KV: 14/36 vs 36/36 (B5) and 1400/1824 vs 1824/1824 (B13/B14) (SP/review/C_learning.md:170-190). LM-HELLO: v1 FAIL-NO-COMPETENCE, v2 VOID-INFEASIBLE, v3 EXISTENCE-STILL-CLOSED, v4 ring-gate learner at chance (F/STATE.md:307,316,370,454,479-499). The EXP-103 '-46% PPL' result was confounded (SP/inventory/H_history.md:138). Stage-1 T3 composition: 0.000 bits (SP/negentropy_loop/results/analysis/STAGE1_RESULTS.md:52).
- **Missing:** Everything specific to language. (1) A local sequence learner, i.e. next-symbol prediction over time; this depends on TEMPORAL. (2) An instantiation of GroundedSymbolContract on a real carrier. (3) A theorem that the held-out language loss of the native learner decreases. (4) The stability-plasticity lean targets of GAP-STABILITY-PLASTICITY: a 'basin-preservation condition' and a 'bounded update invariant'.

### 19. LANGUAGE-1 (rung)

**Formal:** ABSENT. **Empirical:** RUNS-BUT-LOSES. **Criticality:** 4/5.

- **Mechanism needed:** LM:3102. 'Binary grammar is learned on an oracle-informative vehicle.' Nulls: unigram, BPTT, generic recurrent baseline. Gate: 'Held-out sequence utility and organ ablations pass.'
- **Lean coverage:** There is no sequence or grammar theorem. The nearest object is the scratch F1 (SP/negentropy_loop/lean/CoherenceContrastKL.lean:283), which covers only a static joint over a finite visible window.
- **Empirical evidence:** On the 12-token grammar EP scored 0.637 against 0.720 for BPTT, with an exact equilibrium gradient (F/docs/EP_VEHICLE_VERDICT_2026-07-04.md:21-33,52-55). Rolling-EP and the ear-mouth grammar vehicles were infeasible (F/docs/HANDOFF_JUDGMENT_2026-07-06.md:750-752).
- **Missing:** A conditional/sequence form of F1: clamp the context, leave the next symbol free, and prove that the contrast is the gradient of the conditional log-likelihood. This is a small extension of CoherenceContrastKL.lean:283. Beyond that, the cross-window carry credit from TEMPORAL.

### 20. LANGUAGE-2 (rung)

**Formal:** CONDITIONAL. **Empirical:** RUNS-BUT-LOSES. **Criticality:** 3/5.

- **Mechanism needed:** LM:3116. 'Novel variable binding and multihop recursion are learned continually.' Nulls: memorized tuples, context-only transformer. Gate: 'Held-out role and recursion splits pass.'
- **Lean coverage:** CONDITIONAL: R0/GroundedSymbolContract.lean:178 (C3, ordered composition) and :249 (C4, revision). PROVED-TOY: R0/ContinualAssociationControls.lean:1026 (SH-05, Fin-2).
- **Empirical evidence:** LM-HELLO v2 on binding order was VOID-INFEASIBLE, and the v4 ring-gate EP learner sat at chance while BPTT reached 0.907 (F/STATE.md:479-499). Stage-1 T3 (unseen combinations) scored 0.000 bits. SH-06 fell below context-only.
- **Missing:** An instantiation of C3's premises on the actual carrier. A local learner that reaches the solution BPTT finds (the ring-gate gap).

### 21. LANGUAGE-3 (rung)

**Formal:** ABSENT. **Empirical:** NOT-RUN. **Criticality:** 3/5.

- **Mechanism needed:** LM:3129. 'Narrow stories and a five-stage real-language stream are learned without catastrophic forgetting.' Nulls: replay-only, matched SSM, small transformer. Gate: 'Utility, retention and resource gates pass together.'
- **Lean coverage:** None. The retention results are linear addressed banks and Fin-2 toys.
- **Empirical evidence:** The native architecture has never been run. Frozen-LM hybrid surrogates lost: SH-06 as above, and RR-02 'every advantage contrast is zero' (SP/inventory/H_history.md, Era E table).
- **Missing:** Everything: streaming language learning, retention under a non-IID stream, and resource accounting.

### 22. IF-MOUTH-WORLD (interface)

**Formal:** ABSENT. **Empirical:** NOT-RUN. **Criticality:** 4/5.

- **Mechanism needed:** LM:3492. 'Only this rendered action port can mutate the world; parallel writers are rejected.' Delivered at C5 in the next epoch.
- **Lean coverage:** None. There is no world or actuation semantics in Lean. GroundedReturn.execute (R0/GroundedSymbolContract.lean:89-101) is an abstract field.
- **Empirical evidence:** The WORLD organ has 0 declarations and no evidence (ST:621). 17 of the 18 lm_core adapters are no-ops (F/experiments/lm_core/README.md:22,27).
- **Missing:** A sole-writer scheduler invariant (EPAlternation-style) and any grounded world-loop run.

### 23. IF-AGENCY-MOUTH / IF-AGENCY-MOUTH-DECISION (interface)

**Formal:** ABSENT. **Empirical:** NOT-RUN. **Criticality:** 2/5.

- **Mechanism needed:** LM:4205 and LM:5848. 'AGENCY arbitrates one action; MOUTH validates and renders it on the sole world route'; MOUTH renders only the admitted content.
- **Lean coverage:** None. In the non-autonomous profiles these ports are replaced by frozen ALLOW constants and externally scripted decisions (LM, PROFILE-MINIMAL-ADAPTIVE bindings BIND-MINIMAL-MOUTH-ALLOW and BIND-MINIMAL-MOUTH-DECISION).
- **Empirical evidence:** The AGENCY organ has 0 declarations and no evidence (ST:635).
- **Missing:** An AGENCY organ. These interfaces matter only on the autonomous path.

### 24. IF-BODY-MOUTH + IF-LEARNING-MOUTH (interface)

**Formal:** IDENTITY-ONLY. **Empirical:** NOT-RUN. **Criticality:** 5/5.

- **Mechanism needed:** LM:4143 and LM:4174. A settled phase vector with settle and root-identity receipts goes to MOUTH.body_state; an owner-scoped C1 delta goes to MOUTH.parameter_update.
- **Lean coverage:** R0/Mouth.lean:97: the EP identity on joint microstates, which assumes the body state is a Gibbs sample. The settle receipt draws on BODY results outside this group.
- **Empirical evidence:** No learned-mouth run is valid (LMEV-0035, LMEV-0036).
- **Missing:** A certificate that the settled state samples the Gibbs law the identity needs. Mixing and ergodicity are absent repo-wide (SP/inventory/L2_foundation_lib.md:341-345).

### 25. IF-MOUTH-N2 / IF-MOUTH-THOUGHT / IF-MOUTH-AGENCY (interface)

**Formal:** CONDITIONAL. **Empirical:** NOT-RUN. **Criticality:** 2/5.

- **Mechanism needed:** LM:4453, LM:5104 and LM:5414. 'Action feasibility, confidence, and calibration receipt' (units: probability).
- **Lean coverage:** CONDITIONAL, with margins supplied rather than derived: R0/TopOneMarginStability.lean:47 and :97 (abstain without a margin); R0/MarginStablePhysicalSelection.lean:35; R0/Mouth.lean:131 (static margin law); R0/NoisyOscillatorCueReadout.lean:49 and :71 neutral_abstains (toy).
- **Empirical evidence:** No calibration was ever measured.
- **Missing:** A calibration theorem (reported confidence equals probability of correctness). No such theorem exists.

### 26. IF-MOUTH-LANGUAGE (interface)

**Formal:** CONDITIONAL. **Empirical:** NOT-RUN. **Criticality:** 3/5.

- **Mechanism needed:** LM:5631. MOUTH.language_render to LANGUAGE.mouth_render: an 'utterance or task bundle with semantic provenance'.
- **Lean coverage:** CONDITIONAL: R0/GroundedSymbolContract.lean:288. The say/hear retraction is a structure field (:281-284).
- **Empirical evidence:** No native render exists. The hybrids use an LLM relay.
- **Missing:** A native renderer and an instantiation of the say/hear retraction.

### 27. IF-MOUTH-ANALOG (interface)

**Formal:** PROVED-TOY. **Empirical:** RUNS-BUT-LOSES. **Criticality:** 1/5.

- **Mechanism needed:** LM:5817. A 'device programming or readout record with calibration'.
- **Lean coverage:** Outside the library: F/experiments/lm_core/substrate_hybrid/rr03_b15_oscillator_readout_v1/PhaseReadoutBridge.lean:78 network_drift_identity, :116 equilibrium_decoder and :127 equilibrium_negative_linearization. One oscillator, no convergence theorem, not in the registry.
- **Empirical evidence:** B15: 912/912 against a frozen or severed reader at 0, but the reader only transports the digital score. Exact KV scores 1936/1936 against 1512/1936 on the full set (SP/review/C_learning.md:186).
- **Missing:** A settle-time/convergence theorem for the readout oscillator and a device noise model. No hardware exists.

### 28. IF-WIRE-BODY (interface)

**Formal:** PROVED-GENERAL. **Empirical:** NOT-RUN. **Criticality:** 3/5.

- **Mechanism needed:** LM:3740. 'Wire force is hard-off during C1 and changes only the directed transition.' This is also global invariants LM:9-10.
- **Lean coverage:** UNBUILT R0/EPAlternation.lean:71 ep_premises_of_inert and :114 alternation_no_leak: at gain 0 the field equals -1/2 grad H, pointwise. R0/NonreciprocalFlow.lean:476 and :110. The file is not in the Foundation.lean import closure (SP/inventory/L2_foundation_lib.md:248).
- **Empirical evidence:** No runtime scheduler conformance exists. The EngineRuntimeBridge titles say 'NOT Rust conformance' (SP/review/A_lean.md section 3.10).
- **Missing:** (1) Build and register EPAlternation. (2) A trajectory-level statement: gain 0 on [t0, t1] implies the trajectory equals the reciprocal one. Existence and uniqueness are available from the global flow construction. (3) Runtime conformance.

### 29. IF-N2-WIRE (interface)

**Formal:** IDENTITY-ONLY. **Empirical:** NOT-RUN. **Criticality:** 4/5.

- **Mechanism needed:** LM:4298. 'Target intervention changes the directed force without altering reciprocal energy.'
- **Lean coverage:** A decomposition identity: R0/NonreciprocalFlow.lean:110 (reciprocal part plus antisymmetric residual) and R0/Cancellation.lean:122 (an antisymmetric weight stores no energy). R0/BondTwistAlgebra.lean:108 shows that a twist, unlike a weight, DOES change the energy.
- **Empirical evidence:** No N2 exists to drive the wire.
- **Missing:** A map from the target distribution to a directed force, and a theorem that intervening on the target changes arrival while E stays fixed.

### 30. IF-BODY-WIRE / IF-SEPARATION-WIRE / IF-LEARNING-WIRE (interface)

**Formal:** CONDITIONAL. **Empirical:** RUNS-BUT-LOSES. **Criticality:** 3/5.

- **Mechanism needed:** LM:4236, LM:4267 and LM:4329. A certified continuous root code, a semantic margin target, and a directional-law delta.
- **Lean coverage:** CONDITIONAL roots: R0/CycleWinding.lean:80 and :221. Toy decoder: R0/BoundedSuccessorActuation.lean:43 label_is_cosine_sign and R0/FiniteSuccessorTrajectories.lean:70 safe_hop_rejects_winding (the decoder does not read a hidden winding number).
- **Empirical evidence:** Substrate-derived keys fail. LMEV-0025 DG-FAILS-INFO-ABSENT (ST:810). LMEV-0026 L0-RAW-ONLY (ST:811). LMEV-0028 (ST:813): the encoder trains but does not generalize.
- **Missing:** A certified root-identity code on the full energy, and a semantic key that exists before the settle.

### 31. IF-N2-THOUGHT / IF-N2-LANGUAGE / IF-WIRE-N2 (interface)

**Formal:** ABSENT. **Empirical:** NOT-RUN. **Criticality:** 2/5.

- **Mechanism needed:** LM:5042, LM:5600 and LM:4484. The N2 target distribution goes to THOUGHT and LANGUAGE; the wire_state goes back to N2.
- **Lean coverage:** None.
- **Empirical evidence:** None.
- **Missing:** The organs first.

### 32. IF-BODY-N2 / IF-BINDING-N2 / IF-EAR-N2 / IF-SEPARATION-N2 / IF-LEARNING-N2 (interface)

**Formal:** IDENTITY-ONLY. **Empirical:** RUNS-BUT-LOSES. **Criticality:** 3/5.

- **Mechanism needed:** LM:4360, LM:4391, LM:4422, LM:4515 and LM:4546. The root, binding, semantic state and margins, and the predictor delta, all into N2.
- **Lean coverage:** Identities linked to N2 (formal_declaration_map.json): R0/FiniteTempEP.lean:206, zeemanEarMagEP (EAR group) and R0/Mouth.lean:97.
- **Empirical evidence:** LM-HELLO v4, 'N2 reads N1': all six arms N2GATE-FAIL-INFEASIBLE (F/STATE.md:454). In the ring-gate the EP learner stayed at chance even though delivery reached 0.96-1.00 (F/STATE.md:479-499).
- **Missing:** Proof that the delivered inputs suffice, and an EP-on-N2 learner that reaches the solution BPTT reaches.

### 33. IF-TEMPORAL-LEARNING (interface)

**Formal:** PROVED-TOY. **Empirical:** NOT-RUN. **Criticality:** 5/5.

- **Mechanism needed:** LM:3585. 'Delayed credit causally changes an owner-scoped parameter delta.'
- **Lean coverage:** PROVED-TOY: R0/RewardGatedSuccessorCredit.lean:253 physical_finish_refines, :204 failure_no_write and :211 same_local_information; R0/RewardCreditControls.lean:300; R0/DelayedSuccessorEligibility.lean:152.
- **Empirical evidence:** No run.
- **Missing:** The causal-intervention statement on the actual C1 update path, not a Fin-2 bank, together with scheduler legality.

### 34. IF-LEARNING-TEMPORAL / IF-LEARNING-TEMPORAL-PARAM / IF-RETENTION-TEMPORAL / IF-AGENCY-TEMPORAL (interface)

**Formal:** PROVED-TOY. **Empirical:** NOT-RUN. **Criticality:** 4/5.

- **Mechanism needed:** LM:4577, LM:4670, LM:4608 and LM:4639. A local eligibility/successor trace with a timestamp; a task-readable retained trace with age and confidence; a commit/credit gate.
- **Lean coverage:** R0/NullBroadcast.lean:83 eligibility_antisym: the XY-torque trace is antisymmetric (general). R0/DelayedSuccessorEligibility.lean:17 (a typed token with lifetime in Fin 9), :87 expired_no_write and :94 wrong_token_ignored. R0/RewardGatedSuccessorCredit.lean:80. CONDITIONAL: R0/SpatialTemporalMemoryBridge.lean:186.
- **Empirical evidence:** The interface was never run. Upstream RETENTION is negative or void: LMEV-0066 (ST:851) and LMEV-0068 (ST:853).
- **Missing:** A physical, task-readable retained trace: the 'typed write/read state contract' of GAP-WORKING-CONTEXT.

### 35. IF-TEMPORAL-ARCHIVE / IF-TEMPORAL-THOUGHT / IF-TEMPORAL-LANGUAGE (interface)

**Formal:** ABSENT. **Empirical:** NOT-RUN. **Criticality:** 2/5.

- **Mechanism needed:** LM:4763, LM:5135 and LM:5662. A consolidation command, and temporal_state for THOUGHT and LANGUAGE.
- **Lean coverage:** None.
- **Empirical evidence:** None.
- **Missing:** The TEMPORAL organ first.

### 36. IF-EAR-LANGUAGE / IF-BINDING-LANGUAGE / IF-SEPARATION-LANGUAGE / IF-HOMEOSTAT-LANGUAGE (interface)

**Formal:** ABSENT. **Empirical:** NOT-RUN. **Criticality:** 2/5.

- **Mechanism needed:** LM:5507, LM:5538, LM:5569 and LM:5693. Ear semantics, binding, margins and schedule, into LANGUAGE.
- **Lean coverage:** Nothing on the LANGUAGE side; the ear and binding theorems belong to other groups.
- **Empirical evidence:** LMADAPTER-LANGUAGE is paused (ST:766).
- **Missing:** The upstream organ gates first.

### 37. IF-LANGUAGE-PI (interface)

**Formal:** ABSENT. **Empirical:** NOT-RUN. **Criticality:** 1/5.

- **Mechanism needed:** LM:5724. The validated workload goes to the Raspberry Pi product.
- **Lean coverage:** None.
- **Empirical evidence:** None.
- **Missing:** Everything upstream.

### 38. ABLATION-LANGUAGE-REMOVABLE (language-as-removable-interface invariant) (invariant)

**Formal:** CONDITIONAL. **Empirical:** NOT-RUN. **Criticality:** 4/5.

- **Mechanism needed:** North star (LM:7): 'uses language as a removable interface rather than as the state space of thought'. Global invariant LM:14. The ablation profile (LM:7198) disables LANGUAGE, EAR.teacher_geometry, MOUTH.language_render and LEARNING.task_nudge, and requires that 'grounded action utility and internal state interventions must remain above frozen nulls.'
- **Lean coverage:** CONDITIONAL: R0/GroundedSymbolContract.lean:288 groundedSymbol_surface_replacement_transparent. The conclusion follows from two structure fields, retraction and surface_invariant (:281-284). Removability is therefore ASSUMED in the structure, and the structure is never instantiated.
- **Empirical evidence:** LMWORK-0019 (a model-swap preregistration) is designed only (F/program/living_mind/work_registry.json). The grounded-symbol v1.2 implementation was ruled a software FATAL (F/experiments/lm_core/reviews/GROUNDED_SYMBOL_V1_2_IMPLEMENTATION_SOFTWARE_REFEREE_2026-08-12.md:5).
- **Missing:** (1) A GroundedSurface built on a real carrier, with surface_invariant proved rather than assumed. (2) The causal ablation run. It needs WORLD, AGENCY and THOUGHT, which all have 0 declarations (ST:621,634-635).

### 39. Token/symbol grounding (cross-cutting)

**Formal:** CONDITIONAL. **Empirical:** NOT-RUN. **Criticality:** 4/5.

- **Mechanism needed:** Needed by MOUTH (task symbols), LANGUAGE and N2: a physical abstraction map from carrier states to symbols, with causal use.
- **Lean coverage:** CONDITIONAL: R0/GroundedSymbolContract.lean:63 (C1), :118 (C2), :178 (C3) and :249 (C4). PROVED-TOY decoders: R0/BoundedSuccessorActuation.lean:43, R0/NoisyOscillatorCueReadout.lean:66 and R0/FiniteSuccessorTrajectories.lean:70.
- **Empirical evidence:** The grounded-symbol v1 and v1.1 preregistrations were FATAL, and the v1.2 implementation was FATAL. No run.
- **Missing:** A learned readout whose fibers are proved to equal physical equivalence classes (the C1 premise), and a causal grounded-use run.

### 40. LM-SEMANTIC-EAR-MOUTH v1.4 packet (semantic ear/mouth) (packet)

**Formal:** IDENTITY-ONLY. **Empirical:** NOT-RUN. **Criticality:** 5/5.

- **Mechanism needed:** F/program/packets/LM-SEMANTIC-EAR-MOUTH.json objective: 'Use an oracle/BPTT-learnable task to determine whether a locally learned semantic ear and physical mouth add held-out behavior beyond fixed maps and mouth-off controls.' It closes MOUTH-3, EAR-2 and SEPARATION-2.
- **Lean coverage:** IDENTITY-ONLY: R0/Mouth.lean:97, plus the ear EP identities in the EAR group.
- **Empirical evidence:** v1.4 went ready_to_fire and began its calibration on 2026-07-12, then a preflight incident was ruled FATAL with zero science done. The v1.5 preregistrations were FATAL. The v1.6 build was ruled a built-rig FATAL on 2026-07-19. Stage: built_referee_blocked (LMEV-0036, ST:821).
- **Missing:** Run the vehicle. This is process, not Lean.

### 41. Cross-settle temporal credit mechanisms (trajectory EP, RHEL, GDU, delay lines) (cross-cutting)

**Formal:** ABSENT. **Empirical:** RUNS-BUT-LOSES. **Criticality:** 5/5.

- **Mechanism needed:** TEMPORAL LM:1856 and LM-TEMPORAL-CREDIT: forward-only credit across settles.
- **Lean coverage:** Only R0/GduPrecondition.lean:49 and :95 (symmetry of the transition form, a precondition) and UNBUILT R0/EndpointArrowBlind.lean:48 and :118. The latter shows endpoint-pair writes erase an arrow that a path statistic keeps. It is algebraic and makes no dynamical claim. A grep finds no RHEL, Lagrangian EP, trajectory EP or delay-line declarations. The one hit is the name ideal_bptt_diagnostic (R0/RewardCreditAlignment.lean:61).
- **Empirical evidence:** The carry gap between EP and BPTT (F/docs/EP_VEHICLE_VERDICT_2026-07-04.md:59-72).
- **Missing:** The GDU theorem (finite-horizon EP equals BPTT step by step for the symmetric settle map), or a Lagrangian/RHEL forward-only trajectory-gradient theorem for the damped Kuramoto flow. Also a delay/commit-slot carrier.

### 42. Sequence memory (order storage and non-enumerative reading) (cross-cutting)

**Formal:** CONDITIONAL. **Empirical:** DEMONSTRATED-VS-NULL. **Criticality:** 4/5.

- **Mechanism needed:** Needed by TEMPORAL (sequence-credit state), LANGUAGE (grammar) and N2 (successor structure).
- **Lean coverage:** R0/SU2ReadoutRank.lean:26: a no-go for a single linear second-order observation (6 -> 3). Supplied maps only: R0/ReciprocalTwoSlotSuccessorRepresentation.lean:94 and R0/AddressedTransitionBank.lean:22. UNBUILT R0/EndpointArrowBlind.lean:118. R0/PowerLawMemoryHorizon.lean:86.
- **Empirical evidence:** Narrow, and against the run's own preregistered controls. LMEV-0050 (ST:835): SU(2) order 1.000 and K recall 0.859 over a 400-step delay, with the phase-only and frame-only controls near chance. It is source-reported, reviewed with narrowing, and the store was written rather than learned. LMEV-0052 (ST:837) is mixed: the held-out non-enumerative reader returned False.
- **Missing:** A learned (not written) sequence store and a held-out reader. A capacity theorem for multi-observation or nonlinear readers; SU2ReadoutRank rules out only a single linear read.

### 43. GAP-WORKING-CONTEXT (coverage_gap)

**Formal:** CONDITIONAL. **Empirical:** RUNS-BUT-LOSES. **Criticality:** 4/5.

- **Mechanism needed:** LM:6560. Blocks THOUGHT and LANGUAGE. Lean target: 'typed write/read state contract'. Hidden assumption: 'correlation is task-readable memory'.
- **Lean coverage:** CONDITIONAL: R0/GroundedSymbolContract.lean:249 (C4). Typed clamp/read ports: R0/ReciprocalTwoSlotSuccessorRepresentation.lean:80-94. R0/CurrentMemorySeparation.lean:218: memory is constant by construction. It is hollow, but carries 6 registry nodes (SP/review/C_learning.md:153).
- **Empirical evidence:** LMEV-0066 (ST:851): the RETENTION v1.7 functional reader does not converge. LMEV-0068 (ST:853): the sparse Hebbian K write shows no content-specific signal.
- **Missing:** The contract, instantiated on a carrier whose write and read are physical.

### 44. GAP-VALUE-MODULATOR (coverage_gap)

**Formal:** PROVED-TOY. **Empirical:** NOT-RUN. **Criticality:** 4/5.

- **Mechanism needed:** LM:6537. Blocks TEMPORAL and AGENCY. Lean target: 'permitted-global-signal contract'. Next gate: 'Name the source, locality and causal role of the modulator.'
- **Lean coverage:** No-go: R0/NullBroadcast.lean:107 and :117. Active complement: R0/NullBroadcast.lean:135 (a differenced signal is active; Fin-2 witness). Toy legal use: R0/RewardGatedSuccessorCredit.lean:201-211, where a terminal success bit authorizes local EP jobs and same_local_information holds (:211).
- **Empirical evidence:** No run.
- **Missing:** A general theorem saying which global scalars may gate which local statistics (a symmetric statistic times a scalar survives; an antisymmetric trace times a scalar is null), plus a source and locality specification.

---

## 5. Method notes and caveats

- **Opened directly in this pass.** Every file:line under `R0/` was opened, as were the architecture JSON, the claim
  and packet JSONs, and `ST`. Line numbers for theorems were confirmed by grep.
- **Taken from session inventories.** The Stage-1 numbers, the RR03 table and the history-table entries come from the
  session inventories (`SP/inventory/*.md`, `SP/review/*.md`, `SP/negentropy_loop/results/analysis/STAGE1_RESULTS.md`).
  Where they were load-bearing I spot-checked them against their primary sources: the EP vehicle verdict, HANDOFF_JUDGMENT,
  STATE.md, and the SH-06 decision receipt.
- **The registry crosswalk undercounts this group.** `F/experiments/lm_core/reconciliation/formal_map/formal_declaration_map.json`
  links only 45 of its 593 declarations to a claim. TEMPORAL's single linked declaration is `finiteTempEP`, which is not a
  temporal theorem. Most of the relevant SH-0x toy theorems are claim-orphaned, so this map assigns them by content.
- **How identities met rung gates.** Where a rung's own gate asks only for an identity or parity (MOUTH-1, WIRE-1, TEMPORAL-1),
  that is credited as met, but the rungs remain `open` in `LM`.
- **The negentropy-loop F1 file is a creditless scratch candidate.** It is not imported or registered. Its own scope note
  says: finite state spaces only, first order only, no sampling, no time.
