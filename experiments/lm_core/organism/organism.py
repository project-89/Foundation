"""
THE ORGANISM
============

This file is the organism: what it does when the world shows it a cue, how it answers, and how it learns from being
rewarded. If you read one file in this package, read this one. It leans on the others:

    body.py          what the organism is made of (oscillators, couplings, the rules couplings obey)
    dynamics.py      how the body moves in time (the equation of motion)
    substrate.py     the body in motion: one continuous trajectory that is never reset
    keys.py          how a register recognizes a cue, and how its key learns
    filing.py        the bookkeeping that keeps memories in the right registers
    measurements.py  instruments for the reports (they change nothing)


WHAT THE ORGANISM LEARNS
------------------------

The world shows the organism a CUE (a pattern of phases on its sensory units). The organism answers with an ACTION
(one of a few phase patterns, read off its mouth). The world says only whether the action was right: reward or no
reward. It never says what the right action would have been. From rewards alone, the organism has to learn a rule:
for each cue, which action.

A learned rule is stored as one memory per cue: a REGISTER (a pair of hidden oscillators) whose KEY couplings match
the cue and whose ANSWER couplings put the right action on the mouth (body.py explains these words).


FILING IN BRIEF (the full rules are in filing.py)
-------------------------------------------------

The organism keeps a few records about each register, and this file uses their words throughout:

    in use / spare     a register that has been given a memory / one still free
    presentations      how many presentations a register has accepted; with 8 or more it is MATURE (an established
                       memory). Accepted, not answered correctly: the count rises before the outcome is known.
    familiar / new     a cue is FAMILIAR if some register in use already matches it well enough (its key match,
                       keys.py, reaches that register's acceptance bar); otherwise it is NEW
    acceptance bar     for a familiar cue, the key match the winner must reach to be trusted with it: 0.401 for a
                       young register, 0.583 for a mature one. A new cue has no bar: it goes to whichever spare wins.
    evidence gate      after a wrong answer from a mature register, decides one of
                           KEEP    learn from the trial as usual
                           HOLD    undo the trial and write nothing (not enough evidence that the world changed)
                           REFILE  undo the trial and file the cue in another register (it seems not to be this one's)


ONE TRIAL, FROM START TO FINISH (learn_from_reward)
--------------------------------------------------

    1. THE GAP. The body runs freely for a moment with every sensory and hidden unit quieted. This erases whichever
       register was lit by the previous cue, so the previous memory gets no head start. Two things do the erasing.
       With the screen, every register not in the coming competition is simply set to zero (bookkeeping, dynamics.py).
       The contestants are quieted by physics: their excitability drops, AND the mouth is disconnected during the gap
       (encoding mode, below). The second part matters: with the mouth connected, the last winner's own answer feeds
       back into it and keeps it lit through the gap. Measured on 3 seeds, 18 reads (2026-10-23): as coded, the last
       winner ends the gap at amplitude 0.33 (median; never above the 0.526 switching threshold); with the mouth
       connected it ends at 1.01 and is still lit in 94% of cases.

    2. THE SEARCH. First, is the cue familiar or new (FILING IN BRIEF, above)? Then the cue is clamped onto the
       sensory units and the candidate registers COMPETE: each is driven by the cue through its key, lit registers
       inhibit each other, and after a while one register is lit far more strongly than the rest: the WINNER (in a
       trained organism, amplitude about 1.7 against about 0.1 for the others; the cue drives every register well
       past its switching threshold, so it is the inhibition that decides). During this competition the mouth is
       disconnected from the registers ("encoding mode"), so the competition is decided by keys alone.
       For a familiar cue, the winner must then pass its acceptance bar; if it fails, it is taken out of the race and
       the competition runs again, up to MAX_RESETS times. A new cue's winner, a spare, is accepted as it is.
       Which registers take part depends on `selection`:
         "screen"    the organism's computer ranks the candidates by key match and only the top `race_size` (2)
                     compete; the others are silent. A ranking computed outside the physics, but it keeps the
                     physics cheap at any size.
         "physical"  every register competes, and feedforward inhibition (dynamics.py) lets only the best match
                     light. No computed ranking; slower on a large body.

    3. THE RECALL. The cue stays on, the mouth is reconnected, and the body runs a while longer. The winner, still
       lit, pushes its answer couplings' pattern onto the mouth. At the end, the mouth is read (body.read_mouth): that
       is the organism's action.

    4. THE BEAT (only with beat=True). If what is now on the mouth, minus the action itself, looks like the cue of
       ANOTHER established memory, it is fed back into the senses and the organism takes a second step of thought on
       it. The answer then comes from the end of that second step.

    5. THE OUTCOME. The world rewards the action or not.
         rewarded      the register's couplings are changed to make this answer more likely next time
                       (equilibrium propagation, below)
         not rewarded  the register's answer couplings are weakened (the failure rule)
       Before either, the evidence gate (filing.py) may decide that a wrong answer from an established memory should
       not be written yet, or that the cue belongs to a different register altogether.


HOW THE ORGANISM CHANGES ITS COUPLINGS: EQUILIBRIUM PROPAGATION
---------------------------------------------------------------

The learning rule (Scellier and Bengio, 2017) uses only things each coupling could "see" locally. With the cue still
on, run the body twice more:

    once with the mouth nudged gently TOWARD the rewarded answer,
    once with the mouth nudged gently AWAY from it,

and measure, in each run, how strongly each pair of units swung together (their correlation, body.pair_correlations).
The difference between the two runs, divided by twice the nudge (the distance between the two nudges), says how each
coupling should change so that the body, left to itself, settles closer to the rewarded answer: closer meaning a
larger overlap between the mouth's state and the target pattern, which is exactly what the nudge pushes on. For a
body that rolls downhill on a fixed energy landscape (Hermitian couplings, inhibition held fixed: dynamics.py), this
difference is an estimate of the gradient, which becomes exact as the nudge shrinks and the averaging grows long.
Here the nudge is finite and each run gives 50 noisy samples, so each write is a noisy estimate. That is why every
coupling change keeps C Hermitian and why the inhibition is frozen during these two runs.

The change is written only into the couplings of the register that answered (its key, its answer, and the bonds
inside it). The rest of the body is left alone, so other memories are not disturbed.


A NOTE ON EXACTNESS
-------------------

This organism reproduces the v15 research code bit for bit: the same seeds give the same couplings, the same state,
the same random numbers, the same decisions (tests/test_twin.py checks this). Because of that, a few behaviours are
kept exactly as v15 had them even where a cleaner design would differ; they are marked "KEPT FROM V15" where they
occur, and LEDGER.md lists them.

Section numbers like (11.31) point into the design record, experiments/lm_core/nursery_gate_v0/v15/DESIGN.md, where
each mechanism's reasons and measurements are written up.
"""

from __future__ import annotations

import inspect
import math
from collections import Counter
from typing import NamedTuple

import numpy as np

from . import dynamics, keys
from .body import (DT, EXCITABILITY_HIDDEN, EXCITABILITY_IO, TEMP, Body, enforce_coupling_rules_on, pair_correlations,
                   random_start_state, read_mouth)
from .filing import (ACCEPT_BAR_MATURE, HOLD, KEEP, MATURE_AFTER, MATURITIES, REFILE, Filing,
                     own_cue_median_match)
from .measurements import Measurements
from .pacemaker import Pacemaker
from .substrate import Substrate

# ---------------------------------------------------------------------------------------------------------------------
# TIMING. Every phase of a trial is a fixed number of simulation steps (each step is body.DT = 0.01 time units).
# ---------------------------------------------------------------------------------------------------------------------
GAP = 100              # the quiet gap before each presentation
WINDOW = 800           # one competition, one recall, one learning run: long enough for the body to settle
RECORD = 200           # of each window, the last 200 steps are recorded (the settled part) ...
RECORD_EVERY = 4       # ... one sample every 4 steps: 50 samples per window


class Timing(NamedTuple):
    """The length of each phase of a trial, in steps (2026-10-25, DESIGN 11.63). The defaults are v15's.
        gap      the quiet gap before a competition
        race     one competition (the search's window)
        recall   the recall window (and a read on a given register)
        learn    each of the two learning runs of equilibrium propagation
        record   the recorded end of every window (must not exceed any window)
        record_every   one sample every this many steps of the recorded end
        tune     the tuning window (tuning="hebbian")"""
    gap: int = 100
    race: int = 800
    recall: int = 800
    learn: int = 800
    record: int = 200
    record_every: int = 4
    tune: int = 200


V15_TIMING = Timing()

# ---------------------------------------------------------------------------------------------------------------------
# THE GAP. During it, every sensory and hidden unit's excitability is lowered by the clear depth. Lit registers and the
# sensory units fall quiet. The mouth is left alone. Why (11.35-11.36): a register that is still lit from the previous
# cue starts the next competition far ahead (measured: a 1.33-fold advantage), so without the gap the previous winner
# tends to win again, whatever the new cue is. Depth 4 was derived in 11.36 for 16 registers, under the earlier
# inhibition law. With many registers competing (physical selection), depth 4 often left the previous winner still lit
# when the next competition opened; depth 8 always erased it (11.52 section 2). With the screen only 2 registers
# compete, and depth 4 is enough.
# ---------------------------------------------------------------------------------------------------------------------
CLEAR_DEPTH = {"screen": 4.0, "physical": 8.0}

# ---------------------------------------------------------------------------------------------------------------------
# WHY A FIXED-DEPTH GAP FAILS ON A LARGE BODY, AND THE TWO GAPS THAT DO NOT (d280, 2026-10-24).
#
# During the gap the senses and the registers are still coupled, through the keys: a register pushes the sensory
# units toward its key's phases (the Hermitian mirror of the key) and the sensory units push every register through
# its key. Linearized around quiet, a sensory pattern y and the hidden units x obey
#
#     dx/dt = -a x + K y,      dy/dt = -b y + K^H x,      a = clear_depth - EXCITABILITY_HIDDEN,  b = clear_depth - EXCITABILITY_IO
#
# with K the key block C[hidden, sensory]. Along K's top singular pair (strength s, the largest singular value) this
# is the 2x2 system [[-a, s], [s, -b]], whose slower rate is
#
#     decay = (a + b)/2 - sqrt(((a - b)/2)^2 + s^2)        and it decays only if  a * b > s^2.
#
# s grows with the body: about |key row| * (sqrt(hidden units / width) + 1), since a random key block's top singular
# value grows that way. Measured at width 64: 4.0 at 16 registers, 5.5 at 64, 11.3 at 448 (birth keys; trained keys
# 11.65). At depth 8 the decay is +3.5 and +2.1 at 16 and 64 registers, but -3.7 at 448: the gap AMPLIFIES the loop,
# and lit-only inhibition hands the growing mode to the register that was lit last. Measured on a screen-trained
# memory read with physical selection at 448 registers (d280): during the gap the previous winner's amplitude grew
# from 0.27 to 0.9, and every failed read was the first read of a new cue won by the previous cue's register (18 of
# 18; repeated reads of the same cue: 72 of 72 right). That is FeedforwardScreen's race lost before it starts.
#
# The two remedies, both broadcasts (one signal sent to every unit alike, addressed to no memory):
#   gap="decoupled"  the sensory <-> register couplings are switched off for the gap, exactly as encoding mode
#                    switches off the mouth <-> register couplings. Then every unit fades on its own at its lowered
#                    excitability, at any size (GapClearance.lean).
#   gap="spectral"   the depth is set so that the loop above decays at SPECTRAL_DECAY whatever the body's size:
#                    depth = SPECTRAL_DECAY + (EXCITABILITY_HIDDEN + EXCITABILITY_IO)/2
#                            + sqrt(((EXCITABILITY_IO - EXCITABILITY_HIDDEN)/2)^2 + s^2)
#                    (never shallower than clear_depth). s is measured from the couplings of the registers simulated.
# gap="as_built" (the default) keeps v15's gap. gap_every_competition=True also runs the gap before each
# re-competition of a search (by default only the first competition of a search has one).
#
# SPECTRAL_DECAY = 4: a lit register (amplitude about 1.8) fades by e^-4 over the gap's 100 steps (one time unit),
# to about 0.03, the size of the thermal noise floor.
# ---------------------------------------------------------------------------------------------------------------------
GAP_MODES = ("as_built", "decoupled", "spectral")
SPECTRAL_DECAY = 4.0

# ---------------------------------------------------------------------------------------------------------------------
# THE ENCODING FEEDBACK GATE (d281 probe, 2026-10-24). With the gap fixed, physical selection at 448 registers still
# failed on 96 cues: as memories accumulated, more and more registers lit in the same race (1.0 -> 11 by trial 400).
# The senses' free sites (the third of them the cue does not clamp) are pushed by every register's mirror coupling, so
# they echo a mixture of keys; every register then matches that echo (in-use registers above the feedforward floor:
# 10 -> 89 of 105), keys learned from the echo take up its shared part, and the echo grows. The same supercritical
# sensory <-> register loop as in the gap, inside the race, fed by learning.
# encoding_feedback < 1 scales down the register -> sensory half of the coupling while registers compete (encoding
# mode), and leaves the sensory -> register half alone: in Hasselmo's account acetylcholine suppresses feedback and
# recurrent transmission during encoding while sparing afferent input (11.28 already uses it for the mouth). The
# recall and learning windows keep the full, symmetric coupling.
# ---------------------------------------------------------------------------------------------------------------------

# ---------------------------------------------------------------------------------------------------------------------
# THE SEARCH.
# ---------------------------------------------------------------------------------------------------------------------
RACE_SIZE = 2          # selection="screen": registers per competition (11.53)
MAX_RESETS = 8         # rejected winners a search may pass over before giving up
SEARCH_QUENCH = 4.0    # selection="physical": excitability taken from a rejected winner, so it cannot win again
BRANCH_QUENCH = 10.0   # selection="physical": excitability taken from the registers on the wrong side of
#                        "familiar or new" (in use, or spare), so they cannot win this search at all (11.30)
FEEDFORWARD_GAIN = 0.6     # selection="physical": feedforward inhibition's gain and floor (dynamics.py). Chosen on
FEEDFORWARD_FLOOR = 0.2    # a grid of gains and floors on development seeds (11.58, experiment d277b)

# ENCODING MODE: during a competition the mouth <-> register couplings are multiplied by this (0: disconnected). Why
# (11.28): if the mouth stayed connected, whatever answer is on the mouth would feed back into the registers whose
# answer couplings match it, and the register holding the CURRENT answer would be helped to win, whatever the cue.
# Disconnecting the mouth makes the competition a question about the cue alone. Brains appear to do the same:
# acetylcholine turns down feedback pathways while new input is being encoded (Hasselmo).
ENCODING_SCALE = 0.0

# ---------------------------------------------------------------------------------------------------------------------
# THE BEAT. The re-entering pattern drives each sensory unit with strength RELAY_GAIN x its size at that unit (the
# residual's entries are between 0 and 2 in size, so 0 to 16; compare the cue clamp, 6 on every unit; 11.46-11.49).
# ---------------------------------------------------------------------------------------------------------------------
RELAY_GAIN = 8.0

# ---------------------------------------------------------------------------------------------------------------------
# LEARNING.
# ---------------------------------------------------------------------------------------------------------------------
LEARNING_RATE = 0.05        # the size of one equilibrium-propagation write
NUDGE = 1.0                 # how hard the mouth is nudged toward / away from the answer in the two learning runs
#                             (the default; Organism(nudge=...) sets it per organism). Each mouth unit feels
#                             NUDGE / width, so at 1.0 the nudge pins its phase only weakly (kappa = F r / T about 0.3):
#                             the two runs then differ mostly by thermal noise, which the write divides by 2 NUDGE.
#                             Measured (DESIGN 11.83): the write's noise falls as 1 / NUDGE while its signal along the
#                             target holds (0.42 -> 0.36 from 1 to 8), so at 1.0 a write is about 12x more noise than signal.
RATE_AFTER_FAILURE = 0.7    # a write that follows a failed trial is made at 0.7 of the rate (supervised teaching
#                             only: reward-only learning writes after successes only)
ANSWER_WEAKENING = 0.5      # the failure rule: a wrong register's answer couplings are cut by half

# ---------------------------------------------------------------------------------------------------------------------
# HOW A KEY GETS ITS CONTENT: `tuning` (2026-10-24; keys.py, THE HEBBIAN TRACE, has the law and its derivation).
#   "computed"        v15: after acceptance, the organism's computer records the competition's correlations and writes
#                     their running average into the key (keys.update_key).
#   "hebbian"         the key learns by physics. After acceptance the cue stays on for a TUNING WINDOW of TUNE steps,
#                     under exactly the competition's conditions (mouth disconnected, the encoding feedback gate, the
#                     search's quench), with plasticity switched on: every lit register's key couplings accumulate
#                     the Hebbian trace (dynamics.py) and the key is the trace's direction. Plasticity is a broadcast,
#                     addressed to no register; the lit test decides who learns. Nothing is recorded or written by
#                     the computer.
#   "hebbian_always"  the same law, but plasticity is on during every learning competition (not the gap), and there is
#                     no tuning window: whoever is lit learns, including a winner the search then rejects.
# The trace's size per hidden unit is body.key_weight. A newborn key starts with the size of its own length, so the
# first tuning window (a trace of size about TRACE_RATE x 1.3 x 14 x 2 = 140 at width 64) all but replaces it.
# ---------------------------------------------------------------------------------------------------------------------
TUNINGS = ("computed", "hebbian", "hebbian_always")

# ---------------------------------------------------------------------------------------------------------------------
# FAMILIAR OR NEW: `familiarity` (2026-10-25, DESIGN 11.64; physical selection only).
#   "computed"  v15: before the race, the computer checks EVERY register in use ("does any key match this cue up to
#               its acceptance bar?"); familiar: the spares are quenched; new: the registers in use are quenched; then
#               the race, the acceptance test, and up to MAX_RESETS re-races, each quenching the rejected winner.
#   "race"      the race asks the question. One race among all registers (nothing quenched but excluded ones); the
#               winner is the register the cue drives hardest. Familiar iff the winner is in use and passes its own
#               acceptance bar: then it is accepted. Otherwise the cue is new: if the winner is a spare it is accepted
#               as the cue's new home; if it is a register in use that falls short of its bar, a NOVELTY broadcast
#               quenches the registers in use and one more race among the spares picks the home. No scan of the
#               registers, no reset loop. Still computed: the winner's key match against its bar, and the novelty
#               quench addressed to the registers in use (with Hebbian keys, the registers whose trace has grown).
# `maturity` ("count" | "trace", filing.py) says whether a register's maturity comes from its presentation count or
# from its Hebbian trace's size.
# ---------------------------------------------------------------------------------------------------------------------
FAMILIARITIES = ("computed", "race")

# ---------------------------------------------------------------------------------------------------------------------
# WHERE THE ANSWER IS WRITTEN: `write_target` (2026-10-25, DESIGN 11.65; plan 2b, "learning follows activity").
#   "routed"  v15: the learning write (equilibrium propagation) and the failure rule act on the register the search
#             routed the cue to (current_register), an address the computer keeps.
#   "lit"     they act on every register that is LIT when they run (power above LIT_THRESHOLD, the test lateral
#             inhibition and the Hebbian trace use): the write follows the activity, with no address. Whether to
#             write at all (reward, the evidence gate's KEEP / HOLD / REFILE) is unchanged.
# ---------------------------------------------------------------------------------------------------------------------
WRITE_TARGETS = ("routed", "lit")

# ---------------------------------------------------------------------------------------------------------------------
# THE QUIET MOUTH: `mouth_gap` (2026-10-25, DESIGN 11.67). In v15 nothing quiets the mouth: it keeps swinging with the
# last answer's pattern, so every recall starts from the previous trial's answer and the new answer must turn each mouth
# unit around (Adler, AdlerRelaxation.lean; up to 680 steps for a unit half a turn off). And when a register's answer
# has been weakened (the failure rule), the mouth barely moves from where it was: the organism repeats its last action
# instead of trying another, which is why revision stalls (d286 trace, 11.66).
#   "off"       v15.
#   "gap"       the gap lowers the mouth's excitability by the gap's depth too (one broadcast to every unit): the mouth
#               fades with the rest; during the race (mouth disconnected) it regrows from noise at a random phase.
#   "gap_race"  also during the race: the recall then starts with the mouth near zero, so a strong answer sets each
#               unit's phase as the unit grows (no turning around), and a weak answer leaves the phase to the noise:
#               an untried action gets tried.
# ---------------------------------------------------------------------------------------------------------------------
MOUTH_GAPS = ("off", "gap", "gap_race")

# ---------------------------------------------------------------------------------------------------------------------
# THE FAILURE RULE'S SIZE: `failure_rule` (2026-10-25, DESIGN 11.68).
#   "halve"            v15: a wrong answer's couplings are cut by ANSWER_WEAKENING (half) on every learned failure.
#   "clear_when_open"  the same, except on the trial where a mature register's evidence gate OPENS (the CUSUM has
#                      decided the world changed): then the answer is removed altogether, so that the mouth is left to
#                      the noise and other actions get tried. A halved answer still decides the read for several
#                      halvings (pooled over 64 mouth units, a phase spread of kappa = D r / T near 1 still points at
#                      the old action), which is why revision stalls (11.67).
# ---------------------------------------------------------------------------------------------------------------------
FAILURE_RULES = ("halve", "clear_when_open")
# `failure_write`: what a wrong answer's write removes (DESIGN 11.77).
#   "whole"        the register's whole answer is cut (the v15 rule)
#   "directional"  only the part of the answer that points at the action actually produced is cut: A <- A - cut c (c^H A),
#                  c the produced action's pattern (unit norm). The first-order form of a Hebbian write with the reward's
#                  sign flipped. A failure caused by another memory's leak leaves a weak right answer untouched
#                  (AnswerBalance.lean: dirCut_spares_orthogonal); a register's own wrong answer is cut as before
#   "reafferent"   (11.86) the same cut, MEASURED in the body instead of computed from C: a short window replays the act
#                  (the mouth held on the produced pattern by a strong drive, the cue still on), and each answer coupling
#                  A_kr changes by -cut <w_k conj(h_r)> / <|w|^2>, w_k the mouth unit's state, |w|^2 the mouth's total
#                  power and h_r the field register unit r receives from the mouth (sum_j C_rj w_j). With the mouth on
#                  w = a e^(i phi) c (c unit norm), h_r = a e^(i phi) conj(c^H A)_r, so the product over the power is
#                  c_k (c^H A)_r: the directional cut, whatever the mouth's global phase. A local anti-Hebbian rule between a coupling's two ends (the mouth unit's state,
#                  the register unit's input field), gated by the failure broadcast: the same class as the learning
#                  write's correlations (equilibrium propagation).
FAILURE_WRITES = ("whole", "directional", "reafferent")
REPLAY_DRIVE = 6.0          # the replay window's drive on each mouth unit (as the cue clamp on the senses)
COLLISION_TESTS = ("median", "accept")
GATE_RULES = ("cusum", "open_until_success")     # the evidence gate's opening rule (filing.py; DESIGN 11.70)

# ---------------------------------------------------------------------------------------------------------------------
# THE EVIDENCE GATE AS PHYSICS: `evidence` (2026-10-25, DESIGN 11.74; ConfidenceGate.lean).
#   "cusum"     v15: the computed evidence gate (filing.evidence_gate): HOLD (undo the trial), REFILE, or KEEP.
#   "physical"  two slow variables per register replace it, updated on every trial the register answers:
#       confidence  c' = (1 - CONF_RATE) c + CONF_RATE r          (r = 1 rewarded, 0 not): a leaky average of rewards
#       surprise    s' = SURPRISE_LEAK s + c  on a failure;  s' = 0  on a reward
#     A failure weakens the register's answer by the fraction FAILURE_CUT (1 - c): protection graded by confidence.
#     When s' reaches SURPRISE_THRESHOLD the gate OPENS: the answer is cleared and c, s are set to 0, so the register
#     relearns as new. Nothing is undone and nothing is refiled. The gate's three jobs (protect a proven memory,
#     detect a change, never block an unproven register) and their proofs are in ConfidenceGate.lean: with these
#     constants a register of confidence >= 0.80 opens after two failures in a row and never after one, and a register
#     of confidence <= 0.708 never opens (it keeps learning, halving its answer on failures like a young register).
# ---------------------------------------------------------------------------------------------------------------------
EVIDENCE_MODES = ("cusum", "physical")
CONF_RATE = 0.3
SURPRISE_LEAK = 0.8
SURPRISE_THRESHOLD = 1.2
FAILURE_CUT = 0.5
# `protect` (evidence="physical"): how confidence protects the answer from the failure write (DESIGN 11.74-11.75).
#   "graded"  the cut is FAILURE_CUT (1 - c): protection in proportion to confidence (11.74; traps weak right answers)
#   "chance"  the cut is FAILURE_CUT while c < PROTECT_ABOVE and 0 above it: a register doing better than chance keeps
#             its whole answer, so a right but weak answer can grow (AnswerBalance.lean: a cut answer has a ceiling, a
#             protected one grows); a wrong answer, rewarded only by exploration, stays below and is cut
PROTECTS = ("graded", "chance")
PROTECT_ABOVE = 0.4             # 1.6 x chance with 4 actions
# ---------------------------------------------------------------------------------------------------------------------
# THE SLOW UNITS' ADDRESS AND THE SPLIT'S CLOCK (2026-10-27, DESIGN 11.103; the stage-closure rule, 11.102).
#   `evidence_address` "routed" (11.74): the confidence and surprise of the register the computer routed the trial to
#       move. "lit": every slot LIT when the outcome arrives (power above LIT_THRESHOLD, the test inhibition uses) moves,
#       and no other. Confidence and surprise are then two slow units of the slot, reached through a lit-gated channel
#       and driven by the outcome broadcast r (1 reward, 0 failure) for one unit of channel time:
#           dc/dt = a (r - c);   on a failure ds/dt = beta c - lam s;   on a reward ds/dt = -LAM_R s
#       a = -ln(1 - CONF_RATE), lam = -ln SURPRISE_LEAK, beta = (lam - a) / (e^-a - e^-lam) = 1.3353, LAM_R large.
#       Over the window this linear system's exact solution is the law above, digit for digit: c' = (1 - CONF_RATE) c
#       + CONF_RATE r; on a failure s' = SURPRISE_LEAK s + c (c the value before the window: beta absorbs c's decay
#       during it); on a reward s' = e^-LAM_R s, 0 in the fast-discharge limit. The organism integrates it in closed form
#       (exact), so the proven gate (ConfidenceGate, ConfidenceSurpriseGate) holds unchanged; only the address moves
#       from the computer's routing to the slot's own activity.
#       "lit_routed" (11.173): as "lit", and the routed register too when it is not lit when the outcome arrives: the
#       register whose answer the mouth gave always takes its outcome. 11.172's observe3, DEPTH 16 seed 105's dip path:
#       under "lit" the young home's outcome missed it in 59 of 81 failures and reached the fillers' homes lit at the end
#       of the recall instead, so its confidence, answer and row never learned that it fails there.
#       "race" (11.174): as "lit", but the slots lit when the RACE ended (the eligibility tag's state, before the
#       recall): the decision's participants, not the registers the mouth's answer lights during the recall through the
#       mutual couplings (11.173's observe4: under "lit" about one filler home per target presentation takes the outcome,
#       at wins and losses alike, and the answering register is missing at 59% of failures). Needs context_learning
#       "eligibility" (else the slots lit now).
#   `split_recency` "clock" (11.98): a split needs a reward within SPLIT_RECENT trials (a trial counter per memory, kept
#       by the computer). "unit": a REWARD TRACE per slot, set to 1 when the slot is lit at a reward (a strong strike
#       through the same channel) and leaking in the trajectory's time with RECENCY_TAU (SPLIT_RECENT presentations); a
#       split needs it above RECENCY_BAR = e^-1, the trace of a reward one time constant ago.
#   `split_records` True (11.98): a split also needs cos(S - M, F - M) below context_split_bar, from three outcome
#       records per memory (computed). False: no records test; a split is a surprise crossing of a recently rewarded
#       memory (calibration 4, 11.98: what told R5 from the context world was the recency, not the cosine).
# ---------------------------------------------------------------------------------------------------------------------
EVIDENCE_ADDRESSES = ("routed", "lit", "lit_routed", "race")
LIT_ADDRESSES = ("lit", "lit_routed", "race")     # the addresses that reach slots by their own activity
SPLIT_RECENCIES = ("clock", "unit")
# THE CONTEXT COUPLINGS' OWN LENGTH AS THEIR CONSISTENCY: `context_rule` (2026-10-27, DESIGN 11.104).
#   "normalized" (11.97-11.100): every context write is followed by rescaling each row to the context length, and the
#       drive is then scaled by a computed gain, |S|^p bias-corrected by a count of rewards (`context_consistency`).
#   "leaky": the rows are a LEAKY reward-gated trace with no rescaling. A memory is born into its context with a full
#       imprint (each lit unit's phase x the tag at unit length, times the context length); each rewarded write keeps
#       `context_leak` (CONTEXT_LEAK) of the row and adds the rest of a new imprint; failure depression subtracts
#       (1 - context_leak) d c of one, held at the context length (saturation). Consistent contexts keep the row at
#       full length; varied ones average out and shorten it, so the drive itself carries the consistency (power 1) and
#       no gain, record or count is read.
CONTEXT_RULES = ("normalized", "leaky")
CONTEXT_LEAK = 0.7
# CONTEXT AS A GAIN: `context_mode` (2026-10-27, DESIGN 11.106; ContextGain.lean, ContextCapacity.lean).
#   "drive" (11.97-11.105): the context ADDS a drive to a slot's units, so a slot whose context fits strongly can win
#       the race for a cue it does not recognize (d325, seed 370: Q answered by X's and Y's memories), and the
#       cross-talk grows with the number of memories that share a context.
#   "gain": the context SCALES what each slot hears from the senses. At a cue's onset each bell's envelope is read
#       relative to its slow average amplitude (adaptation, CONTEXT_ADAPT presentations) through its loss channel,
#       normalized by the whole envelope (a divisive gain): the context a. Each slot has one real row W (unit length
#       at most, its own bells excluded); its key's input is multiplied by 1 + g (W.a - u), u the slot's usual match
#       (below), held within [1 - g, 1 + g] (saturation), for the presentation (the eligibility hold; not in tuning
#       windows). With g = context_gain < 1 the gain stays positive: no cue input, no drive, so the context never
#       lights a memory alone. In its usual context a memory hears the cue at about full strength; a memory with a
#       consistent context (u near 1) in a foreign one hears it at about 1 - g; a memory whose contexts are blended (a
#       Gate cue: u small) hears it at about 1 whatever comes before; a newborn (u = 0) is lifted in its birth context.
#       (A first version shifted excitability instead, bounded by 1/5: ContextGain.lean's safe range. A smoke test
#       showed why that is not enough: a memory the cue drives hard stays lit below the fold, so a 0.15 shift could not
#       stop the failing memory from winning the recruitment race; 6 of 6 recruitments went back to it.) Learning, for the slots lit at the outcome: born with a full imprint (W = a,
#       own bells zeroed, unit length); on a reward W keeps CONTEXT_LEAK and takes the rest of a new imprint, and the
#       slot's usual match u (a slow unit) moves USUAL_MATCH_RATE toward this trial's W.a; on a failure depression
#       subtracts (1 - CONTEXT_LEAK) d c of an imprint; |W| <= 1 (saturation). No drive is added (context length 0).
#       RECRUITMENT replaces the split: a failure whose match falls mismatch_bar or more below the slot's usual is a
#       foreign context (ContextCapacity.bar_exact). The race runs again with the failing slot left out (the same
#       familiar-or-new race as any learning search, stage 1's): a memory the context fits, lifted by its gain, wins
#       and is accepted as familiar; if none does, the novelty broadcast seats a spare, born into this context. (A
#       first version quenched every memory in use instead: a quench that lets a spare light buries the fitting
#       sibling too, and under a weaker one nothing lit and the failing memory kept the largest amplitude.) No
#       confidence is waited for (CrossingScaling.lean), no record, no count.
CONTEXT_MODES = ("drive", "gain")
# `gain_rule` (context_mode "gain"; d326, DESIGN 11.106-11.107):
#   "usual" (11.106): gain 1 + g (W.a - u), u the slot's usual match on rewarded trials; recruitment when
#       u - W.a >= mismatch_bar. d326: a recruited sibling has u = 0 until rewarded, so in a foreign context it hears its
#       cue at about full strength, beats the spares in the recruitment race and takes the trial (recruitments went
#       mostly to existing memories; K = 4 and 8 fell below the crossing organism).
#   "distance" (11.107): gain 1 - g (|W| - W.a): the distance between the slot's row and the context now, scaled by the
#       row's own strength (its synapses' size, from birth). In its own context a memory hears its cue at about full
#       strength, in a foreign one at about 1 - g|W|; a memory with blended contexts (a short row) at about 1 whatever
#       comes before. Recruitment when |W| - W.a >= mismatch_bar: a short (blended) row can never reach the bar.
GAIN_RULES = ("usual", "distance", "bar")
# "bar" (11.117, THE FOLD): the gain reads the row's match r = W.a against a bar theta (`gain_bar`), in three zones:
#   r >= theta, the slot OWNS this context: lifted toward 1 + g+ (reached at r = 1); r <= -theta, the context is
#   FOREIGN (the slot has failed here): lowered toward 1 - g (reached at r = -1); in between, UNKNOWN: the neutral gain
#   n (`gain_neutral`). SiblingFold.lean: same-key siblings light iff gain > bar / D, about 1.01 for the organism
#   (organism_ceiling), so the distance rule's context-free level (gain 1, for every short or blended row) sits at the
#   ceiling and every such sibling co-lights; n must sit below it. A row that sums a group of contexts reads high in
#   all of them (fold_owner), which the distance rule penalizes (distance_penalizes_fold). With failure_home, a slot's
#   home is h = (r + theta) / (2 theta) clipped to [0, 1].
#   `gain_ramp` w (11.118): the lift and the drop reach full over r in [theta, theta + w] and [-theta - w, -theta];
#   None: w = 1 - theta (as built, full at r = +-1). With a narrow ramp one delta write is enough to move a slot to the
#   floor or the lift (one write moves the next reading's r by about eta x the same-context overlap, 0.25).
# The third version (11.108, after d327's geometry diagnostic; options of the "distance" rule):
#   `gain_dead` d0: no suppression below a distance d0, then gain 1 - g (distance - d0) / (1 - d0) (clipped at 1 - g),
#       so the ordinary noise of a memory's own context (distance <= 0.44 at 95% in d327's settled geometry) does not
#       weaken the right memory;
#   `imprint` "all" (11.106-11.107): every newborn is born into its context with a full imprint; "recruited": only a
#       memory born by RECRUITMENT (or, with gain_split "crossing", by a SPLIT) is (it was born because this context is
#       foreign to its cue's memory); a memory born
#       for a new cue starts with no row and acquires one from where it is rewarded, so a memory whose contexts are
#       blended keeps a short row and stays context-free (d327: full imprints gated every memory and broke the chain);
#   a row's distance is at most 2|W|, so rows shorter than mismatch_bar / 2 can never recruit: with leak k a blended
#       row settles near sqrt((1 - k)/(1 + k)) of full length (0.29 at k = 0.85), below a bar of 0.8's half.
# `gain_split` (context_mode "gain"; 11.109, the hybrid that closes stage 2 at its own scale):
#   "recruit" (11.106-11.108): a failure in a foreign context (the row's mismatch at the bar) recruits; no crossing split.
#   "crossing": no recruitment; the crossing split of the drive mode (a surprise crossing while the reward trace is
#       fresh) files the cue anew, and the newborn is born into the split's context (under imprint "recruited" too: it
#       was born because this context is foreign to its parent). The context still acts only as a gain on the cue's
#       input, so a memory that does not recognize a cue cannot win it through its context (d325, seed 370).
#   "sibling" (11.118, THE SIBLING SEARCH; gain_rule "bar" only): the crossing split as above, and one more rule. A slot
#       SURE of its answer (confidence before the trial at least `sure_line`, by default PROTECT_ABOVE, the line that
#       already protects its answer) that fails in a context its row has NOT PROVEN (r = W.a below gain_bar) does not
#       count the failure as its own: its confidence, surprise and answer are untouched, and only its row learns the
#       failure (row_rule "delta": r moves toward -1, so the gain there falls toward the floor). If that slot answered (the routed
#       register), the race runs again with it left out (the recruitment race): a sibling the context does not exclude
#       wins and takes the trial, or, if none lights, a spare wins and is born into this context. A slot still unsure
#       of its answer revises as before wherever it fails. d345c (HomeDilution.lean): with the distance home, a memory
#       spread over seven or more contexts counted every foreign failure as home and revised its answer, so the
#       memories stayed generalists at K = 32. Here a memory widens only where it is rewarded, and the fold is siblings
#       winning in the contexts of their class, with no merge.
GAIN_SPLITS = ("recruit", "crossing", "sibling")
# `sibling_bar` (11.175; None as built: gain_bar): THE SIBLING SEARCH'S VIGILANCE. A sure slot's failure starts a sibling
#   search when its row's onset match is below this bar. As built the bar is gain_bar (+0.15): "the row has not proven
#   this context", true of every context while the rows cannot yet read them, so at low signal every failure of a sure
#   slot splits (32 back: 17-22 target homes from scratch against the curriculum's 10, 11.170-11.171; 16 back with the
#   answering register charged: 11,654 sibling failures until the pool filled, 11.173). A bar below zero (-gain_bar)
#   asks that the row has DISPROVEN the context (failures there have driven it negative) before a new home is made: the
#   vigilance of an adaptive-resonance category, lowered.
# `row_rule` (context_mode "gain"; 11.110, stage 2 at scale, way (b)):
#   "rewarded" (11.106-11.109): the row takes a leaky imprint on a reward; a failure subtracts (1 - leak) d c of one
#       (the depression, scaled by the confidence before the trial).
#   "contrastive": a failure writes with the same weight as a reward and the opposite sign, whatever the confidence:
#       W <- leak W + (1 - leak) r a, r = +1 on a reward, -1 on a failure. The row then points toward the contexts where
#       the memory's answer works and away from those where it fails from its first trials. With the context read
#       relative to the bells' slow averages (contexts average to about zero), a memory that fails everywhere (a changed
#       rule) keeps a short row, and one right in some contexts and wrong in others grows a row toward the first.
ROW_RULES = ("rewarded", "contrastive", "delta")
# "delta" (11.117, the fold's row): a reward moves the row's match in this context toward +1, a failure toward -1:
#   W <- W + eta (target - W.a) a, eta = `row_rate`, no length cap. The row of a memory rewarded in a group of contexts
#   and failing elsewhere becomes a separator (the least-mean-squares rule on the bank's readings): about +1 in its
#   group, -1 where it fails, 0 where it has not been. Every failure writes (as "contrastive"), whatever the confidence.
# `row_fail` (11.118; row_rule "contrastive" or "delta"): which failures write the row. "all" (as built): every failure
#   of every slot in the outcome address. "sure": only a slot sure of its answer (confidence before the trial at least
#   sure_line): an unsure slot's failure is about its answer, not about the context, so its row keeps the context as
#   it was (d346 smoke: with "all", a context cue's memory still learning its answer marked each context it failed in
#   as foreign, spares won those contexts, and the 32 context cues held 92 memories).
#   "sure_place" (11.169): as "sure", and an unsure slot's failure still writes its row, scaled by recognition, where the
#   onset reading is a judged family mate's usual place (the place prototypes of `place_judge`, kept here on the trial
#   winner's successes whether or not place_judge acts): a failure at another home's place is about the context, not
#   the answer. 11.164's DEPTH 16 seed 105 dip: a young home for target 8 kept winning trials at the place of the home
#   it displaced, failing there, and never gave them back, because "sure" leaves an unsure slot's row as it was.
#   Needs context_mode "gain".
#   "place" (11.172): as "sure", and EVERY failure the built rules leave unwritten (an unsure slot's, or with
#   sibling_recency a sure slot's without a recent reward) writes the row, scaled by recognition, where the onset
#   reading is a judged family mate's usual place. 11.170 (d), the dip path observed: of register 43's 81 failures on
#   target 8 from trial 5,400, 12 were unsure at another home's place (recognition 1.00), 1 was written as built, and 68
#   reached no write (sure, no recent reward). Written failures are as built. Needs context_mode "gain".
ROW_FAILS = ("all", "sure", "sure_place", "place")
# `row_tie` (11.171; None as built): DEPTH-INVARIANT ROWS. "slow": the rows hear each register's slow bells (the rates
#   from 1/9 down) as one input, their pooled readings summed, in the place of the first slow band (the other slow
#   bands' places read zero); the two fast bands stay apart (the immediate past, which keeps each slot's row its own,
#   11.155 (b)). "all": every band summed. A context's echo moves one band slower per tripling of its age
#   (BellTransport, 11.161), so a row with one weight per (register, band) learned at one depth reads a band that is
#   quiet at another; one weight per register hears the register's lingering ring at any age (a dendrite summing a
#   register's bells). 11.166's trace: at 32 back the bells carry the context (0.96) while the target homes' rows match
#   the reading at +0.30 and other homes' rows at +1.6. Needs a bank.
ROW_TIES = (None, "slow", "all")
WRITE_GATES = (None, "successor", "successor_distinct", "bells")
PLACE_JUDGES = (None, "answer", "all", "relative")
FAILURE_CREDITS = (None, "winner", "race")
PLACE_MARGIN = 0.10       # place_judge "relative" (11.160): how much better another answerer's place must match
PLACE_RATE = 0.1          # `place_judge` (11.156): the place prototype's and usual cosine's step per success
PLACE_MIN = 8             # ... successes before a slot is judged (and can recognize a place)
PLACE_SD_FLOOR = 0.05     # ... the smallest spread of the usual cosine it divides by
# `sibling_recency` (11.119; needs split_recency "unit"): a sure slot's failure is about the CONTEXT only while its
#   reward trace is still recent (the split's recency guard of 11.103: above e^-1, the trace of a reward one time
#   constant ago). Then it may count as a sibling failure and may write its row. Without a recent reward the failure is
#   the slot's OWN (the rule changed): its slow units take it as before (revision), and its row is left as it was.
#   d346's trace of the Gate's R5: none of 40 revision-phase sibling failures had a recent reward, 28 of 34 learning-
#   phase ones did. False (as built): the sibling search and the row ignore the reward trace.
# `awaken` (11.120; context_mode "gain"; SCAFFOLD for a feasibility test, not physics yet): before each onset read,
#   every slot whose row matches the bells ringing now (W.a above `awaken_bar`, default gain_bar) strikes its OWN bells,
#   a fraction awaken x (W.a - bar) / (1 - bar) of a lit slot's strike (AWAKEN_STRIKE of the way to the ceiling, each
#   bell keeping its phase). The owners of a context then ring into that context's reading, so contexts where the same
#   memories answer come to read alike (the class as a chord shared by the cues; sympathetic awakening, reinstatement).
#   The physical form: the row as a drive on the slot during the bells' ringing, the lit-gated channel doing the strike.
#   0 (as built): nothing is struck.
AWAKEN_STRIKE = 0.25        # a lit slot's strike moves its bells about this far toward the ceiling (BANK_CHANNEL)
# `class_chord` s (11.121; context_mode "gain"; an ORACLE SCAFFOLD for a sufficiency test, never a mechanism): the reading
#   gains CLASS_CHORD_N extra coordinates, s on the class the harness names in `oracle_class` (None: all 0), and is
#   renormalized, so the chord holds s^2 / (1 + s^2) of the reading's power. Every row has these coordinates too and
#   learns on them by its own rule. It asks: if contexts of a class shared a perfect chord, would the rows, gains and
#   race carry one cue's classes to another (SharedContextSpan.chord_share_transfer)? 0 (as built): no chord.
CLASS_CHORD_N = 4
# `readiness_echo` b (11.122; context_mode "gain", gain_rule "bar"): A LEARNED SHARED STATE, the cheapest one. At every
#   onset each slot's READINESS is its confidence times its lift on the raw reading (clip((W.a - bar) / ramp, 0, 1),
#   the bank's and any chord's coordinates only): how sure it is of its answer and how proven it is HERE. The reading
#   gains one coordinate per slot, b x readiness, and is renormalized; every row has these coordinates (its own one
#   zeroed, as its own bells) and learns on them by its own rule. A cue whose memories have folded (one per class) then
#   rings its class into every other cue's reading: target B's class memory, trained where A's class memory was ready,
#   reads A's readiness in a context B has never seen. The echo is computed from the raw reading and never written into
#   the bank, so it cannot feed back on itself (awaken's collapse). Physics: a slot's readiness is its sub-threshold
#   rise under its own row as a drive; other slots read it through slot-to-slot couplings (here computed: a scaffold of
#   that dynamics). 0 (as built): no echo.
# `claim_bells` k (11.123; context_mode "gain", gain_rule "bar"; not with class_chord, readiness_echo or awaken): THE ECHO
#   AS PHYSICS. Each slot has one more bell, its CLAIM bell: a fast linear oscillator (rate CLAIM_RATE per presentation,
#   decaying in closed form between strikes, as the active-set simulation treats quiet bells), never struck by
#   lighting. At the END of every presentation the bank's bells are read afresh, and each slot's claim bell is struck
#   through a second gate of conductance k x confidence x lift (lift = clip((W.a - bar) / ramp, 0, 1) on that reading,
#   the row's bank part): the strike moves it 1 - exp(-k conf lift) of the way to the ceiling. At every onset the claim
#   bells join the reading like any bell (relative to their own slow average, at their rate's read weight), and every
#   row reads them (its own zeroed) and learns on them by its own rule. A context cue thus makes the memories that own
#   its context (A's class memory) strike their claim bells before the target arrives, and the target's rows read the
#   class from them. Physics: a linear oscillator struck through a gate set by the slot's own confidence unit and its
#   own row's drive; all local. 0 (as built): no claim bells.
# `claim_center` (11.125's repair; claim_bells only): "slot" (as built): each claim bell is read relative to its own slow
#   average. "population": also relative to the mean claim deviation of the slots IN USE at that read (the in-use flag is
#   each slot's own key trace; unused slots have no claims to inhibit), one global inhibition proportional to the total
#   claim activity (a broadcast), so a chord common to every memory's claims cancels and only
#   claims SPECIFIC to the current context stay in the reading (11.98's common-chord repair, in the claim channel;
#   d353's trace: in the Gate's world every memory read as proven through the common claim chord).
CLAIM_CENTERS = ("slot", "population")
CLAIM_RATE = 3.0            # per presentation: a claim made at the end of one presentation is e^-3 of itself a
#                             presentation later, so the previous pair's claims barely reach the next read
# `recruit_exclude` (d358; gain_split "sibling" only): "none" (as built): the recruitment race leaves out the failing
#   slot only, so a sibling whose row has marked this context foreign still races at its held gain (FS4's floor
#   1 - g = 0.6), beats the spares on its key and takes the trial. d358's trace (the transfer world, FS4R, three seeds):
#   in every dead class the sibling search fired about 100 times and recruited an existing sibling every time; no spare
#   was born, so the class never got a memory (SiblingSearch.lean's ideal assumes "the marked sibling no longer answers
#   there"). "marked": during a recruitment race each slot's excitability falls by BRANCH_QUENCH x its drop (the bar
#   rule's drop = clip((-W.a - bar) / ramp, 0, 1) at this cue's onset), so a sibling marked foreign here sits the race
#   out and, once every sibling has failed here, a spare is born into the context. In a world whose readings never
#   repeat (the Gate's), no row stays marked from one reading to the next, and the option does nothing. Physics: the
#   race's own quench, applied to each slot by its own row's output while the recruitment broadcast lasts; local.
RECRUIT_EXCLUDES = ("none", "marked")
# `family_credit` (11.181; None as built; context_mode "gain", evidence "physical"): THE FAMILY LEARNS FROM EVERY OUTCOME.
#   As built a row is written only on the trials its slot is in the outcome's address (lit), so at 32 back a target
#   home's row hears one in six to nine of its target's trials, and the family's top row is a right-class home only
#   0.54-0.61 of the time from scratch (11.180). "answer": every other slot of the cue's family (in use, its key at or
#   above its acceptance bar for this cue) that is sure of its answer (confidence at least sure_line) learns its row
#   from this outcome by whether its OWN answer would have been right. Its answer's agreement with the produced action
#   is the produced action's share of its answer couplings' power over the four action codes (orthogonal), the power
#   the mouth, holding the produced action, sends back into it: same answer (share at least 1/2) -> toward +1 on a
#   reward and -1 on a failure; another answer -> toward -1 on a reward (only one action is right), unwritten on a
#   failure (one of the others is right). The outcome's address is written as built. Physics: a three-factor rule:
#   the cue's drive (the key) and the mouth's back-drive (the answer) meet at the slot, and the broadcast outcome sets
#   the sign of the row's change on the onset reading it holds (11.160's "contribution" eligibility, extended to the
#   whole family; 11.143's offline "oracle teacher", reward-only).
FAMILY_CREDITS = (None, "answer")
# `recruit_guard` (11.181; None as built; gain_split "sibling"): SEARCH THE FAMILY BEFORE A NEW HOME. "family": the
#   sibling search's recruitment race is run among the cue's viable family only (in use, key at or above its bar, not
#   the failing slot, its row not marking this context: drop 0 at the onset); spares and other cues' slots sit it out
#   (BRANCH_QUENCH). Only when no sibling is viable is a spare raced for (every slot in use quenched as in the split's
#   race of spares, SPLIT_QUENCH x BRANCH_QUENCH). A winner outside those allowed takes nothing (counted: guard_unlit; at
#   BRANCH_QUENCH alone a quenched sibling out-shone unlit spares in 5 of 8 spare races in the smoke, at SPLIT_QUENCH 0 of
#   4). And a newborn has a fair chance first: while the family's newest slot is within FAIR_CHANCE of its cue's usual
#   gaps of its birth, no spare is raced for (the search returns none; the failing slot keeps its trial uncut, as the
#   sibling search's "none").
#   An adaptive-resonance search (category search before recruitment), with one young category per family at a time.
#   Physics: the recruitment broadcast's quench, applied to each slot by its own key and row (as recruit_exclude), and
#   a newborn's openness holding the cue's novelty for a while.
RECRUIT_GUARDS = (None, "family")
FAIR_CHANCE = 32            # a newborn's fair chance, in its cue's usual gaps (32 presentations of a target is about
#                             four of each of its eight contexts)
# `count_births` (11.181; False as built): count every newborn by the race that made it (born_race: a spare won the cue's
#   own race; born_novelty: the novelty race after an unaccepted winner; born_recruit: the sibling search's race;
#   born_split: a context split). Counters only: nothing else changes.
# `deep_floor` f (d358; gain_rule "bar" only; None as built): EXTINCTION DEEPENS WITH REPEATED ERRORS. Past the floor's
#   corner the gain keeps falling with the row's evidence: deep = clip((-W.a - deep_bar) / deep_ramp, 0, 1) takes it
#   from 1 - g toward f. With the delta row (rate 0.5) one failure write from a neutral row reads W.a = -0.5, and the gain
#   stays at 1 - g (FS4: 0.6; a single error is forgiven); a second reads -0.75 and a third -0.875 (deep_bar 0.6,
#   deep_ramp 0.2: gain about 0.22, then f). A success in between lifts the row back. A sibling that keeps failing in a
#   context thus stops answering there, as the sibling search's ideal assumes, where FS9's floor silences it after one
#   error. Physics: the slot's own monotone gain curve of its own row output, with a second segment; local.
# `born_open` (d362; False as built): A NEWBORN IS AN OPENED SLOT. Every slot the filing takes into use (a new cue's
#   newborn, a sibling search's or a split's newborn) owes the boosted rewarded writes that an opening of the physical
#   gate leaves (surprise_boost x the rate for boost_writes writes; boost_rule "count"): a newborn's slow units are in the
#   state an opening leaves (confidence 0, surprise 0), and the boost belongs to that state (11.71, 11.81). d361's trace
#   (many cues, 11.133): a new cue's first answer, written at the base rate, is a lottery at the next read.
# `first_sure` (d362; False as built): A SURPRISING REWARD COUNTS MORE. On a reward, the confidence unit moves by
#   CONF_RATE + (sure_line - CONF_RATE)(1 - rho) of the way to 1, rho the slot's reward trace just before the reward
#   (split_recency "unit"; leaking with the recency time constant): a first reward (rho = 0) takes a slot from 0 to the
#   sure line, a reward soon after another moves it by CONF_RATE as built. Pearce and Hall (1980): associability follows
#   surprise, as the graded rate (GradedRate.lean). d361's trace: the sibling search needs a sure slot (two rewards in a
#   row), so a new cue's first memory answers every class unsure, its failures stay its own, and its row, written only
#   by rewards, takes the reading's common part and proves every context (the generalist).
# `boost_scope` (d366; "lit" as built): WHOSE PLASTICITY THE BOOST RAISES. "lit": with write_target "lit" a rewarded
#   write goes to every lit register at one rate, and the counted boost is decided by the routed register alone, so a
#   register that owes boosted writes (after its gate opened, or born open) raises the write of every register lit with
#   it, old memories included (counted as "boost_spill"). "own": each lit register's share of the write is boosted only
#   if that register itself owes boosted writes (and only its own count falls). The boost is a property of a slot's own
#   slow-unit state (the opened state), so it scales that slot's own plasticity. d365: born open costs the oldest cue
#   (its own registers' answers rewritten while later cues are learned); the spill is the candidate (11.137).
BOOST_SCOPES = ("lit", "own")
# `surprise_tau` (d366; None as built): THE SURPRISE UNIT LEAKS IN TIME. As built the surprise unit leaks per event
#   (s -> 0.8 s + c at each failure, 0 at a reward), so two failures of a sure slot open its gate (1.0 + 0.8 > 1.2) however
#   far apart they come. With surprise_tau (in presentations), the unit also decays as exp(-dt / tau) over the
#   trajectory's time since the slot's last outcome, like the reward trace: failures in quick succession (a changed
#   rule, the Gate's revision) still open the gate; sporadic failures many presentations apart do not add up. d365's
#   trace: the oldest cue is lost when its sure memories, rehearsed less than once per block late in the life, fail twice
#   sporadically (median 29-38 recorded trials apart under born open) and the gate wipes them past relearning.
# `recency_period` N (11.146; None as built): THE RECENCY WINDOW IN THE CUE'S OWN TIME. As built the reward trace leaks
#   with a fixed time constant, SPLIT_RECENT presentations: 12 trials at DEPTH 1 of d369's history world but 3.4 at
#   DEPTH 6, so at depth a sure slot's failure in a foreign context no longer counts as the context's and its answer is
#   revised instead (11.144: split_recent 84 = 12 trials at DEPTH 6 took seed 105 from 0.573 to 0.880, 106 from 0.430
#   to 0.820, exact kernel). With N, each slot keeps a slow unit, its USUAL GAP: the time between presentations of its
#   own cue (a presentation whose key match reaches the slot's acceptance bar), averaged at rate 1/N; the trace leaks
#   with time constant N usual gaps. In d369's world (two targets) a target cue recurs every 2 trials, so N = 6 gives
#   24 presentations at DEPTH 1 (as built, on average) and 84 at DEPTH 6; in the Gate the window stays far shorter than
#   the break before R5's revision (B's learning, about 576 presentations), so a changed rule still meets a stale
#   trace (d346: that guard is what keeps R5's revision failures from counting as the context's). A pure count of own
#   presentations would not see that break. Starts at the as-built window; a freed or merged slot starts again.
# `row_average` f (11.146; None as built; row_rule "delta"): THE ROW AVERAGES. As built each write moves the row by the
#   fixed step row_rate (0.5), so a row remembers about its last two readings and rests at a signal-to-noise ratio
#   s^2 (2 - eta)/(eta sigma^2) whatever the training (RowAveraging.lean, snr_fixed): a direction holding 2% of the
#   reading (DEPTH 8) is never learned (11.145: the rows' cosine to their ideal falls to about 0). With f the slot's
#   n-th write since birth moves it by max(f, 1 / (n + 1/row_rate)): row_rate at the first write (as built), then 1/3,
#   1/4, ..., the least-mean-squares fit with a falling step (a running average), down to the floor f, which keeps a
#   window of about 1/f writes. Plasticity that slows with a slot's own experience (consolidation; local: the slot's
#   own count). A newborn, freed or merged row starts again.
# `write_gate` "successor" (11.146; None as built; needs a bank, no strike_depression): THE PREDICTABLE DO NOT WRITE.
#   Each slot keeps a successor row T[i] (a running estimate, rate `succ_rate`, of which home follows a presentation
#   homed in i). Before each presentation's runs every slot m's channel into the bank conducts max(`write_floor`,
#   1 - T[prev, m]) of its strength, prev the last presentation's home: an item that always follows its predecessor
#   (the shared middle of a sequence) stops striking, a surprising one strikes in full. GatedWriteReading.lean: with
#   the predictable items silent the deciding item's reading is no longer crowded, only its own decay against the
#   noise is left. 11.146's oracle (the fillers not writing) doubled DEPTH 8 at a quarter of the training and freed
#   half the slots. In a stream of cues in random order every T stays small and the gate stays open (as built).
#   Classification: SCAFFOLD for the test (a computed pointer to the last home); the physical form is a learned
#   coupling from the bank's most recent strike to each slot's channel (expectation suppression).
#   "successor_distinct" (11.149): the same, except that a repetition (this presentation homed where the last one was)
#   is not learned as a succession, so T[i, i] stays 0 and a slot never shuts its own channel by repeating. d379
#   (11.147): with "successor", the Gate's revision (one cue presented 10 times in a row, gate.py REVISE_EPISODES)
#   taught T[i, i] toward 1 - 0.8^10 and the revising cue stopped writing the context it was revised in; seed 106
#   lost its revision. Physical form: no self-coupling (a slot's strike does not suppress its own next strike).
#   "bells" (11.155; needs context_mode "gain"): THE GATE'S PHYSICAL FORM. No pointer to the last home: each slot's
#   recent strike is read from its fastest bell at the onset (above the thermal barrier, in thermal units, the loudest
#   slot = 1: f; p = f / sum f, a pooled inhibition), and a learned coupling S from those bells to every slot's
#   channel carries the expectation: slot m's five slower bells conduct max(write_floor, 1 - (p S)_m), while its
#   fastest bell is always open (dynamics, OPEN BANDS: the fast bell is the sensory echo of what just struck, so
#   the next onset always knows it; gating it too would silence the very strike that predicts the next item). In
#   learning S moves by the delta rule toward this presentation's home: S <- S + succ_rate p (e_home - p S) (pre: the
#   fast bells' pattern; post: the home's arrival less its expectation). With only the last home ringing this is
#   "successor"'s T[prev, m] exactly; with two ringing the delta rule shares the prediction between them instead
#   of averaging two successor rows. Physics: a plastic coupling from the fast bells to the slots' channels into the
#   slow bells (expectation suppression: the expected arrival is not written); the bank stays a read-only channel.
#   `gate_sharpness` q (11.158; None as built): p = f^q / sum f^q, a steeper competition among the fast bells, so the
#   loudest echo (the last home) leads and the previous-but-one home's echo stops sharing the prediction (11.155:
#   at the first filler that sharing, with the previous target's echo also predicting a random context, left the
#   channel at 0.24-0.28). q -> infinity is the successor rule exactly.
# `bell_omega` (11.162; None as built; bank_source "slots"): BELLS THAT RING. One angular frequency per rate band (radians
#   per time unit): each bell turns by e^{i omega_b dt} every step it runs (dynamics, ROTATION), an underdamped oscillator
#   whose phase is a clock of the time since it was struck; held with the bank in the EP windows; the reading (|z|) is
#   unchanged. Two bells of one slot are struck toward the same phase, so afterwards they drift apart as
#   (omega_0 - omega_1) tau: every slot carries its own clock, with no external reference.
# `gate_phase` (11.162; False as built; write_gate "bells", bell_omega, one bank copy): THE PHASE-TOLD GATE. The
#   expectation's features are complex, q_i = f_i e^{i(arg z_0,i - arg z_1,i)} (the fastest bell's excess turned by the
#   slot's own clock), p = q / sum f; slot m's slower bells conduct max(write_floor, 1 - clip(Re(p S)_m, 0, 1)); the
#   coupling S is complex and learns by the delta rule on the real prediction, S <- S + succ_rate conj(p) (e_home -
#   Re(p S)). With a quarter turn per presentation of free time between the two bands, the last item's echo and the one
#   before arrive in quadrature, so one coupling row no longer has to predict two different items (11.155's B5).
# `bank_strike` "add", `phase_tick`, `read_phase` (11.193; "relax" / None / False as built; bank_source "slots"): THE
#   PHASE ORGAN. bank_strike "add": a lit slot's channel ADDS its phase at the ceiling's scale, dz = g B v dt, instead
#   of relaxing toward it (no extra damping, so no extra noise): strikes superpose instead of blending (11.93's cap
#   loss; PhasorSuperposition). phase_tick (one angle per rate band, radians per presentation): at every onset each bell
#   turns by e^{i theta_b} exactly, a presentation-locked clock that never turns a bell while it is being struck (11.162's
#   smear: a bell pulled toward its target while it turns starts its clock at a strength-dependent offset). read_phase:
#   the reading keeps each bell's phase, R e^{i arg z} (R the as-built floored, pooled reading), the context rows are
#   complex and match by Re(conj(w) . a), and every row write uses the complex reading (the delta rule's rate per unit
#   share is unchanged: PhaseRead.complex_lms). Measured for the design: a context home's slow bells repeat their phase
#   across trials at coherence 0.93-1.00, so the strike's phase is reproducible. The standalone probe (d387b, 11.193 (b)):
#   0.998 at 128 back and 0.721 at 256, against amplitude reading's 0.708 and chance. Physics: bells that ring and a
#   phase-aware read synapse (a phase detector); the tick is a pacemaker locked to the presentations.
# `phase_bells` (11.198; None as built; bank_source "slots", the relaxing strike, read_pool; one angle per rate band,
#   radians per presentation): PHASE BELLS BESIDE THE AMPLITUDE BELLS. Each slot keeps its row of still bells (struck,
#   read and averaged as built) and gets a second row at the same rates (bank = 2 x rates x registers: copy 1 of each
#   rate block), reached by the same lit-gated channel with the as-built relaxing strike, each bell with its own noise.
#   At every onset only the second row turns, by its band's angle (as phase_tick turns every bell); the two rows are
#   read apart (_read_two_rows: each row's floored, pooled reading, the second keeping each bell's phase, each scaled
#   to unit length and both to 1/sqrt(2)); the context rows are complex and match by Re(conj(w) . a); the write gate's
#   echo hears the still row only. Why two rows (DESIGN 11.197): a turn between a recurring item's repeats breaks the
#   ceiling's hold on its bell (RecurrenceSilence.common_rest_iff), so a clock on the amplitude bells makes recurring
#   fillers loud in the reading; on a row of its own it cannot. The model (11.197 (d), d389's dK3: per-band averages,
#   angles 3 pi/(4 3^b)): 0.987, 0.958, 0.938 at 64, 128, 256 back in the vocabulary world against per-band averages
#   alone at 0.925, 0.895, 0.962, the previous trial's confusions cut three to five times. Physical: two banks of
#   oscillators per slot, one read for its energy and one for its phase (rate and phase codes side by side).
# `failure_credit` (11.160; None as built; evidence_address "lit", row_rule "delta"): WHO A FAILURE CHARGES. As built a
#   failure reaches every slot lit at the outcome: each one's confidence and surprise, the answer cut (write_target
#   "lit"), and with row_rule "delta" each sure, recently rewarded slot's row is driven toward -1 on the trial's reading.
#   The race's runner-up is often still lit, and when another home stole its trial that reading is its own place: one
#   step at row_rate 0.5 takes a row match of +0.8 to about -0.1, so the owner loses its next own trial twice as often
#   (11.156 (c): losses beget losses). "winner": a failure charges only the routed winner (its slow units, its row, its
#   answer); the other lit slots are left as they were. "race": also each other lit slot m moves toward +1 on the
#   reading by its share p_m of the lit slots' power, W_m <- W_m + row_rate p_m (1 - W_m.a) a: the race's own credit
#   rule (REINFORCE: the log-probability gradient of the chosen slot is 1[m won] - p_m, times a negative reward), so a
#   stolen trial repairs the victim instead of wounding it. Rewards are as built. Physics: the reward broadcast acts on
#   each slot's eligibility, its share of the race at the outcome.
# place_judge "relative" (11.160): at the winner's failure, spared (h_place 0) when a judged slot of the cue's family
#   matches the reading better than the winner by PLACE_MARGIN (cosines to the place prototypes): someone else's place,
#   by comparison rather than by the winner's own spread; otherwise charged as built.
# `place_judge` (11.156; None as built; needs context_mode "gain" and evidence "physical"): THE FAILURE'S PLACE, JUDGED
#   APART FROM THE ROW. 11.114's home-gated failure judges whether a failure happened at the slot's home by the same row
#   that chose the slot, so a fooled row (the slot won another class's trial because its row matched there) is judged at
#   home and the innocent slot's confidence and answer are cut: at DEPTH 16 such stolen wins triple the slot's next own-
#   class failures and drive the long run's dips (11.155). Here each slot also keeps a PLACE PROTOTYPE: a slow trace
#   (PLACE_RATE) of the onset reading (what the rows read) at its own successes as the trial's winner, with its usual
#   cosine to that trace (a leaky mean and variance). At a failure every judged slot's departure from its usual place is
#   read, z_j = (mean_j - c_j) / max(sd_j, PLACE_SD_FLOOR), c_j the reading's cosine to slot j's prototype; the failure
#   is charged to the failing slot m only as far as the place is its own: h_place = 1 - f_m r, with f_m = clip(z_m - 1,
#   0, 1) (the reading within one spread of m's usual place: 0; two or more out: 1) and r = max over the other judged
#   slots of the cue's family (in use, keys at their acceptance bar: the slots that answer this cue) of clip(2 - z_j,
#   0, 1) (the reading is another answerer's usual place). The variance is bias-corrected for its start at zero (1 -
#   (1 - PLACE_RATE)^(n - 2) after n successes). A reading that is no answerer's place (after a
#   long break, or a new context) charges m as built, so a changed rule is still revised. Judged slots: PLACE_MIN
#   successes or more. The failure's confidence drop and answer cut use min(h_home, h_place). "answer": as said; "all":
#   the surprise's growth (and so the splits that file strays) is scaled by h_place too. The row is still depressed as
#   built (it did err). Physics: each prototype is a Hebbian trace of the bells' pattern held by its slot; the verdict
#   is a resonance test against each slot's own fluctuation (a departure from equilibrium) and a comparison across
#   slots (a broadcast); the gating is the failure signal's eligibility.
# `bank_copies` n (11.146; None as built = 1; bank_source "slots"): MORE BELLS AT THE SAME RATES. Each slot keeps n
#   bells at each rate (bank = n x rates x registers; rate-major blocks, the slots cycling n times in each), each
#   with its own noise, all reached through the slot's lit-gated channel. OscillatorReach.lean: an ideal reader's
#   reach is at most linear in the oscillators, and n copies of a log-spaced bank reach that law; with the items in
#   between writing, the share (BankReadingHorizon), not the power, sets the reach, so copies should help only
#   once the predictable items stop writing. Physical: more oscillators per slot (the scale question).
# `read_exponent` (11.141; 1 as built): HOW LOUD EACH BELL IS HEARD. As built each bell is read through its loss
#   channel, (1 - e^(-r)) / (1 - e^(-1)) for a bell of rate r per presentation (d318: fast bells loud, slow ones soft,
#   so the context's influence falls with age as 1/age). With read_exponent a, each bell is read at that weight to the
#   power a: a 0.5 reads the six rates at 1, 0.67, 0.41, 0.24, 0.14, 0.08 (influence falling as 1/sqrt(age)); a 0
#   reads every bell alike. d371: the history sits in the 1/3 and 1/9 bells at DEPTH 6-8 while the fast bells, read
#   loudest, hold the shared middle items, so the deciding item's share of the reading falls to 0.02.
# `read_floor` k (11.150; None as built; needs a bank): THE BELLS ARE HEARD ONLY ABOVE THEIR BAND'S NOISE. As built
#   the reading is every bell's envelope relative to its slow average, normalized over the whole bank, so a bell
#   holding only thermal noise is heard like one holding a strike, and the fast bells, read loudest, dominate the
#   norm. 11.149's trace (DEPTH 16, write gate): the context home's own bells hold 3.5% of the reading's power and
#   the two fastest bands 89% (pure noise once the fillers are silent); the reading carries the context at 0.44
#   (chance 0.125) while the 1/9 and 1/27 bands alone carry it at 0.74 and 0.79, and the same reading cut below 3
#   of its band's spreads carries it at 0.89. With k, in each rate band a bell is read only while its deviation
#   exceeds k x the band's fluctuation (1.2533 x mean |d|, the spread of the many quiet bells), at its deviation;
#   the rest read 0; then the reading is normalized as before (gain match, learning tag, claim and awaken reads).
#   First principle: only energy above the thermal floor can do work, so only bells holding more than thermal
#   energy act on the slots. Physical form: one inhibitory pool per rate band sets the floor (a broadcast within
#   the band) and each bell's read synapse passes only what exceeds it.
# `row_rpe` (11.151; False as built; row_rule "delta"): A ROW LEARNS FROM ITS SLOT'S SURPRISE. Each row write of an
#   outcome moves the row by row_rate x |r - c|, c the slot's confidence (its leaky reward average) just before this
#   outcome and r = 1 for a reward, 0 for a failure (births and recruit imprints unchanged). As built the delta rule
#   moves a rewarded row toward +1 on whatever reading it gets, so a slot rewarded on nearly every presentation (a
#   filler) learns the trial's reading; with the write gate that reading is nearly the same at every presentation,
#   so the fillers' rows match the target's reading best (11.150's smoke: the top other row at the target is a
#   filler home's in 94-100% of onsets) and lift the fillers there, where the outcome then reaches them (evidence
#   address "lit"). With row_rpe a confident slot's routine reward writes almost nothing and a failure it did not
#   expect writes in full. Physical form: a three-factor rule, the slot's own slow unit against the reward broadcast.
# `read_pool` sigma_p, `read_floor_source`, `read_value`, `read_pool_prior` (11.152; None / "band" / "hard" / 0 as
#   built): THE FREE-ENERGY READING. Each bell's deviation from its slow average in units of its thermal spread
#   (from the temperature alone: the Rayleigh spread of a bell holding variance T per component, less what the slow
#   average follows; _thermal_sd), passed only above the barrier read_floor ("hard": at its value; "excess": what
#   exceeds it), then divided by sigma_p plus its band's total: one divisive pool per rate band, so no band (the fast
#   ones, read loudest as built) sets the scale for the others; the loss-channel weights only as an optional prior
#   min(1, (w_r/w_2)^a); then the global norm as before. read_floor_source "thermal" alone gives read_floor this
#   temperature floor instead of the band's current spread (which strikes in the slow bands inflate). The model
#   panel and the workflow (11.152): only energy above the bath can act on a reader, a barrier near sqrt(2 ln N) of
#   the thermal spread keeps the many quiet bells from acting, and the pools let each timescale carry its own share;
#   offline on 11.149's saved readings with relearned rows, 0.87-0.90 at DEPTH 16 with the gate or without it.
#   Physical form: a rectifying read synapse biased by the temperature, and one shunting pool per band (broadcast).
# `recency_break` "clip" (11.152; None as built; with recency_period): A BREAK IS JUDGED BY THE WINDOW BEFORE IT. As
#   built the usual gap takes the gap just ended before the reward trace is read, so the first presentation after a
#   long break (the Gate's R5) stretches the window by the break itself and a stale trace reads as recent, against
#   CueTimeWindow.break_stale's hypothesis. With "clip" the verdict uses the usual gap as it stood; the gap is folded
#   in after the evidence gate and the failure writes, clipped at recency_period usual gaps (counted: recency_clips).
# `strike_depression` U and `strike_recovery` tau (11.142; 0 as built): A SLOT THAT STRIKES OFTEN STRIKES SOFTER. Each
#   memory slot has a resource x in (0, 1] that scales its bells' channel (conductance g x instead of g; dynamics.py).
#   While the channel is open the resource is used up in proportion to the channel's flow, calibrated so that one
#   typical strike (the channel's integral of (power - lit threshold), STRIKE_INTEGRAL, about 131 per presentation;
#   BANK_CHANNEL above) leaves x (1 - U); between strikes it recovers toward 1 with time constant tau presentations.
#   A slot struck every P presentations settles at x* = (1 - e^(-P/tau)) / (1 - (1 - U) e^(-P/tau)) just before its
#   strike (StrikeDepression.lean), so items that recur in every situation (the shared middle items of a sequence)
#   ring their bells softer than the items that tell situations apart. d371: at DEPTH 8 the shared items hold 0.83 of
#   the reading's power; offline, scaling each slot's bells by 1 / (1 + U f tau) (f its strike frequency) lifted the
#   context's share at DEPTH 6-8 to 0.07-0.10 under read_exponent 0.5. The physics is short-term synaptic depression
#   (a resource used by transmission, recovering in time): local to the slot, no world knowledge.
# `row_center` tau (11.143; 0 as built): THE ROWS HEAR THE CONTEXT RELATIVE TO THEIR USUAL ONE. Each slot keeps a slow
#   average abar of the onset readings it is engaged at, and its row reads and learns the reading minus that average,
#   renormalized, its own bells zeroed: r = W . unit(a - abar) (as built r = W . a). A slot is engaged at an onset by
#   its key's match k with the cue above the feedforward floor (the match the feedforward inhibition reads):
#   e = clip((k - floor) / (1 - floor), 0, 1); its average moves e / min(tau, n) of the way to a (n: its engagement
#   so far, so the average starts as a running mean). The siblings of a cue are engaged at all its onsets and so hold
#   its usual reading; other cues' slots barely move. A slot born into its cue's family (a recruited or split sibling)
#   starts from the family's average (the engaged slots in use, weighted by e): bookkeeping at birth, like the
#   imprint; a slot born for a new cue starts from nothing (n = 0). With claim bells their coordinates are centered too
#   (coordinate m belongs to slot m), and the claim strike reads the rows' bank part on the centered bank reading.
#   d371: at DEPTH 6-8 the shared middle items, the same on every trial, hold 0.73-0.84 of the reading's power,
#   a part common to every class; relative to the cue's usual reading only the part that varies with the history is
#   left (the class's share of the reading at DEPTH 8: 0.010 -> 0.057; 11.140's post hoc table, "today, centered").
#   The physics is the presynaptic term of the covariance rule (Sejnowski 1977): each synapse subtracts its own slow
#   average input, the average moving only while its slot is driven by its cue.
# `bias_line` c (11.203; None as built; needs row_center > 0, row_rule "delta", gain_rule "bar"): THE PROTECTION BY
#   DESIGN, THE MARKS KEPT LOCAL. The fillers' echo did two jobs: its overlap across contexts protected sure answers
#   (MarkingSpread.as_built_protects) and spread every failure's mark over all contexts, so the sibling search found
#   every sibling marked and the families grew past the fold bound (11.202: 8.5-13.5 homes per target where 4 do).
#   Centering (row_center) kept the marks local but lost the protection (centered_failure_raises). Here each row also
#   reads a constant line: the slot's reading is x = (sqrt(1 - c) unit(a - abar_m), sqrt c), its weight on the line
#   body.bias_w[m]. The full match r = sqrt(1 - c) W . unit(a - abar_m) + sqrt(c) w_b sets the race's gain and every
#   count against an answer (the sibling search's "unproven" test, the home of a failure); the marks (the drop that
#   recruit_exclude and recruit_guard read) read the context part alone. The delta rule writes the whole x; a newborn's
#   imprint is the whole x (as built the imprint carried the echo); a merged or freed slot's weight returns to 0.
#   ProtectedShare.bias_separates: a counted failure never lowers another context's context-part match (marks stay
#   where they were made) and lowers the full match there by at least eta (1 + theta) biasOverlap, which keeps the
#   protection for c above cStar (<= 0.582 for 8 or more contexts at the as-built threshold 12/23). With phase bells
#   the centered match is Re(conj(W) . x). Physics: a tonic input line to each slot through one synapse written by
#   the same three-factor rule; the recruitment quench reads the context synapses' drive.
# `line_race` "context" (11.207; None as built; needs bias_line): THE RACE READS THE ROWS' CONTEXT PART. With the line
#   alone (None) the full match sets the race's gain. 11.203 (a)'s four 64-back pairs: every sibling's full match sat at
#   or below -0.30, on the bar rule's floor, where their gains are equal and the race is a coin flip (RaceNoise); 0.235
#   of the evaluation targets were lost in such ties, with the rows ranking the right home first in 0.81 of them.
#   "context": the bar rule's lift and drop for the race's gain read the context part sqrt(1 - c) W . unit(a - abar_m)
#   alone, the part that tells contexts apart. Every count against an answer (the unproven test, the home of a failure,
#   the mismatch, the usual match, family credit) keeps the full match, where the protection lives
#   (ProtectedShare.bias_separates), and the marks keep the context part as with the line alone.
# `cycle` "uniform" (11.208; None as built): ONE CYCLE FOR EVERY ITEM (DESIGN 11.205 step 1, toward continuous operation).
#   As built an item's length depends on its outcome and on whether it is learned: a rewarded presentation runs the gap,
#   the race, the tuning window, the recall and the two learning runs (35 time units); a failed one stops after the
#   recall (19); an evaluation has no tuning window and no learning runs (17); a search that accepts nothing has no
#   tuning window. The elapsed time, the bells' time and the counts disagree, and the organism's clock is the harness's.
#   "uniform": every item runs the same phases. Where the tuning window did not run, it runs with plasticity off (_tune's
#   cue, quench and coupling scales; nothing written). Where the learning runs did not run (a failure, an evaluation, a
#   reward with nothing accepted), the two windows run with the nudge off and nothing measured or written, under the
#   learning runs' frozen inhibition and held bank. An evaluation's windows use the evaluation's noise generator. Extra
#   races (novelty, recruitment, refiling) still add their own gap and race. The constants calibrated per presentation
#   (PRESENTATION_TU, ADAPT_HELD) are unchanged: with one cycle they become exact multiples, re-derived in a later step.
#   "exact" (11.209): the uniform cycle, with those constants derived from it. A presentation is the cycle, T = (gap +
#   race + tune + recall + 2 learn) x DT (35 time units at v15's timing), and the bells ring during T less the two held
#   learning runs (19 of 35 when the context is held, context_weight > 0; all of T otherwise), so ADAPT_HELD = T / that
#   (35/19). Every conversion from presentations to time units (the bells' rates, the bank's slow mean, the claim
#   bells, surprise, recency, the strike resource, the fair chance's default gap) and the per-band clocks then use the
#   cycle's own numbers. Physics: the same leaky integrators, on the one pacemaker's period.
#   Two diagnostics (11.211; development only) split 11.208's loss at 32 back. "clock": the schedule as built (no window
#   runs idle), but where a window is missing the trajectory's age advances by its length, so every item ages the
#   clocks by one uniform cycle while the substrate, the bells and the writes run as built. "held": the uniform cycle's
#   idle windows run, but the trajectory's age is restored after each, and the bank also holds through an idle tuning
#   window, so every clock and the bells see as-built time while the substrate runs the uniform cycle's extra dynamics.
# `answer_bound` kappa (11.215; None as built): ANSWER HOMEOSTASIS. Each hidden unit holds one budget on its total
#   coupling to the mouth, ||C[mouth, k]|| <= kappa over the mouth's units. After every learning write (_write, after the
#   coupling rules) a unit whose mouth column is above kappa scales that column, and its mirror row, by kappa / norm:
#   multiplicative synaptic scaling. The direction is kept (the action the unit stores, and its phase); only the
#   strength saturates. The failure cuts never raise a column's norm and the key writes touch only the sensory columns,
#   so the learning write is the one place the bound can be crossed. Local: one unit's own couplings and one constant
#   for every unit, the form of the context rows' bound (_gain_write: a row longer than 1 is scaled to length 1) and of
#   the keys' normalization (THE HEBBIAN TRACE, keys.py: key = KEY_LENGTH trace / |trace|). DESIGN 11.214: filler
#   items come (D - 1)/16 times per trial, so as built their slots' answer couplings grow without bound (blocks 5-11.6
#   at P208 against about 1 for target slots). In the recall the mouth then lights a filler slot, which puts the winner
#   out (the recall trace). A cap on every slot's answer block, imposed by the experiment from P160 (C1), took L16 106
#   from 0.810 to 0.997. MouthCapture.lean: a unit whose column is at most kappa stays out of the recall whenever
#   H_k + kappa M <= r_th 8 (P - LIT), at any training length; 2.0 is the column it certifies at C1's measured inputs
#   (organism_held_out; calibrated there, so it retrodicts C1). Counter: answer_bounds (units scaled).
# `answer_bound_form` (11.215; "rescale" as built, with answer_bound): how the bound is held. "rescale" is the step
#   above. "gain" is its flow form, the bells' rule of 11.96 applied to the answers ("a strike should shrink as a bell
#   grows loud"): unit k makes the mouth part of each learning write (its column and mirror row of the change) at its
#   own gain g = max(0, 1 - (||C[mouth, k]|| / kappa)^p), with p = `answer_bound_power` (default 2) and the column read
#   just before the write. Nothing is rescaled after the write. The gain vanishes at the bound, so a column's growth
#   stops there. SoftAnswerBound.lean: as a flow it keeps the bound for any write; in discrete time, for writes of at
#   most kappa / p per column (sharp). The writes measured are at most 0.51 (DESIGN 11.215, write_sizes). The rescale
#   is a projection, which merges states (no time slice of a flow). The gain slows every unit below the bound, by
#   (||C[mouth, k]|| / kappa)^p, where the rescale leaves it untouched. Counters: answer_gain_stops (unit-writes made
#   at gain 0) and answer_gain_cut (the summed 1 - g over unit-writes).
#   "length" (11.305): WRITE, THEN RESCALE TO A FIXED LENGTH. After every learning write each written unit whose mouth
#   column is not zero scales that column, and its mirror row, to exactly kappa: up as well as down. It is the keys'
#   rule (key = KEY_LENGTH trace / |trace|) on the answers, without a separate trace: the column is its own trace, so
#   a write of size w turns a column by about w / kappa whatever its age. BudgetRule.lean: write_then_rescale_sq (the
#   step holds sum |C[mouth, k]|^2 = kappa^2 exactly) and write_then_rescale_hasDerivAt (for a column already at
#   kappa it is, to first order in the write, the flow g - 2 lam K with lam = sum g K / 2 sum K^2, the price read off
#   the column and the write; Oja 1982). Both are stated for real entries (a complex column of n entries is a real one
#   of 2n). A write onto a column that is at zero or was cut is a jump to the sphere, not a step of that flow. The
#   one-sided "rescale" is a projection (SoftAnswerBound.lean). A column at zero (never written, merged, freed) stays
#   at zero until a write reaches it, and then stands at full length in that one write's direction: every lit
#   register that takes any share of a rewarded write is raised at once (counter answer_length_born). The failure
#   cuts are untouched: they shorten a column, which stays short until its next write and is then full again, so a
#   cut's lasting effect is the turn it gives. The gate's clearing is the failure write at cut 1: with `failure_write`
#   "directional" it removes the produced action's component and leaves the rest, which the next write then raises
#   (see `clear_form`). Nothing is done to units that were not written. Counters: answer_lengths (unit-writes
#   rescaled), answer_length_raised (those whose column was below kappa before the write), answer_length_born
#   (those whose column was zero before it).
# `clear_form` (11.305; None as built, `evidence` "physical"): what the gate's opening does to the slot it opens.
#   None: nothing of its own (the failure write follows at cut 1). "whole": the slot's whole column to the mouth, and
#   its mirror row, are set to zero at the opening, so that under the form "length" the first rewarded write after
#   a changed rule stands alone. Counter: answers_cleared_whole.
# `failure_cut` (11.305; None as built): the fraction FAILURE_CUT of the physical failure rule (`evidence` "physical":
#   the cut of a register the confidence does not protect) as an option, so that it can be set to 0 (no graded cut:
#   an answer is only ever cleared, when the gate opens) or to 1 (the directional cut removes the whole of the produced
#   action's component). None keeps FAILURE_CUT. The clearing at the gate's opening does not use it.
# `write_keys` (11.233; "all" as built): which of a home's couplings the learning write changes. "all": its couplings
#   with the senses (its key rows), with the mouth (its answers) and inside itself. "none": the write's sensory part
#   is dropped, so a key is changed only by the tuning window's trace. 11.230 measured the write's key part: a walk of
#   about 0.9% of the key's length a write, 0.75 of its power on the senses the cue does not show, the wear of the
#   key-wear law (11.225). 8.9: a cue-locked key's own signal in the write is a few hundredths of the answer's.
# `pacemaker` N (11.236; None as built; needs cycle "exact"): THE PACEMAKER TIMES THE WINDOWS (DESIGN 11.210;
#   pacemaker.py). A cluster of N Stuart-Landau units at the substrate's own temperature, coupled to nothing. The
#   windows of each item's cycle (the gap, the race, the tuning window, the recall, the two learning runs, and the
#   start of each recorded end) end at first passages of the cluster's mean phase, where the organism as built
#   counts steps. A window the cycle does not have keeps its as-built length, and the pacemaker stands still while
#   it runs: a further race, gap, tuning window or learning run asks the pacemaker and is counted there as held
#   (_clocked); read_on_register, a replay and the beat do not ask it. The time constants stay those of the nominal
#   cycle. `pacemaker_noise` False: the cluster runs without noise, every window keeps its as-built length, and the
#   organism equals cycle "exact" bit for bit (the twin). The counts and the realized lengths are in
#   organism._pacemaker.report().
# `one_turn` (11.343, 11.345; False as built; needs cycle "exact"): THE FURTHER WINDOWS ARE TIMED INSIDE THE ITEM'S
#   TURN. (As built every item is already one cycle of the clock; what differs is the time the item lasts and whether
#   the clock stands still.) As built an item
#   that needs a further window (the novelty race and its gap; a search after the outcome, and its tuning window) runs
#   it on top of the cycle: the item lasts longer than the cycle its constants are derived from, and with a pacemaker
#   the clock stands still meanwhile. Almost every such item is one on which nothing is learned (no register accepted,
#   or a failure), so its two learning runs are idle. With one_turn the organism counts the as-built steps its windows
#   have used in this turn. A further window is timed like any other, from where the turn stands (with a pacemaker: by
#   first passages of the phase at those places), and the idle learning runs then fill only what is left of the turn.
#   A window that does not fit in what is left keeps its as-built length while the clock stands still, as today, and
#   is counted. The order of the windows, what is written, and every item with no further window are as built.
#   Counters (filing): turn_extra (further windows that fitted), turn_over (windows that did not fit: the clock
#   stood still), turn_fills (turns ended by a shortened idle run), turn_cut (an item began before the last turn was
#   complete). With a pacemaker its report lists the further windows as "gap, extra", "race, extra", "tune, extra" and
#   "fill", and a window that did not fit under `held`.
# `sure_line` (11.118): the confidence at which a slot counts as sure of its answer, for the sibling search and for
#   row_fail "sure" (default PROTECT_ABOVE, 0.4: two rewards in a row from nothing). d346 smoke: at 0.4 a context cue's
#   memory, whose answer does not depend on the context, is in an "unproven" context on most presentations until it has
#   been rewarded in each, and its early slips there marked those contexts foreign and searched for siblings.
# FACILITATION (11.111, way (b) step 2; options of the "distance" rule): `gain_up` g+ and `fit_dead` f0. A slot whose
#   row FITS the context now (W.a above f0) is also lifted: gain 1 - g excess + g+ (W.a - f0)/(1 - f0), held within
#   [1 - g, 1 + g+]. A blended row (short, W.a small everywhere) is neither suppressed nor lifted. d331's trace (K = 8):
#   a split's parent whose answer drifted across the contexts keeps a blended row, so suppression cannot reach it, and
#   its children, at full gain in their own contexts, only tie it (equal key matches): context 5 of seed 106 went 12 to
#   12. With g+ > 0 a child in its own context outweighs such a parent. THE FLOOR, two-sided (ContextGain.lean): a cue
#   stays with the memory that recognizes it if (1 + g+)/(1 - g) is below the ratio of its match to any other's.
#   g+ = 0 is the "distance" rule exactly.
# HOME-GATED FAILURE (11.114; options of the "distance" rule): `failure_home`. A failure reaches each slot's confidence
#   and answer through h = 1 - min(excess, 1), the same held excess that sets its gain: a failure where the slot's row
#   points elsewhere (a long row, foreign here) neither lowers its confidence nor cuts its answer, and a failure at home
#   (or for a slot with a short row: h = 1) does both as before. Surprise still grows by the confidence at every
#   failure. d334's trace (K = 8, seed 111): a child that had become a clean specialist (16 of 16 at home, confidence
#   0.92, its row on its context) won a few races in foreign contexts; those failures drained its confidence below the
#   protection line, its answer was cut and flipped, foreign successes rewrote its row, and it was a generalist again.
#   "none": as before. "gate": confidence and cut scaled by h. "gate_split": also, a crossing with h < 1/2 splits
#   (the row is the evidence of a different situation, in place of the recency guard); otherwise as before.
FAILURE_HOMES = ("none", "gate", "gate_split")
# IN USE FROM THE TRACE (DESIGN 11.115, option `in_use_source`): "flag" (as before): the filing's in-use flag, set when
#   the race files a cue, checked against the key traces at every learning search (in_use_cache_mismatch). "trace":
#   at every learning search the flag is SET from the key traces (a slot is in use when its trace has grown past its
#   birth size), after the check is counted. d334's trace: a split's tuning window writes every lit slot's key, a lit
#   spare included, while the filing marks only the race's winner; with "trace" such a slot is a memory, as its
#   couplings say.
IN_USE_SOURCES = ("flag", "trace")
# SPLIT ROOM (DESIGN 11.116, option `split_room`): "evict" (as before): a split in a full bank first asks the filing for
#   room (stale eviction, filing.make_room, a computed stage-1 rule). "spare": a split takes a spare or does not happen.
#   d338 (K = 32, 128 registers): once the bank filled, splits evicted young memories (each (context, target) pair is
#   seen once in 64 trials, so its young memory looks stale), their contexts failed again and split again: 4,069
#   splits, and the organism fell to chance, its context cues included.
SPLIT_ROOMS = ("evict", "spare")
# NO ROOM (DESIGN 11.116, option `split_no_room`): what a failure does to the parent when its split finds no spare.
#   "halve" (as before): the split attempt had already cleared the failure's own cut, so the answer write falls back
#   to ANSWER_WEAKENING (halved). "keep": the failure stays what it was before the attempt (its home-gated cut: none
#   for a specialist failing away from home). d342 (K = 32, 128 registers, split_room "spare"): with the bank full,
#   9,759 split attempts found no room and each halved its parent's answer; the organism collapsed as in d338.
SPLIT_NO_ROOMS = ("halve", "keep")
# MERGED ROWS (DESIGN 11.117, option `merge_rows`; with merge on): "keep" (as before): the survivor keeps its own row
#   and the merged memory's row is cleared. "sum": the survivor's row becomes the sum of both (ContextCapacity.groupRow):
#   with merge_context False this FOLDS same-key, same-answer siblings into one memory that owns both groups.
MERGE_ROWS = ("keep", "sum")
CONTEXT_GAIN = 0.95
RECRUIT_QUENCH = 0.0            # unused (the recruitment race leaves out the failing slot only)
MISMATCH_BAR = 0.3
USUAL_MATCH_RATE = 0.3
# ---------------------------------------------------------------------------------------------------------------------
# THE EXPLORATION HEAT: `explore_heat` and `heat_rule` (2026-10-25, DESIGN 11.79; evidence="physical" only).
# What stalls revision (d300 trace, corrected in 11.79): once the evidence gate has cleared a register's answer, the
# mouth is pushed only by the LEAK of registers that partly match the cue (each about 0.2-0.3 along its own answer,
# against 6 for a learned answer). The read is phase-only, and a weak push F sets a mouth unit of amplitude r with phase
# concentration kappa = F r / T: the leak's action is read on almost every trial (37 of 38 in the trace), nothing new is
# tried, and nothing is rewarded. A quiet mouth does not help (11.67: a unit growing from zero follows any push). What
# explores is noise that beats the leak: the mouth runs hotter while it acts for an unsure register.
#   explore_heat = H    the mouth's temperature in the recall window is TEMP (1 + H x heat), heat in [0, 1] (0: v15)
#   heat_rule "surprise"    heat = 1 from the trial after the register's evidence gate opens until its next reward
#                           (unexpected uncertainty: the locus coeruleus's tonic mode, Aston-Jones and Cohen 2005)
#             "confidence"  heat = 1 - c, c the answering register's confidence: noise backs off as evidence builds
# Only the recall window (the act) is heated: the learning runs keep TEMP, so the learning rule's statistics are
# unchanged. One noise level sent to the mouth per trial, read from the answering register's slow variables: a
# broadcast. Why a graded heat and not one hotter temperature (ExplorationHeat.lean): one temperature must keep a
# learned answer readable (kappa >= K) AND drown the leak (kappa <= eps), possible only if the answer is K / eps times
# the leak; a heat that is high only while the register is unsure meets the two conditions separately.
# ---------------------------------------------------------------------------------------------------------------------
HEAT_RULES = ("surprise", "confidence")
# SURPRISE-RAISED LEARNING (2026-10-25, DESIGN 11.71): when a register's evidence gate opens (the world changed), its next
# `boost_writes` rewarded learning writes are made at `surprise_boost` times the learning rate, so that one or two rewards
# re-establish an answer (unexpected uncertainty raises the learning rate: Yu and Dayan 2005). 1.0 = off (v15).
# With evidence="physical" the boost starts when the physical gate opens (11.81).
#   boost_rule "count"       (11.71) the next boost_writes rewarded writes after an opening, at surprise_boost x the rate
#              "confidence"  (11.84) every write at rate x (1 + (surprise_boost - 1)(1 - c)), c the register's
#                            confidence when it writes: fast while unsure, the base rate when sure. No counter: the same
#                            slow variable that sets the heat sets the learning rate (Pearce and Hall 1980: associability
#                            follows uncertainty; a Kalman gain does the same).
BOOST_RULES = ("count", "confidence")
# THE AVOIDANCE COUPLING: `mouth_avoid` and `avoid_keep` (2026-10-26, DESIGN 11.84; evidence="physical" only).
# Heat makes the mouth try something new, but not something DIFFERENT: the leak keeps pulling the reads back to the same
# few actions (d304 seed 316: after the gate opened, 21 reads gave the old action 10 times and the new one never). After
# a failure, a short-lived anti-Hebbian coupling among the mouth units, M <- avoid_keep * M - mouth_avoid * c c^H (c the
# failed action's unit-norm phase pattern), damps exactly that collective mode: the mouth's quadratic form drops by
# mouth_avoid |c^H w|^2 and every mode orthogonal to c is untouched (ModeDamping.lean), so the failed pattern cannot
# grow and the read lands on an untried action: with 4 actions, at most 3 tries (inhibition of return, Posner and Cohen
# 1984; lose-shift). A reward clears it. It is kept per register and switched in during that register's recall while
# it is unsure (confidence below PROTECT_ABOVE): the coupling itself is physics (a Hermitian mouth-mouth term in the
# equation of motion, dynamics.py), the switch is the register's slow variable (a broadcast, like the heat).
# `avoid_scope` (11.144; "unsure" as built; development): WHICH REGISTERS EXPLORE THEIR ANSWER. "unsure": the avoidance
#   coupling acts while the answering register's confidence is under PROTECT_ABOVE (as built). "young": only while its
#   answer is young: since its birth, or since its evidence gate last opened (a changed rule), until its next reward; a
#   register that has been rewarded keeps its answer and its failures are left to the rows and the sibling search.
#   "family": "young", and a young register also avoids the answers its family holds (the registers in use that
#   recognize the cue, key match at their acceptance bar, whose answers are not young), so siblings spread over the
#   answers. The family's answers are read from a record of each register's last rewarded action (bookkeeping; the
#   physical form would be inhibition between the answer couplings of registers that share a key). d374's post hoc
#   traces: at DEPTH 6 the target registers' answers wander while unsure (each gave its most common action on 0.35-0.70
#   of its wins) and siblings duplicate answers; offline with learned answers, "family" reached 0.76-0.85 at DEPTH 6
#   where the as-built exploration collapsed to 0.23-0.26.
# THE NUMERICS (DESIGN 11.145): `drift_step` and `sparse_recheck` change how the trajectory is computed, not the
#   organism. drift_step "rate" applies the hidden units' own drift as a factor exp(dt g) (dynamics.py, THE RATE
#   STEP); "euler" is the explicit step every earlier run used, which overshoots above |w| = 3.83 into a trap at the
#   rail. sparse_recheck N > 0 (active-set runs only) re-chooses the active set every N steps once a register is lit and
#   simulates any quiet register the quiet approximation does not hold for (dynamics.py, THE ACTIVE-SET CHECK); 0 is
#   the one-piece run every earlier active-set run used. 11.144: d374's 2x probe on seed 107 collapsed when a quiet
#   register was set at |h| = 5.16 and the explicit step then held it at the rail, where it won every race.
#   `sparse_gram` and `sparse_recheck_max` (DESIGN 11.196) make that check cheap: the check's quiet field computed once
#   a piece from a Gram matrix kept for the run, the quiet units' fixed points hearing the mouth (dynamics.py, THE
#   QUIET FIELD, CACHED), and pieces that double while no register joins, up to
#   sparse_recheck_max steps (PIECES THAT LENGTHEN). Off by default. The mouth push is its own switch,
#   `sparse_mouth_push`, off: 11.196 (b) found it costs about 0.24 at 32 back (seed 741).
DRIFT_STEPS = ("euler", "rate")
# THE SLOW BANK: `bank` and `bank_cap` (2026-10-26, DESIGN 11.85; the registered next mechanism, 11.76). K slow units
# that listen to the senses and fade, each at its own rate, the rates log-spaced: recent items ring strongly in the fast
# units and faintly in the slow ones, so the pattern across the bank says what came when (power-law recency,
# PowerLawTraceBank). Three choices come from the read-in studies (11.78-11.80; ReadInNoise, HeavyReadIn):
#   ADDITIVE input   dz = (-lambda z + drive) dt: a slow unit lets each input build up (deposit ~ drive x duration),
#                    so its information about a past input falls as 1/t, the ceiling for a passive medium;
#   HEAVY noise      by fluctuation-dissipation a unit made slow by friction has thermal variance T, not T / lambda;
#   a CAP            the amplitude it may build up to (the headroom budget): d301 additive + heavy, TEMP 0.05: cap 4x
#                    the item's amplitude separates histories 32 items back, 8x: 64 (0.86 at lag 64).
# The bank reads the senses and pushes nothing back yet (its own noise generator: the body's noise is unchanged).
# Stage 2 gives the registers' keys bank columns (context-shaped learning).
BANK_RATES = (1.0, 1 / 3, 1 / 9, 1 / 27, 1 / 81, 1 / 243)  # per presentation
PRESENTATION_TU = 33.0      # one learning presentation, in time units (v15 timing: 100 + 800 + 800 + 2 x 800 steps)
BANK_GAIN = 1.0 / 32.0      # input gain: a presentation's clamped 32 time units deposit about the senses' amplitude
BANK_CAP = 16.0             # 8x a deposit (the senses' amplitude under the clamp is about 2)
BANK_SOURCES = ("senses", "hidden", "registers", "slots")    # what drives the bank: the raw senses, or the hidden
#                                        units (what was recognized: the lit register; the same item gives the same
#                                        deposit; d307b, 11.85) through random patterns, or "registers": each hidden
#                                        unit drives its OWN row of slow units, one per rate, and nothing else (no
#                                        mixing; 11.93-11.94), or "slots": each memory slot (register) has its own row,
#                                        reached through a LIT-GATED CHANNEL (11.96; dynamics.py): a quiet slot does
#                                        not reach its row at all, and while lit the row's bells relax toward the
#                                        slot's vibration scaled to BANK_CEILING, so a strike moves a bell a fixed
#                                        fraction of the way to the ceiling (soft ceiling, no cap; SoftCeilingBank)
BANK_CHANNEL = 0.0022       # "slots": the channel's conductance per unit of the slot's power above the lit threshold, per
#                             time unit. Measured in the trained organism (seed 105): under a cue a lit slot's units
#                             swing at about 2.27 (power about 10), lit for about 13 time units, so the channel's
#                             integral is about 131 x the conductance per presentation (0.09-0.21 across cues at 1e-3):
#                             a strike moves a bell 1 - exp(-0.0022 x 131) = 0.25 of the way to the ceiling, about 4
#                             on a quiet bell, the deposit of the other read-ins
BANK_CEILING = 16.0         # "slots": the soft ceiling (the old cap's value)
STRIKE_INTEGRAL = 131.0     # `strike_depression` (11.142): a typical strike's integral of (slot power - lit threshold)
#                             over a presentation, in time units (the measurement in BANK_CHANNEL's note above)
# STAGE 2, CONTEXT: `context_weight` (11.97). With a slots bank, each memory slot's hidden units also hear the bells of
# every OTHER slot's row through context columns (the body's context_in), tuned by the same Hebbian trace as the keys
# and kept at context_weight x the key length: a memory comes to mean "this cue, in this context". The race hears the
# context as extra drive; the acceptance test uses (cue match + w ctx match) / (1 + w). The bank is held during the
# learning rule's measurement runs (the context is then a fixed field). 0: no context (today's organism).
CONTEXT_SCALE = 2.0 / BANK_CEILING      # a fast bell at the ceiling drives like a clamped sensory unit (about 2)
# WHEN CONTEXT IS LEARNED (11.98): a memory is BORN into its context (its first tuning window writes its context
# columns) and after that its context is written only on REWARDED trials (CONTEXT_ETA: one tuning window's worth of the
# Hebbian trace, from the state at the end of the recall), so its context record means "where my answer works".
# SPLITTING (`context_split_bar`; None = never): when a memory's surprise crosses its threshold (the physical evidence
# gate) and the bells now match its context record poorly (combined context match below the bar), the memory is a
# different situation's, not a changed rule's: it is left intact, the novelty broadcast quenches the memories in use
# for one race, and the spare that wins becomes the cue's memory in this context (born into it). Otherwise the gate
# opens as before (revision, R5).
CONTEXT_ETA = 200 * 0.01 * 4.0          # TUNE steps x DT x TRACE_RATE
# THE SPLIT'S EVIDENCE (11.98, revised after calibration): each memory keeps two slow context records, the bells (read
# through the loss channel, other rows, unit length) averaged over its REWARDED trials and over its FAILED ones (rate
# OUTCOME_CONTEXT_RATE). Failures in a context unlike its successes' mean a different situation (split); failures in
# the same blend of contexts mean the rule changed (revise). The split test is cos(success record, failure record) below
# context_split_bar. (The first criterion, the current bells against the context columns, could not tell: in the
# context world the match was 0.714 on rewarded trials and 0.713 on failed ones, seed 101.)
OUTCOME_CONTEXT_RATE = 0.3
# Revised again after calibration 2 (11.98): the raw cosine of S and F was about 0.86 in the context world (the parts of
# the chord common to every context swamp the one bell that differs), and the acceptance test's combined match filed
# R5's block anew (an unwanted split: seed 101 lost R5). Now (1) "is this a cue I know?" is the cue match alone (the
# context acts only in the race and in the split); (2) each memory also keeps a slow record M of its usual context
# (rate USUAL_CONTEXT_RATE, every outcome), and the split test is the cosine of the DEVIATIONS S - M and F - M:
# opposite deviations (near -1) mean its successes and failures sit in different contexts.
USUAL_CONTEXT_RATE = 0.05
# Revision 4 (after calibration 4): R5's block makes its failures look like a new context too (crossing cosines -0.34,
# -0.70, inside the context world's -0.36 to -0.79). What tells the two apart is behaviour: a context-dependent memory
# keeps SUCCEEDING in its own context while it fails in the other (successes and failures interleave); a memory whose
# rule changed simply stops working (in R5 its last reward came in training, hundreds of trials back). So a split also
# needs a reward within the last SPLIT_RECENT trials ("I still work elsewhere, now"). The split's race quenches the
# memories in use harder (SPLIT_QUENCH): the parent matches its cue so well that the novelty quench left it the winner.
SPLIT_RECENT = 24
RECENCY_BAR = math.exp(-1.0)    # split_recency="unit": the reward trace one time constant after a reward
# Revision 8 (after calibration 10): ADAPTATION. Every bell is read relative to its own slow average (bank_mean, time
# constant CONTEXT_ADAPT presentations): the context is what is different now. Without it the chord is mostly the same
# at every moment (the slow bells of every recently active memory), so every memory's contexts looked about 80% alike
# (consistency 0.80-0.86 in the Gate, 0.71-1.00 in the context world) and the common part pushed every established
# memory in every race (the Gate's cross-talk; the chain's new memories lost).
CONTEXT_ADAPT = 100.0
# `adapt_clock` k (11.187; None as built; context_mode "gain"): A SLOW AVERAGE PER BAND, ON THE BAND'S OWN CLOCK. As built
#   every bell's slow average (amp_mean) moves 1/CONTEXT_ADAPT per onset, one clock for every band, so however slow the
#   bell a strike's deviation fades at least as (1 - 1/100)^n (AdaptationHorizon.deviation_le: no strike of six floors is
#   readable at the 179th onset or later) and turns to a deficit after about 199 presentations (11.157, HabitClock). With
#   k, band b's average moves alpha_b = min(1/CONTEXT_ADAPT, k r_b) per onset, r_b the band's effective rate per
#   presentation (its nominal rate / ADAPT_HELD: the effective e-folds 2, 6, 18, 54, 162, 486, 11.157): the fast bands
#   keep the shared clock and the slow ones adapt on their own (k = 1/3: 11.157's crossing at 1.65 band e-folds, about
#   800 presentations for the slowest; AdaptationHorizon.per_band_reach). Each average starts as a running mean (its n-th
#   onset moves it by max(alpha_b, 1/n)), so a slow average does not spend its first thousand onsets away from the bells'
#   resting level. The thermal spread the floor and the pools use (_thermal_sd) follows each band's own average.
#   Physics: one leaky integrator per band, each on its band's time scale.
ADAPT_HELD = 2.0        # the bank rings about half of each presentation's time: effective rate = nominal / 2 (11.157)
# `bank_temperature` T_b (11.190; None as built: the body's temperature, TEMP): THE BELLS' OWN HEAT. As built one
#   temperature sets every unit's noise and the bank's (substrate.bank_temperature, the bells' stationary variance T per
#   component) and the thermal spread the reading's floor and pools use (_thermal_sd). With T_b only the bank and its
#   reading take T_b; the registers, the mouth and the race keep the body's temperature. MemoryBudget.lean: through a
#   PASSIVE linear medium (one rate for writing and decaying, variance T/rate) the training a reader needs to read a
#   context D back is at least proportional to T D / (write power), so half the heat buys twice the depth
#   (heat_depth_trade). The bells are not that medium (MemoryBudget SCOPE): they are heavy (variance T at every rate)
#   and struck a fixed fraction of the way to the ceiling whatever their rate, so a slow bell keeps a strike 64 back
#   nearly as well as 32 back and the depth costs through the reading. As built half the heat doubles every bell's
#   signal-to-noise at every depth and lowers the reading's thermal floor by sqrt 2; whether that buys depth is 11.190.
# Revision 6 (after the Gate check at w 5): CONTEXT COUNTS AS MUCH AS IT HAS PREDICTED (`context_consistency`, a power p;
# 0 = off). A memory's context drive is scaled by |S|^p, S its success-context record: near 1 when its successes came in
# one context (split siblings), small when they came in varied ones (a Gate cue in random order), so blended contexts
# stop pushing in the race. A memory with no success yet keeps full context (a newborn sibling can win where it was born).
SPLIT_QUENCH = 3.0              # x BRANCH_QUENCH
# Each bell is read through its LOSS CHANNEL: weight (1 - e^-r) / (1 - e^-1) for rate r per presentation, the bank's
# normalized trace (PowerLawTraceBank: (1 - r) sum r^k x_k). Fast bells speak loudly, slow ones softly, so the context's
# influence falls with age as a power law. Read by amplitude, the slow bells of recurring memories (near the ceiling,
# whatever came just before) would swamp the recent past: "after P" and "after Q" would look about 97% alike.
# WHEN THE CONTEXT LEARNS (`context_learning`, 11.100). "late" (11.98, d319): every context write reads the bells when
# it is made: a rewarded write and the outcome records at the end of the recall, a newborn's row in its tuning window
# after its race. The race reads them earlier, and by the write the context memory's fast bells have decayed and the
# trial's own strikes have landed (d319 trace 2: the race's P-vs-Q signal share 0.21-0.34 at the race, 0.08-0.13 at the
# write; newborn rows took their parent's fresh strike, median 0.34, and their context, median 0.04).
# "eligibility": a three-factor rule. Each bell's output synapses hold their reading from the moment a learning
# presentation begins (the cue's onset) until its outcome: the ELIGIBILITY TAG (the same hold the learning runs use;
# canon DelayedSuccessorEligibility.lean: the eligibility holds the previous item and the cue, pending, consumed once
# by the outcome; RewardCreditAlignment.lean: a score observable at the time of the action, modulated by reward). The
# post-synaptic factor is the winner's activity at the end of its race (its tuning window). The reward (third factor)
# turns tag x activity into the context write; the outcome records read the tag; a newborn's row is born from the tag
# and its own activity at the end of its race (a split's newborn: the tag of the trial that split). Classification:
# the hold is a broadcast (an onset event shared by all bells' outputs); the write is local.
CONTEXT_LEARNINGS = ("late", "eligibility")
# FAILURE DEPRESSION (`context_depression`, 11.100; 0 = off): a confident memory that fails moves its context away from
# the tag: trace -= depression x c x CONTEXT_ETA w conj(tag), c its confidence before the trial (a failure of a memory
# that is usually right says "not here"; a young memory's failures say nothing about where, so c gates it), then the
# row is kept at the context length (only its direction changes). At a split this moves the parent out of the context
# it just failed in (d319 trace 2, link 1: nothing else did).
BANK_GAIN_HIDDEN = 0.2      # a lit register (two units at about 2.2) projects about 0.28 on a unit-norm pattern over the
#                             128 hidden units, against about 1.8 from the senses: about 6.6x the senses' gain
TUNE = 200                  # the tuning window, in steps: as long as the competition's recorded end (RECORD)
TRACE_RATE = 4.0            # the Hebbian trace's rate (dynamics.py)


class Response(NamedTuple):
    """What respond() returns."""
    state: np.ndarray       # the body's state at the moment the mouth was read, shape (1, n_units)
    action: int             # the action read off the mouth
    register: int           # the register the cue was routed to (the search's winner)


class Turn(NamedTuple):
    """What the world puts before the organism for one turn of its clock (Organism.live; DESIGN 11.333 step 1)."""
    cue: np.ndarray         # what is on the senses for this turn
    mask: np.ndarray
    outcome: object = None  # the world's answer, a function action -> True or False that live asks once, after the recall
    #                         (as learn_from_reward does); None: no outcome is given and nothing is written (an evaluation)
    rng: object = None      # with no outcome: the noise stream of that evaluation (respond's `rng`)


class Organism:
    """A living organism: a body, its continuously running substrate, its filing records.

        action_codes    the world's actions, as phase patterns on the mouth: shape (actions, width)
        seed, tag       grow the body from these (couplings from [seed, 101], noise from [seed, 202, tag]), or pass
                        a grown `body` instead
        registers       number of memory slots
        width           units in the sensory layer and in the mouth
        selection       "screen" or "physical" (see THE SEARCH at the top of this file)
        beat            take the extra step of thought when the answer is itself a known cue (screen only)
        race_size       registers per competition (screen only)
        feedforward_gain, feedforward_floor   the feedforward inhibition (physical only)
        clear_depth     the gap's depth (default: 4 for screen, 8 for physical)
        gap             "as_built" (v15), "decoupled" or "spectral" (GAP_MODES at the top of this file)
        gap_every_competition   also run the gap before each re-competition of a search
        encoding_feedback   scale of the register -> sensory coupling while registers compete (1 = v15)
        tuning          how a key gets its content: "computed" (v15), "hebbian" or "hebbian_always" (TUNINGS above)
        timing          the length of each phase of a trial (Timing above; default v15's)
        familiarity     who decides "familiar or new": "computed" (v15) or "race" (FAMILIARITIES above)
        maturity        a register's maturity from its presentation "count" (v15) or its Hebbian "trace" (filing.py)
        learning_rate   the size of one equilibrium-propagation write (LEARNING_RATE; with shorter learning runs the
                        measured response is smaller, DESIGN 11.63)
        write_target    where the learning write and the failure rule act: "routed" (v15) or "lit" (WRITE_TARGETS)
        mouth_gap       whether the gap (and the race) quiet the mouth too: "off" (v15), "gap" or "gap_race"
        failure_rule    "halve" (v15) or "clear_when_open" (FAILURE_RULES above)
        collision_test  the evidence gate's collision test: "median" (v15) or "accept" (COLLISION_TESTS, filing.py)
    """

    # Class-level defaults, so organisms pickled before these options existed still load with v15's behaviour.
    gap = "as_built"
    gap_every_competition = False
    encoding_feedback = 1.0
    tuning = "computed"
    timing = V15_TIMING
    familiarity = "computed"
    learning_rate = LEARNING_RATE
    write_target = "routed"
    mouth_gap = "off"
    failure_rule = "halve"
    surprise_boost = 1.0
    boost_writes = 3
    evidence = "cusum"
    protect = "graded"
    failure_write = "whole"
    explore_heat = 0.0
    heat_rule = "surprise"
    nudge = NUDGE
    mouth_avoid = 0.0
    avoid_keep = 0.8
    avoid_scope = "unsure"
    _answer_young = None
    _held_action = None
    _family_keys = None
    boost_rule = "count"
    bank = 0
    bank_source = "senses"
    bank_rates = BANK_RATES
    temperature = TEMP
    context_weight = 0.0
    context_split_bar = None
    context_consistency = 0.0
    context_learning = "late"
    context_depression = 0.0
    split_inherit = True
    split_recent = SPLIT_RECENT
    evidence_address = "routed"
    split_recency = "clock"
    split_records = True
    context_rule = "normalized"
    context_leak = CONTEXT_LEAK
    context_mode = "drive"
    gain_rule = "usual"
    gain_dead = 0.0
    imprint = "all"
    gain_split = "recruit"
    row_rule = "rewarded"
    gain_up = 0.0
    fit_dead = 0.0
    failure_home = "none"
    in_use_source = "flag"
    split_room = "evict"
    split_no_room = "halve"
    gain_bar = 0.5
    gain_neutral = 0.85
    row_rate = 0.5
    gain_ramp = None
    row_fail = "all"
    sure_line = PROTECT_ABOVE
    sibling_recency = False
    awaken = 0.0
    class_chord = 0.0
    oracle_class = None
    readiness_echo = 0.0
    claim_bells = 0.0
    claim_center = "slot"
    recruit_exclude = "none"
    deep_floor = None
    born_open = False
    first_sure = False
    boost_scope = "lit"
    surprise_tau = None
    recency_period = None
    row_average = None
    write_gate = None
    place_judge = None
    gate_sharpness = None
    failure_credit = None
    bell_omega = None
    gate_phase = False
    bank_strike = "relax"
    phase_tick = None
    read_phase = False
    phase_bells = None
    bank_copies = None
    succ_rate = 0.2
    write_floor = 0.0
    _prev_home = None
    read_exponent = 1.0
    read_floor = None
    row_rpe = False
    _rpe = {}
    read_floor_source = "band"
    read_pool = None
    read_value = "hard"
    read_pool_prior = 0.0
    row_tie = None
    sibling_bar = None
    recency_break = None
    family_credit = None
    recruit_guard = None
    count_births = False
    adapt_clock = None
    _amp_onsets = 0
    bank_temperature = None
    _born_t = None
    _birth_path = None
    _recency_pending = None
    strike_depression = 0.0
    strike_recovery = 50.0
    row_center = 0.0
    bias_line = None
    line_race = None
    _gain_match_ctx = None
    cycle = None
    answer_bound = None
    answer_bound_form = "rescale"
    answer_bound_power = 2
    write_keys = "all"
    pacemaker = None
    pacemaker_noise = True
    failure_cut = None
    clear_form = None
    one_turn = False
    measure_first = False
    keep_recall = False
    _kept = None
    _turn_used = 0
    _turn_steps = 0
    _turn_seen = None
    _pacemaker = None
    _item_tuned = False
    _item_ep = False
    _row_mean = None
    _row_x = None
    _row_family = None
    _recruiting = False
    _gain_tag = None
    _gain_match = None
    _outcome_slots = None
    _context_tag = None
    _tag_state = None

    def __init__(self, action_codes, seed=None, tag=0, *, registers=16, width=16, selection="screen", beat=False,
                 race_size=RACE_SIZE, feedforward_gain=FEEDFORWARD_GAIN, feedforward_floor=FEEDFORWARD_FLOOR,
                 clear_depth=None, body=None, gap="as_built", gap_every_competition=False, encoding_feedback=1.0,
                 tuning="computed", timing=V15_TIMING, familiarity="computed", maturity="count",
                 learning_rate=LEARNING_RATE, write_target="routed", mouth_gap="off", failure_rule="halve",
                 collision_test="median", gate_rule="cusum", surprise_boost=1.0, boost_writes=3,
                 gate_protects="mature", evidence="cusum", protect="graded", failure_write="whole",
                 explore_heat=0.0, heat_rule="surprise", nudge=NUDGE,
                 mouth_avoid=0.0, avoid_keep=0.8, boost_rule="count", bank=0, bank_cap=BANK_CAP,
                 bank_source="senses", bank_gain=None, temperature=None, bank_bells=None, context_weight=0.0,
                 context_split_bar=None, context_consistency=0.0, context_learning="late", context_depression=0.0,
                 split_inherit=True, split_recent=SPLIT_RECENT, merge_context=True, evidence_address="routed",
                 split_recency="clock", split_records=True, context_rule="normalized", merge=True,
                 context_leak=CONTEXT_LEAK, context_mode="drive", context_gain=CONTEXT_GAIN,
                 recruit_quench=RECRUIT_QUENCH, mismatch_bar=MISMATCH_BAR, gain_rule="usual",
                 gain_dead=0.0, imprint="all", gain_split="recruit", row_rule="rewarded", sibling_bar=None,
                 gain_up=0.0, fit_dead=0.0, failure_home="none", in_use_source="flag", split_room="evict",
                 split_no_room="halve", gain_bar=0.5, gain_neutral=0.85, row_rate=0.5, merge_rows="keep",
                 gain_ramp=None, row_fail="all", sure_line=None, sibling_recency=False, awaken=0.0, awaken_bar=None,
                 class_chord=0.0, readiness_echo=0.0, claim_bells=0.0, claim_center="slot",
                 recruit_exclude="none", deep_floor=None, deep_bar=0.6, deep_ramp=0.2, born_open=False,
                 first_sure=False, boost_scope="lit", surprise_tau=None, read_exponent=1.0, strike_depression=0.0,
                 strike_recovery=50.0, row_center=0.0, avoid_scope="unsure", drift_step="euler", sparse_recheck=0,
                 recency_period=None, row_average=None, write_gate=None, succ_rate=0.2, write_floor=0.0, place_judge=None, gate_sharpness=None, failure_credit=None, bell_omega=None, gate_phase=False,
                 bank_copies=None, read_floor=None, row_rpe=False, read_floor_source="band", read_pool=None,
                 read_value="hard", read_pool_prior=0.0, recency_break=None, row_tie=None, family_credit=None,
                 recruit_guard=None, count_births=False, adapt_clock=None, bank_temperature=None, bank_strike="relax",
                 phase_tick=None, read_phase=False, sparse_gram=False, sparse_recheck_max=0, sparse_mouth_push=False,
                 phase_bells=None, bias_line=None, line_race=None, cycle=None, answer_bound=None,
                 answer_bound_form="rescale", answer_bound_power=2, write_keys="all", pacemaker=None,
                 pacemaker_noise=True, failure_cut=None, clear_form=None, one_turn=False, measure_first=False,
                 keep_recall=False, bank_target="monopole"):
        if selection not in ("screen", "physical"):
            raise ValueError(f"selection must be 'screen' or 'physical', not {selection!r}")
        if gap not in GAP_MODES:
            raise ValueError(f"gap must be one of {GAP_MODES}, not {gap!r}")
        self.gap = gap
        self.gap_every_competition = bool(gap_every_competition)
        self.encoding_feedback = float(encoding_feedback)
        if tuning not in TUNINGS:
            raise ValueError(f"tuning must be one of {TUNINGS}, not {tuning!r}")
        self.tuning = tuning
        timing = Timing(*timing)
        if timing.record > min(timing.race, timing.recall, timing.learn) or timing.record < timing.record_every:
            raise ValueError(f"the recorded end ({timing.record} steps) must fit in every window: {timing}")
        self.timing = timing
        if familiarity not in FAMILIARITIES:
            raise ValueError(f"familiarity must be one of {FAMILIARITIES}, not {familiarity!r}")
        if familiarity == "race" and selection != "physical":
            raise ValueError("familiarity='race' needs selection='physical' (the race must include every register)")
        if maturity not in MATURITIES:
            raise ValueError(f"maturity must be one of {MATURITIES}, not {maturity!r}")
        if maturity == "trace" and tuning == "computed":
            raise ValueError("maturity='trace' needs keys learned by the Hebbian trace (tuning='hebbian')")
        self.familiarity = familiarity
        self.learning_rate = float(learning_rate)
        if write_target not in WRITE_TARGETS:
            raise ValueError(f"write_target must be one of {WRITE_TARGETS}, not {write_target!r}")
        self.write_target = write_target
        if mouth_gap not in MOUTH_GAPS:
            raise ValueError(f"mouth_gap must be one of {MOUTH_GAPS}, not {mouth_gap!r}")
        self.mouth_gap = mouth_gap
        if failure_rule not in FAILURE_RULES:
            raise ValueError(f"failure_rule must be one of {FAILURE_RULES}, not {failure_rule!r}")
        self.failure_rule = failure_rule
        if collision_test not in COLLISION_TESTS:
            raise ValueError(f"collision_test must be one of {COLLISION_TESTS}, not {collision_test!r}")
        if beat and selection != "screen":
            raise ValueError("the beat is only built for selection='screen' (the version with physical selection "
                             "has not been designed or tested)")
        if body is None:
            if seed is None:
                raise ValueError("give a seed to grow a body from (or pass a grown body)")
            body = Body.grow(width, registers, [seed, 101], [seed, 202, tag])
        self.body = body
        self.action_codes = np.asarray(action_codes)
        if self.action_codes.shape[1] != body.width:
            raise ValueError(f"the action codes have {self.action_codes.shape[1]} sites, the body {body.width}")
        self.selection = selection
        self.beat = bool(beat)
        self.race_size = race_size
        self.clear_depth = CLEAR_DEPTH[selection] if clear_depth is None else clear_depth

        # The living substrate, born in a random state (drawn from the body's own generator) and never reset.
        self.substrate = Substrate(body, random_start_state(body.rng, 1, body.n_units))
        # THE NUMERICS (DESIGN 11.145; dynamics.py, THE RATE STEP and THE ACTIVE-SET CHECK): how the trajectory is
        # computed, not what the organism does. "euler" and 0 are the steps every run before 11.145 used.
        if drift_step not in DRIFT_STEPS:
            raise ValueError(f"drift_step must be one of {DRIFT_STEPS}, not {drift_step!r}")
        if int(sparse_recheck) < 0:
            raise ValueError(f"sparse_recheck must be >= 0, not {sparse_recheck!r}")
        self.drift_step, self.sparse_recheck = drift_step, int(sparse_recheck)
        self.substrate.drift_step, self.substrate.sparse_recheck = self.drift_step, self.sparse_recheck
        # THE QUIET FIELD, CACHED and PIECES THAT LENGTHEN (DESIGN 11.196; dynamics.py): how the active-set check is
        # computed (with sparse_recheck > 0, active-set runs only). False and 0 are the check as 11.145 built it.
        if int(sparse_recheck_max) < 0 or (int(sparse_recheck_max) > 0 and int(sparse_recheck) == 0):
            raise ValueError("sparse_recheck_max is >= 0, and > 0 only with sparse_recheck > 0")
        if bool(sparse_gram) and int(sparse_recheck) == 0:
            raise ValueError("sparse_gram needs sparse_recheck > 0 (it caches the active-set check)")
        self.sparse_gram, self.sparse_recheck_max = bool(sparse_gram), int(sparse_recheck_max)
        self.substrate.sparse_gram, self.substrate.sparse_recheck_max = self.sparse_gram, self.sparse_recheck_max
        if sparse_mouth_push not in (False, True, "live"):
            raise ValueError("sparse_mouth_push is False, True (the per-piece push) or 'live' (the live mouth loop)")
        if sparse_mouth_push and not bool(sparse_gram):
            raise ValueError("sparse_mouth_push needs sparse_gram (it is part of the cached check)")
        self.sparse_mouth_push = self.substrate.sparse_mouth_push = sparse_mouth_push   # off: 11.196 (b); "live": (d)
        # THE TEMPERATURE (DESIGN 11.95): None is v15's TEMP. Every unit's thermal noise scales with it; the mouth's heat
        # (explore_heat) multiplies on top, and the slow bank's own temperature follows it.
        self.temperature = TEMP if temperature is None else float(temperature)
        if bank_temperature is not None and not bank_temperature > 0.0:
            raise ValueError("bank_temperature must be None or > 0")
        self.bank_temperature = None if bank_temperature is None else float(bank_temperature)   # (11.190): before the bank is grown
        if temperature is not None:
            self.substrate.temperature_scale = self.temperature / TEMP
        self.bank = int(bank)
        if bank_source not in BANK_SOURCES:
            raise ValueError(f"bank_source must be one of {BANK_SOURCES}, not {bank_source!r}")
        self.bank_source = bank_source
        # bank_bells: how many log-spaced rates (3^0 ... 3^-(bells-1) per presentation); None: BANK_RATES (6)
        self.bank_rates = BANK_RATES if bank_bells is None else tuple(3.0 ** -k for k in range(int(bank_bells)))
        if bank_copies is not None and (bank_source != "slots" or int(bank_copies) < 1):
            raise ValueError("bank_copies needs bank_source 'slots' and at least 1 copy")
        self.bank_copies = None if bank_copies is None else int(bank_copies)   # `bank_copies` above (11.146)
        if bell_omega is not None and (bank_source != "slots" or len(bell_omega) != len(self.bank_rates)):
            raise ValueError("bell_omega needs bank_source 'slots' and one frequency per rate band")
        self.bell_omega = None if bell_omega is None else tuple(float(w) for w in bell_omega)   # (11.162)
        if bank_strike not in ("relax", "add") or (bank_strike == "add" and bank_source != "slots"):
            raise ValueError("bank_strike is 'relax' or 'add' (the latter with bank_source 'slots')")
        self.bank_strike = bank_strike                                           # `bank_strike` above (11.193)
        dynamics.resolve_bank_target(bank_target)                                # E3: strict validation
        if bank_target != "monopole" and bank_source != "slots":
            raise ValueError("bank_target != 'monopole' requires bank_source='slots'")
        self.substrate.bank_target = bank_target                                 # E2: single source of truth on Substrate
        if phase_tick is not None and (bank_source != "slots" or len(phase_tick) != len(self.bank_rates)):
            raise ValueError("phase_tick needs bank_source 'slots' and one angle per rate band")
        self.phase_tick = None if phase_tick is None else tuple(float(t) for t in phase_tick)   # (11.193)
        if read_phase and (bank_source != "slots" or phase_tick is None or bell_omega is not None):
            raise ValueError("read_phase needs bank_source 'slots' and phase_tick, without bell_omega")
        self.read_phase = bool(read_phase)                                       # `read_phase` above (11.193)
        if phase_bells is not None and (bank_source != "slots" or len(phase_bells) != len(self.bank_rates)
                                        or phase_tick is not None or read_phase or bell_omega is not None
                                        or bank_strike != "relax" or bank_copies is not None):
            raise ValueError("phase_bells needs bank_source 'slots', one angle per rate band and the relaxing strike, "
                             "without phase_tick, read_phase, bell_omega or bank_copies (it brings its own row)")
        self.phase_bells = None if phase_bells is None else tuple(float(t) for t in phase_bells)   # (11.198)
        self._p_tu, self._adapt_held = PRESENTATION_TU, ADAPT_HELD     # `cycle` "exact" above (11.209), before the bank
        if cycle == "exact":
            t = self.timing
            self._p_tu = (t.gap + t.race + t.tune + t.recall + 2 * t.learn) * DT
            held = 2 * t.learn * DT if float(context_weight) > 0.0 else 0.0
            self._adapt_held = self._p_tu / (self._p_tu - held)
        if self.bank:
            default = {"hidden": BANK_GAIN_HIDDEN, "slots": BANK_CHANNEL}.get(bank_source, BANK_GAIN)
            gain = default if bank_gain is None else float(bank_gain)
            self._grow_bank(self.bank, float(bank_cap), seed, tag, gain)
        self.context_weight = float(context_weight)
        self.context_split_bar = None if context_split_bar is None else float(context_split_bar)
        self.context_consistency = float(context_consistency)
        self.substrate.context_consistency = self.context_consistency
        if context_learning not in CONTEXT_LEARNINGS:
            raise ValueError(f"context_learning must be one of {CONTEXT_LEARNINGS}, not {context_learning!r}")
        if context_depression < 0.0 or (context_depression > 0.0 and (context_weight <= 0.0 or evidence != "physical")):
            raise ValueError("context_depression must be >= 0, and > 0 only with a context and evidence='physical'")
        self.context_learning, self.context_depression = context_learning, float(context_depression)
        # KNOCK-OUT SWITCHES (DESIGN 11.102, the stage-closure audit; diagnostics only, the defaults are the organism):
        # split_inherit=False, the split's newborn keeps the key its own race tuned instead of copying its parent's;
        # split_recent=None, a split needs no recent reward; merge_context=False, merging ignores the context.
        self.split_inherit = bool(split_inherit)
        self.split_recent = None if split_recent is None else int(split_recent)
        if evidence_address not in EVIDENCE_ADDRESSES:
            raise ValueError(f"evidence_address must be one of {EVIDENCE_ADDRESSES}, not {evidence_address!r}")
        if evidence_address in LIT_ADDRESSES and evidence != "physical":
            raise ValueError("evidence_address='lit' needs evidence='physical' (the slow units)")
        if split_recency not in SPLIT_RECENCIES:
            raise ValueError(f"split_recency must be one of {SPLIT_RECENCIES}, not {split_recency!r}")
        self.evidence_address, self.split_recency, self.split_records = evidence_address, split_recency, bool(split_records)
        if context_rule not in CONTEXT_RULES:
            raise ValueError(f"context_rule must be one of {CONTEXT_RULES}, not {context_rule!r}")
        if context_rule == "leaky" and (context_consistency != 0.0 or context_learning != "eligibility"):
            raise ValueError("context_rule='leaky' carries consistency in the rows' length (context_consistency=0) and "
                             "needs context_learning='eligibility'")
        self.context_rule = context_rule
        self.context_leak = float(context_leak)            # "leaky": how much of the row a rewarded write keeps
        if context_mode not in CONTEXT_MODES:
            raise ValueError(f"context_mode must be one of {CONTEXT_MODES}, not {context_mode!r}")
        if context_mode == "gain" and (context_learning != "eligibility" or evidence != "physical"
                                       or not 0.0 < context_gain < 1.0):
            raise ValueError("context_mode='gain' needs context_learning='eligibility', evidence='physical' and "
                             "0 < context_gain < 1 (the input gain stays positive)")
        self.context_mode, self.context_gain = context_mode, float(context_gain)
        self.recruit_quench, self.mismatch_bar = float(recruit_quench), float(mismatch_bar)
        if gain_rule not in GAIN_RULES:
            raise ValueError(f"gain_rule must be one of {GAIN_RULES}, not {gain_rule!r}")
        self.gain_rule = gain_rule
        if imprint not in ("all", "recruited") or not 0.0 <= gain_dead < 1.0:
            raise ValueError("imprint must be 'all' or 'recruited', and 0 <= gain_dead < 1")
        self.gain_dead, self.imprint = float(gain_dead), imprint
        if gain_split not in GAIN_SPLITS:
            raise ValueError(f"gain_split must be one of {GAIN_SPLITS}, not {gain_split!r}")
        self.sibling_bar = None if sibling_bar is None else float(sibling_bar)   # `sibling_bar` above (11.175)
        self.gain_split = gain_split
        if row_rule not in ROW_RULES or (row_rule == "contrastive" and context_mode != "gain"):
            raise ValueError(f"row_rule must be one of {ROW_RULES} ('contrastive' needs context_mode='gain')")
        self.row_rule = row_rule
        if gain_up < 0.0 or not 0.0 <= fit_dead < 1.0 or (gain_up > 0.0 and gain_rule not in ("distance", "bar")):
            raise ValueError("gain_up >= 0 (with gain_rule 'distance' or 'bar') and 0 <= fit_dead < 1")
        self.gain_up, self.fit_dead = float(gain_up), float(fit_dead)
        if failure_home not in FAILURE_HOMES or (failure_home != "none" and gain_rule not in ("distance", "bar")):
            raise ValueError(f"failure_home must be one of {FAILURE_HOMES} ('gate', 'gate_split' need gain_rule "
                             "'distance' or 'bar')")
        self.failure_home = failure_home
        if in_use_source not in IN_USE_SOURCES:
            raise ValueError(f"in_use_source must be one of {IN_USE_SOURCES}, not {in_use_source!r}")
        self.in_use_source = in_use_source
        if split_room not in SPLIT_ROOMS:
            raise ValueError(f"split_room must be one of {SPLIT_ROOMS}, not {split_room!r}")
        self.split_room = split_room
        if split_no_room not in SPLIT_NO_ROOMS:
            raise ValueError(f"split_no_room must be one of {SPLIT_NO_ROOMS}, not {split_no_room!r}")
        self.split_no_room = split_no_room
        if gain_rule == "bar" and (not 0.0 < gain_bar < 1.0 or not 1.0 - context_gain <= gain_neutral <= 1.0 + gain_up):
            raise ValueError("gain_rule 'bar' needs 0 < gain_bar < 1 and 1 - context_gain <= gain_neutral <= 1 + gain_up")
        if not 0.0 < row_rate <= 1.0 or (row_rule == "delta" and context_mode != "gain"):
            raise ValueError("0 < row_rate <= 1; row_rule 'delta' needs context_mode 'gain'")
        self.gain_bar, self.gain_neutral, self.row_rate = float(gain_bar), float(gain_neutral), float(row_rate)
        if merge_rows not in MERGE_ROWS:
            raise ValueError(f"merge_rows must be one of {MERGE_ROWS}, not {merge_rows!r}")
        if gain_ramp is not None and not 0.0 < gain_ramp <= 1.0 - gain_bar:
            raise ValueError("gain_ramp is None or 0 < gain_ramp <= 1 - gain_bar")
        self.gain_ramp = None if gain_ramp is None else float(gain_ramp)
        if row_fail not in ROW_FAILS:
            raise ValueError(f"row_fail must be one of {ROW_FAILS}, not {row_fail!r}")
        if row_fail in ("sure_place", "place") and context_mode != "gain":
            raise ValueError(f"row_fail {row_fail!r} needs context_mode 'gain' (the places are the gain's onset readings)")
        self.row_fail = row_fail
        self.sure_line = PROTECT_ABOVE if sure_line is None else float(sure_line)
        if sibling_recency and split_recency != "unit":
            raise ValueError("sibling_recency needs split_recency 'unit' (the reward trace)")
        self.sibling_recency = bool(sibling_recency)
        if awaken and context_mode != "gain":
            raise ValueError("awaken needs context_mode 'gain' (the rows)")
        self.awaken = float(awaken)
        self.awaken_bar = None if awaken_bar is None else float(awaken_bar)
        if class_chord and (context_mode != "gain" or awaken):
            raise ValueError("class_chord needs context_mode 'gain' and no awaken")
        self.class_chord = float(class_chord)
        self.oracle_class = None
        if readiness_echo and (context_mode != "gain" or gain_rule != "bar" or awaken):
            raise ValueError("readiness_echo needs context_mode 'gain', gain_rule 'bar' and no awaken")
        self.readiness_echo = float(readiness_echo)
        if claim_bells and (context_mode != "gain" or gain_rule != "bar" or awaken or class_chord or readiness_echo):
            raise ValueError("claim_bells needs context_mode 'gain', gain_rule 'bar', and none of awaken, class_chord, "
                             "readiness_echo")
        self.claim_bells = float(claim_bells)
        if claim_center not in CLAIM_CENTERS:
            raise ValueError(f"claim_center must be one of {CLAIM_CENTERS}, not {claim_center!r}")
        self.claim_center = claim_center
        if recruit_exclude not in RECRUIT_EXCLUDES or (recruit_exclude != "none" and gain_split != "sibling"):
            raise ValueError(f"recruit_exclude must be one of {RECRUIT_EXCLUDES} ('marked' needs gain_split 'sibling')")
        self.recruit_exclude = recruit_exclude
        if deep_floor is not None:
            corner = gain_bar + (1.0 - gain_bar if gain_ramp is None else gain_ramp)
            if gain_rule != "bar" or not 0.0 < deep_floor < 1.0 - context_gain or deep_bar < corner or deep_ramp <= 0.0:
                raise ValueError("deep_floor needs gain_rule 'bar', 0 < deep_floor < 1 - context_gain, deep_bar at or "
                                 "past the floor's corner (gain_bar + ramp) and deep_ramp > 0")
            self.deep_floor, self.deep_bar, self.deep_ramp = float(deep_floor), float(deep_bar), float(deep_ramp)
        if born_open and (surprise_boost == 1.0 or boost_rule != "count"):
            raise ValueError("born_open needs a surprise boost (surprise_boost != 1) with boost_rule 'count'")
        self.born_open = bool(born_open)
        if first_sure and (split_recency != "unit" or split_recent is None):
            raise ValueError("first_sure needs split_recency 'unit' and a split_recent time (the slot's reward trace)")
        self.first_sure = bool(first_sure)
        if boost_scope not in BOOST_SCOPES or (boost_scope == "own" and boost_rule != "count"):
            raise ValueError(f"boost_scope must be one of {BOOST_SCOPES} ('own' needs boost_rule 'count')")
        self.boost_scope = boost_scope
        if surprise_tau is not None and (evidence != "physical" or not surprise_tau > 0.0):
            raise ValueError("surprise_tau needs evidence 'physical' and a positive time (in presentations)")
        self.surprise_tau = None if surprise_tau is None else float(surprise_tau)
        if recency_period is not None and (split_recency != "unit" or split_recent is None
                                           or not recency_period > 0.0 or not context_weight > 0.0):
            raise ValueError("recency_period needs split_recency 'unit', a split_recent time, context_weight > 0 and a "
                             "positive number of periods")
        self.recency_period = None if recency_period is None else float(recency_period)
        if row_average is not None and (row_rule != "delta" or not 0.0 < row_average <= row_rate):
            raise ValueError("row_average needs row_rule 'delta' and 0 < row_average <= row_rate (the floor of the step)")
        self.row_average = None if row_average is None else float(row_average)
        if write_gate not in WRITE_GATES or (write_gate is not None and (not bank or strike_depression > 0.0
                                                                          or not 0.0 < succ_rate <= 1.0
                                                                          or not 0.0 <= write_floor <= 1.0)):
            raise ValueError(f"write_gate must be one of {WRITE_GATES} (a bank, no strike_depression, 0 < succ_rate <= 1, "
                             "0 <= write_floor <= 1)")
        self.write_gate, self.succ_rate, self.write_floor = write_gate, float(succ_rate), float(write_floor)
        if write_gate == "bells" and (context_mode != "gain" or bank_source != "slots"):
            raise ValueError("write_gate 'bells' reads each slot's bells against their slow averages: it needs context_mode "
                             "'gain' and bank_source 'slots'")
        if place_judge not in PLACE_JUDGES or (place_judge is not None and (context_mode != "gain"
                                                                         or evidence != "physical")):
            raise ValueError(f"place_judge must be one of {PLACE_JUDGES} (needs context_mode 'gain', evidence 'physical')")
        self.place_judge = place_judge
        if gate_sharpness is not None and (write_gate != "bells" or not float(gate_sharpness) > 0.0):
            raise ValueError("gate_sharpness needs write_gate 'bells' and a positive exponent")
        self.gate_sharpness = None if gate_sharpness is None else float(gate_sharpness)
        if failure_credit not in FAILURE_CREDITS or (failure_credit is not None and evidence_address not in LIT_ADDRESSES):
            raise ValueError(f"failure_credit must be one of {FAILURE_CREDITS} (needs evidence_address 'lit')")
        self.failure_credit = failure_credit
        if gate_phase and (write_gate != "bells" or bell_omega is None or (bank_copies or 1) != 1):
            raise ValueError("gate_phase needs write_gate 'bells', bell_omega and one bank copy")
        self.gate_phase = bool(gate_phase)
        if not read_exponent >= 0.0:
            raise ValueError("read_exponent must be >= 0 (1: the loss channel as built)")
        self.read_exponent = float(read_exponent)
        if read_floor is not None and (not read_floor > 0.0 or not bank):
            raise ValueError("read_floor needs a bank and k > 0 (None: every bell heard, as built)")
        self.read_floor = None if read_floor is None else float(read_floor)   # `read_floor` above (11.150)
        if row_rpe and row_rule != "delta":
            raise ValueError("row_rpe needs row_rule 'delta'")
        self.row_rpe = bool(row_rpe)                                          # `row_rpe` above (11.151)
        if (read_floor_source not in ("band", "thermal") or read_value not in ("hard", "excess")
                or not read_pool_prior >= 0.0 or (read_pool is not None and (not read_pool > 0.0 or not bank))):
            raise ValueError("read_floor_source 'band' or 'thermal'; read_value 'hard' or 'excess'; read_pool > 0 with a "
                             "bank; read_pool_prior >= 0")
        self.read_floor_source, self.read_value = read_floor_source, read_value   # `read_pool` above (11.152)
        self.read_pool = None if read_pool is None else float(read_pool)
        self.read_pool_prior = float(read_pool_prior)
        if row_tie not in ROW_TIES or (row_tie is not None and not bank):
            raise ValueError(f"row_tie must be one of {ROW_TIES} (with a bank)")
        self.row_tie = row_tie                                                 # `row_tie` above (11.171)
        if recency_break not in (None, "clip") or (recency_break is not None and recency_period is None):
            raise ValueError("recency_break must be None or 'clip' (with recency_period)")
        self.recency_break = recency_break                                     # `recency_break` above (11.152)
        if family_credit not in FAMILY_CREDITS or (family_credit is not None and (
                context_mode != "gain" or evidence != "physical")):
            raise ValueError(f"family_credit must be one of {FAMILY_CREDITS} (needs context_mode 'gain' and evidence "
                             "'physical')")
        self.family_credit = family_credit                                     # `family_credit` above (11.181)
        if recruit_guard not in RECRUIT_GUARDS or (recruit_guard is not None and (
                context_mode != "gain" or gain_split != "sibling" or evidence != "physical")):
            raise ValueError(f"recruit_guard must be one of {RECRUIT_GUARDS} (needs context_mode 'gain', gain_split "
                             "'sibling' and evidence 'physical')")
        self.recruit_guard = recruit_guard                                     # `recruit_guard` above (11.181)
        self.count_births = bool(count_births)                                 # `count_births` above (11.181)
        if adapt_clock is not None and not (adapt_clock > 0.0 and context_mode == "gain" and bank):
            raise ValueError("adapt_clock must be None or > 0 (needs context_mode 'gain' and a bank)")
        self.adapt_clock = None if adapt_clock is None else float(adapt_clock)  # `adapt_clock` above (11.187)
        if self.recruit_guard is not None:
            self._born_t = np.full(self.body.registers, -np.inf)               # never born in this life: no chance held
        if not (0.0 <= strike_depression < 1.0) or not strike_recovery > 0.0 or (
                strike_depression > 0.0 and not (self.bank and bank_source == "slots")):
            raise ValueError("strike_depression must be in [0, 1) (> 0 only with a slots bank) and strike_recovery > 0")
        self.strike_depression, self.strike_recovery = float(strike_depression), float(strike_recovery)
        if self.strike_depression > 0.0:                # `strike_depression` above (11.142): every slot starts full
            self.substrate.bank_resource = np.ones(self.body.registers)
            self.substrate.resource_use = -math.log(1.0 - self.strike_depression) / STRIKE_INTEGRAL
            self.substrate.resource_tau = self.strike_recovery * self._p_tu
        if not (row_center == 0.0 or row_center >= 1.0) or (row_center > 0.0 and (
                context_mode != "gain" or class_chord > 0.0 or readiness_echo > 0.0 or awaken > 0.0)):
            raise ValueError("row_center must be 0 or >= 1 onsets (> 0 needs context_mode 'gain', without class_chord, "
                             "readiness_echo or awaken)")
        self.row_center = float(row_center)
        if bias_line is not None and not (0.0 < float(bias_line) < 1.0 and self.row_center > 0.0
                                          and row_rule == "delta" and gain_rule == "bar"):
            raise ValueError("bias_line must be None or in (0, 1), with row_center > 0, row_rule 'delta' and gain_rule "
                             "'bar' (11.203)")
        self.bias_line = None if bias_line is None else float(bias_line)
        if line_race not in (None, "context") or (line_race is not None and self.bias_line is None):
            raise ValueError("line_race must be None or 'context' (with bias_line, 11.207)")
        self.line_race = line_race                                          # `line_race` above (11.207)
        if cycle not in (None, "uniform", "exact", "clock", "held"):
            raise ValueError("cycle must be None, 'uniform' (11.208), 'exact' (11.209), or 'clock' or 'held' (11.211)")
        self.cycle = cycle                                                  # `cycle` above (11.208)
        if answer_bound is not None and not float(answer_bound) > 0.0:
            raise ValueError("answer_bound must be None or a positive number (11.215)")
        self.answer_bound = None if answer_bound is None else float(answer_bound)   # `answer_bound` above (11.215)
        if answer_bound_form not in ("rescale", "gain", "length"):
            raise ValueError("answer_bound_form must be 'rescale' or 'gain' (11.215) or 'length' (11.305)")
        if answer_bound_form == "length" and answer_bound is None:
            raise ValueError("answer_bound_form 'length' needs answer_bound, the length (11.305)")
        if failure_cut is not None and not 0.0 <= float(failure_cut) <= 1.0:
            raise ValueError("failure_cut must be None or a fraction between 0 and 1 (11.305)")
        if clear_form not in (None, "whole"):
            raise ValueError("clear_form must be None or 'whole' (11.305)")
        if (failure_cut is not None or clear_form is not None) and evidence != "physical":
            raise ValueError("failure_cut and clear_form act on the physical failure rule: evidence 'physical' (11.305)")
        self.failure_cut = None if failure_cut is None else float(failure_cut)     # `failure_cut` above (11.305)
        self.clear_form = clear_form                                                # `clear_form` above (11.305)
        if int(answer_bound_power) != answer_bound_power or int(answer_bound_power) < 1:
            raise ValueError("answer_bound_power must be a positive integer (11.215)")
        self.answer_bound_form = answer_bound_form                          # `answer_bound_form` above (11.215)
        self.answer_bound_power = int(answer_bound_power)
        if write_keys not in ("all", "none"):
            raise ValueError("write_keys must be 'all' or 'none' (11.233)")
        self.write_keys = write_keys                                        # `write_keys` above (11.233)
        if pacemaker is not None and (cycle != "exact" or int(pacemaker) != pacemaker or int(pacemaker) < 2):
            raise ValueError("pacemaker must be None or a number of units, at least 2, with cycle 'exact' (11.236)")
        self.pacemaker = None if pacemaker is None else int(pacemaker)      # `pacemaker` above (11.236)
        self.pacemaker_noise = bool(pacemaker_noise)
        self._pacemaker = (None if pacemaker is None else
                           Pacemaker(self.timing, seed, tag, units=self.pacemaker, noise=self.pacemaker_noise))
        if one_turn and cycle != "exact":
            raise ValueError("one_turn needs cycle 'exact' (11.343)")
        self.one_turn = bool(one_turn)                                      # `one_turn` above (11.343)
        if measure_first and cycle != "exact":
            raise ValueError("measure_first needs cycle 'exact' (11.350)")
        # `measure_first` (11.350, step L0; off as built): the two learning runs of an item are made before its outcome
        # is known, nudged toward the action just produced, and what they measured is kept. A reward then writes it; a
        # failure cuts the answer as before and the kept measurement is dropped. The outcome still comes at once.
        # `measure_first` "peek" (11.353): a CONTROL, NOT PHYSICS. The world's answer is looked at before the learning
        # runs: an item that will be rewarded is measured as with `measure_first`, an item that will fail gets its two
        # runs without the nudge (the idle runs as built), before the outcome. It shows what the changed order does
        # without the rehearsal of a wrong answer. It asks the world twice, so the world's answer must be a pure function.
        self.measure_first = "peek" if measure_first == "peek" else bool(measure_first)
        # `keep_recall` (11.353, step K0; off as built): at the recall's end the organism keeps each home's power and the
        # time. Until something other than the learning runs of `measure_first` moves the state (a search, an idle run),
        # the outcome's bookkeeping reads which homes are lit from what was kept (_home_power), and it reads the time as
        # the recall's end plus whatever has run since those learning runs (_outcome_now). As built nothing runs between
        # the action and the outcome, so alone the option changes nothing; with `measure_first` the outcome no longer
        # reads the state and the time that the learning runs leave.
        self.keep_recall = bool(keep_recall)
        self._kept = None
        tm = self.timing
        self._turn_steps = tm.gap + tm.race + tm.tune + tm.recall + 2 * tm.learn
        self._turn_used, self._turn_seen = 0, {}
        if self._complex_rows and (getattr(self, "read_pool", None) is None or getattr(self, "row_tie", None) is not None
                                or (self.row_center > 0.0 and self.bias_line is None)
                                or getattr(self, "claim_bells", 0.0) > 0.0 or getattr(self, "class_chord", 0.0) > 0.0
                                or getattr(self, "readiness_echo", 0.0) > 0.0 or getattr(self, "awaken", 0.0) > 0.0
                                or getattr(self, "place_judge", None) is not None
                                or getattr(self, "row_fail", "all") in ("sure_place", "place")):
            raise ValueError("read_phase (11.193) and phase_bells (11.198) need read_pool and do not yet support row_tie, "
                             "row_center (except with bias_line, 11.203), claim_bells, class_chord, readiness_echo, "
                             "awaken, place_judge or row_fail 'sure_place'/'place'")
        if avoid_scope not in ("unsure", "young", "family") or (avoid_scope != "unsure" and not mouth_avoid > 0.0):
            raise ValueError("avoid_scope must be 'unsure', 'young' or 'family' (the last two need mouth_avoid > 0)")
        self.avoid_scope = avoid_scope
        if avoid_scope != "unsure":                     # `avoid_scope` above (11.144)
            self._answer_young = np.ones(self.body.registers, dtype=bool)
            self._held_action = np.full(self.body.registers, -1, dtype=np.int64)
        if gain_split == "sibling" and gain_rule != "bar":
            raise ValueError("gain_split 'sibling' needs gain_rule 'bar' (the proven bar is gain_bar)")
        # the recency unit's time constant: SPLIT_RECENT presentations of the trajectory's time (None: no guard)
        self._recency_tau = None if self.split_recent is None else self.split_recent * self._p_tu
        self.context_log = []                     # (trial, rewarded, context match, outcome-records cosine)
        self._trials = 0
        self._last_rewarded = {}                    # register -> the trial of its last reward (the split's recency)
        self.crossing_log = []                      # (trial, register, outcome-records cosine) at each surprise crossing
        if self.context_weight > 0.0:
            if not (self.bank and bank_source == "slots" and familiarity == "race"):
                raise ValueError("context_weight > 0 needs a slots bank (bank_source='slots') and familiarity='race'")
            n_hidden = self.body.n_units - self.body.first_hidden
            self.body.context_in = np.zeros((n_hidden, self.bank), dtype=np.complex128)   # no context until learned
            self.body.context_trace = np.zeros(n_hidden)
            self.body.context_success = np.zeros((self.body.registers, self.bank), dtype=np.complex128)
            self.body.context_failure = np.zeros((self.body.registers, self.bank), dtype=np.complex128)
            self.body.context_usual = np.zeros((self.body.registers, self.bank), dtype=np.complex128)
            self.body.context_success_n = np.zeros(self.body.registers)
            self.body.ctx_w = np.zeros((self.body.registers, self.bank + (CLASS_CHORD_N if self.class_chord > 0.0 else 0)
                                        + (self.body.registers if self.readiness_echo > 0.0 else 0)
                                        + (self.body.registers if self.claim_bells > 0.0 else 0)),
                                       dtype=np.complex128 if self._complex_rows else float)   # (11.193, 11.198)
            if self.bias_line is not None:                                  # `bias_line` above (11.203)
                self.body.bias_w = np.zeros(self.body.registers)            # each row's weight on the line
            if self.claim_bells > 0.0:                                      # `claim_bells` above (11.123)
                self._claim = np.zeros(self.body.registers)
                self._claim_mean = np.zeros(self.body.registers)
                self._claim_t = 0.0
                self._claim_read = CONTEXT_SCALE * (1.0 - math.exp(-CLAIM_RATE)) / (1.0 - math.exp(-1.0))
            #                                                               context_mode "gain": one real row per slot
            self.body.ctx_usual = np.zeros(self.body.registers)           # its usual match on rewarded trials
            if self.row_average is not None:                              # `row_average` above: writes since birth
                self.body.row_writes = np.zeros(self.body.registers)
            self.body.reward_trace = np.zeros(self.body.registers)        # split_recency="unit" (11.103)
            self.body.reward_trace_t = np.zeros(self.body.registers)      # when each trace was last set (time units)
            if self.recency_period is not None:                           # `recency_period` above
                # each slot's usual gap between its cue's presentations (time units), first the as-built window / N
                self.body.cue_period_init = self.split_recent * self._p_tu / self.recency_period
                self.body.cue_period = np.full(self.body.registers, self.body.cue_period_init)
                self.body.cue_heard_t = np.full(self.body.registers, np.nan)   # its cue's last presentation (time)
            self.substrate.context_outcome_rate = OUTCOME_CONTEXT_RATE
            self.substrate.context_length = self.context_weight * self.substrate.key_length
            self.substrate.bank_mean = np.zeros(self.bank, dtype=np.complex128)
            self.substrate.bank_adapt_rate = 1.0 / (CONTEXT_ADAPT * self._p_tu)
            per_rate = np.repeat(np.asarray(self.bank_rates, float), self.bank // len(self.bank_rates))
            self.substrate.context_read = CONTEXT_SCALE * (1.0 - np.exp(-per_rate)) / (1.0 - np.exp(-1.0))
            if self.read_exponent != 1.0:              # `read_exponent` above (11.141): the loss channel's weight to a power
                self.substrate.context_read = CONTEXT_SCALE * (((1.0 - np.exp(-per_rate)) / (1.0 - np.exp(-1.0)))
                                                               ** self.read_exponent)
            if getattr(self, "context_mode", "drive") == "gain" or context_mode == "gain":
                self.substrate.context_length = 0.0      # no added drive: the context acts on excitability only
                self.substrate.amp_mean = np.zeros(self.bank)
        if selection == "physical":
            self.substrate.feedforward_gain = feedforward_gain
            self.substrate.feedforward_floor = feedforward_floor

        if tuning != "computed" and body.key_weight is None:
            # every key starts as a trace the size of its own length (keys.py, THE HEBBIAN TRACE)
            body.key_weight = np.full(body.n_units - body.first_hidden, keys.birth_trace(body.width))
        self._plastic_search = False                    # tuning="hebbian_always": is a learning search running?
        self._last_competition = None                   # (cue, mask, excitability offset) of the last competition
        self.filing = Filing(body, self.action_codes)
        self.filing.merge_context = bool(merge_context)      # knock-out switch (DESIGN 11.102)
        self.filing.merge_enabled = bool(merge)               # False: no duplicate merging at all (DESIGN 11.104)
        self.filing.merge_rows = merge_rows                   # MERGED ROWS above (DESIGN 11.117)
        self.filing.maturity = maturity
        self.filing.collision_test = collision_test
        if gate_rule not in GATE_RULES:
            raise ValueError(f"gate_rule must be one of {GATE_RULES}, not {gate_rule!r}")
        self.filing.gate_rule = gate_rule
        if gate_protects not in ("mature", "established"):
            raise ValueError(f"gate_protects must be 'mature' or 'established', not {gate_protects!r}")
        self.filing.gate_protects = gate_protects
        if evidence not in EVIDENCE_MODES:
            raise ValueError(f"evidence must be one of {EVIDENCE_MODES}, not {evidence!r}")
        self.evidence = evidence
        if protect not in PROTECTS:
            raise ValueError(f"protect must be one of {PROTECTS}, not {protect!r}")
        self.protect = protect
        if failure_write not in FAILURE_WRITES:
            raise ValueError(f"failure_write must be one of {FAILURE_WRITES}, not {failure_write!r}")
        self.failure_write = failure_write
        if heat_rule not in HEAT_RULES:
            raise ValueError(f"heat_rule must be one of {HEAT_RULES}, not {heat_rule!r}")
        if explore_heat < 0.0 or (explore_heat > 0.0 and evidence != "physical"):
            raise ValueError("explore_heat must be >= 0, and > 0 only with evidence='physical' (it reads its slow variables)")
        self.explore_heat, self.heat_rule = float(explore_heat), heat_rule
        if nudge <= 0.0:
            raise ValueError("nudge must be > 0")
        self.nudge = float(nudge)
        if mouth_avoid < 0.0 or (mouth_avoid > 0.0 and evidence != "physical"):
            raise ValueError("mouth_avoid must be >= 0, and > 0 only with evidence='physical' (it reads the confidence)")
        if not 0.0 <= avoid_keep <= 1.0:
            raise ValueError("avoid_keep must be between 0 and 1")
        self.mouth_avoid, self.avoid_keep = float(mouth_avoid), float(avoid_keep)
        self._avoid = {}                                # register -> its transient mouth coupling (mouth_avoid)
        if boost_rule not in BOOST_RULES:
            raise ValueError(f"boost_rule must be one of {BOOST_RULES}, not {boost_rule!r}")
        if boost_rule == "confidence" and evidence != "physical":
            raise ValueError("boost_rule='confidence' needs evidence='physical' (it reads the confidence)")
        self.boost_rule = boost_rule
        self._hot = set()                               # heat_rule="surprise": registers whose gate opened, not yet rewarded
        self._phys_cut = None
        self.surprise_boost, self.boost_writes = float(surprise_boost), int(boost_writes)
        self._boost_left = {}                           # register -> boosted rewarded writes still owed
        self.measurements = Measurements()

        # What the last search left behind. The windows that follow a search (the recall, the learning runs, a read
        # on a given register) run under these settings, so they are kept until the next search replaces them.
        self.current_register = 0                       # the register the trial's learning acts on
        self.last_search_accepted = True                # did the last search accept its winner?
        self.search_quench = np.zeros(body.n_units)     # excitability taken from rejected winners (physical only)
        self.race_set = None                            # the last competition's registers (screen only)

        self.beat_log = []          # one entry per beat check: (learning?, fired?, own match, best re-entry match)
        self.reads_on_given_register = Counter()        # register -> reads made by read_on_register

    # =================================================================================================================
    # PART 1. THE TRIAL: what the world calls
    # =================================================================================================================
    def learn_from_reward(self, cue, mask, is_rewarded):
        """One reward-only learning trial (steps 1-5 at the top of this file). `is_rewarded(action)` is the world's
        answer: True or False. Returns (action, rewarded).

        The order matters and is exactly the order the Gate's protocol uses (v15 gate_life.bandit_episode):
        respond, ask the world, run the evidence gate, then learn.

        WHAT A TRIAL WRITES. One thing happens before the outcome is known: if the search accepted a register, that
        register's key was updated and its presentation count raised (keys.update_key). After the outcome:

            case                                    what is written                     what the trial leaves undone
            ------------------------------------    --------------------------------    ---------------------------
            no register accepted                    nothing                             -
            rewarded                                the learning write toward the       -
                                                    action (key, answer, inner bonds)
            not rewarded, register not mature       the answer couplings halved         -
            not rewarded, mature, gate opens        the answer couplings halved         -
            not rewarded, mature, HOLD              nothing                             the key update and count
            not rewarded, mature, REFILE accepted   the refile search's key update      the original register's key
                                                    and count, on the new register      update and count
                                                    (no answer is written there)
            not rewarded, mature, REFILE found none nothing                             the key update and count

        (The evidence gate only acts on wrong answers: a rewarded trial is always learned as usual.) An undo rewinds
        only couplings, counts and in-use flags: the clock and last-use records keep the trial (filing.undo_trial).
        If the beat fired during a learning trial, see _routed_beat: the learning write that follows is weak."""
        self._item_ep = False                               # `cycle` above (11.208)
        _, action, register = self.respond(cue, mask)
        self._produced_action = int(action)
        self._trial_cue = (np.atleast_2d(cue), np.atleast_2d(mask))
        self._kept = None
        if getattr(self, "keep_recall", False):             # `keep_recall` above (11.353): the recall's end
            t_recall = float(self.substrate.elapsed)
            self._kept = (self._home_power().copy(), t_recall, t_recall)
        measured = None
        first = getattr(self, "measure_first", False)
        if first:                                           # `measure_first` above (11.350): before the outcome
            if first == "peek" and not bool(is_rewarded(action)):      # the control (11.353): not physics
                if self.last_search_accepted and (self.write_target != "lit" or self._lit_now()):
                    self._idle_learn(cue, mask)             # where _measure_toward would have made its runs
                    self._item_ep = True
            else:
                measured = self._measure_toward(cue, mask, self.action_codes[action])
            if self._kept is not None and self._item_ep:
                # the runs do not end what was kept; a passive count of how often the lit set moved across them
                power, t_recall, _ = self._kept
                before = [int(m) for m in np.flatnonzero(power > self.substrate.lit_threshold)]
                self._kept = None
                after = self._lit_now()                     # the state now
                self._kept = (power, t_recall, float(self.substrate.elapsed))
                if after != before:
                    self.filing.count_event("address_moved")
                    self.filing.count_event("address_moved_none" if not after else
                                            "address_moved_multi" if len(after) > 1 else "address_moved_other")
        rewarded = bool(is_rewarded(action))
        self._trials += 1
        if self.recency_period is not None:                 # `recency_period` above: before any reading of the trace
            self._hear_own_cue(cue, mask)                   # (`recency_break` above: the gaps held until after them)
        accepted = self.last_search_accepted
        # who the outcome reaches (THE SLOW UNITS' ADDRESS above): the routed register, or every slot lit right now
        slots = self._outcome_address(int(register)) if accepted else []
        losers, shares = [], {}
        if getattr(self, "failure_credit", None) is not None and accepted and not rewarded:   # (11.160)
            losers = [m for m in slots if m != int(register)]
            if self.failure_credit == "race" and losers:
                power = self._home_power()
                total = float(sum(power[m] for m in slots)) or 1.0
                shares = {m: float(power[m]) / total for m in losers}
            slots = [int(register)]
        self._outcome_slots = slots
        gain = self.context_weight > 0.0 and getattr(self, "context_mode", "drive") == "gain"
        if self.context_weight > 0.0 and accepted and not gain:
            for m in slots:
                self._note_outcome_context(m, rewarded)
                self.context_log.append((self._trials, rewarded, self._context_now(m), self._outcome_cosine(m)))
        if gain and accepted and rewarded and self._gain_match is not None:
            for m in slots:                       # the slot's usual match on rewarded trials (a slow unit)
                self.body.ctx_usual[m] += USUAL_MATCH_RATE * (float(self._gain_match[m]) - self.body.ctx_usual[m])
        conf = getattr(self.filing, "confidence", None)
        c_before = {m: (float(conf[m]) if conf is not None else 0.0) for m in slots}
        if getattr(self, "row_rpe", False):           # `row_rpe` above (11.151): each slot's surprise at this outcome
            self._rpe = {m: (1.0 if rewarded else 0.0) - c_before[m] for m in slots}
        if getattr(self, "family_credit", None) is not None and accepted and self._gain_match is not None:
            self._family_credit(cue, mask, rewarded, slots)      # `family_credit` above (11.181): before the gate acts
        corrected = self.apply_evidence_gate(register, cue, mask, rewarded)
        if getattr(self, "row_rule", "rewarded") in ("contrastive", "delta") and accepted and not rewarded:
            fail_log = getattr(self, "_row_fail_log", None)          # a probe's hook (a list), absent as built
            rf = getattr(self, "row_fail", "all")
            for m in slots:                       # ROW_RULES above: a failure writes like a reward, with the other sign
                unsure = rf in ("sure", "sure_place", "place") and c_before[m] < self.sure_line   # ROW_FAILS above
                stale = (not unsure) and getattr(self, "sibling_recency", False) and not self._reward_recent(m)
                if not (unsure or stale):         # (stale: sibling_recency above: no recent reward, the failure is its own)
                    self._context_write(m, -1.0)
                    self.filing.count_event("context_depressions")
                    if fail_log is not None:
                        fail_log.append((int(self._trials), int(m), float(c_before[m]), "written", None))
                    continue
                rec = 0.0                         # an exempt failure leaves its row, unless (ROW_FAILS above: "sure_place"
                if rf == "place" or (rf == "sure_place" and unsure):    # 11.169, "place" 11.172) it is another home's place
                    rec = self._place_recognized(m, *self._trial_cue)
                    if rec > 0.0:
                        if gain:
                            self._gain_write(m, -1.0, rate_scale=rec)
                        else:
                            self._context_write(m, -rec)
                        self.filing.count_event("place_row_writes")
                if fail_log is not None:
                    fail_log.append((int(self._trials), int(m), float(c_before[m]), "unsure" if unsure else "stale", rec))
        elif getattr(self, "context_depression", 0.0) > 0.0 and accepted and not rewarded:
            for m in slots:
                if c_before[m] > 0.0:
                    # failure depression (CONTEXT_LEARNINGS above): the memory that answered moves away from this context
                    self._context_write(m, -self.context_depression * c_before[m])
                    self.filing.count_event("context_depressions")
        if shares:                                          # `failure_credit` "race" above (11.160)
            for m in losers:
                self._gain_write(m, 1.0, rate_scale=shares[m])
                self.filing.count_event("loser_repairs")
        if getattr(self, "recency_break", None) == "clip" and self._recency_pending:   # `recency_break` above (11.152)
            self._apply_recency_pending()
        if getattr(self, "mouth_avoid", 0.0) > 0.0 and self.last_search_accepted:
            self._note_outcome_for_avoidance(corrected, action, rewarded)
        if rewarded and self._answer_young is not None and self.last_search_accepted:
            for m in (slots if self.evidence_address in LIT_ADDRESSES else [int(corrected)]):
                self._answer_young[m], self._held_action[m] = False, int(action)   # `avoid_scope` above (11.144)
        if rewarded:
            if self.context_weight > 0.0 and self.last_search_accepted:
                for m in (slots if self.evidence_address in LIT_ADDRESSES else [int(corrected)]):
                    self._context_write(m)            # its context record: where its answer works (11.98)
                    self._last_rewarded[m] = self._trials
                    if self.split_recency == "unit":  # the reward trace's strike (11.103)
                        self.body.reward_trace[m], self.body.reward_trace_t[m] = 1.0, self._outcome_now()
            # Make the action just taken more likely: write toward it.
            if getattr(self, "measure_first", False):       # `measure_first` above (11.350): the kept measurement
                self._write_measured(measured, after_success=True)
            else:
                self.learn_toward(cue, mask, self.action_codes[action], after_success=True)
        elif corrected == register:
            # Make it less likely: weaken the answer. (Not when the evidence gate refiled the cue to another
            # register: that register gave no answer to weaken.)
            self.weaken_answer()
        if getattr(self, "cycle", None) in ("uniform", "exact", "held") and not self._item_ep:
            self._idle_learn(cue, mask)                     # `cycle` above (11.208): the learning runs, nothing written
        elif getattr(self, "cycle", None) == "clock" and not self._item_ep:
            self.substrate.elapsed += 2 * self.timing.learn * DT     # `cycle` "clock" (11.211): their time, no dynamics
        if getattr(self, "one_turn", False) and self._item_ep and self._turn_used < self._turn_steps:
            self._idle_learn(cue, mask)                     # `one_turn` above (11.343): learning runs that did not fit
            #                                                 were held; idle windows fill what is left of the turn
        if getattr(self, "claim_bells", 0.0) > 0.0:
            self._claim_strike()                          # `claim_bells` (11.123): the end of a presentation
        self._kept = None                                   # `keep_recall` above (11.353): kept for this item only
        return action, rewarded

    def respond(self, cue, mask, learn=True, rng=None):
        """Show the organism a cue and let it answer (steps 1-4). Returns a Response (state, action, register).

        learn=True   a learning presentation: the filing rules run, and the winner's key learns
        learn=False  an evaluation: nothing is written, nothing is filed, and the search considers every register,
                     in use or not (with the screen, the best `race_size` of them compete). Pass an `rng` so that
                     evaluations do not draw on the body's own noise generator (the trajectory still moves on)
        """
        cue, mask = np.atleast_2d(cue), np.atleast_2d(mask)
        if getattr(self, "write_gate", None) is not None:      # `write_gate` above: each slot's write, before the runs
            self._set_write_gate()
        register, final_state, samples = self._route(cue[0], mask[0], learn, rng)
        self.current_register = register
        if getattr(self, "write_gate", None) is not None:
            self._note_successor(int(register), learn)
        self.measurements.record_read(self.body, register, final_state, samples, evaluating=not learn)
        if not learn and getattr(self, "cycle", None) in ("uniform", "exact", "held"):
            self._idle_learn(cue, mask, rng)                # `cycle` above (11.208): an evaluation's learning runs
        elif not learn and getattr(self, "cycle", None) == "clock":
            self.substrate.elapsed += 2 * self.timing.learn * DT     # `cycle` "clock" (11.211): their time, no dynamics
        if not learn and getattr(self, "claim_bells", 0.0) > 0.0:
            self._claim_strike()                          # `claim_bells` (11.123): the end of an evaluation presentation
        return Response(final_state, int(read_mouth(final_state[:, self.body.mouth], self.action_codes)[0]), register)

    def live(self, stream):
        """THE STREAM (DESIGN 11.333 step 1; nothing as built calls this). The organism asks the world, where a harness
        calls the organism once per item. `stream` is a generator that yields one Turn each time it is asked and is
        sent that turn's result, (action, rewarded, register), `rewarded` None when no outcome was given. Each turn is
        today's presentation and nothing else: a Turn with an outcome is learn_from_reward, one without is
        respond(learn=False). So a life fed through here is, bit for bit, the life a harness makes by calling those
        two in the same order (the twin: studies/d1338_stream). What the stream does not yet decide is what the
        presentation fixes: one item to a turn, the outcome at once after the recall, an input on every turn.
        Returns the number of turns lived."""
        result, turns = None, 0
        while True:
            try:
                turn = stream.send(result)
            except StopIteration:
                return turns
            if turn.outcome is None:
                r = self.respond(turn.cue, turn.mask, learn=False, rng=turn.rng)
                result = (r.action, None, r.register)
            else:
                action, rewarded = self.learn_from_reward(turn.cue, turn.mask, turn.outcome)
                result = (action, rewarded, self.current_register)
            turns += 1

    def _set_write_gate(self):
        """write_gate "bells" (11.155): the expectation from the fast bells' recent strikes through the learned coupling
        (_fast_strikes, body.sup): with p = f / sum f, slot m's slower bells conduct max(write_floor, 1 - (p S)_m);
        its fastest bell is always open (substrate.bank_open).
        write_gate "successor": before a presentation's runs every slot m's channel into the bank conducts
        max(write_floor, 1 - T[prev, m]) of its strength, T[prev, m] the learned chance that m's cue follows the last
        presentation's home `prev` (substrate.bank_resource, the strike-depression hook, with no use and no recovery)."""
        if self.write_gate == "bells":
            sub = self.substrate
            if sub.bank_open is None:                      # the fastest band: always open (dynamics, OPEN BANDS)
                n = np.asarray(sub.bank_state).shape[1]
                sub.bank_open = np.zeros(n)
                sub.bank_open[: n // len(self.bank_rates)] = 1.0
            f = self._fast_strikes()
            if getattr(self, "gate_sharpness", None) is not None:   # `gate_sharpness` (11.158): the loudest echo leads
                f = f ** self.gate_sharpness
            total = float(f.sum())
            self._gate_p = f / total if total > 0.0 else None
            if getattr(self, "gate_phase", False) and self._gate_p is not None:   # `gate_phase` above (11.162)
                z = np.asarray(sub.bank_state[0])
                R = self.body.registers
                clock = np.angle(z[:R]) - np.angle(z[R:2 * R])     # the slot's own phase clock (bands 0 and 1)
                self._gate_p = self._gate_p * np.exp(1j * clock)
            S = getattr(self.body, "sup", None)
            if S is None or self._gate_p is None:
                sub.bank_resource = None
            else:
                expect = np.clip(np.real(self._gate_p @ S), 0.0, 1.0)
                sub.bank_resource = np.maximum(1.0 - expect, self.write_floor)
            return
        prev = self._prev_home
        succ = getattr(self.body, "succ", None)
        if prev is None or succ is None:
            self.substrate.bank_resource = None
        else:
            self.substrate.bank_resource = np.maximum(1.0 - succ[prev], self.write_floor)

    def _fast_strikes(self):
        """write_gate "bells" (11.155): each slot's recent strike as its fast bells hear it at this onset: the fastest
        band's deviation from its slow average in thermal units (_thermal_sd), what exceeds the barrier read_floor (3
        if unset), the largest over the slot's copies, scaled so the loudest slot reads 1. The last presentation's home
        reads near 1, the ones before it less (the fast bell's e-fold is about two presentations): a decaying record of
        what just struck, with no pointer to any home."""
        sub, R = self.substrate, self.body.registers
        amp = np.abs(sub.bank_state[0])
        nb = amp.size // len(self.bank_rates)
        if getattr(self, "phase_bells", None) is not None:  # `phase_bells` (11.198): the gate hears the still bells only
            nb = nb // 2                                    # (the fastest band's first copy)
        u = (amp[:nb] - sub.amp_mean[:nb]) / float(self._thermal_sd()[0])
        k = 3.0 if getattr(self, "read_floor", None) is None else float(self.read_floor)
        e = np.maximum(u - k, 0.0)
        f = np.zeros(R)
        np.maximum.at(f, np.asarray(sub.bank_slot)[:nb], e)
        top = float(f.max())
        return f / top if top > 0.0 else f

    def _note_successor(self, home, learn):
        """write_gate: in learning, the last home's successor row moves toward this presentation's home at rate
        succ_rate (a running estimate of what follows it); then this home becomes the last one. "successor_distinct":
        a repetition (home == prev) is not learned."""
        if self.write_gate == "bells":                       # 11.155: pre (the fast bells) x post (the home)
            if getattr(self.body, "sup", None) is None:
                self.body.sup = np.zeros((self.body.registers, self.body.registers),
                                         dtype=np.complex128 if getattr(self, "gate_phase", False) else np.float64)
            p = getattr(self, "_gate_p", None)
            if learn and p is not None:                    # the delta rule: S <- S + rate p (home - p S)
                S = self.body.sup
                err = -np.real(p @ S)
                err[home] += 1.0
                S += self.succ_rate * np.outer(np.conj(p), err)
            self._prev_home = home
            return
        if getattr(self.body, "succ", None) is None:
            self.body.succ = np.zeros((self.body.registers, self.body.registers))
        prev = self._prev_home
        if learn and prev is not None and not (self.write_gate == "successor_distinct" and home == prev):
            row = self.body.succ[prev]
            row *= 1.0 - self.succ_rate
            row[home] += self.succ_rate
        self._prev_home = home

    def read_on_register(self, register, cue, mask, rng=None):
        """Read the organism's answer to a cue on a given register, without a search (used by supervised teaching,
        which re-reads the register it is correcting). Returns a Response.

        KEPT FROM V15: this does not make `register` compete or light up. It runs one more window of the cue under
        whatever the last search left behind (its quench and race set), so `register` only decides where the
        following learning write lands, not what is read."""
        cue, mask = np.atleast_2d(cue), np.atleast_2d(mask)
        self.current_register = register
        self.reads_on_given_register[register] += 1
        final_state, samples = self._clamped_window(cue, mask, rng=rng)
        self.measurements.record_read(self.body, register, final_state, samples, evaluating=False)
        return Response(final_state, int(read_mouth(final_state[:, self.body.mouth], self.action_codes)[0]), register)

    def apply_evidence_gate(self, register, cue, mask, rewarded):
        """After the outcome is known: let the evidence gate (filing.py) decide what happens to this trial, and act
        on its decision. Returns the register the trial's learning should act on (also stored as
        current_register).

            KEEP    learn on `register` as usual
            HOLD    the trial was undone; nothing will be written (last_search_accepted becomes False, which makes
                    learn_toward and weaken_answer do nothing)
            REFILE  the trial was undone; the cue is searched for again with `register` excluded, and the trial's
                    learning acts on whichever register that search accepts (if none does: nothing is written).
                    Refiles only happen after wrong answers, so with reward-only learning the new register gets
                    only that search's key update; no answer is written there and no answer is weakened.
        """
        if self.evidence == "physical":
            return self._physical_evidence(register, rewarded, cue, mask)
        opened_before = self.filing.stats.get("eg_opened", 0)
        decision = self.filing.evidence_gate(register, cue, mask, rewarded, self.last_search_accepted)
        self._gate_opened = self.filing.stats.get("eg_opened", 0) > opened_before
        if self._gate_opened and self.surprise_boost != 1.0:
            if not hasattr(self, "_boost_left"):
                self._boost_left = {}
            self._boost_left[int(register)] = self.boost_writes
        result = register
        if decision == HOLD:
            self.last_search_accepted = False
        elif decision == REFILE:
            # The search alone: no recall window, no beat. Its winner takes the correction.
            new = self._search(cue, mask, learn=True, rng=None, exclude={int(register)})
            if not self.last_search_accepted:
                self.filing.count_event("eg_refile_none")
            else:
                # The refile search did not go through _route, so filing.note_use did not run for it: stamp the new
                # register's last use here (the clock already counted this trial).
                self.filing.last_used[new] = self.filing.clock
                result = new
        else:
            assert decision == KEEP
        self.current_register = result
        return result

    def _physical_evidence(self, register, rewarded, cue=None, mask=None):
        """THE EVIDENCE GATE AS PHYSICS (evidence="physical"; EVIDENCE_MODES above). Update the register's confidence and
        surprise from this trial's outcome, decide the size of the failure write, and open (clear the answer, reset the
        register's slow variables) when the surprise reaches its threshold. Nothing is undone or refiled. Returns the
        register the trial's learning acts on."""
        self._gate_opened = False
        self._phys_cut = None
        self.filing.snapshot = None                     # the physical gate never undoes a trial
        if not self.last_search_accepted:
            return register
        f = self.filing
        if f.confidence is None:
            f.confidence, f.surprise = np.zeros(self.body.registers), np.zeros(self.body.registers)
        slots = self._outcome_slots if self._outcome_slots is not None else [int(register)]
        self._outcome_slots = None                      # set by learn_from_reward for this trial only
        self.current_register = register
        sibling = not rewarded and getattr(self, "gain_split", "recruit") == "sibling" and self._gain_match is not None
        routed_sibling = False
        for m in slots:
            if sibling and self._sibling_failure(m):
                # THE SIBLING SEARCH (GAIN_SPLITS above): not this slot's failure; its slow units and answer stay
                self.filing.count_event("sibling_failures")
                routed_sibling = routed_sibling or m == int(register)
                continue
            new = self._slow_units_step(m, rewarded, cue, mask)
            if new is not None:
                return new
        if routed_sibling:
            self._phys_cut = 0.0                        # the routed answer is not cut
            new = self._recruit(cue, mask, parent=int(register))
            if new is None:
                self.filing.count_event("sibling_none")
                return self.current_register
            self.filing.count_event("sibling_new" if self._newborn else "sibling_existing")
            self.current_register = new
            return new
        return self.current_register

    def _place_h(self, m, rewarded, cue=None, mask=None):
        """`place_judge` (11.156): slot m's share of this outcome's blame, 1 (its own place, or nobody's) to 0 (someone
        else's place). A success of the trial's winner moves its usual cosine and its prototype toward this onset
        reading (and returns 1)."""
        a = getattr(self, "_onset_a", None)
        if a is None:
            return 1.0
        body = self.body
        if getattr(body, "place_proto", None) is None or body.place_proto.shape[1] != a.size:
            body.place_proto = np.zeros((body.registers, a.size))
            body.place_mean, body.place_var = np.zeros(body.registers), np.zeros(body.registers)
            body.place_n = np.zeros(body.registers)
        P = body.place_proto
        norms = np.linalg.norm(P, axis=1)
        cos = np.where(norms > 0.0, (P @ a) / np.where(norms > 0.0, norms, 1.0), 0.0)
        c = float(cos[m]) if norms[m] > 0.0 else None
        if rewarded:
            if m == int(self.current_register):
                n = float(body.place_n[m])
                if c is not None and n == 1.0:
                    body.place_mean[m], body.place_var[m] = c, 0.0
                elif c is not None and n >= 2.0:
                    d = c - float(body.place_mean[m])
                    body.place_mean[m] += PLACE_RATE * d
                    body.place_var[m] += PLACE_RATE * (d * d - float(body.place_var[m]))
                body.place_proto[m] = a.copy() if c is None else (1.0 - PLACE_RATE) * P[m] + PLACE_RATE * a
                body.place_n[m] = n + 1.0
            return 1.0
        judged = body.place_n >= PLACE_MIN
        if c is None or not judged[m] or float(np.linalg.norm(a)) == 0.0:
            return 1.0
        if self.place_judge == "relative":               # (11.160): spared when another answerer's place fits better
            others = judged.copy()
            others[m] = False
            if cue is not None:
                k = keys.all_key_matches(body.C, body, keys.cue_pattern(np.ravel(cue), np.ravel(mask).astype(bool)))
                others &= np.array([bool(self.filing.in_use[j]) and k[j] >= self.filing.acceptance_bar(j)
                                    for j in range(body.registers)])
            if others.any() and float(cos[others].max()) > c + PLACE_MARGIN:
                self.filing.count_event("place_foreign")
                return 0.0
            return 1.0
        updates = np.maximum(body.place_n - 2.0, 1.0)     # the variance's leaky updates so far (from the third success)
        var = np.maximum(body.place_var, 0.0) / (1.0 - (1.0 - PLACE_RATE) ** updates)
        sd = np.maximum(np.sqrt(var), PLACE_SD_FLOOR)
        z = (body.place_mean - cos) / sd                   # each slot's departure from its usual place, in spreads
        foreign = min(1.0, max(0.0, float(z[m]) - 1.0))
        others = judged.copy()
        if cue is not None:                                # only the cue's family can claim the place
            k = keys.all_key_matches(body.C, body, keys.cue_pattern(np.ravel(cue), np.ravel(mask).astype(bool)))
            others &= np.array([bool(self.filing.in_use[j]) and k[j] >= self.filing.acceptance_bar(j)
                                for j in range(body.registers)])
        others[m] = False
        recognized = float(np.clip(2.0 - z[others], 0.0, 1.0).max()) if others.any() else 0.0
        hp = 1.0 - foreign * recognized
        if hp < 1.0:
            self.filing.count_event("place_foreign" if hp == 0.0 else "place_partial")
        return hp

    def _place_recognized(self, m, cue, mask):
        """`row_fail` "sure_place" (11.169): how far this onset reading is a judged family mate's usual place, 0 to 1, as
        place_judge measures it: the largest clip(2 - z_j, 0, 1) over the cue's other judged answerers j, z_j the
        reading's departure from j's usual cosine to its place prototype, in spreads."""
        a = getattr(self, "_onset_a", None)
        body = self.body
        P = getattr(body, "place_proto", None)
        if a is None or P is None or P.shape[1] != a.size or float(np.linalg.norm(a)) == 0.0:
            return 0.0
        norms = np.linalg.norm(P, axis=1)
        cos = np.where(norms > 0.0, (P @ a) / np.where(norms > 0.0, norms, 1.0), 0.0)
        others = body.place_n >= PLACE_MIN
        others[m] = False
        k = keys.all_key_matches(body.C, body, keys.cue_pattern(np.ravel(cue), np.ravel(mask).astype(bool)))
        others &= np.array([bool(self.filing.in_use[j]) and k[j] >= self.filing.acceptance_bar(j)
                            for j in range(body.registers)])
        if not others.any():
            return 0.0
        updates = np.maximum(body.place_n - 2.0, 1.0)
        var = np.maximum(body.place_var, 0.0) / (1.0 - (1.0 - PLACE_RATE) ** updates)
        sd = np.maximum(np.sqrt(var), PLACE_SD_FLOOR)
        z = (body.place_mean - cos) / sd
        return float(np.clip(2.0 - z[others], 0.0, 1.0).max())

    def _family_credit(self, cue, mask, rewarded, slots):
        """`family_credit` "answer" (11.181): every other sure slot of the cue's family learns its row from this outcome by
        whether its own answer would have been right (the doc above). `slots`: the outcome's address, written as
        built and skipped here. Each slot's answer is read from its couplings into the mouth: the produced action's
        share of their power over the four (orthogonal) action codes."""
        body, f = self.body, self.filing
        conf = f.confidence
        if conf is None or self._produced_action is None:
            return
        k = keys.all_key_matches(body.C, body, keys.cue_pattern(np.ravel(cue), np.ravel(mask).astype(bool)))
        codes = np.exp(1j * np.asarray(self.action_codes, dtype=float))
        codes = codes / np.linalg.norm(codes, axis=1, keepdims=True)
        mouth, a = self._mouth_units, int(self._produced_action)
        skip = set(int(m) for m in slots)
        for m in np.flatnonzero(f.in_use):
            m = int(m)
            if m in skip or k[m] < f.acceptance_bar(m):
                continue
            if float(conf[m]) < self.sure_line:
                f.count_event("family_unsure")
                continue
            A = body.C[np.ix_(mouth, body.register_units(m))]
            p = np.sum(np.abs(codes.conj() @ A) ** 2, axis=1)      # each action's power in m's answer
            total = float(p.sum())
            if total <= 0.0:
                continue
            same = float(p[a]) / total >= 0.5
            if rewarded:
                self._gain_write(m, 1.0 if same else -1.0)
                f.count_event("family_up" if same else "family_down")
            elif same:
                self._gain_write(m, -1.0)
                f.count_event("family_fail")

    def _sibling_failure(self, m):
        """gain_split "sibling": slot m is sure of its answer (confidence at least sure_line) and its row has not
        proven this context (the onset match below gain_bar)."""
        bar = self.gain_bar if getattr(self, "sibling_bar", None) is None else self.sibling_bar   # `sibling_bar` (11.175)
        return (float(self.filing.confidence[m]) >= self.sure_line
                and float(self._gain_match[m]) < bar
                and (not getattr(self, "sibling_recency", False) or self._reward_recent(m)))

    def _reward_recent(self, m):
        """Slot m's reward trace (split_recency "unit", 11.103), leaking in the trajectory's time, is above e^-1."""
        age = self._outcome_now() - float(self.body.reward_trace_t[m])
        return float(self.body.reward_trace[m]) * math.exp(-age / self._recency_tau_of(m)) > RECENCY_BAR

    def _recency_tau_of(self, m):
        """The reward trace's time constant for slot m (time units): SPLIT_RECENT presentations as built; with
        recency_period N, N of the slot's usual gaps between its cue's presentations."""
        if self.recency_period is None:
            return self._recency_tau
        return self.recency_period * float(self.body.cue_period[m])

    def _hear_own_cue(self, cue, mask):
        """recency_period: every slot in use that hears the presented cue as its own (its key match at or above its
        acceptance bar) updates its usual gap: the time since its cue's last presentation, averaged at rate 1 / N."""
        f, body, now = self.filing, self.body, float(self._outcome_now())
        k = keys.all_key_matches(body.C, body, keys.cue_pattern(np.ravel(cue), np.ravel(mask).astype(bool)))
        rate = 1.0 / self.recency_period
        for m in np.flatnonzero(f.in_use):
            if k[m] < f.acceptance_bar(int(m)):
                continue
            last = body.cue_heard_t[m]
            if not np.isnan(last) and now > last:
                if getattr(self, "recency_break", None) == "clip":     # `recency_break` above (11.152): held
                    if self._recency_pending is None:
                        self._recency_pending = []
                    self._recency_pending.append((int(m), now - last))
                else:
                    body.cue_period[m] += rate * ((now - last) - body.cue_period[m])
            body.cue_heard_t[m] = now

    def _apply_recency_pending(self):
        """`recency_break` "clip" (11.152): after the trace's verdicts, each hearing slot folds its gap into its usual
        gap, clipped at recency_period usual gaps (a break no longer stretches the window it is judged by)."""
        body, rate = self.body, 1.0 / self.recency_period
        for m, g in self._recency_pending:
            p = float(body.cue_period[m])
            clipped = min(g, self.recency_period * p)
            if clipped < g:
                self.filing.count_event("recency_clips")
            body.cue_period[m] = p + rate * (clipped - p)
        self._recency_pending = []

    def _slow_units_step(self, m, rewarded, cue, mask):
        """One slot's confidence and surprise through one outcome window (THE EVIDENCE GATE AS PHYSICS; THE SLOW UNITS'
        ADDRESS). Opens the slot when its surprise crosses, or splits it (stage 2). Returns the newborn register after a
        split (the trial's learning then acts on it), else None."""
        f = self.filing
        c, s = float(f.confidence[m]), float(f.surprise[m])
        if getattr(self, "surprise_tau", None) is not None:      # `surprise_tau` above (d366): the unit leaks in time
            if getattr(self, "_surprise_t", None) is None:
                self._surprise_t = np.full(self.body.registers, float(self._outcome_now()))
            dt = float(self._outcome_now()) - float(self._surprise_t[m])
            s *= math.exp(-max(dt, 0.0) / (self.surprise_tau * getattr(self, "_p_tu", PRESENTATION_TU)))
            self._surprise_t[m] = float(self._outcome_now())
        h = self._home(m)
        hp = self._place_h(m, rewarded, cue, mask) if getattr(self, "place_judge", None) is not None else 1.0
        if rewarded and getattr(self, "place_judge", None) is None and getattr(self, "row_fail", "all") in ("sure_place", "place"):
            self._place_h(m, True)                         # `row_fail` "sure_place" (11.169): places kept as the judge keeps them
        h = min(h, hp)                                     # `place_judge` above (11.156)
        if rewarded:
            rate = CONF_RATE
            if getattr(self, "first_sure", False):          # `first_sure` above (d362): the reward's surprise
                age = self._outcome_now() - float(self.body.reward_trace_t[m])
                rho = min(1.0, float(self.body.reward_trace[m]) * math.exp(-age / self._recency_tau_of(m)))
                rate = CONF_RATE + (self.sure_line - CONF_RATE) * (1.0 - rho)
            c_new, s_new = (1.0 - rate) * c + rate, 0.0
            getattr(self, "_hot", set()).discard(m)
        else:
            c_new, s_new = (1.0 - CONF_RATE * h) * c, SURPRISE_LEAK * s + c * (hp if self.place_judge == "all" else 1.0)
            fraction = getattr(self, "failure_cut", None)                    # `failure_cut` above (11.305)
            fraction = FAILURE_CUT if fraction is None else fraction
            if getattr(self, "protect", "graded") == "chance":
                self._phys_cut = (0.0 if c >= PROTECT_ABOVE else fraction) * h
            else:
                self._phys_cut = fraction * (1.0 - c) * h
            if (self.context_weight > 0.0 and getattr(self, "context_mode", "drive") == "gain"
                    and getattr(self, "gain_split", "recruit") == "recruit"
                    and self._gain_match is not None and self._gain_mismatch(m) >= self.mismatch_bar):
                # a foreign context (RECRUITMENT): this failure does not count against the slot; another slot takes it
                self.filing.count_event("context_mismatches")
                new = self._recruit(cue, mask, parent=m)
                if new is not None:
                    self._phys_cut = None
                    self.current_register = new
                    return new
            if (s_new >= SURPRISE_THRESHOLD and self.context_weight > 0.0
                    and (getattr(self, "context_mode", "drive") != "gain"
                         or getattr(self, "gain_split", "recruit") in ("crossing", "sibling"))):
                self.crossing_log.append((self._trials, m, self._outcome_cosine(m)))
            foreign = getattr(self, "failure_home", "none") == "gate_split" and h < 0.5 and self.context_weight > 0.0
            if s_new >= SURPRISE_THRESHOLD and (foreign or self._should_split(m)):
                # a different situation, not a changed rule: keep the memory, file the cue anew in this context
                f.confidence[m], f.surprise[m] = c, 0.0
                self.filing.count_event("context_splits")
                cut_before = self._phys_cut
                self._phys_cut = None
                new = self._split_search(cue, mask, parent=m)
                if new is None:
                    if getattr(self, "split_no_room", "halve") == "keep":     # NO ROOM above
                        self._phys_cut = cut_before
                        self.filing.count_event("split_kept_cut")
                    return None
                self.current_register = new
                return new
            if s_new >= SURPRISE_THRESHOLD:
                self._gate_opened = True
                self._phys_cut = 1.0
                c_new, s_new = 0.0, 0.0
                self.filing.count_event("phys_gate_opened")
                if getattr(self, "clear_form", None) == "whole":     # `clear_form` above (11.305): the whole column
                    opened, mouth = self.body.register_units(m), self._mouth_units
                    self.body.C[np.ix_(opened, mouth)] = 0.0
                    self.body.C[np.ix_(mouth, opened)] = 0.0
                    self.filing.count_event("answers_cleared_whole")
                if self._answer_young is not None:          # `avoid_scope` above (11.144): a changed rule
                    self._answer_young[m], self._held_action[m] = True, -1
                if getattr(self, "explore_heat", 0.0) > 0.0:
                    self._hot.add(m)
                if getattr(self, "surprise_boost", 1.0) != 1.0:      # surprise-raised learning (11.71; physical: 11.81)
                    self._boost_left[m] = self.boost_writes
        f.confidence[m], f.surprise[m] = c_new, s_new
        return None

    def learn_toward(self, cue, mask, target_code, after_success):
        """Change the current register's couplings so that this cue makes the mouth settle closer to `target_code`
        (an action's phase pattern): equilibrium propagation (top of this file). The write is made at
        LEARNING_RATE, or at RATE_AFTER_FAILURE of it if the trial failed. Nothing happens if the last search
        accepted no register (there is nowhere trustworthy to write)."""
        if not self.last_search_accepted:
            return
        cue, mask, target_code = np.atleast_2d(cue), np.atleast_2d(mask), np.atleast_2d(target_code)
        rate = self.learning_rate * (1.0 if after_success else RATE_AFTER_FAILURE)
        own = getattr(self, "boost_scope", "lit") == "own" and self.write_target == "lit"   # `boost_scope` above
        boosted = False
        if self.surprise_boost != 1.0 and getattr(self, "boost_rule", "count") == "confidence":
            # graded by the register's uncertainty (BOOST_RULES above): rate x (1 + (boost - 1)(1 - c))
            c = 0.0 if self.filing.confidence is None else float(self.filing.confidence[int(self.current_register)])
            rate *= 1.0 + (self.surprise_boost - 1.0) * (1.0 - c)
            self.filing.count_event("graded_writes")
        elif (not own and self.surprise_boost != 1.0
              and getattr(self, "_boost_left", {}).get(int(self.current_register), 0) > 0):
            rate *= self.surprise_boost
            self._boost_left[int(self.current_register)] -= 1
            self.filing.count_event("boosted_writes")
            boosted = True
        if self.write_target == "lit":
            targets = self._lit_registers()
            if not targets:
                return
            visible = np.arange(self.body.first_hidden)
            per = len(self.body.register_units(0))
            units = np.concatenate([visible] + [self.body.register_units(m) for m in targets])
            change = self._ep_measure(cue, mask, target_code, units) * rate
            for i, m in enumerate(targets):
                rows = np.concatenate([np.arange(len(visible)), len(visible) + i * per + np.arange(per)])
                block = change[np.ix_(rows, rows)]
                if own and self.surprise_boost != 1.0 and self._boost_left.get(int(m), 0) > 0:
                    block = block * self.surprise_boost          # this register's own opened state
                    self._boost_left[int(m)] -= 1
                    self.filing.count_event("boosted_writes")
                elif boosted and int(m) != int(self.current_register):
                    self.filing.count_event("boost_spill")       # boost_scope "lit": the routed register's boost
                self._write(m, block)
            return
        change = self._equilibrium_propagation(cue, mask, target_code, self.current_register)
        self._write(self.current_register, change * rate)

    def _measure_toward(self, cue, mask, target_code):
        """`measure_first` (11.350): the measuring half of learn_toward. The two learning runs with the cue on and the
        mouth nudged toward and away from `target_code`; nothing is written. Returns None if the last search accepted
        nothing, else (the registers lit now, or None when the write goes to the routed register; the measured change,
        or None when no register is lit and no run was made)."""
        if not self.last_search_accepted:
            return None
        cue, mask, target_code = np.atleast_2d(cue), np.atleast_2d(mask), np.atleast_2d(target_code)
        if self.write_target == "lit":
            targets = self._lit_registers()
            if not targets:
                return targets, None
            visible = np.arange(self.body.first_hidden)
            units = np.concatenate([visible] + [self.body.register_units(m) for m in targets])
            return targets, self._ep_measure(cue, mask, target_code, units)
        return None, self._equilibrium_propagation(cue, mask, target_code, self.current_register)

    def _write_measured(self, measured, after_success):
        """`measure_first` (11.350): the writing half of learn_toward, on what _measure_toward kept. The rate, the boost
        and the per-register writes are learn_toward's own, line for line, in its order."""
        if measured is None:
            return
        targets, change = measured
        rate = self.learning_rate * (1.0 if after_success else RATE_AFTER_FAILURE)
        own = getattr(self, "boost_scope", "lit") == "own" and self.write_target == "lit"   # `boost_scope` above
        boosted = False
        if self.surprise_boost != 1.0 and getattr(self, "boost_rule", "count") == "confidence":
            c = 0.0 if self.filing.confidence is None else float(self.filing.confidence[int(self.current_register)])
            rate *= 1.0 + (self.surprise_boost - 1.0) * (1.0 - c)
            self.filing.count_event("graded_writes")
        elif (not own and self.surprise_boost != 1.0
              and getattr(self, "_boost_left", {}).get(int(self.current_register), 0) > 0):
            rate *= self.surprise_boost
            self._boost_left[int(self.current_register)] -= 1
            self.filing.count_event("boosted_writes")
            boosted = True
        if self.write_target == "lit":
            if not targets:
                return
            visible = np.arange(self.body.first_hidden)
            per = len(self.body.register_units(0))
            change = change * rate
            for i, m in enumerate(targets):
                rows = np.concatenate([np.arange(len(visible)), len(visible) + i * per + np.arange(per)])
                block = change[np.ix_(rows, rows)]
                if own and self.surprise_boost != 1.0 and self._boost_left.get(int(m), 0) > 0:
                    block = block * self.surprise_boost          # this register's own opened state
                    self._boost_left[int(m)] -= 1
                    self.filing.count_event("boosted_writes")
                elif boosted and int(m) != int(self.current_register):
                    self.filing.count_event("boost_spill")       # boost_scope "lit": the routed register's boost
                self._write(m, block)
            return
        self._write(self.current_register, change * rate)

    def weaken_answer(self):
        """THE FAILURE RULE: the current register answered wrong, so cut its answer couplings (both directions,
        keeping C Hermitian) by ANSWER_WEAKENING. Its key is untouched: it still recognizes the cue, it just pushes
        its old answer less, which leaves room for a different answer to be tried and rewarded. Nothing happens if
        the last search accepted no register."""
        if not self.last_search_accepted:
            return
        targets = self._lit_registers() if self.write_target == "lit" else [self.current_register]
        if getattr(self, "failure_credit", None) is not None:      # `failure_credit` above (11.160): the winner only
            targets = [self.current_register]
        cut = ANSWER_WEAKENING
        if getattr(self, "failure_cut", None) is not None:   # `failure_cut` above (11.305): also where no cut was set
            cut = self.failure_cut
        if getattr(self, "evidence", "cusum") == "physical" and getattr(self, "_phys_cut", None) is not None:
            cut = self._phys_cut
        elif self.failure_rule == "clear_when_open" and getattr(self, "_gate_opened", False):
            cut = 1.0
            self.filing.count_event("answers_cleared")
        if getattr(self, "failure_write", "whole") == "reafferent":
            self._reafferent_cut(targets, cut)
            return
        directional = getattr(self, "failure_write", "whole") == "directional"
        if directional:
            code = np.exp(1j * np.asarray(self.action_codes[self._produced_action], dtype=float))
            code = code / np.linalg.norm(code)
        for m in targets:
            C, units, mouth = self.body.C, self.body.register_units(m), self._mouth_units
            if directional:
                A = C[np.ix_(mouth, units)]
                A = A - cut * np.outer(code, code.conj() @ A)
                C[np.ix_(mouth, units)] = A
                C[np.ix_(units, mouth)] = A.conj().T
                continue
            C[np.ix_(units, mouth)] *= (1.0 - cut)
            C[np.ix_(mouth, units)] *= (1.0 - cut)

    def _reafferent_cut(self, targets, cut):
        """failure_write="reafferent" (FAILURE_WRITES above): one replay window with the mouth held on the produced
        action and the cue still on; each target register's answer couplings change by -cut <w_k conj(h_r)> / <|w|^2>
        (h_r the field register unit r receives from the mouth). Keeps C Hermitian."""
        if cut <= 0.0 or not targets:
            return
        cue, mask = self._trial_cue
        code = np.atleast_2d(self.action_codes[self._produced_action])
        width = self.body.width
        _, samples = self._clamped_window(cue, mask, code, REPLAY_DRIVE * width)
        mouth = self._mouth_units
        w = samples[:, 0, :][:, mouth]                               # (time, width): the mouth during the replay
        power = float(np.mean(np.sum(np.abs(w) ** 2, axis=1)))       # <|w|^2>, the mouth's total power
        C = self.body.C
        for m in targets:
            units = self.body.register_units(m)
            h = w @ C[np.ix_(mouth, units)].conj()                   # h_r(t) = sum_j C[r, j] w_j (C Hermitian)
            change = -cut * (w.T @ h.conj()) / (len(w) * power)      # (width, units): <w_k conj(h_r)> / <|w|^2>
            #   with w = a e^(i phi) sqrt(width) c this is -cut c_k (c^H A)_r: the directional cut
            A = C[np.ix_(mouth, units)] + change
            C[np.ix_(mouth, units)] = A
            C[np.ix_(units, mouth)] = A.conj().T
        self.filing.count_event("reafferent_cuts")

    def _mouth_heat(self, register):
        """The mouth's temperature for the recall window, in units of TEMP (explore_heat above): 1 + H x heat."""
        H = getattr(self, "explore_heat", 0.0)
        if H <= 0.0:
            return 1.0
        m = int(register)
        if self.heat_rule == "confidence":
            c = 0.0 if self.filing.confidence is None else float(self.filing.confidence[m])
            heat = 1.0 - c
        else:
            heat = 1.0 if m in self._hot else 0.0
        if heat > 0.0:
            self.filing.count_event("heated_recalls")
        return 1.0 + H * heat

    def _note_outcome_for_avoidance(self, register, action, rewarded):
        """mouth_avoid (THE AVOIDANCE COUPLING above): a reward clears the register's avoidance coupling; a failure
        fades it by avoid_keep and adds -mouth_avoid * c c^H, c = the failed action's unit-norm phase pattern."""
        m = int(register)
        if rewarded:
            self._avoid.pop(m, None)
            return
        code = np.exp(1j * np.asarray(self.action_codes[action], dtype=float))
        code = code / np.linalg.norm(code)
        M = self._avoid.get(m)
        M = np.zeros((len(code), len(code)), dtype=np.complex128) if M is None else M * self.avoid_keep
        self._avoid[m] = M - self.mouth_avoid * np.outer(code, code.conj())
        self.filing.count_event("avoid_writes")

    def _mouth_avoidance(self, register):
        """The transient mouth coupling for the recall window (mouth_avoid), or None: only while the answering
        register is unsure (confidence below PROTECT_ABOVE) and has failed since its last reward."""
        if getattr(self, "mouth_avoid", 0.0) <= 0.0:
            return None
        M = getattr(self, "_avoid", {}).get(int(register))
        scope = getattr(self, "avoid_scope", "unsure")
        if scope != "unsure":                               # `avoid_scope` above (11.144)
            m = int(register)
            if not self._answer_young[m]:
                return None
            if scope == "family" and self._family_keys is not None:
                for j in np.flatnonzero(self._family_keys):
                    if j == m or self._answer_young[j] or self._held_action[j] < 0:
                        continue
                    code = np.exp(1j * np.asarray(self.action_codes[int(self._held_action[j])], dtype=float))
                    code = code / np.linalg.norm(code)
                    M = (np.zeros((len(code), len(code)), dtype=np.complex128) if M is None else M) \
                        - self.mouth_avoid * np.outer(code, code.conj())
            if M is None:
                return None
            self.filing.count_event("avoiding_recalls")
            return M
        if M is None:
            return None
        c = 0.0 if self.filing.confidence is None else float(self.filing.confidence[int(register)])
        if c >= PROTECT_ABOVE:
            return None
        self.filing.count_event("avoiding_recalls")
        return M

    def _grow_bank(self, n_units, cap, seed, tag, gain=None):
        """THE SLOW BANK (above): n_units bank units, an equal share at each of BANK_RATES (per presentation), each
        driven by the senses through a fixed random unit-norm pattern at BANK_GAIN; heavy noise at TEMP; capped."""
        rates = getattr(self, "bank_rates", BANK_RATES)
        if n_units % len(rates):
            raise ValueError(f"bank must be a multiple of {len(rates)} (an equal share per rate)")
        rng = np.random.default_rng([0 if seed is None else int(seed), 505, int(tag)])
        width = self.body.width if self.bank_source == "senses" else self.body.n_units - self.body.first_hidden
        sub = self.substrate
        if self.bank_source == "slots":
            # one row per memory slot: bank unit (rate q, register m) is joined to m by the lit-gated channel
            registers = self.body.registers
            copies = getattr(self, "bank_copies", None) or 1     # `bank_copies` above (11.146)
            if getattr(self, "phase_bells", None) is not None:   # `phase_bells` above (11.198): copy 1 is the phase row
                copies = 2
            if n_units != copies * len(rates) * registers:
                raise ValueError(f"bank_source 'slots' needs bank = {copies} x {len(rates)} x {registers} registers")
            per_register = width // registers
            patterns = np.zeros((n_units, width), dtype=np.complex128)   # unused by the channel (kept for shape)
            sub.bank_channel = BANK_CHANNEL if gain is None else float(gain)
            sub.bank_slot = np.tile(np.arange(registers), copies * len(rates)).astype(np.int64)
            sub.bank_scale = BANK_CEILING                     # the target: the slot's phase, at the ceiling
            cap = math.inf                                    # the ceiling is soft: no cap
        elif self.bank_source == "registers":
            # one row per hidden unit: bank unit (rate q, hidden unit h) is driven by h alone (rate-major blocks)
            if n_units != len(rates) * width:
                raise ValueError(f"bank_source 'registers' needs bank = {len(rates)} x {width} hidden units")
            patterns = np.tile(np.eye(width), (len(rates), 1)).astype(np.complex128)
        else:
            patterns = rng.standard_normal((n_units, width)) + 1j * rng.standard_normal((n_units, width))
            patterns /= np.linalg.norm(patterns, axis=1, keepdims=True)
        sub.bank_in = (BANK_GAIN if gain is None else gain) * patterns.conj()
        sub.bank_reads_hidden = self.bank_source in ("hidden", "registers", "slots")
        p_tu = getattr(self, "_p_tu", PRESENTATION_TU)                # `cycle` "exact" above (11.209)
        sub.bank_rate = np.repeat(np.asarray(rates, float), n_units // len(rates)) / p_tu
        if getattr(self, "bell_omega", None) is not None:      # `bell_omega` above (11.162): bells that ring
            sub.bank_omega = np.repeat(np.asarray(self.bell_omega, float), n_units // len(rates))
        sub.bank_add = getattr(self, "bank_strike", "relax") == "add"   # `bank_strike` above (11.193): strikes add
        sub.bank_cap, sub.bank_temperature = float(cap), float(getattr(self, "temperature", TEMP))
        if getattr(self, "bank_temperature", None) is not None:   # `bank_temperature` above (11.190): the bells alone
            sub.bank_temperature = float(self.bank_temperature)
        sub.bank_state = np.zeros((1, n_units), dtype=np.complex128)
        sub.bank_rng = np.random.default_rng([0 if seed is None else int(seed), 506, int(tag)])

    def _home_power(self):
        """Each home's power. `keep_recall` (11.353): what was kept at the recall's end, for as long as the substrate's
        age is the age at which it was kept or re-stamped (every run of the dynamics advances the age, so a search or
        an idle run ends it; the learning runs of `measure_first` re-stamp it). Otherwise the state's now."""
        kept = getattr(self, "_kept", None)
        if kept is not None and kept[2] == float(self.substrate.elapsed):
            return kept[0]
        first, per = self.body.first_hidden, len(self.body.register_units(0))
        return (np.abs(self.substrate.state[0, first:]) ** 2).reshape(-1, per).sum(axis=1)

    def _outcome_now(self):
        """The time the outcome's bookkeeping reads. `keep_recall` (11.353) with learning runs made before the outcome:
        the recall's end plus whatever has run since those runs (nothing on a rewarded item, a search after a failure).
        Otherwise the substrate's age now."""
        kept = getattr(self, "_kept", None)
        if kept is None or kept[2] == kept[1]:
            return self.substrate.elapsed
        return kept[1] + (float(self.substrate.elapsed) - kept[2])

    def _lit_now(self):
        """The slots lit right now (power above LIT_THRESHOLD), read without counting."""
        power = self._home_power()
        return [int(m) for m in np.flatnonzero(power > self.substrate.lit_threshold)]

    def _lit_at_race(self):
        """evidence_address "race" (11.174): the slots lit when the race ended (the eligibility tag's state), with the
        same threshold as _lit_now; the slots lit now when no tag was taken."""
        st = getattr(self, "_tag_state", None)
        if st is None:
            return self._lit_now()
        first, per = self.body.first_hidden, len(self.body.register_units(0))
        power = (np.abs(np.asarray(st)[first:]) ** 2).reshape(-1, per).sum(axis=1)
        return [int(m) for m in np.flatnonzero(power > self.substrate.lit_threshold)]

    def _outcome_address(self, register):
        """The slots an outcome reaches (THE SLOW UNITS' ADDRESS): [register] when routed; the slots lit now when "lit"
        (counted: how often that is not exactly the routed register)."""
        mode = getattr(self, "evidence_address", "routed")
        if mode not in LIT_ADDRESSES:
            return [int(register)]
        lit = self._lit_at_race() if mode == "race" else self._lit_now()
        stats = self.filing
        stats.count_event("outcome_lit")
        if lit != [int(register)]:
            stats.count_event("outcome_lit_none" if not lit else
                              "outcome_lit_multi" if len(lit) > 1 else "outcome_lit_other")
        if mode == "lit_routed" and int(register) not in lit:      # (11.173): the answer's register takes its outcome
            lit = list(lit) + [int(register)]
            stats.count_event("outcome_routed_added")
        return lit

    def _lit_registers(self):
        """The registers lit right now (power above LIT_THRESHOLD), counted in the filing counters (write_target="lit")."""
        power = self._home_power()
        lit = [int(m) for m in np.flatnonzero(power > self.substrate.lit_threshold)]
        self.filing.count_event("lit_writes")
        if len(lit) != 1:
            self.filing.count_event("lit_writes_none" if not lit else "lit_writes_multi")
        if lit and int(self.current_register) not in lit:
            self.filing.count_event("lit_writes_not_routed")
        return lit

    # --- reports ------------------------------------------------------------------------------------------------
    def filing_report(self) -> dict:
        """The filing counters (filing.Filing.stats), plus registers in use, mean resets per search and the share of
        searches that accepted nobody."""
        stats = dict(self.filing.stats)
        stats["carved"] = int(self.filing.in_use.sum())
        stats["mean_resets"] = stats["resets"] / max(stats["searches"], 1)
        stats["no_accept_rate"] = stats["no_accept"] / max(stats["searches"], 1)
        return stats

    def leak_summary(self) -> dict:
        return self.measurements.leak_summary()

    def report(self) -> dict:
        return self.measurements.report(self.body.registers)

    # =================================================================================================================
    # PART 2. ONE PRESENTATION, STEP BY STEP
    # =================================================================================================================
    def _route(self, cue, mask, learn, rng):
        """Steps 1-4 of a presentation: (filing housekeeping,) the search, the recall, (the beat). Returns
        (winner, the state at the read, the read's recorded samples)."""
        self._item_tuned = False                            # `cycle` above (11.208): did this item's tuning window run?
        if getattr(self, "one_turn", False):                # `one_turn` above (11.343): this item's turn starts
            if not self._turn_steps:                        # an organism pickled before the option existed
                tm = self.timing
                self._turn_steps = tm.gap + tm.race + tm.tune + tm.recall + 2 * tm.learn
            if 0 < self._turn_used < self._turn_steps:
                self.filing.count_event("turn_cut")
            self._turn_used, self._turn_seen = 0, {}
        if getattr(self, "_pacemaker", None) is not None:
            self._pacemaker.begin()                         # `pacemaker` above (11.236): this item's cycle starts
        if learn:
            self.filing.begin_learning_presentation()      # merge duplicates, snapshot for the evidence gate
        eligibility = learn and self.context_weight > 0.0 and getattr(self, "context_learning", "late") == "eligibility"
        gain = self.context_weight > 0.0 and getattr(self, "context_mode", "drive") == "gain"
        if gain:
            self._gain_onset(learn, cue, mask)   # the context read at the cue's onset, held for the presentation
        elif eligibility:
            self._context_tag = self._context_now_vector().copy()     # the tag: the bells at the cue's onset
        if learn and getattr(self, "evidence_address", "routed") in LIT_ADDRESSES and self.body.key_weight is not None:
            # "in use" is a cache of the slot's own key trace (DESIGN 11.104): the race below reads the flag, so check,
            # at every learning search, that it says exactly "this slot's key trace has grown past its birth size"
            body = self.body
            grown = body.key_weight.reshape(body.registers, -1).max(axis=1) > keys.birth_trace(body.width) + 1e-9
            self.filing.count_event("in_use_checked")
            if bool(np.any(grown != self.filing.in_use)):
                self.filing.count_event("in_use_cache_mismatch")
                if getattr(self, "in_use_source", "flag") == "trace":    # IN USE FROM THE TRACE above
                    self.filing.count_event("in_use_from_trace")
                    self.filing.in_use[:] = grown
        winner = self._search(cue, mask, learn, rng)      # steps 1-2: the gap and the competition(s)
        if getattr(self, "cycle", None) in ("uniform", "exact", "held") and not self._item_tuned:
            self._idle_tune(rng)                            # `cycle` above (11.208): the tuning window, plasticity off
        elif getattr(self, "cycle", None) == "clock" and not self._item_tuned:
            self.substrate.elapsed += self.timing.tune * DT          # `cycle` "clock" (11.211): its time, no dynamics
        if eligibility:
            self._tag_state = self.substrate.state[0].copy()           # the winner's activity at the end of its race

        # Step 3, THE RECALL: one more window of the same trajectory, the cue still on, the mouth reconnected (and, with
        # explore_heat, the mouth hotter while the answering register is unsure).
        self.substrate.mouth_temperature_scale = self._mouth_heat(winner)
        if getattr(self, "avoid_scope", "unsure") == "family":       # `avoid_scope` above (11.144)
            k = keys.all_key_matches(self.body.C, self.body, keys.cue_pattern(np.ravel(cue), np.ravel(mask).astype(bool)))
            self._family_keys = np.array([bool(self.filing.in_use[m]) and k[m] >= self.filing.acceptance_bar(m)
                                          for m in range(self.body.registers)])
        self.substrate.mouth_coupling = self._mouth_avoidance(winner)
        self._window_clock = "recall"                                # `_clamped_window` below (11.236, 11.252)
        try:
            final_state, samples = self._clamped_window(np.atleast_2d(cue), np.atleast_2d(mask), rng=rng)
        finally:
            self._window_clock = None
            self.substrate.mouth_temperature_scale = 1.0
            self.substrate.mouth_coupling = None

        if learn:
            self.filing.note_use(winner, self.last_search_accepted)
        if self.beat:                                       # step 4
            beat = self._beat(learn, winner, rng)
            if beat is not None:
                final_state, samples = beat                 # the answer is read after the second step instead
        return winner, final_state, samples

    def _search(self, cue, mask, learn, rng, exclude=()):
        """Find the register for this cue (step 2). Returns the winner. Sets last_search_accepted, search_quench and
        (screen) race_set. `exclude`: registers that may not be accepted (the evidence gate's refiling)."""
        self._plastic_search = learn and self.tuning == "hebbian_always"
        try:
            if self.selection == "screen":
                return self._screened_search(cue, mask, learn, rng, exclude)
            return self._physical_search(cue, mask, learn, rng, exclude)
        finally:
            self._plastic_search = False

    def _screened_search(self, cue, mask, learn, rng, exclude):
        """THE SEARCH WITH THE SCREEN (11.52, with "familiar or new" from 11.30).

        Every competition is run by only `race_size` registers: the candidates whose keys match the cue best. All
        other registers are silent (dynamics.py, active registers). This ranking is computed by the organism's
        computer, not by the physics (LEDGER.md).

        EVALUATION (learn=False): the best-matching registers of all compete once; the winner is the answer.

        LEARNING: first decide whether the cue is FAMILIAR: does some register in use already match it well enough
        to pass its acceptance bar (filing.py)?
            familiar  only registers in use may compete, and the winner must pass its bar
            new       only spare registers may compete; whichever wins is given the cue
        Why decide this first (11.30): if every register competed, a new cue would sometimes win an established
        register and overwrite it, and a familiar cue would sometimes win a spare and leave a duplicate.
        A new cue with no spare left first frees a stale young register (filing.make_room).
        A winner that fails its test is REJECTED: it leaves the race, the next-best match joins, and the competition
        runs again, up to MAX_RESETS times.
        If the cue is new and there is still no spare, the best matches compete anyway, unfiled: nothing will be
        accepted or written."""
        cue, mask = np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel()
        cue2, mask2 = cue[None, :], mask[None, :]
        quench = np.zeros(self.body.n_units)                # the screen needs no quench: losers simply leave the race
        filing = self.filing
        matches = keys.all_key_matches(self.body.C, self.body, keys.cue_pattern(cue, mask))

        if not learn:
            self.race_set = self._rank(np.arange(self.body.registers), matches)[:self.race_size]
            _, samples = self._compete(cue2, mask2, quench, rng, first=True)
            self.search_quench, self.last_search_accepted = quench, True
            return self._winner(samples)

        # --- Familiar or new? -------------------------------------------------------------------------------------
        excluded = set(int(m) for m in exclude)
        in_use = [m for m in np.flatnonzero(filing.in_use) if m not in excluded]
        familiar = any(matches[m] >= filing.acceptance_bar(m) for m in in_use)

        # --- A new cue with nowhere to go: try to free a stale young register ----------------------------------------
        if not familiar and not filing.spares(excluded):
            filing.make_room()
            # a freed register's key is back at its birth value, so its match has changed
            matches = keys.all_key_matches(self.body.C, self.body, keys.cue_pattern(cue, mask))

        # --- Who may compete -----------------------------------------------------------------------------------------
        spares = filing.spares(excluded)
        can_file = familiar or bool(spares)          # False only for a new cue with no spare even after make_room
        if can_file:
            candidates = in_use if familiar else spares
        else:
            candidates = [m for m in np.arange(self.body.registers) if m not in excluded]
        ranked = self._rank(candidates, matches)     # best key match first

        # --- The first competition: the best `race_size` candidates --------------------------------------------------
        rejected, resets, accepted = set(), 0, False
        self.race_set = ranked[:self.race_size]
        _, samples = self._compete(cue2, mask2, quench, rng, first=True)
        winner = self._winner(samples)

        # --- Test the winner; if it fails, replace it with the next-best candidate and compete again -----------------
        while can_file:
            if winner in excluded:
                accepted = False                     # the evidence gate is refiling the cue away from this register
            elif familiar:
                # a familiar cue must land in a register in use whose key really matches it
                accepted = bool(filing.in_use[winner]) and matches[winner] >= filing.acceptance_bar(winner)
            else:
                # a new cue must land in a spare (the competition was among spares, so this normally holds)
                accepted = not filing.in_use[winner]
            if accepted or resets >= MAX_RESETS:
                break
            rejected.add(winner)
            resets += 1
            self.race_set = [m for m in ranked if m not in rejected][:self.race_size]
            if not self.race_set:
                break                                # every candidate has been tried and rejected
            _, samples = self._compete(cue2, mask2, quench, rng, first=False)   # no second gap
            winner = self._winner(samples)
        # If the loop ended without acceptance, the trial will write nothing (learn_toward and weaken_answer check).
        return self._finish_search(winner, accepted, quench, samples, resets, familiar)

    def _physical_search(self, cue, mask, learn, rng, exclude):
        """THE SEARCH WITH PHYSICAL SELECTION (11.58, with "familiar or new" from 11.30).

        Every register competes in every competition, under feedforward inhibition (dynamics.py): the physics alone
        decides which register lights.

        EVALUATION (learn=False): one competition; the winner is the answer.

        LEARNING: decide "familiar or new" exactly as in _screened_search. Then, instead of leaving the wrong side out
        of the race, take BRANCH_QUENCH of excitability from it: familiar cue, the spares are quenched; new cue, the
        registers in use are quenched (and any excluded register either way). A quenched register cannot reach its
        switching threshold, so it cannot win.
        A rejected winner loses SEARCH_QUENCH of excitability (cumulatively, for the rest of this search) and the
        competition runs again, up to MAX_RESETS times.

        The quench a search leaves behind for the windows that follow (search_quench) contains the rejection quenches
        only, not the branch quench."""
        cue, mask = np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel()
        cue2, mask2 = cue[None, :], mask[None, :]
        body, filing = self.body, self.filing

        if not learn:
            quench = np.zeros(body.n_units)
            _, samples = self._compete(cue2, mask2, quench, rng, first=True)
            winner = self._winner(samples)
            self.search_quench, self.last_search_accepted = quench, True
            return winner
        if self.familiarity == "race":
            return self._race_decided_search(cue2, mask2, rng, exclude)

        # --- Familiar or new? (the same question as with the screen) ------------------------------------------------
        excluded = exclude
        familiar = any(filing.in_use[m] and m not in excluded
                       and keys.key_match(body.C, body.register_units(m), body.width, cue, mask)
                       >= filing.acceptance_bar(m)
                       for m in range(body.registers))

        # --- A new cue with nowhere to go: try to free a stale young register ----------------------------------------
        if not familiar and filing.in_use.all():
            filing.make_room()
        can_file = familiar or not filing.in_use.all()

        # --- Quench the side of the body this cue must not land in ---------------------------------------------------
        # familiar: quench the spares (and any excluded register); new: quench the registers in use
        branch_quench = np.zeros(body.n_units)
        if can_file:
            for m in range(body.registers):
                if bool(filing.in_use[m]) != familiar or m in excluded:
                    branch_quench[body.register_units(m)] -= BRANCH_QUENCH

        # --- The first competition: every register, under the branch quench -----------------------------------------
        quench = np.zeros(body.n_units)              # the rejection quenches, built up below
        resets = 0
        accepted = False
        _, samples = self._compete(cue2, mask2, quench + branch_quench, rng, first=True)
        winner = self._winner(samples)

        # --- Test the winner; if it fails, quench it and compete again ----------------------------------------------
        while can_file:
            if winner in excluded:
                accepted = False
            elif familiar:
                accepted = (bool(filing.in_use[winner])
                            and keys.key_match(body.C, body.register_units(winner), body.width, cue, mask)
                            >= filing.acceptance_bar(winner))
            else:
                accepted = not filing.in_use[winner]
            if accepted or resets >= MAX_RESETS:
                break
            quench = quench.copy()
            quench[body.register_units(winner)] -= SEARCH_QUENCH
            resets += 1
            _, samples = self._compete(cue2, mask2, quench + branch_quench, rng, first=False)
            winner = self._winner(samples)
        return self._finish_search(winner, accepted, quench, samples, resets, familiar)

    def _race_decided_search(self, cue2, mask2, rng, exclude, extra=None, allowed=None):
        """A LEARNING SEARCH WITH familiarity="race" (FAMILIARITIES above): the race decides familiar or new. `extra`:
        more excitability offsets for this race (recruit_exclude "marked"). `allowed` (recruit_guard, 11.181): who may
        take the trial, a set of slots in use (each must also pass its bar) or "spares"; a winner outside it takes
        nothing, and no novelty race follows."""
        body, filing = self.body, self.filing
        cue, mask = cue2[0], mask2[0]
        excluded = exclude
        offset = np.zeros(body.n_units)
        for m in excluded:
            offset[body.register_units(m)] -= BRANCH_QUENCH
        if extra is not None:
            offset = offset + extra
        _, samples = self._compete(cue2, mask2, offset, rng, first=True)
        winner = self._winner(samples)
        if allowed is not None:                             # `recruit_guard` above (11.181)
            if allowed == "spares":
                accepted, familiar = bool(not filing.in_use[winner] and winner not in excluded), False
            else:
                accepted = bool(winner in allowed and keys.key_match(body.C, body.register_units(winner), body.width,
                                                                     cue, mask) >= filing.acceptance_bar(winner))
                familiar = accepted
            if not accepted:
                filing.count_event("guard_unlit")
            return self._finish_search(winner, accepted, np.zeros(body.n_units), samples, 0, familiar)
        familiar = (bool(filing.in_use[winner]) and winner not in excluded
                    and keys.key_match(body.C, body.register_units(winner), body.width, cue, mask)
                    >= filing.acceptance_bar(winner))
        if familiar:
            accepted = True
        elif not filing.in_use[winner] and winner not in excluded:
            accepted = True                                   # new, and a spare won: the cue's new home
        else:
            # new, and a register in use won without passing its bar: the novelty broadcast, then a race of spares
            filing.count_event("novelty_races")
            if filing.in_use.all():
                filing.make_room()
            if filing.in_use.all():
                accepted = False
            else:
                novelty = offset.copy()
                for m in np.flatnonzero(filing.in_use):
                    novelty[body.register_units(m)] -= BRANCH_QUENCH
                _, samples = self._compete(cue2, mask2, novelty, rng, first=False)
                winner = self._winner(samples)
                accepted = not filing.in_use[winner] and winner not in excluded
                if self._birth_path is None and getattr(self, "count_births", False):
                    self._birth_path = "novelty"                  # `count_births` above (11.181): reset just below
        try:
            return self._finish_search(winner, accepted, np.zeros(body.n_units), samples, 0, familiar)
        finally:
            if self._birth_path == "novelty":
                self._birth_path = None

    def _context_now_vector(self):
        """The bells as the context hears them: through the loss channel, relative to their slow average."""
        sub = self.substrate
        return sub.context_read * (sub.bank_state[0] - sub.bank_mean)

    def _squelch(self, d):
        """`read_floor` k (11.150; None as built: d unchanged): THE BELLS ARE HEARD ONLY ABOVE THEIR BAND'S NOISE. d is
        each bell's amplitude relative to its slow average. In each rate band (the bells of one rate, every slot and
        copy) the band's fluctuation s = 1.2533 x mean |d| (the thermal spread most bells show, since most hold no
        recent strike); a bell is read only while d > k s, at d, else 0."""
        k = getattr(self, "read_floor", None)
        if k is None:
            return d
        D = d.reshape(len(self.bank_rates), -1)
        if getattr(self, "read_floor_source", "band") == "thermal":        # `read_pool` above (11.152)
            s = self._thermal_sd()[:, None]
        else:
            s = 1.2533 * np.mean(np.abs(D), axis=1, keepdims=True)
        return np.where(D > k * s, D, 0.0).ravel()

    def _thermal_sd(self):
        """`read_pool` (11.152): each band's thermal spread of a quiet bell's deviation |z| - m, from the medium alone:
        the Rayleigh amplitude spread sqrt((4 - pi)/2) sqrt(T) of a bell whose components each hold variance T
        (dynamics: per-step noise sqrt(2 T rate dt)), less what the slow average m (CONTEXT_ADAPT presentations)
        follows of a fluctuation of correlation time 1/rate: x sqrt(CONTEXT_ADAPT / (CONTEXT_ADAPT + 1/rate))."""
        T = float(getattr(self, "temperature", TEMP))
        if getattr(self, "bank_temperature", None) is not None:   # `bank_temperature` above (11.190)
            T = float(self.bank_temperature)
        r = np.asarray(self.bank_rates, float)
        if getattr(self, "adapt_clock", None) is not None:   # `adapt_clock` above (11.187): each band's own average
            ca = 1.0 / self._adapt_alphas()
            return math.sqrt((4.0 - math.pi) / 2.0) * math.sqrt(T) * np.sqrt(ca / (ca + 1.0 / r))
        return math.sqrt((4.0 - math.pi) / 2.0) * math.sqrt(T) * np.sqrt(CONTEXT_ADAPT / (CONTEXT_ADAPT + 1.0 / r))

    def _adapt_alphas(self):
        """`adapt_clock` k (11.187): each band's slow-average step per onset at steady state, min(1/CONTEXT_ADAPT,
        k r_eff), r_eff the band's effective rate per presentation (nominal / ADAPT_HELD)."""
        r_eff = np.asarray(self.bank_rates, float) / getattr(self, "_adapt_held", ADAPT_HELD)
        return np.minimum(1.0 / CONTEXT_ADAPT, self.adapt_clock * r_eff)

    def _read_bells(self, amp):
        """The bells as the rows hear them (before the global norm). As built: the loss-channel weights times each
        bell's deviation from its slow average (`read_floor` cuts it). With `read_pool` sigma_p (11.152): THE
        FREE-ENERGY READING: the deviation in units of the bell's thermal spread, passed above the barrier read_floor
        ("hard": at its value; "excess": what exceeds the barrier), divided by sigma_p plus its band's total (one
        pool per rate band), times the optional prior min(1, (w_r / w_2)^a) on the loss-channel weights."""
        sub = self.substrate
        d = amp - sub.amp_mean
        pool = getattr(self, "read_pool", None)
        if pool is None:
            return self._tie_rows(sub.context_read * self._squelch(d))
        nr = len(self.bank_rates)
        if getattr(self, "phase_bells", None) is not None:  # `phase_bells` above (11.198): two rows read apart
            return self._read_two_rows(d, pool)
        U = d.reshape(nr, -1) / self._thermal_sd()[:, None]
        k = getattr(self, "read_floor", None) or 0.0
        E = np.maximum(U - k, 0.0) if self.read_value == "excess" else np.where(U > k, U, 0.0)
        R = E / (pool + np.linalg.norm(E, axis=1, keepdims=True))
        if self.read_pool_prior > 0.0:
            w = np.asarray(sub.context_read, float).reshape(nr, -1)[:, 0]
            R = R * np.minimum(1.0, (w / w[min(2, nr - 1)]) ** self.read_pool_prior)[:, None]
        if getattr(self, "read_phase", False):              # `read_phase` above (11.193): each bell keeps its phase
            z = sub.bank_state[0]
            mag = np.abs(z)
            return R.ravel() * np.where(mag > 0.0, z / np.where(mag > 0.0, mag, 1.0), 1.0)
        return self._tie_rows(R.ravel())

    def _read_two_rows(self, d, pool):
        """`phase_bells` (11.198): the free-energy reading of the two rows apart. d is each bell's amplitude deviation
        from its slow average, stored (band, copy, slot) with copy 0 the still amplitude row and copy 1 the turning
        phase row. Each row is read as _read_bells reads one (thermal units, the barrier read_floor, one pool per band,
        the optional prior); the phase row's values keep each bell's phase; each row is then scaled to unit length and
        both to 1/sqrt(2), so neither drowns the other (a row with nothing above the barrier reads zero)."""
        sub, nr, R = self.substrate, len(self.bank_rates), self.body.registers
        U = d.reshape(nr, 2, R) / self._thermal_sd()[:, None, None]
        k = getattr(self, "read_floor", None) or 0.0
        E = np.maximum(U - k, 0.0) if self.read_value == "excess" else np.where(U > k, U, 0.0)
        X = E / (pool + np.linalg.norm(E, axis=2, keepdims=True))
        if self.read_pool_prior > 0.0:
            w = np.asarray(sub.context_read, float).reshape(nr, -1)[:, 0]
            X = X * np.minimum(1.0, (w / w[min(2, nr - 1)]) ** self.read_pool_prior)[:, None, None]
        z = np.asarray(sub.bank_state[0]).reshape(nr, 2, R)[:, 1, :]
        mag = np.abs(z)
        out = np.zeros((nr, 2, R), dtype=np.complex128)
        out[:, 0, :] = X[:, 0, :]
        out[:, 1, :] = X[:, 1, :] * np.where(mag > 0.0, z / np.where(mag > 0.0, mag, 1.0), 1.0)
        for c in (0, 1):
            n = float(np.linalg.norm(out[:, c, :]))
            if n > 0.0:
                out[:, c, :] = out[:, c, :] / n
        return out.ravel() / math.sqrt(2.0)

    @property
    def bank_target(self) -> str:
        """Single source of truth for the bell slot_target law (E2): always delegates to substrate.bank_target."""
        return self.substrate.bank_target

    @property
    def _complex_rows(self):
        """The context rows are complex (and match by Re(conj(w) . a)) with read_phase (11.193) or phase_bells (11.198)."""
        return bool(getattr(self, "read_phase", False) or getattr(self, "phase_bells", None) is not None)

    def _tie_rows(self, a):
        """`row_tie` above (11.171): each register's slow bells (or every band) summed into one input per register,
        held in the place of the first tied band; the other tied bands' places read zero. As built: unchanged."""
        tie = getattr(self, "row_tie", None)
        if tie is None:
            return a
        nr = len(self.bank_rates)
        first = 2 if tie == "slow" else 0
        if first >= nr:
            return a
        R = np.array(a, dtype=float).reshape(nr, -1)
        S = R[first:].sum(axis=0)
        R[first:] = 0.0
        R[first] = S
        return R.ravel()

    def _gain_onset(self, learn, cue=None, mask=None):
        """context_mode "gain" (CONTEXT_MODES above): read the bells' envelopes at the cue's onset, relative to their
        slow average amplitudes, through the loss channel; normalize by the whole envelope; set every slot's held input
        gain 1 + context_gain x W.a; move the slow averages. With learning on, the reading is also the trial's
        eligibility tag. With `row_center` each row reads the reading relative to its usual one (_centered_match)."""
        sub, body = self.substrate, self.body
        if getattr(self, "awaken", 0.0) > 0.0:
            self._awaken_owners()                           # `awaken` above (11.120; scaffold)
        tick = getattr(self, "phase_tick", None)
        if tick is not None:                                # `phase_tick` above (11.193): the clock turns every bell
            turn = np.exp(1j * np.asarray(tick, float))     # by its band's angle at each onset, exactly
            sub.bank_state = sub.bank_state * np.repeat(turn, sub.bank_state.shape[1] // len(tick))[None, :]
        pb = getattr(self, "phase_bells", None)
        if pb is not None:                                  # `phase_bells` above (11.198): only the phase row turns
            turn = np.ones((len(pb), 2, self.body.registers), dtype=np.complex128)   # (band, copy, slot), as stored
            turn[:, 1, :] = np.exp(1j * np.asarray(pb, float))[:, None]
            sub.bank_state = sub.bank_state * turn.reshape(1, -1)
        amp = np.abs(sub.bank_state[0])
        a = self._read_bells(amp)                                   # `read_floor` (11.150), `read_pool` (11.152) above
        if getattr(self, "adapt_clock", None) is not None:  # `adapt_clock` above (11.187): a clock per band
            self._amp_onsets += 1                           # (a running mean until the band's clock is reached)
            step = np.maximum(self._adapt_alphas(), 1.0 / self._amp_onsets)
            sub.amp_mean = sub.amp_mean + np.repeat(step, amp.size // step.size) * (amp - sub.amp_mean)
        else:
            sub.amp_mean = sub.amp_mean + (amp - sub.amp_mean) / CONTEXT_ADAPT
        if getattr(self, "claim_bells", 0.0) > 0.0:         # `claim_bells` above (11.123): the claim bells are bells
            self._claim_decay()
            dev = self._claim - self._claim_mean
            if getattr(self, "claim_center", "slot") == "population":
                used = np.asarray(self.filing.in_use, bool)      # `claim_center` above: the common claim chord of
                if used.any():                                    # the slots in use cancels (a global inhibition)
                    dev = np.where(used, dev - float(dev[used].mean()), dev)
            a = np.concatenate([a, self._claim_read * dev])
            self._claim_mean = self._claim_mean + (self._claim - self._claim_mean) / CONTEXT_ADAPT
        n = float(np.linalg.norm(a))
        a = a / n if n > 0.0 else a
        if getattr(self, "class_chord", 0.0) > 0.0:         # `class_chord` above (11.121; oracle scaffold)
            u = np.zeros(CLASS_CHORD_N)
            if self.oracle_class is not None:
                u[int(self.oracle_class)] = self.class_chord
            a = np.concatenate([a, u])
            n = float(np.linalg.norm(a))
            a = a / n if n > 0.0 else a
        if getattr(self, "readiness_echo", 0.0) > 0.0:      # `readiness_echo` above (11.122)
            raw = body.ctx_w[:, :len(a)] @ a                # the rows on the raw reading (bank, chord)
            ramp = 1.0 - self.gain_bar if getattr(self, "gain_ramp", None) is None else self.gain_ramp
            conf = self.filing.confidence if self.filing.confidence is not None else np.zeros(body.registers)
            ready = np.asarray(conf, float) * np.clip((raw - self.gain_bar) / ramp, 0.0, 1.0)
            self._readiness = ready
            a = np.concatenate([a, self.readiness_echo * ready])
            n = float(np.linalg.norm(a))
            a = a / n if n > 0.0 else a
        match_ctx = None
        if getattr(self, "row_center", 0.0) > 0.0:         # `row_center` above (11.143)
            match = self._centered_match(a, cue, mask, learn)
            if getattr(self, "bias_line", None) is not None:   # `bias_line` above (11.203): the line joins the reading
                match_ctx = math.sqrt(1.0 - self.bias_line) * match
                match = match_ctx + math.sqrt(self.bias_line) * body.bias_w
        else:
            match = (np.real(body.ctx_w.conj() @ a) if self._complex_rows   # Re(conj(w) . a) (11.193, 11.198)
                     else body.ctx_w @ a)                   # own bells are zero in every row
        self._gain_match = match
        self._gain_match_ctx = match_ctx                    # `bias_line` (11.203): the context part, for the trace
        if getattr(self, "place_judge", None) is not None or getattr(self, "row_fail", "all") in ("sure_place", "place"):
            self._onset_a = np.array(a, dtype=float)        # `place_judge` (11.156), row_fail "sure_place": the place
        g = self.context_gain
        if getattr(self, "gain_rule", "usual") == "bar":          # THE FOLD (GAIN_RULES above)
            theta, n, up = self.gain_bar, self.gain_neutral, self.gain_up
            w = 1.0 - theta if getattr(self, "gain_ramp", None) is None else self.gain_ramp
            race = match                                             # the match the race's gain reads
            if match_ctx is not None and getattr(self, "line_race", None) == "context":   # `line_race` above (11.207)
                race = match_ctx
            lift = np.clip((race - theta) / w, 0.0, 1.0)
            drop = np.clip((-race - theta) / w, 0.0, 1.0)
            slot_gain = n + (1.0 + up - n) * lift - (n - (1.0 - g)) * drop
            if getattr(self, "deep_floor", None) is not None:       # `deep_floor` above (d358)
                deep = np.clip((-race - self.deep_bar) / self.deep_ramp, 0.0, 1.0)
                slot_gain = slot_gain - ((1.0 - g) - self.deep_floor) * deep
            if match_ctx is not None:                                # `bias_line` (11.203): marks read the context part
                drop = np.clip((-match_ctx - theta) / w, 0.0, 1.0)
            self._gain_drop = drop                                   # read by `recruit_exclude` (d358)
            self._gain_home = np.clip((match + theta) / (2.0 * theta), 0.0, 1.0)
        elif getattr(self, "gain_rule", "usual") == "distance":
            self._gain_distance = np.linalg.norm(body.ctx_w, axis=1) - match       # |W| - W.a >= 0
            d0 = getattr(self, "gain_dead", 0.0)
            excess = np.maximum(self._gain_distance - d0, 0.0) / (1.0 - d0)
            up = getattr(self, "gain_up", 0.0)
            if up > 0.0:                                    # FACILITATION above (11.111)
                f0 = getattr(self, "fit_dead", 0.0)
                fit = np.maximum(match - f0, 0.0) / (1.0 - f0)
                slot_gain = np.clip(1.0 - g * excess + up * fit, 1.0 - g, 1.0 + up)
            else:
                slot_gain = np.clip(1.0 - g * excess, 1.0 - g, 1.0)
        else:
            slot_gain = np.clip(1.0 + g * (match - body.ctx_usual), 1.0 - g, 1.0 + g)
        gain = np.ones(body.n_units)
        per = len(body.register_units(0))
        gain[body.first_hidden:] = np.repeat(slot_gain, per)
        sub.input_gain = gain
        if learn:
            self._gain_tag = a
            self._context_tag = a

    def _centered_match(self, a, cue, mask, learn):
        """`row_center` (11.143): every slot's match on the reading relative to its usual one, r_m = W_m . unit(a -
        abar_m) with slot m's own bells zeroed; then the averages of the slots the cue engages (key match above the
        feedforward floor) move toward a. Also kept for the trial's writes: the centered readings (the tags) and the
        engaged family's average before and after the move (a newborn sibling starts from it)."""
        body, R = self.body, self.body.registers
        if cue is None or mask is None:
            raise ValueError("row_center needs the cue at the onset")
        if self._row_mean is None:
            self._row_mean = np.zeros((R, len(a)), dtype=np.result_type(a, np.float64))   # complex with phase bells
            self._row_seen = np.zeros(R)
            slot_of = np.asarray(self.substrate.bank_slot)
            if len(a) > len(slot_of):                       # claim bells: coordinate m belongs to slot m
                slot_of = np.concatenate([slot_of, np.arange(R, dtype=slot_of.dtype)])
            self._row_own = slot_of[None, :] == np.arange(R)[:, None]
        X = np.where(self._row_own, 0.0, a[None, :] - self._row_mean)
        size = np.linalg.norm(X, axis=1, keepdims=True)
        X = np.divide(X, size, out=np.zeros_like(X), where=size > 0.0)
        if self._complex_rows:                              # Re(conj(w) . x), as the uncentered match (11.203)
            match = np.real(np.einsum("ij,ij->i", body.ctx_w.conj(), X))
        else:
            match = np.einsum("ij,ij->i", body.ctx_w, X)
        floor = float(getattr(self.substrate, "feedforward_floor", FEEDFORWARD_FLOOR))
        k = keys.all_key_matches(body.C, body, keys.cue_pattern(np.ravel(cue), np.ravel(mask).astype(bool)))
        e = np.clip((k - floor) / (1.0 - floor), 0.0, 1.0)
        fam = e * np.asarray(self.filing.in_use, float)
        w = float(fam.sum())
        family_before = (fam @ self._row_mean) / w if w > 0.0 else None
        self._row_seen = self._row_seen + e
        step = e / np.minimum(self.row_center, np.maximum(self._row_seen, 1.0))
        self._row_mean = self._row_mean + step[:, None] * (a[None, :] - self._row_mean)
        if learn:
            self._row_x = X
            self._row_family = None if w <= 0.0 else (family_before, (fam @ self._row_mean) / w,
                                                       float(fam @ self._row_seen) / w)
        return match

    def _claim_decay(self):
        """`claim_bells` (11.123): the claim bells ring down in closed form since their last update."""
        dt = float(self.substrate.elapsed) - self._claim_t
        if dt > 0.0:
            self._claim = self._claim * math.exp(-CLAIM_RATE * dt / getattr(self, "_p_tu", PRESENTATION_TU))
            self._claim_t = float(self.substrate.elapsed)

    def _claim_strike(self):
        """`claim_bells` (11.123): at the end of a presentation, each slot's claim bell is struck through a gate of
        conductance k x confidence x lift, the lift read on the bank's bells now (the rows' bank part)."""
        self._claim_decay()
        sub, body = self.substrate, self.body
        a = self._read_bells(np.abs(sub.bank_state[0]))
        n = float(np.linalg.norm(a))
        if n <= 0.0:
            return
        if getattr(self, "row_center", 0.0) > 0.0 and self._row_mean is not None:
            nb = len(a)                                     # `row_center` (11.143): the rows' bank part, centered
            X = np.where(self._row_own[:, :nb], 0.0, (a / n)[None, :] - self._row_mean[:, :nb])
            size = np.linalg.norm(X, axis=1, keepdims=True)
            X = np.divide(X, size, out=np.zeros_like(X), where=size > 0.0)
            raw = np.einsum("ij,ij->i", body.ctx_w[:, :nb], X)
        else:
            raw = body.ctx_w[:, :len(a)] @ (a / n)
        ramp = 1.0 - self.gain_bar if getattr(self, "gain_ramp", None) is None else self.gain_ramp
        conf = self.filing.confidence if self.filing.confidence is not None else np.zeros(body.registers)
        g = self.claim_bells * np.asarray(conf, float) * np.clip((raw - self.gain_bar) / ramp, 0.0, 1.0)
        self._claim = self._claim + (1.0 - np.exp(-g)) * (BANK_CEILING - self._claim)
        self.filing.stats["claim_strikes"] = self.filing.stats.get("claim_strikes", 0) + int(np.sum(g > 0.0))

    def _awaken_owners(self):
        """`awaken` (11.120; scaffold): the slots whose rows match the bells now strike their own bells, by
        awaken x (W.a - bar) / (1 - bar) of a lit slot's strike, each bell keeping its phase."""
        sub, body = self.substrate, self.body
        amp = np.abs(sub.bank_state[0])
        a = self._read_bells(amp)
        n = float(np.linalg.norm(a))
        a = a / n if n > 0.0 else a
        bar = self.gain_bar if self.awaken_bar is None else self.awaken_bar
        s = np.clip((body.ctx_w @ a - bar) / (1.0 - bar), 0.0, 1.0) * self.awaken
        if not np.any(s > 0.0):
            return
        self.filing.stats["awakenings"] = self.filing.stats.get("awakenings", 0) + int(np.sum(s > 0.0))
        z = sub.bank_state[0]
        target = BANK_CEILING * z / np.maximum(np.abs(z), 1e-300)
        sub.bank_state[0] = z + (s[np.asarray(sub.bank_slot)] * AWAKEN_STRIKE) * (target - z)

    def _gain_write(self, m, scale=1.0, birth=False, rate_scale=1.0):
        """context_mode "gain": slot m's row learns from the trial's tag (own bells zeroed, unit length): a full imprint
        at birth, a leaky move on a reward (scale 1), a held subtraction on a failure (scale < 0); |W| <= 1."""
        body = self.body
        slot_of = np.asarray(self.substrate.bank_slot)
        if len(self._gain_tag) > len(slot_of):              # class_chord's coordinates belong to no slot; the echo's
            pads = []                                       # coordinate m belongs to slot m (zeroed in its own row)
            if getattr(self, "class_chord", 0.0) > 0.0:
                pads.append(-np.ones(CLASS_CHORD_N, dtype=slot_of.dtype))
            if getattr(self, "readiness_echo", 0.0) > 0.0 or getattr(self, "claim_bells", 0.0) > 0.0:
                pads.append(np.arange(body.registers, dtype=slot_of.dtype))
            slot_of = np.concatenate([slot_of] + pads)
        a = np.where(slot_of != m, self._gain_tag, 0.0)
        n = float(np.linalg.norm(a))
        if n <= 0.0:
            return
        a = a / n
        center = getattr(self, "row_center", 0.0) > 0.0
        if center and not birth:                            # `row_center` above (11.143): the slot's centered tag
            a = self._row_x[m]
        W = body.ctx_w[m]
        line = getattr(self, "bias_line", None)             # `bias_line` above (11.203)
        if birth:
            if line is not None:                            # a newborn's weight on the line starts from nothing
                body.bias_w[m] = 0.0
            if getattr(self, "row_average", None) is not None:     # `row_average` above: a newborn row starts again
                body.row_writes[m] = 0.0
            if center:
                if self._recruiting and self._row_family is not None:
                    before, after, seen = self._row_family      # a newborn sibling starts from its family's average
                    x = np.where(self._row_own[m], 0.0, self._gain_tag - before)
                    nx = float(np.linalg.norm(x))
                    a = x / nx if nx > 0.0 else x
                    self._row_mean[m], self._row_seen[m] = after, seen
                else:                                           # a newborn of a new cue starts from nothing
                    self._row_mean[m], self._row_seen[m] = 0.0, 0.0
                self._row_x[m] = a                              # its tag for the rest of this presentation
            if getattr(self, "imprint", "all") == "recruited" and not self._recruiting:
                return                            # born for a new cue: no row yet (IMPRINT above)
            if center and not np.any(a):
                return
            W = a.copy()
            if line is not None:                            # the imprint is the whole reading, the line included
                W = math.sqrt(1.0 - line) * W
                body.bias_w[m] = math.sqrt(line)
        elif getattr(self, "row_rule", "rewarded") == "delta":       # the fold's row (ROW_RULES above), no length cap
            target = 1.0 if scale > 0.0 else -1.0
            rate = self.row_rate
            if getattr(self, "row_average", None) is not None:     # `row_average` above: the step falls with the writes
                rate = max(self.row_average, 1.0 / (float(body.row_writes[m]) + 1.0 / self.row_rate))
                body.row_writes[m] += 1.0
            if getattr(self, "row_rpe", False):           # `row_rpe` above (11.151): the slot's surprise sets the step
                rate = rate * min(1.0, abs(float(self._rpe.get(m, 1.0))))
            if rate_scale != 1.0:                         # `failure_credit` "race" (11.160): the loser's share
                rate = rate * rate_scale
            now = float(np.real(np.vdot(W, a))) if self._complex_rows else float(W @ a)   # (11.193, 11.198)
            if line is not None:                          # `bias_line` (11.203): the delta rule on the whole reading
                sc, sb = math.sqrt(1.0 - line), math.sqrt(line)
                now = sc * now + sb * float(body.bias_w[m])
                body.ctx_w[m] = W + rate * (target - now) * sc * a
                body.bias_w[m] = float(body.bias_w[m]) + rate * (target - now) * sb
                return
            body.ctx_w[m] = W + rate * (target - now) * a
            return
        elif scale > 0.0 or getattr(self, "row_rule", "rewarded") == "contrastive":
            W = self.context_leak * W + (1.0 - self.context_leak) * scale * a
        else:
            W = W + (1.0 - self.context_leak) * scale * a
        size = float(np.linalg.norm(W))
        body.ctx_w[m] = W / size if size > 1.0 else W

    def _home(self, m):
        """HOME-GATED FAILURE (FAILURE_HOMES above): how much this trial's context is slot m's home, h = 1 - min(excess,
        1), from the excess held at the cue's onset; 1 without the option."""
        if getattr(self, "failure_home", "none") == "none":
            return 1.0
        if getattr(self, "gain_rule", "usual") == "bar":
            return 1.0 if getattr(self, "_gain_home", None) is None else float(self._gain_home[m])
        if getattr(self, "_gain_distance", None) is None:
            return 1.0
        d0 = getattr(self, "gain_dead", 0.0)
        excess = max(float(self._gain_distance[m]) - d0, 0.0) / (1.0 - d0)
        return 1.0 - min(excess, 1.0)

    def _gain_mismatch(self, m):
        """How foreign this trial's context is to slot m (context_mode "gain"): u - W.a ("usual", 0 until the slot has
        a usual match) or |W| - W.a ("distance")."""
        if getattr(self, "gain_rule", "usual") == "distance":
            return float(self._gain_distance[m])
        if getattr(self, "gain_rule", "usual") == "bar":
            return -float(self._gain_match[m])
        u = float(self.body.ctx_usual[m])
        return u - float(self._gain_match[m]) if u > 0.0 else -1.0

    def _recruit(self, cue, mask, parent):
        """context_mode "gain", RECRUITMENT (CONTEXT_MODES above): the novelty broadcast takes recruit_quench from every
        slot whose key trace has grown, and the race runs again under the held context offsets. Returns the slot that
        takes the trial (an existing memory the context supports, or a spare born into this context), or None if the
        failing slot won again or nothing could be found."""
        filing = self.filing
        cue2, mask2 = np.atleast_2d(cue), np.atleast_2d(mask)
        was_in_use = filing.in_use.copy()
        extra = None
        if getattr(self, "recruit_exclude", "none") == "marked" and getattr(self, "_gain_drop", None) is not None:
            body = self.body                          # `recruit_exclude` above (d358): the marked sit the race out
            extra = np.zeros(body.n_units)
            extra[body.first_hidden:] = -BRANCH_QUENCH * np.repeat(self._gain_drop, len(body.register_units(0)))
        allowed = None
        if getattr(self, "recruit_guard", None) is not None:
            guard = self._guard_offsets(cue2, mask2, int(parent))     # `recruit_guard` above (11.181)
            if guard is None:
                filing.count_event("recruit_none")
                return None
            extra, allowed = guard
        self._recruiting = True
        self._birth_path = "recruit"
        try:
            winner = self._race_decided_search(cue2, mask2, None, {int(parent)}, extra=extra, allowed=allowed)
        finally:
            self._recruiting = False
            self._birth_path = None
        if not self.last_search_accepted or winner == parent:
            filing.count_event("recruit_none")
            return None
        filing.count_event("recruits_existing" if was_in_use[winner] else "recruits_new")
        filing.last_used[winner] = filing.clock
        return winner

    def _guard_offsets(self, cue2, mask2, parent):
        """`recruit_guard` "family" (11.181): the recruitment race's offsets (per unit) and who may take the trial (the
        viable slots, or "spares"), or None when the race must not run. The viable family (in use, key at or above its
        bar for this cue, not the failing slot, its row's drop 0 at this onset) races alone. With none viable a spare
        is raced for (every slot in use quenched as the split quenches them, SPLIT_QUENCH), unless the family's newest
        slot is still within its fair chance (FAIR_CHANCE of the family's usual gap since its birth). A winner outside
        those allowed takes nothing."""
        body, f = self.body, self.filing
        k = keys.all_key_matches(body.C, body, keys.cue_pattern(np.ravel(cue2[0]), np.ravel(mask2[0]).astype(bool)))
        drop = getattr(self, "_gain_drop", None)
        drop = np.zeros(body.registers) if drop is None else np.asarray(drop, float)
        family = [int(m) for m in np.flatnonzero(f.in_use) if k[m] >= f.acceptance_bar(int(m))]
        viable = [m for m in family if m != parent and drop[m] <= 0.0]
        slot_q = np.full(body.registers, -BRANCH_QUENCH)
        if viable:
            slot_q[viable] = 0.0
            allowed = set(viable)
            f.count_event("guard_family")
        else:
            members = sorted(set(family) | {int(parent)})
            newest = max(members, key=lambda m: float(self._born_t[m]))
            period = getattr(body, "cue_period", None)
            gap = (max(float(period[m]) for m in members) if period is not None
                   else getattr(self, "_p_tu", PRESENTATION_TU))
            if float(self.substrate.elapsed) - float(self._born_t[newest]) < FAIR_CHANCE * gap:
                f.count_event("guard_waits")
                return None
            slot_q = np.where(f.in_use, -SPLIT_QUENCH * BRANCH_QUENCH, 0.0)    # the split's race of spares (11.98)
            allowed = "spares"
            f.count_event("guard_spare")
        extra = np.zeros(body.n_units)
        extra[body.first_hidden:] = np.repeat(slot_q, len(body.register_units(0)))
        return extra, allowed

    def _context_learned_vector(self):
        """The bells as the context LEARNS them (CONTEXT_LEARNINGS above): now ("late"), or the trial's eligibility tag
        (the bells at the cue's onset)."""
        if getattr(self, "context_learning", "late") == "eligibility" and self._context_tag is not None:
            return self._context_tag
        return self._context_now_vector()

    def _context_now(self, m):
        """Register m's context match with the bells as the context learns them (0 if it has no context record yet)."""
        body = self.body
        rows = body.register_units(m) - body.first_hidden
        if float(body.context_trace[rows].max()) <= 0.0:
            return 0.0
        other = np.asarray(self.substrate.bank_slot) != m
        return keys.context_match(body.context_in[rows], self._context_learned_vector(),
                                  other)

    def _bells_seen_by(self, m):
        """The bells as memory m's context columns learn them (loss-channel read, other rows), at unit length."""
        sub = self.substrate
        b = np.where(np.asarray(sub.bank_slot) != m, self._context_learned_vector(), 0.0)
        n = np.linalg.norm(b)
        return b / n if n > 0 else b

    def _note_outcome_context(self, m, rewarded):
        """Update memory m's success or failure context record (OUTCOME_CONTEXT_RATE)."""
        b = self._bells_seen_by(m)
        rec = self.body.context_success if rewarded else self.body.context_failure
        rec[m] = (1.0 - OUTCOME_CONTEXT_RATE) * rec[m] + OUTCOME_CONTEXT_RATE * b
        if rewarded:
            self.body.context_success_n[m] += 1
        usual = self.body.context_usual
        usual[m] = (1.0 - USUAL_CONTEXT_RATE) * usual[m] + USUAL_CONTEXT_RATE * b

    def _outcome_cosine(self, m):
        """How alike memory m's success and failure contexts deviate from its usual one: Re<S - M, F - M> / (|S - M|
        |F - M|), from -1 (opposite: different situations) to 1. 1 if either record is still empty."""
        S, F, M = self.body.context_success[m], self.body.context_failure[m], self.body.context_usual[m]
        if np.linalg.norm(S) == 0 or np.linalg.norm(F) == 0:
            return 1.0
        s, f = S - M, F - M
        ns, nf = np.linalg.norm(s), np.linalg.norm(f)
        if ns == 0 or nf == 0:
            return 1.0
        return float(np.real(np.vdot(s, f)) / (ns * nf))

    def _should_split(self, m):
        """Split only with a context and a split bar, when memory m's failures happen in contexts unlike its successes'
        (the two outcome records' cosine below the bar)."""
        if self.context_weight <= 0.0 or self.context_split_bar is None:
            return False
        if getattr(self, "context_mode", "drive") == "gain" and getattr(self, "gain_split", "recruit") not in ("crossing", "sibling"):
            return False
        if self.split_recent is None:
            recent = True
        elif getattr(self, "split_recency", "clock") == "unit":     # the reward trace, leaking in time (11.103)
            recent = self._reward_recent(m)
        else:
            recent = self._trials - self._last_rewarded.get(int(m), -10 ** 9) <= self.split_recent
        if not getattr(self, "split_records", True):
            return recent
        return recent and self._outcome_cosine(m) < self.context_split_bar

    def _split_search(self, cue, mask, parent=None):
        """The split's race (11.98): the novelty broadcast quenches every register in use, a race among the spares
        picks the cue's new home in this context, and it is accepted as newborn (its tuning window writes its key and
        its context). The new memory then INHERITS its parent's key (couplings to and from the senses, and the key
        trace), like a dividing cell: the two hear the cue alike, and only their contexts tell them apart in the race.
        Its answer starts empty. Returns the new register, or None if no spare could be found."""
        body, filing = self.body, self.filing
        if filing.in_use.all() and getattr(self, "split_room", "evict") == "evict":
            filing.make_room()
        if filing.in_use.all():
            if getattr(self, "split_room", "evict") != "evict":
                filing.count_event("split_no_room")
            return None
        cue2, mask2 = np.atleast_2d(cue), np.atleast_2d(mask)
        novelty = np.zeros(body.n_units)
        for r in np.flatnonzero(filing.in_use):
            novelty[body.register_units(r)] -= SPLIT_QUENCH * BRANCH_QUENCH
        _, samples = self._compete(cue2, mask2, novelty, None, first=True)
        winner = self._winner(samples)
        accepted = not filing.in_use[winner]
        # gain mode (gain_split "crossing"): the newborn is born into this context, which is foreign to its parent
        self._recruiting = getattr(self, "context_mode", "drive") == "gain"
        self._birth_path = "split"                              # `count_births` above (11.181)
        try:
            new = self._finish_search(winner, accepted, np.zeros(body.n_units), samples, 0, False)
        finally:
            self._recruiting = False
            self._birth_path = None
        if not accepted:
            return None
        if parent is not None and self.split_inherit:
            units_p, units_n = body.register_units(parent), body.register_units(new)
            sensory = np.arange(body.width)
            C = body.C.copy()
            C[np.ix_(units_n, sensory)] = C[np.ix_(units_p, sensory)]
            C[np.ix_(sensory, units_n)] = C[np.ix_(sensory, units_p)]
            body.C = C
            if body.key_weight is not None:
                body.key_weight[units_n - body.first_hidden] = body.key_weight[units_p - body.first_hidden]
        filing.last_used[new] = filing.clock
        return new

    def _context_write(self, m, scale=1.0, birth=False):
        """A context write: register m's context rows take `scale` x one tuning window's worth of the Hebbian trace,
        w_k conj(read x bells of the other rows), and are kept at the context length. "late" (11.98): the bells now and
        the state now (the end of the recall). "eligibility" (11.100): the trial's tag and the activity at the end of
        the race (birth: the state now, the end of the newborn's own race). scale 1: a rewarded write; < 0: failure
        depression. birth: the row starts from nothing."""
        if getattr(self, "context_mode", "drive") == "gain":
            return self._gain_write(m, scale, birth)
        body, sub = self.body, self.substrate
        units = body.register_units(m)
        rows = units - body.first_hidden
        other = np.asarray(sub.bank_slot) != m
        b = np.where(other, self._context_learned_vector(), 0.0)
        eligible = getattr(self, "context_learning", "late") == "eligibility" and self._tag_state is not None
        w = self._tag_state[units] if (eligible and not birth) else sub.state[0, units]
        cur = body.context_in[rows]
        if getattr(self, "context_rule", "normalized") == "leaky":
            # CONTEXT_RULES above: an imprint at full length; a leaky move on reward; a held subtraction on failure
            L = sub.context_length
            nb = np.linalg.norm(b)
            imprint = (L * (w / np.maximum(np.abs(w), 1e-300))[:, None]
                       * (np.conj(b) / max(nb, 1e-300))[None, :])
            if birth:
                new = imprint
            elif scale > 0.0:
                new = self.context_leak * cur + (1.0 - self.context_leak) * scale * imprint
            else:
                new = cur + (1.0 - self.context_leak) * scale * imprint
                size = np.linalg.norm(new, axis=1)
                new = new * np.minimum(1.0, L / np.maximum(size, 1e-300))[:, None]
            body.context_in[rows] = new
            body.context_trace[rows] = np.linalg.norm(new, axis=1)
            return
        norms = np.linalg.norm(cur, axis=1)
        to_trace = np.where(norms > 0, body.context_trace[rows] / np.maximum(norms, 1e-300), 0.0)
        if birth:
            to_trace = np.zeros_like(to_trace)
        trace = cur * to_trace[:, None] + scale * CONTEXT_ETA * w[:, None] * np.conj(b)[None, :]
        size = np.linalg.norm(trace, axis=1)
        body.context_trace[rows] = size
        body.context_in[rows] = trace * (sub.context_length / np.maximum(size, 1e-300))[:, None]

    def _finish_search(self, winner, accepted, quench, samples, resets, familiar):
        """The end of a learning search: update the counters, and if the winner was accepted, run its key update
        (keys.py) on the last competition's samples and count the presentation (filing.py)."""
        self.search_quench, self.last_search_accepted = quench, accepted
        stats = self.filing.stats
        stats["searches"] += 1
        stats["familiar"] = stats.get("familiar", 0) + int(familiar)
        stats["resets"] += resets
        stats["no_accept"] += int(not accepted)
        if accepted:
            stats["carved_events"] += int(not self.filing.in_use[winner])
            self._newborn = bool(not self.filing.in_use[winner])
            if self._newborn:
                if self._born_t is not None:                     # `recruit_guard` above (11.181): the fair chance
                    self._born_t[int(winner)] = float(self.substrate.elapsed)
                if getattr(self, "count_births", False):          # `count_births` above (11.181)
                    self.filing.count_event("born_" + (self._birth_path or "race"))
            if self._newborn and self._answer_young is not None:    # `avoid_scope` above (11.144)
                self._answer_young[int(winner)], self._held_action[int(winner)] = True, -1
            if self._newborn and getattr(self, "born_open", False):      # `born_open` above (d362)
                self._boost_left[int(winner)] = self.boost_writes
                self.filing.count_event("born_open")
            if self.tuning == "computed":
                keys.update_key(self.body, self.body.register_units(winner), samples, self.filing.presentations[winner])
            elif self.tuning == "hebbian":
                self._tune(winner)
                if (self._newborn and self.context_weight > 0.0
                        and getattr(self, "context_learning", "late") == "eligibility" and self._context_tag is not None):
                    self._context_write(int(winner), birth=True)   # born into the context of its trial's onset
            self.filing.count_acceptance(winner)
        return winner

    def _compete(self, cue, mask, quench, rng, first):
        """ONE COMPETITION. If it is the search's first, the quiet gap comes first (step 1). Then a window with the
        cue clamped, in encoding mode (the mouth disconnected), under `quench`. With the screen, only the race set
        is simulated. Returns (the state at the end, the recorded samples of the window's last RECORD steps)."""
        substrate = self.substrate
        substrate.mouth_hidden_scale = ENCODING_SCALE
        try:
            if self.selection == "screen":
                # The race set stays active after the competition, so the recall and learning windows that follow
                # also simulate only these registers. And the gap below already runs in encoding mode with only the
                # NEW race set simulated: every other register is zeroed at its end (dynamics.py). This looked like
                # an accident of v15's ordering, but it is load-bearing: the encoding-mode gap is what lets the clear
                # erase the last winner (step 1 at the top of this file). Do not change it without measuring.
                substrate.active_registers = (None if self.race_set is None
                                              else np.asarray(self.race_set, dtype=np.int64))
            if first or self.gap_every_competition:
                self._run_gap(rng)
            substrate.sensory_feedback_scale = self.encoding_feedback
            if self.mouth_gap == "gap_race":
                # the mouth stays quiet through the race (and the tuning window that continues it)
                quench = quench.copy()
                quench[self.body.mouth] -= self._gap_depth()
            self._last_competition = (cue, mask, quench)
            if self._plastic_search:
                substrate.plasticity = TRACE_RATE
            t = self.timing
            head, recorded = self._clocked("race") or (t.race - t.record, t.record)     # `pacemaker` above (11.236)
            substrate.run(head, cue, mask, excitability_offset=quench, rng=rng)
            if self._plastic_search:
                self._count_tuned(substrate.last_tuned)
            samples = substrate.run(recorded, cue, mask, excitability_offset=quench, rng=rng,
                                    record_every=t.record_every)
            if self._plastic_search:
                self._count_tuned(substrate.last_tuned)
            return substrate.state.copy(), samples
        finally:
            substrate.mouth_hidden_scale = 1.0
            substrate.sensory_feedback_scale = 1.0
            substrate.plasticity = 0.0

    def _tune(self, winner):
        """THE TUNING WINDOW (tuning="hebbian"; TUNINGS above). Continue the trajectory for TUNE steps with the last
        competition's cue and quench, the mouth disconnected and the encoding feedback gate as in the competition,
        and plasticity on: every lit register's key follows the Hebbian trace (dynamics.py). `winner` is used only
        for the counters (which registers learned is decided by the lit test, not by this argument)."""
        self._item_tuned = True                             # `cycle` above (11.208)
        cue, mask, quench = self._last_competition
        substrate = self.substrate
        substrate.mouth_hidden_scale = ENCODING_SCALE
        substrate.sensory_feedback_scale = self.encoding_feedback
        substrate.plasticity = TRACE_RATE
        substrate.context_plastic = (self.context_weight > 0.0 and bool(getattr(self, "_newborn", False))
                                     and getattr(self, "context_learning", "late") == "late")
        try:
            steps = (self._clocked("tune") or (self.timing.tune,))[0]                    # `pacemaker` above (11.236)
            substrate.run(steps, cue, mask, excitability_offset=quench)
        finally:
            substrate.mouth_hidden_scale = 1.0
            substrate.sensory_feedback_scale = 1.0
            substrate.plasticity = 0.0
            substrate.context_plastic = False
        tuned = self._count_tuned(substrate.last_tuned)
        if int(winner) not in tuned:
            self.filing.count_event("tune_missed_winner")

    def _count_tuned(self, hidden_units):
        """Count one plastic run in the filing counters: the run, the registers whose keys changed, and runs in which
        more than one register learned. Returns the set of registers."""
        registers = {int(m) for m in (np.asarray(hidden_units) - self.body.first_hidden) // len(self.body.register_units(0))}
        self.filing.count_event("tune_runs")
        self.filing.stats["tuned_registers"] = self.filing.stats.get("tuned_registers", 0) + len(registers)
        if len(registers) > 1:
            self.filing.count_event("tune_multi")
        return registers

    def _idle_tune(self, rng=None):
        """`cycle` "uniform" (11.208): the tuning window where none ran (an evaluation, or a search that accepted
        nothing). The same window as _tune (the last competition's cue and quench, the mouth disconnected, the encoding
        feedback gate as in the competition) with plasticity off: nothing is written."""
        cue, mask, quench = self._last_competition
        substrate = self.substrate
        held = getattr(self, "cycle", None) == "held"       # `cycle` "held" (11.211): as-built time for the clocks
        t0, hold = float(substrate.elapsed), held and float(getattr(self, "context_weight", 0.0)) > 0.0
        substrate.mouth_hidden_scale = ENCODING_SCALE
        substrate.sensory_feedback_scale = self.encoding_feedback
        if hold:
            substrate.bank_hold = True
        try:
            steps = (self._clocked("tune") or (self.timing.tune,))[0]                    # `pacemaker` above (11.236)
            substrate.run(steps, cue, mask, excitability_offset=quench, rng=rng)
        finally:
            substrate.mouth_hidden_scale = 1.0
            substrate.sensory_feedback_scale = 1.0
            if hold:
                substrate.bank_hold = False
            if held:
                substrate.elapsed = t0
        self.filing.count_event("cycle_idle_tunes")

    def _idle_learn(self, cue, mask, rng=None):
        """`cycle` "uniform" (11.208): the two learning runs where none ran (a failure, an evaluation, a reward with
        nothing accepted). The same windows as _ep_measure (the inhibition frozen at its value now, the bank held, the
        cue clamped under the last search's quench, the mouth connected) with the nudge off: nothing is measured or
        written."""
        substrate = self.substrate
        physical = self.selection == "physical"
        if physical:
            feedforward = substrate.feedforward_inhibition(substrate.state)
            gain = substrate.feedforward_gain
            substrate.feedforward_gain = 0.0
            substrate.frozen_inhibition = substrate.lateral_inhibition(substrate.state) + feedforward
        else:
            substrate.frozen_inhibition = substrate.lateral_inhibition(substrate.state)
        hold = float(getattr(self, "context_weight", 0.0)) > 0.0
        if hold:
            substrate.bank_hold = True
        t0 = float(substrate.elapsed)                       # `cycle` "held" (11.211): restored below
        cue, mask, t = np.atleast_2d(cue), np.atleast_2d(mask), self.timing
        try:
            if getattr(self, "one_turn", False):                 # `one_turn` above (11.343): what is left of the turn
                self._idle_fill(cue, mask, rng)
            for _ in range(0 if getattr(self, "one_turn", False) else 2):   # as the two runs of _ep_measure
                quench = self.search_quench.copy()
                head, recorded = self._clocked("learn") or (t.learn - t.record, t.record)   # `pacemaker` above
                substrate.run(head, cue, mask, None, 0.0, excitability_offset=quench, rng=rng)
                substrate.run(recorded, cue, mask, None, 0.0, excitability_offset=quench, rng=rng,
                              record_every=t.record_every)
        finally:
            if hold:
                substrate.bank_hold = False
            substrate.frozen_inhibition = None
            if physical:
                substrate.feedforward_gain = gain
            if getattr(self, "cycle", None) == "held":
                substrate.elapsed = t0
        self.filing.count_event("cycle_idle_learns")

    def _run_gap(self, rng):
        """THE GAP (step 1), in the chosen mode (GAP_MODES above). The default runs exactly v15's gap."""
        substrate = self.substrate
        if self.gap == "decoupled":
            substrate.sensory_hidden_scale = 0.0
        try:
            steps = (self._clocked("gap") or (self.timing.gap,))[0]                      # `pacemaker` above (11.236)
            substrate.run(steps, excitability_offset=self._gap_offset(), rng=rng)
        finally:
            substrate.sensory_hidden_scale = 1.0

    def _gap_depth(self):
        """How far the gap lowers the excitability: clear_depth, or for gap="spectral" the depth at which the
        sensory <-> register loop decays at SPECTRAL_DECAY (never less than clear_depth)."""
        if self.gap != "spectral":
            return self.clear_depth
        body = self.body
        registers = (np.arange(body.registers) if self.substrate.active_registers is None
                     else np.unique(np.asarray(self.substrate.active_registers, dtype=np.int64)))
        hidden = np.concatenate([body.register_units(m) for m in registers])
        strength = float(np.linalg.norm(body.C[np.ix_(hidden, np.arange(body.width))], 2))   # top singular value
        depth = (SPECTRAL_DECAY + (EXCITABILITY_HIDDEN + EXCITABILITY_IO) / 2.0
                 + np.sqrt(((EXCITABILITY_IO - EXCITABILITY_HIDDEN) / 2.0) ** 2 + strength ** 2))
        return max(self.clear_depth, float(depth))

    def _gap_offset(self):
        """THE GAP's excitability offset: -depth on every sensory and hidden unit, 0 on the mouth. One signal
        sent to all units alike: it addresses no particular memory (LEDGER.md: a broadcast)."""
        depth = self._gap_depth()
        offset = np.zeros(self.body.n_units)
        offset[self.body.sensory] -= depth
        offset[self.body.first_hidden:] -= depth
        if self.mouth_gap != "off":
            offset[self.body.mouth] -= depth
        return offset

    def _clocked(self, name):
        """`pacemaker` above (11.236). The lengths, in steps, of the item's window `name` as the pacemaker times it:
        (before the recorded end, the recorded end). None when the organism has no pacemaker, and for a window the
        item's cycle no longer has (pacemaker.py): the caller then runs the window at its as-built length."""
        pacemaker = getattr(self, "_pacemaker", None)
        if not getattr(self, "one_turn", False):
            return None if pacemaker is None else pacemaker.window(name)
        # `one_turn` above (11.343): the window is timed from where the item's turn stands and counted against the turn.
        # It returns the window's lengths (with no pacemaker, its as-built lengths), or None if the window does not fit
        # in what is left of the turn: the caller then runs it at its as-built length, the clock standing still.
        t = self.timing
        nominal = {"gap": t.gap, "race": t.race, "tune": t.tune, "recall": t.recall, "learn": t.learn}[name]
        record = t.record if name in ("race", "recall", "learn") else 0
        seen = self._turn_seen.get(name, 0)
        self._turn_seen[name] = seen + 1
        extra = seen >= (2 if name == "learn" else 1)       # a window the cycle as built does not have
        return self._turn_window(name + (", extra" if extra else ""), nominal, record, extra)

    def _turn_window(self, label, nominal, record, extra=False):
        """`one_turn` above (11.343): one window of `nominal` as-built steps, the last `record` of them its recorded end,
        from where the turn stands. Returns (before the recorded end, the recorded end), or None if it does not fit."""
        pacemaker = getattr(self, "_pacemaker", None)
        if self._turn_used + nominal > self._turn_steps:
            self.filing.count_event("turn_over")
            if pacemaker is not None:
                pacemaker.held[label] = pacemaker.held.get(label, 0) + 1
            return None
        start, self._turn_used = self._turn_used, self._turn_used + nominal
        if extra:
            self.filing.count_event("turn_extra")
        if pacemaker is None:
            return (nominal - record, record)
        return pacemaker.timed(label, start, nominal, record)

    def _idle_fill(self, cue, mask, rng):
        """`one_turn` above (11.343): the idle learning runs fill what is left of the turn; called by _idle_learn inside
        its frozen inhibition and held bank. With both runs left (an item with no further window) these are _idle_learn's
        two runs exactly. Otherwise: whole runs while they fit, then one shortened run to the turn's end."""
        substrate, t = self.substrate, self.timing
        while self._turn_used < self._turn_steps:
            left = self._turn_steps - self._turn_used
            if left >= t.learn:
                head, recorded = self._clocked("learn")
            else:
                head, recorded = self._turn_window("fill", left, t.record if left > t.record else 0)
                self.filing.count_event("turn_fills")
            quench = self.search_quench.copy()
            substrate.run(head, cue, mask, None, 0.0, excitability_offset=quench, rng=rng)
            if recorded:
                substrate.run(recorded, cue, mask, None, 0.0, excitability_offset=quench, rng=rng,
                              record_every=t.record_every)

    def _clamped_window(self, cue, mask, target=None, nudge=0.0, rng=None):
        """One more window of the trajectory with the cue clamped (and, for learning, the mouth nudged toward or away
        from `target`), under the last search's quench, with the mouth connected. Returns (the state at the end, the
        recorded samples). The recall window, the learning runs and read_on_register are all such windows.
        `self._window_clock` ("recall" or "learn"; `pacemaker` above, 11.236): set by the caller around the item's own
        window of that name, which the pacemaker times when the organism has one. Without it the window keeps its
        as-built length. It is an attribute and not an argument (11.252) so that this method keeps the signature the
        read certificate's wrapper was written for (studies/d1215_homeostasis/read_cert.py, 11.215)."""
        quench = self.search_quench.copy()
        t = self.timing
        window = t.learn if target is not None else t.recall
        clock = getattr(self, "_window_clock", None)
        head, recorded = (self._clocked(clock) if clock else None) or (window - t.record, t.record)
        self.substrate.run(head, cue, mask, target, nudge, excitability_offset=quench, rng=rng)
        samples = self.substrate.run(recorded, cue, mask, target, nudge, excitability_offset=quench, rng=rng,
                                     record_every=t.record_every)
        return self.substrate.state.copy(), samples

    # =================================================================================================================
    # PART 3. SMALL HELPERS OF THE SEARCH
    # =================================================================================================================
    def _winner(self, samples):
        """The competition's winner: the register whose hidden units had the largest average amplitude over the
        recorded samples (the most strongly lit)."""
        body = self.body
        amplitude = np.abs(samples[..., body.first_hidden:]).reshape(
            -1, body.registers, (body.n_units - body.first_hidden) // body.registers)
        return int(np.argmax(amplitude.mean(axis=(0, 2))))

    @staticmethod
    def _rank(candidates, matches):
        """Candidates sorted by key match, best first (ties: lower register number first)."""
        return sorted(candidates, key=lambda m: (-matches[m], m))

    @property
    def _mouth_units(self):
        return np.arange(self.body.width, 2 * self.body.width)

    # =================================================================================================================
    # PART 4. THE BEAT: one more step of thought
    # =================================================================================================================
    def _beat(self, learn, winner, rng):
        """THE ROUTED BEAT'S CHECK (11.49): should the organism think one step further?

        After the recall, the mouth holds a pattern. Usually that pattern is an action. But the mouth can be taught
        other patterns. The Gate's chain test (R6) does this: first, for each cue x, a "consequence" pattern o is
        written onto the mouth (learn_toward with o as the target instead of an action code: v15
        test_minimal_scaffold.observe); separately, o shown as a cue is taught to mean action a. Answering a(x) then
        takes TWO steps: x -> o, then o -> a. The beat is that second step: what is on the mouth, minus the action
        it reads as, is fed back into the senses as a new cue.

        It fires only when all three hold:
          1. the routed register is MATURE (an established memory, not a guess);
          2. the mouth really carries THAT register's answer: the register's own answer couplings recognize the
             mouth pattern at least as well as its typical own-cue key match for its age (OWN_CUE_MEDIAN_MATCH; a
             bar borrowed from the key statistics, chosen in 11.47, not measured for answer couplings);
          3. the residual (the mouth pattern with the action removed, _reentry_residual) matches the key of ANOTHER
             mature register at least at the mature acceptance bar.
        Without these checks the beat fired during learning too, on half-learned patterns, and damaged memories
        (11.46).

        Both matches are divided by sqrt(width), the size of a full pattern of unit phasors, not by the residual's
        own size. So a residual that is small (most of the mouth pattern was the action) scores low even if it
        points the right way: only a substantial, well-aligned residual passes.

        Every check is logged in beat_log. Returns None if the beat did not fire, otherwise the (state, samples) of
        its second step, from which the answer is read instead."""
        body, filing, C = self.body, self.filing, self.body.C
        full_size = float(np.sqrt(body.width))
        units = body.register_units

        mouth_phasors = np.exp(1j * np.angle(self.substrate.state[0, body.mouth]))
        answer_couplings = C[np.ix_(units(winner), self._mouth_units)]   # how the mouth drives the routed register
        own = float(np.mean(np.abs(answer_couplings @ mouth_phasors)
                            / (np.linalg.norm(answer_couplings, axis=1) * full_size + 1e-12)))

        residual = self._reentry_residual()
        best = 0.0
        for m in range(body.registers):
            if m != winner and filing.in_use[m] and filing.presentations[m] >= MATURE_AFTER:
                key = C[np.ix_(units(m), np.arange(body.width))]
                best = max(best, float(np.mean(np.abs(key @ residual)
                                               / (np.linalg.norm(key, axis=1) * full_size + 1e-12))))

        n = int(filing.presentations[winner])
        fired = (bool(filing.in_use[winner]) and n >= MATURE_AFTER and own >= own_cue_median_match(n)
                 and best >= ACCEPT_BAR_MATURE)
        self.beat_log.append((bool(learn), bool(fired), round(own, 4), round(best, 4)))
        if fired:
            return self._routed_beat(residual, rng)
        return None

    def _reentry_residual(self):
        """The mouth's pattern (as unit phasors) with the action removed.

        The action is the action code the mouth reads as, allowing any common rotation of it. Its component is
        projected out of the mouth pattern. Why remove it: the action is the organism's own command; feeding it back
        would only re-trigger memories of the command itself. What remains is the rest of the thought. (Brains
        cancel their own commands from what they sense the same way, with an "efference copy".)"""
        mouth_phasors = np.exp(1j * np.angle(self.substrate.state[0, self.body.mouth]))
        codes = np.exp(1j * np.asarray(self.action_codes))
        command = codes[int(np.argmax(np.abs(np.conj(codes) @ mouth_phasors)))]
        return mouth_phasors - (np.vdot(command, mouth_phasors) / np.vdot(command, command)) * command

    def _routed_beat(self, residual, rng):
        """THE SECOND STEP OF THOUGHT (11.49; screened, 11.54).

        The cue's clamp is released, and the residual, scaled by RELAY_GAIN, drives the sensory units in its place:
        each sensory unit is pushed toward the residual's phase there, as hard as the residual is large there. Then,
        exactly like a presentation: the `race_size` registers whose keys match it best compete (encoding mode), and
        a recall window follows (mouth connected). The mouth at the end of that window is the answer.

        Afterwards the presentation's own race set is restored, so that the learning runs that follow simulate the
        register the cue was routed to, not the one the beat visited.

        KEPT FROM V15:
          - There is no quiet gap before this competition.
          - When the beat fires during a LEARNING trial, the write that follows is weak or nothing. The routed
            register is usually silent during the beat (it is not among the beat's contestants), so it ends the beat
            at zero; and the learning rule's frozen inhibition is computed from the state at that moment, in which
            the beat's winner is still lit, so the routed register is held down through both learning windows. (A
            constructed probe: frozen inhibition 54 on the routed register, which stayed at amplitude 0.07.) It is
            rare: in 1,728 ordinary learning trials on 3 seeds the beat never fired while learning."""
        body, substrate = self.body, self.substrate
        drive = RELAY_GAIN * residual
        phases, all_sites = np.angle(drive)[None, :], np.ones((1, body.width), dtype=bool)
        strength = np.abs(drive)[None, :]
        race_before = self.race_set
        self.race_set = self._rank(np.arange(body.registers),
                                   keys.all_key_matches(body.C, body, drive))[:self.race_size]
        substrate.active_registers = np.asarray(self.race_set, dtype=np.int64)
        try:
            substrate.mouth_hidden_scale = ENCODING_SCALE
            try:
                substrate.run(self.timing.race, phases, all_sites, excitability_offset=self.search_quench, rng=rng,
                              clamp=strength)
            finally:
                substrate.mouth_hidden_scale = 1.0
            t = self.timing
            substrate.run(t.recall - t.record, phases, all_sites, excitability_offset=self.search_quench, rng=rng,
                          clamp=strength)
            samples = substrate.run(t.record, phases, all_sites, excitability_offset=self.search_quench, rng=rng,
                                    record_every=t.record_every, clamp=strength)
        finally:
            self.race_set = race_before
            substrate.active_registers = None if race_before is None else np.asarray(race_before, dtype=np.int64)
        return substrate.state.copy(), samples

    # =================================================================================================================
    # PART 5. WRITING TO THE COUPLINGS
    # =================================================================================================================
    def _equilibrium_propagation(self, cue, mask, target_code, register):
        """The learning rule's measurement (top of this file): two more windows of the trajectory with the cue still
        on, the mouth nudged by +NUDGE toward `target_code` and then by -NUDGE (away), and the difference of the pair
        correlations between them, divided by 2 * NUDGE. Only the visible units (sensory and mouth) and `register`'s
        units are measured: that is all the write will touch.

        During both windows the inhibition is frozen at its value now (dynamics.py explains why the rule needs
        this). With physical selection the feedforward inhibition is folded into the frozen field and switched off
        as a live term, so it too stays fixed.

        KEPT FROM V15: the two windows run one after the other on the one continuing trajectory (the second starts
        where the first ended), not both from the same starting state."""
        units = np.concatenate([np.arange(self.body.first_hidden), self.body.register_units(register)])
        return self._ep_measure(cue, mask, target_code, units)

    def _ep_measure(self, cue, mask, target_code, units):
        """The two learning runs of _equilibrium_propagation, and the difference of the pair correlations among `units`
        between them, divided by 2 * NUDGE."""
        self._item_ep = True                                # `cycle` above (11.208): this item's learning runs ran
        substrate = self.substrate
        physical = self.selection == "physical"
        if physical:
            feedforward = substrate.feedforward_inhibition(substrate.state)
            gain = substrate.feedforward_gain
            substrate.feedforward_gain = 0.0
            substrate.frozen_inhibition = substrate.lateral_inhibition(substrate.state) + feedforward
        else:
            substrate.frozen_inhibition = substrate.lateral_inhibition(substrate.state)
        hold = float(getattr(self, "context_weight", 0.0)) > 0.0
        if hold:
            substrate.bank_hold = True                           # the context held as a fixed field (11.97)
        self._window_clock = "learn"                             # `_clamped_window` above (11.236, 11.252)
        try:
            nudge = float(getattr(self, "nudge", NUDGE))         # the teaching signal's size (11.83)
            _, samples_toward = self._clamped_window(cue, mask, target_code, +nudge)
            _, samples_away = self._clamped_window(cue, mask, target_code, -nudge)
        finally:
            self._window_clock = None
            if hold:
                substrate.bank_hold = False
            substrate.frozen_inhibition = None
            if physical:
                substrate.feedforward_gain = gain
        return (pair_correlations(samples_toward, units) - pair_correlations(samples_away, units)) / (2.0 * nudge)

    def _write(self, register, change):
        """Add a learning change to `register`'s couplings with the visible units and inside itself, then re-impose
        the coupling rules on those rows and columns (body.py).

        `change` is indexed like the measured units: first every visible unit, then the register's units."""
        C = self.body.C
        units = self.body.register_units(register)
        visible = np.arange(self.body.first_hidden)
        own = np.arange(self.body.first_hidden, self.body.first_hidden + len(units))   # the register's rows in `change`
        bound = getattr(self, "answer_bound", None)
        soft = bound is not None and getattr(self, "answer_bound_form", "rescale") == "gain"
        if soft:                                    # `answer_bound_form` "gain" above (11.215): the write's mouth part
            change = self._gain_answers(units, own, change)                # at each unit's own gain
        if getattr(self, "write_keys", "all") == "none":   # `write_keys` above (11.233): the sensory part is dropped
            visible = self._mouth_units
        before = None
        if bound is not None and getattr(self, "answer_bound_form", "rescale") == "length":   # 11.305: for the counters
            before = np.linalg.norm(C[np.ix_(self._mouth_units, units)], axis=0)
        C[np.ix_(units, visible)] += change[np.ix_(own, visible)]
        C[np.ix_(visible, units)] += change[np.ix_(visible, own)]
        C[np.ix_(units, units)] += change[np.ix_(own, own)]
        enforce_coupling_rules_on(C, units, self.body.allowed_bonds)
        if bound is not None and not soft:
            self._bound_answers(units, before)

    def _gain_answers(self, units, own, change):
        """`answer_bound_form` "gain" above (11.215): a copy of `change` whose mouth part for each of `units` (its column
        to the mouth and the mirror row) is scaled by the unit's gain max(0, 1 - (||C[mouth, k]|| / kappa)^p), read before
        the write (C stays Hermitian: column and row take the same real factor)."""
        kappa, p = self.answer_bound, self.answer_bound_power
        mouth = self._mouth_units
        norms = np.linalg.norm(self.body.C[np.ix_(mouth, units)], axis=0)
        g = np.maximum(0.0, 1.0 - (norms / kappa) ** p)
        change = np.array(change, copy=True)
        change[np.ix_(mouth, own)] *= g[None, :]
        change[np.ix_(own, mouth)] *= g[:, None]
        stats = self.filing.stats
        stats["answer_gain_stops"] = stats.get("answer_gain_stops", 0) + int(np.count_nonzero(g <= 0.0))
        stats["answer_gain_cut"] = stats.get("answer_gain_cut", 0.0) + float(np.sum(1.0 - g))
        return change

    def _bound_answers(self, units, before=None):
        """`answer_bound` above (11.215): each of `units` whose coupling column to the mouth is above the bound scales
        that column, and its mirror row, down to the bound (C stays Hermitian; the column's direction is kept)."""
        kappa = self.answer_bound
        C, mouth = self.body.C, self._mouth_units
        A = C[np.ix_(mouth, units)]                                   # (mouth, units): one column per unit
        norms = np.linalg.norm(A, axis=0)
        if getattr(self, "answer_bound_form", "rescale") == "length":  # `answer_bound_form` "length" above (11.305)
            held = norms > 0.0
            if not np.any(held):
                return
            A = A * np.where(held, kappa / np.maximum(norms, 1e-300), 1.0)[None, :]
            C[np.ix_(mouth, units)] = A
            C[np.ix_(units, mouth)] = A.conj().T
            stats = self.filing.stats
            stats["answer_lengths"] = stats.get("answer_lengths", 0) + int(np.count_nonzero(held))
            if before is not None:
                stats["answer_length_raised"] = (stats.get("answer_length_raised", 0)
                                                 + int(np.count_nonzero(held & (before < kappa * (1.0 - 1e-9)))))
                stats["answer_length_born"] = (stats.get("answer_length_born", 0)
                                               + int(np.count_nonzero(held & (before == 0.0))))
            return
        over = norms > kappa
        if not np.any(over):
            return
        A = A * np.where(over, kappa / np.maximum(norms, 1e-300), 1.0)[None, :]
        C[np.ix_(mouth, units)] = A
        C[np.ix_(units, mouth)] = A.conj().T
        stats = self.filing.stats
        stats["answer_bounds"] = stats.get("answer_bounds", 0) + int(np.count_nonzero(over))


_ORGANISM_INIT_KWARGS = frozenset(
    name for name, p in inspect.signature(Organism.__init__).parameters.items()
    if p.kind in (inspect.Parameter.KEYWORD_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD)
    and name not in ("self", "action_codes", "seed", "tag")
)

_DEFAULT_OMITTED_TAG_VALUES = {
    "bank_target": "monopole",
}


def validate_organism_config(config: dict, *, allow_extra_keys=()) -> dict:
    """Strict config validation (E3): reject unknown keys (typos like 'bank_targt') and invalid bank_target."""
    allowed = _ORGANISM_INIT_KWARGS | frozenset(allow_extra_keys)
    unknown = sorted(k for k in config if k not in allowed)
    if unknown:
        raise ValueError(f"Unknown Organism config key(s): {unknown}")
    if "bank_target" in config:
        dynamics.resolve_bank_target(config["bank_target"])
    return config


def canonical_config_tag_dict(config: dict) -> dict:
    """Canonical config dict for hashing/tagging (E4): omits default-valued Part B keys (bank_target='monopole')
    so existing baseline config tags/hashes remain 100% identical to parent f7b67e93c."""
    return {
        k: v for k, v in config.items()
        if not (k in _DEFAULT_OMITTED_TAG_VALUES and v == _DEFAULT_OMITTED_TAG_VALUES[k])
    }
