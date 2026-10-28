# What the organism has shown

These are the claims supported on fresh seeds under preregistration, and the development results that are not claims.
Each points to its DESIGN section (experiments/lm_core/nursery_gate_v0/v15/DESIGN.md) and artifacts
(nursery_gate_v0/v09/artifacts/v014_dev/).
- Supported claims were preregistered (prediction and bar committed before any test job), run on fresh seeds never
  used before, and compared with a matched null (the same test on a control that should fail, such as an organism
  given random rewards).
- Development results come from development seeds and are not claims.
- A seed is "fresh" only for its first test. After that it becomes a development seed. So seeds 241-256 were fresh
  for 11.50 and then served as development seeds from 11.55 on; seed 241 is also the README example's.
- The tests are the Gate's rungs (README, "Words used throughout"). "8/8" means the rung passed on all 8 seeds of a
  set. A rung PASSES only if it passes on every seed of the set.
- A roadmap stage is EARNED when its claims hold here, and CLOSED only when every mechanism its claims depend on is
  physics or broadcast (the stage-closure rule, Michael 2026-10-27; LEDGER.md has the stage table, DESIGN 11.102 the
  audit). Stage 2 is CLOSED (d330, DESIGN 11.109): its claims hold on fresh seeds with every stage-2 mechanism in the
  physics, on three readings Michael confirmed (broadcasts count as physics; closure covers what a stage adds or reuses;
  the context gain is physics with an onset hold). Re-closed with the stage-2 organism FG at 8 contexts per cue (d336,
  DESIGN 11.114).

## Supported claims (fresh seeds, preregistered)

| DESIGN | claim | seeds | artifacts |
|---|---|---|---|
| 11.50 | The organism carries a computation through its own trajectory (x -> o -> a): the routed beat passes R6 as a Gate rung, with no loss elsewhere | 241-256 (R6 8/8 and 7/8) | d264_gate_routed_beat |
| 11.53, claim 1 | With the screen, the memory scales to 1,024 oscillators: at 448 registers it learns 96 cues by reward alone and recalls them (0.965-0.989). Without the screen the same memory is found far less often (0.55-0.64); with uninformative rewards it stays at chance (0.23-0.33). Lived at that size, it keeps its memories through a kill and restart and through learning a second set | 257-264 (8/8 each) | d273_prereg |
| 11.53, claim 2 | At 1,024 oscillators it learns 384 cues by reward alone (0.970-0.983, 390-398 registers carved) | 257-264 (8/8) | d273_prereg |
| 11.61 (d282) | Physical selection replaces the screen at 1,024 oscillators: with no computed ranking, the organism at 448 registers (width 64) learns 96 cues by reward alone and recalls them at 0.942-0.990 (mean 0.974); with uninformative rewards it stays at chance (0.194-0.282). The choice of which memory answers is made by lit-only lateral inhibition plus two broadcast gates on the sensory couplings: switched off during the gap between cues, and the register -> sensory half switched off while registers compete. As built (fixed gap, no gates) the same organism recalled 0.26 | 281-288 (8/8 on all three bars) | studies/d280_selection_scale/results/d282fresh |
| 11.62 (d283) | The key learned by physics: at 448 registers, with physical selection, keys written by a local Hebbian law (each key coupling accumulates what its two units do together while the register is lit; each unit's key held at the standard length; plasticity switched on by a broadcast for a tuning window after acceptance) learn 96 cues as well as the computed running average: 0.923-0.989 (mean 0.970) against 0.933-0.997 (mean 0.980) on the same seeds, mean difference -0.010 (preregistered margin -0.02); nulls 0.201-0.332; keys purer on every seed | 289-296 (8/8 on C1-C3; C4 met) | studies/d280_selection_scale/results/d283fresh |
| 11.57 | The unified organism (screen, lit-only inhibition, the gap and the routed beat in one body) passes the Gate's learning, retention, second-set and one-hop-thought rungs together: R1, R2, R3, R4 and A12 pass on both seed sets (265-272 and 273-280); R6 passes on 273-280 and reaches 7/8 on 265-272. It loses nothing the routed-beat organism had | 265-280 | d276_gate_unified |
| 11.82 (d304) | The physical stack (directional failure write, physical evidence gate with protection above chance, quiet mouth, exploration heat graded by confidence, surprise-raised learning) keeps what it learns (R1-R4 16/16 each) and relearns a changed rule within 40 trials (14/16, mean 0.909), touching nothing else (A after B 1.000); controls at most 0.43. R5's 10-trial budget is not earned (8/16) | 305-320 | studies/d304_fresh |
| 11.87 (d308) | With a learning nudge of 4 the same organism relearns a changed rule within 10 trials: R5 passes on 15/16 (claim line 14), R1-R4 16/16, revision within 40 trials 16/16 (mean 1.000); controls at most 0.375. The Gate's strictest all-seeds R5 reading is missed by one seed (324) | 321-336 | studies/d308_fresh |
| 11.114 (d336) | **Stage 2 at 8 contexts per cue, re-closed.** The organism FG (the hybrid with facilitation and home-gated failure: a failure reaches a memory's confidence and answer through its held context gain) learns a world where each cue wants a different action after each of 8 contexts: >= 0.85 on 8/8 (mean 0.982; nulls <= 0.30; context cues 1.000), with about one memory per (context, cue) pair. On stage 2's own world 8/8 (mean 0.992), P and Q 1.000, nulls <= 0.56; the Gate R1-R5 8/8 with the context on, retention and single hops 1.000, controls <= 0.43; the physical audit 0 in-use mismatches (world, Gate and the 8-context runs) | 385-392 | studies/d335_home |
| 11.109 (d330) | **Stage 2 closed: context-shaped learning with every stage-2 mechanism in the physics.** The context world >= 0.85 on 7/8 (mean 0.949); P and Q 1.000 on every seed; the bells carry the context (shuffled or frozen <= 0.60); with the context on, the Gate keeps R1-R5 8/8, retention >= 0.993 and single hops >= 0.98; controls <= 0.46; the physical audit holds (0 in-use mismatches). The context is read at the cue's onset as a GAIN on each memory's input (g = 1/2, inside the floor that keeps a cue with the memory that recognizes it), through a leaky reward-gated row whose length is its consistency; a memory splits when its surprise unit crosses while its reward trace is fresh, and the split's race is a novelty broadcast | 377-384 | studies/d329_hybrid |
| 11.101 (d321) | **Stage 2, context-shaped learning:** one cue calls for different actions in different contexts (the context world: the right action for X or Y depends on whether P or Q came just before). The context world >= 0.85 on 7/8 (mean 0.953); the slow bells carry the context (with their state shuffled or frozen: <= 0.58); P and Q 1.000; with the context on, the Gate keeps R1-R5 8/8, retention 1.000 and single hops >= 0.98; controls <= 0.44. The context couplings are learned by a reward-gated eligibility tag (the bells at the cue's onset) with failure depression; a memory splits when it fails in a context unlike its successes'. The split decision and some gains are still computed (LEDGER.md), so stage 2 is earned, not closed (DESIGN 11.102) | 361-368 | studies/d321_context_fresh2 |

These are the unified organism's own results: `Organism(selection="screen", beat=True)` reproduces v15's
FEMSGIWSR3 bit for bit (tests/test_twin.py).

Earlier legs' supported claims (Gate sentence 1, narrowed, v0.13; retention under the evidence gate, 11.32) are
recorded in the v0.10-v0.15 DESIGN files.

## Preregistered tests that failed (recorded as they fell, no rerun)

| DESIGN | what was claimed | what fell | seeds |
|---|---|---|---|
| 11.72 (d294) | the full physical stack keeps R1-R4 at 448 registers | R4 6/8 (needs 7): a register is mature after 8 hearings whether or not it has learned its answer, and the CUSUM evidence gate then holds its failures, so the answer never forms (fixed by the physical gate, 11.74) | 297-304 |
| 11.92 (d313) | without heat, the avoidance coupling explores systematically and relearns within 10 trials | R1-R5 16/16 each and first reward by trial 5 on every seed, but the preregistered null failed on one seed (shuffled_A 0.465 against a 0.45 line); the claim is not made | 337-352 |
| 11.99 (d319) | stage 2: one cue, different actions in different contexts | C1 failed (the context world >= 0.85 on 5 of 8; mean 0.840); the bells carried the context (nulls <= 0.60), contexts 1.000, and the Gate kept R1-R5 8/8. Traced to split cascades, then (trace 3) to a defect that shrank a failing memory's context on every presentation | 353-360 |
| 11.105 (d325) | stage 2 with every stage-2 mechanism in physics (slow units by the lit test, reward-trace split, leaky context couplings, no records, no merging): C1-C6 | C3: P/Q 0.927 on one seed (line 0.95; the added context drive let X's and Y's memories answer the context cue Q). C1 7/8 (mean 0.969), C2, C4 R1-R5 8/8, C5 and the physical audit C6 held. Stage 2 stays earned (d321), not closed | 369-376 |

## Development results (no claim)

| DESIGN | result |
|---|---|
| 11.52 | The recall race fails in a crowd. The memory is stored, but the race cannot find it: a clear too shallow for lit-only inhibition at size, then crowding. The top-2 screen recovers 0.95 |
| 11.52 | The fast organism: the compiled kernel and local bookkeeping give identical results at 16 ms per learning presentation at 1,024 oscillators (from 2,100 ms) |
| 11.55 | The unified organism on dev seeds 241-248: R1-R4, R6 and A12 all 8/8 (the routed-beat organism had R4 2/8) |
| 11.56 | The mouth holds its last answer for at least 1,000 time units, through every clear: phase survives amplitude collapse. Reawakening of the memory itself is small (+0.03 to +0.26), with its carrier unresolved |
| 11.60 | Why physical selection failed at 448 registers: the gap between cues AMPLIFIED instead of clearing. The senses <-> registers loop decays only if the gap's depth beats the key block's top singular value, which grows with size (5.5 at 64 registers, 11.3 at 448); the last cue's register then won the next race (97% of first-read failures). The feedforward crowd, the earlier suspect, stayed small (0.17-0.41). A decoupled gap fixes recall of screen-trained memories (0.66-0.73 to 0.99-1.00) |
| 11.62 | Hebbian-trace keys, development (seeds 101-104): 0.997 / 0.965 / 0.993 / 0.990 against computed 0.988 / 0.903 / 0.996 / 0.975; one register learns per tuning window; the always-on variant works (0.977, 0.969) but lets several registers learn in the race's transient |
| 11.63 | How long each phase must be: races are decided in 10-50 steps (v15 gives 800); recall reads settle at a median of about 100 steps, worst 740 (Adler); reading with gap 50, race 100-200, recall 400 is as accurate as v15's lengths; a skip of zeroed coupling blocks gives identical results 21% faster. Training with shorter windows: d284 wave B |
| 11.64-11.66 | The trace's size counts presentations (correlation 1.000; maturity can be read from it); race-decided familiarity, trace maturity and lit writes run cleanly; on the Gate's life (64 registers, width 64, dev seeds 101-104) the physical stack (computed, Hebbian, and full) passes R1-R4 on 4/4 and fails R5 (revision) on 4/4, like every organism so far |
| 11.67-11.68 | Why revision stalls: the revised cue ping-pongs between two registers and a halved answer still decides the read, so other actions are not tried. Quieting the mouth makes it worse (expectation failed); clearing the answer when the evidence gate opens moves revision on all four dev seeds (10-trial new rule 0.25 / 1.00 / 0.33 / 0.21 against 0.00 / 0.38 / 0.12 / 0.00) |
| 11.61 | The second failure, at 96 cues: the senses' free sites echo the registers' keys, and learning amplifies the echo (registers lit per race 1 to 11). The encoding feedback gate (register -> sensory half off while registers compete) keeps one register lit in every race. Without feedforward inhibition the gated organism learns as well (0.998, one dev seed): at width 64 lateral inhibition alone selects |
| 11.58 | Physical selection (feedforward inhibition plus the clear at depth 8): recalls the same memory at 0.918 against the screen's 0.975 (4 seeds). Learning with it and no screen gives 0.96 at width 64 with 64 registers (the screen gives 0.99), and 0.74 at width 16 (less selective keys narrow the ridge's window) |
| 11.97-11.98 | Stage 2 built and calibrated on dev seeds 101-104: context couplings from the bells of other memories' rows, splitting a memory by context, context-aware merging, adaptation (each bell read against its slow average), consistency scaling. The context world reached 0.87 with the Gate at its context-off baseline |
| 11.99 (traces) | d319's misses were split cascades. A crossing law and a race law (derived and measured) predicted them from the parents' small context push; replays traced that push to a defect (consistency-scaled context rows written back on every presentation, so each failure shrank a memory's context) and, secondarily, to the context being learned after the race rather than at it |
| 11.100 | The defect fixed and the context learned when it is used: the dev context world rose from 0.87 to 0.927 (fix alone), 0.969 (eligibility tag) and 0.977 (with failure depression 0.5; lowest of twelve dev seeds 0.938); depression 1.0 breaks (0.583 on one seed) |

## Open problems (fail at every size)

- **Revision:** no longer open at the development level. R5 (switching within 10 trials when a rule changes) passed
  15/16 on fresh seeds with the physical stack and a learning nudge of 4 (11.87), and 16/16 without exploration heat
  (11.92, whose null failed, so no claim). Before those legs it was 0/8.
- **Composition:** G2 (answering held-out combinations of two factors). Below chance (0.00-0.03), because memory
  slots share no structure: each cue is its own register. The plan's route is a shared rule organ (11.54 section 6c).
- **Capacity late in a life:** R6_life (the chain test taken late in the same organism's life). 16 registers run out.
- **Multi-hop thought, continuous operation, and trajectory memory:** 11.54 sections 4-5; RESONANT_ORGANISM.md.
- **Filing quality:** with physical selection at 96 cues the organism keeps 124-144 registers for 96 cues; the misses
  are duplicate registers holding worn-down or different answers (11.61, seed 102), the evidence gate's collision
  rule and the answerless refiles of LEDGER.md findings 2-3.

## Lean proofs compiled but not yet in the build

- **ConfidenceSurpriseGate.lean** (2026-10-27, for 11.99-11.100; builds on ConfidenceGate): the confidence-charged
  surprise after k straight failures is c0 (rho^k - a^k)/(rho - a); with the organism's constants it peaks at k = 4
  (1695/1000), so a memory below confidence ~0.708 never opens and four failures open one above it (the exact line);
  a split that keeps the confidence has no refractory period; failure depression never narrows the gap between two
  equal-sized contexts.
- **SoftCeilingBank.lean** (2026-10-26, for 11.96): a bell joined to its slot by a lit-gated channel never passes its
  ceiling, never pins, hears nothing from a quiet slot; an ungated read-in fills the slowest bells most.

## Lean proofs (Foundation/Rung0_Substrate, in the build)

The program keeps machine-checked proofs (in the Lean language) of the mathematical claims behind its mechanisms.
The whole proof library has 1,005 proof nodes (2026-10-25).

- **ConfidenceGate.lean** (2026-10-25, for 11.74): the evidence gate as two slow variables per register. Confidence
  (a leaky average of rewards) grades the protection of the answer; surprise (charged by each failure in proportion to
  confidence, leaked, discharged by reward) detects a change. A proven memory opens after two failures and never after
  one; an unproven one never opens and keeps learning; a failure keeps at least 1 - beta of the answer; an opening
  needs a failure run at least as long as the digital gate's.

- **AdlerRelaxation.lean** (2026-10-25, for 11.63): a phase pulled toward a drive by Adler's law, dψ/dt = -g sin ψ, is
  solved exactly by 2 arctan(tan(ψ₀/2) e^{-gt}) and is within ε from t = (1/g) log(|tan(ψ₀/2)|/tan(ε/2)) on: how long
  the recall must be for the mouth to follow its answer (g = drive / amplitude, about 0.55 for a learned answer).
- **RaceCrossing.lean** (2026-10-25, for 11.63): a hidden unit driven at h under decay I lights within
  θ / (h - (1/5 + I) θ): the race is decided in a few steps.
- **TraceMaturity.lean** (2026-10-25, for 11.64): n coherent hearings leave a trace of size between n a - L and
  n s_max + L, so the trace's size pins the presentation count and maturity can be read from it.
- **RaceFamiliarity.lean** (2026-10-25, for 11.64): with the best match winning the race, "the winner passes its bar"
  equals "some register passes its bar" under one bar; with two bars they differ only when a young register would
  accept a cue a mature one matches better but below its bar.

- **HebbianTrace.lean** (2026-10-24, for 11.62): a key that is the direction of an accumulated Hebbian trace turns
  toward every hearing (the cosine with what was heard never falls); with equal-size hearings it is exactly the
  running mean, 1/(n+1) schedule, with no counter; one hearing f moves it by at most 2|f|/|trace|, so a mature key
  resists a foreign hearing by its own trace's size.

- **GapClearance.lean** (2026-10-24): the linearized gap clears every state at any size iff its depth beats the
  coupling (s^2 <= (a - c)(b - c)); a decoupled gap clears any body; a depth set from s clears any body; and a gap of
  fixed depth must fail once n r^2 > a b m (n hidden units, key rows of length r, m sensory units).
- **DrivenLighting.lean** (2026-10-24): a driven bistable hidden unit is lit iff its drive exceeds r_th times its
  decay (the screen's threshold derived from the oscillator); a quench is a decay; why a reset quench of 4 cannot stop
  a strongly driven register; a lit winner holds out every rival driven below r_th times its lateral inhibition.

- **FeedforwardScreen.lean:** physical selection admits at most k at any size, reads shares, and is shut by a crowd;
  driven by the drive above a floor it admits a lone match alone. The ridge: an exact gain window.
- **PowerLawTraceBank.lean:** a log-spaced bank of fading traces separates every lag up to its slowest timescale by
  1/(e b (j+1)), within e b of the ceiling no single trace can beat.
- **LeakySurpriseGate.lean:** a leaky surprise variable keeps the evidence gate's alpha budget, and reopens after a
  change iff its saturation exceeds the threshold.
- (Older, EvidenceGatedRevision.lean: the evidence gate's CUSUM opens a given stretch between resets with probability
  at most alpha, for a stable memory failing at a known base rate. LEDGER.md, finding 2, records a weakness of the
  gate's collision test.)
