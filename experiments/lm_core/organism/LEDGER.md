# The ledger: what the physics does, and what is still computed

The program's rule for this organism: the computer that runs it should do only input and output, keep a clock, and
send a few signals that reach every unit alike, the way a neuromodulator (like acetylcholine) reaches a whole brain
region. Any decision about one particular memory should be made by the physics: the oscillators and their couplings.
(The rule comes from the program's earlier design work: v10 DESIGN, 2026-10-11, and OSCILLATORY_BIOLOGY.md.)

The organism does not meet that rule yet. This ledger lists every mechanism in the package, where it lives, which
of three kinds it is today, and, for the computed ones, the physical mechanism planned to replace it. The plan's
sections are in the design record, `experiments/lm_core/nursery_gate_v0/v15/DESIGN.md`, section 11.54.

- **PHYSICS:** the oscillators' own dynamics.
- **BROADCAST:** one global signal, the same for every unit, addressed to no particular memory.
- **COMPUTED:** a decision about a particular memory, made by the computer. Owed to the physics.

**The stage-closure rule (Michael, 2026-10-27; DESIGN 11.102).** A stage of the roadmap is CLOSED only when both hold:
- its claims hold on fresh seeds (the stage is then EARNED);
- every PRIMARY mechanism of the stage is physics or broadcast.

Primary means the claims depend on it. A knock-out on development seeds shows it: without the mechanism, a claim
fails by its own line. A computed mechanism the claims do not need leaves the stage's organism. Moving a stage's
computed primaries into the physics is that stage's own work, not a later stage's.

| stage | earned? | closed? | computed primaries still owed |
|---|---|---|---|
| 1, the clean baseline (R1-R5 on the physical organism) | R1-R4 and R5 claims on fresh seeds (d304, d308) | no | the acceptance bar test; the evidence gate's slow variables; merging and stale eviction (knock-outs owed) |
| 2, context-shaped learning | yes (d321; again d330, fresh 377-384; again d336, fresh 385-392, at 8 contexts per cue) | **yes (d330, DESIGN 11.109; re-closed d336, DESIGN 11.114, with home-gated failure and facilitation: 8 contexts per cue)**, on three readings Michael confirmed (2026-10-27): broadcasts count as physics; closure covers what the stage adds or reuses in a new role; the context gain is physics with an onset hold. The earlier all-physical organism (d325) failed C3 through its added context drive | none |
| 2b, reawakening and the power-law priming curve | not started | no | - |


## Physics

| mechanism | where | notes |
|---|---|---|
| every unit's motion (drift, couplings, noise, the safety rail) | `dynamics.py` | the trajectory runs continuously; running it in pieces gives exactly the same result as one long run (11.11) |
| memory storage in the couplings: key (senses -> register) and answer (register -> mouth) | `body.py`; written by `keys.update_key` and `organism._write` | relative phases only, so nothing depends on an absolute phase |
| lit-only lateral inhibition between registers | `dynamics.py` | only registers above the switching threshold inhibit (11.51) |
| feedforward inhibition (`selection="physical"`) | `dynamics.py`, `substrate.py` | every hidden unit is inhibited by gain x the summed key drive above a floor (11.58; FeedforwardScreen.lean) |
| the competition: which register lights under a cue | `dynamics.py` | among the screen's 2 (screen) or among all registers (physical) |
| the learning rule's two measurement runs (mouth nudged toward / away from the answer) | `organism._equilibrium_propagation` | inhibition held fixed during them; the write is a noisy estimate of the gradient (finite nudge, 50 samples per run) |
| the answer: the mouth's phase pattern at the end of the recall | `organism.respond` | read by `body.read_mouth` (nearest action, any common rotation allowed) |
| the beat's re-entry: the mouth's pattern minus the action, driven back onto the senses | `organism._routed_beat` | a drive on the senses, not a new coupling |
| the learning write leaves the key rows alone (`write_keys: "none"`; the default configuration from DESIGN 11.268): a home's couplings with the senses change only in the tuning window, its couplings with the mouth and inside itself only in the learning write | `organism._write` | one rule for each class of coupling; the class is the bond's type, the same for every home; no record, no count, no address beyond the write's own (11.233, 11.263, 11.268). In the code it is a mask in the controller's write; the code's own default stays `"all"` so stored runs reproduce. Not a primary mechanism of any stage-2 claim so far (every line holds with and without it) |


## Broadcast

| mechanism | where | notes |
|---|---|---|
| the gap: sensory and hidden excitability lowered by `clear_depth` | `organism._gap_offset` | erases lit registers' amplitude, not phases (11.56). It erases the last winner only because the mouth is disconnected during it (finding 1 below), and, on a large body, only if the sensory <-> register loop decays: at depth 8 it does at 64 registers and does not at 448 (DESIGN 11.60; GapClearance.lean) |
| the decoupled gap (`gap="decoupled"`): sensory <-> register couplings switched off for the gap | `substrate.sensory_hidden_scale`, `organism._run_gap` | the same kind of gate as encoding mode; every unit then fades on its own, at any size (11.60) |
| the spectral gap (`gap="spectral"`): the depth set from the couplings' top singular value | `organism._gap_depth` | a global quantity of the body, not of any memory (11.60) |
| the encoding feedback gate (`encoding_feedback`): the register -> sensory half of the coupling scaled down while registers compete | `substrate.sensory_feedback_scale`, `organism._compete` | acetylcholine's suppression of feedback during encoding (Hasselmo); stops the echo of keys in the senses' free sites (11.61) |
| the plasticity switch (`tuning="hebbian"`): plasticity on for the tuning window after acceptance (or, `"hebbian_always"`, during every learning competition) | `substrate.plasticity`, `organism._tune` | addressed to no register: the lit test decides who learns. Timed by the computed acceptance (11.62) |
| encoding mode: mouth <-> register couplings switched off while registers compete | `substrate.mouth_hidden_scale` | acetylcholine's role in Hasselmo's account of encoding (11.28) |
| reward: whether a write happens | `learn_toward`, `weaken_answer` | reward-only learning's only teaching signal |
| the trial's timing (gap, competitions, recall, learning runs) | `organism.py` | to become one pacemaker rhythm (11.54 section 4) |


## Computed (owed to the physics)

The "planned form" column refers to the plan in DESIGN 11.54, sections 2a-2d: 2a selection by physics, 2b learning
that follows activity, 2c slow variables per register, 2d sleep-phase consolidation.

| mechanism | where | planned physical form |
|---|---|---|
| the screen: rank registers by key match, let the best `race_size` compete, silence (zero) the rest | `organism._screened_search`, `dynamics.py` | DONE at 448 registers: `selection="physical", gap="decoupled", gap_every_competition=True, encoding_feedback=0` learns 96 cues at 0.942-0.990 on fresh seeds (11.61, d282). Lit-only lateral inhibition plus two broadcast gates select; feedforward inhibition is present but inert at width 64. The screen remains the default configuration (the twin-locked v15 baseline) |
| familiar or new, and the quench of the wrong side (physical selection) | `organism._physical_search` | "new" = no register driven past the inhibition: a global novelty signal that raises the spares' excitability (2a). IN TEST: `familiarity="race"`, the race's winner against its own bar decides, a novelty broadcast quenches the registers in use (11.64; RaceFamiliarity.lean) |
| the acceptance test and the reset loop | `organism._screened_search`, `_physical_search`, `filing.acceptance_bar` | a per-register lighting threshold set by a slow consolidation variable (2c). Under `familiarity="race"` the reset loop is gone; the winner's bar test remains (11.64) |
| the write mask: learning touches only the routed register | `organism._write` | learning follows activity: whatever is lit is written, gated by reward (2b). IN TEST: `write_target="lit"`; identical to the routed write in smoke tests (every write had exactly one lit register, the routed one; 11.65) |
| the failure rule's target | `organism.weaken_answer` | the same: activity-gated (2b). IN TEST with `write_target="lit"` (11.65) |
| keys (running average of correlations) and maturity counts | `keys.update_key`, `filing.presentations` | a consolidation slow variable per register (2c). Keys DONE at 448 registers with physical selection: `tuning="hebbian"`, the Hebbian trace (a local law, per-unit normalization; the trace's size is the slow variable; HebbianTrace.lean) learns 96 cues at parity with computed keys on fresh seeds (11.62, d283). Maturity: IN TEST, `maturity="trace"`, the trace's size counts presentations (correlation 1.000 on four bodies; TraceMaturity.lean; 11.64) |
| the evidence gate: CUSUM per mature register; refiling | `filing.evidence_gate`, `organism.apply_evidence_gate` | a leaky surprise variable per register (2c; LeakySurpriseGate.lean proves its false-alarm budget and that it can still reopen) |
| merging duplicates (key overlap >= 0.80, same answer) | `filing.merge_duplicates` | sleep-phase consolidation (2d) |
| stale eviction (free the stalest young register when a new cue finds no spare) | `filing.make_room`, `filing.free` | a use slow variable: idle couplings relax back toward birth (2c) |
| the beat's recognition tests | `organism._beat` | "the re-entered pattern lights a register" under physical selection (2a) |


## Findings from the readable rewrite (2026-10-23)

A newcomer read the package with no other context and checked every comment against the code; the claims below were
then measured again before being written here. None of them changes the code: it still reproduces v15 bit for bit.

1. **The gap's erasure depends on encoding mode.** The gap runs with the mouth disconnected because v15 set encoding
   mode before running it. That looked like an accident of ordering, but it is load-bearing: as coded, the last
   winner ends the gap at amplitude 0.33 (median, 3 seeds, 18 reads; never above the 0.526 threshold). With the mouth
   connected, its own answer feeds back and it ends at 1.01, still lit in 94% of cases.
2. **The evidence gate's collision test refiles a register's own cue.** The test calls a cue a collision when its key
   match is below the register's median own-cue match, and by definition about half of a register's own cue's
   presentations fall below its median. In a world where nothing changed (the README example, seed 241), all 15
   refiles were of the register's own most-filed cue, and 18 trials were held. The design record's motivation was a
   NEW cue's misrouted failure (11.32); a lower bar, or matching against the memory's own presentations, would serve
   it better.
3. **A refiled cue's new register gets a key but no answer.** Refiles happen only after wrong answers, so the new
   register receives the refile search's key update and nothing else. (v15's gate_life docstring says "refiled:
   nothing written"; the key update is written.) Such answerless registers read as a fixed, meaningless action in
   the merge test's "same answer" comparison (`filing.stored_answer` on zero couplings).
4. **A beat during a learning trial leaves a weak write.** The routed register is usually silent during the beat and
   ends it at zero, and the learning rule's frozen inhibition counts the beat's still-lit winner, so the routed
   register is held down through both learning runs (constructed probe: frozen inhibition 54, amplitude 0.07). It is
   rare: in 1,728 ordinary learning trials on 3 seeds the beat never fired while learning.
5. **An undo is partial.** `filing.undo_trial` rewinds the couplings, presentation counts and in-use flags, but not
   the clock, the last-use times, the gaps between uses, or the evidence records.
6. **The competition is not a race of switches.** A hidden unit alone is bistable (0 or 0.85), but under a cue every
   register is driven far past its threshold. Inhibition decides: a trained winner runs at about 1.7, the others near
   0.1. This agrees with the design record's 11.20 ("filing is not a latch race").
7. **The coherence report counts silent registers as perfectly coherent.** It reads the phase of an exact zero as 0
   (`measurements.py`).
8. **Two constants were derived under an earlier inhibition law** (every register's activity counted) and kept, not
   derived again, when lit-only inhibition replaced it (11.51): the lateral strength 4 (11.20) and the gap depth 4
   (11.36).


## Additions since the rewrite (2026-10-24 to 2026-10-27): the physical gate, the slow bank and stage 2

The organism of the latest Gate and stage 2 tests (DESIGN 11.61-11.100): physical selection, Hebbian keys, race
familiarity, trace maturity, lit writes, the physical evidence gate, the slots bank, and the context. The same three
kinds as above.

**Physics**

| mechanism | where | notes |
|---|---|---|
| the slow bank: one row of six log-spaced bells per memory slot, reached through a lit-gated channel with a soft ceiling | `dynamics.py`, `organism._grow_bank` | a quiet slot does not reach its row; a strike moves a bell a fixed fraction of the way to the ceiling (11.96; SoftCeilingBank.lean) |
| the context couplings: the bells of every OTHER slot's row drive a slot's hidden units | `dynamics.py` (`body.context_in`) | each bell read through its loss channel and relative to its own slow average (adaptation, 11.98); off in the gap; never a slot's own row (11.97) |
| the context write: reward x eligibility tag x the winner's activity at its race; failure depression | `organism._context_write` | a local three-factor law (11.100). Its ADDRESS is computed (see below) |
| the context as a GAIN (stage 2's closed organism, 11.109): each slot's row reads the bells at the cue's onset; the slot's cue input is multiplied by 1 - g max(|W| - W.a - d0, 0)/(1 - d0), held in [1 - g, 1] for the presentation | `organism._gain_onset`, `dynamics.py` (`input_gain`) | g = 1/2 respects the floor (ContextGain.lean floor_keeps_owner): a memory that recognizes its cue cannot lose it to one that does not. The row is a leaky reward-gated trace whose length is its consistency; a split-born memory is born into its context. No added drive |
| the directional failure write: the answer couplings lose only the failed action's direction | `organism.weaken_answer` | 11.77 |
| the avoidance coupling: a transient Hermitian mouth-mouth term that damps the failed action's mode | `dynamics.py` (`mouth_from_mouth`) | 11.84; ModeDamping.lean. Its switch is a broadcast |

**Broadcast**

| mechanism | where | notes |
|---|---|---|
| the bank hold: the bells do not move during the learning rule's two measurement runs | `substrate.bank_hold` | the context is a fixed field for equilibrium propagation (11.97) |
| the eligibility tag: the bells' outputs hold their reading from the cue's onset to the trial's outcome | `organism._route` (`_context_tag`) | an onset event shared by every bell's output (11.100; canon DelayedSuccessorEligibility.lean) |
| the exploration heat, the confidence-graded learning rate, the avoidance switch | `organism._mouth_heat`, `learn_toward`, `_mouth_avoidance` | one level per trial, read from the answering register's slow variables (11.79-11.84) |

**Computed (owed to the physics)**

| mechanism | where | planned physical form |
|---|---|---|
| the evidence gate's slow variables: confidence and surprise per register, kept as numbers, updated once per trial | `organism._physical_evidence` | an oscillator-level slow variable per register (11.54, 2c). The law is proven (ConfidenceGate.lean, ConfidenceSurpriseGate.lean); its realization is not |
| the address of the context write and of failure depression: the trial's answering register | `organism.learn_from_reward` | lit-gated, like `write_target="lit"` (in practice one register is lit) |
| splitting a memory by context: cos(S - M, F - M) below the bar AND a reward within 24 trials, from three outcome records per memory | `organism._should_split`, `_note_outcome_context` | a mismatch signal from the slot's own slow variables (latent-cause inference, 11.98) |
| the split's race: every memory in use quenched 3x the branch quench; the child COPIES its parent's key | `organism._split_search` | the quench is a novelty broadcast; the copy has no physical form yet |
| consistency scaling: each memory's context drive times (bias-corrected \|S\|)^2 | `dynamics.run` | a per-slot slow gain |
| context-aware merging: keys AND contexts overlap >= 0.80 | `filing.merge_duplicates` | sleep-phase consolidation (2d) |


## Behaviours kept only for bit-identity with v15

They are marked "KEPT FROM V15" in the code. They are candidates for deliberate, measured changes in the organism's
next version. Finding 1 is a warning that some of them are doing real work.

- **The gap's ordering.** The gap runs in encoding mode with only the NEW race set simulated (screen), because
  `mouth_hidden_scale` and `active_registers` are set before it runs. See finding 1 before changing this.
- **The Gate's idle delay.** v15's `gate_life` lets the organism run 2,000 free steps between learning and a
  kill-and-restart. Those steps simulate only the last race set, and in the physical arm feedforward inhibition stays
  on.
- **Supervised re-reads.** `read_on_register(r, ...)` does not make register r compete or light. It runs one more
  window under the last search's settings, so r only decides where the following write lands.
- **A refiled or held trial still counts in the clock and last-use records** (finding 5).
- **The evidence gate's snapshot.** It is taken at the start of every learning presentation. v15's supervised
  "observe" step, which writes a consequence pattern for the chain test, never runs the evidence gate, so the
  snapshot lingers until the next learning search. Harmless.
- **The beat's second step** has no gap before its competition, and leaves a weak write if it fires while learning
  (finding 4).
- **The learning rule's two runs** follow one another on the continuing trajectory, not both from the same start.
