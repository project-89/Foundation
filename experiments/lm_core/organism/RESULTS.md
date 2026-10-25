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

## Supported claims (fresh seeds, preregistered)

| DESIGN | claim | seeds | artifacts |
|---|---|---|---|
| 11.50 | The organism carries a computation through its own trajectory (x -> o -> a): the routed beat passes R6 as a Gate rung, with no loss elsewhere | 241-256 (R6 8/8 and 7/8) | d264_gate_routed_beat |
| 11.53, claim 1 | With the screen, the memory scales to 1,024 oscillators: at 448 registers it learns 96 cues by reward alone and recalls them (0.965-0.989). Without the screen the same memory is found far less often (0.55-0.64); with uninformative rewards it stays at chance (0.23-0.33). Lived at that size, it keeps its memories through a kill and restart and through learning a second set | 257-264 (8/8 each) | d273_prereg |
| 11.53, claim 2 | At 1,024 oscillators it learns 384 cues by reward alone (0.970-0.983, 390-398 registers carved) | 257-264 (8/8) | d273_prereg |
| 11.61 (d282) | Physical selection replaces the screen at 1,024 oscillators: with no computed ranking, the organism at 448 registers (width 64) learns 96 cues by reward alone and recalls them at 0.942-0.990 (mean 0.974); with uninformative rewards it stays at chance (0.194-0.282). The choice of which memory answers is made by lit-only lateral inhibition plus two broadcast gates on the sensory couplings: switched off during the gap between cues, and the register -> sensory half switched off while registers compete. As built (fixed gap, no gates) the same organism recalled 0.26 | 281-288 (8/8 on all three bars) | studies/d280_selection_scale/results/d282fresh |
| 11.62 (d283) | The key learned by physics: at 448 registers, with physical selection, keys written by a local Hebbian law (each key coupling accumulates what its two units do together while the register is lit; each unit's key held at the standard length; plasticity switched on by a broadcast for a tuning window after acceptance) learn 96 cues as well as the computed running average: 0.923-0.989 (mean 0.970) against 0.933-0.997 (mean 0.980) on the same seeds, mean difference -0.010 (preregistered margin -0.02); nulls 0.201-0.332; keys purer on every seed | 289-296 (8/8 on C1-C3; C4 met) | studies/d280_selection_scale/results/d283fresh |
| 11.57 | The unified organism (screen, lit-only inhibition, the gap and the routed beat in one body) passes the Gate's learning, retention, second-set and one-hop-thought rungs together: R1, R2, R3, R4 and A12 pass on both seed sets (265-272 and 273-280); R6 passes on 273-280 and reaches 7/8 on 265-272. It loses nothing the routed-beat organism had | 265-280 | d276_gate_unified |

These are the unified organism's own results: `Organism(selection="screen", beat=True)` reproduces v15's
FEMSGIWSR3 bit for bit (tests/test_twin.py).

Earlier legs' supported claims (Gate sentence 1, narrowed, v0.13; retention under the evidence gate, 11.32) are
recorded in the v0.10-v0.15 DESIGN files.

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

## Open problems (fail at every size)

- **Revision:** R5, switching when a rule changes. 0/8 within 10 trials; the new answer comes after 20-40 trials of
  practice.
- **Composition:** G2 (answering held-out combinations of two factors). Below chance (0.00-0.03), because memory
  slots share no structure: each cue is its own register. The plan's route is a shared rule organ (11.54 section 6c).
- **Capacity late in a life:** R6_life (the chain test taken late in the same organism's life). 16 registers run out.
- **Multi-hop thought, continuous operation, and trajectory memory:** 11.54 sections 4-5; RESONANT_ORGANISM.md.
- **Filing quality:** with physical selection at 96 cues the organism keeps 124-144 registers for 96 cues; the misses
  are duplicate registers holding worn-down or different answers (11.61, seed 102), the evidence gate's collision
  rule and the answerless refiles of LEDGER.md findings 2-3.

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
